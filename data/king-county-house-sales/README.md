# House Sales in King County, USA

Home sales in King County, Washington (Seattle area), May 2014 to May 2015. One row is one sale; price is in dollars.

| | |
|---|---|
| Source | https://www.kaggle.com/datasets/harlfoxem/housesalesprediction |
| License | CC0 1.0 (Public Domain) (https://creativecommons.org/publicdomain/zero/1.0/) |
| In this repo? | Included in this repo |
| Used in | Brief 9 (Week 11, multiple regression) |
| Attribution | harlfoxem, House Sales in King County, USA, Kaggle, CC0. |

**License note.** No restrictions. Attribution is still good practice.

## Load it

```python
import pandas as pd
df = pd.read_csv("data/king-county-house-sales/kc_house_data.csv")
print(df.shape)
```

## Files and data dictionary

The meanings below describe each column. They do not tell you about problems in the data: finding those is part of the work.

### `kc_house_data.csv`

21,613 rows x 21 columns, 2.5 MB

| Column | Type | Meaning |
|---|---|---|
| `id` | int64 | House ID. |
| `date` | str | Sale date. |
| `price` | float64 | Price. Olist: item price in R$. King County: sale price in US$. |
| `bedrooms` | int64 | Bedrooms. |
| `bathrooms` | float64 | Bathrooms (0.5 = toilet without shower). |
| `sqft_living` | int64 | Interior living space, sq ft. |
| `sqft_lot` | int64 | Lot size, sq ft. |
| `floors` | float64 | Floors. |
| `waterfront` | int64 | 1 if waterfront. |
| `view` | int64 | View rating, 0-4. |
| `condition` | int64 | Condition, 1-5. |
| `grade` | int64 | King County building grade, 1-13. |
| `sqft_above` | int64 | Living space above ground, sq ft. |
| `sqft_basement` | int64 | Living space below ground, sq ft. |
| `yr_built` | int64 | Year built. |
| `yr_renovated` | int64 | Year of last renovation (0 = never). |
| `zipcode` | int64 | ZIP code. |
| `lat` | float64 | Latitude. |
| `long` | float64 | Longitude. |
| `sqft_living15` | int64 | Average living space of the 15 nearest neighbors, sq ft. |
| `sqft_lot15` | int64 | Average lot size of the 15 nearest neighbors, sq ft. |
