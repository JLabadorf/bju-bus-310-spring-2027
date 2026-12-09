/* Final-project dashboard: every control re-renders all three branches from precomputed results.json. */
const $ = id => document.getElementById(id);
const money = v => "$" + Math.round(v).toLocaleString();
const pfmt = p => (p < 0.001 ? "< 0.001" : p.toFixed(3));
const rows = (id, pairs) => { $(id).innerHTML = pairs.map(([k, v]) => `<tr><th>${k}</th><td>${v}</td></tr>`).join(""); };
let R;

function state() {
  const c = R.controls;
  return {
    region: $("ctl-region").value,
    trim: c.trim[+$("ctl-trim").value],
    conf: $("ctl-conf").value,
    target: c.target[+$("ctl-target").value],
    temp: +$("ctl-temp").value,
  };
}

function render() {
  const s = state(), alpha = 1 - s.conf / 100, key = `${s.region}|${s.trim}`;
  $("out-trim").textContent = s.trim + "th";
  $("out-target").textContent = s.target.toLocaleString();
  $("out-temp").textContent = s.temp;

  // ---- Branch 1: promotion ----
  const b1 = R.b1[key];
  $("sample-size").textContent = `Using ${b1.n.toLocaleString()} of ${R.total_rows.toLocaleString()} store-weeks.`;
  Charts.bar($("b1-chart"), { title: "Mean weekly sales", labels: ["No promotion", "Promotion"], values: [b1.mean_no_promo, b1.mean_promo],
    lo: b1.group_ci95.map(x => x[0]), hi: b1.group_ci95.map(x => x[1]), y_label: "Mean weekly sales ($, 95% CI)" });
  const sig1 = b1.ttest.p < alpha, ci1 = b1.diff_ci[s.conf], rc = b1.regression.ci[s.conf];
  $("b1-verdict").className = "verdict " + (sig1 ? "yes" : "no");
  $("b1-verdict").textContent = sig1
    ? `Promotion weeks sold ${money(b1.diff)} more on average (${s.conf}% CI ${money(ci1[0])} to ${money(ci1[1])}). At α = ${alpha.toFixed(2)} we reject "no difference" (p ${pfmt(b1.ttest.p)}).`
    : `The ${money(b1.diff)} difference is not significant at α = ${alpha.toFixed(2)} (p = ${pfmt(b1.ttest.p)}). We cannot rule out no difference.`;
  rows("b1-table", [
    ["Welch t test", `t = ${b1.ttest.t.toFixed(2)}, df = ${b1.ttest.df.toFixed(0)}, p ${pfmt(b1.ttest.p)}`],
    ["Regression: promo effect holding temp, drive-thru, size", `${money(b1.regression.coef)} (${s.conf}% CI ${money(rc[0])} to ${money(rc[1])}), p ${pfmt(b1.regression.p)}, R² = ${b1.regression.r2.toFixed(3)}`],
    ["Check: Mann-Whitney U (no normality needed)", `U = ${b1.mannwhitney.U.toLocaleString()}, p ${pfmt(b1.mannwhitney.p)}`],
    ["Assumption: skew (promo / no promo)", `${b1.skew.promo.toFixed(2)} / ${b1.skew.no_promo.toFixed(2)}; n = ${b1.n_promo.toLocaleString()} / ${b1.n_no_promo.toLocaleString()}`],
  ]);

  // ---- Branch 2: temperature ----
  const b2 = R.b2[key];
  const tmin = Math.floor(b2.temp_range[0]), tmax = Math.ceil(b2.temp_range[1]);
  const ct = $("ctl-temp"); ct.min = tmin; ct.max = tmax;
  if (s.temp < tmin || s.temp > tmax) { ct.value = Math.round((tmin + tmax) / 2); return render(); }
  const pred = b2.intercept + b2.slope * s.temp;           // simple arithmetic from exported coefficients
  const predQ = b2.quadratic.b0 + b2.quadratic.b1 * s.temp + b2.quadratic.b2 * s.temp ** 2;
  Charts.scatter($("b2-chart"), { title: "Sales vs temperature", points: b2.points, x_label: "Temperature (°F)", y_label: "Weekly sales ($)",
    line: [[tmin, b2.intercept + b2.slope * tmin], [tmax, b2.intercept + b2.slope * tmax]], marker: [s.temp, pred] });
  const sig2 = b2.slope_p < alpha, sc = b2.slope_ci[s.conf];
  $("b2-verdict").className = "verdict " + (sig2 ? "yes" : "no");
  $("b2-verdict").textContent = sig2
    ? `Each extra °F goes with ${money(b2.slope)} more weekly sales on average (${s.conf}% CI ${money(sc[0])} to ${money(sc[1])}). Temperature explains ${(b2.r2 * 100).toFixed(1)}% of the variation.`
    : `At α = ${alpha.toFixed(2)} the slope (${money(b2.slope)} per °F, p = ${pfmt(b2.slope_p)}) is not distinguishable from zero.`;
  $("b2-predict").innerHTML = `<strong>What-if:</strong> at ${s.temp} °F the straight line predicts ${money(pred)}; the curved (quadratic) model predicts ${money(predQ)}. Typical miss: ±${money(b2.resid_sd)}.`;
  rows("b2-table", [
    ["Simple regression", `sales = ${money(b2.intercept)} + ${b2.slope.toFixed(1)} × temp, R² = ${b2.r2.toFixed(3)}, n = ${b2.n.toLocaleString()}`],
    ["Pearson correlation test", `r = ${b2.pearson.r.toFixed(3)}, p ${pfmt(b2.pearson.p)}`],
    ["Check: quadratic regression", `temp² coefficient p ${pfmt(b2.quadratic.p_b2)}, R² = ${b2.quadratic.r2.toFixed(3)} ${b2.quadratic.p_b2 < alpha ? "(curve matters)" : "(a line is enough)"}`],
  ]);

  // ---- Branch 3: drive-thru vs target ----
  const b3 = R.b3[`${key}|${s.target}`];
  Charts.bar($("b3-chart"), { title: "Share of weeks at or above target", labels: ["No drive-thru", "Drive-thru"],
    values: b3.hit_rate.map(v => v * 100), y_label: "% of weeks hitting target" });
  const sig3 = b3.chi2.p < alpha, gap = (b3.hit_rate[1] - b3.hit_rate[0]) * 100;
  $("b3-verdict").className = "verdict " + (sig3 ? "yes" : "no");
  $("b3-verdict").textContent = sig3
    ? `Drive-thru stores hit ${money(s.target)} in ${(b3.hit_rate[1] * 100).toFixed(1)}% of weeks vs ${(b3.hit_rate[0] * 100).toFixed(1)}% (${gap >= 0 ? "+" : ""}${gap.toFixed(1)} points). The association is significant at α = ${alpha.toFixed(2)}.`
    : `At a ${money(s.target)} target the gap (${gap.toFixed(1)} points) is not significant at α = ${alpha.toFixed(2)} (p = ${pfmt(b3.chi2.p)}).`;
  const lg = b3.logistic;
  rows("b3-table", [
    ["Chi-squared test (no Yates correction)", `χ² = ${b3.chi2.chi2.toFixed(2)}, df = ${b3.chi2.dof}, p ${pfmt(b3.chi2.p)}; smallest expected count ${b3.chi2.min_expected.toFixed(0)}`],
    ["Logistic regression: drive-thru odds ratio (holding temp, promo)", lg.error ? `Not available: ${lg.error}` : `${lg.or.toFixed(2)} (${s.conf}% CI ${lg.or_ci[s.conf][0].toFixed(2)} to ${lg.or_ci[s.conf][1].toFixed(2)}), p ${pfmt(lg.p)}`],
    ["Check: Welch t test on sales", `difference ${money(b3.ttest_sales.diff)}, p ${pfmt(b3.ttest_sales.p)}`],
    ["Weeks used", b3.n.toLocaleString()],
  ]);
}

loadJSON("results.json").then(r => {
  R = r;
  $("main-question").textContent = r.main_question;
  $("demo-banner").hidden = !r.synthetic;
  $("dataset").textContent = r.dataset;
  for (const b of ["b1", "b2", "b3"]) { $(b + "-title").textContent = r.branches[b].title; $(b + "-owner").textContent = "Owner: " + r.branches[b].owner; }
  $("ctl-region").innerHTML = r.controls.region.map(v => `<option>${v}</option>`).join("");
  $("ctl-conf").innerHTML = r.controls.conf.map(v => `<option value="${v}" ${v === 95 ? "selected" : ""}>${v}%</option>`).join("");
  $("ctl-trim").max = r.controls.trim.length - 1; $("ctl-trim").value = 0;
  $("ctl-target").max = r.controls.target.length - 1; $("ctl-target").value = 1;
  $("ctl-temp").value = 60;
  for (const id of ["ctl-region", "ctl-trim", "ctl-conf", "ctl-target", "ctl-temp"]) $(id).addEventListener("input", render);
  render();
}).catch(e => { $("main-question").textContent = "Could not load results.json: " + e.message + ". Run python analysis/final_build_results.py and preview with python -m http.server 8000 --directory docs."; });
