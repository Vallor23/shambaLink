import pandas as pd
import pytest

from src.clean import (
    clean_maize_prices,
    filter_maize_grain,
    standardize_column_names,
    unit_quantity_kg,
)


def make_maize_frame():
    return pd.DataFrame(
        {
            "Date": ["2024-01-15", "2024-01-20", "2024-02-15"],
            "Market": ["A", "A", "A"],
            "Market_ID": [1, 1, 1],
            "Commodity": ["Maize (white)", "Maize (white)", "Maize flour"],
            "Unit": ["90 KG", "KG", "KG"],
            "PriceType": ["Wholesale", "Retail", "Retail"],
            "Currency": ["KES", "KES", "KES"],
            "Price": [4500.0, 55.0, 80.0],
        }
    )


def test_standardizes_column_names():
    frame = pd.DataFrame({"Market Name": ["A"], "Price (KES)": [50]})
    result = standardize_column_names(frame)
    assert result.columns.tolist() == ["market_name", "price_kes"]


def test_filters_maize_grain_and_excludes_flour():
    frame = pd.DataFrame({"commodity": ["Maize", "Maize flour", "Rice"]})
    result = filter_maize_grain(frame)
    assert result["commodity"].tolist() == ["Maize"]


@pytest.mark.parametrize(
    ("unit", "expected"),
    [("KG", 1.0), ("90 KG", 90.0), ("500 G", float("nan")), (None, float("nan"))],
)
def test_unit_quantity_kg(unit, expected):
    result = unit_quantity_kg(unit)
    if pd.isna(expected):
        assert pd.isna(result)
    else:
        assert result == expected


def test_clean_maize_converts_90kg_to_per_kg():
    result = clean_maize_prices(make_maize_frame())
    grain = result.loc[result["commodity"] == "Maize (white)"]
    assert len(grain) == 2
    bag_row = grain.loc[grain["pricetype"] == "Wholesale"].iloc[0]
    assert bag_row["quantity_kg"] == 90.0
    assert bag_row["price_per_kg"] == pytest.approx(50.0)


def test_clean_maize_drops_invalid_and_flour_rows():
    frame = make_maize_frame()
    frame.loc[0, "Price"] = -1
    result = clean_maize_prices(frame)
    assert "Maize flour" not in result["commodity"].tolist()
    assert len(result) == 1
