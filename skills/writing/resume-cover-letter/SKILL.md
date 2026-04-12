---
name: resume-cover-letter
description: >
  Write and optimize resumes and cover letters tailored to specific job descriptions.
  Trigger with "write a resume", "update my CV", "cover letter for",
  "tailor my resume to", "ATS optimize", "help me apply for",
  or when the user needs job application materials that highlight
  achievements and pass applicant tracking systems.
tags:
  - writing
  - career
  - resume
  - job-application
arguments:
  - name: type
    description: "Document type: resume, cover-letter, or both (default: both)"
    required: false
  - name: job_description
    description: "The target job description or URL to tailor to"
    required: false
  - name: experience_level
    description: "Experience level: entry, mid, senior, executive (default: mid)"
    required: false
---

# Resume and Cover Letter Writing

Write and optimize resumes and cover letters that are tailored to specific job descriptions, highlight quantified achievements, and pass applicant tracking systems (ATS).

## Workflow

### Step 1: Gather Inputs

Collect the information needed to build effective application materials:

- Request the target job description (full text preferred over just the title).
- Ask for the user's current resume or a summary of their experience.
- Identify the user's career level: entry, mid, senior, or executive.
- Note the industry and function (software engineering, marketing, finance, etc.).
- Ask about specific achievements, metrics, or projects they want to highlight.
- Determine if there are employment gaps or career changes that need framing.

### Step 2: Analyze the Job Description

Extract requirements to guide tailoring:

- Identify must-have qualifications vs. nice-to-haves.
- Extract key skills, technologies, and competencies mentioned.
- Note the company's values and culture signals from the language used.
- List action verbs and terminology the employer uses (mirror these in the resume).
- Identify the 3-5 most important requirements to emphasize in the application.

### Step 3: Write the Resume

Build or rewrite the resume with ATS optimization:

**Header**
- Full name, professional title, location (city/state only), phone, email, LinkedIn URL.
- No photo, no age, no marital status.

**Professional Summary (3-4 lines)**
- Years of experience + domain + key strength + signature achievement.
- Incorporate the job title and 2-3 keywords from the description.

**Experience (reverse chronological)**
- Company name, title, dates (month/year).
- 3-5 bullet points per role, each following the formula: Action verb + task + result with metric.
- Prioritize bullets that match the job description requirements.
- Quantify wherever possible: revenue, percentages, team size, time saved, users served.

**Skills Section**
- Match skill keywords exactly as they appear in the job description.
- Group by category: languages, frameworks, tools, methodologies, certifications.
- Include both spelled-out terms and acronyms (e.g., "Search Engine Optimization (SEO)").

**Education**
- Degree, institution, graduation year. GPA only if above 3.5 and less than 5 years post-graduation.
- Relevant coursework or honors only for entry-level candidates.

**Optional Sections**
- Certifications, publications, speaking engagements, volunteer work — only if relevant to the role.

### Step 4: Write the Cover Letter

Draft a compelling cover letter that complements (not repeats) the resume:

**Opening paragraph**: State the role, how you found it, and a one-sentence hook (a specific achievement or connection to the company's mission).

**Body paragraph 1**: Address the top requirement from the job description with a concrete example demonstrating that capability. Use the STAR format (Situation, Task, Action, Result).

**Body paragraph 2**: Address a second key requirement or demonstrate cultural fit. Connect your experience to the company's specific challenges or goals.

**Closing paragraph**: Reaffirm enthusiasm, state availability, and include a specific call to action (e.g., "I welcome the opportunity to discuss how [specific skill] can support [company goal]").

Keep the cover letter under 400 words and one page.

### Step 5: ATS Optimization

Ensure the documents pass automated screening:

- Use standard section headings (Experience, Education, Skills — not creative alternatives).
- Avoid tables, columns, headers/footers, images, and text boxes.
- Match keywords verbatim from the job description.
- Use standard fonts and formatting that parse cleanly.
- Save as .docx or plain text unless PDF is specifically requested.
- Spell out acronyms at least once alongside the abbreviation.

## Output Format

```
# [Full Name]
[Title] | [Location] | [Phone] | [Email] | [LinkedIn]

## Professional Summary
[3-4 line summary tailored to the target role]

## Experience

### [Job Title] — [Company Name]
*[Start Date] - [End Date]*
- [Achievement bullet with metric]
- [Achievement bullet with metric]
- [Achievement bullet with metric]

## Skills
**[Category]**: [Skill 1], [Skill 2], [Skill 3]

## Education
**[Degree]** — [University], [Year]

---

# Cover Letter

Dear [Hiring Manager / Hiring Team],

[Opening paragraph — hook + role + company connection]

[Body paragraph 1 — top qualification with STAR example]

[Body paragraph 2 — secondary qualification or cultural fit]

[Closing paragraph — enthusiasm + CTA]

Sincerely,
[Full Name]
```

## Examples

**User**: "Tailor my resume to this senior frontend engineer role at Stripe"
**Action**: Analyze the Stripe JD for key skills (React, TypeScript, performance, design systems), reorder and rewrite bullets to emphasize matching experience, add relevant keywords to the skills section.

**User**: "Write a cover letter for a product manager role — I'm transitioning from engineering"
**Action**: Frame engineering experience as a strength (technical credibility, data-driven decisions), address the career change directly, highlight transferable skills with specific examples.

**User**: "I have a 2-year employment gap — help me address it"
**Action**: Use a functional or hybrid resume format, emphasize skills and projects over chronology, address the gap briefly and positively in the cover letter (caregiving, education, personal project).

## Best Practices

- Every bullet point should answer "So what?" — impact matters more than responsibilities.
- Tailor aggressively: a generic resume sent to 100 jobs loses to a tailored one sent to 10.
- Never fabricate experience or inflate metrics — integrity is non-negotiable.
- Use present tense for current roles, past tense for previous roles.
- Keep the resume to one page for under 10 years of experience, two pages for senior/executive.
- The cover letter should tell a story the resume cannot — motivation, context, and personality.
- If the user has no metrics, help them estimate reasonable ones ("managed a team of ~5" is better than "managed a team").
- Test ATS compatibility by imagining the resume as plain text — if the structure breaks, fix it.
