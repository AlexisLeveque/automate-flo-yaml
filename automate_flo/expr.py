"""Automate expression language: printer and parser.

  * printing  -> canonical text, as Automate displays expressions
  * lexing    -> mode stack: 0 expression, 1 "string", 2 {x;fmt;raw} args
  * parsing   -> Pratt parser, binding powers below (lower = tighter)
  * building  -> parse tree -> expression objects, without constant folding

Expression objects are codec.Obj instances, exactly as decoded from a .flo file,
so `parse(to_text(e))` reproduces the same bytes as `e` for anything the app's
own parser could have produced.
"""
import struct
import unicodedata

from .codec import SCHEMAS, Obj, Prim, eval_cond, _NAME_CACHE, field_names_for

# --- class ids (from the serializer registry) ------------------------------
BINLIT, HEXLIT, VAR, NULL, NUM, TEMPLATE, STR = 100, 101, 102, 103, 104, 105, 106
BIGDEC, BIGBIN, BIGHEX = 107, 108, 109
PAREN, TERNARY, SUBSCRIPT, ARRAY, DICT = 125, 120, 137, 132, 133
CONSTANTS = {"Infinity": 200, "NaN": 201, "Now": 202, "Pi": 203}
CONST_NAME = {v: k for k, v in CONSTANTS.items()}

BINARY = {  # id -> operator
    110: "+", 111: "&&", 112: "&", 114: "<<", 115: ">>", 116: ">>>", 117: "|",
    118: "^", 119: "++", 121: "/", 122: "=", 123: ">=", 124: ">", 127: "<=",
    128: "<", 129: "%", 130: "*", 135: "!=", 136: "||", 138: "-", 141: "//",
}
UNARY = {113: "~", 126: "#", 131: "-", 134: "!", 139: "+", 140: "++"}
BINARY_BY_OP = {v: k for k, v in BINARY.items()}
UNARY_BY_OP = {v: k for k, v in UNARY.items()}

# binding powers: lower binds tighter
INFIX_PREC = {
    "(": 1, "[": 1,
    "%": 3, "/": 3, "*": 3, "//": 3,
    "++": 4, "-": 4, "+": 4,
    "<<": 5, ">>": 5, ">>>": 5,
    ">": 6, ">=": 6, "<": 6, "<=": 6,
    "=": 7, "!=": 7,
    "&": 8, "^": 9, "|": 10, "&&": 11, "||": 12, "?": 13,
}
PREFIX_UNARY = {"++", "#", "-", "!", "+", "~"}

CONVERSION_TYPES = [
    "Boolean", "BooleanArray", "Byte", "ByteArray", "Char", "CharArray", "Double",
    "DoubleArray", "Float", "FloatArray", "Int", "IntArray", "IntList", "Long",
    "LongArray", "Short", "ShortArray", "String", "StringArray", "StringList",
    "CharSequence", "CharSequenceArray", "CharSequenceList", "Bundle", "BundleArray",
    "BundleList", "Uri", "UriArray", "UriList", "ComponentName", "ComponentNameArray",
    "ComponentNameList", "Intent", "IntentArray", "IntentList", "Rect", "Uuid",
]

FUNCTIONS = {s["function"]: tid for tid, s in SCHEMAS.items() if "function" in s}
EXPRESSION_IDS = (set(range(100, 146)) | set(range(200, 204)) | set(FUNCTIONS.values())) & set(SCHEMAS)


class ExprError(Exception):
    def __init__(self, msg, pos=None):
        super().__init__(msg if pos is None else f"{msg} (at character {pos + 1})")
        self.pos = pos


def is_expression(v):
    return isinstance(v, Obj) and v.type_id in EXPRESSION_IDS


# --- field helpers -----------------------------------------------------------

def active_fields(tid, version):
    """Names of the fields class `tid` serializes at `version`, in order."""
    names = field_names_for(tid)[1]
    out = []

    class _Ret(Exception):
        pass

    def walk(ops):
        for o in ops:
            op = o["op"]
            if op == "if":
                walk(o["then"] if eval_cond(o["cond"], version) else o["else"])
            elif op == "scope":
                try:
                    walk(o["ops"])
                except _Ret:
                    pass
            elif op == "return_if":
                if eval_cond(o["cond"], version):
                    raise _Ret
            else:
                out.append(names[id(o)])
    try:
        walk(SCHEMAS[tid].get("ops", []))
    except _Ret:
        pass
    return out


