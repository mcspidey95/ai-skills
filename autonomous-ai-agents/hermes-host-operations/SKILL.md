---
name: hermes-host-operations
description: "Use when maintaining, updating, or configuring Hermes host."
version: 1.0.0
author: Manish Bhat
license: MIT
metadata:
  hermes:
    tags: [hermes, operations, maintenance, config, plugins, ram, failover]
    category: autonomous-ai-agents
---

# Hermes Host Operations & Maintenance

Procedures for health checks, post-update audits, config/model switching, auxiliary task routing, active-standby failover, cost accounting, and capability decommissioning on a self-hosted Hermes node (especially low-RAM machines).

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file and `references/cost-accounting.md`, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{PRIMARY_HOST}}`:** What is the hostname of your primary always-on Hermes server (e.g. `hermes-hq`)?
2. **Optional — `{{FAILOVER_HOST}}`:** Do you keep a standby/workstation machine for failover (e.g. `laptop-standby`)? (Leave blank for single-host setups.)
3. **Optional — `{{SERVICE_PREFIX}}`:** What prefix do your custom systemd user units share (default `hermes|myagent`, used in `grep -E` health checks)?
4. **Optional — `{{MOBILE_CLIENT}}`:** If you run a mobile companion/bridge over Tailscale, what is its device name and port (e.g. `my-phone` on `:8899`)? (Leave blank if not using one.)
5. **Optional — `{{BACKUP_REPO}}`:** What private GitHub repository stores your non-secret configs/skills/scripts backup (e.g. `your-user/hermes-backup`)? (Leave blank if not backing up to Git.)
6. **Optional — `{{VAULT_PATH}}`:** If you mirror memory/docs into an Obsidian vault, what is its path? (Leave blank if not using Obsidian.)
7. **Optional — `{{NOTIFY_CMD}}`:** What CLI command sends you urgent alerts/reminders (e.g. `notify-send` or a custom push script)?
8. **Optional — `{{DEFAULT_FX_RATE}}`:** If you track costs in a non-USD currency, which currency and default FX rate (e.g. `INR @ 86/$`)? (Leave blank for USD.)

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md` or `references/cost-accounting.md`, then remove this entire section.

---

## When to Use
Load this skill when running host health/RAM checks, reviewing a `hermes update` log, disabling unused default plugins, changing `config.yaml` settings or default models, wiring auxiliary tasks, migrating/failing over between hosts, computing session costs, or retiring a capability.

## Procedure

### 1. System Health & Memory Check
Run a single diagnostic pass when checking host vitals:
```bash
uptime && nproc && free -h && df -h /
systemctl --user list-units --type=service --state=running --no-pager | grep -E "hermes|{{SERVICE_PREFIX}}"
ps -eo pid,rss,pmem,comm --sort=-rss | head -n 15
hermes --version
```
Verify `~/.hermes/memories/` (`MEMORY.md`, `USER.md`) are intact after updates or reboots.

### 2. Post-Update Bloat Audit
Hermes updates can extract core adapters into default plugins and auto-enable them in `~/.hermes/config.yaml`. On low-RAM hosts (e.g. 2 GB):
1. Check `plugins.enabled` in `~/.hermes/config.yaml` or run `hermes plugins list --plain --no-bundled`.
2. Keep only required provider/bridge/security plugins.
3. Disable unused channel or duplicate mobile connectors to trim startup RAM and hook overhead:
   ```bash
   hermes plugins disable <plugin-name>
   ```
4. Check user bridge/helper services (`systemctl --user list-units --type=service --all | grep -E "hermes|{{SERVICE_PREFIX}}"`) for `activating (auto-restart)` / exit `127`: Hermes updates rotate hashed venv paths (`~/.hermes/installs/*/environments/*/venv/bin/python`).

### 3. Configuration & Model Updates
1. Inspect `~/.hermes/config.yaml` with `read_file` (or `hermes config get model`) before changing settings.
2. When switching `model.provider`, always set or `unset` `model.base_url` and `model.api_mode` in the same pass — leaving old values silently routes requests to the wrong endpoint.
   - Example (direct Google AI Studio / Gemini): verify the canonical native model ID in your provider plugin/docs rather than guessing OpenRouter slugs, and pair with `model.base_url=https://generativelanguage.googleapis.com/v1beta` and `model.api_mode=chat_completions`.
3. Apply changes via CLI rather than editing `config.yaml` directly, then read back the full `model` block:
   ```bash
   hermes config set model.default <model>
   hermes config set model.provider <provider>
   hermes config set model.base_url <base_url>   # or: hermes config unset model.base_url
   hermes config set model.api_mode <api_mode>   # or: hermes config unset model.api_mode
   hermes config set agent.reasoning_effort <level>
   hermes config get model
   hermes config get agent.reasoning_effort
   hermes config check
   ```
   Running sessions keep the model and context window loaded at startup; open a fresh session for the change, and hand off a gateway restart for messaging channels.
