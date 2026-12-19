"""Run with:  .venv/bin/python -m unittest discover -s tests -v"""
import unittest
from pathlib import Path

import yaml

from automate_flo import codec, doc as D, expr as X
from automate_flo.service import dump_yaml

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "sample"
FIXTURE = Path(__file__).parent / "fixtures" / "steps_example.yaml"


def enc(e):
    w = codec.Writer()
    w.write_object(e)
    return w.bytes()


def shape(e):
    """Compact structural view of an expression for precedence tests."""
    if isinstance(e, codec.Obj):
        t = e.type_id
        a = list(e.values())
        if t == X.NUM:
            return X.format_number(a[0])
        if t == X.VAR:
            return a[0]
        if t == X.STR:
            return repr(a[0])
        if t in X.BINARY:
            return f"({shape(a[0])} {X.BINARY[t]} {shape(a[1])})"
        if t in X.UNARY:
            return f"({X.UNARY[t]}{shape(a[0])})"
        if t == X.TERNARY:
            return f"({shape(a[0])} ? {shape(a[1])} : {shape(a[2])})"
        if t == X.PAREN:
            return f"[{shape(a[0])}]"
        if t == X.SUBSCRIPT:
            return f"{shape(a[0])}@{shape(a[1])}"
        return X.to_text(e)
    return repr(e)


class Expressions(unittest.TestCase):
    ROUNDTRIP = [
        '1', '3600', '0.5', '1.0E-4', '1.5E10', '1.0E20', '-12345678901234567890n', '0x1F', '0b101', '12345678901234567890n', '0xFFn',
        '"hello"', '"tab\\tnew\\nline \\"q\\" \\\\ \\{brace}"', '"\\u00e9t\\u00e9"',
        'x', 'Now', 'Pi', 'NaN', 'Infinity', 'null',
        'a + b * c', '(a + b) * c', 'a - b - c', 'a - (b - c)', '-x', '!a && b || c',
        '#list', '++x', '~x', 'a ? b : c ? d : e', 'a[0][1]', 'a ++ b ++ "c"',
        'x << 2 >> 1 >>> 3', 'a & b | c ^ d', 'a = b', 'a != b', 'a <= b', 'a // b % c',
        '[1, 2, [3]]', '[]', '{}', '{"a": 1, "b": [x]}', '{"n" as Int: count}',
        'jsonEncode({"type": "steps", "count": steps, "ts": Now})',
        'matches(resp, "ok.*")', 'max(1, 2, 3)', 'concat("a", "b")', 'substr(s, 1)',
        '"Documents/rejected-{Now}.txt"', '"a{x}b{y}c"', '"{}"', '"{Now;dateFormat;yyyy-MM-dd}"',
        '"{n;numberFormat;0.00} items"',
    ]

    def test_print_parse_roundtrip(self):
        for src in self.ROUNDTRIP:
            with self.subTest(src=src):
                e = X.parse(src)
                text = X.to_text(e)
                self.assertEqual(enc(X.parse(text)), enc(e), text)

    def test_canonical_text(self):
        for src in ['a + b * c', 'jsonEncode({"type": "steps"})', '"a{x}b"', 'x ? 1 : 2']:
            self.assertEqual(X.to_text(X.parse(src)), src)

    def test_precedence(self):
        cases = {
            "1 + 2 * 3": "(1 + (2 * 3))",
            "a - b - c": "((a - b) - c)",
            "-a[0]": "(-a@0)",
            "a = b && c < d": "((a = b) && (c < d))",
            "a || b && c": "(a || (b && c))",
            "a ? b : c ? d : e": "(a ? b : (c ? d : e))",
            "a ++ b + c": "((a ++ b) + c)",
            "(1 + 2) * 3": "([(1 + 2)] * 3)",
            "a & b = c": "(a & (b = c))",
            "a == b": "(a = b)",
            "2 \u00d7 3 \u2212 1": "((2 * 3) - 1)",
        }
        for src, want in cases.items():
            with self.subTest(src=src):
                self.assertEqual(shape(X.parse(src)), want)

    def test_no_constant_folding(self):
        e = X.parse("-5")
        self.assertEqual(e.type_id, 131)  # negate(5), like the app

    def test_errors(self):
        for bad in ['', '1 +', '"open', 'f(1)', 'jsonEncod(1)', 'concat(1)', 'substr()', '(1', '{"a" 1}', '{"a" as Nope: 1}', '1e5']:
            with self.subTest(bad=bad), self.assertRaises(X.ExprError):
                X.parse(bad)

    def test_java_double_format(self):
        for d, want in [(0.5, "0.5"), (1e-4, "1.0E-4"), (1.5e10, "15000000000"), (1e20, "1.0E20"), (123.25, "123.25"),
                        (3600.0, "3600"), (1e7 + 0.5, "1.00000005E7"), (0.001, "0.001")]:
            self.assertEqual(X.format_number(d), want)


