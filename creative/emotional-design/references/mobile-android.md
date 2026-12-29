# Mobile & Android UX (Material 3, Compose, Flutter, React Native)

Load this reference when designing or auditing mobile apps — especially Android / Material 3
in **Jetpack Compose (Kotlin)**, **Flutter**, or **React Native**. The three Emotional Design
pillars (Visual, Emotional, Environmental/Spatial) still govern every screen; this file adapts
ergonomics, system chrome, and interaction rules to handheld, one-handed touch devices.

---

## 1. Ergonomics & Thumb-Zone Architecture

- **Primary actions live in the bottom third.** Most people hold phones one-handed in portrait.
  Place primary CTAs, navigation destinations, search triggers, and quick-capture controls
  within easy thumb sweep (lower 35–40% of the viewport).
- **Keep the top third for orientation & low-frequency actions:** screen title, Back/Close,
  profile/settings overflow, and read-only status summaries.
- **Avoid top-left-only critical actions** on tall screens (`>= 6.3"`). Pair top navigation with
  a bottom bar, floating action button (FAB), or swipe/sheet affordance when frequency is high.
- **Touch targets: 48×48 dp minimum** (`>= 48×48 pt` on iOS; Android Material 3 standard).
  - *Contrast vs web:* WCAG 2.5.8 requires `24×24 px` minimum on web (`SKILL.md` /
    `human-ux.md`), which is far too small for moving thumbs. Enforce **48×48 dp** interactive
    bounds on mobile even when the visible icon glyph is `20–24 dp` (add padding/hit slop, and
    at least `8 dp` gap between adjacent targets).
- **One-handed reach for sheets & filters:** Prefer modal bottom sheets (`ModalBottomSheet` /
  `BottomSheet`) with drag handles and clear dismiss affordances over centered desktop-style
  dialogs for filters, sort menus, pickers, and contextual actions.

---

## 2. Navigation Patterns (Material 3)

| App shape | Primary navigation | Rule |
|---|---|---|
| 3–5 top-level destinations | **Navigation Bar** (bottom) | Keep labels short (1 word), active pill indicator + icon state, hide only in focused full-screen tasks (camera, video, checkout). |
| Tablets / foldables / landscape (`>= 600 dp` width) | **Navigation Rail** or permanent **Drawer** | Adapt cleanly at Material window size classes (`Compact` < 600 dp, `Medium` 600–839 dp, `Expanded` >= 840 dp). Never stretch a phone list edge-to-edge on a tablet. |
| Contextual creation / single primary verb | **FAB** or **Extended FAB** | At most one FAB per screen; collapse extended FAB on scroll down, never obscure the last list row (add bottom content padding >= FAB height + 24 dp). |
| Secondary detail / filters | **Modal Bottom Sheet** or pushed detail screen | Cap nesting at **2 levels** (sheet → full screen is acceptable; sheet → sheet → dialog is a failure). |

- **Preserve state across bottom-tab switches:** switching tabs must keep scroll position,
  search query, and in-progress form state instead of resetting to top.
- **Tapping the active tab:** scroll back to top or pop that tab's nested stack to its root.

---

## 3. Edge-to-Edge System Bars & Inset Handling

Modern Android (API 35+ enforces edge-to-edge by default) expects content to draw behind
translucent status and gesture navigation bars — with *insets* pushing interactive chrome clear.

- **Status bar & nav bar:** Enable edge-to-edge (`enableEdgeToEdge()` in Compose/Android,
  `SystemUiMode.edgeToEdge` in Flutter, `react-native-safe-area-context` in RN). Match icon
  light/dark contrast to the surface behind each bar automatically across light/dark themes.
- **Never hardcode pixel padding for bars or notches.** Consume platform insets:
  - *Jetpack Compose:* `WindowInsets.safeDrawing`, `statusBars`, `navigationBars`, `displayCutout`,
    and `Modifier.imePadding()` / `consumeWindowInsets`.
  - *Flutter:* `SafeArea`, `MediaQuery.viewPaddingOf(context)`, `MediaQuery.viewInsetsOf(context)`.
  - *React Native:* `useSafeAreaInsets()` + `KeyboardAvoidingView` / `react-native-keyboard-controller`.
- **Keyboard / IME discipline:**
  - Scrolling forms must resize/pad above the soft keyboard so the focused field **and** the
    primary submit button remain visible without manual scrolling.
  - Set semantic keyboard types (`email`, `number`, `phone`, `url`, `search`) and explicit
    `imeAction` (`Next`, `Done`, `Search`, `Send`) so users advance smoothly through fields.
  - Tap-outside or downward fling on scrollable areas should dismiss the keyboard cleanly.
  - Avoid jumping/flickering bottom bars when the IME opens; hide docked bottom nav while
    typing inside focused text forms when it steals vertical space.

---

## 4. Predictive Back, Gestures & Haptics

- **Support Predictive Back (Android 14+):** opt into system back previews and avoid hijacking
  the back gesture with unconditional `onBackPressed` overrides. Back must animate smoothly to
  the previous screen, collapse a bottom sheet before leaving the route, or confirm **only**
  when unsaved destructive work would be lost.
