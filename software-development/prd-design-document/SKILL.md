---
name: prd-design-document
description: "Use when drafting PRDs, product plans, or tech specs."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [prd, design-doc, architecture, specification, engineering, microservices]
    category: software-development
    related_skills: [markdown-pdf-publishing, intern-engineering-roadmap, obsidian]
---

# Technical Design Document (PRD) Creation Skill

Transform raw ideas, RFP/proposal requirements, research findings, whiteboard photos, or meeting recordings into either **(A) Technical Design Documents (PRDs)** for enterprise microservices or **(B) Plain-English Product Build Plans** for multi-use-case applications reusing existing internal repos.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{VAULT_PATH}}`:** Absolute path to your documentation vault or repo root (e.g. `/home/you/Documents/MyVault`).
2. **Optional — `{{GATEWAY_NAME}}`:** Name of your API gateway / microservice mesh standard (default `Core Gateway`).
3. **Optional — `{{AUTH_SERVICE_NAME}}`:** Name of your perimeter auth/JWT service (default `Auth Service`).
4. **Optional — `{{OUTPUT_DIR}}`:** Directory where compiled PRD PDFs are written (default `~/Desktop`).

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md`, then remove this entire section.

---

## When to Use

- User asks to turn an idea, RFP/proposal, research dossier, whiteboard sketch, or meeting transcript into a product plan, technical design doc, or PRD.
- Specifying a new microservice, system architecture, or enterprise engine.
- Mapping requirements across existing internal codebases into a phased build and rapid demo plan.
- DO NOT use for generic high-level marketing pitches or slide decks (use `consulting-slide-design` or `powerpoint`).
- DO NOT use for intern task tracking and weekly homework assignments (use `intern-engineering-roadmap`).

## Mode Selection (Choose First)

- **Mode A — Microservice / Architecture PRD:** Follow Phases 1–3 below (8-pillar spec + `{{GATEWAY_NAME}}` enforcements + PDF).
- **Mode B — Product & Phased Build Plan (RFP / Multi-Use-Case Apps / Repo Reuse):** Follow the **Mode B** section at the bottom. Never substitute a terse summary or jargon-heavy architecture blueprint when the user asks for a build plan.

## Always-On Audience & Register Rules (Both Modes)

