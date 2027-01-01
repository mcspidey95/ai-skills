---
name: android-automation
description: "Use when automating or controlling Android devices via ADB."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [android, adb, automation, tailscale, mobile, scrcpy]
    category: devops
    related_skills: [computer-use]
---

# Android Automation & Bridge

Automate and control Android devices over ADB (USB or wireless/Tailscale). Enables screen capture, UI hierarchy inspection, programmatic taps/swipes, text input, app launching, telemetry, notification parsing, and file transfers.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{DEVICE_NAME}}`:** Friendly name of your primary Android device (e.g. `Pixel`, `Galaxy S24`).
2. **Required — `{{DEVICE_TAILSCALE_IP}}`:** Your device's Tailscale or static LAN IP address for wireless ADB (e.g. `100.64.0.10`).
3. **Required — `{{HOST_TAILSCALE_IP}}`:** Tailscale IP of your primary desktop/server host that mobile companion apps connect to (e.g. `100.64.0.2`).
4. **Optional — `{{PHONE_CLI_CMD}}`:** Path or name of a convenience ADB wrapper CLI if you use one (e.g. `~/.local/bin/phone`). Leave blank to use raw `adb`.
5. **Optional — `{{PRIMARY_HOST_NAME}}`:** Hostname of your primary always-on machine (e.g. `home-server`).
6. **Optional — `{{FAILOVER_HOST_NAME}}`:** Hostname or SSH alias of your workstation or failover host (e.g. `workstation`).
7. **Optional — `{{SYNC_DROP_DIR}}`:** Syncthing mobile-to-desktop drop folder path relative to home (e.g. `Documents/Drop`).
8. **Optional — `{{VAULT_DIR}}`:** Obsidian vault directory name for linking pulled documents (e.g. `MyVault`).

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md`, then remove this entire section.

---

## When to Use
Use when:
- Interacting with an Android phone (`{{DEVICE_NAME}}`) wirelessly over Tailscale or via USB.
- Reading phone screens (lossless screenshots or structured UI node tree).
- Automating UI interactions (taps, clicks, text typing, app switching).
- Checking notifications, battery state, or active apps.
- Transferring files to or from `/sdcard/`.

## 1. Establishing the Bridge

### Wireless over Tailscale / LAN
1. Enable **Developer Options** (tap Build Number 7 times in Settings > About Phone).
2. Enable **USB Debugging** and **Wireless Debugging**.
3. Initial TCP binding (required once per device boot):
   - Connect phone to computer via USB.
   - Run `adb tcpip 5555` to switch adbd from USB to all network interfaces.
   - Accept the RSA debugging prompt on the phone screen.
   - Unplug USB. adbd stays listening on `0.0.0.0:5555` until the phone reboots.
4. Connect across Tailscale or local network:
   ```bash
   adb connect {{DEVICE_TAILSCALE_IP}}:5555
   ```
   Verify connection status with `adb devices`.

### Standing Authorization & Autonomy
- **Standing Device Clearance**: [MISSING: Confirm whether your agent has standing authorization to connect to `{{DEVICE_NAME}}` over ADB/Tailscale without prompting, or require confirmation before each session.]
- **Autonomous WhatsApp Media Retrieval on Uncached/Expired Bridge Media**: When WhatsApp Web bridge buffers drop media decryption keys or CDN tokens expire (>30 days), avoid asking the user to manually re-send or forward files if authorized over `{{DEVICE_NAME}}` (`{{DEVICE_TAILSCALE_IP}}:5555`). WhatsApp on Android stores received attachments directly under `/sdcard/Android/media/com.whatsapp/WhatsApp/Media/` (`WhatsApp Documents/`, `WhatsApp Audio/`, `WhatsApp Images/`). Run `adb -s {{DEVICE_TAILSCALE_IP}}:5555 shell find "/sdcard/Android/media/com.whatsapp/WhatsApp/Media/" -type f -name "*<target>*"` and `adb pull` directly to host scratch.
- **Bare `adb devices` False-Negative Trap**: Running a bare `adb devices` command when the adb server has restarted or idle-disconnected will show an empty list even when the device is fully online over Tailscale or LAN mDNS. Never assume the device is offline or ask the user for manual help based on a single `adb devices` check: first check `adb mdns services` and re-run `adb devices` after ~2s (TLS Wireless Debugging endpoints take a moment to rediscover after a fresh daemon start), and try `adb connect {{DEVICE_TAILSCALE_IP}}:5555` (or `{{PHONE_CLI_CMD}} status` where configured — it may not be present on `{{FAILOVER_HOST_NAME}}`) to engage the wireless Tailscale bridge.

### Reboot Persistence & Revive Workflow
- **Tailscale Ping vs adbd TCP Listener Invariant**: A responding Tailscale IP (`ping <device-ip>` returning low latency) proves only that the WireGuard layer-3 network tunnel and userland VPN are active; it does NOT imply ADB is reachable. Unrooted Android automatically drops the `adbd` TCP listening socket on port 5555 whenever the phone reboots, disconnects Wi-Fi, or Wireless Debugging idles out, returning `Connection refused` (`[Errno 111]`). Never report Tailscale as broken when `adb connect` fails; distinguish between the active network tunnel and the closed application daemon.
- **Unrooted Android Reboot Reality**: Shizuku, LADB, and userland apps *cannot* auto-start ADB or self-elevate on device reboot without root. Stock Android resets `service.adb.tcp.port` to default on every reboot. Furthermore, stock Android disables Wireless Debugging whenever Wi-Fi is disconnected (it cannot be enabled while solely on cellular data).
- **Android Direct Boot & VPN Lockout**: Immediately following a reboot, Android remains in Direct Boot (Credential Encrypted storage locked). Userland VPNs (including Tailscale) cannot decrypt keys or establish network tunnels until the user performs the **first unlock** (enters PIN/pattern/fingerprint). Tailscale IP pings will fail 100% until this initial unlock occurs, even though local Wi-Fi and mDNS are active.
  - *Automating Tailscale on Boot*: Avoid needing to open the Tailscale app manually after reboot by enabling Android's native setting: **Settings > Network & internet > VPN > Tailscale (Gear icon) > Always-on VPN** (keep *Block connections without VPN* OFF). The instant the phone is unlocked, Android automatically spins up the Tailscale tunnel in the background.
