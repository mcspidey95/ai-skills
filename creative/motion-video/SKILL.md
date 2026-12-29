---
name: motion-video
description: Build 2D motion, product launch, and explainer videos.
version: 1.0.0
author: Manish Bhat
derived_from:
  - Vincentwei1021/video-shotcraft (Apache-2.0)
  - JuneYaooo/rea-video (Apache-2.0)
  - Tejashmakwana/motionmaxxing (Apache-2.0)
  - Leonxlnx/cinetic (MIT)
  - petergyang/video-explainer (MIT)
  - pritamux/ui-perspective-shots (MIT)
license: MIT
platforms: [linux, macos, windows]
---

# Motion Video

Direct, build, score, and verify 2D motion-graphics films, product launch videos, angled UI flyovers, and ~60-second explainers rendered frame-by-frame in code (HTML/CSS/GSAP, Remotion, or headless Chrome). For equation-heavy math or technical diagrams, pair this skill with `manim-video`.

## When to Use

- Product launch promos, feature reveals, kinetic-type shorts, and social ads built from real app captures.
- ~60-second animated explainers (60–75s target, 2-minute cap) with optional voiceover and captions.
- Angled 3D-perspective flyovers and stills of a live running web app's real DOM/CSS.
- Critiquing an existing motion video or reverse-engineering a reference clip's shot timing and beat grid.
- **Don't use for:** character-rigged 3D shorts (use `3d-shorts`) or theorem/equation animations (use `manim-video`).

## Prerequisites & License Notes

- **Core tools (local, free):** Node.js, `ffmpeg`/`ffprobe`, Python 3.10+, and Chromium/Chrome (headless shell or `playwright-core`). Works smoothly on modest laptops (e.g., 4 GB VRAM) — no Blender install required.
- **Optional audio analysis:** `librosa` (ISC) + `scipy`/`numpy` via `uv` for exact beat/onset fitting (`references/audio-and-reference-analysis.md`).
- **Remotion license note:** Remotion is free for individuals and small teams (≤ 3 seats); larger commercial teams must check Remotion's license (`https://github.com/remotion-dev/remotion/blob/main/LICENSE.md`) before shipping.
- **External reference (link only):** For an alternative film-workflow reference, see [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) — films made with it are permitted (including commercial use), but its docs are CC BY-NC 4.0 and are not redistributed here.

## End-to-End Pipeline

Work inside an isolated project folder (e.g., `film/`). Keep every frame a pure deterministic function of time `t` or frame number `f` — never rely on `Date.now()`, unseeded `Math.random()`, or real-time screen recording.

1. **Scope & pick the mode.** Choose one path:
   - *Product promo / kinetic motion:* named shot recipes + brand-derived world (`references/motion-recipes-and-anti-slop.md`).
   - *~60s explainer:* one concrete example end-to-end, visual change every 2–3s (`references/explainers-and-ui-launch.md`).
   - *Real-app UI launch / flyover:* capture live DOM/CSS from a test account and film with a tilted 3D camera (`references/explainers-and-ui-launch.md`).
   - *Done when:* one-sentence promise, format (`16:9` / `9:16` / `1:1`), duration, and delivery mode are locked in `BRIEF.md`.
2. **Analyze references & audio first.** If a reference clip is given, run a shot-delta breakdown; if BGM is chosen, fit the beat grid in floating-point seconds *before* storyboarding (`references/audio-and-reference-analysis.md`).
   - *Done when:* `BEATS.md` maps beat numbers/timestamps to cuts and actions, and music structure (energy drops, peak hits) is recorded.
3. **Creative direction & anti-slop plan.** Write one visual concept specific to the brand/topic (reject the first obvious association and pass the "cover the logo" test). Extract real design tokens, copy, and screenshots from the actual product — never invent fake stats or placeholder cards. Define one world (palette, light direction, type voice, texture family) and name the poster frame (Frame 0 or hero still).
   - *Done when:* every beat states what belief it buys, what moves, how it hands off to the next beat, and passes the slide test (picture works with text covered).
4. **Build the hardest beat first.** Prototype the hero shot and its toughest transition using deterministic seek/frame math. Reuse real captured pages/assets (2x resolution where cropped), batch preview stills through a single browser instance (avoid spawning parallel Chrome processes), and keep single textures `≤ 4096px`.
   - *Done when:* the hero shot and transition stills read crisply at thumbnail size and show zero clipping, overflow, or font fallback errors.
