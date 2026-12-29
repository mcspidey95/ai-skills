# Audio Beat-Sync & Reference Analysis

Distilled from `Vincentwei1021/video-shotcraft` (`references/music-beat-sync.md`, Apache-2.0) and `JuneYaooo/rea-video` (Apache-2.0).

## 1. Music-First Beat & Onset Sync (`librosa`, ISC)

When the user supplies strong-beat music, **lock the beat grid before storyboarding.** Keep every timestamp in **floating-point seconds** throughout analysis — convert to integer frame numbers (`beatF(n)`) only at the final timeline step to prevent rounding drift.

### Step A — Fit a Linear Beat Grid (Never Trust `beat_track`'s Tempo Scalar)
`librosa.beat.beat_track` returns a `tempo` scalar that can drift by 2%+, while its beat timestamps sequence is much cleaner. Run via `uv run --with librosa --with scipy --python 3.11`:

```python
import numpy as np, librosa

y, sr = librosa.load("bgm.mp3", sr=None, mono=True)
# For dense/vocal mixes, isolate percussion first:
_, y_perc = librosa.effects.hpss(y)
tempo, beats = librosa.beat.beat_track(y=y_perc, sr=sr, tightness=400, units="time")

# Least-squares fit: t_i = t0 + i * T
i = np.arange(len(beats))
A = np.vstack([i, np.ones_like(i)]).T
(T, t0), *_ = np.linalg.lstsq(A, beats, rcond=None)
bpm = 60.0 / T
max_err_ms = np.abs(beats - (t0 + i * T)).max() * 1000
print(f"BPM={bpm:.2f}  t0={t0:.4f}s  T={T:.5f}s  max_residual=±{max_err_ms:.0f}ms")
```

- **Accept residual `≤ ±15 ms`** (under half a frame at 30 fps) for machine-clocked tracks. Larger residuals indicate tempo changes (switch to segmented local tempogram fitting ~5s windows).
- **Check half-time / double-time ambiguity:** compare `0.5×`, `1×`, and `2×` candidate grids against detected kick transients; the true grid lands kicks predominantly on integer beats (`match ≥ 98%`, `mean_abs_ms < 10 ms`, total drift `< 5 ms`, beat 0 on a real attack).
- **Heavy mixes:** if `hpss` still drifts under heavy bass/vocals, separate drums first (e.g., `uvx --from demucs demucs --two-stems=drums -n htdemucs bgm.mp3 -o analysis/`) and measure on `drums.wav`.

### Step B — Classify Percussion Bands & Energy Structure
Use 4th-order Butterworth bandpass filters (`scipy.signal.butter` + `sosfilt`) + `librosa.onset.onset_strength`:

| Band | Frequency | Visual Role |
|---|---|---|
| **Kick** | `40–160 Hz` | Top 2–3 strongest hits only → major slams / structural reveals (never slam the whole camera on every beat!) |
| **Snare** | `150–500 Hz` body + `1–3 kHz` crack | Layout swaps, crisp cuts, state flips |
| **Hi-hat** | `6–14 kHz` | Micro-motion density guidance |

Also extract `librosa.feature.rms` to map the **energy arc** (intro build, full-energy chorus, breakdown/breathing pause, final transient + silent tail). Save `beat_data.json` (`bpm`, `t0`, `T`, `beats`, `hits`, `rms`, `sections`) and keep it immutable as the audit baseline.

### Step C — Drive Timeline from Beat Numbers & Separate Audio Offset
```ts
export const FPS = 30;
export const SOURCE_BEAT0 = 0.2244;         // immutable analysis t0 (seconds)
export const BEAT_INT = 0.45465;            // T (seconds)
export const OUTPUT_AUDIO_OFFSET_SEC = 0;   // measured encoder/AAC offset ONLY
export const beatT = (n: number) => SOURCE_BEAT0 + OUTPUT_AUDIO_OFFSET_SEC + n * BEAT_INT;
export const beatF = (n: number) => Math.round(beatT(n) * FPS);
```

