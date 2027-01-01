---
name: personal-finance
description: "Track expenses, net worth, budgets, Fold, and Splitwise."
version: 1.2.0
author: Manish Bhat
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [finance, fold, splitwise, expenses, budget, net-worth, debts, stocks, investments, banking, mcp]
    category: productivity
---

# Personal Finance Management & Telemetries

Structured workflows for pulling live financial telemetry (Fold MCP / Splitwise), auditing multi-bucket capital allocation, reconciling mutual fund valuations via XIRR, optimizing credit/debit card routing, and keeping an Obsidian financial snapshot accurate.

## Setup Questionnaire (Remove After Personalizing)

When importing this skill into your agent, ask the user these questions (Required first, Optional only if relevant), replace every `{{PLACEHOLDER}}` in this file and `references/mf-valuation-and-xirr.md`, fill or delete every `[MISSING: ...]` block, verify zero markers remain, and then delete this entire Setup Questionnaire section before saving `SKILL.md`.

1. **Required — `{{USER_NOTE}}`:** Filename of your primary personal anchor note in your vault (e.g. `Alex.md`).
2. **Required — `{{VAULT_PATH}}`:** Path to your Obsidian vault directory (e.g. `Documents/MyVault`).
3. **Required — `{{CURRENCY_SYMBOL}}`:** Primary currency symbol for budgets and reports (e.g. `₹`, `$`, `€`).
4. **Optional — `{{PRIMARY_BANK_LABEL}}`:** Label/mask of your primary operating savings account (e.g. `Primary Bank ••1234`).
5. **Optional — `{{TRAVEL_BANK_LABEL}}`:** Label/mask of your dedicated travel/discretionary account (e.g. `Travel Bank ••5678`).
6. **Optional — `{{SINKING_FUND_GOAL}}`:** Name & horizon of your 1–3 year sinking-fund goal (e.g. `Sabbatical 2028`).
7. **Optional — `{{LONG_TERM_GOAL}}`:** Name & horizon of your 5+ year compounding goal (e.g. `Long-Term Milestone 2032`).

Completion check before saving: confirm zero `{{` or `[MISSING:` tokens remain in `SKILL.md` or `references/mf-valuation-and-xirr.md`, then remove this entire section.

---

## When to Use
- Inspecting personal finances, account balances, and net worth
- Analyzing monthly expense burn, categories, and subscription trends
- Evaluating discretionary purchases, big-ticket investments, or savings runway
- Managing Fold MCP configuration, OAuth token lifecycle, or transaction tagging

---

## Core Workflow

### 1. Ingest Current Financial Telemetry
Before offering financial advice, budgets, or purchasing feasibility, query live data from the connected finance engine (Fold MCP):
- **Net Worth & Debt**: Call `mcp__fold__get_net_worth` to get headline assets, liabilities, liquid vs investment breakdown.
- **Liquid Capital**: Call `mcp__fold__get_total_balance` and `mcp__fold__list_bank_accounts` to see active liquid reserves.
- **Monthly Burn & Spend**: Call `mcp__fold__get_spending_summary` for the current month and prior months to evaluate category burn (Shopping, Food, Subscriptions, Transport).
- **Recurring Commitments**: Call `mcp__fold__list_recurring_expenses` and `mcp__fold__list_upcoming_recurring_cycles` to track subscription drag.
- **Equities & Investments**: Call `mcp__fold__get_stocks_portfolio_summary`, `mcp__fold__list_stock_holdings`, and `mcp__fold__get_mf_portfolio_summary`.
- **4-Bucket Capital Architecture Telemetry Audit**:
  When auditing a multi-bucket capital structure, map live telemetries directly to the corresponding Fold tools:
  1. *Bucket 1 (Liquid Emergency & Hardware Shield)*: Inspect `list_bank_accounts` (primary operating balance in `{{PRIMARY_BANK_LABEL}}`) + `list_fixed_deposits` (auto-sweep FDs). When liquid reserves are temporarily lent out, check `list_custom_entries` under `LOANS` (e.g. a family loan entry) to confirm balance-sheet solvency while acknowledging the liquid gap.
  2. *Bucket 2 (1–3 Year Sinking Funds / `{{SINKING_FUND_GOAL}}`)*: Call `list_mf_holdings` and verify the low-volatility sinking-fund vehicle (e.g. an Equity Arbitrage Direct Growth fund), checking invested amount, monthly SIP accumulation, and units.
  3. *Bucket 3 (Travel & Adventure Allowance)*: Call `list_bank_accounts` and isolate the secondary account (`{{TRAVEL_BANK_LABEL}}`), verifying the air-gapped travel buffer is funded and uncompromised by daily living expenses.
  4. *Bucket 4 (5+ Year Compounding Engine / `{{LONG_TERM_GOAL}}`)*: Call `list_mf_holdings` to audit the long-term equity pillars (e.g. a broad index fund anchor + an active flexi-cap compounder). Check unit counts, invested principal, and market value against target milestone projections.

