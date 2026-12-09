# Pizza Restaurant Sales (Plato's Pizza)

All 2015 sales for one restaurant, Plato's Pizza. One row is one pizza type and size within an order, with a quantity. Excel workbook, one sheet named pizza_sales.

| | |
|---|---|
| Source | https://www.kaggle.com/datasets/shilongzhuang/pizza-sales |
| License | Public Domain (per Maven Analytics Data Playground; Kaggle lists "Other (specified in description)") (https://mavenanalytics.io/data-playground/pizza-place-sales) |
| In this repo? | Included in this repo |
| Used in | Brief 3 (Week 4, aggregation and grain) |
| Attribution | Shi Long Zhuang, Pizza Restaurant Sales, Kaggle; original data: Maven Analytics Pizza Place Sales (source: Vincent Arel-Bundock, Rdatasets), listed as Public Domain. |

**License note.** Kaggle's license field says "Other". The original publisher, Maven Analytics, lists the Pizza Place Sales data as Public Domain (source: Rdatasets). This file is a one-sheet reshaping of that data.

## Load it

```python
import pandas as pd
df = pd.read_excel("data/plato-pizza-sales/Data Model - Pizza Sales.xlsx")
print(df.shape)
```

## Files and data dictionary

The meanings below describe each column. They do not tell you about problems in the data: finding those is part of the work.

### `Data Model - Pizza Sales.xlsx`

48,620 rows x 12 columns, 5.6 MB

| Column | Type | Meaning |
|---|---|---|
| `order_details_id` | int64 | Row key: one pizza type and size within an order. |
| `order_id` | int64 | Order key; links orders, items, payments and reviews. |
| `pizza_id` | str | Pizza type + size code (e.g. hawaiian_m). |
| `quantity` | int64 | Number of pizzas of this type and size on this order line. |
| `order_date` | datetime64[us] | Date the order was placed. |
| `order_time` | object | Time the order was placed. |
| `unit_price` | float64 | Price of one pizza, US$. |
| `total_price` | float64 | unit_price x quantity, US$ (for this line, not the whole order). |
| `pizza_size` | str | S, M, L, XL or XXL. |
| `pizza_category` | str | Classic, Chicken, Supreme or Veggie. |
| `pizza_ingredients` | str | Ingredients as shown on the menu. |
| `pizza_name` | str | Menu name of the pizza. |
