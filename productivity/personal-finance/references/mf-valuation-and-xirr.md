# MF Valuation Staleness, XIRR & Sinking-Fund Projection

Recipe for auditing a mutual-fund bucket (e.g. a 1–3 year sinking fund) when Fold's
`list_mf_holdings` numbers look off.

## 1. Detect a stale valuation

Fold computes `current_value` from a cached NAV. The tell: `current_value / units` comes out
**lower** than the NAV implied by the most recent SIP installment.

```python
implied_nav = holding["current_value"] / holding["units"]
# compare against amount/units of the latest row in list_mf_transactions
```

If `implied_nav` is below the last installment's NAV, the valuation is stale — re-price it.

## 2. Fetch the live NAV

AMFI publishes one flat file with every scheme's latest NAV (semicolon-delimited, header row
carries the date):

```python
import urllib.request
req = urllib.request.Request("https://www.amfiindia.com/spages/NAVAll.txt",
                             headers={"User-Agent": "Mozilla/5.0"})
raw = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")
hits = [l for l in raw.splitlines() if "<ISIN>" in l]
# Illustrative format:
# <schemeCode>;<ISIN>;-;Example Arbitrage Fund;Direct Plan;Growth;43.9969;21-Dec-2026
```

For NAV history (to get the fund's run-rate), use mfapi.in with the scheme code from that row:

```python
import json, urllib.request
req = urllib.request.Request("https://api.mfapi.in/mf/<schemeCode>", headers={"User-Agent": "Mozilla/5.0"})
d = json.loads(urllib.request.urlopen(req, timeout=30).read())
# d["data"] = [{"date": "21-Dec-2026", "nav": "43.99690"}, ...] newest first
```

Note: `https://api.mfapi.in/mf/search?q=...` is unreliable for Direct Growth plans — it often
returns only dividend/IDCW variants. Go via the ISIN in `NAVAll.txt` instead.

## 3. Compute XIRR from the installment ledger

`list_mf_transactions` gives one row per installment: `transaction_date`, `amount`, `units`.
Use those as the cash-flow series and the live value as the terminal inflow.

```python
from datetime import date
# Illustrative example cash flows (replace with real list_mf_transactions rows):
flows = [(date(2026, 10, 7), -100000.00), (date(2026, 11, 7), -10000.00),
         (date(2026, 12, 7), -10000.00), (date(2026, 12, 22), live_value)]

def xnpv(r):
    d0 = flows[0][0]
    return sum(cf / (1 + r) ** ((d - d0).days / 365) for d, cf in flows)

lo, hi = -0.9, 5.0
for _ in range(200):
    mid = (lo + hi) / 2
    if xnpv(mid) > 0:
        lo = mid
    else:
        hi = mid
xirr = (lo + hi) / 2
```

## 4. Derive the fund's run-rate and project

Per-installment NAV = `amount / units`. Annualize the delta between consecutive installments,
and cross-check against the trailing windows from the NAV history (30d / 60d / 90d / 1y).
Use the **recent** run-rate for the forward projection — trailing-year yields overstate forward
returns when arbitrage spreads compress.

```python
cur, sip, months = live_value, 10000, 14
m = rate / 12
fv = cur * (1 + m) ** months + sip * (((1 + m) ** months - 1) / m)
```

## 5. Report the on-track test honestly

- `invested_by_target = invested_so_far + sip * remaining_months`
- `gains_needed = target - invested_by_target`
- Compare against projected gains; state the cushion in `{{CURRENCY_SYMBOL}}`.
- State the SIP-dependency: with the SIP paused the goal collapses (quote that number).
- Quote the XIRR and the live value, not Fold's stale `current_value` and not the simple
  `gain / invested` percentage.
