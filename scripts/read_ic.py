"""Read IC and Rank IC from the most recent qrun mlruns artifacts."""
from pathlib import Path
import pickle
import numpy as np
import pandas as pd

ROOT = Path("C:/Users/Micro/Github/Quanta2/git_ignore_folder/RD-Agent_workspace")
candidates = sorted(ROOT.glob("*/mlruns/*/*/artifacts/sig_analysis/ic.pkl"), key=lambda p: p.stat().st_mtime)
if not candidates:
    print("No ic.pkl found")
    raise SystemExit(1)

ic_path = candidates[-1]
ric_path = ic_path.parent / "ric.pkl"
print(f"Latest: {ic_path}")
print(f"        {ric_path}")

with open(ic_path, "rb") as f:
    ic = pickle.load(f)
with open(ric_path, "rb") as f:
    ric = pickle.load(f)

def summarize(name, series):
    s = pd.Series(series) if not isinstance(series, pd.Series) else series
    print(f"\n== {name} ==")
    print(f"  N days:      {len(s)}")
    print(f"  Mean:        {s.mean():.4f}")
    print(f"  Median:      {s.median():.4f}")
    print(f"  Std:         {s.std():.4f}")
    print(f"  IC/Rank IR:  {s.mean()/s.std()*np.sqrt(252):.4f}  (annualized info ratio)")
    print(f"  Range:       [{s.min():.4f}, {s.max():.4f}]")
    print(f"  First 5: {s.head().to_dict()}")
    print(f"  Last 5:  {s.tail().to_dict()}")

summarize("IC", ic)
summarize("Rank IC", ric)
