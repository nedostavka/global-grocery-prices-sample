---
license: cc-by-4.0
task_categories:
  - tabular-regression
  - time-series-forecasting
tags:
  - grocery
  - supermarket
  - prices
  - inflation
  - economics
  - cost-of-living
  - barcodes
  - ean
  - retail
  - global
pretty_name: Global Supermarket Barcode Prices Sample (NedosTavka)
size_categories:
  - 10K<n<100K
configs:
  - config_name: latest_prices
    data_files: latest_prices.csv
  - config_name: monthly_prices
    data_files: monthly_prices.csv
  - config_name: products
    data_files: products.csv
  - config_name: countries
    data_files: countries.csv
---

# Global Supermarket Barcode Prices Sample Dataset (2025-01 – 2026-12)

Real, **barcode-matched supermarket shelf prices** for **100 globally distributed grocery products** across **87 countries**, curated from [**NedosTavka**](https://nedostavka.net).

Unlike crowdsourced cost-of-living sites, every observation is parsed directly from live retail catalogs and matched by exact **EAN / UPC / GTIN barcode**, enabling apples-to-apples international price comparisons, purchasing-power studies, and grocery inflation analysis.

> **Interactive Data Study & Downloadable Charts (New — Dec 2026)**: Read [**The 2026 Global Barcode Index: Real Supermarket Prices Across 83 Countries**](https://nedostavka.net/en/blog/global-barcode-index-2026) — featuring an interactive 83-country explorer, 6 single-barcode spotlights, 7 cross-border shopping arbitrage comparisons (`Israel +59.9% vs. Greece`, `Germany +36.6% vs. Poland`, `Austria -1.9% vs. Hungary`), and high-resolution CC-BY-4.0 charts.

![Europe's Supermarket Price Divide (2026) — NedosTavka](charts/01-europe-supermarket-index-2026.png)

![The Barilla Spaghetti Index (2026) — NedosTavka](charts/04-barilla-spaghetti-index.png)

> **Looking for the full live catalog?** This open sample represents ~0.001% of NedosTavka's live dataset (**9.4M+ barcodes across 94 countries**, store-level prices, nutrition facts per 100g/100ml, and a 1,331-category multilingual taxonomy).
> - **Data Study & Blog**: [The 2026 Global Barcode Index](https://nedostavka.net/en/blog/global-barcode-index-2026)
> - **Interactive tools**: [Compare countries](https://compare.nedostavka.net/en) · [Search barcodes](https://prices.nedostavka.net/en) · [My Inflation](https://nedostavka.net/en/inflation) · [Country Inflation Indexes](https://nedostavka.net/en/inflation/countries)
> - **Paid REST API** (pay-per-call, **$1.00 free welcome credit**, no subscription): [nedostavka.net/en/dev/api/overview](https://nedostavka.net/en/dev/api/overview) · [OpenAPI JSON](https://api.nedostavka.net/v2/developer/openapi.json)
> - **Remote MCP Server** (ChatGPT, Claude, Gemini, Cursor, Claude Code, Codex, Gemini CLI): `https://api.nedostavka.net/mcp` — [Setup guide](https://nedostavka.net/en/dev/api/mcp)

## Dataset Summary

| Metric | Value |
| --- | --- |
| Snapshot date | `2026-12-21` |
| Time range | `2025-01` to `2026-12` (24 months) |
| Products (unique EAN/UPC barcodes) | **100** |
| Countries covered | **87** |
| Latest-price pairs (`latest_prices.csv`) | **5,421** |
| Monthly time-series rows (`monthly_prices.csv`) | **99,230** |
| FX conversion snapshot | `Sun, 20 Dec 2026 00:00:02 +0000` (base `USD`) |
| License | **CC-BY-4.0** (attribution + link to `https://nedostavka.net` required) |

## Files

- `products.csv` — Metadata for the 100 iconic barcodes (`barcode`, `product_name`, `category`, `countries_with_prices`, `median_price_usd`, `product_url`).
- `countries.csv` — Metadata for the 87 covered countries (`country_code`, `country_name`, `currency`, `fx_per_usd`, `compare_url`, `inflation_url`).
- `latest_prices.csv` — Most recent 2026 monthly median price per `(barcode, country_code)` pair.
- `monthly_prices.csv` — Full monthly median series (`barcode`, `country_code`, `month`, `price_local`, `currency`, `price_usd`).
- `datapackage.json` — Frictionless Data Package schema descriptor.
- `quickstart.py` — Ready-to-run Pandas script that builds a Global Barcode Index and YoY grocery inflation summary.

## Top 10 Most Globally Tracked Products in This Sample

| Barcode | Product | Category | Countries | Median (USD) | Live Link |
| --- | --- | --- | ---: | ---: | --- |
| `7614500010013` | Toblerone Milk Chocolate 100g | Filled chocolate bar | 78 | $3.41 | [Live prices](https://prices.nedostavka.net/en/product/7614500010013) |
| `80052760` | Kinder Bueno Chocolate 43g | Filled wafers | 73 | $1.38 | [Live prices](https://prices.nedostavka.net/en/product/80052760) |
| `8076800195057` | Barilla Spaghetti No.5 500gr | Dried pasta | 70 | $2.36 | [Live prices](https://prices.nedostavka.net/en/product/8076800195057) |
| `8076802085738` | Barilla Penne RIgate No.73 500gr | Dried pasta | 70 | $2.45 | [Live prices](https://prices.nedostavka.net/en/product/8076802085738) |
| `3046920028363` | Lindt Excellence 85% Caco Dark, 100g | Chocolate bar | 70 | $5.62 | [Live prices](https://prices.nedostavka.net/en/product/3046920028363) |
| `80761761` | Kinder Bueno White 39g | Chocolate-coated wafer bar | 68 | $1.35 | [Live prices](https://prices.nedostavka.net/en/product/80761761) |
| `8076802085981` | Barilla Fusilli 500g (N.98) | Dried pasta | 68 | $2.47 | [Live prices](https://prices.nedostavka.net/en/product/8076802085981) |
| `8000500009673` | Ferrero Rocher Praline Chocolates 300gr | Chocolate pralines and bonbons | 65 | $15.45 | [Live prices](https://prices.nedostavka.net/en/product/8000500009673) |
| `3046920028004` | Lindt Excellence 70% Cocoa Dark, 100g | Chocolate bar | 63 | $5.66 | [Live prices](https://prices.nedostavka.net/en/product/3046920028004) |
| `112100000184` | Tabasco Pepper Sauce 60Ml | Chili and hot sauce | 63 | $3.97 | [Live prices](https://prices.nedostavka.net/en/product/112100000184) |

## Methodology & Notes

1. **Barcode alignment**: Products are grouped by canonical EAN/UPC/GTIN barcode.
2. **Monthly country medians**: Weekly country-level retail medians are aggregated into calendar-month medians (`price_local`) in each country's canonical local currency (including normalized currency transitions such as Bulgaria's `BGN → EUR` switch on 2026-01-01).
3. **USD column**: `price_usd` converts `price_local` using a single FX snapshot (`Sun, 20 Dec 2026 00:00:02 +0000`) for cross-country comparability; use `price_local` when computing local-currency inflation over time.
4. **Outlier guard**: Multi-pack vs. single-unit parsing outliers (<0.22× or >3.5× a barcode's global USD median, or isolated country-series spikes >2.8× / <0.36× that country's median) are filtered out of this sample.

## Quickstart (Python / Pandas)

```bash
python3 quickstart.py
```

```python
import pandas as pd

latest = pd.read_csv("latest_prices.csv", dtype={"barcode": str})
monthly = pd.read_csv("monthly_prices.csv", dtype={"barcode": str})

# Cheapest & most expensive countries for Toblerone Milk Chocolate 100g (7614500010013)
toblerone = latest[latest["barcode"] == "7614500010013"].sort_values("price_usd")
print(toblerone[["country_name", "price_local", "currency", "price_usd"]].head(10))
```

## Citation (CC-BY-4.0)

If you use this dataset in an article, video, notebook, dashboard, or research paper, please attribute **NedosTavka** with a link to `https://nedostavka.net`:

```bibtex
@dataset{nedostavka_global_grocery_sample_2026,
  title     = {Global Supermarket Barcode Prices Sample Dataset (2025-01--2026-12)},
  author    = {{NedosTavka}},
  year      = {2026},
  url       = {https://nedostavka.net},
  note      = {Barcode-matched supermarket prices across 87 countries. Full live API and MCP server at https://nedostavka.net/en/dev/api/overview}
}
```

## License

Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
