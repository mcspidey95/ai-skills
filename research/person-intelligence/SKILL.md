---
name: person-intelligence
description: "Use when deep-analyzing a person or routing chat skills."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [People, Analysis, Profiling, Stylometry, Relationships, Safety, Mimicry, Router]
    category: research
    related_skills: [chat-profiler, relational-intent-decoder, chat-safety-forensics, persona-mimic, communication-coach, social-wingman, tactical-negotiator, obsidian]
---

# Person Intelligence (Master Router & Full-Dossier Orchestrator)

Single entry point for analyzing people, decoding conversations, checking safety/manipulation, mimicking voices, and coaching replies. Routes narrow asks to one child skill to stay lean, and chains all core skills together whenever a full deep analysis is requested.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{VAULT_PATH}}`:** What is the absolute path to your Obsidian vault or notes directory containing `People/` dossiers (e.g. `/home/you/Documents/MyVault`)?
2. **Optional — `{{USER_PROFILE_NOTE}}`:** What is the filename or path (relative to your vault) of your own anchor profile note for syncing durable self-mirror insights (e.g. `Alex.md` or `People/Alex.md`)? (If not using a self-profile note, replace references with "your own profile note".)

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md`, then remove this entire section.

---

## When to Use
- When asked to "deep analyze <person>" or build a full dossier on someone from chat logs.
- When asked to profile texting style, decode subtext/intent, run a safety/scam/manipulation check, mimic someone's voice, coach a draft message, advise on dating/pacing, or negotiate a boundary.

## Command Trigger Map

| User Phrase / Intent | Mode | Load & Run |
| :--- | :--- | :--- |
| **"deep analyze <person>"** / **"full dossier <person>"** / **"perform person intelligence on <person>"** / "full deep analysis" | Full Dossier | `chat-profiler` + `relational-intent-decoder` + `chat-safety-forensics` + `persona-mimic` + Self-Mirror Coaching (see workflow below) |
| **"profile <person>"** / "how do they text" | Style Profile | `chat-profiler` only |
| **"decode <person>"** / "what did they mean" / "are they mad" | Subtext & Intent | `relational-intent-decoder` only |
| **"safety check <person>"** / "scam check" / "is this them" | Safety & Forensics | `chat-safety-forensics` only |
| **"reply as <person>"** / "mimic <person>" / "sound like <person>" | Voice Emulation | `persona-mimic` only |
| **"coach my draft"** / "fix this text" / "am I over-explaining" | Outgoing Polish | `communication-coach` only |
| **"wingman <person>"** / "flirting" / "how should I pace this" | Dating & Pacing | `social-wingman` only |
| **"negotiate <person>"** / "set a boundary" / "push back" | Negotiation | `tactical-negotiator` only |

**Rule:** Never load all 4 core skills for a narrow single-mode question. Only chain them in **Full Dossier** mode.

## Full Dossier Mode ("deep analyze <person>")

When triggered, execute **all** steps in order so no section is silently skipped:

1. **Archive & Compute Hard Metrics First (Deterministic):**
   - Load the full available chat archive (do not sample only recent lines when the full log exists).
   - Compute exact counts in Python (never eyeball math in prose): message counts, word counts, mean/median words/msg, word & message effort ratios, GIF/sticker/media counts, session count (>4h gap), initiator/closer balance, median/p25/p75 reply latency, burstiness (msgs/turn, multi-msg %), question rates, and peak active hours.
   - **Strip URL-only GIF/link messages from text word counts and lowercase % calculations** (counting GIF/media host URLs such as Tenor or Klipy links as prose inflates word counts and skews casing ratios; track GIFs/media separately).
   - Compute per-day mean word length / lowercase % across active days to check stylometric consistency (detects sudden register ruptures or impersonation even in short archives).
2. **Load All 4 Core Skills:**
   - Call `skill_view` for `chat-profiler`, `relational-intent-decoder`, `chat-safety-forensics`, and `persona-mimic`.
3. **Run the 7-Section Full Dossier Output:**
   1. **Profile & Verified Facts** — strictly grounded in the archive + existing `{{VAULT_PATH}}/People/<Name>.md` dossier (mark guesses vs verified facts).
   2. **Quantitative Metrics** — table/bullets from Step 1.
   3. **Longitudinal Evolution (Eras)** — multi-era timeline if history spans months/years. If the archive is short (e.g., days or <150 messages), explicitly mark **"Insufficient history for multi-era evolution — uncalibrated"** instead of fabricating arcs.
   4. **5-Layer Forensic Idiolect** (`chat-profiler`) — full prose breakdown **plus** the compact `persona_fingerprint` YAML block.
   5. **Relational Dynamic & Mutual Perception** (`relational-intent-decoder`) — warmth vs ironic banter, reciprocity, boundaries, unstated agendas, honest reality check, and explicit missing-data gaps (e.g., conflict register uncalibrated).
   6. **Safety, Manipulation & Vulnerability Audit** (`chat-safety-forensics`) — dark patterns/gaslighting/DARVO scan, impersonation consistency, burnout/distress cues, and explicit Threat/Risk Rating (`Benign` / `Caution` / `High Risk`).
   7. **Self-Mirror Coaching & Few-Shot Persona Mimic** — (a) how the user's own voice shifts with this person, communication blind spots, and 2–3 concrete coaching adjustments (sync durable self-insights to `{{USER_PROFILE_NOTE}}` when warranted), and (b) compact system prompt snippet + 3 few-shot dialogue examples (`persona-mimic`).
4. **Two-Pass Generation for Large Archives:**
   - For archives >1,000 messages or multi-month logs, split drafting into two passes (Pass 1: Sections 1–5; Pass 2: Sections 6–7) so nothing gets truncated or shallow.
5. **Persist to Obsidian:**
   - Search `{{VAULT_PATH}}/People/` first (including spelling variants) and enrich/update `{{VAULT_PATH}}/People/<Name>.md` cleanly. Keep raw archive paths referenced at the bottom.
   - When syncing durable self-insights into `{{USER_PROFILE_NOTE}}`, place them under a matching `### 💬 Relational Mirror: Texting with <Name>` section.

## Guardrails
- Never fabricate longitudinal eras, conflict profiles, or romantic certainty from short or playful-only threads.
- Keep zero-sugarcoating honesty on both sides (highlight the user's own eagerness/fixer patterns alongside the other person's signals).
- Check the chat archive and the user's own profile note before recommending platform/app swaps in coaching — never nudge the user to reinstall an app they intentionally deleted when voice calls or in-app steps work cleanly.
- Surface acute safety/impersonation/distress findings immediately at the top of the reply even before the full dossier.
