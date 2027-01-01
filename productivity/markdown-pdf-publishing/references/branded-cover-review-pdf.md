# Brand-Themed Executive Cover & Multi-Part Review PDF Recipe

Use this HTML/CSS headless-Chrome print pattern (`--print-to-pdf --no-pdf-header-footer`) for **branded client/executive proposals, consolidated RFP action reviews, and meeting decision packs**.

## Color Theme (Single Primary Client Hue)
Swap **one** cohesive ramp to match the client/engagement — keep interior pages crisp white (`#FFFFFF`) with dark slate ink (`#1E293B`):
- **Environmental / Gov:** deep `#0F3D2A` -> `#1B5E41` -> `#164E37`, light mint eyebrow `#A7F3D0`, soft tint `#ECFDF5` / `#D1FAE5`.
- **Corporate / SaaS:** deep `#0F172A` -> `#1E3A8A` -> `#172554`, soft sky eyebrow `#BFDBFE`, soft tint `#EFF6FF` / `#DBEAFE`.
- **Semantic Status Badges (consistent across every theme):**
  - `CRITICAL` / `FAIL`: bg `#FEE2E2`, text `#991B1B`, border `#FCA5A5`
  - `HIGH` / `PARTIAL`: bg `#FEF3C7`, text `#92400E`, border `#FCD34D`
  - `MEDIUM`: bg `#E0F2FE`, text `#075985`, border `#7DD3FC`
  - `PASS` / `OK` / `DONE`: bg `#D1FAE5`, text `#065F46`, border `#6EE7B7`
  - `NOT BUILT` / `INFO`: bg `#F1F5F9`, text `#334155`, border `#CBD5E1`

## Page Geometry & Print Rules
- **US Letter Portrait (`8.5" × 11"`):** `@page :first { margin: 0; }` for the full-bleed cover; interior pages `margin: 0.58in 0.55in 0.62in 0.55in;` with subtle 7pt uppercase running headers (`@top-left`, `@top-right`) and footer (`@bottom-left`, `@bottom-right` `Page X of Y`).
- **Cover Page (Page 1):** Full-bleed `8.5in × 11in` brand gradient flexbox (`justify-content: space-between`), eyebrow label, 30–32pt bold title, subtitle, part-navigation pill row, **3 translucent metric cards** (`border: 1px solid rgba(255,255,255,0.18)`), and clean metadata footer row (`Prepared by | Reviewers | Date`).
- **Part Banners:** Full-width primary-brand rounded strip (`kicker` + 14.5pt white title, `break-inside: avoid; page-break-inside: avoid; break-after: avoid;`). *(Without `break-inside: avoid`, Chrome can slice the kicker onto the bottom of one page and the title onto the top of the next!)*
- **Dark-Background Code & Checkboxes:** Override `.cover code, .part-banner code` with a translucent light tint (`rgba(255,255,255,0.16)`, white/mint ink) so global light-gray `code` styles don't look like white redaction blocks. Draw checkboxes with inline hollow SVG rounded rects (never Unicode `&#9744;`, which can render as solid black fallback squares in headless Chrome PDFs).
- **Compact Decision Tables:** `width: 100%; border-collapse: collapse;`, `thead { display: table-header-group; }`, `tr { break-inside: avoid; }`, `7.8pt` readable table density with explicit `%` column widths so text wraps cleanly with zero overflow. For wide 9–10+ column tables, target column widths with guarded `:has(th:nth-child(N)):not(:has(th:nth-child(N+1)))` selectors so rules never bleed into narrower tables, set `!important` on `th` background for uniform dark headers, and add extra `padding-right` (e.g., `7px`) on the rightmost notes/flags column so text never crowds the border.
- **Direct-Answer Lead on Page 2:** When a deliverable answers specific numbered stakeholder requests, place the numbered Top Summary answers and primary comparison table immediately after the cover on Page 2 — ahead of KPI strips, charts, provenance legends, or methodology narrative — so reviewers see the exact requested answers first.
- **Self-Contained Requirement Cards (preferred over cramped 5-column audit tables):** For requirement-by-requirement RFP/spec audits, render one full-width `.req-card` (`break-inside: avoid;`) per item with a compact header bar (ID + title + wrapped status pills) and three color-coded stacked blocks: slate/grey **Verbatim Source Quote** (italic), soft-amber **Current Draft Status**, and soft-emerald **Exact Plain-English Action** (+ dashed sub-line for optional screenshot/demo notes). Readers never have to squint sideways or open a second document.
- **Callout Boxes:** Light tinted fill + 4px solid semantic left border (`red` = urgent collision/blocker, `amber` = caution, `green` = strengths/winning principles, `slate` = merge strategy).
- **Render Command:** `/opt/google/chrome/google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf=out.pdf file://in.html` (never use `rm -rf` wrappers — allocate a fresh temp directory with `mktemp -d` for QA renders).
- **Obsidian / Markdown Frontmatter Strip:** Before running `markdown.markdown(...)` on `.md` notes, strip leading YAML frontmatter (`re.sub(r"\A---\s*\n.*?\n---\s*\n+", "", md_text, flags=re.S)`) — otherwise raw `title:` / `anchors:` / `tags:` / `connections:` metadata leaks verbatim onto the top of Page 2.
- **Full-Bleed Cover Gotcha (Chrome Global Shrink-to-Fit):** Always set `table-layout: fixed; word-wrap: break-word;` on tables and `white-space: normal;` on `.badge` chips. A single wide `nowrap` badge in *any* interior table forces Chrome print-to-PDF to shrink **every** page globally (~92%), leaving white right/bottom borders around a supposedly full-bleed Page 1 cover!

## Mandatory QA
1. Check `pdfinfo` page count & size, plus per-page `pdftotext -f $p -l $p ... | wc -l` counts to catch tiny trailing orphan stubs (e.g., 10–25 lines on a final or pre-break page). Tighten `.part-banner` / `h2` / `.chk-row` / table-cell padding slightly rather than shrinking body text below legible range.
2. **Dynamic Cover Counts:** Compute cover metric numbers (`len(cards)`, blocker counts) directly from the underlying data lists — never hardcode totals that silently drift when items are added.
3. **4-Corner Cover Pixel Check:** Rasterize Page 1 into a fresh `mktemp -d` dir with `pdftoppm -png -r 95 -f 1 -l 1` and verify ALL 4 corners (`TL`, `TR`, `BL`, `BR`) match the cover color (zero white right/bottom shrink strip!).
4. Rasterize Cover, a representative card/densest table page, and Final page with `pdftoppm -png -r 90–95` and inspect visually (confirm zero clipping, zero overflow, hollow SVG checkboxes, balanced final page with no orphan stub, and heading counts matching cover labels).
