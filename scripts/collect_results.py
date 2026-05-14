"""Aggregate everything QuantaAlpha produced into:
  results/RESULTS.md            (running log markdown, appended per session)
  results/factors_summary.csv   (one row per factor with metrics)
  results/sessions/<id>/        (per-session snapshots: ic.pkl, ric.pkl, report.pkl, factors.json)
  results/_state.json           (bookkeeping; lets re-runs skip already-recorded factors)

Run from anywhere:
    python scripts/collect_results.py
"""
from __future__ import annotations

from datetime import datetime
import csv
import json
import math
import pickle
import shutil
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

REPO = Path("C:/Users/Micro/Github/Quanta2")
RESULTS = REPO / "results"
SESSIONS = RESULTS / "sessions"
RESULTS_MD = RESULTS / "RESULTS.md"
SUMMARY_CSV = RESULTS / "factors_summary.csv"
STATE = RESULTS / "_state.json"

RESULTS.mkdir(parents=True, exist_ok=True)
SESSIONS.mkdir(parents=True, exist_ok=True)


def safe(f, default=None):
    try:
        return f()
    except Exception:
        return default


# ---------- pull metrics from mlruns ----------

def load_ic(ic_path: Path) -> dict[str, Any] | None:
    """Read sig_analysis/ic.pkl into mean/std/IR stats."""
    if not ic_path.exists():
        return None
    with open(ic_path, "rb") as f:
        series = pickle.load(f)
    s = pd.Series(series) if not isinstance(series, pd.Series) else series
    s = s.dropna()
    if s.empty:
        return None
    return {
        "n_days": int(len(s)),
        "mean": float(s.mean()),
        "std": float(s.std()),
        "median": float(s.median()),
        "min": float(s.min()),
        "max": float(s.max()),
        "ir_annualized": float(s.mean() / s.std() * math.sqrt(252)) if s.std() > 0 else None,
        "first_date": str(s.index.min()) if hasattr(s, "index") else None,
        "last_date": str(s.index.max()) if hasattr(s, "index") else None,
    }


def _metrics(r: pd.Series) -> dict[str, Any] | None:
    r = pd.Series(r).astype(float).dropna()
    if r.empty:
        return None
    cum = (1 + r).cumprod()
    n = len(r)
    ann = float(cum.iloc[-1] ** (252 / n) - 1)
    sh = float(r.mean() / r.std() * math.sqrt(252)) if r.std() > 0 else None
    mdd = float((cum / cum.cummax() - 1).min())
    return {
        "annualized_return": ann,
        "sharpe": sh,
        "max_drawdown": mdd,
        "calmar": float(ann / -mdd) if mdd < 0 else None,
        "n_days": int(n),
        "cum_return": float(cum.iloc[-1] - 1),
    }


def load_port_report(report_path: Path) -> dict[str, Any] | None:
    """Read portfolio_analysis/report_normal_1day.pkl. Columns observed:
        account, return, total_turnover, turnover, total_cost, cost, value, cash, bench
    Derives:
        strategy_net = return                  (net of cost; what qlib calls strategy ret)
        strategy_gross = return + cost         (add cost back)
        benchmark = bench
        excess_with_cost = return - bench      (after-cost vs benchmark)
        excess_no_cost = (return + cost) - bench
    """
    if not report_path.exists():
        return None
    with open(report_path, "rb") as f:
        rep = pickle.load(f)
    if isinstance(rep, pd.DataFrame):
        df = rep
    elif isinstance(rep, dict):
        df = pd.DataFrame(rep)
    else:
        return {"raw_type": type(rep).__name__}
    out: dict[str, Any] = {"columns": list(df.columns)}
    if "return" in df and "bench" in df:
        out["strategy_net"] = _metrics(df["return"])
        out["benchmark"] = _metrics(df["bench"])
        out["excess_with_cost"] = _metrics(df["return"] - df["bench"])
        if "cost" in df:
            gross = df["return"] + df["cost"]
            out["strategy_gross"] = _metrics(gross)
            out["excess_no_cost"] = _metrics(gross - df["bench"])
            out["cost_annual"] = float(df["cost"].sum() / (len(df) / 252))
            out["avg_daily_turnover"] = float(df["turnover"].mean()) if "turnover" in df else None
    return out


