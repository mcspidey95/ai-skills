---
name: dynamic-web-scraping
description: "Use when scraping SPAs into reusable zero-token scripts."
version: 1.1.0
author: Manish Bhat
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [web-scraping, playwright, automation, spa, pagination, csv, distillation]
    category: web
---

# Dynamic Web Scraping & Zero-Token Script Distillation

Autonomous workflow for scraping client-side rendered Single Page Applications (SPAs), dynamic event boards, directory catalogs, and infinite-scroll feeds requiring interactive pagination, structured data export, and automatic distillation into standalone zero-token scripts.

## Core Operational Directive: Zero-Token Script Distillation

Whenever asked to scrape, extract data, or build a dataset from a website:
1. **Execute & Verify First:** Interactively inspect the site, solve pagination/DOM quirks, and extract the dataset cleanly into the requested format (CSV/JSON).
2. **Mandatory Post-Extraction Distillation:** Never stop at delivering just the raw data artifact. Immediately and autonomously crystallize the successful extraction pipeline into a robust, standalone Python script.
3. **Self-Contained Single-File Packaging:** Never split distilled scripts across local sibling modules (`from helper import ...`). Inline all helper functions, parsers, and fallbacks into the standalone file so it can be shared and run anywhere without `ModuleNotFoundError`.
4. **Local Venv & Dependency Convergence:** If working within or targeting a project folder (e.g. `./<repo>/`), install required dependencies into the project's local virtualenv (`./venv/bin/pip install playwright && ./venv/bin/playwright install chromium`).
5. **Self-Bootstrapping Execution:** Embed an auto-bootstrap preamble so the script runs seamlessly whether invoked via `./script.py`, system `python3 script.py`, or inside an activated venv without dependency errors.
6. **Adjacent Output Default:** Default the output file (`DEFAULT_OUTPUT`) directly adjacent to the script in the same directory (`os.path.join(SCRIPT_DIR, "<dataset>.csv")`) so manual test runs don't pollute external directories, while supporting `-o / --output` CLI overrides.
7. **Dual-Run Parity Verification Gate:** Run the distilled script independently to produce a second dataset, and diff it against the baseline (`diff -u baseline.csv generated.csv`). Zero diff is the mandatory gate before saving or dispatching.
8. **Schema Preservation & Extension Order:** When target databases or downstream systems expect fixed columns (e.g. `date,description,event_name,link,location,time`), keep those compulsory columns first in fixed order. Append newly discovered fields as additional columns strictly after the required core set.
9. **Month-Dynamic Default & Discrete Date Generation:** Never hardcode a fixed month or static date slice that goes stale next month. Every periodic scraper must automatically default to the CURRENT calendar month dynamically (`datetime.now().strftime("%Y-%m")` or `date.today()`), while providing `-m / --month YYYY-MM` to target any arbitrary month and `--all` to export unconstrained archives. When expanding recurring workshops (weekly, bi-weekly), dynamically calculate explicit discrete dates (`YYYY-MM-DD`) for that month's calendar rather than emitting fuzzy recurrence strings. When scraping UI calendars (e.g. Outlook, FullCalendar), dynamically simulate forward/backward month navigation to reach the target month.
10. **Zero-Token Handoff:** State the exact rerun command (e.g. `./script.py` or `python3 script.py -m YYYY-MM`) so future periodic runs (next month/sprint) run deterministically with 0 AI token consumption.
11. **Multi-Target Delivery Packaging Protocol:** When delivering automation across multiple target URLs/domains:
    - Create a clean dated bundle root: `<Topic/Task Name> (YYYY-MM-DD)/`.
    - Organize individual subfolders per target (e.g. `1_<Site>_<Type>/`, `2_<Site>_<Type>/`), each containing the standalone `.py` script and the matching `.csv` dataset.
    - Stage a cumulative `requirements.txt` at the root consolidating all dependencies.
    - Include a concise `README.md` listing setup commands and per-script execution flags (`-m YYYY-MM`, `--all`, `-o`).
    - Package into a compressed `.zip` archive alongside the folder for direct inspection and dispatch.

