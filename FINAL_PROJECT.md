# Final project: team dashboard on GitHub Pages

Teams of up to 3. One main question, three branching questions (one per team member), an interactive dashboard on GitHub Pages, and a science-fair final exam in finals week where each member is questioned on their own branch without AI. The full rules are on the Canvas pages *Final Project Overview* and *Final Project Dashboard Guide*.

## Where the files are
| Path | What it is |
|---|---|
| `docs/final/plan.html` | Your plan page (Checkpoints 1 and 2) |
| `analysis/final_build_results.py` | Runs every branch's analyses at every control setting and writes `docs/final/results.json` |
| `docs/final/index.html`, `docs/final/dashboard.js` | The dashboard. It only reads `results.json` |
| `data/demo-coffee-chain/` | Synthetic demo data the skeleton runs on. Replace it with your dataset |

## How to start
1. Pick one teammate's repository to host the dashboard (the others add teammates as collaborators and link to it from their own portfolio).
2. Download your team's Kaggle dataset into `data/<your-dataset>/` and write its `README.md` (source, license, rows × columns, data dictionary). If the license does not allow sharing, keep the raw file out of git (add it to `.gitignore`) and commit only `results.json`.
3. In `analysis/final_build_results.py`, replace `load()`, the questions, `CONTROLS`, and `branch_1/2/3()` with your own. Keep the pattern: loop over every control setting.
4. Update `docs/final/dashboard.js` so each branch shows your charts, tables and verdict sentences.
5. Run `python analysis/final_build_results.py`, preview with `python -m http.server 8000 --directory docs`, commit, push.

## Requirements checklist
- [ ] One main question and three branching questions, each with an owner
- [ ] Every branch: at least 1 regression, 1 hypothesis test, and 1 additional regression or test
- [ ] Every branch: at least 2 controls; at least one changes a model or test (not just a filter on a chart)
- [ ] Charts, numbers, row count and verdict sentence all update when a control changes
- [ ] Assumption checks and a plain-language reading under every result
- [ ] Data README with license and data dictionary, the analysis code, and `AI_DISCLOSURE.md` (a section per member)
- [ ] Commits from every team member
- [ ] Live URL opens in a private window without a login

## Checkpoints
| Checkpoint | Due | What to have on the site |
|---|---|---|
| 1: Team, Question and Data Plan | Tue Mar 2 | `final/plan.html`: team, main question, dataset + license, one row is |
| 2: Branching Questions and Analysis Plan | Tue Apr 6 | `final/plan.html`: the branch table filled in |
| 3: Analysis Results | Tue Apr 20 | `final/results.json` from your real data; each branch's numbers |
| 4: Dashboard Draft (live URL) | Thu Apr 29 | `final/` live on GitHub Pages with working controls |
| Final dashboard | Sun May 2 | Finished dashboard, README, disclosure |
| Science fair (final exam) | Finals week, May 3–6 | Defend your branch without AI |
