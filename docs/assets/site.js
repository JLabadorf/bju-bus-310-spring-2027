/* Shared page logic: render a results.json (written by your Python script) into a page. */
async function loadJSON(url) {
  const r = await fetch(url, { cache: "no-store" });
  if (!r.ok) throw new Error(`${url}: HTTP ${r.status}`);
  return r.json();
}
function fmtValue(v) {
  if (typeof v === "number") {
    if (Number.isInteger(v)) return v.toLocaleString();
    return Math.abs(v) >= 1000 ? v.toLocaleString(undefined, { maximumFractionDigits: 2 }) : Number(v.toPrecision(4)).toString();
  }
  return v === null || v === undefined ? "–" : String(v);
}
function esc(s) { return String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c])); }

function renderResults(root, r) {
  const parts = [];
  if (r.status === "placeholder") {
    parts.push(`<p class="notice">No results yet. Run <code>python ${esc(r.generated_by)}</code> from the repo root, then refresh this page.</p>`);
  } else {
    parts.push(`<p class="notice info">Numbers below were written by <code>${esc(r.generated_by)}</code> on ${esc(r.generated_at || "?")}. Re-run it after every change.</p>`);
  }
  if (r.metrics && r.metrics.length) {
    parts.push('<div class="metrics">' + r.metrics.map(m =>
      `<div class="metric"><div class="label">${esc(m.label)}</div><div class="value">${esc(fmtValue(m.value))}${m.unit ? " " + esc(m.unit) : ""}</div>${m.note ? `<div class="note">${esc(m.note)}</div>` : ""}</div>`).join("") + "</div>");
  }
  (r.charts || []).forEach((c, i) => parts.push(`<h3>${esc(c.title || "Chart")}</h3><div class="card" id="chart-${i}"></div>`));
  (r.tables || []).forEach(t => {
    parts.push(`<h3>${esc(t.title)}</h3><div class="table-wrap"><table><thead><tr>${t.columns.map(c => `<th>${esc(c)}</th>`).join("")}</tr></thead><tbody>` +
      t.rows.map(row => "<tr>" + row.map(v => `<td>${esc(fmtValue(v))}</td>`).join("") + "</tr>").join("") + "</tbody></table></div>");
  });
  if (r.notes && r.notes.length) parts.push("<h3>Notes from the script</h3><ul>" + r.notes.map(n => `<li>${esc(n)}</li>`).join("") + "</ul>");
  if (r.todo && r.todo.length) parts.push('<h3>Still to do</h3><ul class="todo">' + r.todo.map(t => `<li>☐ ${esc(t)}</li>`).join("") + "</ul>");
  root.innerHTML = parts.join("\n");
  (r.charts || []).forEach((c, i) => {
    const target = document.getElementById(`chart-${i}`);
    if (Charts[c.type]) Charts[c.type](target, c);
  });
}

async function renderPage(rootId) {
  const root = document.getElementById(rootId || "results");
  try { renderResults(root, await loadJSON("results.json")); }
  catch (e) {
    root.innerHTML = `<p class="notice">Could not load results.json (${esc(e.message)}). If you opened this file directly, preview the site with <code>python -m http.server 8000 --directory docs</code> instead.</p>`;
  }
}

async function renderIndex(listId) {
  const list = document.getElementById(listId || "entries");
  const site = await loadJSON("site.json");
  document.querySelectorAll("[data-site-owner]").forEach(e => e.textContent = site.owner);
  list.innerHTML = site.entries.map(e => `<a class="card entry" href="${e.path}" data-id="${e.id}">
      <div class="week">${esc(e.week)}</div><div class="title">${esc(e.title)}</div>
      <span class="pill" id="status-${e.id}">checking…</span></a>`).join("");
  for (const e of site.entries) {
    const pill = document.getElementById(`status-${e.id}`);
    if (e.static) { pill.textContent = "Page"; continue; }
    try {
      const r = await loadJSON(e.path + "results.json");
      const map = { placeholder: ["Not started", ""], started: ["In progress", "started"], done: ["Done", "done"], demo: ["Demo data – replace with yours", "started"] };
      const [txt, cls] = map[r.status] || ["In progress", "started"];
      pill.textContent = txt + (r.generated_at && r.status !== "placeholder" ? " · " + r.generated_at.slice(0, 10) : "");
      if (cls) pill.classList.add(cls);
    } catch { pill.textContent = "Page"; }
  }
}
