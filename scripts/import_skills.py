#!/usr/bin/env python3
"""Import upstream skills listed in sources/manifest.json into skills/<category>/.

Usage:
  python scripts/import_skills.py            # import from local clones in .sources/
  python scripts/import_skills.py --clone    # git clone any missing source repos first
  python scripts/import_skills.py --dry-run  # show what would be imported
  python scripts/import_skills.py --new-only # add new skills only, do not overwrite existing ones

What it does for every imported skill:
  * copies the whole skill folder (SKILL.md, references, scripts, templates)
  * renames the skill (folder and frontmatter `name:`) with -<source id> if the name is taken
  * replaces em dashes with plain hyphens (workspace writing rule)
  * writes SOURCE.md (repo, path, commit, license) and LICENSE.txt from the upstream repo
  * refreshes skills-catalog.json and the README.md of each touched category

Imported files are only copied, never executed. Nothing is deleted: re-running overwrites
the same folders in place.
"""

import argparse
import fnmatch
import json
import re
import shutil
import subprocess
import sys
from datetime import date
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
SOURCES_DIR = ROOT / ".sources"
MANIFEST = ROOT / "sources" / "manifest.json"
CATALOG = ROOT / "skills-catalog.json"

_BASE_IGNORE = shutil.ignore_patterns(".git", ".github", "node_modules", "__pycache__", "*.zip", ".DS_Store")


def IGNORE(directory, names):
    """Skip VCS/build folders and oversized upstream binaries while copying."""
    skipped = set(_BASE_IGNORE(directory, names))
    for n in names:
        f = Path(directory) / n
        if f.is_file() and f.stat().st_size > MAX_FILE:
            skipped.add(n)
    return skipped
TEXT_EXT = {".md", ".txt", ".py", ".sh", ".js", ".mjs", ".ts", ".json", ".php", ".yml", ".yaml",
            ".html", ".css", ".neon", ".dist", ".ini", ".toml", ".xml", ".svg", ".tsx", ".jsx", ""}
MAX_FILE = 5 * 1024 * 1024
EM = "\u2014"

CATEGORY_INFO = {
    "wordpress": "WordPress themes, plugins, blocks, WP-CLI, REST, WooCommerce, security, performance",
    "wordpress-page-builders": "Elementor, Bricks, Divi, Oxygen, Breakdance, Gutenberg builds and migrations (Respira MCP based)",
    "web-development": "Frontend design, React and Next.js, testing, accessibility, deployment",
    "ai-coding-workflow": "Agentic dev workflow: planning, TDD, debugging, code review, worktrees",
    "ai-automation": "n8n workflows, MCP servers, Claude API and agent automation",
    "branding-design": "Brand guidelines, logos, color palettes, themes, icons, visual art",
    "images": "AI image generation, editing, optimization, GIFs",
    "video": "Remotion, FFmpeg, AI voice and video generation, video strategy",
    "research": "Deep web research, market and product research, literature reviews, dossiers",
    "ai-agents": "Context engineering, multi-agent patterns, memory, evaluation, agent launch",
    "ecommerce": "Shopify, Etsy, eBay, Amazon, WooCommerce-style store growth, pricing, payments (Stripe)",
    "app-platforms": "Firebase, Supabase, Cloudflare Workers and other app backends",
    "mobile-apps": "Expo and React Native apps",
}


def repo_dir(repo: str) -> Path:
    return SOURCES_DIR / repo.replace("/", "_")


def clone(repo: str) -> None:
    dest = repo_dir(repo)
    if dest.exists():
        return
    print(f"  cloning {repo}")
    subprocess.run(["git", "clone", "--depth", "1", "-q", f"https://github.com/{repo}.git", str(dest)],
                   check=True)


