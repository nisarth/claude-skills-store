# Installation Guide

## Prerequisites

- [Claude Code](https://claude.ai/code) installed and configured
- Git installed on your system

## Method 1: Full Collection Install (Recommended)

Clone the repository and run the installer:

```bash
git clone https://github.com/anthropics/claude-skills-store.git
cd claude-skills-store

# Linux/macOS
chmod +x scripts/install.sh
./scripts/install.sh

# Windows (PowerShell)
powershell -ExecutionPolicy Bypass -File scripts/install.ps1
```

The installer creates symlinks from each skill into `~/.claude/commands/`, so you automatically get updates when you `git pull`.

## Method 2: Single Skill Install

Copy any individual skill to your Claude commands directory:

```bash
# Find the skill you want
ls skills/<category>/

# Copy it
cp skills/engineering/code-review/SKILL.md ~/.claude/commands/code-review.md

# On Windows
copy skills\engineering\code-review\SKILL.md %USERPROFILE%\.claude\commands\code-review.md
```

Then use it in Claude Code: `/code-review`

## Method 3: Install by Category

Install only the categories you need:

```bash
./scripts/install.sh --category engineering
./scripts/install.sh --category engineering --category data --category productivity
```

## Method 4: Git Submodule (Per-Project)

Add skills to a specific project:

```bash
cd your-project
git submodule add https://github.com/anthropics/claude-skills-store.git .claude/skills-store

# Symlink the skills you want
ln -s .claude/skills-store/skills/engineering/code-review/SKILL.md .claude/commands/code-review.md
```

## Updating

```bash
cd claude-skills-store
git pull origin main
# If using symlinks, skills update automatically
# If you copied files, re-run the installer or copy again
```

## Uninstalling

```bash
# Remove all installed skill symlinks
./scripts/install.sh --uninstall

# Or manually remove individual skills
rm ~/.claude/commands/<skill-name>.md
```

## Skill Locations

Claude Code looks for skills in these locations (in order):

1. `.claude/commands/` — Project-specific skills
2. `~/.claude/commands/` — Global user skills

Project-specific skills take precedence over global skills with the same name.
