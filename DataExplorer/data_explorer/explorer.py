import pandas as pd
from typing import Tuple

def load_dataset(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    # Try parse a date column if present
    for col in ["date", "Date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")
    return df

def summarize_df(df: pd.DataFrame) -> str:
    lines = []
    lines.append(f"Rows: {len(df)} | Columns: {len(df.columns)}")
    lines.append("Columns: " + ", ".join(df.columns))
    # Missing values
    miss = df.isna().sum()
    if miss.sum() > 0:
        lines.append("Missing values per column:")
        for k, v in miss.items():
            if v > 0:
                lines.append(f"  - {k}: {v}")
    # Date range if date column present
    for col in ["date", "Date"]:
        if col in df.columns and pd.api.types.is_datetime64_any_dtype(df[col]):
            valid = df[col].dropna()
            if len(valid) > 0:
                lines.append(f"Date range: {valid.min().date()} to {valid.max().date()}")
            break
    # Head summary
    lines.append("Head:")
    lines.append(df.head(5).to_string(index=False))
    # Numeric describe
    if len(df.select_dtypes(include="number").columns) > 0:
        lines.append("Numeric describe:")
        lines.append(df.describe().to_string())
    return "\n".join(lines)

def summarize_covid(df: pd.DataFrame) -> str:
    required = {"country", "new_cases", "new_deaths"}
    if not required.issubset(set(df.columns)):
        return "This does not look like the expected COVID dataset."
    agg = df.groupby("country").agg(
        total_cases=("new_cases", "sum"),
        total_deaths=("new_deaths", "sum"),
        latest_vaccinated=("people_vaccinated", "max") if "people_vaccinated" in df.columns else ("new_cases", "sum")
    ).sort_values("total_cases", ascending=False)
    return agg.to_string()

def summarize_stocks(df: pd.DataFrame) -> str:
    required = {"symbol", "close", "volume"}
    if not required.issubset(set(df.columns)):
        return "This does not look like the expected stock dataset."
    agg = df.groupby("symbol").agg(
        mean_close=("close","mean"),
        max_close=("close","max"),
        min_close=("close","min"),
        avg_volume=("volume","mean")
    ).sort_values("mean_close", ascending=False)
    return agg.round(2).to_string()
