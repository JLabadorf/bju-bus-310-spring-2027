# Bike Sharing Dataset (daily rentals and weather)

Daily rental counts for a city bike-sharing system, with the weather and calendar for each day, over two years (730 days). One row is one day for the whole system. The data are the UCI Bike Sharing Dataset (Capital Bikeshare, Washington, D.C.); this Kaggle copy relabels the two years as 2018 and 2019.

| | |
|---|---|
| Source | https://www.kaggle.com/datasets/yasserh/bike-sharing-dataset |
| License | CC0: Public Domain, as listed on Kaggle (https://creativecommons.org/publicdomain/zero/1.0/). The original UCI dataset is CC BY 4.0 (https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset), so we credit it too |
| In this repo? | Included in this repo |
| Used in | Brief 7 (Week 9, correlation and confounding) |
| Attribution | Original data: Hadi Fanaee-T, Bike Sharing [Dataset], UCI Machine Learning Repository, https://doi.org/10.24432/C5W894, CC BY 4.0 (daily data from Capital Bikeshare and weather and holiday records). Kaggle copy: M Yasser H, Bike Sharing Dataset, Kaggle, CC0. |

**License note.** Free to share and adapt. Keep the credit to Fanaee-T (UCI) when you publish your work; that satisfies both the Kaggle CC0 listing and the original CC BY 4.0 license.

**Dates.** Kaggle's copy labels the days 01-01-2018 to 31-12-2019. The UCI original covers 2011 and 2012. Use the dates only as labels for "year 1" and "year 2", and do not look up real 2018 or 2019 weather.

## Load it

```python
import pandas as pd
df = pd.read_csv("data/bike-sharing-demand/day.csv")
print(df.shape)
```

## Files and data dictionary

The meanings below describe each column. They do not tell you about problems in the data: finding those is part of the work.

### `day.csv`

730 rows x 16 columns, 56 KB

| Column | Type | Meaning |
|---|---|---|
| `instant` | int64 | Row number (1 to 730). |
| `dteday` | str | Date, written DD-MM-YYYY. |
| `season` | int64 | 1 = winter, 2 = spring, 3 = summer, 4 = fall (the UCI coding; confirm it against each season's average `temp`). |
| `yr` | int64 | 0 = the first year in the file (labeled 2018), 1 = the second (labeled 2019). |
| `mnth` | int64 | Month, 1 to 12. |
| `holiday` | int64 | 1 if the day is a public holiday, else 0. |
| `weekday` | int64 | Day of the week, 0 to 6 (0 = Sunday). |
| `workingday` | int64 | 1 if the day is neither a weekend nor a holiday, else 0. |
| `weathersit` | int64 | 1 = clear or partly cloudy, 2 = mist or cloudy, 3 = light snow or light rain (no days are coded 4). |
| `temp` | float64 | Air temperature, deg C. |
| `atemp` | float64 | "Feels like" temperature, deg C. |
| `hum` | float64 | Relative humidity, %. |
| `windspeed` | float64 | Wind speed (the source gives no unit). |
| `casual` | int64 | Rentals by casual (non-member) users that day. |
| `registered` | int64 | Rentals by registered members that day. |
| `cnt` | int64 | Total rentals that day (`casual` + `registered`). |
