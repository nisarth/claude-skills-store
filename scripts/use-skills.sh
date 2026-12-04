#!/usr/bin/env bash
# Give another project folder (or your home folder) access to skills from this store.
# Usage:
#   scripts/use-skills.sh --list
#   scripts/use-skills.sh --target ~/code/site --category wordpress,seo [--link]
#   scripts/use-skills.sh --target ~/code/site --skill logo-design,deep-web-research
#   scripts/use-skills.sh --user --category ai-agents --link
# --link makes symlinks (updates flow from this store); default is copy.
# Existing skill folders in the target are never overwritten or deleted.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"; SKILLS="$REPO/skills"
TARGET=""; CATS=""; NAMES=""; LINK=0
while [ $# -gt 0 ]; do
  case "$1" in
    --target) TARGET="$2"; shift 2;;
    --user) TARGET="$HOME"; shift;;
    --category) CATS="$2"; shift 2;;
    --skill) NAMES="$2"; shift 2;;
    --link) LINK=1; shift;;
    --list) for c in "$SKILLS"/*/; do printf "%-26s %4s skills\n" "$(basename "$c")" "$(ls -d "$c"*/ 2>/dev/null | wc -l)"; done; exit 0;;
    *) echo "unknown option $1"; exit 1;;
  esac
done
[ -n "$TARGET" ] || { echo "Give --target DIR or --user"; exit 1; }
DEST="$TARGET/.claude/skills"; mkdir -p "$DEST"; added=0; skipped=0
for d in "$SKILLS"/*/*/; do
  [ -f "$d/SKILL.md" ] || continue
  name="$(basename "$d")"; cat="$(basename "$(dirname "$d")")"
  case ",$CATS," in *",$cat,"*) ;; *) case ",$NAMES," in *",$name,"*) ;; *) continue;; esac;; esac
  if [ -e "$DEST/$name" ]; then skipped=$((skipped+1)); continue; fi
  if [ $LINK = 1 ]; then ln -s "${d%/}" "$DEST/$name"; else cp -R "${d%/}" "$DEST/$name"; fi
  added=$((added+1))
done
echo "Done: $added skills added to $DEST ($skipped already present, skipped)."
