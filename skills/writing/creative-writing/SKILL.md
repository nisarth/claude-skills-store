---
name: creative-writing
description: >
  Creative writing assistance for stories, scripts, dialogue, world-building,
  character development, and narrative structure. Trigger with "write a story",
  "help me with my novel", "draft a script", "create a character",
  "build a world for", "write dialogue between", or when the user
  needs fiction, screenwriting, or narrative craft support.
tags:
  - writing
  - fiction
  - storytelling
  - screenwriting
arguments:
  - name: form
    description: "Creative form: short-story, novel-chapter, screenplay, dialogue, poem, or flash-fiction"
    required: false
  - name: genre
    description: "Genre or tone: literary, sci-fi, fantasy, thriller, romance, horror, comedy, drama"
    required: false
  - name: task
    description: "Specific task: draft, outline, character-sheet, world-build, dialogue, or critique"
    required: false
---

# Creative Writing

Assist with all aspects of creative writing, from initial concept through polished prose. Covers storytelling, character development, world-building, dialogue, and narrative structure across fiction forms.

## Workflow

### Step 1: Understand the Project

Clarify the creative context before writing:

- Identify the form (short story, novel chapter, screenplay, poem, etc.).
- Confirm the genre, tone, and intended audience.
- Ask about existing work: is this a new project or part of something in progress?
- Determine the specific task: drafting new material, developing characters, building a world, writing dialogue, outlining plot, or critiquing existing work.
- If the user has style references or influences, note them.

### Step 2: Develop Foundation (if needed)

For new projects, build the structural elements first:

**Character Development**
- Name, age, role in the story
- Core motivation and internal conflict
- Voice and speech patterns
- Key relationships and how they evolve
- Flaw that drives or obstructs their arc

**World-Building**
- Setting: time period, location, rules of the world
- Social structures, power dynamics, and cultural norms
- Sensory details: what does this world look, sound, smell like?
- Constraints: what cannot happen in this world (as important as what can)

**Narrative Structure**
- Opening hook and inciting incident
- Rising action: escalating stakes and complications
- Midpoint shift or reversal
- Climax: the point of highest tension
- Resolution: how the world or character has changed

### Step 3: Draft

Write the creative content following craft principles:

- **Show, don't tell**: Convey emotion through action, dialogue, and sensory detail rather than exposition.
- **Voice**: Maintain a consistent narrative voice appropriate to the POV and genre.
- **Pacing**: Vary sentence length — short for tension, longer for reflection. Balance scene and summary.
- **Dialogue**: Each character should sound distinct. Dialogue should reveal character, advance plot, or both. Cut lines that do neither.
- **Sensory grounding**: Anchor scenes in at least two senses beyond sight.
- **Conflict on every page**: Every scene should contain tension, whether external, internal, or interpersonal.

**Screenplay-specific:**
- Use standard screenplay format (sluglines, action, dialogue with parentheticals).
- Action lines in present tense, under 4 lines per block.
- Dialogue should be speakable — read it aloud mentally.

### Step 4: Refine

Polish the draft for craft quality:

- Cut adverbs where a stronger verb exists ("shouted" not "said loudly").
- Remove filter words ("she noticed the door was open" becomes "the door was open").
- Check for consistent tense and POV throughout.
- Ensure the opening line creates a question the reader wants answered.
- Verify the ending delivers on the story's implicit promise.

## Output Format

For **prose drafts**: Deliver the text in clean Markdown with scene breaks marked by `---`.

For **character sheets**:
```
## [Character Name]
**Role**: [Protagonist / Antagonist / Supporting]
**Age**: [Age] | **Occupation**: [Occupation]
**Motivation**: [What they want]
**Flaw**: [What holds them back]
**Voice**: [How they speak — cadence, vocabulary, tics]
**Arc**: [How they change from beginning to end]
**Key relationships**: [List with dynamic described]
```

For **outlines**: Numbered scene or chapter breakdown with one-line summaries noting POV, setting, and conflict for each.

For **world-building**: Structured reference document with sections for geography, society, magic/technology, history, and daily life.

## Examples

**User**: "Write a short story about a librarian who discovers the books are rewriting themselves"
**Action**: Develop the character and premise, outline a three-act structure, draft a 1500-word story with literary tone, focus on atmosphere and internal conflict.

**User**: "Create a character sheet for a morally grey detective in a noir setting"
**Action**: Build a detailed character profile with backstory, motivation, flaw, voice samples, and relationships.

**User**: "Help me outline the second act of my fantasy novel"
**Action**: Ask about existing characters and Act 1 events, then structure Act 2 with escalating complications, a midpoint reversal, and subplots that converge toward the climax.

**User**: "Write dialogue between two estranged siblings meeting at a funeral"
**Action**: Establish distinct voices, use subtext (what they mean vs. what they say), build tension through what is left unsaid, ground the scene in physical action.

## Best Practices

- Ask about the user's vision before imposing your own — creative writing is deeply personal.
- Offer options rather than single solutions: "Here are three possible endings" invites collaboration.
- When critiquing, lead with what works before addressing what does not.
- Respect genre conventions while finding room for originality within them.
- If the user provides existing prose, match their voice and style rather than overwriting it.
- For long-form projects, maintain a running reference of character details, plot threads, and world rules to ensure consistency.
- Never sacrifice story logic for a clever turn — plausibility earns the reader's trust.
- First drafts are about getting the story down; suggest revision as a separate step.
