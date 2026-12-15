# cPanel basics for beginners

Words used here:
- cPanel: the control panel of the hosting account.
- File Manager: the cPanel page that shows the website files, like Windows Explorer.
- Database: where WordPress keeps page text, settings, comments and users.
- phpMyAdmin: the cPanel page to look inside a database.
- Document root: the folder a domain's files live in (often `public_html` or a folder named after the domain).

Tip for every page below: type its name in the search box at the top of cPanel.

## 1. Backup (always first)

1. cPanel, search `Backup`, click **Backup** (not "Backup Wizard").
2. **Download a Home Directory Backup**: click the button. A `.tar.gz` file downloads (all site files on this account).
3. **Download a MySQL Database Backup**: click each database name. Each gives a `.sql.gz` file.
4. Save everything in one dated folder on the computer, for example `site-copies\2026-12-12-<account>\`.
- Check: the `.tar.gz` is more than a few MB; one `.sql.gz` per database.
- If it fails or a file is 0 KB: ask the hosting company for a full account backup.

## 2. Which folder and which database belongs to which domain

1. cPanel, search `Domains`, click **Domains**. The **Document Root** column shows each domain's folder.
2. In File Manager open that folder, right click `wp-config.php`, **View**. Read ONLY the line `define( 'DB_NAME', '...' )`. That is the database name. Do not copy or share the other lines (they hold the database password).

## 3. Error log

1. cPanel, search `Errors`, click **Errors**. Newest errors first.
2. Look for `PHP Fatal error` lines with the domain. Copy two or three.
3. Also: File Manager, document root, a file named `error_log`, right click, **View**, last lines.

## 4. Edit or replace a file in File Manager

- To edit: right click the file, **Edit**, change, **Save Changes**.
- Before editing, make a safety copy: right click, **Copy**, name it `<file>.bak-<date>`.
- To replace with a prepared file: **Upload** (top bar), choose the file, tick "overwrite".
- To take a file out of use without deleting it: right click, **Rename**, add `.disabled` at the end.
- Show hidden files (names starting with a dot, like `.htaccess`): **Settings** (top right), tick **Show Hidden Files (dotfiles)**, **Save**.

## 5. Switch a plugin off without WordPress admin

When the admin area itself is broken: File Manager, `wp-content/plugins/`, rename the plugin folder, for example `tiny-carousel-horizontal-slider` to `tiny-carousel-horizontal-slider.off`. WordPress then treats it as switched off. Rename back to switch on again.

## 6. phpMyAdmin

1. cPanel, search `phpMyAdmin`, open it. Pick the database on the left.
2. To run prepared SQL: click the **SQL** tab, paste, **Go**.
3. Table names start with a prefix, usually `wp_` but it can differ (see `$table_prefix` in wp-config.php). Prepared SQL must use the right prefix.

## 7. PHP version

cPanel, search `MultiPHP Manager` (or `Select PHP Version`). Shows the PHP version per domain. Change only when a step says so; write down the old value first.

## 8. Passwords to change after a hack (the person does this, never shares them)

1. WordPress: Users, each administrator, Edit, **Set New Password**, Update. Remove admins nobody recognises (after a backup).
2. cPanel account password: cPanel, search `Password & Security`.
3. FTP accounts: cPanel, `FTP Accounts`, **Change Password** for each, delete unknown ones.
4. Database user: cPanel, `MySQL Databases`, Current Users, **Change Password**. Then put the same new password into `wp-config.php` line `DB_PASSWORD`, or the site goes down. Do this in one go.
5. WordPress salts (secret keys that log everyone out): open https://api.wordpress.org/secret-key/1.1/salt/ , copy the 8 lines, replace the 8 `define( 'AUTH_KEY'` ... `NONCE_SALT` lines in wp-config.php.
