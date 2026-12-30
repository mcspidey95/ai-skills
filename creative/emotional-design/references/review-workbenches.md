# Review, Authoring & Document-Processing Workbenches

Load this reference **only** when building document/case/hearing/compliance/RAG review apps, multi-step intake portals, or master-detail authoring tools. Marketing sites, portfolios, and simple dashboards can skip it.

Keep `SKILL.md` lean: this file is the single home for review-workbench rules promoted from live production feedback rounds.

## 1. Content Integrity (Never Clip or Mix Records)
- **Zero silent truncation:** Never hard-slice prose, quotes, redlines, citations, or participant lists (`slice(0, N)`, `[:220]`) in detail views, editor handoffs, or PDF/DOCX/CSV exports. Use progressive disclosure (`Show all N items`) or full-height resizable boxes.
- **Sentence-boundary excerpts:** For PDF/RAG citations, flatten line wraps and snap extracted snippets to complete sentence boundaries (`. `, `! `, `? `) — never chop mid-word or mid-clause.
- **Canonical IDs only:** Never merge two unlinked backend arrays into one UI card list without a shared canonical ID (ghost rows with missing action buttons break user trust).
- **Two-tier citations:** Visually separate verbatim **Referred Citations** (explicitly quoted in the record) from AI **Suggested Citations** (semantic/lexical matches).
- **Synced media + transcripts:** Store and render canonical one-turn-per-line transcripts (`[HH:MM:SS] [PHASE] Speaker: text`, stripping markdown bold markers and inline mid-sentence timestamps) on both ingest and display. Programmatically align citation timestamps to actual verbatim quote positions. When opening a recording/transcript from a quote pill, highlight and `scrollIntoView` the matching turn instead of leaving the transcript pinned at the top.
- **Safe API unwrapping:** Normalize object envelopes (e.g., `{ iso_date, source_date_type, page_number }`) through a typed helper before rendering JSX children (avoids React error #31).

## 2. Master-Detail & Authoring Ergonomics
- **Collapsible, sticky viewport-bounded queue:** Make the left master queue collapsible (`Hide Queue` / `Show Queue (N)`) and constrain it to `lg:sticky lg:top-4 lg:max-h-[calc(100vh-2rem)]` with an internal scrollbar so a 20+ item sidebar never stretches dead whitespace beside a shorter editor.
- **Collapse supporting reference context by default:** Start linked quotes/history panels collapsed with a clear item-count header (`N linked quotes · Click to expand`) so the primary writing workspace sits immediately above the fold. On wide desktops (`>= 1280px`), consider an optional split-scroll side drawer so expanding quotes doesn't push the draft down.
- **Edit what exists first:** Cross-tab buttons (`Draft Decision`, `Open`) must navigate to an existing linked record first (guard mount-time selection effects against incoming `initialSelectedId`). Open a blank create form only when no linked entity exists, seeded with a clean topic summary (never a raw verbatim quote).
- **Prose-sized inputs:** Any summary, note, rationale, or prose field exceeding ~50 characters must be a multi-line resizable `<textarea>` (never a single-line `<input>`). Size primary draft editors to `>= 240px` min height (optionally auto-expanding up to ~480px so long drafts avoid nested scrollbars).
- **Side-by-side comparison:** Whenever a finding asks a reviewer to verify a contradiction across two documents, provide a dual-pane modal opening both live PDFs/sources side by side.
- **Bidirectional page jump pills:** Attach clickable source/page jump pills (`Cover Letter · p. 1`, `Form 1 · p. 15–19`) to chronology/date/audit rows so reviewers jump straight to the exact page.

## 3. DB-Backed Edits, Modal Clarity & Role Signposting
- **No `localStorage` for reviewer edits:** Persist reviewer notes, checkpoints, citations, and segment overrides directly to the database (with an honest saved indicator and `audit_log` entry). Reserve `localStorage` solely for cosmetic UI prefs like light/dark mode.
- **Modal-first editing over cramped dropdowns:** Replace dense inline checkpoint dropdown panels with a focused `Edit` modal supporting row-level `Add / Edit / Delete`, notes, and explicit save.
- **Explain non-obvious save actions:** Add a crisp 1-line helper in create/edit modals explaining what the primary save button creates or changes.
- **Clear portal roles & unambiguous action verbs:** Badge external vs internal portals distinctly (e.g. `Applicant Filing Portal` vs `Agency Staff Review`). When two intake buttons sit side by side (`Start New Application` vs `Upload Mailed Packet`), add short tooltips/helpers. Pick exact verbs matching the action (`Request Missing Form (RFI)`, never `Add to RFI Letter` when users read "add" as uploading a file).
- **Intermediate multi-file verification gate:** On high-stakes multi-document intake pipelines, isolate file/segment/page-range verification on its own route (allowing N additional PDFs, editable page bounds, missing-form stars, gap counter, and notes) before downstream tabs compute derived findings.
- **Honest triage KPIs:** Show `unassigned / total` ratios where sub-bucket numerators and denominators sum cleanly to the headline queue total.
- **Immediate privacy toggle feedback:** Every `Hide PII` / redaction switch must show unmistakable live visual change (masking personal names as well as contact details, or displaying a masked-item count) AND propagate into every child preview/transcript modal — masking the outer card list while showing unmasked speaker names inside an opened recording leaks PII.
- **Event-backed workflow trackers:** Status trackers must mark human-gated milestones complete only from real state or authored events (e.g., an actual staff-issued request record), never from proxy flags such as `missingItems.length > 0`.
- **Newest-first provenance logs:** Distinguish automated checks, human actions, and external responses visually in chronological threads.

## 4. Clean White-Label Copy & Pre-Demo Hygiene
- **Zero stack/dev jargon in visible UI copy:** Never put `MongoDB`, `Qdrant`, `Postgres`, `"on blur"`, raw collection names (`permit_checklist_evaluations`), database badges, `(Internal)`, or pilot codes (`UC1`, `UC2`) in visible navbars, subtitles, helper hints, or empty states. (`scripts/audit.mjs` automatically warns on these.)
- **DB-driven tenant branding:** Store `product_name`, `brand_logo`, `brand_tagline`, `accent_light`, and `accent_dark` in tenant settings; never hardcode client names or hex overrides. Render transparent PNG/SVG logos bare on both headers (`h-10`–`h-11 w-auto object-contain`) and login pages (`h-14`–`h-16`) without wrapping square card boxes/borders/shadows; show a tinted icon container solely as an `onError` / missing-logo fallback.
- **Single shared API client:** Route every component and drawer fetch through the project's shared API helper (`apiRequest` / single `NEXT_PUBLIC_API_BASE_URL` env var) — never hardcode an alternate env var name with a `localhost:8000` fallback inside a component, which passes locally and silently fails with `"Failed to fetch"` in production.
- **Skeptical mockup review:** When stakeholders share AI-generated mockup screenshots inside `.docx`/PDF feedback docs, extract and inspect the images visually first; implement only explicit written requirements and genuine UX fixes, never hallucinated chrome/buttons.
- **Pre-demo tenant hygiene check (before sharing any URL or capturing screenshots):**
  1. Confirm remote deployed commit matches local build (no 404 routes on live host).
  2. Inspect `/admin/prompt` (no legacy/cross-client prompts left in the tenant DB).
  3. Confirm rules/library pages are seeded (or clearly marked pending, never shown as dead zero-states in pitch decks).
  4. Verify light + dark branding, logo clarity, and live auth cookies (`localhost` vs `127.0.0.1` hostname parity).
- **Maintain a manual UI Change Log** during live review rounds so recurring fixes graduate into `references/review-workbenches.md` or automated checks in `scripts/audit.mjs`.
