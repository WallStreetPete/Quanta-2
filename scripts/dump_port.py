"""Dump structure of report_normal_1day.pkl."""
from pathlib import Path
import pickle

import pandas as pd

paths = list(Path("C:/Users/Micro/Github/Quanta2/git_ignore_folder/RD-Agent_workspace").glob("*/mlruns/*/*/artifacts/portfolio_analysis/report_normal_1day.pkl"))
print(f"Found {len(paths)} report_normal_1day.pkl files")
for p in paths:
    print(f"\n=== {p.parent.parent.parent.name[:12]} ===")
    with open(p, "rb") as f:
        obj = pickle.load(f)
    print(f"  type: {type(obj).__name__}")
    if isinstance(obj, pd.DataFrame):
        print(f"  shape: {obj.shape}")
        print(f"  columns: {list(obj.columns)}")
        print(f"  index: {obj.index[:3].tolist()} ... {obj.index[-3:].tolist()}")
        print(f"  head:\n{obj.head()}")
    elif isinstance(obj, dict):
        print(f"  keys: {list(obj.keys())}")
        for k, v in obj.items():
            print(f"    {k}: type={type(v).__name__}")
