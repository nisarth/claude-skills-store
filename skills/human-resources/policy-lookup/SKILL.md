---
name: policy-lookup
description: >
  Find and explain company policies in plain language. Trigger with
  "what's our PTO policy", "can I work remotely from another country",
  "how do expenses work", or any plain-language question about benefits,
  travel, leave, or handbook rules.
tags:
  - human-resources
  - policy
  - benefits
  - compliance
arguments:
  - name: topic
    description: "Policy topic to look up: PTO, remote-work, expenses, parental-leave, travel, etc."
    required: true
  - name: context
    description: "Additional context about the employee's situation for specific guidance"
    required: false
---

# Policy Lookup

Find and explain company policies in plain, jargon-free language. Translate handbook legalese into clear answers, provide step-by-step instructions for common processes, and flag when a question needs HR escalation.

## Workflow

### Step 1: Identify the Policy Area

Map the user's question to a policy category:

- **Time off**: PTO, sick leave, holidays, sabbatical, bereavement, jury duty
- **Remote work**: Work from home, remote locations, international remote, co-working
- **Compensation**: Pay schedule, bonus timing, equity vesting, payroll changes
- **Benefits**: Health insurance, dental, vision, 401k, FSA/HSA, life insurance
- **Leave**: Parental leave, FMLA, medical leave, personal leave, military leave
- **Expenses**: Travel, meals, equipment, professional development, software
- **Conduct**: Code of conduct, harassment policy, conflict of interest, social media
- **Performance**: Review cycle, promotion process, PIP, termination
- **Compliance**: Data privacy, security, export controls, insider trading

### Step 2: Search for the Policy

Look for the relevant policy in available sources:

1. **Company handbook or wiki**: Search for the policy document
2. **Benefits portal**: Check for benefits-specific information
3. **Shared drives**: Look for policy PDFs or documents
4. **Previous answers**: Check if this question has been answered before

If no policy document is found:
- State clearly that you could not locate the specific policy
- Provide general best practices for the topic
- Recommend the employee contact HR directly with the specific question
- Suggest where the policy might be documented

### Step 3: Translate to Plain Language

Convert policy language into a clear, actionable answer:

- **State the answer first** (yes/no/it depends), then explain
- **Use concrete examples** relevant to the question
- **Include step-by-step instructions** for any process
- **Flag exceptions** and edge cases
- **Note approval requirements** (who needs to approve, how to request)
- **Include deadlines** and timeframes

### Step 4: Check for Escalation Triggers

Flag the question for HR escalation if it involves:
- Legal compliance (FMLA, ADA, Workers' Comp)
- Harassment, discrimination, or misconduct
- Termination or performance improvement
- Requests for policy exceptions
- International employment law
- Benefit disputes or appeals
- Situations with potential legal liability

## Output Format

```
## Policy Answer: [Topic]

### Short Answer
[1-2 sentence direct answer to the question]

### Details

[Clear explanation of the policy in plain language]

#### Key Points
- [Point 1]
- [Point 2]
- [Point 3]

#### How To
1. [Step 1]
2. [Step 2]
3. [Step 3]

#### Exceptions and Edge Cases
- [Exception 1]
- [Exception 2]

#### Approval Required
- **Who**: [approver]
- **How**: [process]
- **Timeline**: [expected turnaround]

### Related Policies
- [Link or reference to related policy 1]
- [Link or reference to related policy 2]

### Need More Help?
Contact [HR team/person] at [email] for questions about [specific scenarios].
```

## Examples

**User**: "How many PTO days do I get?"
**Action**: Look up the PTO policy, explain accrual rates by tenure, note any use-it-or-lose-it provisions, explain how to request time off, and mention holiday schedule.

**User**: "Can I work from Portugal for a month?"
**Action**: Check the international remote work policy, explain tax and employment law implications, note any approval process, flag the time zone overlap requirement, and mention any country-specific restrictions.

**User**: "How do I expense a conference ticket?"
**Action**: Explain the expense policy for professional development, note pre-approval requirements, specify the reimbursement process and timeline, and list required documentation.

**User**: "What happens if I don't use all my PTO?"
**Action**: Explain rollover policy (if any), maximum accrual caps, payout on termination, and blackout periods.

## Best Practices

- Always lead with the direct answer. Do not bury the answer under context and caveats.
- Use the employee's specific situation to tailor the answer. "You've been here 3 years, so you get X" is better than listing all tenure tiers.
- When policies are ambiguous, say so explicitly. "The policy doesn't specifically address this scenario" is more helpful than guessing.
- Include the "how to" steps, not just the policy text. Employees usually want to know what to do, not just what the rules are.
- Flag when a question crosses into legal territory. PTO questions are straightforward; FMLA questions need HR involvement.
- Note the policy effective date or last update. Outdated policies create compliance risk.
- If the same question is asked repeatedly, suggest it be added to an FAQ or knowledge base.
- Avoid giving legal advice. Present the policy as written and recommend legal counsel for interpretation disputes.
- Be empathetic when the policy answer is not what the employee wants to hear. Acknowledge the situation before explaining the constraint.
- When multiple policies interact (e.g., PTO + parental leave + FMLA), explain how they stack or interact rather than citing each in isolation.
- Always provide an escalation path. Every answer should end with who to contact for follow-up.
