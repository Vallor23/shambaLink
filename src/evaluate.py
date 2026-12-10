"""Forecast metrics and walk-forward helper functions."""

from __future__ import annotations

import numpy as np
import pandas as pd


def mean_absolute_percentage_error(actual: pd.Series, predicted: pd.Series) -> float:
    """Calculate MAPE in percent, excluding zero actual values."""
    pair = pd.concat(
        [actual.rename("actual"), predicted.rename("predicted")],
        axis=1,
    ).dropna()
    pair = pair.loc[pair["actual"].ne(0)]
    if pair.empty:
        raise ValueError("MAPE is undefined because every actual value is zero.")
    return float(
        np.mean(np.abs((pair["actual"] - pair["predicted"]) / pair["actual"])) * 100
    )


def regression_metrics(actual: pd.Series, predicted: pd.Series) -> dict[str, float]:
    """Calculate MAE, MAPE and RMSE for aligned actual and forecast values."""
    pair = pd.concat(
        [actual.rename("actual"), predicted.rename("predicted")],
        axis=1,
    ).dropna()
    if pair.empty:
        raise ValueError("Actual and forecast data do not overlap.")

    errors = pair["actual"] - pair["predicted"]
    return {
        "MAE": float(np.mean(np.abs(errors))),
        "MAPE": mean_absolute_percentage_error(
            pair["actual"], pair["predicted"]
        ),
        "RMSE": float(np.sqrt(np.mean(np.square(errors)))),
    }


def naive_last_value(history: pd.Series) -> float:
    """Forecast the most recently observed value."""
    return float(history.iloc[-1])


def seasonal_naive(history: pd.Series, period: int = 12) -> float:
    """Forecast the value observed one seasonal period earlier."""
    if len(history) < period:
        raise ValueError("History is shorter than the seasonal period.")
    return float(history.iloc[-period])


def moving_average(history: pd.Series, window: int = 3) -> float:
    """Forecast from the mean of the latest fixed number of observations."""
    if len(history) < window:
        raise ValueError("History is shorter than the moving-average window.")
    return float(history.iloc[-window:].mean())


def gradient_boosting_one_step(
    history: pd.Series,
    next_date: pd.Timestamp,
    random_state: int = 42,
) -> float:
    """Fit lag/month gradient boosting from history and forecast one month ahead."""
    from sklearn.ensemble import GradientBoostingRegressor

    frame = pd.DataFrame({"y": history})
    frame["lag1"] = frame["y"].shift(1)
    frame["lag12"] = frame["y"].shift(12)
    frame["month"] = frame.index.month
    frame = frame.dropna()

    if len(frame) < 24:
        raise ValueError("At least 24 complete lagged observations are required.")

    model = GradientBoostingRegressor(
        random_state=random_state,
        n_estimators=100,
        learning_rate=0.05,
        max_depth=2,
    )
    features = ["lag1", "lag12", "month"]
    model.fit(frame[features], frame["y"])

    latest = pd.DataFrame(
        {
            "lag1": [history.iloc[-1]],
            "lag12": [history.iloc[-12]],
            "month": [next_date.month],
        }
    )
    return float(model.predict(latest)[0])


def ets_one_step(history: pd.Series, next_date: pd.Timestamp) -> float:
    """Fit additive ETS with 12-month seasonality and forecast one month ahead."""
    from statsmodels.tsa.holtwinters import ExponentialSmoothing

    model = ExponentialSmoothing(
        history,
        trend="add",
        seasonal="add",
        seasonal_periods=12,
        initialization_method="estimated",
    )
    fitted = model.fit(optimized=True)
    return float(fitted.forecast(1).iloc[0])
