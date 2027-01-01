---
name: antigravity-cli
description: "Use when delegating heavy coding or research to agy."
version: 2.0.0
author: Manish Bhat
derived_from: "Hermes Agent optional `antigravity-cli` skill (MIT), rewritten into a delegation playbook and quota/shim guide."
license: MIT
metadata:
  hermes:
    tags: [antigravity, agy, delegation, cost-saving, coding, google-ai-pro]
---

# Antigravity CLI Delegation

Delegate multi-file coding, refactoring, testing, debugging, and long-form synthesis to Antigravity CLI (`agy`) using an existing Google AI Pro quota instead of burning per-token API spend.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{AGY_WRAPPER}}`:** What command wraps `agy` on your system (e.g. `agy` directly, or a helper wrapper like `my-agy`)?
2. **Required — `{{DEFAULT_MODEL}}`:** What is your default model for normal delegated coding (e.g. `gemini-helium-high`)?
3. **Required — `{{MODEL_LADDER}}`:** What escalation ladder and disallowed providers do you enforce (e.g. default -> complex -> hardest; never xAI)?
4. **Optional — `{{FALLBACK_PROVIDER}}`:** If your `agy` quota hits 429/0%, which backup provider/model should the agent use?
5. **Optional — `{{SHIM_PORT}}`:** If you run an OpenAI-compatible `agy-shim` HTTP service for Hermes fallback, what port/systemd unit name (e.g. `127.0.0.1:8897`, `agy-shim.service`)? (Leave blank if CLI-only.)
6. **Optional — `{{WORKSPACE_PATHS}}`:** Which workspace directories should stay synced with `~/.gemini/skills/<name>/` and `GEMINI.md` (e.g. `~/projects/personal`, `~/projects/work`)? (Leave blank if not syncing Antigravity IDE.)
7. **Optional — `{{GPU_HARDWARE}}`:** What local GPU/VRAM limit applies before offloading ML jobs to Colab/cloud (e.g. `RTX 3050 Ti 4 GB VRAM`)?

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain, then remove this entire section.

---

## When to Use
Any coding/development task — building code, running scripts, multi-file changes, refactors, tests, debugging, or new project scaffolding — unless it is trivially simple.

**Threshold:** If it takes more than ~2–3 tool calls, ~50 lines, or iterative debugging, delegate to `{{AGY_WRAPPER}}`. If it is a single command, one-liner, or isolated quick edit, do it directly (`agy` startup is ~15–30s per call). **Count the whole task, not each edit:** a run of small 3–10 line patches across several files plus build/verification is still one multi-file coding task and belongs in a single delegation brief.

Also good for: long-form doc generation, research synthesis, and batch summarization.

## When NOT to Use
- Trivial one-liners, single commands, or truly isolated quick edits.
- Live short security/approval lease windows where the fix is already designed — patch directly so startup overhead does not burn the lease.
- Vision tasks (if your shim drops image payloads).
- Anything needing mid-run interactive user approval (`agy` runs unattended).
- Heavy GPU/ML jobs beyond `{{GPU_HARDWARE}}` (offload to cloud GPU / Colab).

## Delegation Wrapper

```bash
{{AGY_WRAPPER}} "<task>" --dir <path> [--model <model>] [--mode auto|plan] [--json]
```

- `--dir`: working directory (`agy` edits files directly there).
- `--mode auto`: writes files unattended (with skip-permissions).
- `--mode plan`: read-only analysis, no edits.
- `--json`: returns `{response, usage, duration_seconds, num_turns}`.

## Model Ladder

Configured rule: `{{MODEL_LADDER}}`
- Default model: `{{DEFAULT_MODEL}}`
- Fallback when quota is exhausted: `{{FALLBACK_PROVIDER}}`

Check available models anytime with `agy models`.

## OpenAI-Compatible Shim (Optional)

If exposing `agy` as a local OpenAI-compatible provider (`{{SHIM_PORT}}`):
- Keep the default model synchronized in **all three places**: `providers.antigravity.default_model`, `fallback_providers`, and the shim systemd unit's `AGY_DEFAULT_MODEL` env var (then `daemon-reload` + restart the shim unit).
- Verify with `hermes fallback list`, `hermes fallback check --live`, and `curl -s http://127.0.0.1:<port>/health`.

