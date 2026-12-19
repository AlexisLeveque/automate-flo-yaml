"use strict";
const $ = (id) => document.getElementById(id);
// every call to our own API says it comes from the website (the server logs counts per client kind)
const api = (url, opts = {}) => fetch(url, { ...opts, headers: { ...(opts.headers || {}), "X-Client": "web" } });
const ed = $("yaml"), gutter = $("gutter"), statusEl = $("status"), problemsEl = $("problems");
let lastValid = false, tab = "blocks", timer = null, seq = 0;
let view = "yaml", lastReport = null, previewSeq = 0, previewText = null;

// ---------- editor ----------
function updateGutter() {
  const n = ed.value.split("\n").length;
  let s = "";
  for (let i = 1; i <= n; i++) s += i + "\n";
  gutter.textContent = s;
  gutter.scrollTop = ed.scrollTop;
}
ed.addEventListener("scroll", () => { gutter.scrollTop = ed.scrollTop; });
ed.addEventListener("input", () => { updateGutter(); scheduleValidate(); });
ed.addEventListener("keydown", (e) => {
  if (e.key === "Tab") {           // two spaces instead of focus change
    e.preventDefault();
    ed.setRangeText("  ", ed.selectionStart, ed.selectionEnd, "end");
    ed.dispatchEvent(new Event("input"));
  }
});

function gotoLine(line) {
  const lines = ed.value.split("\n");
  let pos = 0;
  for (let i = 0; i < line - 1 && i < lines.length; i++) pos += lines[i].length + 1;
  ed.focus();
  ed.setSelectionRange(pos, pos + (lines[line - 1] || "").length);
  const lh = parseFloat(getComputedStyle(ed).lineHeight) || 18;
  ed.scrollTop = Math.max(0, (line - 4) * lh);
}

function setText(text) {
  ed.value = text;
  updateGutter();
  validate();
  if (view === "preview") refreshPreview();
}

// ---------- YAML / preview switch ----------
function setView(v) {
  view = v;
  document.querySelectorAll(".seg button").forEach((b) => {
    b.classList.toggle("on", b.dataset.view === v);
    b.setAttribute("aria-selected", String(b.dataset.view === v));
  });
  $("editorview").hidden = v !== "yaml";
  $("previewview").hidden = v !== "preview";
  $("zoombar").hidden = v !== "preview";
  $("viewhint").textContent = v === "preview" ? "Read-only · drag to pan, scroll to zoom, click a block for details" : "";
  try { localStorage.setItem("view", v); } catch (_) { /* private mode */ }
  if (v === "preview") refreshPreview();
  else if (lastReport) renderProblems([...lastReport.errors, ...lastReport.warnings]);
}
document.querySelectorAll(".seg button").forEach((b) => b.addEventListener("click", () => setView(b.dataset.view)));
$("zoomin").addEventListener("click", () => FlowPreview.zoom(1.25));
$("zoomout").addEventListener("click", () => FlowPreview.zoom(0.8));
$("zoomfit").addEventListener("click", () => FlowPreview.fit());

function openLine(line) {
  setView("yaml");
  gotoLine(line);
}

function previewMessage(html) {
  const m = $("previewmsg");
  m.hidden = !html;
  m.innerHTML = html || "";
}