## When to Use

- Target website renders items dynamically via client-side JavaScript rather than static server HTML.
- Listings require clicking "Load More", "Show More Results", or progressive scroll pagination.
- Target data needs to be extracted into clean tabular format (`.csv`) or structured `.json`.
- Target event or directory data is published as linked per-location documents (PDFs, DOCX files) instead of direct HTML cards.
- User requests extracting web data and expects reusable automation for future runs.
- Standard HTTP clients (`requests`, `curl`, `urllib`) return empty stubs or missing dynamic DOM elements.

Don't use for:
- Bot-walled Cloudflare Turnstile pages requiring live user session tokens (use `desktop-browser-relay`).
- Static, cacheable articles or paywalled text (use `blocked-page-recovery`).

## Architecture & Environment Setup

Install Playwright into your project's local virtualenv (recommended on PEP 668 Linux distros like Arch):
```bash
./venv/bin/pip install playwright
./venv/bin/playwright install chromium
```

### Self-Bootstrapping Script Template
Every distilled scraper script SHOULD include this preamble so it never breaks on missing interpreter paths or unactivated virtual environments. Always use `os.path.realpath(__file__)` rather than `os.path.abspath(__file__)` so symlinks placed in `~/.local/bin` resolve to the actual project directory hosting `venv/`:

```python
#!/usr/bin/env python3
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.realpath(__file__))

# Auto-bootstrap: prefer local project venv, parent venv, or cwd venv
try:
    import playwright
except ImportError:
    candidates = [
        os.path.join(SCRIPT_DIR, "venv", "bin", "python"),
        os.path.join(SCRIPT_DIR, "..", "venv", "bin", "python"),
        os.path.join(os.getcwd(), "venv", "bin", "python"),
    ]
    target_py = next((p for p in candidates if os.path.exists(p)), None)
    if target_py and sys.executable != target_py:
        os.execv(target_py, [target_py] + sys.argv)
    else:
        print("Error: 'playwright' is required. Run 'pip install playwright'.", file=sys.stderr)
        sys.exit(1)
```

## Procedure

### 1. Interactive Extraction & Pagination Solve
Write a standalone async runner to scratch (e.g. `/tmp/scrape_<task>.py`) or the target directory:

```python
import asyncio
import csv
import os
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://example.com/target", timeout=60000, wait_until="domcontentloaded")

        # 1. Handle interactive pagination
        # 2. Extract DOM data
        # 3. Write structured output

        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
```

### 2. Reliable "Load More" Pagination Loop
Client-rendered feeds typically attach click listeners to a specific leaf button that triggers asynchronous fetch calls:

```python
clicks = 0
max_clicks = 100
while clicks < max_clicks:
    # Scroll to bring potential trigger buttons and lazy-loaded items into viewport
    await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    await asyncio.sleep(0.5)

    # Click the leaf button only when visible in DOM
    clicked = await page.evaluate("""() => {
        const all = Array.from(document.querySelectorAll('button, a, div, span, p'));
        const btn = all.find(el =>
            el.children.length === 0 &&
            el.innerText &&
            el.innerText.trim().toUpperCase() === 'LOAD MORE RESULTS' &&
            el.offsetParent !== null
        );
        if (btn) {
            btn.click();
            return true;
        }
        return false;
    }""")

    if not clicked:
        break

    clicks += 1
    # Allow network fetch and React/Vue DOM hydration to settle
    await asyncio.sleep(1.5)
```

### 3. Semantic Card Scoped Extraction (Anti-Drop Pattern)
Never parse card content by splitting `innerText` on newlines (`innerText.split('\n')`). Variations across items (missing timestamps, absent registration links, multi-line titles) cause positional index shifts that corrupt or drop valid records.

Always extract by querying scoped child selectors within each card container:

```javascript
const items = Array.from(document.querySelectorAll('.card-item, .event-item'));
return items.map(card => {
    const titleEl = card.querySelector('.title, h2, h3');
    const dateEl = card.querySelector('.date, .time');
    const descEl = card.querySelector('.description, p');
    const linkEl = card.querySelector('a.link-main, a');

    return {
        title: titleEl ? titleEl.innerText.trim() : '',
        date: dateEl ? dateEl.innerText.trim() : '',
        description: descEl ? descEl.innerText.trim().split('\n').join(' ') : '',
        link: linkEl ? linkEl.href : ''
    };
});
```

### 4. Tabular CSV Serialization & Verification
Normalize text content, collapse embedded linebreaks, and enforce explicit column headers:

```python
output_path = os.path.join(SCRIPT_DIR, "output.csv")
os.makedirs(os.path.dirname(output_path), exist_ok=True)

fieldnames = ["date", "description", "event_name", "link", "location", "time"]
with open(output_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
```

Verify output integrity:
```bash
wc -l /path/to/dataset.csv
head -n 5 /path/to/dataset.csv
```

### 5. Final Distillation Delivery
1. Ensure the script is executable (`chmod +x <script>.py`).
2. If intended for global CLI use, symlink to `~/.local/bin/<command>`.
3. If deployed to a project directory, verify `venv` has dependencies installed.
4. Report:
   - Output data path and row count.
   - Script path.
   - Re-run command for future zero-token execution.

### 6. Multi-Target Packaging & Client Handoff
When delivering scrapers across multiple sites or endpoints:
1. Create a dated deliverable folder: `<Task_Title> (YYYY-MM-DD)/`.
2. Nest each target in its own subfolder: `<Index>_<Org>_<Type>/` (e.g. `1_Example_Org_Events/`), containing the standalone script (`.py`) and fresh export (`.csv`).
3. Generate a cumulative `requirements.txt` at the folder root combining all necessary dependencies across all scrapers.
4. Add a `README.md` at the root specifying the one-time environment setup, month targeting flags (`-m YYYY-MM`), and exact per-folder rerun commands.
5. Create a companion `.zip` archive alongside the folder for direct peer verification and sharing.

## Pitfalls

- **Stopping at the Raw CSV (Missing Script Distillation)**: Delivering only the scraped dataset without saving the extraction script forces the user to spend AI tokens every time they need fresh data. Always crystallize the logic into a reusable script.
- **System Python Playwright Gap & Missing Auto-Bootstrap**: Never execute Playwright scripts using default `python3` or `python` without an explicit virtualenv or bootstrap handler. On PEP 668 distros (Arch, Debian 12+), install Playwright inside a local virtualenv and auto-bootstrap to `./venv/bin/python`.
- **Adjacent Output Defaulting in Project Trees**: Default `DEFAULT_OUTPUT` to `os.path.join(SCRIPT_DIR, "<dataset>.csv")` rather than hardcoding paths like `~/Desktop`, while accepting `-o / --output` overrides.
- **Brittle Line-Index Splitting Trap**: Do not use `innerText.split('\n')` with fixed numerical array indices across repeated cards. Always query scoped child selectors per card container.
- **Embedded Newline Row Splitting in CSV**: Collapse whitespace/newlines (`.split('\n').join(' ')`) before serializing.
- **Leaf-Node Click Guard**: Target leaf elements (`el.children.length === 0`) and verify visibility (`el.offsetParent !== null`) before calling `.click()`.
- **Premature Network Idle on Polling Sites**: On sites with persistent WebSockets or analytics pings, use `wait_until='domcontentloaded'` followed by an explicit selector wait (`await page.wait_for_selector('.target-list')`).
- **Optional Action Link Fallback**: Never filter out cards solely because an action link query returned null; emit an empty string or parent page URL to preserve 100% coverage.
- **Document-Linked Schedules vs DOM Feeds (Hybrid LLM Architecture)**: When an event page links to monthly per-location flyers or calendar grids (`.pdf`, `.docx`), pure regex heuristics are fragile:
  1. Automated live discovery: crawl the landing page dynamically to find active document URLs.
  2. Text/table extraction: extract cells and page text using `pdfplumber` and `python-docx`.
  3. Parallel LLM structured parsing: feed raw extracted calendar text into a fast structured-JSON LLM endpoint (`responseMimeType: "application/json"`).
  4. Always implement a deterministic fallback (`--no-llm`) so the script functions even if no API key is set.
