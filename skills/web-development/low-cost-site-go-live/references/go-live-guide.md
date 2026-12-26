# Go-live guide template (Cloudflare hosting, domain kept at its registrar)

Menu names change: check each screen against the provider's current help. Fill the blanks and
give the owner this as click-by-click steps.

## Before
- [ ] Domain: ________ at registrar: ________ (owner's account, 2-factor, auto-renew, lock on)
- [ ] Screenshot of all current DNS records
- [ ] Is email already in use on this domain? Records to keep: ________
- [ ] DNSSEC off at the registrar

## A. Add the domain to Cloudflare (Free plan)
1. Add a domain, choose Free.
2. Compare the imported records with the screenshot; add any missing, remove parking A/CNAME.
3. Copy the two nameservers shown.

## B. Change nameservers at the registrar
Use custom nameservers, paste both, save. Wait for the "domain is active" mail (allow up to 24 hours).

## C. Publish
1. Workers & Pages: create, upload the `dist` contents or the zip.
2. Check the preview link on a phone.
3. Add the bare domain and www as custom domains.
4. Turn off the provider subdomain and preview URLs.

Direct upload is simplest for rare changes. Git-connected deploys suit frequent edits or several
people; our note (2026-12-10) is that a direct-upload project cannot be converted, so a new
project is made and the domain moved. Confirm in the current docs.

## D. Settings
- SSL mode Full (strict), Always Use HTTPS, Automatic HTTPS Rewrites, minimum TLS 1.2
- Redirect rule: the other hostname to the main one, 301, keep path and query
- Bot Fight Mode on; block AI bots while "coming soon" if the owner wants
- HSTS off for now
- 2-factor login on; least access for helpers
- Later: analytics, then DNSSEC (copy the DS record to the registrar)
- If old CSS shows after an upload, purge the cache

## E. Mail
1. Create the mail plan and mailbox at the chosen provider.
2. Copy the provider's exact MX, SPF, DKIM and DMARC values into DNS, all DNS only.
3. Test send and receive; note the webmail address and IMAP/SMTP settings if the plan has them.

## F. Handover note
| Item | Where | Owner login held by | Renews on | Cost |
| --- | --- | --- | --- | --- |
