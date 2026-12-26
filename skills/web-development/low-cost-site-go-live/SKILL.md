---
name: low-cost-site-go-live
description: >-
  Build or rescue a small brochure, charity or shop-demo website at the lowest running cost
  and hand it to a non-technical owner: confirmed-facts file, needed-from-client list,
  static build and zip, hosting choice, click-by-click go-live guide, DNS and email safety,
  post-launch checks and handover. Use when the user says "cheapest way to put this site
  online", "website for a trust or NGO", "take the site live", "coming soon page", "move
  nameservers to Cloudflare", "set up email on the domain", or "hand over the website".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [web-development, static-site, hosting, dns, email, handover]
---

# Low-Cost Site Go-Live

## When to use
A small site with rare changes and an owner who will not maintain software. If the owner must edit often or sell online, use `website-build-playbook` instead.

## Step 1: Two files before design
- **Confirmed facts**: the only source for names, registrations, address, contacts, office bearers, bank details, privacy rules. Each with source document or "approved by owner, date".
- **Needed from client**: what is missing, plus checks the owner must make (read back bank details, test-scan payment and map QR codes, confirm the map pin).
Where documents disagree (two registration numbers, an account under a different legal entity than the one collecting funds), flag it and ask; do not pick one.

## Step 2: Choose the stack
| Need | Choice |
| --- | --- |
| Brochure or charity pages, rare edits | Static HTML from a small generator script, free static hosting |
| Forms, first launch | Buttons that open the visitor's email app, no server |
| Forms, later | Hosting's serverless function or a form service |
| Donations or payments, later | Indian payment gateway button or page; needs the entity's own documents |
| Owner-edited content or a shop | CMS or WordPress, with its monthly cost and updates |
The aim: the only yearly cost is the domain. Do not add paid shared hosting or a CMS the site does not need. For a sales pitch, a static clickable demo on free staging gets design approval before any real build.

## Step 3: Build
- One source folder; a script writes `dist/` and a dated zip. Upload only `dist/`, never source, notes or client documents.
- Two builds: preview (missing facts visibly marked) and launch (each marker becomes honest wording such as "shared on request", never an invented value).
- Staged launch if content is not approved: every URL and the 404 show "coming soon" with a noindex robots meta tag and an `X-Robots-Tag: noindex` header. Do not also disallow the site in `robots.txt`: a crawler that cannot fetch the page never sees the noindex. Remove both for the real launch and add the sitemap.
- Never publish invented reviews, numbers or impact figures.

## Step 4: Ownership
Domain, hosting and mailbox accounts in the owner's name, email and payment method, with 2-factor login and auto-renew on. You get member access. Never register a client domain in your own account. Buying, account creation and terms are done or approved by the owner.
Compare registrars on renewal price over 5 years, not the first-year offer (check live prices).

## Step 5: Domain, hosting, mail
Follow `references/go-live-guide.md`. Key points:
- Lower DNS risk: list every existing record before touching nameservers. Turn DNSSEC off at the registrar first; turn it on again only at the very end.
- Delete only parking records. Copy MX, SPF, DKIM, DMARC and verification TXT across before the switch, or mail stops.
- Mail records stay "DNS only", never proxied. Ignore a mail panel's "DNS not pointing to us" warning if the records are correct; do not switch nameservers back.
- Pick one address (www or bare) and 301 the other, keeping path and query.
- Turn off extra public copies (default preview and provider subdomains).
- Leave HSTS off until the site is stable; it is hard to undo.

## Step 6: Verify on the live domain
- Public DNS shows the new nameservers (changes can lag the dashboard).
- http and the other hostname redirect to the main address with path kept.
- 404 page, headers, robots and noindex state match the intended stage.
- Every page on a phone; no console errors, no broken links, no sideways scroll.
- Send mail in and out of the new mailbox; check it does not land in spam.
Log "live status" with date and what was actually checked.

## Step 7: Hand over
A plain guide: what is where, who owns each account, renewal dates, running cost, how to update (rebuild, upload, roll back), and what is still pending. No passwords in the guide. Offer privacy policy before forms or payments collect personal data.

## Free-tier facts (checked 2026-12-08, re-check on the official pages)
- Cloudflare Pages Free: up to 20,000 files a site, 500 builds a month (developers.cloudflare.com/pages/platform/limits).
- Pages Functions count against the Workers Free limit of 100,000 requests a day (developers.cloudflare.com/pages/functions/pricing).
- Zoho Mail Forever Free: up to 5 users, 5 GB each, 25 MB attachments, one domain, web and Zoho app only, no IMAP/POP (zoho.com/mail/zohomail-pricing.html).
- Read the host's current terms on commercial use before launch.

## Rescuing an existing site
- Find out who holds the domain, hosting and mail accounts before changing anything.
- Take a copy of the files and a record of all DNS entries first.
- Keep the old site reachable until the new one passes Step 6.

## Common mistakes seen
- Domain bought at a different registrar than planned: keep it there and move only nameservers.
- Parking records left in DNS after import.
- Provider subdomain left public beside the real domain.
- A personal email left on the site after the domain mailbox existed.
- Claiming "live" before public DNS had updated.

## Output
Facts file, needed list, `dist/` and zip, go-live guide, live-status log, handover note.

## Related Skills
`website-build-playbook`, `site-launch-checklist`, `domain-strategy`, `email-deliverability`, `quality-gate`
