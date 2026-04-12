# Contributing to Claude Skills Store

Thank you for contributing! This guide covers everything you need to add, improve, or fix skills in this collection.

## Types of Contributions

- **New Skill** — Add a skill that doesn't exist yet
- **Improvement** — Enhance an existing skill's instructions, triggers, or examples
- **Bug Fix** — Fix a broken or misleading skill
- **Documentation** — Improve docs, guides, or category READMEs
- **Category Proposal** — Suggest a new category (open an issue first)

## Before You Start

1. **Search first** — Check if the skill already exists in the [skills catalog](skills-catalog.json) or browse the category directories
2. **Check open PRs** — Someone might already be working on it
3. **Ensure value** — The skill should provide real, actionable workflows, not trivially simple instructions

## Adding a New Skill

### 1. Fork & Branch
```bash
git clone https://github.com/<your-username>/claude-skills-store.git
cd claude-skills-store
git checkout develop
git checkout -b feature/<category>/<skill-name>
```

### 2. Create the Skill
```bash
# Copy the template
mkdir -p skills/<category>/<skill-name>
cp templates/SKILL-TEMPLATE.md skills/<category>/<skill-name>/SKILL.md
```

### 3. Fill in the SKILL.md

Every skill must have:

- **Valid YAML frontmatter** with `name` and `description`
- **Description with trigger phrases** — Include at least 2 quoted phrases that would trigger the skill
- **Clear workflow steps** — Numbered, actionable steps Claude should follow
- **Output format** — What the skill produces
- **Examples** — At least one input/output example

### 4. Test Locally
```bash
# Copy to your Claude commands directory
cp skills/<category>/<skill-name>/SKILL.md ~/.claude/commands/<skill-name>.md

# Open Claude Code and test with:
# /<skill-name>
# Also test with natural language prompts that should trigger it
```

### 5. Submit a Pull Request

Submit your PR against the `develop` branch. Use the PR template checklist.

## Quality Checklist

Your PR should satisfy all of these:

- [ ] `SKILL.md` has valid YAML frontmatter with `name` and `description`
- [ ] `name` field matches the directory name
- [ ] `description` includes at least 2 trigger phrases in quotes
- [ ] Skill body has clear structure with markdown headers
- [ ] Workflow steps are numbered and actionable
- [ ] At least one input/output example is provided
- [ ] Skill has been tested locally with at least 3 different prompts
- [ ] No overlap with existing skills in the same category
- [ ] Placed in the correct category directory
- [ ] No sensitive, proprietary, or copyrighted content
- [ ] File is under 500 lines (use REFERENCE.md for supplemental content)

## Style Guide

- **Voice**: Address Claude in second person ("You should...", "Analyze the...")
- **Mood**: Use imperative mood in step instructions ("Run the tests", "Generate a report")
- **Examples**: Include concrete examples, not just abstract descriptions
- **Structure**: Use H2 (`##`) for major sections, H3 (`###`) for subsections
- **Length**: Keep SKILL.md under 500 lines; split longer content into a `references/` subdirectory
- **Naming**: Use kebab-case for skill names and directories (`code-review`, not `codeReview`)

## Improving an Existing Skill

1. Open an issue describing the improvement (optional for small fixes)
2. Fork, branch from `develop`, make changes
3. Test the improved skill locally
4. Submit a PR with before/after comparison

## Proposing a New Category

1. Open an issue using the "Category Proposal" template
2. Explain why existing categories are insufficient
3. List at least 5 skills that would belong in the new category
4. Wait for maintainer approval before creating the category

## Review Process

1. PRs are reviewed within 3-5 business days
2. Structural validation runs automatically via CI
3. A maintainer reviews for quality, accuracy, and fit
4. Approved PRs merge into `develop`, then batch-merge into `main` for releases

## Code of Conduct

Please read and follow our [Code of Conduct](CODE_OF_CONDUCT.md). We're committed to providing a welcoming and inclusive experience.
