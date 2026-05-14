"""Build a comprehensive factor dossier for results/FACTOR_DOSSIER.md.

For each factor in the library, emit:
  - name, expression, description (1-line)
  - linked OOS metrics (excess AAR, Sharpe, MDD, IC, IC IR)
  - test regime (2019-2020 vs 2023-2026)
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

REPO = Path("C:/Users/Micro/Github/Quanta2")
LIB = REPO / "data" / "factorlib" / "all_factors_library.json"
SUMMARY_CSV = REPO / "results" / "factors_summary.csv"
OUT = REPO / "results" / "FACTOR_DOSSIER.md"

# Build summary lookup
metrics = {}
with open(SUMMARY_CSV, encoding="utf-8") as f:
    for r in csv.DictReader(f):
        metrics[r["factor_id"]] = r

def f(x):
    try:
        return float(x)
    except (ValueError, TypeError):
        return None


def pct(x, n=2):
    v = f(x)
    if v is None:
        return "—"
    return f"{v*100:+.{n}f}%"


def num(x, n=4):
    v = f(x)
    if v is None:
        return "—"
    return f"{v:+.{n}f}"


lib = json.loads(LIB.read_text(encoding="utf-8"))
factors = lib["factors"]

# Group by trajectory so we don't repeat metrics
traj_groups = {}
for fid, fac in factors.items():
    tid = fac.get("metadata", {}).get("trajectory_id") or "unknown"
    traj_groups.setdefault(tid, []).append((fid, fac))

# Sort trajectories by Excess AAR (desc), then by created_at
def traj_sort_key(tid):
    fid, _ = traj_groups[tid][0]
    m = metrics.get(fid, {})
    aar = f(m.get("port_excess_aar"))
    return (-(aar if aar is not None else -1e9), m.get("created_at") or "")

tids_sorted = sorted(traj_groups.keys(), key=traj_sort_key)

lines = []
lines.append("# QuantaAlpha — Complete Factor Dossier")
lines.append("")
lines.append(f"_Generated from `data/factorlib/all_factors_library.json`. Total: **{len(factors)} factors** across **{len(traj_groups)} trajectories**._")
lines.append("")
lines.append("## What the columns mean")
lines.append("")
lines.append("- **IC** — daily Pearson correlation between predicted score and forward 2-day return (mean over test window). Tells you if the factor ranks stocks right.")
lines.append("- **IC IR** — IC mean ÷ IC std × √252. Annualized info ratio of the IC time series — measures *consistency* of the signal.")
lines.append("- **Rank IC** — Spearman version (rank correlation), more robust to outliers. Primary factor-quality metric in the industry.")
lines.append("- **Strategy AAR (net)** — annualized return of TopK-Dropout portfolio (buy top 50, drop 5 worst daily, equal-weight, 1bp round-trip cost).")
lines.append("- **Sharpe (strategy)** — annualized return ÷ annualized vol. >1 good, >2 great.")
lines.append("- **Excess AAR** — Strategy AAR minus benchmark (^GSPC) AAR. Positive = beat S&P 500.")
lines.append("- **MDD** — Max drawdown of strategy (peak-to-trough). Smaller magnitude is better.")
lines.append("- **Calmar** — AAR / |MDD|. Return per unit of pain.")
lines.append("")
lines.append("**Caveat:** factors created before 2026-05-13 18:11 were tested on 2019-01 to 2020-11 (1.86 yrs). Factors created after were tested on 2023-01 to 2026-05 (3.4 yrs OOS — the disciplined test). Compare ribbons within each regime.")
lines.append("")
lines.append("---")
lines.append("")
lines.append("## Master leaderboard (sorted by Excess AAR DESC)")
lines.append("")
lines.append("| # | Factor name | Test window | Excess AAR | Strat AAR | Sharpe | MDD | Rank IC | IC IR |")
lines.append("|---|-------------|-------------|-----------|-----------|--------|-----|---------|-------|")

CUTOVER = "2026-05-13T18:11:00"

idx = 0
for tid in tids_sorted:
    for fid, fac in traj_groups[tid]:
        idx += 1
        m = metrics.get(fid, {})
        created = (m.get("created_at") or "")[:19]
        regime = "2023-2026" if created >= CUTOVER else "2019-2020"
        lines.append(
            f"| {idx} | **{fac.get('factor_name')}** | {regime} | "
            f"{pct(m.get('port_excess_aar'))} | "
            f"{pct(m.get('port_strat_net_aar'))} | "
            f"{num(m.get('port_strat_sharpe'), 2)} | "
            f"{pct(m.get('port_strat_mdd'))} | "
            f"{num(m.get('rank_ic_mean'))} | "
            f"{num(m.get('rank_ic_ir'), 2)} |"
        )

lines.append("")
lines.append("---")
lines.append("")
lines.append("## Per-factor detail")
lines.append("")

for tid in tids_sorted:
    for fid, fac in traj_groups[tid]:
        m = metrics.get(fid, {})
        created = (m.get("created_at") or "")[:19]
        regime = "2023-2026" if created >= CUTOVER else "2019-2020"
        name = fac.get("factor_name", "—")
        expr = fac.get("factor_expression", "")
        desc = (fac.get("factor_description") or "").strip()

        lines.append(f"### {name}")
        lines.append("")
        lines.append(f"- **factor_id:** `{fid}`")
        lines.append(f"- **trajectory:** `{tid}`")
        lines.append(f"- **created:** {created} ({regime} test regime)")
        lines.append(f"- **phase:** {fac.get('metadata', {}).get('evolution_phase')}, round {fac.get('metadata', {}).get('round_number')}")
        lines.append(f"- **expression:** `{expr}`")
        lines.append("")
        lines.append("**What it does:**")
        lines.append("")
        lines.append(desc if desc else "_(no description)_")
        lines.append("")
        lines.append("**Metrics:**")
        lines.append("")
        lines.append("| Metric | Value |")
        lines.append("|--------|-------|")
        lines.append(f"| Excess AAR (vs ^GSPC, net of 1bp cost) | {pct(m.get('port_excess_aar'))} |")
        lines.append(f"| Excess Sharpe | {num(m.get('port_excess_sharpe'), 2)} |")
        lines.append(f"| Excess MDD | {pct(m.get('port_excess_mdd'))} |")
        lines.append(f"| Strategy AAR (net) | {pct(m.get('port_strat_net_aar'))} |")
        lines.append(f"| Strategy AAR (gross, no cost) | {pct(m.get('port_strat_gross_aar'))} |")
        lines.append(f"| Strategy Sharpe (net) | {num(m.get('port_strat_sharpe'), 2)} |")
        lines.append(f"| Strategy MDD | {pct(m.get('port_strat_mdd'))} |")
        lines.append(f"| Benchmark (^GSPC) AAR | {pct(m.get('port_bench_aar'))} |")
        lines.append(f"| Annual cost drag | {pct(m.get('port_cost_annual'))} |")
        lines.append(f"| Avg daily turnover | {pct(m.get('port_daily_turnover'))} |")
        lines.append(f"| IC mean | {num(m.get('ic_mean'))} |")
        lines.append(f"| IC std | {num(m.get('ic_std'))} |")
        lines.append(f"| IC IR (annualized) | {num(m.get('ic_ir'), 2)} |")
        lines.append(f"| Rank IC mean | {num(m.get('rank_ic_mean'))} |")
        lines.append(f"| Rank IC std | {num(m.get('rank_ic_std'))} |")
        lines.append(f"| Rank IC IR (annualized) | {num(m.get('rank_ic_ir'), 2)} |")
        lines.append("")

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {OUT}")
print(f"  Factors: {len(factors)} | Trajectories: {len(traj_groups)}")
