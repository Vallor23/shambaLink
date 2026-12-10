# Shamba Link - Kenyan Maize Price Forecasting

Shamba Link is a public portfolio project exploring reproducible forecasting methods
for Kenyan maize prices. This repository currently contains project infrastructure;
the prototype interface, which will contain simulated farmers, bids, buyers,
verification, and M-PESA flows, is separate and has not been added here.

## Project status

Step 1: Project scaffold completed.

- Data loading and cleaning: **completed**
- Exploratory analysis: **completed**
- Forecast model comparison: **completed**
- README results: **real held-out results recorded below**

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

## Exploratory summary

Step 3 uses the 180-month Kitui retail Maize (white) series, from
2006-01-01 through 2020-12-01. Executed statistics from that series are:

- mean: 30.77 KES/kg;
- median: 33.00 KES/kg;
- linear trend slope: 0.1191 KES/kg per month;
- estimated 12-month trend change: 1.43 KES/kg;
- ADF statistic: -3.1301;
- ADF p-value: 0.024405629975481763;
- seasonality strength: 0.1333.

The ADF result rejects a unit root at the 5% level for this selected series,
so it appears stationary under that test. Seasonality strength is low relative
to 1, and the result does not describe all markets or maize products. The
missing-data and distribution plots show that coverage is uneven across the
panel and that this summary is not a Kenyan-wide maize price index.

## Baseline and model comparison

The Step 4 walk-forward test used 36 held-out months from 2018-01-01 through
2020-12-01, after training on 144 earlier observations. One-month forecasts
expanded the available history at each origin; no held-out value was used in
training a later forecast.

| Model | MAE (KES/kg) | MAPE (%) | RMSE (KES/kg) |
|---|---:|---:|---:|
| ETS additive | 2.2918 | 6.9797 | 3.0155 |
| Naive last value | 2.3367 | 6.9803 | 3.1295 |
| Gradient boosting | 2.4613 | 7.2925 | 3.1866 |
| Moving average (3) | 2.5811 | 7.4978 | 3.7818 |
| Seasonal naive | 11.6689 | 34.5372 | 13.4721 |

ETS additive had the lowest MAE, 0.0449 KES/kg below the naive last-value
baseline. It was not tuned to win. Seasonal naive was substantially weaker.
These figures describe only Kitui retail white maize and may not generalize
nationally or to other commodities, wholesale prices, or later periods.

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