class FixtureFlow(unittest.TestCase):
    def test_compile_decompile_compile(self):
        d = yaml.safe_load(FIXTURE.read_text())
        data = codec.encode(D.compile_doc(d))
        flow = codec.decode(data)
        self.assertEqual(codec.encode(flow), data)
        d2, fallbacks = D.decompile(flow)
        self.assertEqual(fallbacks, 0)
        self.assertEqual(codec.encode(D.compile_doc(yaml.safe_load(dump_yaml(d2)))), data)
        types = [s.type_name for s in flow.statements]
        self.assertEqual(types, ["FlowBeginning", "Pedometer", "HttpRequest", "Delay"])

    def test_helpful_errors(self):
        base = yaml.safe_load(FIXTURE.read_text())
        bad = yaml.safe_load(FIXTURE.read_text())
        bad["blocks"][1]["onComplete"] = 99
        with self.assertRaisesRegex(D.DocError, "no block with id 99"):
            D.compile_doc(bad)
        bad = yaml.safe_load(FIXTURE.read_text())
        bad["blocks"][3]["durashun"] = 5
        with self.assertRaisesRegex(D.DocError, "unknown field 'durashun'"):
            D.compile_doc(bad)
        bad = yaml.safe_load(FIXTURE.read_text())
        bad["blocks"][0]["block"] = "NoSuchBlock"
        with self.assertRaisesRegex(D.DocError, "unknown block type"):
            D.compile_doc(bad)
        self.assertTrue(D.compile_doc(base))


@unittest.skipUnless(SAMPLES.is_dir(), "private samples not present")
class RealSamples(unittest.TestCase):
    def test_byte_exact_roundtrips(self):
        files = sorted(SAMPLES.glob("*.flo"))
        self.assertTrue(files)
        for f in files:
            with self.subTest(f=f.name):
                data = f.read_bytes()
                flow = codec.decode(data)
                self.assertEqual(codec.encode(flow), data)
                d, _ = D.decompile(flow)
                self.assertEqual(codec.encode(D.compile_doc(yaml.safe_load(dump_yaml(d)))), data)

    def test_edit_matches_app_output(self):
        """Editing Steps.flo's delay to 2h in YAML == the app's own Steps-2hours.flo."""
        a, b = SAMPLES / "Steps.flo", SAMPLES / "Steps-2hours.flo"
        if not (a.exists() and b.exists()):
            self.skipTest("Steps samples missing")
        d, _ = D.decompile(codec.decode(a.read_bytes()))
        d["flow"]["format"] = 115
        delay = next(blk for blk in d["blocks"] if blk["block"] == "Delay")
        self.assertEqual(delay["duration"], 3600)
        delay["duration"] = 7200
        self.assertEqual(codec.encode(D.compile_doc(d)), b.read_bytes())


if __name__ == "__main__":
    unittest.main()


# ---------------------------------------------------------------------------
# validator, authoring conveniences, docs, HTTP API
# ---------------------------------------------------------------------------
import json  # noqa: E402
import re  # noqa: E402
import threading  # noqa: E402
import urllib.error  # noqa: E402
import urllib.request  # noqa: E402

from automate_flo import service as S, reference as REF  # noqa: E402

