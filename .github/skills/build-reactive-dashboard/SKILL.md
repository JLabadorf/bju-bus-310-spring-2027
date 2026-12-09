---
name: build-reactive-dashboard
description: Build or extend the static HTML/CSS/JavaScript dashboard in docs/ so sliders, selects and other controls instantly update charts, tables and a plain-language verdict from precomputed results.json, with no framework and no build step. Use for the final project dashboard or any interactive page.
argument-hint: "[branch or control to add]"
---

# Build a reactive dashboard (static, no build step)

Start from `docs/final/index.html` and `docs/final/dashboard.js`. Shared helpers: `docs/assets/charts.js` (SVG bar, scatter, line) and `docs/assets/site.css`.

## Pattern

1. **Load once:** `loadJSON("results.json").then(r => { R = r; fill controls; render(); })`.
2. **Controls:** `<select>` for categories, `<input type="range">` over an index into the list of precomputed values, `<output>` showing the current value. Every control calls `render()` on `input`.
3. **render():** read the controls, build the key (`${region}|${trim}`), look up the result, then update the chart, the table, and the verdict sentence.
4. **Verdict text** is built from the numbers in the JSON and the chosen α (for example `p < alpha ? "reject" : "fail to reject"`). Never hard-code a number in HTML or JS.
5. **Allowed in JavaScript:** lookups, formatting, and simple arithmetic on exported results (a prediction from exported coefficients). Not allowed: re-implementing a statistical test in JavaScript.

## Final-project requirements to check

- One main question at the top; three branch sections, each with its owner.
- Each branch shows at least one regression, one hypothesis test, and one more regression or test.
- At least two controls that change the results (not just the styling), and every result reacts.
- Sample size shown for the current settings; a short "Data, methods and AI use" section.
- Works with no internet libraries required (or, if a CDN chart library is used, it must load over https and be disclosed).

## Test it

Preview with `python -m http.server 8000 --directory docs`, open http://localhost:8000/final/, move every control, and check the browser console (F12) for errors.

## Course rules (always)

- **Show the code, then run it.** Put the code in a file in `analysis/` (or a notebook), run it in the terminal, and show the real output. Never describe results you did not run.
- **Explain it.** After each step, explain what the code did in plain words, line by line if asked. The student must be able to explain every line in a cold call or at the science fair without you.
- **No fabricated numbers.** Every number in a sentence, `results.json`, or the website must come from code output in this session. If you have not run it, say "not run yet". Never guess, round away, or hard-code a statistic.
- **Disclose AI use.** At the end, list the prompts the student gave you and the files you created or changed, so the student can update `AI_DISCLOSURE.md`.
- One toolchain: Python (pandas, scipy, statsmodels) + a static GitHub Pages site in `docs/`. No SQL, databases, Streamlit, servers, MCP servers, or Excel.
