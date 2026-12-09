# IBM HR Analytics Employee Attrition & Performance

A fictional data set created by IBM data scientists. One row is one employee. Attrition = Yes means the employee left.

| | |
|---|---|
| Source | https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset |
| License | Open Database License (ODbL) 1.0 / Database Contents License (as listed on Kaggle) (https://opendatacommons.org/licenses/odbl/1-0/) |
| In this repo? | Included in this repo |
| Used in | Brief 6 (Week 7, chi-squared test) |
| Attribution | pavansubhash, IBM HR Analytics Employee Attrition & Performance, Kaggle, ODbL. Fictional data created by IBM data scientists. |

**License note.** Free to share and adapt with attribution; a shared adapted database must stay under ODbL. The data is fictional (an IBM sample).

## Load it

```python
import pandas as pd
df = pd.read_csv("data/ibm-hr-attrition/WA_Fn-UseC_-HR-Employee-Attrition.csv")
print(df.shape)
```

## Files and data dictionary

The meanings below describe each column. They do not tell you about problems in the data: finding those is part of the work.

### `WA_Fn-UseC_-HR-Employee-Attrition.csv`

1,470 rows x 35 columns, 228 KB

| Column | Type | Meaning |
|---|---|---|
| `Age` | int64 | Employee age. |
| `Attrition` | str | Yes if the employee left, No otherwise. |
| `BusinessTravel` | str | How often the employee travels. |
| `DailyRate` | int64 | Daily pay rate (IBM synthetic units). |
| `Department` | str | Department. |
| `DistanceFromHome` | int64 | Distance from home to work (synthetic units). |
| `Education` | int64 | Education. HR: 1 Below College ... 5 Doctor. Marketing: education level as text. |
| `EducationField` | str | Field of study. |
| `EmployeeCount` | int64 | Employee count field from the source system. |
| `EmployeeNumber` | int64 | Employee ID. |
| `EnvironmentSatisfaction` | int64 | 1 Low, 2 Medium, 3 High, 4 Very High. |
| `Gender` | str | Female or Male. |
| `HourlyRate` | int64 | Hourly pay rate (synthetic). |
| `JobInvolvement` | int64 | 1 Low, 2 Medium, 3 High, 4 Very High. |
| `JobLevel` | int64 | Job level, 1 (entry) to 5. |
| `JobRole` | str | Job title. |
| `JobSatisfaction` | int64 | 1 Low, 2 Medium, 3 High, 4 Very High. |
| `MaritalStatus` | str | Single, Married or Divorced. |
| `MonthlyIncome` | int64 | Monthly income (synthetic US$). |
| `MonthlyRate` | int64 | Monthly rate (synthetic). |
| `NumCompaniesWorked` | int64 | Number of previous employers. |
| `Over18` | str | Whether the employee is over 18 (Y/N). |
| `OverTime` | str | Yes if the employee works overtime. |
| `PercentSalaryHike` | int64 | Last salary increase, %. |
| `PerformanceRating` | int64 | 1 Low, 2 Good, 3 Excellent, 4 Outstanding. |
| `RelationshipSatisfaction` | int64 | 1 Low, 2 Medium, 3 High, 4 Very High. |
| `StandardHours` | int64 | Standard hours field from the source system. |
| `StockOptionLevel` | int64 | Stock option level, 0-3. |
| `TotalWorkingYears` | int64 | Total years worked. |
| `TrainingTimesLastYear` | int64 | Trainings attended last year. |
| `WorkLifeBalance` | int64 | 1 Bad, 2 Good, 3 Better, 4 Best. |
| `YearsAtCompany` | int64 | Years at this company. |
| `YearsInCurrentRole` | int64 | Years in the current role. |
| `YearsSinceLastPromotion` | int64 | Years since the last promotion. |
| `YearsWithCurrManager` | int64 | Years with the current manager. |
