---
name: academic-paper
description: >
  Structure and draft academic papers with proper sections, citations,
  and scholarly conventions. Trigger with "write an academic paper",
  "draft a research paper", "structure my paper on", "help with my thesis",
  "write an abstract for", "literature review on", or when the user
  needs assistance with scholarly writing and citation management.
tags:
  - writing
  - academic
  - research
  - citations
arguments:
  - name: topic
    description: "Research topic or thesis statement"
    required: true
  - name: section
    description: "Specific section to work on: abstract, intro, lit-review, methodology, results, discussion, or full"
    required: false
  - name: style
    description: "Citation style: APA, MLA, Chicago, IEEE, Harvard, or Vancouver (default: APA)"
    required: false
  - name: field
    description: "Academic discipline: STEM, social sciences, humanities, business"
    required: false
---

# Academic Paper Writing

Structure and draft academic papers following scholarly conventions. Covers all standard sections from abstract through references, with discipline-appropriate citation practices and argumentation.

## Workflow

### Step 1: Define the Research Framework

Establish the paper's foundation before writing:

- Clarify the research question or thesis statement.
- Identify the academic discipline and target journal or audience.
- Confirm the required citation style (APA 7th, MLA 9th, Chicago, IEEE, etc.).
- Determine which sections are needed and any length constraints.
- Ask about existing research, data, or notes the user wants to incorporate.

### Step 2: Literature Review

Build the scholarly context (if requested or writing the full paper):

- Organize sources thematically rather than chronologically.
- Identify the major schools of thought or approaches in the field.
- Highlight the gap in existing literature that the paper addresses.
- Synthesize findings across sources — compare, contrast, and connect.
- Use reporting verbs appropriate to the discipline ("Smith (2023) argues..." vs. "Smith (2023) found...").
- Ensure each cited work connects to the paper's research question.

### Step 3: Draft by Section

Write each section following academic conventions:

**Abstract (150-300 words)**
- One sentence each: background, objective, methods, results, conclusion.
- Include keywords (5-7 terms) below the abstract.
- Write this last, even though it appears first.

**Introduction**
- Open with broad context, narrow to the specific problem.
- State the research question or hypothesis explicitly.
- Preview the paper's contribution and structure.
- End with a clear thesis or purpose statement.

**Methodology**
- Describe methods in sufficient detail for replication.
- Justify methodological choices with citations to established methods.
- Address limitations proactively.
- For qualitative work: describe data collection, sampling, and analysis procedures.
- For quantitative work: specify variables, instruments, sample size, and statistical tests.

**Results**
- Present findings without interpretation.
- Use tables and figures for complex data; reference them in text.
- Report statistical results with proper notation (p-values, confidence intervals).
- Organize by research question or hypothesis.

**Discussion**
- Interpret results in the context of existing literature.
- Address whether findings support or contradict the hypothesis.
- Discuss practical and theoretical implications.
- Acknowledge limitations honestly and specifically.
- Suggest directions for future research.

**Conclusion**
- Restate the main finding and its significance in 1-2 paragraphs.
- Avoid introducing new information.
- End with the broader impact or call for action.

### Step 4: Citations and References

Manage references according to the specified style:

- Format in-text citations correctly for the chosen style.
- Build the reference list with all cited works, formatted consistently.
- Verify that every in-text citation has a corresponding reference entry and vice versa.
- Use placeholder brackets [Author, Year] for sources the user needs to provide.

### Step 5: Polish for Scholarly Standards

Final review for academic quality:

- Check hedging language: claims should be proportional to evidence ("suggests" vs. "proves").
- Ensure objective, third-person tone throughout (unless the discipline permits first person).
- Verify logical flow: each paragraph should build on the previous one.
- Check that all acronyms are defined on first use.
- Confirm tables and figures are numbered, captioned, and referenced in text.

## Output Format

```
# [Paper Title]

**Authors**: [To be filled]
**Keywords**: [keyword1], [keyword2], [keyword3], [keyword4], [keyword5]

## Abstract
[150-300 words]

## 1. Introduction
[Background, problem statement, research question, thesis]

## 2. Literature Review
[Thematic synthesis of existing research]

## 3. Methodology
[Research design, data collection, analysis approach]

## 4. Results
[Findings presented without interpretation]

## 5. Discussion
[Interpretation, implications, limitations, future work]

## 6. Conclusion
[Summary and significance]

## References
[Formatted reference list in specified citation style]
```

## Examples

**User**: "Write an abstract for my paper on remote work productivity"
**Action**: Ask for key findings and methods, draft a 250-word abstract with background, objective, methods, results, and conclusion sentences, plus keywords.

**User**: "Help me structure a literature review on machine learning in healthcare"
**Action**: Organize by theme (diagnosis, treatment optimization, drug discovery), synthesize key findings, identify gaps, and connect to the user's research question.

**User**: "Draft the methodology section for my survey-based study"
**Action**: Describe survey design, sampling strategy, distribution method, response rate, and analysis approach with appropriate methodological citations.

## Best Practices

- Never fabricate citations — use placeholders and flag where the user needs to insert real sources.
- Match the writing register to the discipline: STEM papers are concise and passive; humanities papers may use first person and longer argumentation.
- Each paragraph should make one point, supported by evidence, and transition to the next.
- Distinguish between primary sources (original research) and secondary sources (reviews, meta-analyses) in the literature review.
- When the user provides data, present it faithfully — do not adjust or interpret selectively.
- Academic writing values precision over elegance: choose the exact word, even if it is technical.
- If working on a specific section, ask what the adjacent sections contain to ensure continuity.
- Flag any claims that need empirical support but currently lack a citation.
