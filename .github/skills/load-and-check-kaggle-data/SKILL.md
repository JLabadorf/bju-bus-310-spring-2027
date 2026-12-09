---
name: load-and-check-kaggle-data
description: Load a course or Kaggle dataset with pandas and run a load-and-check (shape, types, first rows, what one row is) before any analysis. Use at the start of every brief or project, when the student says "load the data", or when a file reads with the wrong number of columns.
argument-hint: "[dataset folder or file, e.g. data/insurance/insurance.csv]"
---

# Load and check a dataset

Goal: the student knows exactly what they loaded before anything else happens.

## Steps

1. **Find the file and its README.** Course data lives in `data/<dataset>/` with a `README.md` (source, license, row/column counts, data dictionary). Read the README first. If a file is missing (for example, a final-project dataset kept out of git), tell the student to follow the README's download steps; do not invent data.
2. **Pick the right reader.**
   - CSV: `pd.read_csv(path)`. If you get one column, the separator is wrong (the customer-personality file is tab-separated: `sep="\t"`).
   - Excel: `pd.read_excel(path)` (needs `openpyxl`).
   - Day-month-year dates (Walmart): `pd.to_datetime(df["Date"], format="%d-%m-%Y")`.
3. **Print the check.** `df.shape`, `df.dtypes`, `df.head()`, and `df.isna().sum()`. You can use `load_and_check()` from `analysis/_common.py`.
4. **Compare with the source.** Compare the rows and columns with the README or the brief. If they differ, stop and find out why before going on.
5. **Say what one row is** (the grain) in one sentence, and name the key column(s). Check whether the key is unique: `df[key].is_unique`.
6. **Ask the student to confirm** the counts by looking at the output themselves.

## Output to the student

- The code (in a file under `analysis/`), the printed output, and a 3–5 line summary: rows, columns, grain, key, obvious type problems (numbers stored as text, dates as text).
- Do not clean or drop anything yet. That is the next skill (`data-quality-audit`).

## Course rules (always)

- **Show the code, then run it.** Put the code in a file in `analysis/` (or a notebook), run it in the terminal, and show the real output. Never describe results you did not run.
- **Explain it.** After each step, explain what the code did in plain words, line by line if asked. The student must be able to explain every line in a cold call or at the science fair without you.
- **No fabricated numbers.** Every number in a sentence, `results.json`, or the website must come from code output in this session. If you have not run it, say "not run yet". Never guess, round away, or hard-code a statistic.
- **Disclose AI use.** At the end, list the prompts the student gave you and the files you created or changed, so the student can update `AI_DISCLOSURE.md`.
- One toolchain: Python (pandas, scipy, statsmodels) + a static GitHub Pages site in `docs/`. No SQL, databases, Streamlit, servers, MCP servers, or Excel.
