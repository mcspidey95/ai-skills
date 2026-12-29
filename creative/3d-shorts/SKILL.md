---
name: 3d-shorts
description: Direct and render 3D shorts via Three.js and frame QA.
version: 1.0.0
author: Manish Bhat
derived_from:
  - CloudAI-X/threejs-skills (MIT)
  - bradautomates/claude-video (MIT)
  - JuneYaooo/rea-video (Apache-2.0)
  - AustinZ21/cinematic-skills (MIT)
license: MIT
platforms: [linux, macos, windows]
---

# 3D Shorts

Plan, build, verify, and encode short code-first 3D films using Three.js, royalty-free assets, headless Chrome/CDP rendering, and `ffmpeg`. Designed to run on modest hardware (including ~4 GB VRAM laptops) without requiring a heavy Blender GPU workflow.

## When to Use

- Creating 10–90s stylized or product 3D shorts in code (Three.js / WebGL).
- Turning 2–4 reference clips into a concrete style guide, shot list, and 3D render.
- Auditing a 3D web scene's lighting, framing, silhouettes, clipping, and pacing from rendered frames.
- **Don't use for:** flat 2D kinetic type, UI launch pans, or 60s vector explainers (use `motion-video`), or theorem/equation animations (pair with `manim-video`).

## Prerequisites

- **Required (local, free):** Node.js, a modern Chromium/Chrome binary (with headless shell or CDP), Python 3.10+, and `ffmpeg`/`ffprobe` on `PATH`.
- **Optional (free):** `yt-dlp` for fetching reference URLs, and royalty-free CC0/CC-BY assets (HDRIs, PBR textures, rigged GLBs) stored locally inside the project.
- **Strictly optional (paid):** Generative video/image APIs (e.g., Seedance via kie.ai) or cloud TTS (e.g., ElevenLabs) only when the user explicitly opts in and supplies keys. Never invoke paid APIs without explicit confirmation.

## Pipeline (REAS → Test Clip → Full Short)

Work in a dedicated project folder (e.g., `film-3d/`). Keep every step deterministic: drive animation from an explicit time parameter `t` rather than wall-clock time so headless renders never drop frames.

1. **REAS — Reverse-Engineer Aesthetics & Style.** Gather 2–4 reference clips (or frames). Extract timestamped keyframes and contact sheets, analyze shot cadence, camera moves, lighting ratios, palette, and audio structure, then write a concise `STYLE.md` and `SHOTLIST.md` (`references/shot-director-and-reas.md`).
   - *Done when:* `STYLE.md` defines palette, lighting mood, lens/aspect ratio, and beat/cut rhythm, and every shot row has purpose, camera move, start→end frame, holds, and duration.
2. **Prove it with a 10–15s test clip first.** Never build a 60–90s short before proving the look, rig, lighting, and render speed on one representative 10–15s sequence (including your hardest shot and hero transition).
   - *Done when:* A 10–15s MP4 renders cleanly, passes the critique checklist below, and confirms frame time fits your machine's budget.
3. **Source lightweight royalty-free assets.** Prefer procedural Three.js geometry for simple forms and CC0/CC-BY HDRIs, 1024px PBR textures, and Draco/meshopt/KTX2-compressed GLBs for hero props or rigged characters. Record every asset's source and license in `CREDITS.md`.
   - *Done when:* All assets load locally with zero network dependency at render time, and `CREDITS.md` lists every external file and license.
4. **Build the Three.js scene code-first.** Target Three.js r188 conventions: ES modules via import map or bundler, `Timer` (not `Clock`), `HDRLoader` (not `RGBELoader`), `PCFShadowMap` (not `PCFSoftShadowMap`), `ACESFilmicToneMapping` or `AgXToneMapping`, and explicit GPU cleanup (`references/threejs-scene-craft.md`). Expose `window.renderAt(t)` (or equivalent seek function) for deterministic capture.
   - *Done when:* Every shot renders deterministically from `t`, zero console errors/warnings fire, and draw calls/VRAM stay within modest-GPU limits.
