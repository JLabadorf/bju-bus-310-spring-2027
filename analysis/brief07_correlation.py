"""Brief 7: Weather and Rentals: Correlation and Confounding in Bike-Share Demand

Run from the repo root:   python analysis/brief07_correlation.py
Data: data/bike-sharing-demand/  (read its README.md first: source, license, data dictionary)
Output: docs/briefs/brief-07/results.json, shown on your site at briefs/brief-07/

This starter only LOADS and CHECKS the data. You build the analysis with your AI agent in VS Code,
one task from the brief at a time:
  - ask for the code, read it, run it, and check the output yourself before you use it;
  - put every number you report into the page with page.metric(...) / page.table(...) so it comes from code;
  - save your prompts in AI_DISCLOSURE.md. You must be able to explain every line in a cold call.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("briefs/brief-07", "Brief 7: Weather and Rentals: Correlation and Confounding in Bike-Share Demand", __file__)

# --- 1. Load and check (compare with the counts in the brief and in data/bike-sharing-demand/README.md) ---
bikes = load_and_check(pd.read_csv(data_path("bike-sharing-demand", "day.csv")), "day.csv")
page.metric("day.csv: rows", bikes.shape[0])
page.metric("day.csv: columns", bikes.shape[1])

# --- 2. Your analysis goes here, one brief task at a time ---
# Example step: the correlation of daily rentals with temperature, all days together.
# r_all = bikes['temp'].corr(bikes['cnt'])
# Example step: the same correlation inside each year (yr = 0 or 1).
# r_by_year = bikes.groupby('yr').apply(lambda g: g['temp'].corr(g['cnt']))

# --- 3. What is still to do (shown as a checklist on your page; delete items as you finish) ---
page.todo('Say what one row is; decode season, yr and weathersit; check that casual + registered = cnt; find any impossible value.',
          'Scatter cnt vs temp colored by year; find r for all days and for each year.',
          'Find r of cnt with hum for all days and inside each season; explain the difference.',
          'Finish every remaining task in the brief on Canvas.',
          'Write your answer in docs/briefs/brief-07/index.html, keep the UCI credit from the data README, and fill in AI_DISCLOSURE.md.')

page.write()
