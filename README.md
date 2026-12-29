# AI Skills

A curated collection of **32 Agent Skills** by **Manish Bhat** for **Antigravity**, **Claude Code**, **Codex**, **OpenCode**, and **Hermes Agent**.

## Self-Onboarding Template Model

Skills that depend on personal paths, hosts, accounts, or team conventions ship as clean, leak-free templates with:
- A **Setup Questionnaire** right at the top of `SKILL.md` (Required vs Optional items).
- Consistent `{{PLACEHOLDER}}` tokens inline and `[MISSING: ...]` blocks for optional sections.
- **Universal skills** that work out of the box carry **no** artificial questionnaire or blanks.

When importing a templated skill, tell your agent: *"Onboard this skill with me."* It asks the questions once, replaces every `{{PLACEHOLDER}}` and `[MISSING: ...]` block, verifies zero markers remain, deletes the Setup Questionnaire section, and saves your finalized `SKILL.md`.

> **Upgrade note:** Because onboarding edits your local `SKILL.md` directly and deletes the Setup Questionnaire, pulling a major upstream version bump later will not cleanly fast-forward over your personalized copy. Re-run onboarding on major upgrades or diff the template changes manually.

---

## Skills Catalog (32)

### Creative (3)
| Skill | Version | Mode | License | What it does |
| :--- | :---: | :---: | :---: | :--- |
| [`creative/emotional-design`](./creative/emotional-design) | `2.0.0` | Universal | MIT | Cross-platform UI/UX hub (**Visual**, **Emotional**, **Environmental / Spatial**) for web apps, showcase/portfolio sites, mobile/Android, and desktop apps — platform routing, `cook`/judge loop (capped), motion anti-slop, optional retention psychology, WCAG 2.2 AA, 2-Click Rule, and QA scripts (`contrast.mjs`, `shoot.mjs`, `audit.mjs`). |
| [`creative/3d-shorts`](./creative/3d-shorts) | `1.0.0` | Universal | MIT | Code-first 3D shorts via Three.js + headless Chrome/CDP frame QA + REAS style extraction (10–15s test clip first), shot-director blocking, free HDRIs/PBR/GLBs, and critique pass — no Blender required. |
| [`creative/motion-video`](./creative/motion-video) | `1.0.0` | Universal | MIT | 2D motion graphics, product launch clips (angled 3D web-app flyovers), and 60s explainers — named motion recipes, anti-slop bans, beat-sync (`librosa`), and fresh-eyes review (pairs with `manim-video`). |

### Autonomous AI Agents (2)
| Skill | Version | Mode | License | What it does |
| :--- | :---: | :---: | :---: | :--- |
| [`autonomous-ai-agents/antigravity-cli`](./autonomous-ai-agents/antigravity-cli) | `2.0.0` | Templated | MIT | Cost-saving delegation playbook for Antigravity CLI (`agy`), model escalation ladder, optional OpenAI-compatible shim, quota visibility, and IDE sync rules. Derived from Hermes Agent optional `antigravity-cli`. |
| [`autonomous-ai-agents/hermes-host-operations`](./autonomous-ai-agents/hermes-host-operations) | `1.0.0` | Templated | MIT | Health/RAM audits, post-update plugin bloat checks, model & auxiliary routing, active-standby failover, cost accounting, and capability decommissioning for self-hosted Hermes nodes. |

### Note-Taking (1)
| Skill | Version | Mode | License | What it does |
| :--- | :---: | :---: | :---: | :--- |
| [`note-taking/obsidian`](./note-taking/obsidian) | `2.0.0` | Templated | MIT | Obsidian second-brain engine: deduplication-first search, domain clustering, frontmatter invariants, People Wiki workflow, scratchpad isolation, vault audits, and meeting grounding. Derived from Hermes Agent bundled `obsidian`. |

### Research — People Intelligence Suite (8)
Start with [`research/person-intelligence`](./research/person-intelligence) — a lightweight master router that loads one narrow child skill for quick asks, or chains all 4 core skills + self-mirror coaching when you ask to **"deep analyze \<person\>"**.

