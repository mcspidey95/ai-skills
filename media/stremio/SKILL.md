---
name: stremio
description: Use when querying or controlling Stremio on demand.
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [stremio, movies, tv, on-demand]
    category: media
---

# Stremio On-Demand Control (Zero Idle RAM)

Query Stremio watch history, search catalogs, manage the library, or control playback on Android TV — without keeping `stremio-mcp` running persistently in memory.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{STREMIO_MCP_PYTHON}}`:** What is the path to the Python interpreter where `stremio-mcp` is installed (e.g. `~/.local/share/uv/tools/stremio-mcp/bin/python`)?
2. **Optional — `{{HOST_LABEL}}`:** What label should identify your host machine (e.g. `my-workstation` or `home-server`)?
3. **Optional — `{{MCP_CONFIG_PATH}}`:** Where is your agent MCP config file where `stremio` is kept `enabled: false` (default `~/.hermes/config.yaml`)?

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md`, then remove this entire section.

---

## When to Use
Use whenever querying Stremio watch history, searching catalogs, managing the library, or controlling Stremio playback on Android TV — without keeping `stremio-mcp` running in memory.

`stremio` MCP is intentionally `enabled: false` in `{{MCP_CONFIG_PATH}}` to save ~81 MB RAM on `{{HOST_LABEL}}`.
Invoke `stremio_mcp` directly as a one-shot Python call whenever needed — it runs, completes, and exits immediately with zero background daemon.

## Full Watch History (Including Removed Items)
`stremio_get_library` only returns active (`removed=false`) library items. To pull *everything* ever watched or added regardless of library status, call `account.get_items()` directly:

```bash
{{STREMIO_MCP_PYTHON}} -c "
import asyncio
from stremio_mcp import account
items = asyncio.run(account.get_items())
for it in items:
    if it.get('name'):
        print(it.get('type'), account.is_watched(it), bool(it.get('removed')), it.get('name'))
"
```

## Python Invocation Pattern
Interpreter: `{{STREMIO_MCP_PYTHON}}`

```bash
{{STREMIO_MCP_PYTHON}} -c "
import asyncio, stremio_mcp
srv = stremio_mcp.get_server()
async def main():
    res = await srv.call_tool('TOOL_NAME', {ARGS})
    for c in res.content:
        print(c.text)
asyncio.run(main())
"
```

## Key Tools
- `stremio_account_status` — verify signed-in account (`{}`)
- `stremio_get_library` — list library titles (`{'limit': 200}`)
- `stremio_continue_watching` — part-watched titles (`{}`)
- `stremio_search` — search Cinemeta (`{'query': '...', 'media_type': 'movie'|'series'}`)
- `stremio_add_to_library` / `stremio_remove_from_library` / `stremio_mark_watched`
- `stremio_upcoming_episodes` / `stremio_next_unwatched_episode`
- `play` / `tv_control` / `playback_status` / `tv_status` — Android TV control via ADB
