---
name: wp-hacked-site-repair
description: >-
  Guide a non developer, one small step at a time, through cleaning hacked WordPress
  sites and fixing broken ones on cPanel hosting, without ever logging in: injected code,
  spam links and comments, unknown files, HTTP 500 and 403, blank pages, wrong canonicals,
  redirects, robots.txt, open directory listings. Works from a downloaded site copy
  (files and database) scanned offline, then gives exact click by click steps.
  Use when the user says "my site is hacked", "clean this site", "remove spam links",
  "fix the 500 errors", "security fixes", "malware on WordPress", or works a website fix list.
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [wordpress, security, malware, cpanel, technical-seo, beginner]
---

# WordPress hacked and broken site repair (beginner guided)

The person doing the hands on work is not a developer. Claude never logs in. Claude reads a
copy of the site offline, finds the problems, prepares the fixes, and walks the person
through applying them on the live site, then checks the result from outside.

## Hard rules

- Never log in anywhere. Never ask for passwords, keys or tokens. Never write them into a file.
- Never send email or messages. Draft them; the person sends.
- Backup before every change on the live server. Before anything irreversible (deleting files,
  users, database rows) say exactly what will be removed and confirm a backup exists.
- On the local machine delete nothing: move to an `_archive/` folder.
- Install nothing without asking.
- If something is beyond a beginner (root access, server wide infection, reinfection after a
  clean), stop and write the exact request for the hosting company.

## Token budget (keep it cheap)

- Run `scripts/scan_site_copy.py` on a site copy. It writes a full report to a file and
  prints only a short summary. Read the summary; open the report only at the lines you need.
- Never paste whole files, database dumps or crawl JSON into the chat. Use grep with a pattern
  and `head`.
- One site at a time. Reuse the playbook sections in `references/fix-playbooks.md` by letter
  instead of rewriting steps; per site runbooks only hold what is specific to that site.
- Check results from outside with a plain HTTP fetch of 2 to 5 pages first; run a full crawl
  only once, at the end of a site.

## Workflow per site

1. **Evidence.** Read what is already known about the site (fix list item, crawl findings).
   Check the affected pages with `python -I scripts/memscan.py <url> [<url> ...]` to confirm
   the problem is still there. Never open an infected page in a normal browser.
2. **Backup and copy.** Person follows `references/cpanel-basics.md` section 1 (backup) and
   saves the home directory `.tar.gz` and the `.sql.gz` files in a local `site-copies/` folder.
3. **Scan the copy.** Extract into a new empty folder (untrusted data), then run
   `python -I scripts/scan_site_copy.py <extracted-folder> [<dump.sql.gz> ...] --out <report.md>`.
   The script first blanks DB passwords and salts in every `wp-config.php` of the copy.
4. **Plan.** Map each finding to a playbook letter in `references/fix-playbooks.md`. Write the
   site runbook: order is backup, remove injected code and files, update core, plugins and
   themes and remove unused ones, change all passwords and salts, security plugin and scan,
   harden, then the technical SEO fixes.
5. **Guide.** Give ONE step (or a very small group) at a time: where to click, what to type,
   what they should see, how to check, what to do if it does not match. Explain each new term
   in one line the first time. Wait for the report back.
6. **Verify.** Run `scripts/memscan.py` on the affected pages again (no output means no sign
   found, not proof that the site is clean); then a full re-crawl. Mark the status table
   only after the new data shows the problem gone.

## Shared server rule

Sites on the same hosting account or server can infect each other. When one site is hacked,
scan every site in the same home directory backup, and change passwords for all of them.

## Files

- `references/cpanel-basics.md`: backup, File Manager, Errors, phpMyAdmin, PHP version,
  password changes, with beginner wording.
- `references/fix-playbooks.md`: one lettered playbook per problem type, with checks.
- `references/hosting-request.md`: what to ask the hosting company and when.
- `scripts/scan_site_copy.py`: offline scanner for an extracted site copy and SQL dumps.
- `scripts/memscan.py`: reads live pages into memory, never to disk, and lists malware signs.
  Use it only on sites the person owns or is authorised to check.