- **Gesture conflicts:** Keep custom horizontal swipes (carousels, swipe-to-archive) clear of
  the ~`24–32 dp` left/right system back-gesture exclusion strips. Always pair swipe actions
  with an accessible button or overflow menu alternative (WCAG 2.5.7).
- **Haptics (subtle, earned, semantic):**
  - Use system haptic constants (`HapticFeedbackType.TextHandleMove`, `LongPress`, `Confirm`,
    `Reject` / `UIImpactFeedbackStyle` light/medium) — never continuous buzzes or loud motors.
  - Tie haptics to meaningful state boundaries: snapping a picker tick, completing a task,
    toggling a key switch, long-press drag start, or warning on validation failure.
  - Respect system haptics/vibration off settings automatically.

---

## 5. Material 3 Color, Dynamic Color & Typography

- **Dynamic color (Material You) with brand guardrails:** Support wallpaper-derived dynamic
  color on Android 12+ where the brand allows it — *and* ship a strong, WCAG-verified static
  fallback palette (`primary`, `onPrimary`, `surface`, `surfaceContainer*`, `outlineVariant`,
  `error`, `onError`) so brand identity stays recognizable on older OS versions or when dynamic
  color is disabled.
- **Surface tonal hierarchy over heavy drop shadows:** Separate cards, sheets, and bars via
  subtle tonal steps (`surfaceContainerLowest` → `surfaceContainerHighest`) rather than thick
  borders or heavy blurs that hurt scroll performance on mid-range GPUs.
- **Contrast verification:** Check every foreground/background pair with
  `node $SKILL/scripts/contrast.mjs "<fg>:<bg>[:body|large|ui]"` (body `>= 4.5:1`, large text
  and UI/focus/icons `>= 3:1`) across **both light and dark themes** and high-contrast modes.
- **Type & font scaling:** Respect system font-scale settings (`sp` in Compose/Android,
  `TextScaler` in Flutter, `allowFontScaling` in RN). Test key screens at **1.3× and 2.0× font
  scale** — buttons, chips, and bottom-nav labels must wrap gracefully or scroll rather than
  clipping off-screen. Minimum UI metadata floor: `11–12 sp` (prefer `12 sp+` for readable copy).

---

## 6. Accessibility (TalkBack & Platform Semantics)

- **Every icon-only button needs a content description** (`contentDescription` in Compose,
  `tooltip`/`Semantics(label: ...)` in Flutter, `accessibilityLabel` in RN). Purely decorative
  icons/illustrations get `null` / excluded semantics so TalkBack stays quiet.
- **Group related list-row data into one merged focus node** (e.g., title + subtitle + status +
  timestamp announced as one sentence instead of 4 separate swipes), with clear action labels
  ("Archive invoice", not "Click").
- **State announcements:** Expose toggles, selected chips, tabs, and progress bars with native
  roles/state (`Role.Switch`, `selected`, `stateDescription`, live regions for toast/error
  updates). Never communicate status by color alone — pair with icon + text.
- **Reduced motion:** Honor `ANIMATOR_DURATION_SCALE == 0` / system remove-animations toggle
  (Compose, Flutter `MediaQuery.disableAnimations`, RN `AccessibilityInfo.isReduceMotionEnabled`).
  Keep state changes crisp and instant when motion is reduced.

---

## 7. Offline, Loading & Optimistic States

Mobile networks drop in elevators, subways, and rural areas. Design for degraded connectivity
as a first-class state, not an afterthought.

- **Offline-first feedback:** Show a calm, non-blocking inline banner ("Offline — showing saved
  items from 10:42 AM") and queue safe mutations (drafts, bookmarks, reactions) rather than
  blanking the screen or trapping users behind retry modals.
- **Loading skeletons matching real layout geometry:** Avoid full-screen spinners on returning
  screens. Render cached content immediately, then refresh quietly in place (stale-while-
  revalidate). Use pull-to-refresh only on browsable feeds/lists, never on form entry screens.
- **Optimistic updates with honest rollback:** Flip likes, checkboxes, and status toggles
  immediately (< 100 ms), then reconcile with the server; if the request fails, revert cleanly,
  show a snackbar with `Retry`, and preserve any user text input.
- **Zero-lost-work & empty states:** Auto-save long drafts locally; design empty screens with
  plain status + one sentence explaining why + one primary thumb-reachable action.

---

## 8. Pre-Ship Mobile Check (Compact List)

- [ ] Tested on a `360×800 dp` narrow phone **and** a `>= 600 dp` tablet/foldable breakpoint
- [ ] All interactive targets `>= 48×48 dp` with `>= 8 dp` spacing
- [ ] Edge-to-edge bars + IME/keyboard insets tested on every form screen (submit button visible)
- [ ] Predictive back unwinds sheet → stack → exit cleanly; swipe actions have tap alternatives
- [ ] TalkBack traversal order checked; zero unlabeled icons; font scale `1.5×–2.0×` doesn't clip
- [ ] Light + dark themes pass contrast (`contrast.mjs`)
- [ ] Offline banner, loading skeleton, error retry, and empty state visually verified
- [ ] Smooth `60/90/120 fps` list scrolling in release build (no jank from blur/shadow stacking)
