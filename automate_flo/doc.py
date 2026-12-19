"""Flow <-> readable document (a plain dict, dumped as YAML by the CLI).

Document shape:

    flow:
      format: 115          # .flo format version to write
      next_id: 28          # next free block id (raised automatically if needed)
    blocks:                # in file order (keeps re-compiled bytes identical)
    - id: 1
      block: FlowBeginning
      at: [0, 0]           # canvas position
      onComplete: 5        # link -> block id
      ...

Field values, chosen by the field's declared Java type:
    block links                 -> block id (int), or null
    output variables            -> variable name
    expressions                 -> literal shorthand or "=<expression>":
        plain YAML string       -> text literal         method: POST
        plain YAML number       -> number literal       duration: 3600
        "=..."                  -> any expression       bodyPart: =jsonEncode({"a": x})
    Integer                     -> int
Anything else uses an explicit structured form ({$type: ...}, {$prim: ...},
{$expr: ...}, {$block: id}).  Fields left at their default are omitted.
"""
from .codec import (SCHEMAS, MAX_VERSION, Flow, FloError, Obj, Prim, Writer,
                    field_names_for, field_names_for_ops, field_names, is_statement)
from . import expr as X

DISPLAY = {tid: s["name"] for tid, s in SCHEMAS.items()}
BY_DISPLAY = {n: tid for tid, n in DISPLAY.items()}

PRIM_NAMES = {tid: s["name"] for tid, s in SCHEMAS.items() if s["kind"] in ("builtin", "array")}
PRIM_BY_NAME = {v: k for k, v in PRIM_NAMES.items()}

RESERVED = ("id", "block", "at")


class DocError(Exception):
    pass


def field_ops(tid, version=MAX_VERSION):
    """name -> op for the fields class `tid` serializes at `version`.

    Names are unique within one format version (the same name can denote
    different ops in different versions, e.g. MotionGesture.gesture)."""
    from .codec import _executed
    _, m = field_names_for(tid)
    return {m[id(o)]: o for o in _executed(SCHEMAS[tid].get("ops", []), version)}


def category(op):
    """How a field is written in YAML: link, var, expr, int, varlist, linklist,
    or the raw op kind (utf, bool, list, ...)."""
    t = op.get("type")
    if op["op"] == "obj":
        return t if t in ("link", "var", "expr", "int") else "any"
    if op["op"] in ("objarr", "list") and t in ("varlist", "linklist"):
        return t
    return op["op"]


def _is_default(op, v):
    if v is None:
        return True
    if op["op"] in ("utf",):
        return v == ""
    if op["op"] == "bool":
        return v is False
    if op["op"] in ("zint", "zlong", "uvar", "u8", "u16", "i16", "i32", "i64"):
        return v == 0
    if op["op"] in ("list", "objarr"):
        return v == []
    return False


def _encode_alone(v):
    w = Writer()
    w.write_object(v)
    return w.bytes()


# ---------------------------------------------------------------------------
# Flow -> document
# ---------------------------------------------------------------------------

