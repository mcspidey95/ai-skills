# Human-First UX, Emotional Design, and WCAG 2.2 AA

Read this reference in Phase 0–2 whenever designing UI, forms, dashboards, onboarding, or
features — especially for **non-technical users**. Visual polish without behavioral clarity
creates the classic "looks pretty, fails in real use" trap.

## 1. Emotional design doctrine (don't skip the foundation)

- **Aarron Walter's hierarchy** (build upward, never decorate a broken floor):
  1. *Functional* (does it do the job?)
  2. *Reliable* (fast, accurate, doesn't lose work)
  3. *Usable* (clear, forgiving, learnable by a non-expert)
  4. *Pleasurable* (memorable voice, care, delight)
  Delight bolted onto a confusing interface feels insulting.
- **Don Norman's three levels** (all three run simultaneously):
  - *Visceral*: first-frame gut reaction (type, contrast, calm spacing, poise).
  - *Behavioral*: how it feels in the hand (latency, feedback, zero jank, clear affordances).
  - *Reflective*: the story and trust it leaves behind (honest copy, respect for the user's time).
- **Peak-End Rule (Kahneman / NN/g):** People judge an entire experience by its most intense
  moment (positive or negative!) and how it ends — not the average.
  - Spend boldness on the **first frame**, the **core completion/value moment**, and the
    **awkward states** (empty, error, downtime, 404).
  - Negative peaks (disappearing menus, wiped form inputs, cryptic errors) outweigh positive
    flourishes.
  - End flows cleanly (clear confirmation, relief, no "please don't go" exit popups).
- **Aesthetic-usability caution:** Pretty UIs make users initially *more forgiving* and can mask
  real confusion during reviews — users blame themselves instead of the UI. Always run the
  5-second clarity and task-completion tests independently of aesthetics.

### Three emotional product levers (pick the dominant one in Phase 1)
Adapted from product teardowns of Duolingo, Phantom, and Revolut (https://youtu.be/Du2lkZ_cux8)
— strip out the agency hype and apply the real mechanics:
- **Habit & Momentum (Duolingo pattern)** — for daily tools, learning, tracking, goal apps:
  - Replace flat checkmarks with brief *emotional feedback loops* (subtle bounce, glow, gentle
    encouragement on wins and calm, non-punitive correction on mistakes).
  - Animate *momentum* over time (progress fills, streaks, milestones, "X of Y completed").
  - If the brand has a mascot or companion character, give it subtle idle/reactive expressions;
    never invent a random mascot for a serious B2B tool that doesn't want one.
- **Approachability & Trust (Phantom pattern)** — for high-stakes, complex, or intimidating
  domains (finance, crypto, health, insurance, enterprise ops):
  - Treat *polish and smooth transitions as trust signals*, not decoration — careful execution
    tells nervous users careful people built this.
  - De-scare heavy flows with warm visuals, plain-language guidance, and forgiving step-by-step
    onboarding built for everyday people, not just pros.
- **Tactile Craft & Perceived Value (Revolut pattern)** — for premium, fintech, or data-rich
  products:
  - Polish the *welcome and onboarding* moments so quality and care register on first open.
  - Make data and key objects feel *tactile* (responsive chart scrub/glow, smooth number
    transitions, subtle tilt/light-catch on hero cards — never loud gimmicks).
  - Place quiet, reassuring micro-transitions inside sensitive moments (confirmations, security
    checks, payments) so precision compounds into confidence.

## 2. Anti-confusion & dashboard actionability (for real humans)

Design every view as if the reader is **non-technical, distracted, and has 30 seconds**.

- **5-second actionability test ("What? So what? Now what?"):**
  Without clicking anything, a visitor must be able to:
  1. Name the page's purpose (clear heading + short orientation if needed).
  2. Draw one conclusion from what's shown (e.g. a plain summary indicator, status label, or
     comparison context — never raw unexplained numbers).
  3. Pick the obvious next action (one primary CTA visually separated from secondary actions).
- **Semantic color coding & priority hierarchy (avoid monochrome wireframes):**
  Passing WCAG contrast with uniform neutral gray cards is not clarity — equal visual weight
  forces users to read every box just to find what matters. Assign a small, fixed,
  theme-aware semantic token set (soft tinted surface, border, 3–4 px top or left stripe, and
  tinted icon square — always paired with an icon + text label) for workflow state, priority/
  severity, stance/sentiment, and media/context categories so eyes lock onto urgent items first.
- **Guided progress rail & "Start Here" focal card:**
  On multi-stage review, triage, or workflow apps, place a clickable step progress rail
  (Done / Active `NEXT STEP` / Upcoming) near the top and lead the overview with a single
  plain-English verdict/action card (1–2 sentence status digest + one unmistakable primary CTA
  jumping straight to the next task).
- **Progressive & staged disclosure (max 2 levels!):**
  Show only what most users need up front; reveal specialized options on demand with clear
  button labels ("strong information scent"). NN/g notes that **3+ disclosure levels cause
  users to get lost** — if clicking deeper makes the page harder to understand, flatten and
  simplify the feature set instead of nesting more drawers/tabs/modals.
  - Use *staged disclosure* (linear steps) for sequential tasks (onboarding, checkout, wizards).
  - Keep *interdependent* decisions on one screen so users aren't flipping back and forth.
- **Mental-model language (no internal jargon, stack names, or raw enums):**
  Use the words users think in, not database or industry acronyms (e.g. "Change my insurance",
  not "Request QLE"). Never expose `snake_case` enums (`draft_review`, `ai_drafted`), internal
  stack/storage words (`MongoDB`, `Qdrant`, `on blur`, collection names), or pilot codes
  (`UC1`, `(Internal)`) in visible labels, subtitles, hints, or badges — map every enum through
  a plain-English label helper. Pick action verbs that match what actually happens (`Request
  Missing Form`, not `Add` when it doesn't upload). For document/compliance review workbenches,
  also load `references/review-workbenches.md`.
- **Tabs over endless scroll for distinct tasks:** In research with non-expert users, clear
  top-level tabs help orient what exists inside a complex view without losing context in a
  long scroll.
- **Hard toolbar & readable floor:** Cap visible primary controls in a header/toolbar at **~5**
  (e.g. search, view switch, primary action, single `Filters` popover with active-count badge).
  Don't stack 3 control bars above row one. Keep all real UI labels, badges, and metadata at
  **12 px or larger** — `9–11 px` micro-text and uppercase mono pills everywhere break
  scannability for non-technical and low-vision users.
- **Legend-to-matrix column parity:** When pairing an overall stacked summary bar above a side-by-side breakdown matrix (e.g. Topic × Stance), keep category order identical left-to-right across the legend and table columns so eyes map colors without mentally reordering.
- **No surprise side effects & truthful reset controls:** Every control must do what its label
  promises (a KPI card filters or opens detail — never secretly flips currency, hijacks the
  active tab, or saves sticky `localStorage` route state that warps the next visit). A
  `Clear filters` / reset action must reset **every** active filter (including persisted scope
  toggles) so users are never stranded on a confusing empty state.
- **Master-detail authoring & review workspaces:**
  - Make the master queue sidebar collapsible (`Hide Queue` / `Show Queue (N)`) so reviewers can expand the editing canvas to full width for long-form drafting.
  - Default supporting reference context (e.g. linked source quotes, prior history) to **collapsed** with a clear item-count header so primary editing controls sit immediately above the fold.
  - Cross-tab action buttons (e.g. `Draft Decision`, `Edit`) must navigate directly to an **existing** linked record ("edit what exists") instead of opening a blank creation form pre-filled with a raw quote fragment. Only open a create form when no linked entity exists, seeded with a clean topic summary.
- **Zero silent truncation in editorial, legal, and AI-draft views:** Never slice prose, quotes, redlines, or participant lists with hard character/item caps (`slice(0, N)`) in detail views, draft seeds, or exports. Use progressive disclosure (`Show all N items`) or full-height resizable boxes instead of hiding data silently.
- **Synced media + transcript citation integrity:** When pairing audio/video playback with clickable transcript turns, enforce canonical one-turn-per-line formatting (`[HH:MM:SS] [PHASE] Speaker: text`, stripping markdown bold markers and inline mid-sentence timestamps) on both backend ingest and frontend parsing so phase-prefixed turns never swallow the next speaker, and align citation timestamps programmatically against actual verbatim quote locations.
- **Compact mobile switcher labels:** At `<= 640px`, swap long top-level module tab labels for concise equivalents (e.g. `Hearings` | `Permits`) so sibling switchers fit comfortably without ellipsis truncation at `390px`.
- **Anti-reskin & navigation integrity (for existing apps):**
  - Never confuse styling (fonts, colors, borders, radii) with UX redesign. Restyle LAST, after
    fixing navigation, click depth, and page structure.
  - **One clean, predictable Back pattern:** place `← Back to <Parent>` cleanly *before/above*
    breadcrumbs or in the top-left header — NEVER embed a back arrow inside the middle of a
    breadcrumb chain (`Projects / [← Name] / DEV`). Give sibling views (e.g. `DEV | UAT | PROD`)
    a direct switcher in the header so users don't back out just to hop sideways.
  - **Prefer inline expansion over drawers-with-sub-tabs:** for primary reading/inspection
    flows (e.g. Changelog → Commits → Commit detail/diff), expand details **in place** where
    the user already is instead of forcing `Page → Tab → "View Details" → Side Drawer → Sub-tab`.
  - **Cross-link related data directly:** users reading a release note or environment update
    must reach its underlying commits/tests in **1 click**, never by switching tabs and manually
    searching again.
  - **Plain-English feature orientation:** every view gets a crisp 1-sentence subtitle stating
    what it is for and what to do here — don't assume a non-technical QA/Manager understands
    internal feature names.

### Environmental / spatial design (how the site feels to walk through)
Think of a web app like a physical building: clear entrances, sightlines, signposts, and rooms
arranged so visitors never feel lost or exhausted trying to get something done.
- **The 2-Click Rule:** every high-frequency user goal must take **1–2 clicks** from wherever
  they normally land — if a flow needs 4 clicks (`Page → Tab → View Details → Drawer → Sub-tab`),
  collapse the layers.
- **Frequency-weighted hierarchy (never dump every feature at equal weight):**
  - *Tier 1 — Daily / Primary:* always visible, top-level, unmistakable primary button.
  - *Tier 2 — Occasional / Secondary:* 1 click away (clean inline switch, expand row, or single
    `Filters` popover).
  - *Tier 3 — Rare / Admin / Setup:* tucked discreetly behind a Settings/gear icon or overflow
    menu — zero visual tax on daily users.
- **Guided discovery (for users who don't know what to do yet):** every landing, overview, and
  empty state must answer *"Where am I? What can I do here? What should I click first?"* using
  a plain-English 1-liner, one clear primary button, and gentle cross-links to the top 2–3 next
  steps. Never leave a first-time user staring at unexplained buttons or raw counts.
- **Effortless traversal (no dead ends):** preserve scroll/filter context on Back, expose direct
  sibling switchers (`DEV | UAT | PROD`), and offer inline cross-links between connected records
  (e.g. a release bullet opens its exact commits right underneath). People should *want* to stay
  and explore the app, never dread opening it.
- **Single owner for selection & focused drawers:** Keep open-drawer / selected-item state in
  one owner (never duplicated between page shell and child view). When a drawer or modal mixes
  unrelated jobs (viewing, inline editing, notes, audio, history, billing), split secondary
  workflows into tabs or focused routes instead of stacking modal-on-drawer-on-drilldown.
- **Core UX laws checklist:**
  - *Hick's Law*: fewer visible choices per view = faster decisions; highlight the recommended path.
  - *Miller's Law*: chunk dense info into digestible groups (don't dump walls of fields or KPIs).
  - *Jakob's Law*: follow familiar layouts and controls (underlined links, obvious buttons, nav
    where users expect it, search top-right/header, submit at bottom).
  - *Fitts's Law*: important targets big and close to the user's cursor/thumb.
  - *Zeigarnik Effect*: show progress indicators (`Step 2 of 4`, `Save & continue later`) for
    multi-step work so interrupted users know how to resume.
  - *Doherty Threshold*: respond visibly within **< 400 ms** (immediate button press state,
    optimistic update, or skeleton/progress cue so users never wonder "did it register?").

## 3. W3C COGA patterns (cognitive clarity beyond checkboxes)

- Make page purpose, current location (active nav/breadcrumbs), and control effects unmistakable.
- Avoid nested scrolling regions or tiny side-by-side scrollbars — users lose track of which
  area scrolls.
- Place controls *inside* or right next to the content they affect; separate unrelated regions
  with clear whitespace, borders, or surface contrast.
- Never make static headings/cards look like clickable buttons, or hide links in body text
  without underlines/distinct color.
- Pair important icons with short text labels (never mystery-meat icon-only nav for primary tasks).

## 4. Forms, inputs, empty states, and errors

- **Forms (GOV.UK Design System patterns):**
  - Start complex flows with one clear task/question group per step.
  - Keep visible `<label>`s above inputs (never placeholder-only labels).
  - Size inputs to content length: any summary or prose field that can exceed ~50 characters must use a multi-line resizable `<textarea>` (never a single-line `<input>` that overflows horizontally), and give primary authoring/draft textareas generous height (`>= 240px` min height) for comfortable reading and editing.
  - Use short, single-sentence hint text for format/why (no links inside hint text).
  - Turn off browser-default ugly tooltips (`noValidate`) when providing custom validation.
  - On submit error: **keep every valid value the user typed** (never wipe the form!), show an
    inline message *next to* the offending field explaining *what went wrong and how to fix it*,
    AND show an **error summary** at the top linking straight to each field (moving focus to it).
  - Mark *optional* fields rather than plastering red asterisks everywhere when most fields are
    required; if using color for required/error, add text/icon cues too.
- **Empty, loading, and error states (NN/g rules):**
  - Never leave a panel blank, and **never flash "No records" while data is still loading**.
  - Empty states must do 3 jobs: (1) confirm system status ("No goals set for Q1 yet"), (2)
    teach briefly what goes here (pull revelation — no forced full-screen product tours!), and
    (3) offer one direct action button to populate it (or try sample/demo data).
  - Never blame the user for server/system failures. State what happened, whether their work is
    safe, and give a clear recovery action (retry, go back, contact help).
  - Prefer **undo toasts** over blocking "Are you sure?" modals for reversible actions.

## 5. Accessibility baseline: WCAG 2.2 Level AA

Target **WCAG 2.2 Level AA** (backwards-compatible with 2.1 AA and 2.0 AA — satisfies the EU
European Accessibility Act / EN 301 549 v4.1.1 and US ADA Title II guidance). Never ship an
"accessibility overlay widget" as a substitute for real markup.

### New criteria in WCAG 2.2 (A & AA) most apps miss:
- **2.4.11 Focus Not Obscured (AA):** When an item gets keyboard focus, sticky headers, footers,
  or cookie banners must not completely hide it (`scroll-margin-top/bottom` on anchors/targets).
- **2.5.7 Dragging Movements (AA):** Every drag-and-drop, slider, or reorder interaction needs a
  single-click/tap alternative (e.g. Move up / Move down buttons).
- **2.5.8 Target Size Minimum (AA):** Pointer targets at least **24×24 CSS px** (or spaced so
  24 px circles don't overlap). Aim **44×44 px** on primary buttons and touch UIs.
- **3.2.6 Consistent Help (A):** If help/support/FAQ/chat appears across multiple pages, keep it
  in the same relative location/order every time.
- **3.3.7 Redundant Entry (A):** Never ask users to re-type information they already entered in
  the same session — auto-fill or let them pick it (except security re-entry).
- **3.3.8 Accessible Authentication (AA):** No memory/puzzle-only login gates (don't block
  password managers, copy/paste, or passkeys/magic links).

### Core WCAG 2.1 AA essentials (always verify *before* coding colors):
- Contrast: **4.5:1** body text, **3:1** large text (18pt+/14pt+ bold) and UI components/borders/focus rings.
- Color is never the sole indicator (add icon + text label for status, errors, required fields).
- Full keyboard operability: logical tab order, skip link, visible `:focus-visible`, dialogs trap
  focus + close on `Escape` + restore focus.
- Browser zoom to 200% and 320px/390px reflow without horizontal scrolling or clipped text.
- Semantic HTML (`<label>`, `<button>`, `<a>`, landmarks, one `<h1>`, descriptive `alt`).
  Implement toggles with native or Radix `<button role="switch" aria-checked>` (or
  `aria-pressed`) rather than static `ToggleLeft`/`ToggleRight` icon swaps, and give every
  icon-only button an `aria-label` (never rely on `title` tooltips, which fail on touch and
  screen readers).
- Reduced motion respected (`prefers-reduced-motion: reduce`).
- Media: accurate captions for video, transcripts for audio.

## 6. Next.js + Tailwind v4 / shadcn Web App Craft

- **Server Components by default:** Push `'use client'` to the smallest interactive leaf so
  GSAP/forms/state libraries don't ship on static shells.
- **Accessible primitives over hand-rolled widgets:** Use Radix/Base UI/shadcn for dialogs,
  comboboxes, menus, tabs, tooltips, and sheets — then **fully restyle them via semantic
  tokens** (`@theme` / CSS vars) so the app never looks like stock gray shadcn.
- **Styled App Router boundaries:** Always design `loading.tsx` (layout-matched skeletons),
  `error.tsx` (plain-language message + retry), and `not-found.tsx` in the product's voice.
- **Pre-hydration theme safety:** For light/dark mode toggles, set the class/attribute before
  first paint (`next-themes` or inline `<head>` script) so dark mode never flashes white.
- **Forms & mutations:** Use pending states (`useActionState` / `useFormStatus`), disable
  double-submit, show inline errors without layout shift, and support optimistic updates with
  clean rollback.
- **Web-app data alignment:** Use `font-variant-numeric: tabular-nums` on metrics, currency,
  dates, and table columns; wrap wide tables cleanly or provide card views on narrow screens.

## Sources grounded in this reference
- W3C WCAG 2.2 ("What's New in WCAG 2.2"): https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/
- W3C COGA ("Making Content Usable"): https://www.w3.org/TR/coga-usable/design_guide.html
- NN/g Peak-End Rule: https://www.nngroup.com/articles/peak-end-rule/
- NN/g Progressive Disclosure: https://www.nngroup.com/articles/progressive-disclosure/
- NN/g Empty States: https://www.nngroup.com/articles/empty-state-interface-design/
- NN/g 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/
- GOV.UK Design System (Validation / Error summary / Question pages): https://design-system.service.gov.uk/patterns/validation
- Emotional design product teardowns (Duolingo, Phantom, Revolut): https://youtu.be/Du2lkZ_cux8
