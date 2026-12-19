"""Binary codec for Automate (LlamaLab) .flo flow files.

The format is an object-graph serialization:

    file   := "LAFl" u16:version zlong:next_statement_id uvar:count object*count
    object := zint:tag ...
              tag == 0   -> null
              tag  < 0   -> back-reference to the (-tag)-th object written (1-based)
              tag  > 0   -> new object of registry class `tag`, followed by its fields

Every non-null object is numbered in the order it is first written (pre-order),
including boxed primitives and singletons.  Field layouts per class come from
schemas.json.

Decoded objects are plain Python values:
    statements / expressions / other registry objects -> Obj (dict subclass with .type)
    Boolean -> bool, Integer -> int, String -> str, Double -> float
    other boxed primitives / arrays -> Prim(type, value)
Object identity is preserved: a back-reference yields the very same Python object,
so the encoder (which tracks object identity the same way) can reproduce refs.
"""
import json
import struct
from pathlib import Path

MAGIC = 0x4C41466C  # "LAFl"
MAX_VERSION = 115   # what Automate 1.54.0 writes

_SCHEMA_PATH = Path(__file__).with_name("schemas.json")
SCHEMAS = {int(k): v for k, v in json.loads(_SCHEMA_PATH.read_text()).items()}
BY_NAME = {}
for _id, _s in SCHEMAS.items():
    BY_NAME.setdefault(_s["name"], _id)


class FloError(Exception):
    pass


class Obj(dict):
    """A registry object: fields in schema order, plus its class id."""
    __slots__ = ("type_id",)

    def __init__(self, type_id, *a, **kw):
        super().__init__(*a, **kw)
        self.type_id = type_id

    @property
    def type_name(self):
        return SCHEMAS[self.type_id]["name"]

    def __repr__(self):
        return f"{self.type_name}{dict.__repr__(self)}"

    # identity semantics, like Java objects
    __hash__ = object.__hash__

    def __eq__(self, other):
        return self is other


class Prim:
    """A boxed primitive or array that has no natural Python equivalent."""
    __slots__ = ("type_id", "value")

    def __init__(self, type_id, value):
        self.type_id = type_id
        self.value = value

    def __repr__(self):
        return f"Prim({SCHEMAS[self.type_id]['class']}, {self.value!r})"


class _Return(Exception):
    pass


def is_statement(type_id):
    s = SCHEMAS.get(type_id, {})
    return bool(s.get("statement"))


def eval_cond(cond, version):
    kind = cond[0]
    if kind in ("and", "or"):
        vals = [eval_cond(c, version) for c in cond[1:]]
        return all(vals) if kind == "and" else any(vals)
    if kind == "ver":
        _, op, n = cond
        return {">=": version >= n, ">": version > n, "<=": version <= n,
                "<": version < n, "==": version == n, "!=": version != n}[op]
    if kind == "other":
        # data-dependent part of an early `return` (only ever after the last read,
        # verified by the extractor audit): it never changes what is read
        return False
    raise FloError(f"cannot evaluate condition {cond}")


def field_names(ops):
    """Unique field names for a flat op list (None -> f<index>)."""
    names, seen = [], set()
    for k, o in enumerate(ops):
        n = o.get("name") or f"f{k}"
        base, j = n, 1
        while n in seen:
            j += 1
            n = f"{base}_{j}"
        seen.add(n)
        names.append(n)
    return names


# ---------------------------------------------------------------------------
# Reader
# ---------------------------------------------------------------------------

