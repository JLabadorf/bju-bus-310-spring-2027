---
name: data-quality-audit
description: Audit a pandas DataFrame for missing values, duplicates, impossible or extreme values, inconsistent category codes, and numbers stored as text, then help the student decide and document what to do with each. Use before summarizing or modeling, or when the student asks to clean data.
argument-hint: "[dataframe or file]"
---

# Data-quality audit

Goal: find problems, show them, and let the **student** decide what to do. Every decision is written down.

## Steps

1. **Missing values:** `df.isna().sum()` and the share missing per column. Also look for blanks hidden as text (`df[col].astype(str).str.strip() == ""`).
2. **Duplicates:** full-row duplicates, duplicates on the key, and duplicates on every column except the ID.
3. **Types:** columns that should be numeric but are `object` (`pd.to_numeric(df[col], errors="coerce")` and count the new NaNs). Dates stored as text.
4. **Ranges and outliers:** `df.describe()`; sort extreme columns and show the top and bottom 5 rows. Flag impossible values (negative prices, birth years before 1900, 0 bedrooms) without deleting them.
5. **Categories:** `value_counts(dropna=False)` for each text column; list rare or odd codes.
6. **Show the effect:** for any problem, show a summary statistic before and after the proposed fix (for example mean and median with and without the extreme value).
7. **Decision log:** for each problem, present 2–3 options (keep, fix, drop, flag) with the trade-off. The student chooses. Record the choice, the reason, and the rows before and after in the code comments and on the page (`page.note(...)`).

## Do not

- Do not silently drop rows. After every filter, print rows before, after, and dropped.
- Do not "fix" values by guessing. Imputation must be named, justified and reported.

## Course rules (always)

- **Show the code, then run it.** Put the code in a file in `analysis/` (or a notebook), run it in the terminal, and show the real output. Never describe results you did not run.
- **Explain it.** After each step, explain what the code did in plain words, line by line if asked. The student must be able to explain every line in a cold call or at the science fair without you.
- **No fabricated numbers.** Every number in a sentence, `results.json`, or the website must come from code output in this session. If you have not run it, say "not run yet". Never guess, round away, or hard-code a statistic.
- **Disclose AI use.** At the end, list the prompts the student gave you and the files you created or changed, so the student can update `AI_DISCLOSURE.md`.
- One toolchain: Python (pandas, scipy, statsmodels) + a static GitHub Pages site in `docs/`. No SQL, databases, Streamlit, servers, MCP servers, or Excel.