[MISSING: Remove this section if you only invoke `agy` from the terminal and do not run an HTTP shim.]

## Quota Visibility

- `agy usage` reports weekly and 5-hour remaining quota.
- Cache output in `~/.hermes/cache/agy-quota.json` via a lightweight timer (e.g. every 5 min and post-run) if you want live status-bar display.
- Check both model buckets before choosing `--model` so you route straight to an available bucket instead of hitting a 0% cap.

## Syncing Skills Into Antigravity IDE (Optional)

Antigravity IDE and `agy` read skills and rule files from three linked locations — update all three together so stale pointers do not linger:
1. Global skill store (`~/.gemini/skills/<name>/`), registered in `~/.gemini/config/skills.json`.
2. Workspace skill symlinks (`<workspace>/.agent/skills/`) across `{{WORKSPACE_PATHS}}` (check for dangling symlinks with `find <workspace>/.agent/skills -xtype l`).
3. Mirrored `GEMINI.md` files (`~/.gemini/GEMINI.md` and workspace copies under `{{WORKSPACE_PATHS}}`).

Search only active Antigravity config/workspace paths before deleting — leave unrelated repo archives untouched unless explicitly asked.

## Pitfalls
- **Create `--dir` before invoking the wrapper** (`mkdir -p <dir> && {{AGY_WRAPPER}} ... --dir <dir>`): wrappers that run `cd <dir>` immediately exit 1 if the directory does not exist yet (and a separate parallel `mkdir` can race past it).
- **Share helpers and run a consistency pass for parallel workers:** When launching parallel `agy` workers to produce companion documents or artifacts, share one common asset/layout helper up front when visual parity matters and run one final side-by-side structural and visual consistency pass across all outputs after they finish — independent workers diverge on unpinned styling, naming, and layout details.
- **Avoid inline backticks or `${...}` in double-quoted briefs:** Write multi-paragraph prompts to a scratch file and pass `"$(cat brief.txt)"` so bash does not expand them before `agy` sees the prompt.
- **Inline critical UI/architecture rules in redesign briefs:** Do not rely on file paths or token checklists alone — `agy` may fall back to an older built-in skill and produce a flat visual reskin instead of fixing hierarchy, navigation, and click depth. Paste the governing skill's core rules, semantic color/priority map, and concrete IA/reading-order blueprint inline inside the brief, explicitly instruct `agy` to ignore conflicting older built-in skills, and reference `SKILL.md`, `references/`, and `DESIGN.md` when present.
- **Check live systemd execution paths before delegating edits:** Inspect `systemctl --user cat <unit>` and patch the live file in place, then sync back to repo copies.
- **`agy` print mode emits log lines before JSON:** Shims should parse the last JSON line. (`agy -p` in a fresh temp dir works for pure chat; `--mode plan` keeps it read-only.)
- **Never run `pkill -f agy-shim`** from a shell whose own command line matches the pattern.
- **Full-stack API integration order:** Build and smoke-test backend first, then paste exact live enum casings and nested JSON response shapes (verified via a quick probe, not guessed from docstrings) into the frontend brief and instruct `agy` to read the route files before typing API clients — prevents Pydantic 422 casing mismatches and React #31 object-as-child runtime crashes.
- **Large 10+ file rebuilds can hit foreground timeouts (exit 124):** Split huge overhauls into focused batches. After exit 124 or mid-run 429 (exit 3), inspect what already landed (`git status -s` / `ls -lt`), list completed files as do-not-redo, and finish only the remaining files.
- **Guard optional heavy imports:** Tell `agy` explicitly to guard optional heavy module-level imports and never print or hardcode `.env` secrets.
- **State explicit write order for greenfield script + test tasks** ("write implementation first, then tests, then run checks once — skip TDD loops unless requested") so a single turn does not time out before creating files.
- **Run Python `unittest` by module name from its directory** (`cd <dir> && python3 -m unittest -v <module>`), not by absolute paths containing dotted segments (like `~/.hermes/`).