| Skill | Version | Mode | License | Command / Use Case |
| :--- | :---: | :---: | :---: | :--- |
| [`research/person-intelligence`](./research/person-intelligence) | `1.0.0` | Templated | MIT | **Master router.** `"deep analyze <person>"` runs full 7-section dossier; narrow phrases load a single skill below. |
| [`research/chat-profiler`](./research/chat-profiler) | `1.0.0` | Templated | MIT | `"profile <person>"` — 5-layer idiolect & YAML communication fingerprint. |
| [`research/relational-intent-decoder`](./research/relational-intent-decoder) | `1.0.0` | Universal | MIT | `"decode <person>"` — effort balance, subtext, warmth vs banter, unstated agendas. |
| [`research/chat-safety-forensics`](./research/chat-safety-forensics) | `1.0.0` | Templated | MIT | `"safety check <person>"` — impersonation/scam shifts, manipulation/DARVO, distress markers. |
| [`research/persona-mimic`](./research/persona-mimic) | `1.0.0` | Templated | MIT | `"reply as <person>"` — authentic voice emulation & audience calibration. |
| [`research/communication-coach`](./research/communication-coach) | `1.0.0` | Universal | MIT | `"coach my draft"` — polish outgoing messages without sounding robotic or over-explaining. |
| [`research/social-wingman`](./research/social-wingman) | `1.0.0` | Universal | MIT | `"wingman <person>"` — flirting, dating pacing, reciprocity, meetup framing. |
| [`research/tactical-negotiator`](./research/tactical-negotiator) | `1.0.0` | Templated | MIT | `"negotiate <person>"` — calibrated questions, mirroring, labels, zero-apology boundaries. |

### Research — General (2)
| Skill | Version | Mode | License | What it does |
| :--- | :---: | :---: | :---: | :--- |
| [`research/deep-research`](./research/deep-research) | `2.0.0` | Universal | MIT | Cited research & synthesis workflow with source ledger scripts (`sources.py`). Derived from Hermes Agent bundled `grounded-citations`. |
| [`research/business-idea-evaluator`](./research/business-idea-evaluator) | `1.0.0` | Templated | MIT | Vet SaaS/product ideas against bootstrap lifestyle and personal-fit criteria. |

### DevOps & Systems (4)
| Skill | Version | Mode | License | What it does |
| :--- | :---: | :---: | :---: | :--- |
| [`devops/android-automation`](./devops/android-automation) | `1.0.0` | Templated | MIT | Android device automation and diagnostics over ADB (USB/wireless/UI checks). |
| [`devops/arch-linux-administration`](./devops/arch-linux-administration) | `1.0.0` | Templated | MIT | Arch Linux hardware, kernel/Wi-Fi troubleshooting, AUR updates, and multi-boot USB references. |
| [`devops/database-operations`](./devops/database-operations) | `1.0.0` | Universal | MIT | Inspect, clone, verify, and safely migrate live databases. |
| [`devops/linux-reinstall-backup`](./devops/linux-reinstall-backup) | `1.0.0` | Universal | MIT | Pre-reinstall audit, bloat cleanup, service tracing, and portable config archiving. |

### Productivity (4)
| Skill | Version | Mode | License | What it does |
| :--- | :---: | :---: | :---: | :--- |
| [`productivity/consulting-slide-design`](./productivity/consulting-slide-design) | `1.0.0` | Templated | Apache-2.0 | Consulting-grade slide deck design standards. Derived from Nous Research templates. |
| [`productivity/markdown-pdf-publishing`](./productivity/markdown-pdf-publishing) | `1.0.0` | Templated | MIT | Compile Markdown documents with diagrams into branded PDFs (`compile_corporate_pdf.py`). |
| [`productivity/personal-finance`](./productivity/personal-finance) | `1.2.0` | Templated | MIT | Expense tracking, net worth, budgets, mutual fund XIRR reference, and Fold/Splitwise MCP helper. |
| [`productivity/technical-interview-evaluator`](./productivity/technical-interview-evaluator) | `1.0.0` | Templated | MIT | Evaluate technical interview recordings and verify resume claims with structured scorecards. |

