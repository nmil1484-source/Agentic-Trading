# Premarket Shortlist — 2026-12-11

**CONTEXT/PRIORITIZATION ONLY — NEVER A GATE.** Off-watchlist names are research-only. Every
candidate still requires fresh same-cycle data and the FULL current §5B/Bearish-Mirror-Gate/§20
gate before any trade, exactly as if this file didn't exist.

- **Generated:** 2026-12-11T14:08:05Z UTC / 2026-12-11T06:08:05 Pacific
- **SPY freshness basis:** `get_ohlcv(AMEX:SPY, interval="5m", count=3, session="extended")`
  returned a last bar ~4 minutes old with real volume (4,688 shares) — premarket trading is
  genuinely live this cycle; all `premarket_*` reads below are trusted on that basis.
- **Liquidity floor used:** screener-level `volume >= 500,000` (regular-session volume, both
  screener calls), narrowed in practice to `premarket_volume >= 50,000` when selecting the final
  shortlist — several screener hits cleared the regular-session volume floor on paper but showed
  near-zero actual premarket activity (e.g. two names with premarket_volume under 1,000 despite
  high regular-session volume), which is not genuine premarket liquidity. **Flagged plainly: even
  with both floors applied, every name that cleared is a sub-$5 penny/micro-cap** (closes ranging
  $0.30–$3.34) — the volume-based floor does not exclude penny names the way a price floor would;
  same gap a prior cycle's shortlist already flagged. No price floor was applied this cycle (not
  specified in the trigger's own instructions), so this is disclosed rather than silently patched.
- **Calls made this cycle:** 10 of 10 (at the hard cap).

## Shortlist (top 5 by |premarket % change|, floor applied)

| Ticker | Status | Premarket % | Premarket vol | Prior close | Catalyst |
|---|---|---|---|---|---|
| XHG | off-watchlist (RESEARCH-ONLY) | +58.28% | 2,269,147 | $2.90 | **Verified**: proposed $30.0M strategic investment to launch a "longevity technology platform" (PR Newswire/GlobeNewswire/Dow Jones, 2026-12-09) |
| SLNH | off-watchlist (RESEARCH-ONLY) | +45.59% | 49,797,692 | $0.3165 | **Verified**: Soluna and Applied Digital closed the Dorothy 3 joint venture; ChronoScale signed a $1.053B+ data-center lease for 52+ MW (Dow Jones/PR Newswire/TradingView, all dated today, 2026-12-11) |
| NIVF | off-watchlist (RESEARCH-ONLY) | -43.06% | 1,697,120 | $0.2968 | **Unverified** — most recent headline (~16 days old, a K25.ai stake gain) does not explain today's move; no fresh dated catalyst found |
| YFOR | off-watchlist (RESEARCH-ONLY) | -36.28% | 117,160 | $1.02 | **Verified**: at-the-market offering upsized to $50M from $20M (dilutive — SEC filing via Reuters, ~15-16 hours old) |
| YSXT | off-watchlist (RESEARCH-ONLY) | +32.04% | 13,512,466 | $3.34 | **Unverified** — most recent headline (~59 days old, a shareholder-meeting notice) does not explain today's move; no fresh dated catalyst found |

## On-watchlist moves this cycle (none cleared the top-5-by-magnitude cut)

Every screener-sourced penny/micro-cap name above moved far more in percentage terms than
anything on `watchlist.md` this cycle — the largest on-watchlist premarket mover was **DELL**
(-6.97%, premarket_close $307.00 vs. prior close $329.99, premarket_volume 576,825), a real gap
but an order of magnitude smaller than the screener names above. Other on-watchlist names with a
premarket move >2% (not independently news-checked this cycle, budget exhausted after the top-5
selection): DUOL +4.64% (thin, premarket_volume 9,178), LMND +3.22% (thin, premarket_volume
23,263), VST +3.08%, KEEL +2.96% (penny, $1.33 close), AMDG +2.64% (very thin, premarket_volume
1,750), GOOG -2.26% (premarket_volume 777,900, the most liquid on-watchlist mover), CVX -3.51%
(thin, premarket_volume 20,078).
