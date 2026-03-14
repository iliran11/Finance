#!/usr/bin/env python3
"""
Slices Transactions.csv into a compact summary for anomaly analysis.
Outputs: unique (business, category) pairs, per-category stats, and outliers.
"""
import csv
import json
from collections import defaultdict
from pathlib import Path

CSV_PATH = Path(__file__).parent.parent / "Transactions.csv"
OUTLIER_Z = 2.0


def mean(v):
    return sum(v) / len(v) if v else 0


def stddev(v):
    if len(v) < 2:
        return 0
    m = mean(v)
    return (sum((x - m) ** 2 for x in v) / len(v)) ** 0.5


def main():
    data = defaultdict(lambda: defaultdict(list))
    cat_amounts = defaultdict(list)

    with open(CSV_PATH, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            b = row["שם העסק"].strip()
            c = row["קטגוריה בתזרים"].strip()
            try:
                amt = float(row["סכום"])
            except (ValueError, KeyError):
                amt = 0.0
            data[b][c].append(amt)
            if c:
                cat_amounts[c].append(amt)

    cat_stats = {}
    for cat, amounts in cat_amounts.items():
        exp = [a for a in amounts if a < 0]
        cat_stats[cat] = {
            "count": len(amounts),
            "total": round(sum(amounts), 2),
            "mean": round(mean(exp), 2),
            "stddev": round(stddev(exp), 2),
        }

    pairs = [
        {"business": b, "category": c, "count": len(a), "total": round(sum(a), 2)}
        for b, cats in sorted(data.items())
        for c, a in cats.items()
    ]

    outliers = []
    for b, cats in data.items():
        for c, amounts in cats.items():
            s = cat_stats.get(c, {})
            m, sd = s.get("mean", 0), s.get("stddev", 0)
            if sd == 0:
                continue
            for amt in amounts:
                if amt >= 0:
                    continue
                z = abs(amt - m) / sd
                if z > OUTLIER_Z:
                    outliers.append({"business": b, "category": c, "amount": amt, "z": round(z, 1)})

    outliers.sort(key=lambda x: x["z"], reverse=True)

    print(json.dumps({
        "summary": f"{sum(s['count'] for s in cat_stats.values())} transactions, "
                   f"{len(pairs)} unique (business, category) pairs, "
                   f"{len(cat_stats)} categories",
        "category_stats": cat_stats,
        "pairs": pairs,
        "outliers": outliers[:30],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
