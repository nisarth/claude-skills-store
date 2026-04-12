---
name: monorepo-management
description: >
  Manage monorepo workflows: workspace configuration, dependency management,
  selective builds, code ownership, and tooling setup with Turborepo, Nx,
  pnpm workspaces, Yarn workspaces, or Lerna.
  Trigger with "set up monorepo", "monorepo workspace", "turborepo config",
  "nx setup", "shared packages", "workspace dependencies",
  or when the user needs help organizing, building, or maintaining a monorepo.
tags:
  - engineering
  - monorepo
  - workspace
  - build-system
  - tooling
arguments:
  - name: tool
    description: "Monorepo tool: turborepo, nx, pnpm, yarn, lerna, or auto-detect"
    required: false
  - name: task
    description: "What to help with: setup, add-package, dependencies, build-config, code-ownership, or migrate"
    required: false
---

# Monorepo Management

Set up and maintain monorepo workflows. Covers workspace configuration, dependency management, selective builds, code ownership, and CI/CD integration for monorepos using Turborepo, Nx, pnpm workspaces, Yarn workspaces, or Lerna.

## Workflow

### Step 1: Assess the Current State

Understand the project structure and needs:

- **Check for existing config**: Look for `turbo.json`, `nx.json`, `lerna.json`, `pnpm-workspace.yaml`, root `package.json` with `workspaces`.
- **Count packages**: List all packages/apps in the repo with `ls packages/ apps/` or equivalent.
- **Map dependencies**: Check which packages depend on which using `package.json` files.
- **Identify build tools**: Check for `tsconfig.json`, `vite.config.ts`, `webpack.config.js`, `esbuild` usage.
- **Check CI/CD**: Look for existing pipeline configs to understand current build process.

### Step 2: Workspace Structure

Recommend a standard directory layout:

```
monorepo/
  apps/                    # Deployable applications
    web/                   # Frontend app
      package.json
      src/
    api/                   # Backend API
      package.json
      src/
  packages/                # Shared libraries
    ui/                    # Shared UI components
      package.json
      src/
    utils/                 # Shared utilities
      package.json
      src/
    config-eslint/         # Shared ESLint config
      package.json
    config-typescript/     # Shared TSConfig
      package.json
      tsconfig.base.json
  package.json             # Root package.json
  turbo.json               # Turborepo config (or nx.json)
  pnpm-workspace.yaml      # Workspace definition
  .github/
    CODEOWNERS             # Code ownership
```

**Package naming convention**: Use a scope prefix for all packages:
- `@myorg/ui`, `@myorg/utils`, `@myorg/config-eslint`
- Apps use the scope too: `@myorg/web`, `@myorg/api`

### Step 3: Workspace Configuration

**pnpm workspaces** (recommended for performance):
```yaml
# pnpm-workspace.yaml
packages:
  - 'apps/*'
  - 'packages/*'
```

**Root package.json**:
```json
{
  "name": "@myorg/monorepo",
  "private": true,
  "scripts": {
    "build": "turbo build",
    "dev": "turbo dev",
    "lint": "turbo lint",
    "test": "turbo test",
    "clean": "turbo clean"
  },
  "devDependencies": {
    "turbo": "^2.0.0"
  }
}
```

**Turborepo configuration**:
```json
{
  "$schema": "https://turbo.build/schema.json",
  "globalDependencies": [".env"],
  "tasks": {
    "build": {
      "dependsOn": ["^build"],
      "outputs": ["dist/**", ".next/**", "build/**"],
      "env": ["NODE_ENV"]
    },
    "dev": {
      "dependsOn": ["^build"],
      "cache": false,
      "persistent": true
    },
    "lint": {
      "dependsOn": ["^build"]
    },
    "test": {
      "dependsOn": ["build"],
      "outputs": ["coverage/**"]
    },
    "clean": {
      "cache": false
    }
  }
}
```

**Nx configuration** (alternative):
```json
{
  "targetDefaults": {
    "build": {
      "dependsOn": ["^build"],
      "outputs": ["{projectRoot}/dist"]
    },
    "test": {
      "dependsOn": ["build"]
    }
  },
  "defaultBase": "main"
}
```

### Step 4: Dependency Management

**Internal dependencies** (packages referencing each other):
```json
{
  "name": "@myorg/web",
  "dependencies": {
    "@myorg/ui": "workspace:*",
    "@myorg/utils": "workspace:*"
  }
}
```

**Shared dependencies** (hoisting strategy):
- Hoist common devDependencies to root: TypeScript, ESLint, Prettier, testing frameworks.
- Keep runtime dependencies in individual packages for clear dependency graphs.
- Use `catalog:` protocol (pnpm 9+) or `syncpack` to keep versions aligned.

**Version alignment**:
```bash
# Check for mismatched versions across packages
npx syncpack list-mismatches

# Fix mismatches
npx syncpack fix-mismatches
```

