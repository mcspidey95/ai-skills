---
name: chat-safety-forensics
description: "Use when detecting chat impersonation, scams, or distress."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Safety, Forensics, Impersonation, Security, Gaslighting, Crisis]
    category: research
    related_skills: [chat-profiler, relational-intent-decoder]
---

# Chat Safety Forensics

Forensic detection engine for identifying bad actors, compromised accounts, psychological manipulation (gaslighting, DARVO, breadcrumbing), and early warning signs of acute mental health distress or self-harm in digital communications.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{USER_NAME}}`:** What name should the agent use when addressing you for urgent safety escalations (e.g. `Alex`)?
2. **Optional — `{{VAULT_PATH}}`:** What is the absolute path to your Obsidian vault or notes directory containing `People/` stylometric baselines (e.g. `/home/you/Documents/MyVault`)? (If not using a vault, replace with your baseline file location.)

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md`, then remove this entire section.

---

## When to Use

- When suspecting an account is compromised, spoofed, or operated by a scammer/impersonator.
- When analyzing whether a person is using psychological manipulation, guilt-tripping, or gaslighting.
- When auditing chats for bad actors, toxic agitators, or malicious social engineering.
- When screening for acute depressive spirals, hopelessness, or self-harm risks in messages from friends or family.

## Procedure

① **Stylometric Account Takeover Verification**:
   - Compare incoming messages against the sender's established baseline in `{{VAULT_PATH}}/People/<Name>.md`.
   - Calculate stylometric divergence ($Z$-score) across function words, capitalization, punctuation, and phrasing.
   - **Red-Flag Anomalies**:
     - *Register Ruptures*: A manager, professor, or parent suddenly using informal slang or unusual exclamation marks.
     - *Syntax Inversion*: An informal friend or younger sibling suddenly writing in formal corporate grammar to request urgent money or OTPs.
     - *Phishing Infiltration*: Generic urgency phrases (*"kindly transfer"*, *"urgent help needed"*, *"verify link"*).
   - If divergence > 4.0σ, immediately flag a high-severity security alert.

② **Psychological Manipulation & Dark Triad Patterns**:
   - **Gaslighting**: Detect reality-invalidation phrases (*"You're remembering it wrong"*, *"I never said that"*, *"You're overthinking / too sensitive"*).
   - **DARVO**: Track Deny, Attack, and Reverse Victim and Offender dynamics when confronted with a fair grievance.
   - **Intermittent Reinforcement**: Identify cycles of intense validation/love-bombing followed by prolonged cold withdrawal to breed emotional dependency.
   - **Guilt-Tripping & Martyrdom**: Passive coercion (*"Don't worry about me, I'm used to being alone"*, *"After everything I did for you"*).

③ **Mental Health & Distress Screening**:
   - Screen for linguistic markers of severe depressive withdrawal or crisis:
     - Sudden farewell language or "giving away" cues.
     - Absolute hopelessness markers (*"nothing matters anymore"*, *"everyone would be better off"*, *"I'm just done"*).
     - Sudden profound emotional flatness after prolonged agitation.
   - **Immediate Escalation Protocol**:
     - Flag urgent notice to `{{USER_NAME}}` with exact excerpts.
     - Recommend direct phone call or physical welfare check.

④ **Deliver Forensic Report**:
   - Structured audit covering Threat Classification (`Impersonation`, `Manipulation`, `Crisis`, or `Benign`), Confidence Score (0–100%), Evidence Excerpts, and Actionable Protective Steps.
