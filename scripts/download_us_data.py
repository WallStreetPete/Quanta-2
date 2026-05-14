"""Download Qlib US (S&P 500 universe, daily) data into ~/.qlib/qlib_data/us_data."""
from pathlib import Path
from qlib.tests.data import GetData

target = Path.home() / ".qlib" / "qlib_data" / "us_data"
target.mkdir(parents=True, exist_ok=True)
GetData().qlib_data(
    target_dir=str(target),
    region="us",
    interval="1d",
    exists_skip=True,
)
print(f"Done. Data at: {target}")
