# Lab map: what you add to your site each week

Each brief or lab adds one page to your GitHub Pages portfolio. The pattern is always the same:

1. Read the data README in `data/<dataset>/`.
2. Run the starter script in `analysis/` and build the analysis with your AI agent, one brief task at a time.
3. The script writes `docs/<page>/results.json`; the page shows it. Write your answer on the page.
4. Update `AI_DISCLOSURE.md`, commit, push, and check the live page.

Due times are 1:30 PM (start of class). Dates follow the Spring 2027 course schedule in Canvas; if they differ, Canvas wins.
There is no class Feb 16–19 (Bible Conference) or Mar 15–19 (Spring Break). Week numbers count class weeks only (Weeks 1 to 14); the break weeks are not numbered.

| Week | Topic | Due | Data (`data/…`) | Script (`analysis/…`) | What you add to your site |
|---|---|---|---|---|---|
| 1 (Jan 13–15) | Course intro, AI orientation, the Olist data | Set Up Your Toolkit before Tue Jan 19 | `insurance/`, `olist-brazilian-ecommerce/` | `week01_toolkit_check.py` | Create your repo from the template, turn on GitHub Pages, put your name in `docs/site.json`, publish `week-01/` (toolkit check + Olist table map) |
| 2 (Jan 19–22) | Relational merging and joins | Brief 1, Thu Jan 21 | `olist-brazilian-ecommerce/` | `brief01_joins.py` | `briefs/brief-01/`: row counts before and after left and inner joins, revenue by state |
| 3 (Jan 26–29) | Descriptive statistics and data quality | Brief 2, Thu Jan 28 | `customer-personality/` (tab-separated) | `brief02_data_quality.py` | `briefs/brief-02/`: income summary two ways, your cleaning decision log |
| 4 (Feb 2–5) | Aggregation, granularity and probability; Unit Test 1 | Brief 3, Tue Feb 2 | `plato-pizza-sales/` (.xlsx) | `brief03_grain.py` | `briefs/brief-03/`: grain, revenue per order, a month-by-month line chart |
| 5 (Feb 9–12) | Sampling distributions and confidence intervals | Brief 4, Thu Feb 11 | `walmart-weekly-sales/` | `brief04_confidence_interval.py` | `briefs/brief-04/`: Store 20 interval, with a chart of the interval |
| 6 (Feb 23–26) | Comparing means: t tests and ANOVA | Brief 5, Thu Feb 25 | `insurance/` | `brief05_compare_means.py` (worked example: `example_compare_means.py`) | `briefs/brief-05/`: one-sample test vs $12,000, Welch t test for smokers vs non-smokers, ANOVA by region, verdict for the CFO |
| 7 (Mar 2–5) | Categorical analysis and chi-squared | Checkpoint 1, Tue Mar 2; Brief 6, Thu Mar 4 | `ibm-hr-attrition/` | `brief06_chi_squared.py` | `briefs/brief-06/`: 2×2 table and test. **Final project:** team, question and data on `final/plan.html` |
| 8 (Mar 9–12) | Unit Test 2 | Unit Test 2, Thu Mar 11 | – | – | No new page. Tidy your portfolio: home-page intro, fix any page that is not live |
| 9 (Mar 23–26) | Correlation and causation | Brief 7, Thu Mar 25 | `bike-sharing-demand/` | `brief07_correlation.py` | `briefs/brief-07/`: scatter of rentals vs temperature by year, r overall and within year and season, a confounder |
| 10 (Mar 30–Apr 2) | Simple linear regression | Brief 8, Thu Apr 1 | `olist-brazilian-ecommerce/` | `brief08_simple_regression.py` | `briefs/brief-08/`: scatter with fitted line, slope and R² in business terms |
| 11 (Apr 6–9) | Multiple regression | Checkpoint 2, Tue Apr 6; Brief 9, Thu Apr 8 | `king-county-house-sales/` | `brief09_multiple_regression.py` | `briefs/brief-09/`: coefficient table, train/test R². **Final project:** branch questions + analysis plan on `final/plan.html` |
| 12 (Apr 13–16) | Logistic regression and model evaluation | Brief 10, Thu Apr 15 | `telco-customer-churn/` | `brief10_logistic_regression.py` | `briefs/brief-10/`: odds ratios, confusion matrices at 3 cutoffs. **Final project:** start replacing the demo in `final/` with your team's data and branches |
| 13 (Apr 20–23) | Exam prep; Unit Test 3 (includes logistic regression) | Checkpoint 3, Tue Apr 20; Unit Test 3, Thu Apr 22 | your team's dataset | `final_build_results.py` | **Final project:** real `final/results.json` for every branch (Checkpoint 3) |
| 14 (Apr 27–30) | Final project lab; Checkpoint 4; rehearsal | Checkpoint 4, Thu Apr 29 | your team's dataset | `final_build_results.py` | `final/` live with working controls; practice with the `explain-my-analysis` skill |
| Finals (May 2–6) | Final dashboard (Sun May 2); Science Fair final exam (May 3–6) | – | – | – | Finished dashboard, team README section, AI disclosure for each member |

## Skills that help each week
- Weeks 1–4: `load-and-check-kaggle-data`, `data-quality-audit`, `pandas-merge-and-grain`
- Weeks 5–9: `run-hypothesis-test` (one-sample, Welch two-sample and ANOVA in Week 6; chi-squared in Week 7)
- Weeks 10–12: `run-regression`
- Every week: `precompute-results-json`, `publish-to-github-pages`, `write-ai-disclosure`, `explain-my-analysis` (cold-call prep)
- Weeks 12–14: `build-reactive-dashboard`
