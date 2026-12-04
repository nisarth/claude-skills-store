#!/usr/bin/env python3
"""Rebuild skills-catalog.json, category README indexes and the skills-router REFERENCE.md from disk.

Run after adding, importing or editing skills:
  python scripts/build_index.py
"""

import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
CATALOG = ROOT / "skills-catalog.json"
ROUTER_REF = SKILLS / "devtools" / "skills-router" / "REFERENCE.md"
MARKER = "<!-- skills-index:start -->"

CATEGORY_INFO = {
    "wordpress": "WordPress themes, plugins, blocks, WP-CLI, REST, WooCommerce, security, performance, plus the website build playbook",
    "wordpress-page-builders": "Elementor, Bricks, Divi, Oxygen, Breakdance, Gutenberg builds and migrations (most use the Respira WordPress MCP plugin)",
    "web-development": "Frontend design, UI/UX, React and Next.js, testing, accessibility, deployment",
    "ai-coding-workflow": "Agentic dev workflow: planning, TDD, debugging, code review, worktrees",
    "ai-automation": "n8n workflows, MCP servers, Claude API and automation",
    "ai-agents": "Agent orchestration, context engineering, multi-agent patterns, memory, evaluation",
    "research": "Deep web research, market and product research, literature reviews, dossiers, transcripts",
    "branding-design": "Logos, brand identity kits, brand guidelines, color palettes, themes, icons, banners",
    "images": "AI image generation and editing, infographics, optimization, GIFs",
    "video": "Remotion, FFmpeg, AI voice and video, video strategy and production pipeline",
}


def description(text: str) -> str:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        return ""
    lines = m.group(1).split("\n")
    for i, line in enumerate(lines):
        if line.startswith("description:"):
            val = line.split(":", 1)[1].strip()
            if val in ("|", ">", ">-", "|-", ""):
                parts = []
                for nxt in lines[i + 1:]:
                    if nxt[:1] in (" ", "\t"):
                        parts.append(nxt.strip())
                    else:
                        break
                val = " ".join(parts)
            return val.strip("'\"").replace("—", "-")
    return ""


def source_of(skill_dir: Path):
    s = skill_dir / "SOURCE.md"
    if not s.exists():
        return None, None
    t = s.read_text(encoding="utf-8")
    repo = re.search(r"github.com/([^/\s]+/[^/\s]+)/", t)
    lic = re.search(r"License: ([^\s(]+)", t)
    return (repo.group(1) if repo else None), (lic.group(1) if lic else None)


def main():
    old = json.loads(CATALOG.read_text(encoding="utf-8")) if CATALOG.exists() else {"skills": []}
    prev = {s["path"]: s for s in old.get("skills", [])}
    today = date.today().isoformat()
    entries = []
    for skill_md in sorted(SKILLS.glob("*/*/SKILL.md")):
        d = skill_md.parent
        path = skill_md.relative_to(ROOT).as_posix()
        p = prev.get(path, {})
        repo, lic = source_of(d)
        e = {
            "name": d.name,
            "category": d.parent.name,
            "path": path,
            "description": description(skill_md.read_text(encoding="utf-8"))[:300],
            "quality": p.get("quality", "community" if repo else "verified"),
            "addedDate": p.get("addedDate", today),
        }
        if repo:
            e.update(source=repo, sourceUrl=f"https://github.com/{repo}", license=lic or p.get("license", ""))
        entries.append(e)
    cat = {"version": old.get("version", "1.0.0"), "totalSkills": len(entries),
           "categories": len({e["category"] for e in entries}), "skills": entries}
    CATALOG.write_text(json.dumps(cat, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    by_cat = {}
    for e in entries:
        by_cat.setdefault(e["category"], []).append(e)
    for c, items in by_cat.items():
        rows = []
        for e in items:
            desc = e["description"].replace("|", "/")
            desc = desc[:157] + "..." if len(desc) > 160 else desc
            rows.append(f"| [{e['name']}]({e['name']}/SKILL.md) | {desc} | {e.get('source', 'store original')} |")
        table = "| Skill | What it does | Source |\n|---|---|---|\n" + "\n".join(rows) + "\n"
        readme = SKILLS / c / "README.md"
        if readme.exists() and c not in CATEGORY_INFO:
            body = readme.read_text(encoding="utf-8").split(MARKER)[0].rstrip()
            readme.write_text(f"{body}\n\n{MARKER}\n## Full Skill Index ({len(rows)})\n\n{table}", encoding="utf-8")
        else:
            title = c.replace("-", " ").title()
            readme.write_text(f"# {title} Skills\n\n{CATEGORY_INFO.get(c, '')}\n\n{len(rows)} skills.\n\n{MARKER}\n{table}",
                              encoding="utf-8")

    lines = ["# Skill Index", "", f"{len(entries)} skills. Format: `category/name`: description.", ""]
    for c in sorted(by_cat):
        lines += [f"## {c}", ""]
        for e in by_cat[c]:
            desc = e["description"]
            desc = desc[:217] + "..." if len(desc) > 220 else desc
            lines.append(f"- `{c}/{e['name']}`: {desc}")
        lines.append("")
    ROUTER_REF.write_text("\n".join(lines), encoding="utf-8")
    print(f"Indexed {len(entries)} skills in {len(by_cat)} categories")


if __name__ == "__main__":
    main()