- **Regular rapid cuts** (every 1–2 beats): bind to `beatF(n)`.
- **Sparse isolated accents & final freeze:** bind to **actual measured transients** (and verify ending against RMS decay) rather than interpolated grid points.
- **Align SFX by internal peak**, not file start: `start_t = target_t - (peak_t - trim_offset)`.
- **Restraint:** cap full-frame/camera slams to **≤ 3 per video**, spaced `≥ 16` beats apart; apply regular beat-sync motion to *element layers*, not whole-frame shaking.

### Step D — Post-Render Beat Verification (Closed Loop)
Extract audio from the **encoded MP4** (not the raw source file) and re-fit/check cut positions:

```bash
ffmpeg -v error -i out/promo.mp4 -vn -acodec pcm_s16le /tmp/render-audio.wav
```

- Report **audio truth error** (planned seconds vs transient) separately from **visual quantization error** (30 fps = `±16.7 ms` max, 60 fps = `±8.3 ms` max).
- **Pass threshold:** `≤ 3 frames` cut error (`≤ 1.5f` ideal).
- If *every* cut drifts uniformly in the same direction (typical AAC priming offset at 48 kHz ≈ `1.28f`), measure cross-correlation against the source BGM and place the correction in `OUTPUT_AUDIO_OFFSET_SEC` — never mutate `SOURCE_BEAT0`.

## 2. Reference Reverse-Engineering Checklist (`rea-video`)

When turning a reference clip into a motion-video blueprint, verify visually instead of trusting metadata alone (platform transcoding strips noise signatures and AIGC tags):

1. **Per-shot craft classification (11 classes):** live footage, film/TV clip, AI video, avatar, 3D render, 2D animation, stop-motion, code/template render, screen recording, pan/zoom still, or static hold.
2. **Motion & edit deltas:** shot boundaries, cut cadence (cuts/min), camera vector (pan/truck/push/zoom/static), easing feel, whether cuts hit beats, and which visual object carries across each seam.
3. **Baked text vs overlay separation:** text animated *inside* a code/UI shot is the shot itself, not a separate subtitle overlay. Document overlay captions with start/end times, color, outline, and entry animation.
4. **Real vs procedural assets:** distinguish embedded real pixels (screenshots, product photos, screen captures) from stylized/generated graphics. Never mark real user assets as "replace with AI."
5. **Voice / music / SFX split:**
   - Check dry vocal/music stem separation (e.g., `UVR MDX-Net` / `BandIt v2` when using `rea-video`, or listen/inspect stems directly).
   - Separate spoken narration (TTS vs human) from singing/rap; note whether room tone resets sharply at cuts (indicates native clip audio vs unified bed).
   - Record BPM, key, section shifts, and beat-cut ratio vs chance.
   - **Provenance caution:** background music in AI-produced explainers is frequently Suno/AI-generated even when it sounds like stock — mark music source "unconfirmed" unless verified by platform label or audio fingerprinting.
   - Signal-only SFX detection in dense voice+music mixes has low precision; treat detected spikes as low-confidence candidates and verify visually against frame events (pop-ins, clicks, transitions).
6. **Evidence discipline:** write "unconfirmed (leaning X, ~70%)" whenever pixels or audio are ambiguous. Stick strictly to local open-source transcription/TTS/audio tools — never use paid generation or cloud APIs.

## 3. Mixing Guardrails
- Keep SFX sparse, dry, and tactile; leave **silence/ducking** right before the biggest reveal (`8–15 dB` drop or clean breath gap).
- Pull music down `6–10 dB` under voiceover or dense reading beats.
- End cleanly with music tail or designed stillness — skip decorative impact SFX on the final logo hold.
- Inspect loudness (LUFS), true peak (avoid clipping `> -1 dBTP`), and confirm no unintended digital-silence tail.
