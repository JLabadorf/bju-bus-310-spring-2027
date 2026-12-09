"""Brief 5: Who Costs More? Comparing Medical Charges With t Tests and ANOVA

Run from the repo root:   python analysis/brief05_compare_means.py
Data: data/insurance/  (read its README.md first: source, license, data dictionary)
Output: docs/briefs/brief-05/results.json, shown on your site at briefs/brief-05/

Three questions, three tests (see the Week 6 notes in Canvas and the run-hypothesis-test skill):
  1. Is the average different from the $12,000 budget?        -> one-sample t test
  2. Do smokers and non-smokers differ?                        -> ONE Welch two-sample t test on the difference
     (not two one-sample tests against $12,000: those test the budget, not the gap between the groups)
  3. Do the four regions differ?                               -> one-way ANOVA, a Welch ANOVA check, then Tukey

This starter only LOADS and CHECKS the data. You build the analysis with your AI agent in VS Code,
one task from the brief at a time:
  - ask for the code, read it, run it, and check the output yourself before you use it;
  - put every number you report into the page with page.metric(...) / page.table(...) so it comes from code;
  - save your prompts in AI_DISCLOSURE.md. You must be able to explain every line in a cold call.
"""
import pandas as pd

from _common import Page, data_path, load_and_check

page = Page("briefs/brief-05", "Brief 5: Who Costs More? Comparing Medical Charges With t Tests and ANOVA", __file__)

# --- 1. Load and check (compare with the counts in the brief and in data/insurance/README.md) ---
insurance = load_and_check(pd.read_csv(data_path("insurance", "insurance.csv")), "insurance.csv")
page.metric("insurance.csv: rows", insurance.shape[0])
page.metric("insurance.csv: columns", insurance.shape[1])
page.table_from_df("Group sizes (check before any test)",
                   insurance.groupby(["smoker"]).size().rename("rows").reset_index())

# --- 2. Your analysis goes here, one brief task at a time ---
# Example steps (ask your agent what each output means before you use it):
# from scipy import stats
# stats.ttest_1samp(insurance["charges"], 12000)                                   # 1. budget
# smokers = insurance.loc[insurance["smoker"] == "yes", "charges"]
# non_smokers = insurance.loc[insurance["smoker"] == "no", "charges"]
# res = stats.ttest_ind(smokers, non_smokers, equal_var=False)                     # 2. Welch
# res.statistic, res.pvalue, res.df, res.confidence_interval()
# groups = [g["charges"] for _, g in insurance.groupby("region")]
# stats.f_oneway(*groups); stats.levene(*groups)                                    # 3. ANOVA + spread check
# from statsmodels.stats.oneway import anova_oneway
# anova_oneway(groups, use_var="unequal")                                           #    Welch ANOVA check
# from statsmodels.stats.multicomp import pairwise_tukeyhsd
# pairwise_tukeyhsd(insurance["charges"], insurance["region"])                      #    which pairs differ

# --- 3. What is still to do (shown as a checklist on your page; delete items as you finish) ---
page.todo('Inspect: rows, columns, duplicates; mean, median and skew of charges; size, mean and SD of each smoker group and region.',
          'Budget: H0 and H1 in plain words; one-sample t test against $12,000 (scipy.stats.ttest_1samp); recompute t by hand.',
          'Smokers vs non-smokers: ONE Welch two-sample t test (ttest_ind, equal_var=False); difference, df, p, 95% interval; recompute SE and t by hand.',
          'Regions: one-way ANOVA (f_oneway), Levene, Welch ANOVA check, Tukey if significant, eta-squared; name a confounder.',
          'Finish every remaining task in the brief on Canvas.',
          'Write your answer in docs/briefs/brief-05/index.html and fill in AI_DISCLOSURE.md.')

page.write()
