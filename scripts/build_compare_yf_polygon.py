"""Generate a self-contained HTML page to visually compare yfinance vs Massive/Polygon.

Reads:
  - data/yf_staging/{TICKER}.csv   (yfinance pipeline output)
  - data/massive_staging/{TICKER}.csv  (Massive/Polygon pipeline output)

Writes:
  - data/massive_staging/_COMPARE.html

Open the HTML file in any browser — no server needed.
Features:
  - Ticker dropdown
  - Overlaid close-price chart (yf vs polygon)
  - Daily close % difference chart
  - Summary stats per ticker (rows overlap, mean/max |%diff|, mean factor diff)
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parent.parent
YF_DIR = REPO / "data" / "yf_staging"
MV_DIR = REPO / "data" / "massive_staging"
OUT = MV_DIR / "_COMPARE.html"

TICKERS = ["NVDA", "AMD", "INTC", "TSM", "AVGO", "QCOM", "TXN", "MU", "AMAT", "LRCX", "SOXX"]


def load_csv(p: Path) -> pd.DataFrame | None:
    if not p.exists():
        return None
    df = pd.read_csv(p)
    df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d")
    for c in ("open", "close", "high", "low", "factor"):
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    return df.sort_values("date").reset_index(drop=True)


def build_payload(ticker: str) -> dict:
    yf = load_csv(YF_DIR / f"{ticker}.csv")
    mv = load_csv(MV_DIR / f"{ticker}.csv")

    payload: dict = {"ticker": ticker, "has_yf": yf is not None, "has_mv": mv is not None}

    if mv is not None:
        payload["mv_dates"] = mv["date"].tolist()
        payload["mv_close"] = mv["close"].round(4).tolist()
        payload["mv_factor"] = mv["factor"].round(6).tolist()
        payload["mv_range"] = [mv["date"].iloc[0], mv["date"].iloc[-1], int(len(mv))]
    if yf is not None:
        payload["yf_dates"] = yf["date"].tolist()
        payload["yf_close"] = yf["close"].round(4).tolist()
        payload["yf_factor"] = yf["factor"].round(6).tolist()
        payload["yf_range"] = [yf["date"].iloc[0], yf["date"].iloc[-1], int(len(yf))]

    if yf is not None and mv is not None:
        merged = yf.merge(mv, on="date", suffixes=("_yf", "_mv"))
        # % diff close (polygon as reference)
        merged["pct_diff"] = (merged["close_yf"] - merged["close_mv"]) / merged["close_mv"] * 100
        merged["factor_diff"] = merged["factor_yf"] - merged["factor_mv"]
        payload["cmp_dates"] = merged["date"].tolist()
        payload["cmp_pct"] = merged["pct_diff"].round(4).tolist()
        payload["cmp_yf_close"] = merged["close_yf"].round(4).tolist()
        payload["cmp_mv_close"] = merged["close_mv"].round(4).tolist()
        payload["cmp_yf_factor"] = merged["factor_yf"].round(6).tolist()
        payload["cmp_mv_factor"] = merged["factor_mv"].round(6).tolist()
        abs_pct = merged["pct_diff"].abs()
        payload["stats"] = {
            "overlap_rows": int(len(merged)),
            "mean_abs_pct_diff": float(abs_pct.mean()),
            "median_abs_pct_diff": float(abs_pct.median()),
            "max_abs_pct_diff": float(abs_pct.max()),
            "max_abs_pct_date": str(merged.loc[abs_pct.idxmax(), "date"]) if len(merged) else None,
            "mean_factor_diff": float(merged["factor_diff"].mean()),
            "max_abs_factor_diff": float(merged["factor_diff"].abs().max()),
        }
    return payload


def main() -> None:
    data = {t: build_payload(t) for t in TICKERS}
    data_json = json.dumps(data)

    html = HTML_TEMPLATE.replace("__DATA__", data_json).replace(
        "__TICKERS__", json.dumps(TICKERS)
    )
    OUT.write_text(html, encoding="utf-8")
    print(f"Wrote: {OUT}")
    print("Open in any browser to inspect.")
    # Summary
    print("\nPer-ticker summary:")
    for t in TICKERS:
        d = data[t]
        if "stats" in d:
            s = d["stats"]
            print(f"  {t:6s}  overlap={s['overlap_rows']:5d}  "
                  f"mean|%diff|={s['mean_abs_pct_diff']:.4f}%  "
                  f"max|%diff|={s['max_abs_pct_diff']:.4f}% on {s['max_abs_pct_date']}  "
                  f"max|fac diff|={s['max_abs_factor_diff']:.6f}")
        else:
            note = []
            if not d["has_yf"]: note.append("no yfinance")
            if not d["has_mv"]: note.append("no polygon")
            print(f"  {t:6s}  ({', '.join(note)})")


HTML_TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>yfinance vs Massive/Polygon — Semis</title>
<script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>
<style>
  :root { color-scheme: light dark; }
  body { font-family: -apple-system, Segoe UI, Roboto, sans-serif; margin: 24px; max-width: 1200px; }
  h1 { margin: 0 0 4px 0; font-size: 20px; }
  .sub { color: #666; font-size: 13px; margin-bottom: 16px; }
  .controls { display: flex; gap: 16px; align-items: center; margin-bottom: 12px; }
  select { font-size: 16px; padding: 6px 10px; }
  .stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px 24px;
           background: #f5f5f5; padding: 12px 16px; border-radius: 8px; margin-bottom: 16px;
           font-size: 13px; }
  .stats .label { color: #666; font-size: 11px; text-transform: uppercase; letter-spacing: 0.5px; }
  .stats .val { font-size: 15px; font-weight: 600; font-variant-numeric: tabular-nums; }
  .chart { margin-bottom: 18px; border: 1px solid #e5e5e5; border-radius: 8px; padding: 4px; }
  .missing { background: #fff4e0; padding: 12px 16px; border-radius: 8px; color: #8a5a00; margin-bottom: 16px; }
  @media (prefers-color-scheme: dark) {
    body { background: #111; color: #eee; }
    .stats { background: #1c1c1c; }
    .chart { border-color: #333; }
    .missing { background: #2b2010; color: #f0c060; }
  }
</style>
</head>
<body>
  <h1>yfinance vs Massive/Polygon — Semis universe</h1>
  <div class="sub">Compare close prices and dividend-factor on the overlap window. Polygon used as reference for % diff.</div>

  <div class="controls">
    <label for="ticker">Ticker:</label>
    <select id="ticker"></select>
  </div>

  <div id="stats" class="stats"></div>
  <div id="missing"></div>
  <div id="chart-overlay" class="chart"></div>
  <div id="chart-diff" class="chart"></div>
  <div id="chart-factor" class="chart"></div>

<script>
const DATA = __DATA__;
const TICKERS = __TICKERS__;

const sel = document.getElementById('ticker');
TICKERS.forEach(t => {
  const o = document.createElement('option'); o.value = t; o.textContent = t; sel.appendChild(o);
});

function fmt(n, d=4) {
  if (n === null || n === undefined || isNaN(n)) return '—';
  return Number(n).toLocaleString(undefined, { minimumFractionDigits: d, maximumFractionDigits: d });
}

function render(t) {
  const d = DATA[t];
  const stats = document.getElementById('stats');
  const missing = document.getElementById('missing');
  missing.innerHTML = '';
  stats.innerHTML = '';

  const lines = [];
  if (d.has_yf) lines.push(`yfinance: ${d.yf_range[0]} → ${d.yf_range[1]} (${d.yf_range[2]} rows)`);
  else lines.push('yfinance: <b>not available</b> for this ticker');
  if (d.has_mv) lines.push(`polygon : ${d.mv_range[0]} → ${d.mv_range[1]} (${d.mv_range[2]} rows)`);
  else lines.push('polygon : <b>not available</b> for this ticker');

  if (!d.stats) {
    missing.className = 'missing';
    missing.innerHTML = lines.join('<br/>') + '<br/><br/>No overlap to compare.';
    Plotly.purge('chart-overlay'); Plotly.purge('chart-diff'); Plotly.purge('chart-factor');

    if (d.has_mv) {
      Plotly.newPlot('chart-overlay', [{
        x: d.mv_dates, y: d.mv_close, name: 'polygon close', mode: 'lines', line: { color: '#1f77b4' }
      }], { title: `${t} — close (polygon only)`, height: 360, margin: { l: 50, r: 20, t: 40, b: 40 } }, { responsive: true });
    }
    return;
  }

  const s = d.stats;
  const fields = [
    ['Overlap rows', s.overlap_rows.toLocaleString()],
    ['Mean |% diff|', fmt(s.mean_abs_pct_diff, 4) + '%'],
    ['Median |% diff|', fmt(s.median_abs_pct_diff, 4) + '%'],
    ['Max |% diff|', fmt(s.max_abs_pct_diff, 4) + '% (' + s.max_abs_pct_date + ')'],
    ['yfinance window', d.yf_range[0] + ' → ' + d.yf_range[1] + ' (' + d.yf_range[2] + ')'],
    ['polygon window', d.mv_range[0] + ' → ' + d.mv_range[1] + ' (' + d.mv_range[2] + ')'],
    ['Mean factor diff', fmt(s.mean_factor_diff, 6)],
    ['Max |factor diff|', fmt(s.max_abs_factor_diff, 6)],
  ];
  fields.forEach(([k, v]) => {
    const cell = document.createElement('div');
    cell.innerHTML = `<div class="label">${k}</div><div class="val">${v}</div>`;
    stats.appendChild(cell);
  });

  Plotly.newPlot('chart-overlay', [
    { x: d.cmp_dates, y: d.cmp_yf_close, name: 'yfinance close', mode: 'lines', line: { color: '#ff7f0e', width: 1.5 } },
    { x: d.cmp_dates, y: d.cmp_mv_close, name: 'polygon close', mode: 'lines', line: { color: '#1f77b4', width: 1.5, dash: 'dot' } },
  ], {
    title: `${t} — close price overlay (overlap window only)`,
    height: 380, margin: { l: 50, r: 20, t: 40, b: 40 }, hovermode: 'x unified',
    yaxis: { title: 'close' }
  }, { responsive: true });

  Plotly.newPlot('chart-diff', [{
    x: d.cmp_dates, y: d.cmp_pct, name: '(yf - mv) / mv %', mode: 'lines', line: { color: '#d62728', width: 1 }
  }], {
    title: `${t} — daily close % difference (yfinance − polygon)`,
    height: 280, margin: { l: 50, r: 20, t: 40, b: 40 },
    yaxis: { title: '% diff', zeroline: true }, hovermode: 'x unified',
    shapes: [{ type: 'line', xref: 'paper', x0: 0, x1: 1, y0: 0, y1: 0, line: { color: '#888', width: 1, dash: 'dot' } }]
  }, { responsive: true });

  Plotly.newPlot('chart-factor', [
    { x: d.cmp_dates, y: d.cmp_yf_factor, name: 'yfinance factor', mode: 'lines', line: { color: '#ff7f0e', width: 1.5 } },
    { x: d.cmp_dates, y: d.cmp_mv_factor, name: 'polygon factor',  mode: 'lines', line: { color: '#1f77b4', width: 1.5, dash: 'dot' } },
  ], {
    title: `${t} — dividend back-adjustment factor (adj_close / close)`,
    height: 280, margin: { l: 50, r: 20, t: 40, b: 40 }, hovermode: 'x unified',
    yaxis: { title: 'factor' }
  }, { responsive: true });
}

sel.addEventListener('change', () => render(sel.value));
sel.value = TICKERS[0];
render(TICKERS[0]);
</script>
</body>
</html>
"""


if __name__ == "__main__":
    main()
