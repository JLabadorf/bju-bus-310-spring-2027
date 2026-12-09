# Copilot instructions for this repository

This is a student repository for BUS 310 Business Intelligence & Statistics (Bob Jones University, Spring 2027).
Read and follow [`AGENTS.md`](../AGENTS.md) for the full rules. In short:

- Toolchain: Python (pandas, scipy, statsmodels) in `analysis/` → JSON in `docs/**/results.json` → static GitHub Pages site in `docs/`. No SQL, databases, Streamlit, servers, MCP servers or Excel.
- Show the code, run it, and explain it. The student must be able to explain every line without AI.
- Never fabricate or hard-code a number. Every number on the site comes from running code.
- After every filter, merge or groupby, report rows before and after.
- At the end of a task, list the prompts and the files you changed so the student can update `AI_DISCLOSURE.md`.

Course skills live in `.github/skills/` (Agent Skills format). Load the one that fits the task:
`load-and-check-kaggle-data`, `data-quality-audit`, `pandas-merge-and-grain`, `run-hypothesis-test`, `run-regression`,
`precompute-results-json`, `build-reactive-dashboard`, `publish-to-github-pages`, `write-ai-disclosure`, `explain-my-analysis`.
