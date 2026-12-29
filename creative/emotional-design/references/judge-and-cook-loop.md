# Judge & Cook Loop (Bounded High-Bar Iteration)

Distilled from `Leonxlnx/cook` (MIT) and adapted for fast, disciplined product/UI iteration.
**Critical override:** upstream `cook` assumes 8–40+ hour unattended marathons. **Emotional
Design enforces strict round and time caps by default** — never run an endless autonomous loop
unless the user explicitly asks for one.

---

## 1. Default Caps (Override Cook's 8h Marathon)

| Project type | Max rounds | Time budget | Stop rule |
|---|---|---|---|
| Focused UI tweak / component | **2 rounds** | <= 25 min | Stop once gates pass & median score meets bar |
| New page / feature / app flow | **3 rounds** | <= 60 min | Hard stop at round 3; report open gaps honestly |
| Showcase / launch centerpiece | **3 rounds** | <= 90 min | Escalate to user before any extra round |

- Read the clock at every round boundary. Finish the current round cleanly before hitting the
  cap — never stop mid-edit with a broken build.
- **Hard cap beats stretch target.** If Round 3 finishes slightly below the numeric bar, stop,
  log the exact remaining delta in `ROUNDS.md`, and show the user concrete next options rather
  than silently burning rounds.
- **Ask before extending:** never launch Round 4+ or start expensive full-video/offline exports
  without explicit user approval on the latest stills.

---

## 2. Short Prompt + 9–12 Strong Visual References

Words are terrible at carrying light, rhythm, spacing, and visual density. One strong reference
image replaces three paragraphs of adjectives.

- **Collect 9–12 references** before coding ambitious visual builds (real shipped UI screens for
  apps, curated art-direction plates for showcases, short clips for motion — stored locally as
  `cook/refs/R01..R12` and `V01..V02`).
- **References are the minimum bar, not loose moodboards.** Inspect each at full resolution
  before writing code, and note what to *take* from each (e.g., typography weight, tonal range,
  card density, shadow softness) and what to *ignore* (brand colors, exact layout, copy).
- **Never clone one reference 1:1** or cite private third-party clips in public files. Combine
  structure and craft principles across multiple references into an original point of view.
- **No references supplied?** Propose generating or curating 3–6 visual targets first — or run
  the 3-mockup gate below so the user anchors taste visually before full implementation.

---

## 3. Three Distinct Mobile-Checked Mockups (Before Full Builds)

For major new pages, brand sites, or redesigns where direction isn't locked:

1. Build **3 genuinely distinct directions** (different layout grammar, palette logic, or type
   mood — not 3 tint swaps of the same wireframe).
2. Render each at **both desktop (`1440×900`) and mobile (`390×844`)** before presenting them.
   A concept that only works on desktop is incomplete.
3. Let the user pick, mix, or reject **before** investing in full multi-route implementation,
   motion choreography, or backend wiring. (Once locked, record the winner in `DESIGN.md`.)

---

## 4. Numeric Quality Bar & Calibration

Set explicit per-dimension targets so a strong visual score cannot hide weak usability or color:

| Dimension (Web / App) | Dimension (Showcase / 3D / Film) | Example Bar |
|---|---|---|
| Layout & spacing | Composition & framing | **9.2 / 10** (or 8.0+ floor for fast web apps) |
| Hierarchy & readability | Light & atmosphere | **9.2 / 10** |
| Color & WCAG contrast | Color per region (sat / brightness) | **9.2 / 10** |
| Type & components | Materials & surface craft | **9.0 / 10** |
| States & UX clarity | Detail density (near & far) | **9.0 / 10** |
| Motion & interaction feel | Timing, easing & transitions | **9.0 / 10** |

- **Stretch targets keep you honest:** `9.2/10` tells you the first working pass is *not* done.
- **Calibration offset:** Builders and LLM critics systematically over-rate their own output.
  If you score `9.0` and the user estimates `6.5`, record `calibration offset: -2.5` in
  `ROUNDS.md` and subtract it from raw critic medians for the rest of the run.
- **Separate measured vs eyeballed numbers.** Label every metric either `[measured]` (command
  output: axe, LCP, CLS, saturation delta, pixel diff, fps) or `[eyeballed]` (critic/judge score).
  Never claim a check that was not actually run.

---

## 5. Cluster-Based AI-Slop Bans

When inspecting mockups or renders, hunt **clusters** of generic defaults rather than nitpicking
one isolated choice in a vacuum:

- **Chrome / deck cluster:** eyebrow label above every heading + uppercase monospace pills +
  decorative `01 / 02 / 03` counters + hairline corner brackets.
- **Safe-template cluster:** centered hero over a purple/blue gradient blob + 3 identical cards +
  glassmorphism everywhere + random serif-italic accent word inside a sans headline.
- **Fake-polish cluster:** beige/washed-out grey tone mapping + glowing orbs + shockwave rings +
  decorative floating particles + long thin divider rules.
- **Copy cluster:** em dashes as default rhythm + filler verbs (`elevate`, `seamless`, `unleash`)
  + "Not just X. It's Y." + invented metrics/names/testimonials.

One deliberate choice backed by the brand concept can survive; **two or more tells clustering
on one screen** fail the pass and get deleted immediately.

---

## 6. Fresh-Context / Cross-Model Screenshot Judge

Never let the builder be the final judge of its own work — builders see *intent*, not pixels.

1. Produce side-by-side comparisons when references exist (`ref` left, `render` right) plus full
   desktop, mobile, and key-state screenshots (and motion contact sheets for animated builds).
2. Pass **only** the images, measured reports, and the numeric rubric to a **fresh-context
   subagent** (ideally a different model family when available). **Withhold** `DESIGN.md`, source
   code, intent notes, and prior round scores so the judge cannot anchor.
3. Ask the judge for:
   - One-sentence plain reading of what the screen/product is (compare against intent).
   - Per-dimension raw score (start at 6; earn every point above 6 with a cited screenshot/region).
   - Top **3–5 concrete defects**, ranked by score gain (region, what's wrong, exact fix).
4. **No subagents available?** Open a clean context or explicitly mark the entry `self-scored`
   in `ROUNDS.md` — never disguise self-scoring as independent critique.

---

## 7. `ROUNDS.md` Ledger Format

Keep one compact ledger (`cook/ROUNDS.md` or `.qa/ROUNDS.md`) so every pass is traceable across
compactions and handoffs:

```markdown
# Rounds Ledger — [Project]
Cap: max 3 rounds / [60] min | Bar: [9.2/10] | Calibration offset: [0.0] | Best so far: r01

## r01 — [timestamp] (elapsed: 18 min)
- Focus: [single weakest area or user feedback item — user feedback always goes first]
- Changed: [1–2 lines, concrete]
- Measured: [build ok | console errors: 0 | axe serious/crit: 0 | LCP: 1.8s | CLS: 0.01 | sat delta: -0.02]
- Judge (fresh-context / cross-model / self-scored): layout 7.8, hierarchy 8.0, color 7.5, type 7.9, states 7.2, motion — (adjusted: ...)
- Open defects (ranked): 1) ... 2) ... 3) ...
- Next: [exact target for r02, or STOP reason]
```

- Always keep the build runnable at the end of every round; a broken build is a failed round.
- If a round **lowers** median quality, revert to `Best so far` (or fix immediately) and log why.
- Upstream reference: `Leonxlnx/cook` (MIT) — adapted here with bounded caps and UI/UX integration.
