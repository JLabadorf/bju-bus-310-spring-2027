"""Final project: run every analysis at every control setting and save docs/final/results.json.

Run from the repo root:   python analysis/final_build_results.py
The dashboard (docs/final/index.html) only READS this file. GitHub Pages cannot run Python, so the
dashboard is "reactive" by looking up the precomputed result that matches the controls.

The demo uses SYNTHETIC data (data/demo-coffee-chain/). Your team replaces:
  - load()            -> your Kaggle dataset, cleaned, with row counts printed after each step
  - MAIN_QUESTION and BRANCHES text
  - branch_1/2/3()    -> your analyses. Each branch needs at least 1 regression, 1 hypothesis test,
                         and 1 more regression or test.
  - CONTROLS          -> the settings a viewer can change. Loop over every combination.
"""
import itertools
import json

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

from _common import DATA, DOCS, deep_clean

OUT = DOCS / "final" / "results.json"
DATA_FILE = DATA / "demo-coffee-chain" / "coffee_weekly.csv"

MAIN_QUESTION = "What drives weekly sales at our coffee chain, and where should we act? (SYNTHETIC demo data)"
BRANCHES = {
    "b1": {"title": "Branch 1: Do promotion weeks sell more?", "owner": "Team member 1"},
    "b2": {"title": "Branch 2: How does temperature move sales?", "owner": "Team member 2"},
    "b3": {"title": "Branch 3: Do drive-thru stores hit the sales target more often?", "owner": "Team member 3"},
}
CONTROLS = {
    "region": ["All", "North", "South", "West"],
    "trim": [100, 99, 95],                 # keep weeks with sales up to this percentile (outlier control)
    "target": [5000, 5500, 6000, 6500, 7000],    # Branch 3: weekly sales target in $
    "conf": [90, 95, 99],                  # confidence level for intervals; alpha = 1 - conf/100
}


def load():
    df = pd.read_csv(DATA_FILE)
    print(f"loaded {len(df):,} rows; one row = one store-week")
    return df


def subset(df, region, trim):
    d = df if region == "All" else df[df["region"] == region]
    d = d[d["sales"] <= np.percentile(d["sales"], trim)]
    return d


def ci_dict(model, term):
    return {str(c): [float(v) for v in model.conf_int(alpha=1 - c / 100).loc[term]] for c in CONTROLS["conf"]}


def branch_1(d):
    """Promotion: Welch t test, multiple regression with controls, Mann-Whitney U as a check."""
    on, off = d.loc[d.promo == 1, "sales"], d.loc[d.promo == 0, "sales"]
    t = stats.ttest_ind(on, off, equal_var=False)
    diff = on.mean() - off.mean()
    se = np.sqrt(on.var(ddof=1) / len(on) + off.var(ddof=1) / len(off))
    m = smf.ols("sales ~ promo + temp_f + drive_thru + store_size_sqft", data=d).fit()
    mw = stats.mannwhitneyu(on, off, alternative="two-sided")
    return {
        "n": len(d), "n_promo": len(on), "n_no_promo": len(off),
        "mean_promo": on.mean(), "mean_no_promo": off.mean(), "diff": diff,
        "diff_ci": {str(c): [diff - stats.t.ppf(0.5 + c / 200, t.df) * se, diff + stats.t.ppf(0.5 + c / 200, t.df) * se] for c in CONTROLS["conf"]},
        "group_ci95": [[x.mean() - 1.96 * x.std(ddof=1) / np.sqrt(len(x)), x.mean() + 1.96 * x.std(ddof=1) / np.sqrt(len(x))] for x in (off, on)],
        "ttest": {"t": t.statistic, "df": t.df, "p": t.pvalue},
        "regression": {"coef": m.params["promo"], "p": m.pvalues["promo"], "ci": ci_dict(m, "promo"), "r2": m.rsquared, "adj_r2": m.rsquared_adj},
        "mannwhitney": {"U": mw.statistic, "p": mw.pvalue},
        "skew": {"promo": stats.skew(on), "no_promo": stats.skew(off)},
    }


