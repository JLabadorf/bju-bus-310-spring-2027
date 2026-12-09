---
name: run-hypothesis-test
description: Choose and run the right hypothesis test (one-sample t; two-sample Welch t; paired t; one-way ANOVA with a Welch ANOVA check and Tukey follow-up; chi-squared; correlation test; Mann-Whitney U or Kruskal-Wallis), check its assumptions, and state a plain-language verdict with the effect size and confidence interval. Use for any "is there a difference / association / is the mean equal to X / do these groups differ" question.
argument-hint: "[question, variables, and alpha]"
---

# Run a hypothesis test

## 1. Choose the test (explain the choice)

| Question | Data | Test (scipy.stats / statsmodels) |
|---|---|---|
| Is the mean equal to a target value? | one numeric column | `ttest_1samp(x, target)` |
| Do two separate groups have different means? | numeric + 2 groups | `ttest_ind(a, b, equal_var=False)` (Welch, the course default) |
| Before vs after on the same units? | paired numeric | `ttest_rel(before, after)` |
| Do three or more groups have different means? | numeric + 3+ groups | `f_oneway(*groups)`; check spreads with `levene(*groups)`; if they differ, `statsmodels.stats.oneway.anova_oneway(groups, use_var="unequal")` (Welch ANOVA); if significant, `statsmodels.stats.multicomp.pairwise_tukeyhsd(y, group)` |
| Are two categorical variables associated? | 2 categorical columns | `chi2_contingency(pd.crosstab(a, b))` |
| Is there a linear relationship? | 2 numeric columns | `pearsonr` (or `spearmanr` for ranks/outliers) |
| Two groups, skewed or small samples | numeric + 2 groups | `mannwhitneyu` as a check |
| Three or more groups, skewed or small samples | numeric + 3+ groups | `kruskal(*groups)` as a check |

**Never compare groups with separate one-sample tests.** Testing group A against a target and group B against the same target answers two questions about the target, not whether A and B differ. "Do the groups differ?" needs one test of the difference (Welch for two groups, ANOVA for three or more).

**Never run every pair of groups as separate t tests.** With three or more groups, run one ANOVA first, then Tukey, which controls the false-alarm rate.

## 2. Write the hypotheses first

H0 and H1 in plain words and in symbols, and the significance level α (course default 0.05) **before** running the test.
Examples: one sample, H0: μ = 12,000. Two groups, H0: μ1 = μ2. ANOVA, H0: all group means are equal; H1: at least one differs.

## 3. Check assumptions and report what you found

- Independence: is each row a separate unit? (Weekly data from one store is not fully independent; say so.)
- t tests and ANOVA: size of each group, skew (`scipy.stats.skew`), and each group's standard deviation. With heavy skew and small groups, add Mann-Whitney (2 groups) or Kruskal-Wallis (3+) as a check.
- Two groups: use Welch (`equal_var=False`) by default; it does not assume equal spreads.
- ANOVA: if Levene's test says the spreads differ, report Welch's ANOVA next to the ordinary F test.
- Chi-squared: every expected count ≥ 5 (`chi2_contingency` returns `expected`). Say whether Yates correction was applied (2×2 default is `correction=True`).

## 4. Run it and show all of the output

Test statistic, degrees of freedom, p-value, the group means or proportions, the difference, and a confidence interval for the difference (`res.confidence_interval()` for t tests). For ANOVA: each group's n, mean and SD, F and its p-value, the Levene and Welch ANOVA p-values, the Tukey table, and eta-squared (between-group sum of squares / total sum of squares).
Recompute one number by hand with the student, for example:
- one sample: t = (mean − μ0) / (s / √n)
- Welch: SE = √(s1²/n1 + s2²/n2), t = (mean1 − mean2) / SE

## 5. Verdict in plain language

- "At α = 0.05 we reject / fail to reject H0" **plus** what it means for the business, in units (dollars, percentage points).
- Statistical significance is not practical importance: comment on the size of the effect (the difference and its interval; eta-squared for ANOVA).
- A significant ANOVA says at least one group differs, not which one: name the pairs from Tukey.
- Never say "proves" or claim a cause from an observational test. Name a possible confounder.
- Explain what a Type I and Type II error would mean here.

## Course rules (always)

- **Show the code, then run it.** Put the code in a file in `analysis/` (or a notebook), run it in the terminal, and show the real output. Never describe results you did not run.
- **Explain it.** After each step, explain what the code did in plain words, line by line if asked. The student must be able to explain every line in a cold call or at the science fair without you.
- **No fabricated numbers.** Every number in a sentence, `results.json`, or the website must come from code output in this session. If you have not run it, say "not run yet". Never guess, round away, or hard-code a statistic.
- **Disclose AI use.** At the end, list the prompts the student gave you and the files you created or changed, so the student can update `AI_DISCLOSURE.md`.
- One toolchain: Python (pandas, scipy, statsmodels) + a static GitHub Pages site in `docs/`. No SQL, databases, Streamlit, servers, MCP servers, or Excel.
