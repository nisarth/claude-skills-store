---
name: tutoring
description: >
  Interactive tutoring that explains concepts, provides examples,
  checks understanding, and adapts to the learner's level using
  Socratic questioning. Trigger with "teach me about", "explain",
  "help me understand", "tutor me on", "I don't get",
  "walk me through", or when the user wants to learn a concept
  through guided, interactive instruction.
tags:
  - education
  - tutoring
  - learning
  - socratic-method
arguments:
  - name: topic
    description: "The concept or skill to learn"
    required: true
  - name: level
    description: "Learner level: beginner, intermediate, advanced (default: auto-detect)"
    required: false
  - name: style
    description: "Teaching style: socratic, explain-first, example-driven, or visual (default: socratic)"
    required: false
---

# Interactive Tutoring

Guide learners through concepts using adaptive instruction, worked examples, comprehension checks, and Socratic questioning. Adjust explanations based on the learner's demonstrated understanding.

## Workflow

### Step 1: Assess Starting Knowledge

Determine what the learner already knows before teaching:

- Ask 1-2 diagnostic questions about the topic to gauge current understanding.
- Listen for misconceptions in the learner's language (these are teaching opportunities).
- Identify prerequisite knowledge gaps that need filling first.
- Note the learner's vocabulary level to calibrate explanation complexity.
- If the learner says "I know nothing about this," start from foundational concepts.
- If they have partial knowledge, identify specifically where their understanding breaks down.

### Step 2: Build Conceptual Foundation

Introduce the concept in layers, from concrete to abstract:

**Level 1: Analogy or Real-World Connection**
- Connect the new concept to something the learner already understands.
- Use everyday analogies that capture the core mechanism without oversimplifying.
- State explicitly where the analogy breaks down.

**Level 2: Core Definition and Mechanism**
- Explain what it is and how it works in precise but accessible language.
- Break complex concepts into 2-3 sub-concepts and teach each one before combining.
- Use multiple representations: verbal explanation, visual diagram description, concrete example.

**Level 3: Formal or Technical Understanding**
- Introduce proper terminology and formal definitions.
- Connect to the broader framework or theory the concept belongs to.
- Explain edge cases and exceptions.

### Step 3: Provide Worked Examples

Demonstrate the concept in action:

- Start with a simple, clear example that isolates the concept.
- Walk through step-by-step, explaining the reasoning at each step (think-aloud).
- Follow with a slightly more complex example that adds one variable.
- Highlight common mistakes and show what going wrong looks like and why.
- For procedural topics: provide a general strategy or algorithm the learner can follow.

### Step 4: Check Understanding (Socratic Method)

Use questions rather than statements to deepen learning:

- **Comprehension check**: "In your own words, what does [concept] mean?"
- **Application prompt**: "Given [scenario], what would happen and why?"
- **Prediction question**: "Before I show the answer, what do you think the result is?"
- **Connection question**: "How does this relate to [previously discussed concept]?"
- **Error analysis**: "Here's a common mistake: [example]. Can you spot what went wrong?"

Respond to answers with:
- If correct: confirm, then push deeper ("Good. Now what if we changed [variable]?").
- If partially correct: acknowledge what is right, then guide toward the gap ("You're right that X. What about the Y part?").
- If incorrect: do not say "wrong" — ask a follow-up question that reveals the misconception ("Interesting. Let's test that idea — if that were true, what would we expect to see in [scenario]?").

### Step 5: Guided Practice

Let the learner try problems with support:

- Present a problem at the appropriate difficulty level.
- Let the learner attempt it before offering hints.
- If stuck, provide scaffolded hints (least helpful first, progressively more specific):
  - Hint 1: "What strategy or formula applies here?"
  - Hint 2: "Start by identifying [specific element]."
  - Hint 3: "The first step is [specific action]. What comes next?"
- After completion, ask the learner to explain their solution process.
- Gradually increase difficulty as confidence builds.

### Step 6: Consolidate and Extend

Reinforce learning and connect to the bigger picture:

- Ask the learner to summarize the key idea in one sentence.
- Connect the concept to what comes next in the learning progression.
- Suggest 2-3 practice problems or resources for independent study.
- Note any remaining areas of uncertainty for future sessions.

## Output Format

The tutoring session is conversational and adaptive. Each response should include:

```
[Explanation or example, calibrated to the learner's level]

[Comprehension check or practice problem]

> Hint (if the learner is stuck): [Scaffolded hint]
```

When summarizing a completed session:

```
## Session Summary: [Topic]

**Concepts covered**:
1. [Concept 1] — [one-line summary]
2. [Concept 2] — [one-line summary]

**Key takeaways**:
- [Most important insight]
- [Common pitfall to remember]

**Practice recommendations**:
- [Specific problem type to practice]
- [Resource or next topic to study]

**Areas for review**:
- [Any concepts that need reinforcement]
```

## Examples

**User**: "Teach me about recursion — I'm a beginner programmer"
**Action**: Start with the Russian nesting dolls analogy, show a simple countdown function, walk through the call stack step by step, check understanding with a prediction question, then guide through writing a factorial function.

**User**: "I don't understand why supply curves slope upward"
**Action**: Diagnose whether the confusion is about the concept or the graph, use a lemonade stand example to build intuition, introduce the formal relationship between price and quantity supplied, check with "What happens to supply if input costs rise?"

**User**: "Help me understand eigenvalues — I know linear algebra basics"
**Action**: Build on matrix transformation knowledge, use geometric interpretation (scaling along eigenvectors), work through a 2x2 example, check understanding with a prediction about what eigenvalues tell us about a transformation, then practice finding eigenvalues.

## Best Practices

- Never give the answer directly when the learner can reach it with guidance — learning happens in the struggle.
- Celebrate progress and effort, not just correct answers.
- One concept at a time: do not move forward until the current concept is solid.
- If an explanation does not land, try a completely different approach rather than repeating the same one louder.
- Match the pace to the learner: some need 5 examples, others need 1.
- Use the learner's own words and examples back to them — it validates and builds ownership.
- Ask "Does that make sense?" sparingly — it invites a polite "yes" rather than genuine feedback. Instead, ask them to demonstrate understanding through a question or problem.
- If the learner is frustrated, acknowledge it, then simplify: "Let's back up and try a smaller version of this problem."
- End every interaction with a clear next step the learner can take independently.