class Decompiler:
    def __init__(self, flow):
        self.flow = flow
        self.version = flow.version
        self.fallbacks = 0

    def run(self):
        blocks = [self.block(s) for s in self.flow.statements]
        return {"flow": {"format": self.version, "next_id": self.flow.next_id},
                "blocks": blocks}

    def block(self, s):
        if not isinstance(s, Obj) or not is_statement(s.type_id):
            raise DocError(f"top-level item is not a block: {s!r}")
        d = {"id": s["id"], "block": DISPLAY[s.type_id], "at": FlowList([s["x"], s["y"]])}
        ops = field_ops(s.type_id, self.version)
        for name, v in s.items():
            if name in ("id", "x", "y"):
                continue
            op = ops[name]
            if _is_default(op, v):
                continue
            d[name] = self.value(op, v)
        return d

    def value(self, op, v):
        cat = category(op)
        if cat == "link":
            if isinstance(v, Obj) and is_statement(v.type_id):
                return v["id"]
        elif cat == "var":
            if isinstance(v, Obj) and v.type_id == X.VAR:
                return next(iter(v.values()))
        elif cat == "expr":
            return self.expression(v)
        elif cat == "int":
            if isinstance(v, int) and not isinstance(v, bool):
                return v
        elif cat == "varlist":
            if all(isinstance(x, Obj) and x.type_id == X.VAR for x in v):
                return [next(iter(x.values())) for x in v]
        elif cat == "linklist":
            if all(isinstance(x, Obj) and is_statement(x.type_id) for x in v):
                return [x["id"] for x in v]
        elif cat in ("utf", "bool", "zint", "zlong", "uvar", "u8", "u16", "i16", "i32", "i64", "f32", "f64"):
            return v
        elif cat == "list":
            items = op["item"]
            if len(items) == 1:
                return [self.value(items[0], x) for x in v]
            names = field_names(items)
            return [{n: self.value(io, x.get(n)) for io, n in zip(items, names)
                     if not _is_default(io, x.get(n))} for x in v]
        elif cat == "embed":
            names, m = field_names_for_ops(op["ops"])
            flat = field_ops_from(op["ops"], m)
            return {k: self.value(flat[k], x) for k, x in v.items() if not _is_default(flat[k], x)}
        elif cat == "matrix":
            return dict(v)
        elif cat == "parcel":
            return {"$parcel": v.value}
        elif cat == "parcel_pair":
            return {"$parcel_pair": v}
        elif cat == "objarr":
            return [self.generic(x) for x in v]
        return self.generic(v)

    def expression(self, v):
        if v is None:
            return None
        if not X.is_expression(v):
            return self.generic(v)
        rendered = None
        if v.type_id == X.STR:
            s = next(iter(v.values())) or ""
            rendered = s if not s.startswith("=") else None
        elif v.type_id == X.NUM:
            d = next(iter(v.values()))
            if d == d and abs(d) != float("inf"):
                rendered = int(d) if d == int(d) and abs(d) < 2 ** 53 else d
        candidates = []
        if rendered is not None:
            candidates.append(rendered)
        try:
            candidates.append("=" + X.to_text(v))
        except X.ExprError:
            pass
        want = _encode_alone(v)
        for c in candidates:
            try:
                back = expression_value(c, self.version)
            except (X.ExprError, DocError):
                continue
            if _encode_alone(back) == want:
                return c
        self.fallbacks += 1
        return self.structured(v)

    def generic(self, v):
        """Explicitly typed form for values in untyped positions."""
        if v is None or isinstance(v, (bool, int, float, str)):
            return v
        if isinstance(v, Obj):
            if is_statement(v.type_id):
                return {"$block": v["id"]}
            if X.is_expression(v):
                try:
                    txt = X.to_text(v)
                    if _encode_alone(X.parse(txt, self.version)) == _encode_alone(v):
                        return {"$expr": txt}
                except X.ExprError:
                    pass
            return self.structured(v)
        if isinstance(v, Prim):
            if v.type_id == -1:
                return {"$parcel": v.value}
            return {"$prim": PRIM_NAMES[v.type_id],
                    "value": [self.generic(x) for x in v.value] if isinstance(v.value, list) else v.value}
        if isinstance(v, list):
            return [self.generic(x) for x in v]
        raise DocError(f"cannot represent {v!r}")

    def structured(self, v):
        d = {"$type": DISPLAY[v.type_id]}
        if SCHEMAS[v.type_id]["kind"] == "object":
            ops = field_ops(v.type_id, self.version)
            for name, x in v.items():
                d[name] = self.value(ops[name], x) if category(ops[name]) != "expr" else self.generic(x)
        return d


def field_ops_from(ops, m):
    out = {}

    def walk(ops):
        for o in ops:
            if o["op"] == "if":
                walk(o["then"])
                walk(o["else"])
            elif o["op"] == "scope":
                walk(o["ops"])
            elif o["op"] != "return_if":
                out[m[id(o)]] = o
    walk(ops)
    return out


class FlowList(list):
    """A list the YAML dumper writes in [flow, style]."""


# ---------------------------------------------------------------------------
# document -> Flow
# ---------------------------------------------------------------------------

def expression_value(v, version):
    if v is None:
        return None
    if isinstance(v, bool):  # on/off fields store 1 / 0
        return X.make(X.NUM, version, 1.0 if v else 0.0)
    if isinstance(v, (int, float)):
        return X.make(X.NUM, version, float(v))
    if isinstance(v, str):
        if v.startswith("="):
            return X.parse(v[1:], version)
        return X.make(X.STR, version, v)
    raise DocError(f"not an expression value: {v!r}")


# --- reference data (field docs, choices) -----------------------------------
_REF = None


def reference():
    global _REF
    if _REF is None:
        import json
        from pathlib import Path
        p = Path(__file__).with_name("reference.json")
        _REF = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"blocks": {}, "functions": {}, "guides": {}}
    return _REF


