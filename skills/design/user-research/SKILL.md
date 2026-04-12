---
name: user-research
description: |
  Plan, conduct, and synthesize user research. Trigger with "user research plan", "interview guide", "usability test", "survey design", "research questions", or when the user needs help with any aspect of understanding their users through research.
  Trigger phrases: "user research plan", "interview guide", "usability test plan",
  "survey design", "research questions", "plan user interviews",
  "test this with users", "research methodology", "recruitment screener", "moderation guide"
---

# User Research Planning

Plan and structure user research: define research questions, choose methods, design interview guides, create usability test plans, draft surveys, and write recruitment screeners.

## Workflow

### Step 1: Define the Research Objective

Clarify what you need to learn:

```
### Research Brief

**Business question**: [What decision will this research inform?]
**Research question**: [What do we need to learn from users?]
**Hypothesis**: [What do we currently believe? What assumptions are we testing?]
**Decision**: [What will we do differently based on the results?]
**Timeline**: [When do we need answers?]
**Stakeholders**: [Who will use these findings?]
```

If the user cannot articulate the decision this research informs, help them clarify before designing the study. Research without a decision to inform is academic, not actionable.

### Step 2: Choose the Method

| Method | Best For | Participants | Time |
|--------|----------|-------------|------|
| **User interviews** | Understanding motivations, pain points, mental models | 5-8 | 2-3 weeks |
| **Usability testing** | Evaluating a specific design or prototype | 5-8 | 1-2 weeks |
| **Survey** | Quantifying behaviors, preferences, satisfaction | 100+ | 1-2 weeks |
| **Card sorting** | Information architecture, navigation structure | 15-30 | 1 week |
| **Diary study** | Understanding behavior over time | 10-15 | 2-4 weeks |
| **A/B test** | Comparing two specific options at scale | 1000+ | 1-4 weeks |
| **Contextual inquiry** | Observing behavior in natural environment | 5-8 | 2-3 weeks |
| **Concept testing** | Validating early ideas before building | 8-12 | 1-2 weeks |

Selection criteria:
- **Exploratory** (understand the problem): Interviews, contextual inquiry, diary study
- **Evaluative** (test a solution): Usability testing, A/B test
- **Generative** (discover opportunities): Interviews, contextual inquiry
- **Quantitative validation**: Surveys, A/B tests, analytics

### Step 3: Design the Research Plan

```
### Research Plan: [Study Name]

**Objective**: [What we will learn]
**Method**: [Selected method]
**Participants**: [Number, segment, criteria]
**Timeline**: [Key dates]
**Deliverables**: [What the output will be]

#### Recruitment
**Target profile**:
- [Criterion 1]: [Requirement]
- [Criterion 2]: [Requirement]
- [Exclusion]: [Who to exclude]

**Screener questions**:
1. [Question to qualify participants]
2. [Question to qualify participants]
3. [Question to ensure diversity]

**Incentive**: [Amount and form]

#### Session Structure
- **Duration**: [Minutes]
- **Format**: [Remote/in-person, moderated/unmoderated]
- **Tools**: [Platform, recording, note-taking]

#### Discussion Guide / Test Plan
[See Step 4]

#### Analysis Plan
- **Method**: [Thematic analysis, task success rates, etc.]
- **Output**: [Synthesis report, recommendations, presentation]
```

### Step 4: Create Research Instruments

#### Interview Guide
```
### Interview Guide: [Topic]
Duration: [X] minutes

**Introduction** (5 min)
- Thank participant, explain purpose
- Confirm recording consent
- "There are no right or wrong answers. We want to hear about your experience."

**Warm-up** (5 min)
- Tell me about your role and what a typical day looks like.
- How do you currently handle [topic]?

**Core Questions** (30 min)
1. [Open-ended question about behavior]
   - Follow-up: Can you walk me through the last time you did that?
   - Probe: What was the hardest part?

2. [Open-ended question about pain points]
   - Follow-up: How do you work around that?
   - Probe: How often does this happen?

3. [Open-ended question about needs]
   - Follow-up: What would an ideal solution look like?
   - Probe: What have you tried before?

**Wrap-up** (5 min)
- Is there anything I did not ask about that you think is important?
- Would you be open to a follow-up session?
```

#### Usability Test Plan

Structure each task with: scenario (realistic user goal), success criteria, metrics (completion, time, errors, satisfaction), and moderator observation notes. Include post-task questions:
- How easy or difficult was that? (1-5 scale)
- What would you expect to happen next?
- Was anything confusing?

Include post-session questions about overall experience and comparison to current tools.

#### Survey Design

Structure surveys with: estimated completion time, sections by topic, a mix of closed-ended questions (single select, multi-select, Likert scales) and open-ended follow-ups. Example question types:
1. [Closed-ended question] (Single select / Multi-select / Likert)
   - Option A
   - Option B
   - Option C
   - Other (specify)

2. [Rating scale question] (1-5 or 1-7)
   Strongly disagree ... Strongly agree

3. [Open-ended follow-up]
   "Please explain your answer."
```

### Step 5: Prepare for Execution

Checklist before starting:
- [ ] Research plan reviewed by stakeholders
- [ ] Recruitment screener distributed
- [ ] Participants scheduled with calendar invites
- [ ] Recording consent forms prepared
- [ ] Discussion guide or test plan piloted (run 1 practice session)
- [ ] Note-taking template ready
- [ ] Observer guide distributed (if others are watching)

## Examples

### Example 1: Interview Planning
**User**: "Plan user interviews about our search experience."
**Response**: Define the research question (how do users search, what frustrates them, what would improve their experience). Design a 45-minute interview guide with warm-up, behavior questions, pain point exploration, and ideal-state questions. Write a recruitment screener targeting users who search frequently.

### Example 2: Usability Test
**User**: "Create a usability test plan for our new checkout flow."
**Response**: Define 4-5 realistic tasks (add item, apply coupon, change shipping, complete purchase). Write natural scenarios. Set success criteria for each. Include post-task satisfaction ratings and a System Usability Scale at the end. Plan for 6 sessions over 3 days.

### Example 3: Survey Design
**User**: "Design a survey to understand why users churn."
**Response**: Structure with segments: usage frequency, satisfaction by feature area, reason for leaving (multiple choice + open-ended), likelihood to return, competitive alternatives used. Keep to 10-12 questions. Include logic branching based on churn reason. Target recent churners within 30 days.

## Best Practices

1. **Ask about behavior, not preferences.** "Tell me about the last time you did X" reveals more than "Would you like feature Y?" People are bad at predicting their own behavior.
2. **Do not lead the witness.** "Was that confusing?" leads to "yes." "How would you describe that experience?" lets the participant choose their own words.
3. **Five participants find 80% of usability issues.** For qualitative studies, 5-8 participants per segment is sufficient. More participants have diminishing returns.
4. **Pilot everything.** Run one test session before the real ones. You will find questions that are confusing, tasks that are too easy, or timing that is off.
5. **Separate research from design solutioning.** Research tells you what the problem is. Do not jump to solutions during the interview.
6. **Record with consent.** Recordings let you revisit exact quotes and share with stakeholders who were not present. Always get explicit consent.
7. **Debrief immediately after each session.** Capture top observations while they are fresh. Do not wait until all sessions are done.
8. **Share findings, not just reports.** Invite stakeholders to observe sessions. Seeing a user struggle is more persuasive than reading about it.