- **TLS Wireless Debugging Dynamic Port Recovery (Zero-Cable & Cellular-Ready)**:
  1. On initial setup, enable Wireless Debugging in Developer Options.
  2. Android rotates the TLS port on each reboot (commonly `32768-50000`; Android 15+ frequently allocates ports above `45000`).
  3. *Tailscale mDNS Invariant*: Link-local mDNS (`_adb-tls-connect._tcp`) does NOT traverse Tailscale WireGuard layer-3 virtual interfaces. Relying solely on `adb mdns services` will falsely report the device as offline over Tailscale/cellular.
  4. *Socket Sweep Auto-Revive*: When `{{DEVICE_TAILSCALE_IP}}:5555` is down, run a concurrent TCP socket sweep across `32768-50000` on `{{DEVICE_TAILSCALE_IP}}` — or check `adb mdns services` from a LAN-adjacent host. In ~1s, it isolates the active TLS port.
  5. *TLS Pairing Gate vs Connect Port (`_adb-tls-connect` vs `_adb-tls-pairing`)*: Android 11+ rejects `adb connect <ip>:<connect_port>` with an opaque `failed to connect` if the host's client TLS certificate is not in the phone's 'Paired devices' list, even when the port is open and pingable. Inspecting `$TMPDIR/adb.<uid>.log` reveals the true underlying error: `Post-handshake SSL_peek failed [SSLV3_ALERT_CERTIFICATE_UNKNOWN]`.
     - *Why previously working pairing suddenly drops*: Android OS (especially Android 15+) purges paired TLS certificates whenever (1) the "Wireless debugging" or "Developer options" toggle is cycled OFF, (2) Wi-Fi MAC randomization or DHCP re-assignment changes the local subnet profile (e.g. `192.168.1.16` -> `192.168.1.10`), or (3) 30 days of wireless inactivity elapse. While USB RSA authorizations persist across reboots, wireless debugging TLS trusts are strictly tied to active network profiles and toggle state.
     - *Two Distinct Ports*:
       - Connect port (`_adb-tls-connect._tcp`): Continuous dynamic socket shown on the main Wireless debugging screen.
       - Pairing port (`_adb-tls-pairing._tcp`): Ephemeral socket on a DIFFERENT port that opens ONLY while the "Pair device with pairing code" modal is active on screen.
     - *Diagnostic Workflow & Recovery*: When `SSLV3_ALERT_CERTIFICATE_UNKNOWN` occurs, direct `adb connect` or automated revive scripts fail immediately because the phone's TLS handshake rejects the client before `adbd` can receive `tcpip 5555`. Never claim the bridge "never worked" or was "unconfigured" — explain that Android's OS dropped the TLS certificate during the toggle/DHCP rotation.
       - *Autonomous Pairing Port Discovery via mDNS*: When the user opens the "Pair device with pairing code" modal and provides only the 6-digit code without specifying the port, DO NOT ask them for the port. Run `adb mdns services` immediately: Android broadcasts `_adb-tls-pairing._tcp` over local Wi-Fi strictly while that modal is visible, exposing `<ip>:<pairing_port>`.
       - *Pair & Re-anchor Workflow*: Execute `adb pair <ip>:<pairing_port> <code>` immediately, verify `Successfully paired to ...`, connect to the active connect endpoint (`adb connect <ip>:<connect_port>`), switch to TCP mode (`adb -s <ip>:<connect_port> tcpip 5555`), and reconnect to `<tailscale_ip>:5555` to permanently re-anchor the bridge.
     - *mDNS Service Prioritization Trap in Auto-Revive Scripts*: Always prioritize legacy `_adb._tcp` (port 5555, uses permanent RSA key auth) over `_adb-tls-connect._tcp` (uses transient TLS certificate) when parsing `adb mdns services`. Attempting `_adb-tls-connect` first when the TLS cert is unverified causes the revive script to abort before trying an active port 5555 listener.
  6. *Re-anchoring to TCP 5555 (one-time / cellular only)*: When deliberately anchoring a fresh pairing or USB session to `{{DEVICE_TAILSCALE_IP}}:5555` (needed for cellular/Tailscale where mDNS does not reach):
     ```bash
     adb connect {{DEVICE_TAILSCALE_IP}}:<dynamic-port>
     adb -s {{DEVICE_TAILSCALE_IP}}:<dynamic-port> tcpip 5555
     adb disconnect {{DEVICE_TAILSCALE_IP}}:<dynamic-port>
     adb connect {{DEVICE_TAILSCALE_IP}}:5555
     ```
     **Never run `adb tcpip 5555` inside periodic revive or status loops** — it restarts `adbd` and kills an already-healthy Wireless Debugging TLS session.
  7. *Dynamic Serial Invariant for Bridges, Apps & Helpers*: Because Wireless Debugging assigns dynamic ports (and may live on a LAN IP rather than `<tailscale-ip>:5555`), bridge status endpoints (`/api/adb/status`), companion app UI labels, and self-contained helper scripts must never hardcode `<tailscale-ip>:5555`. Instead:
     - Resolve the live serial in order: any online `device` entry from `adb devices` → `adb mdns services` (`_adb._tcp` first, then `_adb-tls-connect._tcp`) → concurrent TCP port sweep (`32768-50000`) across **both** the Tailscale IP and the LAN IP.
     - Have read-only `--status` modes run the same discovery helper as mutating modes, or they falsely report `connected: false` whenever the active serial is on a dynamic port.
     - Return the real discovered `target` serial from the bridge API and render it in the app UI — checking only `:5555` makes the app report "Wireless ADB: Offline" while ADB is actually working on a dynamic port.
  8. A convenience CLI wrapper (`{{PHONE_CLI_CMD}}`, typically present on `{{PRIMARY_HOST_NAME}}`) can wrap wireless reconnects automatically. On failover hosts without it (e.g. `{{FAILOVER_HOST_NAME}}`), invoke a self-contained helper script (e.g. `~/.local/bin/phone-mic-fix --revive-only`) that performs dynamic discovery across `adb devices` → mDNS → dual tailnet/LAN port sweep and prints JSON. Never make bridge/daemon code shell out to a host-specific CLI that may be absent after failover; inline the revive logic or call the self-contained helper.
