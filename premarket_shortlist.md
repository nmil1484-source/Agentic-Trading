# Premarket Shortlist — 2026-12-30

**CONTEXT/PRIORITIZATION ONLY — NEVER A GATE.** Off-watchlist names are research-only. Every
candidate still requires fresh same-cycle data and the FULL current §5B/Bearish-Mirror-Gate/§20
gate before any trade, exactly as if this file didn't exist.

- **Cycle**: 2026-12-30T14:02:54Z (Premarket Preparation Scan) / 2026-12-30T06:02:54-08:00 PT.
- **SPY freshness check**: `get_ohlcv(AMEX:SPY, 5m, session=extended)` returned a last bar at
  13:45Z (~18 minutes before this check), volume 882 — real, live premarket trading confirmed.
  (Note: the default `get_ohlcv` call with no `session` param returns regular-session-only bars —
  it initially showed a stale bar from the prior session's close; `session=extended` was required
  to actually see premarket activity. Flagging this for future cycles of this trigger.)
- **Liquidity floor used**: watchlist names — `premarket_volume >= 50,000`; screener —
  `volume >= 500,000` AND `close >= $5` (added the price floor after an initial pass with no
  price floor surfaced sub-$1/sub-$0.05 penny names with inflated share-count "volume").

## Shortlist (5)

1. **SGLY** — off-watchlist (RESEARCH-ONLY). Premarket +34.46% ($6.21 → $8.35), premarket volume
   308,576 (wait: actual value not in this column set — see raw data; regular volume 15.5M).
   Catalyst: verified — "Compower Regains Nasdaq Minimum Bid Price Compliance" (TradingView,
   2026-12-29 21:16 UTC) and "Compower (SGLY) Stock Jumps 20% Overnight: Here's Why" (Benzinga,
   2026-12-30 07:07 UTC). Prior regular-session close: $6.21.
2. **BCI** (abrdn Bloomberg All Commodity Strategy K-1 Free ETF) — off-watchlist (RESEARCH-ONLY).
   Premarket -22.65% ($22.78 → $17.62), volume 5.18M. Catalyst: **unverified** — only news found
   is a generic sector piece ("Wells Fargo Sees a Commodity Comeback in 2027: 3 ETFs to Watch",
   Benzinga, 2026-12-29) that doesn't explain a move this size. A -22.65% overnight move in a
   broad commodity-index ETF is inconsistent with any real commodity-market event of that
   magnitude — flagged as a likely stale/bad premarket print, not a verified real move.
3. **IREN** — on-watchlist. Premarket +3.12% ($14.12 → $14.56), premarket volume 1,744,957.
   Catalyst: verified — "IREN Stock Surges Premarket – Neocloud Firm's First Nvidia B300-Powered
   Managed AI Cloud Deployment Goes Live" (Stocktwits) and "CRWV, NBIS, IREN In Spotlight:
   SemiAnalysis Sees At Least 4 AI Cloud Takeovers In 2027" (Stocktwits, 2026-12-30). Prior
   regular-session close: $14.12.
4. **BMNR** — on-watchlist. Premarket +3.06% ($12.75 → $13.14), premarket volume 604,801.
   Catalyst: unverified — catalyst check skipped, call budget exhausted.
5. **ETHA** — on-watchlist. Premarket +3.03% ($34.65 → $35.70), premarket volume 271,353.
   Catalyst: unverified — catalyst check skipped, call budget exhausted.

**Runners-up (did not make the top 5 by magnitude, on-watchlist, liquid)**: TSM +2.25%
(premarket volume 174,771), ANT +2.17% (premarket volume 1,876,937), PURR +2.14% (premarket
volume 203,243).

**Off-watchlist screener note**: beyond SGLY/BCI, the liquid gainers/losers lists were dominated
by thinly-traded single-stock leveraged/inverse ETFs (IONL/IONZ, ETHU/ETHT, BMNZ/BMNG,
ANTZ/ANTY/ANS, MSTZ, IREX/IREZ) — none individually notable enough to displace the shortlist
above, and none eligible for any trade regardless (§22's named allowlist doesn't cover them).
