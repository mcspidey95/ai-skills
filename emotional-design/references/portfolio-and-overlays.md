# Portfolio specifics, avatars, and toggleable UI overlays

Read this file only when building a **personal portfolio**, **case-study showcase**, **custom
pixel-art avatar**, or **optional toggleable UI mode** (e.g. an alter-ego overlay, lens, or
translator). None of these rules need to be applied to unrelated product or brand sites.

## Portfolio structure and privacy

- **Full-story case studies:** Avoid thin one-line blurbs. Structure each project page around
  The Spark (why it exists), The Problem, How I Built It, Outcome & Impact, and Key Highlights.
  Sort Selected Work newest-first.
- **Experience bullets:** Lead with the real-world problem solved before the technical
  implementation and metrics. Omit NDA client names.
- **Public resume hygiene:** Strip personal phone numbers from any publicly hosted resume file
  (`public/resume.pdf`); keep email, portfolio URL, and GitHub only.
- **Showcase media framing:** Never cap `.case-media img` with `max-height` + `object-fit: cover`
  when displaying screen recordings, GIFs, or tall UI demos — it crops the bottom of the frame.
  Render at `width: 100%; height: auto; display: block` so the full recording is visible.

## Custom / pixel-art avatars

- Generate 16-bit or 32-bit pixel art with a current image-generation model (check your active
  model catalog and deprecation status before picking one; pass the user's reference photo).
- Avoid trademarked IP names in prompts so safety filters do not reject with
  `PROHIBITED_CONTENT`. Match the user's actual skin tone and everyday clothing.
- Lock head-to-shoulder proportions on alter-ego edits: if the model inflates a masked head to
  the outer hair boundary, scale the masked head down ~15% onto the inner skull contour via PIL
  and fill the exposed background deterministically.
- Never ship crude hand-coded pixel grids or blurry photo quantization. Match any HUD overlays
  to the sprite's detail level (fine 1px corner reticles rather than chunky 8-bit blocks).
- **Approval gate:** Inspect the generated image side-by-side with `vision_analyze`, then open
  it on the user's screen (`xdg-open` on Linux, `open` on macOS) for explicit likeness approval
  before deploying.

## Optional toggleable UI modes (overlays / translators / lenses)

- **No persistent banner:** Never show a full-width banner that reappears on page navigation or
  refresh. Trigger a compact auto-dismissing popover anchored to the toggle button only on the
  `OFF -> ON` transition.
- **Compact, dismissible overlays:** Size content overlays as compact cards rather than
  full-container fills, and make every overlay click-to-dismiss so readers can inspect the
  underlying text without turning the mode off.
- **Distinct attribute names:** Never share a `data-*` attribute name between a global `<html>`
  mode flag and an element-level target (e.g. `data-lens="on"` on `<html>` vs `[data-lens]` on
  sections) — `querySelectorAll('[data-lens]')` will match `<html>` itself and overlay the whole
  viewport. Use `data-<mode>-mode="on"` on `<html>` and scope queries to `main [data-<mode>]`.
- **In-viewport activation:** When toggling a scroll-triggered overlay mode on dynamically,
  check `getBoundingClientRect()` (`top < innerHeight && bottom > 0`) to trigger elements
  already on screen immediately; use `IntersectionObserver` only for off-screen elements.
- **Global delegation across router swaps:** Wire header/nav mode toggles and command-palette
  triggers via global `document` event delegation registered once at boot — never per-element
  listeners inside `onPage()`, which can stale-bind across `ClientRouter` DOM swaps. Sync
  `aria-pressed` on every `onPage()` from the `<html>` state attribute.
- **Safe resets:** Never call `gsap.killTweensOf(host)` on an element that also carries a
  `data-reveal` or `data-intro` entrance tween — resetting during `initPage()` kills the tween
  while `host` is still at `autoAlpha: 0`, leaving it permanently hidden. Only kill tweens on
  the overlay/child elements themselves, and set `gsap.set(host, { autoAlpha: 1 })` if an
  active overlay renders inside a `[data-reveal]` host before `intro.play()` completes.