- **USB Plug-In Fallback (udev Rule)**: Configure a udev rule matching your device's vendor ID (e.g. `18d1` for Google devices) that triggers `adb tcpip 5555` on USB plug-in as an instant physical fallback.

### USB Handshake Pitfalls
- **Kernel error -71 (`EPROTO`) / device not enumerating**: Android defaults to "Charging only" mode on plug-in, blocking USB data communication. Switch the Android USB mode from the notification shade to **File transfer / Android Auto** (MTP) immediately.
- **Port permissions on Linux**: If `adb devices` shows `no permissions`, install `android-udev` or configure udev rules for the device vendor ID.

## 2. Reading the Screen & UI Hierarchy

### Precise UI Inspection without OCR (Recommended)
Dump the accessibility node tree to obtain exact widget text, classes, and bounding coordinates:
```bash
adb -s <device> shell uiautomator dump /sdcard/window_dump.xml
adb -s <device> pull /sdcard/window_dump.xml /tmp/window_dump.xml
```
Parse bounding boxes `[x1,y1][x2,y2]` in Python:
- Center X = `(x1 + x2) // 2`
- Center Y = `(y1 + y2) // 2`
Always target elements by their parsed center coordinates rather than guessing pixels.

### Visual Screen Capture
```bash
adb -s <device> exec-out screencap -p > /tmp/screen.png
```
Use for vision analysis, OCR fallback, or delivering status screenshots.

## 3. Remote Control & Input Injection

- **Tap**: `adb -s <device> shell input tap <X> <Y>`
- **Swipe / Scroll**: `adb -s <device> shell input swipe <x1> <y1> <x2> <y2> <duration_ms>`
- **Type Text**:
  - ADB `input text` requires escaping spaces and special characters. Replace spaces with `%s`:
    ```bash
    adb -s <device> shell input text "Hello%sworld"
    ```
- **Hardware Keys**:
  - Home: `adb -s <device> shell input keyevent 3`
  - Back: `adb -s <device> shell input keyevent 4`
  - Wake: `adb -s <device> shell input keyevent 224`
  - Sleep / Power: `adb -s <device> shell input keyevent 26` (Note: If device is in Always-On Display / Dozing, `keyevent 26` actively wakes to the full lock screen, whereas `224` may leave it on the ambient clock).
  - App Switcher / Recents: `adb -s <device> shell input keyevent 187`
  - Media Pause (idempotent): `adb -s <device> shell input keyevent 127` (`KEYCODE_MEDIA_PAUSE` — pauses active playback without toggling an already-paused player back on, unlike `85` play/pause).
- **Network Controls (Cellular vs Wi-Fi)**:
  - Disable Wi-Fi (forces mobile data): `adb -s <device> shell svc wifi disable` (or `cmd wifi set-wifi-enabled disabled`). Tailscale tunnel remains connected over cellular interface (`rmnet`), keeping remote adbd session alive.
  - Re-enable Wi-Fi: `adb -s <device> shell svc wifi enable`.
  - Toggle Mobile Data: `adb -s <device> shell svc data enable` / `svc data disable`.

## 4. App Launching & Intent Triggers

- Launch via component:
  ```bash
  adb -s <device> shell am start -n <package>/<activity>
  ```
- Launch via launcher category:
  ```bash
  adb -s <device> shell monkey -p <package> -c android.intent.category.LAUNCHER 1
  ```
- Web & Search Intents:
  - Web search in Google App:
    ```bash
    adb -s <device> shell am start -a android.intent.action.WEB_SEARCH -e query "query\ text" -p com.google.android.googlequicksearchbox
    ```
  - Open URL in default browser:
    ```bash
    adb -s <device> shell am start -a android.intent.action.VIEW -d "https://www.google.com/search\?q\=search+terms"
    ```
  - *Pitfall*: When passing string extras with spaces to `adb shell am start` (e.g. `-e query "foo bar"`), the remote adb shell splits unescaped spaces, causing `am` to interpret tokens as package names or invalid flags. Escape spaces with backslashes (`-e query "foo\ bar"`) or double-quote properly.
- Make phone call (direct dial):
  ```bash
  adb -s <device> shell am start -a android.intent.action.CALL -d tel:<number>
  ```
- Open a pushed local image/media file on screen (`FileUriExposedException` workaround):
  Android 7+ rejects `file://` URIs in `am start` `VIEW` intents, and `adb push`d files are not immediately indexed in `MediaStore`. Trigger a scan, resolve the `content://` ID, and open it:
  ```bash
  adb -s <device> push /path/to/img.png /sdcard/Pictures/img.png
  adb -s <device> shell '
    content call --uri content://media/external/file --method scan_file --arg /sdcard/Pictures/img.png
    ID=$(content query --uri content://media/external/images/media --projection _id --where "_display_name='\''img.png'\''" | sed -n "s/.*_id=\([0-9]*\).*/\1/p" | head -n 1)
    am start -a android.intent.action.VIEW -d "content://media/external/images/media/$ID" -t "image/png"
  '
  ```

## 5. Telemetry & Notifications

- **Direct SMS / OTP Query (Headless & Lockscreen-Bypass)**:
  ```bash
  adb -s <device> shell "content query --uri content://sms"
  ```
  ADB shell UID 2000 has direct read access to `content://sms` provider. Reads incoming OTPs and bank alerts even when the device keyguard is locked without requiring PIN or UI dumps.

- **Active App / Window**:
  ```bash
  adb -s <device> shell "dumpsys window | grep -E 'mCurrentFocus|mFocusedApp'"
  ```
- **Battery & Charging**:
  ```bash
  adb -s <device> shell dumpsys battery
  ```
  Note: Check lines starting with `level:` and `status: 2` (charging).
  - *Pitfall*: Do not use substring search (`if "level:" in line`) to extract battery level. Android 14+ includes a `Capacity level: X` line later in `dumpsys battery` output that will overwrite the true battery percentage with a single-digit scale value. Always use strict line-start matching (`line.strip().startswith("level:")`).
- **Notifications**:
  ```bash
  adb -s <device> shell dumpsys notification --noredact
  ```
  Filter for `NotificationRecord`, `android.title=String (...)`, and `android.text=String (...)`.
