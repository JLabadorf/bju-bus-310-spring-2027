"""Week 1: toolkit check (insurance) and Olist tour.  Run:  python analysis/week01_toolkit_check.py

Fills docs/week-01/ on your site. If this runs and the page shows (1338, 7), your toolkit works.
Then ask your AI agent to explain each line of this file, and save that prompt in AI_DISCLOSURE.md.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("week-01", "Week 1: Toolkit Check and the Olist Tables", __file__)

# 1. Toolkit check: the Set Up Your Toolkit page says this prints (1338, 7).
ins = load_and_check(pd.read_csv(data_path("insurance", "insurance.csv")), "insurance.csv")
page.metric("insurance.csv rows", ins.shape[0])
page.metric("insurance.csv columns", ins.shape[1])
page.note(f"Toolkit check: pd.read_csv('data/insurance/insurance.csv').shape = {ins.shape}.")

# 2. Olist tour: the tables and their sizes. Draw the tables on paper and mark the keys that link them.
olist = {
    "orders": "olist_orders_dataset.csv", "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv", "reviews": "olist_order_reviews_dataset.csv",
    "customers": "olist_customers_dataset.csv", "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv", "category_translation": "product_category_name_translation.csv",
    "geolocation (by ZIP prefix)": "olist_geolocation_by_zip_prefix.csv",
}
rows = []
for name, fn in olist.items():
    df = pd.read_csv(data_path("olist-brazilian-ecommerce", fn), nrows=None)
    rows.append([name, fn, df.shape[0], df.shape[1], ", ".join(c for c in df.columns if c.endswith("_id") or "zip" in c)])
page.table("The Olist tables", ["Table", "File", "Rows", "Columns", "Key-like columns"], rows)
page.bar_chart("Rows per Olist table", [r[0] for r in rows], [r[2] for r in rows], y_label="Rows")
page.todo("Publish your site with GitHub Pages (main branch, /docs folder) and open it in a private window.",
          "Ask your AI agent to explain one line of this script; save the prompt in AI_DISCLOSURE.md.",
          "Edit docs/index.html: put your name in the header.")
page.write()
