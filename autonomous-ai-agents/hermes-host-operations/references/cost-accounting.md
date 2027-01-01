# Session Cost Accounting & Cross-Model Cost Comparison

How to answer "what did this conversation cost?" and "what would it cost on model X?" from real Hermes data.

## 1. Where the numbers live

`~/.hermes/state.db` (SQLite, read-only URI so the live gateway is not locked):

```bash
sqlite3 "file:$HOME/.hermes/state.db?mode=ro" \
  "SELECT task, api_call_count, input_tokens, output_tokens, cache_read_tokens, reasoning_tokens
   FROM session_model_usage WHERE session_id='<session-id>';"
```

- `sessions` holds aggregate columns (`input_tokens`, `output_tokens`, `cache_read_tokens`, `reasoning_tokens`) and `model` / `billing_provider` / `billing_base_url`.
- `session_model_usage` breaks rows down by `task` (`''` = main loop, plus `title_generation`, `prompt_suggestion`, `compression`, `background_review`).
- `reasoning_tokens` is a subset of `output_tokens` (thinking is billed at output rate) — never add it again.

## 2. Cost formula

Per 1M tokens, from each provider's published pricing:

```
cost = input_tokens * rate_in + cache_read_tokens * rate_cache + output_tokens * rate_out
```

- `estimated_cost_usd` in `state.db` stays `0.0` for custom OpenAI-compatible providers — zero means "no pricing entry," not "free."
- Look up USD rates in `~/.hermes/models_dev_cache.json` or the provider's official pricing page.
- Currency/FX conversion: `{{DEFAULT_FX_RATE}}` (use the exact same FX rate on both sides of any cross-model comparison).

[MISSING: Add your current primary & comparison model rates (per 1M tokens: input / cached / output) and note any introductory expiry dates.]

## 3. Validate before answering

Compute the current model's cost from token counts and compare it against any figure the user quoted. If it differs by exactly one task row (often `compression`), report both totals and label which row accounts for the gap.

## 4. Cross-model comparison (cache-hit sensitivity band)

Reuse the same token counts and report a band instead of a single point estimate:

| Scenario | Meaning |
|---|---|
| 100% cache hit | Target caches as often as source |
| 50% cache hit | Implicit-only caching misses on some prefixes |
| 0% cache hit | Uncached input billed at full rate |

For each scenario: `uncached_input = input + cache*(1-hit)`, `cached = cache*hit`, then apply the cost formula. Report the multiplier vs the current model and call out the main driver (usually cached-input rate). When quoting a blended rule-of-thumb multiplier (e.g. "~10x cheaper"), always state the cache-hit mix assumption.

Note caveats briefly: tokenizer differences shift counts slightly; thinking-token volume varies by model; free tiers cost $0 but are rate-limited.

## 5. Month-level totals (all models)

```bash
sqlite3 -header -column "file:$HOME/.hermes/state.db?mode=ro" "
SELECT s.model, COUNT(DISTINCT u.session_id) AS sess, SUM(u.api_call_count) AS calls,
       SUM(u.input_tokens) AS inp, SUM(u.output_tokens) AS outp,
       SUM(u.reasoning_tokens) AS reas, SUM(u.cache_read_tokens) AS cache
FROM session_model_usage u JOIN sessions s ON s.id = u.session_id
WHERE strftime('%Y-%m', s.started_at, 'unixepoch', 'localtime') = 'YYYY-MM'
GROUP BY s.model ORDER BY inp DESC;"
```

Compare like-for-like token volume whenever mixing native providers (populated `estimated_cost_usd`) with custom providers (`0.0`).

## 6. Provider dashboard parity

When a provider lacks a public billing API, compute the expected figure from `state.db` and tell the user which dashboard value to compare it against manually.
