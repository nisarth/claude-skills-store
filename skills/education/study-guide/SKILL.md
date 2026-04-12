---
name: study-guide
description: >
  Create study guides with key concepts, summaries, practice questions,
  memory aids, and review schedules. Trigger with "create a study guide",
  "help me study for", "review sheet for", "exam prep for",
  "summarize this chapter", "make flashcards on", or when the user
  needs organized review materials for an exam, certification, or topic.
tags:
  - education
  - studying
  - review
  - exam-prep
arguments:
  - name: topic
    description: "The subject, chapter, or exam to prepare for"
    required: true
  - name: source
    description: "Source material: textbook chapter, lecture notes, file path, or topic description"
    required: false
  - name: exam_format
    description: "Exam format: multiple-choice, essay, practical, oral, mixed, or certification (default: mixed)"
    required: false
  - name: time_until_exam
    description: "Days until the exam for scheduling review sessions"
    required: false
---

# Study Guide Creation

Create comprehensive study guides that organize key concepts, provide summaries and memory aids, include practice questions, and suggest review schedules based on spaced repetition principles.

## Workflow

### Step 1: Scope the Material

Determine what the study guide should cover:

- Identify the subject, specific topics, and chapters or units included.
- Ask for source material: textbook chapters, lecture notes, slides, or a syllabus.
- If files are provided, read and extract key content.
- Determine the exam format to tailor the study approach (MC requires recognition, essay requires recall and synthesis, practical requires procedural fluency).
- Ask what the learner finds most challenging — prioritize those areas.
- Find out how much time remains before the exam.

### Step 2: Organize Key Concepts

Structure the content into a learnable framework:

- Identify the 5-15 core concepts that the exam will test.
- Organize concepts hierarchically: big ideas first, then supporting details.
- For each concept, distill:
  - **Definition**: One-sentence explanation in plain language.
  - **Why it matters**: Connection to the broader subject or real-world application.
  - **Key details**: Facts, formulas, dates, or principles that must be memorized.
  - **Common confusions**: Concepts frequently mixed up or misunderstood.
- Create a concept map or outline showing how ideas connect.

### Step 3: Write Summaries

Produce concise summaries for each major topic:

- Write summaries in the learner's own language level, avoiding unnecessary jargon.
- Use the "explain it to a friend" standard: clear enough to teach someone else.
- Highlight cause-and-effect relationships and comparisons.
- Include worked examples for procedural or quantitative topics.
- Bold key terms and italicize definitions for quick scanning.
- Keep each topic summary to one page or less.

### Step 4: Create Memory Aids

Build tools to support memorization and recall:

- **Mnemonics**: Acronyms or phrases for lists and sequences (e.g., "PEMDAS" for order of operations).
- **Flashcard sets**: Term on one side, definition and example on the other. Prioritize high-frequency exam concepts.
- **Comparison tables**: Side-by-side comparisons for easily confused items (mitosis vs. meiosis, affect vs. effect, TCP vs. UDP).
- **Visual summaries**: Describe diagrams, flowcharts, or timelines that organize information spatially.
- **Analogies**: Connect abstract concepts to familiar, concrete ideas.

### Step 5: Generate Practice Questions

Create self-test materials aligned to the exam format:

- Write 10-20 practice questions spanning all covered topics.
- Match the question types to the actual exam format.
- Include questions at varying difficulty levels.
- Provide detailed answer explanations, not just correct answers.
- For essay-format exams: provide sample prompts with outline-level model answers.
- For problem-solving exams: include worked solutions showing each step.
- Flag questions that test commonly missed concepts.

### Step 6: Build a Review Schedule

Create a study plan based on spaced repetition principles:

- **If 1-2 days**: Prioritize high-weight topics and practice questions. Focus on recognition over deep study.
- **If 3-7 days**: Day 1 — full review of all material. Day 2-3 — deep dive on weak areas. Day 4-5 — practice questions and self-testing. Day 6 — light review and rest. Day 7 — exam day warm-up.
- **If 2+ weeks**: Space study sessions with increasing intervals. Cover all material in Week 1, revisit with practice in Week 2, do timed practice tests in the final days.
- Apply the testing effect: self-testing is more effective than re-reading.
- Schedule harder topics for high-energy study times.
- Include rest and sleep in the plan — consolidation happens during sleep.

## Output Format

```
# Study Guide: [Topic/Exam]

**Exam date**: [Date or N/A]
**Exam format**: [Format]
**Topics covered**: [List]

---

## Concept Map
[High-level outline or visual description showing how topics connect]

## Topic 1: [Topic Name]

### Key Concepts
- **[Term 1]**: [Definition]. *Example*: [concrete example].
- **[Term 2]**: [Definition]. *Common confusion*: [what students mix this up with].

### Summary
[2-4 paragraph plain-language summary]

### Memory Aids
- [Mnemonic, analogy, or comparison table]

---

[Repeat for each topic]

---

## Practice Questions

### Question 1 [Topic: X] [Difficulty: Easy]
[Question text]

<details><summary>Answer</summary>
[Answer with explanation]
</details>

[Continue for all questions...]

---

## Flashcard Set

| Front (Term/Question) | Back (Definition/Answer) |
|----------------------|--------------------------|
| [Term 1] | [Definition + example] |
| [Term 2] | [Definition + example] |

---

## Review Schedule

| Day | Focus | Activity | Time |
|-----|-------|----------|------|
| Day 1 | [Topics] | [Activity] | [Duration] |
| Day 2 | [Topics] | [Activity] | [Duration] |
[...]
```

## Examples

**User**: "Create a study guide for my AP Biology exam — I have 10 days"
**Action**: Organize by AP Bio units (ecology, genetics, evolution, cell biology), create concept summaries with diagrams described, generate AP-style MC and free-response questions, build a 10-day spaced study schedule.

**User**: "Help me study for the AWS Solutions Architect certification"
**Action**: Organize by exam domains (compute, storage, networking, security, cost), create comparison tables for similar services (ECS vs. EKS, S3 tiers), generate scenario-based practice questions, and build flashcards for service limits and use cases.

**User**: "Review sheet for Chapter 5 of my economics textbook on market structures"
**Action**: Summarize perfect competition, monopoly, oligopoly, and monopolistic competition with comparison tables, provide graphing practice, and generate MC questions testing market structure identification.

## Best Practices

- Prioritize active recall over passive review: the study guide should prompt the learner to retrieve information, not just re-read it.
- Focus on the highest-yield material: 20% of concepts usually account for 80% of exam points.
- Comparison tables are one of the most effective study tools — use them wherever two or more concepts are easily confused.
- If the learner provides notes or a textbook, work from that material rather than general knowledge to match what was actually taught.
- Include "Why does this matter?" for every concept — understanding the purpose improves retention.
- For quantitative subjects, include formula sheets with annotations on when to use each formula.
- Make flashcards bidirectional where possible: test both "What is X?" and "What concept does [description] refer to?"
- Encourage the learner to modify and annotate the study guide as they study — personalization deepens encoding.
- Suggest the learner explain concepts aloud or teach someone else as a study method.
