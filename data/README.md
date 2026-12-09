# Course data

Every dataset used in BUS 310 (Spring 2027). Each folder has a `README.md` with the source, license, row and column counts, a data dictionary, and which week or brief uses it.

| Folder | Dataset | Source | License | In repo? | Size | Used in |
|---|---|---|---|---|---|---|
| [`olist-brazilian-ecommerce/`](olist-brazilian-ecommerce/README.md) | Brazilian E-Commerce Public Dataset by Olist | https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce | CC BY-NC-SA 4.0 | Yes | 65.8 MB | Week 1 Session A (Olist tour), Brief 1 (Week 2, joins), Brief 8 (Week 10, simple regression) |
| [`insurance/`](insurance/README.md) | Medical Cost Personal Datasets (insurance) | https://www.kaggle.com/datasets/mirichoi0218/insurance | Open Database License (ODbL) 1.0 / Database Contents License | Yes | 56 KB | Set Up Your Toolkit check (Week 1), Brief 5 (Week 6, one-sample t test) |
| [`walmart-weekly-sales/`](walmart-weekly-sales/README.md) | Walmart Dataset (weekly store sales) | https://www.kaggle.com/datasets/yasserh/walmart-dataset | CC0 1.0 (Public Domain) | Yes | 364 KB | Brief 4 (Week 5, confidence interval) |
| [`plato-pizza-sales/`](plato-pizza-sales/README.md) | Pizza Restaurant Sales (Plato's Pizza) | https://www.kaggle.com/datasets/shilongzhuang/pizza-sales | Public Domain (per Maven Analytics Data Playground; Kaggle lists "Other (specified in description)") | Yes | 5.6 MB | Brief 3 (Week 4, aggregation and grain) |
| [`ibm-hr-attrition/`](ibm-hr-attrition/README.md) | IBM HR Analytics Employee Attrition & Performance | https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset | Open Database License (ODbL) 1.0 / Database Contents License (as listed on Kaggle) | Yes | 228 KB | Brief 6 (Week 7, chi-squared test) |
| [`bike-sharing-demand/`](bike-sharing-demand/README.md) | Bike Sharing Dataset (daily rentals and weather) | https://www.kaggle.com/datasets/yasserh/bike-sharing-dataset | CC0 1.0 (Public Domain) as listed on Kaggle; the original UCI data is CC BY 4.0, so credit it | Yes | 56 KB | Brief 7 (Week 9, correlation and confounding) |
| [`customer-personality/`](customer-personality/README.md) | Customer Personality Analysis (marketing campaign) | https://www.kaggle.com/datasets/imakash3011/customer-personality-analysis | CC0 1.0 (Public Domain) | Yes | 220 KB | Brief 2 (Week 3, descriptive statistics and data quality) |
| [`king-county-house-sales/`](king-county-house-sales/README.md) | House Sales in King County, USA | https://www.kaggle.com/datasets/harlfoxem/housesalesprediction | CC0 1.0 (Public Domain) | Yes | 2.5 MB | Brief 9 (Week 11, multiple regression) |
| [`telco-customer-churn/`](telco-customer-churn/README.md) | Telco Customer Churn (IBM sample data) | https://www.kaggle.com/datasets/blastchar/telco-customer-churn | Apache License 2.0 (IBM's copy in github.com/IBM/telco-customer-churn-on-icp4d) | Yes | 970 KB | Brief 10 (Week 13, logistic regression) |
| [`demo-coffee-chain/`](demo-coffee-chain/README.md) | Synthetic coffee-chain weekly sales (demo) | made by `analysis/final_make_demo_data.py` | CC0 1.0 | Yes | 0.3 MB | Final-project dashboard skeleton |

## Rules for data

- **Check the license before you commit data.** These files were checked when the repo was built. For your final project, check your own dataset's license on Kaggle. If it does not allow redistribution, keep the file local (add it to `.gitignore`) and commit only your results.
- **Olist is non-commercial (CC BY-NC-SA 4.0).** Class work and a personal portfolio are fine; do not use it in anything sold or paid.
- **Bike Sharing needs credit.** Kaggle lists it as CC0, but it is the UCI Bike Sharing Dataset (CC BY 4.0). Keep the credit to Hadi Fanaee-T and UCI on your Brief 7 page.
- The full Olist geolocation file (1,000,163 rows, 61 MB) is too big for GitHub; `olist_geolocation_by_zip_prefix.csv` summarizes it (no brief needs it).
- Paths: the Canvas briefs say "put the file in the data folder of your BUS310 project". In this repo the file is already in `data/<dataset>/`, so skip the download step and load it from there.
