# Motion Recipes & Anti-Slop Rules

Distilled from `Vincentwei1021/video-shotcraft` (Apache-2.0) and `Tejashmakwana/motionmaxxing` (Apache-2.0), plus craft checks from `Leonxlnx/cinetic` (MIT).

## 1. Named Shot-Recipe Pattern (`video-shotcraft`)

Instead of reinventing animation physics ad hoc, organize reusable shots into **10 functional categories** (one card = semantic job + tuned easing/timing + known pitfalls + reference implementation):

1. **Opening & Brand** — frame-0 poster hooks, masks revealing the real product inside typography.
2. **Camera** — 2.5D page pans, tilted exploded views, spotlight pushes, depth-layer parallax.
3. **Transitions** — carrier handoffs, geometry-driven wipes, card-flock morphs (avoid plain crossfades).
4. **Typography** — whole-word kinetic arrivals, speech-paced reveals, tight tracking, crisp mask exits.
5. **UI Entrance** — physical metaphors (card-deal fans, progressive assembly, row embeds).
6. **Interaction** — real cursor arcs, press-and-target responses, theme ripples, input morphs.
7. **Data** — stepped counters, axis-rescale reveals, chart builds tied to the causing event.
8. **Light & Emphasis** — single motivated spotlight sweeps (never spam decorative glows across batches).
9. **Rhythm** — flash-free rapid crop cuts on strong hits, stepped reveals mapped to beat indices.
10. **Outro** — logo born from an existing scene object, short settled lockup.

### Key `video-shotcraft` Production Disciplines
- **Real captures over fake mocks:** spin up the product's local dev server and capture 2x real DOM/screenshots + element cutouts + layout coordinates. Reserve hand-built UI strictly for abstract brand beats.
- **Grow visual language from the product:** extract real fonts, weights, radii, surface/accent tokens, and tone directly from the app's design system.
- **One hero effect per shot & breathe:** use any signature mechanic at most once as a lead. Reserve hold budgets (brand wordmark settled `≥ 1s` within the `0.6–1.4s` end window, batch stagger tail `0.5s` rest, hero opener `~3s` breathing room).
- **Deterministic render & single-browser batching:** forbid `Date.now()` / `Math.random()` (use seeded PRNG like `mulberry32`). Pre-bundle once, batch 3–8 preview stills through one browser instance instead of launching parallel Chrome CLIs, and keep textures `≤ 4096px`.
- **Two deliverables when BGM is attached:** render both a full-mix MP4 and a no-BGM (SFX-only) MP4 from the same timeline so users can swap music freely.
- **Headless Linux notes:** on low-core machines pass `--concurrency=1`; prefer `chrome-headless-shell` over full Chromium if old headless mode is unavailable.

## 2. The "Cover the Logo" & Anti-Slop Judgment (`motionmaxxing`)

Slop is what appears when no creative decision was made. Before coding, write **PAGE** (Problem, Audience, Goal, Emotion), brainstorm **at least 3 distinct film concepts** (rejecting your first, most literal association), and run two tests:

- **Cover-the-logo test:** swap the logo and brand colors for a competitor's. If the film still works, the concept belongs to the category, not the brand — rethink the idea.
- **Cover-the-text (slide) test:** cover all words on your contact sheet. If more than half the frames read as "flat color + card/headline block," it is a slide deck — rebuild the picture.

