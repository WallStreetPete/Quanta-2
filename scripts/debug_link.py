"""Debug the IC↔factor time linker."""
from datetime import datetime
import pandas as pd
from pathlib import Path

REPO = Path("C:/Users/Micro/Github/Quanta2")

# Factor library timestamps
import json
lib = json.loads((REPO / "data/factorlib/all_factors_library.json").read_text())
print("=== Factors ===")
for fid, f in lib["factors"].items():
    created = f["metadata"]["created_at"]
    ts = pd.Timestamp(created).timestamp()
    print(f"  {f['factor_name']:42}  created={created}  ts={ts:.0f}")

# qrun ic.pkl mtimes
print("\n=== qrun runs (sig_analysis/ic.pkl mtimes) ===")
base = REPO / "git_ignore_folder/RD-Agent_workspace"
for ic in base.glob("*/mlruns/*/*/artifacts/sig_analysis/ic.pkl"):
    ws = ic.parents[5].name
    runid = ic.parents[1].name
    mtime = ic.stat().st_mtime
    print(f"  {ws[:12]} / {runid[:12]}  mtime={mtime:.0f}  ({datetime.fromtimestamp(mtime).isoformat()})")
