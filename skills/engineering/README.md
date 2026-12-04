# Engineering

Skills for software engineering workflows including code review, architecture design, debugging, deployment, and development best practices.

## Skills

| Skill | Description | Tier |
|-------|-------------|------|
| [code-review](code-review/) | Review pull requests for correctness, style, and potential issues | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [architecture](architecture/) | Design and evaluate software architecture decisions and tradeoffs | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [debug](debug/) | Systematically diagnose and resolve bugs using structured debugging techniques | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [deploy-checklist](deploy-checklist/) | Generate pre-deployment checklists to ensure safe and complete releases | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [documentation](documentation/) | Write and maintain technical documentation for codebases and APIs | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [incident-response](incident-response/) | Coordinate incident triage, mitigation, and communication during outages | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [standup](standup/) | Prepare concise daily standup updates from recent work activity | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [system-design](system-design/) | Design scalable distributed systems with clear component diagrams and rationale | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [tech-debt](tech-debt/) | Identify, categorize, and prioritize technical debt for remediation | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [testing-strategy](testing-strategy/) | Define comprehensive testing plans covering unit, integration, and e2e tests | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [git-workflow](git-workflow/) | Manage branching strategies, merge policies, and Git best practices | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [ci-cd-pipeline](ci-cd-pipeline/) | Design and troubleshoot continuous integration and deployment pipelines | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [performance-optimization](performance-optimization/) | Profile and optimize application performance bottlenecks | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [security-audit](security-audit/) | Audit code and infrastructure for security vulnerabilities and compliance | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [api-design](api-design/) | Design clean, consistent, and well-documented REST or GraphQL APIs | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [refactoring](refactoring/) | Plan and execute safe code refactoring with minimal regression risk | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [monorepo-management](monorepo-management/) | Manage monorepo tooling, workspace dependencies, and build configurations | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [dependency-audit](dependency-audit/) | Audit project dependencies for vulnerabilities, licensing, and update status | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [database-migration](database-migration/) | Plan and generate safe database schema migrations with rollback strategies | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [error-handling](error-handling/) | Design robust error handling patterns and meaningful error messages | ![Verified](https://img.shields.io/badge/tier-verified-green) |

## Installation

Install all engineering skills:
```bash
./scripts/install.sh --category engineering
```

Or install individual skills:
```bash
cp skills/engineering/code-review/SKILL.md ~/.claude/commands/code-review.md
```

<!-- skills-index:start -->
## Full Skill Index (20)

| Skill | What it does | Source |
|---|---|---|
| [api-design](api-design/SKILL.md) | Design clean, consistent REST and GraphQL APIs. Endpoint naming, versioning, pagination, error handling, authentication, rate limiting, and OpenAPI documenta... | store original |
| [architecture](architecture/SKILL.md) | Create or evaluate an architecture decision record (ADR). Use when choosing between technologies (e.g., Kafka vs SQS), documenting a design decision with tra... | store original |
| [ci-cd-pipeline](ci-cd-pipeline/SKILL.md) | Design and troubleshoot CI/CD pipelines. GitHub Actions, GitLab CI, Jenkins, CircleCI. Build optimization, caching strategies, parallelization, and deploymen... | store original |
| [code-review](code-review/SKILL.md) | Review code changes for security, performance, and correctness. Trigger with a PR URL or diff, "review this before I merge", "is this code safe?", or when ch... | store original |
| [database-migration](database-migration/SKILL.md) | Plan and execute database migrations: schema changes, data migrations, zero-downtime deployments, rollback strategies, and migration testing. Trigger with "d... | store original |
| [debug](debug/SKILL.md) | Structured debugging session - reproduce, isolate, diagnose, and fix. Trigger with an error message or stack trace, "this works in staging but not prod", "so... | store original |
| [dependency-audit](dependency-audit/SKILL.md) | Audit project dependencies: outdated packages, security vulnerabilities, license compliance, bundle size impact, and unused dependencies. Trigger with "audit... | store original |
| [deploy-checklist](deploy-checklist/SKILL.md) | Pre-deployment verification checklist. Use when about to ship a release, deploying a change with database migrations or feature flags, verifying CI status an... | store original |
| [documentation](documentation/SKILL.md) | Write and maintain technical documentation. Trigger with "write docs for", "document this", "create a README", "write a runbook", "onboarding guide", or when... | store original |
| [error-handling](error-handling/SKILL.md) | Design error handling strategies: error hierarchies, retry policies, circuit breakers, graceful degradation, and error reporting. Trigger with "error handlin... | store original |
| [git-workflow](git-workflow/SKILL.md) | Manage Git workflows: branching strategies, commit conventions, merge conflict resolution, rebase workflows, and cherry-picking. Trigger with "set up git wor... | store original |
| [incident-response](incident-response/SKILL.md) | Run an incident response workflow - triage, communicate, and write postmortem. Trigger with "we have an incident", "production is down", an alert that needs ... | store original |
| [monorepo-management](monorepo-management/SKILL.md) | Manage monorepo workflows: workspace configuration, dependency management, selective builds, code ownership, and tooling setup with Turborepo, Nx, pnpm works... | store original |
| [performance-optimization](performance-optimization/SKILL.md) | Profile and optimize code performance. Identify bottlenecks, memory leaks, N+1 queries, slow renders, and inefficient algorithms. Benchmark before and after ... | store original |
| [refactoring](refactoring/SKILL.md) | Plan and execute code refactoring. Extract methods, decompose classes, apply design patterns, reduce complexity, and maintain backward compatibility througho... | store original |
| [security-audit](security-audit/SKILL.md) | Audit code and infrastructure for security vulnerabilities. OWASP top 10, dependency vulnerabilities, secrets scanning, authentication and authorization revi... | store original |
| [standup](standup/SKILL.md) | Generate a standup update from recent activity. Use when preparing for daily standup, summarizing yesterday's commits and PRs and ticket moves, formatting wo... | store original |
| [system-design](system-design/SKILL.md) | Design systems, services, and architectures. Trigger with "design a system for", "how should we architect", "system design for", "what's the right architectu... | store original |
| [tech-debt](tech-debt/SKILL.md) | Identify, categorize, and prioritize technical debt. Trigger with "tech debt", "technical debt audit", "what should we refactor", "code health", or when the ... | store original |
| [testing-strategy](testing-strategy/SKILL.md) | Design test strategies and test plans. Trigger with "how should we test", "test strategy for", "write tests for", "test plan", "what tests do we need", or wh... | store original |
