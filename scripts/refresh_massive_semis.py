"""Refresh qlib semis universe via Massive (Polygon) API.

Mirrors scripts/refresh_us_data.py (yfinance) in look-and-style:
  - Same CSV schema: date, symbol, open, close, high, low, volume, factor
  - Same factor semantics: factor = adj_close / close (dividend back-adj only,
    since Polygon adjusted=true already gives split-adjusted close).
  - Same dump_bin call shape.

Cleaner format for visual inspection:
  - Prices rounded to 4dp, factor to 6dp, volume as integer.
  - Single data/massive_staging/_PREVIEW.md showing head 3 + tail 3 rows
    of every ticker as aligned markdown tables.

Steps:
  1. Pull split-adjusted daily OHLCV from Massive for 10 semis + SOXX.
  2. Pull dividends from /v3/reference/dividends; build factor series.
  3. Write per-ticker CSVs to data/massive_staging/.
  4. Write _PREVIEW.md.
  5. Call qlib's dump_bin.py into ~/.qlib/qlib_data/us_semis (separate from
     the existing us_data tree, so sp500 stays intact).
  6. Write instruments/semis.txt and soxx.txt.

Reads Massive_API_KEY from .env or environment.
"""
from __future__ import annotations

import os
import sys
import time
from pathlib import Path
from datetime import datetime
import subprocess
import multiprocessing as mp

import numpy as np
import pandas as pd
import requests

REPO = Path(__file__).resolve().parent.parent
QLIB_DIR = Path.home() / ".qlib" / "qlib_data" / "us_semis"
STAGING = REPO / "data" / "massive_staging"
DUMP_BIN = REPO / "scripts" / "qlib_scripts" / "dump_bin.py"

START_DATE = "2008-01-01"
END_DATE = datetime.now().strftime("%Y-%m-%d")

SEMIS = ["NVDA", "AMD", "INTC", "TSM", "AVGO", "QCOM", "TXN", "MU", "AMAT", "LRCX"]
BENCHMARK = "SOXX"

API_BASE = "https://api.polygon.io"


def load_env_file() -> dict[str, str]:
    """Parse .env into a dict (no overriding of pre-set environment)."""
    out: dict[str, str] = {}
    env_path = REPO / ".env"
    if not env_path.exists():
        return out
    for line in env_path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        out[k.strip()] = v.strip()
    return out


def load_api_key(env: dict[str, str]) -> str:
    key = (os.environ.get("Massive_API_KEY")
           or os.environ.get("MASSIVE_API_KEY")
           or env.get("Massive_API_KEY"))
    if not key:
        raise SystemExit("Massive_API_KEY not found in env or .env")
    return key


def fetch_aggs(ticker: str, api_key: str) -> pd.DataFrame | None:
    """Daily split-adjusted aggregates over [START_DATE, END_DATE], with pagination."""
    url = f"{API_BASE}/v2/aggs/ticker/{ticker}/range/1/day/{START_DATE}/{END_DATE}"
    params = {"adjusted": "true", "sort": "asc", "limit": 50000, "apiKey": api_key}
    all_results: list[dict] = []
    next_url: str | None = None
    pages = 0
    while True:
        if next_url:
            r = requests.get(next_url, params={"apiKey": api_key}, timeout=60)
        else:
            r = requests.get(url, params=params, timeout=60)
        if r.status_code == 429:
            print(f"  [WARN] {ticker}: 429, sleeping 60s...")
            time.sleep(60)
            continue
        if r.status_code != 200:
            print(f"  [WARN] {ticker}: HTTP {r.status_code}: {r.text[:200]}", file=sys.stderr)
            return None
        j = r.json()
        chunk = j.get("results") or []
        all_results.extend(chunk)
        pages += 1
        next_url = j.get("next_url")
        if not next_url:
            break
        time.sleep(0.1)
    if not all_results:
        print(f"  [WARN] {ticker}: no results across {pages} page(s)", file=sys.stderr)
        return None
    df = pd.DataFrame(all_results)
    df["date"] = pd.to_datetime(df["t"], unit="ms").dt.strftime("%Y-%m-%d")
    df = df.drop_duplicates(subset=["date"]).sort_values("date").reset_index(drop=True)
    df = df.rename(columns={"o": "open", "h": "high", "l": "low", "c": "close", "v": "volume"})
    df["symbol"] = ticker
    return df[["date", "symbol", "open", "close", "high", "low", "volume"]].copy()


