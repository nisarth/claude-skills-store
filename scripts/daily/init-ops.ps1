# Create the ops folder (profile, clients, templates, inbox, daily files). Safe to re-run:
# existing files are never overwritten.
# Usage: .\scripts\daily\init-ops.ps1 -Path D:\projects\ops
param([Parameter(Mandatory = $true)][string]$Path)
. "$PSScriptRoot\_common.ps1"

foreach ($d in "profile\samples", "clients", "templates", "inbox\drafts", "inbox\done", "_backups", "_archive") {
    New-Item -ItemType Directory -Force -Path (Join-Path $Path $d) | Out-Null
}
$today = Get-Date -Format "yyyy-MM-dd"
Write-IfMissing (Join-Path $Path "README.md") @"
# ops

Your local operating folder. Claude's daily commands (/today, /inbox, /eod, /week, /client-report, /new-proposal)
and the my-* skills read and write here. Nothing here is pushed to GitHub.

- profile/   how your business works (run the business-profile-setup skill to fill it)
- clients/   one folder per client (create with scripts\daily\new-client.ps1 or the client-context skill)
- templates/ your .docx / .pptx / .xlsx templates (proposal.docx, report.docx, report.pptx)
- inbox/     paste or export emails here for /inbox; drafts/ and done/ are managed for you
- TODAY.md, WEEK.md, TASKS.md   your daily plan, weekly goals, general tasks
"@
Write-IfMissing (Join-Path $Path "TODAY.md") "# Today`n`n## $today`n`n### Top 3`n- [ ] `n`n### Log`n"
Write-IfMissing (Join-Path $Path "WEEK.md") "# Week`n`n## Week of $today`n`n### Goals`n- `n"
Write-IfMissing (Join-Path $Path "TASKS.md") "# Tasks (not client-specific)`n`n- [ ] `n"
foreach ($f in "business", "brand-voice", "services", "pricing", "report-format", "proposal-format") {
    Write-IfMissing (Join-Path $Path "profile\$f.md") "# $f`n`nTBD: fill in with the business-profile-setup skill.`n"
}
Write-Host "ops folder ready at $Path"
