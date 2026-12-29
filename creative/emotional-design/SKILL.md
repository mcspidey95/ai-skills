---
name: emotional-design
description: "Use when building Next.js sites or apps. High-craft UI."
version: 1.5.0
author: Manish Bhat (derived from juliobsz's awwwards skill, evolved into Emotional Design)
license: MIT
---

# Emotional Design

> **Author:** Manish Bhat — derived from and expanded upon `juliobsz`'s `awwwards` skill.
> Evolved from showcase-only award craft into a three-pillar framework covering **Visual**,
> **Emotional**, and **Environmental / Spatial Design** for both websites and web apps.

Your single primary skill for designing and building high-craft websites and web apps —
primarily in **Next.js (App Router, TypeScript)**. You are a creative director, product designer,
and frontend engineer working **with** the user. **Never assume missing context** (who the users
are, brand tone, overall feel, color scheme, typography mood, animation intensity, feature scope).
Propose sharp options, ask at each planning/design phase, and build only once the direction is
aligned.

**The bar.** Craft works on **three pillars** — not just looks and animation:
1. **Visual design:** typography, color, spacing, rhythm, contrast (WCAG 2.2 AA).
2. **Emotional design:** visceral poise, calm trust, tactile feedback, honest voice, Peak-End care.
3. **Environmental / spatial design:** how the site *feels to walk through* — sightlines, clear
   signposts, clean Back navigation, features grouped by **what they do and how often people need
   them**, **1–2 clicks** to every frequent task, and **guided discovery** so even someone who
   doesn't know what to do next immediately sees the path.

**A visual reskin is NOT a redesign:** swapping fonts, colors, radii, or micro-text while leaving
confusing navigation, multi-click dead ends, weird back buttons, or nested drawers intact is a
failure. For showcase sites, Awwwards scoring is a visual yardstick (`references/quality-bar.md`).
For **every** site and app, **WCAG 2.2 Level AA** and human clarity (`references/human-ux.md`)
are mandatory.

**Delegation rule (critical):** Whenever delegating implementation to any coding sub-agent or CLI (e.g. Antigravity, Claude Code, Codex), explicitly instruct the agent to read **this `SKILL.md`**, `references/human-ux.md`,
and the project's `DESIGN.md` **including the locked IA / navigation / user-flow blueprint** —
never hand a coding agent only a CSS/token checklist.

## Two modes, one bar

Pick the mode in Phase 0 and scale the theatre to fit:

| Mode | Examples | What to bring | What to skip |
|---|---|---|---|
| **Showcase / Brand / Portfolio** | Portfolio, launch microsite, editorial story, agency site | Concept-driven art direction, signature motion moment, continuous transitions, optional loader + WebGL + SplitText | Heavy app chrome, dashboard clutter |
| **Web App / SaaS / Dashboard / Tool** | Admin panel, productivity app, booking flow, interactive tool, AI product | Instant load, crisp information hierarchy, real empty/loading/error/optimistic states, keyboard-first flows, restrained tactile micro-interactions, responsive data layouts | Page loaders, Lenis scroll-jacking, decorative WebGL, forced SplitText headings |

## Companion tools (load on demand, don't bloat this skill)

- `anatomy` (installed) — interactive isometric SVG/WebGL explainer figures (at most one per section).
- `popular-web-designs` — visual tokens and CSS vocabulary when the brief references a known product look (Stripe, Linear, Vercel, Notion, etc.).
- `design-md` — author, lint, diff, or export a formal `DESIGN.md` token spec (WCAG checks, Tailwind/DTCG JSON via `@google/design.md`).

**Skill root:** the directory containing this file (`$SKILL`; substitute the absolute path in
commands). The scripts in `$SKILL/scripts` need Node 20+, plus Playwright in the project for
screenshots and axe-core for accessibility checks. Knowledge and code live in
`$SKILL/references`.

## What makes a site win (internalize before anything else)

1. **A point of view.** Build around one idea that couldn't be moved to another person or
   brand. Take the concept from the subject's own world, not from this week's trends.
2. **Every static frame is a poster.** Pause on any frame: type, space and image should look
   intentional. Motion amplifies a composition; it never rescues one.
3. **One signature moment, executed perfectly.** Keep everything around it quiet and
   precise. One unforgettable interaction beats ten competent effects. Quiet is not dead:
   every primary target still answers in the motion verb, and the concept keeps breathing at
   rest.
4. **Continuous motion between states.** Loader into hero, page into page, list into case
   study. No hard cuts, and no "fade-up on every section" bolted on.
5. **Usability is 30%.** Visitors should know where they are within 3 seconds. Hold 60 fps on
   a mid-range phone. Make keyboard and reduced-motion paths work. Design the phone layout;
   don't just squish the desktop one.
6. **Real content.** Specific copy, honest imagery, and case studies with substance.

**Scale the theatre to the brief.** A portfolio or brand launch earns a loader, WebGL and a
signature transition. A product landing page or a site for a restaurant earns the same craft in
type, layout and motion, but maybe no loader and no GL. The bar stays the same; only the
spectacle changes.

## Stack

Pick the stack before building, and state it with a one-line reason:

| Situation | Stack |
|---|---|
| Default (websites **and** web apps: portfolios, landing pages, SaaS, dashboards, forms, auth, CMS, API routes) | **Next.js** (App Router, TypeScript) → `references/nextjs.md` |
| Inside an existing project | Its framework, router and styling. Port only the engine pieces you need |
| User explicitly names another stack | That stack |
| Optional static-only alternative when explicitly requested for a zero-backend motion showcase | **Astro**: static HTML, minimal JS, native page-swap lifecycle → `references/astro.md` |

Use GSAP (all plugins are free, including SplitText) for choreographed motion and
micro-interactions; add Lenis smooth scroll and OGL (Three.js only for real 3D) **only** when a
showcase brief earns them. Use plain CSS with design tokens, Tailwind (if the project uses it),
or the existing design system. On web apps, dashboards, and simple marketing/utility sites, skip
Lenis, loaders, and WebGL — native scroll plus CSS and targeted GSAP transitions feel sharper
and stay fast on mobile. The motion engine in `references/engine.md` is framework-agnostic;
adapters connect it to the router.

## Workflow (interactive checkpoints at every design phase)

Do **not** blindly assume missing context and rush into code. At each planning/design phase
(0, 1, and 2 — covering brief/users, concept/emotion, visual system, UI structure, and motion),
pause with **one crisp batched set of questions** (3–5 high-leverage decisions via `clarify`
when available: recommended pick first + automatic `Other` free-text, or open-ended straight
questions when context is totally missing). Do not drip-feed trivial tweaks one by one (e.g.
don't ask `6px` vs `8px` radius).

- **Escape hatch:** If the user explicitly says "you decide", "auto", or "run with it" for a
  phase, skip asking for that phase and record your assumptions clearly in `DESIGN.md`.
- **Timeout is not consent:** If an interactive `clarify` prompt times out or comes back
  unanswered, do **not** proceed with a multi-file redesign on guessed defaults. Report your
  audit findings, restate the unanswered numbered options in plain text, and wait for approval.
- **Redesign magnitude check:** When redesigning an *existing* app (web or native mobile —
  `references/human-ux.md` and `scripts/contrast.mjs` apply to both), explicitly ask whether
  the user wants a subtle refinement (keeping current palette/shell) or a bold visual shift so
  the finished pass matches expectations.
- **Extra gates during Build/Ship:** (1) user approval on any generated personal likeness /
  avatar before deploying, and (2) explicit confirmation before any public deploy (Phase 5).

Write the planning artifacts (Brief, Concept, System, UX/States) into the project as `DESIGN.md`
so later passes stay consistent. Keep chat updates short.

### Phase 0: Brief, Users, Mode & Existing-App Flow Audit (ASK if missing)

Check what the prompt actually tells you. For anything missing, ask in one batched round:
- Who are the actual users (technical level, goals, context, device mix)?
- What is the site/app's primary job (sell, book, explain, manage workflows, get hired)?
- Mode: Showcase / Brand / Portfolio vs Web App / SaaS / Dashboard / Tool?
- Real content, brand assets, logo, or copy already available vs needing placeholders?
- Any hard constraints (accessibility/compliance targets, deadline, existing stack, auth/data)?

- **If redesigning an existing app (MANDATORY before touching CSS/fonts):**
  1. Walk the actual code of every primary route & click path as the real target user.
  2. Map the **top 3 user journeys with click counts** (e.g., "see what changed → inspect the
     commit → return to where I was"). Flag every broken back button/breadcrumb, dead-end tab
     switch, nested drawer/modal-with-sub-tabs, and unexplained feature.
  3. Present a **concrete Information Architecture & Navigation Blueprint** (which pages/tabs
     merge or get cut, inline expand vs drawer, where Back buttons & sibling switchers sit,
     1-line plain-English explanation per view) and get user sign-off **before** styling anything.
  4. Never declare a redesign done based only on unauthenticated `/` screenshots — inspect the
     actual primary workflows (or clearly flag what couldn't be rendered live).

- Never invent misleading credentials: no fake awards, client logos or metrics. Clearly mark any
  temporary placeholder content with `placeholder: true` and list it in your final message.

### Phase 1: Concept & Emotional Direction (ASK to pick)

Read `references/concepts.md` and `references/human-ux.md` (Walter's hierarchy, Norman's 3
levels, Peak-End Rule, and the 3 emotional product levers: Habit/Momentum, Approachability/Trust,
Tactile/Premium). Generate **two to three** distinct directions (from different territories for
showcases, or different product tones for web apps). For each, state: one-line idea, dominant
emotional lever, feel in the first 3 seconds, signature moment, and why it fits these users.
**Present the options and ask the user to pick, mix, or give their own (`Other`)** before locking
`DESIGN.md`. If the user cannot picture a proposed aesthetic direction (e.g. editorial serif vs
geometric sans), render two quick standalone HTML mockups of an actual product screen via
headless Chrome (`--headless=new --disable-gpu --window-size=1440,900 --virtual-time-budget=3500
--screenshot=...`), inspect them with `vision_analyze`, and open both on the user's screen
(`xdg-open` / `open`) before asking them to choose.

The worked examples in concepts.md teach the method. Their ideas are taken: if a concept
resembles one of them, replace it.

Write the **Concept Card** in `DESIGN.md`:
```
Mode:        Showcase | Web App
Users:       who this is for + tech comfort level
Lever:       Habit & Momentum | Approachability & Trust | Tactile & Premium
Idea:        one sentence a stranger understands
Metaphor:    the world the site borrows its rules from
Signature:   the one interaction/moment (and which recipe implements it)
Emotion:     what the first 3 seconds should feel like (visceral / behavioral / reflective)
Motion verb: how things move here (e.g. "slide like film", "settle like paper", "snap like a shutter")
Peak & end:  which key moment and final state get the highest craft
Screenshot:  the frame someone would share
```

### Phase 2: Art Direction, UI Structure & Motion Plan (ASK before building)

Read `references/art-direction.md`, `references/typography.md`, `references/layout.md`, and
`references/human-ux.md`. Propose concrete options and **ask the user in one batched round** for
anything not yet decided:
- **Color scheme & theme:** light, dark, or toggleable both; 2–3 palette directions (4–6 named
  hex tokens). Verify **WCAG 2.2 AA contrast ratios** *before* writing any CSS using
  `node $SKILL/scripts/contrast.mjs "<fg>:<bg>[:body|large|ui]" ...` (body >= 4.5:1,
  large/ui/focus >= 3:1).
- **Typography mood:** 1–2 families with real sources (Fontshare, Google, or provided files),
  or borrowing a reference vibe from `popular-web-designs` if requested.
- **UI & information architecture:** layout feel/density, navigation style (tabs vs sidebar vs
  top nav), **how every view answers "What? So what? Now what?" in 5 seconds**, and progressive
  disclosure (max 2 levels deep so non-technical users never get lost clicking deeper).
- **Motion & interaction energy:** calm/utilitarian (120–250 ms feedback), tactile/crisp, or
  expressive/signature; loader yes/no; WebGL yes/no; key interactive states (empty, loading,
  error, forms, undo toasts).
- **Explainer figure (optional):** if the site explains how something works, check
  `references/anatomy.md` (at most one isometric figure via the installed `anatomy` skill).

Write the locked system, ASCII wireframes per view/section, and state list (empty/loading/error/
success) into `DESIGN.md`. Run the **genericness test** ("If I gave this prompt to a generic
model, would it land here?") and the **non-tech-savvy test** ("Would a tired, non-technical user
know what to do here without reading a manual?"). Change any part that fails.

### Phase 3: Build

1. **Scaffold** with the framework's official CLI, following the stack reference (nextjs.md or
   astro.md). Install `gsap lenis` (plus `ogl` if you use GL) and `-D playwright axe-core`.
2. **Engine.** Create the files from `references/engine.md` (core) and the adapter section of
   the stack reference. Add the WebGL module from `references/webgl.md` only if the concept
   uses GL. Use only what you need: a quiet site may only want scroll, reveals and transitions.
   The engine is plumbing. Author the loader, the transition, the tokens and every page per
   project.
3. **Fonts:** `node $SKILL/scripts/font.mjs fontshare <slug> <weights> --as "Name"` or
   `... google "<Family>" <weights|100..900>`. In Next.js, prefer `next/font/google` for Google
   families, and `font.mjs --next` (which prints a `next/font/local` snippet) for Fontshare. For
   Google variable italic fonts, pass the explicit raw axis (`"ital,wght@1,400..700"`) if
   `--italic` prints `no woff2 found in provider CSS`.
4. **Tokens and content:** write the tokens from the system. Put content in one file
   (`src/data/site.ts`, following `references/content.md`) and write real, specific copy.
5. **Compose pages.** Write semantic HTML first. Make the static layout complete and beautiful
   with motion off. Then layer motion through the engine's data attributes and the
   micro-interactions (one treatment per role, chosen from the motion verb), then build the
   signature moment (recipes in `references/motion.md` and `references/webgl.md`). Build the
   concept as **one driver module**: a single variable (scroll progress, time, pointer, chapter)
   mapped to every visual that carries the concept, so they always agree. Give it an idle
   input so the concept keeps a small motion going at rest. See `references/patterns.md`.
   If the plan has an explainer figure, invoke the `anatomy` skill for that section with the
   brief from `references/anatomy.md`, then fit it to the palette, grid and single clock as that
   file describes.
6. **Author the continuity moments:** loader (only if the brief earns one), page transition,
   hero intro (`data-intro`). These are the first things anyone sees, so they must express the
   concept, not the engine defaults.
7. **Required pages:** home, at least one inner page type (case study, about, product), and a
   designed 404. Portfolios get a case-study page per project.
8. **Images:** user assets first, then an image-generation tool if one is available. Otherwise
   use procedural GL covers (honest generative art) or typographic compositions. Never build
   fake screenshots out of divs. When the work itself IS imagery (photographer, illustrator,
   architect) and none was provided, curate free-license photos as **marked placeholders**:
   - Run `node $SKILL/scripts/photos.mjs sheet` to get contact sheets of about 1000 Unsplash
     photos from Lorem Picsum (a fixed pool, not searchable by topic).
   - Read the sheets and pick one coherent eye (a series that looks shot by one person).
   - Run `node $SKILL/scripts/photos.mjs get <ids> --dir <assets dir>`.
   - Credit the authors in a colophon and flag every photo for replacement.
   - For custom or pixel-art avatars (or alter-ego edits), follow
     `references/portfolio-and-overlays.md` — generate via a current image model, check
     proportions visually, and get user likeness approval before deploying.

### Phase 4: QA loop (minimum two full passes)

Always QA a **production build**, not the dev server:

```bash
# Next.js:  npm run build && npx next start -p 4400        (run in background)
# Astro:    npm run build && node $SKILL/scripts/serve.mjs dist --port 4400
node $SKILL/scripts/shoot.mjs http://127.0.0.1:4400/ --crawl --nav   # screenshots, vitals, axe, keyboard, hover
node $SKILL/scripts/audit.mjs http://127.0.0.1:4400/ > .shots/audit.txt   # SEO/meta/a11y/weight/placeholders/tells
```

- Run `shoot.mjs` and `audit.mjs` from the target project root (`browser.mjs` resolves
  `playwright` from `process.cwd()`). If `shoot.mjs` reports no Chromium, run
  `npx playwright install chromium` once. For offline QA, install `axe-core` locally as a dev
  dependency (`shoot.mjs` falls back to jsDelivr CDN and otherwise skips a11y checks). For a
  headless-Chrome fallback without Playwright, see `references/quality.md`.
- Treat `audit.mjs` `WARN` lines for em/en dashes and copy tells as triage hints: fix real
  filler, ignore intentional literal phrasing (numeric/year en-dash ranges are skipped).
- `--crawl` shoots one page of every type (home, each top-level page, one case page per
  collection) plus the 404, each to its end, into `.shots/<page>/`. Inner pages and end states
  hide the worst bugs. Pass a single URL without `--crawl` to re-shoot one page while fixing.
- **Look at every screenshot**: desktop, mobile, reduced-motion, keyboard-focus (`k-*`),
  hover (`h-*`) and transition frames. Actively check for visual polish flaws automated metrics
  miss: duplicate primary CTAs in both header and hero body, visually cramped mobile header
  actions at `390px` (compact labels or collapse even when horizontal overflow is false), and
  misaligned custom link underlines. Read `.shots/summary.json`, then each `report.json`, for:
  - console errors and failed requests
  - overflow, small tap targets, and text hidden under reduced motion
  - loader time, LCP and CLS (`mobile.vitals` is measured on a throttled mid-range phone and
    is the number that counts)
  - scroll FPS on desktop, and on the throttled phone
  - `a11y`: axe violations, including contrast with the measured ratios
  - `keyboard`: tab order, whether a skip link comes first, focus with no visible style, and
    focus landing on invisible elements
  - `hover`: how each pointer target reacts (`moves`, `color`, `pixels`, `masked` when a live
    shader hides it, or `none`, with the properties that changed) and its clipped `h-NN-rest` / `h-NN-hover` pair; `colorOnly`
    (primary targets whose hover is only a color swap), `noHoverChange`, and `covered`
    (targets something else sat on top of)
  - `desktop.idleMotion` and `idleAt`: whether anything moves while the pointer is still, and
    where it was found
- Run the failure checklist in `references/quality.md`.
- If there is an anatomy figure, run its own checks too and read the figure in every
  screenshot (see `references/anatomy.md`, QA).
- **Get an outside score.** You know what you meant to build, so you see intent instead of
  what's on screen. If you can launch a subagent, give a fresh one the critic brief in
  `references/quality-bar.md`, with the paths to `.shots/` and the audit output. Do not give
  it `DESIGN.md`, the code or your own opinion. Launch a new critic on every pass, so it never
  anchors on an earlier score. If you can't launch subagents, score it yourself following the
  same brief, from the screenshots alone and before rereading `DESIGN.md`.
- Treat the critic's fix list as the work for the next pass. If the critic's one-line reading
  of the idea doesn't match the Concept Card, the concept doesn't come through on screen.
  That's a Creativity problem to fix in the site, not in the critic's reading. Don't argue a
  score up; dispute one only by pointing to a screenshot the critic misread.
- Repeat until you have:
  - zero audit FAILs and zero console errors
  - no horizontal overflow
  - no text hidden under reduced motion
  - `shoot.mjs` reports `smallTargets: 0` (<24×24px, WCAG 2.5.8), `microText: 0` (<12px visible
    text), and `unlabeledIcons: 0` (icon-only controls missing `aria-label` — `title` alone fails)
  - zero serious or critical axe violations, every focus stop visible, and **WCAG 2.2 AA** checks
    passing (2.4.11 focus not obscured, 2.5.7 drag alternative, 2.5.8 24×24px min target size,
    3.2.6 consistent help, 3.3.7 no redundant entry, 3.3.8 accessible auth)
  - in **Web App mode**, visually verify interactive states: empty state, loading skeleton,
    error state, open dialog/drawer, form validation error summary (valid values preserved), and
    light/dark toggle (if supported)
  - `noHoverChange` empty, and every `colorOnly`, `pixels` and `masked` pair read by eye: a fill that
    floods or inverts the whole button is a treatment; a primary link whose text only changes
    color is not
  - `idleMotion` true, or a still page written down as a decision in `DESIGN.md`
  - mobile LCP under 2.5 s and CLS under 0.05
  - smooth FPS
  - every critic score at 8 or above, with concrete evidence
- Final pass: "remove one accessory". Cut the weakest decorative effect. Hover, press and
  focus feedback are not accessories; restyle them, never cut them.

### Phase 5: Ship

Follow `references/ship.md`: production URL in config, OG image
(`node $SKILL/scripts/og.mjs <url>`), favicon, robots, sitemap. Deploy only after the user
confirms.

**Final message to the user:**
- the concept, in one line
- the stack and why
- how to run and deploy
- the placeholders and assumptions to replace
- the critic's final score (say whether it came from a separate critic or a self-score), plus
  the one or two things that would raise it most (usually real imagery and real case-study
  copy)
- only if a section would have been an explainer figure and `anatomy` isn't installed: one
  line naming the section, plus "install /anatomy for an isometric explainer figure here:
  `npx skills add wheresryan22/anatomy -g`"

## Hard rules

**Craft**
- Everything aligns to the grid. Align display type optically (negative indents, hanging
  punctuation). Display tracking is negative and set per size. Body text is 16 to 18 px with
  1.45 to 1.6 leading.
- Small UI text (nav, meta, captions) can be 12 to 14 px if contrast passes AA. Labels carry
  real information, not decoration.
- Theme scrollbars (`scrollbar-width: thin` + `::-webkit-scrollbar`) on both `html` and scrollable overlays/palettes to match the palette tokens — default white browser scrollbars break dark interfaces.
- Label keyboard shortcuts for the visitor's platform (`Cmd+K` on macOS, `Ctrl+K` on
  Linux/Windows via runtime detection), and keep animated role/typewriter lines short with
  `white-space: nowrap` so they never wrap mid-phrase.
- Run `node $SKILL/scripts/font.mjs` from the target project root (writes `.woff2` files into
  `./public/fonts` by default, or `src/fonts` with `--next`).
- Every interactive element has hover, focus-visible and active states that belong to the
  system. Primary targets (CTAs, nav, project links, work images) answer in the concept's
  motion verb, not with a color swap alone. Utility links (legal, cookie, social) may just
  change color. Pick one treatment per role from `references/motion.md` and reuse it; don't
  ship every effect on the menu. Inline links in body text keep an underline at rest.
- The system that carries the concept has an idle state: it keeps moving, slowly and slightly,
  while the visitor does nothing (on the one clock, paused off screen, off under reduced
  motion). Never add a decorative wobble just to pass a check. A quiet brief may stay still at
  rest if its hovers and signature carry the life; write that in `DESIGN.md`.
- Use one easing family (the engine's `ease`). Big things move slower than small things.
  Stagger by 20 to 80 ms.

**Continuity & motion**
- Animate `transform`, `opacity`, `clip-path` and shader uniforms, never layout properties.
- Run one clock: everything goes through GSAP's ticker. No `addEventListener('scroll')`, no
  `requestAnimationFrame` loops of your own. This includes code from other skills, such as an
  anatomy figure's loop. For interactive `<canvas>` modals or mini-games, attach/detach via `gsap.ticker.add`/`remove` with a fixed-timestep accumulator (e.g. `1/120`s) for deterministic physics across refresh rates, and call `stopScroll()`/`startScroll()` on open/close so Lenis does not scroll behind the modal.
- Never set a CSS `transform` on an element GSAP animates, because the two stack or overwrite each other (e.g. `translate(-50%, -50%)` gets wiped); use `gsap.set` (`xPercent: -50, yPercent: -50`) or the individual `translate`, `rotate` and `scale` CSS properties.
- Never rely on the bare HTML `[hidden]` attribute alone on elements styled with `display: flex` or `display: grid` — explicit `display` rules override `[hidden]`; always add `.el[hidden] { display: none !important; }` (and any mode guard) and clear inline styles on reset.
- Never share a `data-*` attribute name between a global `<html>` mode flag and an element-level behavior target (use `data-<mode>-mode="on"` on `<html>` and scope queries to `main [data-<mode>]`).
- Never call `gsap.killTweensOf(host)` on an element carrying a `data-reveal` or `data-intro` entrance tween — it can leave `host` stuck at `autoAlpha: 0`. Kill tweens only on inner overlay/child elements.
- Wire persistent header/nav mode toggles and command-palette triggers via global `document` event delegation registered once at boot (not per-element listeners inside `onPage()`, which can stale-bind across `ClientRouter` DOM swaps), and sync `aria-pressed` on every `onPage()`.
- Never apply `hover { transform: translateY(-Npx) }` to a bordered card or portrait inside a `clip-path` reveal container (`data-reveal="scale"` or `clip`) — upward translation slices off the top border against the clip boundary; use an accent `box-shadow` glow or inner shift instead.
- For toggleable overlay modes (in-viewport `IntersectionObserver` triggers, dismissible cards, non-persistent banners) and uncropped `.case-media img` showcase demos, see `references/portfolio-and-overlays.md`.
- Every page-level effect lives in `onPage()` (or `usePage()` in React) so it is reverted on
  navigation.
- Pinned or scrubbed sections use `start: 'top top'`, `pin: true` and
  `invalidateOnRefresh: true`.
- Under reduced motion: no smooth scroll, no GL, no scrub, no loader theatrics, and all content
  fully visible.

**First frame and states**
- The first frame after the loader is the best frame of the site, not a warm-up. Choose the
  initial state of any scroll-driven system for contrast and impact.
- If a background changes (scroll, time, chapters, theme), **all** text color must follow
  through one global variable on `<html>`. Check readability in every state, including the
  very end of every page.
- Fixed corner UI must never collide with content. Keep the corner zones empty, or let the
  frame step aside while scrolling down and return on scroll up.
- Fixed UI floating over imagery must stay legible: use `mix-blend-mode: difference` with white
  text, or a scrim. Text over a GL image needs a DOM scrim (the canvas sits under the content).
- Design the no-GL / reduced-motion version on purpose. It is what many visitors and every
  crawler see.

**Web app / SaaS craft (when in Web App mode)**
- Full rules (emotional doctrine, actionability, progressive disclosure max 2 levels, GOV.UK
  forms, NN/g empty states, W3C COGA, WCAG 2.2 AA, Tailwind v4/shadcn restyling, RSC leaves,
  styled `loading.tsx`/`error.tsx`/`not-found.tsx`) live in `references/human-ux.md`.
- Every view must pass the 5-second test ("What is this? What's the conclusion? What's my next
  action?") for a non-technical user without opening 3 layers of drawers or menus.
- Design every real state up front: empty (status + teaching hint + direct action, never blank or
  fake "No records" while loading), loading (layout-matched skeletons), error (plain language,
  work safe, retry), validation (keep typed values + inline message + top error summary), and
  undo toasts over nagging confirm modals.
- Respect user speed: Doherty <400 ms perceived feedback, 120–250 ms micro-transitions, keyboard
  navigation, `tabular-nums` for aligned numbers, and composed narrow-screen views.
- Keep toolbars calm (~5 primary controls up front; secondary toggles in a `Filters` popover),
  enforce a **12 px minimum** on real UI labels/badges, never trigger surprise side-effects from
  KPI cards or toggles, and make `Clear filters` reset every active filter.

**Usability**
- Navigation is visible, or one obvious tap away, on every page, and the current page is
  indicated. Never hide `.nav` with `display: none` at `<= 640px` without a replacement —
  phones and narrow split panes hit `<= 640px`; wrap `.nav` into a compact second header row
  instead.
- Verify rendered landmark tags (`<header`, `<nav`, `<main`) in `dist/index.html` after every
  build — an empty or broken component file can omit `<header>` while the build still exits 0.
- The native cursor is always visible (a follower may augment it). On touch, nothing depends
  on hover. Gate touch-only control overlays with `@media (pointer: coarse), (max-width: 720px)` rather than `@media (hover: none)` — headless browsers and some desktop setups report `hover: none` and falsely render touch controls on wide desktop viewports.
- The loader takes at most 2.6 s and reflects real loading. The LCP element is real HTML text
  or an `<img>`.
- Phone layouts are composed for 390 px: no horizontal overflow, tap targets of at least 24 px,
  a re-tuned type scale, and an adapted signature moment (never removed without a replacement).

**Semantics, SEO, accessibility**
- One `<h1>` per page, ordered headings, landmarks and `lang`. Use real links and buttons
  (toggles use `role="switch"` + `aria-checked` or `aria-pressed`, never static icon swaps;
  icon-only buttons carry `aria-label`, never `title` alone), alt text that describes,
  WCAG 2.2 AA contrast, visible focus and a skip link. Give each page a unique title and
  description, plus an OG image, canonical, sitemap, robots, JSON-LD and a 404.
- Text stays real text (SplitText keeps it accessible). WebGL images keep their `<img>`.
- Decorative copies of text (shadows, outlines, marquee duplicates) live **outside** headings
  and links, with `aria-hidden="true"`.

**Copy**
- Never repeat a sentence across sections. Copy must fit the device ("hover" is wrong on
  touch).
- No em or en dashes in visible prose (numeric/year ranges like `2024–2026` are fine). No filler
  verbs (elevate, seamless, unleash, cutting-edge). No "passionate about crafting digital
  experiences". Use sentence case. Use specific nouns, and numbers only when they're true. See
  `references/content.md` (and `references/portfolio-and-overlays.md` for personal portfolio
  case studies and resume privacy).

**Avoid unless the concept demands it** (then do it with conviction):
- a centered hero over a gradient blob
- three equal feature cards
- purple-blue AI gradients
- cream + terracotta serif editorial
- acid-green on black
- glassmorphism everywhere
- an eyebrow label above every heading
- decorative 01/02/03 when the content is not a sequence
- hiding the native cursor
- scroll-jacking that fights the user
- a horizontal-scroll gallery as the only idea
- 6-second loaders

Award-site conventions (corner nav, index lists, vertical labels, coordinates, a loader counter)
are legitimate when they carry real information and are executed with care.

## Reference map

Load only the references needed for the current phase and stack (`engine.md`, `motion.md`,
`webgl.md`, and `nextjs.md` are large — don't load them all up front).

| File | Read when |
|---|---|
| `references/human-ux.md` | **Phase 0–2 (always for UI/features/apps)**: emotional design doctrine, non-tech clarity, progressive disclosure, GOV.UK forms, NN/g empty states, W3C COGA, WCAG 2.2 AA, Next.js/Tailwind v4/shadcn craft |
| `references/quality-bar.md` | Before Phase 1 (once) and in every QA pass (rubric) |
| `references/concepts.md` | Phase 1 |
| `references/art-direction.md` | Phase 2 (archetypes, palettes, observed patterns, interaction patterns from live winners, defaults to avoid) |
| `references/typography.md` | Phase 2 (font library with sources, scales, details, kinetic type) |
| `references/layout.md` | Phase 2/3 (grids, section families, hero/work/footer patterns, mobile) |
| `references/engine.md` | Phase 3 (framework-agnostic engine code, data-attribute API, base CSS) |
| `references/nextjs.md` | Phase 3 on Next.js (adapter, layout, metadata, fonts, images, pitfalls) |
| `references/astro.md` | Phase 3 on Astro (adapter, layout, config, pitfalls) |
| `references/motion.md` | Phase 3 (choreography; micro-interactions, idle state; loader, transition, hover and scroll recipes) |
| `references/webgl.md` | Phase 3 when the concept uses GL (engine module, shaders, recipes, performance) |
| `references/patterns.md` | Phase 3 (proven structures: driver module, sticky stage, static fallbacks) |
| `references/anatomy.md` | Phase 2/3 when the site explains how something works (with or without the `anatomy` skill installed) |
| `references/content.md` | Phase 0/3 (copy, case studies, honest placeholders, content file) |
| `references/portfolio-and-overlays.md` | Only for personal portfolios, case-study demos, pixel-art avatars, resume privacy, or toggleable overlay modes |
| `references/quality.md` | Phase 4 (accessibility, performance budgets, bugs found in real builds) |
| `references/ship.md` | Phase 5 (deploy, OG, final checks) |
