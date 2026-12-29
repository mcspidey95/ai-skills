#!/usr/bin/env python3
"""
Enterprise Markdown to PDF Compiler
Converts technical Markdown specs into executive corporate PDFs using headless Chrome.
Handles:
- Math ($...$ and $$...$$) placeholder shielding + KaTeX auto-render
- Mermaid v10 support
- Non-clipping code blocks (pre-wrap) & calibrated ASCII diagrams
- Status badge post-processing on rendered HTML (preventing markdown table HTML escaping)
- Executive corporate header card injection
- Two-step DOM materialization to eliminate JavaScript timing races
"""

import argparse
import html
import os
import re
import shutil
import subprocess
import tempfile
from datetime import datetime

import markdown

DEFAULT_ORG_TAG = "{{ORG_TAG}}"
DEFAULT_AUTHOR = "{{DEFAULT_AUTHOR}}"
DEFAULT_CONFIDENTIALITY_NOTICE = "{{CONFIDENTIALITY_NOTICE}}"
DEFAULT_ACCENT_COLOR = "{{DEFAULT_ACCENT_HEX}}"


def _css_string(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def _find_chrome_binary() -> str:
    for candidate in (
        "/opt/google/chrome/google-chrome",
        "/opt/google/chrome/chrome",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
    ):
        if candidate and os.path.exists(candidate):
            return candidate
    raise RuntimeError("No Chrome/Chromium binary found on system.")


def shield_math(md_text: str):
    """Extract $$...$$ and $...$ outside fenced code blocks and replace with placeholders."""
    placeholders = {}
    counter = 0

    parts = re.split(r"(```[\s\S]*?```)", md_text)
    for i in range(len(parts)):
        if parts[i].startswith("```"):
            continue
        text = parts[i]

        def repl_block(m):
            nonlocal counter
            key = f"ZZMATHBLOCK{counter}ZZ"
            counter += 1
            placeholders[key] = m.group(0)
            return key

        text = re.sub(r"\$\$[\s\S]*?\$\$", repl_block, text)

        def repl_inline(m):
            nonlocal counter
            inner = m.group(1)
            if re.match(r"^\d[\d,.\s]*$", inner):
                return m.group(0)
            key = f"ZZMATHINLINE{counter}ZZ"
            counter += 1
            placeholders[key] = m.group(0)
            return key

        text = re.sub(r"(?<!\$)\$(?!\$)([^\n$]+?)(?<!\$)\$(?!\$)", repl_inline, text)
        parts[i] = text

    return "".join(parts), placeholders


def restore_math(html_text: str, placeholders: dict) -> str:
    for key, val in placeholders.items():
        safe_val = val.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        html_text = html_text.replace(key, safe_val)
    return html_text


def tag_ascii_diagrams(html_text: str) -> str:
    """Distinguish ASCII box/tree diagrams from normal code blocks so diagrams don't wrap."""

    def repl_pre(m):
        full = m.group(0)
        if any(ch in full for ch in ["┌", "┐", "└", "┘", "├", "│", "─", "+---"]):
            return full.replace("<pre>", '<pre class="ascii-diagram">', 1)
        return full

    return re.sub(r"<pre>[\s\S]*?</pre>", repl_pre, html_text)


def compile_md_to_pdf(
    md_input_path: str,
    pdf_output_path: str,
    doc_id: str = "SPEC-01",
    org_tag: str = DEFAULT_ORG_TAG,
    title: str = "",
    subtitle: str = "",
    author: str = DEFAULT_AUTHOR,
    classification: str = "Internal Engineering",
    target_release: str = "v1.0 GA",
    accent_color: str = DEFAULT_ACCENT_COLOR,
    confidentiality_notice: str = DEFAULT_CONFIDENTIALITY_NOTICE,
    doc_date: str = "",
):
    with open(md_input_path, "r", encoding="utf-8") as f:
        raw_md = f.read()

    if not title:
        m_title = re.search(r"^#\s*(.*?)$", raw_md, re.MULTILINE)
        title = (
            m_title.group(1).strip()
            if m_title
            else os.path.splitext(os.path.basename(md_input_path))[0]
        )

    if not doc_date:
        doc_date = datetime.now().strftime("%B %Y")

    clean_md = re.sub(r"^#\s*.*?\n---\n", "", raw_md, count=1, flags=re.DOTALL)
    clean_md = re.sub(
        r"(\d+\.\s+\[.*?\]\(.*?\)\s*`\[.*?\]`)",
        lambda m: re.sub(r"\s*`\[(.*?)\]`", "", m.group(0)),
        clean_md,
    )

    # Ensure a blank line precedes any Markdown table outside fenced code blocks
    md_parts = re.split(r"(```[\s\S]*?```)", clean_md)
    for idx in range(len(md_parts)):
        if not md_parts[idx].startswith("```"):
            md_parts[idx] = re.sub(
                r"([^\n])\n(\|[^\n]+\|\n\|[\s:\-\|]+\|)",
                r"\1\n\n\2",
                md_parts[idx],
            )
    clean_md = "".join(md_parts)

    shielded_md, math_placeholders = shield_math(clean_md)

    html_body = markdown.markdown(
        shielded_md,
        extensions=["tables", "fenced_code", "codehilite", "def_list", "attr_list"],
    )

    html_body = restore_math(html_body, math_placeholders)
    html_body = tag_ascii_diagrams(html_body)

    def badge_replacer(match):
        text = match.group(1)
        if "IMPLEMENTED" in text or "READY" in text:
            return f'<span class="badge badge-success">{text}</span>'
        if "PENDING" in text:
            return f'<span class="badge badge-warning">{text}</span>'
        if "P0" in text:
            return f'<span class="badge badge-danger">{text}</span>'
        if "P1" in text:
            return f'<span class="badge badge-warning">{text}</span>'
        if "P2" in text:
            return f'<span class="badge badge-info">{text}</span>'
        if "FUTURE" in text or "v1.1" in text:
            return f'<span class="badge badge-purple">{text}</span>'
        if "Core" in text:
            return f'<span class="badge badge-info">{text}</span>'
        return f'<span class="badge badge-neutral">{text}</span>'

    html_body = re.sub(
        r"<code>\[(IMPLEMENTED|READY|PENDING v1|FUTURE v1\.1\+|P0|P1|P2|Core|Utility)\]</code>",
        badge_replacer,
        html_body,
    )
    html_body = re.sub(
        r"\[(IMPLEMENTED|READY|PENDING v1|FUTURE v1\.1\+|P0|P1|P2|Core|Utility)\]",
        badge_replacer,
        html_body,
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"></script>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

  @page {{
    size: A4 portrait;
    margin: 16mm 14mm 18mm 14mm;
    @top-left {{
      content: "{_css_string(org_tag)}";
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 7.5pt;
      font-weight: 700;
      color: #94a3b8;
      letter-spacing: 0.08em;
    }}
    @top-right {{
      content: "{_css_string(title.upper()[:42])}";
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 7.5pt;
      font-weight: 700;
      color: #94a3b8;
      letter-spacing: 0.08em;
    }}
    @bottom-left {{
      content: "{_css_string(confidentiality_notice)}";
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 7.5pt;
      font-weight: 600;
      color: #94a3b8;
      letter-spacing: 0.05em;
    }}
    @bottom-right {{
      content: "Page " counter(page);
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 8pt;
      color: #475569;
      font-weight: 700;
    }}
  }}

  * {{ box-sizing: border-box; -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }}
  body {{ font-family: 'Plus Jakarta Sans', -apple-system, sans-serif; color: #1e293b; line-height: 1.55; font-size: 9.8pt; background: #fff; margin: 0; }}

  .corporate-header {{
    background: #f8fafc; border: 1px solid #e2e8f0; border-top: 4px solid {accent_color};
    border-radius: 8px; padding: 22px 26px; margin-bottom: 22px; break-inside: avoid;
  }}
  .corp-super-title {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }}
  .corp-org-tag {{ font-size: 8pt; font-weight: 800; text-transform: uppercase; letter-spacing: 0.12em; color: {accent_color}; }}
  .corp-doc-id {{ font-family: 'JetBrains Mono', monospace; font-size: 8pt; font-weight: 600; color: #475569; background: #e2e8f0; padding: 2px 8px; border-radius: 4px; }}
  .corp-title {{ font-size: 19pt; font-weight: 800; color: #0f172a; line-height: 1.25; margin: 0 0 6px 0; }}
  .corp-subtitle {{ font-size: 10pt; color: #475569; margin: 0 0 16px 0; font-weight: 500; }}
  .corp-meta-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; padding-top: 12px; border-top: 1px solid #e2e8f0; }}
  .meta-col {{ display: flex; flex-direction: column; }}
  .meta-lbl {{ font-size: 7pt; text-transform: uppercase; letter-spacing: 0.08em; color: #64748b; font-weight: 700; margin-bottom: 2px; }}
  .meta-val {{ font-size: 8.8pt; font-weight: 600; color: #0f172a; }}

  h1 {{ font-size: 14.5pt; font-weight: 800; color: #0f172a; margin-top: 24px; margin-bottom: 10px; padding-bottom: 5px; border-bottom: 2px solid #e2e8f0; break-after: avoid; }}
  h2 {{ font-size: 12pt; font-weight: 700; color: #1e3a8a; margin-top: 18px; margin-bottom: 8px; break-after: avoid; }}
  h3 {{ font-size: 10.8pt; font-weight: 700; color: #334155; margin-top: 14px; margin-bottom: 6px; break-after: avoid; }}
  h4 {{ font-size: 10pt; font-weight: 700; color: #0f172a; margin-top: 12px; margin-bottom: 4px; break-after: avoid; }}
  p {{ margin: 0 0 9px 0; color: #334155; }}
  strong {{ color: #0f172a; }}
  ul, ol {{ margin: 6px 0 12px 0; padding-left: 20px; }}
  li {{ margin-bottom: 5px; color: #334155; }}
  li::marker {{ color: {accent_color}; font-weight: 700; }}

  table {{ width: 100%; border-collapse: separate; border-spacing: 0; margin: 14px 0; font-size: 8.5pt; border: 1px solid #cbd5e1; border-radius: 6px; overflow: hidden; }}
  tr {{ break-inside: avoid; }}
  th {{ background: #f1f5f9; color: #0f172a; padding: 7px 9px; border-bottom: 2px solid #cbd5e1; border-right: 1px solid #e2e8f0; text-align: left; font-weight: 700; font-size: 7.8pt; text-transform: uppercase; }}
  th:last-child {{ border-right: none; }}
  td {{ padding: 6px 9px; border-bottom: 1px solid #e2e8f0; border-right: 1px solid #f1f5f9; color: #334155; vertical-align: top; word-break: break-word; }}
  td:last-child {{ border-right: none; }}
  tr:last-child td {{ border-bottom: none; }}
  tr:nth-child(even) td {{ background-color: #f8fafc; }}

  .badge {{ display: inline-block; font-size: 7.2pt; font-weight: 700; padding: 2px 6px; border-radius: 4px; text-transform: uppercase; white-space: nowrap; }}
  .badge-success {{ background: #dcfce7; color: #15803d; border: 1px solid #bbf7d0; }}
  .badge-warning {{ background: #fef3c7; color: #b45309; border: 1px solid #fde68a; }}
  .badge-danger {{ background: #fee2e2; color: #b91c1c; border: 1px solid #fecaca; }}
  .badge-info {{ background: #e0f2fe; color: #0369a1; border: 1px solid #bae6fd; }}
  .badge-purple {{ background: #f3e8ff; color: #7e22ce; border: 1px solid #e9d5ff; }}
  .badge-neutral {{ background: #f1f5f9; color: #475569; border: 1px solid #e2e8f0; }}

  pre, .codehilite pre {{
    background: #0f172a; color: #f8fafc; padding: 11px 13px; border-radius: 6px;
    font-family: 'JetBrains Mono', monospace; font-size: 7.8pt; line-height: 1.42;
    white-space: pre-wrap; word-break: break-word; overflow-wrap: anywhere;
    overflow: visible; border: 1px solid #1e293b; margin: 10px 0;
  }}
  pre.ascii-diagram {{
    background: #0f172a; color: #e2e8f0; padding: 10px 12px; border-radius: 6px;
    font-family: 'JetBrains Mono', monospace; font-size: 6.35pt; line-height: 1.32;
    white-space: pre; word-break: normal; overflow-wrap: normal;
    overflow: visible; break-inside: avoid; border: 1px solid #1e293b; margin: 12px 0;
  }}
  code {{ font-family: 'JetBrains Mono', monospace; font-size: 8pt; }}
  p code, li code, td code {{ background: #f1f5f9; color: #0f172a; padding: 1px 4px; border-radius: 4px; font-weight: 500; border: 1px solid #e2e8f0; word-break: break-word; }}
  hr {{ border: none; border-top: 1px solid #e2e8f0; margin: 18px 0; }}

  .katex-display {{ margin: 10px 0 !important; padding: 8px 12px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; overflow-x: visible; }}
  .katex {{ font-size: 1.02em; }}

  .mermaid-container {{ margin: 14px auto; padding: 12px; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; break-inside: avoid; display: flex; justify-content: center; }}
  .mermaid svg {{ width: 100% !important; max-width: 100% !important; max-height: 820px !important; height: auto !important; display: block; margin: 0 auto; }}
</style>
</head>
<body>

<div class="corporate-header">
  <div class="corp-super-title">
    <span class="corp-org-tag">{html.escape(org_tag)}</span>
    <span class="corp-doc-id">{html.escape(doc_id)}</span>
  </div>
  <div class="corp-title">{html.escape(title)}</div>
  <div class="corp-subtitle">{html.escape(subtitle or "Executive Technical Specification & Action Plan")}</div>
  <div class="corp-meta-grid">
    <div class="meta-col">
      <span class="meta-lbl">Author / Lead</span>
      <span class="meta-val">{html.escape(author)}</span>
    </div>
    <div class="meta-col">
      <span class="meta-lbl">Target Release</span>
      <span class="meta-val">{html.escape(target_release)}</span>
    </div>
    <div class="meta-col">
      <span class="meta-lbl">Classification</span>
      <span class="meta-val">{html.escape(classification)}</span>
    </div>
    <div class="meta-col">
      <span class="meta-lbl">Date</span>
      <span class="meta-val">{html.escape(doc_date)}</span>
    </div>
  </div>
</div>

{html_body}

<script>
  mermaid.initialize({{ startOnLoad: true, theme: 'neutral', securityLevel: 'loose' }});
  document.addEventListener("DOMContentLoaded", function() {{
    renderMathInElement(document.body, {{
      delimiters: [
        {{left: '$$', right: '$$', display: true}},
        {{left: '$', right: '$', display: false}}
      ],
      throwOnError: false
    }});
  }});
</script>
</body>
</html>
"""

    work_dir = os.path.dirname(os.path.abspath(pdf_output_path))
    os.makedirs(work_dir, exist_ok=True)
    html_tmp = os.path.join(tempfile.gettempdir(), f"render_{doc_id}.html")
    dom_tmp = os.path.join(tempfile.gettempdir(), f"dom_{doc_id}.html")

    with open(html_tmp, "w", encoding="utf-8") as f:
        f.write(html_doc)

    chrome_bin = _find_chrome_binary()
    user_data_dir = tempfile.mkdtemp()

    cmd_dom = [
        chrome_bin, "--headless=new", "--no-sandbox", "--disable-dev-shm-usage",
        f"--user-data-dir={user_data_dir}", "--virtual-time-budget=12000",
        "--run-all-compositor-stages-before-draw", "--dump-dom", html_tmp,
    ]
    res_dom = subprocess.run(cmd_dom, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res_dom.returncode != 0:
        raise RuntimeError(f"DOM materialization failed: {res_dom.stderr}")

    with open(dom_tmp, "w", encoding="utf-8") as f:
        f.write(res_dom.stdout)

    cmd_pdf = [
        chrome_bin, "--headless=new", "--no-sandbox", "--disable-dev-shm-usage",
        f"--user-data-dir={user_data_dir}", "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_output_path}", dom_tmp,
    ]
    res_pdf = subprocess.run(cmd_pdf, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res_pdf.returncode != 0:
        raise RuntimeError(f"Print to PDF failed: {res_pdf.stderr}")

    print(f"Successfully compiled {pdf_output_path} ({os.path.getsize(pdf_output_path):,} bytes)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compile Markdown to Corporate PDF")
    parser.add_argument("input_md", help="Path to input Markdown file")
    parser.add_argument("output_pdf", help="Path to output PDF file")
    parser.add_argument("--doc-id", default="SPEC-01", help="Document Identifier (e.g. SPEC-01)")
    parser.add_argument("--org-tag", default=DEFAULT_ORG_TAG, help="Organization / Portfolio Tag")
    parser.add_argument("--title", default="", help="Document Title")
    parser.add_argument("--subtitle", default="", help="Document Subtitle")
    parser.add_argument("--author", default=DEFAULT_AUTHOR, help="Author Name / Title")
    parser.add_argument("--classification", default="Internal Engineering", help="Document Classification")
    parser.add_argument("--target-release", default="v1.0 GA", help="Target Release")
    parser.add_argument("--accent", default=DEFAULT_ACCENT_COLOR, help="Hex accent color")
    parser.add_argument(
        "--confidentiality-notice",
        default=DEFAULT_CONFIDENTIALITY_NOTICE,
        help="Footer confidentiality notice",
    )
    parser.add_argument("--date", default="", help="Display date (defaults to current Month Year)")
    args = parser.parse_args()

    compile_md_to_pdf(
        args.input_md,
        args.output_pdf,
        doc_id=args.doc_id,
        org_tag=args.org_tag,
        title=args.title,
        subtitle=args.subtitle,
        author=args.author,
        classification=args.classification,
        target_release=args.target_release,
        accent_color=args.accent,
        confidentiality_notice=args.confidentiality_notice,
        doc_date=args.date,
    )
