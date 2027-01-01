---
name: markdown-pdf-publishing
description: "Use when publishing Markdown docs with diagrams to PDF."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [markdown, pdf, mermaid, katex, headless-chrome, printing, documentation, diagrams]
    category: productivity
    related_skills: [pdf, architecture-diagram, docx]
---

# Markdown PDF Publishing Skill

Publish technical Markdown documents (system design docs, architecture specs, PRDs, research papers) into print-ready, publication-grade PDFs with rendered Mermaid vector diagrams, KaTeX mathematical typesetting, syntax-highlighted code blocks, and executive cover styling using headless Google Chrome.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file and `scripts/compile_corporate_pdf.py`, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{ORG_TAG}}`:** Default organization or portfolio tag for running headers and cover cards (e.g. `ACME AI SYSTEMS`).
2. **Required — `{{DEFAULT_AUTHOR}}`:** Default author name/title shown on cover cards (e.g. `Alex Rivera (Principal Engineer)`).
3. **Optional — `{{CONFIDENTIALITY_NOTICE}}`:** Running footer legal/confidentiality line (default `CONFIDENTIAL & PROPRIETARY  •  INTERNAL ENGINEERING ONLY`).
4. **Optional — `{{DEFAULT_ACCENT_HEX}}`:** Default brand accent hex color for cover cards and markers (default `#2563eb`).

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md` or `scripts/compile_corporate_pdf.py`, then remove this entire section.

---

## When to Use

- Convert Markdown architecture/design documents with diagrams into standalone, professional PDFs.
- Render documents containing complex Mermaid diagrams (flowcharts, class diagrams, state machines, sequence diagrams).
- Render documents containing inline `$math$` and block `$$math$$` LaTeX equations alongside diagrams and tables.
- Produce print-ready PDFs where standard ReportLab (`pdf_create.py`) lacks HTML/CSS layout fidelity, vector diagram rendering, or math formula formatting.
- NOT for simple text-only PDFs without diagrams (use `pdf` skill via ReportLab).
- NOT for fillable AcroForms (use `pdf` skill via `pdf_make_form.py`).

## Prerequisites

- Python 3.10+ with `markdown` package (`python -m pip install markdown`).
- Headless Chromium or Google Chrome (`/opt/google/chrome/google-chrome` or `google-chrome-stable` on PATH).
- Poppler utilities (`pdftoppm`, `pdftotext`, `pdfinfo`) on PATH for validation and raster inspection.

## Procedure

1. **Extract & Protect Math**: Scan the raw Markdown for inline `$math$` and block `$$math$$` expressions. Replace them with unique alphanumeric placeholders (e.g. `%%MATHBLOCK_0%%`) before running Markdown parsing to prevent the parser from mangling underscores and asterisks into italics/bolding.
2. **Pre-Process Mermaid Code Blocks**: Replace all ````mermaid ... ```` code blocks with `<div class="mermaid-container"><div class="mermaid">\n...content...\n</div></div>`. Escape all angle brackets (`<<` and `>>` to `&lt;&lt;` and `&gt;&gt;`) to prevent browser HTML parsers from misidentifying Mermaid syntax as unclosed DOM elements.
3. **Natural Pagination Flow & Gap Prevention**:
   - Do **NOT** inject arbitrary `<div class="page-break"></div>` tags before every section — hardcoded breaks chop pages in half and leave huge, ugly blank gaps. Let content flow naturally.
   - Use `h1, h2, h3, h4 { break-after: avoid; }` to prevent orphan headings at the bottom of pages.
   - Avoid applying `page-break-inside: avoid` to entire `<table>` elements; apply `tr { break-inside: avoid; }` instead so long tables paginate naturally across pages rather than jumping and leaving a giant gap.
   - Only use explicit page breaks for major book-level volume dividers.
4. **Markdown List & Table Formatting (Mandatory Blank Lines)**:
   - In Markdown, an ordered (`1. `) or unordered (`- `) list **or a pipe table** (`| col | ... |`) **must** have an empty newline before the first line. Without a preceding blank line, Python's Markdown parser treats list items or table rows as continuation lines of the previous paragraph, collapsing them into an ugly run-on text clump with raw `| :--- |` pipes.
5. **Python String Literal Escapes (Raw Strings)**:
   - When generating or manipulating Markdown/LaTeX in Python, **always** use raw string literals (`r"""..."""`) or double-backslash escapes (`\\text`, `\\rightarrow`). In standard Python strings, `\t` evaluates as an ASCII tab character (turning `\text` into `ext`) and `\r` evaluates as a carriage return (turning `\rightarrow` into `ightarrow`).
6. **Compile Markdown to HTML & Post-Process Badges**:
   - Run `markdown.markdown()` with extensions `['tables', 'fenced_code', 'codehilite', 'toc', 'def_list', 'attr_list']`. Restore all math placeholders with original LaTeX strings.
   - **Post-Process Status Badges After Markdown Parsing**: Never inject `<span class="badge...">` tags into raw Markdown text prior to calling `markdown.markdown()`. The Markdown parser auto-escapes HTML entities inside table cells and TOC links, turning them into literal `&lt;span...&gt;` text. Always run regex badge replacements on the *rendered HTML body* (`html_body = re.sub(r'\[(IMPLEMENTED|PENDING|P0)\]', badge_replacer, html_body)`).
7. **Assemble Standalone HTML or Use Corporate Script**:
   - For executive specifications, run the bundled script:
     `python scripts/compile_corporate_pdf.py input.md output.pdf --doc-id "SPEC-01" --org-tag "{{ORG_TAG}}" --author "{{DEFAULT_AUTHOR}}" --title "..."`
   - For **multi-volume RFP review reports, client proposals, or executive meeting decision packs**, load `references/branded-cover-review-pdf.md` *before* writing HTML — never hand-roll a compact top-banner div in place of the full-bleed Page 1 cover.
   - Or inject KaTeX CDN assets, Mermaid v10 CDN assets, and print CSS into an HTML wrapper containing an executive cover header card, `@page` margin specifications, table formatting, and responsive diagram scaling.
8. **Execute Deterministic Two-Step DOM Materialization & Print-to-PDF**:
   - Running `--print-to-pdf` directly on an HTML file containing complex Mermaid diagrams frequently suffers from a layout timing race: Chromium's Skia print pipeline captures the page before Mermaid.js finishes asynchronous layout calculations, leaving blank white boxes in the output PDF despite `--virtual-time-budget`.
   - **Step 8a (Materialize SVGs into DOM)**: First, invoke headless Chrome with `--dump-dom` to let Mermaid and KaTeX run and serialize the complete DOM containing static `<svg>` elements:
     ```bash
     /opt/google/chrome/google-chrome --headless=new --no-sandbox --disable-dev-shm-usage \
       --user-data-dir=$(mktemp -d) --virtual-time-budget=8000 --dump-dom input.html > rendered_dom.html
     ```
   - **Step 8b (Print Pre-Rendered DOM)**: Pass the pre-rendered HTML (which now contains static `<svg>` tags) directly to `--print-to-pdf`. Include `--no-pdf-header-footer` so Chrome does not inject browser URL/timestamp headers or duplicate page numbers. Because all diagrams are already serialized into the markup, Chromium renders them instantaneously without any JavaScript timing races:
     ```bash
     /opt/google/chrome/google-chrome --headless=new --no-sandbox --disable-dev-shm-usage \
       --user-data-dir=$(mktemp -d) --no-pdf-header-footer --print-to-pdf="output.pdf" rendered_dom.html
     ```
9. **Verify Quality**: Run `pdftotext output.pdf - | grep -iE "Syntax error|:---|\| \*\*"` to confirm zero Mermaid parse failures and zero unparsed tables. Run `pdfinfo` + per-page `wc -l` counts to catch trailing orphan/stub pages. Render Page 1, the widest/densest table or diagram page, and the final page with `pdftoppm -png -r 130` and inspect visually.

## Recommended Modern HTML/CSS Template Pattern

Use modern web typography (Google Fonts: **Plus Jakarta Sans** or **Inter**, with **JetBrains Mono** for code), executive cover hero blocks, colored pill badges, and structured callouts:

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Document Title</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"></script>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

  @page {
    size: A4 portrait;
    margin: 16mm 14mm 18mm 14mm;
    @bottom-left {
      content: "{{CONFIDENTIALITY_NOTICE}}";
      font-family: 'Plus Jakarta Sans', -apple-system, sans-serif;
      font-size: 8pt;
      color: #94a3b8;
      font-weight: 500;
    }
    @bottom-right {
      content: "Page " counter(page);
      font-family: 'Plus Jakarta Sans', -apple-system, sans-serif;
      font-size: 8.5pt;
      color: #475569;
      font-weight: 600;
    }
  }

  * { box-sizing: border-box; -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }
  body {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    color: #1e293b;
    line-height: 1.62;
    font-size: 11pt;
    background-color: #ffffff;
  }

  /* Executive Cover Hero Banner (Page 1) */
  .cover-hero {
    background: linear-gradient(135deg, #090d16 0%, #0f172a 40%, #1e1b4b 100%);
    color: #ffffff;
    padding: 28px 30px;
    border-radius: 12px;
    margin-bottom: 24px;
    border: 1px solid #1e293b;
    box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.3);
    break-inside: avoid;
  }
  .cover-badge-row { display: flex; gap: 8px; align-items: center; margin-bottom: 12px; }
  .badge-pill {
    display: inline-block; font-size: 8pt; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.06em; padding: 3px 10px; border-radius: 9999px;
  }
  .badge-primary { background: {{DEFAULT_ACCENT_HEX}}; color: #ffffff; }
  .badge-purple { background: #7c3aed; color: #ffffff; }
  .badge-emerald { background: #059669; color: #ffffff; }
  .badge-amber { background: #d97706; color: #ffffff; }
  .cover-title { font-size: 22pt; font-weight: 800; line-height: 1.2; margin: 0 0 6px 0; color: #ffffff; letter-spacing: -0.02em; }
  .cover-subtitle { font-size: 11pt; font-weight: 400; color: #94a3b8; margin: 0 0 18px 0; line-height: 1.4; }
  .cover-meta-grid {
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px;
    padding-top: 16px; border-top: 1px solid rgba(255, 255, 255, 0.12);
  }
  .meta-item { display: flex; flex-direction: column; }
  .meta-label { font-size: 7.5pt; text-transform: uppercase; letter-spacing: 0.08em; color: #64748b; font-weight: 700; margin-bottom: 2px; }
  .meta-value { font-size: 9pt; font-weight: 600; color: #f1f5f9; }

  /* Typography */
  h1 { font-size: 16pt; font-weight: 800; color: #0f172a; letter-spacing: -0.02em; margin-top: 24px; margin-bottom: 10px; padding-bottom: 6px; border-bottom: 2px solid #e2e8f0; break-after: avoid; }
  h2 { font-size: 13pt; font-weight: 700; color: #1e3a8a; letter-spacing: -0.01em; margin-top: 20px; margin-bottom: 8px; break-after: avoid; }
  h3 { font-size: 11.5pt; font-weight: 700; color: #334155; margin-top: 16px; margin-bottom: 6px; break-after: avoid; }

  /* Lists - Spacing & Custom Markers */
  ol, ul { margin: 8px 0 14px 0; padding-left: 22px; }
  li { margin-bottom: 7px; color: #334155; line-height: 1.6; }
  li::marker { color: {{DEFAULT_ACCENT_HEX}}; font-weight: 700; }
  li strong { color: #0f172a; }

  /* Callouts */
  .callout { padding: 12px 16px; border-radius: 8px; margin: 14px 0; border-left: 4px solid; break-inside: avoid; }
  .callout-info { background: #f0f7ff; border-color: {{DEFAULT_ACCENT_HEX}}; color: #1e40af; }
  .callout-warning { background: #fffbeb; border-color: #f59e0b; color: #92400e; }
  .callout-danger { background: #fef2f2; border-color: #ef4444; color: #991b1b; }
  .callout-success { background: #ecfdf5; border-color: #10b981; color: #065f46; }
  .callout-title { font-weight: 700; font-size: 10pt; margin-bottom: 4px; display: flex; align-items: center; gap: 6px; }

  /* Discovery Blanks (for training / intern research PRDs) */
  .model-blank {
    display: inline-block; background: #fffbeb; color: #b45309; border: 1.5px dashed #f59e0b;
    padding: 3px 10px; border-radius: 6px; font-weight: 700; font-size: 8.5pt; letter-spacing: 0.02em;
  }

  /* Tables */
  table { width: 100%; table-layout: fixed; border-collapse: separate; border-spacing: 0; margin: 16px 0; font-size: 9pt; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; }
  thead { display: table-header-group; }
  tr { break-inside: avoid; }
  th { background: #f8fafc; color: #0f172a; padding: 8px 10px; border-bottom: 2px solid #e2e8f0; text-align: left; font-weight: 700; font-size: 8pt; text-transform: uppercase; letter-spacing: 0.05em; overflow-wrap: anywhere; }
  td { padding: 8px 10px; border-bottom: 1px solid #f1f5f9; color: #334155; vertical-align: top; overflow-wrap: anywhere; word-break: break-word; }
  tr:last-child td { border-bottom: none; }
  tr:nth-child(even) td { background-color: #fcfdfd; }

  /* Code */
  pre { background: #090d16; color: #e2e8f0; padding: 12px 14px; border-radius: 8px; font-family: 'JetBrains Mono', monospace; font-size: 8.5pt; line-height: 1.5; white-space: pre-wrap; overflow-wrap: anywhere; word-break: break-word; border: 1px solid #1e293b; break-inside: avoid; margin: 12px 0; }
  code { font-family: 'JetBrains Mono', monospace; font-size: 8.5pt; overflow-wrap: anywhere; word-break: break-word; }
  a { overflow-wrap: anywhere; word-break: break-word; }
  p code, li code { background: #f1f5f9; color: #0f172a; padding: 2px 5px; border-radius: 4px; font-weight: 500; border: 1px solid #e2e8f0; }

  /* Mermaid SVG Containers */
  .mermaid-container { margin: 16px auto; padding: 14px; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 10px; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05); break-inside: avoid; display: flex; justify-content: center; }
  .mermaid svg { width: 100% !important; max-width: 100% !important; height: auto !important; display: block; margin: 0 auto; }
</style>
</head>
<body>
<!-- Render compiled HTML body here -->
<script>
  mermaid.initialize({ startOnLoad: true, theme: 'neutral', securityLevel: 'loose' });
  document.addEventListener("DOMContentLoaded", function() {
    renderMathInElement(document.body, {
      delimiters: [{left: '$$', right: '$$', display: true}, {left: '$', right: '$', display: false}],
      throwOnError: false
    });
  });
</script>
</body>
</html>
```

