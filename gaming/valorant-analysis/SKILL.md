---
name: valorant-analysis
description: Use when launching Valorant or analyzing gameplay/stats.
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [valorant, gaming, tracker-gg, match-analysis, wayland, coaching]
    category: gaming
    related_skills: [obsidian, computer-use]
---

# Valorant Match & Telemetry Analysis Engine

Use this skill whenever launching Valorant or analyzing `{{USER_NAME}}`'s (*{{RIOT_ID}}*) Valorant competitive gameplay, match history, round telemetry, or coaching performance on Tracker.gg.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{USER_NAME}}`:** What name or handle should coaching notes use for you (e.g. `Alex`)?
2. **Required — `{{RIOT_ID}}`:** What is your Riot ID in `Name#TAG` format (e.g. `Player#NA1`)?
3. **Required — `{{RIOT_ID_ENCODED}}`:** What is your URL-encoded Riot ID using `%23` in place of `#` (e.g. `Player%23NA1`)?
4. **Optional — `{{BROWSER_CMD}}`:** Which command launches your authenticated desktop browser session (default `google-chrome-stable`)?
5. **Optional — `{{PRIMARY_WORKSPACE}}`:** Which workspace ID should focus return to after capturing stats (e.g. `1`)?
6. **Optional — `{{VAULT_PATH}}`:** What is the absolute path to your Obsidian vault for updating `Gaming/Valorant-Profile.md` (e.g. `/home/you/Documents/MyVault`)? (Leave blank if not using Obsidian.)

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md`, then remove this entire section.

---

## 🎮 Launching Valorant

Opening Valorant does NOT launch the game directly:
1. Opening Valorant launches **Riot Client** first.
2. Wait for the Riot Client window to finish opening/loading.
3. Click the **Play** button inside Riot Client — only then does Valorant actually launch.

---

## 🚀 Live Browser & Cloudflare Clearance Architecture

Tracker.gg employs Cloudflare Turnstile bot protection. Headless browsers and fresh profile instances are flagged and challenged.

To access live data with your existing browser session (do not attempt to bypass any active challenge):
1. **Use `{{USER_NAME}}`'s authenticated browser session**:
   Launch the browser via terminal background mode (never use shell `&` if rejected by terminal guardrails):
   ```bash
   {{BROWSER_CMD}} "https://tracker.gg/valorant/profile/riot/{{RIOT_ID_ENCODED}}/matches"
   ```
   This communicates via Linux DBus/IPC into the existing live browser session where your account cookies already live.
2. **Switch focus to the browser's workspace & tab**:
   Check `hyprctl clients -j` to identify which workspace the browser landed on, then focus it (example uses Hyprland Lua dispatch; substitute `hyprctl dispatch workspace <ID>` on standard Hyprland):
   ```bash
   hyprctl eval 'hl.dispatch(hl.dsp.focus({ workspace = "<ID>" }))'
   ```
   *Tab Focus Pitfall*: If the browser is running with existing tabs, opening a new URL creates a new tab. If focus lands on Tab 1, click the new tab header (e.g. `x = 450, y = 45` at 1080p) before scrolling or clicking match rows to avoid typing/clicking into the wrong tab.
3. **Restore user workspace upon completion**:
   Always return focus to `{{USER_NAME}}`'s primary workspace (`{{PRIMARY_WORKSPACE}}`) once telemetry capture is done so the display isn't left stranded on the browser:
   ```bash
   hyprctl eval 'hl.dispatch(hl.dsp.focus({ workspace = "{{PRIMARY_WORKSPACE}}" }))'
   ```

[MISSING: If you are not running Linux + Hyprland + `wlrctl`, replace the workspace focus, pointer, and screenshot commands in this section and the next with your compositor/OS equivalents (e.g., standard `hyprctl dispatch`, `xdotool`, or macOS tooling).]

---

## 🖱️ Native Wayland Interaction & Match Deep-Dives

On Arch Linux under Hyprland, synthetic X11 clicks fail against native Wayland windows. The verified pipeline uses Hyprland cursor dispatch + `wlrctl`:

### 1. The Pointer Pipeline
- **Move Cursor to Target Coordinate**:
  ```bash
  hyprctl eval 'hl.dispatch(hl.dsp.cursor.move({ x = <X>, y = <Y> }))'
  ```
- **Execute Native Left Click**:
  ```bash
  wlrctl pointer click left
  ```
- **Dismiss Open Modals**:
  ```bash
  wlrctl keyboard type $'\e'
  ```
- **Capture High-Res Frame**:
  ```bash
  grim ~/.hermes/cache/scratch/screen_capture.png
  ```
- **Scroll Matches Feed**:
  Click inside the main feed container to ensure page focus, then scroll vertically (positive scrolls down, negative scrolls up):
  ```bash
  hyprctl eval 'hl.dispatch(hl.dsp.cursor.move({ x = 700, y = 700 }))' && wlrctl pointer click left && wlrctl pointer scroll 40 0
  ```
  To return cleanly back to the top of the feed:
  ```bash
  wlrctl pointer scroll -100 0
  ```

---

## 🔍 In-Depth Match Inspection Workflow

When clicking on any specific match on Tracker.gg, an overlay modal opens with rich sub-tabs:

### 1. Opening a Specific Match
- In standard 1080p fullscreen view, match rows span the central-right feed (`x ≈ 1000–1100`). Avoid `x = 200` which hits the left-hand teammate leaderboards and activity heatmap.
- **Header Offset Warning**: Under each date section (e.g. `Oct 11`), `y ≈ 770–840` is the date summary banner (`5 W // 3 L`). Clicking here does NOT open a match.
- The first match row under the date banner sits at `y ≈ 910`. Subsequent match rows step downward by ~75px (`y ≈ 985`, `y ≈ 1060`).
- Dispatch move + click:
  ```bash
  hyprctl eval 'hl.dispatch(hl.dsp.cursor.move({ x = 1000, y = <Y> }))' && sleep 0.2 && wlrctl pointer click left
  ```

