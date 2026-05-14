"""For each qrun trajectory, write a daily trades CSV showing buys/sells/holdings.

Output: results/sessions/<session_ts>/<workspace>/<run_id>/trades.csv

Columns:
  date | n_holdings | n_buys | n_sells | buys (comma-list) | sells (comma-list) | turnover

Also writes split metrics from pred.pkl (valid vs test segments) as metrics_split.json.
"""
from __future__ import annotations

from datetime import datetime, date
from pathlib import Path
import csv
import json
import math
import pickle

import numpy as np
import pandas as pd

REPO = Path("C:/Users/Micro/Github/Quanta2")
RESULTS = REPO / "results"
WS_ROOT = REPO / "git_ignore_folder" / "RD-Agent_workspace"

# Split dates (must match conf_baseline.yaml segments)
VALID_START = date(2022, 1, 1)
VALID_END = date(2022, 12, 31)
TEST_START = date(2023, 1, 1)
TEST_END = date(2026, 12, 31)


def positions_to_tickers(pos_obj) -> set[str]:
    """Extract ticker set from a qlib Position object."""
    if hasattr(pos_obj, "position"):
        d = pos_obj.position
    else:
        d = pos_obj
    skip = {"cash", "now_account_value"}
    out = set()
    for k, v in d.items():
        if k in skip:
            continue
        # ticker keys are strings like "AAPL"
        if isinstance(k, str):
            out.add(k)
    return out


def extract_trades(positions_path: Path) -> pd.DataFrame:
    with open(positions_path, "rb") as f:
        positions = pickle.load(f)
    if not isinstance(positions, dict):
        return pd.DataFrame()
    sorted_dates = sorted(positions.keys())
    rows = []
    prev: set[str] = set()
    for d in sorted_dates:
        cur = positions_to_tickers(positions[d])
        buys = sorted(cur - prev)
        sells = sorted(prev - cur)
        n_total = max(len(prev), 1)
        turnover = (len(buys) + len(sells)) / (2 * n_total)
        rows.append({
            "date": pd.Timestamp(d).strftime("%Y-%m-%d"),
            "n_holdings": len(cur),
            "n_buys": len(buys),
            "n_sells": len(sells),
            "turnover": round(turnover, 4),
            "buys": ",".join(buys),
            "sells": ",".join(sells),
        })
        prev = cur
    return pd.DataFrame(rows)


def _annualize_metrics(s: pd.Series) -> dict:
    s = pd.Series(s).astype(float).dropna()
    if s.empty:
        return {}
    return {
        "n_days": int(len(s)),
        "mean": float(s.mean()),
        "std": float(s.std()),
        "ir_annualized": float(s.mean() / s.std() * math.sqrt(252)) if s.std() > 0 else None,
    }


def split_metrics_from_pred(pred_path: Path, label_path: Path | None) -> dict:
    """Compute IC and Rank IC per segment (valid vs test) from pred.pkl + label.pkl."""
    if not pred_path.exists():
        return {}
    pred = pd.read_pickle(pred_path)
    label = pd.read_pickle(label_path) if label_path and label_path.exists() else None

    # pred is DataFrame indexed by (datetime, instrument). Column: 'score'.
    if isinstance(pred, pd.DataFrame) and "score" in pred.columns:
        pred_s = pred["score"]
    else:
        pred_s = pred

    if label is None:
        return {"note": "no label.pkl found; cannot compute split IC"}
    if isinstance(label, pd.DataFrame):
        label_s = label.iloc[:, 0]
    else:
        label_s = label

    df = pd.concat([pred_s.rename("pred"), label_s.rename("label")], axis=1).dropna()
    # cross-sectional IC per date
    grp = df.groupby(level=0)
    ic = grp.apply(lambda g: g["pred"].corr(g["label"]))
    ric = grp.apply(lambda g: g["pred"].rank().corr(g["label"].rank()))

    def in_range(ts, start: date, end: date) -> bool:
        d = ts.date() if hasattr(ts, "date") else ts
        return start <= d <= end

    valid_mask = [in_range(t, VALID_START, VALID_END) for t in ic.index]
    test_mask = [in_range(t, TEST_START, TEST_END) for t in ic.index]
    return {
        "valid": {
            "window": f"{VALID_START} → {VALID_END}",
            "ic": _annualize_metrics(ic[valid_mask]),
            "rank_ic": _annualize_metrics(ric[valid_mask]),
        },
        "test": {
            "window": f"{TEST_START} → {TEST_END}",
            "ic": _annualize_metrics(ic[test_mask]),
            "rank_ic": _annualize_metrics(ric[test_mask]),
        },
    }


def main():
    session_id = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    out_root = RESULTS / "sessions" / f"trades_{session_id}"
    out_root.mkdir(parents=True, exist_ok=True)

    pos_paths = sorted(WS_ROOT.glob("*/mlruns/*/*/artifacts/portfolio_analysis/positions_normal_1day.pkl"),
                       key=lambda p: p.stat().st_mtime)
    print(f"Found {len(pos_paths)} positions files")

    summary = []
    for p in pos_paths:
        run_id = p.parents[2].name
        ws_hash = p.parents[5].name
        outd = out_root / ws_hash / run_id
        outd.mkdir(parents=True, exist_ok=True)

        trades = extract_trades(p)
        trades_path = outd / "trades.csv"
        trades.to_csv(trades_path, index=False)

        # Split metrics from pred.pkl + label.pkl in same artifacts dir
        art_dir = p.parents[1]
        split = split_metrics_from_pred(art_dir / "pred.pkl", art_dir / "label.pkl")
        (outd / "metrics_split.json").write_text(json.dumps(split, default=str, indent=2))

        # Summary row
        if not trades.empty:
            avg_turnover = float(trades["turnover"].mean())
            avg_holdings = float(trades["n_holdings"].mean())
        else:
            avg_turnover = None
            avg_holdings = None

        summary.append({
            "workspace": ws_hash[:12],
            "run_id": run_id[:12],
            "n_trade_days": len(trades),
            "avg_holdings": avg_holdings,
            "avg_daily_turnover": avg_turnover,
            "valid_ic_mean": split.get("valid", {}).get("ic", {}).get("mean") if "valid" in split else None,
            "valid_rank_ic_mean": split.get("valid", {}).get("rank_ic", {}).get("mean") if "valid" in split else None,
            "valid_rank_ic_ir": split.get("valid", {}).get("rank_ic", {}).get("ir_annualized") if "valid" in split else None,
            "test_ic_mean": split.get("test", {}).get("ic", {}).get("mean") if "test" in split else None,
            "test_rank_ic_mean": split.get("test", {}).get("rank_ic", {}).get("mean") if "test" in split else None,
            "test_rank_ic_ir": split.get("test", {}).get("rank_ic", {}).get("ir_annualized") if "test" in split else None,
            "trades_csv": str(trades_path.relative_to(REPO)),
        })

    # Write summary CSV at root
    if summary:
        keys = list(summary[0].keys())
        sp = out_root / "_summary.csv"
        with open(sp, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=keys)
            w.writeheader()
            for r in summary:
                w.writerow(r)
        print(f"\nSummary: {sp}")
    print(f"Per-run output: {out_root}")


if __name__ == "__main__":
    main()
