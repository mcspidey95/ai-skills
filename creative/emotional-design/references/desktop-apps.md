# Desktop Apps UX (Tauri, Electron, Qt, GTK & Native)

Load this reference when designing or auditing desktop applications — **Tauri**, **Electron**,
**Qt**, **GTK**, or native macOS/Windows/Linux apps. Desktop users keep apps open for hours,
drive them with a mouse **and** keyboard across wide or tiled monitors, and expect instant
local-app speed. Scale the same three Emotional Design pillars (Visual, Emotional,
Environmental/Spatial) to productive density and precision.

---

## 1. Keyboard-First Speed & Command Palette (`Cmd/Ctrl+K`)

- **Command palette as the universal shortcut hub:** Every non-trivial desktop app should offer
  a fast fuzzy-search palette bound to `Cmd+K` (macOS) / `Ctrl+K` (Windows/Linux), detected at
  runtime. List actions in plain verb-noun form ("Export report as PDF", "Toggle sidebar"),
  grouped by frequency, showing the exact keybinding right-aligned on each row.
- **Core keyboard contract:**
  - `Esc` closes the topmost popover/palette/modal — never destroys unsaved work silently.
  - `Cmd/Ctrl+F` focuses in-view search/filter; `Cmd/Ctrl+,` opens Settings; `Cmd/Ctrl+Z` /
    `Shift+Z` handles undo/redo cleanly across user edits.
  - `Arrow` keys + `Home`/`End`/`PageUp`/`PageDown` navigate lists, trees, and queues;
    `Enter` opens/confirms; `Space` previews or toggles where standard.
  - Standard text editing (`Ctrl/Cmd+A/C/V/X`, word-jump) must never be intercepted outside
    explicit global modes.
- **Show shortcuts honestly:** Display platform-accurate glyph/label strings (`⌘K` vs `Ctrl+K`,
  `⌥` vs `Alt`), never hardcoded macOS symbols on Linux/Windows. Omit shortcut hints on actions
  without real wired bindings.
- **Visible focus rings everywhere:** Keyboard navigation needs unmistakable `2 px` focus rings
  (`>= 3:1` contrast against adjacent surfaces, `:focus-visible` so mouse clicks stay clean).
  Focus must never vanish behind sticky toolbars, scroll containers, or inspector headers
  (WCAG 2.4.11).

---

## 2. Spatial Architecture: Split Panes, Sidebars & Dense Inspectors

Desktop screens earn **productive density** — not stretched mobile cards with huge empty gutters.

- **Canonical 3-zone workbench (use only what the task needs):**
  1. *Navigation / Collection Rail* (`200–260 px`, collapsible) — workspaces, folders, queues.
  2. *Primary Canvas / List* (flexible `min-width: 320–420 px`) — the user's real work.
  3. *Contextual Inspector / Preview* (`280–420 px`, toggleable) — properties, metadata, diffs.
- **Resizable split panes:** Persist user divider widths per window/workspace, clamp sensible
  min/max widths so panes never collapse to invisible slivers, provide a double-click reset on
  the divider, and support keyboard resize when focused (`role="separator"`, `aria-valuenow`).
- **Density discipline:** Keep primary data rows compact yet breathable (`28–36 px` dense table
  rows, `40–48 px` rich list rows), use `tabular-nums` for numbers/timestamps/columns so values
  align vertically, and cap visible toolbar actions at ~5–7 high-frequency items with overflow
  grouped neatly.
- **State preservation:** Switching sections, tabs, or inspector records must preserve scroll
  position, selection, expanded tree nodes, and filter state.
- **Anti-drawer rule:** On wide desktop viewports, prefer an inline expandable section or docked
  inspector pane over a floating modal drawer covering the primary list users are comparing.

---

## 3. Window Sizing, Tiling & Resize States

Desktop windows are not fixed `1440×900` posters — users tile halves, drag narrow side-by-side
panes, unplug external monitors, and maximize across ultrawides.

- **Minimum window size:** Set an explicit sane minimum (commonly `800×560` or `960×600` for
  workbenches; smaller for utilities/mini-players) so controls never clip or overlap.
- **Responsive pane degradation:**
  - `< 1024 px` / narrow half-screen tile: auto-collapse the secondary inspector into a toggle
    drawer or tabbed switch; keep primary actions reachable.
  - Ultrawide (`>= 1920–2560 px`): cap prose line measure (`60–72 ch`) and let canvases/tables/
    split previews expand naturally instead of leaving dead sidebars floating in space.
