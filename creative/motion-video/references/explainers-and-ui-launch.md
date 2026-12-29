# 60s Explainers & Real-App UI Launch Clips

Distilled from `petergyang/video-explainer` (MIT) and `pritamux/ui-perspective-shots` (MIT).

## 1. The 60-Second Explainer Blueprint (`video-explainer`)

Target **`60–75 seconds`** (`1920×1080`, `30 fps`, or `9:16` / `1:1` when requested), with a **2-minute hard ceiling**.

### Script & Pacing Rules
- **Word budget:** `135–185` spoken words across `5–8` scenes (`~2.5 words/s`; `45–60s` / `100–150` words for ELI5; `≤ 260` words max at 120s). Without voiceover, structure `8–12` visual beats.
- **Cut fluff instead of speeding VO:** never accelerate speech to cram extra points. Drop tangents and stick to **2–3 core ideas**.
- **One concrete example end-to-end:** hook in the first **3 seconds** with a specific question, tension, or number that reads with sound off. Trace **one** concrete unit (one request, one dollar, one user, one order) through every step, and close by answering the opening question.
- **Audience calibration:** default to smart non-engineer plain language (no raw paths, internal function names, error codes, CLI flags, or unexplained acronyms in VO or labels). Switch to `technical` only when requested.
- **Clean spoken copy:** short sentences, active verbs, zero throat-clearing openers, zero hype adjectives or colon-reveal clichés.

### Visual & Stage Rules
- **Pick one visual mode** and commit:
  - *Motion (default):* 2D kinetic graphics, live SVG routes/charts, CSS 3D cards/devices, press clippings (fastest & cheapest).
  - *Illustrated:* hand-drawn/textured look with reused props and characters (~6× authoring cost).
  - *3D:* single-take Three.js flythrough with studio lighting (~7× authoring cost; see `3d-shorts`).
- **Visual change every 2–3 seconds:** never leave a static card up while sentences roll by. One moving hero visual should occupy **60–85%** of the frame.
- **Readable labels & caption-safe zones:** 1–4 word callouts (`28px+` labels, `88–160px` hero numbers, WCAG AA contrast). Keep core visuals above the caption band (`y < 860` on `16:9`, `y < 1400` on `9:16`).
- **Point & pause on payoffs:** when an answer resolves on screen, guide the eye, steady the camera, and leave breathing room in narration.
- **Sparsely placed SFX:** add a subtle sound only when highlighting a specific interaction (e.g., button tap); skip routine whooshes on every cut.
- **Preview → Draft → Fresh-eyes QA:** inspect a fast tiled contact sheet first (`~3s` preview), then draft + cut-seam strips + opening frames, then run a **fresh-eyes subagent critique** (given only contact sheets, opening, cut strips, mode, and hook line) asking: *Does any frame read as a slide? Any flicker/dead opening across cuts? Any cheap clip-art feel?* Fix every "yes" before final render.

## 2. Real-App Angled UI Launch Clips (`ui-perspective-shots`)

Film a running web app's **actual captured DOM, CSS, and fonts** on a tilted 3D plane with depth of field, directional light falloff, and live deterministic row/state animation — never hand-drawn replicas or real-time screen recordings.

### Capture & Safety Workflow
1. Run the app's dev server with **test or disconnected accounts only** (captured HTML persists to disk — never capture logged-in production data).
2. Capture DOM + compiled CSS + referenced font files locally into a self-contained bundle (`shots.config.json` → `pages` + interactive `popovers`). Verify font count `> 0` unless system fonts are intended.
3. Strip temporary banners/dev overlays in cleanup while keeping real product chrome. Clone real captured rows/elements as templates for arriving items; update record values by label rather than brittle index.
4. **Check every scene flat first** (head-on PNG, no tilt, no blur). Fix truncation, duplicates, or empty areas before touching the 3D camera. Report genuine product UI bugs instead of silently hiding them.
5. **Measure, don't guess coordinates:** query element bounding boxes on the flat scene (`x/y` centers) to aim camera target `tx/ty` and focus `fx/fy`.

### Camera Recipes & Angles
Keep **one angle, one camera distance, and one move family** across a reel so cuts feel shot by one operator (constant-speed `track` or locked `hold`, never ease-stop-ease stalls inside a shot):