async function refreshPreview() {
  const text = ed.value;
  if (!text.trim()) {
    previewText = null;
    FlowPreview.render({ nodes: [], edges: [], errors: [], warnings: [] });
    previewMessage("Nothing to preview yet: open a <b>.flo</b> file, drop one here, or click <b>New flow</b>.");
    return;
  }
  const same = text === previewText;
  const my = ++previewSeq;
  const r = await api("/api/preview", { method: "POST", headers: { "Content-Type": "application/x-yaml" }, body: text });
  const g = await r.json();
  if (my !== previewSeq || view !== "preview") return;
  if (!r.ok) { previewMessage(esc(g.error || "preview failed")); return; }
  previewText = text;
  FlowPreview.render(g, { fit: !same });
  renderProblems([...g.errors, ...g.warnings]);
  if (!g.nodes.length) {
    const syntax = g.errors.find((p) => /invalid YAML/.test(p.message));
    previewMessage(syntax ? `The YAML cannot be read${syntax.line ? ` (line ${syntax.line})` : ""}. ` +
      `<a href="#" data-line="${syntax.line || 1}">Fix it in the YAML view</a>.` : "This flow has no blocks.");
    const a = $("previewmsg").querySelector("a");
    if (a) a.addEventListener("click", (e) => { e.preventDefault(); openLine(Number(a.dataset.line)); });
  } else previewMessage(g.errors.length
    ? `${g.errors.length} error${g.errors.length > 1 ? "s" : ""}: blocks or links that cannot be read are missing or shown dashed.` : "");
}

// ---------- validate ----------
function scheduleValidate() {
  clearTimeout(timer);
  timer = setTimeout(validate, 450);
}

async function validate() {
  const text = ed.value;
  if (!text.trim()) { showReport(null); return; }
  const my = ++seq;
  const r = await api("/api/validate", { method: "POST", headers: { "Content-Type": "application/x-yaml" }, body: text });
  const report = await r.json();
  if (my === seq) showReport(report);
}

function esc(s) {
  return String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
}

function showReport(rep) {
  lastReport = rep;
  if (view === "yaml" || !rep) problemsEl.innerHTML = "";
  if (!rep) { lastValid = false; $("download").disabled = true; statusEl.textContent = ""; statusEl.className = "status"; return; }
  lastValid = rep.valid;
  $("download").disabled = !rep.valid;
  const ne = rep.errors.length, nw = rep.warnings.length;
  statusEl.className = "status " + (rep.valid ? (nw ? "warn" : "ok") : "bad");
  statusEl.textContent = rep.valid
    ? `✓ valid · ${rep.blocks} block${rep.blocks === 1 ? "" : "s"}${nw ? ` · ${nw} warning${nw > 1 ? "s" : ""}` : ""}`
    : `✗ ${ne} error${ne > 1 ? "s" : ""}${nw ? `, ${nw} warning${nw > 1 ? "s" : ""}` : ""}`;
  if (view === "yaml") renderProblems([...rep.errors, ...rep.warnings]);
}

function renderProblems(list) {
  problemsEl.innerHTML = "";
  for (const p of list) {
    const li = document.createElement("div");
    li.className = "problem " + p.severity;
    const where = [p.block ? `block ${p.block}` : "", p.field && !["id", "block"].includes(p.field) ? p.field : ""].filter(Boolean).join(" · ");
    li.innerHTML = `<span class="ln">${p.line ? "line " + p.line : ""}</span>` +
      `<span class="sev">${p.severity}</span>` +
      `<span class="msg">${where ? `<b>${esc(where)}</b> — ` : ""}${esc(p.message)}</span>`;
    li.addEventListener("click", () => {
      if (view === "preview" && p.node != null) FlowPreview.select(p.node);
      else if (p.line) openLine(p.line);
    });
    problemsEl.appendChild(li);
  }
}

// ---------- open / new / download ----------
async function openFile(file) {
  const base = file.name.replace(/\.(flo|ya?ml)$/i, "");
  $("name").value = base || "flow";
  if (/\.ya?ml$/i.test(file.name)) { setText(await file.text()); return; }
  const r = await api("/api/decompile?name=" + encodeURIComponent(file.name), {
    method: "POST", headers: { "Content-Type": "application/octet-stream" }, body: await file.arrayBuffer() });
  const out = await r.json();
  if (!r.ok) { statusEl.className = "status bad"; statusEl.textContent = out.error || "could not read file"; return; }
  setText(out.yaml);
}

$("file").addEventListener("change", (e) => { if (e.target.files[0]) openFile(e.target.files[0]); e.target.value = ""; });
$("new").addEventListener("click", async () => {
  if (ed.value.trim() && !confirm("Replace the current YAML with a new flow?")) return;
  $("name").value = "new_flow";
  setText(await (await api("/api/template")).text());
});

