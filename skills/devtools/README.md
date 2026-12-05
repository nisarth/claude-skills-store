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

<!-- skills-index:start -->
## Full Skill Index (13)

| Skill | What it does | Source |
|---|---|---|
| [agent-development](agent-development/SKILL.md) | Build AI agents using the Claude Agent SDK. Design multi-step workflows, orchestrate tool usage, manage state across turns, and implement robust error recove... | store original |
| [agent-md-refactor](agent-md-refactor/SKILL.md) | Refactor bloated AGENTS.md, CLAUDE.md, or similar agent instruction files to follow progressive disclosure principles. Splits monolithic files into organized... | softaworks/agent-toolkit |
| [claude-md-management](claude-md-management/SKILL.md) | Create and maintain CLAUDE.md project configuration files. Define project context, coding standards, tool preferences, and persistent memory for Claude Code ... | store original |
| [command-creator](command-creator/SKILL.md) | This skill should be used when creating a Claude Code slash command. Use when users ask to "create a command", "make a slash command", "add a command", or wa... | softaworks/agent-toolkit |
| [find-skills](find-skills/SKILL.md) | Helps users discover and install agent skills when they ask questions like "how do I do X", "find a skill for X", "is there a skill that can...", or express ... | vercel-labs/skills |
| [mcp-server-builder](mcp-server-builder/SKILL.md) | Build Model Context Protocol (MCP) servers from scratch. Scaffold server projects, define tools and resources, handle authentication, and test locally. Trigg... | store original |
| [plugin-development](plugin-development/SKILL.md) | Develop Claude Code plugins that bundle skills, commands, hooks, and MCP servers into distributable .claude-plugin packages. Full lifecycle from scaffold to ... | store original |
| [prompt-engineering](prompt-engineering/SKILL.md) | Design, optimize, and evaluate prompts for Claude. Covers system prompts, few-shot examples, chain-of-thought reasoning, structured output, and systematic ev... | store original |
| [quality-gate](quality-gate/SKILL.md) | Final quality pass before handing any work to the user: runs the store's best "outstanding output" skills on the deliverable (humanizer and stop-slop for wri... | store original |
| [session-handoff](session-handoff/SKILL.md) | Creates comprehensive handoff documents for seamless AI agent session transfers. Triggered when: (1) user requests handoff/memory/context save, (2) context w... | softaworks/agent-toolkit |
| [skill-creator](skill-creator/SKILL.md) | Create new Claude Code skills from scratch. Guides through frontmatter definition, trigger phrases, workflow steps, testing, and generating production-ready ... | store original |
| [skill-judge](skill-judge/SKILL.md) | Evaluate Agent Skill design quality against official specifications and best practices. Use when reviewing, auditing, or improving SKILL.md files and skill p... | softaworks/agent-toolkit |
| [skills-router](skills-router/SKILL.md) | Find and load the best skills from this Claude Skills Store for any task. Searches the full skill index (1100+ skills across WordPress, web dev, app platform... | store original |
