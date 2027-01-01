---
name: relational-intent-decoder
description: "Use when decoding subtext, intent, or emotion from messages."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Subtext, Intent, Emotion, Psychology, Relationships, Analysis]
    category: research
    related_skills: [chat-profiler, chat-safety-forensics, obsidian]
---

# Relational Intent Decoder

Interrogates conversation exchanges to uncover hidden subtext, genuine emotional temperature, romantic or platonic interest, conversational power balances, and unstated transactional requests.

## When to Use

- When asking *"What did they actually mean by this?"* or *"Are they mad at me or just busy?"*.
- When evaluating whether a person shows romantic attraction, platonic fondness, or polite disinterest.
- When analyzing conversational effort imbalances, one-sided investments, or passive-aggressive tension.
- When identifying unstated favors or indirect requests buried in casual conversation.

## Procedure

① **Compute Relational Metrics**:
   - **Effort Ratio (avoid the burst/GIF trap)**: Always pair raw word-count ratio with message-count ratio, GIF/sticker/media count, and multi-message burstiness — short-burst Discord/Gen-Z texters routinely show word ratios around 0.5 while matching or out-initiating in message count, turns, and media. Treat word ratio < 0.35 as extreme asymmetry only when message count, initiations, and reply speed agree.
   - **Initiator / Closer & Fixer Balance**: Track who initiates sessions (>4h gap), who closes every session, and whether one party repeatedly jumps into unprompted provider/fixer offers (free help, gifts, over-explaining) — closing every session or over-giving signals eagerness imbalance even when interest is mutual.
   - **Latency Volatility**: Sudden spikes in reply times without explanation vs eager immediate replies. Compare active-chat median latency against slower/busy days before calling a shift a fade.
   - **Longitudinal Atrophy (The "Slow Fade")**: In time-series logs spanning 30–90 days, track whether average response latency is steadily expanding (e.g. 5m -> 45m -> 6h), effort ratios are collapsing, unprompted check-ins have ceased, and laughter tokens/emojis have disappeared. Flag relational decay explicitly.

② **Assess Emotional & Romantic Temperature**:
   - **Calibrate by Relationship Duration & Register**: Always state thread age up front (days vs months) and separate playful/ironic internet banter (mock drama, `:3`, chaotic teasing) from durable attachment — never hype week-one chemistry as deep commitment.
   - **Do Not Literalize Banter Impairment Claims**: Treat casual `"I'm drunk"`, `"high"`, or `"so dumb"` lines in playful banter as unverified framing unless behavioral markers agree (slurred typos, broken coherence, forgotten context). Check coherence first and label claimed impairment as claimed rather than asserting intoxication as the cause of a decision or tone shift — users often exaggerate tipsiness deliberately to lighten a stressed counterpart's mood.
   - **Romantic / Fondness Indicators**:
     - Unprompted micro-updates (sharing mundane life moments simply to maintain connection).
     - Vowel elongation (`heyyy`, `soooo`) and affective emojis/reactions (`❤️`, `💗`, `🥺`, `🥰`, `✨`).
     - Rapid response latency, proactive double-texting to keep threads alive, and willingness to spend effort (e.g. downloading a big game update, offering a closer platform like Instagram when phone numbers or payment handles aren't shared yet).
     - Remembering small prior details and asking questions about your day, family, or interests (even in short 2–4 word bursts).
   - **Polite Disinterest / Boundary Setting**:
     - "React-only" avoidance: Using `👍` or `❤️` tapback reactions to acknowledge messages without typing text.
     - Transactional brevity: Answering direct questions accurately but asking zero reciprocal questions.
     - Extended, unaddressed delays followed by superficial apologies ("so busy with work!").

③ **Detect Hidden Friction & Passive-Aggression**:
   - **Punctuation Weaponization**: Dropping a hard period (`Fine.`, `Okay.`, `Cool.`) in an informal chat format.
   - **Emoji Freeze**: Sudden absence of normal emojis or laughter tokens (`haha`, `lmao`) when discussing a plan or issue.
   - **Displaced Resentment**: Sarcastic qualifiers (*"Must be nice to have so much free time"*, *"Whatever you say"*).

④ **Uncover Hidden Transactional Agendas**:
   - Identify pre-ask softening: Excessive uncharacteristic compliments or checking in after months of silence right before dropping a favor or borrow request.

⑤ **Synthesize Actionable Readout**:
   - Provide a direct, non-sugarcoated verdict:
     - **Emotional State**: Current mood and feelings toward the user.
     - **Subtext Summary**: What is being said vs what is actually meant.
     - **Effort & Power Balance**: Who holds conversational leverage.
     - **Recommended Response Strategy**: How to reply to de-escalate, reciprocate, or set boundaries.