- **Headless SMS / OTP Inspection (Bypasses Lock Screen)**:
  Query the SMS content provider directly via ADB shell to read recent SMS, banking alerts, and OTPs without unlocking the device or launching the Messages app UI:
  ```bash
  adb -s <device> shell "content query --uri content://sms"
  ```
  Extract fields (`address`, `date`, `body`, `contains_otp`). The epoch `date` column is millisecond-based; filter against `time.time() * 1000` to isolate recent incoming verification codes.
- **Call Log Inspection**:
  Query telephony call logs directly via ADB shell:
  ```bash
  adb -s <device> shell "content query --uri content://call_log/calls"
  ```
  Extract `number`, `name`, `date` (epoch ms), `duration`, and `type` (1=incoming, 2=outgoing, 3=missed).
- **Lock Screen & Focus Verification**:
  Check both foreground activity and keyguard status simultaneously:
  ```bash
  adb -s <device> shell "dumpsys window | grep -E 'mCurrentFocus|mFocusedApp|isKeyguard'"
  ```
  If `isKeyguardShowing=true`, intents still reach and stage the top activity in `mFocusedApp`, but the window manager retains focus on `NotificationShade` / keyguard until biometrics or PIN unlock drops the guard.

## 5b. Audio Input Routing Override (USB DAC / Headset Without Mic)

Android 17 (SDK 37+) exposes input routing override to ADB without root via `cmd audio`:
```bash
adb -s <device> shell cmd audio set-preferred-input-device <SOURCE> <DEVICE_TYPE>
adb -s <device> shell cmd audio get-preferred-input-device <SOURCE>
adb -s <device> shell cmd audio get-connected-input-devices
```
- Valid sources: `MIC`, `VOICE_RECOGNITION`, `VOICE_COMMUNICATION`, `CAMCORDER` (NOT `DEFAULT`).
- Valid device types include `BUILTIN_MIC`, `USB_HEADSET`, `USB_DEVICE`, `BLUETOOTH_SCO`, `TELEPHONY`, `BLE_HEADSET`, `DOCK`.
- **No clear/reset command**: `AUTO` and `NONE` are rejected (`invalid input device type provided`). The preference is in-memory only (not in `settings secure`/`global`) and resets on reboot — re-apply after every reboot.
- **USB DAC with dead/missing mic**: pin `BUILTIN_MIC` for all four sources so recordings/calls use the phone mic while audio output still goes to the DAC. Check `get-connected-input-devices` for `USB_HEADSET`/`USB_DEVICE` first; if a BT headset (`BLUETOOTH_SCO`) is connected and no USB input is present, prefer `BLUETOOTH_SCO` instead so BT mic stays usable.
- **Reboot-proof automation**: Run a small host-side helper script (e.g. `~/.local/bin/phone-mic-fix`) whose `discover_target()` checks live `adb devices` → mDNS `_adb-tls-connect._tcp` → dual tailnet/LAN port sweep without calling `adb tcpip 5555`, then applies the preference and prints JSON (have `--status` call `discover_target()` too so dynamic ports report accurately). Trigger it from your mobile bridge on WebSocket connect, on `app_state` foreground=true, and every 60s while a client is connected (20s debounce), plus an optional manual `POST /api/mic/fix` endpoint. With a USB-C DAC + mic-less headphones, output routes to the DAC while input stays on the phone built-in mic — no app/APK change needed.

## 6. Local Bridge Utility (Optional CLI Wrapper)

If you maintain a CLI wrapper at `{{PHONE_CLI_CMD}}` (on `{{FAILOVER_HOST_NAME}}` it may be absent — fall back to `adb -s {{DEVICE_TAILSCALE_IP}}:5555 ...` or your self-contained revive helper), expose concise subcommands:
- `{{PHONE_CLI_CMD}} status` — Battery, display state, and current foreground app.
- `{{PHONE_CLI_CMD}} screen [-o path.png]` — Capture screen.
- `{{PHONE_CLI_CMD}} ui [-f filter]` — Dump and filter visible clickable elements with coordinates.
- `{{PHONE_CLI_CMD}} click "<label>"` — Click element by matching text or description.
- `{{PHONE_CLI_CMD}} tap <X> <Y>` — Tap coordinates.
- `{{PHONE_CLI_CMD}} type "<text>"` — Type text with automatic space escaping.
- `{{PHONE_CLI_CMD}} open <app>` — Launch common apps (whatsapp, settings, chrome, etc.).
- `{{PHONE_CLI_CMD}} call <number>` — Dial or place a call.
- `{{PHONE_CLI_CMD}} notifications` — Clean table of active notifications.
- `{{PHONE_CLI_CMD}} files ls|pull|push` — File transfers to/from `/sdcard/`.

## 7. Interactive Desktop Mirroring

For low-latency video streaming and mouse/keyboard control from the Linux desktop:
```bash
scrcpy --tcpip={{DEVICE_TAILSCALE_IP}}:5555
```
Requires `scrcpy` (install via `pacman -S scrcpy` or your distro package manager).

## 8. Operational Security & App Hierarchy Quirks

