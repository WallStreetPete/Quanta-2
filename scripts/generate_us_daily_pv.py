"""Generate daily_pv.h5 for QuantaAlpha factor mining from US qlib data.

Writes two files:
  git_ignore_folder/factor_implementation_source_data/daily_pv.h5       (full)
  git_ignore_folder/factor_implementation_source_data_debug/daily_pv.h5 (~100 tickers)

The factor mining pipeline reads these directly (not qlib), so they must exist.
"""
from pathlib import Path
import os
import multiprocessing as mp

import qlib
from qlib.data import D

REPO_ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    qlib_data = os.environ.get(
        "QLIB_DATA_DIR",
        os.environ.get("QLIB_PROVIDER_URI", str(Path.home() / ".qlib/qlib_data/us_data")),
    )
    qlib.init(provider_uri=qlib_data, region="us")

    instruments = D.instruments(market="sp500")
    fields = ["$open", "$close", "$high", "$low", "$volume"]

    data = (
        D.features(instruments, fields, freq="day")
        .swaplevel()
        .sort_index()
        .loc["2008-01-01":"2026-05-12"]
        .sort_index()
    )
    data["$return"] = data.groupby(level=0)["$close"].pct_change().fillna(0)

    print(f"Full dataset shape: {data.shape}")
    print(data.head())

    # Different parts of the pipeline resolve relative paths against different roots
    # (some against <repo>/, some against <repo>/data/). Write to both.
    full_dirs = [
        REPO_ROOT / "git_ignore_folder" / "factor_implementation_source_data",
        REPO_ROOT / "data" / "git_ignore_folder" / "factor_implementation_source_data",
    ]
    debug_dirs = [
        REPO_ROOT / "git_ignore_folder" / "factor_implementation_source_data_debug",
        REPO_ROOT / "data" / "git_ignore_folder" / "factor_implementation_source_data_debug",
    ]

    for d in full_dirs:
        d.mkdir(parents=True, exist_ok=True)
        data.to_hdf(d / "daily_pv.h5", key="data")
        print(f"Wrote {d / 'daily_pv.h5'}")

    debug_tickers = data.reset_index()["instrument"].unique()[:100]
    debug = (
        data.swaplevel()
        .loc[list(debug_tickers)]
        .swaplevel()
        .sort_index()
    )
    print(f"Debug dataset shape: {debug.shape}")
    for d in debug_dirs:
        d.mkdir(parents=True, exist_ok=True)
        debug.to_hdf(d / "daily_pv.h5", key="data")
        print(f"Wrote {d / 'daily_pv.h5'}")


if __name__ == "__main__":
    mp.freeze_support()
    main()
