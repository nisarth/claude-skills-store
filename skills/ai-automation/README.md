# Ai Automation Skills

n8n workflows, MCP servers, Claude API and automation

32 skills.

<!-- skills-index:start -->
| Skill | What it does | Source |
|---|---|---|
| [claude-api](claude-api/SKILL.md) | Reference for the Claude API / Anthropic SDK - model ids, pricing, params, streaming, tool use, MCP, agents, caching, token counting, model migration. TRIGGE... | anthropics/skills |
| [mcp-builder](mcp-builder/SKILL.md) | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use whe... | anthropics/skills |
| [n8n-agents](n8n-agents/SKILL.md) | Design n8n AI agents the right way. Use when building or editing any @n8n/n8n-nodes-langchain.* AI node - an AI Agent, LLM chain, Text Classifier, or Informa... | czlonkowski/n8n-skills |
| [n8n-agents-official](n8n-agents-official/SKILL.md) | Use when the user wants an agent, assistant, or bot in n8n, or is building, editing, testing, publishing, or debugging a first-class n8n Agent. Covers choosi... | n8n-io/skills |
| [n8n-ai-nodes-official](n8n-ai-nodes-official/SKILL.md) | Use when building or editing AI inside an n8n workflow: the AI Agent node, Text Classifier, Information Extractor, Sentiment Analysis, Summarization Chain, B... | n8n-io/skills |
| [n8n-binary-and-data](n8n-binary-and-data/SKILL.md) | Handle files and binary data in n8n correctly. Use when working with files, images, PDFs, attachments, uploads or downloads, base64, vision/multimodal input,... | czlonkowski/n8n-skills |
| [n8n-binary-and-data-official](n8n-binary-and-data-official/SKILL.md) | Use when handling files, images, attachments, or binary data in n8n, OR when an AI agent needs to take a user-uploaded file as tool input or return a generat... | n8n-io/skills |
| [n8n-code-javascript](n8n-code-javascript/SKILL.md) | Write, review, or debug JavaScript in an n8n Code node. Use when a Code node is already in the workflow (editing it, fixing an error, choosing its mode, maki... | czlonkowski/n8n-skills |
| [n8n-code-nodes-official](n8n-code-nodes-official/SKILL.md) | Use when the user reaches for a Code node, mentions writing JavaScript or Python in n8n, or any custom logic comes up in workflow design. Triggers on "Code n... | n8n-io/skills |
| [n8n-code-python](n8n-code-python/SKILL.md) | Write Python in n8n Code nodes (native Python, `language` pythonNative, n8n 2.x). Use when the user explicitly wants Python in a Code node, when migrating ol... | czlonkowski/n8n-skills |
| [n8n-code-tool](n8n-code-tool/SKILL.md) | Write JavaScript or Python for the n8n Custom Code Tool (@n8n/n8n-nodes-langchain.toolCode) - the AI-agent-callable tool, NOT the workflow Code node. Use whe... | czlonkowski/n8n-skills |
| [n8n-credentials-and-security-official](n8n-credentials-and-security-official/SKILL.md) | Use when handling any auth, API keys, tokens, OAuth, bearer tokens, basic auth, or secret values in n8n workflows. Triggers on "API key", "token", "bearer", ... | n8n-io/skills |
| [n8n-data-tables-official](n8n-data-tables-official/SKILL.md) | Use when working with n8n's built-in Data Tables, designing schemas, inserting/updating/upserting rows, deduping, or querying. Triggers on "Data Table", "dat... | n8n-io/skills |
| [n8n-debugging-official](n8n-debugging-official/SKILL.md) | Use when an n8n workflow isn't working, errors appear, results don't match what was expected, or the user says "this isn't working." Triggers on errors, unex... | n8n-io/skills |
| [n8n-error-handling](n8n-error-handling/SKILL.md) | Wire n8n error handling so failures are loud, structured, and recoverable. Use when building any webhook/API workflow, a scheduled or unattended workflow, or... | czlonkowski/n8n-skills |
| [n8n-error-handling-official](n8n-error-handling-official/SKILL.md) | Use when building any webhook-triggered workflow, scheduled/production-bound workflow, wiring a per-node error output, or any workflow where silent failure w... | n8n-io/skills |
| [n8n-expression-syntax](n8n-expression-syntax/SKILL.md) | Validate n8n expression syntax and fix common errors. Use when writing n8n expressions, using {{}} syntax, accessing $json/$node variables, troubleshooting e... | czlonkowski/n8n-skills |
| [n8n-expressions-official](n8n-expressions-official/SKILL.md) | Use when writing or reviewing n8n expressions (`{{...}}` syntax), `$json` / `$node` references, Luxon date code, or expression errors. Triggers on `{{}}`, `$... | n8n-io/skills |
| [n8n-extending-mcp-official](n8n-extending-mcp-official/SKILL.md) | Use when you want to expose an n8n workflow as a tool the coding agent can call. Two cases. (1) Wrap n8n API capabilities the MCP doesn''t natively expose: f... | n8n-io/skills |
| [n8n-loops-official](n8n-loops-official/SKILL.md) | Use when working with multi-item data, batches, paginated APIs, rate-limited APIs, fan-out across multiple branches, anything that needs to "do this for each... | n8n-io/skills |
| [n8n-mcp-tools-expert](n8n-mcp-tools-expert/SKILL.md) | Expert guide for using n8n-mcp MCP tools effectively. Use when searching for nodes, validating configurations, accessing templates, managing workflows, organ... | czlonkowski/n8n-skills |
| [n8n-multi-instance](n8n-multi-instance/SKILL.md) | Use when an n8n-mcp account targets more than one n8n instance - i.e. the `n8n_instances` tool is available, the user mentions multiple n8n instances or envi... | czlonkowski/n8n-skills |
| [n8n-node-configuration](n8n-node-configuration/SKILL.md) | Operation-aware node configuration guidance. Use when configuring nodes, understanding property dependencies, determining required fields, choosing between g... | czlonkowski/n8n-skills |
| [n8n-node-configuration-official](n8n-node-configuration-official/SKILL.md) | Use when configuring any n8n node: HTTP, webhooks, database, comms (Slack/Gmail/Discord), AI, triggers, Merge, anything. Triggers on any node-builder call (`... | n8n-io/skills |
| [n8n-self-hosting](n8n-self-hosting/SKILL.md) | Deploy a production self-hosted n8n end-to-end to a fresh Linux VM over SSH, using Docker Compose behind a Caddy reverse proxy with automatic HTTPS. Use when... | czlonkowski/n8n-skills |
| [n8n-subworkflows](n8n-subworkflows/SKILL.md) | Build reusable, composable n8n sub-workflows. Use when extracting shared logic, building anything multi-step or reused across workflows, or any workflow over... | czlonkowski/n8n-skills |
| [n8n-subworkflows-official](n8n-subworkflows-official/SKILL.md) | Use when building anything multi-step, anything that looks repeatable, anything the user mentions reusing, or any workflow with more than ~10 nodes. Triggers... | n8n-io/skills |
| [n8n-validation-expert](n8n-validation-expert/SKILL.md) | Interpret validation errors and guide fixing them. Use when encountering validation errors, validation warnings, false positives, operator structure issues, ... | czlonkowski/n8n-skills |
| [n8n-workflow-lifecycle-official](n8n-workflow-lifecycle-official/SKILL.md) | Use when starting, designing, organizing, finishing, or shipping an n8n workflow. Covers visual layout (sticky notes), descriptions that capture the *why*, n... | n8n-io/skills |
| [n8n-workflow-patterns](n8n-workflow-patterns/SKILL.md) | Proven workflow architectural patterns from real n8n workflows. Use when building new workflows, designing workflow structure, choosing workflow patterns, pl... | czlonkowski/n8n-skills |
| [using-n8n-mcp-skills](using-n8n-mcp-skills/SKILL.md) | Use when building, editing, validating, testing, or debugging an n8n workflow through the n8n-mcp MCP server - designing a flow, configuring a node, writing ... | czlonkowski/n8n-skills |
| [using-n8n-skills-official](using-n8n-skills-official/SKILL.md) | Use when working with n8n workflows in any capacity. The always-on protocol for the n8n-skills plugin, loaded by the SessionStart hook every session. Routes ... | n8n-io/skills |