def make(tid, version, *values, **named):
    """Build an Obj of class `tid` with its active fields set positionally."""
    o = Obj(tid)
    for name in active_fields(tid, version):
        o[name] = None
    names = list(o.keys())
    for name, v in zip(names, values):
        o[name] = v
    for k, v in named.items():
        o[k] = v
    return o


def args_of(e):
    """Operands of an operator/function node, in field order."""
    return [v for k, v in e.items()]


# --- number formatting --------------------------------------------------------

def java_double_to_string(d):
    """Double.toString(d) for finite non-integral values."""
    r = repr(d)  # shortest round-trip digits, like modern Java
    if "e" in r or "E" in r:
        mant, exp = r.lower().split("e")
    else:
        mant, exp = r, "0"
    neg = mant.startswith("-")
    mant = mant.lstrip("-")
    if "." in mant:
        ip, fp = mant.split(".")
    else:
        ip, fp = mant, ""
    digits = (ip + fp).lstrip("0")
    # decimal exponent of first significant digit
    point = len(ip) + int(exp)
    lead_zeros = len(ip + fp) - len((ip + fp).lstrip("0"))
    point -= lead_zeros
    digits = digits.rstrip("0") or "0"
    a = abs(d)
    if 1e-3 <= a < 1e7:
        if point <= 0:
            s = "0." + "0" * (-point) + digits
        elif point >= len(digits):
            s = digits + "0" * (point - len(digits)) + ".0"
        else:
            s = digits[:point] + "." + digits[point:]
    else:
        s = digits[0] + "." + (digits[1:] or "0") + "E" + str(point - 1)
    return ("-" if neg else "") + s


def format_number(d):
    """Number formatting used for number literals."""
    if d == 0.0:
        return "0"
    if d != d:
        return "NaN"
    if d == float("inf"):
        return "Infinity"
    if d == float("-inf"):
        return "-Infinity"
    if -9.2e18 < d < 9.2e18 and float(int(d)) == d:
        return str(int(d))
    return java_double_to_string(d)


def bigint_value(p):
    neg, words = p.value[0], p.value[1:]
    v = 0
    for w in words:
        v = (v << 32) | (w & 0xFFFFFFFF)
    return -v if neg else v


def bigint_prim(v):
    neg = v < 0
    v = abs(v)
    words = []
    while v:
        w = v & 0xFFFFFFFF
        words.insert(0, w - (1 << 32) if w & 0x80000000 else w)
        v >>= 32
    return Prim(40, [neg] + words)


# --- printing --------------------------------------------------------------
# mode bits: 1 = raw text (no quotes), 2 = escape ';' and '}', 8 = no brackets

def escape_text(s, mode):
    out = []
    for c in s:
        o = ord(c)
        if c == "\f":
            out.append("\\f")
        elif c == "\r":
            out.append("\\r")
        elif c == "\b":
            out.append("\\b")
        elif c == "\t":
            out.append("\\t")
        elif c == "\n":
            out.append("\\n")
        elif c in '"\\{':
            out.append("\\" + c)
        elif c in ";}":
            out.append(("\\" if mode & 2 else "") + c)
        elif o < 0x20 or 0x80 <= o < 0xA0 or 0x2000 <= o < 0x2100 or 0xD800 <= o <= 0xDFFF:
            out.append("\\u%04x" % o)
        elif o > 0xFFFF:  # Java would see a surrogate pair
            hi, lo = divmod(o - 0x10000, 0x400)
            out.append("\\u%04x\\u%04x" % (0xD800 + hi, 0xDC00 + lo))
        else:
            out.append(c)
    return "".join(out)