def find_latest_mlruns_per_workspace() -> list[dict[str, Any]]:
    """Each RD-Agent_workspace/<hash>/mlruns/<exp_id>/<run_id> is one qrun execution."""
    base = REPO / "git_ignore_folder" / "RD-Agent_workspace"
    out = []
    if not base.exists():
        return out
    for ws in base.iterdir():
        if not ws.is_dir():
            continue
        for ic_path in ws.glob("mlruns/*/*/artifacts/sig_analysis/ic.pkl"):
            run_dir = ic_path.parent.parent  # .../<run_id>/artifacts/
            run_id = run_dir.parent.name
            out.append({
                "workspace": ws.name,
                "run_id": run_id,
                "artifacts": run_dir,
                "ic_path": ic_path,
                "ric_path": ic_path.parent / "ric.pkl",
                "port_path": run_dir / "portfolio_analysis" / "report_normal_1day.pkl",
                "mtime": ic_path.stat().st_mtime,
            })
    out.sort(key=lambda x: x["mtime"])
    return out


# ---------- map factor library entries to qrun runs ----------

def load_factor_library() -> dict[str, Any]:
    p = REPO / "data" / "factorlib" / "all_factors_library.json"
    if not p.exists():
        return {"factors": {}}
    return json.loads(p.read_text(encoding="utf-8"))


# ---------- main aggregation ----------

def aggregate() -> dict[str, Any]:
    lib = load_factor_library()
    factors = lib.get("factors", {})
    runs = find_latest_mlruns_per_workspace()

    rows: list[dict[str, Any]] = []
    # one row per factor; backtest metrics come from the most recent run that produced them.
    # For now, attach the same global IC/Port to all factors in the same trajectory.
    # (Better mapping would need experiment_id linking — punt for v1.)

    # Build a list of (mtime, ic_stats, port_stats) for picking nearest in time per factor.
    run_index = []
    for r in runs:
        ic = load_ic(r["ic_path"])
        ric = load_ic(r["ric_path"])
        port = load_port_report(r["port_path"]) if r["port_path"].exists() else None
        run_index.append({
            "mtime": r["mtime"],
            "workspace": r["workspace"],
            "run_id": r["run_id"],
            "ic": ic,
            "ric": ric,
            "port": port,
        })

    for fid, f in factors.items():
        created = f.get("metadata", {}).get("created_at")
        # created_at is wall-clock local time; file mtime is local epoch.
        # parsing as naive then using datetime.timestamp() applies local tz.
        ts = None
        if created:
            try:
                ts = datetime.fromisoformat(created).timestamp()
            except Exception:
                ts = pd.Timestamp(created).timestamp()
        # Each trajectory: qrun runs (writes ic.pkl) → feedback step (saves factor).
        # So ic.pkl mtime should be just BEFORE created_at by < 5 min. No fallback —
        # if we can't find a tight match the factor genuinely has no backtest data.
        match = None
        if ts is not None and run_index:
            # Allow qrun to be up to 5 min before, or up to 30s after (some clocks skew)
            candidates = [r for r in run_index if -30 <= (ts - r["mtime"]) <= 300]
            if candidates:
                # Most-recent qrun in that window
                candidates.sort(key=lambda r: -r["mtime"])
                match = candidates[0]
        rows.append({
            "factor_id": fid,
            "factor_name": f.get("factor_name"),
            "trajectory_id": f.get("metadata", {}).get("trajectory_id"),
            "experiment_id": f.get("metadata", {}).get("experiment_id"),
            "created_at": created,
            "expression": f.get("factor_expression"),
            "description": (f.get("factor_description") or "")[:200],
            "ic_mean": safe(lambda: match["ic"]["mean"]),
            "ic_std": safe(lambda: match["ic"]["std"]),
            "ic_ir": safe(lambda: match["ic"]["ir_annualized"]),
            "rank_ic_mean": safe(lambda: match["ric"]["mean"]),
            "rank_ic_std": safe(lambda: match["ric"]["std"]),
            "rank_ic_ir": safe(lambda: match["ric"]["ir_annualized"]),
            "port_strat_gross_aar": safe(lambda: match["port"]["strategy_gross"]["annualized_return"]),
            "port_strat_net_aar": safe(lambda: match["port"]["strategy_net"]["annualized_return"]),
            "port_strat_sharpe": safe(lambda: match["port"]["strategy_net"]["sharpe"]),
            "port_strat_mdd": safe(lambda: match["port"]["strategy_net"]["max_drawdown"]),
            "port_bench_aar": safe(lambda: match["port"]["benchmark"]["annualized_return"]),
            "port_excess_aar": safe(lambda: match["port"]["excess_with_cost"]["annualized_return"]),
            "port_excess_sharpe": safe(lambda: match["port"]["excess_with_cost"]["sharpe"]),
            "port_excess_mdd": safe(lambda: match["port"]["excess_with_cost"]["max_drawdown"]),
            "port_excess_calmar": safe(lambda: match["port"]["excess_with_cost"]["calmar"]),
            "port_cost_annual": safe(lambda: match["port"]["cost_annual"]),
            "port_daily_turnover": safe(lambda: match["port"]["avg_daily_turnover"]),
            "mlruns_workspace": safe(lambda: match["workspace"]),
            "mlruns_run_id": safe(lambda: match["run_id"]),
        })

    return {"factors": rows, "runs": run_index, "library_metadata": lib.get("metadata", {})}


