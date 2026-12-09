---
name: run-hypothesis-test
description: Choose and run the right hypothesis test (one-sample, two-sample Welch, or paired t test; chi-squared; correlation test; Mann-Whitney U), check its assumptions, and state a plain-language verdict with the effect size and confidence interval. Use for any "is there a difference / association / is the mean equal to X" question.
argument-hint: "[question, variables, and alpha]"
---

# Run a hypothesis test

## 1. Choose the test (explain the choice)

| Question | Data | Test (scipy.stats) |
|---|---|---|
| Is the mean equal to a target value? | one numeric column | `ttest_1samp` |
| Do two groups have different means? | numeric + 2 groups | `ttest_ind(..., equal_var=False)` (Welch) |
| Before vs after on the same units? | paired numeric | `ttest_rel` |
| Are two categorical variables associated? | 2 categorical columns | `chi2_contingency(pd.crosstab(a, b))` |
| Is there a linear relationship? | 2 numeric columns | `pearsonr` (or `spearmanr` for ranks/outliers) |
| Two groups, skewed or small samples | numeric + 2 groups | `mannwhitneyu` |

## 2. Write the hypotheses first

H0 and H1 in plain words and in symbols, and the significance level α (course default 0.05) **before** running the test.

## 3. Check assumptions and report what you found

- Independence: is each row a separate unit? (Weekly data from one store is not fully independent; say so.)
- t tests: sample size per group, skew (`scipy.stats.skew`); with heavy skew and small n, add Mann-Whitney as a check.
- Chi-squared: every expected count ≥ 5 (`chi2_contingency` returns `expected`). Say whether Yates correction was applied (2×2 default is `correction=True`).

## 4. Run it and show all of the output

Test statistic, degrees of freedom, p-value, the group means or proportions, the difference, and a confidence interval for the difference. Recompute one number by hand with the student (for example t = (mean − μ0) / (s / √n)).

## 5. Verdict in plain language

- "At α = 0.05 we reject / fail to reject H0" **plus** what it means for the business, in units (dollars, percentage points).
- Statistical significance is not practical importance: comment on the size of the effect.
- Never say "proves" or claim a cause from an observational test. Name a possible confounder.
- Explain what a Type I and Type II error would mean here.

## Course rules (always)

- **Show the code, then run it.** Put the code in a file in `analysis/` (or a notebook), run it in the terminal, and show the real output. Never describe results you did not run.
- **Explain it.** After each step, explain what the code did in plain words, line by line if asked. The student must be able to explain every line in a cold call or at the science fair without you.
- **No fabricated numbers.** Every number in a sentence, `results.json`, or the website must come from code output in this session. If you have not run it, say "not run yet". Never guess, round away, or hard-code a statistic.
- **Disclose AI use.** At the end, list the prompts the student gave you and the files you created or changed, so the student can update `AI_DISCLOSURE.md`.
- One toolchain: Python (pandas, scipy, statsmodels) + a static GitHub Pages site in `docs/`. No SQL, databases, Streamlit, servers, MCP servers, or Excel.
