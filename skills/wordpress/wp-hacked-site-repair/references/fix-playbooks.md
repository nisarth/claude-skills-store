# Fix playbooks

Each playbook: what it is, steps, check. Always do cPanel backup (cpanel-basics.md section 1) first.
Per site runbooks refer to these by letter, for example "Playbook B".

## A. HTTP 500 or "There has been a critical error"

Cause: a PHP crash, almost always one plugin or the theme, often after a WordPress or PHP update.
1. Find the culprit: the WordPress "Your Site is Experiencing a Technical Issue" email, or cPanel Errors / `error_log` (cpanel-basics 3). The path `/wp-content/plugins/<name>/` names it.
2. If the scanner report lists a plugin as old or abandoned, it is the first suspect.
3. Switch that plugin off: WordPress, Plugins, **Deactivate**. If admin does not load: rename its folder (cpanel-basics 5).
4. Check a broken page. Fixed: update the plugin, or replace it with a maintained one, or keep it off if the site does not need it. If the plugin printed content (columns, slider), Claude prepares replacement content or a small fix.
5. If no plugin is named and the error points to the theme: ask Claude for a patched theme file.
- Check: the page answers 200 and the footer shows. Then full re-crawl.

## B. Code injected before the page (`<script>` before `<!DOCTYPE html>`, also in robots.txt)

Cause: a hacked PHP file that runs before WordPress, usually one of: `index.php`, `wp-config.php`, `.htaccess` (php_value auto_prepend_file), `.user.ini` or `php.ini` (auto_prepend_file), `wp-content/mu-plugins/`, the theme's `functions.php` or `header.php`, or a fake plugin. robots.txt being affected means it runs for every request, so look first at prepend settings, index.php, wp-config.php and mu-plugins.
1. Claude scans the copy and names the exact file and line.
2. Safety copy of that file (rename to `.bak-<date>`), then remove only the injected lines (Claude gives the exact text to remove), or upload a clean file Claude prepared.
3. For WordPress core files (`wp-admin/`, `wp-includes/`, root `wp-*.php`) that differ from the official ones: reinstall core in WordPress, Dashboard, Updates, **Re-install version x**.
4. Also clean the DATABASE: injected JavaScript is often stored in post content, SEO plugin fields (meta, Open Graph and Twitter descriptions in `wp_postmeta`) and widgets (`wp_options`, `widget_block`). Search the dump for `_0x`, `fromCharCode`, `atob(`, `eval(` and any strange domain, then clean each page, SEO field or widget (or one SQL statement per field, after backup).
5. Continue with Playbook P (after a hack).
- Check: `view-source:` of any page starts with `<!DOCTYPE html>`; `/robots.txt` starts with `User-agent`; no page contains `_0x` or the bad domain.

Warning for whoever checks infected sites: do not open them in a normal browser or on a phone. Fetch pages into memory with a script, and print snippets with brackets swapped, or the antivirus will quarantine the files (that is also a useful sign: check Windows Security, Protection history, for flagged saved pages).

## C. Hidden spam link in the page (casino, pharmacy, a hidden div)

1. Claude finds where it lives: a theme file (header.php, footer.php, functions.php), a widget, or the database (`wp_options`, `wp_posts`). Search term is the class or domain from the evidence.
2. File: safety copy, remove the lines Claude names. Widget: Appearance, Widgets, remove. Database: Claude gives one SQL statement to run in phpMyAdmin (after backup).
3. Continue with Playbook P.
- Check: view source of the page, Ctrl+F for the class name and the spam domain: not found.

## D. Spam comments

1. WordPress, Comments. Click **Spam** filter or search the spam word. Tick the box at the top to select all on the page, Bulk actions, **Move to Trash**, Apply. Repeat per page. For hundreds, Claude gives one SQL statement (after backup) that moves them to trash status.
2. Turn comments off: Settings, Discussion, untick "Allow people to submit comments on new posts", Save. For existing pages: Pages, select all, Bulk actions, Edit, Comments: **Do not allow**, Update.
3. Empty the comment trash only after the check.
- Check: the page shows no comment list; view source has no spam link.

