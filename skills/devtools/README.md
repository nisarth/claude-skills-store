# Developer Tools

Skills for building and extending Claude Code tooling including skill creation, MCP server development, plugin authoring, and prompt engineering.

## Skills

| Skill | Description | Tier |
|-------|-------------|------|
| [skill-creator](skill-creator/) | Create new skills, modify existing ones, and measure skill performance with evals | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [mcp-server-builder](mcp-server-builder/) | Build MCP servers to connect Claude to external APIs, databases, and services | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [plugin-development](plugin-development/) | Develop Claude Code plugins with proper lifecycle hooks, configuration, and packaging | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [claude-md-management](claude-md-management/) | Manage CLAUDE.md files for project context, working memory, and team conventions | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [prompt-engineering](prompt-engineering/) | Design and iterate on effective prompts with structured testing and evaluation | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [agent-development](agent-development/) | Build autonomous agent workflows with tool use, planning, and error recovery | ![Verified](https://img.shields.io/badge/tier-verified-green) |

## Installation

Install all devtools skills:
```bash
./scripts/install.sh --category devtools
```

Or install individual skills:
```bash
cp skills/devtools/skill-creator/SKILL.md ~/.claude/commands/skill-creator.md
```
