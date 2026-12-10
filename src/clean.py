"""Data loading and cleaning helpers for Kenyan maize prices."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

import pandas as pd


def standardize_column_names(frame: pd.DataFrame) -> pd.DataFrame:
    """Convert input column names to lowercase snake_case."""
    cleaned = frame.copy()
    cleaned.columns = [
        re.sub(r"[^0-9a-zA-Z]+", "_", str(column).strip()).strip("_").lower()
        for column in cleaned.columns
    ]
    return cleaned


def parse_month(value: object) -> pd.Timestamp:
    """Parse a date-like value as the first day of its calendar month."""
    parsed = pd.to_datetime(value, errors="coerce")
    if pd.isna(parsed):
        return pd.NaT
    return pd.Timestamp(parsed).to_period("M").to_timestamp()


def unit_quantity_kg(unit: object) -> float:
    """Return the quantity represented by a supported unit."""
    if not isinstance(unit, str):
        return float("nan")
    text = unit.upper().strip()
    if text == "KG":
        return 1.0
    match = re.fullmatch(r"(\d+(?:\.\d+)?)\s*KG", text)
    if match:
        return float(match.group(1))
    return float("nan")


def load_maize_prices(path: str | Path) -> pd.DataFrame:
    """Load a WFP-style food price CSV and standardize its columns."""
    frame = pd.read_csv(path)
    return standardize_column_names(frame)


def filter_maize_grain(frame: pd.DataFrame) -> pd.DataFrame:
    """Select maize grain observations, excluding maize flour."""
    required = {"commodity"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    commodity = frame["commodity"].astype("string").str.strip().str.lower()
    is_maize = commodity.str.contains(r"\bmaize\b", regex=True, na=False)
    is_flour = commodity.str.contains("flour", na=False)
    return frame.loc[is_maize & ~is_flour].copy()


def clean_maize_prices(frame: pd.DataFrame) -> pd.DataFrame:
    """Clean maize grain prices and express them in Kenyan shillings per kg."""
    cleaned = standardize_column_names(frame)
    required = {
        "date",
        "market",
        "market_id",
        "commodity",
        "unit",
        "pricetype",
        "currency",
        "price",
    }
    missing = required.difference(cleaned.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    cleaned = filter_maize_grain(cleaned)
    cleaned["date"] = cleaned["date"].map(parse_month)
    cleaned["quantity_kg"] = cleaned["unit"].map(unit_quantity_kg)
    cleaned["price"] = pd.to_numeric(cleaned["price"], errors="coerce")

    cleaned = cleaned.loc[
        cleaned["date"].notna()
        & cleaned["quantity_kg"].notna()
        & cleaned["quantity_kg"].gt(0)
        & cleaned["price"].notna()
        & cleaned["price"].gt(0)
        & cleaned["currency"].astype("string").str.strip().str.upper().eq("KES")
    ].copy()
    cleaned["price_per_kg"] = cleaned["price"] / cleaned["quantity_kg"]

    keep_columns: Iterable[str] = (
        "date",
        "admin1",
        "admin2",
        "market",
        "market_id",
        "latitude",
        "longitude",
        "commodity",
        "unit",
        "quantity_kg",
        "priceflag",
        "pricetype",
        "currency",
        "price",
        "usdprice",
        "price_per_kg",
    )
    available = [column for column in keep_columns if column in cleaned.columns]
    cleaned = cleaned.loc[:, available]

    group_columns = [
        "date",
        "admin1",
        "admin2",
        "market",
        "market_id",
        "commodity",
        "pricetype",
    ]
    available_groups = [column for column in group_columns if column in cleaned.columns]
    numeric_columns = [
        "latitude",
        "longitude",
        "quantity_kg",
        "price_per_kg",
    ]

    result = (
        cleaned.groupby(available_groups, dropna=False, as_index=False)
        .agg(
            {
                **{column: "median" for column in numeric_columns if column in cleaned.columns},
                "unit": lambda values: "|".join(sorted(set(values.dropna().astype(str)))),
            }
        )
        .sort_values(available_groups)
        .reset_index(drop=True)
    )
    result["year"] = result["date"].dt.year
    result["month"] = result["date"].dt.month
    return result


def data_quality_report(frame: pd.DataFrame) -> dict[str, object]:
    """Summarize common data-quality measures without modifying the data."""
    return {
        "row_count": int(len(frame)),
        "date_start": frame["date"].min(),
        "date_end": frame["date"].max(),
        "market_count": int(frame["market"].nunique(dropna=True)),
        "missing_values": int(frame.isna().sum().sum()),
        "duplicate_rows": int(frame.duplicated().sum()),
    }
