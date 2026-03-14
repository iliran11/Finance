Analyze `transactions.csv` for anomalies and mismatches between the transaction description and its assigned category.

Steps:
1. Read `transactions.csv` and understand its columns (description, category, amount, date, etc.)
2. For each transaction, evaluate whether the description/merchant name logically matches the assigned category
3. Flag transactions where the category seems wrong or suspicious, for example:
   - A "Netflix" charge categorized as "Groceries"
   - A "Whole Foods" charge categorized as "Entertainment"
   - Unusually large amounts for a given category
   - Duplicate transactions (same amount, date, and description)
   - Transactions with missing or blank categories
4. Output a clear report grouped by anomaly type:
   - **Category mismatches** — description doesn't fit the category
   - **Amount outliers** — amount is unusually high or low for its category
   - **Duplicates** — likely duplicate entries
   - **Missing data** — blank category, description, or amount

Be concise. Show only flagged transactions, not the full dataset.