4. **Context window overrides:** When Hermes reports a smaller context window than the provider documents, `agent/model_metadata.py` (`DEFAULT_CONTEXT_LENGTHS`) missed the model ID.
   - For named `providers:<name>` entries, set per-model `context_length` on the provider entry (escape literal dots with `\.` in bash single quotes):
     ```bash
     hermes config set 'providers.<name>.models.<model-with-escaped-dots>.context_length' 1048576
     ```
     Do **not** use `model_overrides.<name>.*` for named `providers:` entries — they resolve to `provider="custom"` at runtime.
   - For built-in providers whose runtime name matches the config key, use `model_overrides.<provider>.<model-with-escaped-dots>.context_window`.
   - Verify offline using the actual runtime `provider` (`'custom'` for named `providers:` entries) and `base_url` via `get_model_context_length`.

### 3b. Auxiliary Task Routing (vision, compression, title gen, ...)
- `hermes config get auxiliary` lists task blocks (`vision`, `compression`, `approval`, `review`, `mcp`, `title_generation`, `memory_query_rewrite`, `tts_audio_tags`, `voice_chat`, `triage_specifier`, `kanban_decomposer`, `profile_describer`, `goal_judge`, `group_router`, `curator`, `monitor`, `background_review`, `moa_reference`, `moa_aggregator`).
- With `provider: auto` and no cheap aggregator configured, aux calls fall back to the **main paid endpoint**. Point high-volume tasks explicitly at a free/cheap tier.
- Set credentials per task via `hermes config set auxiliary.<task>.api_key "$KEY"` so Hermes automatically stores `${AUXILIARY_<TASK>_API_KEY}` env references instead of plaintext keys or colliding with a global `GOOGLE_API_KEY`.
- Split models by sensitivity:
  - Fast/cheap tier for high-volume mechanical tasks (`vision`, `compression`, `title_generation`, `memory_query_rewrite`, `monitor`, `mcp`, `approval`, `review`, etc.).
  - Stronger tier for quality-sensitive tasks (`curator`, `goal_judge`, `background_review`, `moa_*`).
- Verify `hermes config get auxiliary`, `hermes config check`, and run one live smoke test (e.g. `vision_analyze`).
- **Fallback caveat:** An explicit `auxiliary.<task>.provider` with an empty `auxiliary.<task>.fallback_chain` drops quota-exhausted (`429`) calls straight onto the main model. Set explicit `fallback_chain` entries per task (multimodal-only for `vision`), and declare `supports_vision` per model on custom providers instead of globally on `model.supports_vision`.

[MISSING: Optional list of your exact preferred free/backup auxiliary providers and model IDs (e.g. Gemini free tier, Groq, local Ollama).]

### 4. Gateway Restart Handoff
Never stop or restart `hermes-gateway.service` from inside an active agent session (SIGTERM kills the running turn mid-flight). After plugin or config changes, hand `hermes gateway restart` back to the operator's shell.

### 5. Host Failover, Brain Backup & Disaster Recovery (Active-Standby)
Always use active-standby migration — **never** run two live instances simultaneously (dual active hosts kick each other off linked messaging bridges, double-fire crons, and diverge `state.db`).

[MISSING: If single-host only, delete the failover steps below and keep only the backup/restore items.]

**Live active-standby migration (`{{PRIMARY_HOST}}` <-> `{{FAILOVER_HOST}}`):**
1. Invoke migration from either host; when running inside an active agent turn on the outgoing host, keep the local gateway alive via a guard flag (e.g. `KEEP_LOCAL_GW=1`) and stop/disable it afterward from a separate shell.
2. Snapshot SQLite databases (`state.db`, `kanban.db`, `projects.db`, `shared-state.db`, `cron/executions.db`) online using Python's `sqlite3.Connection.backup()` API before streaming.
3. Stream compressed tar over SSH (`(tar --warning=no-file-changed --warning=no-file-ignored ... -cf - . || [[ $? -eq 1 ]]) | gzip -1`), preserving destination static runtime trees (`hermes-agent/`, `tools/`, `installs/`, `bin/`, `lsp/`, `environments/`), excluding ephemeral caches, and atomically swapping `~/.hermes.new-stage` -> `~/.hermes`.
4. Flip the active `Host:` marker inside `~/.hermes/memories/MEMORY.md` so the agent immediately knows which host it runs on.
5. Disable all `hermes-*`/`{{SERVICE_PREFIX}}*` units on the outgoing host so nothing auto-starts externally; enable only core units on the failover host and keep hardware-specific units restricted to `{{PRIMARY_HOST}}`.
6. Resolve `tailscale ip -4` dynamically at runtime (fallback `127.0.0.1`) rather than hardcoding overlay IPs. Ensure Tailscale ACLs and `ufw` allow `{{MOBILE_CLIENT}}` -> active host port.
7. Verify post-migration: hostname & Tailscale IP, `MEMORY.md` host marker, `PRAGMA quick_check` on SQLite DBs, HTTP health probes on active bridges, `disabled` status on outgoing host units, cron `failure_streak` counts, `inotifywait` availability for file-watcher units, and any canary files under excluded cache directories.

