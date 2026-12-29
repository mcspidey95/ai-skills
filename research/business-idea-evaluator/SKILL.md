---
name: business-idea-evaluator
description: "Vet business ideas against bootstrap lifestyle criteria."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [business, evaluation, scoring, bootstrapped, research, obsidian]
    related_skills: [obsidian, deep-research, competitor-news-monitor]
---

# Business Idea Evaluator

A rigorous analytical framework designed to research, stress-test, and score business concepts against strict bootstrap lifestyle criteria. It de-prioritizes VC models, hyper-growth cash burns, and headcount-scaling traps in favor of cashflow velocity, high margins, ruthless automation, personal freedom, and direct engineering synergy.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{USER_NAME}}`:** What name should your vault and evaluations use for you (e.g. `Alex`)?
2. **Required — `{{VAULT_PATH}}`:** What is the absolute path to your Obsidian vault folder (e.g. `/home/you/Documents/MyVault`)?
3. **Required — `{{CORE_TECH_STACK}}`:** What is your primary tech stack for scoring "Core Stack Synergy" (e.g. `Python/FastAPI, Next.js, PostgreSQL, LLM APIs, Docker`)?
4. **Optional — `{{AGENT_NAME}}`:** What do you call your AI agent/automation system for agent-isolation links and automation synergies (e.g. `Nova`)?
5. **Optional — `{{TARGET_MONTHLY_PROFIT}}`:** What monthly profit target should Dimension 3 evaluate against (default `$20k+/month`)?
6. **Optional — `{{MVP_BUILD_WINDOW}}`:** What target MVP build window should Dimension 7 evaluate against (default `3–8 months`)?
7. **Optional — `{{WORK_DOMAIN_LABEL}}`:** What workspace/company label distinguishes employer or client evaluations from personal ventures (e.g. `work-projects`)?

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md`, then remove this entire section.

---

## When to Use

- When `{{USER_NAME}}` presents a new SaaS, micro-SaaS, B2B tool, open-source monetization angle, or automation product.
- Trigger phrases: `evaluate this idea`, `vet this concept`, `/business-idea-evaluator`, or when dropping a raw product pitch.
- Don't use for: simple code reviews, generic tech stack comparisons, or non-commercial personal scripts.

---

## 1. Research Protocol (Mandatory Before Scoring)

Never guess market dynamics or hallucinate competitors. You MUST execute parallel tool calls (`web_search` and `web_extract`) across five specific intelligence vectors before calculating scores:

1. **Market Size & Velocity:**
   - Total Addressable Market (TAM) / Serviceable Obtainable Market (SOM) estimates and projected 3–5 year CAGR.
   - Capital flow: recent funding rounds, M&A activity, or enterprise contract sizes in this space.
2. **Recent Paradigm Shifts ("What Changed Recently"):**
   - Breakthroughs in open-weights models, APIs, browser automation, or cloud infrastructure that make this viable or 10x cheaper today compared to 12 months ago.
3. **Competitive Landscape:**
   - **Incumbents:** Established legacy software or big-tech offerings (strengths, bloat, pricing models).
   - **AI-Native Challengers:** Fast-moving startups funded in this niche.
   - **Global Pipelines:** Overseas or open-source solutions (e.g., industrial pipelines, trending GitHub repos, Hugging Face models).
4. **The Wedge / Unfair Angle:**
   - Where existing solutions fail, what friction remains unsolved, and the specific high-leverage wedge an indie engineer can exploit.
5. **Unit-Economics, Platform & Regulatory Reality Check:**
   - Verify actual payment-processor, MDR, GST/VAT, and app-store cuts before endorsing commission or one-time-purchase math (e.g., confirm a percentage cut actually exceeds gateway fees).
   - Check platform gating rules (App Store/Play Store sandbox restrictions, required developer accounts/hardware, local payment-aggregator/KYC regulations) and regional ad eCPM / willingness-to-pay benchmarks for free+ads concepts.
   - Always `web_extract` key pricing/regulatory pages rather than citing search snippets alone.

---

## 2. The 8 Evaluation Dimensions & Weights

Score each dimension from **1 to 10**. Default weights total exactly **100%**:

