# Start the day: add today's section to ops\TODAY.md and carry over unchecked items from the
# most recent day. Then open Claude and type /today to plan.
# Usage: .\scripts\daily\start-day.ps1
. "$PSScriptRoot\_common.ps1"
$ops = Get-OpsHomeOrExit
$file = Join-Path $ops "TODAY.md"
$today = Get-Date -Format "yyyy-MM-dd"
$text = if (Test-Path $file) { Get-Content $file -Raw -Encoding utf8 } else { "# Today`n" }

if ($text -match "(?m)^## $today\s*$") { Write-Host "Today's section already exists in $file"; exit 0 }

# Find the latest day section and collect its unchecked items.
$carry = @()
$m = [regex]::Match($text, '(?ms)^## (\d{4}-\d{2}-\d{2})[ \t]*\r?$(.*?)(?=^## \d{4}-\d{2}-\d{2}|\z)')
if ($m.Success) {
    $carry = $m.Groups[2].Value -split "`n" | Where-Object { $_ -match "^\s*- \[ \] \S" } | ForEach-Object { $_.TrimEnd() }
}
$section = "## $today`n`n### Top 3`n- [ ] `n`n### Carried over`n" + (($carry | Select-Object -Unique) -join "`n") + "`n`n### Log`n`n"
$body = $text -replace "^# Today\s*", ""
Set-Content -Path $file -Value ("# Today`n`n" + $section + $body.TrimStart()) -Encoding utf8
Write-Host "Added $today to $file ($($carry.Count) items carried over). Next: open Claude and type /today"
