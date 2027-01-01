# Ventoy Multiboot USB Maintenance & Custom GRUB Themes

Procedure for auditing, repairing, and theming a Ventoy multiboot USB drive without wiping ISOs or unnecessarily reinstalling Ventoy.

## 1. Non-Destructive Audit (No `sudo` Required)

1. Identify the USB device, partition labels, and partition table type (`dos` MBR vs `gpt`):
   ```bash
   lsblk -o NAME,SIZE,TYPE,FSTYPE,LABEL,PARTTYPE,PTTYPE,MOUNTPOINT,MODEL,TRAN
   ```
   Confirm both `Ventoy` (exFAT data partition, `sdX1`) and `VTOYEFI` (32 MB FAT ESP, `sdX2`).
2. Mount both partitions as an unprivileged user via `udisksctl` (avoids privilege/gate prompts triggered by `sudo` or block-device tools like `fdisk`/`parted`):
   ```bash
   udisksctl mount -b /dev/sdX1
   udisksctl mount -b /dev/sdX2
   ```
3. Check the installed Ventoy version and Secure Boot state directly on `VTOYEFI` before deciding whether to upgrade or reinstall:
   ```bash
   grep -rn "VENTOY_VERSION=" /run/media/$USER/VTOYEFI/grub/
   ls -la /run/media/$USER/VTOYEFI/EFI/BOOT /run/media/$USER/VTOYEFI/ENROLL_THIS_KEY_IN_MOKMANAGER.cer 2>/dev/null
   ```
   If the installed version matches the latest upstream release, skip reinstallation — wiping and re-copying multi-GB ISOs over USB 2.0 wastes significant time.
4. Check kernel logs for the most common reason Linux rejects or warns on a Ventoy USB that works fine on Windows:
   ```bash
   journalctl -k -b --no-pager | grep -iE "sd[a-z]|usb|exfat|vfat|dirty|error" | tail -n 30
   ```
   Signature: `exFAT-fs (sdX1): Volume was not properly unmounted. Some data may be corrupt. Please run fsck.` Windows silently mounts dirty exFAT volumes while Linux warns or blocks auto-mount. Clear the dirty bit after unmounting (requires root):
   ```bash
   sudo fsck.exfat -a /dev/sdX1
   ```
   Note any harmless macOS metadata clutter (`.Spotlight-V100`, `.fseventsd`) and preserve unrelated backup files on the data partition.

## 2. Fixing Custom GRUB Themes in `/ventoy/ventoy.json`

Back up existing `ventoy.json` and `theme.txt` to scratch before editing.

### Custom Fonts Falling Back to Default Unicode
- Ventoy only loads custom `.pf2` fonts declared in `ventoy.json` under `theme.fonts`; declaring `item_font` or `font` in `theme.txt` alone silently falls back to `unicode.pf2`.
- Add every referenced `.pf2` path (relative to the `Ventoy` partition root):
  ```json
  "theme": {
      "file": "/ventoy/<theme>/theme.txt",
      "gfxmode": "1920x1080",
      "fonts": [
          "/ventoy/<theme>/PrimaryFont.pf2",
          "/ventoy/<theme>/SecondaryFont.pf2"
      ]
  }
  ```
- Inspect each `.pf2` binary's `NAME` chunk (PFF2 format: 4-byte tag + big-endian uint32 length + payload) and confirm it matches `item_font` / `font` in `theme.txt` verbatim, and check its `CHIX` table covers ASCII characters used in menu entries.
- Normalize `theme.txt` from CRLF to LF (`\r\n` -> `\n`) to avoid trailing-CR parsing quirks in GRUB.

### Blank / Missing ISO Cover Art & Icons
- Ventoy does not auto-assign GRUB icon classes to ISOs. Add a `menu_class` array in `ventoy.json` mapping ISO filename substrings to icon basenames inside `<theme>/icons/`:
  - `key` matching is **case-sensitive** substring matching against the **raw ISO filename** (never `menu_alias`).
  - Array order sets priority (first match wins); place specific keys (e.g. `WIN11`, `archlinux`, `Zorin-OS-18`) above generic fallbacks (`WIN`, `arch`, `Zorin`, `zorin`).