### Software Development (2)
| Skill | Version | Mode | License | What it does |
| :--- | :---: | :---: | :---: | :--- |
| [`software-development/intern-engineering-roadmap`](./software-development/intern-engineering-roadmap) | `1.0.0` | Templated | MIT | Structured engineering onboarding roadmaps and learning curricula. |
| [`software-development/prd-design-document`](./software-development/prd-design-document) | `1.0.0` | Templated | MIT | Draft PRDs, product plans, and engineering technical specs. |

### Social Media (2)
| Skill | Version | Mode | License | What it does |
| :--- | :---: | :---: | :---: | :--- |
| [`social-media/discord-automation`](./social-media/discord-automation) | `1.0.0` | Templated | MIT | Read, archive, and draft replies for Discord DMs with safety guardrails. |
| [`social-media/whatsapp-automation`](./social-media/whatsapp-automation) | `1.0.0` | Templated | MIT | WhatsApp search, history reads, and message workflows via a linked-device bridge. Derived from Hermes Agent / MIT base. |

### Media, Gaming & Web (4)
| Skill | Version | Mode | License | What it does |
| :--- | :---: | :---: | :---: | :--- |
| [`media/gif-search`](./media/gif-search) | `1.2.0` | Universal | MIT | Search and download GIFs via KLIPY API with Tenor & keyless web fallbacks. Derived from Hermes Agent optional `gif-search`. |
| [`media/stremio`](./media/stremio) | `1.0.0` | Templated | MIT | Query and control Stremio on demand. |
| [`gaming/valorant-analysis`](./gaming/valorant-analysis) | `1.0.0` | Templated | MIT | Launch Valorant and analyze match telemetry/coaching metrics via Tracker.gg. |
| [`web/dynamic-web-scraping`](./web/dynamic-web-scraping) | `1.1.0` | Universal | MIT | Scrape dynamic SPAs into reusable zero-token scripts. |

---

## How to Install

```bash
git clone https://github.com/mcspidey95/ai-skills.git
```

Copy any `<category>/<skill-name>` folder into your agent's skills directory:
- **Claude Code:** `~/.claude/skills/<skill-name>`
- **Codex:** `~/.codex/skills/<skill-name>`
- **OpenCode / universal Agent Skills:** `~/.agents/skills/<skill-name>`
- **Hermes Agent:** `~/.hermes/skills/<category>/<skill-name>`
- **Antigravity:** `~/.gemini/skills/<skill-name>` (or reference `SKILL.md` directly)

## Credits & License

Individual skills retain their respective upstream attributions (`derived_from` in frontmatter):
- **`emotional-design`:** Maintained by **Manish Bhat**; derived from `juliobsz`'s open-source `awwwards` skill (MIT), incorporating distilled workflows inspired by `Leonxlnx/cook` (MIT), `Tejashmakwana/motionmaxxing` (Apache-2.0), `pritamux/ui-perspective-shots` (MIT), and Tim Gabe's retention frameworks.
- **`3d-shorts`:** Authored by **Manish Bhat**; distilled from `CloudAI-X/threejs-skills` (MIT), `bradautomates/claude-video` `skills/watch` (MIT), `JuneYaooo/rea-video` (Apache-2.0), and `AustinZ21/cinematic-skills` Shot Director (MIT).
- **`motion-video`:** Authored by **Manish Bhat**; distilled from `Vincentwei1021/video-shotcraft` (Apache-2.0), `JuneYaooo/rea-video` (Apache-2.0), `Tejashmakwana/motionmaxxing` (Apache-2.0), `Leonxlnx/cinetic` (MIT), `petergyang/video-explainer` (MIT), and `pritamux/ui-perspective-shots` (MIT). Links upstream to `lemomo-ai/lemo-opuscar` without redistributing its CC BY-NC 4.0 docs.
- **`obsidian`**, **`deep-research`** (from `grounded-citations`), **`antigravity-cli`**, **`gif-search`:** Substantially rewritten by **Manish Bhat** from Hermes Agent originals (MIT).
- **`consulting-slide-design`:** Derived from Nous Research templates (`Apache-2.0`).
- **`whatsapp-automation`:** Extended by **Manish Bhat** (MIT).
- All remaining original skills are MIT-licensed — see [`LICENSE`](./LICENSE).
