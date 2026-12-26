---
name: outreach-daily-run
description: >-
  Run a small, safe daily cold outreach routine for a freelancer or small studio: check
  replies and bounces, send follow-ups first, find and verify a few leads, qualify and
  score them, send within daily caps and warm-up, log right after sending, keep a
  suppression list and review weekly. Sending needs the user's own approved setup and an
  explicit yes. Use when the user says "daily outreach", "run today's outreach", "cold
  email routine", "find clients and email them", "follow-ups due", "too many bounces",
  "warm up the mailbox", or "outreach tracker".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [sales, cold-email, outreach, follow-up, deliverability, tracker]
---

# Outreach Daily Run

A routine, not a blaster. Volume is the last thing to raise. Early sends with high bounces and no replies usually point to spam placement, not weak wording: fix the setup before writing more copy.

## Gates before any send
1. **Consent and law.** For each recipient country, find the regulator's current rule for unsolicited business email (for example CAN-SPAM in the US, CASL in Canada, GDPR and PECR in the EU and UK). Record the rule, URL and date checked. No record means that country is skipped. Not legal advice.
2. **Approved setup.** The user owns the mailbox, chose the sending tool and set the password themselves in environment variables. Claude never types or stores it, and creates no scheduled tasks unless the user's own rules allow it.
3. **Explicit yes.** Show recipients, subjects and bodies for this batch; wait for a yes. One yes covers that batch only. Without it, create drafts.
4. **Identity and opt-out.** Real name, business address if the law asks for it, a clear way to stop.
5. **Authentication.** SPF, DKIM and DMARC present. Send a test to your own mailbox, open the original headers, expect PASS on all three and inbox placement.

## Daily order (send first, search later)
Long searches got interrupted (sleep, shutdown) and the day's sends were lost, so:
1. Pull the latest lead data. One machine at a time, or people get emailed twice.
2. Read the inbox: replies, opt-outs, bounces. **If this check fails, send nothing today.**
3. Apply the send guard.
4. Follow-ups due.
5. First emails to leads already queued.
6. Save the log and tracker immediately.
7. Only then search for new leads. Unused slots can go to the best new ones, with a yes.

## Send guard
| Check | Rule |
|---|---|
| Daily cap (all mail) | Week 1: 10. Week 2: 15. Week 3: 20. Never above 30 per mailbox |
| Raise the cap only if | Bounces under 2% and no spam placement |
| Bounce brake | Stop if over 2% of the last 100 sends bounced, however old. Restart only after the cause is fixed |
| Room for new leads | Reserve about a third (5 of 15) so follow-ups cannot use the whole cap |
| Gaps | Random, about 45 to 150 s |
| Hours | Weekdays, business hours in the recipient's time zone |
| Failures | Stop after 3 refused sends in a row |
| DNS lookup fails | Pause, and report "lookup failed", not "record missing" |

These are this routine's working limits, not provider rules.

## Find and qualify
Contact a lead only with **both**: an address the business itself publishes, and one concrete, checked problem you can fix.
1. Take addresses from clickable links or visible text. Addresses found only in hidden page code bounce far more often.
2. Verify the domain receives mail; confirm the mailbox where possible. Never send guessed addresses unless the server confirms them.
3. Unconfirmable published addresses (large mail hosts often refuse the check): allow a small quota (for example 8 a day) under the same cap and brake.
4. Hold back catch-all domains. One email per business domain.
5. Skip hiring, careers, talent and recruiting inboxes (match the word anywhere in the address, not the exact name), web agencies, booking platforms and head offices.
6. Order the queue with `references/tracker-and-templates.md`; send the strongest first.

## Emails
- Plain text, short, 2 to 4 word subject, line one states the finding, ask for interest ("want the one-page notes?").
- No links, images or tracking pixels in the first email. No fake "Re:". Claim only what you checked: no invented visits or urgency.

## Follow-ups
Day 3 short nudge, day 7 one useful tip, day 14 last note, threaded under the first. Drop any more than 14 days overdue. None to anyone who replied, opted out, bounced, is held or has moved to meeting, won or lost. Mark the step as claimed before sending and release it only if the send fails.

## Replies, bounces, suppression
| Signal | Action |
|---|---|
| Real reply (also from a colleague) | Stop sequence, alert the user, draft an answer for approval |
| "Remove me", "not interested" | Suppress the same day. Opt-out wording beats an auto-reply match |
| Bounce | Suppress, mark lost, check the source of that address |
| Out of office | Note it, sequence continues |
| "Later" | One check-in on the date they named |

Suppression applies to every command and channel. Normalise entries (www, URL, @domain) to the bare domain. If the list cannot be read, send nothing. Spam folder replies are not seen by an inbox scan: ask the user to look weekly.

## Weekly review
Sent, bounce rate, replies, positive replies, meetings, won, by business type and email version. Stop a type after about 50 sends with no reply. Change one thing at a time. Zero replies over 150 sends means check inbox placement first.

## Privacy
Lead data, trackers and logs stay private: never in a public repository or a shared skill.

## Output
Sent (first and follow-up), bounces, new replies needing an answer, guard status, what was skipped and why, tomorrow's queue.

## Related Skills
`cold-email-deliverability`, `sales-outbound-sequence`, `sales-outreach-personalization`, `sales-icp-definition`, `cold-email-subject-line-tester`, `draft-outreach`