- **Custom Compose In-App Keypads vs IME Input**: Apps with custom numeric or financial pads render on-screen keypad grids where standard `adb shell input text` does not route into the active field. Dump the layout with `uiautomator dump /sdcard/window_dump.xml`, parse the individual digit bounds (`[x1,y1][x2,y2]`), and inject sequential center taps (`input tap X Y`) with brief sleep intervals (~0.2s) to prevent dropped keystrokes.
- **Sensitive & Banking Apps**: Some financial apps permit reading dashboard accessibility nodes (e.g. unhiding balance via clickable ViewGroup) while guarding MPIN/biometric entry. Always send `input keyevent 3` (Home) immediately after completing financial reads to avoid leaving sessions active on the device. When inspecting a financial app purely as a UX/layout reference for an external report or mockup, explicitly instruct vision analysis not to transcribe balances, bank names, merchants, or account digits, and grep-audit generated outbound text/HTML artifacts (ignoring base64 image strings) to ensure zero private data leaked.
- **Reading Inboxes & Ephemeral App Checks**: Launch Gmail directly via `monkey -p com.google.android.gm -c android.intent.category.LAUNCHER 1` and dump accessibility nodes via `uiautomator dump` (or `{{PHONE_CLI_CMD}} ui`). The top inbox items render structured text (`sender`, `timestamp`, `subject`, snippet) inside conversation list `FrameLayout` containers without requiring screenshot OCR. Always send `input keyevent 3` (Home) immediately after extracting data so the mobile screen returns cleanly to idle.
- **Extracting Chrome Tabs (Active & Inactive) via UI Hierarchy**: Prefer `uiautomator dump` over `adb forward ... localabstract:chrome_devtools_remote`, because DevTools forwarding triggers high-impact gate approvals and omits archived/inactive tabs that have no live WebContents. Ensure Chrome is in the foreground (`monkey -p com.android.chrome -c android.intent.category.LAUNCHER 1`) right before injecting taps so user navigation to Home does not misroute coordinates. Read active tab titles from `com.android.chrome:id/tab_title`, tap the `(N) inactive items` banner and swipe-scroll to collect `Restore and open <title> tab` `content-desc` entries, resolve unambiguous titles via web search, and open only domain-only or ambiguous tabs to read `com.android.chrome:id/url_bar`.
- **Compose & React Native Layouts**: Modern Android apps frequently attach click listeners (`clickable="true"`) to parent `ViewGroup`s while the textual label is on a nested `TextView`. When locating target elements by label, inspect both node attributes and nested children to calculate correct center coordinates.
- **Google Dialer Call Recording Sandbox & Pipeline Verification**: Google Dialer (`com.google.android.dialer`) stores raw call audio and Call Notes inside `/data/user/0/com.google.android.dialer/files/callrecording/`, which is protected by SELinux and returns `Permission denied` over unprivileged ADB without root or manual share intent export. Never declare a phone call ingestion pipeline "live" or report historical synthetic test fixtures as real-time intelligence. Always verify recent call activity against the device's actual call provider (`content query --uri content://call_log/calls`) before claiming automated sync is active.
- **Headless Background Syncthing-Fork Service & Boot Persistence Trap**: To run Catfriend1's Syncthing-Fork on Android completely headless in the background without manually launching the app UI:
  1. *BootReceiver Clean-Install Default Trap*: In Catfriend1's codebase, `AppPrefs.getStartServiceOnBoot()` defaults to `false` (`PREF_START_SERVICE_ON_BOOT`). On a clean install or following a package swap/reinstall (`pm uninstall` wiping `/data/data/<pkg>`), `BootReceiver` receives `ACTION_BOOT_COMPLETED` on reboot but immediately exits without starting the service. In the Compose settings interface, this is under **Settings > Behaviour > Autostart** ("Start app automatically on operating system startup"). Immediately toggle this ON along with **"Service Control by Broadcast"** (allows ADB broadcast control). In **Settings > Run Conditions**, toggle ON **"Run on mobile data"** and verify **"Run when device is powered by AC and battery power"**.
  2. *Dynamic Wireless Debugging Port Auto-Revive*: Unrooted Android resets `tcpip 5555` on reboot, but Wireless Debugging stays active on a dynamic port (`32768-50000`). If mDNS discovery fails, concurrently scan ports across the Tailscale IP to grab the open TLS port, bind `tcpip 5555`, and reconnect headlessly.
  3. *Battery Optimization Whitelist*: Ensure the app is whitelisted from Android Doze (`dumpsys deviceidle whitelist | grep syncthing` or Settings > Battery > Unrestricted).
  4. *Run Conditions Configuration*: In Syncthing-Fork Settings > Run Conditions, check **"Run on Wi-Fi"** and **"Run on Mobile Data"** (maintains sync across Tailscale away from home), and ensure it runs on battery.
  5. *Notification Minimization*: In Android Settings > Apps > Syncthing-Fork > Notifications > Notification Categories, set the foreground service channel to **"Silent"** and **"Minimize"** (or hide the notification icon) to eliminate status bar clutter while Android OS maintains the foreground service lifecycle.
  6. *Tailscale Static Endpoint Binding*: Over Tailscale / WireGuard virtual interfaces, local broadcast discovery (UDP 21027) does not traverse subnets. Leaving peer device addresses as purely `dynamic` causes prolonged connection stalls waiting for public discovery relays. In device settings on both mobile and desktop, set the peer address explicitly to `tcp://<tailscale-ip>:22000, dynamic` for instantaneous direct tunnel establishment.
  7. *Offline UI Recovery for Headless Apps*: If a device reboots with autostart unconfigured, the user cannot launch the app from the drawer. Instruct them to navigate to **Android Settings > Apps > All apps > Syncthing-Fork** and tap **Open** (supported when `MainActivity` is exported), or plug into USB to trigger `adb shell am start`.
- **Zero-Root Mobile-to-Desktop Ingestion Mesh & Syncthing `.stignore` Invariant**:
  - Because stock Android SELinux blocks unprivileged ADB from reading private app sandboxes (e.g. Phone, Recorder), route files via a dedicated Syncthing two-way drop folder (`{{SYNC_DROP_DIR}}` on both phone and laptop). Consolidate podcasts and media drops into `{{SYNC_DROP_DIR}}/podcasts/` rather than cluttering root storage. Keep your global Syncthing topology minimal (e.g. `Documents/{{VAULT_DIR}}` and `{{SYNC_DROP_DIR}}`). Users share files into this directory via Android's native share sheet ("Save to Files"), and an event-driven `inotify` watcher service on the host processes incoming audio/documents immediately upon transfer.
  - *Obsidian Syncthing Conflict Immunity*: When syncing Obsidian vaults between desktop and mobile via Syncthing, desktop writes `workspace.json` while mobile writes `workspace-mobile.json`. Always deploy a `.stignore` in the vault root ignoring `(?d).obsidian/workspace*.json`, `(?d).obsidian/cache`, and `(?d)*.sync-conflict-*` to permanently eliminate transient workspace sync conflicts.
