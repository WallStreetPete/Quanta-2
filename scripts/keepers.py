"""Rank factors by realistic 'should we keep this' criteria.

Filters:
  - Has OOS port metrics (excludes broken/incomplete runs)
  - Excess AAR > 0 (beats benchmark net of cost)
  - Excess IR > 0.3 (statistical confidence)
  - Rank IC > 0 (cross-sectional signal)
"""
from pathlib import Path
import csv
import math
from collections import defaultdict

REPO = Path("C:/Users/Micro/Github/Quanta2")
SUMMARY = REPO / "results" / "factors_summary.csv"

rows = []
with open(SUMMARY, encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

# Tag each factor with which test regime its qrun ran in.
# Heuristic: factors created before 2026-05-13T18:11 used the 2019-2020 test window;
# factors created after used the 2023-2026 test window.
CUTOVER_TS = "2026-05-13T18:11:00"
for r in rows:
    r["test_regime"] = "2023-2026" if (r.get("created_at") or "") >= CUTOVER_TS else "2019-2020"

def f(x):
    try:
        return float(x)
    except (ValueError, TypeError):
        return None

print(f"Total factor records: {len(rows)}\n")

# Buckets
with_port = [r for r in rows if f(r["port_excess_aar"]) is not None]
print(f"With OOS port metrics: {len(with_port)}")

positive_excess = [r for r in with_port if (f(r["port_excess_aar"]) or 0) > 0]
print(f"  Beat benchmark (excess AAR > 0): {len(positive_excess)}")

strong = [
    r for r in with_port
    if (f(r["port_excess_aar"]) or 0) > 0
    and (f(r["port_excess_sharpe"]) or 0) > 0.3
    and (f(r["rank_ic_mean"]) or 0) > 0
]
print(f"  Strong keepers (excess AAR > 0 AND Sharpe > 0.3 AND Rank IC > 0): {len(strong)}\n")

# Dedup by trajectory (factors in same trajectory have same metrics)
seen_traj = set()
unique_strong = []
for r in sorted(strong, key=lambda x: -(f(x["port_excess_sharpe"]) or -9)):
    tid = r.get("trajectory_id")
    if tid not in seen_traj:
        seen_traj.add(tid)
        unique_strong.append(r)

print(f"## Keepers (deduped by trajectory):  {len(unique_strong)} unique trajectories\n")
print(f"{'Factor name':<40} {'Excess AAR':>11} {'Sharpe':>8} {'MDD':>8} {'Rank IC':>9} {'IC IR':>7}")
print("-" * 95)
for r in unique_strong:
    name = (r["factor_name"] or "—")[:38]
    aar = f(r["port_excess_aar"]) or 0
    sh = f(r["port_excess_sharpe"]) or 0
    mdd = f(r["port_excess_mdd"]) or 0
    ric = f(r["rank_ic_mean"]) or 0
    ir = f(r["rank_ic_ir"]) or 0
    print(f"{name:<40} {aar*100:>10.2f}% {sh:>8.2f} {mdd*100:>7.1f}% {ric:>9.4f} {ir:>7.2f}")

# Also: top 5 by Sharpe regardless of sign for context
print(f"\n## Top 5 by Sharpe (any sign, deduped trajectory):")
top5_traj = set()
for r in sorted(with_port, key=lambda x: -(f(x["port_excess_sharpe"]) or -9)):
    tid = r.get("trajectory_id")
    if tid in top5_traj:
        continue
    top5_traj.add(tid)
    if len(top5_traj) > 5:
        break
    name = (r["factor_name"] or "—")[:38]
    aar = f(r["port_excess_aar"]) or 0
    sh = f(r["port_excess_sharpe"]) or 0
    print(f"  {name:<40} AAR={aar*100:+.2f}%  Sharpe={sh:+.2f}")

print(f"\n## Bottom 5 by Sharpe (just for laughs):")
bot5_traj = set()
for r in sorted(with_port, key=lambda x: (f(x["port_excess_sharpe"]) or 9)):
    tid = r.get("trajectory_id")
    if tid in bot5_traj:
        continue
    bot5_traj.add(tid)
    if len(bot5_traj) > 5:
        break
    name = (r["factor_name"] or "—")[:38]
    aar = f(r["port_excess_aar"]) or 0
    sh = f(r["port_excess_sharpe"]) or 0
    print(f"  {name:<40} AAR={aar*100:+.2f}%  Sharpe={sh:+.2f}")
