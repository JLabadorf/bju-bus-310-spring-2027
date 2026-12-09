# BUS 310 Business Intelligence & Statistics · Spring 2027 · class repository

Bob Jones University · Instructor: James Labadorf

This repository is your workspace for the whole semester. It has:

- **All the course data** in `data/`, one folder per dataset with a README (source, license, data dictionary).
- **Starter scripts** in `analysis/`, one per brief, that load the data and write results for your website.
- **Your website** in `docs/`, published with GitHub Pages. It grows by one page per brief and ends with your team's final-project dashboard.
- **AI agent skills** in `.github/skills/` that teach the AI agent in VS Code how this course wants things done.

## 1. Make your own copy (Week 1)

1. Sign in to GitHub. On this repository's page click **Use this template → Create a new repository**. Name it, for example, `bus310-portfolio`, and make it **Public**.
2. In VS Code: **Clone Repository** (Command Palette → `Git: Clone`) and open the folder.
3. On GitHub: **Settings → Pages → Deploy from a branch → `main` / `/docs` → Save**. Your site will be at `https://<your-username>.github.io/<repo-name>/`.

## 2. Set up Python (once)

You need Python 3.11+, VS Code with the Python and Jupyter extensions, and an AI agent in VS Code (GitHub Copilot Chat in **agent mode** by default; free for students through GitHub Education). See the Canvas page *Set Up Your Toolkit*.

```bash
python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
python -m pip install -r requirements.txt
python analysis/week01_toolkit_check.py      # should report insurance.csv: 1,338 rows x 7 columns
python -m http.server 8000 --directory docs  # preview at http://localhost:8000
```

## 3. Each week

Follow the **[lab map](LABS.md)**: read the brief in Canvas, run its starter script, build the analysis with your AI agent, write your answer on the brief's page, update `AI_DISCLOSURE.md`, commit and push.

How to work with the AI agent:
- The AI is how you write code in this course: ask it, in VS Code's chat (agent mode), to write, run and explain the Python. It reads `AGENTS.md` and the skills in `.github/skills/` automatically; you can also call a skill directly by typing `/` in the chat (for example `/run-hypothesis-test`).
- Read every change, run it yourself, and check the key numbers. Every number on your site must come from code you ran.
- You must be able to explain your work without AI: cold calls, unit tests, reading quizzes and the science fair are AI-free. Practice with `/explain-my-analysis`.
- Disclose your AI use in `AI_DISCLOSURE.md` for every brief, checkpoint and the final project.

## Folder map

| Path | What it is |
|---|---|
| `data/` | Course datasets, one folder each, with `README.md`. See [`data/README.md`](data/README.md) for the list and licenses |
| `analysis/` | `_common.py` helpers; `week01_toolkit_check.py`; `brief01_…` to `brief10_…` starters; `final_build_results.py` for the dashboard |
| `notebooks/` | Optional Jupyter notebooks for exploring |
| `docs/` | Your GitHub Pages site: `index.html` (portfolio home), `site.json` (your name and page list), `assets/` (shared CSS and chart code), `week-01/`, `briefs/brief-01/` … `brief-10/`, `final/` (plan + dashboard) |
| `.github/skills/` | 10 agent skills (Agent Skills format) for the AI agent in VS Code |
| `.github/copilot-instructions.md`, `AGENTS.md` | Standing rules the AI agent reads |
| `LABS.md` | Week-by-week lab map |
| `FINAL_PROJECT.md` | Final project checklist and checkpoints |
| `AI_DISCLOSURE.md` | Your AI-use log (template inside) |

## Skills included

`load-and-check-kaggle-data` · `data-quality-audit` · `pandas-merge-and-grain` · `run-hypothesis-test` · `run-regression` · `precompute-results-json` · `build-reactive-dashboard` · `publish-to-github-pages` · `write-ai-disclosure` · `explain-my-analysis`

## Licenses

Code, site template, skills and docs: MIT (see `LICENSE`). **Data keeps its own license**, listed in each `data/<dataset>/README.md`. The Olist data is CC BY-NC-SA 4.0: non-commercial use only. The bike-sharing data is CC0 on Kaggle and CC BY 4.0 at its UCI source, so keep the credit to Hadi Fanaee-T and UCI on your Brief 7 page.
