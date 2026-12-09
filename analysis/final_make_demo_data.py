"""Make the SYNTHETIC demo data for the final-project dashboard skeleton.

Run:  python analysis/final_make_demo_data.py   -> data/demo-coffee-chain/coffee_weekly.csv

This data is invented (fixed random seed 310) so the dashboard skeleton works on day one. It is not a
real company. Your team replaces it with its own Kaggle dataset (see the Final Project Overview).
"""
import numpy as np
import pandas as pd

from _common import DATA

rng = np.random.default_rng(310)
stores = pd.DataFrame({"store_id": np.arange(1, 61)})
stores["region"] = rng.choice(["North", "South", "West"], size=len(stores), p=[0.35, 0.40, 0.25])
stores["drive_thru"] = rng.binomial(1, 0.45, len(stores))
stores["store_size_sqft"] = rng.normal(1800, 350, len(stores)).round(-1)
weeks = pd.DataFrame({"week": np.arange(1, 105)})
weeks["week_start"] = pd.date_range("2024-01-01", periods=104, freq="W-MON").date
df = stores.merge(weeks, how="cross")
season = 20 * np.sin(2 * np.pi * (df["week"] - 10) / 52)
base_temp = df["region"].map({"North": 50, "South": 70, "West": 62})
df["temp_f"] = (base_temp + season + rng.normal(0, 6, len(df))).round(1)
df["promo"] = rng.binomial(1, 0.3, len(df))
noise = rng.normal(0, 650, len(df))
df["sales"] = (2600 + 380 * df["promo"] + 700 * df["drive_thru"] + 0.9 * df["store_size_sqft"]
               + 22 * df["temp_f"] - 0.35 * (df["temp_f"] - 62) ** 2
               + df["region"].map({"North": 0, "South": 150, "West": 300}) + noise)
spike = rng.random(len(df)) < 0.01           # a few event weeks, so the outlier control matters
df.loc[spike, "sales"] += rng.normal(3500, 800, spike.sum())
df["sales"] = df["sales"].round(2)
out = DATA / "demo-coffee-chain" / "coffee_weekly.csv"
out.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(out, index=False)
print(f"wrote {out} {df.shape}")
