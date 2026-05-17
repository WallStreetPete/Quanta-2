# Perpetual factor mining loop -- SEMIS UNIVERSE (10 names + SOXX benchmark).
#
# Differs from perpetual_mine.ps1 in three ways:
#   1. QUANTA_UNIVERSE=semis -> factors/runner.py picks conf_baseline_semis.yaml
#      and conf_combined_factors_semis.yaml (us_semis qlib tree, SOXX benchmark).
#   2. Directions are tailored for a small (10-name) universe: per-stock time-series
#      patterns, vol regimes, lead-lag between equipment vs chip names, SOXX-relative
#      rotation. Cross-sectional decile signals are skipped (no real deciles with 10).
#   3. Quality gate uses Long-Avg Sharpe (topk=3 long-only leg) instead of L/S decile
#      Sharpe -- L/S is degenerate with a tiny universe.
#
# Stop with Ctrl-C or by stopping the parent task.

$ErrorActionPreference = "Continue"
$env:QUANTA_UNIVERSE = "semis"
$env:FACTOR_LIBRARY_SUFFIX = "semis"
$env:QLIB_DATA_DIR = "C:/Users/Micro/.qlib/qlib_data/us_semis"
$env:CONDA_DEFAULT_ENV = "quantaalpha"
$env:FACTOR_CoSTEER_PYTHON_BIN = "C:/Users/Micro/miniforge3/envs/quantaalpha/python.exe"
$env:PYTHONIOENCODING = "utf-8"
$env:PATH = "C:\Users\Micro\miniforge3\envs\quantaalpha;C:\Users\Micro\miniforge3\envs\quantaalpha\Scripts;C:\Users\Micro\miniforge3\envs\quantaalpha\Library\bin;" + $env:PATH

Set-Location "C:\Users\Micro\Github\Quanta2"

$py = "C:\Users\Micro\miniforge3\envs\quantaalpha\Scripts\quantaalpha.exe"
$logDir = "C:\Users\Micro\Github\Quanta2\data\results\perpetual_logs_semis"
New-Item -ItemType Directory -Force -Path $logDir | Out-Null

# Directions tuned for a 10-name semis universe (NVDA, AMD, INTC, TSM, AVGO, QCOM,
# TXN, MU, AMAT, LRCX). SOXX is the benchmark. Cross-sectional decile signals are
# weak with only 10 names; these prompts emphasize per-stock TS patterns, regime
# conditioning, and intra-universe lead-lag instead.
$directions = @(
    "Semis universe (10 names) per-stock time-series momentum/reversion at multiple horizons (1d, 5d, 10d, 20d, 60d); avoid cross-sectional ranks (too few names); use stock-level z-scores against own history; test 2025-2026 OOS vs SOXX",
    "Semis universe volatility-regime conditional alphas: factors that switch behavior in high-vol vs low-vol regimes (regime = 20d realized vol percentile or VIX-proxy via SOXX); test 2025-2026 OOS vs SOXX",
    "Semis equipment-to-chipmaker lead-lag: do AMAT/LRCX (wafer equipment) lead NVDA/AMD/AVGO (chips) by N days? construct lagged-correlation factors and cross-stock signals using equipment-vs-chip relative momentum; test 2025-2026 OOS vs SOXX",
    "Semis relative-strength vs SOXX rotation: stocks whose 20d return materially deviates from SOXX; use residual momentum (each stock's beta-adjusted excess return vs SOXX) and the persistence of that residual; test 2025-2026 OOS vs SOXX",
    "Semis gap-and-go vs gap-and-reverse: overnight gap (open vs prior close) interacted with first-hour-style daily range; per-stock conditional reversal vs continuation; test 2025-2026 OOS vs SOXX",
    "Semis range-expansion / contraction patterns: NR4/NR7 narrow-range setups, inside/outside days, ATR expansion z-scores; use per-stock conditional reactions to volatility breakouts; test 2025-2026 OOS vs SOXX",
    "Semis volume-price divergence per stock: signed volume z-scores on up vs down days, OBV-style divergences vs price, volume entropy regimes; treat each name independently then aggregate; test 2025-2026 OOS vs SOXX",
    "Semis distance-from-extreme dynamics per stock: time since 52-week high decay, recovery-speed-from-drawdown, fraction-of-prior-range-recaptured, persistence of distance-from-high; test 2025-2026 OOS vs SOXX"
)

