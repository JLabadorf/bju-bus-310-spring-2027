# Customer Personality Analysis (marketing campaign)

One row is one customer household of a grocery chain. The file ends in .csv but is separated by TABS, not commas: read it with sep="\t".

| | |
|---|---|
| Source | https://www.kaggle.com/datasets/imakash3011/customer-personality-analysis |
| License | CC0 1.0 (Public Domain) (https://creativecommons.org/publicdomain/zero/1.0/) |
| In this repo? | Included in this repo |
| Used in | Brief 2 (Week 3, descriptive statistics and data quality) |
| Attribution | Akash Patel, Customer Personality Analysis, Kaggle, CC0. |

**License note.** No restrictions. Attribution is still good practice.

## Load it

```python
import pandas as pd
df = pd.read_csv("data/customer-personality/marketing_campaign.csv", sep="\t")
print(df.shape)
```

## Files and data dictionary

The meanings below describe each column. They do not tell you about problems in the data: finding those is part of the work.

### `marketing_campaign.csv`

2,240 rows x 29 columns, 220 KB

| Column | Type | Meaning |
|---|---|---|
| `ID` | int64 | Customer ID. |
| `Year_Birth` | int64 | Birth year of the customer. |
| `Education` | str | Education. HR: 1 Below College ... 5 Doctor. Marketing: education level as text. |
| `Marital_Status` | str | Marital status as recorded. |
| `Income` | float64 | Yearly household income, US$. |
| `Kidhome` | int64 | Number of small children in the household. |
| `Teenhome` | int64 | Number of teenagers in the household. |
| `Dt_Customer` | str | Date the customer enrolled (DD-MM-YYYY). |
| `Recency` | int64 | Days since the last purchase. |
| `MntWines` | int64 | Spent on wine, last 2 years. |
| `MntFruits` | int64 | Spent on fruit, last 2 years. |
| `MntMeatProducts` | int64 | Spent on meat, last 2 years. |
| `MntFishProducts` | int64 | Spent on fish, last 2 years. |
| `MntSweetProducts` | int64 | Spent on sweets, last 2 years. |
| `MntGoldProds` | int64 | Spent on gold products, last 2 years. |
| `NumDealsPurchases` | int64 | Purchases made with a discount. |
| `NumWebPurchases` | int64 | Purchases on the website. |
| `NumCatalogPurchases` | int64 | Purchases from the catalog. |
| `NumStorePurchases` | int64 | Purchases in stores. |
| `NumWebVisitsMonth` | int64 | Website visits last month. |
| `AcceptedCmp3` | int64 | 1 if accepted campaign 3. |
| `AcceptedCmp4` | int64 | 1 if accepted campaign 4. |
| `AcceptedCmp5` | int64 | 1 if accepted campaign 5. |
| `AcceptedCmp1` | int64 | 1 if the customer accepted the offer in campaign 1. |
| `AcceptedCmp2` | int64 | 1 if accepted campaign 2. |
| `Complain` | int64 | 1 if the customer complained in the last 2 years. |
| `Z_CostContact` | int64 | Cost of contacting the customer (source field, no documentation). |
| `Z_Revenue` | int64 | Revenue after a response (source field, no documentation). |
| `Response` | int64 | 1 if the customer accepted the offer in the last campaign. |
