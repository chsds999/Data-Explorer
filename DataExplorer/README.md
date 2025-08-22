# Data Explorer (pandas + matplotlib)

Analyze & visualize a **COVID** or **stock** dataset using pandas and matplotlib.

## ✅ Features
- Load CSV (bundled samples or your own).
- Quick data summary (shape, columns, missing values, date range, numeric describe).
- Domain summaries:
  - COVID: totals by country.
  - Stocks: OHLC summary by symbol.
- Auto-generate charts (one figure per chart):
  - Time series
  - Top-N bar chart
  - Histogram

> Charts are produced with **matplotlib** only (no seaborn, no custom colors), each in its own figure.

## 🚀 Quickstart

```bash
# 1) Create and activate a virtual environment (recommended)
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run with bundled COVID sample
python main.py --dataset covid --outdir outputs

# 4) Run with bundled stock sample
python main.py --dataset stocks --outdir outputs

# 5) Use a custom CSV (generic histogram on first numeric column)
python main.py --csv /path/to/your.csv --outdir outputs
```

### Examples
```bash
# COVID: cases for United States
python main.py --dataset covid --country "United States" --covid-metric new_cases

# Stocks: AAPL close price
python main.py --dataset stocks --symbol AAPL --stock-metric close
```

## 📁 Project Structure
```
DataExplorer/
├── data_explorer/
│   ├── __init__.py
│   ├── explorer.py
│   ├── plots.py
│   └── cli.py
├── data/
│   ├── covid_sample.csv
│   └── stocks_sample.csv
├── outputs/              # charts will be saved here
├── main.py               # entry point
├── requirements.txt
└── README.md
```

## 🧪 Tests (smoke)
Run a quick smoke test after installing requirements:
```bash
python - <<'PY'
import subprocess, sys
print(subprocess.run([sys.executable, "main.py", "--dataset", "covid", "--outdir", "outputs"], capture_output=True, text=True).stdout[:500])
print("OK")
PY
```

## 📦 Dependencies
- pandas
- matplotlib

## 🔧 Notes
- If you pass a custom CSV with `--csv`, domain-specific summaries are skipped (unknown schema).
- All charts are single-figure plots with default styles to keep things simple and compatible.
