---
name: india-local-listings
description: >-
  Run a business listings and NAP consistency campaign for a small Indian business: one
  canonical name, address and phone record, audit of existing listings, priority order,
  copy-paste signup kit, status tracker, review request kit, tracking links and a monthly
  AI-visibility check. Use when the user says "citations for my shop", "list my business
  on directories", "fix my address on Bing or Justdial", "NAP audit", "get more local
  listings in India", or "why does ChatGPT show the wrong address".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [local-seo, citations, nap, india, directories, reviews]
---

# India Local Listings

## When to use
A shop, trader or local service in India needs to be found on Google, maps, directories and AI assistants. Works with or without a website. For generic theory use `local-citations`; this is the working method.

## Rules that always apply
- Saving a profile, submitting a form, posting or replying needs the owner's yes for that exact action.
- Claude does not type passwords, read OTPs, solve human checks, or accept a site's terms without the owner's approval for that site. Plan a short session with the owner for those.
- "Live" means the public page was opened and read, not that the dashboard says saved.

## Step 1: Canonical record
Write every field once (template in `references/templates.md`) and copy from it, never from memory. Include a "Never publish" list: licences not yet held, export claims without the registration for it, "best" or "premium", health claims, changing prices, unconfirmed delivery promises or payment modes. Directory forms invite all of these.
- Use a business email, never a staff member's personal one, or the listing cannot be handed over.
- No website yet: decide the domain first. Editing many listings later is the expensive part, and some sites need a support ticket to change a URL. Never invent a URL or leave a fake one.

## Step 2: Audit what already exists (before creating anything)
A duplicate is worse than a missing listing. Search the name, the correct phone, known wrong or old phone numbers, the tax number and the owner's name.
- Record per site: name, address, phone, website, problems, and who can fix it (owner or claim needed).
- Keep a "Not the same business" list: similar names in other areas or cities. Do not claim or edit them.
- Compare the public page, not the dashboard. A verified Bing listing showed a wrong public address while the dashboard showed the correct, locked one.
- Write "not checked" where a page could not be read.

## Step 3: Priority order
| Order | Sites | Why |
| --- | --- | --- |
| 1 | Google Business Profile, fixed first | Everything else copies from it; a wrong value spreads |
| 2 | Bing Places | Can import from Google, so a clean Google profile saves work |
| 3 | Apple Business Connect | Apple Maps and Siri |
| 4 | Existing India marketplaces and directories (IndiaMART, Justdial, Sulekha, TradeIndia) | Correct these before adding new ones. Expect sales calls |
| 5 | WhatsApp Business profile, OpenStreetMap, Mappls, HERE, Foursquare | Map and place data |
| 6 | General directories and social profiles | Best after the website is live |

- Add 2 to 4 new listings a week, not thirty in a day.
- Create a social profile only when it will be filled and kept. Check the handle is not another business's.
- Skip: directories whose domain or certificate is broken, export marketplaces for a domestic business, classifieds that expire, forms asking for the owner's PAN card or ID just to list, and paid plans sold for "dofollow" links.
- Open each URL before adding it to the plan. A 403 to a script can be bot protection, not a dead site.

## Step 4: Sign up and track
Give the owner the signup kit, grouped into "needs the phone (OTP)" and "5 minutes, no OTP". Update the tracker the same day with the public URL and the state found. Re-read after a fresh page load.
- A name edit on Google can trigger re-verification: do not change punctuation for neatness.
- Category or KYC changes can sit pending; record that as pending, not done.

## Step 5: Reviews
Ask every customer the same way, the same day. Do not screen for happy customers first, offer anything in return, or write reviews for the business (Google review policy as noted 2026-12-22: re-check on Google's official page). A steady 2 or 3 a month is a sensible aim for a small shop. Reply within a day or two. Messages and counter QR: `references/templates.md`.

## Step 6: Tracking links
UTM tags on profile buttons only, all lowercase with hyphens. Plain URL on directories so listings stay identical. Never tag links inside the own website. Calls from a profile are not visible in site analytics; read the profile's own performance report.

## Step 7: Monthly check
- Re-open each live listing; fix drift in name, address, phone, hours (including holiday hours).
- AI check: ask a few assistants for the business by name and by "category near area"; log what address and phone each shows.
- Trace a wrong answer to its source. Research noted 2026-12-22 (third party, not official, re-check): Google AI answers draw on the Google profile; ChatGPT and Copilot lean on Bing for Indian shops; Siri uses Apple Maps. Yelp did not list Indian businesses when checked that day.
- After syncing a fix, recheck the public page a week later before raising a support ticket.

## Inputs to ask the owner first
- Which number, address and hours are correct today, and which old ones exist.
- Payment modes, delivery and holiday closures.
- Which accounts they already hold and can sign in to.

## Common mistakes seen
- Old or one-digit-wrong phone number still on a social page.
- Marketplace showing its own call number, or no street address.
- "Premium", health or "nationwide" wording left on old profiles.
- Website field still pointing to a marketplace after the site went live.
- Directory computing a wrong "years in business".
- Auto-created listing with a shortened name, unclaimed.
- Supplied banner images carrying a wrong phone number: check images, not only text.

## Output
Canonical record, audit table with "fix first" ranking, signup kit, tracker (.xlsx), review kit, link table, monthly check log, and a short list of what only the owner can do.

## Related Skills
`local-citations`, `gbp-optimization`, `review-management`, `ai-local-search`, `utm-link-generator`, `office-files-playbook`
