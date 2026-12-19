# HTTP API

Start the server with `./flo serve` (default `http://127.0.0.1:8765`). It only listens on your
machine unless you pass `--host`. No authentication, no state: every call is independent and
nothing is stored. An LLM-oriented summary is served at `/llms.txt`.

The three operations:

| operation | request | success | failure |
|---|---|---|---|
| decompile | `POST /api/decompile` with the `.flo` file | `200` JSON with the YAML | `422` not a flow |
| validate | `POST /api/validate` with YAML | `200` JSON report (`valid` true/false) | — |
| compile | `POST /api/compile` with YAML | `200` the `.flo` bytes | `422` JSON report |

## POST /api/decompile

Body, any of:

* the raw file: `Content-Type: application/octet-stream`
* a form upload: `multipart/form-data` with one file field
* JSON: `{"flo_base64": "<base64 of the file>", "name": "optional.flo"}`

Query: `name=<file name>` (shown in the YAML header), `format=yaml` to receive the YAML as
plain text instead of JSON.

```bash
curl -s --data-binary @"My flow.flo" -H 'Content-Type: application/octet-stream' \
     'http://127.0.0.1:8765/api/decompile?format=yaml' > "My flow.yaml"
```

Response:

```json
{"yaml": "# Automate flow ...\nflow:\n  format: 115\n ...", "blocks": 4, "format": 115,
 "structured_values": 0, "exact_roundtrip": true}
```

`exact_roundtrip: true` means compiling this YAML unchanged gives back the identical file.

## POST /api/validate

Body: the YAML as text (`Content-Type: application/x-yaml` or `text/plain`), or JSON
`{"yaml": "..."}`.

```bash
curl -s --data-binary @flow.yaml -H 'Content-Type: application/x-yaml' http://127.0.0.1:8765/api/validate
```

Response (always `200`):

```json
{
 "valid": false,
 "errors": [
  {"severity": "error", "line": 4, "block": "start (FlowBeginning)", "field": "onComplete",
   "message": "no block with id 'wiat'"}
 ],
 "warnings": [
  {"severity": "warning", "line": 17, "block": "orphan (ToastShow)", "field": "message",
   "message": "variable 'nobody' is used but no block sets it"}
 ],
 "blocks": null,
 "format": null
}
```

* `line` is the 1-based line in your YAML (may be `null` for document-level problems).
* `valid` is true when there are no errors; warnings never make a flow invalid.
* When labels are used as ids, a successful report includes `"labels": {"start": 1, ...}`.

## POST /api/compile

Body: as for validate. Query: `name=<file name>` (download name), `format=json`.

* valid → `200`, `Content-Type: application/octet-stream`, the `.flo` bytes
  (`Content-Disposition: attachment`, header `X-Flow-Warnings: <count>`)
* with `format=json` → `200` `{"valid": true, "errors": [], "warnings": [...], "filename":
  "flow.flo", "flo_base64": "..."}` — convenient for tools that cannot handle binary bodies
* invalid → `422` with the same report as `/api/validate`

```bash
curl -s --data-binary @flow.yaml -H 'Content-Type: application/x-yaml' \
     -o flow.flo -w '%{http_code}\n' 'http://127.0.0.1:8765/api/compile?name=flow'
```

## Reference lookups (read-only)

| request | returns |
|---|---|
| `GET /api/blocks?q=<words>&limit=30` | `[{name, title, summary, group, kind}]` |
| `GET /api/blocks/<Name>` | `{name, title, summary, group, kind, url, fields[], template}` (`url`: official LlamaLab description) |
| `GET /api/blocks/<Name>?format=markdown` | the same as markdown |
| `GET /api/functions?q=<words>` | `[{name, signature, summary}]` |
| `GET /api/functions/<name>` | `{name, signature, params, url, markdown}` |
| `GET /api/template` | a minimal valid flow (YAML) |
| `GET /docs/<NAME>.md` | raw docs: `AUTHORING`, `API`, `EXPRESSIONS`, `BLOCKS`, `FUNCTIONS` |

Each entry of `fields[]`:

```json
{"name": "continuity", "category": "int", "label": "Proceed", "doc": null, "section": "Options",
 "value": "integer option", "default": "1",
 "choices": [{"value": "1", "title": "Exact"}, {"value": "0", "title": "Inexact"}]}
```

`category` is one of `link` (arrow to a block), `var` (variable name), `expr` (literal or
`=expression`), `int`, `varlist`, `linklist`, and a few internal kinds.

## Suggested loop for an LLM

1. `GET /llms.txt`, then `GET /docs/AUTHORING.md`.
2. For each block you plan to use: `GET /api/blocks?q=...` then `GET /api/blocks/<Name>`.
3. Write the YAML; `POST /api/validate`; fix errors (they include line numbers); repeat.
4. `POST /api/compile` and give the `.flo` to the user to import in Automate.
