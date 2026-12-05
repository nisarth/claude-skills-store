# Ai Coding Workflow Skills

Agentic dev workflow: planning, TDD, debugging, code review, worktrees

70 skills.

<!-- skills-index:start -->
| Skill | What it does | Source |
|---|---|---|
| [agents-md](agents-md/SKILL.md) | Creates and maintains concise AGENTS.md and CLAUDE.md project instruction files. Use when asked to create AGENTS.md, update AGENTS.md, maintain agent docs, s... | getsentry/skills |
| [brainstorming](brainstorming/SKILL.md) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything new, in s... | obra/superpowers |
| [c4-architecture](c4-architecture/SKILL.md) | Generate architecture documentation using C4 model Mermaid diagrams. Use when asked to create architecture diagrams, document system architecture, visualize ... | softaworks/agent-toolkit |
| [ci-cd-and-automation](ci-cd-and-automation/SKILL.md) | Automates CI/CD pipeline setup. Use when setting up or modifying build and deployment pipelines. Use when you need to automate quality gates, configure test ... | addyosmani/agent-skills |
| [claude-settings-audit](claude-settings-audit/SKILL.md) | Analyze a repository to generate recommended Claude Code settings.json permissions. Use when setting up a new project, auditing existing settings, or determi... | getsentry/skills |
| [code-review-and-quality](code-review-and-quality/SKILL.md) | Conducts multi-axis code review. Use before merging any change. Use when reviewing code written by yourself, another agent, or a human. Use when you need to ... | addyosmani/agent-skills |
| [code-review-mp](code-review-mp/SKILL.md) | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding sta... | mattpocock/skills |
| [code-simplification](code-simplification/SKILL.md) | Simplifies code for clarity. Use when refactoring code for clarity without changing behavior. Use when code works but is harder to read, maintain, or extend ... | addyosmani/agent-skills |
| [code-simplifier](code-simplifier/SKILL.md) | Simplifies and refines code for clarity, consistency, and maintainability while preserving all functionality. Use when asked to "simplify code", "clean up co... | getsentry/skills |
| [codebase-design](codebase-design/SKILL.md) | Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a... | mattpocock/skills |
| [commit](commit/SKILL.md) | Use for every request to commit changes or draft a commit message. Creates Sentry-style conventional commits with issue references. | getsentry/skills |
| [constraint-driven-development](constraint-driven-development/SKILL.md) | Establishes a project's quality bar as a written contract and stops agents quietly lowering it. Interviews the user on which dimensions matter, supplies sane... | addyosmani/agent-skills |
| [context-engineering](context-engineering/SKILL.md) | Optimizes agent context setup. Use when starting a new session, when agent output quality degrades, when switching between tasks, or when you need to configu... | addyosmani/agent-skills |
| [database-schema-designer](database-schema-designer/SKILL.md) | Design robust, scalable database schemas for SQL and NoSQL databases. Provides normalization guidelines, indexing strategies, migration patterns, constraint ... | softaworks/agent-toolkit |
| [debugging-and-error-recovery](debugging-and-error-recovery/SKILL.md) | Guides systematic root-cause debugging. Use when tests fail, builds break, something that worked yesterday broke, behavior doesn't match expectations, or you... | addyosmani/agent-skills |
| [deprecation-and-migration](deprecation-and-migration/SKILL.md) | Manages deprecation and migration. Use when removing old systems, APIs, or features. Use when migrating users from one implementation to another. Use when mi... | addyosmani/agent-skills |
| [diagnosing-bugs](diagnosing-bugs/SKILL.md) | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow. | mattpocock/skills |
| [dispatching-parallel-agents](dispatching-parallel-agents/SKILL.md) | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies | obra/superpowers |
| [documentation-and-adrs](documentation-and-adrs/SKILL.md) | Records decisions and documentation, and detects when documentation has drifted from the code it describes. Use when you need to document an architecture dec... | addyosmani/agent-skills |
| [domain-modeling](domain-modeling/SKILL.md) | Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR. | mattpocock/skills |
| [doubt-driven-development](doubt-driven-development/SKILL.md) | Subjects every non-trivial decision to a fresh-context adversarial review before it stands. Use when you want every assumption cross-examined before proceedi... | addyosmani/agent-skills |
| [executing-plans](executing-plans/SKILL.md) | Use when executing an implementation plan in the current session as the implementer yourself - your human partner chose inline execution, or no subagent tool... | obra/superpowers |
| [find-bugs](find-bugs/SKILL.md) | Find bugs, security vulnerabilities, and code quality issues in local branch changes. Use when asked to review changes, find bugs, security review, or audit ... | getsentry/skills |
| [finishing-a-development-branch](finishing-a-development-branch/SKILL.md) | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work | obra/superpowers |
| [gha-security-review](gha-security-review/SKILL.md) | GitHub Actions security review for workflow exploitation vulnerabilities. Use when asked to "review GitHub Actions", "audit workflows", "check CI security", ... | getsentry/skills |
| [git-workflow-and-versioning](git-workflow-and-versioning/SKILL.md) | Structures git workflow practices. Use when making any code change. Use when committing, branching, resolving conflicts, splitting uncommitted work in a mess... | addyosmani/agent-skills |
| [grill-with-docs](grill-with-docs/SKILL.md) | A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go. | mattpocock/skills |
| [idea-refine](idea-refine/SKILL.md) | Refines raw ideas into sharp, actionable concepts through structured divergent and convergent thinking. Use when an idea is still vague, when you need to str... | addyosmani/agent-skills |
| [implement](implement/SKILL.md) | Implement a piece of work based on a spec or set of tickets. | mattpocock/skills |
| [implement-spec](implement-spec/SKILL.md) | Implement the result of /to-spec and /to-tickets in code. | mattpocock/skills |
| [improve-codebase-architecture](improve-codebase-architecture/SKILL.md) | Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. | mattpocock/skills |
| [incremental-implementation](incremental-implementation/SKILL.md) | Delivers changes incrementally in thin, verifiable slices. Use when implementing any feature or change that touches more than one file, or when picking up th... | addyosmani/agent-skills |
| [interview-me](interview-me/SKILL.md) | Extracts what the user actually wants instead of what they think they should want. Achieves this through one-question-at-a-time interview until ~95% confiden... | addyosmani/agent-skills |
| [iterate-pr](iterate-pr/SKILL.md) | Iterate on a PR until actionable CI passes and high/medium review feedback is addressed. Use for PR CI failures, review feedback, or green-check loops; do no... | getsentry/skills |
| [observability-and-instrumentation](observability-and-instrumentation/SKILL.md) | Instruments code so production behavior is visible and diagnosable. Use when adding logging, metrics, tracing, or alerting. Use when shipping any feature tha... | addyosmani/agent-skills |
| [planning-and-task-breakdown](planning-and-task-breakdown/SKILL.md) | Breaks work into ordered tasks. Use when you have a spec or clear requirements and need to break work into implementable tasks. Use when a task feels too lar... | addyosmani/agent-skills |
| [pr](pr/SKILL.md) | Use when writing a PR body. | mattpocock/skills |
| [pr-writer](pr-writer/SKILL.md) | Create or refresh reviewer-facing PR titles and descriptions. Use when opening a PR, updating its title or body, or preparing branch changes for review. | getsentry/skills |
| [prompt-optimizer](prompt-optimizer/SKILL.md) | Creates, optimizes, and iteratively refines agent prompts, system prompts, developer prompts, and reusable prompt templates. Use when asked to improve a prom... | getsentry/skills |
| [prototype](prototype/SKILL.md) | Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what ... | mattpocock/skills |
| [react-useeffect](react-useeffect/SKILL.md) | React useEffect best practices from official docs. Use when writing/reviewing useEffect, useState for derived values, data fetching, or state synchronization... | softaworks/agent-toolkit |
| [receiving-code-review](receiving-code-review/SKILL.md) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technic... | obra/superpowers |
| [reducing-entropy](reducing-entropy/SKILL.md) | Manual-only skill for minimizing total codebase size. Only activate when explicitly requested by user. Measures success by final code amount, not effort. Bia... | softaworks/agent-toolkit |
| [requesting-code-review](requesting-code-review/SKILL.md) | Use when completing tasks, implementing major features, or before merging to verify work meets requirements | obra/superpowers |
| [requirements-clarity](requirements-clarity/SKILL.md) | Clarify ambiguous requirements through focused dialogue before implementation. Use when requirements are unclear, features are complex (>2 days), or involve ... | softaworks/agent-toolkit |
| [research-mp](research-mp/SKILL.md) | Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched... | mattpocock/skills |
| [retro](retro/SKILL.md) | Conduct a retrospective on a coding session. | mattpocock/skills |
| [security-and-hardening](security-and-hardening/SKILL.md) | Hardens code against vulnerabilities. Use when auditing an input handler for vulnerabilities, when handling user input, authentication, data storage, or exte... | addyosmani/agent-skills |
| [security-review](security-review/SKILL.md) | Security code review for vulnerabilities. Use when asked to "security review", "find vulnerabilities", "check for security issues", "audit security", "OWASP ... | getsentry/skills |
| [shipping-and-launch](shipping-and-launch/SKILL.md) | Prepares production launches. Use when preparing to deploy to production, or when asking what needs to be in place before shipping. Use when you need a pre-l... | addyosmani/agent-skills |
| [skill-scanner](skill-scanner/SKILL.md) | Scan agent skills for security issues. Use when asked to "scan a skill", | getsentry/skills |
| [skill-writer](skill-writer/SKILL.md) | Create, synthesize, and iteratively improve agent skills following the Agent Skills specification. Use when asked to "create a skill", "write a skill", "synt... | getsentry/skills |
| [source-driven-development](source-driven-development/SKILL.md) | Grounds every implementation decision in official documentation. Use when you want to verify an approach against the official docs before implementing it, or... | addyosmani/agent-skills |
| [spec-driven-development](spec-driven-development/SKILL.md) | Creates specs before coding. Use when starting a new project, feature, or significant change and no specification exists yet. Use when drafting a PRD or requ... | addyosmani/agent-skills |
| [subagent-driven-development](subagent-driven-development/SKILL.md) | Use when executing implementation plans with independent tasks in the current session | obra/superpowers |
| [systematic-debugging](systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes | obra/superpowers |
| [tdd](tdd/SKILL.md) | Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests. | mattpocock/skills |
| [test-driven-development](test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code | obra/superpowers |
| [test-driven-development-addy](test-driven-development-addy/SKILL.md) | Drives development with tests using the red-green-refactor loop. Use when implementing any logic, fixing any bug, or changing any behavior. Use when you need... | addyosmani/agent-skills |
| [to-spec](to-spec/SKILL.md) | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed. | mattpocock/skills |
| [to-tickets](to-tickets/SKILL.md) | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (... | mattpocock/skills |
| [triage](triage/SKILL.md) | Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs. | mattpocock/skills |
| [using-agent-skills](using-agent-skills/SKILL.md) | Discovers and invokes agent skills. Use when starting a session, or when you need to decide which skill or workflow applies to the piece of work at hand. Thi... | addyosmani/agent-skills |
| [using-git-worktrees](using-git-worktrees/SKILL.md) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists vi... | obra/superpowers |
| [using-superpowers](using-superpowers/SKILL.md) | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions | obra/superpowers |
| [verification-before-completion](verification-before-completion/SKILL.md) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output... | obra/superpowers |
| [wayfinder](wayfinder/SKILL.md) | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time un... | mattpocock/skills |
| [wizard](wizard/SKILL.md) | Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or C... | mattpocock/skills |
| [writing-plans](writing-plans/SKILL.md) | Use when you have a spec or requirements for a multi-step task, before touching code | obra/superpowers |
| [writing-skills](writing-skills/SKILL.md) | Use when creating new skills, editing existing skills, or verifying skills work before deployment | obra/superpowers |
