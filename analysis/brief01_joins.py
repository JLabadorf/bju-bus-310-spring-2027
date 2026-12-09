"""Brief 1: Joining Orders, Payments and Customers

Run from the repo root:   python analysis/brief01_joins.py
Data: data/olist-brazilian-ecommerce/  (read its README.md first: source, license, data dictionary)
Output: docs/briefs/brief-01/results.json, shown on your site at briefs/brief-01/

This starter only LOADS and CHECKS the data. You build the analysis with your AI agent in VS Code,
one task from the brief at a time:
  - ask for the code, read it, run it, and check the output yourself before you use it;
  - put every number you report into the page with page.metric(...) / page.table(...) so it comes from code;
  - save your prompts in AI_DISCLOSURE.md. You must be able to explain every line in a cold call.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("briefs/brief-01", "Brief 1: Joining Orders, Payments and Customers", __file__)

# --- 1. Load and check (compare with the counts in the brief and in data/olist-brazilian-ecommerce/README.md) ---
orders = load_and_check(pd.read_csv(data_path("olist-brazilian-ecommerce", "olist_orders_dataset.csv")), "olist_orders_dataset.csv")
page.metric("olist_orders_dataset.csv: rows", orders.shape[0])
page.metric("olist_orders_dataset.csv: columns", orders.shape[1])
payments = load_and_check(pd.read_csv(data_path("olist-brazilian-ecommerce", "olist_order_payments_dataset.csv")), "olist_order_payments_dataset.csv")
page.metric("olist_order_payments_dataset.csv: rows", payments.shape[0])
page.metric("olist_order_payments_dataset.csv: columns", payments.shape[1])
customers = load_and_check(pd.read_csv(data_path("olist-brazilian-ecommerce", "olist_customers_dataset.csv")), "olist_customers_dataset.csv")
page.metric("olist_customers_dataset.csv: rows", customers.shape[0])
page.metric("olist_customers_dataset.csv: columns", customers.shape[1])

# --- 2. Your analysis goes here, one brief task at a time ---
# Example step (ask your agent to explain it): is order_id unique in each table?
# for name, df in [('orders', orders), ('payments', payments)]:
#     page.metric(f'{name}: distinct order_id', df['order_id'].nunique())

# --- 3. What is still to do (shown as a checklist on your page; delete items as you finish) ---
page.todo('Check the keys: rows vs. distinct order_id in orders and payments; distinct customer_id in customers.',
          "Merge orders and payments twice (how='left' and how='inner'); record the row counts before and after.",
          'Finish every remaining task in the brief on Canvas.',
          'Write your answer in docs/briefs/brief-01/index.html and fill in AI_DISCLOSURE.md.')

page.write()