def write_summary_csv(rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    headers = list(rows[0].keys())
    with open(SUMMARY_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=headers)
        w.writeheader()
        for r in rows:
            w.writerow(r)


def fmt(x, n=4):
    if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))):
        return "—"
    if isinstance(x, float):
        return f"{x:.{n}f}"
    return str(x)


def write_markdown(agg: dict[str, Any]) -> None:
    factors = agg["factors"]
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    n_with_port = sum(1 for r in factors if r.get("port_excess_aar") is not None)
    n_with_ic = sum(1 for r in factors if r.get("rank_ic_mean") is not None)
    md = [
        "# QuantaAlpha Results",
        "",
        f"_Last updated: **{now}**_",
        "",
        f"- Total factors saved: **{len(factors)}**",
        f"- With IC metrics: **{n_with_ic}** / {len(factors)}",
        f"- With portfolio metrics (AAR/Sharpe/MDD): **{n_with_port}** / {len(factors)}",
        f"- Library file: `data/factorlib/all_factors_library.json`",
        f"- Detailed CSV: `results/factors_summary.csv`",
        f"- Per-session snapshots: `results/sessions/`",
        "",
        "## Factor leaderboard",
        "",
        "_Strategy = TopkDropoutStrategy net of trading cost. Benchmark = ^GSPC. Sorted: Sharpe (strategy) DESC._",
        "",
        "| Name | Strat AAR (net) | Strat Sharpe | Bench AAR | Excess AAR | Excess Sharpe | MDD | Rank IC | Rank IC IR | Created |",
        "|------|-----------------|--------------|-----------|-----------|--------------|-----|---------|-----------|---------|",
    ]
    sorted_factors = sorted(
        factors,
        key=lambda r: (
            -(r["port_strat_sharpe"] or -1e9),
            -(r["rank_ic_mean"] or -1e9),
            r["created_at"] or "",
        ),
    )

    def pct(x):
        return f"{x*100:.2f}%" if isinstance(x, (int, float)) and not math.isnan(x) else "—"

    for r in sorted_factors:
        md.append(
            "| {name} | {saar} | {ssharpe} | {baar} | {eaar} | {esharpe} | {mdd} | {ric} | {ricir} | {ts} |".format(
                name=r["factor_name"] or "—",
                saar=pct(r["port_strat_net_aar"]),
                ssharpe=fmt(r["port_strat_sharpe"]),
                baar=pct(r["port_bench_aar"]),
                eaar=pct(r["port_excess_aar"]),
                esharpe=fmt(r["port_excess_sharpe"]),
                mdd=pct(r["port_strat_mdd"]),
                ric=fmt(r["rank_ic_mean"]),
                ricir=fmt(r["rank_ic_ir"]),
                ts=(r["created_at"] or "")[:19],
            )
        )

    md.extend([
        "",
        "## Per-factor details",
        "",
    ])
    for r in sorted_factors:
        md.extend([
            f"### {r['factor_name']}",
            "",
            f"- **factor_id**: `{r['factor_id']}`",
            f"- **trajectory_id**: `{r['trajectory_id']}`",
            f"- **expression**: `{r['expression']}`",
            "",
            "| Metric | Value |",
            "|--------|-------|",
            f"| IC mean | {fmt(r['ic_mean'])} |",
            f"| IC std | {fmt(r['ic_std'])} |",
            f"| IC IR (annualized) | {fmt(r['ic_ir'])} |",
            f"| Rank IC mean | {fmt(r['rank_ic_mean'])} |",
            f"| Rank IC std | {fmt(r['rank_ic_std'])} |",
            f"| Rank IC IR (annualized) | {fmt(r['rank_ic_ir'])} |",
            f"| Strategy gross AAR (no cost) | {pct(r['port_strat_gross_aar'])} |",
            f"| Strategy net AAR (after cost) | {pct(r['port_strat_net_aar'])} |",
            f"| Strategy Sharpe (net) | {fmt(r['port_strat_sharpe'])} |",
            f"| Strategy MDD (net) | {pct(r['port_strat_mdd'])} |",
            f"| Benchmark AAR (^GSPC) | {pct(r['port_bench_aar'])} |",
            f"| Excess AAR (strategy - bench, after cost) | {pct(r['port_excess_aar'])} |",
            f"| Excess Sharpe | {fmt(r['port_excess_sharpe'])} |",
            f"| Excess MDD | {pct(r['port_excess_mdd'])} |",
            f"| Excess Calmar | {fmt(r['port_excess_calmar'])} |",
            f"| Annual cost drag | {pct(r['port_cost_annual'])} |",
            f"| Avg daily turnover | {pct(r['port_daily_turnover'])} |",
            "",
            f"_Source: workspace `{r['mlruns_workspace']}`, run `{r['mlruns_run_id']}`_",
            "",
            f"<details><summary>Description</summary>\n\n{r['description']}\n\n</details>",
            "",
        ])

    RESULTS_MD.write_text("\n".join(md), encoding="utf-8")


