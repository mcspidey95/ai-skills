# Critique & Headless Render QA

Verify 3D shorts deterministically with headless Chrome/CDP, `ffmpeg` contact sheets, and a separate fresh-eyes critique pass before committing to a full-length encode.

## 1. Deterministic Render Contract

Never screen-record a live browser tab—wall-clock playback drops frames and makes fixes impossible to compare. Expose one pure seek function on your Three.js page:

```javascript
// Scene exposes:
window.__ready = false; // true after assets, HDRI, fonts & compileAsync finish
window.renderAt = async (tSeconds) => {
  // 1. Set camera rig & targets as pure functions of tSeconds
  // 2. Drive rigged AnimationMixers via absolute time (mixer.setTime(clipTime))
  // 3. Apply procedural overrides AFTER mixer.update/setTime
  // 4. Update matrixWorld + bounding spheres if skinned/instanced moved far
  // 5. Render once synchronously (renderer.render or composer.render)
};
```

- **Zero wall-clock randomness:** seed all procedural noise/particles from index or deterministic hash (never `Math.random()` or `Date.now()`).
- **Local assets only:** serve the project folder over a local static server (or bundle assets cleanly) so Chromium needs zero network access.

## 2. Headless Chrome/CDP Capture Loop

1. **Launch Chrome with software-safe WebGL flags if needed:**
   - Detect an installed Chromium/Chrome/headless-shell binary via env override (e.g., `CHROME=...`).
   - Use `--force-color-profile=srgb`, viewport fixed to exact output size (`1920x1080` or `1080x1920`), `deviceScaleFactor: 1` (or `2` for supersampled stills).
   - If a headless box lacks a hardware GPU, add SwiftShader/ANGLE WebGL flags explicitly and verify the canvas isn't blank before looping.
   - Fail immediately on any `pageerror` or WebGL context-loss console error.
2. **Wait for `window.__ready === true` and `document.fonts.ready`**, then step frame by frame:
   - Call `await page.evaluate(t => window.renderAt(t), frame / fps)`.
   - Await one `requestAnimationFrame` paint (or read PNG directly via CDP `Page.captureScreenshot` / Playwright screenshot).
   - **Phase 1 — Still check:** capture frame 0, plus start / mid / end frames of every shot before rendering video.
   - **Phase 2 — 10–15s test clip:** render frames at target fps (`0..N-1`) and pipe PNGs directly into `ffmpeg` stdin to avoid cluttering disk.
   - **Phase 3 — Full encode:** run only after the test clip passes critique.

### `ffmpeg` Encode & Contact Sheet Recipes

```bash
# Encode PNG sequence piped or from folder (H.264, universal compatibility)
ffmpeg -v error -y -framerate 30 -i frames/frame_%05d.png \
  -i audio/mix.wav -map 0:v:0 -map 1:a:0 \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart out/short.mp4

# Omit -i audio/mix.wav and -map/-c:a flags for silent drafts.

# Contact sheet from the ENCODED MP4 (1 frame/sec, 4x4 grid, 480px tiles)
ffmpeg -v error -y -i out/short.mp4 \
  -vf "fps=1,scale=480:-1,tile=4x4" -frames:v 1 qa/contact.jpg

# High-res cut-seam strip (frames around a cut at t=5.0s, 30 fps)
ffmpeg -v error -y -ss 4.85 -t 0.35 -i out/short.mp4 \
  -vf "scale=480:-1,tile=10x1" -frames:v 1 qa/cut_05s.jpg

# Inspect encoded MP4 stream metadata (size, fps, duration, pix_fmt, audio)
ffprobe -v error -show_entries format=duration,size \
  -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt \
  -of default=noprint_wrappers=1 out/short.mp4
```

## 3. Separate Fresh-Eyes Critique Pass

The agent that wrote the scene code has confirmation bias. Spawn a **clean-context subagent** (or switch into a strict reviewer pass if single-agent) and give it **only**:
- `qa/contact.jpg` (plus `qa/cut_*.jpg` and frame 0 at full size)
- The target aspect ratio, hook/story line, and `STYLE.md` summary
- The defect checklist below (do **not** feed code comments explaining why a defect is "acceptable")

Require the reviewer to describe each key frame in one plain sentence first ("what is on screen, what is the focal subject, what looks broken"), then flag concrete defects with timestamps/frame numbers.

### 3D Defect Checklist

| Category | Check | Common Fix |
|---|---|---|
| **Clipping / Intersections** | Limbs passing through torso/props, wheels/feet sunk below floor or floating above ground, camera clipping through walls (`near` plane cuts foreground) | Anchor by `Box3.min.y = 0`, add contact shadows, adjust bone/prop offsets, tighten/clear camera path waypoints |
| **Dead Hands / Stiff Poses** | T-pose leaks, frozen fingers/wrists during gestures, straight-line robotic limb moves, lifeless idle holds | Add subtle shoulder/elbow/wrist offset animation, asymmetric timing, breathing/weight-shift cycle, layer procedural secondary motion after `mixer.setTime()` |
| **Geometry & Culling** | Missing meshes at frame edge, single-frame disappearances, inverted normals (inside-out faces), z-fighting shimmer | Recompute bounding spheres on skinned/instanced meshes, separate coplanar planes by `>= 0.002m`, tighten `near`/`far`, verify winding/normals |
| **Lighting & Contrast** | Flat unlit look, crushed black shadows hiding silhouette, blown white highlights, plastic sheen on matte materials, missing contact grounding | Strengthen 3-point key/rim separation, lower ambient/hemisphere fill, check `roughness`/color-space tags, tune `toneMappingExposure` and `environmentIntensity` |
| **Silhouette & Composition** | Hero merges into background value, clutter competes with focal subject, frame 0 looks blank/awkward, `9:16` caption band covers hero | Add rim light or value separation, simplify background density, recompose frame 0 as a thumbnail, honor safe margins |
| **Camera & Motion** | Multiple conflicting moves, abrupt stops/jerks, accidental dolly+zoom mix, dizzying orbit speed, screen-direction flips across cuts | Seal start→end easing, keep one move per shot, maintain L→R/R→L axis continuity, cut on motion |
| **Pacing & Audio** | Equal shot lengths, dragged empty holds, rushed reveal, cuts off the beat, silent tail or clipped audio | Trim dead air, shorten toward climax, hold 0.6–1.5s before key reveal, align cuts to beat/SFX transients |
| **Encode & Playback** | Wrong aspect/fps, washed colors (missing `yuv420p`/sRGB), banding in dark gradients, missing audio or truncated end | Re-encode with `-pix_fmt yuv420p`, add subtle dither/grain if banding persists, check `ffprobe` duration vs plan |

## 4. Fix Priority Order

Fix defects strictly from highest impact down—never polish bloom while a foot clips through the floor:
1. Broken render, blank frames, culling pops, WebGL errors.
2. Clipping, floating/sinking grounding, camera-through-wall intersections.
3. Dead hands, stiff silhouettes, unreadable framing, bad frame 0.
4. Lighting contrast, color-space mistakes, shadow acne/missing shadows.
5. Pacing, beat alignment, camera easing curves.
6. Post-processing polish (restrained bloom, subtle film grain/dither).

Close every fix **only** after re-rendering that frame/cut from the encoded MP4 and verifying it visually.
