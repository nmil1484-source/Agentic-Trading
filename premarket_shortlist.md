# Premarket Shortlist

**CONTEXT/PRIORITIZATION ONLY — NEVER A GATE.** This list is research/prioritization input for
later Mode B/C screening cycles. Appearing here grants no trading authority, confirms no gate
item, and substitutes for no §5B/Bearish-Mirror/§20/§21 requirement. Every name still needs full,
independent verification in its own cycle before it can reach a Trade Card. The Premarket
Preparation Scan trigger (`trig_01FRC5Yt8UVcGH8GxcAURYXX`) has no order-placement authority of any
kind and never calls an order-adjacent tool.

## Cycle: 2026-12-23T14:12:54Z (fired) / report compiled ~2026-12-23T14:30Z UTC (6:30 AM PT)

- **SPY freshness check**: `get_ohlcv(AMEX:SPY, 5m, count=3, session=extended)` — last bar `t`
  ~23 minutes old with real non-zero volume (1,186 shares on the last 5m bar). Premarket trading
  judged genuinely live this cycle; this cycle's `premarket_*` reads are trusted on that basis.
- **Liquidity floor used**: regular-session `volume >= 500,000` shares, applied identically to
  both the watchlist batch and the screener results. Note: at this floor, the screener pool was
  dominated by sub-$3 penny/microcap names showing double-digit % premarket moves (common for
  cheap stocks even at modest share volume) — none of those read as genuinely liquid, notable
  movers in the way this scan intends, so the screener pool contributed no shortlist candidates
  this cycle (see below).
- **Call budget used**: 10 of 10 (2 SPY session-parameter calls, 2 watchlist batch calls covering
  all 76 `watchlist.md` names, 2 screener calls (gainers + losers), 4 news checks).

## Shortlist (5)

1. **ONDS** — on-watchlist. Premarket +5.50% (premarket_close $4.969 vs. regular close $4.71),
   premarket volume 2,033,226. **Verified catalyst**: $60M European NATO defense contract secured
   by Ondas' DZYNE subsidiary (Seeking Alpha / TradingView / ACCESS Newswire, published
   ~2026-12-23T13:45Z, ~1h before this cycle — directly explains the move). Prior regular-session
   close: $4.71.
2. **TSM** — on-watchlist. Premarket -2.35% (premarket_close $338.95 vs. regular close $347.09),
   premarket volume 199,823. **Unverified** — no single dated TSM-specific catalyst found this
   cycle; recent headlines are several days old (Texas fab, November revenue). Backdrop appears
   to be broader Asia-tech/semiconductor weakness overnight (Taiwan peers MediaTek/Delta
   Electronics both down, a Congressional bill advancing to tighten China chip-export curbs).
   Prior regular-session close: $347.09.
3. **DELL** — on-watchlist. Premarket -2.07% (premarket_close $341.50 vs. regular close $348.72),
   premarket volume 45,124. **Unverified** — no same-day DELL-specific catalyst found; most recent
   news is a weekly recap of an already-known Q3 beat. Prior regular-session close: $348.72.
4. **SPCX** — on-watchlist. Premarket +1.95% (premarket_close $153.27 vs. regular close $150.35),
   premarket volume 1,590,009. **Verified catalyst**: reports that Nvidia/SpaceX are drawing
   closer to a $250B AI-chip deal (Stocktwits, published ~2026-12-23T12:47Z), alongside continued
   analyst coverage (BofA, Morgan Stanley) of the recent Starship full-stage recovery. Prior
   regular-session close: $150.35.
5. **PURR** — on-watchlist. Premarket -1.93% (premarket_close $8.12 vs. regular close $8.28),
   premarket volume 187,352. **Unverified — catalyst check skipped, call budget exhausted.** Prior
   regular-session close: $8.28.

**Not shortlisted but notable for context**: AMDG showed a large premarket move (-2.71%) but its
regular-session volume (37,793) sits far below the liquidity floor and was excluded as illiquid/
thin, consistent with this file's own standing practice.
