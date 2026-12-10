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
- Project documentation: **completed**

## Data

The intended model input is a public Kenyan maize price dataset supplied locally
for analysis.

- Source: World Food Programme food and market price data, supplied via two Kenya CSV exports
- URL: `https://data.humdata.org/dataset/wfp-food-prices-for-kenya`
- Licence: Creative Commons Attribution for Intergovernmental Organisations
  (CC BY-IGO); verified from the HDX dataset metadata on 2026-12-10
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

These numbers come from executed code. The licence is verified as CC BY-IGO;
the original file download date remains TODO until confirmed.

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

The source and licence are recorded, but the original file download date still
needs confirmation before the data inventory is complete.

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

The implemented comparison uses chronological held-out data and includes the
naive last-value baseline, seasonal naive baseline, moving-average baseline,
ETS, and gradient boosting with lag and month features. The executed results
are reported above.

## Reproducibility

The Python environment is pinned in `requirements.txt`. Forecasting randomness
is controlled with random seed 42 for gradient boosting and the seeded setup.
The notebooks are intended to be rerun from the repository root using the
supplied raw CSV files.

## Limitations

- The original download date for the supplied source files is not yet confirmed.
- The forecast evaluation covers 36 held-out months for one market, one commodity,
  and one retail price series: Kitui retail Maize (white).
- The 180-month series has a selected-history limit and does not represent
  national maize prices or every Kenyan market.
- Missing and uneven market-period coverage prevent a representative panel-wide
  forecasting claim.
- The ADF test and descriptive plots do not establish causality or the reason
  for price changes.
- The ETS, gradient-boosting, and baseline results are historical model
  comparisons, not guarantees of future performance.
- The prototype's farmer, bid, buyer, verification, and M-PESA values are
  sample/simulation data and are not included in this analysis.

## What is not done yet

- Confirmation of the original source download date
- Forecast evaluation for additional markets and commodities
- National or market-panel aggregation with defensible coverage rules
- SARIMA, if it is needed after more targeted data diagnostics
- Out-of-sample testing on later, separately available data
- Causal analysis or drivers of maize prices
- Insurance premium, loss, payout, or risk-modelling integration
- A live dashboard
- Integration with the prototype's separate simulated interface

The simulated Shamba Link product data is **sample/simulation data**, not real
farmer, bid, buyer, verification, or M-PESA activity.
