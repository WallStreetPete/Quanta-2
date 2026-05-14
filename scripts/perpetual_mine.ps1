# Perpetual factor mining loop.
# Runs `quantaalpha mine` repeatedly. After each batch, evaluates avg excess AAR
# from this batch's trajectories. If < 5%, rotate to a fresh direction.
# Otherwise keep the same direction (it's working).
# Stop with Ctrl-C or by stopping the parent task.

$ErrorActionPreference = "Continue"
$env:QLIB_DATA_DIR = "C:/Users/Micro/.qlib/qlib_data/us_data"
$env:CONDA_DEFAULT_ENV = "quantaalpha"
$env:FACTOR_CoSTEER_PYTHON_BIN = "C:/Users/Micro/miniforge3/envs/quantaalpha/python.exe"
$env:PYTHONIOENCODING = "utf-8"
$env:PATH = "C:\Users\Micro\miniforge3\envs\quantaalpha;C:\Users\Micro\miniforge3\envs\quantaalpha\Scripts;C:\Users\Micro\miniforge3\envs\quantaalpha\Library\bin;" + $env:PATH

Set-Location "C:\Users\Micro\Github\Quanta2"

$py = "C:\Users\Micro\miniforge3\envs\quantaalpha\Scripts\quantaalpha.exe"
$python = "C:\Users\Micro\miniforge3\envs\quantaalpha\python.exe"
$logDir = "C:\Users\Micro\Github\Quanta2\data\results\perpetual_logs"
New-Item -ItemType Directory -Force -Path $logDir | Out-Null

# Direction pool — themed exploration directions for Claude to mine within.
$directions = @(
    "US S&P 500 short-term reversal: build factors capturing 1-5 day mean reversion after extreme moves, using overnight gaps and intraday range patterns; test 2023-2026 OOS",
    "US S&P 500 idiosyncratic momentum: build factors capturing single-stock momentum vs sector/market beta, using residual returns and rolling z-scores; test 2023-2026 OOS",
    "US S&P 500 volume-price coupling: detect institutional accumulation/distribution via OBV-like flows, volume-weighted price impact, signed volume; test 2023-2026 OOS",
    "US S&P 500 volatility regime factors: realized vs expected vol, vol-of-vol, jump indicators (Bipower variation), trend-following on vol; test 2023-2026 OOS",
    "US S&P 500 cross-sectional rank dispersion: factors based on rank movement, breadth, leader-laggard dynamics within S&P; test 2023-2026 OOS",
    "US S&P 500 microstructure: open-to-close vs close-to-open returns, intraday range patterns, gap-and-fade signals; test 2023-2026 OOS",
    "US S&P 500 quality screens: low-volatility, drawdown recovery speed, max-drawdown z-scores, distance from 52-week high; test 2023-2026 OOS",
    "US S&P 500 acceleration factors: 2nd-order changes in price, volume, and volatility (momentum of momentum); test 2023-2026 OOS"
)

$libPath = "C:\Users\Micro\Github\Quanta2\data\factorlib\all_factors_library.json"
$threshold = 0.05  # 5% excess AAR minimum to keep a direction
$idx = 0
$round = 0

while ($true) {
    $round++
    $dir = $directions[$idx % $directions.Count]
    $tag = ($dir.Split(":")[0] -replace "[^a-zA-Z0-9]", "_").Substring(0, [Math]::Min(20, $dir.Length))
    $env:EXPERIMENT_ID = "perp${round}_${tag}_$(Get-Date -Format yyyyMMdd_HHmmss)"
    $logFile = "$logDir\perp_${round}_${tag}.log"

    "============================================================" | Out-File -FilePath $logFile -Append
    "Round $round | Direction $($idx % $directions.Count + 1)/$($directions.Count) | $tag" | Out-File -FilePath $logFile -Append
    "Started: $(Get-Date)" | Out-File -FilePath $logFile -Append
    "Direction: $dir" | Out-File -FilePath $logFile -Append
    "============================================================" | Out-File -FilePath $logFile -Append
    Write-Output "[perpetual] Round $round | direction $($idx % $directions.Count + 1) | $tag"

    # Capture pre-run factor count so we can isolate this round's saves
    $preCount = 0
    if (Test-Path $libPath) {
        try {
            $lib = Get-Content $libPath -Raw | ConvertFrom-Json
            $preCount = ($lib.factors.PSObject.Properties).Count
        } catch {}
    }

    # Run mining (blocking)
    & $py mine --direction $dir --step_n 10 --config_path "configs/experiment.yaml" *>> $logFile

    # Evaluate this round's avg excess AAR
    $postCount = 0
    $newAARs = @()
    if (Test-Path $libPath) {
        try {
            $lib = Get-Content $libPath -Raw | ConvertFrom-Json
            $facList = $lib.factors.PSObject.Properties | ForEach-Object { $_.Value }
            $postCount = $facList.Count
            # We can't pluck out THIS round's factors directly without timestamps, so
            # just look at factors with experiment_id matching ours.
            foreach ($f in $facList) {
                if ($f.metadata.experiment_id -eq $env:EXPERIMENT_ID) {
                    $br = $f.backtest_results
                    if ($br -and $br.'1day.excess_return_with_cost.annualized_return') {
                        $newAARs += [double]$br.'1day.excess_return_with_cost.annualized_return'
                    }
                }
            }
        } catch {
            "  [warn] could not read lib: $_" | Out-File -FilePath $logFile -Append
        }
    }

    $newFactors = $postCount - $preCount
    if ($newAARs.Count -gt 0) {
        $avgAAR = ($newAARs | Measure-Object -Average).Average
        $maxAAR = ($newAARs | Measure-Object -Maximum).Maximum
    } else {
        $avgAAR = $null; $maxAAR = $null
    }

    $summary = "Round $round done | new factors: $newFactors | avg excess AAR: $(if ($avgAAR -ne $null) { '{0:P2}' -f $avgAAR } else { 'n/a' }) | max: $(if ($maxAAR -ne $null) { '{0:P2}' -f $maxAAR } else { 'n/a' })"
    Write-Output "[perpetual] $summary"
    "Finished: $(Get-Date) | $summary" | Out-File -FilePath $logFile -Append

    # Rotate direction if average performance below threshold
    if ($avgAAR -eq $null -or $avgAAR -lt $threshold) {
        $idx++
        Write-Output "[perpetual] avg AAR below $threshold -> rotating to next direction"
    } else {
        Write-Output "[perpetual] avg AAR >= $threshold -> KEEPING same direction (it's working)"
    }

    Start-Sleep -Seconds 5
}
