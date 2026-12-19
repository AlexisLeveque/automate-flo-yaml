"""Command line: ./flo <command> ...   (or: python -m automate_flo <command>)

  decompile FLOW.flo [-o FLOW.yaml]   .flo -> editable YAML
  validate  FLOW.yaml...              report every error and warning (with line numbers)
  compile   FLOW.yaml [-o FLOW.flo]   YAML -> .flo (import it in Automate)
  check     FLOW.flo...               verify .flo files survive both round trips
  blocks    [SEARCH]                  list/search block types
  doc       NAME                      documentation of a block or function
  new       [-o FLOW.yaml]            start a new flow from a template
  serve     [--port N]                website: upload/validate/download + HTTP API + docs
"""
import argparse
import os
import sys
from pathlib import Path

import yaml

from . import codec, doc as D, service as S


def cmd_decompile(a):
    src = Path(a.input)
    dst = Path(a.output) if a.output else src.with_suffix(".yaml")
    try:
        r = S.decompile(src.read_bytes(), src.name)
    except codec.FloError as ex:
        sys.exit(f"{src}: {ex}")
    if not r["exact_roundtrip"]:
        print("warning: re-compiling this YAML would NOT reproduce the original bytes", file=sys.stderr)
    dst.write_text(r["yaml"], encoding="utf-8")
    note = f" ({r['structured_values']} value(s) kept in structured form)" if r["structured_values"] else ""
    print(f"{src} -> {dst}: {r['blocks']} blocks, format {r['format']}{note}")


def cmd_validate(a):
    bad = False
    for f in a.files:
        report, _ = S.validate(Path(f).read_text(encoding="utf-8"))
        text = S.format_problems(report, f)
        if text:
            print(text)
        n_e, n_w = len(report["errors"]), len(report["warnings"])
        status = "valid" if report["valid"] else "INVALID"
        print(f"{f}: {status} ({n_e} error(s), {n_w} warning(s)"
              + (f", {report['blocks']} blocks" if report["blocks"] is not None else "") + ")")
        bad |= not report["valid"]
    sys.exit(1 if bad else 0)


def cmd_compile(a):
    src = Path(a.input)
    dst = Path(a.output) if a.output else src.with_suffix(".flo")
    data, report = S.compile(src.read_text(encoding="utf-8"))
    text = S.format_problems(report, str(src))
    if text:
        print(text, file=sys.stderr)
    if data is None:
        sys.exit(f"{src}: not compiled ({len(report['errors'])} error(s))")
    dst.write_bytes(data)
    print(f"{src} -> {dst}: {report['blocks']} blocks, {len(data)} bytes")


def cmd_check(a):
    bad = 0
    for f in a.files:
        data = Path(f).read_bytes()
        try:
            flow = codec.decode(data)
            ok1 = codec.encode(flow) == data
            d, _ = D.decompile(flow)
            ok2 = codec.encode(D.compile_doc(yaml.safe_load(S.dump_yaml(d)))) == data
        except Exception as ex:  # noqa: BLE001
            print(f"FAIL {f}: {ex}")
            bad += 1
            continue
        status = "OK  " if ok1 and ok2 else "FAIL"
        bad += status == "FAIL"
        print(f"{status} {f}: binary round-trip {'ok' if ok1 else 'DIFFERS'}, "
              f"YAML round-trip {'ok' if ok2 else 'DIFFERS'}, {len(flow.statements)} blocks")
    sys.exit(1 if bad else 0)


def cmd_blocks(a):
    from . import reference as R
    for b in R.search_blocks(a.search or "", limit=1000):
        print(f"{b['name']:<32} {b['group'] or '':<22} {b['summary'] or ''}")


def cmd_doc(a):
    from . import reference as R
    text = R.block_markdown(a.name) or R.function_markdown(a.name)
    if text is None:
        hits = R.search_blocks(a.name, limit=8)
        sys.exit(f"no block or function named {a.name!r}"
                 + (f"; did you mean: {', '.join(h['name'] for h in hits)}" if hits else ""))
    print(text)


def cmd_new(a):
    from . import reference as R
    text = R.NEW_FLOW_TEMPLATE
    if a.output:
        Path(a.output).write_text(text, encoding="utf-8")
        print(f"wrote {a.output}")
    else:
        print(text, end="")


def cmd_serve(a):
    from . import web
    web.serve(a.host, a.port)


def main(argv=None):
    p = argparse.ArgumentParser(prog="flo", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("decompile", help=".flo -> YAML")
    s.add_argument("input")
    s.add_argument("-o", "--output")
    s.set_defaults(fn=cmd_decompile)
    s = sub.add_parser("validate", help="check YAML files")
    s.add_argument("files", nargs="+")
    s.set_defaults(fn=cmd_validate)
    s = sub.add_parser("compile", help="YAML -> .flo")
    s.add_argument("input")
    s.add_argument("-o", "--output")
    s.set_defaults(fn=cmd_compile)
    s = sub.add_parser("check", help="verify .flo round trips")
    s.add_argument("files", nargs="+")
    s.set_defaults(fn=cmd_check)
    s = sub.add_parser("blocks", help="list/search block types")
    s.add_argument("search", nargs="?")
    s.set_defaults(fn=cmd_blocks)
    s = sub.add_parser("doc", help="documentation of a block or function")
    s.add_argument("name")
    s.set_defaults(fn=cmd_doc)
    s = sub.add_parser("fields", help="(alias of doc)")
    s.add_argument("name")
    s.set_defaults(fn=cmd_doc)
    s = sub.add_parser("new", help="new flow template")
    s.add_argument("-o", "--output")
    s.set_defaults(fn=cmd_new)
    s = sub.add_parser("serve", help="run the website + HTTP API")
    s.add_argument("--host", default=os.environ.get("HOST", "127.0.0.1"))
    s.add_argument("--port", type=int, default=int(os.environ.get("PORT", "8765")))
    s.set_defaults(fn=cmd_serve)
    a = p.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
