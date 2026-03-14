Analyze Transactions.csv for anomalies and category mismatches.

**Step 1 — Slice the data:**
```bash
python3 scripts/slice_transactions.py
```

**Step 2 — Analyze the output for:**

1. **Category mismatches** — scan `pairs` for businesses whose name clearly doesn't match their category (e.g. investment firm under "housing", shopping site under "internet").
2. **Amount outliers** — `outliers` lists transactions with z-score > 2 from category mean. Report the top ones.
3. **Missing categories** — flag pairs where `category` is blank.
4. **Same business, multiple categories** — potential mis-categorization across months.

**Step 3 — Output a concise report** grouped by anomaly type. One line per flagged item. Skip anything that looks correct.