5. **Render draft, measure & score.** Render a half-size preview MP4 and extract a contact sheet, cut-seam strips, and full-size UI stills. Verify motion curves, beat-cut drift (`≤ 3f`), reading holds, and anti-slop gates (`references/motion-recipes-and-anti-slop.md`).
   - *Done when:* zero blocking bugs remain (no clipped text, blank frames, dead holds, overprints, or off-beat cuts).
6. **Fresh-eyes reviewer pass.** Hand the draft MP4's contact sheet, opening frames, and cut strips — *not* your code excuses — to a clean-context subagent (or dedicated review pass). Ask it to describe every frame in one plain sentence and flag slide-like frames, generic UI, weak hierarchy, or awkward motion. Fix concrete defects and re-verify on newly rendered frames.
   - *Done when:* the reviewer confirms every flagged defect is resolved in the re-rendered frames.
7. **Sound, final encode & delivery.** Mix dry, restrained SFX anchored to visible events (leave silence before key hits; duck music under VO/reading; no SFX clutter on the ending), render final H.264 `yuv420p` (`+faststart`), verify the final MP4 with `ffprobe` and extracted frames, and deliver `final.mp4`, editable source, `CREDITS.md`, and an honest `NOTE.md` listing measured checks and remaining limits. Deliver both with-BGM and SFX-only variants when music is attached.
   - *Done when:* `ffprobe` matches planned specs, audio loudness/tail are clean, and `NOTE.md` records actual measured results without self-certification.

## Core Creative Direction Rules (`cinetic` + `motionmaxxing`)

- **One visual concept & one world:** one palette, one accent with one meaning (≤ 10% of frame), one sans family (unless the brand uses serif), one light direction, one motion clock.
- **Single focal point per frame:** one hero to read at a time; build UI in readable crops/steps rather than dumping dense full screens.
- **Muted readability:** every key frame and the first 3 seconds must communicate with the sound off on a phone screen.
- **Beat-synced cuts, physical curves:** land cuts mid-motion on the beat; entrances decelerate fast with a long tail, exits accelerate, zooms scale logarithmically (`logScale`), and holds keep subtle living drift — zero linear ramps, zero cross-fade soup.
- **Skip heavy 3D requirements:** Blender is never mandatory; use CSS 3D, Canvas/SVG, or lightweight Three.js only when physical depth genuinely serves the concept.
- **Self-critique honestly:** never declare a video "verified/clean" from code alone — inspect the encoded MP4 and record exact findings in `NOTE.md`.

## References

| File | Load when |
|---|---|
| `references/motion-recipes-and-anti-slop.md` | Selecting named shot recipes (`video-shotcraft`), enforcing anti-slop motion rules, "cover the logo" test, and G0–G5 gates (`motionmaxxing`) |
| `references/explainers-and-ui-launch.md` | Writing/building ~60s explainers (`video-explainer`) or filming real-app angled 3D UI launch clips (`ui-perspective-shots`, incl. verified repo bugs) |
| `references/audio-and-reference-analysis.md` | Running `librosa` beat/onset sync, stem separation, AAC offset compensation, and `rea-video` shot-delta reference breakdowns |

## Pitfalls

- **Screen-recording live UI:** real-time capture drops frames and breaks determinism; always render frame-by-frame from `t`.
- **Rushing narration instead of cutting words:** keep ~2.5–3 spoken words/s; cut tangents rather than speeding VO.
- **Trusting `beat_track`'s scalar tempo:** fit a linear grid to beat timestamps and verify half/double-time ambiguity (`references/audio-and-reference-analysis.md`).
- **Page chrome & deck layouts:** corner labels, scene counters (`01 / 04`), kickers, and left-headline/right-card slides immediately read as AI slop.
- **Hard-coded personal assets or live sessions:** capture UI only from test/disconnected accounts so real user data never enters disk bundles.

## Verification

- [ ] One-concept `BRIEF.md`, beat-anchored `BEATS.md`, and `CREDITS.md` exist.
- [ ] Passed the "cover the logo" and "cover the text" (slide) tests.
- [ ] Separate fresh-eyes review completed on rendered contact sheets, opening, and cut strips.
- [ ] Post-render MP4 checked with `ffprobe`, frame inspection, and (if music-led) beat-cut drift `≤ 3f`.
- [ ] Honest `NOTE.md` shipped with final MP4 and source (no unverified claims).
