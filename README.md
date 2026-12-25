# AI Skills

Curated, battle-tested Agent Skills by **Manish Bhat** for building high-craft software across **Antigravity**, **Claude Code**, **Codex**, **OpenCode**, and **Hermes Agent**.

## Skills

| Skill | Version | What it does |
| :--- | :---: | :--- |
| [`emotional-design`](./emotional-design) | `1.5.0` | Three-pillar UI/UX framework (**Visual**, **Emotional**, and **Environmental / Spatial Design**) for Next.js websites & web apps — includes WCAG 2.2 AA rules, 2-Click Rule, anti-reskin gate, interactive phase checkpoints, and automated `contrast.mjs` / `shoot.mjs` / `audit.mjs` QA scripts. Derived from and expanded upon `juliobsz`'s `awwwards` skill. |

## How to Use

### Option 1: Clone into your agent's skills folder
```bash
git clone https://github.com/mcspidey95/ai-skills.git
```

Copy the `emotional-design/` folder into the skills directory for your tool:
- **Claude Code:** `~/.claude/skills/emotional-design`
- **Codex:** `~/.codex/skills/emotional-design`
- **OpenCode / universal Agent Skills:** `~/.agents/skills/emotional-design`
- **Hermes Agent:** `~/.hermes/skills/creative/emotional-design`
- **Antigravity (project-level or global):** copy into your workspace's skills folder, or reference `emotional-design/SKILL.md` + `emotional-design/references/human-ux.md` directly in your prompt/project instructions.

### Option 2: Direct prompt hook (works in any coding agent)
Point your agent at `emotional-design/SKILL.md` and `emotional-design/references/human-ux.md` (plus your project's `DESIGN.md`) whenever building or redesigning frontend UI.

## Helper Scripts (`emotional-design/scripts/`)
Requires Node.js 20+:
- `contrast.mjs` — WCAG 2.2 AA hex-pair contrast checker (zero dependencies)
- `audit.mjs` — static build audit (SEO, landmarks, placeholders, copy tells)
- `shoot.mjs` — desktop/mobile/keyboard/reduced-motion screenshots, vitals, `axe-core`, `<12px` text, `<24px` target sizes, unlabeled icon buttons (requires `playwright` in the target project)
- `font.mjs`, `og.mjs`, `photos.mjs`, `serve.mjs` — self-hosted fonts, OG images, placeholder sheets, static server

## Credits & License
MIT License — see [`LICENSE`](./LICENSE).  
`emotional-design` is maintained by **Manish Bhat** and derived from `juliobsz`'s open-source `awwwards` skill, expanded with collaborative phase checkpoints, Environmental/Spatial Design, the 2-Click Rule, Emotional Product Levers, non-technical human UX, WCAG 2.2 AA compliance, and Next.js Web App architecture.