### 2. Navigating Modal Sub-Tabs
Once the match modal opens, switch between sub-tabs along the horizontal header line at `y = 270`:
| Tab | Function & Intel Extracted | Coordinate (1080p Fullscreen) |
| :--- | :--- | :--- |
| **Scoreboard** | Lobby ranks, ACS, K/D/A, +/- diff, Damage Delta per player. Detects enemy smurfs and team gaps. | `(430, 270)` |
| **Performance** | Multi-kills (2K, 3K, 4K, Ace), first bloods, headshot % per weapon, attack vs defense splits, clutches. | `(720, 270)` |
| **Economy** | Round-by-round credit banks, loadouts (Full Buy, Semi, Eco), weapon value differences. | `(1030, 270)` |
| **Rounds** | Round timeline, kill events, defuse/plant timers, engagement distances, weapon types used per round. | `(1320, 270)` |
| **Duels** | Head-to-head 1v1 record against every single enemy player. Identifies who `{{USER_NAME}}` countered vs who farmed the team. | `(1620, 270)` |

### 3. Closing Modal
Press `Escape` to close the modal and return to the main matches feed:
```bash
wlrctl keyboard type $'\e'
```

---

## 🧠 Coaching & Tactical Synthesis
Combine the extracted data with `{{USER_NAME}}`'s tactical profile:
1. **Agent Pool Alignment**:
   [MISSING: Fill in your personal Valorant agent pool by role (Sentinel, Controller, Initiator, Duelist) and role-specific utility habits to audit — e.g., Sentinel site-anchor setups, Controller smoke timing, Initiator flash/recon conversion, Duelist entry discipline.]
2. **Cross-reference Duels**: Did `{{USER_NAME}}` win 1v1s against the enemy carries?
3. **Audit Economy & Buy Thresholds**:
   - Check if `{{USER_NAME}}` sacrificed their loadout with 0-shield SMG/shotgun buys to drop rifles for teammates.
   - **The 3,300 "Light Shield Full Buy" Benchmark**: Recommend Rifle + Light Shields (3,300 creds) over forced 0-shield buys to eliminate the 140 Phantom headshot vulnerability and chip utility deaths while still banking 600 creds compared to heavy shields.
   - **Loss-Bonus Streak Breaker Punish**: When enemies snap a multi-round loss streak, their loss bonus resets to 1,900. Recommend immediate full buys and ultimate usage on the very next round to plunge them into a hard eco.
4. **Tactical & Lurk Pacing (Second-Tempo Protocol)**:
   - Audit attack lurks: ensure lurk timings hit on **second tempo** (waiting for team execute pressure to force enemy rotates and bumps before flanking) rather than first tempo (swung into ready crosshairs).
   - Verify stationary shotgun holds: moving accuracy nerfs heavily penalize mobile shotgun fire—holds must be stationary from cover.
   - Audit site anchor activity: ensure anchors call agent counts/identities to prevent fakes and actively rotate or flank once the opposite site is committed, rather than camping a dead site.
5. **Inspect Rounds**: Did round losses happen in the first 20 seconds (team entry collapse) or post-plant clutches? Account for overtime draws (e.g. 14:14) preserving RR.
6. **Update Vault**: Document key findings into `{{VAULT_PATH}}/Gaming/Valorant-Profile.md`.