**Adding a dependency**:
```bash
# Add to a specific package
pnpm add lodash --filter @myorg/utils

# Add dev dependency to root
pnpm add -D typescript -w

# Add to all packages matching a pattern
pnpm add -D vitest --filter './packages/*'
```

### Step 5: Selective Builds and Caching

**Build only affected packages**:
```bash
# Turborepo: build only packages affected by changes since main
turbo build --filter=...[main]

# Nx: run only affected projects
npx nx affected --target=build --base=main
```

**Remote caching** (Turborepo):
```bash
# Link to remote cache (Vercel)
npx turbo login
npx turbo link

# Or self-hosted with turbo-remote-cache
```

**CI/CD integration with selective builds**:
```yaml
# GitHub Actions with Turborepo
- name: Build affected packages
  run: npx turbo build --filter=...[HEAD^1]

# Or use change detection
- uses: dorny/paths-filter@v3
  id: changes
  with:
    filters: |
      web:
        - 'apps/web/**'
        - 'packages/ui/**'
      api:
        - 'apps/api/**'
        - 'packages/utils/**'
```

### Step 6: Code Ownership

**CODEOWNERS file**:
```
# Default owner
* @org/engineering

# App-specific owners
/apps/web/ @org/frontend-team
/apps/api/ @org/backend-team

# Shared packages
/packages/ui/ @org/frontend-team @org/design-system
/packages/utils/ @org/platform-team

# Infrastructure
/packages/config-*/ @org/platform-team
/.github/ @org/platform-team
turbo.json @org/platform-team
```

### Step 7: Adding a New Package

Standard procedure for adding a package to the monorepo:

```bash
# Create the package directory
mkdir -p packages/new-package/src

# Initialize package.json
cat > packages/new-package/package.json << 'EOF'
{
  "name": "@myorg/new-package",
  "version": "0.0.0",
  "private": true,
  "main": "./dist/index.js",
  "types": "./dist/index.d.ts",
  "scripts": {
    "build": "tsup src/index.ts --format cjs,esm --dts",
    "dev": "tsup src/index.ts --format cjs,esm --dts --watch",
    "lint": "eslint src/",
    "test": "vitest run"
  }
}
EOF

# Create entry point
echo 'export {}' > packages/new-package/src/index.ts

# Install dependencies
pnpm install
```

## Output Format

```
## Monorepo Configuration

### Structure
<directory tree>

### Workspace Config
<pnpm-workspace.yaml or package.json workspaces>

### Build Pipeline
<turbo.json or nx.json>
**Task graph**: <dependency visualization>

### Package Dependency Map
| Package | Depends On | Depended On By |
|---------|-----------|----------------|
| @myorg/ui | @myorg/utils | @myorg/web |

### CI/CD Integration
<selective build configuration>

### Code Ownership
<CODEOWNERS content>

### Commands Reference
| Command | Purpose |
|---------|---------|
| `pnpm build` | Build all packages |
| `pnpm dev` | Dev mode for all packages |
| `turbo build --filter=@myorg/web...` | Build web and its dependencies |
```

## Examples

**User**: "Set up a monorepo for our React frontend and Node.js API with shared packages"
**Action**: Create directory structure, configure pnpm workspaces, set up Turborepo, create shared config packages, configure TypeScript project references.

**User**: "Add a new shared UI component library to the monorepo"
**Action**: Create the package directory, initialize package.json with build/test scripts, configure tsup or equivalent for dual CJS/ESM output, add to consuming packages.

**User**: "Our CI builds everything on every PR, it takes 15 minutes"
**Action**: Analyze the build pipeline, add Turborepo's affected filter, configure remote caching, set up path-based job filtering in CI.

**User**: "How do I share TypeScript config across packages?"
**Action**: Create a `config-typescript` package with base tsconfig, extend it in each package with `"extends": "@myorg/config-typescript/base.json"`, configure project references for type-checking.

## Best Practices

- Keep shared packages small and focused. A package that does too many things forces unnecessary dependencies on consumers.
- Use `workspace:*` protocol for internal dependencies so they always resolve to the local version.
- Hoist common dev tools (TypeScript, ESLint, Prettier) to the root but keep runtime dependencies local.
- Set up remote caching early. The time saved compounds quickly as the repo grows.
- Use CODEOWNERS to enforce review requirements per package. This prevents unreviewed changes to shared infrastructure.
- Pin the monorepo tool version in the root package.json to prevent inconsistencies across developer machines.
- Run `turbo build --filter=...[main]` in CI to only build packages affected by the PR, not the entire repo.
- Create a template or generator script for adding new packages to ensure consistency.
- Document the monorepo conventions in a root CONTRIBUTING guide so new developers know the patterns.
- Avoid circular dependencies between packages. Use `turbo` or `nx` graph visualization to detect them.
