---
name: Memory Management
description: |
  Manage Claude Code's memory system. Save, update, search, and delete memories
  organized by type: user preferences, project context, feedback, and reference material.
  Trigger phrases: "save this to memory", "remember this", "update memory",
  "what do you remember", "forget this", "manage memories", "memory system"
version: 1.0.0
author: promptstore
tags: [productivity, memory, context, preferences]
---

# Memory Management

Manage Claude Code's persistent memory system to build cumulative knowledge across sessions about users, projects, preferences, and workflows.

## Prerequisites

- Claude Code session with memory capabilities enabled
- Understanding of what information should persist across sessions
- Awareness of memory categories and their purposes

## Workflow

### Step 1: Identify Memory Type

Classify the information into one of these categories:

1. **User preferences** - personal coding style, tool preferences, communication style
2. **Project context** - architecture decisions, key dependencies, deployment targets
3. **Feedback** - corrections to Claude's behavior ("always use tabs", "never suggest X")
4. **Reference** - frequently needed facts, API keys locations, team conventions
5. **Relationship** - names, roles, and preferences of team members

### Step 2: Check Existing Memories

Before saving new information:

1. Search for existing memories on the same topic
2. Check for conflicts with previously stored information
3. Determine whether to create new or update existing memory
4. Verify the information is worth persisting long-term

### Step 3: Format the Memory

Structure the memory for optimal retrieval:

1. **Title** - concise, searchable label (e.g., "Preferred test framework")
2. **Category** - one of the types from Step 1
3. **Content** - the actual information to remember
4. **Context** - when this memory applies (project-specific or global)
5. **Source** - where this information came from (user stated, observed, inferred)

Guidelines for content:

- Use declarative statements ("User prefers pytest over unittest")
- Include specific values, not vague descriptions
- Note exceptions or conditions ("Except in the legacy module")
- Keep each memory atomic and focused on one fact

### Step 4: Save or Update

**To save a new memory**:

1. Confirm the category and content with the user
2. Write the memory to the appropriate storage location
3. Verify the save was successful

**To update an existing memory**:

1. Show the user the current memory content
2. Present the proposed update
3. Apply the change after confirmation
4. Verify the update persists

**To delete a memory**:

1. Find the memory to delete
2. Confirm with the user that removal is intended
3. Remove the memory
4. Verify deletion

### Step 5: Organize and Maintain

Periodically review the memory store:

1. Remove outdated or contradictory memories
2. Merge duplicate entries
3. Re-categorize misclassified memories
4. Archive project-specific memories when projects end
5. Verify critical memories are still accurate

## Output Format

When listing memories, use this format:

```
## Memories (Category: <type>)

1. **<Title>** [<source>]
   <Content>

2. **<Title>** [<source>]
   <Content>
```

When confirming a save:

```
Saved memory:
- Category: <type>
- Title: <title>
- Content: <content>
```

## Examples

### Example 1: Save a Preference

**User**: "I always want you to use single quotes in TypeScript"

**Action**: Save a user preference memory:
- Category: User preferences
- Title: TypeScript string quotes
- Content: User prefers single quotes for strings in TypeScript files.

### Example 2: Update Project Context

**User**: "We switched from MySQL to PostgreSQL last week"

**Action**: Find the existing database memory, update it to reflect PostgreSQL, and note the migration date for context.

### Example 3: Record Feedback

**User**: "Stop suggesting console.log for debugging, use the logger"

**Action**: Save a feedback memory:
- Category: Feedback
- Title: Debugging approach
- Content: Never suggest console.log. Always use the project's logger utility.

### Example 4: List Memories

**User**: "What do you remember about this project?"

**Action**: Retrieve and display all project context memories, organized by topic, showing title and content for each.

## Best Practices

1. **Ask before saving** - confirm with the user that information should persist
2. **Be specific** - "Use ESLint rule semi: error" not "use semicolons"
3. **Include context** - note whether a memory is global or project-specific
4. **Avoid duplicates** - search before creating new memories
5. **Keep memories atomic** - one fact per memory entry
6. **Review regularly** - stale memories cause incorrect behavior
7. **Respect privacy** - never store passwords, tokens, or sensitive credentials
8. **Source attribution** - note whether user stated, you observed, or you inferred
9. **Handle conflicts** - when memories contradict, ask the user which is current
10. **Limit memory count** - prioritize high-impact memories over trivial ones

## Error Handling

| Error | Cause | Recovery |
|-------|-------|----------|
| Duplicate memory | Same fact already stored | Show existing memory, ask to update or skip |
| Contradictory memory | New info conflicts with stored | Present both, ask user which is correct |
| Memory not found | Search returns no results | Broaden search terms, list all memories |
| Storage full | Too many memories stored | Review and prune low-value entries |
| Stale memory | Information is outdated | Flag as potentially stale, ask user to verify |
| Privacy concern | Attempting to store sensitive data | Refuse and explain why credentials should not be stored |
