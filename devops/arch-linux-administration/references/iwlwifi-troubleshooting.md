# Intel Wi-Fi (iwlwifi) Troubleshooting Reference

In-depth parameters, failure modes, and mitigation strategies for Intel wireless chipsets (`iwlwifi` and `iwlmvm` drivers) on Linux.

## Hardware Matrix
- Intel Wi-Fi 6 AX200 / AX201 (`cc-a0-77.ucode`, `QuZ-a0-hr-b0-77.ucode`)
- Intel Wi-Fi 6E AX210 / AX211 (`ty-a0-gf-a0-77.ucode`)
- Killer Wi-Fi 6 AX1650x / AX1650i (rebranded Intel AX200/AX201)

## Failure Signatures

### 1. Boot-time Handshake Failure
- **Log lines**:
  ```text
  iwlwifi: Error sending MAC_CONFIG_CMD: time out after 2000ms.
  iwlwifi: Device error - SW reset
  iwlwifi: Failed to send MAC_CONFIG_CMD (action:2): -5
  ```
- **Cause**: Dual-booting with Windows with "Fast Startup" enabled. Windows hibernates the kernel and leaves PCIe registers in a suspended power state.
- **Resolution**:
  1. Boot Windows -> Control Panel -> Power Options -> "Choose what the power buttons do" -> Disable "Turn on fast startup".
  2. Perform a cold power cycle (complete power off for 10 seconds).

### 2. 5GHz Traffic LMAC Firmware Crash
- **Log lines**:
  ```text
  iwlwifi: Microcode SW error detected. Restarting 0x0.
  iwlwifi: 0x20000070 | NMI_INTERRUPT_LMAC_FATAL
  iwlwifi: Failed to trigger RX queues sync (-5)
  wlp4s0: failed to remove key (...) from hardware (-5)
  ```
- **Cause**: Unscheduled Automatic Power Save Delivery (U-APSD) and 802.11 power saving causing race conditions in Lower MAC (LMAC) queue state transitions under 5GHz / 802.11ax traffic. Frequently surfaces suddenly after a `linux-firmware-intel` upgrade updates the on-disk microcode (e.g., `cc-a0-77.ucode`) to a build with stricter power-management timing on existing APs.
- **Resolution**:
  Stage and copy `/etc/modprobe.d/iwlwifi.conf`:
  ```ini
  options iwlwifi power_save=0 uapsd_disable=1 11n_disable=8
  options iwlmvm power_scheme=1
  ```
  Stage and copy `/etc/NetworkManager/conf.d/default-wifi-powersave-off.conf`:
  ```ini
  [connection]
  wifi.powersave = 2
  ```

### 3. PAM Account Lockout during Automated Sudo (`pam_faillock`)
- **Symptom**: `sudo` commands immediately fail with `Sorry, try again. / sudo: no password was provided` even when the correct password is provided.
- **Cause**: Piping stdin into commands like `sudo tee` consumes stdin before sudo's PAM stack can read it. On Arch Linux, `/etc/security/faillock.conf` defaults to `deny = 3` and `unlock_time = 600` (10 minutes).
- **Diagnostics & Recovery**:
  ```bash
  # Check failure log and lockout timestamp
  faillock --user <username>

  # Root can reset the lockout manually if root access exists, otherwise wait out the 600-second window:
  faillock --user <username> --reset
  ```

## Module Parameter Explanations

| Parameter | Recommended | Default | Description |
|:---|:---:|:---:|:---|
| `iwlwifi power_save` | `0` | `0` (or `1`) | Controls driver-level power saving. Set to `0` to keep transceiver awake. |
| `iwlwifi uapsd_disable` | `1` | `3` | `1` disables U-APSD. Prevents fatal LMAC crashes on 5GHz/Wi-Fi 6 APs. |
| `iwlwifi 11n_disable` | `8` | `0` | `8` enables TX/RX antenna aggregation while avoiding unstable sleep transitions. |
| `iwlmvm power_scheme` | `1` | `2` | `1` forces Continuously Aware Mode (CAM); `2` is balanced (causes idle drops); `3` is low power. |
| `NetworkManager wifi.powersave` | `2` | `3` | `2` disables power saving completely; `3` enables it. |
