---
name: deep-research
description: Use when conducting any research or cited synthesis.
version: 2.0.0
author: Manish Bhat
derived_from: "Hermes Agent bundled `grounded-citations` skill (MIT), substantially rewritten into a research & citation workflow."
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Research, Citations, Grounding, Sources, Web, Reports]
    category: research
    related_skills: [arxiv, pdf, youtube-content, llm-wiki]
---

# Deep Research & Grounded Synthesis

Standard operating procedure for all research tasks — combining the 4-step Research Doctrine with verifiable, Perplexity-style source grounding.

## When to Use
Load this skill before starting any research task, comparison, tech radar evaluation, or fact-finding brief where claims rest on outside sources.

## 4-Step Research Doctrine
1. **Foundational Mechanics:** Understand how the technology, protocol, or system actually works under the hood before comparing alternatives.
2. **Critical Blind-Spot Audit:** Identify failure modes, lifecycle/deprecation curves, hidden hardware/RAM costs, or security gaps. For product or hardware comparisons, check the user's real bottleneck (source quality ceiling, usage mix, already-tested baseline) before recommending spec-sheet upgrades or accessory swaps — do not push pricier gear whose margin exceeds what their actual signal chain or workflow can resolve. For game, build, or progression guides, check the user's actual time horizon, preferred units/workflow, and grind tolerance before optimizing for endgame ceilings — lead with the minimum-grind path for their current roster/assets and cut second-team or min-max grinds when their window is short.
3. **Adversarial & Multi-Platform Expansion:** Don't rely on a single web search — cross-check across primary docs, GitHub (`gh search repos`/`issues`), community reports, arXiv (`arxiv` skill), and video walkthroughs (`youtube-content`).
4. **Machine-Readable Synthesis:** Produce structured markdown/YAML or Obsidian Vault notes with clear ecosystem bridges and verifiable `[n]` citations.

## Citation & Fact-Checking Ledger (`scripts/sources.py`)
Every outside claim gets an inline numbered citation and a generated `Sources:` list via `~/.hermes/skills/research/deep-research/scripts/sources.py`:

```bash
S=~/.hermes/skills/research/deep-research/scripts/sources.py
python "$S" reset                                  # fresh ledger
python "$S" add https://example.com/a --title "A"  # returns [1]
python "$S" ingest results.json                    # batch from JSON
python "$S" quote 1 --text "exact wording" --from page.txt
python "$S" render --cited-in draft.md             # generate Sources block
python "$S" verify draft.md --strict               # verify all ids & URLs
```

### Grounding Rules
- Register every URL via `sources.py add`/`ingest` **at retrieval time**, before drafting.
- Cite inline right after the supported sentence (`...like this.[1][2]`, max 3 ids/sentence).
- Never cite a search snippet as if you read the page — `web_extract` first.
- **Verify unit and bundle sizes on compact shop/exchange tables:** Never extrapolate currency or conversion math from a single guide's `stock | price` table alone — compact wiki tables frequently omit stack/bundle sizes (e.g., `×1,000` items per listed price vs. per single unit). Cross-check the exact item entry in a database or primary source before quoting totals or exchange ratios.
- For high-stakes claims (medical, legal, financial, disputed), attach verbatim quotes via `sources.py quote`, flag unsourced model knowledge as `[unverified]`, and verify with `--evidence`.
- **Hybrid Internal + External Master Dossiers:** When a deliverable synthesizes local documents, slide decks, or chat threads alongside outside web sources, attach exact cross-checkable citations to *every* requirement, claim, and example — internal coordinates inline (document section, Addendum Q#, deck + slide #, message #) and numbered `[n]` external URLs — and close with a single indexed Sources section covering both internal artifacts and verified links so readers can cross-check any claim later.
- **Unlabeled Visual Grids & UI Screenshots:** When grounding findings on dense screenshots (character rosters, product grids, unlabeled UI tiles), never trust a single full-frame vision pass — models misclassify similar UI franchises and miss edge columns. Check native pixel dimensions first (`file <image>`), inspect row/column `region` crops with generous edge margin so rightmost borders and corner icons stay unclipped, ask the vision model for objective visual traits only (explicitly forbidding name guesses), compare repeated corner icons across crops, and cross-check every visual trait and UI counter (e.g., level-cap markers vs. duplicate/rank icons) against authoritative web docs before synthesizing recommendations.
- See `references/citation-formats.md` for non-markdown deliverables (docx, PDF, slides).
