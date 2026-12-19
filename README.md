# automate_flo — edit Automate flows as text

Turn [Automate](https://llamalab.com/automate/) (LlamaLab, Android) `.flo` flow files into
readable YAML, validate YAML flows, and compile them back into `.flo` files you can import on
the phone. Usable by people (website, CLI) and by LLMs (HTTP API + docs written for them).

* **Byte-exact**: `.flo` → YAML → `.flo` reproduces the original file bit for bit; editing a
  value in YAML gives exactly the file the app itself writes.
* **Complete**: all 419 blocks and 104 functions of Automate 1.54 (flow format 115): field
  names, kinds, choices and defaults, each linked to LlamaLab's official description.
* **Helpful validation**: every error and warning at once, with YAML line numbers.

## Quick start

```bash
uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt   # once
./flo serve                     # website + API on http://127.0.0.1:8765
```

Open http://127.0.0.1:8765: drop a `.flo` file, edit the YAML (validated as you type, errors
link to their line), look up blocks in the sidebar and insert templates, download the `.flo`.
Switch to **Preview** to see the flow drawn as blocks and arrows on its own grid (read-only:
pan, zoom, click a block for its fields, links and problems, double-click to jump to its YAML).
The drawing comes from `POST /api/preview`, which returns the flow as nodes and edges.

## The three operations

| | website / API | CLI |
|---|---|---|
| `.flo` → YAML | `POST /api/decompile` | `./flo decompile flow.flo` |
| check YAML | `POST /api/validate` | `./flo validate flow.yaml` |
| YAML → `.flo` | `POST /api/compile` | `./flo compile flow.yaml` |
| draw it (graph) | `POST /api/preview` | — |

Lookups: `GET /api/blocks?q=battery`, `GET /api/blocks/BatteryLevel`, `GET /api/functions/dateFormat`,
or `./flo blocks battery`, `./flo doc BatteryLevel`. Start a flow with `./flo new`.

Full API reference: [docs/API.md](docs/API.md) (also served at `/docs/API`).

### For LLMs

Point the model at the running server: `GET /llms.txt` explains the workflow and links the docs
(`/docs/AUTHORING.md` first). The model writes YAML, calls `/api/validate` until `valid` is
true, then `/api/compile`. Errors come with line numbers and suggestions ("did you mean Delay?").

## Writing flows

[docs/AUTHORING.md](docs/AUTHORING.md) is the guide. In short:

```yaml
blocks:
- id: start                     # ids: numbers or readable labels
  block: FlowBeginning
  onComplete: low               # arrows name the next block
- id: low
  block: BatteryLevel
  continuity: When changed      # choices: stored value or title
  maxLevel: 19
  varLevel: level               # output variable
  onPositive: notify
- id: notify
  block: NotificationShow
  title: Battery low            # text literal
  message: '="Battery at {level}%"'   # expression: '=...'
```

Positions (`at: [x, y]`) are optional; unplaced blocks are laid out automatically.

Docs: [AUTHORING](docs/AUTHORING.md) · [EXPRESSIONS](docs/EXPRESSIONS.md) ·
[BLOCKS](docs/BLOCKS.md) · [FUNCTIONS](docs/FUNCTIONS.md) · [API](docs/API.md)

## Examples

* [`examples/automate_update_notifier.yaml`](examples/automate_update_notifier.yaml): a flow
  that notifies you when the Automate app itself is updated (checked at start and every 6 hours,
  remembered in an atomic variable), and says whether the new version is newer than what
  automate_flo was checked against. Build it with `./flo compile examples/automate_update_notifier.yaml`,
  import the `.flo` in Automate and start it once.

## Moving flows between phone and computer

* **Export** in Automate: use the flow's export/share option and save the `.flo` file.
* **Import**: copy the `.flo` to the phone (cloud drive, `adb push`, …) and import it from
  Automate's flow list (or open the file with Automate). It is added as a **new** flow.

## How it works

The `.flo` format is documented in [FORMAT.md](FORMAT.md).

