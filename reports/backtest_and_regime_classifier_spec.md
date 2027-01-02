# Backtest Engine and Market-Regime Classifier — Specification (Not Implementation)

This is an outline/spec document for two pieces of future work §25/§26 both require before live
trading can be fully validated: a backtesting engine (`dev_scanner/backtest.py`, not yet built) and
a 6-state market-regime classifier (§26.B, not yet built). **Neither is implemented by this
document — both remain open items**, tracked here so future work has a concrete target to build
against rather than starting from nothing. Created as part of the Stage 1/2 tracking work
authorized 2027-01-02.

## 1. `dev_scanner/backtest.py` — minimum spec

### 1.1 No-lookahead
Must reuse `dev_scanner/tv_structure.py`'s existing `completed_bars()` discipline exactly as the
live triggers already do — a bar is only usable as input to a decision once it has genuinely
closed, including the session-aware daily-bar fix (a daily bar's true completion is the regular
session's close, not a flat 24h). Any simulated decision at bar N may only see bars 0..N-1 (or N
itself once N has fully closed) — never a later bar's data, even indirectly through a pre-computed
indicator that was calculated using future bars.

### 1.2 Realistic spreads, fees, and slippage
Every simulated fill must model:
- A spread cost (bid/ask, not just the last trade price) — use historical bid/ask if the data
  source provides it; otherwise a conservative fixed-bps assumption, stated explicitly and applied
  consistently, never zero.
- Robinhood's actual fee schedule (regulatory fees on sells; this account has shown near-zero
  commission on most fills per the broker data, but regulatory/SEC fees on sell orders are real and
  should be modeled, not assumed away).
- Slippage on market/stop orders specifically — a stop order does not guarantee the stop price;
  model a worse-than-stop fill with some probability/magnitude on a gap day, consistent with this
  account's own documented gap-rule fallback behavior (§16 item 3/4).

### 1.3 Survivorship-bias note
A backtest run only on names currently on `watchlist.md` or the §21/§22 allowlists is biased toward
survivors — any name that was delisted, went bankrupt, or was removed from a screened universe
during the backtest period would be silently excluded, overstating historical performance. The
engine must either (a) use a point-in-time universe snapshot if one can be reconstructed, or (b)
explicitly document this limitation in every backtest report's own output, rather than silently
running only against today's surviving universe. Corporate actions (splits, reverse splits, ticker
changes, mergers) must also be handled — a backtest computing returns across a stock split without
adjusting prices will produce a nonsensical result.

### 1.4 Chronological out-of-sample split
No random shuffling. Split the historical data chronologically: an in-sample (training) period used
to validate the strategy's rules are being followed correctly, and a later, genuinely held-out
out-of-sample period the strategy's parameters were never tuned against. This mirrors §26.D's own
explicit requirement and guards against the exact overfitting problem this account's own change
history (§12) already documents happening with *live* rule-tuning — the same discipline needs to
apply to backtested rule-tuning too.

### 1.5 Passive-benchmark comparison
Every backtest report must show the strategy's return against a simple buy-and-hold SPY benchmark
(or, for a crypto-specific backtest, buy-and-hold BTC) over the identical period, net of the same
fee/slippage assumptions applied to the benchmark's own entry/exit (a single buy-and-hold has
minimal transaction costs, but state them). A strategy that merely beats zero, or barely beats its
own benchmark after costs, is not validated — per §26.D's "never select a strategy solely because it
has the highest historical return" principle.

### 1.6 Required output metrics (§25 item 6)
Every backtest run must report, per strategy, independently (never blended across strategies):
- Win rate, profit factor, gross profit/loss (same definitions as §16 item 16's live tally, so
  backtest and live results are directly comparable).
- Average winning trade / average losing trade.
- Average reward-to-risk actually achieved (realized R-multiple), distinct from the R:R planned at
  entry.
- Maximum drawdown (peak-to-trough on the backtest's own cumulative P&L curve).
- Planned vs. actual risk per trade (how often and by how much a loss exceeded its planned stop-
  implied risk, e.g. from a simulated gap).
- Slippage and fees, aggregated.
- The passive-benchmark comparison from 1.5.

### 1.7 Not built by this document
No code exists yet. This section is the target spec; building `dev_scanner/backtest.py` against it
is separate future work, itself subject to the same testing discipline every other `dev_scanner/`
module in this repo uses (a companion `test_backtest.py` with meaningful coverage before being
relied on for any real approval decision).

## 2. §26.B Market-Regime Classifier — outline

CLAUDE.md §26.B requires classifying the current market as one of six states before any strategy
trades, gating each strategy to only the regime(s) it has been validated in. **Not yet implemented
— no regime classifier exists in this codebase today.**

### 2.1 The six states and plausible data sources

| State | Plausible signal(s) | Available building blocks |
|---|---|---|
| Uptrend | Price above a rising longer-term average (e.g. 50/200-day SMA), positive trend-strength reading | `tv_structure.py`'s `ema()` on daily bars; ADX-style trend-strength (previously used briefly in §21 item 3, removed 2026-10-28 — could be revisited here specifically as a regime input rather than a per-trade filter) |
| Downtrend | Mirror of the above — price below a falling longer-term average | Same tools, inverted |
| Sideways | Price oscillating within a range with no clear directional average slope; low ADX/trend-strength | `swing_points()`/`pullback_depth()` to detect range-bound structure; low realized-volatility read |
| High volatility | Elevated ATR relative to its own recent history, or a realized-volatility spike | `tv_structure.py`'s `atr14()`; compare current ATR to its own trailing average (an ATR-percentile read, not yet built) |
| Low volatility | The inverse — ATR compressed relative to its own recent history | Same ATR-percentile approach |
| Abnormal liquidity/market conditions | Unusually wide spreads market-wide, or a broad circuit-breaker-type event (the existing SPY/QQQ >1.5% market-shock check, §6, is a related but narrower existing signal) | The existing §6 market-shock check; the new §26.C per-name spread floor, aggregated market-wide, could be a proxy signal if enough names widen simultaneously |

The FTA Regime Dashboard (§8 item 2, `/api/dashboard-data`'s `regime.call` field) already supplies
a related but differently-shaped macro read ("cautious," etc.) — useful as a cross-check/context
input, not a drop-in replacement for this six-state classifier, since it classifies macro regime,
not per-instrument technical regime.

### 2.2 How it would gate screening once built

Per §26.B: a strategy only trades in a regime it has been validated in (per its own §26.E approval
record, item 6/7's backtest/OOS results broken out by regime, per §26.G's "performance by regime"
monitoring field). Concretely, once built, a trigger's screening step would compute the current
regime classification once per cycle (shared across every candidate that cycle, not recomputed per
symbol) and check it against each strategy's own validated-regime list before allowing that
strategy's Stage-2 evaluation to proceed — a strategy with no regime-specific validation data yet
(true for every strategy in this document today) would need an explicit default: either "block
entirely until regime-specific validation exists" or "allow with a flag," which is itself a decision
for explicit user instruction when this is actually built, not assumed here.

### 2.3 Not built by this document

No classifier function exists yet anywhere in `dev_scanner/`. This section is the outline a future
implementation should satisfy; building it, wiring it into the live triggers, and deciding the
default behavior for a not-yet-regime-validated strategy are all separate future work.