LLM_FLOW = """\
blocks:
- id: start
  block: FlowBeginning
  onComplete: wait
- id: wait
  block: Delay
  continuity: Exact
  duration: 900
  wakeup: true
  onComplete: post
- id: post
  block: HttpRequest
  url: https://example.com/hook
  method: POST
  bodyPart: '=jsonEncode({"ts": Now})'
  saveResponse: Save to variable as text
  varResponseBody: resp
  onComplete: wait
"""

BROKEN_FLOW = """\
blocks:
- id: start
  block: FlowBeginning
  onComplete: wiat
- id: wait
  block: Dellay
- id: post
  block: HttpRequest
  method: FETCH
  bodyPart: '=jsonEncode({"steps": count)'
  timout: 10
- id: orphan
  block: ToastShow
  message: '="hi {nobody}"'
"""


class Validator(unittest.TestCase):
    def test_labels_layout_titles_booleans(self):
        report, data = S.validate(LLM_FLOW)
        self.assertTrue(report["valid"], report)
        self.assertEqual(report["warnings"], [])
        self.assertEqual(report["labels"], {"start": 1, "wait": 2, "post": 3})
        d, _ = D.decompile(codec.decode(data))
        delay = d["blocks"][1]
        self.assertEqual((delay["continuity"], delay["wakeup"]), (1, 1))  # title / true -> values
        self.assertEqual(d["blocks"][2]["saveResponse"], 1)
        ats = [tuple(b["at"]) for b in d["blocks"]]
        self.assertEqual(len(set(ats)), 3)  # automatic, non-overlapping positions

    def test_all_errors_with_lines(self):
        report, data = S.validate(BROKEN_FLOW)
        self.assertFalse(report["valid"])
        self.assertIsNone(data)
        errs = {(p["line"], p["field"]) for p in report["errors"]}
        self.assertEqual(errs, {(4, "onComplete"), (6, "block"), (10, "bodyPart"), (11, "timout")})
        warns = " ".join(p["message"] for p in report["warnings"])
        self.assertIn("FETCH", warns)
        self.assertIn("not reachable", warns)
        self.assertIn("'nobody'", warns)
        self.assertIn("Delay", next(p["message"] for p in report["errors"] if p["field"] == "block"))

    def test_yaml_syntax_error(self):
        report, _ = S.validate("blocks:\n- id: a\n  block: ToastShow\n  message: =\"a: b\"\n")
        self.assertFalse(report["valid"])
        self.assertEqual(report["errors"][0]["line"], 4)
        self.assertIn("single quotes", report["errors"][0]["message"])

    def test_function_arity(self):
        with self.assertRaisesRegex(X.ExprError, "at least 2"):
            X.parse("substr()")


