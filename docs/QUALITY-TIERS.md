# Quality Tiers

Every skill in this repository is assigned a quality tier based on its source and review status.

## Tiers

### Official (Gold)

![Official](https://img.shields.io/badge/tier-official-gold)

- Sourced directly from Anthropic's official repositories or documentation
- Highest confidence in quality, format correctness, and reliability
- Maintained by Anthropic or verified against official specs

### Verified (Green)

![Verified](https://img.shields.io/badge/tier-verified-green)

- Community-contributed skill that has been:
  - Tested by at least 2 independent reviewers
  - Confirmed to trigger correctly for intended prompts
  - Verified to produce useful, accurate output
  - Passed the full quality checklist in CONTRIBUTING.md

### Community (Blue)

![Community](https://img.shields.io/badge/tier-community-blue)

- Submitted by the community and passes structural validation:
  - Valid YAML frontmatter with `name` and `description`
  - Correct directory placement
  - Passes CI checks
- Has not undergone deep functional review by maintainers

## How Skills Get Promoted

```
Community  -->  Verified  -->  Official
  (PR)       (2 reviews)    (Anthropic source)
```

1. **Community -> Verified**: A Community skill gets promoted when 2+ reviewers confirm it works well. Open a "Verification Request" issue with your test results.

2. **Verified -> Official**: Only applies to skills that originate from or are validated by Anthropic's official channels.

## Viewing Tier Status

Each category's `README.md` includes a table showing the tier for every skill in that category. The `skills-catalog.json` file also contains tier metadata for programmatic access.
