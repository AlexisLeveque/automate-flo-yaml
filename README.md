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
