---
name: technical-interview-evaluator
description: "Use when evaluating technical interview recordings or CVs."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [interview, hiring, evaluation, scorecard, recruitment, pdf, candidate]
    category: productivity
    related_skills: [intern-engineering-roadmap, markdown-pdf-publishing, obsidian]
---

# Technical Interview Evaluator Skill

Standardized methodology and reporting framework for evaluating engineering, intern, and trainee candidates across audio recordings, technical interviews, and resume claims for `{{ORG_NAME}}`.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{ORG_NAME}}`:** Company or hiring team name appearing on evaluation scorecards (e.g. `Acme Labs`).
2. **Required — `{{EVALUATOR_NAME}}`:** Default interviewer/evaluator attribution name (e.g. `Alex Rivera`).
3. **Required — `{{TRACK_ALIGNMENT_MAP}}`:** Short list of your engineering tracks and leads for placement mapping (e.g. `Backend Track (Lead A), AI/ML Track (Lead B)`).
4. **Optional — `{{OUTPUT_DIR}}`:** Directory where final evaluation PDFs are saved (default `~/Desktop`).

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md`, then remove this entire section.

---

## When to Use

- User asks to evaluate, audit, or score a technical candidate's interview recording.
- Generating a formal candidate evaluation report, scorecard, or hiring recommendation.
- Fact-checking candidate resumes and project claims against real conversational technical probes.
- Compiling publication-grade, 2-page candidate evaluation PDFs for executive review.

---

## Phase 1: Forensic Resume & Project Smoke-Test Audit

Never take bullet points on a resume at face value. Evaluate candidate project claims across diagnostic vectors:

1. **Concrete Execution Tracing Probe (The Fatal Input-Output Test):**
   - When a candidate claims an end-to-end pipeline, full-stack app, or ML system (e.g. an "AI Interview Evaluation System"), demand a single concrete execution path:
     *"Give me one real-world question, tell me what the candidate answers, and trace step-by-step how the system calculates the final score."*
   - Red Flag Signal: If the candidate repeatedly deflects into abstract marketing blurbs (*"It is designed to help users practice..."*) and freezes when pressed for exact data flows, it confirms passive group-riding or cloning pre-built GitHub templates without understanding system mechanics.
2. **The Class-Imbalance Diagnostic Trap (Applied ML Literacy):**
   - For any candidate claiming Machine Learning, Data Science, or classification modeling:
     *"In a dataset of 100 patients, 98 are healthy and 2 have disease. A baseline model predicts 'Healthy' 100% of the time, achieving 98% accuracy. Is this a good model or a bad model, and why?"*
   - Red Flag Signal: If the candidate claims 98% accuracy makes it a "good model" or cannot articulate why catching the 2 sick patients (Recall / Sensitivity / False Negatives) matters infinitely more than nominal accuracy, they memorized academic formulas without understanding real-world diagnostic impact.
3. **Framework Smoke-Testing (Resume Inflation Verification):**
   - When advanced frameworks (React.js, Next.js, FastAPI, Docker) appear on a fresher's resume, probe component hierarchy or data fetching immediately (e.g. client vs server components, state management).
   - Candidates who inflated their skills will quickly admit under direct questioning that they only wrote basic HTML/CSS or ran someone else's scaffolding.
4. **AI Tooling & Modern Development Velocity:**
   - Evaluate whether the candidate leverages modern AI tools (ChatGPT, Claude, Gemini, Copilot, Cursor):
     - The AI Accelerator (Green Flag): Uses LLMs to accelerate boilerplate, draft test cases, and explain unfamiliar stack traces, while retaining line-by-line code ownership.
     - The AI Zombie (Red Flag): Relies entirely on prompts without understanding syntax; halts when the model fails.
     - The Disconnected Fresher (Red Flag): Has never touched an LLM or AI coding tool despite an AI/CS degree, signaling an acute lack of professional curiosity and modern resourcefulness.
5. **The Closed vs. Open-Source Inference Trap (vLLM / GPU Serving):**
   - When candidates claim to serve models with vLLM, Ollama, or Triton on GPUs (H100s, A100s), watch for grouping proprietary closed APIs (Claude, OpenAI, Groq) with open weights (Qwen, Llama, Gemma) in the same serving bullet.
   - Demand exact serving mechanics: quantization type (AWQ/GPTQ/FP8/QK4), KV cache allocation, PagedAttention parameters, and whether they considered Context-Augmented Generation (CAG) to fit large domains directly into 256k+ windows instead of brittle vector RAG pipelines.
