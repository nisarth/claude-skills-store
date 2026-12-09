# Daily runner scripts

Small PowerShell runners that make the daily routine one command each. They only create or update files in your `ops` folder and projects; they never install software, send anything or delete files.

| Script | What it does |
|---|---|
| `init-ops.ps1 -Path D:\projects\ops` | Create the ops folder (profile, clients, templates, inbox, TODAY/WEEK/TASKS). Run once. |
| `start-day.ps1` | Add today's section to `TODAY.md` and carry over unfinished items. Then type `/today` in Claude. |
| `new-client.ps1 -Name "Acme Bakery"` | Create `ops\clients\acme-bakery\` with BRIEF, STATUS, TASKS, CONTACTS, DECISIONS, LINKS. |
| `new-project.ps1 -Path D:\projects\acme-site -Preset website -Client "Acme Bakery"` | New project folder with a starter CLAUDE.md, linked skills and a client folder. |
| `check-tools.ps1` | Which tools are installed and how many skills each unlocks, with install commands (not run). |
| `check-em-dash.ps1 -Path <folder> [-Fix]` | Find em dashes in text files; `-Fix` replaces them with " - ". |
| `backup-ops.ps1` | Zip the ops folder into `ops\_backups\`. |

The scripts find the ops folder via the `OPS_HOME` environment variable, or the nearest `ops\` folder in the current folder or a parent.

## Daily rhythm
1. Morning: `start-day.ps1`, then `/today` in Claude
2. Paste or export emails into `ops\inbox\`, then `/inbox`
3. Work: Claude routes each task to the right playbook (see `daily-work-os`)
4. Evening: `/eod`; Friday: `/week` and `backup-ops.ps1`
5. Month end: `/client-report <client>` for each client
