"""The three operations, shared by the CLI and the HTTP API.

    decompile(flo_bytes)  -> {"yaml": str, "blocks": int, "format": int, ...}
    validate(yaml_text)   -> {"valid": bool, "errors": [...], "warnings": [...], ...}
    compile(yaml_text)    -> (flo_bytes or None, report)   # report = validate() result

Every problem is {"severity", "message", "line", "block", "field"}; `line` is the
1-based line in the YAML text (null when not applicable).
"""
import yaml

from . import codec, doc as D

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


def decompile(data, name=None):
    flow = codec.decode(data)
    d, fallbacks = D.decompile(flow)
    text = HEADER.format(src=f" decompiled from {name}" if name else "") + dump_yaml(d)
    exact = codec.encode(D.compile_doc(yaml.safe_load(text))) == data
    return {"yaml": text, "blocks": len(flow.statements), "format": flow.version,
            "structured_values": fallbacks, "exact_roundtrip": exact}


def _compile(text):
    data, lines, problems = load_yaml(text)
    if problems:
        return None, problems, None
    c = D.Compiler(data, lines)
    try:
        flow = c.run()
    except Exception as ex:  # noqa: BLE001 -- never crash the caller
        return None, c.problems + [_problem(f"internal error: {ex!r}")], None
    return flow, c.problems, c


def validate(text):
    flow, problems, c = _compile(text)
    out = None
    if flow is not None:
        try:
            out = codec.encode(flow)
            codec.decode(out)
        except (codec.FloError, ValueError, TypeError, AttributeError) as ex:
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


def compile(text):  # noqa: A001 -- mirrors the operation name
    report, out = validate(text)
    return (out if report["valid"] else None), report


def format_problems(report, path=""):
    lines = []
    for p in report["errors"] + report["warnings"]:
        where = path + (f":{p['line']}" if p["line"] else "")
        ctx = " ".join(x for x in (f"block {p['block']}" if p["block"] else "",
                                   f"{p['field']}" if p["field"] and p["field"] not in ("id", "block") else "") if x)
        lines.append(f"{where}: {p['severity']}: " + (f"{ctx}: " if ctx else "") + p["message"])
    return "\n".join(lines)