def branch_2(d):
    """Temperature: simple regression, Pearson correlation test, quadratic regression as a check."""
    lin = smf.ols("sales ~ temp_f", data=d).fit()
    r = stats.pearsonr(d["temp_f"], d["sales"])
    quad = smf.ols("sales ~ temp_f + I(temp_f ** 2)", data=d).fit()
    pts = d.sample(min(len(d), 250), random_state=310)
    return {
        "n": len(d), "intercept": lin.params["Intercept"], "slope": lin.params["temp_f"], "slope_p": lin.pvalues["temp_f"],
        "slope_ci": ci_dict(lin, "temp_f"), "r2": lin.rsquared, "resid_sd": float(np.sqrt(lin.mse_resid)),
        "pearson": {"r": r.statistic, "p": r.pvalue},
        "quadratic": {"b0": quad.params["Intercept"], "b1": quad.params["temp_f"], "b2": quad.params["I(temp_f ** 2)"],
                      "p_b2": quad.pvalues["I(temp_f ** 2)"], "r2": quad.rsquared},
        "temp_range": [d["temp_f"].min(), d["temp_f"].max()],
        "points": [[round(a, 1), round(b, 0)] for a, b in zip(pts["temp_f"], pts["sales"])],
    }


def branch_3(d, target):
    """Drive-thru vs. hitting the target: chi-squared test, logistic regression, Welch t test as a check."""
    d = d.assign(hit=(d["sales"] >= target).astype(int))
    tab = pd.crosstab(d["drive_thru"], d["hit"]).reindex(index=[0, 1], columns=[0, 1], fill_value=0)
    chi2, p, dof, expected = stats.chi2_contingency(tab, correction=False)
    rates = d.groupby("drive_thru")["hit"].mean().reindex([0, 1])
    out = {"n": len(d), "target": target, "hit_rate": [rates[0], rates[1]], "table": tab.values.tolist(),
           "chi2": {"chi2": chi2, "p": p, "dof": dof, "min_expected": float(expected.min())}}
    try:
        lg = smf.logit("hit ~ drive_thru + temp_f + promo", data=d).fit(disp=0)
        if not lg.mle_retvals.get("converged", True):
            raise ValueError("the model did not converge (too few weeks on one side of the target)")
        out["logistic"] = {"or": float(np.exp(lg.params["drive_thru"])), "p": lg.pvalues["drive_thru"],
                           "or_ci": {k: [float(np.exp(a)), float(np.exp(b))] for k, (a, b) in ci_dict(lg, "drive_thru").items()}}
    except Exception as exc:  # e.g. perfect separation at an extreme target
        out["logistic"] = {"error": str(exc)}
    a, b = d.loc[d.drive_thru == 1, "sales"], d.loc[d.drive_thru == 0, "sales"]
    tt = stats.ttest_ind(a, b, equal_var=False)
    out["ttest_sales"] = {"diff": a.mean() - b.mean(), "t": tt.statistic, "p": tt.pvalue}
    return out


def main():
    df = load()
    res = {"status": "demo",  # change to "started" or "done" when your team uses real data
           "generated_at": pd.Timestamp.now().isoformat(timespec="seconds"),
           "main_question": MAIN_QUESTION, "branches": BRANCHES, "controls": CONTROLS, "synthetic": True,
           "dataset": "data/demo-coffee-chain/coffee_weekly.csv (synthetic)", "total_rows": len(df),
           "b1": {}, "b2": {}, "b3": {}}
    for region, trim in itertools.product(CONTROLS["region"], CONTROLS["trim"]):
        d = subset(df, region, trim)
        key = f"{region}|{trim}"
        res["b1"][key] = branch_1(d)
        res["b2"][key] = branch_2(d)
        for target in CONTROLS["target"]:
            res["b3"][f"{key}|{target}"] = branch_3(d, target)
        print(f"{key}: n={len(d):,}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(deep_clean(res), allow_nan=False), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
