---
name: label-print-files
description: >-
  Make branded product labels and small print jobs for a shop that already uses label
  software such as BarTender: measure the existing templates, set safe zones, render a fixed
  background picture while the software keeps the variable text, export at exact size and
  printer DPI, preview sheet, placement guide and test print, originals untouched. Use when
  the user says "design labels", "packet stickers", "BarTender", "thermal label",
  "rebrand our labels", "background for our .btw file", "label is printing off centre", or
  "sticker sheet with 2, 4 or 6 per label".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [branding, labels, print, bartender, thermal, packaging]
---

# Label Print Files

Do not rebuild the shop's workflow. They keep typing product, weight, price and date in their label software; you supply a picture that sits behind that text.

## When to use
Existing label templates need a brand design, or a new one-colour label must print on a small printer.

## Step 1: Inventory, read only
- List every template file. Never open and save an original; work from copies and listings.
- For each, record from page setup (or ask the user): width and height, stickers per page (columns x rows), text direction (normal, top to bottom, bottom to top), which text changes per print, what is fixed.
- Get the printer model, its DPI, print method (direct thermal, transfer, inkjet) and number of colours.
- Ask for the facts to be printed: brand name, address, contact, licence numbers. Never invent one; leave a labelled empty box until the owner supplies it.

## Step 2: Do the size maths
- Pixels = inches x DPI, or mm x DPI / 25.4, rounded. At 203 dpi: 1 mm is about 8 dots, one dot about 0.125 mm. A 2.99 x 1.97 in label is 607 x 400 px.
- Embed the DPI in the PNG and check the file's pixel size equals the calculation before handing it over.
- Keep frames and text at least 0.06 in (1.5 mm) from the label edge and 0.04 in (1 mm) from a cut line between stickers, so a small feed shift is harmless.
- Add small tick marks or crosses at cut lines.

## Step 3: Split fixed and variable
| In the background picture | Left to the label software |
|---|---|
| Frame, brand mark, tagline | Product name |
| Field captions (net weight, price, packed date, best before) | Weight, price, dates |
| Address and contact footer | Anything that changes per batch |
| A number that never changes, once the owner confirms it | A number not yet supplied |

Leave an empty white box for every variable field and record its X, Y, width, height, suggested font, size and alignment.

## Step 4: Render
- One script holds the settings (tagline, address, numbers) and a list of layouts (name, page size, rotation, grid, design). Edit and rerun to change everything.
- Design in reading orientation, rotate the whole page at the end, and rotate the zone coordinates with the same rule.
- For pure thermal: black and white only. Render at 4 times the DPI, downscale, threshold at mid grey to 1-bit. No dithering, no grey tints.
- Indian and other complex scripts: check shaping. An image library without a shaping engine broke Gujarati; a headless browser screenshot of HTML rendered it correctly.
- Auto-shrink long sample names to fit, and test the longest real product name.
- On small stickers use a shorter tagline and fewer elements rather than smaller type.

## Step 5: Outputs per layout
| File | Purpose |
|---|---|
| `backgrounds/<name> - BACKGROUND.png` | The only file that gets printed |
| `previews/<name> - PREVIEW.png` | Same art with sample text |
| `previews/<name> - ZONES.png` | Numbered dashed boxes. Never printed |
| `all-previews.png` | One contact sheet for the owner to approve |
| `HOW-TO-USE.md` | Steps and a coordinate table, generated from the same layout data |

Template: `references/placement-guide.md`. New outputs go in their own folder; originals stay where they are.

## Step 6: Declarations and marks
Food and packaged goods have legal label rules that differ by country and product. Ask the owner which apply, check the official pages, and have a labelling consultant check one finished label before a large run. Ask about: net quantity and units, price wording, packing and best-before dates, batch number, packer name and address, consumer contact (phone and e-mail), licence number and official logo, unit sale price, origin and importer, coloured diet marks.
- A black-only printer cannot print a mark that must be coloured: use pre-printed stock.
- Use official logo files; do not redraw them.
- A header-only sticker carries brand and name only: tell the owner to use it only together with a full label, and confirm that with the consultant.
- List what is still missing at the top of the handover. Not legal advice.

## Step 7: Test print
One label per layout, on the real printer, before any batch.
| Symptom | Fix |
|---|---|
| Thin letters broken or grey | Darkness up 1 or 2 steps |
| Black band spreads, small letters fill in | Darkness down 1 step |
| Fuzzy small print | Slower speed |
| Whole print shifted | Driver horizontal or vertical offset, not moving the picture |
| Drifts after a new roll or size | Run media calibration |
| Grey dots | Dithering off |
| Wrong size | Exact label size at 100%, no fit-to-page |

Check: every fixed line readable, variable text inside its box, nothing touches the frame, a barcode if present scans. Ask the owner for a photo.

## Common mistakes to avoid
Overwriting the original template; leaving the old border and captions on top of the new picture; a background that stretches because aspect lock was on while typing sizes; printing the zones helper; forgetting to enable printing of the background; typing a sample licence number into the real art; treating a screen preview as proof of print.

## Output
File list, contact sheet, guide, missing facts, and what was not tested (say plainly if no test print was made).

## Related Skills
`brand-identity-kit`, `logo-design`, `brand-consistency-checker`, `image-asset-pipeline`, `office-files-playbook`