| # | Dimension | Default Weight | Scoring Criteria (1–10) |
|---|---|---|---|
| 1 | **Bootstrapped Viability** | 15% | **9–10:** Pure software, near-zero capex, runs on local rig or cheap Hetzner/VPS, self-funding from customer #1.<br>**5–8:** Modest monthly API/cloud costs, manageable solo out-of-pocket, fast breakeven (<$150/mo overhead).<br>**1–4:** Requires heavy GPU clusters, physical inventory, specialized hardware, or outside VC funding to launch. |
| 2 | **Ruthless Automation Potential** | 15% | **9–10:** Fully automated pipeline (cron jobs, async webhooks, job queues, LLMs, auto-billing); zero headcount needed.<br>**5–8:** Minimal human-in-the-loop QA, occasional edge-case triage, or scheduled batch maintenance.<br>**1–4:** High-touch manual fulfillment, custom client servicing, or linear headcount scaling trap. |
| 3 | **{{TARGET_MONTHLY_PROFIT}} Profit Path** | 15% | **9–10:** High-ticket B2B ($1k–$3k/mo x 7–20 clients) or sticky B2B SaaS ($99–$299/mo x 70–200 clients) with >85% gross margins.<br>**5–8:** Viable path but requires higher volume ($29/mo x 700 users) or has moderate API cost drag.<br>**1–4:** Unclear monetization, micro-transactions with high CAC, low retention, or reliant on display ads. |
| 4 | **Legal, IP & Regulatory Risk** | 15% | **9–10:** Zero IP/copyright hurdles; user-provided data; standard SaaS terms; no gray-area scraping.<br>**5–8:** Standard GDPR/privacy compliance; clear fair-use boundaries; manageable platform TOS rules.<br>**1–4:** Complex third-party IP licensing, copyright infringement risks, scraping litigation targets, or heavy enterprise compliance (HIPAA/SOC2) needed for dollar one. |
| 5 | **Audience & Distribution Leverage** | 10% | **9–10:** Direct distribution via existing developer channels, GitHub open-source viral loops, X/Twitter tech audience, or high-intent programmatic SEO.<br>**5–8:** Targeted B2B cold outreach (automated email/LinkedIn) or active niche developer subreddits/communities.<br>**1–4:** No organic distribution channel; completely reliant on expensive paid Meta/Google ad auctions. |
| 6 | **30-Day Validation Timeline** | 10% | **9–10:** Demand and willingness-to-pay can be validated in under 30 days via landing page pre-sales, waitlist deposits, or concierge pilot contracts.<br>**5–8:** Needs a lightweight interactive demo or clickable prototype to validate (30–45 days).<br>**1–4:** Cannot validate without building the complete product or navigating enterprise RFP procurement cycles. |
| 7 | **{{MVP_BUILD_WINDOW}} MVP Build Timeline** | 10% | **9–10:** Core pipeline buildable in 1–3 months by stitching proven backend templates and clean frontends.<br>**5–8:** Moderate engineering complexity; buildable within 3–5 months.<br>**1–4:** Deep R&D, model fine-tuning from scratch, complex multi-agent state machines, or >6 months to V1. |
| 8 | **Core Stack Synergy** | 10% | **9–10:** 100% overlap with `{{CORE_TECH_STACK}}`.<br>**5–8:** Requires learning 1–2 adjacent frameworks or domain quirks (e.g. mobile app, browser extension, specialized WebGL).<br>**1–4:** Completely unfamiliar domain or requires hiring external engineering specialists. |

---

## 3. Scoring Math & Recommendation Rubric

- **Weighted Calculation:** `Final Score = Sum(Dimension Score * Weight)`
- **Verdict Scale:**
  - **>= 8.0 -> GO:** Immediate green light. Clear path to execution. Build Phase 1 MVP.
  - **7.0 – 7.9 -> CAUTION:** Viable concept with specific drag factors. Identify every dimension scoring < 7.0 and provide concrete pivots or architectural fixes before building.
  - **< 7.0 -> NO-GO:** Violates bootstrap lifestyle constraints or introduces dangerous friction. Abandon or fundamentally pivot.
