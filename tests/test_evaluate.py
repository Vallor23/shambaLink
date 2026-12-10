import pandas as pd
import pytest

from src.evaluate import (
    mean_absolute_percentage_error,
    moving_average,
    naive_last_value,
    regression_metrics,
    seasonal_naive,
)


def test_naive_last_value():
    history = pd.Series([10.0, 12.0, 11.0])
    assert naive_last_value(history) == 11.0


def test_seasonal_naive():
    history = pd.Series([10.0, 11.0, 12.0, 13.0, 14.0, 15.0,
                         16.0, 17.0, 18.0, 19.0, 20.0, 21.0, 22.0])
    assert seasonal_naive(history) == 11.0


def test_moving_average_uses_fixed_window():
    history = pd.Series([10.0, 20.0, 30.0])
    assert moving_average(history, window=3) == pytest.approx(20.0)


def test_regression_metrics_are_calculated():
    actual = pd.Series([10.0, 20.0, 30.0])
    predicted = pd.Series([12.0, 18.0, 33.0])
    metrics = regression_metrics(actual, predicted)
    assert metrics["MAE"] == pytest.approx(7.0 / 3.0)
    assert metrics["MAPE"] == pytest.approx(
        (2 / 10 + 2 / 20 + 3 / 30) / 3 * 100
    )
    assert metrics["RMSE"] == pytest.approx((17.0 / 3.0) ** 0.5)
