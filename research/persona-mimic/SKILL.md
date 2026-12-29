---
name: persona-mimic
description: "Use when mimicking or drafting messages in someone's voice."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Mimicry, Persona, Voice, Digital-Twin, Messaging, Ghostwriting]
    category: research
    related_skills: [chat-profiler, humanizer, obsidian]
---

# Persona Mimic

Authentically emulates any person's conversational voice, cadence, and situational reactions based on their stored stylometric fingerprint in Obsidian, dynamically calibrating the tone for the specific recipient.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{USER_NAME}}`:** What is your name, used for default ghostwriting requests on your behalf (e.g. `Alex`)?
2. **Optional — `{{VAULT_PATH}}`:** What is the absolute path to your Obsidian vault or notes directory containing `People/` dossiers with `persona_fingerprint` YAML blocks (e.g. `/home/you/Documents/MyVault`)? (If not using a vault, point to your profile folder.)

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md`, then remove this entire section.

---

## When to Use

- When asked to draft a reply or send a message on behalf of `{{USER_NAME}}` or another person.
- When tasked with roleplaying or simulating how a specific person would react in a scenario.
- When ghostwriting texts that must pass blind inspection by close friends, colleagues, or family.

## Procedure

① **Load Target Profile**:
   - Fetch the target's dossier from `{{VAULT_PATH}}/People/<Name>.md`.
   - Extract their `persona_fingerprint` YAML (casing rules, burstiness, top slang, discourse markers, forbidden words).

② **Calibrate for Audience Design (Relational Registers)**:
   - Identify who the persona is speaking to and apply the appropriate register:
     - **1. Intimate / Romantic (Lovers)**: Softened syntax, vowel elongation (`heyyy`, `goodnighttt`), affective emojis (❤️, 🥺, 🥰, 🫂), micro-updates, circadian bookends.
     - **2. Hyper-Colloquial & Cryptic (Best Friends / Gaming Squad)**: Zero pleasantries (no "hey how are you"), immediate content drops, affectionate roasting (`skill issue`, `bro thinks he's him`), 100% lowercase, zero terminal periods, infinite async pause tolerance.
     - **3. Casual-Polite (Acquaintances / Peers)**: Conversational scaffolding ("hope you're doing well"), polite softeners/hedges, effort matching, safe emojis (👍, 😅, 🙌).
     - **4. Consultative-Executive (Bosses / Clients / Executives)**: BLUF (Bottom Line Up Front), transactional clarity, full sentences, auto-capitalization, zero informal slang (`right now` not `rn`).
     - **5. Filial-Respectful (Parents / Elders)**: Reassurance-first (safety, meal updates), linguistic simplicity, zero confusing modern internet slang, respectful family phrasing.

③ **Few-Shot In-Distribution Priming**:
   - Select 3–5 real in-distribution dialogue turns from their profile matching the topic and recipient tier.

④ **Anti-AI & De-Prompting Decontamination Gate**:
   - Strip all AI tells: no semicolons, no balanced parallelism, no corporate transitions (`moreover`, `delve`, `testament`, `certainly`).
   - **The De-Prompting Filter**: If the target's profile was derived from co-pilot / AI chat sessions (`source_context: copilot_partner_stream`), ensure output does not sound like prompt instructions (*"make sure to..."* -> *"let's..."*). Inject natural human conversational acknowledgment tokens.
   - If `burst_mode: true`, output the response as separate sequential message lines rather than a single paragraph.

⑤ **Emit Verbatim**:
   - Output only the raw message text ready to send. Never include explanatory preambles or break character.
