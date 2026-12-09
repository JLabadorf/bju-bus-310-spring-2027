"""Brief 8: Freight Cost per Kilogram: Simple Regression on Olist Items

Run from the repo root:   python analysis/brief08_simple_regression.py
Data: data/olist-brazilian-ecommerce/  (read its README.md first: source, license, data dictionary)
Output: docs/briefs/brief-08/results.json, shown on your site at briefs/brief-08/

This starter only LOADS and CHECKS the data. You build the analysis with your AI agent in VS Code,
one task from the brief at a time:
  - ask for the code, read it, run it, and check the output yourself before you use it;
  - put every number you report into the page with page.metric(...) / page.table(...) so it comes from code;
  - save your prompts in AI_DISCLOSURE.md. You must be able to explain every line in a cold call.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("briefs/brief-08", "Brief 8: Freight Cost per Kilogram: Simple Regression on Olist Items", __file__)

# --- 1. Load and check (compare with the counts in the brief and in data/olist-brazilian-ecommerce/README.md) ---
items = load_and_check(pd.read_csv(data_path("olist-brazilian-ecommerce", "olist_order_items_dataset.csv")), "olist_order_items_dataset.csv")
page.metric("olist_order_items_dataset.csv: rows", items.shape[0])
page.metric("olist_order_items_dataset.csv: columns", items.shape[1])
products = load_and_check(pd.read_csv(data_path("olist-brazilian-ecommerce", "olist_products_dataset.csv")), "olist_products_dataset.csv")
page.metric("olist_products_dataset.csv: rows", products.shape[0])
page.metric("olist_products_dataset.csv: columns", products.shape[1])

# --- 2. Your analysis goes here, one brief task at a time ---
# Example step: the merge, with row counts before and after.
# merged = items.merge(products, on='product_id', how='left', validate='many_to_one')
# print(len(items), '->', len(merged))

# --- 3. What is still to do (shown as a checklist on your page; delete items as you finish) ---
page.todo('Merge order_items with products on product_id; confirm the row count stays 112,650.',
          'Count missing and zero weights and decide what to do; convert grams to kilograms.',
          'Fit freight_value = a + b x weight_kg (statsmodels OLS); report slope, intercept and R-squared; check the residual plot.',
          'Finish every remaining task in the brief on Canvas.',
          'Write your answer in docs/briefs/brief-08/index.html and fill in AI_DISCLOSURE.md.')

page.write()