class Preview(unittest.TestCase):
    def test_graph_with_labels_and_auto_layout(self):
        g = S.preview(LLM_FLOW)
        self.assertEqual(g["errors"], [])
        self.assertEqual([(n["id"], n["label"], n["block"]) for n in g["nodes"]],
                         [(1, "start", "FlowBeginning"), (2, "wait", "Delay"), (3, "post", "HttpRequest")])
        self.assertEqual({(e["from"], e["to"], e["field"]) for e in g["edges"]},
                         {(1, 2, "onComplete"), (2, 3, "onComplete"), (3, 2, "onComplete")})
        self.assertTrue(all(not n["placed"] and n["x"] is not None for n in g["nodes"]))
        self.assertEqual(len({(n["x"], n["y"]) for n in g["nodes"]}), 3)
        start, wait, post = g["nodes"]
        self.assertEqual([p["label"] for p in start["ports"]], ["GO"])
        self.assertEqual(wait["detail"], "15m")
        self.assertIn({"name": "duration", "label": "Duration", "value": "900 (15m)", "output": False}, wait["fields"])
        self.assertTrue(post["detail"].startswith("https://example.com/hook"))
        self.assertIn(("varResponseBody", True), [(f["name"], f["output"]) for f in post["fields"]])

    def test_decision_ports_and_fixture(self):
        g = S.preview(FIXTURE.read_text())
        self.assertEqual(len(g["nodes"]), 4)
        self.assertTrue(all(n["placed"] for n in g["nodes"]))
        self.assertEqual(next(n for n in g["nodes"] if n["block"] == "Delay")["detail"], "2h")
        ports = S._ports(D.BY_DISPLAY["FileExists"])
        self.assertEqual([(p["label"], p["side"]) for p in ports], [("YES", "bottom"), ("NO", "right")])

    def test_broken_flow_still_drawn(self):
        g = S.preview(BROKEN_FLOW)
        self.assertEqual([n["block"] for n in g["nodes"]], ["FlowBeginning", "HttpRequest", "ToastShow", "Dellay"])
        broken = g["nodes"][-1]
        self.assertTrue(broken["broken"])
        self.assertEqual((broken["label"], broken["errors"]), ("wait", 1))
        self.assertEqual(g["edges"], [])                       # start -> 'wiat' cannot be resolved
        self.assertEqual(g["nodes"][0]["errors"], 1)
        self.assertTrue(all("node" in p for p in g["errors"]))

    def test_yaml_syntax_error(self):
        g = S.preview("blocks: [")
        self.assertEqual((g["nodes"], g["edges"]), ([], []))
        self.assertEqual(g["errors"][0]["line"], 1)

    @unittest.skipUnless((SAMPLES / "App tracking.flo").exists(), "private samples not present")
    def test_real_flow(self):
        y = S.decompile((SAMPLES / "App tracking.flo").read_bytes())["yaml"]
        g = S.preview(y)
        self.assertEqual((len(g["nodes"]), len(g["edges"]), g["errors"]), (27, 39, []))


class RequestLogging(unittest.TestCase):
    def test_problem_categories(self):
        from automate_flo import obs
        cases = {
            "invalid YAML: mapping values are not allowed here": "yaml_syntax",
            "unknown block type 'HttpPost'; did you mean HttpRequest?": "unknown_block",
            "unknown field 'timout' for HttpRequest; valid fields: ...": "unknown_field",
            "no block with id 'wiat'": "bad_link",
            "expression error: unexpected ')' at 12": "expression",
            "duplicate block id 'a'": "block_id",
            "'FETCH' is not one of the allowed values: GET, POST": "bad_choice",
            "variable 'x' is used but no block sets it": "unset_variable",
            "block is not reachable from any FlowBeginning (no arrow leads to it)": "unreachable",
            "internal error: KeyError('secret')": "internal",
            "something new": "other",
        }
        for msg, cat in cases.items():
            self.assertEqual(obs.problem_category(msg), cat, msg)
        report, _ = S.validate(BROKEN_FLOW)
        summary = obs.report_summary(report)
        self.assertEqual(summary["unknown_blocks"], ["Dellay"])
        self.assertEqual(summary["unknown_fields"], ["timout"])
        self.assertNotIn("other", summary["problems"])   # every message the compiler writes has a category

    def test_flo_errors_and_clients(self):
        from automate_flo import obs
        for data, expect in ((b"nope", {"failure": "bad_magic"}),
                             (b"LAFl\x00\x73\x02\x01\xfe\x7f", {"failure": "unknown_type", "type_id": 8191}),
                             (b"LAFl\x00\x73", {"failure": "truncated"})):
            with self.assertRaises(codec.FloError) as cm:
                codec.decode(data)
            self.assertEqual(obs.flo_error_summary(cm.exception), expect)
        self.assertEqual(obs.client_kind({"X-Client": "web", "User-Agent": "Mozilla/5.0"}), "web")
        self.assertEqual(obs.client_kind({"User-Agent": "Mozilla/5.0 (Linux; Android 14)"}), "browser")
        self.assertEqual(obs.client_kind({"User-Agent": "python-requests/2.32"}), "python-requests")
        self.assertEqual(obs.client_kind({}), "unknown")


