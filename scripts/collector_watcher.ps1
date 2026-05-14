# Collector watcher: refreshes RESULTS.md / factors_summary.csv / FACTOR_DOSSIER.md
# and per-trajectory trades CSVs every 60 s. Stop with Ctrl-C or by killing the process.

$ErrorActionPreference = "Continue"
$env:QLIB_DATA_DIR = "C:/Users/Micro/.qlib/qlib_data/us_data"
$env:CONDA_DEFAULT_ENV = "quantaalpha"
$env:PYTHONIOENCODING = "utf-8"

Set-Location "C:\Users\Micro\Github\Quanta2"

$python = "C:\Users\Micro\miniforge3\envs\quantaalpha\python.exe"
$logDir = "C:\Users\Micro\Github\Quanta2\data\results\watcher_logs"
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$logFile = "$logDir\watcher_$(Get-Date -Format yyyyMMdd_HHmmss).log"

$libPath = "C:\Users\Micro\Github\Quanta2\data\factorlib\all_factors_library.json"
$lastWrite = $null
$tick = 0

while ($true) {
    $tick++
    $stamp = (Get-Date).ToString("yyyy-MM-dd HH:mm:ss")

    # Skip if factor library has not changed since last refresh.
    $changed = $true
    if (Test-Path $libPath) {
        $mtime = (Get-Item $libPath).LastWriteTime
        if ($lastWrite -ne $null -and $mtime -le $lastWrite) { $changed = $false }
        $lastWrite = $mtime
    }

    if ($changed) {
        "[$stamp] tick $tick refreshing collectors" | Tee-Object -FilePath $logFile -Append
        & $python scripts\collect_results.py *>> $logFile
        & $python scripts\factor_dossier.py   *>> $logFile
        & $python scripts\extract_trades.py   *>> $logFile
        "[$stamp] tick $tick done"                  | Tee-Object -FilePath $logFile -Append
    } else {
        "[$stamp] tick $tick no lib change skip"    | Tee-Object -FilePath $logFile -Append
    }

    Start-Sleep -Seconds 60
}
