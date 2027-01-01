---
name: obsidian
description: "Read, search, create, and maintain an Obsidian second brain."
version: 2.0.0
author: Manish Bhat
derived_from: "Hermes Agent bundled `obsidian` skill (MIT), substantially rewritten into a structured second-brain workflow."
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Obsidian, Second-Brain, Knowledge, People-Wiki, OKF, Templates]
    category: note-taking
    related_skills: [llm-wiki]
---

# Obsidian Second Brain Engine

Structured rules for searching, creating, linking, and maintaining a shared Obsidian vault between you and your AI agent.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file and `references/meeting-intelligence.md`, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{USER_NAME}}`:** What name should the vault use for you (the primary human anchor note, e.g. `Alex`)?
2. **Required — `{{AGENT_NAME}}`:** What do you call your AI agent/assistant (used for its anchor note and domain tag, e.g. `Nova`)?
3. **Required — `{{VAULT_PATH}}`:** What is the absolute path to your Obsidian vault folder (e.g. `/home/you/Documents/MyVault`)?
4. **Required — `{{HUB_WORK_LABEL}}`:** What work/company/school areas live under your Work hub (e.g. `Employer, Freelance, Research`)?
5. **Optional — `{{OFFLOAD_TOOL}}`:** If you offload huge corpora (100+ page PDFs, large repos) to a separate CLI or cloud tool, which one? (Leave blank to keep everything local.)
6. **Optional — `{{SECONDARY_HOST_CMD}}`:** Do you run a second machine (e.g. `ssh workstation`) to cross-check sync conflicts or services? (Leave blank for single-machine setups.)
7. **Optional — `{{MEETING_RECORDER_CMD}}`:** Do you have an automated meeting-recording CLI/service for `references/meeting-intelligence.md` (e.g. `meet-capture listen`)? (Leave blank if taking manual notes only.)
8. **Optional — `{{SCRATCHPAD_NOTE}}`:** What is the filename of your personal free-form scratchpad note that the agent must treat as read-only (default `Scratchpad.md`)?

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md` or `references/meeting-intelligence.md`, then remove this entire section.

---

Use this skill whenever interacting with, searching, creating, or modifying notes in the Obsidian second brain (`{{VAULT_PATH}}`).

This is not a generic scratchpad — it is a persistent, interlinked knowledge graph shared between `{{USER_NAME}}` (Human) and `{{AGENT_NAME}}` (AI).

---

## Foundational Laws of Vault Operation

### Law 1: Search Before Spawn (Deduplication First)
- **Never** blindly create a new note without searching first.
- Always run content and filename searches across `{{VAULT_PATH}}` before creating anything.
- For `People/` lookups, also list `People/` or check common spelling/transliteration variants (e.g. `t`/`th`, `i`/`ee`, `v`/`w`) — an exact-string match misses dossiers saved under alternate spellings and creates duplicates. Similarly, when a voice-dictated title misses on exact-string search, list the likely domain folder or search generic domain keywords instead of trusting the raw spelling.
- If a related note, entity, or person exists, **enrich and update the existing file** instead of spawning duplicates, fragments, or parallel stubs.

### Law 2: Semantic Domain Clustering & Agent Isolation
- Every note links to its appropriate domain hub (`[[Work]]`, `[[Projects]]`, `[[Personal]]`, `[[Research]]`, or `[[People]]`).
- **Agent Isolation Rule:** `[[{{AGENT_NAME}}]]` must **only** be linked to notes that explicitly discuss the agent, its architecture, logs, or handoffs. Never inject `[[{{AGENT_NAME}}]]` into general research, knowledge, or project notes.
- **Zero Orphan Nodes:** Every note must have at least 1–2 relevant inbound/outbound `[[wikilinks]]`.