def fetch_dividends(ticker: str, api_key: str) -> pd.DataFrame:
    """All cash dividends for ticker. Returns DataFrame with ex_date, cash_amount."""
    url = f"{API_BASE}/v3/reference/dividends"
    params = {"ticker": ticker, "limit": 1000, "apiKey": api_key}
    rows: list[dict] = []
    next_url: str | None = None
    while True:
        if next_url:
            # next_url is fully-qualified but lacks apiKey
            r = requests.get(next_url, params={"apiKey": api_key}, timeout=60)
        else:
            r = requests.get(url, params=params, timeout=60)
        if r.status_code != 200:
            print(f"  [WARN] {ticker} dividends: HTTP {r.status_code}", file=sys.stderr)
            break
        j = r.json()
        rows.extend(j.get("results") or [])
        next_url = j.get("next_url")
        if not next_url:
            break
        time.sleep(0.15)
    if not rows:
        return pd.DataFrame(columns=["ex_date", "cash_amount"])
    df = pd.DataFrame(rows)
    keep = [c for c in ("ex_dividend_date", "cash_amount") if c in df.columns]
    df = df[keep].rename(columns={"ex_dividend_date": "ex_date"})
    df = df.dropna(subset=["ex_date", "cash_amount"]).sort_values("ex_date")
    return df.reset_index(drop=True)


def attach_factor(prices: pd.DataFrame, divs: pd.DataFrame) -> pd.DataFrame:
    """Build factor[t] = prod over ex_dates > t of (1 - d / close[ex_date - 1]).

    Mirrors yfinance's Adj Close / Close (dividend-only back-adjustment ratio,
    since Polygon's adjusted=true close is already split-adjusted).
    """
    prices = prices.sort_values("date").reset_index(drop=True)
    prices["factor"] = 1.0

    if divs.empty:
        return prices

    date_to_idx = {d: i for i, d in enumerate(prices["date"].tolist())}
    closes = prices["close"].to_numpy()

    # ratio[i] = (1 - d/close[i-1]) applied to all dates strictly before ex_date
    # So we walk dividends from oldest to newest and multiply factor for rows < ex_date.
    # Equivalent (faster): walk newest -> oldest and maintain cumulative factor.
    cum = 1.0
    ex_sorted = divs.sort_values("ex_date", ascending=False).itertuples(index=False)
    ex_list = list(ex_sorted)  # newest first

    factor = np.ones(len(prices), dtype=float)
    n = len(prices)
    j = n - 1  # pointer into prices, walking backwards

    # We want factor[t] = product over divs with ex_date > prices.date[t]
    # Walk dates newest -> oldest, and as each ex_date is passed (date <= ex_date),
    # fold its (1 - d/close[ex-1]) into cum.
    div_idx = 0
    for t in range(n - 1, -1, -1):
        d_str = prices["date"].iloc[t]
        # fold in all dividends whose ex_date > d_str that haven't been folded yet
        while div_idx < len(ex_list) and ex_list[div_idx].ex_date > d_str:
            ex_date = ex_list[div_idx].ex_date
            amt = float(ex_list[div_idx].cash_amount)
            # close on the trading day BEFORE ex_date (last available date < ex_date)
            # find largest prices.date[i] < ex_date
            # use searchsorted
            ex_pos = np.searchsorted(prices["date"].to_numpy(), ex_date, side="left")
            if ex_pos > 0:
                prev_close = closes[ex_pos - 1]
                if prev_close and prev_close > 0:
                    cum *= max(1.0 - amt / prev_close, 1e-9)
            div_idx += 1
        factor[t] = cum

    prices["factor"] = factor
    return prices


