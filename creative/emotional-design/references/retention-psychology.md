# Retention Psychology (Optional — Consumer Apps Only)

> [!IMPORTANT]
> **MANDATORY SCOPE:** Apply these frameworks **ONLY** to **consumer, habit, social, wellness,
> fitness, creative, or learning apps** where ongoing voluntary return helps the user achieve
> their own goal.
> **DO NOT apply** to government, regulatory, compliance, healthcare-triage, billing, or
> transactional enterprise portals — those products optimize for **clarity, trust, speed, and
> getting users done cleanly**, never habit loops or retention hooks.

Distilled from Tim Gabe's three product-retention frameworks, paired with strict ethical
anti-dark-pattern guardrails. Treat these as *behavioral structure* layered **on top of** a
working, honest product (`references/human-ux.md`) — never as a substitute for utility.

---

## 1. The Craving Machine (Predictable Progress + Rare Surprise)

Users return when effort feels visibly rewarding without becoming noisy or monotonous.

- **Predictable progress:** Every meaningful action immediately moves a visible, honest signal
  (completion bar, chapter progress, session counter, skill mastery step).
- **1 core visible metric:** Anchor the home/session view on **one** primary number the user
  actually cares about (e.g., minutes read, lessons mastered, workouts this week). Bury
  secondary stats behind a tap — metric walls dilute meaning and cause anxiety.
- **Rare, controlled surprise:** Save celebratory delight (special badge, micro-animation,
  bonus insight, encouraging copy variation) for earned milestones or occasional moments —
  constant confetti numbs the reward and feels childish.
- **Loop shape:** `Cue (calm, user-chosen) → Tiny achievable action (< 2 min) → Immediate
  tactile feedback → Visible progress toward 1 metric`.

---

## 2. The Infinite Game (Momentum, Streaks & Honor-Preserving Resets)

Short-term goals end; lasting products give users a sustainable rhythm that survives real life.

- **Compounding streaks (paired with forgiveness):** Streaks leverage gentle loss aversion to
  protect momentum during busy days — **always** pair them with realistic escape hatches
  (freeze days, pause mode, vacation/illness toggle, weekly target alternative like `4/7 days`)
  so one missed Tuesday doesn't trigger total churn ("what-the-hell effect").
- **Milestone tiers & long-horizon arcs:** Show the next small step immediately (e.g., Day 7,
  Week 4) while subtly framing bigger mastery horizons beyond it.
- **Seasonal resets that preserve honor:** For leaderboards, leagues, or challenges, periodically
  reset active sprint scores so newcomers can compete cleanly — **while permanently preserving
  historical achievements, lifetime totals, and earned badges** in the user's profile. Never
  erase a user's past effort silently.

---

## 3. The Invisible Scoreboard (Social Status & Human Connection Moat)

Features can be copied in weeks; genuine human context and shared identity cannot.

- **Organic status signals:** Let users earn visible craft/contribution markers (finished
  projects, helpful answers, consistency rings, curated collections) tied to real effort — not
  pay-to-win badges.
- **Small-circle accountability over global toxicity:** Opt-in friend circles, study groups,
  co-op goals, or shared playlists create stronger, healthier retention than noisy global
  popularity feeds.
- **Lightweight shared moments:** Make wins easy to share *if the user chooses* (clean share
  card summarizing real progress, one tap to encourage a friend). Never force social posting
  to unlock core app utility.

---

## 4. Ethical Anti-Dark-Pattern Guardrails (Non-Negotiable)

If a mechanic relies on making the user feel worse, trapped, or misled, **cut it**:

- **NO manipulative guilt traps or confirmshaming:** Never write dismiss buttons like *"No, I
  prefer staying unorganized"* or scold users with crying mascots when they pause/skip.
- **NO forced FOMO or fake urgency:** Never invent countdown timers, artificial scarcity, or
  fabricated "12 people are viewing this" pings.
- **NO nagging notification spam:** Let users pick schedule, frequency, and quiet hours; back
  off automatically when notifications go ignored repeatedly.
- **NO hidden exit flows (roach motel):** Canceling a subscription, turning off reminders,
  deleting an account, or disabling streaks/leaderboards must take **<= 2 clear taps**, with
  neutral language and zero deceptive button swaps.
- **NO attention traps for vulnerable tasks:** Skip infinite auto-advance and variable-reward
  slot mechanics on kids' tools, financial transfers, health logs, or sleep/focus apps.

---

## 5. Quick Check Before Shipping Any Retention Feature

- [ ] Is this genuinely a consumer / habit / social / learning app (not enterprise/gov/utility)?
- [ ] Does the loop help the user reach **their own** stated goal faster or more consistently?
- [ ] Is there **one** clear core metric instead of a cluttered gamification dashboard?
- [ ] Are streaks forgiving (pause/freeze/weekly option) and resets honor-preserving?
- [ ] Can the user turn off notifications, streaks, social rankings, or cancel in <= 2 taps?
- [ ] Zero guilt copy, fake urgency, pay-to-win noise, or hidden dark patterns?
