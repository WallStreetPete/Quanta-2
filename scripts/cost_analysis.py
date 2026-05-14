"""Compute return/cost breakdown from the most recent port report."""
from pathlib import Path
import pickle
import math
import pandas as pd

paths = sorted(
    Path("C:/Users/Micro/Github/Quanta2/git_ignore_folder/RD-Agent_workspace").glob(
        "*/mlruns/*/*/artifacts/portfolio_analysis/report_normal_1day.pkl"
    ),
    key=lambda p: p.stat().st_mtime,
)
print(f"Inspecting {len(paths)} port reports (newest last)\n")

for p in paths:
    with open(p, "rb") as f:
        df = pickle.load(f)
    ret = df["return"]              # daily strategy return (already net of cost? or gross?)
    bench = df["bench"]             # daily benchmark return
    cost = df["cost"]               # daily transaction cost (positive drag)
    turnover = df["turnover"]       # daily turnover
    n = len(ret)
    yrs = n / 252

    def annualize(s):
        cum = (1 + s).prod()
        return cum ** (1/yrs) - 1

    def sharpe(s):
        return s.mean() / s.std() * math.sqrt(252) if s.std() > 0 else 0

    strat_aar = annualize(ret)
    bench_aar = annualize(bench)
    gross_strat = ret + cost                 # add cost back to get gross strategy return
    gross_aar = annualize(gross_strat)
    excess_with_cost = ret - bench
    excess_no_cost = gross_strat - bench
    cost_drag_annual = (1 + cost.sum()) ** (1/yrs) - 1  # rough cumulative cost annualized

    print(f"=== {p.parent.parent.parent.name[:12]}  ({n} days, {yrs:.2f}y) ===")
    print(f"  Strategy gross AAR (no cost):  {gross_aar:7.2%}")
    print(f"  Strategy net AAR   (after cost): {strat_aar:7.2%}")
    print(f"  Benchmark AAR:                 {bench_aar:7.2%}")
    print(f"  Excess (no cost):              {annualize(excess_no_cost):7.2%}")
    print(f"  Excess (with cost):            {annualize(excess_with_cost):7.2%}")
    print(f"  Sharpe (net strategy):         {sharpe(ret):.2f}")
    print(f"  Sharpe (excess net):           {sharpe(excess_with_cost):.2f}")
    print(f"  Total cumulative cost:         {cost.sum():.4f}  ({cost.sum()/yrs*100:.2f}% / year)")
    print(f"  Avg daily turnover:            {turnover.mean():.4f}  ({turnover.mean()*252*100:.0f}% annualized)")
    print(f"  Avg daily cost (bps):          {cost.mean()*10000:.2f} bps")
    print()