function saveBlob(blob, filename) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = filename;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}

$("download").addEventListener("click", async () => {
  const name = ($("name").value || "flow").replace(/[^\w.-]+/g, "_");
  const r = await api("/api/compile?name=" + encodeURIComponent(name), {
    method: "POST", headers: { "Content-Type": "application/x-yaml" }, body: ed.value });
  if (!r.ok) { showReport(await r.json()); return; }
  saveBlob(await r.blob(), name + ".flo");
});
$("saveyaml").addEventListener("click", () => {
  saveBlob(new Blob([ed.value], { type: "application/x-yaml" }), ($("name").value || "flow") + ".yaml");
});

// drag & drop anywhere
let dragDepth = 0;
window.addEventListener("dragenter", (e) => { e.preventDefault(); dragDepth++; $("drop").hidden = false; });
window.addEventListener("dragleave", () => { if (--dragDepth <= 0) { dragDepth = 0; $("drop").hidden = true; } });
window.addEventListener("dragover", (e) => e.preventDefault());
window.addEventListener("drop", (e) => {
  e.preventDefault(); dragDepth = 0; $("drop").hidden = true;
  if (e.dataTransfer.files[0]) openFile(e.dataTransfer.files[0]);
});

// ---------- reference sidebar ----------
document.querySelectorAll(".tabs button").forEach((b) => b.addEventListener("click", () => {
  document.querySelectorAll(".tabs button").forEach((x) => x.classList.toggle("on", x === b));
  tab = b.dataset.tab;
  $("search").placeholder = tab === "blocks" ? "Search blocks (e.g. battery, http, notification)" : "Search functions (e.g. date, json, split)";
  search();
}));

let searchTimer = null;
$("search").addEventListener("input", () => { clearTimeout(searchTimer); searchTimer = setTimeout(search, 200); });

async function search() {
  const q = $("search").value;
  const r = await api(`/api/${tab}?q=${encodeURIComponent(q)}&limit=60`);
  const items = await r.json();
  const ul = $("results");
  ul.innerHTML = "";
  for (const it of items) {
    const li = document.createElement("li");
    li.innerHTML = `<b>${esc(it.name)}</b><span>${esc(it.summary || it.signature || "")}</span>`;
    li.addEventListener("click", () => show(it.name));
    ul.appendChild(li);
  }
}

async function show(name) {
  const det = $("detail");
  if (tab === "blocks") {
    const [html, info] = await Promise.all([
      api(`/api/blocks/${encodeURIComponent(name)}?format=html`).then((r) => r.text()),
      api(`/api/blocks/${encodeURIComponent(name)}`).then((r) => r.json())]);
    det.innerHTML = `<button class="btn primary insert">Insert template</button>` + html;
    det.querySelector(".insert").addEventListener("click", () => insertTemplate(info.template));
  } else {
    const info = await api(`/api/functions/${encodeURIComponent(name)}?format=markdown`).then((r) => r.text());
    det.innerHTML = `<pre class="fn">${esc(info)}</pre>`;
  }
  det.scrollTop = 0;
}

function insertTemplate(tpl) {
  setView("yaml");
  let text = ed.value;
  if (!/(^|\n)blocks:\s*(\n|$)/.test(text)) text = (text.trim() ? text.replace(/\s*$/, "\n") : "flow:\n  format: 115\n") + "blocks:\n";
  if (!text.endsWith("\n")) text += "\n";
  ed.value = text + tpl.replace(/<next block id>/g, "") + "\n";
  updateGutter();
  ed.scrollTop = ed.scrollHeight;
  validate();
}

function showDoc(name) {
  if (tab !== "blocks") document.querySelector('.tabs button[data-tab="blocks"]').click();
  show(name);
}

FlowPreview.init({ host: $("previewview"), inspector: $("inspector"), onOpenLine: openLine, onShowDoc: showDoc });
updateGutter();
search();
try { if (localStorage.getItem("view") === "preview") setView("preview"); } catch (_) { /* private mode */ }