def round_for_csv(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for c in ("open", "close", "high", "low"):
        df[c] = df[c].round(4)
    df["factor"] = df["factor"].round(6)
    df["volume"] = df["volume"].astype("int64")
    return df[["date", "symbol", "open", "close", "high", "low", "volume", "factor"]]


def build_preview(staged: dict[str, pd.DataFrame]) -> str:
    """Markdown preview: head 3 + tail 3 rows per ticker, aligned columns."""
    out: list[str] = []
    out.append(f"# Massive/Polygon staging preview")
    out.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    out.append(f"Window: {START_DATE} → {END_DATE}")
    out.append("")
    headers = ["date", "symbol", "open", "close", "high", "low", "volume", "factor"]
    for t, df in staged.items():
        head, tail = df.head(3), df.tail(3)
        rows = pd.concat([
            head,
            pd.DataFrame([{c: "…" for c in headers}]),
            tail,
        ], ignore_index=True)
        # column widths
        widths = {c: max(len(c), *(len(str(v)) for v in rows[c])) for c in headers}
        out.append(f"## {t}  ({df['date'].iloc[0]} → {df['date'].iloc[-1]}, {len(df)} rows)")
        out.append("")
        out.append("| " + " | ".join(c.ljust(widths[c]) for c in headers) + " |")
        out.append("|" + "|".join("-" * (widths[c] + 2) for c in headers) + "|")
        for _, row in rows.iterrows():
            out.append("| " + " | ".join(str(row[c]).ljust(widths[c]) for c in headers) + " |")
        out.append("")
    return "\n".join(out)


def main():
    env = load_env_file()
    api_key = load_api_key(env)
    tickers = SEMIS + [BENCHMARK]
    # Force stdout to utf-8 so unicode in preview etc. doesn't blow up Windows cp1252.
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    print(f"Window: {START_DATE} -> {END_DATE}")
    print(f"Tickers: {tickers}")

    STAGING.mkdir(parents=True, exist_ok=True)
    for f in STAGING.glob("*.csv"):
        f.unlink()
    for f in STAGING.glob("*.md"):
        f.unlink()

    staged: dict[str, pd.DataFrame] = {}
    for t in tickers:
        prices = fetch_aggs(t, api_key)
        if prices is None or prices.empty:
            print(f"  [{t}] SKIP (no prices)")
            continue
        divs = fetch_dividends(t, api_key)
        df = attach_factor(prices, divs)
        df = round_for_csv(df)
        df.to_csv(STAGING / f"{t}.csv", index=False)
        staged[t] = df
        f0, f1 = df["date"].iloc[0], df["date"].iloc[-1]
        print(f"  [{t}] {len(df)} rows ({f0} -> {f1}), divs={len(divs)}, "
              f"factor[0]={df['factor'].iloc[0]:.6f}")
        time.sleep(0.2)

    print(f"\nSaved {len(staged)}/{len(tickers)} tickers to {STAGING}")
    if not staged:
        raise SystemExit("No data downloaded — aborting before dump_bin.")

    preview_path = STAGING / "_PREVIEW.md"
    preview_path.write_text(build_preview(staged), encoding="utf-8")
    print(f"Wrote preview: {preview_path}")

    print(f"\nDumping binary to {QLIB_DIR} ...")
    QLIB_DIR.parent.mkdir(parents=True, exist_ok=True)
    # Use the conda env python (has qlib) for dump_bin; fall back to sys.executable.
    dump_py = (os.environ.get("FACTOR_CoSTEER_PYTHON_BIN")
               or env.get("FACTOR_CoSTEER_PYTHON_BIN")
               or sys.executable)
    cmd = [
        dump_py, str(DUMP_BIN), "dump_all",
        "--data_path", str(STAGING),
        "--qlib_dir", str(QLIB_DIR),
        "--freq", "day",
        "--max_workers", "4",
        "--exclude_fields", "date,symbol",
        "--symbol_field_name", "symbol",
        "--date_field_name", "date",
        "--include_fields", "open,close,high,low,volume,factor",
    ]
    print("CMD:", " ".join(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout[-2000:] if r.stdout else "")
    if r.returncode != 0:
        print("DUMP STDERR:", r.stderr[-2000:], file=sys.stderr)
        raise SystemExit("dump_bin failed")

    inst_dir = QLIB_DIR / "instruments"
    all_p = inst_dir / "all.txt"
    if not all_p.exists():
        raise SystemExit(f"Expected {all_p} after dump_bin, not found.")
    rows = []
    for line in all_p.read_text().splitlines():
        parts = line.split("\t")
        if len(parts) >= 3:
            rows.append((parts[0].upper(), parts[1], parts[2]))
    semis_lines = [f"{s}\t{st}\t{en}" for s, st, en in rows if s in SEMIS]
    soxx_lines  = [f"{s}\t{st}\t{en}" for s, st, en in rows if s == BENCHMARK]
    (inst_dir / "semis.txt").write_text("\n".join(semis_lines) + "\n")
    (inst_dir / "soxx.txt").write_text("\n".join(soxx_lines) + "\n")
    print(f"Wrote {inst_dir / 'semis.txt'} ({len(semis_lines)} names)")
    print(f"Wrote {inst_dir / 'soxx.txt'} ({len(soxx_lines)} names)")

    cal = (QLIB_DIR / "calendars" / "day.txt").read_text().splitlines()
    print(f"\nCalendar: {cal[0]} -> {cal[-1]} ({len(cal)} trading days)")
    print("\nDone. To run a backtest on this universe:")
    print("  1. Set configs/experiment.yaml -> backtest.qlib.config_name: conf_semis.yaml")
    print("  2. Run your usual mining / backtest entrypoint.")


if __name__ == "__main__":
    mp.freeze_support()
    main()