class Examples(unittest.TestCase):
    def test_examples_are_clean(self):
        files = sorted((ROOT / "examples").glob("*.yaml"))
        self.assertTrue(files)
        for f in files:
            report, data = S.validate(f.read_text())
            self.assertTrue(report["valid"], (f.name, report["errors"]))
            self.assertEqual(report["warnings"], [], f.name)
            self.assertEqual(S.decompile(data)["exact_roundtrip"], True, f.name)

    def test_update_notifier(self):
        report, data = S.validate((ROOT / "examples" / "automate_update_notifier.yaml").read_text())
        flow = codec.decode(data)
        names = [D.DISPLAY[s.type_id] for s in flow.statements]
        self.assertEqual(names, ["FlowBeginning", "AtomicLoad", "AppInstalled", "ExpressionDecision",
                                 "NotificationShow", "VariableAssign", "AtomicStore", "Delay"])
        check = flow.statements[2]
        self.assertEqual((list(check["packageName"].values())[0], check["continuity"]), ("com.llamalab.automate", 0))


class Docs(unittest.TestCase):
    def test_reference_coverage(self):
        self.assertEqual(len(REF.blocks()), 419)
        self.assertEqual(len(REF.functions()), 104)
        info = REF.block_info("Delay")
        cont = next(f for f in info["fields"] if f["name"] == "continuity")
        self.assertEqual(cont["default"], "1")
        self.assertEqual({c["title"] for c in cont["choices"]}, {"Exact", "Inexact"})
        self.assertIn("seconds", next(f for f in info["fields"] if f["name"] == "duration")["value"])
        self.assertEqual(info["url"], "https://llamalab.com/automate/doc/block/delay.html")

    def test_no_llamalab_prose(self):
        """Only facts + links: LlamaLab's help text must not be redistributed."""
        blob = (ROOT / "automate_flo" / "reference.json").read_text()
        docs = "".join(p.read_text() for p in (ROOT / "docs").glob("*.md"))
        for phrase in ("An action block that delays", "Translates the", "fiber will pause",
                       "A flow is the", "duration of the delay in seconds"):
            self.assertNotIn(phrase, blob)
            self.assertNotIn(phrase, docs)

    def test_templates_validate(self):
        """Every block's template (with arrows removed) is accepted by the validator."""
        for name in REF.blocks():
            tpl = re.sub(r"\n  on\w+: <next block id>.*", "", REF.block_template(name))
            tpl = re.sub(r"\n  (labels|taker): <next block id>.*", "", tpl)
            report, _ = S.validate("blocks:\n" + tpl + "\n")
            with self.subTest(block=name):
                self.assertEqual(report["errors"], [])

    def test_guide_examples_validate(self):
        text = (ROOT / "docs" / "AUTHORING.md").read_text()
        examples = [m for m in re.findall(r"```yaml\n(.*?)```", text, re.S) if "blocks:" in m]
        self.assertGreaterEqual(len(examples), 2)
        for y in examples:
            report, _ = S.validate(y)
            self.assertTrue(report["valid"], report)
            self.assertEqual(report["warnings"], [])


