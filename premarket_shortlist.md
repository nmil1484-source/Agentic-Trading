# Premarket Shortlist — 2026-12-03

**CONTEXT/PRIORITIZATION ONLY — NEVER A GATE.** Off-watchlist names are research-only. Every
candidate still requires fresh same-cycle data and the FULL current §5B/Bearish-Mirror-Gate/§20
gate before any trade, exactly as if this file didn't exist.

- **Generated:** 2026-12-03T14:09:18Z UTC / 2026-12-03T06:09:18 Pacific
- **SPY freshness basis:** the specified `get_ohlcv(AMEX:SPY, interval="5m", count=3)` check
  returned a stale regular-session bar (last bar ~16+ hours old) — but this tool's own notice
  states its bars are **"regular session only,"** so during premarket hours it will always show a
  stale regular-session close regardless of whether premarket trading is actually live. This is a
  structural mismatch between the check as specified and this endpoint's documented scope, not
  evidence of a holiday or outage. **Overriding evidence used instead:** the Step 2 batch pull's
  own `premarket_volume`/`premarket_close` fields showed large, clearly real, non-zero premarket
  activity for SPY itself (premarket_volume 1,234,713; premarket_close $733.74, change -0.69% from
  the prior regular close) and for most other names pulled — directly confirming premarket trading
  is genuinely live this cycle. Flagged for correction in a future revision of this trigger's
  Step 1 instructions.
- **Liquidity floor used:** `volume >= 500,000` (screener-level filter, both calls) **plus a
  price floor of close >= $5**, applied when selecting the final shortlist from the combined
  watchlist + screener pool, to actually exclude penny/micro noise as the step's own stated intent
  requires (the volume-only floor alone did not exclude sub-$3 names with huge relative volume).
- **Calls made this cycle:** 10 of 10 (at the hard cap).

## Shortlist (top 5 by |premarket % change|, floor applied)

| Ticker | Status | Premarket % | Premarket vol | Prior close | Catalyst |
|---|---|---|---|---|---|
| ARQQ | off-watchlist (RESEARCH-ONLY) | +42.96% | 819,924 | $18.725 | **Verified**: sector-wide quantum-stock rally ("Wall Street Is Buying Quantum Stocks Again," Benzinga) + Arqit's own PQC Partner Programme announcement (GlobeNewswire/TradingView) + SEC ended its investigation without recommending enforcement (Dow Jones, 2026-11-24) |
| JEM | off-watchlist (RESEARCH-ONLY) | -34.56% | 168,168 | $31.94 | **Verified** (context, not same-day): a non-binding MOU with Lingcrest Ltd. and a 180-day apparel pilot program drove a prior multi-day 7x+ surge; today's move is a pullback/correction off that extreme run, not a fresh negative catalyst |
| MSTU | off-watchlist (RESEARCH-ONLY) | -28.37% | 12,896,708 | $10.15 | **Unverified** — no news headlines returned for this symbol (leveraged 2x-long-MSTR ETF; move is mechanically tied to MSTR/BTC, not an independent catalyst) |
| MSTZ | off-watchlist (RESEARCH-ONLY) | +28.32% | 15,637,939 | $6.515 | **Unverified — catalyst check skipped, call budget exhausted** (inverse/leveraged counterpart to MSTU; move mechanically tied to MSTR/BTC) |
| BBW | off-watchlist (RESEARCH-ONLY) | -25.74% | 114,172 | $26.88 | **Verified**: Q3 earnings release today — revenue fell 8.3%, lowered FY2026 guidance, shares sliding to a multi-year low on weak consumer demand (Dow Jones/Seeking Alpha/TradingView, all dated today) |

## Bonus note — on-watchlist mover (outside the top-5-by-magnitude cut, flagged for visibility)

**IBIT** (on `watchlist.md`): premarket **-10.85%** (premarket_close $30.06 vs. prior close
$33.72), premarket_volume 57,686,414 — the largest on-watchlist premarket move this cycle by far.
Catalyst context (not same-day, but directionally consistent): recent broad bitcoin-ETF outflows
($5B bleed per Benzinga; $389M net outflows per Bloomingbit, both within the past ~1-2 weeks) —
consistent with the sharp BTC-wide selloff the Crypto 24/7 (§21) trigger has been tracking all
session (BTC down from ~$58.6k to ~$51.3k over the last several hourly cycles). This is the same
underlying move expressed in a different instrument, not independent new information.

## Other on-watchlist names with notable premarket moves (did not clear top-5 cut)

CRCL -8.61%, ZS +8.99%, RGTI +7.34%, BMNR -7.20%, PURR -6.73%, HOOD -6.52%, ETHA -5.97%, ANT +4.03%,
TPST -4.24%, KEEL -3.97%, SOFI -3.05%, GDX +3.04% — logged for completeness; none independently
news-checked this cycle (budget exhausted after the top-5 selection).
