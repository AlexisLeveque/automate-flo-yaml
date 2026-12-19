"""Website + HTTP API (standard library only, plus PyYAML/markdown).

    ./flo serve [--host 127.0.0.1] [--port 8765]

Pages:  /  (editor)   /docs/<NAME> (rendered)   /docs/<NAME>.md (raw)   /llms.txt
API:    POST /api/decompile   POST /api/validate   POST /api/compile   POST /api/preview
        GET  /api/blocks[?q=]  /api/blocks/<name>  /api/functions[?q=]  /api/functions/<name>
See docs/API.md.
"""
import base64
import hashlib
import json
import re
import threading
from email.parser import BytesParser
from email.policy import HTTP
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from . import codec, obs, reference as R, service as S

PKG = Path(__file__).resolve().parent
DOCS = PKG.parent / "docs"
STATIC = PKG / "static"
MAX_BODY = 20 * 1024 * 1024
DOC_PAGES = [("AUTHORING", "Authoring guide"), ("API", "HTTP API"), ("EXPRESSIONS", "Expressions"),
             ("BLOCKS", "Blocks"), ("FUNCTIONS", "Functions")]

_html_cache = {}
_lock = threading.Lock()

# Static files are served as /static/<file>?v=<hash of all static files>, so a new deploy
# changes every URL and browsers never keep an old stylesheet or script.
ASSET_VERSION = hashlib.sha256(b"".join(
    p.read_bytes() for p in sorted(STATIC.rglob("*")) if p.is_file())).hexdigest()[:12]
HTML_HEADERS = {"Cache-Control": "no-cache"}


def versioned(html):
    return re.sub(r'(/static/[\w./-]+\.(?:css|js))"', rf'\1?v={ASSET_VERSION}"', html)


def index_html():
    with _lock:
        if "/" not in _html_cache:
            _html_cache["/"] = versioned((STATIC / "index.html").read_text(encoding="utf-8"))
        return _html_cache["/"]


def md_to_html(text):
    import markdown
    return markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "sane_lists"])


def doc_page_html(name):
    with _lock:
        if name not in _html_cache:
            p = DOCS / f"{name}.md"
            body = md_to_html(p.read_text(encoding="utf-8"))
            # links between docs -> rendered pages
            body = re.sub(r'href="([A-Z]+)\.md(#[^"]*)?"', lambda m: f'href="/docs/{m.group(1)}{m.group(2) or ""}"', body)
            nav = " ".join(f'<a href="/docs/{n}"{" class=on" if n == name else ""}>{t}</a>' for n, t in DOC_PAGES)
            _html_cache[name] = versioned(PAGE.replace("{title}", dict(DOC_PAGES).get(name, name))
                                 .replace("{nav}", nav).replace("{body}", body)
                                 .replace("{raw}", f"/docs/{name}.md"))
        return _html_cache[name]


PAGE = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · automate_flo</title>
<link rel="stylesheet" href="/static/site.css"></head><body>
<header><a class="brand" href="/">automate_flo</a><button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span></button>
<nav id="site-nav"><a href="/">Editor</a> {nav} <a class="raw" href="{raw}">raw markdown</a></nav></header>
<script>(function(){var h=document.querySelector("header"),b=h.querySelector(".menu-btn");b.addEventListener("click",function(e){e.stopPropagation();var o=h.classList.toggle("open");b.setAttribute("aria-expanded",o)});h.querySelectorAll("nav a").forEach(function(a){a.addEventListener("click",function(){h.classList.remove("open");b.setAttribute("aria-expanded","false")})});document.addEventListener("click",function(e){if(!h.contains(e.target)){h.classList.remove("open");b.setAttribute("aria-expanded","false")}})})();</script>
<main class="doc">{body}</main>
<footer>Unofficial community tool, not affiliated with LlamaLab. Automate is © LlamaLab —
official manual: <a href="https://llamalab.com/automate/doc/">llamalab.com/automate/doc</a></footer>
</body></html>"""


def llms_txt(base):
    return f"""# automate_flo

> Convert Automate (LlamaLab, Android) flow files (.flo) to readable YAML and back,
> and validate YAML flows. Base URL: {base}

Workflow for an LLM: read the authoring guide, write YAML, POST it to /api/validate until
"valid" is true (fix every error, read the warnings), then POST it to /api/compile to get
the .flo file. To edit an existing flow, POST the .flo to /api/decompile first.

