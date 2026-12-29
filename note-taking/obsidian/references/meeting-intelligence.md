# Meeting Intelligence & Automated Vault Mutation Architecture

Standards for automated meeting capture, thorough summarization, and bi-directional Obsidian knowledge mutation using `{{MEETING_RECORDER_CMD}}` (or manual audio/transcript drops).

---

## 1. Zero-Friction Capture Architecture (Optional — Linux / Wayland / PipeWire Example)

If using an automated recorder daemon (e.g. `{{MEETING_RECORDER_CMD}}`):
- **Trigger:** Watch window titles (e.g. Hyprland IPC socket matching `Meet - *` or `Meet – *` in Chrome) or trigger manually before a call.
- **Audio Mix:** Record microphone (`@DEFAULT_SOURCE@`) and speaker monitor (`@DEFAULT_SINK@.monitor`) simultaneously via PipeWire/PulseAudio.
  - **Codec:** Opus Mono, 24 kbps, 48 kHz (~10 MB/hour with clear speech fidelity).
- **Tab-Switching Resilience:** Verify active call state using *both* window presence and active WebRTC microphone capture (`pactl list source-outputs`) so minimizing tabs or changing workspaces does not stop recording early.

[MISSING: Replace with your OS/audio stack (macOS ScreenCaptureKit, Windows WASAPI, OBS, or manual recording upload) if not using Linux + PipeWire + Hyprland.]

---

## 2. Live Scratchpad Protocol (`gmeet:` Tag)

- During live meetings, `{{USER_NAME}}` may jot quick bullets under a `gmeet:` heading in `{{SCRATCHPAD_NOTE}}`.
- After the meeting ends:
  1. Match `(?im)^gmeet:\s*(.*?)(?=\n##|\Z)`.
  2. Extract the raw bullets.
  3. Clear **only** that `gmeet:` block, leaving the rest of `{{SCRATCHPAD_NOTE}}` untouched.
  4. Feed the bullets into the summarization prompt to reconcile human highlights against the full audio/transcript.

---

## 3. Extraction Principles (Zero Information Loss)

- **Zero Dropped Context:** Never dismiss side observations, personal reflections, tool experiments, or recommendations as "small talk."
- **Aspirations & Goals:** Capture any stated goal to learn, test, or apply something as an explicit takeaway.
- **Thematic Headers:** Organize by topic/workstream rather than raw chronology or generic "Summary" labels.
- **Specifics Over Jargon:** Preserve exact names, counts, schemas, collections, tools, model versions, and direct quotes.
- **Discrete Next Steps:** Action-verb tasks with explicit owners and due dates where stated.

---

## 4. Active Vault Mutation & Grounded Citations

Never leave a meeting isolated in `Logs/Meetings/`:

1. **Target Mutation:**
   - Architecture/decisions -> `Projects/<Project>.md`
   - Collaborator tasks/roles -> `People/<Person>.md`
   - Personal preferences/goals -> `{{USER_NAME}}.md`
2. **Mandatory Citation Anchor:** Every mutated fact, decision, or task ends with:
   `*(Source: [[Logs/Meetings/YYYY-MM-DD-slug|YYYY-MM-DD — Meeting Title]])*`
3. **Bi-Directional Touchpoints:** Append a timestamped entry under `## Recent Meeting Touchpoints` in every touched project and person dossier.
4. **Action Item Routing:** Route `{{USER_NAME}}`-owned tasks into `Inbox/Tasks.md` under the active execution lane with the meeting citation link.
