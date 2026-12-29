# Premarket Shortlist — 2026-12-29T14:04:53Z / 2026-12-29T06:04:53-08:00 Pacific

**CONTEXT/PRIORITIZATION ONLY — NEVER A GATE.** Off-watchlist names are research-only. Every
candidate still requires fresh same-cycle data and the FULL current §5B/Bearish-Mirror-Gate/§20
gate before any trade, exactly as if this file didn't exist.

**SPY freshness basis**: `get_ohlcv(AMEX:SPY, 5m, session="extended")` most recent bar t=1798552800
vs. check epoch ~1798553030 — ~3.8 minutes old, real non-zero volume (1,065). The default
`session="regular"` call returned a stale bar (~17 hours old, from the prior regular close) —
**extended session must be explicitly requested for a valid premarket freshness check**; this is
worth noting for future cycles of this trigger. Premarket trading confirmed genuinely live this
cycle.

**Liquidity floor used**: no formal screener liquidity floor was applied this cycle — Step 3
(screener gainers/losers) was **skipped** due to a live TradingView quota warning
(`usage_notice: "Less than 10% of your daily tool-call quota remains"`) returned on the Step 2
batch calls. Shortlist below is drawn from Step 2's watchlist-only data, informally filtered to
names with real (non-negligible) premarket volume, consistent with the spirit of the liquidity
floor without spending the 2 additional screener calls. Off-watchlist liquid movers were not
surveyed this cycle as a result — flagged as a real coverage gap, not a silent omission.

## Shortlist (≤5)

| Ticker | On/off watchlist | Premarket % chg | Premarket volume | Catalyst | Prior regular-session close |
|---|---|---|---|---|---|
| RGTI | On-watchlist | +4.01% | 763,048 | **Verified**: Reuters/GlobeNewswire/TradingView, 2026-12-29 ~13:40-14:02Z — "Rigetti Installs and Secures Acceptance of 108-Qubit System in India," FY2026 revenue outlook ($20M) reaffirmed | $10.23 |
| TPST | On-watchlist | -2.20% | 20,553 | Unverified — catalyst check skipped, call budget exhausted | $0.2767 |
| ONDS | On-watchlist | +1.82% | 1,246,674 | Unverified — catalyst check skipped, call budget exhausted | $4.94 |
| ANT | On-watchlist | +1.27% | 1,464,413 | Unverified — catalyst check skipped, call budget exhausted | $154.16 |
| CRWV | On-watchlist | +0.98% | 633,364 | Unverified — catalyst check skipped, call budget exhausted | $57.79 |

Notable but excluded for thin premarket volume (not genuinely liquid premarket activity):
AMDG (-2.98%, vol 2,199 — also a §22 leveraged ETF, all_day_tradability untradable), CHIP (+2.44%,
vol 200), ZS (+1.60%, vol 2,061).

## Calls used this cycle
5 of 10 internal cap (2 SPY freshness checks + 2 watchlist batches + 1 news check on RGTI).
Stopped well under the internal cap because the real account-wide TradingView quota reported
<10% remaining partway through — Step 3 (screener) and further catalyst checks (Step 5 for
TPST/ONDS/ANT/CRWV) were skipped to conserve quota for the other scheduled triggers (First Scan,
Fresh Candle, Crypto 24/7) for the rest of the UTC day.