- Built-in Ventoy menu rows look up fixed class PNG names (`vtoydir`, `vtoyiso`, `debug_reboot`, `debug_halt`, `debug_efisetup`, `boot_windows`). Copy matching PNGs to those filenames inside `icons/` — exFAT does not support symlinks.
- When all ISOs live in one subfolder (e.g. `/iso`), set `"control": [{ "VTOY_DEFAULT_SEARCH_ROOT": "/iso" }]` so Ventoy opens directly to the ISO list, and add `menu_alias` entries to replace long ISO filenames with clean titles that fit the theme container.
- Skip the repetitive secondary boot menu (`Normal` / `GRUB2` / `MEMDISK` / `WIMBOOT` / `Checksum` / `Return`) by adding `{ "VTOY_SECONDARY_BOOT_MENU": "0" }` and `{ "VTOY_FILT_DOT_UNDERSCORE_FILE": "1" }` (hides macOS `._*` clutter) to `control`. Enter boots directly into Normal mode; fallback modes remain accessible via hotkeys (`Ctrl+r` GRUB2, `Ctrl+w` WIMBOOT, `Ctrl+d` MEMDISK) or toggled via `F5 Tools -> Temporary Control Settings -> Show secondary boot menu`. Still create matching `801x96` icons for `second_normal`, `second_grub2`, `second_memdisk`, `second_wimboot`, `second_checksum`, and `second_return` so the menu stays themed if opened.

## 3. Fresh Reinstall & Partition Style Choices