- **Remember window geometry safely:** Persist size, maximized state, and pane splits — *and*
  validate restored coordinates against currently connected displays so disconnected monitors
  never strand a window off-screen.
- **Title bar & window controls:** Respect OS placement conventions (traffic lights left on
  macOS; min/max/close right on Windows/Linux). If using a custom frameless titlebar, preserve
  native drag region, double-click maximize, snap-layout compatibility (Windows 11), and
  resize handles on all edges.
- **Scrollbars:** Style subtle, theme-matched thin scrollbars (`scrollbar-width: thin` /
  native overlay scrollbars) on dark and light modes — glaring white OS scrollbars ruin dark
  desktop canvases.

---

## 4. Native Menu Bar, Tray & File Drag-Drop

- **Real menu bar (macOS global menu / Win+Linux window menu):** Mirror core actions under
  predictable headings (`File`, `Edit`, `View`, `Window`, `Help`). Keep menus honest — no dead
  template entries (`Services` clutter or broken `Check for Updates`).
- **Context menus (right-click):** Offer the 4–8 actions users expect on the *clicked* item,
  matching keyboard shortcuts and destructive-action separation (divider + danger tone for
  Delete/Remove). Make every context-menu action reachable via keyboard (`Shift+F10` / Menu key)
  or visible toolbar/overflow button so nothing is right-click-only.
- **Native file drag-and-drop:**
  - Accept drops on the whole relevant canvas with a crisp, unmistakable drop-zone highlight
    (accent border + short label naming accepted formats, e.g. "Drop PDF or CSV to import").
  - Always provide a standard native file picker button alongside drag-drop (WCAG 2.5.7).
  - Support dragging files/items *out* or reordering lists with clear insertion lines and live
    keyboard reorder alternatives.
- **System tray / background behavior:** Only live in the tray when the app is a genuine
  background utility. Clearly distinguish *Close window* vs *Quit app* so users know whether
  processes keep running.

---

## 5. High-DPI Scaling, Local Speed & Low-RAM Discipline

- **High-DPI & multi-monitor crispness:** Scale cleanly across `1×`, `1.25×`, `1.5×`, `2×`, and
  mixed-DPI dual-monitor drags. Use SVG/vector icons, device-pixel-ratio-aware canvases, and
  crisp hairline borders (`1px` physical or subpixel-safe `0.5–1px` tokens) so text never blurs.
- **Perceived speed & offline trust:**
  - Launch straight into the last usable workspace in **< 1 s** (no multi-second splash screens
    or marketing loaders).
  - Render local cached data immediately with non-blocking sync indicators when cloud features
    exist; never lock the UI during background indexing or network hiccups.
  - Keep micro-interactions snappy (`80–180 ms` feedback, Doherty `< 400 ms`). Skip scroll-jacking
    and heavy parallax inside productivity panes.
- **Low-RAM & CPU discipline (especially Electron / Tauri / WebView apps):**
  - Virtualize long lists/tables (`> 100–200` rows) and lazy-mount heavy inspectors, diff viewers,
    or embedded editors.
  - Pause timers, animations, and polling when the window is minimized, occluded, or unfocused.
  - Avoid shipping bloated background WebViews, redundant CSS `backdrop-filter: blur()` stacks
    across large scrolling regions, or idle `requestAnimationFrame` loops that spin fans on
    laptops. Prefer Tauri / native toolkits when footprint matters, and keep Electron renderer
    memory measured in dev QA.

---

## 6. Pre-Ship Desktop Check (Compact List)

- [ ] `Cmd/Ctrl+K` palette works, shows platform-accurate shortcuts, and `Esc` unwinds cleanly
- [ ] Full keyboard pass: tab focus ring always visible (`>= 3:1`), list arrow keys work, no traps
- [ ] Tested at minimum window size, half-screen tiled pane, `1440×900`, and `2560px` wide
- [ ] Split-pane resize + collapse state persists; disconnected-monitor coordinates clamped
- [ ] Native file picker + drag-drop highlight both work; destructive actions undoable or guarded
- [ ] Crisp at `1×` and `2×` scaling; light & dark themes verified with `scripts/contrast.mjs`
- [ ] Cold start fast, idle CPU near zero, long lists virtualized, offline mode clearly handled
