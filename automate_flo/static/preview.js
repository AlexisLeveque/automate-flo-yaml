"use strict";
// Read-only flow preview: draws the graph returned by POST /api/preview as SVG.
// Blocks sit on the flow's own grid (`at`), links leave from their output port
// and enter the target's IN port with right-angle routing. Pan by dragging,
// zoom with the wheel, pinch or the buttons. Nothing here edits the YAML.
const FlowPreview = (() => {
  const U = 24;                       // pixels per grid unit
  const W = 6 * U, H = 4 * U;         // block size
  const GAP = 14;                     // distance a link runs straight out of a port
  const SVGNS = "http://www.w3.org/2000/svg";
  const PORT_CLASS = { OK: "p-ok", GO: "p-ok", YES: "p-yes", NO: "p-no", FAIL: "p-no", NEW: "p-new" };

  let svg, vp, host, inspector, onOpenLine, onShowDoc, onSelect;
  let graph = null, byId = new Map(), selected = null;
  let view = { x: 0, y: 0, k: 1 };

  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  function init(opts) {
    host = opts.host; inspector = opts.inspector;
    onOpenLine = opts.onOpenLine; onShowDoc = opts.onShowDoc; onSelect = opts.onSelect || (() => {});
    svg = document.createElementNS(SVGNS, "svg");
    svg.setAttribute("class", "flow-canvas");
    svg.innerHTML = `<defs><pattern id="fp-grid" width="${U}" height="${U}" patternUnits="userSpaceOnUse">` +
      `<circle cx="1" cy="1" r="1" class="grid-dot"/></pattern></defs><g class="vp"></g>`;
    host.prepend(svg);
    vp = svg.querySelector(".vp");
    bindPanZoom();
    svg.addEventListener("pointerover", (e) => hover(e.target.closest(".node"), true));
    svg.addEventListener("pointerout", (e) => hover(e.target.closest(".node"), false));
    window.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && !host.hidden && selected != null) select(null);
    });
  }

  // ---------- layout ----------
  function layout(g) {
    const nodes = g.nodes.map((n) => ({ ...n }));
    const placed = nodes.filter((n) => n.x != null);
    let col = placed.length ? Math.max(...placed.map((n) => n.x)) + 10 : 0, row = 0;
    for (const n of nodes) if (n.x == null) { n.x = col; n.y = row; row += 6; }
    byId = new Map(nodes.map((n) => [n.id, n]));
    for (const n of nodes) {
      n.px = n.x * U; n.py = n.y * U;
      // expand list-valued ports (one connector per link)
      const ports = [];
      for (const p of n.ports) {
        if (!p.list) { ports.push({ ...p, key: p.field }); continue; }
        g.edges.filter((e) => e.from === n.id && e.field === p.field)
          .forEach((e) => ports.push({ ...p, key: `${p.field}.${e.index}`, label: String(e.index + 1) }));
      }
      const bottom = ports.filter((p) => p.side === "bottom"), right = ports.filter((p) => p.side !== "bottom");
      bottom.forEach((p, i) => { p.x = n.px + W * (i + 1) / (bottom.length + 1); p.y = n.py + H; p.dir = [0, 1]; });
      right.forEach((p, i) => { p.x = n.px + W; p.y = n.py + H * (i + 1) / (right.length + 1); p.dir = [1, 0]; });
      n.portAt = new Map(ports.map((p) => [p.key, p]));
      n.portList = ports;
      n.in = { x: n.px + W / 2, y: n.py };
    }
    return nodes;
  }

  function route(e, loopIdx) {
    const a = byId.get(e.from), b = byId.get(e.to);
    if (!a || !b) return null;
    const p = a.portAt.get(e.index == null ? e.field : `${e.field}.${e.index}`);
    if (!p) return null;
    const s = { x: p.x, y: p.y }, t = b.in;
    const p1 = { x: s.x + GAP * p.dir[0], y: s.y + GAP * p.dir[1] };
    const above = t.y - GAP;
    let pts;
    if (above >= p1.y) {
      if (p.dir[1]) pts = [s, { x: s.x, y: above }, { x: t.x, y: above }, t];
      else if (t.x > p1.x) pts = [s, { x: t.x, y: s.y }, t];
      else pts = [s, p1, { x: p1.x, y: above }, { x: t.x, y: above }, t];
    } else {   // goes back up: run around the right of both blocks
      const lane = Math.max(a.px, b.px) + W + GAP + 6 + (loopIdx % 5) * 6;
      pts = [s, p1, { x: Math.max(lane, p1.x), y: p1.y }, { x: Math.max(lane, p1.x), y: above }, { x: t.x, y: above }, t];
    }
    return roundPath(pts, 9);
  }

  function roundPath(pts, r) {
    const q = [];
    for (const pt of pts) {       // drop repeated and collinear points
      const l = q[q.length - 1];
      if (l && Math.abs(l.x - pt.x) < .01 && Math.abs(l.y - pt.y) < .01) continue;
      if (q.length >= 2) {
        const m = q[q.length - 2];
        if ((Math.abs(m.x - l.x) < .01 && Math.abs(l.x - pt.x) < .01) || (Math.abs(m.y - l.y) < .01 && Math.abs(l.y - pt.y) < .01)) q.pop();
      }
      q.push(pt);
    }
    let d = `M${q[0].x},${q[0].y}`;
    for (let i = 1; i < q.length - 1; i++) {
      const a = q[i - 1], c = q[i], b = q[i + 1];
      const la = Math.hypot(c.x - a.x, c.y - a.y), lb = Math.hypot(b.x - c.x, b.y - c.y);
      const rr = Math.min(r, la / 2, lb / 2);
      const p0 = { x: c.x + (a.x - c.x) * rr / la, y: c.y + (a.y - c.y) * rr / la };
      const p2 = { x: c.x + (b.x - c.x) * rr / lb, y: c.y + (b.y - c.y) * rr / lb };
      d += `L${p0.x},${p0.y}Q${c.x},${c.y} ${p2.x},${p2.y}`;
    }
    const z = q[q.length - 1];
    return d + `L${z.x},${z.y}`;
  }

  // ---------- drawing ----------
  function pill(x, y, label, cls) {
    const w = Math.max(22, label.length * 6.4 + 10);
    return `<g class="port ${cls}" transform="translate(${x},${y})"><rect x="${-w / 2}" y="-8" width="${w}" height="16" rx="8"/>` +
      `<text y="3.5">${esc(label)}</text></g>`;
  }

  function render(g, opts = {}) {
    graph = g;
    const nodes = layout(g);
    let edgesSvg = "", loop = 0;
    g.edges.forEach((e, i) => {
      const a = byId.get(e.from), b = byId.get(e.to);
      const goesUp = a && b && b.in.y - GAP < (a.portAt.get(e.index == null ? e.field : `${e.field}.${e.index}`) || { y: 0 }).y + GAP;
      const d = route(e, goesUp ? loop++ : 0);
      if (!d) return;
      const port = a.portAt.get(e.index == null ? e.field : `${e.field}.${e.index}`);
      edgesSvg += `<path class="edge ${PORT_CLASS[port.label] || "p-other"}" data-i="${i}" data-from="${e.from}" data-to="${e.to}" d="${d}"/>`;
    });
    let nodesSvg = "", portsSvg = "";
    for (const n of nodes) {
      const cls = ["node", n.broken ? "broken" : "", n.errors ? "has-error" : n.warnings ? "has-warning" : "",
        n.kind === "decision" ? "decision" : ""].filter(Boolean).join(" ");
      const tag = n.label != null ? n.label : n.id > 0 ? n.id : "";
      const badge = n.errors ? `<span class="badge err">${n.errors}</span>` : n.warnings ? `<span class="badge warn">${n.warnings}</span>` : "";
      nodesSvg += `<g class="${cls}" data-id="${n.id}" transform="translate(${n.px},${n.py})">` +
        `<title>${esc(n.block)}${n.placed ? "" : " (auto-placed)"}</title>` +
        `<rect class="box" width="${W}" height="${H}" rx="10"/>` +
        `<foreignObject width="${W}" height="${H}"><div xmlns="http://www.w3.org/1999/xhtml" class="nb">` +
        `<div class="nb-top"><span class="nb-id">${esc(tag)}</span>${badge}</div>` +
        `<div class="nb-title">${esc(n.title)}</div>` +
        (n.detail ? `<div class="nb-detail">${esc(n.detail)}</div>` : "") +
        `</div></foreignObject></g>`;
      if (n.block !== "FlowBeginning") portsSvg += pill(n.in.x, n.in.y, "IN", "p-in");
      for (const p of n.portList) portsSvg += pill(p.x, p.y, p.label, PORT_CLASS[p.label] || "p-other");
    }
    vp.innerHTML = `<rect class="grid" x="-100000" y="-100000" width="200000" height="200000" fill="url(#fp-grid)"/>` +
      `<g class="edges">${edgesSvg}</g><g class="nodes">${nodesSvg}</g><g class="ports">${portsSvg}</g>`;
    if (selected != null && !byId.has(selected)) selected = null;
    if (opts.fit !== false) fit({ readable: true });
    if (selected != null) select(selected, { keepView: true }); else inspector.hidden = true;
  }

  // ---------- view ----------
  function apply() { vp.setAttribute("transform", `translate(${view.x},${view.y}) scale(${view.k})`); }

  function bounds() {
    if (!byId.size) return null;
    let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    for (const n of byId.values()) {
      x0 = Math.min(x0, n.px - 12); y0 = Math.min(y0, n.py - 12);
      x1 = Math.max(x1, n.px + W + 30); y1 = Math.max(y1, n.py + H + 12);
    }
    return { x0, y0, x1, y1 };
  }

  function fit(opts = {}) {
    const b = bounds(), r = svg.getBoundingClientRect();
    if (!b || !r.width) { view = { x: 20, y: 20, k: 1 }; apply(); return; }
    const pad = 32;
    const k = Math.min(1.2, (r.width - 2 * pad) / (b.x1 - b.x0), (r.height - 2 * pad) / (b.y1 - b.y0));
    view.k = Math.max(opts.readable ? 0.6 : 0.15, k);
    view.x = (r.width - (b.x1 - b.x0) * view.k) / 2 - b.x0 * view.k;
    view.y = Math.max(pad, (r.height - (b.y1 - b.y0) * view.k) / 2) - b.y0 * view.k;
    if (opts.readable && view.k > k) {     // too big to fit: start at the first block, top-left
      const first = [...byId.values()].find((n) => n.block === "FlowBeginning") || [...byId.values()][0];
      view.x = Math.min(pad - b.x0 * view.k, r.width / 2 - (first.px + W / 2) * view.k);
      view.y = pad - (first.py - 12) * view.k;
    }
    apply();
  }

  function zoomAt(factor, cx, cy) {
    const k = Math.min(3, Math.max(0.15, view.k * factor));
    view.x = cx - (cx - view.x) * k / view.k;
    view.y = cy - (cy - view.y) * k / view.k;
    view.k = k; apply();
  }
  function zoom(factor) { const r = svg.getBoundingClientRect(); zoomAt(factor, r.width / 2, r.height / 2); }

  function centerOn(n) {
    // the part of the canvas not covered by the inspector (right side, or bottom on phones)
    const r = svg.getBoundingClientRect();
    let w = r.width, h = r.height;
    if (!inspector.hidden) {
      const i = inspector.getBoundingClientRect();
      if (i.left > r.left + r.width / 2) w = i.left - r.left; else h = i.top - r.top;
    }
    const sx = view.x + (n.px + W / 2) * view.k, sy = view.y + (n.py + H / 2) * view.k;
    const m = Math.min(60, w / 4, h / 4);
    if (sx > m && sx < w - m && sy > m && sy < h - m) return;   // already visible
    view.x = w / 2 - (n.px + W / 2) * view.k;
    view.y = h / 2 - (n.py + H / 2) * view.k;
    apply();
  }

  function bindPanZoom() {
    const pts = new Map();
    let start = null, moved = false, pinch = null;
    svg.addEventListener("wheel", (e) => {
      e.preventDefault();
      const r = svg.getBoundingClientRect();
      zoomAt(Math.exp(-e.deltaY * (e.deltaMode ? 0.05 : 0.0015)), e.clientX - r.left, e.clientY - r.top);
    }, { passive: false });
    svg.addEventListener("pointerdown", (e) => {
      if (e.button !== 0) return;
      svg.setPointerCapture(e.pointerId);
      pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
      if (pts.size === 1) { start = { x: e.clientX, y: e.clientY, vx: view.x, vy: view.y }; moved = false; }
      if (pts.size === 2) {
        const [a, b] = [...pts.values()];
        pinch = { d: Math.hypot(a.x - b.x, a.y - b.y), k: view.k, x: view.x, y: view.y, mx: (a.x + b.x) / 2, my: (a.y + b.y) / 2 };
        moved = true;
      }
    });
    svg.addEventListener("pointermove", (e) => {
      if (!pts.has(e.pointerId)) return;
      pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
      const r = svg.getBoundingClientRect();
      if (pinch && pts.size >= 2) {
        const [a, b] = [...pts.values()];
        const k = Math.min(3, Math.max(0.15, pinch.k * Math.hypot(a.x - b.x, a.y - b.y) / pinch.d));
        const mx = pinch.mx - r.left, my = pinch.my - r.top;
        view.k = k;
        view.x = mx - (mx - pinch.x) * k / pinch.k + ((a.x + b.x) / 2 - pinch.mx);
        view.y = my - (my - pinch.y) * k / pinch.k + ((a.y + b.y) / 2 - pinch.my);
        apply(); return;
      }
      if (!start) return;
      const dx = e.clientX - start.x, dy = e.clientY - start.y;
      if (!moved && Math.hypot(dx, dy) < 4) return;
      moved = true; svg.classList.add("panning");
      view.x = start.vx + dx; view.y = start.vy + dy; apply();
    });
    const end = (e) => {
      if (!pts.has(e.pointerId)) return;
      pts.delete(e.pointerId);
      if (pts.size < 2) pinch = null;
      if (pts.size === 0) {
        svg.classList.remove("panning");
        if (!moved && e.type === "pointerup") {
          const el = document.elementFromPoint(e.clientX, e.clientY);
          const node = el && el.closest && el.closest(".node");
          select(node ? Number(node.dataset.id) : null);
        }
        start = null;
      } else if (pts.size === 1) {
        const [p] = [...pts.values()];
        start = { x: p.x, y: p.y, vx: view.x, vy: view.y };
      }
    };
    svg.addEventListener("pointerup", end);
    svg.addEventListener("pointercancel", end);
    svg.addEventListener("dblclick", (e) => {
      const el = document.elementFromPoint(e.clientX, e.clientY);
      const node = el && el.closest && el.closest(".node");
      if (node) { const n = byId.get(Number(node.dataset.id)); if (n && n.line) onOpenLine(n.line); }
    });
  }

  function hover(el, on) {
    if (!el) return;
    const id = el.dataset.id;
    vp.querySelectorAll(`.edge[data-from="${id}"], .edge[data-to="${id}"]`).forEach((p) => p.classList.toggle("hl", on));
  }

  // ---------- selection & inspector ----------
  function select(id, opts = {}) {
    selected = id;
    vp.querySelectorAll(".node.sel").forEach((n) => n.classList.remove("sel"));
    vp.querySelectorAll(".edge.on").forEach((n) => n.classList.remove("on"));
    const n = id == null ? null : byId.get(id);
    if (!n) { selected = null; inspector.hidden = true; onSelect(null); return; }
    const el = vp.querySelector(`.node[data-id="${id}"]`);
    if (el) { el.classList.add("sel"); el.parentNode.appendChild(el); }
    vp.querySelectorAll(`.edge[data-from="${id}"], .edge[data-to="${id}"]`).forEach((p) => p.classList.add("on"));
    showInspector(n);
    if (!opts.keepView) centerOn(n);
    if (!n.broken && !opts.keepView) onShowDoc(n.block);
    onSelect(n);
  }

  function nodeName(id) {
    const n = byId.get(id);
    return n ? `${n.label != null ? n.label : n.id} · ${n.title}` : String(id);
  }

  function showInspector(n) {
    const out = graph.edges.filter((e) => e.from === n.id), inc = graph.edges.filter((e) => e.to === n.id);
    const probs = [...graph.errors, ...graph.warnings].filter((p) => p.node === n.id);
    const portLabel = (e) => {
      const p = n.ports.find((x) => x.field === e.field);
      return p ? (p.list ? `${e.field}[${e.index}]` : p.label) : e.field;
    };
    const rows = n.fields.map((f) => `<tr><th title="${esc(f.name)}">${esc(f.label)}</th>` +
      `<td class="${f.output ? "out" : ""}">${f.output ? "→ " : ""}${esc(f.value)}</td></tr>`).join("");
    inspector.innerHTML =
      `<div class="in-head"><div><span class="in-id">${esc(n.label != null ? n.label : n.id > 0 ? n.id : "")}</span>` +
      `<b>${esc(n.title)}</b></div><button class="in-close" title="Close (Esc)">×</button></div>` +
      `<div class="in-meta"><code>${esc(n.block)}</code>${n.group ? ` · ${esc(n.group)}` : ""}` +
      `${n.line ? ` · line ${n.line}` : ""}${n.placed ? "" : " · auto-placed"}</div>` +
      (probs.length ? `<ul class="in-probs">${probs.map((p) =>
        `<li class="${p.severity}" data-line="${p.line || ""}"><b>${p.severity}</b> ${esc(p.field && !["id", "block"].includes(p.field) ? p.field + ": " : "")}${esc(p.message)}</li>`).join("")}</ul>` : "") +
      (rows ? `<table class="in-fields">${rows}</table>` : `<p class="in-empty">${n.broken ? "This block cannot be read." : "No fields set (all defaults)."}</p>`) +
      (out.length || inc.length ? `<div class="in-links">` +
        out.map((e) => `<button data-go="${e.to}"><span class="tagp ${PORT_CLASS[portLabel(e)] || "p-other"}">${esc(portLabel(e))}</span> → ${esc(nodeName(e.to))}</button>`).join("") +
        [...new Set(inc.map((e) => e.from))].map((from) => {
          const src = byId.get(from), ports = inc.filter((e) => e.from === from).map((e) => {
            const p = src && src.ports.find((x) => x.field === e.field);
            return p ? (p.list ? String(e.index + 1) : p.label) : e.field;
          });
          return `<button data-go="${from}" class="from">← from ${esc(nodeName(from))} <small>(${esc(ports.join(", "))})</small></button>`;
        }).join("") +
        `</div>` : "") +
      `<div class="in-actions">${n.line ? `<button class="btn primary in-yaml">Show in YAML</button>` : ""}` +
      (n.broken ? "" : `<button class="btn in-doc" title="Show this block's documentation in the side panel">Block docs</button>`) + `</div>`;
    inspector.hidden = false;
    inspector.querySelector(".in-close").onclick = () => select(null);
    const y = inspector.querySelector(".in-yaml"); if (y) y.onclick = () => onOpenLine(n.line);
    const d = inspector.querySelector(".in-doc"); if (d) d.onclick = () => onShowDoc(n.block);
    inspector.querySelectorAll("[data-go]").forEach((b) => b.onclick = () => select(Number(b.dataset.go)));
    inspector.querySelectorAll(".in-probs li[data-line]").forEach((li) => {
      if (li.dataset.line) li.onclick = () => onOpenLine(Number(li.dataset.line));
    });
  }

  return { init, render, fit: () => fit(), zoom, select, get selected() { return selected; } };
})();
