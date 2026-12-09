# Create (or prepare) a project folder: a starter CLAUDE.md, linked skills from this store,
# and a matching client folder in ops. Existing files are never overwritten.
# Usage: .\scripts\daily\new-project.ps1 -Path D:\projects\acme-site -Preset website [-Client "Acme Bakery"]
param(
    [Parameter(Mandatory = $true)][string]$Path,
    [ValidateSet("core", "daily", "website", "marketing", "ecommerce", "apps", "creative", "agents")]
    [string]$Preset = "core",
    [string]$Client = ""
)
. "$PSScriptRoot\_common.ps1"
$store = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
New-Item -ItemType Directory -Force -Path $Path | Out-Null
$name = Split-Path $Path -Leaf
$clientLine = if ($Client) { "Client: $Client (context in the ops folder: clients\$(ConvertTo-Slug $Client))" } else { "Client: TBD" }
Write-IfMissing (Join-Path $Path "CLAUDE.md") @"
# $name

$clientLine

## Project notes
- Goal: TBD
- Stack: TBD
- Deliverables go in: deliverables\

## Working agreements
- Follow the workspace rules in the parent CLAUDE.md.
- Start client work with the client-context skill; finish deliverables with quality-gate.
"@
New-Item -ItemType Directory -Force -Path (Join-Path $Path "deliverables") | Out-Null
& (Join-Path $store "scripts\use-skills.ps1") -Target $Path -Preset $Preset -Link
if ($Client) {
    $ops = Get-OpsHome
    if ($ops) { Push-Location $ops; & (Join-Path $PSScriptRoot "new-client.ps1") -Name $Client -ProjectFolder $Path; Pop-Location }
}
Write-Host "Project ready: $Path (preset: $Preset). Open it in Claude Code."
