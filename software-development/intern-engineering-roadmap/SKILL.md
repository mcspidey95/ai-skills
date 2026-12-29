---
name: intern-engineering-roadmap
description: "Use when creating engineering roadmaps and curricula."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [interns, roadmap, curriculum, training, engineering-standards, deliverables, gates]
    category: software-development
    related_skills: [prd-design-document, markdown-pdf-publishing, obsidian]
---

# Intern Engineering Roadmap & Curriculum Skill

Transform complex technical design documents (PRDs) and project goals into structured, phased **4-Week Engineering Roadmaps**, screen candidates with forensic smoke-tests, and mentor fresh engineering graduates from theory into disciplined, production-grade systems engineers.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{MENTOR_NAME}}`:** Mentoring lead name printed on roadmaps and review cards (e.g. `Alex Rivera`).
2. **Required — `{{VAULT_PATH}}`:** Absolute path to your Obsidian vault or documentation root (e.g. `/home/you/Documents/MyVault`).
3. **Required — `{{TASK_TRACKER_NAME}}`:** Project/task tracker used to cross-audit weekly logged work (e.g. `Linear`, `Jira`, `GitHub Projects`).
4. **Optional — `{{GATEWAY_CONTRACT_NAME}}`:** Name of your platform/service contract spec if using one (default `Internal Gateway`).
5. **Optional — `{{OUTPUT_DIR}}`:** Directory where final PDF roadmaps and review cards are saved (default `~/Desktop`).

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md`, then remove this entire section.

---

## When to Use

- User wants to screen and interview junior/intern candidates, smoke-testing resumes against claimed projects.
- User wants to break down a project or microservice into a multi-week assignment for interns or junior engineers.
- Creating an engineering curriculum that enforces testing discipline, scientific benchmarking, and Git hygiene.
- Setting up measurable pass/fail review gates with oral/written defense questions and live demo milestones.
- DO NOT use for self-contained technical specifications (use `prd-design-document`).

---

## Phase 0: Candidate Technical Interviewing & Resume Smoke-Testing

Before building roadmaps or assigning microservices, execute a forensic technical evaluation to separate authentic builders from resume-padders and passive copy-pasters:

### 1. Resume Forensic Smoke-Testing
- **Individual Contribution vs. Pre-Existing Code**: Probe claimed projects to isolate the candidate's exact code from group or pre-existing code. Ask: *"What did you build from scratch versus configuring parameters in an existing repo?"* (e.g. running a simulation versus authoring the engine).
- **Mathematical & Algorithmic Core Probe**: Probe how they solved balance or calculation bugs in their projects. If a candidate claims a simulation or data project, ask for the exact mathematical logic (e.g. multipliers, variance). Stalling or admitting *"we didn't fix it in the end"* signals shallow ownership.
- **Edge-Case Stress Testing**: On utility projects (e.g. CSV attendance analyzers), ask how they handle messy data: mixed date formats (`DD/MM/YYYY` vs `MM/DD/YYYY`), null values, and cross-midnight shifts. Legitimate developers cite explicit parsing strategies; tutorial copy-pasters freeze.
- **Short-Stint Calibration (1-Month Internships)**: Differentiate observational training (learning DSA queues, shadowing desks) from shipping production code. Value honest transparency over inflated claims.
- **Buzzword Sniffing (Rust, Svelte, GenAI)**: When exotic languages or frameworks appear as "introductory familiarity", test whether it reflects genuine technical curiosity (e.g. explaining Rust's ownership/borrowing model) or resume keyword stuffing.

### 2. Scenario-Based First-Principles Testing
- **Physical Application Layer (The Food Delivery Test)**: Present an unscripted real-world flow: *"Before charging a customer for a food order, what backend checks must execute?"*
  - *High Intuition*: Checks real-world physical constraints: kitchen open status, live item stock, delivery radius feasibility, and duplicate idempotency.
  - *Textbook Trap*: Retreats into isolated network definitions (HTTP verbs, bank PINs) without considering real-world business constraints.
- **Zero-Tutorial Codebase Onboarding**: Ask how they navigate an unfamiliar repository with only a raw README and no video tutorials. Look for structured diagnostic habits: reading macro goals, modular functional decomposition, deterministic local bug reproduction, stack trace inspection, and step assertions.

### 3. AI Literacy: Lever vs. Intellectual Crutch
- Ask how they use AI coding assistants in daily coding.
- **The Velocity Multiplier**: Uses AI to draft boilerplate, write test fixtures, and explain regex, but verifies logic line-by-line.
- **The Intellectual Crutch**: Defers complex bugs to LLM prompts blindly. When the AI hallucinates or fails to solve the math, the candidate stalls completely. Look for test-driven development (TDD) instincts.

### 4. Institutional Logistics & Startup Intensity
- **University Attendance Policies (The 75% Trap)**: For active undergraduates (where many universities mandate 75% classroom attendance), verify whether off-campus internships require college NOCs (frequently restricted to final year). If restricted, calibrate for part-time (20h/week) remote arrangements or vacation sprints before issuing offers.
- **Startup Intensity Alignment**: Set explicit expectations on team velocity, overtime sprints during releases, and occasional weekend ship windows, and gauge candidate receptiveness.

### 5. The Reverse-Interview Curiosity Gate
- Hand over the floor to the candidate.
- *High Agency*: Asks about architecture, AI models in production, deployment pipelines, or business models.
- *Low Agency*: Says *"No questions, everything is clear"* or focuses solely on administrative topics (stipend, certificates).

---

## Phase 1: The Clarification Gate (MANDATORY)

Before building the curriculum or assigning work, check for the **5 Essential Team & Project Context Anchors**. If any are missing, **STOP immediately and ask the user to clarify**:

1. **Assigned Personnel & Skill Baseline:** Who are the interns/juniors (names, background, current skill gaps e.g. lack of DB/Git knowledge, copy-pasting from LLMs without understanding)?
2. **Target Project & Reference PRD:** What system, microservice, or repo are they building (link to design doc)?
3. **Timeline & Duration:** What is the sprint duration (e.g. 2 weeks, 4 weeks / 1 month)?
4. **Division of Labor:** How should technical responsibilities be split (e.g. Intern A on API/DB/Regex vs. Intern B on AI Models/Media Processing)?
5. **Tooling & Platform Standards:** What tools must they use (GitHub/Bitbucket, Git Bash, IDE, SSH keys, specific username formats)?

---

## Phase 2: The Anti-Zombie Engineering Standard

Every generated roadmap must open with the **Three Professional Principles** that eliminate academic bad habits:

1. **No Vague Statements:** Ban statements like *"the model is bad"* or *"this library is not working"*. Interns must state: exact input, expected output, actual output, error traceback, and quantitative metrics (Word Error Rate %, Character Error Rate %, latency in ms, RAM in MB).
2. **The Scientific Method:** Every model or architecture choice must be defended with data from a fixed, ground-truth benchmark suite (`/test_suite/`).
3. **No Code Without Tests:** Code is not complete when it runs once on a developer's machine. It is complete when automated unit tests verify edge cases under stress.

---

## Phase 3: The 4-Week Milestone Framework

Structure the roadmap across four progressive, gated phases:

### Week 1: Architecture Study & Regulatory Comprehension
- **Focus:** Reading the master PRD end-to-end, understanding relevant privacy laws (e.g. GDPR, HIPAA, DPDP Act), and studying failure modes of naive systems (e.g. cosmetic highlight boxes vs binary stream redaction).
- **Activities:** Engineering notebook keeping, research on unfamiliar terms.
- **Gate 1 (Oral & Written Defense):** A 10-question evaluation testing deep comprehension of the architecture, checksums, binary stream purging, and the 3 `{{GATEWAY_CONTRACT_NAME}}` enforcements. Interns cannot touch code until Gate 1 is passed.
- **Gate 1 Evaluation Protocol:**
  1. *Per-Question Accounting:* Log candidate response, lead feedback/corrections, and numerical score (out of 10) for every question.
  2. *Conceptual vs Mathematical Mechanics:* Strictly probe low-level implementation logic (e.g. exact modulo-10 doubling or permutation tables for checksums, quadratic $O(n^2)$ self-attention scaling for LLM large-doc failure). Interns frequently pass macro-architecture while completely skipping assigned mathematical algorithms.
  3. *Outcome Grading & Retest Gating:*
     - **Pass (>=80%)**: Full sign-off to begin Week 2 benchmarking.
     - **Conditional Pass (70–79%)**: High-level mastery proven; minor algorithmic gaps submitted asynchronously via message/walkthrough before Week 2 sign-off.
     - **Conditional Retest (<70%)**: Critical gaps in core assigned logic (e.g. zero algorithm prep); immediate re-study period followed by a mandatory oral re-defense of missed questions.
     - **Explicit Multi-Try Clearance Accounting**: Whenever a candidate clears a gate on a re-evaluation or second attempt, the milestone MUST be explicitly recorded as **Passed on 2nd Try (NOT on 1st try)** across all candidate dossiers and roadmap tracking tables. Never conflate a second-chance clearance with a clean first-try pass, as doing so distorts candidate trajectory auditing and masks initial lack of preparation.
  4. *Black-Box Algorithm Verification Testing Discipline:*
     - When evaluating candidate understanding of deterministic algorithms (such as Luhn mod-10 credit card checks or Verhoeff $D_5$ check-digit validation), reject naive test proposals using arbitrary dummy sequences (e.g. `123456789012`).
     - Enforce the two-part verification standard:
       1. **Positive Baseline Test**: Pass an *actual, known-valid identifier* locally (must evaluate to `True`/Valid).
       2. **Negative Mutation/Transposition Test**: Alter or transpose adjacent digits of that known-valid identifier (must evaluate to `False`/Invalid).
  5. *Evidence Grounding:* Hyperlink raw audio recordings and transcripts directly in candidate dossiers (`People/<Name>.md`) and roadmap summary tables (`Projects/<Project>-Intern-Curriculum-and-Roadmap.md`).

### Week 2: Ground-Truth Test Suite & Scientific Model Benchmarking
- **Focus:** Eliminating guessing by teaching empirical benchmarking.
- **Activities:**
  1. Building a fixed ground-truth test suite (`/test_suite/`) with clean documents, noisy camera photos, and noisy audio clips paired with word-for-word `.txt` ground truths.
  2. Dividing research streams:
     - *Intern A:* Benchmarks legacy OCR (Tesseract) against modern deep-learning ONNX OCR and layout models; implements deterministic checksums (Verhoeff, Luhn).
     - *Intern B:* Benchmarks autoregressive Whisper against non-autoregressive models for word timestamps; benchmarks static NER against zero-shot encoder models.
- **Gate 2 (Benchmark Defense):** Formal deliverable `BENCHMARK_FINDINGS.md` with quantitative comparison tables proving model choices.

### Week 3: Git Hygiene, IDE Setup & Core Implementation
- **Focus:** Setting up professional engineering workflows.
- **Activities:**
  1. Git Bash / SSH setup, generating Ed25519 SSH keys, configuring usernames using the team standard (`firstname + initial`, e.g. `alexr`, `samk`).
  2. Branch protection: feature branches only (`feature/<name>-<topic>`), pull requests required.
  3. Core implementation split across streams:
     - *Intern A:* FastAPI skeleton, async database connection, tenant profiles CRUD, Layer 1 Regex and Checksum engine, `X-Tenant-ID` header handling.
     - *Intern B:* OCR wrapper class, Zero-Shot NER wrapper class, binary PDF redactor (e.g. PyMuPDF), audio waveform bleeping with `pydub`.
- **Gate 3 (Pull Request Code Review):** Strict code review checking type annotations, error handling (no `except: pass`), and zero hardcoded secrets.

### Week 4: Gateway Integration, Adversarial QC & Live Demo
- **Focus:** Contract compliance, automated testing, and final release.
- **Activities:**
  1. Implementing the standardized `{{GATEWAY_CONTRACT_NAME}}` `definitions.py` contract (`SERVICE_METADATA`, `resource_profile`, `TOOLS_MANIFEST` with sync vs async execution modes).
  2. Implementing the Adversarial Diff Quality Control loop.
  3. Writing an automated `pytest` suite testing checksums, vector PDF erasure, audio timestamp bleeping, and tenant whitelists.
- **Gate 4 (Live End-to-End Demo):** Interns demonstrate live execution processing real-world artifacts (whiteboard photo, meeting audio) and responding to mock gateway requests.

---

## Phase 4: Vault Ingestion & PDF Export

1. **Vault Persistence:**
   Save the roadmap to `{{VAULT_PATH}}/Projects/<Project>-Intern-Roadmap-and-Guide.md` with complete YAML frontmatter (`tags: [project/work, work, training, interns, roadmap]`).
2. **Modern PDF Compilation:**
   Invoke `markdown-pdf-publishing`:
   - Inject **Plus Jakarta Sans** and **JetBrains Mono**.
   - Render the Executive Cover Header (Mentoring Lead: `{{MENTOR_NAME}}`, Assigned Engineers, Target Date, Project).
   - Render the **4-Week Milestone Roadmap Table** with colored pill badges (`GATE 1: DEFENSE`, `GATE 2: REPORT`, `GATE 3: CODE PR`, `GATE 4: LIVE DEMO`).
   - Render the stacked Work Breakdown flowchart (Intern A Stream vs. Intern B Stream).
   - Ensure all Markdown lists have empty blank lines before item 1.
   - Deliver final PDF to `{{OUTPUT_DIR}}/<Project>_Intern_Roadmap_and_Guide.pdf`.

---

## Phase 5: Longitudinal Performance Audits & Report Cards

When assessing intern progress over time (e.g. bi-weekly or mid-internship reviews), do not rely on impressionistic feedback or high chat activity. Execute a structured 4-pillar audit:

### 1. Multi-Channel Evidence Harvesting
- **Cross-Reference Group Chats & DMs:** Audit both the team group chat and 1:1 DMs (checking both `@lid` and phone JIDs where relevant). Trace when tasks were assigned vs when deliverables were actually submitted.
- **Inspect the Raw Deliverables:** Never judge an intern by message promises or slide summaries alone. Extract and inspect their actual work artifacts (`.docx`, `.xlsx`, `.py`, `.json`, `.zip`).
- **Headless Office Extraction:** Convert legacy presentations (`.ppt`) to PDF using `libreoffice --headless --convert-to pdf <file.ppt> --outdir /tmp/` and parse with `pdftotext` to evaluate technical substance versus slide decoration.

### 2. Four-Dimensional Evaluation Matrix
Evaluate each intern across four objective dimensions:
1. **Operational Drive & Throughput:** Willingness to handle tedious real-world tasks (dataset cleaning, group configuration, QA logging, physical system testing).
2. **Syntactic & Architectural Rigor:** Validation discipline. Do they write valid ASCII JSON with strict schemas, or do they produce unvalidated Word smart quotes and broken syntax? Do they apply negative prompt constraints (`Do not modify...`)?
3. **Professional Document Hygiene:** Did they edit template placeholders (`[Enter Your Name Here]`), check verification boxes, format headers properly, and exclude heavy model weights/caches from code zip archives?
4. **Communication & Autonomy:** Are they asynchronous-first (clear error logs, attempted fixes, concise updates), or are they call-dependent? Do they retain verbal instructions from meetings under fatigue? Are they proactive, or do they wait to be nudged?

### 3. Archetype Diagnosis & Longitudinal Scoring (Out of 10)
- **Identify the Archetype:** Identify the intern's natural operating mode (e.g. the *Forward Scout / Operator* who hustles through messy tasks but cuts syntactic corners, versus the *Staff Architect / Draftsman* who writes pristine schemas and slides but lacks operational momentum).
- **Quantify Trait Evolution:** Compare their Day 1 baseline against current capability. Report an overall score out of 10 backed by concrete artifact citations, goods, bads, and a targeted 3-point prescription roadmap to break recurring failure modes.
- **Synchronize Second Brain Dossiers:** Persist audit findings into their personal dossier in `{{VAULT_PATH}}/People/<Name>.md` under `## Longitudinal Performance Audit`.

### 4. High-Level Sanitized Performance Reports (Individual Standalone Protocol)
When presenting intern evaluations to leadership, mentors, or external stakeholders:
- **In-Flight Sprint Exclusion Rule:** Never attempt to generate or update a report card for the currently active, in-flight sprint/week until its assigned deliverables and defense gates are fully concluded. An update requested mid-sprint evaluates the *completed prior week / milestone window* (e.g. evaluating Week 1 Gate 1 Defense while Week 2 Benchmarking remains in progress).
- **Weekly Learning Presentations (PPT) Grading Protocol:** When interns submit weekly learning PPTs in team groups:
  1. *Visual Hierarchy & Contrast:* Evaluate layout balance, slide typography, and comparative contrast (e.g. two-column cards contrasting cosmetic overlays against true stream purging).
  2. *Intellectual Transparency vs. Bluffing:* Explicitly reward candidates who honestly tag unverified, ambiguous, or unconfirmed PRD points as "TO CONFIRM" instead of faking comprehension.
  3. *Presentation Discipline:* Deduct points for skipping weekly submissions, even if rolled into subsequent slide decks.
  4. *Weekly Ingestion & Tracker Audit Rhythm:* Cross-audit each weekly progression PPT directly against the intern's weekly logged work in `{{TASK_TRACKER_NAME}}`, then issue a structured performance report card before the new sprint week. Never grade presentation slides in isolation without verifying actual task logs.
- **Strictly Separate Individual Reports (One File Per Intern):** Never bundle multiple interns into a single monolithic document unless explicitly requested. Each intern must have their own self-contained, balanced 1-page report (`<Name>_Performance_Review.pdf`) that can be shared or reviewed independently without cross-contaminating feedback.
- **Two-Tiered Report Pairing (High-Level Summary + Detailed Audit):** When delivering comprehensive evaluations, generate two complementary standalone artifacts per intern:
  1. *High-Level Review (1-Page)*: Sanitized of internal project names and client jargon for high-level management and stakeholder consumption.
  2. *Detailed Comprehensive Report (2-Pages)*: Full project-by-project technical audit citing concrete deliverables, PRDs, datasets, and bug registers.
  *Critical Requirement:* Both tiers MUST share the exact same standardized competency pillars and identical mathematical scoring to avoid conflicting assessments.
- **Strict Mathematical Score Consistency:** The Overall Score in the candidate header badge MUST mathematically equal the exact arithmetic average of the scored competency rows in the benchmark table ($\sum \text{scores} / N$). Never display an overall score that deviates from the calculated average of the underlying table rows.
- **Cohort Metric Uniformity (Identical Evaluation Pillars):** Every candidate in a cohort must be evaluated across the exact same standardized set of competency categories in the exact same sequence (e.g. the 6 standard pillars: Execution Velocity, Practical Problem-Solving, Data Modeling & Syntax, Proactivity & Self-Starter Drive, Time Management & Pacing, Communication & Polish). Individual candidate differences must be reflected in the assigned rating and specific qualitative evidence, NEVER by adding, dropping, or renaming competency rows between peers.
- **Zero "HR" Branding or Administrative Jargon:** Never label documents as "HR Reports", "HR Review", or include HR-specific sign-off slots. Use neutral, authoritative engineering titles: *"High-Level Performance Report"* or *"Engineering Mentorship Review"*.
- **Scrub Internal Project Codenames (Anti-Trivialization):** Completely remove specific internal microservices, client brand names, and niche tool names. Non-technical reviewers lack project context and frequently succumb to *trivialization bias* (assuming complex data wrangling or infrastructure tasks are trivial manual work).
- **Map onto Core Engineering Values:** Translate operational actions into six universal competencies:
  1. *Execution Velocity & Workload Volume* (stamina on repetitive/heavy setup tasks, output rate).
  2. *Time Management & Scope Estimation* (daily pacing, workload calibration, preventing late-night crunching).
  3. *Operational Problem-Solving* (business-layer intuition, edge-case recognition, physical constraints).
  4. *Data Modeling & Syntactic Accuracy* (schema discipline, validation habits, code hygiene).
  5. *Autonomy, Proactivity & Self-Starter Drive* (proactive vs waiting to be spoonfed, async-first vs call-dependent).
  6. *Receptiveness & Learning Trajectory* (growth delta from Day 1 to current review, openness to critique).
- **Symmetric Con-to-Competency Mapping Rule:** Every critical weakness called out in the qualitative "Areas for Growth (The Bads)" MUST have an explicit, corresponding graded row in the Performance Competency Benchmark table. Never leave a major qualitative con unreflected in the quantitative scorecard.
- **Strict 1-Page Vector Layout (ReportLab):**
  - Calibrate font sizes (title 15pt, headings 9–11pt, body 7.8–8.2pt) and table paddings (3–4pt) so the entire report fits cleanly onto exactly 1 page (letter/A4) with zero overflow and zero awkward bottom whitespace.
  - Structure:
    1. Minimalist header banner with candidate and mentor (`{{MENTOR_NAME}}`) meta.
    2. Candidate score badge with overall score (`X.X / 10`) and performance grade (`B+`).
    3. Three color-coded evaluation cards: Emerald Green for Core Strengths (The Goods), Amber/Warm Yellow for Areas for Growth (The Bads), and Slate Blue for Trajectory & Evolution.
    4. 6-row Performance Competency Benchmark table with colored rating pills (High, Developing, Needs Attention/Critical Focus) and concrete evaluator observations.
    5. 3-point Next-Phase Growth Directives.
    6. Compact Mentor Reviewer sign-off block.
  - Deliver directly to `{{OUTPUT_DIR}}/<Name>_Performance_Review.pdf` for review before external dispatch.

---

## Pitfalls

- **Mid-Sprint In-Flight Evaluation Fallacy:** Never attempt to score or grade the currently active, incomplete sprint. Mid-sprint updates evaluate the completed prior week / review gate milestone.
- **Mathematical Score Discrepancy Trap:** Never display an overall score badge that contradicts the arithmetic average of the underlying competency table rows ($\sum \text{scores} / N$).
- **Asymmetric Cohort Competency Schema Trap:** Never use different competency metrics or row counts for different members of the same cohort.
- **The High-Chat-Volume Illusion:** Never mistake frequent messaging or late-night message timestamps for technical quality. Always inspect the raw code/data artifacts.
- **Reviewing PPTs in Isolation Without Task Log Audits:** Evaluating weekly learning presentations on slide polish alone without auditing logged work entries in `{{TASK_TRACKER_NAME}}` allows inflated slide claims to pass undetected. Always cross-reference slides against system work records.
- **The Quiet Intern Blind Spot:** Do not mistake silence for incompetence or mastery. Give quiet interns unambiguous deliverable deadlines and public ownership.
- **Abstract vs Business Layer Disconnect:** Force interns to account for physical constraints (hours, stock, delivery radius) rather than retreating into textbook abstractions.
- **The Unchecked Template Header Trap:** Treat leftover placeholders (`[Enter Your Name Here]`) or unchecked verification boxes as a hygiene failure.
- **The Project Jargon & Trivialization Bias Trap:** Never forward raw internal microservice codenames or tool commands to non-technical stakeholders; translate into universal engineering competencies.
- **Multi-Candidate Bundling Trap:** Never merge evaluations of multiple candidates into a single combined PDF document unless explicitly requested.
- **The "HR Label" Stigma:** Frame reports strictly as *"High-Level Performance Report"* or *"Engineering Mentorship Review"*.
- **Asymmetric Con-to-Competency Omission:** Every major narrative flaw must correspond to a graded competency row.
- **The Passive Intern Spoonfeeding Trap:** Have passive interns maintain and submit their own daily task proposal every morning before work begins.
- **The Retest Conflation Trap:** Log re-defense outcomes explicitly as `Conditional Pass on 2nd Try (Failed 1st Try with X/100)`.
- **The Dummy Sequence Test Illusion:** Verify checksum algorithms with both a known valid identifier (positive test) and a mutated/transposed variation (negative test).
- **The AI Intellectual Crutch Trap:** Require manual problem-decomposition and test assertions before AI code generation.
- **The Undergraduate Attendance Lock-in Trap:** Verify institutional NOC and attendance policies (e.g. mandatory 75% attendance) before extending full-time offers to active undergraduates.
- **The Collaborative Code Attribution Trap:** Probe individual authorship and exact mathematical/bug-fix logic to distinguish core authors from secondary contributors.
