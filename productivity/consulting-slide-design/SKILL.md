---
name: consulting-slide-design
description: "Use when designing consulting-grade McKinsey style decks."
version: 1.0.0
author: Manish Bhat
derived_from: "Nous Research consulting slide design conventions (Apache-2.0), rewritten into a reusable B2B consulting deck template."
license: Apache-2.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [powerpoint, mckinsey, pitch-deck, presentation-design, consulting, pptx]
    category: productivity
    related_skills: [powerpoint]
---

# Consulting Slide Design System (McKinsey Style)

Author or revise presentation decks (`.pptx`) with top-tier management consulting aesthetics (McKinsey, BCG, Bain), suited for high-stakes B2B sales decks, executive briefings, or government presentations.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{BRAND_NAME}}`:** Parent organization or client brand name shown in slide breadcrumbs, titles, and takeaways (e.g. `Acme Corp`).
2. **Optional — `{{SUITE_NAME}}`:** Flagship product suite name used across portfolio slides (e.g. `Apex AI Suite`).
3. **Optional — `{{PRIMARY_ACCENT_HEX}}`:** Primary executive accent hex color for titles and key stripes (default `#051C2C`).

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md`, then remove this entire section.

---

## When to Use
Use when authoring or revising presentation decks (.pptx) that require top-tier management consulting aesthetics (McKinsey, BCG, Bain), high-stakes B2B sales decks, executive briefings, or government presentations.

## Core Design Philosophy (Flat, Minimalist, Rigorous)

1. **Light Theme Mandatory by Default:**
   - Always default to an executive Light Theme: `#F8FAFC` off-white canvas, pure white `#FFFFFF` cards, subtle 1pt `#E2E8F0` borders, and high-contrast Deep Slate `#0F172A` text. Never default to dark theme unless explicitly requested by the user.