## E. Unknown file in the site (for example a "Hacker" page, switcher.php)

1. Note the full path. Search the site for links to it (Claude does this in the copy).
2. Rename the file to `<name>.disabled` first; after the check, move it out (after backup it may be deleted on the server).
3. If it sits in an unused theme: delete the whole unused theme in Appearance, Themes (keep the active theme and one default theme).
4. Remove the links Claude found (menu, widget or page).
- Check: the address answers 404; no page links to it.

## F. Blank page or wrong address versions (http, non www)

Goal: every version (http, https, www, non www) sends a 301 redirect to ONE address.
1. WordPress, Settings, General: WordPress Address and Site Address both use the chosen https address.
2. `.htaccess` in the document root: Claude gives the redirect block to paste at the very top (above `# BEGIN WordPress`). Safety copy first.
3. Menus: Appearance, Menus, fix any link that uses http or the other host.
- Check: each version of the address lands on the chosen https address with the full page.

## G. Wrong canonical (all pages point to one URL)

1. In the SEO plugin (Yoast, Rank Math, All in One SEO), find the global or homepage canonical setting and clear it. Also check each page's Advanced tab is empty.
2. If a theme file prints a fixed canonical, Claude names the file and line to remove.
3. Settings, General: both addresses on https.
- Check: view source of a product page: `rel="canonical"` shows that page's own https address.

## H. SEO plugin output stopped (no meta description, no schema)

1. Plugins: is the SEO plugin there and active? If deactivated, activate. If missing, reinstall the same plugin (its settings are still in the database).
2. Check its sitemap loads, and robots.txt names that sitemap.
- Check: view source shows `meta name="description"` and `application/ld+json`.

## I. 403 Forbidden on normal pages

1. Look in `.htaccess` for `Deny`, `RewriteRule ... [F]`, or `<FilesMatch "\.php$">` blocks; and in a security plugin's firewall rules.
2. Claude marks the exact rule. Safety copy, then remove or narrow it so only admin and system files stay protected.
- Check: product pages answer 200.

## J. robots.txt blocks pages

1. If a real file `robots.txt` exists in the document root: edit it. Otherwise edit it in the SEO plugin (Tools or File editor).
2. Delete only the named line (for example `Disallow: /liner-`).
- Check: `/robots.txt` no longer has the line.

## K. Broken links that contain raw PHP (`<?php echo site_url(); ?>`)

1. Claude finds where the text is (page content in the database, or a widget). PHP cannot run inside page text.
2. Edit the page (Code editor or Text tab), replace each link with the real address Claude lists.
- Check: every Read More link opens the right page.

## L. Bare image attachment pages

1. SEO plugin setting: Yoast: Settings, Advanced, Media pages, off. Rank Math: General, Links, Redirect Attachments on. All in One SEO: Search Appearance, Image SEO / Media, redirect attachment URLs to the attachment or parent.
- Check: an example attachment address redirects.

## M. Open directory listing ("Index of /")

1. `.htaccess` in that folder (create it if missing): add the line `Options -Indexes`.
2. Or cPanel, search `Directory Privacy` / `Indexes`, choose "No Indexing".
3. Then decide with the owner: real site, redirect to the main site, or parked page.
- Check: the address no longer shows a file list.

## N. Text typo on pages

Edit each page in WordPress, Ctrl+F the wrong word, fix, Update. Check: Ctrl+F on the live page.

## P. After any hack (do all, in this order)

1. Updates: Dashboard, Updates: WordPress core, then all plugins, then themes. One at a time, check the home page after each.
2. Remove unused plugins (Deactivate, then Delete) and unused themes (keep the active one and one default theme).
3. Users: remove administrator accounts nobody recognises (after backup). Write down which.
4. Passwords and salts: cpanel-basics section 8, for every site on the same account.
5. Security plugin: ask before installing. A free scanner (for example Wordfence or Sucuri Security) then run a full scan; send Claude the list of flagged files (names only).
6. Harden: in wp-config.php add `define( 'DISALLOW_FILE_EDIT', true );` above the line "That's all, stop editing". `.htaccess` add `Options -Indexes`. Comments off where not needed (Playbook D step 2).
7. Re-scan from outside after 2 to 3 days: if the code is back, there is a hidden backdoor or a server level infection; send the hosting request.