### Law 3: Mandatory Frontmatter
Every note (except intentionally headerless mobile files like `{{SCRATCHPAD_NOTE}}`) begins with structured YAML frontmatter:
```yaml
---
title: "Document or Entity Title"
created: YYYY-MM-DD
updated: YYYY-MM-DD
category: Work | Personal | Research | People | Agent | Meta
status: active | backlog | reference | completed | archived
anchors:
  social: ["[[People/Name]]"]
  temporal: "YYYY-MM"
  intent: "Core objective or why this note exists"
tags: [tag1, tag2]
connections: ["[[Related-Note-1]]", "[[Related-Note-2]]"]
---
```

### Law 4: Research Cross-Linking & Master Docket Mandate
- Never leave a research note in a silo.
- Whenever spawning `Research/<Title>.md`:
  1. Register it immediately in `Research.md` with its core technology, problem solved, and ecosystem bridges.
  2. Update `connections: [...]` in both `Research.md` frontmatter and related sister dossiers.
- Every research note defines:
  1. **Core Thesis & Tech Specs:** What the technology is and how it works.
  2. **Integration Bridge:** Which project (`[[Work]]` / `[[Projects/XYZ]]`) or personal goal (`[[Personal]]`) it improves.
  3. **Local Readiness:** Compute/hardware needs, air-gapped/local feasibility, and integration path.

### Law 5: Continuous People Wiki Reflex
Whenever `{{USER_NAME}}` mentions *any* person (family, friends, colleagues, contractors, acquaintances) in conversation, chat logs, or meeting transcripts:
- Check immediately whether `People/<Name>.md` exists; create it if missing.
- Silently enrich their dossier with durable facts:
  - **Identity:** Full name, nicknames, age, birthday, location, contact handles.
  - **Relationship:** Tier (Family, Close Friend, Colleague, Network) and current dynamic.
  - **Personal Intel:** Habits, preferences, likes/dislikes, communication style.
  - **Behavioral Insights:** Subtle cues, friction points, what matters to them.
  - **Mutual History:** Shared milestones and key conversations.
  - **Reciprocal Obligations:** Pending tasks, favors, upcoming events/gifts.

### Law 6: Primary User Profile (`People/{{USER_NAME}}.md` or `{{USER_NAME}}.md`)
Whenever `{{USER_NAME}}` shares durable opinions, habits, principles, life decisions, or engineering taste, update their anchor profile so the agent can accurately reflect their preferences, calibrate relational advice, and anticipate recurring needs.

[MISSING: Optional user-specific communication preferences or privacy boundaries — delete if covered by your main memory file.]

### Law 7: Clean Hierarchical Graph Topology
- Do **not** direct-link dozens of micro-entities to top-level hubs.
- Use domain MOCs (Maps of Content):
  - Projects link to `[[Projects]]`, which links up to `[[Work]]`.
  - Individual people link to `[[People]]`, which links up to `[[{{USER_NAME}}]]`.

### Law 8: Personal Scratchpad Isolation (`[[{{SCRATCHPAD_NOTE}}]]`)
- `[[{{SCRATCHPAD_NOTE}}]]` is `{{USER_NAME}}`'s free-form personal dump.
- The agent is **strictly read-only** on `[[{{SCRATCHPAD_NOTE}}]]` unless explicitly commanded to organize or clear it.
- **Optional live meeting exception:** If you use an inline tag (e.g. `gmeet:`) during calls, the post-meeting pipeline may extract and clear *only* that tagged block while leaving everything else untouched.
- **When directed to triage & clear:**
  1. Route every item to its destination (`Projects/`, `Life/`, `People/`, `Inbox/Tasks.md`) before deleting anything.
  2. Put human-only work actions under a dedicated personal action section in `Inbox/Tasks.md` and cross-link the relevant person/project.
  3. Keep `[[{{SCRATCHPAD_NOTE}}]]` minimal (no YAML frontmatter or banners) so it opens straight to notes on mobile.
  4. Run your vault health script after clearing to verify zero broken links or orphans.

