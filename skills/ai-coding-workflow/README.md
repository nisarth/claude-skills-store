# Ai Coding Workflow Skills

Agentic dev workflow: planning, TDD, debugging, code review, worktrees

35 skills.

<!-- skills-index:start -->
| Skill | What it does | Source |
|---|---|---|
| [brainstorming](brainstorming/SKILL.md) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything new, in s... | obra/superpowers |
| [ci-cd-and-automation](ci-cd-and-automation/SKILL.md) | Automates CI/CD pipeline setup. Use when setting up or modifying build and deployment pipelines. Use when you need to automate quality gates, configure test ... | addyosmani/agent-skills |
| [code-review-and-quality](code-review-and-quality/SKILL.md) | Conducts multi-axis code review. Use before merging any change. Use when reviewing code written by yourself, another agent, or a human. Use when you need to ... | addyosmani/agent-skills |
| [code-simplification](code-simplification/SKILL.md) | Simplifies code for clarity. Use when refactoring code for clarity without changing behavior. Use when code works but is harder to read, maintain, or extend ... | addyosmani/agent-skills |
| [constraint-driven-development](constraint-driven-development/SKILL.md) | Establishes a project's quality bar as a written contract and stops agents quietly lowering it. Interviews the user on which dimensions matter, supplies sane... | addyosmani/agent-skills |
| [context-engineering](context-engineering/SKILL.md) | Optimizes agent context setup. Use when starting a new session, when agent output quality degrades, when switching between tasks, or when you need to configu... | addyosmani/agent-skills |
| [debugging-and-error-recovery](debugging-and-error-recovery/SKILL.md) | Guides systematic root-cause debugging. Use when tests fail, builds break, something that worked yesterday broke, behavior doesn't match expectations, or you... | addyosmani/agent-skills |
| [deprecation-and-migration](deprecation-and-migration/SKILL.md) | Manages deprecation and migration. Use when removing old systems, APIs, or features. Use when migrating users from one implementation to another. Use when mi... | addyosmani/agent-skills |
| [dispatching-parallel-agents](dispatching-parallel-agents/SKILL.md) | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies | obra/superpowers |
| [documentation-and-adrs](documentation-and-adrs/SKILL.md) | Records decisions and documentation, and detects when documentation has drifted from the code it describes. Use when you need to document an architecture dec... | addyosmani/agent-skills |
| [doubt-driven-development](doubt-driven-development/SKILL.md) | Subjects every non-trivial decision to a fresh-context adversarial review before it stands. Use when you want every assumption cross-examined before proceedi... | addyosmani/agent-skills |
| [executing-plans](executing-plans/SKILL.md) | Use when executing an implementation plan in the current session as the implementer yourself - your human partner chose inline execution, or no subagent tool... | obra/superpowers |
| [finishing-a-development-branch](finishing-a-development-branch/SKILL.md) | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work | obra/superpowers |
| [git-workflow-and-versioning](git-workflow-and-versioning/SKILL.md) | Structures git workflow practices. Use when making any code change. Use when committing, branching, resolving conflicts, splitting uncommitted work in a mess... | addyosmani/agent-skills |
| [idea-refine](idea-refine/SKILL.md) | Refines raw ideas into sharp, actionable concepts through structured divergent and convergent thinking. Use when an idea is still vague, when you need to str... | addyosmani/agent-skills |
| [incremental-implementation](incremental-implementation/SKILL.md) | Delivers changes incrementally in thin, verifiable slices. Use when implementing any feature or change that touches more than one file, or when picking up th... | addyosmani/agent-skills |
| [interview-me](interview-me/SKILL.md) | Extracts what the user actually wants instead of what they think they should want. Achieves this through one-question-at-a-time interview until ~95% confiden... | addyosmani/agent-skills |
| [observability-and-instrumentation](observability-and-instrumentation/SKILL.md) | Instruments code so production behavior is visible and diagnosable. Use when adding logging, metrics, tracing, or alerting. Use when shipping any feature tha... | addyosmani/agent-skills |
| [planning-and-task-breakdown](planning-and-task-breakdown/SKILL.md) | Breaks work into ordered tasks. Use when you have a spec or clear requirements and need to break work into implementable tasks. Use when a task feels too lar... | addyosmani/agent-skills |
| [receiving-code-review](receiving-code-review/SKILL.md) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technic... | obra/superpowers |
| [requesting-code-review](requesting-code-review/SKILL.md) | Use when completing tasks, implementing major features, or before merging to verify work meets requirements | obra/superpowers |
| [security-and-hardening](security-and-hardening/SKILL.md) | Hardens code against vulnerabilities. Use when auditing an input handler for vulnerabilities, when handling user input, authentication, data storage, or exte... | addyosmani/agent-skills |
| [shipping-and-launch](shipping-and-launch/SKILL.md) | Prepares production launches. Use when preparing to deploy to production, or when asking what needs to be in place before shipping. Use when you need a pre-l... | addyosmani/agent-skills |
| [source-driven-development](source-driven-development/SKILL.md) | Grounds every implementation decision in official documentation. Use when you want to verify an approach against the official docs before implementing it, or... | addyosmani/agent-skills |
| [spec-driven-development](spec-driven-development/SKILL.md) | Creates specs before coding. Use when starting a new project, feature, or significant change and no specification exists yet. Use when drafting a PRD or requ... | addyosmani/agent-skills |
| [subagent-driven-development](subagent-driven-development/SKILL.md) | Use when executing implementation plans with independent tasks in the current session | obra/superpowers |
| [systematic-debugging](systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes | obra/superpowers |
| [test-driven-development](test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code | obra/superpowers |
| [test-driven-development-addy](test-driven-development-addy/SKILL.md) | Drives development with tests using the red-green-refactor loop. Use when implementing any logic, fixing any bug, or changing any behavior. Use when you need... | addyosmani/agent-skills |
| [using-agent-skills](using-agent-skills/SKILL.md) | Discovers and invokes agent skills. Use when starting a session, or when you need to decide which skill or workflow applies to the piece of work at hand. Thi... | addyosmani/agent-skills |
| [using-git-worktrees](using-git-worktrees/SKILL.md) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists vi... | obra/superpowers |
| [using-superpowers](using-superpowers/SKILL.md) | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions | obra/superpowers |
| [verification-before-completion](verification-before-completion/SKILL.md) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output... | obra/superpowers |
| [writing-plans](writing-plans/SKILL.md) | Use when you have a spec or requirements for a multi-step task, before touching code | obra/superpowers |
| [writing-skills](writing-skills/SKILL.md) | Use when creating new skills, editing existing skills, or verifying skills work before deployment | obra/superpowers |
