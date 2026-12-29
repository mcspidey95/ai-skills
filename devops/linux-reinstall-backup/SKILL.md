---
name: linux-reinstall-backup
description: "Use when preparing Linux for reinstall. Audit, clean, zip."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [linux, arch, backup, cleanup, systemd, packages]
    category: devops
---

# Linux Pre-Reinstall Audit, Cleanup, and Backup

Prepare a Linux workstation for a clean OS reinstall by stripping regenerable bloat from project directories, auditing installed packages, tracing custom scripts/services to their source code, and packaging user configs into a portable archive.

## When to Use

- User is preparing to fresh-install or migrate their Linux system
- User wants to strip `venv`, `node_modules`, `.next`, caches, and logs from project trees before backing up code
- User needs an inventory of installed packages, systemd user services, custom scripts, and dotfiles packaged into a backup zip

## 1. Clean Project Bloat Without Losing Code or Secrets

Before deleting anything, scan target project roots to measure total size and surface both standard bloat and large non-code artifacts:

1. **Measure bloat by category**:
   - Python: `venv`, `.venv`, `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `.tox`
   - JS/Node/Frontend: `node_modules`, `.next`, `dist`, `build`, `.turbo`, `.parcel-cache`, `.nuxt`, `.output`, `.svelte-kit`, `coverage`
   - General: `logs`, `log`, `*.log`, `*.log.gz`, `.cache`, `target`, `.gradle`
2. **Check `.git` and large remaining files (>50 MB) BEFORE deleting**:
   - Run `git status --porcelain` and `git remote -v` on repos before removing `.git`, so you can warn if any repo has uncommitted work or no remote.
   - Surface remaining large files (ML models like `.safetensors`/`.onnx`, `.zip` archives, `.jar` binaries) so the user can decide whether to drop them to hit a backup size budget.
3. **Preserve `.env` and secrets**: Never delete `.env*` or config files during bloat cleanup.
4. **Verify final size**: Recalculate directory sizes and list any remaining files >10 MB after cleanup.

## 2. Audit Installed Applications

Collect explicit package lists so they can be reinstalled on the fresh system:

```bash
pacman -Qqen > packages-native.txt   # Arch explicit native packages
pacman -Qqem > packages-aur.txt      # Arch AUR / foreign packages
flatpak list --app                   # Flatpak apps
npm list -g --depth=0                # Global npm packages
ls -la ~/.local/bin /opt /srv        # Manual binaries and tools
```

## 3. Trace Services, Scripts, and Hidden Configs

1. **Systemd user services only by default**: Audit `~/.config/systemd/user/`. Do NOT include `/etc/systemd/system/` or `/usr/local/bin/` in backup archives unless the user explicitly asks for system-level units.
2. **Trace scripts to external code**: Inspect `file ~/.local/bin/*` and read text scripts + `.service` files (`ExecStart=`, `WorkingDirectory=`) to find any external project folders or broken symlinks they depend on. Distinguish self-contained scripts from symlinks to project trees.
3. **Check critical user configs and sync state**:
   - `~/.local/state/syncthing/` (back up `config.xml`, `cert.pem`, `key.pem`, `https-*`; skip `index-v2/` cache and `syncthing.lock`)
   - Desktop/app configs: `~/.config/obsidian/`, `~/.config/hypr/`, `~/.config/fish/`, `~/.config/starship.toml`, `~/.local/share/applications/`
   - Remind the user to back up their SSH keys, GPG keys, and cloud/Git credentials separately if not already covered.

## 4. Package the Backup Archive

Use Python's `zipfile` module (do not assume `zip` CLI is installed) to build a clean archive:

- **Skip browser/Electron caches**: Exclude `Cache`, `Code Cache`, `GPUCache`, `DawnCache`, `GrShaderCache`, `ShaderCache`, `__pycache__`, and lock files (`SingletonLock`, `SingletonCookie`, `SingletonSocket`, `syncthing.lock`).
- **Replace tool venvs with requirements**: For custom tool dotdirs that contain a `venv/` (e.g. `~/.<tool>/venv`), exclude `venv/` and save `<tool>/venv/bin/pip freeze` output as `venv-requirements.txt` inside the archive.
- **Include package lists**: Bundle `packages-native.txt`, `packages-aur.txt`, and `packages-flatpak.txt` at the archive root for easy package reinstallation.

## 5. Restore & Post-Restore Verification

When unpacking a backup archive onto a fresh install or different workstation:

1. **Diff before overwriting**: Compare every archived script and systemd unit against live copies first — skip older backups so newer local fixes (e.g., dynamic `tailscale ip -4` helpers) are not clobbered, and skip units whose target project tree does not exist.
2. **Audit restored service bind addresses and host targets**: Change leftover `HOST=0.0.0.0` defaults to `127.0.0.1` before enabling restored services, and make workstation helpers that SSH into a primary host failover-aware (act locally when the local machine is the active host).
3. **Adapt compositor, browser, and keybind assumptions**: When moving between Wayland compositors (e.g., Hyprland to niri), replace compositor-specific sockets/CLI calls (`hyprctl` -> `niri msg --json event-stream` and `windows`, discovering `NIRI_SOCKET` dynamically), match all installed browsers rather than one hardcoded title string, and validate edited keybind configs (e.g., `niri validate`).
4. **Rebuild venvs and verify media/daemon scripts live**: Recreate archived `venv-requirements.txt` environments (e.g., via `uv venv` + `uv pip install`), never trust `stderr=DEVNULL` in background recorders/daemons, and smoke-test recording scripts end-to-end with `ffprobe`. On FFmpeg 9+ with PulseAudio/PipeWire, omit `-thread_queue_size` on `pulse` inputs (rejected with exit `234`), validate active `pactl list short sources` before launch, and use `aresample=async=1:first_pts=0` with `amix=inputs=2:duration=longest:dropout_transition=2:normalize=0` so a suspended mic does not terminate or starve the recording.
5. **Update retired model IDs and env lookups**: Verify any hardcoded LLM model IDs in restored automation scripts against the active provider plugin catalog before enabling the daemon.
