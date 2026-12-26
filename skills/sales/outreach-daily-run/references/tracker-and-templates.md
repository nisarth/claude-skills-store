# Tracker, scoring and message templates

## Tracker columns
Lead ID | Business | Type | City and country | Website | Email | Email source (link / text) | Mailbox status (confirmed / unconfirmed / catch-all) | Finding | Score | Law checked (date) | First sent | Follow-up 1, 2, 3 | Stage (new, contacted, replied, meeting, won, lost) | Reply date | Outcome | Notes

Keep the columns the user types in across every rebuild. Sending does not change the stage.

## Priority order (tune with results)
1. Serious, visible problem (no HTTPS, not mobile friendly, very slow) and a confirmed mailbox.
2. Smaller problem (missing title or description) and a confirmed mailbox.
3. Either kind with a published but unconfirmed mailbox, within the daily quota.
Within a group, prefer smaller businesses and types that have replied before.
No website and only a phone number: put on a manual call list, not the email queue.

## First email
Subject: <2 to 4 words about the finding>

Hi <name or team>,

I looked at <website> and <one checked fact>. <Why it matters to their customers, one line.>

Want the one-page notes on fixing it?

<Your name>
<Business, address if required>
Reply "stop" and I will not write again.

## Follow-ups
- Day 3: "Did this reach the right person? Happy to send the notes."
- Day 7: one tip they can use without hiring anyone.
- Day 14: "Last note from me. The offer stands if it is useful later."

## Batch approval question
"Today: <n> follow-ups and <n> first emails from <mailbox>. Bounce rate <x>% over last <n>. List with subjects below. Send them? (yes / drafts only / remove <ids>)"

## Country rule record
Country | Rule | Official URL | Date checked | What it requires | Decision (send / skip)