6. **Asynchronous Webhook Decoupling & Distributed Concurrency:**
   - For scale claims on chat platforms (WhatsApp Business API, Slack, webhooks), probe the `>15s` provider timeout constraint.
   - Expected Pattern: Webhook endpoint immediately returns HTTP 200 OK after signature verification, queues payload to Celery/Redis, workers run the LLM, and dispatch results back asynchronously via the platform API within its service window.
   - For race conditions (e.g. concurrent balance deductions), probe optimistic concurrency control (OCC) using document versioning numbers vs pessimistic database locking.
7. **Agent Governance & MCP Protocol Mechanics:**
   - When Model Context Protocol (MCP) or multi-agent orchestration (Agno, LangChain) is claimed, probe transport layers (stdio vs SSE) and failure modes:
     - Upper bounds on tool calls (e.g. max 10 steps) to prevent runaway billing loops.
     - Conversational loop circuit-breakers (detecting repeated identical queries).
     - Docstring schema hygiene: concise, unambiguous docstrings to prevent context bloat and hallucinated arguments.
     - Text-to-SQL security: mandatory parameterized queries via ORM (SQLAlchemy) or stored procedures, never raw string execution.

---

## Phase 2: First-Principles Scenarios & Common Sense

Assess raw engineering intuition using two standardized practical scenarios:

1. **The Application-Layer Scenario (e.g. Food Delivery Checkout):**
   - *Prompt:* Before charging a user's payment method upon clicking 'Place Order', what backend checks must execute?
   - *Pillars Evaluated:*
     - Business Layer: Kitchen operational status, live item stock/inventory, delivery address serviceability, fee consistency.
     - Technical Layer: Payment idempotency (preventing duplicate charges on multi-click).
     - Physical Logistics: Driver proximity radius, road traffic conditions, SLA feasibility within guaranteed time windows.
2. **The Zero-Documentation Scenario (Unfamiliar Framework / README-Only):**
   - *Prompt:* Given a broken proprietary microservice with only a README file and zero video tutorials, what is your step-by-step diagnostic process?
   - *Pillars Evaluated:*
     - Methodical: Reading macro objectives, reproducing bugs deterministically locally, isolating failing functions via stack traces, print/step debugging.
     - Reckless / Passive: Guessing code changes without reproducing, or waiting to be spoonfed line-by-line.

---

## Phase 3: AI Literacy & Development Hygiene

Evaluate whether modern AI tools are a velocity lever or an intellectual crutch:

1. **The AI Accelerator (Green Flag):** Uses LLMs to write boilerplate, brainstorm edge cases, generate test fixtures, and explain cryptic tracebacks, but inspects and verifies code line-by-line.
2. **The AI Zombie / Crutch (Red Flag):** Defers problem solving entirely to AI prompts; when the model hallucinates or fails, the project halts unresolved because the developer lacks the foundational math or logic to debug the root cause.

---

## Phase 4: Startup Intensity, Logistics & Reverse Interview