- **Syncthing-Fork Mobile Data & Flight Mode Startup Block**: On fresh installs or unconfigured instances, Syncthing-Fork defaults to running ONLY on unmetered Wi-Fi. If the device is on mobile data, the engine halts with `Reason: Syncthing is not configured to run on mobile data connection / WiFi isn't connected`, refusing to bind listening ports or connect to peers. In Syncthing-Fork Settings > Run Conditions, always toggle **Run on mobile data** to active (or tap `FORCE START IGNORE RUN CONDITIONS` on the Status tab) so background sync over Tailscale establishes immediately.
- **Action Bar Save vs Delete Button Bounds in Syncthing-Fork**: In the `Edit Device` toolbar, the Delete Device button (`com.github.catfriend1.syncthingfork:id/remove`) sits immediately to the right of the Save button (`...:id/save`). Blind taps to the far right trigger `Do you really want to remove this device?`. When automating UI configuration via ADB, always parse the exact center bounds of `id/save` from `uiautomator dump` rather than assuming the rightmost edge is the submit action.
- **Android App Drawer Visibility & Headless Execution**: An app appears in the app drawer if and only if its manifest contains `<category android:name="android.intent.category.LAUNCHER" />`. Standard unprivileged ADB (`uid=2000 shell`) cannot disable package components (`java.lang.SecurityException: Shell cannot change component state`). To run a mobile background service headlessly without cluttering the app drawer, either repackage the APK with the launcher category removed and sign with a debug key, or place the app in Android Private Space with background execution unlocked.
  - *No-DEX Manifest Repackaging (`apktool -s`)*: When stripping `LAUNCHER` tags or toggling `show_launcher_icon` resource bools, always decode with `apktool d -f -s <apk> -o <dir>`. Passing `-s` skips smali decompilation and copies raw `classes*.dex` byte-for-byte, preventing multi-dex corruption, syntax errors, and build latency.
  - *Zero-SDK Alignment and Signing (`uber-apk-signer`)*: On minimal systems without Android SDK build-tools (`apksigner`, `zipalign`), invoke `uber-apk-signer.jar` (`java -jar uber-apk-signer.jar -a <apk> -o <out_dir>`). It performs native zipalign and debug signing (v1, v2, v3) in a single pass.
  - *IME Safe-Swap Invariant*: If replacing or re-signing an active keyboard (IME), Android will leave the device without an active input method if uninstalled while selected. Always switch to stock keyboard first (`adb shell ime set <stock_ime>`), uninstall (`adb uninstall <pkg>`), install the re-signed package, re-enable (`adb shell ime enable <pkg>/<service>`), and re-select (`adb shell ime set <pkg>/<service>`). Follow immediately with batch runtime permission grants via `pm grant` (`RECORD_AUDIO`, `READ_CONTACTS`, `READ_MEDIA_IMAGES`), as keyboards lack standard activity flow to prompt for permissions.
  - *Drawer Exclusion Verification*: Confirm an app is fully excised from the launcher with `adb shell "cmd package query-intent-activities -a android.intent.action.MAIN -c android.intent.category.LAUNCHER | grep -i <pkg>"`. It must return empty.
  - *Monolithic APK vs Play Store Split Trap*: Avoid piecing together Google Play Store split APKs (`base.apk` + `split_config.*.apk`). Pulling `base.apk` alone lacks density drawables (`split_config.xxhdpi.apk`) and causes runtime crashes (`Resources$NotFoundException: Drawable ...`), while manifest tags (`com.android.vending.splits.required="true"`, `android:requiredSplitTypes`) trigger `INSTALL_FAILED_MISSING_SPLIT`. Always download official standalone architecture APKs (e.g. from GitHub Releases or F-Droid) before decompiling and stripping launcher tags.
  - *Exporting MainActivity for Headless GUIs*: When removing `LAUNCHER` and `LEANBACK_LAUNCHER` categories to hide the app from the drawer, explicitly ensure `MainActivity` has `android:exported="true"`. If left `android:exported="false"`, ADB cannot launch the UI on-demand (`SecurityException: Permission Denial: not exported from uid`) when the user needs to inspect or reconfigure the app.
  - *Store-Signed Upgrade Rejection*: Re-signing an APK with a debug key alters its signature. Running `adb install -r` fails with signature mismatch against existing Play Store installations. The original package must be uninstalled first (`pm uninstall`), which wipes its private data sandbox (`/data/user/0/<pkg>/`). Always alert the user that device IDs, auth keys, and pairings will reset before executing the swap.
  - *Persistent Artifact Storage vs Scratch Pruning Trap*: When decompiling, patching, or building custom APK packages, never store the final signed APK solely in a scratch directory that auto-prunes idle files after 24 hours. Stage finished signed packages into permanent host locations (e.g. `~/Downloads/` or `~/{{SYNC_DROP_DIR}}/apks/`) so they persist across sessions and can be re-installed without rebuilding.
  - *Extracting Installed Packages from Device via ADB (`pm path`)*: If a previously modified or installed APK is missing from host disk, recover it directly from the connected device without rebuilding: query `adb -s <device> shell pm path <package>` to retrieve the sandbox path (e.g. `/data/app/.../base.apk`), then execute `adb -s <device> pull <path> <host_dest.apk>` to extract the exact binary running on the device.