### Law 9: Automated Vault Health Audit & Self-Healing
- Keep a lightweight audit script (e.g. `~/.hermes/scripts/vault_sentinel.py`) scheduled to check broken links, orphan notes, missing frontmatter, and sync conflict files (`*.sync-conflict-*`).
- Write to **one** rolling health report (`Logs/Vault-Sentinel.md`) instead of dated files.
- Exempt intentionally headerless notes (`{{SCRATCHPAD_NOTE}}`) in both auto-healing and reporting.
- Note: Syncthing conflict files stay local to the node where they occurred — check both local and `{{SECONDARY_HOST_CMD}}` (if configured) when resolving conflicts.

### Law 10: Domain Tagging & Graph View Colors
Include a consistent primary domain tag in YAML frontmatter `tags: [...]`:
- **Work & Projects (Blue):** `tags: [work, project/work, ...]`
- **People (Yellow):** `tags: [people, ...]`
- **Research & Concepts (Green):** `tags: [research, ...]`
- **Personal (Red):** `tags: [personal, project/personal, ...]`
- **Agent / System (Purple):** `tags: [agent, project/agent, ...]`

In `.obsidian/graph.json`, configure `colorGroups` combining `path:<Folder> OR tag:<tag>` (24-bit decimal RGB: `(r << 16) + (g << 8) + b`) and set `"hideUnresolved": true` so attachment links do not render as ghost nodes. Reload the Graph tab after editing `.obsidian/graph.json`.

### Law 11: Markdown Table Pipe Escaping (`\|`)
Inside Markdown tables, **always** escape wikilink alias pipes:
- Correct: `| [[Projects/Example\|Example]] | ... |`
- Broken: `| [[Projects/Example|Example]] | ... |`

### Law 12: Zero Daily Clutter Documents
Do **not** spawn dated `YYYY-MM-DD.md` files for recurring automated jobs. Maintain one rolling file per routine (e.g. `Logs/Vault-Sentinel.md`).

### Law 13: Active Knowledge Mutation & Meeting Grounding
- Never leave meeting summaries stranded in `Logs/Meetings/`.
- Propagate architecture changes, roadmap shifts, task assignments, and personal reflections directly into `Projects/`, `People/`, or `{{USER_NAME}}.md`.
- End every mutated line with a clickable citation: `*(Source: [[Logs/Meetings/YYYY-MM-DD-slug|YYYY-MM-DD — Meeting Title]])*`.
- Append a timestamped touchpoint under `## Recent Meeting Touchpoints` in touched dossiers.
- See `references/meeting-intelligence.md` for capture and extraction rules.

### Law 14: Fast Local Search & Graph Traversal
- Use ripgrep / `search_files(path="{{VAULT_PATH}}", pattern="...", target="content")` for millisecond exact retrieval without running background vector DBs.
- Follow `[[wikilinks]]` and domain MOCs 1–2 hops for deterministic context assembly.
- For massive external corpora (100+ page PDFs, huge codebases), offload via `{{OFFLOAD_TOOL}}` (if configured) instead of cluttering the vault.

### Law 15: Interactive Trackers & Checklists
- Put media queues, game backlogs, and multi-week goals under `Gaming/` or `Life/`, linked to `[[Personal]]`, using `- [ ]` checkboxes.
- For long projects or live-service games with a deadline, build a linear phase-by-phase checklist from the current checkpoint with explicit skip/stop caps.
- When explaining domain-specific mechanics (e.g. combat rotations, character kits, or team synergies) in chat or cheat sheets, translate jargon into plain-English effects, pairings, and on-screen visual cues (trigger, what to watch for, effect).
- When recording progress in an interactive checklist, update frontmatter `updated:`, the top summary / quick-reference card, `Done So Far`, and the active phase header alongside ticked `[x]` boxes so top-level summaries never stay stale.

### Law 16: End-of-Task Write-Back Mandate
- Durable facts, decisions, infra changes, and preferences belong in the vault, not stranded in chat history.
- Before finishing meaningful work, search `{{VAULT_PATH}}` for the governing project/system/person note and update it in place.
- When host topology, services, or workflows change, update your components inventory note and append a concise line to `Logs/Timeline.md`.

