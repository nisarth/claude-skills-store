# Claude Skills Store Installer (Windows PowerShell)
# Creates symlinks or copies skills into ~/.claude/commands/

param(
    [string[]]$Category = @(),
    [switch]$Uninstall,
    [switch]$DryRun,
    [switch]$Help
)

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoDir = Split-Path -Parent $ScriptDir
$SkillsDir = Join-Path $RepoDir "skills"
$CommandsDir = Join-Path $env:USERPROFILE ".claude\commands"

if ($Help) {
    Write-Host "Usage: install.ps1 [OPTIONS]"
    Write-Host ""
    Write-Host "Options:"
    Write-Host "  -Category NAME    Install only skills from this category (can be repeated)"
    Write-Host "  -Uninstall        Remove all installed skill files"
    Write-Host "  -DryRun           Show what would be done without doing it"
    Write-Host "  -Help             Show this help message"
    exit 0
}

# Create commands directory
if (-not $DryRun) {
    New-Item -ItemType Directory -Force -Path $CommandsDir | Out-Null
}

# Uninstall mode
if ($Uninstall) {
    Write-Host "Uninstalling Claude Skills Store..." -ForegroundColor Yellow
    $count = 0
    Get-ChildItem -Path $CommandsDir -Filter "*.md" | ForEach-Object {
        if ($DryRun) {
            Write-Host "  Would remove: $($_.Name)"
        } else {
            Remove-Item $_.FullName -Force
            Write-Host "  Removed: $($_.Name)" -ForegroundColor Red
        }
        $count++
    }
    Write-Host "Uninstalled $count skills." -ForegroundColor Green
    exit 0
}

# Install mode
Write-Host "Claude Skills Store Installer" -ForegroundColor Blue
Write-Host "================================"
Write-Host ""

$installed = 0
$skipped = 0
$errors = 0

Get-ChildItem -Path $SkillsDir -Directory | ForEach-Object {
    $categoryName = $_.Name

    # Filter by category if specified
    if ($Category.Count -gt 0 -and $categoryName -notin $Category) {
        return
    }

    Get-ChildItem -Path $_.FullName -Directory | ForEach-Object {
        $skillName = $_.Name
        $skillFile = Join-Path $_.FullName "SKILL.md"

        if (-not (Test-Path $skillFile)) {
            return
        }

        $target = Join-Path $CommandsDir "$skillName.md"

        if (Test-Path $target) {
            Write-Host "  Skipped: $skillName (already exists)" -ForegroundColor Yellow
            $skipped++
            return
        }

        if ($DryRun) {
            Write-Host "  Would install: $categoryName/$skillName"
        } else {
            try {
                Copy-Item $skillFile $target -Force
                Write-Host "  Installed: $categoryName/$skillName" -ForegroundColor Green
            } catch {
                Write-Host "  Error: $skillName" -ForegroundColor Red
                $errors++
                return
            }
        }
        $installed++
    }
}

Write-Host ""
Write-Host "================================"
Write-Host "Installed: $installed | Skipped: $skipped | Errors: $errors"
Write-Host ""
Write-Host "Skills are now available as /slash-commands in Claude Code."