- **Deliver the plan, not a summary:** When asked for a plan, output the complete ordered plan directly — do not respond with a high-level recap of companion files.
- **Plain English over domain jargon:** Keep standard software-engineering terms, but translate domain-specific regulatory, legal, or paperwork terms/codes into plain English. Put a short 5–8 term glossary at the top whenever the domain carries specialized terminology; never assume the reader knows agency/form acronyms.
- **Keep deep forensics in companion docs:** Move exhaustive field-by-field catalogs, raw repo inventories, and primary-source verification logs into separate reference notes so the main plan stays readable and executable.
- **Inline cross-checkable citations:** Tag requirements, claims, and architecture reuse items with exact traceable sources (RFP section, Addendum Q# + PDF page #, slide deck + slide #, message #, verified local repo file paths, and clickable official URLs) so anyone reviewing the plan can cross-check claims directly.
- **Sanitize outward-facing specs (names & vendor/model neutrality):** Before delivering a stakeholder or client-facing Technical Design Document, remove internal team member names from diagrams, schemas, sample JSON/SQL records (including real populated speaker/staff names), and prose (replace with role titles such as Hearing Officer, Permit Engineer, or Reviewer; list only the requested author on top). Replace AI vendor, model, and tool names with vendor-neutral role terms (`LLM`, `STT Model`, `Vision / OCR Model`, `Embedding Model`, `Audio Slicing Subsystem`, `Cloud Object Storage`). Verify with a strict case-insensitive regex grep against both the Markdown source and the extracted PDF text (`pdftotext`).
- **Lead with Simple-English Flow + Three-Layer Stages + Real Linked Records:** Place a 5–7 block plain-English high-level flow diagram *above* the detailed technical architecture diagram. Pair each stage's plain-English explanation with a separate shaded Technical Details box — and, whenever a real test run exists, add a third green **Live Run Example** box tracing concrete inputs/outputs through that exact stage. In the Data Model section, include an ER diagram, an end-to-end linked trace showing one real record flowing across collections with **matching `_id` / foreign-key values preserved**, and real JSON/SQL sample records for **every** populated collection (explicitly noting collections that are empty by design until a later gate like human certification). Embed a side-by-side benchmark case (exact inputs → classified/extracted outputs → comparison against the real historical agency report → honest gaps) so proposal teams can write directly from verified evidence.
- **Audit Stage Numbering 1:1 Before Delivery:** Every `Stage N` label in the architecture diagram, section headings, state machines, and cross-references must match identically — keep reference sections (Data Model / ER Diagram, API Reference, Status/Next Steps) outside the `Stage N` sequence so a schema section is never mislabeled as a pipeline stage.
- **Factor Shared Multi-Use-Case Engines Around One Config Registry:** When multiple use cases overlap in core steps (e.g., document classification or splitting by contiguous page ranges vs. paragraph/issue spans vs. audio timestamps), design one parameterized shared service backed by one domain-scoped, admin-editable config collection (rather than duplicating classifiers or splitters per use case).

---

## Phase 1: The Clarification Gate (MANDATORY)

Before drafting a single line of the design document, audit the incoming context against the **6 Core Spec Anchors**. If any anchor is missing or ambiguous, **STOP immediately and ask the user to clarify**:

1. **Problem & Regulatory Mandate:** What exact business, customer, or legal problem does this solve (e.g. GDPR, HIPAA, PCI-DSS, DPDP Act)?
2. **Ingestion & Modality Scope:** What input formats must it handle (raw text, PDFs/Office docs, scanned images/OCR, audio/VoIP streams)?
3. **Architecture Pattern & Ingress:** Is this a `{{GATEWAY_NAME}}` mesh microservice, a standalone daemon, or a cloud proxy?
4. **Data Contracts & Persistence:** What databases or caches are involved (MongoDB collections, Redis ephemeral mappings, PostgreSQL)?
5. **Enforcements & Boundaries:** Does it require the 3 gateway fleet enforcements (`definitions.py` manifest, sync vs async execution separation, perimeter auth with `X-Tenant-ID` context)?
6. **Execution Target (Internal vs. Intern Discovery):** Is this for direct internal deployment (finalized models specified), or is it an intern/fresher assignment where candidate models must be formatted as **discovery blanks** (`<span class="model-blank">`) to force scientific benchmarking?

*Rule:* Never invent regulatory constraints, architecture patterns, or schemas. If unclear, ask.

---

## Phase 2: The Master 8-Pillar PRD Structure

Every generated design document must follow this exact 8-pillar technical structure:

### Pillar 1: Executive Mission & Business Context
- The business problem, customer pain point, or legal compliance risk.
- Explicit regulatory mandates (e.g. why customer data cannot touch external LLMs unredacted).
- The Core Architectural Mandate (one clear summary box).

### Pillar 2: Mesh / Gateway Integration Pattern
- Visual Mermaid architecture diagram showing ingress, authentication, routing, and workers.
- The 3 `{{GATEWAY_NAME}}` Fleet Enforcements:
  1. **Standard `definitions.py` Manifest:** Root contract defining `SERVICE_METADATA`, `resource_profile` (CPU/RAM budgets), and `TOOLS_MANIFEST` (Pydantic schemas).
  2. **Dual Execution Modes:** Synchronous RPC (<1s prompt tokenization) vs. Asynchronous worker queue (Redis Streams for heavy binary processing).
  3. **Gateway-Level Auth & Tenancy Offloading:** Perimeter JWT validation via `{{AUTH_SERVICE_NAME}}`; microservice reads injected `X-Tenant-ID` header directly.

### Pillar 3: High-Level Operational Architecture
- Sequential Mermaid flowchart of the processing pipeline (e.g. Ingestion -> Detection -> Filtering -> Binary Purge -> Adversarial QC -> Audit).
- Step-by-step technical explanation of each stage.

### Pillar 4: Architecture Review & Senior Directives
- Transcribed whiteboard models, meeting recordings, or stakeholder requirements.
- Highlighted callout cards for critical directives (e.g. *The "Fake Redaction" Catastrophe* — why cosmetic highlight boxes fail and physical binary stream erasure is required).
- Zero-cloud inference mandates and local hardware budgets.

### Pillar 5: Rules & Multi-Tenant Customization Hierarchy
- Flowchart showing rule resolution.
- **Global Base Layer:** Universal rules always active across all requests (checksum-validated national IDs via Verhoeff, Credit Card Luhn, Phone, Email, Secrets).
- **Tenant Profile Layer:** Organization-specific overrides in MongoDB (custom regex, custom AI entity labels, tenant whitelists/exception dictionaries, execution mode toggles).

### Pillar 6: Technical Model Criteria & Architectural Constraints
- Markdown comparison table detailing capabilities, CPU/RAM constraints, legacy tool failure modes, and candidate models.
- If an intern discovery doc: Render model candidates as styled discovery blanks:
  `<span class="model-blank">[CANDIDATE MODEL — TO BE RESEARCHED & BENCHMARKED]</span>`.
- If an internal engineering doc: State the finalized production engines (e.g. GLiNER 2.5, RapidOCR ONNX, Parakeet-TDT).

### Pillar 7: Database Schemas & Data Contracts
- Production JSON schemas for MongoDB collections (e.g. `tenant_profiles`, `audit_logs`).
- Strict privacy invariant: Never store, return, or log raw sensitive values in databases or error traces.

### Pillar 8: Quality Gates & Production Acceptance Criteria
- Concrete, verifiable pass/fail checklist:
  - Zero raw data leakage.
  - Physical binary stream erasure verified via extractors (`pdftotext`).
  - Deterministic mathematical checksum precision.
  - Local CPU/RAM execution verified.
  - Contract compliance (`definitions.py`).

---

## Phase 3: Vault Ingestion & PDF Export

1. **Vault Persistence:**
   Save the full document to `{{VAULT_PATH}}/Projects/<Project>-Technical-Design-Document.md` with complete YAML frontmatter (`tags: [project/work, work, microservices, design-doc, spec]`).
2. **Modern PDF Compilation:**
   Invoke the `markdown-pdf-publishing` pipeline:
   - Inject **Plus Jakarta Sans** and **JetBrains Mono**.
   - Render the Executive Cover Banner (Title, Subtitle, Badges, and 4-item Metadata Grid).
   - Ensure all Markdown lists have empty blank lines before item 1 to prevent text clumping.
   - Run Chromium `--dump-dom` with `--virtual-time-budget=8000` to materialize all Mermaid vector SVGs before printing to PDF.
   - Deliver final PDF to `{{OUTPUT_DIR}}/<Project>_Technical_Design_Document.pdf`.

---

## Mode B: Plain-English Product & Phased Build Plan

Use this workflow when turning an RFP, proposal, or multi-use-case product ask into an actionable engineering plan — especially when combining existing internal repositories and targeting a fast demo or phased rollout.

### Required Section Order (Do Not Reorder or Compress)

1. **Every Use Case & Every Requirement First:**
   - Before discussing architecture, reuse, or timelines, list *every* use case and *every* product requirement extracted from the source docs/decks (separate **Must-Have** vs **Nice-to-Have** per use case).
   - Explain each use case in 1–2 plain-English sentences describing what the human user actually does.
2. **Real-World Problems & Exact Solutions (Per Use Case):**
   - Document concrete real-world failure modes and edge cases discovered from actual forms, sample data, or stakeholder slides — never generic placeholder bullet points.
   - Pair each problem with the specific product feature that solves it, explicitly classifying the mechanism: **Deterministic Rule** (exact code/math/lookup — zero hallucination), **OCR/Vision** (layout/signature/stamp flagging with confidence gate), or **LLM** (semantic analysis/drafting grounded in retrieved sources).
3. **Existing-Codebase Reuse Breakdown:**
   - Audit candidate internal repos read-only before promising reuse. Compare stacks directly so merge friction is visible up front.
   - Break each use case into digestible sub-parts mapped to: **Base Repo (Plug-and-Play)**, **Modules to Port/Adapt**, and **Net-New Code to Build**.
   - Flag blocking pre-merge risks (auth/CORS gaps, hardcoded secrets, unindexed in-memory search, dead legacy routers, missing tenant isolation) so they are scheduled explicitly rather than discovered mid-sprint.
4. **Priority Order & Phased Roadmap:**
   - Rank use cases and features by user impact, reuse percentage, and external-dependency risk (e.g., favor export/public-API ingestion before slow enterprise live connectors).
   - Group into clear phases: **Phase 0 (Rapid Demo)** → **Phase 1 (Guaranteed MVP / Pilot)** → **Phase 2 (Full Parity)** → **Phase 3 (Live External Connectors & Enterprise Hardening)**.
5. **Time-Boxed Rapid Demo Plan (Day-by-Day):**
   - Anchor to one base repo and the target deadline.
   - Specify **what IS live & demoable** per module and **what is deliberately skipped/deferred** so scope stays realistic.
   - Provide a concrete day-by-day sequence naming the exact backend routes, frontend pages, and reused modules touched each day.
   - Cache curated real sample datasets locally before demo day so slow or WAF-protected external endpoints can never stall a live walkthrough.

### Mode B Pitfalls
- **Do not stall on clarification when source docs and target repos are already accessible** — audit the repos, collaborator design docs, and primary sources in parallel first, then draft the complete plan.
- **Check live local services and shared team schemas before designing new collections or vector stores** — inspect forwarded ports/tunnels (e.g., MongoDB, Qdrant) and teammate schema docs for shared naming conventions, audit-log formats, and embedding models so new modules link cleanly without vector-dimension or collection collisions.
- **Segregate mixed dataset archives into `inputs/`, `outputs/`, and `reference_*` before planning pipelines** — inspect zip manifests, CSV registers, and text-layer density first (byte count near page count from `pdftotext` indicates scanned image-only PDFs needing OCR); hardlink files (`os.link`) on the same filesystem to avoid duplicating large media while keeping ground-truth outputs and unrelated examples strictly separated from model inputs.
- **Never promise live third-party/government database connectors in Phase 0 or Phase 1** — external IT approvals and VPNs dominate lead time; prove value first on real exports, uploaded bundles, or public read APIs.
- **Separate `/draft/` vs `/approved/` with reusable `instructions.json` during RFP/multi-use-case planning** — write raw AI drafts into `/draft/`, promote only human-reviewed and sanitized docs plus a compact `instructions.json` into `/approved/`, and feed only `/approved/` into the next step. Seed a real MongoDB or SQL database directly from the approved design doc (before building the backend) and finish with a cross-artifact consistency audit across DB, Design Doc, Proposal Response, and Slide Deck.
- **Never hide real-world edge cases behind vague AI phrasing** — replace "AI checks completeness" or "AI summarizes comments" with the exact concrete checks (e.g., blank vs zero, confidence-gated OCR, opposing-stance clustering, form-letter unique-edit extraction, PII redaction gate, false-positive scrubbing).
- **Verify cited paths and page numbers before delivery/export** — run a quick disk/source check confirming every referenced local file path exists and every document citation points to the real section/page/Q# so proofreading catches drift before the doc ships as PDF.
- **Specify full-length media & reprocess invariants when designing AI ingestion pipelines** — never design fixed prefix truncation (`text[:N]`) for multi-hour transcripts (require turn-aligned overlapping windows with deduplication), shift chunk timestamps by `offset_sec` (formatting `>=3600s` as `[HH:MM:SS]`), re-slice cached demo chunks when full-duration mode is requested, and restrict `force_reprocess` deletes to AI-generated / unapproved records so manual and human-approved work is never overwritten.
- **Enforce strict set-intersection reconciliation & malformed-JSON retry** — compute coverage/zero-drop metrics with `len(mapped_ids & timely_ids)` (never raw `len(mapped_ids)`) so late, duplicate, or excluded items cannot skew coverage above 100% or mask an unmapped timely item; add a single retry around batched LLM JSON drafting calls and track participant roll-ups (`unique_commenters`, `public_only`, `organizations`, `items_per_commenter`) alongside item counts.
- **Verify live model access & timestamped audio support before long batch runs** — list/ping configured models against the active API key and check whether a dedicated STT endpoint returns turn timestamps; when it omits timestamps, run a timestamped multimodal audio model with domain vocabulary first and fall back to the dedicated STT endpoint on error.
- **Never pass an async generator expression into `str.join(...)` in Python scripts** — evaluate `await` inside a list comprehension (`[f"..." for x in items]`) before calling `join()`, and run a quick `ast` check on long-running benchmark scripts before launching so they do not fail with `TypeError: can only join an iterable`.
- **Keep generated reports 100% untruncated with UI-showcase breakdown views:** Never slice summaries, agency responses, permit redlines, verbatim quotes, or commenter lists (`[:220]`, `[:320]`, `[:25]`, `[:50]`) inside PDF/DOCX/CSV report generators — render long entries as full-width stacked cards instead of cramped multi-column tables, resolve section fallback fields (e.g., `section or section_type`) and include every action enum in rollup totals so counts sum cleanly, and embed a side-by-side category-by-stance matrix with visual stacked distribution bars (mirroring the planned UI view) plus humanized labels so exported reports double as proposal showcases.
- **Guard cross-team collection renames against active code references:** Before renaming any database collection to match updated spec naming, search all collaborator backend routes and shared frontend components for references — rename only unreferenced legacy collections across DB, code, and design doc together, and keep any collection actively queried by teammate modules intact so merges never break working endpoints.
- **Verify document content (not filenames) to separate inputs from ground-truth reports:** During benchmark corpus audits, inspect the internal title, issue date, and header of every ingested file — filenames such as `Draft_review.pdf` routinely represent pre-hearing internal technical reviews rather than final agency reports, and confirming the actual historical final report is absent from the input collection prevents benchmark leakage.
- **Specify two-tier regulatory citation linking (`Referred` vs `Suggested`):** When documents, comments, or findings reference rules and permits, design two explicit checks: (1) **Referred Citations** — direct exact/normalized lookup of citations explicitly stated in source text to clickable DB records (`found` vs `not_in_db`), and (2) **Suggested Citations** — semantic/embedding search plus AI relevance check across linked rulebooks and general permits for items that omit explicit citation numbers.
