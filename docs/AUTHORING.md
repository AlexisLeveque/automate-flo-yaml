# Writing Automate flows in YAML

This guide is everything you need to write a valid flow by hand — for people and for LLMs.
Workflow:

1. Start from an existing flow (`POST /api/decompile` or `./flo decompile my.flo`) or from
   scratch (`./flo new`).
2. Edit the YAML. Look up blocks in [BLOCKS.md](BLOCKS.md) (or `GET /api/blocks?q=battery`,
   `GET /api/blocks/BatteryLevel`) and functions in [FUNCTIONS.md](FUNCTIONS.md).
3. Validate (`POST /api/validate` or `./flo validate my.yaml`) and fix every error.
   Warnings are worth reading too.
4. Compile (`POST /api/compile` or `./flo compile my.yaml`) and import the `.flo` in
   Automate (it is added as a new flow).

The HTTP API is described in [API.md](API.md).

## 1. Document structure

```yaml
flow:
  format: 115        # optional, default 115 (Automate 1.54)
blocks:              # the blocks, in any order
- id: start          # a unique number or label
  block: FlowBeginning
  onComplete: greet  # arrow to the block with id "greet"
- id: greet
  block: ToastShow
  message: Hello!
```

* `id` — unique per flow. Use readable **labels** (`start`, `check_battery`) or numbers.
  Labels are turned into numbers when compiling (flows converted from `.flo` show numbers).
* `block` — the block type, e.g. `Delay`, `HttpRequest`. All types: [BLOCKS.md](BLOCKS.md).
* `at: [x, y]` — position on the canvas. **Optional**: blocks without it are placed
  automatically below the block whose arrow leads to them.
* every other key is a **field** of that block. Unknown fields are errors, so typos are caught.
  Fields you leave out keep their default (empty / not set).

Every flow needs a `FlowBeginning`: it is where execution starts. A flow can have several.

## 2. How a flow runs

