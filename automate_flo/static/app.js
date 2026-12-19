"use strict";
const $ = (id) => document.getElementById(id);
const ed = $("yaml"), gutter = $("gutter"), statusEl = $("status"), problemsEl = $("problems");
let lastValid = false, tab = "blocks", timer = null, seq = 0;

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
  const r = await fetch("/api/validate", { method: "POST", headers: { "Content-Type": "application/x-yaml" }, body: text });
  const report = await r.json();
  if (my === seq) showReport(report);
}

function esc(s) {
  return String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
}

function showReport(rep) {
  problemsEl.innerHTML = "";
  if (!rep) { lastValid = false; $("download").disabled = true; statusEl.textContent = ""; statusEl.className = "status"; return; }
  lastValid = rep.valid;
  $("download").disabled = !rep.valid;
  const ne = rep.errors.length, nw = rep.warnings.length;
  statusEl.className = "status " + (rep.valid ? (nw ? "warn" : "ok") : "bad");
  statusEl.textContent = rep.valid
    ? `✓ valid · ${rep.blocks} block${rep.blocks === 1 ? "" : "s"}${nw ? ` · ${nw} warning${nw > 1 ? "s" : ""}` : ""}`
    : `✗ ${ne} error${ne > 1 ? "s" : ""}${nw ? `, ${nw} warning${nw > 1 ? "s" : ""}` : ""}`;
  for (const p of [...rep.errors, ...rep.warnings]) {
    const li = document.createElement("div");
    li.className = "problem " + p.severity;
    const where = [p.block ? `block ${p.block}` : "", p.field && !["id", "block"].includes(p.field) ? p.field : ""].filter(Boolean).join(" · ");
    li.innerHTML = `<span class="ln">${p.line ? "line " + p.line : ""}</span>` +
      `<span class="sev">${p.severity}</span>` +
      `<span class="msg">${where ? `<b>${esc(where)}</b> — ` : ""}${esc(p.message)}</span>`;
    if (p.line) li.addEventListener("click", () => gotoLine(p.line));
    problemsEl.appendChild(li);
  }
}

// ---------- open / new / download ----------
async function openFile(file) {
  const base = file.name.replace(/\.(flo|ya?ml)$/i, "");
  $("name").value = base || "flow";
  if (/\.ya?ml$/i.test(file.name)) { setText(await file.text()); return; }
  const r = await fetch("/api/decompile?name=" + encodeURIComponent(file.name), {
    method: "POST", headers: { "Content-Type": "application/octet-stream" }, body: await file.arrayBuffer() });
  const out = await r.json();
  if (!r.ok) { statusEl.className = "status bad"; statusEl.textContent = out.error || "could not read file"; return; }
  setText(out.yaml);
}

$("file").addEventListener("change", (e) => { if (e.target.files[0]) openFile(e.target.files[0]); e.target.value = ""; });
$("new").addEventListener("click", async () => {
  if (ed.value.trim() && !confirm("Replace the current YAML with a new flow?")) return;
  $("name").value = "new_flow";
  setText(await (await fetch("/api/template")).text());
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
  const r = await fetch("/api/compile?name=" + encodeURIComponent(name), {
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
  const r = await fetch(`/api/${tab}?q=${encodeURIComponent(q)}&limit=60`);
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
      fetch(`/api/blocks/${encodeURIComponent(name)}?format=html`).then((r) => r.text()),
      fetch(`/api/blocks/${encodeURIComponent(name)}`).then((r) => r.json())]);
    det.innerHTML = `<button class="btn primary insert">Insert template</button>` + html;
    det.querySelector(".insert").addEventListener("click", () => insertTemplate(info.template));
  } else {
    const info = await fetch(`/api/functions/${encodeURIComponent(name)}?format=markdown`).then((r) => r.text());
    det.innerHTML = `<pre class="fn">${esc(info)}</pre>`;
  }
  det.scrollTop = 0;
}

function insertTemplate(tpl) {
  let text = ed.value;
  if (!/(^|\n)blocks:\s*(\n|$)/.test(text)) text = (text.trim() ? text.replace(/\s*$/, "\n") : "flow:\n  format: 115\n") + "blocks:\n";
  if (!text.endsWith("\n")) text += "\n";
  ed.value = text + tpl.replace(/<next block id>/g, "") + "\n";
  updateGutter();
  ed.scrollTop = ed.scrollHeight;
  validate();
}

updateGutter();
search();