## Pitfalls

- **Markdown Table & TOC HTML Entity Escaping Trap**: Never inject raw HTML tags like `<span class="badge...">` into raw Markdown text prior to invoking `markdown.markdown()`. The Markdown parser automatically escapes HTML tags inside Markdown table cells and TOC links into literal `&lt;span...&gt;`, causing raw HTML code to print on the page. Always keep plain-text tokens (e.g. `[IMPLEMENTED]`, `[PENDING]`) during markdown parsing, and run regex tag replacements on the final generated `html_body` string — splitting on `(<pre[\s\S]*?</pre>|<code[\s\S]*?</code>)` first so literal bracket tokens inside copy-paste prompt code fences are left untouched.
- **Redundant Markdown Title & Frontmatter Leakage with Executive Cards**: When pre-rendering Vault/Obsidian documents wrapped in an executive corporate card or cover header, strip both leading YAML frontmatter (`re.sub(r'^---\n[\s\S]*?\n---\n+', '', raw, count=1)`) and the redundant top `# Title` line before Markdown conversion. Leaving them in renders raw metadata text or duplicate titles on Page 1.
- **TOC Anchor Badge Leakage**: When converting a Markdown Table of Contents that references headings with status tags (e.g. `[IMPLEMENTED]` or `[PENDING]`), sanitize the TOC list lines to strip bracketed status tokens before parsing. This ensures Table of Contents entries remain clean navigational links without raw bracket clutter.
- **Markdown List & Table Clumping (No Preceding Blank Line) & Regex Over-Splitting**: In Markdown, an ordered (`1. `) or unordered (`- `) list (especially bold-headed lists like `**Must-Have:**\n1. `) or a pipe table **must** be separated from preceding text by an empty blank line. Without it, the parser treats list items or table rows as continuation lines of the paragraph above, collapsing lists into run-on text and tables into raw `| :--- |` pipe strings. Auto-insert blank lines before table headers using a regex that anchors the preceding line as NOT starting with `|` (`re.sub(r"(^[^|\n][^\n]*)\n(\|[^\n]+\|)", r"\1\n\n\2", raw, flags=re.M)`). Never use `([^\n])\n(\|[^\n]+\|)` — it matches consecutive table rows, inserts blank lines between every row, and produces zero `<table>` elements. Assert `body_html.count("<table>") > 0` whenever the source contains pipe tables, and avoid literal `\|` inside inline-code table cells when `/` works.
- **Wide Portrait Diagrams (`flowchart LR` & `erDiagram`) Collapse & Dense Diagram Sizing**: Horizontal `flowchart LR` pipelines, wide `erDiagram` schemas, and fan-out `flowchart TD` trees with 5+ sibling columns (15+ leaves) shrink to tiny unreadable strips inside portrait A4 margins. Use vertical `flowchart TD` (and layered `subgraph` groups when >6 relationships radiate from one central hub entity so crow's-foot edge labels do not collide) so node text stays full-size and legible; when a 5-tab app-navigation hierarchy fans out too wide even vertically, replace that Mermaid block with a crisp CSS grid card (`display: grid; grid-template-columns: repeat(5, 1fr);`) with colored tab headers and compact `← Back` pills so every box stays razor-sharp vector text. For legitimately tall end-to-end flowcharts or `erDiagram` blocks, add a taller container class (`.mermaid-tall svg { width: 100% !important; max-height: 610px !important; }`) and larger Mermaid config (`er: { useMaxWidth: true, entityPadding: 14, minEntityWidth: 130, fontSize: 15, layoutDirection: 'TB' }`, `flowchart` `fontSize: '13.5px'`). Wrap repeating `<h4> + <p> + <pre>` sample-record blocks in a `.sample-card { break-inside: avoid; }` container so a collection heading never orphans away from its JSON/SQL payload across a page break.
- **Flexbox Checkbox List Items Break Inline `<code>` Tags**: Styling custom checkbox list items (`li.check-item`) with `display: flex` turns every inline `<code>` pill and adjacent text node into a separate shrink-wrapped flex column, causing ugly mid-word breaks inside short labels (`Spe/ak`, `Sea/rch`, `Fo/od`). Use `display: block; position: relative; padding-left: 18px;` with the checkbox box styled `position: absolute; left: 0; top: 3.5px;` so inline text and code pills flow naturally.
- **Multi-Layer Technical Design Docs & Proposal Reports (Plain English + Live Example + Technical Box + Linked IDs + Stacked Cards):** When writing specs for both non-technical stakeholders and engineers, put the plain-English explanation first in each section, post-process `LIVE RUN EXAMPLE` blockquotes into soft-emerald `.example-box` callouts (with concrete real-run numbers/excerpts), and post-process `TECHNICAL DETAILS` blockquotes into slate `.tech-box` cards. For data-model sample records, keep real matching foreign-key IDs across collections (never strip `_id`/link keys to look cleaner) and precede the JSON blocks with an end-to-end trace showing one real record flowing across every collection, noting any empty-until-action collection honestly. For generated data reports with long text (AI responses, permit redlines, verbatim quotes), never silently slice lists or prose (`[:25]`, `[:320]`) — use headless Chrome HTML/CSS + inline stacked SVG distribution bars (keeping an untruncated ReportLab fallback for container portability), include a side-by-side summary matrix (e.g., Topic → Stance counts + inline row bar), render long items as full-width `.card` blocks with soft Rose-vs-Emerald side-by-side diff boxes instead of cramped multi-column tables, and humanize raw snake_case enum tokens.
- **Complete-Sentence Excerpts From Raw PDF Text Layers**: When citing short evidence excerpts extracted from PDFs (for discrepancy cards, citations, or report tables), collapse PDF hard line-wraps first (`re.sub(r"\s+", " ", text)`) and expand outward to real sentence boundaries (`. `, `! `, `? `) — never slice raw character offsets (`text[start - pad : end + pad]`), which chops words and clauses mid-sentence.
- **Two-Row Citation Hygiene in Reports**: When splitting citations into **Referred** (stated verbatim in source text/quotes) vs **Suggested** (AI-matched related regulations), strip internal placeholder topic keys (e.g., `UPPER_SNAKE_CASE` tokens) out of legal citation rows so only real statutory, regulatory, or permit codes render.
- **PII-Redacted Report Attribution Map**: When generating reports with `redact_pii=True`, resolve every quote attribution and cross-reference through the exact same deterministic `#n` code-table map as the participant directory — report builders routinely mask the directory table while passing raw speaker names straight through into inline quotes.
- **Dark Table Header `<code>` Inheritance & Inline Box Clutter:** Inline `<code>` styled with a light background pill (`#f1f5f9`) inside a dark `<th>` header inherits the light box and obscures header text. Always override `th code { background: transparent !important; color: inherit !important; border: none !important; padding: 0 !important; font-family: inherit !important; font-size: inherit !important; font-weight: inherit !important; }`, and keep prose/table `code` styling borderless and understated so frequent citations and monetary tokens do not create jagged box clutter.
- **CSS `:has(th:nth-child(N))` Column-Width Bleed Trap & Wide Table Headers:** `table:has(th:nth-child(5))` matches *every* table with 5 or more columns — silently applying 5-column percentage widths onto 6- and 7-column tables, squeezing cells narrow, and exploding page counts with sparse overflow pages. Always guard exact column-count selectors with `:not(:has(th:nth-child(N+1)))` (e.g., `table:has(th:nth-child(5)):not(:has(th:nth-child(6)))`). On wide dark-header comparative tables (8–10+ columns), force `th { background: <hex> !important; }` to prevent Chrome print-renderer color splits across the header row, allocate ~20% width with right padding to any trailing text/flag column so labels never crowd cell borders, and test dropping forced `page-break-before` on sub-parts when a preceding part ends with a tiny orphan page.
- **Multi-Scale Horizontal SVG Bar Charts & Caption Padding:** When comparing pilot-scale figures alongside order-of-magnitude enterprise totals or statutory appropriations on the same graphic, never force both onto one linear axis where smaller bars collapse into unreadable slivers. Split into two stacked proportional SVG panels (e.g., Panel A: pilot/single-module scale; Panel B: full-program/enterprise scale) with separate gridlines, clear units, and right-end value labels. Leave at least `~20px` of vertical `viewBox` cushion below the lowest footnote/caption baseline and wrap long captions onto two shorter `<text>` lines aligned to `x="16"` so descenders never clip against the chart card border.
- **Wide Table, Long Path & URL Horizontal Overflow**: Default `table-layout: auto` and `pre { overflow-x: auto; }` let long inline file paths, code blocks, or URLs push right off the edge of a static A4 PDF page (PDF cannot scroll horizontally). Set `table { width: 100%; table-layout: fixed; }`, apply `overflow-wrap: anywhere; word-break: break-word;` to `th`, `td`, `code`, and `a`, and set `pre { white-space: pre-wrap; overflow-wrap: anywhere; word-break: break-word; }` so every cell and path wraps cleanly inside margins. Set explicit proportional column widths (`th:nth-child(n)`) when one column is a short label and others hold dense file paths.
- **Python String Literal LaTeX Corruption**: Never write LaTeX commands inside standard Python strings without raw string literals (`r"""..."""`) or double-backslash escaping (`\\text`, `\\rightarrow`). In standard strings, `\t` compiles as a literal TAB character (transforming `\text{Foo}` into `ext{Foo}`) and `\r` compiles as a carriage return (transforming `\rightarrow` into `ightarrow`).
- **Arbitrary Forced Page Breaks & page-break-after Ghost Pages**: Never use `page-break-after: always` on section wrappers when targeting exact multi-page counts. If the preceding table or block overflows even by 1–2 lines onto a new page, `page-break-after` executes on that overflow page, stranding those lines on an almost empty orphan page before forcing another break (inflating a 3-page document into 5 pages with 20-line ghost pages). Always use `page-break-before: always` on major section dividers (`.section-break`) combined with `break-inside: avoid` on cards/rows, and rely on natural CSS flow.
- **Unquoted Parentheses in Flowchart Nodes**: Always wrap node labels containing parentheses in double quotes (e.g. `A["Label (with note)"]`, never `A[Label (with note)]`). Mermaid's lexer misinterprets raw parentheses inside square brackets as node boundary shape tokens and throws a fatal syntax error.
- **Angle Bracket DOM Mangling**: Escape `<<` and `>>` to `&lt;&lt;` and `&gt;&gt;` in class diagrams (e.g. `&lt;&lt;enumeration&gt;&gt;`). Browsers parse raw `<` and `>` inside `<div>` tags as HTML elements, stripping them from the text before Mermaid's JavaScript parser runs.
- **Class Diagram Association Syntax**: Do not use bare `-->` without labels in Mermaid class diagrams (`QuestionSlotConfig --> SlotItemType`). Use dependency notation (`..> SlotItemType : references`) or supply explicit labels to avoid the parser error `got 'DEPENDENCY'`.
- **SVG Height Overflow & Blank Page Dropping**: Always set `.mermaid svg { max-height: 820px !important; }`. If an SVG exceeds the printable height of an A4 page (~980px) and its container has `page-break-inside: avoid`, Chromium's Skia PDF renderer cannot fit it onto any page and produces a blank outline box.
- **Headless Chrome Hang on Linux**: Run the underlying binary directly (e.g. `/opt/google/chrome/google-chrome`) with `--user-data-dir=$(mktemp -d)` rather than wrapper scripts like `/usr/bin/google-chrome-stable`. Wrapper scripts often source `~/.config/chrome-flags.conf` containing `--remote-debugging-port=9222`, which causes headless Chrome to stay alive waiting for devtools sockets instead of exiting when the PDF is written.
- **Mermaid Print-to-PDF Timing Race (Blank Boxes)**: Passing an HTML file with raw `<div class="mermaid">` tags directly to `--print-to-pdf` causes Chromium's Skia print compositor to snapshot the DOM before Mermaid's async layout calculations finish, leaving empty rectangular outlines. Always execute the two-step DOM materialization workflow (Step 8a: `--dump-dom` with `--virtual-time-budget=8000` to serialize static `<svg>` markup, Step 8b: print the materialized HTML).
- **Mermaid SVG Width Collapse on Print**: In print CSS, setting `.mermaid svg { width: auto !important; height: auto !important; }` on inline SVGs containing `viewBox` causes Chromium's print engine to compute the SVG width to 0 or collapse it completely. Always enforce `.mermaid svg { width: 100% !important; max-width: 100% !important; height: auto !important; display: block; margin: 0 auto; }`.
- **Mermaid Gantt Text Collisions in Dense Prints**: Mermaid's native Gantt chart (`gantt`) has unconfigurable task label placement that severely collides text and milestone bars on portrait A4 layouts. In publication PDFs, replace dense Mermaid Gantt charts with a styled modern HTML/CSS milestone table with colored pill status badges (`GATE 1`, `GATE 2`, etc.).
- **Mermaid Gantt & Node Escaping**: In Mermaid Gantt charts, unescaped `&` characters or malformed task IDs without comma separators throw silent syntax errors that halt rendering for subsequent diagrams on the page. In flowchart nodes with multi-line text, avoid raw bullet points (`•`) and nested unescaped quotes; use HTML line breaks (`<br/>`) and clean alphanumeric identifiers.
- **Math Formatting Mangling**: Never pass raw `$math$` strings through Python's `markdown` library without placeholder shielding. Markdown interprets subscripts (`X_{s, k}`) as italics tags, destroying LaTeX expressions.
- **Missing Async Wait Budget**: When running headless Chrome on pages loading Mermaid or KaTeX from CDN, always provide `--virtual-time-budget=12000` (or higher for 30+ page docs) and `--run-all-compositor-stages-before-draw`. Without virtual time, Chrome captures the DOM before scripts execute, resulting in unrendered raw text.
- **Strict N-Page Budget Overflow & Trailing Orphan Stub Pages**: Unbudgeted margins (`18mm 16mm`) or heading/list gaps frequently push a single trailing bullet, orphan row, or signature block onto an almost-empty extra page. For natural-flow documents with a tiny trailing stub page (e.g. <15 lines), tighten `@page` margins slightly (e.g. `13mm 13mm 14mm 13mm`), trim heading top margins and `li` bottom margin (`3.5–4px`), and re-run the per-page line-count check until the final page is balanced — without adding jarring forced breaks. For strict exact-page budgets (e.g. 2-page scorecard), tighten `@page` margins to `10mm 12mm`, place `page-break-before: always` only at major functional divisions, wrap signature blocks in `break-inside: avoid`, and audit `pdfinfo output.pdf | grep "Pages:"` before delivery.
- **Dark Header Box Antipattern**: Never use heavy, dark-gradient hero banners (`.cover-hero` with dark backgrounds) for internal evaluation reports, candidate scorecards, or engineering memos — use crisp, light-themed executive cards (`#f8fafc` background, subtle `#e2e8f0` border, top colored accent line) to save ink and stay airy. **Exception — Brand-Themed Executive / Proposal Cover Pages:** for client-facing proposals, consolidated RFP action reviews, or meeting decision packs, a single full-bleed Page 1 cover matched to the client's primary brand color (e.g., deep forest green for environmental agencies, navy for enterprise) paired with crisp white interior pages looks executive and cohesive; follow `references/branded-cover-review-pdf.md`.
- **Corporate Document Running Header & Confidentiality Rule**: When generating company specifications, audit reports, or executive proposals, always populate `@top-left` with the organization/portfolio tag (`{{ORG_TAG}}`), `@top-right` with document title, and `@bottom-left` with the confidentiality notice (`{{CONFIDENTIALITY_NOTICE}}`). Combine with an executive card on Page 1 showing Document ID, Author, Classification, and Target Release.
- **Legible Typography Floor (Anti-Squish)**: Never shrink body font sizes below 9.5pt–10pt merely to force a strict page count. Compressing text down to 7pt–8pt makes documents unreadable. Keep body font at 9.5pt–10pt with line-height 1.45–1.55, and adjust vertical spacing, padding, or let the content flow naturally across pages.
- **Unicode Symbols Over Raw Inline LaTeX for Simple Prose Deltas**: For simple statistical symbols, differentials, or metric deltas (e.g. `ΔWeek`, `ΔMonth`, `≥`, `≤`, `×`, `→`) in section headings and bullet lists, use standard Unicode characters rather than inline LaTeX strings (`$\Delta \text{Week}$`). Unshielded LaTeX in prose can fail KaTeX auto-rendering during headless Chrome DOM dumps, leaving raw unrendered backslashes on the page, whereas Unicode renders natively and instantaneously without JavaScript dependencies.
- **System Portfolio Accent Alignment**: When publishing multiple specifications across an enterprise portfolio, align the executive card's top border accent and badge colorway with the system's designated graph identity (e.g. Blue `#2563eb` for Core Platform, Sky Blue `#0284c7` for DevOps, Purple `#7c3aed` for AI Intelligence). This maintains brand consistency across artifacts.
- **Headless Chrome Header/Footer Leakage**: When invoking Chrome via CLI (`--print-to-pdf`), always pass `--no-pdf-header-footer`. Without this flag, Chrome injects ugly default browser headers (URL and timestamp) and page numbers into the unprintable margin area.
- **Dual Markdown Delivery for Actionable Playbooks & Prompts**: When publishing technical setup blueprints, guides, or prompt playbooks containing copy-paste prompt sequences or terminal commands, never distribute the compiled PDF in isolation. PDFs introduce non-breaking spaces, hyphenation line breaks, and awkward multi-line text selection that mangle prompt syntax during copy-pasting. Always generate and deliver the standalone source Markdown document (`.md`) alongside the PDF so users can open it cleanly in text editors, IDEs, or Obsidian and copy prompts verbatim without syntax artifacts.
- **Verify URLs Match the Target Audience**: When compiling a walkthrough or review PDF for remote/external reviewers, replace `http://localhost:<port>` references with the live deployed URL in the temporary HTML input (never send dead localhost links inside shareable review PDFs).
- **Credential-Free & Audience-Scoped Integration Docs**: Never include live signing keys, API keys, or environment secrets in shareable API usage or integration docs; document the auth scheme, expected claims, and environment variable placeholder, and add an explicit notice directing integrators to request the secret directly from the owner only if live access is needed so leaked docs cannot grant access. When external/partner projects integrate with a multi-tenant service, publish a separate Public guide (upload, search, fetch, project-scoped file listing only) and keep tenant/admin endpoints (tenant listing, context mutation, stats, purge) restricted to the Internal guide.

## Verification

1. **Text Extraction, Zero-Truncation & Element-Count Audit**: Assert rendered HTML `<table>` and materialized DOM `<svg>` counts match the source Markdown's pipe-table and Mermaid-block counts before printing (`pdftotext` alone misses silent blank blocks or `<table> count: 0` parser collapses). For generated data reports, programmatically assert that the first 40 and last 40 characters of every long response/clause and every participant row appear inside the extracted PDF/DOCX text so silent `[:N]` slicing cannot slip through. When `redact_pii=True`, grep `pdftotext` output for sample real participant names and assert `0 hits` across both directories and quote attributions. Always use case-insensitive matching (`grep -i`) when checking CSS-styled labels in `pdftotext` — `text-transform: uppercase` emits uppercase glyphs in the PDF text layer and makes valid mixed-case labels appear missing. Before compiling, run a quick prose check for repeated consecutive words (`\b([A-Za-z]+)\s+\1\b` outside code blocks), unbalanced backticks per line, and stale/removed `Stage N` cross-references. Then run `pdftotext output.pdf - | grep -iE "Syntax error|:---"` to confirm zero Mermaid parse failures and zero collapsed raw Markdown tables (exit code 1). For outward-facing or vendor-neutral docs, include forbidden internal names and AI vendor/model terms in the same grep audit on the compiled PDF text (`pdftotext`) — literal code/DB strings (e.g., `source: "ai_<vendor>"`) can leak vendor names even when prose is sanitized.
2. **Page Count & PDF Integrity**: Run `pdfinfo output.pdf` and check `Pages:` and `File size:`. Ensure file size is proportional (typically 500 KB - 2 MB for multi-page docs with vector SVGs).
3. **Per-Page Line Count Audit**: Run `for p in $(seq 1 $TOTAL); do pdftotext -f $p -l $p output.pdf - | wc -l; done` to verify no accidental orphan pages with under 30 lines exist.
4. **Visual Raster Check**: Convert Page 1 (cover card/layout), the widest or densest table/diagram page, and the final page (orphan/stub check) to PNG using `pdftoppm -png -r 130 -f <page_num> -l <page_num> output.pdf /tmp/verify_page` and verify visually that diagrams, equations, tables, and clickable links rendered cleanly with zero horizontal overflow, clipping, or trailing stub lines. Never treat OCR transcripts as authoritative for exact monospace hex IDs/hashes (tiny `0` vs `8` glyphs misread easily) — verify ID integrity against source text or `pdftotext`.