- **Easy-Build Trap (Profit-Path Floor):** A safe, trivial offline app can hit 7.5+/10 on raw weighted score by maxing Viability, Automation, Legal Risk, Validation, and Build Timeline while scoring 1–3 on `{{TARGET_MONTHLY_PROFIT}} Profit Path`. Always flag any idea with `Profit Path <= 3` as a monetization trap (viable only as a portfolio/learning exercise, never the primary revenue pick).
- **Multi-Idea Triage:** When evaluating multiple pitches together, open with a comparison table separating **Easiest to Build**, **Easiest to Sell**, and **Revenue Ceiling** alongside the weighted score. When a fatal flaw has an obvious architectural fix, score both **as pitched** and **pivoted** side by side so the user sees whether the idea itself is broken or just its monetization/delivery model.

---

## 4. Obsidian Vault Integration

Every evaluation must format its deliverable for `{{USER_NAME}}`'s Obsidian Second Brain (`{{VAULT_PATH}}`).

### Vault Note Conventions:
- **Location:**
  - Full evaluations (single or multi-pitch): `{{VAULT_PATH}}/Projects/<Project-Slug>.md`
  - Early-stage / speculative research: `{{VAULT_PATH}}/Research/<Idea-Slug>.md`
- **Frontmatter (match `obsidian` Laws 3 & 10):** Include full OKF YAML properties (`title`, `created`, `updated`, `category`, `status`, `score`, `verdict`, `anchors`, `tags`, `connections`).
- **Domain Tagging & Hub Links (avoid stale hubs & star-hub bloat):**
  - Personal side ventures: `category: Personal`, `tags: [personal, project/personal, idea, evaluation, bootstrapped, ...]`, link to `[[Personal]]` and `[[{{USER_NAME}}]]` (plus `[[People/<Collaborator>]]` when co-building). Do **not** pollute `[[Work]]` or `[[Projects]]`.
  - Work/`{{WORK_DOMAIN_LABEL}}` evaluations: `category: Work`, `tags: [work, project/work, idea, evaluation, ...]`, link to `[[Projects]]` (not directly to `[[Work]]`).
  - Only link `[[{{AGENT_NAME}}]]` when the product itself explicitly interfaces with or depends on `{{AGENT_NAME}}` (`obsidian` Law 2 isolation rule). Do not reference retired or non-existent hub/roadmap notes.
- **Collaborator Note Sync:** If pitches come from a person, create or update their `People/<Name>.md` dossier and link it bidirectionally from the evaluation note.
- **Sources:** Close every evaluation with an indexed `## Sources` section containing verified external URLs extracted during research.

### Standard Note Template:

