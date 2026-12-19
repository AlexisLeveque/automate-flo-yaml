"""The three operations, shared by the CLI and the HTTP API.

    decompile(flo_bytes)  -> {"yaml": str, "blocks": int, "format": int, ...}
    validate(yaml_text)   -> {"valid": bool, "errors": [...], "warnings": [...], ...}
    compile(yaml_text)    -> (flo_bytes or None, report)   # report = validate() result
    preview(yaml_text)    -> {"nodes": [...], "edges": [...], ...report}  # read-only graph

Every problem is {"severity", "message", "line", "block", "field"}; `line` is the
1-based line in the YAML text (null when not applicable).
"""
import yaml

from . import codec, doc as D, obs

HEADER = """\
# Automate flow{src}. Format documentation: docs/AUTHORING.md
# Links = block id | text = plain string | number = plain number
# expression = '=...' (Automate syntax, quote it) | output variable = bare name
"""


class _Dumper(yaml.SafeDumper):
    pass


_Dumper.add_representer(
    D.FlowList, lambda d, data: d.represent_sequence("tag:yaml.org,2002:seq", data, flow_style=True))
_Dumper.add_representer(
    str, lambda d, data: d.represent_scalar(
        "tag:yaml.org,2002:str", data,
        style="|" if "\n" in data and not data.startswith("=") and data.strip() == data else None))


def dump_yaml(d):
    return yaml.dump(d, Dumper=_Dumper, sort_keys=False, allow_unicode=True,
                     width=10 ** 9, default_flow_style=False)


def _problem(message, line=None, block=None, field=None, severity="error"):
    return {"severity": severity, "message": message, "line": line, "block": block, "field": field}


def load_yaml(text):
    """-> (data, lines, problems).  lines maps (block_index,) / (block_index, key)
    / ("top", key) to 1-based line numbers."""
    try:
        node = yaml.compose(text, Loader=yaml.SafeLoader)
        data = yaml.safe_load(text)
    except yaml.YAMLError as ex:
        mark = getattr(ex, "problem_mark", None)
        msg = f"invalid YAML: {getattr(ex, 'problem', None) or ex}"
        if "mapping values are not allowed" in msg or "found character" in msg:
            msg += " (hint: wrap expressions in single quotes, e.g. message: '=\"Steps: {steps}\"')"
        return None, {}, [_problem(msg, line=mark.line + 1 if mark else None)]
    lines = {}
    if isinstance(node, yaml.MappingNode):
        for knode, vnode in node.value:
            key = getattr(knode, "value", None)
            lines[("top", key)] = knode.start_mark.line + 1
            if key == "blocks" and isinstance(vnode, yaml.SequenceNode):
                for k, item in enumerate(vnode.value):
                    lines[(k,)] = item.start_mark.line + 1
                    if isinstance(item, yaml.MappingNode):
                        for fk, _ in item.value:
                            lines[(k, getattr(fk, "value", None))] = fk.start_mark.line + 1
    return data, lines, []


def _block_types(objs):
    return sorted({D.DISPLAY[o.type_id] for o in objs if o.type_id in D.DISPLAY})


def decompile(data, name=None, stats=None):
    flow = codec.decode(data)
    if stats is not None:
        stats["block_types"] = _block_types(flow.statements)
    d, fallbacks = D.decompile(flow)
    text = HEADER.format(src=f" decompiled from {name}" if name else "") + dump_yaml(d)
    exact = codec.encode(D.compile_doc(yaml.safe_load(text))) == data
    return {"yaml": text, "blocks": len(flow.statements), "format": flow.version,
            "structured_values": fallbacks, "exact_roundtrip": exact}


def _compile(text, stats=None):
    data, lines, problems = load_yaml(text)
    if problems:
        return None, problems, None
    c = D.Compiler(data, lines)
    try:
        flow = c.run()
    except Exception as ex:  # noqa: BLE001 -- never crash the caller
        if stats is not None:
            stats.update(obs.exception_summary(ex))
        return None, c.problems + [_problem(f"internal error: {ex!r}")], None
    if stats is not None:
        stats["block_types"] = _block_types(o for _, o, _ in c.entries)
    return flow, c.problems, c