2. **No Amateur Graphics & Zero Curved / Bubbly Edges:**
   - NEVER use bubbly rounded rectangle shapes (`ROUNDED_RECTANGLE`) or curved-corner boxes. They look toy-like, cause visible text misalignment, and scream amateur design.
   - Use clean, geometric sharp flat rectangles (`RECTANGLE`) with crisp 1pt borders (`#E2E8F0`) and solid full-height left accent stripes (0.05" / 3-4pt wide) or top accent headers.
   - Zero gradients, zero drop shadows, zero 3D shapes.
   - Maintain strict inner margins: set text frame margins to 0 explicitly and offset the text box by `0.14"-0.18"` inside the container shape.

3. **Vertical Card Proportional Fill & Anti-Clustering:**
   - Never cluster text at the top of a card and leave a dead empty void at the bottom.
   - In tall cards (e.g. 5-column feature pillars ~5" high), distribute sections evenly with calibrated paragraph spacing (`space_after = Pt(10-14)`), 8.5–9pt body text, and distinct metadata tags (`TARGET SECTOR`, `CORE CHALLENGE`, `OFFERING & CAPABILITY`, `TECH ARCHITECTURE`).
   - In grid cards (e.g. 3x2 microservice cards ~1.8" high), use exactly 3 concrete bullet points with bold lead-ins and `Pt(2.5-4)` spacing to fill the card geometry proportionally.

4. **Title & Badge Orphan Prevention:**
   - In narrow cards (width <= 2.5"), title + key tag (e.g. `ProductName [TAG]`) wraps into orphan brackets if font size exceeds 11pt. Keep title run <= 11pt and key tag <= 8.5pt so they fit cleanly on a single line.

5. **Customer Pitch Decks: Plain English & Zero Jargon Doctrine:**
   - *Brand Visibility:* Always clearly state the parent enterprise brand (`{{BRAND_NAME}}`) in breadcrumbs, titles, and takeaways.
   - *Zero Developer Jargon:* NEVER use backend acronyms, library names, or machine learning buzzwords (`SemVer`, `zero-shot`, `vector pipelines`, `FastAPI`, `Pydantic`, `Cytoscape`, `Qdrant`, `REST API`) in client-facing documents or pitch decks.
   - *The Problem-First Framing Doctrine (The "So What?" Rule):* Never merely describe what an AI tool ingests or converts (e.g. "turns manuals into a voice agent"). That explains mechanics, not value. Always explicitly articulate:
     1. The painful business bottleneck (e.g. "Eliminates long customer hold times and hours spent digging through policy books...").
     2. The concrete automated solution and outcome (e.g. "...by providing a 24/7 assistant that delivers verified answers instantly with zero wait time.").
     If you find yourself writing "Turns X into Y", stop and ask: *Why does the client care? What pain does this eliminate?*
   - *True Core Mission vs Tactical Feature:* Always pitch the true high-level business goal rather than mistaking a single tactical feature for the product purpose (e.g. a recruiting platform is a talent bridge connecting job seekers and campuses directly with corporate hiring desks; automated video screening is merely a feature of that platform). Never claim capabilities that do not exist.
   - *No Internal Engineering Badges on Customer Pitch Decks:* Never display internal development lifecycle badges (`READY TO DEMO`, `ACTIVE SPRINT`, `PLANNED ROADMAP`) on client-facing decks. Prospects see them as experimental or incomplete. Keep cards clean with just the product name, role, and problem-solution value unless an internal engineering audit is specifically mandated.
   - *Unified Suite Titles:* Avoid fragmenting portfolio slides with engineering status titles ("Completed Platforms", "In-Progress Projects"). Use a cohesive, authoritative title across portfolio slides (e.g. `{{SUITE_NAME}}: Core Enterprise Platforms`, `{{SUITE_NAME}}: Operations, Intelligence & Compliance`, `Upcoming Solutions: Specialized Industry Tracks`) to present an integrated commercial ecosystem.
   - *Universal / International Framing for Microservices:* When presenting modular microservice catalogs (e.g. a shared AI gateway), avoid regional lock-in (e.g. use "between languages" rather than specifying regional languages) so the deck pitches globally. For AI gateways, always highlight flexible connectivity to both frontier cloud models (Gemini, Claude, OpenAI) and private local models (vLLM, Ollama) to address enterprise data privacy and cost-efficiency.

6. **The Action Title Rule:**
   - Content slide titles must be active lead sentences that summarize the conclusion (e.g., "{{SUITE_NAME}} standardizes regulatory compliance, conversational sales, and release velocity"), not dead topic labels ("Projects List" or "Flagship Platforms").
   - Title font: Georgia or Serif / Modern Sans, 20–22pt Bold, Primary Navy (`{{PRIMARY_ACCENT_HEX}}`).
   - Top category tracker / breadcrumb: 8–9pt uppercase letterspaced (`#64748B`).
   - Hairline separator: 0.75pt clean line (`#E2E8F0`) below the title zone.

7. **Two-Part Presentation Structure for Client Decks:**
   - **Part 1: The Executive Portfolio Matrix (First 2–3 Slides):**
     - Grouped by product family / operational sector.
     - Each item contains ONLY:
       - Project Name (12–13pt bold)
       - Clean, crisp 1-line functional description (9.5–10pt regular)
       - Proportional, integrated status pill (Ready, In Progress, Planned) — omit on external client pitch decks unless specifically requested.
     - High whitespace, balanced grids, zero clutter.
   - **Part 2: Technical Deep Dives & Use Cases (Later Slides):**
     - Detailed breakdown for internal teams and technical discovery.
     - 3 horizontal split cards per slide:
       - Left column (35%): Platform Name, Category, Status, and The Problem It Solves.
       - Right column (65%): Concrete Enterprise Use Cases & Capabilities (bulleted) + Verifiable Deployment Citation.

8. **McKinsey Bottom Takeaway Bar (Slide Footer):**
   - Positioned at `y=6.4"` to `6.62"` with `height=0.52"-0.6"`.
   - Subtle white background card with 1pt border (`#E2E8F0`) and solid accent left stripe (`0.06"`).
   - Bold lead-in: `STRATEGIC IMPLICATION:` or `EXECUTIVE TAKEAWAY:` in 8.5–9.5pt bold, followed by a concise 1-sentence synthesis.

9. **Color System:**
   - Background Canvas: Pure White `#FFFFFF` or Off-White `#F8FAFC`.
   - Primary Executive Accent: `{{PRIMARY_ACCENT_HEX}}` (default Deep Navy `#051C2C`).
   - Dark Gray Body Text: `#334155`.
   - Secondary / Muted Text: `#64748B`.
   - Card Border: `#E2E8F0`.
   - Regional / Track Accent Palette (examples):
     - Public Sector A: Deep Teal `#0F766E`
     - Public Sector B: Executive Navy / Royal `#1E40AF`
     - Public Sector C: Deep Indigo `#4338CA`
     - Commercial A: Warm Amber `#D97706`
     - Commercial B: Tech Cobalt `#0284C7`
     - Commercial C: Deep Violet `#6D28D9`