- **REST Concurrency for Multi-Document LLM Parsing**: Wrap document parsing in `concurrent.futures.ThreadPoolExecutor(max_workers=4)` to prevent sequential timeouts across many documents.
- **Symlinked CLI Wrappers & Canonical Script Pathing**: Always use `os.path.realpath(__file__)` so symlinked scripts still resolve their sibling `./venv/`.
- **LLM Model Lifecycle Check**: Query the provider's live model list endpoint instead of pinning retired model IDs that return `404 NOT_FOUND`.
- **Subfolder Virtualenv Discovery Trap**: Always check sibling (`./venv`), parent (`../venv`), and current working directory (`cwd/venv`) Python interpreters in auto-bootstrap preambles.
- **Modal Pointer Interception Trap in Authenticated SPAs**: Target the exact submit button ID or form-scoped selector inside modal dialogs (e.g. `#login-modal button[type="submit"]`).
- **Third-Party Telemetry Networkidle Timeout**: Use `wait_until="domcontentloaded"` on consumer portals running heavy analytics tags (Meta Pixel, GTM, TikTok).
- **Internal Calendar REST Discovery Over DOM Scraping**: Inspect browser network traffic for backend JSON endpoints (`/events/find/...`, `/api/events/...`) and query them inside the authenticated Playwright context.
- **Embedded Microsoft 365 / Outlook Published Calendar Interception**: Attach a Playwright response listener (`page.on('response', ...)`) to intercept Exchange JSON RPC endpoints (`action=FindItem`) rather than scraping obfuscated Fluent UI DOM nodes.
- **Over-Broad Directory Extraction (Scope Bleed vs Section Targeting)**: Scope DOM traversal to the target subsection heading container so unrelated cards don't pollute downstream datasets.
- **Category-First Pruning on Large Directories**: Scrape only the category index first and confirm which categories matter before crawling thousands of detail pages.
- **JSON-LD (`application/ld+json`) Pre-Check Before Playwright**: Check `<script type="application/ld+json">` for `CollectionPage` / `ItemList` via `urllib.request` first — it can eliminate browser overhead entirely when populated.
- **WordPress The Events Calendar (Tribe) REST API Discovery**: Probe `/wp-json/tribe/events/v1/events?start_date=YYYY-MM-DD&per_page=50` before scraping fragile front-end theme views.
- **Broken Iframe Embeds on Public Portals (Fallback to Portal Crawl)**: When embedded iframes use truncated URLs, crawl portal navigation, sibling subpages, and linked ticketing platforms instead.
- **Eventbrite Recurring Series Public API Discovery**: Extract series IDs with `r"(?:/e/|-)(\d{10,})(?:\?|$)"` and paginate `https://www.eventbrite.com/api/v3/series/<series_id>/events/?page_size=50&page=<n>` with stdlib `urllib.request` for real occurrence dates.
- **Unbounded Calendar API Archive vs. Active Window Filtering**: Default extraction to active/upcoming events (`event_start_date >= date.today()`), with `--all` for historical archives.
- **Static Date Trap & Non-Dynamic Script Distillation**: Always default to `datetime.now().strftime("%Y-%m")`, accept `-m / --month YYYY-MM`, and provide `--all`.
- **Sibling Module Fragmentation Trap (`ModuleNotFoundError`)**: Inline all helper logic into one standalone file.
- **Unverified Script Execution (Skipping Parity Diff Gate)**: Always run `diff -u baseline.csv generated.csv` and verify zero diff before finishing.
- **CSV Schema Column Ordering Violation**: Preserve required core columns first in fixed order; append extra columns at the end.
- **Recurrence Label vs Discrete Calendar Date Trap**: Fetch real occurrence dates from linked ticketing/calendar APIs first; only fall back to `calendar.monthcalendar(year, month)` weekday expansion when no live source exists.