When replacing all ISOs anyway, reinstalling Ventoy fresh takes seconds and clears accumulated dirty bits and macOS metadata clutter:
- Back up `/ventoy/` and any user backup folders off the drive first; verify restored user archives by SHA256 after reinstalling.
- Skip pre-formatting the USB in Windows — `Ventoy2Disk` wipes the partition table and formats fresh when running **Install**.
- Partition style: keep **MBR** (default) for a universal rescue kit covering both Legacy BIOS and most UEFI machines; pick **GPT** for modern UEFI-only fleets (Ventoy GPT still embeds Legacy BIOS boot code, but some older BIOSes reject a `0xEE` protective MBR). Keep **Secure Boot Support** enabled.
- When swapping in newer ISO filenames, substring `menu_class` keys keep matching automatically — only exact `menu_alias` paths and version strings baked into custom subtitle PNGs need updating.
- For non-Ventoy companion USB sticks: use **exFAT** for >4 GB media/family drives, **FAT32** for small universal handover drives (read by TVs, printers, and older gear), and **MBR + FAT32 (32 KB clusters)** for homebrewed Nintendo Wii loaders (`/wbfs/` split at 4 GB, `/games/` for GameCube/Nintendont, USB Port 0). Check an existing FAT32 stick's cluster size with `stat -f -c "%s" <mountpoint>` — pass `-s 64` when creating the FAT32 filesystem if it is currently 16 KB instead of 32 KB.
- When converting a raw "superfloppy" USB stick (FAT32 directly on the whole block device with no partition table) or a hybrid Linux Live ISO stick (`lsblk` shows read-only `iso9660` + small `EFI-LIVE`, making Windows report the drive as broken or tiny) to a normal MBR partition (`label: dos`, type `c` or `7`), clear existing signatures (`wipefs -a` and zero the first 4 MB of the serial-verified target block device) before `sfdisk` so cached superfloppy/`iso9660` signatures do not linger on the parent node, then run `partprobe`, `udevadm settle`, and a bounded `[ -b <part> ]` poll loop before formatting; if the new partition node still fails to appear, unplug/replug once and format directly.
- When `df -h` on an old FAT32 drive reports far more used space than `du -sh` (often alongside `FOUND.00x` directories), suspect orphaned lost clusters rather than hidden user data. Mount read-only first (`udisksctl mount -b /dev/sdX1 -o ro --no-user-interaction`), rescue contents, and verify exact parity with `rsync -rn --checksum --delete <src>/ <dst>/` plus total file count/bytes before wiping. Watch for legacy Windows USB shortcut-worm files (`*.lnk` stubs of ~250–512 bytes pointing to `.scr`/`.exe` targets) and stray executables — never execute or open them on Windows; inspect with `find` / `file` read-only. When building a clean shareable `.zip` archive from the rescue folder, exclude `*.lnk`, `BOOTEX.LOG`, empty `FOUND.*` directories, and Office temp lock files (`~$*`), verify with `zipfile.testzip()`, and break down media (audio/video) vs document sizes when the full zip exceeds a requested share limit.
- Hand user-run format operations over as a short script staged in scratch that first verifies `ID_SERIAL_SHORT` via `udevadm info -q property`, unmounts any active mount on that target device (`findmnt -rn -o TARGET` -> `umount`), runs `partprobe` + `udevadm settle --timeout=10` and a bounded `[ -b <part> ]` poll loop before formatting, and finishes with `fsck` + `sync` — this prevents wrong-disk wipes, busy-mount aborts, post-`sfdisk` `No such file or directory` races, and `fish`/terminal soft-wraps splitting flags (e.g. `mkdir -p`). Note that clean reformatting resolves *filesystem* corruption (dirty tables, ghost usage, mount hangs) but not intermittent disconnects from aging controllers or worn contacts — soak-test flaky drives for 5–10 minutes and check `journalctl -k` for resets/disconnects before returning them to loaner rotation.
- USB enumeration `device descriptor read/64, error -71` + `Device not responding to setup address` in `journalctl -k`: test a tighter USB 3.0 port before declaring the controller dead — a cracked top plastic shroud loses contact tension in looser USB 2.0 ports. Reserve port-picky drives for personal desk use rather than shared loaners.
- Cross-OS volume labels shared across FAT32, exFAT, Windows, Linux, TVs, and Wii must be `<=11` characters uppercase (FAT32/exFAT limit). Ventoy ignores partition 1's label, so relabeling an unmounted Ventoy data partition with `exfatlabel` is safe.
- When reformatting an MBR FAT32 partition to exFAT, also set the MBR partition type byte to `0x7` (HPFS/NTFS/exFAT) via `sfdisk --part-type` alongside formatting with `exfatprogs` (`-L <LABEL>`, plus `-F` because `exfatprogs` 1.4.5+ refuses to overwrite existing `vfat` signatures without it) so Windows and TVs do not see exFAT inside a FAT32 slot.
- Before wiping a USB drive, check archives for sensitive files (`.env`, backup `.7z` sizes vs local copies) and verify rescued photo/media transfers by exact file count and total byte count — large `cp -a` copies over USB 2.0 can hit command timeouts mid-transfer, so resume by skipping existing files with matching byte size and re-copying any partial trailing file.
- When moving multi-GB movies/media onto slow USB 2.0 sticks, run the copy in the background so it does not hit foreground timeouts, `sync` before checking exact byte size + SHA256 + `ffprobe` stream health, and only then delete sources. On Linux `ntfs3` mounts with `acl`, deleting originals from Windows user folders (e.g., `Users/Administrator/Downloads`) can still fail with `PermissionError: [Errno 13]` even when mounted `rw` — leave deletion to Windows rather than forcing ACL overrides, and rename sidecar `.srt` subtitles to match the exact video filename stem so smart TVs auto-load them.

## 4. Event-Driven Linux Auto-Repair for Dirty exFAT (No Daemon)

