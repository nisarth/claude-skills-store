# python-docx build pattern

Two files: `audit_design.py` creates the global `doc` and helpers; `build_audit.py` imports it, adds content, saves. Keep client name, date and output path as constants at the top.

## Page setup
A4 (21 x 29.7 cm), side margins about 2.1 cm, usable width about 16.8 cm. Different first page (no footer on the cover). Body 10.5 pt, serif headings.

## Helpers worth writing
| Helper | Purpose |
| --- | --- |
| `rich(par, text)` | `**bold**` and `==highlight==` inside one string |
| `tiles(items)` | big number, label, colour: 3 per row |
| `problem(n, title, evidence, cost)` | numbered two-cell card |
| `callout(kind, label, title, body)` | tinted box with a thick left edge |
| `T(headers, rows, widths, pill_col)` | table with repeating header and status pills |
| `matrix(headers, rows, widths)` | competitor yes / no / not seen grid |
| `IMG(name, caption)` | screenshot with caption |

## python-docx details that need raw XML
- Cell shading: add `w:shd` to `tcPr`, removing any old one first.
- Borders: `w:tcBorders` per cell, `w:tblBorders` per table.
- Column widths hold only with `w:tblLayout type=fixed` and the width set on every cell.
- Stop rows splitting across pages: `w:cantSplit`. Repeat header row: `w:tblHeader`.
- Page numbers: a `PAGE` field built from `fldChar` begin, `instrText`, `fldChar` end.
- Heading fonts: remove the theme font attributes or the chosen font is ignored.
- Non-Latin names: set the east Asia font and read the PDF to confirm glyphs render.

## Improve on the basic version
Make `IMG` fail or print a warning when the file is missing, instead of returning silently.
