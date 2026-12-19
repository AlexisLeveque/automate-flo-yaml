# Expressions

## Quick syntax

| kind | examples |
|---|---|
| number | `42`, `3.5`, `0x1F`, `0b101`, `12345678901234567890n` (big integer) |
| text | `"hello"`, escapes `\n \t \" \\ \{ \uXXXX` |
| text with embedded expressions | `"Steps: {steps}"`, format call `"{Now;dateFormat;HH:mm}"` |
| null | `null` |
| constants | `Now` (current time, seconds), `Pi`, `NaN`, `Infinity` |
| variable | `steps`, `resp` (set by blocks' output variable fields) |
| array | `[1, 2, "three"]`, index `list[0]`, length `#list` |
| dictionary | `{"key": value, "n" as Int: 3}`, lookup `dict["key"]` |
| function call | `jsonEncode(x)`, `matches(text, "a.*")` — see FUNCTIONS.md |
| conditional | `cond ? a : b` |

Operators, tightest first (all binary operators are left-associative):

| precedence | operators |
|---|---|
| 1 | call `f(...)`, index `a[i]` |
| 2 | prefix `-x` `+x` `!x` `~x` `#x` (length) `++x` (to text) |
| 3 | `*` `/` `//` (integer division) `%` |
| 4 | `+` `-` `++` (text concatenation) |
| 5 | `<<` `>>` `>>>` |
| 6 | `<` `<=` `>` `>=` |
| 7 | `=` (equals; `==` also accepted) `!=` |
| 8 | `&` · 9 `^` · 10 `\|` (bitwise) |
| 11 | `&&` · 12 `\|\|` |
| 13 | `? :` |

In YAML, write an expression as a string that starts with `=` and wrap it in single quotes:
`message: '="Battery at {level}%"'`. A plain string (`message: Hello`) is a text literal and a
plain number (`duration: 60`) is a number literal.

## Values

Automate values are one of: **number** (double precision), **text**, **array**, **dictionary**
(text keys), or **null**. There is no separate boolean type: comparisons and `!`, `&&`, `||`
produce `1` or `0`, and conditions treat `null`, `0` and empty text as false.

* Times are numbers of seconds since 1970-01-01 UTC (`Now`); durations are seconds.
* Arrays and dictionaries are written as literals (`[1, 2]`, `{"k": v}`), indexed with `[]`,
  and measured with `#`.
* `{"key" as Type: value}` attaches a conversion type to a dictionary entry; it matters when the
  dictionary is passed to Android (intent extras, JSON booleans). Types: Boolean, BooleanArray,
  Byte, ByteArray, Char, CharArray, Double, DoubleArray, Float, FloatArray, Int, IntArray, IntList,
  Long, LongArray, Short, ShortArray, String, StringArray, StringList, CharSequence,
  CharSequenceArray, CharSequenceList, Bundle, BundleArray, BundleList, Uri, UriArray, UriList,
  ComponentName, ComponentNameArray, ComponentNameList, Intent, IntentArray, IntentList, Rect, Uuid.

## Variables

* A variable gets its value from a block field that names it (fields called `var…`, or
  `variable` in VariableAssign); expressions then read it by name.
* Each running instance of a flow (a *fiber*) has its own variables.
* Names are identifiers: letters, digits and `_`, not starting with a digit or `_`.
* Reading a variable that was never set gives `null`; the validator warns when no block sets a
  variable that an expression reads.

## Official manual

LlamaLab's own explanations (more detail, examples):
[expressions](https://llamalab.com/automate/doc/expression.html) ·
[values](https://llamalab.com/automate/doc/value.html) ·
[variables](https://llamalab.com/automate/doc/variable.html) ·
[unit conversion](https://llamalab.com/automate/doc/unit_conversion.html)