- **Active Call Touch Suppression**: Never inject UI taps (`input tap`), keystrokes, or screen automations while a phone call is active (check `dumpsys telephony.registry | grep mCallState` — `mCallState=0` means idle — or scope `dumpsys notification` strictly to `NotificationRecord` lines; a bare `grep phone_ongoing_call` false-positives on the static `NotificationChannel` definition even when no call exists). Blind automated screen coordinates during an incoming or active call risk accidental mute, speaker toggle, or hang-up.
- **Foreground Focus Gate for Multi-Screen App Walks (Back-Stack Exit Trap)**: When traversing a third-party app via ADB (`input tap`, `input keyevent 4`), verify `dumpsys window | grep mCurrentFocus` still contains the target package *before every injected tap* and re-launch the package if focus drifted. Apps with flat or broken back stacks can jump to the root tab or exit straight to the launcher on Back, causing blind scripted `tap -> back -> tap` sequences to spill into the user's app drawer, search bar, or other apps. Prefer `uiautomator dump` label-matched bounds over hardcoded coordinates, and run multi-step loops via Python `subprocess.run(["adb", ...])` rather than shell redirects containing `2>&1` (which trip backgrounding guards).
- **Pixel-Sampled Contrast & Package-vs-UI Audit for App Reviews**: When auditing an installed Android app's UI/UX from ADB screenshots without source code, never trust vision-model contrast complaints alone (models routinely misread light pastel text on dark surfaces as low-contrast gray) — sample actual foreground/background RGB pixels with Pillow and compute WCAG luminance ratios before reporting accessibility failures. Pair screenshot inspection with `dumpsys package <pkg> | grep -E "versionName|versionCode"` to catch stale hardcoded version strings inside Settings screens, and visit diagnostic sub-pages (e.g. voice/model/permission settings) where silent out-of-the-box errors often live.
- **Zero-Sudo User-Space Android Toolchain & AGP Compatibility on Arch**: Arch Linux defaults to bleeding-edge OpenJDK releases (e.g., OpenJDK 25 headless), which lack `javac` and cause Android Gradle Plugin (AGP) builds to fail. When sudo is unavailable or password-gated:
  1. *Portable JDK*: Download standalone Eclipse Temurin JDK 17 (or 21) tarball from Adoptium API, extract into `~/.jdks/current/`, and export `JAVA_HOME="$HOME/.jdks/current"`.
  2. *User-Space Android SDK*: Extract Google `commandlinetools-linux-*_latest.zip` into `~/.android-sdk/cmdline-tools/latest/`. **Zipfile Executable Permission Trap**: Python's `zipfile.extractall()` does NOT preserve POSIX execute permissions; running `sdkmanager` immediately returns `Permission denied` (exit 126). Always run `chmod +x ~/.android-sdk/cmdline-tools/latest/bin/*` before invoking. Install components via `sdkmanager --sdk_root="$ANDROID_HOME" "platforms;android-35" "build-tools;35.0.0"`.
  3. *Gradle Wrapper Bootstrap*: Download Gradle binary zip into `~/.gradle-dist/` and run `gradle wrapper --gradle-version 8.11.1` to generate local `./gradlew`.
- **Zero-Touch Remote APK Delivery via Cellular Syncthing Mesh**: When a target Android device is away on cellular data, unrooted Android automatically halts local Wireless Debugging (port 5555 cannot listen on mobile data, returning `Connection refused`). However, Syncthing over Tailscale remains fully active across WAN/cellular. Instead of stalling on ADB, stage compiled debug packages directly into the synced drop folder (`{{SYNC_DROP_DIR}}/apks/<App>.apk`). The binary syncs over WireGuard onto the device within seconds, enabling the user to tap and install directly from their mobile Files app.
- **Systemd User Service ExecStart Path Special Characters**: Systemd unit files reject executable paths containing special characters (notably `+`, e.g., `/home/<user>/.local/tools/python-3.14.9+...`), returning `Unit configuration has fatal error: Executable path contains special characters`. When running tools or daemons from Python installations with `+` in their version directory, always front them with a clean shell wrapper in `~/.local/bin/` (or a symlink without special characters) in `ExecStart`.
- **Mobile-to-Desktop Tailscale Gateway Uplink & Cleartext Traffic Invariant**:
  1. *Cleartext HTTP / WS Network Security Trap*: Starting in Android 9+ (API 28+) and strictly enforced on Android 14+, Android OS blocks unencrypted `http://` and `ws://` traffic to non-localhost IP addresses (including Tailscale `100.x.x.x` and local LAN `192.168.x.x`). The OS aborts the socket immediately before sending any packets, throwing `java.io.IOException: Cleartext HTTP traffic to <ip> not permitted`. When developing companion apps connecting to private Tailscale or LAN daemons without public TLS certificates, always declare `android:usesCleartextTraffic="true"` under `<application>` in `AndroidManifest.xml`.
  2. *Target IP & Interface Binding*: The mobile client must target the desktop's Tailscale IP (`{{HOST_TAILSCALE_IP}}`, found via `tailscale ip -4` on the host), NOT the mobile device's own Tailscale IP. Configure daemon listeners to bind `0.0.0.0` or the Tailscale interface explicitly, as local daemons binding only `127.0.0.1` reject Tailscale overlay traffic.
  3. *Dual-Homed Auto-Failover*: Mobile clients should attempt the host's Tailscale IP first (enabling seamless WAN/cellular connectivity) and automatically fall back to the local Wi-Fi subnet LAN IP (`192.168.x.x`) on failure to guarantee instant connection when home VPN routing sleeps.
  4. *WebSocket Keepalive Ping Interval & Reconnect Loop*: To prevent Android OS background network throttling and idle connection drops, always configure `.pingInterval(15, TimeUnit.SECONDS)` on the client's `OkHttpClient.Builder()`, paired with an automatic background reconnect loop on `onClosed`/`onFailure` that alternates between Tailscale and LAN endpoints.
  5. *Push Bridge Offline Queueing Invariant*: Because Android aggressively backgrounds or pauses userland sockets when switching apps, a local WebSocket notification bridge must maintain a pending notification queue (`pending_notifications`) and flush it on the next WebSocket handshake. Append to `pending_notifications` **only** when `delivered == 0` (no active WebSocket client received the send) — never enqueue unconditionally before attempting delivery, or every reconnect will replay already-seen/dismissed alerts up to the queue cap. Do not add a TTL that drops genuinely missed offline alerts; keep truly undelivered items queued until reconnect so the user sees everything missed while offline.
  6. *Runtime Notification Permission & Monochrome Small Icon*: On Android 13+ (API 33+), `android.permission.POST_NOTIFICATIONS` requires explicit user permission. Never pass an opaque or full-color `R.mipmap.ic_launcher` to `NotificationCompat.Builder.setSmallIcon()` — Android masks opaque icons into a solid white circle in the status bar; always use a monochrome white-on-transparent vector drawable (`#FFFFFFFF` on transparent). Always integrate an in-app local test trigger so the user can verify OS notifications independently of network transport.
  7. *True Background Push vs In-App Trap (Foreground Service Invariant)*: Never bind alert listeners strictly to the UI layer (`Activity` or Compose `LaunchedEffect`). If receiving an alert requires opening the app, it is an in-app inbox, not a notification. Android Doze kills activity-bound sockets immediately upon screen lock or app switching. For genuine out-of-app notifications (phone in pocket or in other apps), host a single shared WebSocket listener (`GatewayHolder` singleton) inside a dedicated Android `ForegroundService` (`START_STICKY`, `RECEIVE_BOOT_COMPLETED`, `foregroundServiceType="remoteMessaging"` with `FOREGROUND_SERVICE_REMOTE_MESSAGING`). Never use `foregroundServiceType="dataSync"` for `BOOT_COMPLETED` receivers — Android 15+ throws `ForegroundServiceStartNotAllowedException` at boot; always wrap `startForegroundService()` and `startForeground()` in `try/catch` guards. Track UI foreground/background state (`app_state`) so completed tasks stream inline when the app is open and fire `NotificationManager.notify()` with `PRIORITY_HIGH` when backgrounded. For zero-battery deep sleep wake-up, pair with an `ntfy.sh` topic (`curl -H "Title: ..." -d "..." https://ntfy.sh/<topic>`). Because the `ForegroundService` keeps the `Application` process and `GatewayHolder` singletons alive after the UI is closed, explicitly clear/rotate ephemeral Quick session state in both `MainActivity.onDestroy()` (when `!isChangingConfigurations`) and `Service.onTaskRemoved()` so closing the app resets Quick Mode while still letting subsequent background notification replies populate the fresh Quick session; also dispatch `OkHttpClient` REST callbacks (`fetchAudioStatus`, etc.) on `Dispatchers.Main` with `fallbackHost` retry.
  8. *Offload Gradle Builds & Bridge Session/Cue Rules*: Never run `./gradlew` builds on constrained 2GB RAM hosts (`{{PRIMARY_HOST_NAME}}`); compile on the workstation (`ssh {{FAILOVER_HOST_NAME}}` with `JAVA_HOME` pointing to the installed JDK 17/21, e.g., `~/.jdks/current`) using `./gradlew assembleDebug --offline` (avoids network stalls when dependencies are cached), bump `versionCode`/`versionName` in `app/build.gradle.kts`, install via `adb -s <serial> install -r app/build/outputs/apk/debug/app-debug.apk` (explicit `-s <serial>` avoids wrong-device errors), and verify the installed version with `adb -s <serial> shell dumpsys package <pkg> | grep -E "versionName|versionCode"`. On gateway bridges invoking `hermes -z`, note that `hermes -z` writes sessions to `state.db` with `source = 'oneshot'` (so session-lookup queries for `--resume` must include `'oneshot'` alongside `'cli'`/`'local'`), and Quick Mode audio cues (`pw-play`) should be driven by explicit stripped LLM status tags (`[CUE:SUCCESS]`, `[CUE:NEED_HELP]`, `[CUE:FAILED]`) rather than process exit codes (which remain `0` when the agent reports an error or asks for input).
  9. *`androidx.biometric:1.1.0` Transitive `FragmentActivity` 16-Bit `requestCode` Crash & Compose Theme Safety*: `androidx.biometric:biometric:1.1.0` transitively pulls legacy `androidx.fragment:1.1.0`, which throws `IllegalArgumentException: Can only use lower 16 bits for requestCode` when modern `androidx.activity:activity-compose` `ActivityResultLauncher` (e.g., requesting `POST_NOTIFICATIONS` on fresh installs) generates 32-bit request codes. Always pin a modern `androidx.fragment:fragment-ktx` (`1.8.5+`) alongside `biometric` in `app/build.gradle.kts`, and walk `ContextWrapper.baseContext` rather than casting `view.context as Activity` inside Compose `SideEffect` blocks.
  10. *Tailscale ACL Rejection Diagnostic via Logcat*: When a companion app stays offline against a verified listening Tailscale bridge (`:8899`), check `adb logcat` for Tailscale's `gojni: open-conn-track: flow TCP ... rejected due to acl` — this immediately isolates a Tailscale ACL `dst` policy block from a host firewall (`ufw`) rule or app defect. Keep a 1-tap host switcher (`{{PRIMARY_HOST_NAME}}` / `{{FAILOVER_HOST_NAME}}`) in Settings and display the active host tag in the status pill.
