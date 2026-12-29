# Showcase, Motion & Anti-Slop Launch Clips

Load this reference for **Showcase / Brand / Portfolio sites**, hero motion sequences, and
product **launch/demo videos**. Combines distilled craft laws from `Tejashmakwana/motionmaxxing`
(Apache-2.0), the two-pass workflow from `Leonxlnx/cook` (MIT), and the real-UI perspective
flyover bridge from `pritamux/ui-perspective-shots` (MIT).

---

## 1. The Two-Pass Rule (Static First, Motion Second)

Never animate a weak layout to hide unfinished design.

1. **Pass 1 — Static design lock:** Build every frame/section completely with animations OFF.
   Pause anywhere: typography, spacing, tonal depth, real imagery, and contrast must already
   hold up as a poster. Verify mobile (`390×844`) and reduced-motion views first.
2. **Pass 2 — Motion from frame-analyzed references:** Only after Pass 1 locks, layer motion
   and transitions. For ambitious sequences or launch films, study reference clips frame by frame
   (not vague "make it smooth" prompts):
   - Sample rhythm via contact sheets: `ffmpeg -i ref.mp4 -vf "fps=2,scale=480:-1,tile=6x5" sheet_%02d.png`
   - Sample transitions at `10 fps` (or every frame around hard cuts) to log exact duration,
     easing curve, direction, and carried element in `MOTION.md`.
   - Take mechanics from **multiple** references — never clone one clip 1:1 or name private
     third-party reference clips in public deliverables.

---

## 2. Originality Test: "Cover the Logo"

Before committing to a hero concept or motion treatment:

- **Cover the logo, swap in a competitor's name.** If the page or film still works unchanged,
  you built the *category template*, not this brand's story.
- Ground the idea in what the subject **already owns**: logo geometry, signature control,
  material, key verb, success moment, or voice. Reject the name's first lazy cliché (stars for
  a star-like name, rocket for "launch", glowing shield for "security", floating AI orbs for
  "thinking").
- **Spend emphasis, don't spread it:** one lit hero moment per frame, at most ~25% of beats
  flagged as "the point", endings usually quieter and smaller than the climax.

---

## 3. Distilled Anti-Slop Motion Laws (from `motionmaxxing`, Apache-2.0)

Core principles without bloating your scene:

1. **Every beat buys one belief.** Name it ("viewer sees X happen → believes Y") or cut the
   beat. Show consequence **first**, claim **second** — real UI performing one specific real
   case beats captions, adjective triplets, and stat walls.
2. **Shots hand off on motion.** Exit of beat A causes entry of beat B (a carried element,
   shared gesture, or matched axis). Land **decelerates** (long tail, no cheap bounce); leave
   **accelerates**; cut mid-move rather than waiting for dead rest. Median transition ~`0.30–0.40s`
   (`~9–12 frames` @ 30fps). Use **at most one** visible spring per piece.
3. **Almost nothing fades as a scene cut.** Arrive via translation, unmasking, focus pull, or
   hard cut on action. Reserve plain opacity fades for individual elements or genuinely calm
   brands — never spam fade-up on every scrolling section.
4. **One world, one clock, one grammar.** Consistent frame cadence, one blur/easing language,
   real captured brand surfaces (never a small card floating on a flat black swatch void).
5. **Time breathes, no dead frames.** Hold `0.6–1.5s` deliberately before a key payoff with
   one subtle living element (cursor blink, light drift, idle breath); cut empty stalls.
6. **Physical UI demos.** Cursor parks before clicking; press squashes `2–3 frames` and target
   answers 1 frame later; type in inputs with slightly irregular human rhythm; step counters
   on real triggers (round hero values for claims, un-round specific values for data).
7. **Hard bans (delete immediately, do not rationalize):**
   - Corner HUD chrome, BPM/FPS/timecode overlays, `01 / 04` counters, progress bars, scene chips
   - Deck layouts (left headline + right device held while swapping text, kicker above headline)
   - Generic vibe-coded cards (`Good morning`, skeleton bars, `+ Aa :)` toolbars, fake stats)
   - Slogan copy (`Not just X. It's Y.`, `Unlock`, `Meet X`, `The future of`)
   - Second-order "designed slop" as default: giant cropped word on every screen, color-flood
     circle wipes between every beat, dot-morphs-into-logo, texture-filled letters, web-footer
     end cards held `> 1.4s`
   - **Self-certification** or shipping an unviewed render (a black video once passed checklist QA!)

