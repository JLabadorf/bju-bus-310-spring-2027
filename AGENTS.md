# Standing instructions for the AI coding agent

This file gives the AI coding agent in VS Code (GitHub Copilot Chat in agent mode, or a comparable extension) the rules for this repository. Read it before you start. Students: keep the rules; fill in the project section when your team starts the final project.

## What this repo is
A BUS 310 (Business Intelligence & Statistics, Bob Jones University, Spring 2027) student repository. Over the semester the student builds a GitHub Pages portfolio in `docs/`: one page per brief or lab, and a team dashboard for the final project. See `LABS.md` for what gets added each week.

## Toolchain (one path)
- Data: course datasets are in `data/<dataset>/`, each with a `README.md` (source, license, data dictionary). Final-project teams download their own Kaggle dataset.
- Analysis: Python. pandas for loading, merging and cleaning; scipy.stats for hypothesis tests; statsmodels for linear and logistic regression. Code goes in `analysis/` (one script per brief) or `notebooks/`.
- Website: a static site in `docs/` (HTML, CSS, JavaScript) served by GitHub Pages from the `main` branch, `/docs` folder. GitHub Pages cannot run Python, so:
  - scripts write their numbers to `docs/<page>/results.json` (helper: `Page` in `analysis/_common.py`);
  - pages only read that JSON. For the final dashboard, `analysis/final_build_results.py` precomputes every control setting and `docs/final/dashboard.js` looks up the matching result. Simple arithmetic (formatting, what-if predictions from exported coefficients) may run in JavaScript.
- Preview: `python -m http.server 8000 --directory docs`, then open http://localhost:8000.
- Do not use SQL, a database, Streamlit, a server, an MCP server, or Excel.

## Skills
Project skills are in `.github/skills/`. Use the one that fits:

| Skill | Use it for |
|---|---|
| `load-and-check-kaggle-data` | Loading a dataset and checking shape, types and grain |
| `data-quality-audit` | Missing values, duplicates, outliers, odd codes, and documenting cleaning decisions |
| `pandas-merge-and-grain` | Joins, row-count checks, aggregating to the right level |
| `run-hypothesis-test` | Choosing and running a test (one-sample, Welch two-sample, ANOVA with Tukey, chi-squared), checking assumptions, plain-language verdict |
| `run-regression` | Simple, multiple and logistic regression with diagnostics |
| `precompute-results-json` | Writing results.json for a page or every dashboard setting |
| `build-reactive-dashboard` | Controls that update charts, tables and verdicts on the static site |
| `publish-to-github-pages` | Previewing, committing, pushing and fixing GitHub Pages |
| `write-ai-disclosure` | Filling in AI_DISCLOSURE.md honestly |
| `explain-my-analysis` | Cold-call and science-fair practice: the student explains their work back |

## Rules
- **Plan first.** Before writing code, propose a short plan (question, method, variables, checks) and wait for the student to agree.
- **Show the code and run it.** Put code in a file, run it, show the real output. If it fails, read the error, fix it, and run again.
- **Explain every change in plain words.** The student must be able to explain every line in a cold call or at the science fair, where AI is not allowed.
- **No fabricated numbers.** Every number in text, JSON, or HTML must come from code you ran. Do not invent, guess, round away, or hard-code statistics.
- After every filter, merge or groupby, report rows before and after and how many were dropped. Say what one row represents.
- State the assumptions each method needs, check them, and say what was done about any violation.
- Never present an association as a cause.
- Do not complete graded thinking for the student: when a brief says "by hand", let the student do it and check their answer.
- Ask before deleting files or overwriting the student's work.
- Never write passwords, tokens, API keys or `kaggle.json` into the repo. Check a dataset's license before committing data; if it does not allow sharing, keep it local (see `.gitignore`) and link to the source.
- Keep `requirements.txt`, `README.md` and `AI_DISCLOSURE.md` up to date.

## Commands
- Install: `python -m pip install -r requirements.txt`
- Run a brief starter: `python analysis/brief01_joins.py` (writes `docs/briefs/brief-01/results.json`)
- Final dashboard results: `python analysis/final_build_results.py`
- Preview the site: `python -m http.server 8000 --directory docs`

## Disclosure
The course requires an AI disclosure. At the end of every task, list the prompts you were given and the files you wrote or edited, so the student can fill in `AI_DISCLOSURE.md`.

## Final project (team fills this in)
- Main question: [your one business question]
- Branching questions and owners: [branch 1 – name], [branch 2 – name], [branch 3 – name]
- Kaggle dataset: [link], license: [as listed on Kaggle]