```markdown
---
title: "[Idea Name] — Business Evaluation & Launch Plan"
created: YYYY-MM-DD
updated: YYYY-MM-DD
category: Personal | Work
status: evaluation-[go|caution|no-go]
score: [X.X]/10
verdict: [GO | CAUTION | NO-GO]
anchors:
  social: ["[[{{USER_NAME}}]]"]
  temporal: "YYYY-MM"
  intent: "Bootstrap vetting and validation plan"
tags: [personal|work, project/personal|project/work, idea, evaluation, bootstrapped, <domain-tag>]
connections: ["[[Personal]] or [[Projects]]", "[[{{USER_NAME}}]]"]
---

# [Idea Name] ([CODE]) — Business Evaluation & Market Intelligence

Tags: #project #evaluation #bootstrapped #saas #<domain>

## 🎯 Executive Overview
[2-3 paragraph summary of the concept, target audience, core value proposition, and the high-level verdict.]

- **Workspace**: `personal` | `{{WORK_DOMAIN_LABEL}}`
- **Project Key**: `[CODE]`
- **Target Revenue Model**: B2B SaaS / High-ticket pilot / Self-service
- **Estimated Build Time**: X months

---

## 🌍 Real-World Standing & Market Comparison

### Market Sizing & Momentum
- **TAM / CAGR**: [Valuation, growth trajectory, key drivers]
- **Recent Paradigm Shifts**: [What makes this 10x cheaper or possible today]

### Competitive Landscape
| Dimension | [Idea Name] | Legacy Incumbents | AI-Native Startups |
| :--- | :--- | :--- | :--- |
| **Primary Approach** | [Core differentiator] | [Bloated / High friction] | [VC-funded burn / Narrow] |
| **Cost Profile** | [Bootstrapped / Lean] | [Expensive enterprise tiers] | [High per-seat pricing] |
| **Automation** | [Full autonomous pipeline] | [Manual onboarding] | [Partially automated] |

---

## 📊 8-Dimension Bootstrap Lifestyle Evaluation

| Dimension | Weight | Score (1–10) | Weighted | Rationale & Evidence |
| :--- | :--- | :--- | :--- | :--- |
| Bootstrapped Viability | 15% | [X]/10 | [X.XX] | [Capex, operational overhead, self-funding potential] |
| Ruthless Automation Potential | 15% | [X]/10 | [X.XX] | [Cron/queue/webhook automation vs human-in-the-loop] |
| {{TARGET_MONTHLY_PROFIT}} Profit Path | 15% | [X]/10 | [X.XX] | [Unit economics math: price x volume needed] |
| Legal, IP & Regulatory Risk | 15% | [X]/10 | [X.XX] | [IP exposure, licensing, TOS, data compliance] |
| Audience & Distribution Leverage | 10% | [X]/10 | [X.XX] | [Organic channels, developer audience, GitHub, SEO] |
| 30-Day Validation Timeline | 10% | [X]/10 | [X.XX] | [Fastest route to pre-orders, waitlists, or pilots] |
| {{MVP_BUILD_WINDOW}} MVP Build Timeline | 10% | [X]/10 | [X.XX] | [Engineering complexity and scope] |
| Core Stack Synergy | 10% | [X]/10 | [X.XX] | [Overlap with {{CORE_TECH_STACK}}] |
| **Total** | **100%** | | **[Final Score]/10** | **Verdict: [GO / CAUTION / NO-GO]** |

### Key Strengths & Unfair Advantages
- [Advantage 1]
- [Advantage 2]

### Weaknesses & Drag Factors (Fixes Required)
- [Any dimension scoring < 7.0 must have a clear architectural or strategic mitigation]

---

## ⚡ {{AGENT_NAME}} Absorption & Synergies
- **Autonomous Operations**: [How {{AGENT_NAME}} handles cron jobs, monitoring, webhooks, or alerts]
- **Ecosystem Integration**: [Synergies with existing vault projects — verify each target note exists before linking]

[MISSING: Optional list of internal starter templates, boilerplates, or existing projects to cross-check for synergy and reuse — delete if starting greenfield.]

---

## 🛠️ Implementation Roadmap & Phased Execution
- **Month 1 (Validation & Pre-Sales)**: [Landing page, customer discovery, concierge test]
- **Month 2–3 (Core MVP Build)**: [Backend + frontend + primary automation pipeline]
- **Month 4–5 (Beta Launch & Monetization)**: [Payment integration, customer onboarding, retention loop]
- **Month 6+ (Scale & Automate)**: [Background tasks, performance optimization, organic expansion]

---

## 🚫 Anti-Patterns & Traps (What NOT to Do)
- [Trap 1: Scope creep or over-engineering]
- [Trap 2: Bad acquisition channels or enterprise RFP traps]
```

---

## 5. Execution Workflow

When invoked:
1. Parse the idea description(s), target audience, collaborator context, and personal-vs-work domain.
2. Check `{{VAULT_PATH}}/Projects/` (and `People/` for any named collaborator) to avoid duplicates and gather relevant existing context.
3. Fire parallel `web_search` calls across market sizing, competitors, platform/sandbox rules, payment/ad-rate unit economics, and regulatory constraints; `web_extract` key pricing/policy pages before quoting figures.
4. Synthesize findings into the 8 dimensions, compute exact weighted scores (check for the Easy-Build Trap when `Profit Path <= 3`), and score pivoted versions alongside original pitches when a fix rescues a fatal flaw.
5. Write the complete note (with full OKF frontmatter, domain hub links, concrete phased plan, and indexed `## Sources`) to `{{VAULT_PATH}}/Projects/<Project-Slug>.md`, register it from `[[Personal]]` or `[[Projects]]` (and `People/<Name>.md` if applicable), and run your vault health audit script if configured.
6. Report the ranking, key drag factors/pivots, final scores/verdicts, and the absolute path to the Obsidian note.
