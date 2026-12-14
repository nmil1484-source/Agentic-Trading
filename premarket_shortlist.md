# Premarket Shortlist — 2026-12-14

**CONTEXT/PRIORITIZATION ONLY — NEVER A GATE.** Off-watchlist names are research-only. Every
candidate still requires fresh same-cycle data and the FULL current §5B/Bearish-Mirror-Gate/§20
gate before any trade, exactly as if this file didn't exist.

- **Generated:** 2026-12-14T14:07:50Z UTC / 2026-12-14T06:07:50 Pacific
- **SPY freshness basis:** `get_ohlcv(AMEX:SPY, interval="5m", count=3, session="extended")`
  returned a last bar ~12 minutes old with real volume (7,130 shares) — premarket trading is
  genuinely live this cycle; all `premarket_*` reads below are trusted on that basis.
- **Liquidity floor used:** screener-level `volume >= 1,000,000` (regular-session volume) AND
  `close >= $10` (added after an initial `volume >= 500,000` pass with no price floor surfaced
  only penny/micro-cap noise with huge % moves — excluded here, consistent with the gap already
  flagged on 2026-12-11's shortlist), narrowed further to `premarket_volume >= 50,000` when
  ranking the combined watchlist + screener pool for the final shortlist, applied identically to
  watchlist names.
- **Calls made this cycle:** 10 of 10 (at the hard cap) — 1 SPY freshness check, 2 watchlist
  batch calls (76 names), 2 screener calls (gainers/losers), 1 supplementary screener re-run with
  the added price floor (see note above — the first unfiltered pass is not counted as wasted
  since it's what revealed the penny-stock gap), 4 news/catalyst checks. Note: the arithmetic
  above is 10 distinct TRADING_VIEW_2 calls total (1+2+2+1+4); the budget was exactly exhausted,
  so SLS's catalyst check was skipped (see below).

## Shortlist (top 5 by |premarket % change|, floor applied)

| Ticker | Status | Premarket % | Premarket vol | Prior close | Catalyst |
|---|---|---|---|---|---|
| ORKA | off-watchlist (RESEARCH-ONLY) | +11.88% | 185,586 | $94.07 | **Verified**: Oruka Therapeutics announced positive Week 52 results from the EVERLAST-A trial (ORKA-001, psoriasis), supporting Phase 3 acceleration (GlobeNewswire/Quartr/TradingView, all dated today, 2026-12-14) |
| LEGN | off-watchlist (RESEARCH-ONLY) | +8.70% | 417,322 | $16.79 | **Verified**: Legend Biotech gained after early-stage trial data (LB2501, lymphoma) showed a 100% response rate at dose level 2 (Seeking Alpha/GlobeNewswire/TradingView, all dated today, 2026-12-14) |
| ANTO | off-watchlist (RESEARCH-ONLY) | -7.23% | 139,364 | $26.42 | **No independent catalyst** — ANTO is a Direxion 2x leveraged product tracking **ANT** (Anthropic, already on `watchlist.md`), confirmed via a 2026-11-27 PR Newswire launch notice ("Anthropic Goes Public. Direxion Goes 2X, Long or Short."). Its move is explained by ~2x amplification of ANT's own -3.54% premarket decline, not a distinct event. |
| BMY | off-watchlist (RESEARCH-ONLY) | -7.16% | 1,581,295 | $59.90 | **Verified**: Bristol-Myers Squibb (J&J-partnered) anticoagulant failed a late-stage secondary stroke trial — multiple wires same day (Reuters/Dow Jones/Barron's/Seeking Alpha, 2026-12-14) |
| SLS | off-watchlist (RESEARCH-ONLY) | -5.80% | 718,812 | $16.56 | **Unverified** — catalyst check skipped, call budget exhausted (10/10 reached on BMY) |

## On-watchlist moves this cycle (none cleared the top-5-by-magnitude cut)

The largest on-watchlist premarket mover was **PURR** (+4.55%, premarket_close $7.3188 vs. prior
close $7.00, premarket_volume 198,275) — real and reasonably liquid, but smaller in magnitude than
every name in the shortlist above. Other on-watchlist names with a premarket move >1.5% and
premarket_volume >= 50,000 (not independently news-checked this cycle, budget exhausted after the
shortlist's own catalyst checks): ORCL +2.24% (premarket_volume 763,175), RKLB +2.70%
(premarket_volume 372,766), BMNR +1.33% (premarket_volume 395,129), NOW +1.56% (premarket_volume
310,876), TSLA +1.64% (premarket_volume 419,801), MU +1.50% (premarket_volume 1,105,545), AMZN
+0.40% (premarket_volume 193,233) is below the magnitude cut but flagged for completeness given its
size. ANT itself (on-watchlist) moved -3.54% premarket (premarket_volume 3,060,428, by far the most
liquid on-watchlist mover this cycle) — below the top-5 cut, but the proximate cause of ANTO's
listed move above.