**Backup & cold disaster recovery:**
- Mirror `SOUL.md`, `MEMORY.md`, and `USER.md` one-way into `{{VAULT_PATH}}` (`chmod 644` if syncing across devices; source files are `0600`).
- Push **only** non-secret code, skills, scripts, plugins, and systemd units to `{{BACKUP_REPO}}` (never `.env`, `auth.json`, OAuth tokens, SSH keys, SQLite DBs, or messaging session dirs).

### 6. Session Cost Accounting & Cross-Model Cost Comparison
Query `~/.hermes/state.db` read-only for single-session token breakdowns (split by `task`; `reasoning_tokens` is already inside `output_tokens` — never double-count). Full SQL, cache-hit sensitivity band, and FX guidance live in `references/cost-accounting.md`.

For introductory or time-limited provider pricing, schedule a one-shot reminder just after expiry to re-check rates and trigger `{{NOTIFY_CMD}}`.

### 7. Decommissioning a Capability
When retiring an MCP server, skill, cron, or integration, sweep every layer:
1. **Config:** `hermes config unset <section>.<name>` and read back.
2. **Skill:** `skill_manage(action='delete', name=...)` (sole op per call).
3. **Cron:** Remove matching jobs from `~/.hermes/cron/jobs.json`.
4. **State/caches:** Delete obsolete state JSON/cache files.
5. **Venv packages:** Check shared venv usage before uninstalling packages.
6. **Live prompt files & vault:** Update live `~/.hermes/SOUL.md` and `MEMORY.md` first (not only mirrors), archive docs with a `DECOMMISSIONED` banner instead of hard-deleting, and update live hub/component tables.
7. **Verify:** Zero lingering config keys, skills, cron refs, or live doc references.

## Pitfalls & Rules
- **Never edit `~/.hermes/config.yaml` with file-edit tools:** Always use `hermes config set/unset`.
- **Always update or unset `model.base_url` and `model.api_mode` when switching `model.provider`.**
- **Ignore cosmetic `agent.reasoning_effort` schema warnings** — verify loader parsing directly if unsure.
- **Escape literal dots in `hermes config set` keys** (e.g. `'providers.x.models.v4\.1.context_length'`) and read back the resulting structure.
- **Never stop/restart `hermes-gateway.service` from inside an agent session.**
- **Wrap remote SSH scripts via `bash -s` / `bash -lc`** (fish login shells break bash heredocs/redirections) and keep pasted commands wrap-safe. Use base64 when pasting long values through browser consoles.
- **Never hardcode Tailscale IPs** — resolve `tailscale ip -4` dynamically, and wait up to ~60s for `tailscale0` in bridge launcher wrappers at boot before binding.
- **Handle GNU `tar` exit code `1`** with `|| [[ $? -eq 1 ]]` and `--warning=no-file-changed` under `set -euo pipefail`.
- **Never hardcode hashed Hermes venv paths** in wrapper scripts — resolve the newest executable `~/.hermes/installs/*/environments/*/venv/bin/python` dynamically.
- **Inspect live executed service scripts** (`systemctl --user cat <service>`) before editing from a repo copy so you do not clobber live fixes.
- **Audit `plugins.enabled` after every `hermes update`.**
- **Keep admin auth interactive** — never store plaintext login passwords in `SOUL.md` or `MEMORY.md`.
- **Never trust `estimated_cost_usd = 0.0` for custom providers** — it means "unknown," not "free."
- **Skip `gh` CLI when tight on RAM** — use HTTPS git with a temporary `0700` `GIT_ASKPASS` helper reading `GITHUB_TOKEN` from `.env` (never embedded in URLs or args).
- **Use the dedicated OAuth venv** when running Google OAuth setup scripts if system Python lacks `google_auth_oauthlib`.
- **Check env-store overrides** (e.g. `WHATSAPP_ENABLED`) if a disabled platform bridge keeps respawning despite `enabled: false` in `config.yaml`.
- **Keep harmless read-only probes separate from sensitive-file/privileged commands** if you use a command-gating plugin, so the whole command is not escalated unnecessarily.
