"""Block / function reference built from Automate's own documentation
(reference.json) and the schemas."""
import re

from . import codec, doc as D, expr as X

CONNECTORS = {
    "onComplete": "OK — next block after this action",
    "onPositive": "YES — next block when the decision is true / the event happened",
    "onNegative": "NO — next block when the decision is false / timed out",
    "onChildFiber": "NEW — where the newly forked (child) fiber continues",
    "onEachElement": "EACH — loop body, run once per element; return to this block to continue",
    "onFailure": "ERROR — where execution continues when a following block fails",
    "onExpectResult": "where execution continues when a result is expected",
    "taker": "the Variables take block that receives the variables",
    "labels": "list of Label blocks this Go to may jump to",
}

NEW_FLOW_TEMPLATE = """\
# New Automate flow. Guide: docs/AUTHORING.md   Validate: ./flo validate <file>
flow:
  format: 115
blocks:
- id: start
  block: FlowBeginning
  onComplete: hello
- id: hello
  block: ToastShow
  message: '="Hello from my flow, it is {dateFormat(Now, "HH:mm")}"'
"""


def cat_is_link(cat):
    return cat in ("link", "linklist")


def blocks():
    return D.reference()["blocks"]


def functions():
    return D.reference()["functions"]


def _score(name, b, q):
    if not q:
        return 1
    ql = q.lower()
    hay = [name.lower(), (b.get("title") or "").lower(), (b.get("summary") or "").lower(),
           (b.get("group") or "").lower()]
    if ql == hay[0] or ql == hay[1]:
        return 100
    words = ql.split()
    if all(any(w in h for h in hay) for w in words):
        return 10 + 5 * any(ql in h for h in hay[:2])
    fields = " ".join(f"{k} {v.get('label') or ''}" for k, v in b.get("fields", {}).items()).lower()
    if all(w in fields for w in words):
        return 1
    return 0


def search_blocks(q="", limit=30):
    hits = []
    for name, b in blocks().items():
        s = _score(name, b, q.strip())
        if s:
            hits.append((-s, name, b))
    hits.sort()
    return [{"name": n, "title": b["title"], "summary": b.get("summary"), "group": b.get("group"),
             "kind": b.get("kind")} for _, n, b in hits[:limit]]


def suggest(name, pool, n=5):
    """Close matches for a misspelled name (case-insensitive)."""
    import difflib
    low = {k.lower(): k for k in pool}
    return [low[m] for m in difflib.get_close_matches(str(name).lower(), list(low), n=n, cutoff=0.6)]


def suggest_blocks(name, n=5):
    hits = suggest(name, blocks(), n)
    for h in search_blocks(str(name), n):
        if h["name"] not in hits:
            hits.append(h["name"])
    return hits[:n]


def search_functions(q="", limit=50):
    ql = q.lower().strip()
    out = []
    for name, f in functions().items():
        hay = (name + " " + (f.get("signature") or "")).lower()
        if not ql or all(w in hay for w in ql.split()):
            out.append({"name": name, "signature": f.get("signature"),
                        "summary": f.get("signature"), "url": f.get("url")})
    out.sort(key=lambda x: (not x["name"].lower().startswith(ql), x["name"]))
    return out[:limit]


def _resolve_block(name):
    bl = blocks()
    if name in bl:
        return name
    low = {k.lower(): k for k in bl}
    if name.lower() in low:
        return low[name.lower()]
    for k, b in bl.items():
        if (b.get("title") or "").lower() == name.lower():
            return k
    return None


def _value_help(cat, ref, section):
    kind = ref.get("kind")
    if cat == "link":
        return "arrow: id/label of the next block"
    if cat == "var":
        return "variable name (bare word)" + (" — output" if section == "Output variables" else "")
    if cat == "varlist":
        return "list of variable names"
    if cat == "linklist":
        return "list of block ids/labels"
    if cat == "int":
        return "integer option"
    if cat == "expr":
        return {
            "boolean": "true/false (stored as 1/0) or '=expr'",
            "duration": "number of seconds or '=expr'",
            "datetime": "time in seconds since epoch ('=Now', '=date(...)') ",
            "time": "seconds since midnight or '=expr'",
            "choice": "one of the choices (value or title) or '=expr'",
            "flags": "sum of flag values or '=expr'",
            "path": "file path text or '=expr'",
            "package": "app package name text, e.g. com.android.chrome",
            "color": "ARGB color number, e.g. 0xFF00FF00 as '=0xFF00FF00'",
        }.get(kind, "text, number or '=expr'")
    return {"utf": "text", "bool": "true/false", "zint": "integer"}.get(cat, cat)


