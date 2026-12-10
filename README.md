# Shamba Link - Kenyan Maize Price Forecasting

Shamba Link is a public portfolio project exploring reproducible forecasting methods
for Kenyan maize prices. This repository currently contains project infrastructure;
the prototype interface, which will contain simulated farmers, bids, buyers,
verification, and M-PESA flows, is separate and has not been added here.

## Project status

Step 1: Project scaffold completed.

- Data loading and cleaning: **completed**
- Exploratory analysis: **not started**
- Forecast model comparison: **not started**
- README results: **pending real, executed results**

## Data

The intended model input is a public Kenyan maize price dataset supplied locally
for analysis.

- Source: World Food Programme food and market price data, supplied via two Kenya CSV exports
- URL: `https://data.humdata.org/dataset/wfp-food-prices-for-kenya` (to verify against the supplied files)
- Licence: **TODO - verify and record the licence**
- Supplied to this repository: **2026-12-10**
- Original download date: **TODO - confirm the date when the files were originally downloaded**
- Raw files:
  - `data/raw/wfp_food_prices_ken.csv`
  - `data/raw/wfp_markets_ken.csv`

## Cleaning summary

The executed Step 2 notebook:

- loaded 29,544 raw food-price rows and 280 market-reference rows;
- selected 4,400 cleaned maize grain observations after unit standardisation;
- covered 207 markets and months from 2006-01-01 through 2026-11-01;
- converted `KG` and `90 KG` observations to Kenyan shillings per kg;
- found 272 missing values and no duplicate rows in the raw and cleaned maize grain data;
- identified 34 Tukey IQR outlier rows, or 0.77% of cleaned rows;
- retained missing periods as gaps rather than forward-filling stale prices; and
- saved the cleaned panel to `data/processed/maize_prices.csv`.

These numbers come from executed code. The licence and original download date
remain TODOs until they are confirmed.

Until the source, licence, and download date are recorded, no dataset should be
considered documented for publication or reuse.

Data handling details will be recorded in [data/README.md](data/README.md).

## Repository structure

```text
data/raw/       Untouched downloaded source files
data/processed/ Cleaned, analysis-ready data
notebooks/      Reproducible analysis notebooks
src/            Reusable loading, cleaning, and evaluation functions
dashboard/      Reserved for future project work
tests/          Unit tests for reusable functions
```

## Forecasting plan

Planned model comparisons will use chronological held-out data and include a
naive last-value baseline, seasonal naive baseline, moving average, SARIMA or
ETS, and gradient boosting with lag and calendar features. Metrics will be
reported only after code has run and generated them.

## Reproducibility

The Python environment is pinned in `requirements.txt`. Forecasting randomness
will be controlled with a fixed random seed in the later modeling work.

## Limitations

- No source data has been loaded yet.
- No forecasts or performance metrics have been calculated.
- Data coverage, frequency, unit of measure, gaps, and market coverage are unknown.
- No causal claims are made.

## What is not done yet

- Loading a public maize price dataset
- Cleaning and standardising dates and units
- Exploratory charts and stationarity tests
- Held-out and walk-forward model evaluation
- Real results and limitations based on executed analysis
- Dashboard or prototype integration

The simulated Shamba Link product data is **sample/simulation data**, not real
farmer, bid, buyer, verification, or M-PESA activity.
