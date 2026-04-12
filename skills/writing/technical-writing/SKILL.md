---
name: technical-writing
description: >
  Write technical documentation including API docs, architecture guides,
  tutorials, migration guides, and READMEs. Trigger with "write docs for",
  "document this API", "create a README", "write a migration guide",
  "technical documentation for", or when the user needs structured
  technical content for a developer audience.
tags:
  - writing
  - documentation
  - technical
  - developer-experience
arguments:
  - name: type
    description: "Doc type: api, architecture, tutorial, migration, readme, runbook, or reference"
    required: true
  - name: subject
    description: "The system, API, or feature to document"
    required: true
  - name: audience
    description: "Target reader: internal engineers, external developers, end users (default: external developers)"
    required: false
---

# Technical Writing

Write clear, accurate technical documentation that enables the reader to understand, use, or maintain a system. Covers API documentation, architecture guides, tutorials, migration guides, and READMEs.

## Workflow

### Step 1: Gather Context

Collect information about the subject before writing:

- Read source code, config files, and existing documentation relevant to the subject.
- Identify the documentation type and target audience.
- Determine prerequisites the reader needs (language, tools, prior knowledge).
- Note the scope: what is in and out of bounds for this document.

### Step 2: Structure the Document

Apply the appropriate template based on document type:

**API Documentation**
- Overview and authentication
- Base URL and versioning
- Endpoints grouped by resource, each with method, path, parameters, request/response examples, error codes
- Rate limits and pagination
- SDKs and client libraries

**Architecture Guide**
- System overview and purpose
- Component diagram with responsibilities
- Data flow and integration points
- Technology choices and rationale
- Deployment topology
- Scaling and failure modes

**Tutorial**
- Goal statement (what the reader will build/achieve)
- Prerequisites checklist
- Step-by-step instructions with code and expected output
- Troubleshooting section
- Next steps

**Migration Guide**
- What is changing and why
- Breaking changes summary table
- Step-by-step migration instructions
- Before/after code comparisons
- Rollback procedure
- Timeline and deprecation dates

**README**
- Project name and one-line description
- Badges (build, coverage, version)
- Quick start (install, configure, run)
- Usage examples
- Configuration reference
- Contributing guidelines
- License

### Step 3: Write the Content

Draft following technical writing principles:

- Use active voice and direct instructions ("Run the command" not "The command should be run").
- Lead with the most important information in each section.
- Include working code examples for every concept introduced.
- Define jargon and acronyms on first use.
- Use consistent terminology throughout — create a glossary if needed.
- Keep sentences under 25 words and paragraphs under 5 sentences.

### Step 4: Validate

Check the document for completeness and accuracy:

- Verify all code examples are syntactically correct.
- Confirm endpoint paths, parameter names, and response shapes match the source.
- Check that all cross-references and links resolve.
- Ensure every prerequisite is listed and every step is actionable.
- Test the tutorial or quick start flow mentally end-to-end.

## Output Format

```markdown
# [Document Title]

> [One-sentence summary of what this document covers]

## Prerequisites
- [Requirement 1]
- [Requirement 2]

## [Main Content Sections]

[Structured content per document type template above]

## Troubleshooting

| Problem | Cause | Solution |
|---------|-------|----------|
| [Symptom] | [Root cause] | [Fix] |

## Related Resources
- [Link to related doc]
```

## Examples

**User**: "Document this REST API for user management"
**Action**: Read the route handlers and models, produce endpoint reference with request/response examples, authentication requirements, and error codes.

**User**: "Create a README for this Python CLI tool"
**Action**: Read the codebase, identify install method, configuration options, and primary commands, write a README with quick start, usage examples, and configuration reference.

**User**: "Write a migration guide from v2 to v3"
**Action**: Diff the two versions, identify breaking changes, produce a step-by-step migration with before/after code, a breaking changes table, and rollback steps.

## Best Practices

- Show, then tell: lead with a code example, then explain what it does.
- Every page should answer "What can I do with this?" within the first two paragraphs.
- Use consistent heading hierarchy — never skip levels (H2 to H4 without H3).
- Include copy-pasteable commands and code blocks — readers should not have to modify boilerplate.
- Mark optional steps explicitly so readers can skip them without confusion.
- Version-stamp the document: note which software version the docs apply to.
- Prefer tables for structured data (parameters, config options, error codes) over prose.
- If the codebase has existing doc conventions (JSDoc, Sphinx, etc.), follow them.
