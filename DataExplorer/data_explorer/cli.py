import argparse
import os
from .explorer import load_dataset, summarize_df, summarize_covid, summarize_stocks
from .plots import plot_timeseries, plot_topn, plot_histogram

def main():
    parser = argparse.ArgumentParser(description="Data Explorer: analyze & visualize COVID or stock datasets (pandas/matplotlib).")
    parser.add_argument("--dataset", choices=["covid","stocks"], default="covid", help="Choose bundled dataset")
    parser.add_argument("--csv", help="Path to a custom CSV (overrides --dataset)")
    parser.add_argument("--outdir", default="outputs", help="Directory to write outputs")
    parser.add_argument("--country", default="United States", help="Country for COVID time series")
    parser.add_argument("--symbol", default="AAPL", help="Stock symbol for time series")
    parser.add_argument("--covid-metric", default="new_cases", choices=["new_cases","new_deaths","people_vaccinated"], help="COVID metric for plots")
    parser.add_argument("--stock-metric", default="close", choices=["open","high","low","close","volume"], help="Stock metric for plots")
    parser.add_argument("--topn", type=int, default=5, help="Top N for bar chart")
    args = parser.parse_args()

    # Resolve dataset path
    if args.csv:
        path = args.csv
    else:
        here = os.path.dirname(os.path.dirname(__file__))
        if args.dataset == "covid":
            path = os.path.join(here, "data", "covid_sample.csv")
        else:
            path = os.path.join(here, "data", "stocks_sample.csv")

    df = load_dataset(path)

    # Summary
    summary = summarize_df(df)
    print("==== BASIC SUMMARY ====")
    print(summary)
    print()

    # Domain summaries + plots
    os.makedirs(args.outdir, exist_ok=True)
    if args.csv:
        print("Custom CSV provided; domain-specific summaries may not apply. Generated generic histogram of first numeric column (if present).")
        num_cols = df.select_dtypes(include='number').columns
        if len(num_cols) > 0:
            plot_histogram(df, num_cols[0], 20, args.outdir, title=f"Histogram_{num_cols[0]}")
            print(f"Saved histogram: {os.path.join(args.outdir, f'Histogram_{num_cols[0]}.png')}")
        else:
            print("No numeric columns found for histogram.")
    elif args.dataset == "covid":
        print("==== COVID SUMMARY BY COUNTRY ====")
        print(summarize_covid(df))
        # Plots
        ts = plot_timeseries(df, "date", args.covid_metric, "country", args.country, args.outdir, title=f"COVID_{args.covid_metric}_time_series_{args.country}")
        topn = plot_topn(df, "country", args.covid_metric, "sum", args.topn, args.outdir, title=f"Top{args.topn}_countries_by_{args.covid_metric}")
        hist = plot_histogram(df, args.covid_metric, 20, args.outdir, title=f"Histogram_{args.covid_metric}")
        print("Saved plots:")
        print(ts)
        print(topn)
        print(hist)
    else:
        print("==== STOCK SUMMARY BY SYMBOL ====")
        print(summarize_stocks(df))
        ts = plot_timeseries(df, "date", args.stock_metric, "symbol", args.symbol, args.outdir, title=f"STOCK_{args.stock_metric}_time_series_{args.symbol}")
        topn = plot_topn(df, "symbol", args.stock_metric, "mean", args.topn, args.outdir, title=f"Top{args.topn}_symbols_by_{args.stock_metric}_{'mean'}")
        hist = plot_histogram(df, args.stock_metric, 20, args.outdir, title=f"Histogram_{args.stock_metric}")
        print("Saved plots:")
        print(ts)
        print(topn)
        print(hist)

if __name__ == "__main__":
    main()