## API (details: {base}/docs/API.md)

- POST {base}/api/decompile  body: the .flo bytes (application/octet-stream) -> JSON {{"yaml": ...}}
- POST {base}/api/validate   body: YAML text (or JSON {{"yaml": ...}}) -> JSON {{"valid", "errors", "warnings"}}
- POST {base}/api/compile    body: YAML text -> the .flo bytes (add ?format=json for {{"flo_base64": ...}})
- POST {base}/api/preview    body: YAML text -> JSON {{"nodes", "edges"}}: blocks, positions and links as a graph
- GET  {base}/api/blocks?q=<words>        search block types
- GET  {base}/api/blocks/<Name>           fields, choices and a YAML template (?format=markdown)
- GET  {base}/api/functions?q=<words>     search expression functions
- GET  {base}/api/functions/<name>        function documentation

## Docs (markdown)

- [Authoring guide]({base}/docs/AUTHORING.md): YAML format, value kinds, expressions, examples. Read first.
- [HTTP API]({base}/docs/API.md)
- [Expressions]({base}/docs/EXPRESSIONS.md): full expression language
- [Blocks]({base}/docs/BLOCKS.md): all 419 blocks (large; prefer /api/blocks/<Name>)
- [Functions]({base}/docs/FUNCTIONS.md): all expression functions

Official Automate manual (LlamaLab): https://llamalab.com/automate/doc/ — every block and
function entry in this API links to its official page (`url` field).

