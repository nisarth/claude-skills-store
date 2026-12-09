# Create a client folder in ops\clients with BRIEF, STATUS, TASKS, CONTACTS, DECISIONS, LINKS.
# Usage: .\scripts\daily\new-client.ps1 -Name "Acme Bakery" [-ProjectFolder D:\projects\acme-bakery]
param([Parameter(Mandatory = $true)][string]$Name, [string]$ProjectFolder = "")
. "$PSScriptRoot\_common.ps1"
$ops = Get-OpsHomeOrExit
$slug = ConvertTo-Slug $Name
$dir = Join-Path $ops "clients\$slug"
foreach ($d in "data", "REPORTS", "proposals") { New-Item -ItemType Directory -Force -Path (Join-Path $dir $d) | Out-Null }
$today = Get-Date -Format "yyyy-MM-dd"
Write-IfMissing (Join-Path $dir "BRIEF.md") "# ${Name}: brief`n`n- What they do: TBD`n- Goals: TBD`n- Audience: TBD`n- Services we provide: TBD`n- Brand notes: TBD`n- Key dates: start $today`n"
Write-IfMissing (Join-Path $dir "STATUS.md") "# ${Name}: status`n`n- Phase: onboarding`n- Health: green`n- Last done: client created $today`n- Next: fill BRIEF`n- Blockers: none`n"
Write-IfMissing (Join-Path $dir "TASKS.md") "# ${Name}: tasks`n`n- [ ] Complete BRIEF.md`n`n## Done`n"
Write-IfMissing (Join-Path $dir "CONTACTS.md") "# ${Name}: contacts (names and roles only, no passwords)`n`n- TBD`n"
Write-IfMissing (Join-Path $dir "DECISIONS.md") "# ${Name}: decisions`n`n- ${today}: client folder created`n"
$links = "# ${Name}: links`n`n- Project folder: " + $(if ($ProjectFolder) { $ProjectFolder } else { "TBD" }) + "`n- Website: TBD`n- Reports: $dir\REPORTS`n"
Write-IfMissing (Join-Path $dir "LINKS.md") $links
Write-Host "Client ready: $dir. In Claude, say: 'fill in the brief for $Name' or run /new-proposal $slug"