## Q. Mixed content (http files on an https page)

1. Install nothing yet. In WordPress, Settings, General: both addresses on https.
2. Theme Customizer (Appearance, Customize): re-select the logo and any header image so they save with https.
3. Menus: change menu links that start with `http://` to `https://`.
4. For old links inside page text: a search and replace plugin (ask before installing, for example Better Search Replace): replace `http://www.<domain>` with `https://www.<domain>` (dry run first, backup first).
- Check: view source, Ctrl+F `src="http://` finds nothing for the site's own files.

## R. Security headers missing

1. `.htaccess` (safety copy first): paste the header block the developer prepares (X-Content-Type-Options, Referrer-Policy, X-Frame-Options, Strict-Transport-Security only after https works on every address).
2. Or a security plugin that sets headers.
- Check: a header check tool or the developer confirms the headers are sent.

## S. XML sitemap problems (missing, lists http, redirecting, dead or attachment URLs)

1. Use one sitemap only: the SEO plugin's (Yoast, Rank Math, All in One SEO) or WordPress's own `wp-sitemap.xml`. Switch off any second sitemap plugin.
2. Fix the addresses first (Playbooks F and Q); the sitemap then lists https URLs by itself.
3. Exclude attachment pages, demo pages and slider items in the SEO plugin's sitemap settings.
4. robots.txt: one line `Sitemap: https://<preferred address>/<sitemap file>`; remove RSS or non existing sitemap lines.
- Check: the sitemap opens, every listed address answers 200 and no address redirects.

## T. Pages set to noindex that should be found

1. Edit the page, SEO plugin box, Advanced: set "Allow search engines to show this page" to Yes.
2. Settings, Reading: "Discourage search engines" must be unticked.
- Check: view source, no `noindex` in the robots meta line.

## U. Canonical missing or pointing to another page

1. With an SEO plugin active, every page gets its own canonical automatically. Install or activate one SEO plugin if none (ask first).
2. Clear any fixed canonical in the page's Advanced tab (Playbook G).
- Check: view source, `rel="canonical"` shows the page's own https address.

## V. Slow server response, render blocking scripts, too many files

1. Ask the hosting company for the PHP version and to use the newest one the site supports (cpanel-basics 7).
2. A cache plugin (ask first, for example the host's own cache or WP Super Cache).
3. Remove unused plugins and sliders; each adds scripts.
- Check: the developer re-measures server response; aim for under 0.8 seconds.

## W. Broken internal links and missing pages that do not answer 404

1. The site file lists the broken links and the page each sits on. Edit that page or menu and point the link at the right page, or remove it.
2. For a removed page with visitors or links: add a 301 redirect to the closest page (a redirect plugin or `.htaccess`).
3. Unknown addresses must answer 404, not the home page with 200: usually a theme or plugin redirecting all 404s to home; switch that setting off.
- Check: the links open working pages; a made up address answers 404.

## X. Not mobile ready (no viewport tag, zoom blocked)

1. The theme's `header.php` (or theme settings) must contain `<meta name="viewport" content="width=device-width, initial-scale=1">`. Do not use `maximum-scale=1` or `user-scalable=no`.
2. If the theme is not responsive at all, it needs a developer: list the site for a theme update.
- Check: view source has the viewport line; the page fits a phone screen.

## Y. Images without width and height, language attribute, hreflang

1. Images: in the editor, re-insert images so WordPress writes width and height, or a developer adds them in the theme.
2. Language: `<html lang="en">` comes from Settings, General, Site Language, and the theme's header.php must print `language_attributes()`.
3. Hreflang: remove a fixed hreflang line (theme header or a plugin) unless the site really has language versions.
- Check: view source.