| Shot Type | Parameters (from `ui-perspective-shots`) | Notes |
|---|---|---|
| **Standard angled plane** (feeds, tables, records) | `rz -54…-60°`, `rx 50…54°`, `p 1450–1600`, `dz 540–680` | Text climbs up-right at ~30–35°, filling the frame (`-30°` wastes half the frame in black) |
| **Macro truck** (sideways pan reel) | `dz 820–1000`, DoF band `110–170`, pan `~75px/s` (`5–8%` frame width/s) | Vary angle by subject: long ID/hash `rz -10…-14° / rx 62–64°`; table columns `rz -4…-8° / rx 58–60°`; feed `rz -56…-60° / rx 55–57°` |
| **Arc** (5s showcase reel only) | Sweep `≤ 40°` over 5s at **fixed `dz`** | Never combine arc + push-in (two moves at once read chaotic) |

- **Framing floor:** UI touches at least **3 of 4 frame edges** (one corner of `#070605` void is the look; more looks empty). Subject sits at **40–60%** of frame height.
- **Depth of field & finish:** standard band `200–240` (`r1 560–620`, `r2 1100–1300`, blur `2–2.2px` / `6–6.5px`); macro band `110–170` (blur `2.6–2.8px` / `7.5–8px`). Subtle **2.5% grain** reseeded per frame; depth light darkening far edge to ~42% black, near edge ~14%, corners vignette ~38%. Never recolor the real UI.
- **Deterministic UI micro-motion** (disable all CSS transitions/animations!):
  - New row list push: `ease-in-out-cubic`, `0.42s`, arrivals `0.5s` apart; incoming row opacity fade `0.36s` `ease-out-quint` clipped at the list container.
  - Value swap: cross-fade + `2px` blur bridge + `3px` rise over `0.32s` (never 1-frame snap at 60 fps).
  - Highlight pulse: `0.15s` rise, `0.35s` hold, `1.1s` settle (6% foreground tint).
  - Popover lift: scale `0.97→1` over `0.2s` + `translateZ 0→22px` over `0.55s` (cap `≤ 30px`).
- **Typical 13–16s launch reel (60 fps, 1080p):** Shot 1 live surface pan (`4.4s`, active on frame 0 — never fade from black) → Shot 2 payoff state-change slow pan (`4.4s`, same L→R direction) → Shot 3 second surface pan (`4.2s`) → optional static focus-in end card (`3.0s`, public launches only). Hard-cut on motion. For unreleased pages, hide nav/title/URL chrome and re-measure targets.
- **Stills set:** render 5–8 high-res stills (`SCALE=2` for `3840×2160` PNGs) from the same capture.

### Verified Bugs & Gotchas in `pritamux/ui-perspective-shots`
If using the upstream repo directly, watch for these verified issues:
1. **Broken example path in `SKILL.md`:** `skills/ui-perspective-shots/SKILL.md` instructs copying `examples/demo-project/project.js` and `shots.config.json`, but `examples/` lives at the **repository root**, not inside `skills/ui-perspective-shots/`. Skill-only installs omit `examples/`.
2. **`channel: "chrome"` hardcoded in 3 of 4 Node scripts:** `kit/render.cjs` honors `process.env.CHROME` (`executablePath`), whereas `kit/capture.cjs`, `kit/flat.cjs`, and `kit/measure.cjs` hardcode `{ channel: "chrome" }` and fail on Chromium-only systems without editing.
3. **App-specific capture assumptions in `kit/capture.cjs`:** hardcodes `colorScheme: "dark"`, waits specifically for an `<h1>` element (`waitForSelector("h1")`), strips only Next.js/Sonner nodes (`nextjs-portal`, `[data-sonner-toaster]`, `script`, `noscript`, `iframe`), and grabs the top-level ancestor wrapping `<h1>`. Adapt for light-mode or non-`<h1>` apps.
4. **CLI guards & extra deps:** `kit/motion.py` requires `numpy` + `ffmpeg` on `PATH` and reads `sys.argv[1]` without usage checking. `kit/flat.cjs` assumes `out/` exists or relies on Playwright creating parent directories — create `out/` explicitly if running `flat.cjs` first.
