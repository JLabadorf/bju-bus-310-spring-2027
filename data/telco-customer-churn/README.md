# Telco Customer Churn (IBM sample data)

IBM sample data for a telecom company. One row is one customer. Churn = Yes means the customer left in the last month.

| | |
|---|---|
| Source | https://www.kaggle.com/datasets/blastchar/telco-customer-churn |
| License | Apache License 2.0 (IBM's copy in github.com/IBM/telco-customer-churn-on-icp4d) (https://github.com/IBM/telco-customer-churn-on-icp4d/blob/master/LICENSE) |
| In this repo? | Included in this repo |
| Used in | Brief 10 (Week 13, logistic regression) |
| Attribution | IBM, Telco Customer Churn sample data, from https://github.com/IBM/telco-customer-churn-on-icp4d (Apache License 2.0). Same data as the Kaggle copy by BlastChar. |

**License note.** Kaggle lists this file as "Data files © Original Authors", which does not allow redistribution. The file here comes instead from IBM's own public repository (data/Telco-Customer-Churn.csv), which is under the Apache License 2.0. We checked: it is identical to the Kaggle file (7,043 rows x 21 columns, same values; only line endings differ). It keeps the Kaggle file name so the brief's instructions match.

## Load it

```python
import pandas as pd
df = pd.read_csv("data/telco-customer-churn/WA_Fn-UseC_-Telco-Customer-Churn.csv")
print(df.shape)
```

## Files and data dictionary

The meanings below describe each column. They do not tell you about problems in the data: finding those is part of the work.

### `WA_Fn-UseC_-Telco-Customer-Churn.csv`

7,043 rows x 21 columns, 970 KB

| Column | Type | Meaning |
|---|---|---|
| `customerID` | str | Customer ID. |
| `gender` | str | Female or Male. |
| `SeniorCitizen` | int64 | 1 if 65 or older. |
| `Partner` | str | Yes/No: has a partner. |
| `Dependents` | str | Yes/No: has dependents. |
| `tenure` | int64 | Months as a customer. |
| `PhoneService` | str | Yes/No. |
| `MultipleLines` | str | Yes, No, or No phone service. |
| `InternetService` | str | DSL, Fiber optic, or No. |
| `OnlineSecurity` | str | Yes, No, or No internet service. |
| `OnlineBackup` | str | Yes, No, or No internet service. |
| `DeviceProtection` | str | Yes, No, or No internet service. |
| `TechSupport` | str | Yes, No, or No internet service. |
| `StreamingTV` | str | Yes, No, or No internet service. |
| `StreamingMovies` | str | Yes, No, or No internet service. |
| `Contract` | str | Month-to-month, One year, or Two year. |
| `PaperlessBilling` | str | Yes/No. |
| `PaymentMethod` | str | How the customer pays. |
| `MonthlyCharges` | float64 | Current monthly charge, US$. |
| `TotalCharges` | str | Total charged over the customer's tenure, US$. |
| `Churn` | str | Yes if the customer left in the last month. |
