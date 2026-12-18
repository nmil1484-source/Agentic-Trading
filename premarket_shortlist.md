# Premarket Shortlist

**CONTEXT/PRIORITIZATION ONLY — NEVER A GATE.** This list is research/prioritization input for
later Mode B/C screening cycles. Appearing here grants no trading authority, confirms no gate
item, and substitutes for no §5B/Bearish-Mirror/§20/§21 requirement. Every name still needs full,
independent verification in its own cycle before it can reach a Trade Card. The Premarket
Preparation Scan trigger (`trig_01FRC5Yt8UVcGH8GxcAURYXX`) has no order-placement authority of any
kind and never calls an order-adjacent tool.

## Cycle: 2026-12-18T14:02:48Z (fired) / report compiled ~2026-12-18T14:03Z UTC (6:03 AM PT)

- **SPY freshness check**: `get_ohlcv(AMEX:SPY, 5m, count=3, session=extended)` — **blocked
  before returning any data**: `TOOL_QUOTA_EXCEEDED` (TradingView's daily call quota, 10-minute
  MCP cooldown in effect). This is **not** the stale-bar/holiday case this trigger's prompt
  anticipates — the tool call itself was refused outright by the connector's own quota plugin, not
  a stale-but-returned bar. Cross-checked against the shared `dev_scanner/data_budget.py` state
  (tracked independently by the Crypto 24/7 Scan and Mode B/C triggers): TradingView has been
  recorded `EXHAUSTED` for UTC date `2026-12-18` since 01:37:29Z — this cycle's failure is
  consistent with, not contradictory to, that already-known state.
- **Outcome**: no usable premarket data source was available this cycle (this trigger's own prompt
  defines no Robinhood-native or other fallback — it is TradingView-only by design). Classified
  **`DATA_STALE_LIKELY_HOLIDAY_OR_OUTAGE`** per STEP 1's instruction (closest defined category;
  true cause logged honestly above as TradingView quota exhaustion, not a holiday or a genuine
  market/connector outage). **No candidate is reported this cycle** — a stale/unavailable
  premarket read is worse than no read.
- **Call budget used**: 1 of 10 (the single blocked SPY check; no further TradingView calls were
  attempted once the quota-exhausted state was confirmed).

## Shortlist (0)

None — see outcome above. This file's prior cycle's shortlist (2026-12-16) is superseded; no
candidates carry forward since this file's own role is same-cycle context only.