def to_text(e, mode=0):
    if e is None:
        return ""
    if not isinstance(e, Obj):
        raise ExprError(f"not an expression: {e!r}")
    t = e.type_id
    a = args_of(e)
    if t == STR:
        s = escape_text(a[0] or "", mode)
        return s if mode & 1 else '"' + s + '"'
    if t in (NUM,):
        return format_number(a[0])
    if t == BINLIT:
        return "0b" + format(int(a[0]) & 0xFFFFFFFF, "b")
    if t == HEXLIT:
        return "0x" + format(int(a[0]) & 0xFFFFFFFF, "X")
    if t == BIGDEC:
        return str(bigint_value(a[0])) + "n"
    if t in (BIGBIN, BIGHEX):
        v = bigint_value(a[0])
        prefix = ("-" if v < 0 else "") + ("0b" if t == BIGBIN else "0x")
        return prefix + format(abs(v), "b" if t == BIGBIN else "X") + "n"
    if t == VAR:
        return a[0]
    if t == NULL:
        return "" if mode & 2 else "null"
    if t in CONST_NAME:
        return CONST_NAME[t]
    if t in BINARY:
        return f"{to_text(a[0], mode)} {BINARY[t]} {to_text(a[1], mode)}"
    if t in UNARY:
        return UNARY[t] + to_text(a[0], mode)
    if t == PAREN:
        return "(" + to_text(a[0], mode) + ")"
    if t == SUBSCRIPT:
        return f"{to_text(a[0], mode)}[{to_text(a[1], mode)}]"
    if t == TERNARY:
        return f"{to_text(a[0], mode)} ? {to_text(a[1], mode)} : {to_text(a[2], mode)}"
    if t == ARRAY:
        body = ", ".join(to_text(x, mode & ~8) for x in (a[0] or []))
        return body if mode & 8 else "[" + body + "]"
    if t == DICT:
        parts = []
        for ent in a[0] or []:
            k = to_text(ent["key"], mode & ~8)
            if ent["conv"] is not None and ent["conv"] >= 0:
                k += " as " + CONVERSION_TYPES[ent["conv"]]
            parts.append(k + ": " + to_text(ent["value"], mode & ~8))
        body = ", ".join(parts)
        return body if mode & 8 else "{" + body + "}"
    if t == TEMPLATE:
        tp = a[0]
        out = [] if mode & 1 else ['"']
        strings, exprs, flags = tp["strings"], tp["exprs"], tp["flags"]
        for k, ex in enumerate(exprs):
            out.append(escape_text(strings[k], mode))
            out.append("{")
            if ex is not None:
                flagged = (1 << (k % 8)) & flags[k // 8]
                out.append(to_text(ex, (mode | 1) if flagged else (mode & ~5)))
            out.append("}")
        out.append(escape_text(strings[-1], mode))
        if not mode & 1:
            out.append('"')
        return "".join(out)
    if t in FUNCTION_NAME:
        args = a[0] if FUNC_ARITY.get(t) is None and isinstance(a[0], list) else a
        name = FUNCTION_NAME[t]
        if mode & 1:  # {value;fn;raw;args} form inside a template
            s = to_text(args[0], 0) + ";" + name
            for x in args[1:]:
                if x is not None:
                    s += ";" + to_text(x, mode | 2)
            return s
        return name + "(" + ", ".join(to_text(x, 0) for x in args if x is not None) + ")"
    raise ExprError(f"cannot print {e.type_name}")


FUNCTION_NAME = {tid: name for name, tid in FUNCTIONS.items()}
FUNC_ARITY = {tid: (None if SCHEMAS[tid].get("arity") == "variadic" else SCHEMAS[tid].get("arity"))
              for tid in FUNCTION_NAME}


# --- lexer -----------------------------------------------------------------------

def _id_start(c):
    cat = unicodedata.category(c)
    return cat in ("Lu", "Ll", "Lt", "Lm", "Lo", "Nl")


def _id_part(c):
    cat = unicodedata.category(c)
    return (cat in ("Lu", "Ll", "Lt", "Lm", "Lo", "Nl", "Mn", "Mc", "Nd", "Pc")
            or (cat == "Cf") or c in "\x00\x01\x02\x03\x04\x05\x06\x07\x08\x0e\x0f"
            "\x10\x11\x12\x13\x14\x15\x16\x17\x18\x19\x1a\x1b\x7f")


class Token:
    __slots__ = ("type", "text", "start", "end")

    def __init__(self, type_, start, end, text=None):
        self.type, self.start, self.end, self.text = type_, start, end, text

    def __repr__(self):
        return f"Token({self.type}, {self.text!r})"


OPERATOR_CHARS = {
    "[": "[", "]": "]", "%": "%", "^": "^", "#": "#", "(": "(", ")": ")", ",": ",",
    ":": ":", ";": ";", "?": "?", "{": "{", "}": "}", "~": "~",
    "\u00d7": "*", "\u00f7": "/", "\u2212": "-", "*": "*",
}


class Lexer:
    def __init__(self, text):
        self.s = text
        self.i = 0
        self.mode = 0
        self.mode_start = 0
        self.stack = []

    def ch(self, k=0):
        j = self.i + k
        return self.s[j] if j < len(self.s) else None

    def push(self, mode):
        self.stack.append((self.mode, self.mode_start))
        self.mode, self.mode_start = mode, self.i

    def pop(self):
        if not self.stack:
            raise ExprError("unbalanced '}'", self.i)
        self.mode, self.mode_start = self.stack.pop()

    def escape(self):
        # at backslash; returns the escaped char and advances past it
        self.i += 1
        c = self.ch()
        if c is None:
            raise ExprError("unterminated text literal", self.mode_start)
        self.i += 1
        simple = {"b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t"}
        if c in simple:
            return simple[c]
        if c == "u":
            h = self.s[self.i:self.i + 4]
            if len(h) != 4 or any(x not in "0123456789abcdefABCDEF" for x in h):
                raise ExprError("illegal unicode escape", self.i - 2)
            self.i += 4
            return chr(int(h, 16))
        return c

    def next(self):
        if self.mode == 1:
            return self._string()
        if self.mode == 2:
            return self._raw()
        return self._expr()

    def _string(self):
        start = self.i
        sb = []
        while True:
            c = self.ch()
            if c is None:
                raise ExprError("unterminated text literal", self.mode_start)
            if c == '"':
                self.pop()
                self.i += 1
                return Token("STR", start, self.i, "".join(sb))
            if c == "\\":
                sb.append(self.escape())
                continue
            if c == "{":
                self.push(0)
                self.i += 1
                return Token("TPL", start, self.i - 1, "".join(sb))
            sb.append(c)
            self.i += 1

    def _raw(self):
        start = self.i
        sb = []
        while True:
            c = self.ch()
            if c is None:
                raise ExprError("unterminated string interpolation", self.mode_start)
            if c == ";":
                self.i += 1
                return Token("RAW", start, self.i - 1, "".join(sb))
            if c == "\\":
                sb.append(self.escape())
                continue
            if c == "}":
                self.pop()
                self.i += 1
                return Token("RAW", start, self.i - 1, "".join(sb))
            sb.append(c)
            self.i += 1

    def _expr(self):
        s = self.s
        while self.ch() is not None and self.ch() in " \t\n\f\r":
            self.i += 1
        start = self.i
        c = self.ch()
        if c is None:
            return Token("EOF", start, start)
        if c == '"':
            self.push(1)
            self.i += 1
            return self._string()
        two = s[self.i:self.i + 2]
        three = s[self.i:self.i + 3]
        for op in (">>>",):
            if three == op:
                self.i += 3
                return Token(op, start, self.i)
        for op in ("&&", "||", "!=", "<<", "<=", ">>", ">=", "++", "//", "=="):
            if two == op:
                self.i += 2
                return Token("=" if op == "==" else op, start, self.i)
        if c in "&|!<>+-/=":
            self.i += 1
            return Token(c, start, self.i)
        if c in OPERATOR_CHARS:
            self.i += 1
            return Token(OPERATOR_CHARS[c], start, self.i)
        if c.isdigit() and c.isascii():
            return self._number()
        if _id_start(c):
            self.i += 1
            while self.ch() is not None and _id_part(self.ch()):
                self.i += 1
            word = s[start:self.i]
            if word in ("as", "null"):
                return Token(word, start, self.i)
            return Token("IDENT", start, self.i, word)
        raise ExprError(f"illegal character {c!r}", start)

    def _number(self):
        s = self.s
        start = self.i
        if s[self.i] == "0" and self.ch(1) in ("x", "X", "b", "B"):
            hexa = self.ch(1) in "xX"
            digits = "0123456789abcdefABCDEF" if hexa else "01"
            self.i += 2
            d0 = self.i
            while self.ch() is not None and self.ch() in digits:
                self.i += 1
            if self.i == d0:
                raise ExprError("illegal %s literal" % ("hex" if hexa else "binary"), start)
            text = s[d0:self.i]
            if self.ch() in ("n", "N"):
                self.i += 1
                return Token("BIGHEX" if hexa else "BIGBIN", start, self.i, text)
            return Token("HEX" if hexa else "BIN", start, self.i, text)
        while self.ch() is not None and self.ch().isdigit() and self.ch().isascii():
            self.i += 1
        if self.ch() == ".":
            self.i += 1
            if not (self.ch() or "").isdigit():
                raise ExprError("illegal numeric literal", start)
            while (self.ch() or "").isdigit():
                self.i += 1
            if self.ch() in ("e", "E"):
                self.i += 1
                if self.ch() in ("+", "-"):
                    self.i += 1
                if not (self.ch() or "").isdigit():
                    raise ExprError("illegal numeric literal", start)
                while (self.ch() or "").isdigit():
                    self.i += 1
        elif self.ch() in ("n", "N"):
            self.i += 1
            return Token("BIGNUM", start, self.i, s[start:self.i - 1])
        return Token("NUM", start, self.i, s[start:self.i])


# --- parser ----------------------------------------------------------------------

class Parser:
    def __init__(self, text, version):
        self.lex = Lexer(text)
        self.version = version
        self.tok = self.lex.next()

    def advance(self):
        if self.tok.type != "EOF":
            self.tok = self.lex.next()

    def expect(self, type_):
        t = self.tok
        if t.type != type_:
            raise ExprError(f"expected {type_!r} but found {t.text if t.text is not None else t.type!r}", t.start)
        self.advance()
        return t

    def accept(self, type_):
        if self.tok.type == type_:
            self.advance()
            return True
        return False

    def parse(self):
        e = self.expr(10 ** 9)
        if self.tok.type != "EOF":
            raise ExprError(f"unexpected {self.tok.text or self.tok.type!r}", self.tok.start)
        return e

    # Pratt core
    def expr(self, rbp):
        left = self.prefix()
        while True:
            t = self.tok.type
            prec = INFIX_PREC.get(t)
            if prec is None or prec >= rbp:
                return left
            left = self.infix(left)

    def prefix(self):
        t = self.tok
        v = self.version
        if t.type == "NUM":
            self.advance()
            return make(NUM, v, float(t.text))
        if t.type in ("BIN", "HEX"):
            self.advance()
            n = int(t.text, 2 if t.type == "BIN" else 16) & 0xFFFFFFFF
            n = n - (1 << 32) if n & 0x80000000 else n
            return make(BINLIT if t.type == "BIN" else HEXLIT, v, float(n))
        if t.type in ("BIGNUM", "BIGBIN", "BIGHEX"):
            self.advance()
            radix = {"BIGNUM": 10, "BIGBIN": 2, "BIGHEX": 16}[t.type]
            tid = {"BIGNUM": BIGDEC, "BIGBIN": BIGBIN, "BIGHEX": BIGHEX}[t.type]
            return make(tid, v, bigint_prim(int(t.text, radix)))
        if t.type == "IDENT":
            self.advance()
            if t.text in CONSTANTS:
                return Obj(CONSTANTS[t.text])
            return make(VAR, v, t.text)
        if t.type == "STR":
            self.advance()
            return make(STR, v, t.text)
        if t.type == "null":
            self.advance()
            return Obj(NULL)
        if t.type == "TPL":
            return self.template()
        if t.type == "[":
            self.advance()
            items = []
            if not self.accept("]"):
                while True:
                    items.append(self.expr(14))
                    if not self.accept(","):
                        break
                self.expect("]")
            return make(ARRAY, v, items)
        if t.type == "{":
            self.advance()
            entries = []
            if not self.accept("}"):
                while True:
                    key = self.expr(14)
                    conv = -1
                    if self.accept("as"):
                        tn = self.expect("IDENT")
                        if tn.text not in CONVERSION_TYPES:
                            raise ExprError(f"illegal conversion type {tn.text!r}", tn.start)
                        conv = CONVERSION_TYPES.index(tn.text)
                    self.expect(":")
                    entries.append({"key": key, "value": self.expr(14), "conv": conv})
                    if not self.accept(","):
                        break
                self.expect("}")
            return make(DICT, v, entries)
        if t.type == "(":
            self.advance()
            inner = self.expr(10 ** 9)
            self.expect(")")
            return make(PAREN, v, inner)
        if t.type in PREFIX_UNARY:
            self.advance()
            return make(UNARY_BY_OP[t.type], v, self.expr(2))
        if t.type == "EOF":
            raise ExprError("unexpected end of expression", t.start)
        raise ExprError(f"unexpected {t.text or t.type!r}", t.start)

    def infix(self, left):
        t = self.tok
        v = self.version
        if t.type == "(":
            self.advance()
            args = []
            if not self.accept(")"):
                while True:
                    args.append(self.expr(14))
                    if not self.accept(","):
                        break
                self.expect(")")
            return self.call(left, args, t)
        if t.type == "[":
            self.advance()
            idx = self.expr(10 ** 9)
            self.expect("]")
            return make(SUBSCRIPT, v, left, idx)
        if t.type == "?":
            self.advance()
            mid = self.expr(10 ** 9)
            self.expect(":")
            return make(TERNARY, v, left, mid, self.expr(10 ** 9))
        prec = INFIX_PREC[t.type]
        self.advance()
        return make(BINARY_BY_OP[t.type], v, left, self.expr(prec))

    def call(self, callee, args, tok):
        if not (isinstance(callee, Obj) and callee.type_id == VAR):
            raise ExprError("not a function", tok.start)
        name = callee[next(iter(callee))]
        tid = FUNCTIONS.get(name)
        if tid is None:
            import difflib
            close = difflib.get_close_matches(name, list(FUNCTIONS), n=3, cutoff=0.6)
            raise ExprError(f"unknown function {name!r}" + (f" (did you mean {', '.join(close)}?)" if close else ""), tok.start)
        arity = FUNC_ARITY[tid]
        if arity is None:
            nmax = None
        else:
            nmax = min(arity, len(active_fields(tid, self.version)))
        nmin = SCHEMAS[tid].get("min_args", nmax)
        if nmax is not None and len(args) > nmax:
            raise ExprError(f"{name}() takes at most {nmax} argument(s), got {len(args)}", tok.start)
        if nmin is not None and len(args) < nmin:
            raise ExprError(f"{name}() needs at least {nmin} argument(s), got {len(args)}", tok.start)
        if arity is None:
            return make(tid, self.version, args)
        return make(tid, self.version, *args)

    def template(self):
        v = self.version
        strings, exprs, flags = [], [], []
        while True:
            seg = self.expect("TPL")
            strings.append(seg.text)
            k = len(exprs)
            if k % 8 == 0:
                flags.append(0)
            if self.tok.type == "}":
                self.lex.pop()
                self.advance()
                exprs.append(None)
            else:
                e = self.expr(14)
                if self.tok.type == ";":
                    self.lex.mode = 2
                    self.advance()
                    fn = self.expect("RAW")
                    tid = FUNCTIONS.get(fn.text)
                    if tid is None:
                        raise ExprError(f"unknown function {fn.text!r}", fn.start)
                    args = [e]
                    while self.tok.type == "RAW":
                        raw = self.tok.text
                        self.advance()
                        args.append(Obj(NULL) if raw == "" else make(STR, v, raw))
                    if FUNC_ARITY[tid] is None:
                        e = make(tid, v, args)
                    else:
                        e = make(tid, v, *args)
                    flags[k // 8] |= 1 << (k % 8)
                else:
                    self.lex.pop()
                    self.expect("}")
                exprs.append(e)
            if self.tok.type != "TPL":
                break
        last = self.expect("STR")
        strings.append(last.text)
        return make(TEMPLATE, v, {"strings": strings, "exprs": exprs, "flags": flags})


def parse(text, version=115):
    return Parser(text, version).parse()
