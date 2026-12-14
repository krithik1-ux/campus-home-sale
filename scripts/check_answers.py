#!/usr/bin/env python3
"""Compute Q1 to Q6 for index.html, separately from the page's own script.

Run from anywhere:
    python3 scripts/check_answers.py

Reads data/college_town_home_sales.csv and prints each answer. Uses only the
Python standard library. It never writes to the dataset files, and it writes
no files at all.

Rules (see the page's "How the numbers are made" section):
  - Valid price: sale_price from $10,000 to $5,000,000 inclusive.
    Q2 and the first ranking in Q3 use all rows.
  - City: city + ", " + state (18 values). Campus area: the university column (11 values).
  - Days on market: contract_date minus list_date, only rows with both dates.
  - Year and month come from sale_date. Median everywhere except Q2 and Q3, which use the mean.
  - Rows are never dropped for a repeated address. listing_id is the key.
  - Ties are reported in full.
"""

import csv
import statistics
from collections import defaultdict
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "college_town_home_sales.csv"
MIN_PRICE = 10000
MAX_PRICE = 5000000


def round_half_up(x, places):
    q = Decimal(1).scaleb(-places)
    return Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP)


def usd(x):
    # Whole dollars, with commas: $410,000
    return "$" + f"{int(round_half_up(x, 0)):,}"


def pct(x, places=1):
    # x is a ratio. 0.076 becomes 7.6%
    return f"{round_half_up(x * 100, places)}%"


def days(x):
    return f"{round_half_up(x, 1)} days"


def top_and_bottom(values):
    """Return (highest_names, lowest_names) from a dict of name to number, keeping every tie."""
    hi = max(values.values())
    lo = min(values.values())
    return ([k for k, v in values.items() if v == hi],
            [k for k, v in values.items() if v == lo])


def rank_desc(values):
    """Competition ranking, rank 1 = highest. Tied values share a rank."""
    ordered = sorted(values.items(), key=lambda kv: -kv[1])
    ranks = {}
    for i, (name, value) in enumerate(ordered):
        if i > 0 and value == ordered[i - 1][1]:
            ranks[name] = ranks[ordered[i - 1][0]]
        else:
            ranks[name] = i + 1
    return ranks


