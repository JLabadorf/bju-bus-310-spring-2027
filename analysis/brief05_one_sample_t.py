"""Brief 5: Is the Budget Right? Testing Average Medical Charges Against $12,000

Run from the repo root:   python analysis/brief05_one_sample_t.py
Data: data/insurance/  (read its README.md first: source, license, data dictionary)
Output: docs/briefs/brief-05/results.json, shown on your site at briefs/brief-05/

This starter only LOADS and CHECKS the data. You build the analysis with your AI agent in VS Code,
one task from the brief at a time:
  - ask for the code, read it, run it, and check the output yourself before you use it;
  - put every number you report into the page with page.metric(...) / page.table(...) so it comes from code;
  - save your prompts in AI_DISCLOSURE.md. You must be able to explain every line in a cold call.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("briefs/brief-05", "Brief 5: Is the Budget Right? Testing Average Medical Charges Against $12,000", __file__)

# --- 1. Load and check (compare with the counts in the brief and in data/insurance/README.md) ---
insurance = load_and_check(pd.read_csv(data_path("insurance", "insurance.csv")), "insurance.csv")
page.metric("insurance.csv: rows", insurance.shape[0])
page.metric("insurance.csv: columns", insurance.shape[1])

# --- 2. Your analysis goes here, one brief task at a time ---
# Example step: the test (ask your agent what each output means before you use it).
# from scipy import stats
# res = stats.ttest_1samp(insurance['charges'], 12000)

# --- 3. What is still to do (shown as a checklist on your page; delete items as you finish) ---
page.todo('Inspect: rows, columns, duplicates; compare mean and median of charges; decide whether a t test is reasonable.',
          'Write H0 and H1 in plain words; run a one-sample t test against $12,000 (scipy.stats.ttest_1samp).',
          'Finish every remaining task in the brief on Canvas.',
          'Write your answer in docs/briefs/brief-05/index.html and fill in AI_DISCLOSURE.md.')

page.write()