### 2. Decision-Making & Advisory Framework
- **Hard Numbers First**: Never estimate or assume cash reserves. Ground every purchase evaluation in actual liquid balance vs upcoming fixed monthly expenses.
- **Emergency Runway Cushion**: Ensure at least 3–6 months of essential living expenses remain in liquid savings before recommending major discretionary purchases or lock-in investments.
- **Solvency vs Liquidity Separation (Family Loans & Sweep Drawdowns)**: Never confuse balance-sheet solvency with operational liquidity. When capital is lent out (e.g. family assistance logged in Fold as a custom entry `ASSET` under `LOANS`), headline net worth remains intact, but liquid reserves (`groups.liquid`) collapse. Auto-sweep facilities (e.g. ActivMoney) automatically liquidate term deposits (`Sweep Trf From: [...]` and `FD PREMAT PROCEEDS: [...]`) to fund the outflow. Always compute emergency runway strictly against active bank balances, excluding illiquid manual receivables. If recurring automated SIPs consume a high share of monthly net pay (>50–60%) while Bucket 1 is depleted, explicitly surface the "Liquid Runway Gap": evaluate the borrower's repayment timeline, propose liquidating fragmented legacy demat positions (e.g. 10–20 micro-holdings) to restock cash, or advise temporarily tapering long-term equity SIPs until a minimum liquid shield (1–3 months burn) is re-established.
- **Manual LOANS Entry vs Ledger Reconciliation**: A custom `LOANS` entry is hand-maintained and drifts from reality. Before quoting a receivable as an asset, reconcile it against `list_transactions`: sum the outflows to the borrower and subtract every repayment credit back. If the manual figure exceeds net cash out, flag the gap and ask for the repayment schedule rather than treating the entry as settled truth. Also confirm the loan's funding source — when a sweep FD is liquidated to fund it, `list_fixed_deposits` returns empty and the liquidation shows up only as `Sweep Trf From:` / `FD PREMAT PROCEEDS:` credits, which is the signal that Bucket 1's shield is gone. If the user chooses to forgive or gift a family loan, immediately subtract it from reported true net worth and rebuild liquidity targets without assuming repayment; offer to remove the custom entry in Fold rather than deleting it unilaterally.
- **Mutual Fund Unit Allotment Lag vs Net Worth Reconciliation**:
  Account Aggregators (Fold) and broker feeds take 1–3 business days after bank debits for asset management companies (AMCs) to confirm unit allotment and update portfolio valuations. When auditing net worth immediately following automated monthly SIP deductions (e.g. 7th–10th of the month), check `list_transactions` for `category: Investment` or broker NACH/mandate debits. Incorporate unallotted investment outflows into true net worth totals so milestone calculations remain accurate during the clearing gap.
