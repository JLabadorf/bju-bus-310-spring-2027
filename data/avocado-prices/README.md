# Avocado Prices

Weekly Hass avocado retail scan data, Jan 4, 2015 to Mar 25, 2018. One row is one week x one region x one type (conventional or organic). The region column mixes cities, multi-state regions and TotalUS.

| | |
|---|---|
| Source | https://www.kaggle.com/datasets/neuromusic/avocado-prices |
| License | Kaggle: "Database: Open Database, Contents: © Original Authors" (https://www.kaggle.com/datasets/neuromusic/avocado-prices) |
| In this repo? | NOT included in this repo (license does not clearly allow redistribution) |
| Used in | Brief 7 (Week 9, correlation and confounding) |
| Attribution | Justin Kiggins, Avocado Prices, Kaggle; data from the Hass Avocado Board. |

**License note.** The database structure is under ODbL, but the contents (the numbers) stay copyrighted by the original authors (the Hass Avocado Board). That does not clearly allow us to republish the file, so it is NOT in this repo. Download it yourself (below).

## Get the data yourself

1. Open https://www.kaggle.com/datasets/neuromusic/avocado-prices and sign in to Kaggle (free account).
2. Click **Download** and unzip.
3. Put `avocado.csv` in this folder: `data/avocado-prices/`.
4. Check the shape: `pd.read_csv("data/avocado-prices/avocado.csv").shape` should be the numbers below.

The repo's `.gitignore` keeps this file out of your commits, so you do not repost it by accident.

## Load it

```python
import pandas as pd
df = pd.read_csv("data/avocado-prices/avocado.csv")
print(df.shape)
```

## Files and data dictionary

The meanings below describe each column. They do not tell you about problems in the data: finding those is part of the work.

### `avocado.csv`

18,249 rows x 14 columns, 2.0 MB (not in this repo)

| Column | Type | Meaning |
|---|---|---|
| `Unnamed: 0` | int64 | Leftover row number from the source (not meaningful). |
| `Date` | str | Week. Walmart: week start, written DD-MM-YYYY. Avocado: week ending date (YYYY-MM-DD). |
| `AveragePrice` | float64 | Average price of a single avocado, US$. |
| `Total Volume` | float64 | Total avocados sold (units). |
| `4046` | float64 | Units sold of PLU 4046 (small Hass). |
| `4225` | float64 | Units sold of PLU 4225 (large Hass). |
| `4770` | float64 | Units sold of PLU 4770 (extra-large Hass). |
| `Total Bags` | float64 | Total bagged units. |
| `Small Bags` | float64 | Small bags. |
| `Large Bags` | float64 | Large bags. |
| `XLarge Bags` | float64 | Extra-large bags. |
| `type` | str | conventional or organic. |
| `year` | int64 | Year. |
| `region` | str | Region. Insurance: US region (northeast, northwest, southeast, southwest). Avocado: city, multi-state region, or TotalUS. |