def validate(text, stats=None):
    flow, problems, c = _compile(text, stats)
    out = None
    if flow is not None:
        try:
            out = codec.encode(flow)
            codec.decode(out)
        except (codec.FloError, ValueError, TypeError, AttributeError) as ex:
            if stats is not None:
                stats.update(obs.exception_summary(ex))
            problems = problems + [_problem(f"cannot encode flow: {ex}")]
            out = None
    problems = sorted(problems, key=lambda p: (p["line"] is None, p["line"] or 0))
    errors = [p for p in problems if p["severity"] == "error"]
    warnings = [p for p in problems if p["severity"] == "warning"]
    report = {
        "valid": not errors and out is not None,
        "errors": errors,
        "warnings": warnings,
        "blocks": len(flow.statements) if flow else None,
        "format": flow.version if flow else None,
    }
    if c is not None and c.by_label:
        report["labels"] = {label: o["id"] for label, o in c.by_label.items()}
    return report, out


def compile(text, stats=None):  # noqa: A001 -- mirrors the operation name
    report, out = validate(text, stats)
    return (out if report["valid"] else None), report


# Output connectors: label shown on the port and the side of the block it sits on.
PORTS = {
    "onComplete": ("OK", "bottom"),
    "onPositive": ("YES", "bottom"),
    "onNegative": ("NO", "right"),
    "onChildFiber": ("NEW", "right"),
    "onFailure": ("FAIL", "right"),
    "onEachElement": ("EACH", "right"),
    "onExpectResult": ("RESULT", "right"),
    "taker": ("TAKE", "right"),
    "labels": ("", "right"),
}
_SHORT = 120


def _show(v, limit=400):
    """A YAML value as one display string."""
    if isinstance(v, str):
        text = v
    elif isinstance(v, bool) or v is None:
        text = {True: "true", False: "false", None: "null"}[v]
    elif isinstance(v, (int, float)):
        text = str(v)
    else:
        text = yaml.safe_dump(v, default_flow_style=True, allow_unicode=True, width=10**6).strip()
    return text if len(text) <= limit else text[:limit - 1] + "\u2026"


def _choice_title(fref, v):
    for c in fref.get("choices") or []:
        if c.get("title") and str(c.get("value")) == (str(int(v)) if isinstance(v, bool) else str(v)):
            return c["title"]
    return None


def _duration(sec):
    sec, parts = int(sec), []
    for unit, n in (("d", 86400), ("h", 3600), ("m", 60), ("s", 1)):
        if sec >= n or (unit == "s" and not parts):
            parts.append(f"{sec // n}{unit}")
            sec %= n
    return " ".join(parts)


def _ports(tid):
    out = []
    for key, op in D.field_ops(tid).items():
        cat = D.category(op)
        if cat in ("link", "linklist"):
            label, side = PORTS.get(key, (key.upper()[:6], "right"))
            out.append({"field": key, "label": label, "side": side, "list": cat == "linklist"})
    return out


