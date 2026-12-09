# Brazilian E-Commerce Public Dataset by Olist

Real, anonymized orders from Olist, a Brazilian online marketplace, Sep 2016 to Oct 2018. Nine linked tables. Money is in Brazilian reais (R$).

| | |
|---|---|
| Source | https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce |
| License | CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/) |
| In this repo? | Included in this repo |
| Used in | Week 1 Session A (Olist tour), Brief 1 (Week 2, joins), Brief 8 (Week 10, simple regression) |
| Attribution | Olist and André Sionek / Francisco Magioli, Brazilian E-Commerce Public Dataset by Olist, Kaggle, CC BY-NC-SA 4.0. |

**License note.** Non-commercial use only, with attribution; if you share a modified copy, share it under the same license. Class work and a personal portfolio are non-commercial. Do not use this data in a paid or commercial product.

## Load it

```python
import pandas as pd
df = pd.read_csv("data/olist-brazilian-ecommerce/olist_customers_dataset.csv")
print(df.shape)
```

## Files and data dictionary

The meanings below describe each column. They do not tell you about problems in the data: finding those is part of the work.

### `olist_customers_dataset.csv`

99,441 rows x 5 columns, 9.0 MB

| Column | Type | Meaning |
|---|---|---|
| `customer_id` | str | Key to orders. Olist makes a new customer_id for each order. |
| `customer_unique_id` | str | The real customer; the same person keeps this ID across orders. |
| `customer_zip_code_prefix` | int64 | First 5 digits of the customer's ZIP code (CEP). |
| `customer_city` | str | Customer city. |
| `customer_state` | str | Customer state (two-letter code, e.g. SP). |

### `olist_order_items_dataset.csv`

112,650 rows x 7 columns, 15.4 MB

| Column | Type | Meaning |
|---|---|---|
| `order_id` | str | Order key; links orders, items, payments and reviews. |
| `order_item_id` | int64 | Sequence number of the item within the order (1, 2, 3, ...). |
| `product_id` | str | Product key; links to products. |
| `seller_id` | str | Seller key; links to sellers. |
| `shipping_limit_date` | str | Deadline for the seller to hand the item to the carrier. |
| `price` | float64 | Price. Olist: item price in R$. King County: sale price in US$. |
| `freight_value` | float64 | Freight charged for this item, in R$ (an order's freight is split across its items). |

### `olist_order_payments_dataset.csv`

103,886 rows x 5 columns, 5.8 MB

| Column | Type | Meaning |
|---|---|---|
| `order_id` | str | Order key; links orders, items, payments and reviews. |
| `payment_sequential` | int64 | Sequence number when an order is paid with more than one payment. |
| `payment_type` | str | Payment method (credit_card, boleto, voucher, debit_card, ...). |
| `payment_installments` | int64 | Number of installments chosen. |
| `payment_value` | float64 | Amount of this payment, in R$. |

### `olist_order_reviews_dataset.csv`

99,224 rows x 7 columns, 14.5 MB

| Column | Type | Meaning |
|---|---|---|
| `review_id` | str | Review key. |
| `order_id` | str | Order key; links orders, items, payments and reviews. |
| `review_score` | int64 | Customer rating, 1 (worst) to 5 (best). |
| `review_comment_title` | str | Review title (Portuguese, often blank). |
| `review_comment_message` | str | Review text (Portuguese, often blank). |
| `review_creation_date` | str | Date the satisfaction survey was sent. |
| `review_answer_timestamp` | str | When the customer answered the survey. |

### `olist_orders_dataset.csv`

99,441 rows x 8 columns, 17.7 MB

| Column | Type | Meaning |
|---|---|---|
| `order_id` | str | Order key; links orders, items, payments and reviews. |
| `customer_id` | str | Key to orders. Olist makes a new customer_id for each order. |
| `order_status` | str | Status (delivered, shipped, canceled, ...). |
| `order_purchase_timestamp` | str | When the order was placed. |
| `order_approved_at` | str | When payment was approved. |
| `order_delivered_carrier_date` | str | When the order was handed to the carrier. |
| `order_delivered_customer_date` | str | When the customer received the order. |
| `order_estimated_delivery_date` | str | Delivery date promised to the customer at purchase. |

### `olist_products_dataset.csv`

32,951 rows x 9 columns, 2.4 MB

| Column | Type | Meaning |
|---|---|---|
| `product_id` | str | Product key; links to products. |
| `product_category_name` | str | Product category, in Portuguese (translate with product_category_name_translation.csv). |
| `product_name_lenght` | float64 | Characters in the product name (column name is misspelled in the source). |
| `product_description_lenght` | float64 | Characters in the product description (misspelled in the source). |
| `product_photos_qty` | float64 | Number of product photos. |
| `product_weight_g` | float64 | Product weight in grams. |
| `product_length_cm` | float64 | Length in cm. |
| `product_height_cm` | float64 | Height in cm. |
| `product_width_cm` | float64 | Width in cm. |

### `olist_sellers_dataset.csv`

3,095 rows x 4 columns, 175 KB

| Column | Type | Meaning |
|---|---|---|
| `seller_id` | str | Seller key; links to sellers. |
| `seller_zip_code_prefix` | int64 | First 5 digits of the seller's ZIP code. |
| `seller_city` | str | Seller city. |
| `seller_state` | str | Seller state. |

### `product_category_name_translation.csv`

71 rows x 2 columns, 3 KB

| Column | Type | Meaning |
|---|---|---|
| `product_category_name` | str | Product category, in Portuguese (translate with product_category_name_translation.csv). |
| `product_category_name_english` | str | Category name in English. |

### `olist_geolocation_by_zip_prefix.csv` (summary of the original geolocation file)

19,015 rows x 6 columns, 852 KB

The original `olist_geolocation_dataset.csv` has 1,000,163 rows and is 61.3 MB, too big for this repo (GitHub warns above 50 MB). This file keeps one row per ZIP prefix: the median latitude and longitude, the most common city and state, and how many original rows were summarized (a pandas `groupby` on `geolocation_zip_code_prefix`, made when this repo was built). No brief needs it. If you want the full file, download it from the Kaggle page.

| Column | Type | Meaning |
|---|---|---|
| `geolocation_zip_code_prefix` | int64 | First 5 digits of a ZIP code (CEP). |
| `geolocation_lat` | float64 | Median latitude of all source points for this ZIP prefix. |
| `geolocation_lng` | float64 | Median longitude of all source points for this ZIP prefix. |
| `geolocation_city` | str | Most common city name for this ZIP prefix. |
| `geolocation_state` | str | Most common state for this ZIP prefix. |
| `n_points` | int64 | How many rows of the original geolocation file were summarized. |
