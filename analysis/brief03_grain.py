"""Brief 3: Getting the Grain Right: Revenue per Order at Plato's Pizza

Run from the repo root:   python analysis/brief03_grain.py
Data: data/plato-pizza-sales/  (read its README.md first: source, license, data dictionary)
Output: docs/briefs/brief-03/results.json, shown on your site at briefs/brief-03/

This starter only LOADS and CHECKS the data. You build the analysis with your AI agent in VS Code,
one task from the brief at a time:
  - ask for the code, read it, run it, and check the output yourself before you use it;
  - put every number you report into the page with page.metric(...) / page.table(...) so it comes from code;
  - save your prompts in AI_DISCLOSURE.md. You must be able to explain every line in a cold call.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("briefs/brief-03", "Brief 3: Getting the Grain Right: Revenue per Order at Plato's Pizza", __file__)

# --- 1. Load and check (compare with the counts in the brief and in data/plato-pizza-sales/README.md) ---
sales = load_and_check(pd.read_excel(data_path("plato-pizza-sales", "Data Model - Pizza Sales.xlsx")), "Data Model - Pizza Sales.xlsx")
page.metric("Data Model - Pizza Sales.xlsx: rows", sales.shape[0])
page.metric("Data Model - Pizza Sales.xlsx: columns", sales.shape[1])

# --- 2. Your analysis goes here, one brief task at a time ---
# Example step: what is one row? Look at one order that has several rows.
# print(sales[sales['order_id'] == sales['order_id'].value_counts().index[0]])

# --- 3. What is still to do (shown as a checklist on your page; delete items as you finish) ---
page.todo('Say what one row is. Count rows, distinct order_id values, and total pizzas (sum of quantity).',
          'Revenue per order from totals vs. the plain mean of total_price: explain the gap.',
          'Month by month: revenue, orders, revenue per order.',
          'Finish every remaining task in the brief on Canvas.',
          'Write your answer in docs/briefs/brief-03/index.html and fill in AI_DISCLOSURE.md.')

page.write()
