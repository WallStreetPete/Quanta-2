# Perpetual status monitor: every 5 min, snapshot the current state of mining
# (factor count, latest round, last RESULTS.md refresh, top 5 by Sharpe).

$ErrorActionPreference = "Continue"
Set-Location "C:\Users\Micro\Github\Quanta2"

$logDir = "C:\Users\Micro\Github\Quanta2\data\results\status_logs"
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$logFile = "$logDir\status_$(Get-Date -Format yyyyMMdd_HHmmss).log"

$libPath  = "C:\Users\Micro\Github\Quanta2\data\factorlib\all_factors_library.json"
$summCsv  = "C:\Users\Micro\Github\Quanta2\results\factors_summary.csv"
$mineDir  = "C:\Users\Micro\Github\Quanta2\data\results\perpetual_logs"

while ($true) {
    $stamp = (Get-Date).ToString("yyyy-MM-dd HH:mm:ss")
    "==================== $stamp ====================" | Tee-Object -FilePath $logFile -Append

    if (Test-Path $libPath) {
        try {
            $lib = Get-Content $libPath -Raw | ConvertFrom-Json
            $n = ($lib.factors.PSObject.Properties).Count
            "factor library: $n factors (last write $((Get-Item $libPath).LastWriteTime))" | Tee-Object -FilePath $logFile -Append
        } catch {
            "factor library: parse failed" | Tee-Object -FilePath $logFile -Append
        }
    }

    if (Test-Path $summCsv) {
        "factors_summary.csv last refreshed $((Get-Item $summCsv).LastWriteTime)" | Tee-Object -FilePath $logFile -Append
    }

    if (Test-Path $mineDir) {
        $latest = Get-ChildItem $mineDir -Filter perp_*.log | Sort-Object LastWriteTime -Descending | Select-Object -First 1
        if ($latest) {
            "current round log: $($latest.Name) (last write $($latest.LastWriteTime))" | Tee-Object -FilePath $logFile -Append
        }
    }

    # Top 5 factors by Sharpe (column may not always exist; tolerate)
    if (Test-Path $summCsv) {
        try {
            $rows = Import-Csv $summCsv
            $col = ($rows | Get-Member -Name *sharpe* -MemberType NoteProperty | Select-Object -First 1).Name
            if ($col) {
                "top 5 by ${col}:" | Tee-Object -FilePath $logFile -Append
                $rows | Where-Object { $_.$col -ne '' -and $_.$col -ne $null } |
                    Sort-Object { [double]$_.$col } -Descending |
                    Select-Object -First 5 name,$col |
                    Format-Table -AutoSize | Out-String | Tee-Object -FilePath $logFile -Append
            }
        } catch {
            "  (top-5 read failed: $_)" | Tee-Object -FilePath $logFile -Append
        }
    }

    Start-Sleep -Seconds 300
}