def snapshot_session(agg: dict[str, Any]) -> Path:
    session_id = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    sdir = SESSIONS / session_id
    sdir.mkdir(parents=True, exist_ok=True)
    # Save the aggregated rows JSON
    (sdir / "aggregate.json").write_text(
        json.dumps(agg, default=str, indent=2), encoding="utf-8"
    )
    # Copy each unique mlruns artifact set
    for r in agg["runs"]:
        run_dir = sdir / r["workspace"] / r["run_id"]
        run_dir.mkdir(parents=True, exist_ok=True)
        # Recreate path: REPO/git_ignore_folder/RD-Agent_workspace/<ws>/mlruns/<exp>/<run>/artifacts/
        base = REPO / "git_ignore_folder" / "RD-Agent_workspace" / r["workspace"]
        for ic in base.glob(f"mlruns/*/{r['run_id']}/artifacts/sig_analysis/ic.pkl"):
            dst = run_dir / "ic.pkl"
            shutil.copy2(ic, dst)
            ric = ic.parent / "ric.pkl"
            if ric.exists():
                shutil.copy2(ric, run_dir / "ric.pkl")
        for rep in base.glob(f"mlruns/*/{r['run_id']}/artifacts/portfolio_analysis/report_normal_1day.pkl"):
            shutil.copy2(rep, run_dir / "report_normal_1day.pkl")
    # Also copy the current factor library
    lib_src = REPO / "data" / "factorlib" / "all_factors_library.json"
    if lib_src.exists():
        shutil.copy2(lib_src, sdir / "all_factors_library.json")
    return sdir


def main() -> None:
    agg = aggregate()
    write_summary_csv(agg["factors"])
    write_markdown(agg)
    sdir = snapshot_session(agg)
    print(f"Wrote {RESULTS_MD}")
    print(f"Wrote {SUMMARY_CSV}")
    print(f"Session snapshot: {sdir}")
    print(f"Factors in library: {len(agg['factors'])}")
    print(f"qrun runs found:   {len(agg['runs'])}")


if __name__ == "__main__":
    main()