- **Canonical Personal Document Directory Hierarchy**: Keep documents received from mobile or messaging organized inside a single canonical folder hierarchy (e.g. `~/Documents/personal/<name>/`) instead of generating ad-hoc root folders, and link stored files back to their corresponding dossiers in `{{VAULT_DIR}}/People/`.
- **Companion App UI/UX Standards (Custom Dark Theme + Editorial Chat)**:
  1. *Locked Brand Palette (Avoid Unintended Material You Overrides)*: Disable `dynamicDarkColorScheme` / `dynamicLightColorScheme` when targeting a cohesive brand identity. Keep dark system bars (`isAppearanceLightStatusBars = false`), >=3:1 contrast on interactive borders, a **12.sp minimum** on real UI labels/badges, and **>=48.dp touch targets** on icon/action buttons.
  2. *Smooth Geometry & Full-Width Editorial Chat*: Avoid stepped/cut corners on cards, badges, or buttons, and reserve monospace fonts for code blocks and tool-call logs (bundle a geometric sans like `Plus Jakarta Sans` in `res/font/`). Render chat messages (both user and assistant) as **full-width editorial turns** with subtle left/right speaker markers — not narrow rounded bubbles that cramp long replies — with Markdown formatting (paragraphs, lists, inline code, fenced code blocks with Copy button, message Copy button, and `SelectionContainer`). Name header status pills `ONLINE` / `OFFLINE` rather than hardware labels.
  3. *Sessions Drawer, Attachments & Interactive Controls*: Use a swipeable `ModalNavigationDrawer` for saved Convo sessions (with search, newest-first list, and Snackbar Undo on delete) instead of cramped horizontal chip strips. Wire composer attachments (`PickVisualMedia` for images + `OpenDocument` for PDFs) end-to-end to the bridge's `POST /api/upload` endpoint (strict MIME/extension allowlist, 15 MB cap, UUID filenames, path-traversal check on WS payloads). Include `Reply` (`RemoteInput`) and `Mark as Read` (`BroadcastReceiver`) actions directly on heads-up notifications, and support `ACTION_SEND` (`text/plain`, `launchMode="singleTop"` + `onNewIntent`) if accepting shared links.
  4. *Honest State & Persistence*: Persist gateway settings (`host`, `fallbackHost`, `port`, `token`), unread notifications, and convo sessions locally; never inject fake simulated offline replies when the gateway is unreachable.