Windows commonly leaves the exFAT dirty bit set when rebooting with a USB still attached (even after a fresh format). Switching to NTFS does **not** solve Linux mount refusals (`ntfs3` rejects dirty NTFS too) and breaks macOS write compatibility. Instead, install a serial-pinned udev rule + helper script so Linux clears the dirty bit automatically before automounting (zero RAM overhead):
- Read exact identifiers with `udevadm info --query=property --name=/dev/sdX1` (`ID_SERIAL_SHORT`, `ID_FS_TYPE`).
- Install `/usr/local/sbin/ventoy-exfat-autofix` (`chmod 0755`):
  ```sh
  #!/bin/sh
  dev="$1"
  [ -b "$dev" ] || exit 0
  /usr/bin/findmnt -rn --source "$dev" >/dev/null 2>&1 && exit 0
  /usr/bin/fsck.exfat -n "$dev" >/dev/null 2>&1 && exit 0
  /usr/bin/logger -t ventoy-autofix "Dirty exFAT detected on $dev; running fsck.exfat -p"
  /usr/bin/fsck.exfat -p "$dev" >/dev/null 2>&1 || true
  ```
  Checking `findmnt` prevents running `fsck` on a mounted device, and probing with `fsck.exfat -n` first avoids unnecessary flash writes when clean.
- Install `/etc/udev/rules.d/99-ventoy-exfat-autofix.rules` and run `udevadm control --reload-rules` (numbered `99-` so `60-persistent-storage.rules` populates `ID_FS_*` first; omit `ID_FS_LABEL` so relabeling the drive never silently disables the rule):
  ```udev
  ACTION=="add", SUBSYSTEM=="block", ENV{DEVTYPE}=="partition", ENV{ID_SERIAL_SHORT}=="<SERIAL>", ENV{ID_FS_TYPE}=="exfat", RUN+="/usr/local/sbin/ventoy-exfat-autofix $env{DEVNAME}"
  ```
- Inspect repairs via `journalctl -t ventoy-autofix`.

## 5. `minegrub-world-sel-theme` Banner Asset Geometry

The theme stacks three `boot_menu` layers declared top-to-bottom (`PLAY BUTTON` overlay -> `Icon and Description` -> `default image and item name` + title text):
- Every `icons/<class>.png` is an `801x96` RGBA PNG with a transparent background right of the icon.
- Left cover art: `x=0..96, y=0..96`, **fully opaque** (`alpha=255`) so it cleanly covers the fallback `item_sw.png` tile underneath.
- Right metadata area (`x=105..801`):
  - `y=0..35` stays transparent for the white title text GRUB renders using `Minecraft30.pf2` (`NAME: 'Minecraft Regular 30'`).
  - Subtitle Line 1 sits at `x=105, y=36..59` and Line 2 at `x=105, y=64..87` in `rgb(128, 128, 128)`, matching `Monocraft22.pf2` (`ASCE=20, DESC=5`, 24 px height).
- To build or update subtitles without installing extra system fonts, parse the PFF2 `CHIX`/`DATA` glyph bitmaps directly from `Monocraft22.pf2` in Python (`>HHhhH` header per glyph: `w, h, xoff, yoff, dwidth`, followed by packed 1-bit rows). Keep original theme icons intact and save customized ISO banners under distinct class names.
- Before writing to the USB, composite a `1920x1080` preview mockup over `background.png` using the assembled 9-slice `selected_item_*.png`, white `Minecraft30.pf2` title text at `left + 111`, banner at `left + 6`, and `L3_item_w.png` overlay on the selected row, and inspect visually for alignment, contrast, and clipping.

## 6. Verification & Safe Removal

1. Run a Python verification script against the mounted USB confirming:
   - Valid JSON syntax in `/ventoy/ventoy.json`.
   - Every referenced theme file, `.pf2` font, `menu_alias` ISO path, `VTOY_DEFAULT_SEARCH_ROOT`, and `icons/<class>.png` exists (exact case).
   - Simulating Ventoy's `key in filename` lookup against real files in `/iso/` produces the intended title and icon class for every ISO.
2. Flush writes and cleanly unmount both partitions:
   ```bash
   sync
   udisksctl unmount -b /dev/sdX2 && udisksctl unmount -b /dev/sdX1
   ```
3. Run `sudo fsck.exfat -a /dev/sdX1` if the dirty bit was flagged, then boot the USB on real hardware to confirm font rendering, icons, and alignment.