def block_fields(name):
    """[(field, info dict)] in serialization order (current format)."""
    key = _resolve_block(name)
    if key is None:
        return None
    b = blocks()[key]
    tid = b["id"]
    ops = D.field_ops(tid)
    out = []
    for f in X.active_fields(tid, codec.MAX_VERSION):
        if f in ("id", "x", "y"):
            continue
        cat = D.category(ops[f])
        ref = b["fields"].get(f, {})
        info = {
            "name": f,
            "category": cat,
            "label": ref.get("label"),
            "doc": ref.get("doc") or (CONNECTORS.get(f) if cat_is_link(cat) else None),
            "section": ref.get("section") or ("Connectors" if cat_is_link(cat) else None),
            "value": _value_help(cat, ref, ref.get("section")),
        }
        if ref.get("choices"):
            info["choices"] = [{"value": c["value"], "title": c["title"]} for c in ref["choices"]]
        if ref.get("default") is not None:
            info["default"] = ref["default"]
        out.append((f, info))
    return out


def block_info(name):
    key = _resolve_block(name)
    if key is None:
        return None
    b = blocks()[key]
    return {"name": key, "title": b["title"], "summary": b.get("summary"), "group": b.get("group"),
            "kind": b.get("kind"), "url": b.get("url"),
            "fields": [info for _, info in block_fields(key)], "template": block_template(key)}


def block_template(name):
    key = _resolve_block(name)
    fields = block_fields(key)
    label = re.sub(r"(?<!^)(?=[A-Z])", "_", key).lower().replace(".", "_")
    lines = [f"- id: {label}", f"  block: {key}"]
    for f, info in fields:
        if info["category"] == "link":
            lines.append(f"  {f}: <next block id>  # {info['doc'] or 'arrow'}")
            continue
        val = ""
        if "default" in info:
            val = info["default"]
            if info["category"] == "expr" and info.get("choices") and _is_num(val) is False:
                val = val
        hint = info["label"] or ""
        if info.get("choices"):
            hint += " — " + ", ".join(f"{c['value']}={c['title']}" for c in info["choices"][:6])
            if len(info["choices"]) > 6:
                hint += ", …"
        elif info["value"]:
            hint += f" — {info['value']}"
        lines.append(f"  {f}: {val}".rstrip() + (f"  # {hint}" if hint else ""))
    return "\n".join(lines)


def _is_num(s):
    try:
        float(s)
        return True
    except (TypeError, ValueError):
        return False


def block_markdown(name, level=2):
    key = _resolve_block(name)
    if key is None:
        return None
    b = blocks()[key]
    h = "#" * level
    out = [f"{h} {key}", ""]
    out.append(f"**{b['title']}** — {b.get('summary') or ''}  ")
    out.append(f"Group: {b.get('group') or '—'} · {b.get('kind', 'block')} block · "
               f"[full description on llamalab.com]({b.get('url')})")
    out.append("")
    out += [f"{h}# Fields", "", "| field | label | value |", "|---|---|---|"]
    for f, info in block_fields(key):
        label = info.get("label") or ("" if not info.get("doc") else info["doc"])
        val = info["value"]
        if info.get("choices"):
            val = "one of: " + ", ".join(f"`{c['value']}` {c['title']}" for c in info["choices"])
        if info.get("section") == "Output variables":
            val += " (output)"
        if "default" in info:
            val += f"; app default `{info['default']}`"
        out.append(f"| `{f}` | {label.replace('|', '/')} | {val.replace('|', '/').replace(chr(10), ' ')} |")
    out += ["", f"{h}# Template", "", "```yaml", block_template(key), "```", ""]
    return "\n".join(out)


def function_markdown(name, level=2):
    f = functions().get(name)
    if f is None:
        low = {k.lower(): k for k in functions()}
        if name.lower() not in low:
            return None
        name = low[name.lower()]
        f = functions()[name]
    h = "#" * level
    out = [f"{h} {name}", "", f"`{f['signature']}`" if f.get("signature") else "", ""]
    if f.get("params"):
        out += ["Parameters: " + ", ".join(f"`{p}`" for p in f["params"]), ""]
    out += [f"[Full description on llamalab.com]({f.get('url')})", ""]
    return "\n".join(out)
