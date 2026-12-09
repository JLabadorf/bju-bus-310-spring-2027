"""Brief 9: Holding Other Things Constant: House Prices in King County

Run from the repo root:   python analysis/brief09_multiple_regression.py
Data: data/king-county-house-sales/  (read its README.md first: source, license, data dictionary)
Output: docs/briefs/brief-09/results.json, shown on your site at briefs/brief-09/

This starter only LOADS and CHECKS the data. You build the analysis with your AI agent in VS Code,
one task from the brief at a time:
  - ask for the code, read it, run it, and check the output yourself before you use it;
  - put every number you report into the page with page.metric(...) / page.table(...) so it comes from code;
  - save your prompts in AI_DISCLOSURE.md. You must be able to explain every line in a cold call.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("briefs/brief-09", "Brief 9: Holding Other Things Constant: House Prices in King County", __file__)

# --- 1. Load and check (compare with the counts in the brief and in data/king-county-house-sales/README.md) ---
houses = load_and_check(pd.read_csv(data_path("king-county-house-sales", "kc_house_data.csv")), "kc_house_data.csv")
page.metric("kc_house_data.csv: rows", houses.shape[0])
page.metric("kc_house_data.csv: columns", houses.shape[1])

# --- 2. Your analysis goes here, one brief task at a time ---
# Example step: a multiple regression with a formula.
# import statsmodels.formula.api as smf
# model = smf.ols('price ~ sqft_living + bedrooms + bathrooms', data=houses).fit()

# --- 3. What is still to do (shown as a checklist on your page; delete items as you finish) ---
page.todo('Say what one row is; count homes sold more than once; look at extreme bedroom/bathroom values.',
          'Fit price on bedrooms alone, then on sqft_living, bedrooms and bathrooms; explain why the bedroom coefficient changes.',
          '70/30 train/test split with random seed 310: report training R-squared, test R-squared and test RMSE.',
          'Finish every remaining task in the brief on Canvas.',
          'Write your answer in docs/briefs/brief-09/index.html and fill in AI_DISCLOSURE.md.')

page.write()
