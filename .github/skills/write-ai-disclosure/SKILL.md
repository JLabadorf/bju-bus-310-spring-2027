---
name: write-ai-disclosure
description: Help the student fill in AI_DISCLOSURE.md honestly and specifically - which AI tool, the prompts used, what the AI produced, what the student checked or changed, and what the student can explain without AI. Use at the end of every brief, checkpoint, and the final project, or when asked to "write my AI disclosure".
argument-hint: "[brief or project]"
---

# Write the AI disclosure

The course requires a disclosure for every brief, checkpoint and the final project. You help the student write it; you do not invent it.

## Steps

1. **Collect the facts from this session**: the AI tool and model shown in VS Code, the prompts the student typed (quote them, shortened if long), the files you created or edited, and the commands you ran.
2. **Ask the student** (do not answer for them):
   - Which outputs did you check by hand, and how?
   - What did you change, reject, or correct from the AI’s suggestions?
   - Which step would you find hardest to explain in a cold call?
3. **Fill in the section** for this assignment in `AI_DISCLOSURE.md` using the template headings in that file.
4. **Be specific and honest.** "Copilot wrote the merge code in analysis/brief01_joins.py; I checked the row counts by hand" beats "used AI for help". Do not minimize or overstate the AI’s role.
5. **Team work (final project):** each member writes their own section for their branch.

## Do not

- Do not fabricate prompts or checks that did not happen.
- Do not write reflections in the student’s voice that they have not given you; draft questions instead.

## Course rules (always)

- **Show the code, then run it.** Put the code in a file in `analysis/` (or a notebook), run it in the terminal, and show the real output. Never describe results you did not run.
- **Explain it.** After each step, explain what the code did in plain words, line by line if asked. The student must be able to explain every line in a cold call or at the science fair without you.
- **No fabricated numbers.** Every number in a sentence, `results.json`, or the website must come from code output in this session. If you have not run it, say "not run yet". Never guess, round away, or hard-code a statistic.
- **Disclose AI use.** At the end, list the prompts the student gave you and the files you created or changed, so the student can update `AI_DISCLOSURE.md`.
- One toolchain: Python (pandas, scipy, statsmodels) + a static GitHub Pages site in `docs/`. No SQL, databases, Streamlit, servers, MCP servers, or Excel.
