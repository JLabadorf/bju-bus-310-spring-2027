---
name: pandas-merge-and-grain
description: Join tables with pandas merge and aggregate to the right grain (what one row means) without duplicating or losing rows. Use for joins, left vs inner merges, revenue per order or per customer, groupby summaries, and whenever row counts change unexpectedly.
argument-hint: "[tables to join or the level to aggregate to]"
---

# Merges and grain

Goal: every table has a known grain, and every merge or groupby has a checked row count.

## Before a merge

1. State the grain of each table ("one row = one payment of an order").
2. Count rows and distinct key values in each table. Say whether the key is unique on each side.
3. Name the relationship: one-to-one, one-to-many, or many-to-many. Many-to-many merges multiply rows; avoid them unless intended.

## The merge

```python
merged = left.merge(right, on="key", how="left", validate="many_to_one", indicator=True)
print(len(left), "->", len(merged))
print(merged["_merge"].value_counts())
```

- Use `validate=` so pandas stops on an unexpected relationship.
- Use `indicator=True` to count rows that matched only on one side.
- Compare `how="left"` and `how="inner"` when asked; explain which rows each keeps.

## Aggregating to a new grain

1. Decide the target grain (per order, per customer, per month) **before** averaging.
2. Aggregate with explicit sums and counts: `groupby("order_id").agg(revenue=("total_price", "sum"), items=("quantity", "sum"))`.
3. A ratio at a higher grain is total ÷ count at that grain (revenue per order = total revenue ÷ distinct orders), not the mean of a row-level column. Show both numbers when the difference matters and explain the gap.
4. Check: the totals before and after aggregation must match (`df.total_price.sum() == by_order.revenue.sum()`).

## Hand check

Ask the student to pick one key value and inspect its rows before and after the merge or groupby.

## Course rules (always)

- **Show the code, then run it.** Put the code in a file in `analysis/` (or a notebook), run it in the terminal, and show the real output. Never describe results you did not run.
- **Explain it.** After each step, explain what the code did in plain words, line by line if asked. The student must be able to explain every line in a cold call or at the science fair without you.
- **No fabricated numbers.** Every number in a sentence, `results.json`, or the website must come from code output in this session. If you have not run it, say "not run yet". Never guess, round away, or hard-code a statistic.
- **Disclose AI use.** At the end, list the prompts the student gave you and the files you created or changed, so the student can update `AI_DISCLOSURE.md`.
- One toolchain: Python (pandas, scipy, statsmodels) + a static GitHub Pages site in `docs/`. No SQL, databases, Streamlit, servers, MCP servers, or Excel.