class Reader:
    def __init__(self, data):
        self.data = data
        self.pos = 0
        self.version = MAX_VERSION
        self.objects = []

    # primitives ------------------------------------------------------------
    def take(self, n):
        if self.pos + n > len(self.data):
            raise FloError(f"unexpected end of data at {self.pos}")
        b = self.data[self.pos:self.pos + n]
        self.pos += n
        return b

    def u8(self):
        return self.take(1)[0]

    def uvar(self):
        shift = result = 0
        while True:
            b = self.u8()
            result |= (b & 0x7F) << shift
            if not b & 0x80:
                return result
            shift += 7

    def zint(self):
        v = self.uvar() & 0xFFFFFFFF
        v = (v >> 1) ^ -(v & 1)
        return v

    def zlong(self):
        v = self.uvar()
        return (v >> 1) ^ -(v & 1)

    def i16(self):
        return struct.unpack(">h", self.take(2))[0]

    def u16(self):
        return struct.unpack(">H", self.take(2))[0]

    def i32(self):
        return struct.unpack(">i", self.take(4))[0]

    def i64(self):
        return struct.unpack(">q", self.take(8))[0]

    def f32(self):
        return struct.unpack(">f", self.take(4))[0]

    def f64(self):
        return struct.unpack(">d", self.take(8))[0]

    def utf(self):
        n = self.uvar() if self.version >= 35 else self.u16()
        return decode_mutf8(self.take(n))

    # objects ---------------------------------------------------------------
    def read_object(self):
        tag = self.zint()
        if tag == 0:
            return None
        if tag < 0:
            try:
                return self.objects[-tag - 1]
            except IndexError:
                raise FloError(f"bad object reference {tag} at {self.pos}") from None
        schema = SCHEMAS.get(tag)
        if schema is None:
            raise FloError(f"unknown object type {tag} at {self.pos}")
        kind = schema["kind"]
        if kind == "object":
            obj = Obj(tag)
            self.objects.append(obj)
            self.run(schema["ops"], obj, field_names_for(tag))
            return obj
        if kind == "singleton":
            obj = Obj(tag)
            self.objects.append(obj)
            return obj
        if kind == "array":
            arr = Prim(tag, [])
            self.objects.append(arr)
            for _ in range(self.uvar()):
                arr.value.append(self.read_object())
            return arr
        # builtin primitive handler
        val = self.read_builtin(tag)
        self.objects.append(val)
        return val

    def read_builtin(self, tag):
        r = {
            1: lambda: bool(self.u8()),
            4: lambda: Prim(4, self.u8()),
            7: lambda: Prim(7, self.i16()),
            10: lambda: self.f64(),
            13: lambda: Prim(13, self.f32()),
            16: lambda: self.zint(),
            19: lambda: Prim(19, self.zlong()),
            22: lambda: Prim(22, self.i16()),
            25: lambda: self.utf(),
        }
        if tag in r:
            return r[tag]()
        elem = {3: self.u8, 6: self.u8, 9: self.i16, 12: self.f64, 15: self.f32,
                18: self.zint, 21: self.zlong, 24: self.i16}
        if tag in elem:
            n = self.uvar()
            return Prim(tag, [elem[tag]() for _ in range(n)])
        if tag == 40:  # BigInt: signed word count + big-endian int32 words
            n = self.zint()
            return Prim(40, [n < 0] + [self.i32() for _ in range(abs(n))])
        raise FloError(f"unsupported builtin type {tag}")

    def run(self, ops, out, names):
        try:
            self._run(ops, out, names)
        except _Return:
            pass

    def _run(self, ops, out, names):
        _, m = names
        for o in ops:
            op = o["op"]
            if op == "if":
                branch = o["then"] if eval_cond(o["cond"], self.version) else o["else"]
                self._run(branch, out, names)
            elif op == "scope":
                # a `return` inside ends only this (inlined) method
                try:
                    self._run(o["ops"], out, names)
                except _Return:
                    pass
            elif op == "return_if":
                if eval_cond(o["cond"], self.version):
                    raise _Return
            else:
                out[m[id(o)]] = self.read_value(o)

    def read_value(self, o):
        op = o["op"]
        if op == "obj":
            return self.read_object()
        if op in ("zint", "zlong", "uvar", "utf", "u8", "u16", "i16", "i32", "i64", "f32", "f64"):
            return getattr(self, op)()
        if op == "bool":
            return bool(self.u8())
        if op == "matrix":  # matrix: uvar cols, [uvar rows if cols > 0], cols*rows values
            cols = self.uvar()
            if cols <= 0:
                raise FloError("invalid matrix dimensions")
            rows = self.uvar()
            rd = self.u8 if o["elem"] == "u8" else self.f32
            return {"cols": cols, "rows": rows, "values": [rd() for _ in range(cols * rows)]}
        if op == "bigint":  # inline BigInt (no tag, not registered)
            n = self.zint()
            return Prim(40, [n < 0] + [self.i32() for _ in range(abs(n))])
        if op == "objarr":
            return [self.read_object() for _ in range(self.uvar())]
        if op == "parcel":
            n = self.uvar()
            return Prim(-1, self.take(n).hex()) if n else None
        if op == "parcel_pair":
            n = self.uvar()
            if not n:
                return [0]
            a = self.take(self.uvar()).hex()
            b = self.take(self.uvar()).hex()
            return [n, a, b]
        if op == "list":
            items = []
            inames = field_names(o["item"])
            for _ in range(self.uvar()):
                if len(o["item"]) == 1:
                    items.append(self.read_value(o["item"][0]))
                else:
                    d = {}
                    for io, iname in zip(o["item"], inames):
                        d[iname] = self.read_value(io)
                    items.append(d)
            return items
        if op == "interp":
            n = self.uvar()
            strings = [self.utf() for _ in range(n)]
            exprs = [self.read_object() for _ in range(n - 1)]
            flags = [self.u8() for _ in range((n - 1) // 8 + 1)]
            return {"strings": strings, "exprs": exprs, "flags": flags}
        if op == "embed":
            d = {}
            self.run(o["ops"], d, field_names_for_ops(o["ops"]))
            return d
        raise FloError(f"unsupported op {op}")


# Field names: computed once per schema over the *flattened* op tree so that
# fields inside if/scope branches get stable, unique names.
_NAME_CACHE = {}


def _collect(ops, acc):
    for o in ops:
        if o["op"] in ("if",):
            _collect(o["then"], acc)
            _collect(o["else"], acc)
        elif o["op"] == "scope":
            _collect(o["ops"], acc)
        elif o["op"] == "return_if":
            continue
        else:
            acc.append(o)


def _executed(ops, version):
    """Ops (leaf reads) executed at `version`, in order."""
    out = []

    def walk(ops):
        for o in ops:
            op = o["op"]
            if op == "if":
                walk(o["then"] if eval_cond(o["cond"], version) else o["else"])
            elif op == "scope":
                try:
                    walk(o["ops"])
                except _Return:
                    pass
            elif op == "return_if":
                if eval_cond(o["cond"], version):
                    raise _Return
            else:
                out.append(o)
    try:
        walk(ops)
    except _Return:
        pass
    return out


def _assign(ops):
    """Field names: the schema name, suffixed (_2, _3...) only when it would
    clash with another read of the same name in the same format version.
    Fields read by the newest format get the plain names."""
    flat = []
    _collect(ops, flat)
    base = {id(o): (o.get("name") or f"f{k}") for k, o in enumerate(flat)}
    versions = {id(o): set() for o in flat}
    for v in range(0, MAX_VERSION + 1):
        for o in _executed(ops, v):
            versions[id(o)].add(v)
    order = sorted(range(len(flat)), key=lambda k: (-max(versions[id(flat[k])], default=-1), k))
    names = {}
    by_name = {}
    for k in order:
        o = flat[k]
        b, n, j = base[id(o)], base[id(o)], 1
        while any(versions[id(x)] & versions[id(o)] or not versions[id(o)] and x is not o
                  for x in by_name.get(n, [])):
            j += 1
            n = f"{b}_{j}"
        names[id(o)] = n
        by_name.setdefault(n, []).append(o)
    return names


def field_names_for(tag):
    if tag not in _NAME_CACHE:
        _NAME_CACHE[tag] = _assign(SCHEMAS[tag]["ops"])
    m = _NAME_CACHE[tag]
    return [m.get(id(o)) for o in SCHEMAS[tag]["ops"]], m


def field_names_for_ops(ops):
    key = id(ops)
    if key not in _NAME_CACHE:
        _NAME_CACHE[key] = _assign(ops)
    m = _NAME_CACHE[key]
    return [m.get(id(o)) for o in ops], m




def decode_mutf8(b):
    """Java modified UTF-8 (no 4-byte forms; NUL as C0 80; surrogate pairs)."""
    out = []
    i = 0
    n = len(b)
    while i < n:
        c = b[i]
        if c < 0x80:
            out.append(c)
            i += 1
        elif (c & 0xE0) == 0xC0:
            out.append(((c & 0x1F) << 6) | (b[i + 1] & 0x3F))
            i += 2
        else:
            out.append(((c & 0x0F) << 12) | ((b[i + 1] & 0x3F) << 6) | (b[i + 2] & 0x3F))
            i += 3
    # re-pair surrogates
    s = "".join(map(chr, out))
    return s.encode("utf-16", "surrogatepass").decode("utf-16")


def encode_mutf8(s):
    units = s.encode("utf-16-be", "surrogatepass")
    out = bytearray()
    for k in range(0, len(units), 2):
        c = (units[k] << 8) | units[k + 1]
        if 0 < c < 0x80:
            out.append(c)
        elif c < 0x800:
            out += bytes([0xC0 | (c >> 6), 0x80 | (c & 0x3F)])
        else:
            out += bytes([0xE0 | (c >> 12), 0x80 | ((c >> 6) & 0x3F), 0x80 | (c & 0x3F)])
    return bytes(out)


# ---------------------------------------------------------------------------
# File level
# ---------------------------------------------------------------------------

class Flow:
    def __init__(self, version, next_id, statements):
        self.version = version
        self.next_id = next_id
        self.statements = statements  # top-level list, in file order


def decode(data):
    r = Reader(data)
    if r.i32() != MAGIC:
        raise FloError("not an Automate flow (bad magic)")
    r.version = r.u16()
    if r.version > MAX_VERSION:
        raise FloError(f"flow format {r.version} is newer than supported ({MAX_VERSION})")
    next_id = r.zlong()
    count = r.uvar()
    stmts = [r.read_object() for _ in range(count)]
    if r.pos != len(data):
        raise FloError(f"{len(data) - r.pos} trailing bytes after flow at offset {r.pos}")
    return Flow(r.version, next_id, stmts)


# ---------------------------------------------------------------------------
# Writer (identity map of objects, numbered pre-order)
# ---------------------------------------------------------------------------

VARIABLE_TYPE = 102  # variables are interned by name
_JAVA_CACHED = {4: (-128, 127), 7: (0, 127), 19: (-128, 127), 22: (-128, 127)}


def identity_key(v):
    """Key under which the app's IdentityHashMap would consider two values the
    same Java object.  None means 'never shared'."""
    if isinstance(v, bool):
        return ("bool", v)                       # Boolean.TRUE / FALSE
    if isinstance(v, int):
        return ("int", v) if -128 <= v <= 127 else None   # Integer cache
    if isinstance(v, (float, str)):
        return None
    if isinstance(v, Obj):
        kind = SCHEMAS[v.type_id]["kind"]
        if kind == "singleton":
            return ("singleton", v.type_id)
        if v.type_id == VARIABLE_TYPE:
            return ("var", next(iter(v.values())))
        return ("id", id(v))
    if isinstance(v, Prim):
        rng = _JAVA_CACHED.get(v.type_id)
        if rng and isinstance(v.value, int) and rng[0] <= v.value <= rng[1]:
            return ("prim", v.type_id, v.value)
        return ("id", id(v))
    if isinstance(v, Shared):
        return ("id", id(v))
    raise FloError(f"cannot serialize {type(v).__name__}: {v!r}")


class Shared:
    """Wrapper for a str/float/large int that is referenced more than once
    (same Java object).  Rare; produced by the decoder only when needed."""
    __slots__ = ("value",)

    def __init__(self, value):
        self.value = value


class Writer:
    def __init__(self, version=MAX_VERSION):
        self.buf = bytearray()
        self.version = version
        self.ids = {}
        self._keep = []  # keep objects alive so id() stays unique

    def bytes(self):
        return bytes(self.buf)

    # primitives ------------------------------------------------------------
    def u8(self, v):
        self.buf.append(v & 0xFF)

    def uvar(self, v):
        v &= 0xFFFFFFFFFFFFFFFF
        while v & ~0x7F:
            self.buf.append((v & 0x7F) | 0x80)
            v >>= 7
        self.buf.append(v)

    def zint(self, v):
        self.uvar(((v << 1) ^ (v >> 31)) & 0xFFFFFFFF)

    def zlong(self, v):
        self.uvar(((v << 1) ^ (v >> 63)) & 0xFFFFFFFFFFFFFFFF)

    def i16(self, v):
        self.buf += struct.pack(">h", v)

    def u16(self, v):
        self.buf += struct.pack(">H", v)

    def i32(self, v):
        self.buf += struct.pack(">i", v)

    def i64(self, v):
        self.buf += struct.pack(">q", v)

    def f32(self, v):
        self.buf += struct.pack(">f", v)

    def f64(self, v):
        self.buf += struct.pack(">d", v)

    def utf(self, s):
        b = encode_mutf8(s or "")
        if self.version >= 35:
            self.uvar(len(b))
        else:
            self.u16(len(b))
        self.buf += b

    # objects ---------------------------------------------------------------
    def write_object(self, v):
        if v is None:
            self.zint(0)
            return
        key = identity_key(v)
        if key is not None and key in self.ids:
            self.zint(-self.ids[key])
            return
        index = len(self._keep) + 1
        self._keep.append(v)
        if key is not None:
            self.ids[key] = index
        if isinstance(v, Shared):
            v = v.value
        tag, write_body = self._classify(v)
        self.zint(tag)
        write_body()

    def _classify(self, v):
        if isinstance(v, bool):
            return 1, lambda: self.u8(int(v))
        if isinstance(v, int):
            return 16, lambda: self.zint(v)
        if isinstance(v, float):
            return 10, lambda: self.f64(v)
        if isinstance(v, str):
            return 25, lambda: self.utf(v)
        if isinstance(v, Obj):
            schema = SCHEMAS[v.type_id]
            if schema["kind"] == "singleton":
                return v.type_id, lambda: None
            return v.type_id, lambda: self.run(schema["ops"], v, field_names_for(v.type_id))
        if isinstance(v, Prim):
            return v.type_id, lambda: self.write_prim(v)
        raise FloError(f"cannot serialize {v!r}")

    def write_prim(self, p):
        t, val = p.type_id, p.value
        kind = SCHEMAS[t]["kind"]
        if kind == "array":
            self.uvar(len(val))
            for x in val:
                self.write_object(x)
            return
        scalar = {4: self.u8, 7: self.i16, 13: self.f32, 19: self.zlong, 22: self.i16}
        if t in scalar:
            scalar[t](val)
            return
        elem = {3: self.u8, 6: self.u8, 9: self.i16, 12: self.f64, 15: self.f32,
                18: self.zint, 21: self.zlong, 24: self.i16}
        if t in elem:
            self.uvar(len(val))
            for x in val:
                elem[t](x)
            return
        if t == 40:
            neg, words = val[0], val[1:]
            self.zint(-len(words) if neg else len(words))
            for w in words:
                self.i32(w)
            return
        raise FloError(f"unsupported builtin type {t}")

    def run(self, ops, obj, names):
        try:
            self._run(ops, obj, names)
        except _Return:
            pass

    def _run(self, ops, obj, names):
        _, m = names
        for o in ops:
            op = o["op"]
            if op == "if":
                branch = o["then"] if eval_cond(o["cond"], self.version) else o["else"]
                self._run(branch, obj, names)
            elif op == "scope":
                try:
                    self._run(o["ops"], obj, names)
                except _Return:
                    pass
            elif op == "return_if":
                if eval_cond(o["cond"], self.version):
                    raise _Return
            else:
                self.write_value(o, obj.get(m[id(o)]))

    def write_value(self, o, v):
        op = o["op"]
        if op == "obj":
            self.write_object(v)
        elif op in ("zint", "zlong", "uvar", "u8", "u16", "i16", "i32", "i64"):
            getattr(self, op)(v or 0)
        elif op in ("f32", "f64"):
            getattr(self, op)(v or 0.0)
        elif op == "utf":
            self.utf(v)
        elif op == "bool":
            self.u8(1 if v else 0)
        elif op == "matrix":
            self.uvar(v["cols"])
            self.uvar(v["rows"])
            wr = self.u8 if o["elem"] == "u8" else self.f32
            for x in v["values"]:
                wr(x)
        elif op == "bigint":
            neg, words = (v.value[0], v.value[1:]) if v is not None else (False, [])
            self.zint(-len(words) if neg else len(words))
            for wd in words:
                self.i32(wd)
        elif op == "objarr":
            v = v or []
            self.uvar(len(v))
            for x in v:
                self.write_object(x)
        elif op == "parcel":
            b = bytes.fromhex(v.value) if v is not None else b""
            self.uvar(len(b))
            self.buf += b
        elif op == "parcel_pair":
            v = v or [0]
            self.uvar(v[0])
            if v[0]:
                for h in v[1:]:
                    b = bytes.fromhex(h)
                    self.uvar(len(b))
                    self.buf += b
        elif op == "list":
            v = v or []
            self.uvar(len(v))
            inames = field_names(o["item"])
            for item in v:
                if len(o["item"]) == 1:
                    self.write_value(o["item"][0], item)
                else:
                    for io, iname in zip(o["item"], inames):
                        self.write_value(io, item.get(iname))
        elif op == "interp":
            strings, exprs = v["strings"], v["exprs"]
            if len(exprs) != len(strings) - 1:
                raise FloError("string template needs exactly one more text part than expressions")
            self.uvar(len(strings))
            for s in strings:
                self.utf(s)
            for e in exprs:
                self.write_object(e)
            flags = v.get("flags") or [0] * ((len(exprs)) // 8 + 1)
            for f in flags:
                self.u8(f)
        elif op == "embed":
            self.run(o["ops"], v or {}, field_names_for_ops(o["ops"]))
        else:
            raise FloError(f"unsupported op {op}")


def encode(flow):
    w = Writer(flow.version)
    w.i32(MAGIC)
    w.u16(flow.version)
    w.zlong(flow.next_id)
    w.uvar(len(flow.statements))
    for s in flow.statements:
        w.write_object(s)
    return w.bytes()
