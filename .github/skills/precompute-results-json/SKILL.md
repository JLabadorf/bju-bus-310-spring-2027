---
name: precompute-results-json
description: Write analysis results from Python to a results.json file that the static GitHub Pages site reads, including a precomputed result for every control setting the dashboard offers. Use when the student wants numbers, tables or charts on their site, or needs a control to change the result.
argument-hint: "[page, e.g. briefs/brief-05 or final]"
---

# Precompute results to JSON

GitHub Pages serves static files only. It cannot run Python. So Python computes everything ahead of time and writes JSON; the page reads it.

## For a brief or lab page (`docs/briefs/brief-NN/`)

Use the `Page` helper in `analysis/_common.py`:

```python
page = Page("briefs/brief-05", "Brief 5: ...", __file__)
page.metric("Mean charges", df["charges"].mean(), unit="$", digits=2)
page.table("Test result", ["Statistic", "Value"], [["t", res.statistic], ["p-value", res.pvalue]])
page.bar_chart("Mean charges by smoker", ["no", "yes"], [m_no, m_yes], y_label="$")
page.write()   # writes docs/briefs/brief-05/results.json
```

Set `page.data["status"] = "done"` when the brief is finished.

## For the final dashboard (`docs/final/results.json`)

Follow `analysis/final_build_results.py`:

1. List every control and its allowed values in `CONTROLS` (region, outlier trim, threshold, …). Keep the grid small (each combination is computed).
2. Loop over every combination with `itertools.product` and run each branch’s regression and tests on that subset.
3. Store results under a key like `"South|95"` so the JavaScript can look them up.
4. Store confidence intervals for each confidence level the page offers; store coefficients so the page can do a what-if prediction with simple arithmetic.
5. Sample scatter points (≤ 300) to keep the file small (aim for < 1 MB).

## Rules

- Convert numpy types and NaN with `deep_clean()` and write with `allow_nan=False` (invalid JSON breaks the page).
- Never edit `results.json` by hand. Re-run the script after every change and commit the new JSON.
- Print the row count used for each setting so the student can check it.

## Course rules (always)

- **Show the code, then run it.** Put the code in a file in `analysis/` (or a notebook), run it in the terminal, and show the real output. Never describe results you did not run.
- **Explain it.** After each step, explain what the code did in plain words, line by line if asked. The student must be able to explain every line in a cold call or at the science fair without you.
- **No fabricated numbers.** Every number in a sentence, `results.json`, or the website must come from code output in this session. If you have not run it, say "not run yet". Never guess, round away, or hard-code a statistic.
- **Disclose AI use.** At the end, list the prompts the student gave you and the files you created or changed, so the student can update `AI_DISCLOSURE.md`.
- One toolchain: Python (pandas, scipy, statsmodels) + a static GitHub Pages site in `docs/`. No SQL, databases, Streamlit, servers, MCP servers, or Excel.
