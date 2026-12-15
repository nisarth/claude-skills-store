# When and what to ask the hosting company

Ask them when:
- the same injected code shows on sites in different accounts or servers,
- code comes back within days after a clean,
- a fix needs root access, server settings (php.ini at server level), or cron jobs you cannot see,
- the backup in cPanel fails.

Template (the person sends it, from their own email or ticket page):

Subject: Malware scan request for our hosting account(s) <account or server IP>

Hello,
Several WordPress sites on our account(s) show signs of a compromise: <one line per site with what is seen>.
Please:
1. Run a full server level malware scan on all our accounts and send us the list of infected files.
2. Tell us about any auto_prepend_file or auto_append_file setting in php.ini, .user.ini or .htaccess.
3. Tell us about cron jobs and FTP or SSH users on our accounts.
4. Tell us the PHP version each site runs and whether it changed recently.
5. Keep a full backup of every site from before today.
Thank you.

Save their reply next to the runbooks so the file list can be used.