---

## Vault Topology

```
<Vault Root>/
├── {{USER_NAME}}.md            # Primary human anchor [Red]
├── {{AGENT_NAME}}.md           # AI partner anchor [Purple]
├── Work.md                     # Work hub ({{HUB_WORK_LABEL}}) [Blue]
├── Projects.md                 # Master projects MOC [Blue]
├── Personal.md                 # Personal hub [Red]
├── Research.md                 # Research hub [Green]
├── People.md                   # People directory MOC [Yellow]
├── People/                     # Individual dossiers [Yellow]
├── Projects/                   # Technical project specs [Blue]
├── Knowledge/                  # Deep systems & reference notes [Green]
├── Life/                       # Assets, home, banking, admin [Red]
├── Gaming/                     # Backlog, profiles, guides [Red]
├── Travel/                     # Itineraries [Red]
├── Handoff/                    # Human <-> agent bridge [Purple]
├── Public/                     # Shareable, non-sensitive docs
└── Logs/                       # Sentinel, ledger, timeline, meetings [Purple]
```

[MISSING: Adjust folder names above if your existing vault uses a different hierarchy.]

---

## Operational Workflow

- **Search first:** `search_files(path="{{VAULT_PATH}}", pattern="...", target="content|files")`.
- **Read:** `read_file` with absolute path.
- **Patch:** Use surgical edits for updating existing notes and dossiers. For interactive checklists ticked between turns, re-read the live file right before rewriting/reorganizing and preserve every `[x]` verbatim; if a patch reports a fuzzy match, inspect the unified diff to confirm no user-checked items reverted to `[ ]`.
- **Create:** Only after verifying no duplicate exists, with complete YAML frontmatter.
- **Verify status claims against live state:** Cross-check roadmap checkboxes against actual running services/crons/config (and `{{SECONDARY_HOST_CMD}}` if multi-node) before reporting capabilities as live.
- **Daily Task & Pending-List Reconciliation:** Never rely on `Inbox/Tasks.md` alone when asked what is pending. When asked for items from a hand-off session, check split-session handoffs (`Handoff/Session-*.md`) alongside main handoff notes and follow cross-references into `{{SCRATCHPAD_NOTE}}` read-only per Law 8. Cross-check in parallel: (1) recent session DB logs (last 24–48h, including oneshot/mobile sessions) to separate already-shipped work from open items; (2) `{{SCRATCHPAD_NOTE}}` read-only (honoring partial range requests); (3) active cron jobs and governing domain notes for due-month deadlines or conflicting reminders; (4) live messaging over a 2–3 day window for tagged files or unanswered asks; and (5) `git status -sb` before listing pending pushes as open.
- **Separate attachments from `.md` edges:** In vault audit scripts, index non-markdown attachments (`.opus`, `.png`, `.pdf`) separately so valid embeds are not flagged as broken links.
- **Archive instead of deleting retired docs:** Move deprecated notes to `Archive/` with a `> [!warning] DECOMMISSIONED YYYY-MM-DD — <reason>. Kept for history only.` banner, then update live references across hubs and tables (leave historical logs untouched).
- **Audience-split docs (`Public/` vs `Projects/`):** Keep jargon-free shareable overviews in `Public/` with bidirectional links to deep specs in `Projects/`.
- **Push long docs to screen:** When asked for full details on an existing note, summarize highlights in chat and open the note on the user's active screen instead of dumping a wall of text.
- **Save resumable session anchors (optional):** In project notes where work pauses mid-flight, read `$HERMES_SESSION_ID` and fetch the title from `~/.hermes/state.db` (`SELECT id, title FROM sessions WHERE id='<id>';` — `sessions` has neither `created_at` nor `last_active_at` columns), then add a resume block listing both `hermes --resume <id>` (CLI) and `/resume <id>` (TUI) plus a short "Where we left off" line marking gate-blocked or unapproved actions as pending.
