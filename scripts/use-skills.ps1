# Give another project folder (or your user profile) access to skills from this store.
#
# Claude Code loads skills from <project>\.claude\skills\<name>\SKILL.md (project level)
# and %USERPROFILE%\.claude\skills\<name>\SKILL.md (all projects on this PC).
#
# Examples:
#   .\scripts\use-skills.ps1 -List
#   .\scripts\use-skills.ps1 -Target D:\projects\client-site -Preset core
#   .\scripts\use-skills.ps1 -Target D:\projects\client-site -Category wordpress,seo,images -Link
#   .\scripts\use-skills.ps1 -Target D:\projects\client-site -Skill logo-design,deep-web-research
#   .\scripts\use-skills.ps1 -User -Preset core -Link
#
# -Link creates directory junctions (no admin needed) so updates in this store show up
# everywhere instantly. Without -Link the skill folders are copied.
# Existing skill folders in the target are never overwritten or deleted; they are skipped.

param(
    [string]$Target,
    [switch]$User,
    [string[]]$Category = @(),
    [string[]]$Skill = @(),
    [ValidateSet("", "core", "daily", "website", "marketing", "ecommerce", "apps", "creative", "agents", "all")]
    [string]$Preset = "",
    [switch]$Link,
    [switch]$List,
    [switch]$DryRun
)

$RepoDir = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$SkillsDir = Join-Path $RepoDir "skills"

$Presets = @{
    "core"      = @{ Skill = @("skills-router", "website-build-playbook", "brand-identity-kit", "logo-design", "deep-web-research", "agent-team-orchestration", "digital-marketing-playbook", "video-production-pipeline", "image-asset-pipeline", "ecommerce-growth-playbook", "quality-gate", "human-touch", "daily-work-os", "office-files-playbook", "today", "inbox", "eod", "week", "client-report", "new-proposal", "business-profile-setup", "my-brand-voice", "my-services", "my-proposal", "my-client-report", "client-context", "humanizer", "stop-slop", "grill-me", "find-skills"); Category = @() }
    "daily"     = @{ Skill = @("skills-router", "quality-gate", "human-touch", "humanizer", "grill-me"); Category = @("daily-commands", "my-business", "agency-ops", "office-documents", "productivity") }
    "website"   = @{ Skill = @("skills-router", "brand-identity-kit", "logo-design", "image-asset-pipeline"); Category = @("wordpress", "web-development", "seo") }
    "marketing" = @{ Skill = @("skills-router", "deep-web-research"); Category = @("marketing", "seo", "local-seo", "writing", "brand-voice", "humanize") }
    "ecommerce" = @{ Skill = @("skills-router", "image-asset-pipeline", "digital-marketing-playbook"); Category = @("ecommerce") }
    "apps"      = @{ Skill = @("skills-router"); Category = @("web-development", "app-platforms", "mobile-apps", "ai-coding-workflow") }
    "creative"  = @{ Skill = @("skills-router"); Category = @("branding-design", "design", "images", "video", "humanize") }
    "agents"    = @{ Skill = @("skills-router", "deep-web-research"); Category = @("ai-agents", "ai-automation", "ai-coding-workflow", "research") }
    "all"       = @{ Skill = @(); Category = @(Get-ChildItem $SkillsDir -Directory | ForEach-Object Name) }
}

$all = Get-ChildItem -Path $SkillsDir -Directory | ForEach-Object {
    $cat = $_.Name
    Get-ChildItem -Path $_.FullName -Directory | Where-Object { Test-Path (Join-Path $_.FullName "SKILL.md") } |
        ForEach-Object { [pscustomobject]@{ Category = $cat; Name = $_.Name; Path = $_.FullName } }
}

if ($List) {
    $all | Group-Object Category | Sort-Object Name | ForEach-Object { "{0,-26} {1,4} skills" -f $_.Name, $_.Count }
    "`nTotal: $($all.Count) skills. Presets: core, daily, website, marketing, ecommerce, apps, creative, agents, all"
    exit 0
}

if ($User) { $Target = $env:USERPROFILE }
if (-not $Target) { Write-Error "Give -Target <project folder> or -User. Use -List to see categories."; exit 1 }
if (-not (Test-Path $Target)) { Write-Error "Target folder not found: $Target"; exit 1 }

# Split comma-joined values so both "-Category a,b" and "-Category a -Category b" work.
$Category = @($Category | ForEach-Object { $_ -split "," } | Where-Object { $_ })
$Skill = @($Skill | ForEach-Object { $_ -split "," } | Where-Object { $_ })
if ($Preset) { $Category += $Presets[$Preset].Category; $Skill += $Presets[$Preset].Skill }
if (-not $Category -and -not $Skill) { Write-Error "Choose -Preset, -Category or -Skill."; exit 1 }

$selected = $all | Where-Object { ($Category -contains $_.Category) -or ($Skill -contains $_.Name) } | Sort-Object Name -Unique
$unknown = $Skill | Where-Object { $all.Name -notcontains $_ }
if ($unknown) { Write-Warning "Unknown skill(s): $($unknown -join ', ')" }

$dest = Join-Path $Target ".claude\skills"
if (-not $DryRun) { New-Item -ItemType Directory -Force -Path $dest | Out-Null }

$added = 0; $skipped = 0
foreach ($s in $selected) {
    $to = Join-Path $dest $s.Name
    if (Test-Path $to) { $skipped++; continue }
    if ($DryRun) { "  would add $($s.Category)/$($s.Name)"; $added++; continue }
    if ($Link) { New-Item -ItemType Junction -Path $to -Target $s.Path | Out-Null }
    else { Copy-Item -Path $s.Path -Destination $to -Recurse }
    $added++
}
$mode = if ($DryRun) { "would be added" } elseif ($Link) { "linked" } else { "copied" }
"Done: $added skills $mode into $dest ($skipped already present, skipped)."
"Restart Claude Code in that folder (or start a new session) to load them."