| file | role |
|---|---|
| `automate_flo/schemas.json` | field layout of every block, expression node and function (all format versions) |
| `automate_flo/reference.json` | labels, field kinds, choices, defaults, links to the official docs |
| `automate_flo/codec.py` | binary reader/writer |
| `automate_flo/expr.py` | expression printer, lexer and Pratt parser |
| `automate_flo/doc.py` | flow ⇄ YAML, validator (labels, auto layout, choice titles, warnings) |
| `automate_flo/service.py` | the three operations, shared by CLI and web |
| `automate_flo/web.py`, `static/` | website + HTTP API |
| `docs/` | guides + references (`scripts/build_docs.py` regenerates the references) |

Tests: `.venv/bin/python -m unittest discover -s tests -t .`

Files written by newer Automate versions (format > 115) are refused until the data files are
updated for that version.

## Privacy and licensing

The server stores nothing; run locally it listens on 127.0.0.1 only (use `--host` to change
that). A public instance runs at https://automate-flo.fly.dev.

It writes one JSON line per request to stdout (see [Request log](#request-log)): route, status,
timing, sizes, kind of client, and for flows only a summary (format version, block count,
block type names, problem categories). Never flow contents, YAML, field values, expressions,
file names, search terms, problem messages or IP addresses.

The reference data contains facts only (names, short UI labels, field kinds, choice values,
defaults, signatures); for what a block does, every block and function links to the official
manual at https://llamalab.com/automate/doc/.

Code under the [MIT license](LICENSE). Unofficial: not affiliated with or endorsed by LlamaLab.

## Hosting on Fly.io

`Dockerfile` and `fly.toml` are included: one `shared-cpu-1x` machine with 256 MB that stops
when idle and starts on the next request.

```bash
fly apps create <name>        # once (and set `app` in fly.toml)
fly deploy --local-only --ha=false
```

### Request log

Each request is one JSON line on stdout, plus a `start` line when the process starts (on Fly,
a machine waking up) and a `stop` line with its uptime and request count:

```json
{"ts":"2026-12-19T14:22:42.240Z","event":"request","method":"POST","route":"/api/decompile","client":"web","bytes_in":1142,"format":115,"blocks":27,"exact_roundtrip":true,"block_types":["Delay","FileWrite","FlowBeginning"],"status":200,"ms":36.7,"bytes_out":4059}
{"ts":"2026-12-19T14:23:18.062Z","event":"request","method":"POST","route":"/api/compile","client":"curl","bytes_in":253,"valid":false,"errors":4,"warnings":4,"problems":{"unknown_block":1,"bad_link":1,"expression":1,"unknown_field":1},"unknown_blocks":["Dellay"],"unknown_fields":["timout"],"status":422,"ms":4.9,"bytes_out":1786}
```

* `client`: `web` for the site's editor (it sends `X-Client: web`), otherwise the User-Agent's
  product name (`curl`, `python-requests`, ...) or `browser`.
* decompile: `format`, `blocks`, `block_types`, `exact_roundtrip` (false = the codec could not
  reproduce the file byte for byte), or on failure `failure` (`bad_magic`, `newer_format` +
  `format`, `unknown_type` + `type_id`, `truncated`, ...). `newer_format` and `unknown_type`
  mean Automate has changed and the schemas need updating.
* validate / compile / preview: `valid`, `blocks`, `errors`, `warnings`, `problems` (count per
  category, see `automate_flo/obs.py`), and the wrongly guessed `unknown_blocks` /
  `unknown_fields` names. Compile also lists `block_types`.
* unexpected server errors: `exception` (type) and `where` (file:line), never the message.

Fly.io keeps logs for about 7 days. Reading them:

```bash
fly logs --no-tail | grep -o '{"ts".*' > log.jsonl                     # recent lines
jq -r 'select(.event=="request") | .route' log.jsonl | sort | uniq -c  # calls per route
jq -c 'select(.failure or .exception or .exact_roundtrip==false)' log.jsonl   # things to fix
jq -r 'select(.unknown_blocks) | .unknown_blocks[]' log.jsonl | sort | uniq -c  # names LLMs guess
jq -r 'select(.event=="start") | .ts' log.jsonl | wc -l                 # machine starts
```