@lru_cache(maxsize=None)  # several manifest entries share one repo
def commit_of(path: Path) -> str:
    try:
        return subprocess.run(["git", "-C", str(path), "rev-parse", "--short", "HEAD"],
                              capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return "unknown"


def frontmatter(text: str):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    return m


def get_description(text: str, full: bool = False) -> str:
    m = frontmatter(text)
    if not m:
        return ""
    lines = m.group(1).split("\n")
    for i, line in enumerate(lines):
        if line.startswith("description:"):
            val = line.split(":", 1)[1].strip()
            if val in ("|", ">", ">-", "|-", ""):
                parts = []
                for nxt in lines[i + 1:]:
                    if nxt.startswith((" ", "\t")):
                        parts.append(nxt.strip())
                    else:
                        break
                val = " ".join(parts)
            val = val.strip("'\"").replace(EM, "-")
            return val if full else val[:300]
    return ""


def cap_description(text: str, limit: int = 1024) -> str:
    """Agent Skills allow at most 1024 characters of description; shorten at a sentence end if longer."""
    m = frontmatter(text)
    if not m:
        return text
    desc = get_description(text, full=True)
    if len(desc) <= limit:
        return text
    cut = desc[: limit - 4]
    end = cut.rfind(". ")
    short = (cut[: end + 1] if end > 300 else cut.rsplit(" ", 1)[0] + "...").replace('"', "'")
    out, skip = [], False
    for line in m.group(1).split("\n"):
        if line.startswith("description:"):
            out.append(f'description: "{short}"')
            skip = True
            continue
        if skip and line[:1] in (" ", "\t"):
            continue
        skip = False
        out.append(line)
    return "---\n" + "\n".join(out) + "\n---\n" + text[m.end():]


def ensure_description(text: str, name: str) -> str:
    """Add a top-level description (needed for Claude to auto-load the skill) when upstream lacks one."""
    m = frontmatter(text)
    if not m or re.search(r"^description:", m.group(1), re.MULTILINE):
        return text
    body = text[m.end():]
    para = ""
    for block in re.split(r"\n\s*\n", body):
        block = block.strip()
        if block and not block.startswith(("#", "```", "|", "-", "*", ">")):
            para = " ".join(block.split())
            break
    para = para.replace('"', "'")[:240]
    topic = name.replace("-", " ")
    desc = f"{para} Use when the user asks for {topic} or '{topic}' help.".strip()
    fm = m.group(1) + f'\ndescription: "{desc}"'
    return "---\n" + fm + "\n---\n" + body


def set_name(text: str, name: str) -> str:
    m = frontmatter(text)
    if not m:
        return f"---\nname: {name}\ndescription: Imported skill {name}.\n---\n\n" + text
    fm = m.group(1)
    if re.search(r"^name:.*$", fm, re.MULTILINE):
        fm = re.sub(r"^name:.*$", f"name: {name}", fm, count=1, flags=re.MULTILINE)
    else:
        fm = f"name: {name}\n" + fm
    return "---\n" + fm + "\n---\n" + text[m.end():]


def strip_em_dashes(folder: Path) -> None:
    for f in folder.rglob("*"):
        if not f.is_file() or f.suffix.lower() not in TEXT_EXT:
            continue
        try:
            t = f.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if EM in t:
            t = t.replace(f" {EM} ", " - ").replace(EM, " - ")
            f.write_text(t, encoding="utf-8", newline="")


def scrub_example_passwords(folder: Path) -> None:
    """Sample .env files must not carry ready-to-use passwords (workspace rule): use CHANGE_ME."""
    for f in folder.rglob(".env*"):
        if f.is_file():
            t = f.read_text(encoding="utf-8")
            new = re.sub(r"(?m)^(\w*PASSWORD)=(?!REPLACE|CHANGE)[^\r\n]+", r"\1=CHANGE_ME", t)
            if new != t:
                f.write_text(new, encoding="utf-8", newline="")


def drop_lines(path: Path, pattern) -> None:
    """Remove upstream advert lines that match the manifest's `drop_lines` regex."""
    if pattern:
        t = path.read_text(encoding="utf-8")
        path.write_text("".join(x for x in t.splitlines(True) if not re.search(pattern, x)), encoding="utf-8", newline="")


def upstream_license(repo_path: Path):
    for pat in ("LICENSE*", "LICENCE*", "COPYING*"):
        hits = sorted(repo_path.glob(pat))
        if hits:
            return hits[0]
    return None


def resolve_symlink_dir(skill_dir: Path) -> Path:
    """On Windows, git checks out symlinks as small text files holding the target path.

    If a skill folder (or its SKILL.md) is such a link, return the real skill folder it points to.
    """
    skill_md = skill_dir / "SKILL.md"
    try:
        text = skill_md.read_text(encoding="utf-8").strip()
    except (UnicodeDecodeError, OSError):
        return skill_dir
    if "\n" not in text and len(text) < 300 and text.endswith("SKILL.md") and not text.startswith("---"):
        target = (skill_dir / text).resolve().parent
        if (target / "SKILL.md").exists():
            return target
    return skill_dir


def original_skill_names() -> set:
    """Names of the store's own skills (folders without SOURCE.md) that imports must not clash with."""
    names = set()
    for skill_md in SKILLS.glob("*/*/SKILL.md"):
        if not (skill_md.parent / "SOURCE.md").exists():
            names.add(skill_md.parent.name)
    return names


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--clone", action="store_true", help="clone missing source repos into .sources/")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--new-only", action="store_true", help="add missing skills, leave existing folders untouched")
    args = ap.parse_args()

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    used = original_skill_names()
    imported = []
    today = date.today().isoformat()

    for src in manifest["sources"]:
        repo = src["repo"]
        if args.clone:
            clone(repo)
        rpath = repo_dir(repo)
        if not rpath.exists():
            print(f"SKIP {repo}: not cloned (run with --clone)")
            continue
        base = rpath / src["base"] if src["base"] else rpath
        if src.get("as"):
            # The skill lives directly in `base` (SKILL.md at that folder's top); `as` names it.
            candidates = [(src["as"], base)] if (base / "SKILL.md").exists() else []
        else:
            pattern = "**/SKILL.md" if src.get("recursive") else "*/SKILL.md"
            candidates = [(p.parent.name, p.parent) for p in sorted(base.glob(pattern))]
        lic_file = upstream_license(rpath)
        for orig, skill_dir in candidates:
            if not any(fnmatch.fnmatch(orig, pat) for pat in src["include"]):
                continue
            if any(fnmatch.fnmatch(orig, pat) for pat in src.get("exclude", [])):
                continue
            name = orig.lower()
            if name in used:
                name = f"{orig}-{src['id']}".lower()
            n = 2
            while name in used:
                name = f"{orig}-{src['id']}-{n}".lower()
                n += 1
            used.add(name)
            dest = SKILLS / src["category"] / name
            if args.new_only and dest.exists():
                continue
            skill_dir = resolve_symlink_dir(skill_dir)
            rel_src = skill_dir.relative_to(rpath).as_posix() if skill_dir != rpath else "."
            imported.append({"name": name, "orig": orig, "src": src, "dest": dest, "rel": rel_src})
            if args.dry_run:
                print(f"  {src['category']}/{name}  <=  {repo}/{rel_src}")
                continue

            shutil.copytree(skill_dir, dest, ignore=IGNORE, dirs_exist_ok=True)
            strip_em_dashes(dest)
            scrub_example_passwords(dest)
            drop_lines(dest / "SKILL.md", src.get("drop_lines"))
            skill_md = dest / "SKILL.md"
            text = skill_md.read_text(encoding="utf-8")
            skill_md.write_text(cap_description(ensure_description(set_name(text, name), name)), encoding="utf-8", newline="")
            if lic_file and not any(dest.glob("LICENSE*")):
                shutil.copyfile(lic_file, dest / "LICENSE.txt")
            renamed = f"\n- Renamed from `{orig}` to `{name}` to avoid a name clash." if name != orig.lower() else ""
            dropped = "\n- Upstream advert lines removed." if src.get("drop_lines") else ""
            (dest / "SOURCE.md").write_text(
                f"# Source\n\n"
                f"- Upstream: https://github.com/{repo}/tree/HEAD/{rel_src}\n"
                f"- Commit: {commit_of(rpath)}\n"
                f"- License: {src['license']} (see LICENSE.txt)\n"
                f"- Imported: {today} by scripts/import_skills.py\n"
                f"- Changes: em dashes replaced with hyphens, frontmatter name normalized.{renamed}{dropped}\n",
                encoding="utf-8")
            item = imported[-1]
            item["description"] = get_description(skill_md.read_text(encoding="utf-8"))

    if args.dry_run:
        print(f"\n{len(imported)} skills would be imported")
        return 0

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import build_index  # rebuilds catalog, category READMEs and the skills-router index from disk
    build_index.main()
    print(f"Imported {len(imported)} skills into {len({i['src']['category'] for i in imported})} categories")
    return 0


