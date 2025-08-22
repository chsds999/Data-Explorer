import os
import matplotlib.pyplot as plt
import pandas as pd

def _ensure_outdir(outdir: str):
    os.makedirs(outdir, exist_ok=True)

def plot_timeseries(df: pd.DataFrame, date_col: str, value_col: str, group_col: str, group_value: str, outdir: str, title: str = "Time Series"):
    _ensure_outdir(outdir)
    data = df.copy()
    data = data[data[group_col] == group_value]
    data = data.dropna(subset=[date_col, value_col])
    data = data.sort_values(date_col)
    plt.figure(figsize=(9, 4))
    plt.plot(data[date_col], data[value_col])
    plt.title(title)
    plt.xlabel(date_col)
    plt.ylabel(value_col)
    plt.tight_layout()
    outpath = os.path.join(outdir, f"{title.replace(' ', '_').lower()}.png")
    plt.savefig(outpath, dpi=150)
    plt.close()
    return outpath

def plot_topn(df: pd.DataFrame, group_col: str, value_col: str, agg: str, n: int, outdir: str, title: str = "Top N"):
    _ensure_outdir(outdir)
    if agg not in {"sum","mean","max","min"}:
        raise ValueError("agg must be one of sum, mean, max, min")
    grouped = getattr(df.groupby(group_col)[value_col], agg)().sort_values(ascending=False).head(n)
    plt.figure(figsize=(9, 4))
    grouped.plot(kind="bar")
    plt.title(title)
    plt.xlabel(group_col)
    plt.ylabel(f"{agg}({value_col})")
    plt.tight_layout()
    outpath = os.path.join(outdir, f"{title.replace(' ', '_').lower()}.png")
    plt.savefig(outpath, dpi=150)
    plt.close()
    return outpath

def plot_histogram(df: pd.DataFrame, value_col: str, bins: int, outdir: str, title: str = "Histogram"):
    _ensure_outdir(outdir)
    data = df[value_col].dropna()
    plt.figure(figsize=(9, 4))
    plt.hist(data, bins=bins)
    plt.title(title)
    plt.xlabel(value_col)
    plt.ylabel("Frequency")
    plt.tight_layout()
    outpath = os.path.join(outdir, f"{title.replace(' ', '_').lower()}.png")
    plt.savefig(outpath, dpi=150)
    plt.close()
    return outpath