def load_rows():
    with SOURCE.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    rows = load_rows()
    print(f"Rows in source: {len(rows):,}")

    def city_of(r):
        return f"{r['city'].strip()}, {r['state'].strip()}"

    def price_of(r):
        return int(r["sale_price"])  # no blank prices in this file; asserted below

    assert all(r["sale_price"].strip() != "" for r in rows), "blank sale_price found"
    valid = [r for r in rows if MIN_PRICE <= price_of(r) <= MAX_PRICE]
    print(f"Valid prices ($10,000 to $5,000,000): {len(valid):,}")
    print(f"Left out by the valid-price rule: {len(rows) - len(valid):,}")
    print()

    # ---- Q1: median sale price by city, valid prices ----
    q1_prices = defaultdict(list)
    for r in valid:
        q1_prices[city_of(r)].append(price_of(r))
    q1 = {c: statistics.median(p) for c, p in q1_prices.items()}
    q1_hi, _ = top_and_bottom(q1)
    print(f"Q1. Highest median sale price (valid prices), {len(q1)} cities")
    for c, m in sorted(q1.items(), key=lambda kv: -kv[1]):
        print(f"    {c}: {usd(m)} (n={len(q1_prices[c]):,})")
    print(f"    Highest: {', '.join(q1_hi)} at {usd(q1[q1_hi[0]])}")
    print()

    # ---- Q2: all rows, mean vs median by city ----
    q2_prices = defaultdict(list)
    for r in rows:
        q2_prices[city_of(r)].append(price_of(r))
    q2 = {}
    for c, p in q2_prices.items():
        mean = sum(p) / len(p)
        median = statistics.median(p)
        q2[c] = {"mean": mean, "median": median, "gap": (mean - median) / median}
    q2_gap = {c: v["gap"] for c, v in q2.items()}
    q2_hi, _ = top_and_bottom(q2_gap)
    print("Q2. Mean vs median, all rows, gap = (mean - median) / median")
    for c, v in sorted(q2.items(), key=lambda kv: -kv[1]["gap"]):
        print(f"    {c}: mean {usd(v['mean'])}, median {usd(v['median'])}, gap {pct(v['gap'])}")
    print(f"    Largest gap: {', '.join(q2_hi)} at {pct(q2[q2_hi[0]]['gap'])}")
    top_city = q2_hi[0]
    top_prices = q2_prices[top_city]
    over_max = [p for p in top_prices if p > MAX_PRICE]
    print(f"    {top_city}: {len(over_max)} sales above {usd(MAX_PRICE)}, "
          f"highest recorded price {usd(max(top_prices))}")
    print()

    # ---- Q3: rank by mean, all rows vs valid prices ----
    mean_all = {}
    buckets = defaultdict(list)
    for r in rows:
        buckets[city_of(r)].append(price_of(r))
    for c, p in buckets.items():
        mean_all[c] = sum(p) / len(p)
    mean_valid = {}
    buckets_v = defaultdict(list)
    for r in valid:
        buckets_v[city_of(r)].append(price_of(r))
    for c, p in buckets_v.items():
        mean_valid[c] = sum(p) / len(p)
    rank_a = rank_desc(mean_all)
    rank_v = rank_desc(mean_valid)
    print("Q3. Rank by mean sale price (rank 1 = highest)")
    changed = []
    for c in sorted(rank_a, key=lambda c: rank_a[c]):
        moved = rank_a[c] - rank_v[c]  # positive means it moved up
        if moved != 0:
            changed.append((c, rank_a[c], rank_v[c], moved))
        print(f"    {c}: all rows #{rank_a[c]} ({usd(mean_all[c])}), "
              f"valid prices #{rank_v[c]} ({usd(mean_valid[c])}), change {moved:+d}")
    print(f"    Cities that change rank: {len(changed)}")
    for c, ra, rv, moved in changed:
        direction = "up" if moved > 0 else "down"
        print(f"      {c}: #{ra} to #{rv}, {direction} {abs(moved)}")
    print()

    # ---- Q4: campus area median by sale year, 2024 to 2025 ----
    q4_prices = defaultdict(lambda: defaultdict(list))
    for r in valid:
        year = r["sale_date"][:4]
        if year in ("2024", "2025"):
            q4_prices[r["university"]][year].append(price_of(r))
    q4 = {}
    for u, by_year in q4_prices.items():
        if "2024" in by_year and "2025" in by_year:
            m24 = statistics.median(by_year["2024"])
            m25 = statistics.median(by_year["2025"])
            q4[u] = {"m24": m24, "m25": m25, "change": (m25 - m24) / m24,
                     "n24": len(by_year["2024"]), "n25": len(by_year["2025"])}
    q4_change = {u: v["change"] for u, v in q4.items()}
    q4_hi, q4_lo = top_and_bottom(q4_change)
    print("Q4. Percent change in median sale price, 2024 to 2025 (valid prices)")
    for u, v in sorted(q4.items(), key=lambda kv: -kv[1]["change"]):
        print(f"    {u}: {usd(v['m24'])} (n={v['n24']:,}) to {usd(v['m25'])} (n={v['n25']:,}), "
              f"change {pct(v['change'])}")
    print(f"    Largest increase: {', '.join(q4_hi)} at {pct(q4[q4_hi[0]]['change'])}")
    decreases = [u for u, v in q4.items() if v["change"] < 0]
    print(f"    Decreased: {', '.join(sorted(decreases, key=lambda u: q4[u]['change'])) or 'none'}")
    print()

    # ---- Q5: median days on market by campus area (valid prices, both dates) ----
    q5_days = defaultdict(list)
    for r in valid:
        if r["list_date"] and r["contract_date"]:
            d = (date.fromisoformat(r["contract_date"]) - date.fromisoformat(r["list_date"])).days
            q5_days[r["university"]].append(d)
    q5 = {u: statistics.median(d) for u, d in q5_days.items()}
    q5_hi, q5_lo = top_and_bottom(q5)
    print("Q5. Median days on market by campus area (valid prices, both dates)")
    for u, m in sorted(q5.items(), key=lambda kv: -kv[1]):
        print(f"    {u}: {days(m)} (n={len(q5_days[u]):,})")
    print(f"    Slowest: {', '.join(q5_hi)} at {days(q5[q5_hi[0]])}")
    print(f"    Fastest: {', '.join(q5_lo)} at {days(q5[q5_lo[0]])}")
    print()

    # ---- Q6: tax as a share of price, valid prices, 0 < tax < 10% of price ----
    tax_sum = defaultdict(float)
    price_sum = defaultdict(int)
    used = defaultdict(int)
    for r in valid:
        if r["tax_annual_amount"].strip() == "":
            continue
        tax = float(r["tax_annual_amount"])
        price = price_of(r)
        if 0 < tax and tax * 10 < price:
            tax_sum[r["university"]] += tax
            price_sum[r["university"]] += price
            used[r["university"]] += 1
    q6 = {u: tax_sum[u] / price_sum[u] for u in price_sum}
    q6_hi, q6_lo = top_and_bottom(q6)
    print("Q6. Sum of annual tax / sum of sale price (valid prices, 0 < tax < 10% of price)")
    for u, v in sorted(q6.items(), key=lambda kv: -kv[1]):
        print(f"    {u}: {pct(v, 2)} (n={used[u]:,}, tax {usd(tax_sum[u])} on {usd(price_sum[u])} of sales)")
    print(f"    Highest: {', '.join(q6_hi)} at {pct(q6[q6_hi[0]], 2)}")
    print(f"    Lowest: {', '.join(q6_lo)} at {pct(q6[q6_lo[0]], 2)}")


if __name__ == "__main__":
    main()
