"""Brief 2: Clean Before You Summarize: Customer Income and Campaign Response

Run from the repo root:   python analysis/brief02_data_quality.py
Data: data/customer-personality/  (read its README.md first: source, license, data dictionary)
Output: docs/briefs/brief-02/results.json, shown on your site at briefs/brief-02/

This starter only LOADS and CHECKS the data. You build the analysis with your AI agent in VS Code,
one task from the brief at a time:
  - ask for the code, read it, run it, and check the output yourself before you use it;
  - put every number you report into the page with page.metric(...) / page.table(...) so it comes from code;
  - save your prompts in AI_DISCLOSURE.md. You must be able to explain every line in a cold call.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("briefs/brief-02", "Brief 2: Clean Before You Summarize: Customer Income and Campaign Response", __file__)

# --- 1. Load and check (compare with the counts in the brief and in data/customer-personality/README.md) ---
customers = load_and_check(pd.read_csv(data_path("customer-personality", "marketing_campaign.csv"), sep='\t'), "marketing_campaign.csv")
page.metric("marketing_campaign.csv: rows", customers.shape[0])
page.metric("marketing_campaign.csv: columns", customers.shape[1])

# --- 2. Your analysis goes here, one brief task at a time ---
# Example step: how many Income values are missing?
# page.metric('Missing Income', customers['Income'].isna().sum())

# --- 3. What is still to do (shown as a checklist on your page; delete items as you finish) ---
page.todo('Confirm 2,240 rows and 29 columns (one column means the wrong separator).',
          'Find missing and suspicious values in Income, Year_Birth and Marital_Status.',
          'Summarize Income two ways (as is, and after your cleaning decision) and explain the difference.',
          'Finish every remaining task in the brief on Canvas.',
          'Write your answer in docs/briefs/brief-02/index.html and fill in AI_DISCLOSURE.md.')

page.write()