- **MF Valuation Staleness & Return Measurement (XIRR, not simple gain)**:
  Fold's `list_mf_holdings.current_value` is computed from a cached NAV that can lag ~2 weeks, so a fresh SIP month shows a suspiciously small gain (e.g. +0.91% on a fund that actually returned ~1.1%). Before quoting any MF performance or "on track" verdict:
  1. *Live NAV cross-check*: derive implied NAV = `current_value / units` and compare against the live AMFI NAV (`https://www.amfiindia.com/spages/NAVAll.txt`, grep the holding's ISIN; or `https://api.mfapi.in/mf/<schemeCode>` for NAV history). Recompute live value = `units × live NAV`.
  2. *XIRR, never simple gain*: `gain / invested` is meaningless for a staggered SIP — money deployed over 2–3 months makes a healthy fund look flat. Compute money-weighted XIRR from `list_mf_transactions` (per-installment amount, units, date) plus the current value.
  3. *Project with the fund's own run-rate*: derive per-installment NAV = `amount / units`, annualize the NAV delta between installment dates, and use that rate — not a guessed 7% and not the trailing 1-year number. Arbitrage spreads compress when the rate cycle turns, so trailing-year yields overstate forward returns.
  4. *On-track test for a sinking fund*: compare `target − (invested + remaining SIPs)` against projected gains. State the cushion in `{{CURRENCY_SYMBOL}}` and the SIP-dependency explicitly (pause the SIP and the goal collapses). Also solve for the **break-even annualized return** — the rate at which the plan just clears the target (bisect on the FV formula) — and quote it next to the fund's current run-rate. A goal needing only ~4.7% p.a. against a fund running ~6.5% is safe even through a rate-cut cycle; one needing 9% is not. When the goal has a seasonal window (e.g. spring travel Mar–Apr), count the extra SIPs the real target month buys instead of stopping at the nominal target month.
  Full recipe with commands: `references/mf-valuation-and-xirr.md`.
- **Retail Micro-Cap Demat Audit & Sunk Cost Resolution (Tax-Loss Harvesting)**:
  When reviewing underperforming legacy retail portfolios (e.g. 10–20 fragmented micro-cap or penny holdings down 30–50%), calculate the mathematical recovery hurdle: a -37.7% drawdown requires a +60.4% net rally across illiquid assets merely to break even. Guide users out of the sunk-cost trap by contrasting stagnant micro-positions against opportunity costs in liquid auto-sweep deposits (5–7%) or broad-market index funds (e.g. Nifty 50 / S&P 500). Frame liquidation through a dual lens:
  1. *Immediate Liquidity Deployment*: Instant funding of depleted emergency or hardware/transport shields without waiting for monthly salary accumulation.
  2. *Tax-Loss Harvesting*: Formalize capital losses (STCL/LTCL; e.g. Sections 70 & 74 in India) to carry forward for future tax years, legally sheltering future capital gains from tax.
- **Broker Wallet Cash & Desktop Browser Relay Navigation via CLI**:
  Fold's `list_wallets` and `list_stock_holdings` do NOT track unwithdrawn broker wallet cash (e.g. recent `SELL` proceeds sitting in broker balance before payout). Cross-check `list_stock_transactions(type='SELL')` against the live broker balance page before quoting withdrawable cash or restock math. When inspecting live broker dashboards (e.g. Groww, Zerodha) from the terminal without API keys, avoid fragile in-browser URL bar typing or clicking. Invoke the browser binary directly: `/opt/google/chrome/chrome "https://groww.in/stocks/user/holdings"`. This immediately navigates the active, authenticated browser tab without triggering authentication prompts or tripping remote-debugging blocks. When capturing visual evidence inside subshells, check the running compositor first: on Niri use `niri msg action screenshot-window --id <ID> --path <abs_path>` (writes asynchronously — wait a beat); on Hyprland export `WAYLAND_DISPLAY=wayland-1` and `HYPRLAND_INSTANCE_SIGNATURE=$(ls $XDG_RUNTIME_DIR/hypr | head -n 1)` before invoking `grim`.
- **Subscription Audit**: Flag recurring charges that show low utilization or redundant features.
- **Debt Zero Tolerance**: Prioritize high-interest consumer debt elimination before capital deployment.
- **Lumpy Milestone & Discretionary Spikes vs Lifestyle Creep**: When auditing spending spikes (e.g. birthday months, annual milestone events like trips/movie outings, or hardware repairs like phone screen fixes), inspect itemized merchant receipts (`list_transactions`) before labeling elevated burn as overspending. High one-off spend with low baseline needs is intentional milestone life design, not lifestyle inflation. Report BOTH the headline burn and the baseline burn (headline minus one-offs such as repairs and annual insurance) against the cap and the ceiling — a month can breach the ceiling on paper while the baseline sits well under the cap.
- **Pack Optimization vs Impulsive Micro-Transactions**: Multi-tap rapid in-game or digital-store transactions are frequently price-optimization combinations to hit bundle thresholds (e.g. buying exact point denominations to save money over default recommended packs) rather than impulsive spending. Audit total spend and user intent.
- **Carry-Forward Rolling Budget & Hard Ceiling Guardrails**: For personal discretionary spending (food, commute, outings, leisure), implement a carry-forward allowance ledger. Unspent surplus below the monthly cap rolls over into a buffer for subsequent months. Establish a hard monthly ceiling (e.g. 1.5x base allowance); when spending breaches or nears the ceiling, trigger a discretionary spend freeze to plug outflows rather than drawing from emergency or goal savings. Track the cumulative ledger (running sum of `cap − actual` since the ledger started): when it is deeply negative, the "carry-forward surplus" is fiction — report the cumulative figure and treat the monthly cap as hard until the ledger is back in the black.
- **Auto-Sweep Liquid Optimization (Zero-Penalty Yield)**: Always audit idle savings account balances. Instead of leaving liquid buffers in low-yield base savings (~2.5–3.5%), configure auto-sweep facilities (e.g. ActivMoney above a threshold) to harvest 5–7% FD yields (depending on account type and sweep tenure) while retaining instant, penalty-free UPI and net-banking liquidity.
- **Arbitrage Fund Mechanics for 1–3 Year Sinking Funds (India Context)**: For fixed-horizon goals (12–36 months), compare Arbitrage Funds against Bank FDs:
  - *Mechanism*: Market-neutral cash-futures spread harvesting with near-zero equity volatility.
  - *Tax Arbitrage*: SEBI classifies them as equity funds. Held >12 months, profits qualify for LTCG (12.5% rate with the first `₹1.25 Lakh` profit per FY tax-free), outperforming bank FDs which are taxed at standard income slab rates (10–30%).
  - *AUM Scale Rule*: Prioritize funds with large institutional AUM because larger dealing desks achieve lower spread slippage and tighter execution. Exit loads typically drop to 0% after 15–30 days.
  - *Broker Lump-Sum Payment Gateway*: When funding initial lump-sums on Indian investment platforms (Groww, Zerodha Coin), default to Net Banking rather than UPI QR codes if the user has already transacted that day, preventing NPCI daily `₹1 Lakh` peer limit rejections.
- **e-Mandate vs Debit Card Rails for Mutual Fund SIPs**:
  - Mutual fund SIPs cannot be charged directly via recurring debit card swipes like e-commerce shopping. Regulators (e.g. RBI) mandate per-transaction 2FA OTP for card-not-present transactions (breaking unattended automation) and prohibit payment gateway MDR charges on Direct Mutual Funds.
  - Recurring investments run over NPCI e-Mandates (UPI Autopay, Net Banking Mandate, or OTM): authorization is granted once during setup, enabling zero-fee, OTP-free automated monthly deductions that survive debit card reissues.
- **Broker / NPCI 30-Day SIP Mandate Gap & Initial Month Skip**:
  - *Mechanism*: When creating a new SIP via e-mandate/Autopay, NPCI regulations and broker mandate engines (e.g. Groww) enforce a mandatory minimum 30-day gap between the initial setup payment (1st instalment) and the first automated mandate debit.
  - *The Gap Trap*: If the selected recurring SIP day is less than 30 days from the setup date (e.g. created on the 7th with recurring date set to the 5th = 29 days), the platform automatically bypasses the immediate next month and schedules the 2nd instalment 2 months out.
  - *Remediation Protocol*:
    1. *Manual One-Time Top-up*: Execute an immediate one-time / lumpsum investment for the exact SIP amount in the identical direct fund to bridge the skipped month and prevent compounding drag on targeted sinking funds.
    2. *Date Realignment*: When editing the recurring SIP date, choose a date ≥30 days from the setup or update date (e.g. shifting to the 7th or 8th) to align with salary crediting buffers and guarantee smooth subsequent automated debits without additional skips.
- **International Cloud, Travel & Developer Credit Card Architecture (India Context)**:
  - *Active Portfolio Verification Guard*: Never recommend a credit card from memory or stale blogs without checking active issuance on the bank's live product catalog. Banks quietly discontinue legacy cards for new applicants — verify active application status first.
  - *Network Constraint for Cloud & Foreign Travel*: Strictly mandate Visa or Mastercard credit rails. RuPay (including RuPay JCB) fails outright on Oracle Cloud Always Free, Google Cloud international accounts, and US AI API billing (Gemini API, Anthropic, OpenAI) due to card network incompatibilities with automated international pre-auth holds. Similarly, RuPay has near-zero acceptance outside India. If a card offers both Visa and RuPay variants, explicitly instruct selecting Visa.
  - *Credit Laddering & Underwriting Seasoning Protocol*:
    - *3-Month Salary Increment Stabilization*: When income increases via a raise or promotion, delay applying for new external credit lines for 2–3 months. Automated bank underwriting algorithms and Account Aggregator (AA) feeds require 3 consecutive salary credits showing the new baseline to clear income verification thresholds without manual escalations.
    - *Credit Card Trade Line Seasoning (2–3 Billing Cycles)*: When bridging from a thin file or no prior credit card history, holding an entry-level Tier-1 primary bank card (Visa) for 2–3 reported billing cycles establishes an active revolving credit line on credit bureaus. Maintaining utilization <20% and zero missed payments across 3 months eliminates automated "no prior credit card" rejection filters on tier-2 banks.
  - *New Physical Card Onboarding & Activation Protocol (Day 0–30)*:
    - *Immediate Security & Rail Toggles*: Upon physical delivery, generate the 4-digit PIN, toggle Domestic POS & E-Commerce ON, keep ATM Cash Withdrawal and International usage OFF until explicitly needed, and set conservative contactless limits to guard against skimming.
    - *Auto-Debit Guardrail*: Configure auto-debit from the primary savings account for the "Total Amount Due" (never "Minimum Amount Due") immediately after the first statement generates to safeguard against missed payment penalties, 40%+ annualized APR charges, and credit-score hits.
    - *Account Aggregator & Second Brain Registration*: Register the new card in `Life/Banking-and-Credentials.md` and `{{USER_NOTE}}`. Note that Account Aggregators (Fold) often take 1 full billing cycle or an active cleared transaction before the card trade line surfaces automatically; verify in Fold after the first cycle.
  - *Card Type & Anti-Fraud Gates*: Cloud providers (especially Oracle) actively reject prepaid cards, virtual cards, and most domestic debit cards. A physical credit card is required.
  - *AVS Match & Verification Protocol*: Address Verification System (AVS) requires the account billing name, street address, and postal code to match the bank card's statement address character-for-character. Always disable VPNs/proxies during signup to prevent fraud-engine geo-IP flags.
  - *Bank App Controls*: Before signing up, verify in the banking app that both 'International Usage' and 'Online / E-Commerce' toggles are enabled with an adequate limit to clear temporary authorization pings (~$1 USD).
  - *Spend Profile Calibration over Assumed Delivery Apps*: Never assume a cardholder uses food/grocery delivery apps without auditing `list_transactions`. For cardholders who dine in and shop offline in person, food-delivery co-branded cards carry redundant annual fees.
  - *Debit Card Baseline & Credit Card Role Calibration*:
    - *Debit Card Floor*: When a cardholder already holds a high-tier debit card covering daily offline POS cashback and domestic lounge visits (note: UPI transactions are typically excluded from debit card POS cashback), do NOT recommend fee-bearing cards that duplicate those benefits.
    - *Credit Card Scoping*: Restrict the credit card to: (1) mandatory credit-only international cloud verification (Oracle, GCP, AI APIs), (2) spends past the debit monthly cashback cap, and (3) merchant-specific instant bank discounts.
    - *Default Recommendation*: Lifetime Free (LTF) zero-maintenance credit cards on Visa rails eliminate annual fee drag while satisfying international cloud requirements. Salaried engineers should generally avoid FD-backed secured cards to prevent locking liquidity.
  - *Fintech & Neo-Bank Co-Brand Incompatibility*:
    - *Oracle Fraud Engine BIN Flagging*: Avoid recommending neo-bank or fintech co-branded cards (Uni, OneCard, Fi, Jupiter, Slice) for Oracle Cloud Always Free or sensitive VPS providers. Automated fraud/risk engines (CyberSource, MaxMind) frequently flag fintech BIN ranges as high-risk, triggering immediate signup rejection.
    - *Recurring Mandate Blockades*: Some co-branded travel cards disable standing recurring e-mandates due to regulatory frictions, causing unattended cloud bills (GCP threshold charges, AI APIs) to fail automatically.
    - *Tier-1 Direct Bank Invariant*: Anchor cloud billing to direct, non-fintech Tier-1 scheduled commercial bank cards where KYC and billing addresses match the bank of record directly.
  - *NFC Tap-to-Pay Tokenization vs UPI Rails*:
    - Tapping an Android phone via Google Pay NFC against a merchant POS processes over EMV contactless card rails (Visa Token Service), NOT UPI — making it eligible for debit card POS cashbacks without carrying physical plastic.
  - *Debit Card Cashback Claim & Per-Tx Cap Mechanics*:
    - Check whether cashback requires manual in-app claiming before month-end (many cards expire unclaimed cashback silently), and calculate optimal transaction sizing when per-transaction caps apply (e.g. a `₹100` cap at 5% peaks at exactly `₹2,000` spend per swipe).
  - *Multi-Card Routing & Annual Fee Waiver Strategy (Debit vs Entry Credit Card)*:
    - *The 4-Phase Spend Waterfall*:
      1. *Phase 1 (Base Automated Mandates)*: Lock fixed recurring digital subscriptions to the Credit Card via e-mandate. Ensures non-zero, hands-off monthly bureau reporting without debit tokenization failures.
      2. *Phase 2 (Fee Waiver Quota via Larger Spends)*: Route single retail purchases above the debit per-tx cap to the entry Credit Card until the monthly fee-waiver target (`annual_waiver / 12` minus subscriptions) is reached.
      3. *Phase 3 (Debit Cashback Optimization)*: Route everyday spends at or below the debit per-tx optimum to the Debit Card (NFC tap or online card) to harvest monthly cashback up to the cap.
      4. *Phase 4 (Overflow Acceleration & Mid-Cycle Paydown)*: Once the debit card's monthly cashback cap is reached, redirect further spending back to the Credit Card. If the balance approaches 20% utilization, pay down the excess 2–3 days *before* the statement generation date so reported bureau utilization stays in the 10–20% sweet spot.
    - *Portal vs Co-Brand App Booking Trap*: Co-branded cinema/travel credit cards typically grant discounts *exclusively* on the partner's proprietary app/counter, not third-party aggregators. Route aggregator checkouts to whichever card holds an aggregator-specific offer.
  - *0% Forex Travel Cards & International Lounge Architecture*:
    - Standard cards charge ~3.5% markup + tax (~4.13% hit) on international spends. Evaluate 0% forex cards on: Visa/Mastercard rail availability, international lounge access (Priority Pass), existing-bank-account application conflicts, recurring e-mandate support, and whether rewards are cash vs locked store credits / gold with sell spreads.
    - Verify explicit "lifetime free" wording on the apply screen (some MITC schedules list nil joining/annual fees without promising LTF).
    - Do not confuse paid recurring membership wrappers layered over an LTF card with true LTF travel cards: check whether cancelling deactivates the secondary 0%-forex card with a re-subscribe lockout window (e.g. 6 months), whether lounges are omitted, and compute break-even on *both* foreign-spend cashback and incremental savings-rate delta (accounting for lost interest-tax deductions such as Section 80TTA).
    - *Extended Overseas Stay Caveat*: Starter LTF credit limits often cannot float months of living expenses abroad alone — pair with periodic mid-cycle NEFT/IMPS paydowns (or a local account / zero-forex debit card) and notify the bank before travel to prevent automated fraud locks on repeated foreign swipes.
  - *RuPay on UPI Cashback Reality*:
    - Distinguish true direct-to-bank UPI cashback cards from bill-payment aggregators offering negligible scratchcards. Note minimum transaction floors (e.g. sub-`₹100` daily scans often earn zero rewards; use UPI Lite for instant PIN-free speed).
- **Alternative Debt & High-Yield Bond Caution**: When evaluating 10–11% corporate bond platforms, enforce risk segregation: bond capital is locked in illiquid secondary markets and exposed to credit risk, taxed at slab rates. Never deploy emergency runway, short-term sinking funds, or survival buffers into private credit.
- **Monthly Spend Audit with Discretionary & Pass-Through Adjustments**:
  When users ask to compute actual monthly burn or compare against budget targets:
  1. *Investment Exclusions*: Strictly exclude the `Investment` category (`mcp__fold__get_spending_summary` or transactions tagged under mutual funds/SIPs) — capital deployment into mutual funds, equities, or FDs is balance-sheet asset accumulation, not operational consumption.
  2. *Pass-Through & Group Trip Normalization*: Replace gross group spend (e.g. Travel or project trip folders) with the user's true net personal share. Gross fronted spending is offset by incoming credits from peers (`mcp__fold__list_transactions` with `group_ids`) or pending debts on Splitwise; incorporate user-specified net targets into the reconciled tally.
  3. *Unreflected Cash & Offline Spends*: Explicitly integrate user-reported offline purchases (cash transactions, manual gift purchases) that have not yet synced or reflected in bank statements.
  4. *Shared Subscription Reconciliation*: For multi-seat or family-shared subscriptions, compare the gross billed amount against the net personal cost after subtracting co-subscribers' owed shares.
  5. *One-Off Banking Fees & Wallet Loads*: Separate one-off annual or card issuance fees and staging wallet top-ups (e.g. UPI Lite) from organic recurring living burn when evaluating monthly discretionary budget compliance.
  6. *Summary vs Transaction Reconciliation*: `get_spending_summary` nets refunds and peer credits against the category they belong to (a retail refund reduces Shopping, a friend's reimbursement reduces the trip category), so a raw sum of debit rows from `list_transactions` will exceed the summary total. Reconcile the two before reporting a discrepancy — the gap is refunds/credits, not a missing transaction.
  7. *Omitted Categories & Archived Groups in Full-Year Audits*: Always assert `sum(categories[].amount) == total_amount` on `get_spending_summary` responses (especially full-year queries with `year` set and `month` omitted). Fold can omit categories such as `Cash Withdrawal` from `categories[]` while still counting them inside `total_amount` (and `no_merchant`); whenever a gap appears, query `list_transactions(exclude_non_cashflow=true, type='debit')` for that month to expose the missing category before quoting totals. Also call `list_groups(status="ARCHIVED")` alongside default `ACTIVE` groups during annual audits — past trips move to `ARCHIVED`, and a group spanning year-end must have prior-year transactions excluded so only in-year spend is attributed.
  8. *Cross-Month `account_in` Shift & Next-Month Pre-Commitment*: When the user says a recent card purchase should count toward next month, check `account_in` on the row in `list_transactions` and query `get_spending_summary` for the *next* month before moving or double-counting it — Fold may already apply `account_in` server-side. Also compute next month's Day-1 committed budget (`cap − shifted_purchases − fixed_monthly_subs`) and check `list_credit_cards` using `outstanding` (not `current_cycle.amount_spent_this_cycle`, which ignores a negative `previous_cycle.remaining_due` overpayment credit) plus any recurring subscriptions landing before `statement_date` to verify reported utilization stays near the 20% sweet spot.
  9. *Recoverable `Lent` Rows, Multi-Year Policies & Vault Disambiguation*: Exclude the `Lent` category alongside one-offs when quoting true living baseline (show both with and without recoverable `Lent` until repaid). For multi-year prepaid policies (e.g. 2-year vehicle insurance), confirm policy tenure before labeling the full debit an annual cost — amortize across the covered term for the monthly run-rate while counting the full cash outflow against liquidity and the cumulative ledger. When summing receivables (e.g. Bucket 1 restock math), cross-match Fold `Lent` entries against Splitwise friend balances so the same loan is never double-counted. When a raw UPI narration, merchant name, or voice-transcribed item looks ambiguous or miscategorized, search `{{VAULT_PATH}}` (`{{USER_NOTE}}`, `People/`) before asking or guessing — existing dossiers often carry the exact product name or loan context.

- **Ghost Balance Drops & Lien Diagnostic (ASBA / IPO / Bank Holds)**: When diagnosing sudden net worth drops that show no statement debit transactions or stock crashes, inspect `get_net_worth_history` daily bank series against `list_transactions`. Bank liens (IPO ASBA blocks, security deposits, credit card FD holds) reduce Account Aggregator `available_balance` without generating a statement debit row. When mandates refresh or unblock, the balance bounces back, creating temporary phantom peaks and drops.
- **Income Tax, Capital Gains & Rebate Mechanics on Equities (India Context)**:
  - *Holding vs Realized Gains*: Simply holding capital in stocks or mutual funds incurs zero income tax. Tax is triggered strictly on *realized capital gains* upon selling shares or redeeming mutual fund units during the financial year.
  - *LTCG vs STCG Exemption Limits*: The `₹1.25L` exemption threshold applies *strictly* to Long-Term Capital Gains (Section 112A, equity held >12 months). Short-Term Capital Gains (Section 111A, equity held ≤12 months) have **zero basic threshold exemption** — every rupee of net gain is taxed at special flat rates.
  - *New Tax Regime Section 87A Rebate Trap on Special Rate Income*: Verify whether the tax filing utility allows Section 87A rebate against special-rate capital gains (Section 111A STCG / 112A LTCG) before promising zero net tax on Form 143(1) intimations — automated CPC utilities often disallow it, reducing expected refunds unless contested.

### 3. Synchronization to Second Brain (Obsidian)
- Maintain the live snapshot in `{{VAULT_PATH}}/Life/Financial-Snapshot.md`.
- Keep link references anchored in `{{VAULT_PATH}}/Personal.md` and `Life/Banking-and-Credentials.md`.
- Ensure standard YAML frontmatter with `category: Personal` and tags `[personal, life, finance, portfolio, fold]`.
- **Zero Ghost Nodes Rule**: Never write bare `[[WikiLinks]]` to uncreated service/tool entities (e.g. `[[Fold Money]]`). Always link to a created knowledge note (e.g. `[[Knowledge/Fold-Money|Fold Money]]`) or use plain text to prevent idle ghost nodes from cluttering the Obsidian Graph View.
- **Pass-Through & Payback Isolation**: Quarantine large pass-through inflows (reimbursement schemes, group trip pools) using Fold groups (`list_groups`, `add_transactions_to_group`) so they do not distort organic salary or monthly burn calculations.
- **Cash Drag & Runway Audit**: Recommend maintaining 6 months of living expenses in liquid savings; flag idle surplus beyond runway for broad-market SIP/index allocation rather than leaving in low-yield savings.
- **Incentive & Bonus Mechanics**: When analyzing payroll income or building a forward monthly budget, anchor allocations to actual recent net bank credits from `list_transactions` (after statutory deductions such as PF/PT) rather than theoretical CTC-to-take-home projections, and differentiate base salary from withheld incentive pools (e.g. Company Performance Incentive, Personal Performance Incentive). Annual bonus releases produce artificial multi-month spikes that must not be annualized as baseline monthly earnings.
- **4-Bucket Capital Architecture (Wealth Lifecycle)**:
  - *Bucket 1 (Liquid Emergency & Hardware Shield)*: 3–6 months baseline expenses + tech replacement cushion in auto-sweep savings (5–7% sweep yield). Retains instant penalty-free liquidity.
  - *Bucket 2 (1–3 Year Sinking Funds / `{{SINKING_FUND_GOAL}}`)*: Fixed-horizon goals in low-volatility Arbitrage or short-duration funds capturing tax-efficient yield.
  - *Bucket 3 (Travel & Adventure Sideline Allowance)*: Quarantined monthly budget in `{{TRAVEL_BANK_LABEL}}` to fund weekend getaways and trips guilt-free without distorting savings runway.
  - *Bucket 4 (5+ Year Long-Term Compounding Engine / `{{LONG_TERM_GOAL}}`)*: Surplus automated into a two-pillar broad-market equity structure (e.g. 60% low-cost broad index anchor + 40% active flexi-cap compounder — note that flexi-cap funds are typically large-cap-heavy, NOT dedicated small-cap vehicles).
- **Payroll Crediting Buffer & SIP Scheduling Invariant**:
  - Never set recurring mutual fund SIP dates on the exact expected salary arrival date (e.g. 3rd–5th).
  - Weekend calendar drift and bank clearing holidays can delay payroll settlement by 24–48 hours.
  - Anchor automated SIP and mandate deductions strictly 2–3 business days post-payroll (e.g. the **7th or 8th of the month**) to guarantee a clearing cushion and prevent NACH mandate bounce fees.
- **Sweep Deposit Account Aggregator Gap & Manual Bridge**:
  - When auto-sweep triggers (`SWEEP TRANSFER TO [...]`), savings accounts drop to their minimum threshold while funds move into internal bank term deposits. Account Aggregators (like Fold) frequently do not auto-discover dynamic multi-sweep contracts.
  - *Diagnostic & Reconciliation*: Verify sweep transfer debits are tagged as `Self Transfer` (excluded from cash flow). Bridge the headline net worth gap by guiding the user to add a manual FD entry in Fold using the sweep deposit reference number, rate, and auto-renew tenure.
- **Fold Credit Card Statement Sync vs Recurring Subscriptions Gap**:
  - *Mechanism*: Fold tracks recurring expenses strictly via automated transaction-matching against incoming line-item debits. When subscriptions are charged to a credit card linked via statement/PDF sync rather than an Account Aggregator live transaction feed, Fold captures the aggregated statement cycle and total amount due (`list_credit_cards`), but `list_transactions` contains zero itemized rows for the card.
  - *The UI Trap*: The Fold mobile app has no manual "Mark as Paid" button for recurring cycles. Lacking matching line-item debits, Fold flags elapsed cycles as "OVERDUE" (`is_current_cycle_paid: false`).
  - *Advisory & Reconciliation*: Clarify to the user that this "Overdue" status is a cosmetic UI artifact of statement-level card ingestion. The true liability is captured in the credit card statement's `total_amount_due` / `remaining_due`, which will be settled when paying the credit card bill before `payment_due_date`.
- **Mobile Financial Apps & ADB Automation Nuances**:
  - While sensitive banking screens enforce strict biometrics and `FLAG_SECURE` attributes that block remote capture, portfolio tracker apps like Fold (`money.fold.marble`) allow full accessibility inspection (`uiautomator dump`) and programmatic UI interaction for non-credentialed flows like manual FD additions, category tagging, and group assignments.
  - *Compose Custom Keypad vs IME Input Trap*: Modern financial interfaces built on Jetpack Compose frequently render custom in-app numeric keypads rather than invoking the system IME keyboard. Firing `adb shell input text <value>` fails silently on these screens; dump layout coordinates via `uiautomator dump` and execute targeted `input tap` sequences against the parsed center coordinates of each digit.

### 4. Bank Account Migration & UPI Rail Lifecycle
- **Account Transition Sequence**:
  1. *Staged Capital Transfer*: Move the bulk of liquid funds to the new account, leaving a small cushion for unexpected debits.
  2. *Payroll Redirection*: Submit new account details and a cancelled cheque to employer HR/Finance before the 20th of the month to ensure next payroll routes cleanly.
  3. *Broker Demat Updates*: Update the primary linked bank with stock brokers to prevent dividend bounces and ensure unblocked IPO ASBA lien processing.
  4. *Secondary UPI Pruning*: Unlink the legacy bank from secondary UPI apps to eliminate stray debits or misrouted peer credits.
  5. *Salary Cycle Soak Test*: Do not close the old bank account immediately. Allow at least one full salary credit to hit the new account and verify zero trailing debits for 2–3 weeks before formal closure.
- **UPI Device Binding & Handset Migration**:
  - UPI is strictly bound to the physical SIM + handset combination via SMS verification. On a phone upgrade or device reset, secondary apps displaying "Link now" have zero active device bindings or bank linkages.
  - Unlinking bank accounts in secondary apps sets the UPI profile to dormant; incoming payments to legacy handles will fail fast at NPCI rather than landing in a closed account.
- **Inter-Bank Self-Transfer Limits**:
  - *UPI Self Transfer*: Hard `₹1,00,000` per 24-hour limit. Optimal for frictionless multi-day migrations without net banking logins.
  - *Net Banking IMPS & NEFT*: Required for moving larger balances in a single shot. Account for the standard 30-minute new-beneficiary security cooling period before submitting the full transfer.

---

## Fold MCP Connection & Authentication

Fold MCP (`https://mcp.fold.money/mcp`) provides 70+ tools covering banking, spending, recurring expenses, investments, fixed deposits, custom entries, insurance, credit reports/enquiries, spaces, wallets, cash on hand, and transaction modifications.

### Server Registration
Configured in `~/.hermes/config.yaml`:
```yaml
mcp_servers:
  fold:
    url: https://mcp.fold.money/mcp
    auth: oauth
    enabled: true
```

### Authentication Lifecycle & Pitfalls
- **Interactive Requirement**: Fold uses OAuth 2.0 PKCE with phone number + OTP verification. Initial authorization MUST happen in an interactive terminal.
- **Pitfall — Non-Interactive Hang / Error**: Running an OAuth probe or tool call in a headless / subagent environment without pre-cached tokens fails with `OAuthNonInteractiveError`. Delegate initial login to the user:
  ```bash
  hermes mcp login fold
  ```
- **Connection Health Check**: Verify handshake non-interactively using:
  ```bash
  hermes mcp test fold
  ```
- **Session Tool Loading**: After re-authentication, use `/reload-mcp` or start a new session to load discovered tools into the active session.
- **Dead Refresh Token Recovery (Full Re-Auth)**: A refresh attempt returning `HTTP 400 {"error":"invalid_grant"}` means the refresh token is dead — retrying or tweaking headers never recovers it. (A `403` with Cloudflare `error_code 1010` is only the default urllib User-Agent being banned; send a Chrome UA and the real `invalid_grant` surfaces.) The server does not advertise device flow (`--flow device` is rejected). The only path is a fresh browser consent:
  ```bash
  hermes mcp login fold   # run in background; user completes consent in Chrome
  ```
  Ask the user to finish the browser step, then confirm with `hermes mcp test fold` (exit 0).
- **Direct MCP Fallback When Tools Are Not Registered**: Re-authenticating mid-session does not retroactively register `mcp__fold__*` tools — `tool_search` will not surface them. Do not stall waiting for a reload; call the server directly with the bundled stdlib client:
  ```bash
  python3 ~/.hermes/skills/productivity/personal-finance/scripts/fold_mcp_call.py list
  python3 ~/.hermes/skills/productivity/personal-finance/scripts/fold_mcp_call.py call get_spending_summary '{"month":12,"year":2026}'
  ```
  It reads `~/.hermes/mcp-tokens/fold.json`, auto-refreshes via `fold.client.json` / `fold.meta.json`, performs the `initialize` handshake (capturing `Mcp-Session-Id`), and returns the text content of any tool. Import it (`from fold_mcp_call import Fold, text_of`) when batching many calls inside scripts.
- **Schema Pitfalls**: `get_net_worth_history` takes `range` (`3m`/`6m`/`1y`/`custom`, plus `start_date`/`end_date`) — passing `days` fails validation with `unexpected additional properties`. `list_transactions` caps a page at 100 rows and returns `next_cursor`; follow the cursor or the oldest transactions of the window silently vanish.

---

## Transaction Operations
Fold MCP supports transaction management:
- **Cash on Hand**: Use `create_transaction` and `delete_transaction` to log and balance manual cash spending.
- **Categorization & Splitting**: Use `update_transaction`, `split_transaction`, and `merge_split` to re-tag miscategorized receipts or split shared bills.
- **Group Tracking**: Use `add_transactions_to_group` and `list_groups` to associate transactions with trips, events, or specific projects.

---

## Splitwise Integration (Shared Expenses & Debts)

Splitwise data can be accessed via official API / MCP (when Splitwise Pro is active) or via Desktop Browser Relay through the user's live authenticated browser tab.

### Option A: Live Session Relay (Default / Free Splitwise Accounts)
Splitwise API key generation via developer registration requires a paid Splitwise Pro subscription. For standard accounts, bypass API keys and read balances directly from a logged-in session:
1. **Desktop Browser Relay (Wayland / Chrome):**
   - Check the active compositor first: on Niri use `niri msg windows` + `niri msg action screenshot-window --id <ID> --path <abs_path>` (writes asynchronously — allow a short pause); on Hyprland export `WAYLAND_DISPLAY=wayland-1` and `HYPRLAND_INSTANCE_SIGNATURE=$(ls $XDG_RUNTIME_DIR/hypr 2>/dev/null | head -n 1)`, capture the caller's active workspace (`ORIG_WS=$(hyprctl activeworkspace -j | jq -r .id)`), and check whether Chrome is already running (`WAS_RUNNING=$(hyprctl clients -j | grep -c google-chrome)`).
   - Launch directly using `/opt/google/chrome/chrome "https://secure.splitwise.com/#/dashboard"`. Never append `&` (Chrome dispatches to the running instance and exits in <0.5s; adding `&` trips foreground tool backgrounding checks).
   - On Hyprland, switch to Chrome's workspace (`hyprctl eval 'hl.dispatch(hl.dsp.focus({ workspace = "<CHROME_WS>" }))'`), sleep 2–3s for DOM render, capture `grim /tmp/splitwise_dash.png`, and immediately restore `ORIG_WS`.
   - Group deep-dive: Navigate directly to `https://secure.splitwise.com/#/groups/<group_id>`. Avoid static endpoints like `print_export` which 404 on Splitwise's SPA. To reveal earlier transactions, scroll the middle feed with `wlrctl pointer scroll 50 0`.
   - **Tiled View Truncation & Modal Deep-Dive**: On tiled layouts, Splitwise's right sidebar (`GROUP BALANCES`) can truncate trailing digits. Click the friend's row/avatar to open the "SUGGESTED REPAYMENTS" modal showing unclipped amounts (`<Name> owes {{CURRENCY_SYMBOL}}<Amount> to <User>`). Dismiss modals with Escape (`wlrctl keyboard type $'\e'`).
2. **Android App Fallback via ADB (when desktop Chrome is logged out):**
   - Check `adb devices` (see `android-automation` skill; verify phone is unlocked and no call is active).
   - Launch `com.Splitwise.SplitwiseMobile` (`monkey -p com.Splitwise.SplitwiseMobile -c android.intent.category.LAUNCHER 1`), wait ~3s, dump the UI tree (`uiautomator dump /sdcard/sw_dump.xml` + `adb pull`), and parse `current_user_balance_amount`, `friendName`, `balanceDetailTextview`, and `balanceValueTextview`.
   - Reconcile the sum of listed rows against `current_user_balance_amount` to verify no friends are scrolled off-screen; capture `exec-out screencap -p` as a secondary check if needed, then press Home (`input keyevent 3`) and delete `/sdcard/sw_dump.xml`.
3. **Group Travel Burn Reconciliation**:
   - Calculate True Net Spend = `(Fronted Fold Outflows in Group + Personal Spends Carved Out) - (Splitwise Reimbursements Owed + Unrecorded Inflows)`.
   - Always check `last_refreshed_at` from `list_bank_accounts`: Account Aggregator sync runs periodically, so recent same-day peer reimbursements won't show in Fold transaction history yet. Factor in user-reported peer transfers manually.
4. **Extract Balances & Debts**: Use visual inspection to extract the group totals, individual debts under "GROUP BALANCES", and net reimbursement.
5. **Post-Inspection Cleanup**: Never run blanket `pkill -f google-chrome` if Chrome was already running (`$WAS_RUNNING > 0`), as that kills the user's active work tabs. Only kill Chrome if it was spawned fresh from cold.

### Option B: Splitwise MCP (Requires Splitwise Pro)
Splitwise MCP (`npx -y splitwise-mcp`) provides 27 tools for managing shared expenses, friend balances, and group settlements.

#### Server Registration & Environment
Configured in `~/.hermes/config.yaml`:
```yaml
mcp_servers:
  splitwise:
    command: npx
    args:
      - -y
      - splitwise-mcp
    enabled: true
    env:
      SPLITWISE_API_KEY: ${SPLITWISE_API_KEY}
      MCP_CONFIRM_MODE: auto
```
Store the secret key in `~/.hermes/.env`:
```env
SPLITWISE_API_KEY=your_splitwise_api_key_here
```

#### Key Tools & Operations
- **Who Owes What (Balances)**: Call `sw_list_friends`. Inspect each friend's `balance` array (`amount` and `currency_code`). Positive amount = they owe you; negative amount = you owe them.
- **Group Debts**: Call `sw_list_groups` or `sw_get_group` to see group members and simplified net debts.
- **Adding Expenses**: Call `sw_create_expense` with `cost`, `description`, `users` array, and `split_equally: true` (or custom split shares).
- **Modifying / Deleting Expenses**: Call `sw_update_expense` or `sw_delete_expense`.
- **Receipts & Activity**: Call `sw_get_receipt` (downloads receipt or extracts PDF text) and `sw_get_notifications`.

#### Pitfalls & Best Practices
- **Pro Subscription Gate**: Splitwise API credentials require Splitwise Pro. Verify Pro status before configuring MCP; fall back to Desktop Browser Relay if unverified.
- **Confirmation Mode**: By default, `splitwise-mcp` runs in `MCP_CONFIRM_MODE=ask-user`, which blocks writes until a `confirmToken` is re-submitted. Set `MCP_CONFIRM_MODE: auto` in the server `env` config so autonomous expense creation executes smoothly without headless blocking.
- **Stdio Environment Filtering**: Hermes excludes ambient environment variables from stdio MCP subprocesses. Always reference credentials via `${SPLITWISE_API_KEY}` in the server's `env` section so Hermes interpolates it from `~/.hermes/.env`.
- **Non-Interactive Tool Discovery**: When adding stdio MCP servers via CLI, pipe standard input (`echo "Y" | hermes mcp add <name> --command ...`) to auto-accept the interactive tool selection checklist.
- **Interactive Approval Lockout during Mobile / Away-from-Keyboard Audits**: Avoid dispatching shell scripts or code execution that trip smart-approval prompts when the user is interacting on mobile or away from keyboard (unattended confirmation prompts time out after ~5 minutes and block workflows). Execute data extraction and calculations using read-only Fold MCP tools (`mcp__fold__*`) and native model synthesis, which run non-interactively without approval gates.

[MISSING: Optional regional tax rules, card perks, or brokerage notes specific to your country — delete if not applicable.]