class HttpApi(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from automate_flo import web
        cls.httpd = web.make_server("127.0.0.1", 0)
        cls.base = f"http://127.0.0.1:{cls.httpd.server_address[1]}"
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def call(self, path, body=None, ctype="application/x-yaml"):
        req = urllib.request.Request(self.base + path, data=body,
                                     headers={"Content-Type": ctype} if body is not None else {})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, r.headers.get("Content-Type"), r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.headers.get("Content-Type"), e.read()

    def test_three_operations(self):
        code, _, body = self.call("/api/validate", LLM_FLOW.encode())
        self.assertEqual(code, 200)
        self.assertTrue(json.loads(body)["valid"])
        code, ctype, flo = self.call("/api/compile?name=x", LLM_FLOW.encode())
        self.assertEqual((code, ctype), (200, "application/octet-stream"))
        self.assertEqual(flo, S.compile(LLM_FLOW)[0])
        code, _, body = self.call("/api/decompile", flo, "application/octet-stream")
        self.assertEqual(code, 200)
        y = json.loads(body)["yaml"]
        self.assertEqual(self.call("/api/compile", y.encode())[2], flo)  # round trip through the API

    def test_errors_and_json_forms(self):
        code, _, body = self.call("/api/compile", BROKEN_FLOW.encode())
        self.assertEqual(code, 422)
        self.assertEqual(len(json.loads(body)["errors"]), 4)
        code, _, body = self.call("/api/compile?format=json", json.dumps({"yaml": LLM_FLOW}).encode(), "application/json")
        self.assertEqual(code, 200)
        import base64
        self.assertTrue(base64.b64decode(json.loads(body)["flo_base64"]).startswith(b"LAFl"))
        code, _, body = self.call("/api/decompile", b"nope", "application/octet-stream")
        self.assertEqual(code, 422)

    def test_lookups_and_pages(self):
        code, _, body = self.call("/api/blocks?q=battery")
        self.assertIn("BatteryLevel", [b["name"] for b in json.loads(body)])
        code, _, body = self.call("/api/blocks/Dlay")
        self.assertEqual(code, 404)
        self.assertIn("Delay", json.loads(body)["did_you_mean"])
        code, ctype, body = self.call("/api/preview", LLM_FLOW.encode())
        self.assertEqual((code, ctype), (200, "application/json; charset=utf-8"))
        self.assertEqual(len(json.loads(body)["edges"]), 3)
        for path in ("/", "/static/preview.js", "/llms.txt", "/docs/AUTHORING", "/docs/API.md", "/api/functions/jsonEncode"):
            self.assertEqual(self.call(path)[0], 200, path)

    def test_mobile_menu_and_cache_headers(self):
        from automate_flo import web
        for path in ("/", "/docs/API"):
            req = urllib.request.urlopen(self.base + path)
            html = req.read().decode()
            self.assertEqual(req.headers["Cache-Control"], "no-cache")
            self.assertIn('class="menu-btn"', html)
            self.assertIn(f"/static/site.css?v={web.ASSET_VERSION}", html)
        r = urllib.request.urlopen(f"{self.base}/static/site.css?v={web.ASSET_VERSION}")
        self.assertIn("immutable", r.headers["Cache-Control"])
        self.assertEqual(urllib.request.urlopen(self.base + "/static/site.css").headers["Cache-Control"], "no-cache")


    def test_request_log_never_contains_flow_data(self):
        import contextlib
        import io
        secret_flow = LLM_FLOW.replace("https://example.com/hook", "https://SECRET-HOST.example/x") \
            .replace('{"ts": Now}', '{"token": "SECRET-TOKEN"}')
        broken = BROKEN_FLOW.replace("count", "SECRET_VAR")
        import time
        time.sleep(0.2)          # the server logs after responding: let earlier tests' lines finish
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.call("/api/validate", secret_flow.encode())
            self.call("/api/validate", broken.encode())
            _, _, flo = self.call("/api/compile?name=SECRET-NAME", secret_flow.encode())
            self.call("/api/decompile?name=SECRET-FILE.flo", flo, "application/octet-stream")
            self.call("/api/preview", broken.encode())
            self.call("/api/blocks?q=SECRET-SEARCH")
            self.call("/nowhere?SECRET-QUERY=1")
            for _ in range(40):  # ... and wait for this test's last line
                if buf.getvalue().count('"event":"request"') >= 7:
                    break
                time.sleep(0.05)
        lines = [json.loads(x) for x in buf.getvalue().splitlines() if x.startswith("{")]
        self.assertEqual(len(lines), 7)
        self.assertNotIn("SECRET", buf.getvalue())
        by_route = {}
        for ev in lines:
            by_route.setdefault(ev["route"], []).append(ev)
            self.assertEqual(ev["event"], "request")
            self.assertTrue({"ts", "method", "status", "ms", "client"} <= ev.keys())
        validate_ok, validate_bad = by_route["/api/validate"]
        self.assertTrue(validate_ok["valid"])
        self.assertEqual(validate_bad["unknown_blocks"], ["Dellay"])
        self.assertEqual(by_route["/api/decompile"][0]["block_types"], ["Delay", "FlowBeginning", "HttpRequest"])
        self.assertTrue(by_route["/api/decompile"][0]["exact_roundtrip"])
        self.assertEqual(by_route["/nowhere"][0]["status"], 404)