A flow is a graph of blocks. A running instance of it is a **fiber**: it starts at a
`FlowBeginning` and steps from block to block along the arrows. An *action* block does
something and continues on its single arrow; a *decision* block checks something and continues
on the YES or NO arrow. Blocks that wait (for a time, an event, a change) pause the fiber until
it happens. `Fork` starts a second fiber that runs in parallel; a fiber ends when it reaches a
block with no outgoing arrow (or a `FlowStop`). Official explanation:
[flows and fibers](https://llamalab.com/automate/doc/flow.html).

## 3. Arrows (connectors)

Blocks are linked by arrows stored in fields that name the next block:

| field | used by | meaning |
|---|---|---|
| `onComplete` | action blocks | *OK* — continue here when done |
| `onPositive` | decision blocks | *YES* — condition true / event happened |
| `onNegative` | decision blocks | *NO* — condition false / timed out |
| `onChildFiber` | Fork | *NEW* — where the new parallel fiber starts |
| `onEachElement` | ForEach | *EACH* — loop body (arrow back to the ForEach to loop) |
| `onFailure` | FailureCatch | where to go when a following block fails |

A missing arrow means the fiber stops there. Loops are just arrows pointing back to an earlier
block. Decision blocks with a *Proceed* option (`continuity`) can either check immediately or
**wait** for a change — that is how event-driven flows are built.

## 4. Field values

The kind of each field is listed in the block reference. In YAML:

| kind | write | example |
|---|---|---|
| arrow | id/label of the next block | `onComplete: notify` |
| text | plain string | `method: POST` |
| number | plain number | `duration: 3600` |
| on/off | `true` / `false` (stored as 1 / 0) | `wakeup: true` |
| choice | stored value **or** its title | `continuity: Exact` or `continuity: 1` |
| flags | sum of flag values (expression) | `weekdays: '=0x2 \| 0x4'` |
| expression | string starting with `=` | `bodyPart: '=jsonEncode({"n": count})'` |
| output variable | bare variable name | `varResponseBody: resp` |

Rules of thumb:

* **Quote expressions with single quotes.** YAML breaks on `: `, `{`, `#`, `[` otherwise.
  `message: '="Hi {name}"'`
* Text literal vs expression: `url: https://x.io` is the literal text; `url: '=base ++ "/x"'`
  computes it. A literal text that starts with `=` must be written as an expression:
  `'="=not a formula"'`.
* Durations are in **seconds**, times are **seconds since 1970** (`Now` is the current time),
  times of day are seconds since midnight (8:30 → `30600`).
* Output variables (fields named `var…`, and `variable`) receive values from the block. A
  variable must be set by some block before an expression reads it — the validator warns
  otherwise.

## 5. Expressions in 2 minutes

Full details: [EXPRESSIONS.md](EXPRESSIONS.md).

```text
numbers      42  3.5  0xFF  0b101
text         "hello"  "line\nbreak"  "with {expression} inside"
format       "{Now;dateFormat;yyyy-MM-dd HH:mm}"   (value;function;arguments inside a text)
arrays       [1, 2, 3]     list[0]     #list (length)
dictionaries {"a": 1, "b": x}     dict["a"]
constants    Now  Pi  null
operators    + - * / // %     ++ (concatenate text)     = != < <= > >=     && || !
conditional  battery < 20 ? "low" : "ok"
functions    jsonEncode(x)  jsonDecode(s)  dateFormat(Now, "HH:mm")  matches(s, "re")
             split(s, ",")  join(list, ";")  substr(s, 0, 5)  round(x)  length via #x
```

Pitfalls: equality is `=` (`==` is accepted too); text concatenation is `++` (`+` adds numbers);
there are no booleans (comparisons give 1 or 0; `null`, `0`, `""` and empty containers are false).

## 6. Common blocks

| block | what it does | key fields |
|---|---|---|
| FlowBeginning | start of the flow | `onComplete` |
| Delay | wait N seconds | `duration`, `continuity` (Exact/Inexact) |
| TimeAwait | wait until a time of day / weekday | `timeOfDay`, `weekdays` |
| ExpressionDecision | if/else on an expression | `expression`, `onPositive`, `onNegative` |
| VariableAssign | set a variable | `value`, `variable` |
| ForEach | loop over an array/dictionary | `container`, `varEntryValue`, `onEachElement` |
| ToastShow | short on-screen message | `message` |
| NotificationShow | status-bar notification | `title`, `message` |
| DialogMessage / DialogInput / DialogChoice | ask the user | `title`, `message`, output vars |
| HttpRequest | call a web API | `url`, `method`, `contentType`, `bodyPart`, `saveResponse`, `varResponseBody` |
| FileRead / FileWrite / FileExists | files on storage | `sourceFile`/`targetFile`, `content`, `append` |
| LogAppend | write to the flow log | `message` |
| BatteryLevel | battery level check / wait | `minLevel`, `maxLevel`, `varLevel` |
| Fork | run a parallel fiber | `onChildFiber` |
| FailureCatch | try/catch for following blocks | `onFailure` |
| FlowStop | stop the flow | — |

Look up any block's exact fields and choices before using it:
`GET /api/blocks/HttpRequest` or `./flo doc HttpRequest`. Each block entry links to LlamaLab's
official description of what the block does and how its fields behave.

## 7. A complete example

Notify when the battery drops below 20 %, then wait until it charges above 80 % and start over.

```yaml
flow:
  format: 115
blocks:
- id: start
  block: FlowBeginning
  onComplete: wait_low
- id: wait_low
  block: BatteryLevel
  continuity: When changed     # wait until the level is in range
  minLevel: 0
  maxLevel: 19
  varLevel: level
  onPositive: notify
- id: notify
  block: NotificationShow
  title: Battery low
  message: '="Battery at {level}%, plug in the charger"'
  onPositive: wait_full
- id: wait_full
  block: BatteryLevel
  continuity: When changed
  minLevel: 80
  maxLevel: 100
  onPositive: wait_low
```

## 8. Validation messages

The validator reports **all** problems with the YAML line number:

```
my.yaml:4: error: block start (FlowBeginning) onComplete: no block with id 'wiat'
my.yaml:13: error: block post (HttpRequest) timout: unknown field 'timout' for HttpRequest; valid fields: ...
my.yaml:12: error: block post (HttpRequest) bodyPart: expression error: expected '}' but found ')' (at character 27)
my.yaml:11: warning: block post (HttpRequest) method: 'FETCH' is not one of the allowed values: DELETE, GET, ...
my.yaml:8: warning: block post (HttpRequest): block is not reachable from any FlowBeginning
my.yaml:17: warning: block orphan (ToastShow) message: variable 'nobody' is used but no block sets it
```

Errors must be fixed before compiling. Warnings do not block compiling but usually point at a
real mistake (a missing arrow, a typo in a variable name, a value outside a choice list).
