# Demo coffee chain (SYNTHETIC)

Invented data for the final-project dashboard skeleton in `docs/final/`. It is **not real** and describes no real company. Made by `analysis/final_make_demo_data.py` with random seed 310 (re-running it reproduces the same file).

| | |
|---|---|
| Source | Generated for this course |
| License | CC0 1.0 (Public Domain) |
| In this repo? | Yes |
| Used in | Final-project dashboard skeleton (replace with your team's dataset) |

`coffee_weekly.csv`: 6,240 rows x 9 columns (60 stores x 104 weeks). One row is one store-week.

| Column | Type | Meaning |
|---|---|---|
| `store_id` | int | Store number, 1-60 |
| `region` | text | North, South or West |
| `drive_thru` | int | 1 if the store has a drive-thru |
| `store_size_sqft` | float | Store size, sq ft |
| `week` | int | Week number, 1-104 |
| `week_start` | date | Monday the week starts |
| `temp_f` | float | Average temperature that week, deg F |
| `promo` | int | 1 if a promotion ran that week |
| `sales` | float | Weekly sales, US$ |