def preview(text, stats=None):
    """Read-only graph of a flow, for drawing it: blocks with their position and
    field values, and one edge per link. Works on flows with errors too (blocks
    or links that cannot be read are left out and the problems say why)."""
    data, lines, problems = load_yaml(text)
    c = None
    if not problems:
        c = D.Compiler(data, lines)
        try:
            c.run()
        except Exception as ex:  # noqa: BLE001
            c.problems.append(_problem(f"internal error: {ex!r}"))
            if stats is not None:
                stats.update(obs.exception_summary(ex))
        problems = c.problems
    problems = sorted(problems, key=lambda p: (p["line"] is None, p["line"] or 0))
    entries = c.entries if c else []
    starts = sorted((lines.get((k,)) or 0, k) for k, _, _ in entries)
    nodes, edges, node_of = [], [], {}
    ref = D.reference()["blocks"]
    for k, o, b in entries:
        name = D.DISPLAY[o.type_id]
        info = ref.get(name) or {}
        ops = D.field_ops(o.type_id, c.version)
        ports = _ports(o.type_id)
        if name == "FlowBeginning":
            for p in ports:
                if p["field"] == "onComplete":
                    p["label"] = "GO"
        fields, inputs = [], []
        for key, v in b.items():
            if key in ("id", "block", "at") or key not in ops:
                continue
            cat = D.category(ops[key])
            if cat in ("link", "linklist"):
                continue
            fref = info.get("fields", {}).get(key) or {}
            shown, title = _show(v), _choice_title(fref, v)
            if fref.get("kind") == "duration" and isinstance(v, (int, float)) and not isinstance(v, bool):
                title = _duration(v)
            output = cat in ("var", "varlist")
            fields.append({"name": key, "label": fref.get("label") or key, "output": output,
                           "value": shown + (f" ({title})" if title and title != shown else "")})
            if output or v is None or v == "" or fref.get("kind") in ("choice", "boolean", "flags", "multichoice"):
                continue
            if fref.get("kind") == "duration" and title:
                shown = title
            inputs.append(shown[1:] if shown.startswith("=") else shown)
        detail = " ".join(inputs[:2])
        node = {"id": o["id"], "label": b["id"] if isinstance(b.get("id"), str) else None,
                "block": name, "title": info.get("title") or name, "kind": info.get("kind"),
                "group": info.get("group"), "x": o.get("x"), "y": o.get("y"),
                "placed": "at" in b, "line": lines.get((k,)),
                "detail": detail if len(detail) <= _SHORT else detail[:_SHORT - 1] + "\u2026",
                "fields": fields, "ports": ports, "errors": 0, "warnings": 0}
        nodes.append(node)
        node_of[k] = node
    used = {n["id"] for n in nodes}
    blocks = data.get("blocks") if isinstance(data, dict) else None
    for k, b in enumerate(blocks if isinstance(blocks, list) else []):
        if k in node_of or not isinstance(b, dict):
            continue
        bid, at = b.get("id"), b.get("at")
        num = bid if isinstance(bid, int) and not isinstance(bid, bool) and bid not in used else -(k + 1)
        ok_at = isinstance(at, list) and len(at) == 2 and all(isinstance(c, int) for c in at)
        node_of[k] = {"id": num, "label": bid if isinstance(bid, str) else None,
                      "block": str(b.get("block") or "?"), "title": str(b.get("block") or "missing block type"),
                      "kind": None, "group": None, "x": at[0] if ok_at else None, "y": at[1] if ok_at else None,
                      "placed": ok_at, "line": lines.get((k,)), "detail": "cannot be read, see problems",
                      "fields": [], "ports": [], "errors": 0, "warnings": 0, "broken": True}
        nodes.append(node_of[k])
        starts.append((lines.get((k,)) or 0, k))
    starts.sort()
    for k, o, b in entries:
        for p in node_of[k]["ports"]:
            v = o.get(p["field"])
            targets = v if isinstance(v, list) else [v]
            for i, t in enumerate(targets):
                if isinstance(t, D.Obj) and "id" in t:
                    edges.append({"from": o["id"], "to": t["id"], "field": p["field"],
                                  "index": i if p["list"] else None})
    # attach problems to the block whose YAML lines contain them
    for prob in problems:
        line, owner = prob.get("line"), None
        if line:
            for start, k in starts:
                if start and start <= line:
                    owner = k
        if owner is None and prob.get("block"):
            owner = next((k for k, _, b in entries if prob["block"].startswith(f"{b.get('id')} (")), None)
        if owner in node_of:
            node_of[owner]["errors" if prob["severity"] == "error" else "warnings"] += 1
            prob["node"] = node_of[owner]["id"]
    return {"nodes": nodes, "edges": edges,
            "errors": [p for p in problems if p["severity"] == "error"], "warnings": [p for p in problems if p["severity"] == "warning"],
            "format": c.version if c else None}


def format_problems(report, path=""):
    lines = []
    for p in report["errors"] + report["warnings"]:
        where = path + (f":{p['line']}" if p["line"] else "")
        ctx = " ".join(x for x in (f"block {p['block']}" if p["block"] else "",
                                   f"{p['field']}" if p["field"] and p["field"] not in ("id", "block") else "") if x)
        lines.append(f"{where}: {p['severity']}: " + (f"{ctx}: " if ctx else "") + p["message"])
    return "\n".join(lines)
