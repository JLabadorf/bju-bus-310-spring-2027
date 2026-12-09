"""Worked example for the Week 6 notes: comparing two or more means (Welch t test and one-way ANOVA).

Run from the repo root:   python analysis/example_compare_means.py
Data: data/ibm-hr-attrition/ (not the Brief 5 data). Prints the numbers used in the Canvas notes page;
it does not write to your site.
"""
import math
import pandas as pd
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from statsmodels.stats.oneway import anova_oneway

from _common import data_path

hr = pd.read_csv(data_path("ibm-hr-attrition", "WA_Fn-UseC_-HR-Employee-Attrition.csv"))
print(f"rows: {len(hr):,}")

# Two groups: do employees who left earn less? One Welch test on the difference.
left = hr.loc[hr["Attrition"] == "Yes", "MonthlyIncome"]
stayed = hr.loc[hr["Attrition"] == "No", "MonthlyIncome"]
for name, g in [("left", left), ("stayed", stayed)]:
    print(f"{name:7s} n={len(g):5d} mean=${g.mean():,.0f} sd=${g.std():,.0f}")
se = math.sqrt(left.var() / len(left) + stayed.var() / len(stayed))      # by hand
diff = left.mean() - stayed.mean()
res = stats.ttest_ind(left, stayed, equal_var=False)                       # Welch
ci = res.confidence_interval()
print(f"difference=${diff:,.0f}  SE by hand=${se:,.0f}  t by hand={diff / se:.2f}")
print(f"Welch t={res.statistic:.2f} df={res.df:.0f} p={res.pvalue:.2g} 95% CI=(${ci.low:,.0f}, ${ci.high:,.0f})")

# Three groups: does income differ by department? One-way ANOVA, then checks.
groups = {d: g["MonthlyIncome"] for d, g in hr.groupby("Department")}
for d, g in groups.items():
    print(f"{d:24s} n={len(g):4d} mean=${g.mean():,.0f} sd=${g.std():,.0f}")
f = stats.f_oneway(*groups.values())
lev = stats.levene(*groups.values())
welch = anova_oneway(list(groups.values()), use_var="unequal")
grand = hr["MonthlyIncome"].mean()
eta2 = sum(len(g) * (g.mean() - grand) ** 2 for g in groups.values()) / ((hr["MonthlyIncome"] - grand) ** 2).sum()
print(f"ANOVA F={f.statistic:.2f} p={f.pvalue:.3f}; Levene p={lev.pvalue:.3f}; Welch ANOVA p={welch.pvalue:.3f}; eta^2={eta2:.3f}")
print(pairwise_tukeyhsd(hr["MonthlyIncome"], hr["Department"]))
