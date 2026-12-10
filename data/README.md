# Data inventory

| Source | URL | Licence | Download date | Notes |
|---|---|---|---|---|
| World Food Programme Kenya food price export | `https://data.humdata.org/dataset/wfp-food-prices-for-kenya` | CC BY-IGO; metadata verified 2026-12-10 | Supplied 2026-12-10; original download date unknown | 29,544 rows, 16 columns, 2006-01-15 to 2026-11-15 in the supplied export; raw copy is `wfp_food_prices_ken.csv` |
| World Food Programme Kenya market reference export | `https://data.humdata.org/dataset/wfp-food-prices-for-kenya` | CC BY-IGO; metadata verified 2026-12-10 | Supplied 2026-12-10; original download date unknown | 280 market-reference rows, 7 columns; raw copy is `wfp_markets_ken.csv` |

Add one row per raw source file. Do not overwrite source files in `data/raw/`;
retain them unchanged and document all derived transformations in the cleaning
notebook and code.

For the maize dataset, also record the original column names, observed frequency,
unit of measure, market coverage, known gaps, and any conversion used.