This is an unofficial community tool, not affiliated with LlamaLab.
"""


class Handler(BaseHTTPRequestHandler):
    server_version = "automate_flo"

    # -- helpers -----------------------------------------------------------------
    def log_request(self, code="-", size="-"):  # replaced by one JSON line per request (obs.py)
        pass

    def log_message(self, fmt, *args):  # protocol-level problems only; no request line, no client IP
        obs.write({"event": "protocol_error", "code": args[0] if args and isinstance(args[0], int) else None})

    def send(self, code, body, ctype, headers=None):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        if getattr(self, "log", None):
            self.log.status, self.log.bytes_out = code, len(body)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def json(self, code, obj):
        self.send(code, json.dumps(obj, ensure_ascii=False, indent=1), "application/json; charset=utf-8")

    def error_json(self, code, message):
        self.json(code, {"error": message})

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX_BODY:
            raise ValueError(f"request body too large (max {MAX_BODY // 1024 // 1024} MiB)")
        return self.rfile.read(n) if n else b""

    def query(self):
        return {k: v[-1] for k, v in parse_qs(urlparse(self.path).query).items()}

    def yaml_input(self, raw):
        """YAML text from a raw body, JSON {"yaml": ...} or a form upload."""
        ctype = (self.headers.get("Content-Type") or "").lower()
        if ctype.startswith("application/json"):
            obj = json.loads(raw.decode("utf-8") or "{}")
            if not isinstance(obj, dict) or not isinstance(obj.get("yaml"), str):
                raise ValueError('JSON body must be {"yaml": "<flow yaml>"}')
            return obj["yaml"]
        if ctype.startswith("multipart/form-data"):
            return self.form_file(raw)[1].decode("utf-8")
        return raw.decode("utf-8")

    def flo_input(self, raw):
        ctype = (self.headers.get("Content-Type") or "").lower()
        name = self.query().get("name")
        if ctype.startswith("application/json"):
            obj = json.loads(raw.decode("utf-8") or "{}")
            if not isinstance(obj, dict) or "flo_base64" not in obj:
                raise ValueError('JSON body must be {"flo_base64": "<base64 of the .flo file>"}')
            return base64.b64decode(obj["flo_base64"]), obj.get("name") or name
        if ctype.startswith("multipart/form-data"):
            fname, data = self.form_file(raw)
            return data, fname or name
        return raw, name

    def form_file(self, raw):
        msg = BytesParser(policy=HTTP).parsebytes(
            b"Content-Type: " + self.headers.get("Content-Type", "").encode() + b"\r\n\r\n" + raw)
        for part in msg.iter_parts():
            if part.get_filename() is not None or part.get_param("name", header="content-disposition"):
                return part.get_filename(), part.get_payload(decode=True) or b""
        raise ValueError("no file in the form upload")

    # -- routing -----------------------------------------------------------------
    def _logged(self, handler):
        self.log = obs.RequestLog(self.command, urlparse(self.path).path, self.headers)
        try:
            handler()
        finally:
            self.log.emit()
            self.log = None

    def do_HEAD(self):
        self._logged(self._get)

    def do_GET(self):
        self._logged(self._get)

    def do_POST(self):
        self._logged(self._post)

    def internal_error(self, ex):
        self.log.add(**obs.exception_summary(ex))
        return self.error_json(500, f"internal error: {ex!r}")

    def _get(self):
        path = unquote(urlparse(self.path).path)
        q = self.query()
        try:
            if path in ("/", "/index.html"):
                return self.send(200, index_html(), "text/html; charset=utf-8", HTML_HEADERS)
            if path.startswith("/static/"):
                p = (STATIC / path[len("/static/"):]).resolve()
                if STATIC not in p.parents or not p.is_file():
                    return self.error_json(404, "not found")
                ctype = {"css": "text/css", "js": "text/javascript", "svg": "image/svg+xml"}.get(p.suffix[1:], "application/octet-stream")
                cache = ("public, max-age=31536000, immutable" if q.get("v") == ASSET_VERSION else "no-cache")
                return self.send(200, p.read_bytes(), ctype + "; charset=utf-8", {"Cache-Control": cache})
            if path == "/llms.txt":
                return self.send(200, llms_txt(self.base_url()), "text/plain; charset=utf-8")
            if path in ("/docs", "/docs/"):
                return self.send(302, "", "text/plain", {"Location": "/docs/AUTHORING"})
            m = re.fullmatch(r"/docs/([A-Z]+)(\.md)?", path)
            if m and m.group(1) in dict(DOC_PAGES):
                if m.group(2):
                    return self.send(200, (DOCS / f"{m.group(1)}.md").read_bytes(), "text/markdown; charset=utf-8")
                return self.send(200, doc_page_html(m.group(1)), "text/html; charset=utf-8", HTML_HEADERS)
            if path == "/api":
                return self.json(200, {"endpoints": API_INDEX, "docs": "/docs/API.md"})
            if path == "/api/template":
                return self.send(200, R.NEW_FLOW_TEMPLATE, "application/x-yaml; charset=utf-8")
            if path == "/api/blocks":
                return self.json(200, R.search_blocks(q.get("q", ""), int(q.get("limit", 30))))
            m = re.fullmatch(r"/api/blocks/([\w.]+)", path)
            if m:
                info = R.block_info(m.group(1))
                if info is None:
                    hits = R.suggest_blocks(m.group(1))
                    return self.json(404, {"error": f"no block named {m.group(1)!r}", "did_you_mean": hits})
                fmt = q.get("format")
                if fmt == "markdown":
                    return self.send(200, R.block_markdown(info["name"]), "text/markdown; charset=utf-8")
                if fmt == "html":
                    return self.send(200, md_to_html(R.block_markdown(info["name"])), "text/html; charset=utf-8")
                return self.json(200, info)
            if path == "/api/functions":
                return self.json(200, R.search_functions(q.get("q", ""), int(q.get("limit", 50))))
            m = re.fullmatch(r"/api/functions/(\w+)", path)
            if m:
                md = R.function_markdown(m.group(1))
                if md is None:
                    return self.json(404, {"error": f"no function named {m.group(1)!r}",
                                           "did_you_mean": R.suggest(m.group(1), R.functions())})
                if q.get("format") == "markdown":
                    return self.send(200, md, "text/markdown; charset=utf-8")
                f = R.functions()[m.group(1)] if m.group(1) in R.functions() else None
                return self.json(200, {"name": m.group(1), **(f or {}), "markdown": md})
            return self.error_json(404, "not found (see /api or /llms.txt)")
        except Exception as ex:  # noqa: BLE001
            return self.internal_error(ex)

    def _post(self):
        path = urlparse(self.path).path
        q = self.query()
        try:
            raw = self.body()
            self.log.add(bytes_in=len(raw))
            if path == "/api/decompile":
                data, name = self.flo_input(raw)
                stats = {}
                try:
                    r = S.decompile(data, name, stats=stats)
                except codec.FloError as ex:
                    self.log.add(**obs.flo_error_summary(ex))
                    return self.json(422, {"error": f"not a valid Automate flow: {ex}"})
                self.log.add(format=r["format"], blocks=r["blocks"], exact_roundtrip=r["exact_roundtrip"],
                             structured_values=len(r.get("structured_values") or []) or None, **stats)
                if q.get("format") == "yaml" or "yaml" in (self.headers.get("Accept") or ""):
                    return self.send(200, r["yaml"], "application/x-yaml; charset=utf-8")
                return self.json(200, r)
            if path == "/api/validate":
                stats = {}
                report, _ = S.validate(self.yaml_input(raw), stats=stats)
                stats.pop("block_types", None)   # validate runs on every keystroke: keep lines short
                self.log.add(**obs.report_summary(report), **stats)
                return self.json(200, report)
            if path == "/api/preview":
                stats = {}
                g = S.preview(self.yaml_input(raw), stats=stats)
                self.log.add(blocks=len(g["nodes"]), edges=len(g["edges"]), format=g["format"],
                             errors=len(g["errors"]), warnings=len(g["warnings"]),
                             **obs.problem_summary(g["errors"] + g["warnings"]), **stats)
                return self.json(200, g)
            if path == "/api/compile":
                stats = {}
                data, report = S.compile(self.yaml_input(raw), stats=stats)
                self.log.add(**obs.report_summary(report), **stats)
                if data is None:
                    return self.json(422, report)
                fname = re.sub(r"[^\w.-]+", "_", q.get("name") or "flow") or "flow"
                if not fname.endswith(".flo"):
                    fname += ".flo"
                if q.get("format") == "json":
                    return self.json(200, {**report, "filename": fname,
                                           "flo_base64": base64.b64encode(data).decode()})
                return self.send(200, data, "application/octet-stream",
                                 {"Content-Disposition": f'attachment; filename="{fname}"',
                                  "X-Flow-Warnings": str(len(report["warnings"]))})
            return self.error_json(404, "not found (see /api)")
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError) as ex:
            self.log.add(bad_request=type(ex).__name__)
            return self.error_json(400, str(ex))
        except Exception as ex:  # noqa: BLE001
            return self.internal_error(ex)

    def base_url(self):
        host = self.headers.get("Host") or f"{self.server.server_address[0]}:{self.server.server_address[1]}"
        proto = (self.headers.get("X-Forwarded-Proto") or "http").split(",")[0].strip()
        return f"{proto}://{host}"


API_INDEX = {
    "POST /api/decompile": ".flo bytes (or multipart file, or JSON {flo_base64}) -> {yaml, blocks, format}",
    "POST /api/validate": "YAML text (or JSON {yaml}) -> {valid, errors, warnings, blocks}",
    "POST /api/compile": "YAML text -> .flo bytes; 422 + report if invalid; ?format=json -> {flo_base64}",
    "POST /api/preview": "YAML text -> {nodes, edges, errors, warnings}: the flow as a graph, for drawing it",
    "GET /api/blocks?q=": "search block types",
    "GET /api/blocks/<Name>": "block fields/choices/template (?format=markdown)",
    "GET /api/functions?q=": "search functions",
    "GET /api/functions/<name>": "function documentation",
    "GET /api/template": "a starter flow",
}


def make_server(host="127.0.0.1", port=8765):
    return ThreadingHTTPServer((host, port), Handler)


def serve(host="127.0.0.1", port=8765):
    import os
    import sys
    import time
    httpd = make_server(host, port)
    t0 = time.monotonic()
    # one "start" and one "stop" line per process: on Fly.io, a start is a machine waking up
    obs.write({"event": "start", "assets": ASSET_VERSION, "region": os.environ.get("FLY_REGION"),
               "machine": os.environ.get("FLY_MACHINE_ID")})
    print(f"automate_flo: http://{host}:{port}/  (API docs: /docs/API, for LLMs: /llms.txt)", file=sys.stderr)
    if host not in ("127.0.0.1", "localhost", "::1"):
        print("warning: listening on a non-local address; anyone who can reach it can use it", file=sys.stderr)
    import signal

    def _stop(signum, frame):
        raise KeyboardInterrupt
    for sig in (signal.SIGINT, signal.SIGTERM):   # Fly.io stops machines with SIGINT
        signal.signal(sig, _stop)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        obs.write({"event": "stop", "uptime_s": round(time.monotonic() - t0, 1), "requests": obs.served()})
