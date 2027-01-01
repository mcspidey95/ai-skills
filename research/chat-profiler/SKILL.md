---
name: chat-profiler
description: "Use when profiling chat logs to extract texting habits."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Profiling, Chat, Stylometry, Habits, Idiolect, Obsidian, People]
    category: research
    related_skills: [persona-mimic, relational-intent-decoder, chat-safety-forensics, obsidian]
---

# Chat Profiler

Ingests conversation histories (WhatsApp, Discord, Slack, iMessage) to deconstruct an individual's 5-layer linguistic idiolect, identify behavioral patterns, and compile structured YAML fingerprints linked directly to their dossier in Obsidian `People/`.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{VAULT_PATH}}`:** What is the absolute path to your Obsidian vault or notes directory containing `People/` dossiers (e.g. `/home/you/Documents/MyVault`)?
2. **Optional — `{{USER_PROFILE_NOTE}}`:** What is the filename or path (relative to your vault) of your own anchor profile note for mirroring self-insights in Full Deep Analysis mode (e.g. `Alex.md`)? (If not using one, replace with "your own anchor note".)

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md`, then remove this entire section.

---

## When to Use

- When given chat logs or message excerpts to analyze how someone communicates.
- When extracting someone's recurring phrases, casing rules, emoji grammar, and response latencies.
- When compiling a machine-readable profile for downstream voice mimicry.
- When evaluating whether a chat log has sufficient data to profile an individual accurately.

## Procedure

① **Ingest & Clean Log Data**:
   - Parse timestamps, senders, and message bodies.
   - Filter out system notices ("Messages and calls are end-to-end encrypted", "User joined the server").
   - Exclude URL-only GIF/media messages before computing word counts, mean/median words/msg, and casing percentages (raw URLs skew prose metrics; count GIF/media links separately).
   - Segment into 1-on-1 vs group chat contexts.

② **Deconstruct the 5-Layer Idiolect**:
   - **Layer 1: Orthography & Surface Mechanics**:
     - Casing rules: All-lowercase default vs selective caps for shouting vs auto-capitalized standard.
     - Punctuation syntax: Trailing periods dropped vs hard full stops (`Fine.`, `Sure.`) vs double periods (`..`) vs standard ellipsis (`...`).
     - Emoji & reaction-media profile: Extract their top 10–15 unique emojis and record placement (standalone, inline, trailing); also count GIF/sticker/meme-link usage alongside typed laughter tokens (`haha`, `lmao`) — GIF-heavy communicators often express humor and warmth via media rather than text, so text-only counts under-report laughter and effort.
     - Phonetic elongations: Word stretching (`soooo`, `noooo`, `heyyyy`) and common shortcuts (`rn`, `tbh`, `idk`, `wbu`, `fr`).
   - **Layer 2: Lexicon & Phrasal Inventory**:
     - Top discourse markers: Openers (`bro`, `wait`, `honestly`), connectors (`lowkey`, `basically`), closers (`lmao`, `idk tho`).
     - Dialect & code-switching: Regional idioms and multilingual particles (e.g., Hinglish, Spanglish, or local slang particles).
   - **Layer 3: Syntactic Rhythms**:
     - Burstiness: Burst talker (3–6 short 2-to-5-word messages sent within seconds) vs monolithic talker (single block).
     - Mean words per message.
   - **Layer 4: Cognitive & Situational Rules (Problem-Solving & Collaboration)**:
     - *Friction & Error-Correction*: How they handle mistakes or missed instructions (calm factual pivot vs emotional defensiveness vs sarcasm).
     - *Collaborative Ideation (The Architect Loop)*: How they build on ideas ("Yes, and..." expansion vs passive rubber-stamping vs obstruction).
     - *Praise & Relational Warmth*: Spontaneous partner validation vs formal corporate thanks vs zero recognition.
     - *Standard Triggers*: Map reactions across joy/hype, direct requests, and teasing/banter.
     - *Interlocutor Context*: Note whether the source is human-to-human or human-to-AI to avoid command-syntax skew.
   - **Layer 5: Temporal & Multimodal Cadence**:
     - Median response velocity (active hours vs off-hours), double-texting thresholds, circadian activity peaks.
     - Multimodal voice-note metrics (if audio files present): average duration curve, speaking rate (WPM > 180 indicates stress/rush), and hesitation pause ratio (>1.5s pauses before answering specific questions indicate high cognitive load).

③ **Data Sufficiency Check & Missing Data Prompts**:
   - If fewer than 50 messages or insufficient situational variety are present:
     - Flag missing dimensions explicitly (e.g. *"Log lacks conflict or serious discussions; stress register uncalibrated"*).
     - Prompt user: *"To profile their reaction under conflict or work requests, please provide 5–10 sample exchanges where they had to discuss a problem or deadline."*

④ **Compile & Store to Obsidian**:
   - Write or update the target's dossier in `{{VAULT_PATH}}/People/<Name>.md`.
   - Append or update the `persona_fingerprint` YAML block under a dedicated `## 🔬 Stylometric & Communication Profile` section.

## Full Deep Analysis Mode ("deep analyze" / "full dossier")

When asked for a full, deep, or comprehensive analysis of a person (rather than a quick habit check), do **not** stop at `chat-profiler` alone. Chain all four companion skills so no section is silently dropped:

1. **Profile & Quantitative Metrics (`chat-profiler`):** Verified facts, message/word volume, response latency medians, burstiness, session initiators/closers, and both prose + YAML 5-layer idiolect.
2. **Relational Dynamics (`relational-intent-decoder`):** Mutual perception, reciprocity/effort balance (paired with message count and media/GIF counts), boundaries, vulnerability, and longitudinal evolution across eras — if the archive only spans days or lacks conflict, explicitly mark longitudinal/stress dimensions as `uncalibrated / insufficient data` instead of inventing arcs.
3. **Safety & Vulnerability Audit (`chat-safety-forensics`):** Dark-pattern/manipulation scan, burnout/distress cues, and explicit threat/risk rating.
4. **User Mirror & Coaching:** How the user's own voice adapts with this person, recurring blind spots (e.g., fixer reflex, pacing asymmetry), and concrete coaching recommendations; mirror durable findings into `{{USER_PROFILE_NOTE}}`.
5. **Persona Mimic Spec (`persona-mimic`):** Ready-to-use system prompt snippet plus 3 grounded few-shot dialogue examples (mark uncalibrated registers clearly).

For large archives (thousands of messages), split generation into two focused passes (Pass 1: timeline, prose idiolect, relational dynamics; Pass 2: safety audit, user mirror/coaching, persona mimic spec) so output token limits do not truncate later sections.