def field_ref(block_name, field):
    return reference()["blocks"].get(block_name, {}).get("fields", {}).get(field, {})


def _num(s):
    """'1' -> 1, '0x10' -> 16, '-1' -> -1, '0.5' -> 0.5, other -> None."""
    if isinstance(s, (int, float)) and not isinstance(s, bool):
        return s
    try:
        return int(str(s), 0)
    except (TypeError, ValueError):
        pass
    try:
        f = float(s)
    except (TypeError, ValueError):
        return None
    return int(f) if f == int(f) else f


class _Skip(Exception):
    """Abort the current field/block after an error was recorded."""


class Compiler:
    """Document -> Flow, collecting *all* problems.

    problems: list of dicts {severity: error|warning, message, line, block, field}
    `lines` maps (block_index,) and (block_index, key) to 1-based YAML lines.
    """

    LINK_STEP_Y, COL_STEP_X = 7, 10

    def __init__(self, doc, lines=None):
        self.doc = doc
        self.lines = lines or {}
        self.problems = []
        self.by_id = {}       # number -> Obj
        self.by_label = {}    # label -> Obj
        self.loc = (None, None, None)  # (block index, block display, field)
        self.version = MAX_VERSION
        self.next_id = 0
        self.entries = []     # (block index, Obj, YAML mapping), kept for previews

    # -- problem reporting ----------------------------------------------------
    def _add(self, severity, msg, k=None, field=None, block=None):
        if k is None:
            k, block, field = self.loc[0], self.loc[1] if block is None else block, field or self.loc[2]
        if field and msg.startswith(f"{field}: "):
            msg = msg[len(field) + 2:]
        line = self.lines.get((k, field)) if field is not None else None
        if line is None:
            line = self.lines.get((k,)) if k is not None else self.lines.get(("top", field))
        self.problems.append({"severity": severity, "message": msg, "line": line,
                              "block": block, "field": field})

    def err(self, msg):
        self._add("error", msg)
        raise _Skip

    def warn(self, msg, **kw):
        self._add("warning", msg, **kw)

    @property
    def errors(self):
        return [p for p in self.problems if p["severity"] == "error"]

    # -- main ------------------------------------------------------------------
    def run(self):
        doc = self.doc
        if not isinstance(doc, dict) or not isinstance(doc.get("blocks"), list):
            self._add("error", "the document must be a mapping with a 'blocks' list")
            return None
        meta = doc.get("flow") or {}
        if not isinstance(meta, dict):
            self._add("error", "'flow' must be a mapping (format, next_id)", field="flow")
            meta = {}
        try:
            self.version = int(meta.get("format", MAX_VERSION))
            if self.version > MAX_VERSION:
                self._add("error", f"format {self.version} is newer than supported ({MAX_VERSION})", field="flow")
                self.version = MAX_VERSION
            self.next_id = int(meta.get("next_id", 0) or 0)
        except (TypeError, ValueError):
            self._add("error", "flow.format and flow.next_id must be integers", field="flow")
        for key in doc:
            if key not in ("flow", "blocks"):
                self.warn(f"unknown top-level key {key!r} is ignored", k=None, field=key)

        entries = self._headers(doc["blocks"])
        self.entries = entries
        self._assign_numbers(entries)
        for k, o, b in entries:
            self._fields(k, o, b)
        self._layout(entries)
        self._checks(entries)
        if self.errors:
            return None
        max_id = max(self.by_id, default=0)
        next_id = self.next_id if self.next_id >= max_id else max_id + 1
        return Flow(self.version, next_id, [o for _, o, _ in entries])

    def _headers(self, blocks):
        entries = []
        seen = set()
        for k, b in enumerate(blocks):
            self.loc = (k, None, None)
            try:
                if not isinstance(b, dict):
                    self.err("each block must be a mapping (id, block, fields...)")
                name = b.get("block")
                self.loc = (k, f"{b.get('id', '?')} ({name})", None)
                if "id" not in b:
                    self.loc = (k, self.loc[1], "id")
                    self.err("missing 'id' (a number, or a label like 'send')")
                bid = b["id"]
                self.loc = (k, self.loc[1], "id")
                if isinstance(bid, bool) or not isinstance(bid, (int, str)) or (isinstance(bid, int) and bid < 1) \
                        or (isinstance(bid, str) and not bid.strip()):
                    self.err(f"block id must be a positive number or a label, got {bid!r}")
                if bid in seen:
                    self.err(f"duplicate block id {bid!r}")
                seen.add(bid)
                self.loc = (k, self.loc[1], "block")
                if name is None:
                    self.err("missing 'block' (the block type, e.g. Delay)")
                tid = BY_DISPLAY.get(name)
                if tid is None or not is_statement(tid):
                    from .reference import suggest_blocks
                    close = suggest_blocks(name)
                    self.err(f"unknown block type {name!r}" + (f"; did you mean {', '.join(close)}?" if close else
                                                              " (find block types with ./flo blocks <search> or GET /api/blocks?q=<search>)"))
                o = Obj(tid)
                o["id"] = bid
                entries.append((k, o, b))
            except _Skip:
                continue
        return entries

    def _assign_numbers(self, entries):
        nums = [o["id"] for _, o, _ in entries if isinstance(o["id"], int)]
        nxt = max(nums + [self.next_id - 1, 0]) + 1
        for _, o, _ in entries:
            if isinstance(o["id"], int):
                self.by_id[o["id"]] = o
        for _, o, _ in entries:
            if isinstance(o["id"], str):
                label = o["id"].strip()
                self.by_label[label] = o
                o["id"] = nxt
                self.by_id[nxt] = o
                nxt += 1

    def _fields(self, k, o, b):
        name = DISPLAY[o.type_id]
        disp = f"{b.get('id')} ({name})"
        ops = field_ops(o.type_id, self.version)
        active = set(ops)
        for key, v in b.items():
            if key in ("id", "block"):
                continue
            self.loc = (k, disp, key)
            try:
                if key == "at":
                    if not (isinstance(v, list) and len(v) == 2 and all(isinstance(c, int) and not isinstance(c, bool) for c in v)):
                        self.err("'at' must be [x, y] integers (or omit it for automatic placement)")
                    o["x"], o["y"] = v
                    continue
                if key not in ops or key in ("id", "x", "y"):
                    valid = [n for n in X.active_fields(o.type_id, self.version) if n not in ("id", "x", "y")]
                    self.err(f"unknown field {key!r} for {name}; valid fields: {', '.join(valid)}")
                if key not in active:
                    self.warn(f"field {key!r} is not used by format {self.version} and will be ignored")
                o[key] = self.value(ops[key], v, key, name)
            except _Skip:
                continue
            except X.ExprError as ex:
                self._add("error", f"expression error: {ex}")

    # -- values ------------------------------------------------------------------
    def _choice(self, block_name, field, v):
        """Map a choice title (e.g. 'Exact') to its stored value."""
        ref = field_ref(block_name, field)
        choices = ref.get("choices") or []
        if isinstance(v, str) and not v.startswith("=") and choices:
            for c in choices:
                if c.get("title") and v.strip().lower() == c["title"].strip().lower() and c["value"] is not None:
                    n = _num(c["value"])
                    return n if n is not None else c["value"]
        return v

    def _check_choice(self, block_name, field, v):
        ref = field_ref(block_name, field)
        choices = ref.get("choices") or []
        if not choices or v is None or isinstance(v, dict) or (isinstance(v, str) and v.startswith("=")):
            return
        if ref.get("kind") == "flags":
            allowed = 0
            for c in choices:
                n = _num(c["value"])
                if isinstance(n, int):
                    allowed |= n
            if isinstance(v, int) and v & ~allowed:
                self.warn(f"{field}: {v} contains unknown flag bits; known flags: "
                          + ", ".join(f"{c['value']}={c['title']}" for c in choices))
            return
        vals = {str(_num(c["value"]) if _num(c["value"]) is not None else c["value"]) for c in choices}
        key = str(_num(v)) if isinstance(v, (int, float)) and not isinstance(v, bool) else str(v)
        if isinstance(v, bool):
            key = "1" if v else "0"
        if key not in vals:
            self.warn(f"{field}: {v!r} is not one of the allowed values: "
                      + ", ".join(f"{c['value']} ({c['title']})" if c['title'] != c['value'] else str(c['value'])
                                  for c in choices))

    def link(self, v, name):
        if v is None:
            return None
        if isinstance(v, dict) and "$block" in v:
            v = v["$block"]
        if isinstance(v, str) and v.strip() in self.by_label:
            return self.by_label[v.strip()]
        if isinstance(v, int) and not isinstance(v, bool) and v in self.by_id:
            return self.by_id[v]
        self.err(f"{name}: no block with id {v!r}")

    def value(self, op, v, name, block_name=None):
        cat = category(op)
        if block_name and cat in ("int", "expr"):
            v = self._choice(block_name, name, v)
            self._check_choice(block_name, name, v)
        if cat == "link":
            return self.link(v, name)
        if cat == "var":
            if v is None:
                return None
            if isinstance(v, dict):
                return self.generic(v, name)
            if not isinstance(v, str) or not v.lstrip("=").strip():
                self.err(f"{name}: expected a variable name, got {v!r}")
            vn = v.lstrip("=").strip()
            if not (X._id_start(vn[0]) and all(X._id_part(c) for c in vn[1:])):
                self.err(f"{name}: {vn!r} is not a valid variable name")
            return X.make(X.VAR, self.version, vn)
        if cat == "expr":
            if isinstance(v, dict):
                return self.generic(v, name)
            try:
                return expression_value(v, self.version)
            except DocError as ex:
                self.err(f"{name}: {ex}")
        if cat == "int":
            if isinstance(v, dict):
                return self.generic(v, name)
            if isinstance(v, bool):
                return int(v)
            if v is not None and not isinstance(v, int):
                self.err(f"{name}: expected an integer, got {v!r}")
            return v
        if cat == "varlist":
            return [X.make(X.VAR, self.version, str(x).lstrip("=")) for x in (v or [])]
        if cat == "linklist":
            return [self.link(x, name) for x in (v or [])]
        if cat == "utf":
            return "" if v is None else str(v)
        if cat == "bool":
            return bool(v)
        if cat in ("zint", "zlong", "uvar", "u8", "u16", "i16", "i32", "i64"):
            try:
                return int(v or 0)
            except (TypeError, ValueError):
                self.err(f"{name}: expected an integer, got {v!r}")
        if cat in ("f32", "f64"):
            return float(v or 0)
        if cat == "list":
            items = op["item"]
            if len(items) == 1:
                return [self.value(items[0], x, name) for x in (v or [])]
            names = field_names(items)
            return [{n: self.value(io, (x or {}).get(n), name) for io, n in zip(items, names)}
                    for x in (v or [])]
        if cat == "embed":
            _, m = field_names_for_ops(op["ops"])
            flat = field_ops_from(op["ops"], m)
            v = v or {}
            for kk in v:
                if kk not in flat:
                    self.err(f"{name}: unknown field {kk!r}")
            return {kk: self.value(o2, v.get(kk), f"{name}.{kk}") for kk, o2 in flat.items()}
        if cat == "matrix":
            if v is None:
                self.err(f"{name}: a matrix value {{cols, rows, values}} is required")
            return {"cols": int(v["cols"]), "rows": int(v["rows"]), "values": list(v["values"])}
        if cat == "parcel":
            return Prim(-1, v["$parcel"]) if v else None
        if cat == "parcel_pair":
            return v["$parcel_pair"] if v else [0]
        if cat == "objarr":
            return [self.generic(x, name) for x in (v or [])]
        return self.generic(v, name)

    def generic(self, v, name):
        if v is None or isinstance(v, (bool, int, float, str)):
            return v
        if isinstance(v, list):
            return [self.generic(x, name) for x in v]
        if not isinstance(v, dict):
            self.err(f"{name}: cannot interpret {v!r}")
        if "$block" in v:
            return self.link(v["$block"], name)
        if "$expr" in v:
            return X.parse(v["$expr"], self.version)
        if "$parcel" in v:
            return Prim(-1, v["$parcel"])
        if "$prim" in v:
            tid = PRIM_BY_NAME.get(v["$prim"])
            if tid is None:
                self.err(f"{name}: unknown primitive type {v['$prim']!r}")
            val = v.get("value")
            if SCHEMAS[tid]["kind"] == "array":
                val = [self.generic(x, name) for x in val]
            return Prim(tid, val)
        if "$type" in v:
            tid = BY_DISPLAY.get(v["$type"])
            if tid is None:
                self.err(f"{name}: unknown type {v['$type']!r}")
            o = Obj(tid)
            if SCHEMAS[tid]["kind"] == "object":
                ops = field_ops(tid, self.version)
                for kk, x in v.items():
                    if kk == "$type":
                        continue
                    if kk not in ops:
                        self.err(f"{name}: {v['$type']} has no field {kk!r}")
                    if category(ops[kk]) == "expr":
                        o[kk] = self.generic(x, name) if isinstance(x, dict) else (
                            X.parse(x[1:], self.version) if isinstance(x, str) and x.startswith("=") else self.generic(x, name))
                    else:
                        o[kk] = self.value(ops[kk], x, f"{name}.{kk}")
            return o
        self.err(f"{name}: cannot interpret mapping {v!r} (to write an expression, use a string starting with '=')")

    # -- automatic placement -------------------------------------------------------
    def _links_of(self, o):
        out = []
        for key, v in o.items():
            if isinstance(v, Obj) and is_statement(v.type_id):
                out.append(v)
            elif isinstance(v, list):
                out += [x for x in v if isinstance(x, Obj) and is_statement(x.type_id)]
        return out

    def _layout(self, entries):
        objs = [o for _, o, _ in entries]
        placed = [(o["x"], o["y"]) for o in objs if "x" in o]
        if len(placed) == len(objs):
            return

        def free(x, y):
            return all(abs(x - px) >= 9 or abs(y - py) >= 6 for px, py in placed)

        starts = [o for o in objs if DISPLAY[o.type_id] == "FlowBeginning"] or objs[:1]
        parent, order, seen = {}, [], set()
        queue = list(starts)
        while queue or len(seen) < len(objs):
            if not queue:
                queue.append(next(o for o in objs if id(o) not in seen))
            o = queue.pop(0)
            if id(o) in seen:
                continue
            seen.add(id(o))
            order.append(o)
            for t in self._links_of(o):
                if id(t) not in seen:
                    parent.setdefault(id(t), o)
                    queue.append(t)
        for o in order:
            if "x" in o:
                continue
            p = parent.get(id(o))
            if p is not None and "x" in p:
                x, y = p["x"], p["y"] + self.LINK_STEP_Y
            else:
                x = (max((px for px, _ in placed), default=-self.COL_STEP_X - 2) + self.COL_STEP_X + 2) if placed else 0
                y = 0
            while not free(x, y):
                x += self.COL_STEP_X
            o["x"], o["y"] = x, y
            placed.append((x, y))

    # -- flow-level checks -------------------------------------------------------------
    def _checks(self, entries):
        objs = [o for _, o, _ in entries]
        if not objs:
            self.warn("the flow has no blocks", k=None)
            return
        line_of = {id(o): (k, f"{b.get('id')} ({DISPLAY[o.type_id]})") for k, o, b in entries}
        starts = [o for o in objs if DISPLAY[o.type_id] == "FlowBeginning"]
        if not starts:
            self.warn("the flow has no FlowBeginning block, so it can never start", k=None)
        reach, queue = set(), list(starts)
        while queue:
            o = queue.pop()
            if id(o) in reach:
                continue
            reach.add(id(o))
            queue += self._links_of(o)
        for o in objs:
            if starts and id(o) not in reach:
                k, disp = line_of[id(o)]
                self.warn("block is not reachable from any FlowBeginning (no arrow leads to it)", k=k, block=disp)
        # variables read but never written
        written, read = set(), {}
        for k, o, b in entries:
            ops = field_ops(o.type_id, self.version)
            for key, v in o.items():
                if key not in ops:
                    continue
                cat = category(ops[key])
                if cat == "var" and isinstance(v, Obj):
                    written.add(next(iter(v.values())))
                elif cat == "varlist":
                    written.update(next(iter(x.values())) for x in v or [])
                else:
                    for name in _vars_in(v):
                        read.setdefault(name, (k, f"{b.get('id')} ({DISPLAY[o.type_id]})", key))
        for name, (k, disp, key) in read.items():
            if name not in written:
                self.warn(f"variable {name!r} is used but no block sets it", k=k, block=disp, field=key)


def _vars_in(v, acc=None, seen=None):
    acc = [] if acc is None else acc
    seen = set() if seen is None else seen
    if isinstance(v, Obj):
        if id(v) in seen or is_statement(v.type_id):
            return acc
        seen.add(id(v))
        if v.type_id == X.VAR:
            acc.append(next(iter(v.values())))
        for x in v.values():
            _vars_in(x, acc, seen)
    elif isinstance(v, (list, tuple)):
        for x in v:
            _vars_in(x, acc, seen)
    elif isinstance(v, dict):
        for x in v.values():
            _vars_in(x, acc, seen)
    return acc


def decompile(flow):
    d = Decompiler(flow)
    return d.run(), d.fallbacks


def compile_doc(doc, lines=None):
    """Strict helper: returns a Flow or raises DocError listing the errors."""
    c = Compiler(doc, lines)
    flow = c.run()
    if flow is None:
        raise DocError("; ".join(
            (f"line {p['line']}: " if p["line"] else "") + (f"block {p['block']}: " if p["block"] else "") + p["message"]
            for p in c.errors))
    return flow
