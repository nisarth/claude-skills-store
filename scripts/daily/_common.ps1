# Shared helpers for the daily runner scripts. Dot-source it: . "$PSScriptRoot\_common.ps1"

function Get-OpsHome {
    # 1) OPS_HOME env var, 2) nearest ops\ folder in the current folder or a parent, 3) $null
    if ($env:OPS_HOME -and (Test-Path $env:OPS_HOME)) { return (Resolve-Path $env:OPS_HOME).Path }
    $dir = Get-Location
    while ($dir) {
        $candidate = Join-Path $dir "ops"
        if (Test-Path $candidate -PathType Container) { return (Resolve-Path $candidate).Path }
        $parent = Split-Path $dir -Parent
        if (-not $parent -or $parent -eq $dir) { break }
        $dir = $parent
    }
    return $null
}

function Get-OpsHomeOrExit {
    $ops = Get-OpsHome
    if (-not $ops) {
        Write-Host "No ops folder found. Run scripts\daily\init-ops.ps1 -Path <folder>\ops first, or set OPS_HOME." -ForegroundColor Yellow
        exit 1
    }
    return $ops
}

function ConvertTo-Slug([string]$Text) {
    $s = $Text.ToLower() -replace "[^a-z0-9]+", "-"
    return $s.Trim("-")
}

function Write-IfMissing([string]$Path, [string]$Content) {
    if (-not (Test-Path $Path)) {
        New-Item -ItemType Directory -Force -Path (Split-Path $Path -Parent) | Out-Null
        Set-Content -Path $Path -Value $Content -Encoding utf8
        Write-Host "  created $Path"
    }
}
