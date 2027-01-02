# §26.E Strategy Approval Checklist — Mode B (Swing Trading, Ordinary Equities/ETFs)

Tracking record for the 9-item Strategy Approval checklist (CLAUDE.md §26.E), filled in for Mode B
equities/ETFs specifically (not §18 options, §19 LEAPS, §20 Mode C, §21 crypto, or §22
leveraged/inverse ETFs — each of those needs its own separate record). Items 1-5 are sourced
directly from CLAUDE.md's current text, summarized here, not invented. Items 6-9 are explicitly
OPEN — no strategy in this document has a complete record against this checklist yet, per §26.E's
own closing statement and the §25/§26 adoption narrative.

Created under the Stage 1 tracking requirement of the validation-workflow activation authorized
2027-01-02. This file tracks status; it is not itself a live trading authorization, and the §25
NEW-ENTRY PAUSE governs real order placement independent of anything recorded here.

## 1. Trading hypothesis — FILLED IN

Mode B (SWING_TRADING) trades 2-15 trading-day momentum and pullback setups in liquid,
exchange-listed common stocks and non-leveraged ETFs, on the premise that a name showing (a) a
verified catalyst/relative-strength driver and (b) at least one independently-confirming technical
role-group (trend/state, location, relative strength, volume, or momentum) has a higher-than-base-
rate chance of continuing in the confirmed direction over that holding window, provided entry is
timed to an hourly execution trigger rather than the daily setup alone. (CLAUDE.md §2, §5B.)

## 2. Exact entry and exit conditions — FILLED IN

**Entry** (§5B Swing Entry Gate / Bearish Mirror Gate): liquid common stock/ETF; verified catalyst,
sector tailwind, or checkable relative-strength/weakness driver; ≥1 of 5 distinct confirmation
role-groups (Trend/State, Location, Relative Strength/Weakness, Volume, Momentum); a valid
technical stop with R:R ≥1.3:1 (the ordinary Mode B floor — superseded by §25 item 4.4's ≥1.5:1
while the validation pause is active); outside the first/last 15 minutes of the session and any
30-minute macro/earnings blackout window (§4); both a daily-chart setup and a confirming hourly
execution trigger (§5B item 7).

**Exit** (§16 Locked Exit and Loss-Control Policy): mandatory resting broker stop placed
immediately on entry (§16 item 14); breakeven at +1R; trail under the 9/20 EMA or a rising swing
low as price extends; 50% profit-take at +2R (held until after a regular-session close on a
same-day entry), 25% more at +3R, remainder trailed; full exit on a 30%-retracement-from-peak once
≥+1.5R (§16 item 12); momentum-failure exit (two consecutive closes below the 20-EMA with
RSI/MACD both deteriorating); 7-trading-session time-stop if +0.5R hasn't been reached; gap-rule
immediate exit if price opens through the stop.

## 3. Defined invalidation conditions — FILLED IN

The initial stop itself **is** the invalidation condition — set at the nearest valid technical
support break, never exceeding 6% of entry price or 2% of equity (whichever is smaller, halved to
1% under the §16 item 16 active profit-factor throttle). A 9/20 EMA bearish cross while holding a
position is a documented invalidation event independent of the stop price (§13.B). No trade without
a computed stop is ever taken (§16 item 1 / Universal Safety Kernel item 4).

## 4. Position-sizing method — FILLED IN

`position_size(risk_dollars, entry, stop, direction)` per `dev_scanner/tv_structure.py`:
`risk_dollars` = lower of 2% of current equity or the stop-implied loss (halved under the active
throttle); quantity = risk_dollars / |entry − stop|, rounded down to a whole share, further capped
by the 40%-of-equity per-position cap and the 90%/10% total-deployed/cash ceiling (§3); refuses
(returns `None` → NO_TRADE) on a backwards stop rather than sizing via `abs()`. While the §25 pause
is active, the validation-phase limits (0.25% risk/trade, 1.5% aggregate, max 2 positions total
across all lanes) apply instead, per §25 item 2.

## 5. Documented execution model — FILLED IN

Order types: exact whole-share limit orders for entry (no fractional orders for an ordinary Mode B
entry — that's the separate §15 Tier-B pilot mechanism); real `stop_market`/`stop_limit` sell
orders for protective stops, placed immediately on fill and verified resting via `get_equity_orders`
(§16 item 14); breakeven/trailing/profit-take moves executed as real cancel-and-replace order
actions, never just documentation updates. Sequencing: `get_equity_tradability` →
`review_equity_order` → `place_equity_order` (entry) → confirm fill → place and verify the stop, in
that order, every time (Universal Safety Kernel item 7). Slippage assumptions: none built into the
sizing model itself — gap risk is handled by the gap-rule fallback (execute at the earliest eligible
price if price has already moved through the stop, §16 item 3/4) rather than by widening the stop
or assuming a guaranteed fill price.

## 6. Backtest results meeting §26.D's integrity conditions — **OPEN**

No backtesting engine exists in this codebase. `dev_scanner/` currently holds live-execution and
data-sourcing modules (`tv_structure.py`, `kraken_fallback.py`, `data_budget.py`) — no historical
backtest harness. See `reports/backtest_and_regime_classifier_spec.md` for the spec this item would
need to satisfy once built (no-lookahead, realistic costs, survivorship-bias handling, chronological
OOS split, SPY benchmark comparison). **Status: not started.**

## 7. Out-of-sample results — **OPEN**

Cannot exist until item 6's backtest exists and produces a chronological train/OOS split. **Status:
not started.**

## 8. Paper-trading results (§25 item 7.6) — **OPEN, now accumulating**

The 8-week/30-trade paper-trading record for Mode B ordinary equities/ETFs began accumulating
2027-01-02, per the validation-workflow activation authorized the same date — Mode B screening on
the two live triggers now logs every qualifying setup as a full §7 Trade Card tagged
`PAPER — NOT EXECUTED` and tracks it through simulated exit mechanics. **Status: in progress, 0
trades recorded as of this file's creation** — check `trades_log.md` for the current running count.

## 9. Independent performance reporting — **OPEN**

No reporting pipeline beyond the existing `trades_log.md`/§16 items 16-17 profit-factor/win-rate/
expectancy tally has been built specifically for this validation record (distinct per-strategy
reporting, isolated from Mode B's pre-pause live-trading history, per §25 item 6's own-strategy-
isolation principle). The paper-trading entries accumulating under item 8 should eventually be
tallied separately from Mode B's pre-2027-01-02 live track record, not blended with it, once enough
accumulate to report on. **Status: not started.**

## Summary

| Item | Status |
|---|---|
| 1. Trading hypothesis | Filled in |
| 2. Entry/exit conditions | Filled in |
| 3. Invalidation conditions | Filled in |
| 4. Position-sizing method | Filled in |
| 5. Execution model | Filled in |
| 6. Backtest results | **OPEN** |
| 7. Out-of-sample results | **OPEN** |
| 8. Paper-trading results | **OPEN — accumulating** |
| 9. Independent reporting | **OPEN** |

Per §26.E: "No strategy may be promoted to live trading based solely on backtesting" — and, more to
the point here, this record shows Mode B equities/ETFs currently has no backtest, no OOS result, and
no paper-trading record at all yet (items 6-9 all open). Live trading for this lane remains governed
entirely by the §25 NEW-ENTRY PAUSE and, if/when separately authorized, the §25 item 2 validation-
phase limits — nothing in this file changes that authorization state.
