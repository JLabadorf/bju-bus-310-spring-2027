"""Brief 4: How Sure Are We? A 95% Interval for One Walmart Store

Run from the repo root:   python analysis/brief04_confidence_interval.py
Data: data/walmart-weekly-sales/  (read its README.md first: source, license, data dictionary)
Output: docs/briefs/brief-04/results.json, shown on your site at briefs/brief-04/

This starter only LOADS and CHECKS the data. You build the analysis with your AI agent in VS Code,
one task from the brief at a time:
  - ask for the code, read it, run it, and check the output yourself before you use it;
  - put every number you report into the page with page.metric(...) / page.table(...) so it comes from code;
  - save your prompts in AI_DISCLOSURE.md. You must be able to explain every line in a cold call.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("briefs/brief-04", "Brief 4: How Sure Are We? A 95% Interval for One Walmart Store", __file__)

# --- 1. Load and check (compare with the counts in the brief and in data/walmart-weekly-sales/README.md) ---
walmart = load_and_check(pd.read_csv(data_path("walmart-weekly-sales", "Walmart.csv")), "Walmart.csv")
page.metric("Walmart.csv: rows", walmart.shape[0])
page.metric("Walmart.csv: columns", walmart.shape[1])

# --- 2. Your analysis goes here, one brief task at a time ---
# Example step: dates are day-month-year.
# walmart['Date'] = pd.to_datetime(walmart['Date'], format='%d-%m-%Y')

# --- 3. What is still to do (shown as a checklist on your page; delete items as you finish) ---
page.todo("Keep only Store 20. Parse Date as day-month-year (format='%d-%m-%Y') and check the first and last weeks.",
          'Compute mean, SD, standard error and a 95% t interval for weekly sales; recompute SE by hand.',
          'Finish every remaining task in the brief on Canvas.',
          'Write your answer in docs/briefs/brief-04/index.html and fill in AI_DISCLOSURE.md.')

page.write()