---

## 4. Launch-Clip Bridge for Real Web Apps (`ui-perspective-shots`, MIT)

When you have a **real running web app** and want an angled 3D perspective launch clip or
3840×2160 social stills, **capture the real DOM/CSS** rather than redrawing fake replicas in
Figma or SVG (replicas drift immediately and break typography/borders).

### Verified Pipeline (Frame-by-Frame, Deterministic)
1. **Isolated shot project:** Copy `kit/` + `kit/stage.html` (renamed to `index.html`) outside
   the app repo, run `npm i playwright-core`. Requires Chrome/Chromium + `ffmpeg` on `PATH`.
2. **Capture real UI safely (`capture.cjs`):** Run against a dev server using **test or
   disconnected accounts ONLY** (it dumps full page HTML + CSS + fonts to `capture/data.js`).
   Never capture a logged-in session with real user data or secrets.
3. **Flatten & inspect first (`flat.cjs`):** Render every scene head-on to `out/flat-<scene>.png`
   before touching camera angles. Fix truncations or temporary dev banners in `cleanChrome()`.
4. **Measure coordinates, never guess (`measure.cjs`):** Read exact `tx/ty` and focus `fx/fy`
   coordinates from DOM bounds before setting camera rigs.
5. **Cohesive camera language:**
   - Standard angled plane: `rz: -54…-60`, `rx: 50…54`, `p: 1450–1600`, `dz: 540–680` — keep
     **one angle and distance** across the entire reel; only move target (`ox/oy`/`tx/ty`).
   - **One move per shot:** pan keeps `dz` constant; never mix pan + zoom or reverse pan direction.
   - Constant-speed pans (`5–8%` of frame width/sec, measured via `kit/motion.py`), hard cuts on
     motion, `3–4` shots total (`~13–16s` at 1080p/60fps). First frame is the social thumbnail:
     **never fade in from black**.
   - Subtle lighting/depth: shallow focus band (`200–240` standard, `110–170` macro), `2.5%`
     per-frame reseeded grain, `38%` vignette, UI filling at least **3 of 4 frame edges**.
6. **Deterministic render & verify (`render.cjs`):** Drive every UI animation from time `t`
   (stage disables wall-clock CSS transitions/animations). Verify the **encoded `.mp4`** via
   `ffprobe` + extracted frame contact sheet — never trust pre-encode frames alone.

### Verified Upstream Bugs & Gotchas in `pritamux/ui-perspective-shots`
Account for these exact issues when using the upstream kit (verified directly against commit
`907a4b5` in the repo):
- **Doc/API bug (`SKILL.md` §4 vs `engine.js` / `run.js`):** `SKILL.md` tells you to pass
  `truck(base, from, to, dur)` for macro pans, but `engine.js` makes `truck()` return a raw
  keyframe array `[[0, cam0], [dur, cam1]]` — NOT `{ dur, path }`. Spreading `...truck(...)`
  into a `REELS` entry fails `run.js`'s `cameraFor()` (which reads `shot.path` / `shot.pairs` /
  `shot.keys` / `shot.lin` / `shot.cam`). **Fix:** use `track(base, { ox: from }, { ox: to }, dur)`
  (as `examples/demo-project/project.js` actually does) or wrap `truck()` as `lin: truck(...)`.
- **Single-page CSS capture (`capture.cjs`):** `css = css || ...` captures stylesheets only
  from the **first** page in `shots.config.json`. Code-split CSS on later routes is dropped.
- **Hardcoded Chrome channel (`capture.cjs`, `flat.cjs`, `measure.cjs`):** only `render.cjs`
  honors `CHROME=/path/to/chromium`; the other three hardcode `channel: "chrome"`, failing on
  Chromium-only Linux hosts unless patched.
- **`<h1>` requirement & branch assumption (`capture.cjs`):** waits up to 90s for `h1` and grabs
  only that element's top-level `body` branch — pages without an `<h1>` time out, and sibling
  headers/portals are omitted.
- **Font URL regex (`capture.cjs`):** strips double quotes (`"`) only, not single quotes (`'`),
  corrupting CSS `url('font.woff2')` lookups.
- **Fixed grain buffer (`stage.html` / `engine.js`):** `#grain` canvas and `createImageData`
  hardcode `1920×1080` regardless of `SIZE=` env overrides.
- **Manual install dependency:** no `package.json` ships in the repo/kit; install
  `playwright-core` manually inside the copied shot folder.
