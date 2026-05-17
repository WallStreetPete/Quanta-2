"""Run baseline qlib train/valid/test + portfolio backtest on the semis universe.

Uses quantaalpha/factors/factor_template/conf_semis.yaml which has:
  - region: us, provider_uri: ~/.qlib/qlib_data/us_semis
  - 4 baseline price/volume factors as features
  - LGBM model
  - train [2021-05-18, 2024-06-30] / valid [2024-07-01, 2024-12-31]
                                    / test  [2025-01-01, 2026-05-12]
  - TopkDropoutStrategy(topk=3, n_drop=1), SOXX benchmark

After completion, queries the mlflow recorder for the metrics and prints them.
"""
from __future__ import annotations

import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CONFIG = REPO / "quantaalpha" / "factors" / "factor_template" / "conf_baseline_semis.yaml"
EXP_NAME = "semis_baseline"


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    print(f"Config: {CONFIG}")
    print(f"Experiment name: {EXP_NAME}")
    print()

    # workflow() loads the YAML, calls qlib.init from qlib_init section, then
    # runs the task. Region/provider come straight from conf_semis.yaml.
    from qlib.cli.run import workflow

    workflow(str(CONFIG), experiment_name=EXP_NAME)

    # Pull metrics out of mlflow for a clean summary.
    print("\n" + "=" * 70)
    print("RESULTS SUMMARY")
    print("=" * 70)
    from qlib.workflow import R
    exp = R.get_exp(experiment_name=EXP_NAME)
    recs = exp.list_recorders()
    if not recs:
        print("No recorders found.")
        return
    # latest recorder
    latest_id = sorted(recs.keys())[-1]
    rec = recs[latest_id]
    metrics = rec.list_metrics()
    if not metrics:
        print("No metrics recorded.")
        return
    # Group for readability
    order_keys = [
        "IC", "ICIR", "Rank IC", "Rank ICIR",
        "Long-Avg Ret", "Long-Sharpe", "Short-Avg Ret", "Short-Sharpe",
        "Long-Short Ann Ret", "Long-Short Ann Sharpe",
        "excess_return_without_cost.annualized_return",
        "excess_return_without_cost.information_ratio",
        "excess_return_without_cost.max_drawdown",
        "excess_return_with_cost.annualized_return",
        "excess_return_with_cost.information_ratio",
        "excess_return_with_cost.max_drawdown",
    ]
    seen = set()
    for k in order_keys:
        if k in metrics:
            print(f"  {k:55s}  {metrics[k]:>12.6f}")
            seen.add(k)
    for k, v in metrics.items():
        if k in seen:
            continue
        try:
            print(f"  {k:55s}  {float(v):>12.6f}")
        except Exception:
            print(f"  {k:55s}  {v}")


if __name__ == "__main__":
    main()
