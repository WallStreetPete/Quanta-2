"""Inspect structure of positions_normal_1day.pkl."""
from pathlib import Path
import pickle
import pandas as pd

paths = sorted(
    Path("C:/Users/Micro/Github/Quanta2/git_ignore_folder/RD-Agent_workspace").glob(
        "*/mlruns/*/*/artifacts/portfolio_analysis/positions_normal_1day.pkl"
    ),
    key=lambda p: p.stat().st_mtime,
)
print(f"Found {len(paths)} positions files. Inspecting newest.\n")

if not paths:
    raise SystemExit(0)

p = paths[-1]
print(f"Path: {p}")
with open(p, "rb") as f:
    obj = pickle.load(f)

print(f"\nType: {type(obj).__name__}")
if isinstance(obj, dict):
    print(f"Keys: {list(obj.keys())[:5]}{'... (total ' + str(len(obj)) + ')' if len(obj) > 5 else ''}")
    k0 = list(obj.keys())[0]
    print(f"\nSample entry [{k0}]:")
    v0 = obj[k0]
    print(f"  type: {type(v0).__name__}")
    if hasattr(v0, "position"):
        print(f"  v0.position type: {type(v0.position).__name__}")
        if isinstance(v0.position, dict):
            items = list(v0.position.items())[:5]
            for k, v in items:
                print(f"    {k}: {v}")
elif isinstance(obj, pd.DataFrame):
    print(f"Shape: {obj.shape}")
    print(f"Columns: {list(obj.columns)[:20]}")
    print(obj.head())
else:
    print(f"Raw: {obj}")