### Never-Ship List (Delete, Don't Justify)
1. **Page chrome / HUD:** corner brand labels, tracked-caps eyebrows/kickers, counters (`02 / SPEAK`, `01 - THE WAIT`), timecodes, BPM/FPS/resolution overlays, progress bars, corner brackets, or scene labels over shots.
2. **Deck layouts:** held left-aligned headline blocks, kicker above headline, header/body/footer framing, or "headline left, device right."
3. **Generic vibe-coded UI:** rounded cards with status dots + `label · value`, "Good morning" dashboards, skeleton bars, zinc-grey mockups, or invented names/numbers when real assets exist.
4. **First-association clichés:** stars for a star-named brand, rockets for "launch," shields for security, glowing orbs/sparkles for "AI."
5. **Invented proof:** unsourced stats, stat walls, centered big-number slides, or on-screen disclaimers.
6. **Slogan copy:** one-word triplet sentences, `"Not just X. It's Y."`, `"Unlock"`, `"Meet X"`, `"the future of"`, exclamation marks.
7. **Overused "designed" house-style defaults:** giant cropped word on every opener, textured letters, circle/color-flood wipes on every beat, dot-morphs-into-logo, transformation chains, or caret-typed headlines.
8. **Flat swatch grounds or tiny cards on voids:** a `0.3 W` card floating in empty ground reads lazy, not minimalist.
9. **Pinned objects:** a pill, dock, or caption stuck at identical `(x, y)` across 3+ shots.
10. **Web-footer endings:** logo + tagline + CTA pill + URL, or end holds longer than `1.4s`.
11. **Self-certification:** missing `NOTE.md`, claimed gates without numbers, or justifying failed checks.
12. **Unviewed renders:** never ship or praise a film whose encoded MP4 frames you have not inspected.

## 3. Sharpest Measured Motion Laws
- **Every beat buys one belief:** write *"Buys ___: the viewer ___."* or cut the beat. Proof beats take the largest share of runtime.
- **Show it, then say it:** cut straight from a brief claim to the product performing it on one concrete case.
- **Shots hand off mid-motion:** carry one object, pose, or vector across the seam; overlap exit and entrance (~2f) so there are zero empty frames.
- **Land decelerates, leave accelerates:** entrances put 60–72% of travel in the first 4–8 frames with a long tail (median move ~10f / 0.33s at 30 fps); exits ease in and accelerate away. Limit visible bounce/spring to at most one payoff per film.
- **Almost nothing fades between scenes:** use hard cuts on motion, masks, or focus pulls. Reserve opacity fades for single objects or calm-brand privacy beats.
- **Arrival from oversize:** hero marks, cursors, and thesis words land by shrinking slightly from oversize (`1.5–3.5×` for marks/cursors), not growing from zero. Spend peak scale **once**.
- **No dead frame:** every read hold keeps one living cue (subtle drift, light creep, cursor breath). A designed breath of `0.6–1.5s` right before a payoff is intentional and good.
- **Physical UI demos:** park the cursor briefly before clicking; press squashes `2–3f`, target reacts `1f` later; cut before release when snappy; type only inside real input fields at believable human/irregular cadence.
- **Uneven rhythm:** shorten shot lengths toward the climax, then linger on the final reveal. Vary beat lengths instead of metronomic equal cards.

## 4. Review Gates (G0–G5) & `NOTE.md`
Run every draft through six concrete gates (automate G0/G2/G3/G5 where scripts exist; judge G1/G4 visually on rendered stills and say so explicitly — never fabricate numbers):

| Gate | Pass Criterion | Fix When Failing |
|---|---|---|
| **G0 Render exists** | Decodes cleanly, non-blank, moves, duration matches plan, audio present & no silent tail | Fix render/encode first |
| **G1 Proof readable** | Key UI text `≥ 0.04 H`, fragment `≥ 0.55 W` (or deliberately cropped to edge), lit inside a world | Push camera closer or crop tighter |
| **G2 No empty frames** | `≤ 3` consecutive flat/blank frames (only inside a fast dive/zoom) | Overlap outgoing/incoming beats by ~2f |
| **G3 End card short** | Final unchanged hold `0.6–1.4s` (`≤ 1.4s`); final shot `≤ 25%` of total runtime | Trim hold; add proof instead of logo time |
| **G4 One hero per frame** | Two panels only if one is `≥ 2×` the other's area or camera moves between them | Split into separate beats or push camera |
| **G5 No page chrome** | Zero corner labels, tracked-caps kickers, counters, timecodes, progress bars, or deck layouts | Delete offending elements |

**Honest `NOTE.md` (mandatory on delivery):** state the one concept and why, each beat and what it buys, what is real captured UI/copy vs illustrative/generated, exact G0–G5 observations/numbers, one-sentence descriptions of contact-sheet frames, and what you would still improve.
