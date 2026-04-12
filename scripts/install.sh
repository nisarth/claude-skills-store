#!/usr/bin/env bash
set -euo pipefail

# Claude Skills Store Installer
# Creates symlinks from skills into ~/.claude/commands/

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"
SKILLS_DIR="$REPO_DIR/skills"
COMMANDS_DIR="${HOME}/.claude/commands"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Parse arguments
CATEGORIES=()
UNINSTALL=false
DRY_RUN=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --category)
            CATEGORIES+=("$2")
            shift 2
            ;;
        --uninstall)
            UNINSTALL=true
            shift
            ;;
        --dry-run)
            DRY_RUN=true
            shift
            ;;
        --help|-h)
            echo "Usage: install.sh [OPTIONS]"
            echo ""
            echo "Options:"
            echo "  --category NAME    Install only skills from this category (can be repeated)"
            echo "  --uninstall        Remove all installed skill symlinks"
            echo "  --dry-run          Show what would be done without doing it"
            echo "  --help, -h         Show this help message"
            exit 0
            ;;
        *)
            echo -e "${RED}Unknown option: $1${NC}"
            exit 1
            ;;
    esac
done

# Create commands directory if it doesn't exist
if [[ "$DRY_RUN" == false ]]; then
    mkdir -p "$COMMANDS_DIR"
fi

# Uninstall mode
if [[ "$UNINSTALL" == true ]]; then
    echo -e "${YELLOW}Uninstalling Claude Skills Store symlinks...${NC}"
    count=0
    for link in "$COMMANDS_DIR"/*.md; do
        if [[ -L "$link" ]] && [[ "$(readlink "$link")" == *"claude-skills-store"* || "$(readlink "$link")" == *"promptstore"* ]]; then
            if [[ "$DRY_RUN" == true ]]; then
                echo "  Would remove: $(basename "$link")"
            else
                rm "$link"
                echo -e "  ${RED}Removed:${NC} $(basename "$link")"
            fi
            ((count++))
        fi
    done
    echo -e "${GREEN}Uninstalled $count skills.${NC}"
    exit 0
fi

# Install mode
echo -e "${BLUE}Claude Skills Store Installer${NC}"
echo "================================"
echo ""

installed=0
skipped=0
errors=0

for category_dir in "$SKILLS_DIR"/*/; do
    category=$(basename "$category_dir")

    # Filter by selected categories if specified
    if [[ ${#CATEGORIES[@]} -gt 0 ]]; then
        match=false
        for c in "${CATEGORIES[@]}"; do
            if [[ "$c" == "$category" ]]; then
                match=true
                break
            fi
        done
        if [[ "$match" == false ]]; then
            continue
        fi
    fi

    for skill_dir in "$category_dir"*/; do
        skill_file="$skill_dir/SKILL.md"
        if [[ ! -f "$skill_file" ]]; then
            continue
        fi

        skill_name=$(basename "$skill_dir")
        target="$COMMANDS_DIR/${skill_name}.md"

        if [[ -e "$target" ]] && [[ ! -L "$target" ]]; then
            echo -e "  ${YELLOW}Skipped:${NC} $skill_name (file exists, not a symlink)"
            ((skipped++))
            continue
        fi

        if [[ "$DRY_RUN" == true ]]; then
            echo "  Would install: $category/$skill_name"
        else
            ln -sf "$skill_file" "$target" 2>/dev/null || {
                # Fallback to copy if symlinks not supported
                cp "$skill_file" "$target" 2>/dev/null || {
                    echo -e "  ${RED}Error:${NC} $skill_name"
                    ((errors++))
                    continue
                }
            }
            echo -e "  ${GREEN}Installed:${NC} $category/$skill_name"
        fi
        ((installed++))
    done
done

echo ""
echo "================================"
echo -e "${GREEN}Installed: $installed${NC} | ${YELLOW}Skipped: $skipped${NC} | ${RED}Errors: $errors${NC}"
echo ""
echo "Skills are now available as /slash-commands in Claude Code."
