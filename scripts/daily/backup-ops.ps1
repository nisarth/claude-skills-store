# Zip the ops folder into ops\_backups\ops-<date>.zip (local only). Keeps all old backups.
# Usage: .\scripts\daily\backup-ops.ps1
. "$PSScriptRoot\_common.ps1"
$ops = Get-OpsHomeOrExit
$backups = Join-Path $ops "_backups"
New-Item -ItemType Directory -Force -Path $backups | Out-Null
$zip = Join-Path $backups ("ops-" + (Get-Date -Format "yyyy-MM-dd-HHmm") + ".zip")
$items = Get-ChildItem -Path $ops -Force | Where-Object { $_.Name -notin "_backups" }
Compress-Archive -Path $items.FullName -DestinationPath $zip -CompressionLevel Optimal
Write-Host "Backup written: $zip"
