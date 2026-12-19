# The `.flo` file format (Automate 1.54, format 115)

A `.flo` file is a binary object graph: a small header, then the flow's blocks as tagged
objects whose fields reference each other. Field layouts per object type are in
[`automate_flo/schemas.json`](automate_flo/schemas.json); the codec is
[`automate_flo/codec.py`](automate_flo/codec.py).

## Primitive encodings

| name | encoding |
|---|---|
| `uvar` | unsigned LEB128 varint |
| `zint`, `zlong` | zigzag-encoded LEB128 (32 / 64 bit) |
| `utf` | `uvar` byte length + modified UTF-8 (format < 35: 16-bit big-endian length) |
| `i16`, `i32`, `i64`, `f32`, `f64` | big-endian |
| `bool`, `u8` | one byte |

## File layout

```
i32   magic 0x4C41466C ("LAFl")
u16   format version (115 for Automate 1.54; older versions remain readable)
zlong next free block id   (raised to max id + 1 only when it is below the highest id)
uvar  number of blocks
object * count             (the top-level block list, in order)
```

## Objects

```
zint tag
  0      null
  < 0    back-reference to the (-tag)-th object written in this file (1-based)
  > 0    a new object of type `tag`, followed by its fields
```

* Every non-null object gets the next number when it is first written (pre-order), including
  boxed numbers, texts and singletons.
* Two values are the same object — and therefore written as a back-reference — when:
  small integers (-128…127), booleans, singletons (`null`, `Now`, `Pi`, `NaN`, `Infinity`),
  variables with the same name, and blocks with the same identity.
* Blocks are written depth-first: an arrow to a block that has not been written yet writes that
  block inline; its later appearances (including its own entry in the top-level list) are
  back-references. Re-encoding the top-level list in the same order therefore reproduces the
  same bytes.
* Field layouts depend on the format version: newer formats add fields, a few drop or reshape
  old ones. `schemas.json` encodes this with `if` operations on the version.

## Type ids

| ids | types |
|---|---|
| 1–41 | primitives and arrays (Boolean, Integer, Double, String, arrays, ArrayValue, DictionaryValue, matrices, BigIntValue) |
| 100–141 | expression nodes: literals, variable, operators, parentheses, conditional, array/dictionary literal, text template, index |
| 200–203 | constants `Infinity`, `NaN`, `Now`, `Pi` |
| 300–402 | functions (103 of them, e.g. `jsonEncode`) |
| 1000–1430 | blocks |

Every block starts with `zlong id`, `zint x`, `zint y` (canvas position), followed by its
arrows (other blocks, or null) and its fields (expressions, variables, options).

### Expression nodes

100 binary literal · 101 hex literal · 102 variable · 103 `null` · 104 number · 105 text
template (`n` text parts, `n-1` expressions, flag bytes marking `{value;function;args}` parts) ·
106 text · 107–109 big-integer literals (inline signed word count + 32-bit words) · 110 `+` ·
111 `&&` · 112 `&` · 113 `~` · 114 `<<` · 115 `>>` · 116 `>>>` · 117 `|` · 118 `^` · 119 `++` ·
120 `?:` · 121 `/` · 122 `=` · 123 `>=` · 124 `>` · 125 `( )` · 126 `#` · 127 `<=` · 128 `<` ·
129 `%` · 130 `*` · 131 unary `-` · 132 `[...]` · 133 `{k as Type: v}` · 134 `!` · 135 `!=` ·
136 `||` · 137 `a[i]` · 138 `-` · 139 unary `+` · 140 unary `++` · 141 `//`

Parentheses are kept as nodes and nothing is constant-folded (`-5` is negate(5)), so an
expression's text form parses back to exactly the same tree.

### Expression grammar

Binding powers, tightest first: call/index 1 · prefix `- + ! ~ # ++` 2 · `* / // %` 3 ·
`+ - ++` 4 · shifts 5 · comparisons 6 · `= !=` 7 · `&` 8 · `^` 9 · `|` 10 · `&&` 11 · `||` 12 ·
`?:` 13. Binary operators are left-associative. Text literals use `"…"` with `\b \f \n \r \t
\uXXXX` escapes; `{` opens an embedded expression (escape it as `\{`).
