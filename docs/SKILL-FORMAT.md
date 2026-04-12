# Skill Format Specification

## Overview

A Claude Skill is a `SKILL.md` file containing YAML frontmatter and markdown instructions. When loaded, Claude follows the instructions to handle specific types of tasks.

## File Structure

```markdown
---
name: skill-name
description: What this skill does and when to use it. Include "trigger phrases" in quotes.
---

# Skill Display Name

Instructions for Claude to follow when this skill is invoked.
```

## Frontmatter Fields

### Required

| Field | Type | Description |
|-------|------|-------------|
| `name` | string | Kebab-case identifier. Becomes the `/slash-command` (e.g., `code-review` -> `/code-review`) |
| `description` | string | What the skill does. Must include trigger phrases in quotes. Min 50 characters. |

### Optional

| Field | Type | Description |
|-------|------|-------------|
| `version` | string | Semantic version (e.g., `1.0.0`) |
| `license` | string | License identifier (e.g., `MIT`) |

## Description Best Practices

The `description` field serves two purposes:
1. **Trigger matching** — Claude uses it to decide when to automatically load the skill
2. **Slash command help** — Shown when users browse available commands

Include at least 2 trigger phrases in quotes:

```yaml
description: >-
  Review code changes for security, performance, and correctness.
  Trigger with a PR URL or diff, "review this before I merge",
  "is this code safe?", or when checking for injection risks.
```

## Markdown Body Structure

### Recommended Sections

```markdown
# Skill Name

Brief overview paragraph.

## When This Skill Applies
- Bullet list of trigger conditions

## Process / Workflow
### Step 1 — [Name]
### Step 2 — [Name]

## Output Format
Description of what the skill produces.

## Examples
### Example Input
### Example Output

## Best Practices
- Guidelines for best results

## Related Skills
- Links to complementary skills
```

## Supporting Files

Skills can include additional files in their directory:

| File | Purpose |
|------|---------|
| `REFERENCE.md` | Supplemental reference information |
| `templates/` | Template files for Claude to fill in |
| `examples/` | Example outputs showing expected format |
| `scripts/` | Executable scripts the skill can run |

## Naming Conventions

- **Directory name**: kebab-case, matches the `name` field (e.g., `code-review/`)
- **Skill file**: Always `SKILL.md` (uppercase)
- **Supporting files**: lowercase with hyphens

## Size Guidelines

- SKILL.md should be under 500 lines
- If longer, split supplemental content into `REFERENCE.md`
- Keep the core workflow concise and actionable