5. **Headless Chrome/CDP frame capture.** Render keyframe PNGs and transition strips from the real WebGL canvas via headless Chrome/CDP (one frame per `renderAt(t)` call). Tile them into an `ffmpeg` contact sheet (`references/critique-and-render-qa.md`).
   - *Done when:* You have inspected contact sheets covering frame 0, every shot's start/mid/end, and every cut seam.
6. **Separate critique pass.** Run a fresh-eyes critique (ideally a clean subagent given only the contact sheet, style goal, and defect checklist — never the author's code excuses). Hunt specifically for clipping/intersections, dead hands/stiff poses, flat or blown lighting, weak silhouettes, screen-direction flips, and pacing drift (`references/critique-and-render-qa.md`). Fix concrete defects and re-render affected frames before moving on.
   - *Done when:* Zero blocking visual defects remain on the re-rendered sheet, and every fix is verified on a newly rendered frame.
7. **Full render & `ffmpeg` encode.** Capture the full frame sequence (or pipe PNGs directly to `ffmpeg`), mux optional voice/music/SFX tracks, encode H.264 `yuv420p` with `+faststart`, and verify the final MP4 itself via `ffprobe` and extracted MP4 frames.
   - *Done when:* Final MP4 decodes cleanly, matches planned duration/resolution/fps/audio, and post-encode contact sheet matches the reviewed stills.

## Core Creative Rules

- **Frame 0 is the poster:** open on a composed, lit frame—never black, fogged out, or unposed.
- **One main camera move per shot:** seal every move with start frame, end frame, speed, and what stays still. Never mix dolly and zoom accidentally.
- **Static beats earn their place:** if a shot doesn't read still, camera drift won't save it. Hold a beat before a reveal.
- **Modest-GPU discipline:** cap `devicePixelRatio` at `<= 2`, prefer 1024px textures or KTX2, bake/freeze static shadows (`autoUpdate = false`), and keep draw calls lean.
- **Evidence over optimism:** never claim a render looks clean until you have inspected the encoded MP4's frames.

## Optional Paid Add-Ons (Strict Opt-In)

Only when the user explicitly requests them and provides API keys:
- **AI video inserts** (e.g., kie.ai / Seedance) for organic shots impractical in code — match reference framing and generate a dry-run plan before spending credits.
- **Cloud voiceover/SFX** (e.g., ElevenLabs) — keep local `ffmpeg` mixing and caption timing authoritative.

## References

| File | Load when |
|---|---|
| `references/threejs-scene-craft.md` | Setting up Three.js r188 scenes, cameras, HDRI/3-point lighting, shadows, PBR materials, GLTF rigs, disposal, and 4 GB VRAM tuning |
| `references/shot-director-and-reas.md` | Analyzing reference clips (frame-watching + shot-delta blueprints) and writing shot lists with film-director blocking |
| `references/critique-and-render-qa.md` | Running headless Chrome/CDP deterministic capture, `ffmpeg` contact sheets/encoding, and the separate visual critique pass |

## Pitfalls

- **Reaching for legacy Three.js APIs:** `RGBELoader`, `Clock`, `PCFSoftShadowMap`, `three/examples/jsm/`, `GammaCorrectionShader`, and `SSAOPass` are renamed or removed in r188.
- **Skipping the 10–15s test clip:** rendering 1,800+ frames before fixing lighting, scale, or clipping wastes hours.
- **Judging HTML instead of MP4:** codec compression, frame-rate quantization, and audio priming only show up after `ffmpeg` encoding.
- **Letting the builder self-certify:** confirmation bias hides floating feet, intersecting props, and dead hands—always run a separate critique pass.

## Verification

- [ ] `STYLE.md` and `SHOTLIST.md` written from inspected references (or explicit brief).
- [ ] 10–15s test clip rendered and reviewed before full-length render.
- [ ] Zero blocking defects on contact sheets (no clipping, floating props, dead hands, black frame 0, or broken lighting).
- [ ] `CREDITS.md` records every external HDRI, texture, model, and audio file.
- [ ] Final MP4 verified with `ffprobe` and post-encode frame inspection.
