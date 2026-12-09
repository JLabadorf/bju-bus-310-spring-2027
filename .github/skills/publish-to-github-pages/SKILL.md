---
name: publish-to-github-pages
description: Commit, push and publish the docs/ folder with GitHub Pages from VS Code, preview locally first, and troubleshoot a page that shows 404, old content, or a blank dashboard. Use when the student wants their site online or it is not updating.
argument-hint: "[problem, if any]"
---

# Publish to GitHub Pages

## Preview locally first

```bash
python -m http.server 8000 --directory docs
```

Open http://localhost:8000. Opening the HTML file directly (file://) will not load `results.json`.

## First publish (once)

1. The repository must be on GitHub (Source Control panel → Publish Branch, or it was created from the class template).
2. On GitHub: **Settings → Pages → Build and deployment → Deploy from a branch → `main` / `/docs` → Save**.
3. Wait 1–2 minutes; open `https://<username>.github.io/<repository>/` in a private window.

## Every update

1. Re-run the analysis script(s) so `results.json` is current.
2. In VS Code Source Control: review the changed files, write a clear message, Commit, then Sync/Push. Or in the terminal: `git add -A && git commit -m "Brief 3 results" && git push`.
3. Check the **Actions** tab for the "pages build and deployment" run, then reload the site (hard refresh: Ctrl+F5).

## Troubleshooting

| Symptom | Check |
|---|---|
| 404 | Pages source is `main` + `/docs`; the repo is public; the URL has the repo name. |
| Old content | Was the push successful? Did the Pages run finish? Hard refresh. |
| Dashboard says it cannot load results.json | The file is committed under `docs/…`; the path in the page matches; file names are case-sensitive on GitHub. |
| Broken styles | Paths must be relative (`../assets/site.css`), not `C:\…` or `/assets/…`. |

## Safety

Never commit passwords, tokens, or `kaggle.json`. Before committing a dataset, read its license (if it does not allow reposting, keep it local and add its path to `.gitignore`; keep any attribution the license requires, such as the Bike Sharing data's credit to UCI).

## Course rules (always)

- **Show the code, then run it.** Put the code in a file in `analysis/` (or a notebook), run it in the terminal, and show the real output. Never describe results you did not run.
- **Explain it.** After each step, explain what the code did in plain words, line by line if asked. The student must be able to explain every line in a cold call or at the science fair without you.
- **No fabricated numbers.** Every number in a sentence, `results.json`, or the website must come from code output in this session. If you have not run it, say "not run yet". Never guess, round away, or hard-code a statistic.
- **Disclose AI use.** At the end, list the prompts the student gave you and the files you created or changed, so the student can update `AI_DISCLOSURE.md`.
- One toolchain: Python (pandas, scipy, statsmodels) + a static GitHub Pages site in `docs/`. No SQL, databases, Streamlit, servers, MCP servers, or Excel.