def update_catalog(imported, today):
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))
    keep = [s for s in cat["skills"] if "source" not in s]
    for i in imported:
        keep.append({
            "name": i["name"],
            "category": i["src"]["category"],
            "path": (i["dest"] / "SKILL.md").relative_to(ROOT).as_posix(),
            "description": i.get("description", ""),
            "quality": i["src"]["tier"],
            "source": i["src"]["repo"],
            "sourceUrl": f"https://github.com/{i['src']['repo']}",
            "license": i["src"]["license"],
            "addedDate": today,
        })
    keep.sort(key=lambda s: (s["category"], s["name"]))
    cat["skills"] = keep
    cat["totalSkills"] = len(keep)
    cat["categories"] = len({s["category"] for s in keep})
    CATALOG.write_text(json.dumps(cat, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_category_readmes(categories):
    for c in sorted(categories):
        folder = SKILLS / c
        rows = []
        for skill_md in sorted(folder.glob("*/SKILL.md")):
            text = skill_md.read_text(encoding="utf-8")
            desc = get_description(text).replace("|", "/")
            if len(desc) > 160:
                desc = desc[:157] + "..."
            src = "store original"
            sfile = skill_md.parent / "SOURCE.md"
            if sfile.exists():
                m = re.search(r"github.com/([^/]+/[^/]+)/", sfile.read_text(encoding="utf-8"))
                src = m.group(1) if m else "upstream"
            rows.append(f"| [{skill_md.parent.name}]({skill_md.parent.name}/SKILL.md) | {desc} | {src} |")
        table = "| Skill | What it does | Source |\n|---|---|---|\n" + "\n".join(rows) + "\n"
        readme = folder / "README.md"
        marker = "<!-- skills-index:start -->"
        if readme.exists() and c not in CATEGORY_INFO:
            # Keep the hand-written README of existing categories; refresh only the generated index.
            body = readme.read_text(encoding="utf-8").split(marker)[0].rstrip()
            readme.write_text(f"{body}\n\n{marker}\n## Full Skill Index ({len(rows)})\n\n{table}", encoding="utf-8")
            continue
        title = c.replace("-", " ").title()
        info = CATEGORY_INFO.get(c, "")
        readme.write_text(f"# {title} Skills\n\n{info}\n\n{len(rows)} skills.\n\n{marker}\n{table}", encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
