# Walmart Dataset (weekly store sales)

Weekly sales for 45 Walmart stores, Feb 5, 2010 to Oct 26, 2012, with holiday, weather and economic columns. Dates are day-month-year.

| | |
|---|---|
| Source | https://www.kaggle.com/datasets/yasserh/walmart-dataset |
| License | CC0 1.0 (Public Domain) (https://creativecommons.org/publicdomain/zero/1.0/) |
| In this repo? | Included in this repo |
| Used in | Brief 4 (Week 5, confidence interval) |
| Attribution | M Yasser H, Walmart Dataset, Kaggle, CC0. |

**License note.** No restrictions. Attribution is still good practice.

## Load it

```python
import pandas as pd
df = pd.read_csv("data/walmart-weekly-sales/Walmart.csv")
print(df.shape)
```

## Files and data dictionary

The meanings below describe each column. They do not tell you about problems in the data: finding those is part of the work.

### `Walmart.csv`

6,435 rows x 8 columns, 364 KB

| Column | Type | Meaning |
|---|---|---|
| `Store` | int64 | Store number (1-45). |
| `Date` | str | Week. Walmart: week start, written DD-MM-YYYY. Avocado: week ending date (YYYY-MM-DD). |
| `Weekly_Sales` | float64 | Store sales for the week, US$. |
| `Holiday_Flag` | int64 | 1 if the week contains a major holiday (Super Bowl, Labor Day, Thanksgiving, Christmas), else 0. |
| `Temperature` | float64 | Average temperature in the region that week, deg F. |
| `Fuel_Price` | float64 | Fuel cost in the region, US$ per gallon. |
| `CPI` | float64 | Consumer price index. |
| `Unemployment` | float64 | Unemployment rate, %. |
