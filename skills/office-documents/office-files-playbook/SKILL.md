---
name: office-files-playbook
description: >-
  Create and edit real Microsoft Office files on Windows: Word (.docx), Excel (.xlsx) and
  PowerPoint (.pptx), with professional design, using python-docx, openpyxl and python-pptx.
  Covers reports, proposals, client decks, spreadsheets with formulas and charts, and
  checking the result. Use when the user asks for "a Word document", "an Excel sheet",
  "a PowerPoint", "a deck", ".docx", ".xlsx", ".pptx", "client report", or "proposal file".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [office, word, excel, powerpoint, docx, xlsx, pptx, windows]
---

# Office Files Playbook

Produce Office files people are happy to open: correct, well designed, and saved where the user expects.

## Step 0: Setup check (ask before installing)
Run `python --version` and `python -c "import docx, openpyxl, pptx"`. If a library is missing, ask the user before running:
```
pip install python-docx openpyxl python-pptx lxml Pillow
```
Optional: LibreOffice (`soffice`) for PDF export and previews. Never install without a yes.

## Step 1: Brief
Purpose, audience, length, brand (use `brand/` tokens or `brand-identity-kit` output if present), the data or content source, and where to save (inside the project folder, for example `deliverables/`).

## Step 2: Pick the format and the specialist skill
| Need | Format | Skill to load |
|---|---|---|
| Report, proposal, SOW, letter, SOP | Word | `docx-design-agent`, content from `client-proposal-generator`, `sow-generator`, `cowork-sop-writer` |
| Data, budgets, trackers, models | Excel | `xlsx-design-agent`, then `spreadsheet-qa` and `spreadsheet-model-auditor` |
| Client deck, pitch, report deck | PowerPoint | `pptx-design-agent`, `pptx-slide-specification`, `pptx-quality-gates`, `template-deck-builder` |
| Merge CSVs or sheets | Excel | `csv-excel-merger` |
| Convert between formats | any | `file-conversion` |

The tivojn design agents were written for macOS: use their python-docx, openpyxl and python-pptx parts, skip their AppleScript live-editing parts on Windows.

## Step 3: Build with a script, not by hand
Write a small Python script in the project (for example `scripts/build_report.py`) that creates the file. Keep content separate from layout (a dict, JSON or markdown source) so the file can be regenerated after edits.

### Word essentials
- Use real styles (Heading 1, 2, Normal, List Bullet) so the navigation pane and table of contents work
- Set page size and margins, a header or footer with page numbers, brand fonts and colors
- Tables with a header row style, no manual spacing with blank paragraphs

### Excel essentials
- One table per sheet starting at A1, frozen header row, filters on, sensible column widths
- Real formulas (not pasted values) for totals and calculations; named ranges for inputs
- Number formats (currency, %, dates), conditional formatting sparingly, a chart only when it helps
- An "About" or "Inputs" sheet explaining assumptions

### PowerPoint essentials
- One message per slide, written as the slide title (a sentence, not a label)
- Use a consistent layout grid, brand colors, at most 2 fonts, large readable text (at least 18 pt body)
- Charts as native charts where possible; images at proper resolution; speaker notes for detail

## Step 4: Check before handing over
1. Re-open the file with the library and confirm content, sheet names, slide count
2. For Excel, recalculate check: no `#REF!`, `#DIV/0!`, or hard-coded totals (`spreadsheet-qa`)
3. If LibreOffice is available, export a PDF and look at it, or render slides to PNG to review layout
4. Run `human-touch` on the text and `quality-gate` on the whole deliverable

## Output Format
The file path(s), a one-paragraph summary of what is inside, how to regenerate (`python scripts/build_x.py`), and anything not verified.

## Rules
Save only inside the project folder. Do not upload, email or share the file without the user's explicit yes.

## Related Skills
`docx-design-agent`, `xlsx-design-agent`, `pptx-design-agent`, `pro-deck-builder`, `human-touch`, `quality-gate`, `daily-work-os`
