/* Tiny SVG chart helpers. No libraries, no build step. Every number drawn comes from results.json. */
(function () {
  const NS = "http://www.w3.org/2000/svg";
  const W = 640, H = 340, M = { l: 70, r: 16, t: 16, b: 56 };
  function el(tag, attrs, parent, text) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (text !== undefined) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  }
  function fmt(v) {
    if (v === null || v === undefined || Number.isNaN(v)) return "–";
    const a = Math.abs(v);
    if (a >= 1e6) return (v / 1e6).toFixed(1) + "M";
    if (a >= 1e4) return (v / 1e3).toFixed(0) + "k";
    if (a >= 100) return v.toFixed(0);
    if (a >= 1) return v.toFixed(1);
    return v.toPrecision(2);
  }
  function ticks(lo, hi, n) {
    const step = Math.pow(10, Math.floor(Math.log10((hi - lo) / n || 1)));
    const err = (hi - lo) / n / step;
    const s = step * (err >= 7.5 ? 10 : err >= 3.5 ? 5 : err >= 1.5 ? 2 : 1);
    const out = [];
    for (let v = Math.ceil(lo / s) * s; v <= hi + 1e-9; v += s) out.push(v);
    return out;
  }
  function frame(target, title) {
    target.innerHTML = "";
    const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, class: "chart", role: "img", "aria-label": title || "chart" });
    target.appendChild(svg);
    return svg;
  }
  function axes(svg, x0, x1, y0, y1, xl, yl, xTicks) {
    const sx = v => M.l + (v - x0) / (x1 - x0 || 1) * (W - M.l - M.r);
    const sy = v => H - M.b - (v - y0) / (y1 - y0 || 1) * (H - M.t - M.b);
    el("line", { x1: M.l, y1: H - M.b, x2: W - M.r, y2: H - M.b, class: "axis" }, svg);
    el("line", { x1: M.l, y1: M.t, x2: M.l, y2: H - M.b, class: "axis" }, svg);
    for (const t of ticks(y0, y1, 5)) {
      el("line", { x1: M.l - 4, x2: M.l, y1: sy(t), y2: sy(t), class: "axis" }, svg);
      el("text", { x: M.l - 8, y: sy(t) + 4, "text-anchor": "end" }, svg, fmt(t));
    }
    if (xTicks) for (const t of ticks(x0, x1, 6)) {
      el("line", { x1: sx(t), x2: sx(t), y1: H - M.b, y2: H - M.b + 4, class: "axis" }, svg);
      el("text", { x: sx(t), y: H - M.b + 18, "text-anchor": "middle" }, svg, fmt(t));
    }
    if (xl) el("text", { x: (M.l + W - M.r) / 2, y: H - 8, "text-anchor": "middle" }, svg, xl);
    if (yl) el("text", { x: 14, y: (M.t + H - M.b) / 2, "text-anchor": "middle", transform: `rotate(-90 14 ${(M.t + H - M.b) / 2})` }, svg, yl);
    return { sx, sy };
  }
  /* bar({labels, values, lo, hi, y_label, highlight}) */
  function bar(target, c) {
    const svg = frame(target, c.title);
    const vals = c.values.map(Number), hi = (c.hi || vals).map(Number), lo = (c.lo || vals).map(Number);
    const yMin = Math.min(0, ...lo), yMax = Math.max(...hi) * 1.08 || 1;
    const { sy } = axes(svg, 0, 1, yMin, yMax, "", c.y_label, false);
    const n = vals.length, band = (W - M.l - M.r) / n, bw = Math.min(70, band * 0.65);
    vals.forEach((v, i) => {
      const x = M.l + band * i + (band - bw) / 2;
      el("rect", { x, y: sy(Math.max(v, 0)), width: bw, height: Math.abs(sy(v) - sy(0)), class: "bar" + (c.highlight === i ? "" : (c.highlight !== undefined ? " alt" : "")) }, svg)
        .appendChild(el("title", {}, null, `${c.labels[i]}: ${v}`));
      if (c.lo && c.hi) {
        el("line", { x1: x + bw / 2, x2: x + bw / 2, y1: sy(lo[i]), y2: sy(hi[i]), class: "err" }, svg);
        el("line", { x1: x + bw / 2 - 8, x2: x + bw / 2 + 8, y1: sy(lo[i]), y2: sy(lo[i]), class: "err" }, svg);
        el("line", { x1: x + bw / 2 - 8, x2: x + bw / 2 + 8, y1: sy(hi[i]), y2: sy(hi[i]), class: "err" }, svg);
      }
      const label = String(c.labels[i]);
      el("text", { x: x + bw / 2, y: H - M.b + 16, "text-anchor": "middle" }, svg, label.length > 16 ? label.slice(0, 15) + "…" : label);
    });
    return svg;
  }
  /* scatter({points:[[x,y]], line:[[x,y],[x,y]], marker:[x,y], x_label, y_label}) */
  function scatter(target, c) {
    const svg = frame(target, c.title);
    const xs = c.points.map(p => p[0]), ys = c.points.map(p => p[1]);
    const lx = (c.line || []).map(p => p[0]), ly = (c.line || []).map(p => p[1]);
    const x0 = Math.min(...xs, ...lx), x1 = Math.max(...xs, ...lx);
    const y0 = Math.min(...ys, ...ly), y1 = Math.max(...ys, ...ly);
    const pad = (y1 - y0) * 0.05;
    const { sx, sy } = axes(svg, x0, x1, y0 - pad, y1 + pad, c.x_label, c.y_label, true);
    for (const [x, y] of c.points) el("circle", { cx: sx(x), cy: sy(y), r: 3, class: "dot" }, svg);
    if (c.line && c.line.length > 1) el("polyline", { points: c.line.map(p => `${sx(p[0])},${sy(p[1])}`).join(" "), class: "fit" }, svg);
    if (c.marker) el("circle", { cx: sx(c.marker[0]), cy: sy(c.marker[1]), r: 7, class: "marker" }, svg);
    return svg;
  }
  /* line({labels, values, x_label, y_label}) */
  function line(target, c) {
    const svg = frame(target, c.title);
    const v = c.values.map(Number), y0 = Math.min(...v), y1 = Math.max(...v), pad = (y1 - y0) * 0.08 || 1;
    const { sy } = axes(svg, 0, 1, y0 - pad, y1 + pad, c.x_label, c.y_label, false);
    const step = (W - M.l - M.r) / Math.max(1, v.length - 1);
    el("polyline", { points: v.map((y, i) => `${M.l + i * step},${sy(y)}`).join(" "), class: "lineplot" }, svg);
    const every = Math.ceil(v.length / 8);
    c.labels.forEach((lab, i) => { if (i % every === 0) el("text", { x: M.l + i * step, y: H - M.b + 16, "text-anchor": "middle" }, svg, lab); });
    return svg;
  }
  window.Charts = { bar, scatter, line, fmt };
})();