$libPath = "C:\Users\Micro\Github\Quanta2\data\factorlib\all_factors_library_semis.json"
# Gate: max Long-Avg Sharpe (topk=3 long leg) in this batch must exceed this threshold.
# Baseline produced Long-Avg Sharpe = 2.24; setting bar lower to allow exploration.
$threshold = 1.0
$regimeBrief = "REGIME CONTEXT: 10-stock semis universe (NVDA AMD INTC TSM AVGO QCOM TXN MU AMAT LRCX), benchmark SOXX. Test window 2025-01-01 to 2026-05-12 -- SOXX delivered +71% AAR with -40% max DD. Baseline 4-factor model (OPEN_RET/VOL_RATIO/RANGE_RET/CLOSE_RET) achieved long-leg Sharpe 2.24 and +7.2% excess return vs SOXX. PRIMARY GOAL: factors that improve the topk=3 long-leg's risk-adjusted excess return over SOXX. Cross-sectional rank signals are weak with only 10 names -- prefer per-stock time-series signals, regime-conditional alphas, and lead-lag relationships between named pairs."
$idx = 0
$round = 0

while ($true) {
    $round++
    $dir = $directions[$idx % $directions.Count]
    $tag = ($dir.Split(":")[0] -replace "[^a-zA-Z0-9]", "_").Substring(0, [Math]::Min(20, $dir.Length))
    $env:EXPERIMENT_ID = "semis_perp${round}_${tag}_$(Get-Date -Format yyyyMMdd_HHmmss)"
    $logFile = "$logDir\perp_${round}_${tag}.log"

    "============================================================" | Out-File -FilePath $logFile -Append
    "Round $round | Direction $($idx % $directions.Count + 1)/$($directions.Count) | $tag" | Out-File -FilePath $logFile -Append
    "Universe: semis (10 names + SOXX bench)" | Out-File -FilePath $logFile -Append
    "Started: $(Get-Date)" | Out-File -FilePath $logFile -Append
    "Direction: $dir" | Out-File -FilePath $logFile -Append
    "============================================================" | Out-File -FilePath $logFile -Append
    Write-Output "[perpetual-semis] Round $round | direction $($idx % $directions.Count + 1) | $tag"

    # Snapshot pre-run factor names to isolate this round's additions.
    $preNames = @{}
    if (Test-Path $libPath) {
        try {
            $lib = Get-Content $libPath -Raw | ConvertFrom-Json
            foreach ($p in $lib.factors.PSObject.Properties) { $preNames[$p.Name] = $true }
        } catch {}
    }

    $dirWithBrief = "$regimeBrief`n`nDIRECTION: $dir"
    & $py mine --direction $dirWithBrief --step_n 10 --config_path "configs/experiment.yaml" *>> $logFile

    # Score this round by Long-Avg Sharpe (long-leg topk=3, after cost vs SOXX).
    $postCount = 0
    $newLongSharpes = @()
    $newExcessIRs = @()
    if (Test-Path $libPath) {
        try {
            $lib = Get-Content $libPath -Raw | ConvertFrom-Json
            foreach ($p in $lib.factors.PSObject.Properties) {
                $postCount++
                if (-not $preNames.ContainsKey($p.Name)) {
                    $br = $p.Value.backtest_results
                    if ($br) {
                        $lSh = $br.'Long-Avg Ann Sharpe'
                        $ir  = $br.'excess_return_with_cost.information_ratio'
                        if ($lSh -ne $null) { $newLongSharpes += [double]$lSh }
                        if ($ir  -ne $null) { $newExcessIRs   += [double]$ir }
                    }
                }
            }
        } catch {
            "  [warn] could not read lib: $_" | Out-File -FilePath $logFile -Append
        }
    }

    $newFactors = $postCount - $preNames.Count
    if ($newLongSharpes.Count -gt 0) {
        $avgLongSh = ($newLongSharpes | Measure-Object -Average).Average
        $maxLongSh = ($newLongSharpes | Measure-Object -Maximum).Maximum
        $maxIR     = if ($newExcessIRs.Count) { ($newExcessIRs | Measure-Object -Maximum).Maximum } else { $null }
    } else {
        $avgLongSh = $null; $maxLongSh = $null; $maxIR = $null
    }

    $summary = "Round $round done | new factors: $newFactors | avg LongSh: $(if ($avgLongSh -ne $null) { '{0:N2}' -f $avgLongSh } else { 'n/a' }) | max LongSh: $(if ($maxLongSh -ne $null) { '{0:N2}' -f $maxLongSh } else { 'n/a' }) | max IR vs SOXX: $(if ($maxIR -ne $null) { '{0:N2}' -f $maxIR } else { 'n/a' })"
    Write-Output "[perpetual-semis] $summary"
    "Finished: $(Get-Date) | $summary" | Out-File -FilePath $logFile -Append

    if ($maxLongSh -eq $null -or $maxLongSh -lt $threshold) {
        $idx++
        Write-Output "[perpetual-semis] max LongSh below $threshold -> rotating direction"
    } else {
        Write-Output "[perpetual-semis] max LongSh >= $threshold -> KEEPING direction"
    }

    Start-Sleep -Seconds 5
}
