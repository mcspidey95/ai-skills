---
name: database-operations
description: "Use when inspecting, cloning, or migrating live databases."
version: 1.0.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [mongodb, qdrant, database, migration, clone, ssh, iap, schema]
    category: devops
---

# Database Operations

Safe, repeatable workflow for inspecting, comparing, cloning, and aligning live document and vector databases across local and remote environments (SSH / GCP IAP tunnels, MongoDB, Qdrant).

## When to Use

- Inspecting remote MongoDB or Qdrant databases over SSH or GCP IAP tunnels before writing migrations or integrations.
- Comparing collection sets, indexes, and field schemas across dev/staging/prod or tenant/state environments.
- Cloning a MongoDB database 1-to-1 to another host while keeping sibling databases untouched and seeding empty schema placeholders.
- Wiring semantic/vector search against Qdrant with safe fallback when collections are empty or awaiting ingestion.
- Auditing whether collections can be safely renamed without breaking active modules.

## Procedure

### 1. Read-Only Inspection First
1. Open remote tunnels on a **separate local port** (e.g. `127.0.0.1:27018:127.0.0.1:27017`) so an existing dev tunnel on `:27017` stays untouched.
2. Never print `.env` values, connection strings, passwords, or API keys — log only key names, boolean presence flags, database names, collection counts, and non-sensitive sample field names.
3. List actual database names before assuming the target DB name; check sibling vector stores (e.g. Qdrant `:6333/collections`) at the same time to inspect point counts and vector configuration rather than inventing a parallel semantic store.
4. Keep read-only probes fast: list collection names and check only target databases — running full `count_documents({})` scans across every unrelated database over a tunnel can time out.
5. Inspect one real document's exact field names and indexes (`index_information()`) before writing queries, linkers, or migrations.

### 2. Schema Diff & Safe Collection Renames
1. Compare source and target collection sets side by side before writing any byte.
2. **Grep both backend and frontend trees for the exact collection name** before renaming any legacy-prefixed collection — shared collections actively queried by teammates' modules must stay untouched (or be migrated atomically with their code).
3. Enforce strict tenant/state isolation: never copy one jurisdiction's or tenant's cases into another's live database. Create a fresh isolated DB when scopes differ.

### 3. Exact Cross-Host Clone (MongoDB over SSH / IAP)
1. Use BSON Extended JSON (`bson.json_util.dumps` / `loads`) so `ObjectId`, `datetime`, and nested types survive round-trip identically.
2. Transfer large bundles via **`scp` to `/tmp/<bundle>.json`** and read from disk inside the remote Python command — do not pipe JSON data via nested bash heredocs (`< <(cat << ...)`), which corrupts stdin and triggers `JSONDecodeError`.
3. Create empty placeholder collections with matching compound indexes for schema-owned collections not yet populated, so downstream code works immediately once data is ingested.
4. Verify destination collection count, total document count, target index names, and confirm untouched sibling databases still hold their original counts. If you run any post-clone enrichment job (e.g. citation linking) on the source DB afterward, re-sync the touched collections so both environments stay 1-to-1.
5. Delete temporary dump files on **both** local scratch and remote `/tmp` immediately after verification.
6. Before telling the user a cloned environment is drop-in ready for another developer, check the two things a MongoDB clone does **not** carry: (a) local/object-storage binary assets referenced by DB records (e.g. GCS buckets, uploaded PDFs/media) and (b) unpushed backend/frontend commits (`git status -sb` for `[ahead N]`) and environment variable overrides (e.g. DB `NAME`).
7. When migrating local binary assets to object storage (e.g. GCS `<bucket>/<jurisdiction_or_env>/...`), upload idempotently (skip blobs where `blob.exists()` and `blob.size == local_size`), attach additive `gcs_bucket`, `gcs_folder`, `gcs_path`, and `gcs_uri` fields on DB records while preserving local paths for fast local dev, **and** wire a download-to-cache fallback in file-streaming routes when the local path is absent so remote deploys never 404 on developer filesystem paths. Reuse the repository's existing authenticated storage client helper (loading its configured service-account JSON env var, e.g. `GCS_SERVICE_ACCOUNT_JSON`) instead of calling bare `storage.Client()`. Verify credentials and cache-directory write permissions as the exact `systemd` `User=` account (`sudo -u <service_user> ...`), and optionally pre-warm active assets into cache for zero cold-start latency.

### 4. Vector Store / Semantic Search Integration
1. Check live Qdrant collection existence and `points_count > 0` before assuming embeddings are populated.
2. Design citation/retrieval services to query Qdrant first when populated, fall back gracefully to lexical/keyword scoring against MongoDB when Qdrant is empty, and surface an honest `awaiting_ingestion` status when rule/reference collections themselves have zero records — never fabricate matches or crash on empty placeholders.

## Pitfalls

- **Assuming a zero count proves absence**: Querying a guessed field name (e.g. `full_text` when PDF text is stored inside `extracted_pages`) silently returns 0 hits. Always confirm the field structure from one real document first.
- **Seeding derived workflow state from the wrong collection**: When auto-initializing records from a missing-items or status array, verify whether the canonical field lives on the child/manifest collection rather than the parent summary collection — reading only the parent silently seeds empty threads.
- **Restarting a server after patching routes without an import check**: Adding a model or route snippet without running `python -c "import src.main"` (or checking the exact port binds) leaves background workers crashing silently on missing imports like `BaseModel`. Always run a quick import check before swapping a live process.
- **Blindly renaming legacy collections to match a design doc**: A design doc's standardized names often lag or lead active code; renaming a collection still queried by another module breaks live endpoints immediately. Grep all repos first.
- **Calling `Path.exists()` before path containment on multi-user Linux hosts**: If a remote server has a private (`0750`) home directory matching a legacy stored developer path (e.g. `/home/<dev>/...`), calling `file_path.exists()` first triggers `PermissionError` (HTTP `500`) instead of returning `False` and entering the GCS/cache fallback. Always evaluate containment (`_is_path_contained(file_path, allowed_roots)`, wrapping `.resolve()` in `try/except`) **before** calling `.exists()`.
- **Calling bare `storage.Client()` in a repo with a custom service-account env var**: Default ADC falls back to the VM's default identity and throws HTTP `403 Forbidden` under the service user even when `.env` holds valid bucket/key settings (`GCS_SERVICE_ACCOUNT_JSON`). Always reuse the codebase's existing GCS client factory and test under the service's actual `User=`.
- **Mixing auth failures across hosts**: A local tunnel reusing another environment's `.env` credentials fails auth against the remote MongoDB. Load the remote host's own `.env` strictly inside the remote Python process without printing its values.
- **Interactive auth inside non-interactive SSH/IAP shells**: When `gcloud auth print-access-token` reports expired inside a non-interactive shell, hand the user the exact one-line login command (`gcloud auth login <account>`) rather than hanging a background process.
- **Echoing master/admin bypass secrets for shared logins**: When a user asks for a shared `.env` bypass code (e.g. `MASTER_ADMIN_PASSWORDS`) to give reviewers access, confirm the auth code path and hand them a one-line SSH command (running remote `grep` on their own host's `.env`) to read it in their own terminal — never print the raw value into chat history. Also note that shared admin credentials collapse all reviewers' audit-log attributions under a single account, so prefer provisioning individual accounts once emails are available.
