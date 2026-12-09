# Medical Cost Personal Datasets (insurance)

Practice data from the examples in Brett Lantz's Machine Learning with R. One row is one insured person. Not real claims.

| | |
|---|---|
| Source | https://www.kaggle.com/datasets/mirichoi0218/insurance |
| License | Open Database License (ODbL) 1.0 / Database Contents License (https://opendatacommons.org/licenses/odbl/1-0/) |
| In this repo? | Included in this repo |
| Used in | Set Up Your Toolkit check (Week 1), Brief 5 (Week 6, one-sample t test) |
| Attribution | Miri Choi, Medical Cost Personal Datasets, Kaggle (data from Brett Lantz, Machine Learning with R), ODbL. |

**License note.** Free to share and adapt with attribution; a shared adapted database must stay under ODbL.

## Load it

```python
import pandas as pd
df = pd.read_csv("data/insurance/insurance.csv")
print(df.shape)
```

## Files and data dictionary

The meanings below describe each column. They do not tell you about problems in the data: finding those is part of the work.

### `insurance.csv`

1,338 rows x 7 columns, 56 KB

| Column | Type | Meaning |
|---|---|---|
| `age` | int64 | Age in years. |
| `sex` | str | female or male. |
| `bmi` | float64 | Body mass index (kg/m^2). |
| `children` | int64 | Number of children/dependents covered. |
| `smoker` | str | yes or no. |
| `region` | str | Region. Insurance: US region (northeast, northwest, southeast, southwest). Avocado: city, multi-state region, or TotalUS. |
| `charges` | float64 | Yearly medical costs billed by the insurer, in US$. |
