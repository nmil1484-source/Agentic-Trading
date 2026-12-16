# Premarket Shortlist

**CONTEXT/PRIORITIZATION ONLY — NEVER A GATE.** This list is research/prioritization input for
later Mode B/C screening cycles. Appearing here grants no trading authority, confirms no gate
item, and substitutes for no §5B/Bearish-Mirror/§20/§21 requirement. Every name still needs full,
independent verification in its own cycle before it can reach a Trade Card. The Premarket
Preparation Scan trigger (`trig_01FRC5Yt8UVcGH8GxcAURYXX`) has no order-placement authority of any
kind and never calls an order-adjacent tool.

## Cycle: 2026-12-16T14:07:49Z (fired) / report compiled ~2026-12-16T14:18Z

- **SPY freshness check**: `get_ohlcv(AMEX:SPY, 5m, count=3, session=extended)` — last bar
  `2026-12-16T14:05:00Z`, close $692.59, volume 6,399 shares, ~2.93 minutes old at read time.
  **Premarket data confirmed genuinely live** (well within the ~15-20 min staleness threshold,
  real non-zero volume) — not `DATA_STALE_LIKELY_HOLIDAY_OR_OUTAGE`.
- **Liquidity floor used (screener pool)**: `volume >= 500,000` (regular-session shares).
- **Watchlist universe**: full current `watchlist.md` pool, 76 names (confirmed via file read),
  via two `mcp-tv-get-symbol-data-batch` calls (50 + 26 symbols) using the file's own verified
  TradingView exchange-prefix table.
- **Screener pool**: two `mcp-tv-run-screener` calls (gainers desc / losers asc by
  `premarket_change`, `volume >= 500,000` filter, limit 20 each) — the overwhelming majority of
  both results were sub-$5 penny/micro-cap tickers with extreme, largely noise-driven swings; only
  three off-watchlist names cleared a genuine liquidity/profile bar for inclusion below.

## Shortlist (5)

| # | Ticker | On watchlist? | Premarket % chg | Premarket vol | Prior close → premkt close | Catalyst (verified via `get_news`) |
|---|--------|---------------|------------------|----------------|------------------------------|--------------------------------------|
| 1 | **XENE** (Xenon Pharmaceuticals) | No — research-only | **+27.34%** (regular +2.00% y'day) | — (screener; ~1.3M daily vol) | $42.33 → $53.90 | **Verified.** Phase 3 depression-therapy trial met its primary endpoint (Reuters/Seeking Alpha, published ~2026-12-16). Real, dated, strong catalyst. |
| 2 | **JBL** (Jabil) | No — research-only | **+20.67%** (regular +1.75% y'day) | — (screener; ~2.2M daily vol) | $237.56 → $286.67 | **Verified.** FY27 outlook raised alongside a Q1 earnings beat; dpa-AFX headline explicitly cites the 13.3% surge. Real, dated, strong catalyst. |
| 3 | **ALKS** (Alkermes) | No — research-only | **+14.37%** (regular flat) | — (screener; ~3.2M daily vol) | $53.39 → $61.06 | **Verified.** Positive Phase 2 results for alixorexton in idiopathic hypersomnia (Reuters/TradingView). Real, dated, strong catalyst. |
| 4 | **CBRS** (Cerebras Systems) | **Yes** | **+9.22%** | 350,623 | $108.97 → $119.02 | **Verified.** Positive analyst call following three new hyperscaler deals (GuruFocus). Fits the day's broader AI-datacenter theme (see note below). |
| 5 | **AMD** | **Yes** | **+6.94%** | 1,043,334 | $415.79 → $444.65 | **Unverified from available headlines** — top 3 AMD headlines are an insider-sale disclosure and a stale BofA price-target cut (published the prior session), neither bullish. No AMD-specific same-day catalyst surfaced; the move looks sector-wide (see note below), not single-name-driven. |

## Context notes (not gating, not a confirmation of any gate item)

- **Broad semiconductor/AI-datacenter premarket strength today**, beyond just the shortlist:
  STM (+8.56%), MU (+5.12%), CRWV (+5.58%), VRT (+4.44%), DRAM (+4.36%), INTC (+4.62%), NBIS
  (+3.18%), HPE (+3.32%), TSM (+3.20%), ORCL (+3.27%), ANT (+3.11%) all showed meaningful premarket
  moves in the same direction. CBRS's own catalyst (hyperscaler deals) plausibly ties into this
  same theme. Worth keeping in mind as sector-rotation context (§8 item 10) for the next Mode B/C
  cycle's prioritization — not a gate, not a confirmation of any single name's own catalyst.
- **AMDG** (on watchlist, §22 leveraged-ETF allowlist) showed the single largest raw premarket move
  on the entire pool (+10.88%, close $48.14 → premarket $53.38) but is excluded from the shortlist
  above on liquidity grounds alone — regular-session volume was only 32,274 shares, too thin to
  treat as a genuinely actionable premarket signal. Flagged here for visibility, not included as a
  ranked candidate.
- **Negative side**: IBIT (-3.74%), GDX (-2.67%), ETHA (-2.66%), DIS (-2.48%), TTD (-3.40%), SLV
  (-1.66%), GLD (-1.72%) all showed meaningful premarket weakness; none had a same-day catalyst
  checked this cycle (budget was fully spent on the 5 positive-side names above) — available for a
  future cycle's own research pass.
- **Screener pool caveat**: aside from XENE/JBL/ALKS, the `volume >= 500,000` screener filter
  mostly surfaced sub-$5 penny/micro-cap names with 10-100%+ swings in both directions (e.g.
  OLB, LIDR, NWGL, HAIN, CDT) — these are share-count-liquid but not dollar-liquid or
  research-worthy at this scan's depth, and were excluded from the shortlist.

## Budget

10 of 10 read-only calls used this cycle (1 SPY freshness + 2 watchlist batch + 2 screener +
5 catalyst checks). No order-placement, order-review, or order-modification tool was called at
any point in this cycle.
