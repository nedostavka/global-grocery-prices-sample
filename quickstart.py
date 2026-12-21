"""Zero-dependency quickstart analysis for the NedosTavka Global Supermarket Barcode Prices Sample Dataset."""

import csv
from collections import defaultdict
from statistics import median


def main() -> None:
    with open("products.csv", newline="", encoding="utf-8") as f:
        products = list(csv.DictReader(f))
    with open("latest_prices.csv", newline="", encoding="utf-8") as f:
        latest = list(csv.DictReader(f))
    with open("monthly_prices.csv", newline="", encoding="utf-8") as f:
        monthly = list(csv.DictReader(f))

    countries = {r["country_code"]: r["country_name"] for r in latest}
    print(f"Loaded {len(products)} products across {len(countries)} countries ({len(monthly):,} monthly observations)\n")

    # 1. Global Barcode Basket Index (Global product median USD = 100)
    by_barcode = defaultdict(list)
    for r in latest:
        by_barcode[r["barcode"]].append(float(r["price_usd"]))
    global_med = {bc: median(vals) for bc, vals in by_barcode.items()}

    country_ratios = defaultdict(list)
    for r in latest:
        country_ratios[r["country_code"]].append(float(r["price_usd"]) / global_med[r["barcode"]])

    basket = [
        (cc, countries[cc], len(ratios), round(median(ratios) * 100, 1))
        for cc, ratios in country_ratios.items()
        if len(ratios) >= 20
    ]
    basket.sort(key=lambda x: x[3])

    print("Top 10 Most Affordable Countries (Global Median = 100, >=20 matched barcodes):")
    for cc, name, n, idx in basket[:10]:
        print(f"  {cc}  {name:<24} {n:>3} products  index={idx}")

    print("\nTop 10 Most Expensive Countries (Global Median = 100, >=20 matched barcodes):")
    for cc, name, n, idx in reversed(basket[-10:]):
        print(f"  {cc}  {name:<24} {n:>3} products  index={idx}")

    # 2. Local-currency median YoY price change (2025 vs 2026)
    by_cc_bc_yr = defaultdict(list)
    for r in monthly:
        yr = r["month"][:4]
        if yr in ("2025", "2026"):
            by_cc_bc_yr[(r["country_code"], r["barcode"], yr)].append(float(r["price_local"]))

    yoy_by_cc = defaultdict(list)
    pairs = {(cc, bc) for cc, bc, _ in by_cc_bc_yr}
    for cc, bc in pairs:
        v25 = by_cc_bc_yr.get((cc, bc, "2025"))
        v26 = by_cc_bc_yr.get((cc, bc, "2026"))
        if v25 and v26:
            m25, m26 = median(v25), median(v26)
            if m25 > 0:
                yoy_by_cc[cc].append((m26 / m25 - 1.0) * 100.0)

    yoy_rank = [
        (cc, countries.get(cc, cc), len(vals), round(median(vals), 2))
        for cc, vals in yoy_by_cc.items()
        if len(vals) >= 15
    ]
    yoy_rank.sort(key=lambda x: x[3], reverse=True)

    print("\nTop 10 Countries by Median Local-Currency Grocery Price Change (2025 -> 2026, >=15 barcodes):")
    for cc, name, n, pct in yoy_rank[:10]:
        print(f"  {cc}  {name:<24} {n:>3} products  {pct:+.2f}%")


if __name__ == "__main__":
    main()
