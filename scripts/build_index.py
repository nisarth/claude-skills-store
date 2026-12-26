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
    "office-documents": "Word, Excel and PowerPoint files (python-docx, openpyxl, python-pptx), decks and file conversion",
    "agency-ops": "Daily client and business admin: proposals, SOWs, contracts, inbox, invoices, meetings, reports, SOPs, onboarding",
    "daily-commands": "Slash commands for the daily routine: /today, /inbox, /eod, /week, /client-report, /new-proposal",
    "my-business": "Skills that learn YOUR business: profile setup, brand voice, services and pricing, proposals, client reports, client context",
    "nonprofit": "Trusts, NGOs and community groups: donors, grants, impact reports, volunteers, meetings and events",
    "python-backend": "Python services, testing, databases, login and long-running jobs (FastAPI, PostgreSQL, Temporal)",
    "trading-software": "Building and checking market data, indicators and backtests. Software quality only, not investment advice",
    "local-seo": "Google Business Profile, map pack, citations, reviews, service-area and multi-location SEO, local ads and reporting",
    "humanize": "Make AI-made work read and look human: remove AI writing tells, keep real voice, avoid generic AI design and imagery",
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
            return val.strip("'\"").replace("\u2014", "-")
    return ""


# What a skill needs beyond Claude itself, detected from its SKILL.md text.
NEEDS_TOOLS = {
    "ffmpeg": r"\bffmpeg\b", "Node.js/npx": r"\bnpx\b", "Python": r"\bpython3? [\w./-]+\.py\b|\bpip install\b",
    "Docker": r"\bdocker(-compose| compose| run)\b", "WP-CLI": r"(?m)^\s*(\$ )?wp (core|plugin|theme|post|option|db|search-replace)\b",
    "Remotion": r"\bremotion\b", "Playwright": r"\bplaywright\b", "Blender": r"\bblender\b",
    "agent-browser CLI": r"\bagent-browser\b", "Wrangler": r"\bwrangler\b", "Firebase CLI": r"\bfirebase (deploy|init|emulators)\b",
    "Supabase CLI": r"\bsupabase (db|start|link|functions)\b", "Stripe CLI": r"\bstripe (listen|login|trigger)\b",
    "Shopify CLI": r"\bshopify (app|theme) \b", "Expo/EAS": r"\beas (build|update|submit)\b",
}
NEEDS_MCP = {
    "Respira WordPress MCP": r"\brespira_\w+|Respira", "n8n MCP": r"\bn8n-mcp\b|n8n MCP", "Stitch MCP": r"\bStitch MCP\b|stitch_\w+\(",
    "Cowork connectors (use local data instead)": r"\bCowork\b", "Chrome DevTools MCP": r"Chrome DevTools MCP", "Firecrawl": r"\bfirecrawl\b", "DataForSEO": r"\bDataForSEO\b",
}


def needs(text: str) -> list:
    found = [name for name, rx in NEEDS_TOOLS.items() if re.search(rx, text, re.IGNORECASE)]
    found += [name for name, rx in NEEDS_MCP.items() if re.search(rx, text)]
    keys = sorted(set(re.findall(r"\b([A-Z][A-Z0-9]+(?:_[A-Z0-9]+)*_(?:API_KEY|TOKEN|SECRET|KEY))\b", text)))
    keys = [k for k in keys if k not in ("YOUR_API_KEY", "API_KEY")][:4]
    if keys:
        found.append("API key: " + ", ".join(keys))
    return found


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
    manifest = json.loads((ROOT / "sources" / "manifest.json").read_text(encoding="utf-8"))
    tier_of = {}
    for src in manifest["sources"]:
        tier_of.setdefault(src["repo"], src.get("tier", "community"))
    today = date.today().isoformat()
    entries = []
    for skill_md in sorted(SKILLS.glob("*/*/SKILL.md")):
        d = skill_md.parent
        path = skill_md.relative_to(ROOT).as_posix()
        p = prev.get(path, {})
        repo, lic = source_of(d)
        text = skill_md.read_text(encoding="utf-8")
        e = {
            "name": d.name,
            "category": d.parent.name,
            "path": path,
            "description": description(text)[:300],
            "quality": tier_of.get(repo, "community") if repo else p.get("quality", "verified"),
            "addedDate": p.get("addedDate", today),
        }
        req = needs(text)
        if req:
            e["requires"] = req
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
            tag = f" [needs: {'; '.join(e['requires'])}]" if e.get("requires") else ""
            lines.append(f"- `{c}/{e['name']}`: {desc}{tag}")
        lines.append("")
    ROUTER_REF.write_text("\n".join(lines), encoding="utf-8")
    print(f"Indexed {len(entries)} skills in {len(by_cat)} categories")


if __name__ == "__main__":
    main()
