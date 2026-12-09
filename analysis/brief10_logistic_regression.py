"""Brief 10: Who Will Leave? Logistic Regression on Telco Churn

Run from the repo root:   python analysis/brief10_logistic_regression.py
Data: data/telco-customer-churn/  (read its README.md first: source, license, data dictionary)
Output: docs/briefs/brief-10/results.json, shown on your site at briefs/brief-10/

This starter only LOADS and CHECKS the data. You build the analysis with your AI agent in VS Code,
one task from the brief at a time:
  - ask for the code, read it, run it, and check the output yourself before you use it;
  - put every number you report into the page with page.metric(...) / page.table(...) so it comes from code;
  - save your prompts in AI_DISCLOSURE.md. You must be able to explain every line in a cold call.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("briefs/brief-10", "Brief 10: Who Will Leave? Logistic Regression on Telco Churn", __file__)

# --- 1. Load and check (compare with the counts in the brief and in data/telco-customer-churn/README.md) ---
telco = load_and_check(pd.read_csv(data_path("telco-customer-churn", "WA_Fn-UseC_-Telco-Customer-Churn.csv")), "WA_Fn-UseC_-Telco-Customer-Churn.csv")
page.metric("WA_Fn-UseC_-Telco-Customer-Churn.csv: rows", telco.shape[0])
page.metric("WA_Fn-UseC_-Telco-Customer-Churn.csv: columns", telco.shape[1])

# --- 2. Your analysis goes here, one brief task at a time ---
# Example step: logistic regression with month-to-month as the baseline.
# import statsmodels.formula.api as smf
# telco['churn01'] = (telco['Churn'] == 'Yes').astype(int)
# model = smf.logit("churn01 ~ tenure + MonthlyCharges + C(Contract, Treatment('Month-to-month'))", data=telco).fit()

# --- 3. What is still to do (shown as a checklist on your page; delete items as you finish) ---
page.todo('Confirm Churn is Yes/No for every customer; find the churn rate; check the type of TotalCharges.',
          'Fit a logistic regression: Churn on tenure, MonthlyCharges and Contract (month-to-month baseline); report odds ratios.',
          'Score at cutoffs 0.3, 0.5, 0.7: confusion matrix, accuracy, precision, recall.',
          'Finish every remaining task in the brief on Canvas.',
          'Write your answer in docs/briefs/brief-10/index.html and fill in AI_DISCLOSURE.md.')

page.write()
