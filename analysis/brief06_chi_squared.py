"""Brief 6: Does Overtime Go With Leaving? A Chi-Squared Test on HR Data

Run from the repo root:   python analysis/brief06_chi_squared.py
Data: data/ibm-hr-attrition/  (read its README.md first: source, license, data dictionary)
Output: docs/briefs/brief-06/results.json, shown on your site at briefs/brief-06/

This starter only LOADS and CHECKS the data. You build the analysis with your AI agent in VS Code,
one task from the brief at a time:
  - ask for the code, read it, run it, and check the output yourself before you use it;
  - put every number you report into the page with page.metric(...) / page.table(...) so it comes from code;
  - save your prompts in AI_DISCLOSURE.md. You must be able to explain every line in a cold call.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("briefs/brief-06", "Brief 6: Does Overtime Go With Leaving? A Chi-Squared Test on HR Data", __file__)

# --- 1. Load and check (compare with the counts in the brief and in data/ibm-hr-attrition/README.md) ---
hr = load_and_check(pd.read_csv(data_path("ibm-hr-attrition", "WA_Fn-UseC_-HR-Employee-Attrition.csv")), "WA_Fn-UseC_-HR-Employee-Attrition.csv")
page.metric("WA_Fn-UseC_-HR-Employee-Attrition.csv: rows", hr.shape[0])
page.metric("WA_Fn-UseC_-HR-Employee-Attrition.csv: columns", hr.shape[1])

# --- 2. Your analysis goes here, one brief task at a time ---
# Example step: the contingency table.
# table = pd.crosstab(hr['OverTime'], hr['Attrition'], margins=True)

# --- 3. What is still to do (shown as a checklist on your page; delete items as you finish) ---
page.todo('Confirm one row per employee and that Attrition and OverTime are Yes/No for everyone.',
          'Build the 2x2 table of OverTime by Attrition with totals; compute one expected count by hand.',
          "Run the chi-squared test (scipy.stats.chi2_contingency) and note whether Yates' correction was used.",
          'Finish every remaining task in the brief on Canvas.',
          'Write your answer in docs/briefs/brief-06/index.html and fill in AI_DISCLOSURE.md.')

page.write()
