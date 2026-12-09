"""Brief 7: Price and Volume: Correlation and Confounding in Avocado Sales

Run from the repo root:   python analysis/brief07_correlation.py
Data: data/avocado-prices/  (read its README.md first: source, license, data dictionary)
Output: docs/briefs/brief-07/results.json, shown on your site at briefs/brief-07/

This starter only LOADS and CHECKS the data. You build the analysis with your AI agent in VS Code,
one task from the brief at a time:
  - ask for the code, read it, run it, and check the output yourself before you use it;
  - put every number you report into the page with page.metric(...) / page.table(...) so it comes from code;
  - save your prompts in AI_DISCLOSURE.md. You must be able to explain every line in a cold call.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("briefs/brief-07", "Brief 7: Price and Volume: Correlation and Confounding in Avocado Sales", __file__)

# --- 1. Load and check (compare with the counts in the brief and in data/avocado-prices/README.md) ---
avocado = load_and_check(pd.read_csv(data_path("avocado-prices", "avocado.csv")), "avocado.csv")
page.metric("avocado.csv: rows", avocado.shape[0])
page.metric("avocado.csv: columns", avocado.shape[1])

# --- 2. Your analysis goes here, one brief task at a time ---
# Example step: keep TotalUS only.
# us = avocado[avocado['region'] == 'TotalUS']

# --- 3. What is still to do (shown as a checklist on your page; delete items as you finish) ---
page.todo('This dataset is NOT in the repo (license). Download avocado.csv from Kaggle into data/avocado-prices/ (see its README).',
          'Say what one row is; find the regions that are totals of other regions; keep only TotalUS.',
          'Scatter AveragePrice vs Total Volume colored by type; find r overall and by type.',
          'Finish every remaining task in the brief on Canvas.',
          'Write your answer in docs/briefs/brief-07/index.html and fill in AI_DISCLOSURE.md.')

page.write()