1. **Workload & Velocity Calibration:**
   - Explicitly evaluate candidate reaction to expected team hours, overtime stretches during releases, and weekend sprints when required.
   [MISSING: Insert your team's core working hours and sprint cadence expectations.]
2. **Institutional & Academic Lock-in (College Constraints):**
   - Audit candidate's current semester, college attendance rules (e.g. 75% mandatory attendance), exam schedules, and formal No Objection Certificate (NOC) requirements for off-campus work.
   - For undergraduates where college rules prohibit full-time off-campus internships, evaluate feasibility of structured part-time (20h/week) remote arrangements.
3. **Linguistic Calibration & Native Language Switching:**
   - If a candidate exhibits acute anxiety, freezing, or hesitant vocabulary in English, immediately transition the technical discussion to their native language when shared.
   - This separates linguistic performance anxiety from actual engineering intuition, allowing the evaluator to accurately benchmark first-principles reasoning, problem-solving mindset, and transparent self-awareness.
4. **The Reverse Interview (The Curiosity Test):**
   - Inspect what questions the candidate asks when invited:
     - High Appetite: Asks about architecture, production AI models, deployment stacks, engineering challenges.
     - Low Appetite: Asks zero questions (*"No questions, everything is clear"*) or focuses solely on administrative perks.

---

## Phase 5: The Standardized 7-Pillar Candidate Scorecard Matrix

Every candidate must be rated across the exact same 7 standardized competency pillars (scored out of 10):

| Competency Dimension | Rating Scale (0–10) | Benchmark Criteria |
| :--- | :---: | :--- |
| **Core Programming & Software Basics** | 1 – 10 | Syntax fluency, data structures, standard library grasp, clean code conventions. |
| **System Design & Logical Intuition** | 1 – 10 | Real-world common sense, edge-case recognition, physical/business constraints. |
| **Debugging & Problem Solving** | 1 – 10 | Methodical diagnostic process, stack-trace reading, root-cause isolation. |
| **AI Engineering Depth & Tooling** | 1 – 10 | Command of LLMs as a velocity multiplier vs relying on AI as an opaque crutch. |
| **Independence & Autonomy** | 1 – 10 | Ability to navigate ambiguity and deliver without continuous hand-holding. |
| **Communication & Coachability** | 1 – 10 | Honesty, transparency about limits, receptiveness to technical critique. |
| **Availability & Practical Logistics** | 1 – 10 | Academic feasibility, attendance bandwidth, NOC clearance, schedule fit. |
| **OVERALL WEIGHTED RATING** | $\sum / 7$ | **Letter Grade Scale**: A (8.5+), B+ (7.5–8.4), B (6.5–7.4), B- (5.8–6.4), C (5.0–5.7), F (<5.0). |

---

## Phase 6: Placement Verdict & Team Alignment

Assign one of four standard verdicts:
1. **Strong Hire:** Exceptional autonomy, proven production code, strong system design, immediate value add.
2. **Hire:** Solid baseline, clear coachability, verified projects, manageable gaps.
3. **Conditional Hire (Trial / Milestone Intern):** Genuine potential and honesty, but noticeable technical/mathematical gaps or college attendance friction. Placed on milestone reviews.
4. **Reject:** Pervasive resume fabrications, refusal to admit unknowns, or passive reliance on AI without basic comprehension.

**Team Alignment Mapping (`{{TRACK_ALIGNMENT_MAP}}`):**
- Match the candidate's demonstrated strengths and work-authorization/logistics constraints to the most appropriate track and lead from `{{TRACK_ALIGNMENT_MAP}}`.
- Example structure:
  - *Core Backend / Web Track*: Structured software hygiene, deterministic CRUD endpoints, data pipeline sanitization, and UI integration.
  - *AI Systems / Applied ML Track*: Strong mathematical ownership, independent debugging stamina, and defensive prompt/agent engineering.
  - *Enterprise / Client Track*: Demonstrated production scale, autonomous command across inference/queues/APIs, and relevant regional work authorization.

---

## Phase 7: Clean Executive PDF Compilation Protocol

When delivering evaluation reports for executive review:
1. Compile into a publication-grade PDF using `markdown-pdf-publishing` via headless Chrome.
2. **Visual Hierarchy & Styling Rules:**
   - **Light Modern Header (No Dark Banners):** Use a clean white/light-slate header card (`#f8fafc` background, subtle border, colored top accent bar). Never use dark or black gradient containers.
   - **Readable Typography Floor:** Maintain body text at 9pt–9.5pt with line-height 1.45–1.5. Never compress text below 9pt.
   - **Sole Interviewer Attribution:** Attribute interviewers strictly to those who actively conducted the call (default `{{EVALUATOR_NAME}}`). Do not infer co-evaluators from team structure mentions.
   - **Suppress Browser Headers:** Always pass `--no-pdf-header-footer` to Chrome to prevent raw timestamps/URLs from appearing on margins.
3. **Strict 2-Page Document Architecture (Zero-Orphan Layout):**
   - **Page 1 Content:** Header Card, Executive Placement Callout Card, Section 1 (Candidate Profile Table), Section 2 (Forensic Resume & Smoke-Test Audit with Probes A–D).
   - **Page 2 Content (`page-break-before: always`):** Section 3 (Scenario Problem Solving), Section 4 (Standardized 7-Pillar Matrix Table), Section 5 (The Goods vs. The Bads 2-column grid), Section 6 (Action Directives Table), and Interviewer Sign-off Block.
   - **CSS Budget Rules to Prevent Orphan 3rd Pages:**
     - Tighten `@page` margin to `8mm 11mm 8mm 11mm`.
     - Set card padding to `6px 10px` on probes, table cells to `5px 8px`, and grid gap to `8px`.
     - Verify with `pdfinfo output.pdf | grep "Pages:"` that the output is strictly 2 pages before finishing.
4. Deliver directly to `{{OUTPUT_DIR}}/<Candidate_Name>_Interview_Evaluation.pdf`.
