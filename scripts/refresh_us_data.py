"""Refresh qlib US data to today via yfinance.

Steps:
  1. Read current S&P 500 ticker list from qlib's instruments/sp500.txt (plus ^GSPC).
  2. Download OHLCV from yfinance for each ticker, 2008-01-01 → today.
  3. Adjust close for splits/dividends (yfinance auto_adjust=False; use 'Adj Close').
  4. Write per-ticker CSVs to a staging dir with columns: date, symbol, open, close, high, low, volume, factor.
  5. Call qlib's dump_bin.py to write binary into ~/.qlib/qlib_data/us_data (in place).
  6. Rewrite instruments/all.txt and instruments/sp500.txt with new end dates.

NOTE: yfinance is rate-friendly when used with `auto_adjust=False`. ~500 tickers takes ~5-10 min.
"""
from __future__ import annotations

import sys
from pathlib import Path
from datetime import datetime
import shutil
import subprocess
import multiprocessing as mp

import pandas as pd
import numpy as np

REPO = Path(__file__).resolve().parent.parent
QLIB_DIR = Path.home() / ".qlib" / "qlib_data" / "us_data"
STAGING = REPO / "data" / "yf_staging"
DUMP_BIN = REPO / "scripts" / "qlib_scripts" / "dump_bin.py"

START_DATE = "2008-01-01"
END_DATE = datetime.now().strftime("%Y-%m-%d")
BENCHMARK = "^GSPC"


def read_sp500_tickers() -> list[str]:
    p = QLIB_DIR / "instruments" / "sp500.txt"
    tickers = set()
    if p.exists():
        for line in p.read_text().splitlines():
            t = line.split("\t")[0].strip()
            if t:
                tickers.add(t)
    # Always include the benchmark
    tickers.add(BENCHMARK)
    return sorted(tickers)


def download_one(ticker: str) -> pd.DataFrame | None:
    import yfinance as yf

    # Yahoo uses '-' instead of '.' in tickers like BRK.B → BRK-B. ^GSPC stays as-is.
    yt = ticker.replace(".", "-") if not ticker.startswith("^") else ticker
    try:
        df = yf.download(yt, start=START_DATE, end=END_DATE, auto_adjust=False,
                         progress=False, threads=False, group_by="column")
        if df is None or df.empty:
            return None
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.reset_index().rename(columns={
            "Date": "date", "Open": "open", "Close": "close",
            "High": "high", "Low": "low", "Volume": "volume",
            "Adj Close": "adj_close",
        })
        df["symbol"] = ticker.lower() if ticker.startswith("^") else ticker
        # Qlib 'factor' = adj_close / close (split/div adjustment ratio)
        if "adj_close" in df.columns:
            df["factor"] = df["adj_close"] / df["close"].replace(0, np.nan)
        else:
            df["factor"] = 1.0
        df["factor"] = df["factor"].fillna(method="ffill").fillna(1.0)
        cols = ["date", "symbol", "open", "close", "high", "low", "volume", "factor"]
        df = df[cols].dropna(subset=["open", "close"])
        return df
    except Exception as e:
        print(f"  [WARN] {ticker}: {type(e).__name__}: {e}", file=sys.stderr)
        return None


def main():
    print(f"Window: {START_DATE} -> {END_DATE}")
    tickers = read_sp500_tickers()
    print(f"Tickers: {len(tickers)} (incl. benchmark)")

    STAGING.mkdir(parents=True, exist_ok=True)
    # Clean staging
    for f in STAGING.glob("*.csv"):
        f.unlink()

    saved = 0
    for i, t in enumerate(tickers, 1):
        if i % 25 == 0:
            print(f"  [{i}/{len(tickers)}] saved={saved} ...")
        df = download_one(t)
        if df is None or df.empty:
            continue
        csv_name = t.replace("^", "").upper()  # ^GSPC → GSPC (we'll fix back below)
        df.to_csv(STAGING / f"{csv_name}.csv", index=False)
        saved += 1

    print(f"\nDownloaded OHLCV for {saved}/{len(tickers)} tickers to {STAGING}")

    # Run dump_bin to convert CSVs → qlib binary
    print(f"\nDumping binary to {QLIB_DIR} ...")
    # Make qlib_dir parent exists
    QLIB_DIR.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        sys.executable, str(DUMP_BIN), "dump_all",
        "--data_path", str(STAGING),
        "--qlib_dir", str(QLIB_DIR),
        "--freq", "day",
        "--max_workers", "8",
        "--exclude_fields", "date,symbol,adj_close",
        "--symbol_field_name", "symbol",
        "--date_field_name", "date",
    ]
    print("CMD:", " ".join(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout[-2000:] if r.stdout else "")
    if r.returncode != 0:
        print("DUMP STDERR:", r.stderr[-2000:], file=sys.stderr)
        raise SystemExit("dump_bin failed")
    print("Binary dump done.")

    # Update sp500.txt with new end dates
    inst_dir = QLIB_DIR / "instruments"
    all_p = inst_dir / "all.txt"
    sp_p = inst_dir / "sp500.txt"
    if all_p.exists():
        # all.txt already produced by dump_bin; copy to sp500.txt limited to S&P names
        # (we downloaded only S&P 500 + benchmark)
        sp_p.write_text(all_p.read_text())
        print(f"Wrote {sp_p}")
    print(f"\nDone. Calendar tail:")
    cal = (QLIB_DIR / "calendars" / "day.txt").read_text().splitlines()
    print(f"  first: {cal[0] if cal else '—'}")
    print(f"  last:  {cal[-1] if cal else '—'}")
    print(f"  total: {len(cal)} trading days")


if __name__ == "__main__":
    mp.freeze_support()
    main()
