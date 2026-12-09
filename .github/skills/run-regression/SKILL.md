---
name: run-regression
description: Fit and interpret simple, multiple, or logistic regression with statsmodels, including diagnostics (residual plots, R-squared and adjusted R-squared, multicollinearity, train/test split, confusion matrix at cutoffs) and plain-language coefficients or odds ratios. Use for any "how much does Y change with X" or "who will churn" question.
argument-hint: "[outcome, predictors, model type]"
---

# Run a regression

## 1. Set up

- Name the outcome (y), the predictors (x), the grain, and the model type:
  - numeric y, one x → simple linear (`smf.ols("y ~ x", data=df)`)
  - numeric y, several x → multiple linear (`smf.ols("y ~ x1 + x2 + C(cat)", data=df)`)
  - yes/no y → logistic (`smf.logit("y01 ~ x1 + C(cat, Treatment(\"base\"))", data=df)`); code y as 0/1 first.
- Drop or fix missing values explicitly and report the rows used (`model.nobs`).

## 2. Fit and show `model.summary()`

Then pull out the numbers that matter into a small table: coefficients, standard errors, p-values, confidence intervals, R² / adjusted R² (linear) or pseudo-R² (logistic).

## 3. Interpret each coefficient in business units

- Linear: "Holding the other variables constant, each extra 1 kg goes with R$ b more freight on average."
- Logistic: convert to odds ratios with `np.exp(model.params)`: "Two-year contracts have 0.xx times the odds of churning compared with month-to-month."
- Explain sign changes between simple and multiple models (correlated predictors).
- Ask the student to make one prediction by hand from the coefficients.

## 4. Diagnostics (report what you saw)

- Residuals vs fitted plot: pattern, funnel shape, outliers (matplotlib, while exploring).
- Multicollinearity: correlations among predictors or VIF (`statsmodels.stats.outliers_influence.variance_inflation_factor`).
- Overfitting: 70/30 split with a fixed seed (course default 310); report train R², test R², test RMSE.
- Logistic: class balance; confusion matrix, accuracy, precision, recall at several cutoffs (0.3, 0.5, 0.7); compare with the "predict nobody" baseline; choose a cutoff from the costs of each error.

## 5. Limits

Regression on observational data shows association, not cause. Name at least one omitted variable that could change the result.

## Course rules (always)

- **Show the code, then run it.** Put the code in a file in `analysis/` (or a notebook), run it in the terminal, and show the real output. Never describe results you did not run.
- **Explain it.** After each step, explain what the code did in plain words, line by line if asked. The student must be able to explain every line in a cold call or at the science fair without you.
- **No fabricated numbers.** Every number in a sentence, `results.json`, or the website must come from code output in this session. If you have not run it, say "not run yet". Never guess, round away, or hard-code a statistic.
- **Disclose AI use.** At the end, list the prompts the student gave you and the files you created or changed, so the student can update `AI_DISCLOSURE.md`.
- One toolchain: Python (pandas, scipy, statsmodels) + a static GitHub Pages site in `docs/`. No SQL, databases, Streamlit, servers, MCP servers, or Excel.
