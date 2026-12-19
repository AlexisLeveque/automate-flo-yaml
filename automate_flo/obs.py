"""One JSON line per HTTP request, on stdout (on Fly.io: `fly logs`).

What is recorded: the route, status, timing, sizes, the kind of client, and for the
flow operations a summary (format version, block count, block types, problem
*categories*). What is never recorded: request bodies, YAML text, field values,
expressions, file names, search queries, problem messages, IP addresses.
Problem messages are reduced to fixed categories because they can quote values.
"""
import json
import re
import sys
import threading
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

_out_lock = threading.Lock()
_served = 0


def served():
    return _served

# problem message -> category (first match wins)
PROBLEM_CATEGORIES = [
    ("yaml_syntax", r"^invalid YAML|must be a mapping with a 'blocks' list|'flow' must be a mapping"),
    ("unknown_block", r"^unknown block type"),
    ("missing_block_type", r"^missing 'block'"),
    ("block_id", r"missing 'id'|duplicate block id|block id must be"),
    ("unknown_field", r"^unknown field"),
    ("bad_link", r"no block with id"),
    ("expression", r"^expression error"),
    ("bad_position", r"^'at' must be"),
    ("bad_choice", r"not one of the allowed values|unknown flag bits"),
    ("unset_variable", r"is used but no block sets it"),
    ("unreachable", r"not reachable from any FlowBeginning"),
    ("no_beginning", r"no FlowBeginning block"),
    ("no_blocks", r"the flow has no blocks"),
    ("format", r"^format \d+ is newer|flow\.format and flow\.next_id"),
    ("unused_field", r"is not used by format"),
    ("unknown_top_level_key", r"^unknown top-level key"),
    ("encode", r"^cannot encode flow"),
    ("internal", r"^internal error"),
]
_PROBLEM_RX = [(name, re.compile(rx)) for name, rx in PROBLEM_CATEGORIES]

# decompile failure (codec.FloError message) -> category, with the numbers worth keeping
FLO_ERRORS = [
    ("bad_magic", re.compile(r"bad magic"), None),
    ("newer_format", re.compile(r"flow format (\d+) is newer"), "format"),
    ("unknown_type", re.compile(r"unknown object type (-?\d+)"), "type_id"),
    ("unsupported_builtin", re.compile(r"unsupported builtin type (-?\d+)"), "type_id"),
    ("truncated", re.compile(r"unexpected end of data"), None),
    ("trailing_bytes", re.compile(r"trailing bytes"), None),
    ("bad_reference", re.compile(r"bad object reference"), None),
]
_IDENT = re.compile(r"'([A-Za-z_][\w.]{0,40})'")


def problem_category(message):
    for name, rx in _PROBLEM_RX:
        if rx.search(message or ""):
            return name
    return "other"


def problem_summary(problems):
    """{"category": count} plus the unknown block/field *names* (identifiers only: they
    show which names people and LLMs guess wrong)."""
    counts, unknown_blocks, unknown_fields = {}, set(), set()
    for p in problems:
        cat = problem_category(p.get("message"))
        counts[cat] = counts.get(cat, 0) + 1
        if cat in ("unknown_block", "unknown_field"):
            m = _IDENT.search(p["message"])
            if m:
                (unknown_blocks if cat == "unknown_block" else unknown_fields).add(m.group(1))
    out = {"problems": counts} if counts else {}
    if unknown_blocks:
        out["unknown_blocks"] = sorted(unknown_blocks)[:10]
    if unknown_fields:
        out["unknown_fields"] = sorted(unknown_fields)[:10]
    return out


def report_summary(report):
    out = {"valid": report.get("valid"), "blocks": report.get("blocks"), "format": report.get("format"),
           "errors": len(report.get("errors", [])), "warnings": len(report.get("warnings", []))}
    out.update(problem_summary(report.get("errors", []) + report.get("warnings", [])))
    return {k: v for k, v in out.items() if v is not None}


def flo_error_summary(ex):
    msg = str(ex)
    for name, rx, key in FLO_ERRORS:
        m = rx.search(msg)
        if m:
            return {"failure": name, **({key: int(m.group(1))} if key else {})}
    return {"failure": "other"}


def exception_summary(ex):
    """Type and innermost code location of an unexpected exception; never its message,
    which may quote user data."""
    tb = traceback.extract_tb(ex.__traceback__)
    where = next((f for f in reversed(tb) if "automate_flo" in f.filename), tb[-1] if tb else None)
    return {"exception": type(ex).__name__,
            **({"where": f"{Path(where.filename).name}:{where.lineno}"} if where else {})}


def client_kind(headers):
    """'web' for the site's own editor (it sends X-Client: web), otherwise the
    product name of the User-Agent (curl, python-requests, ...), 'browser' or 'unknown'."""
    if (headers.get("X-Client") or "").strip().lower() == "web":
        return "web"
    ua = (headers.get("User-Agent") or "").strip()
    if not ua:
        return "unknown"
    product = ua.split("/", 1)[0].split(" ", 1)[0].lower()
    if product in ("mozilla", "opera"):
        return "browser"
    return re.sub(r"[^\w.-]", "", product)[:32] or "unknown"


def route_of(path):
    """Path with user-chosen parts reduced to their kind, so lines group by route."""
    if path.startswith("/static/"):
        return "/static/*"
    return path[:100]


class RequestLog:
    def __init__(self, method, path, headers):
        self.t0 = time.perf_counter()
        self.ev = {"event": "request", "method": method, "route": route_of(path),
                   "client": client_kind(headers)}
        self.status, self.bytes_out = None, 0

    def add(self, **fields):
        self.ev.update({k: v for k, v in fields.items() if v is not None})

    def emit(self):
        global _served
        _served += 1
        ev = {**self.ev, "status": self.status,
              "ms": round((time.perf_counter() - self.t0) * 1000, 1), "bytes_out": self.bytes_out}
        write(ev)


def write(ev):
    ev = {"ts": datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z"), **ev}
    line = json.dumps(ev, ensure_ascii=False, separators=(",", ":"))
    with _out_lock:
        sys.stdout.write(line + "\n")
        sys.stdout.flush()
