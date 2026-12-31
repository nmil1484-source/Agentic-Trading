# Near-Miss Queue — Persistent Unresolved-Candidate Tracker

**Added 2026-11-03, user-approved ("Authorize the near-miss queue repair only... Keep AMD
prioritized for options research once its existing earnings restrictions permit evaluation").**
This file persists candidates that failed exactly one specific, named gate item on their most
recent full evaluation (a genuine near-miss, not a structural reject) across cycles, so they are
automatically prioritized for reassessment on fresh completed data instead of being mentioned once
in `trades_log.md` and then silently dropped. That gap was real and specific: TEM and CVX were
both flagged "worth a fresh hourly-trigger check next cycle" in the 2026-11-03T17:55:31Z entry, and
neither was actually re-checked in either of the two Mode B/C cycles that followed (18:55:15Z,
19:55:33Z) — each of those cycles instead drew a fresh rotation batch and never returned to them.

**This file changes NO gate, threshold, risk limit, or permission.** It only tracks WHICH
candidates get reassessment priority and WHEN they age out of consideration. §13.G's volume
clause text, every R:R floor, every confirmation-count floor, every position/risk cap, and every
instrument permission are read fresh from CLAUDE.md on every reassessment, exactly as for a
brand-new candidate — this queue never grants a shortcut, waiver, or relaxed recheck. The §13.G
"or clear accumulation/distribution" alternative-evidence-route proposal discussed separately this
session is **not** part of this authorization and is not applied anywhere in this file.

## Mechanism (reference — operative step text lives in each trigger's own prompt)

1. **Entry criteria.** A candidate is added when a Stage-2 full-gate evaluation clears every
   required item except exactly one — a true near-miss. A structural absence (no catalyst at all,
   0-of-5 confirmations, no computable stop) is an ordinary reject, not a near-miss, and is not
   queued. Record: symbol, mode/instrument, the single failed item (cited exactly, with the
   measured value vs. threshold), every other item's pass evidence, the data/candle timestamp
   used, and the cycle timestamp added.
2. **Reassessment priority.** Every eligible screening cycle (Mode B/C entry-screening, first-scan,
   and crypto), reassess queued candidates before drawing that cycle's normal Stage-2 rotation
   batch — using the full current gate, every item re-verified fresh on the newest completed
   candle, never just re-checking the one item that previously failed (a previously-passing item
   can have changed too).
3. **Budget/coverage preservation.** Reassessment draws from the EXISTING Stage-2 cap (12/cycle for
   Mode B/C; the already-mandatory full-allowlist batch call for crypto and the already-mandatory
   full-9-name §22 screen) — it is never an addition to either. For the general equity/options
   queue specifically (the §22 leveraged/inverse-ETF entries below are already fully re-screened
   every cycle regardless via the existing mandatory §22 step, so they draw no separate slot):
   reserve **up to 5 of the 12 Mode B/C Stage-2 slots per cycle** for queue reassessment (fewer if
   the queue has fewer than 5; 0 reserved if empty), leaving at least 7 slots/cycle for the normal
   least-recently-evaluated-first rotation. *Calibration filled in by Claude — the user specified
   the principle ("preserve required coverage and the current budget"), not this exact split.
   Chosen so today's 5-item backlog can clear in one cycle while a majority (7/12) of rotation
   capacity is still preserved; this reservation shrinks automatically as the queue shrinks, and
   the resulting temporary reduction in new-name rotation throughput (12→7/cycle while the queue is
   at its current size) must be stated plainly in that cycle's log, not glossed over.* If more than
   5 items are queued, reassess the 5 longest-since-last-reassessed first (same least-recently-
   evaluated-first principle as ordinary rotation); the rest simply wait for the next eligible
   cycle — not penalized, not removed.
4. **Outcome handling, every reassessment:**
   - **Cleared** (now passes every gate item): remove from the queue, proceed exactly as an
     ordinary freshly-qualifying candidate — normal Trade Card, sizing, caps, existing autonomous
     authority. No fast-track into an order; the full normal entry process still applies in full.
   - **Still a near-miss** (same or a different single item fails): update the failed-item field,
     the data timestamp, and increment `cycles_checked`. Stays queued.
   - **Invalidated** (a *different, structural* item now fails — confirmations drop out, catalyst
     is contradicted or stale, or price has moved through the level that would have been the
     stop): remove immediately, log as invalidated with the new failing evidence. It is a reject
     now, not a near-miss.
   - **Ineligible** (removed from `watchlist.md`, or a tradability/halt check fails): remove
     immediately regardless of time in queue, log as ineligible.
5. **Expiration — explicit, time-based**, mirroring this document's own existing exit-side
   time-stop philosophy (§16 item 8's 7-trading-session time-stop; §21 item 5's 10-calendar-day
   crypto time-stop) applied here to a not-yet-entered candidate:
   - Mode B/C equities, §18/§19 options/LEAPS, §22 leveraged/inverse ETFs: **7 trading sessions**
     in the queue without clearing → remove, log as expired.
   - Crypto: **10 calendar days** without clearing → remove, log as expired.
   *Calibration filled in by Claude for consistency with the existing exit-side numbers — the user
   specified "remove when invalidated or expired under an explicit documented rule," not these
   exact figures; adjustable.*
6. **No gate/risk/permission change of any kind**, restated: nothing in this file raises, lowers,
   or bypasses any CLAUDE.md number or instrument permission. Every reassessment re-reads CLAUDE.md
   live.

## Current queue — Mode B/C equities / §13.G

Reassessed from the reserved Stage-2 slots (item 3 above). All five entries below were last
checked in the cycle shown and have NOT been reassessed since — this is the exact backlog this
repair exists to clear starting at the next eligible cycle.

| Symbol | Instrument | Failed item (exact) | Other items' status | Data timestamp used | Added | Cycles checked | Expires (7 sessions) |
|---|---|---|---|---|---|---|---|
| ~~HIMS~~ | **RESOLVED 2026-12-15T16:03:17Z (Fresh Candle) to NO_TRADE — equity-thesis Bearish Mirror Gate cleared in full, instrument-fit fails. Same category as HPE/NOW/IREN (2026-11-17/2026-12-14).** Today's first completed hourly bar (15:00-16:00Z) closed $11.665 — `current_below_prior_swing_low: True` against the prior 1h swing low $11.71, the first genuine completed-bar confirmation after 3 cycles of live-price-only testing. RSI14(1h) 16.91 (deeply oversold, falling) and MACD bearish — Momentum confirms independently; Trend/State (EMA9<EMA20 on both 1h and daily) also confirms. Item 2 (relative weakness, already strong at the last check, -5.55pp HIMS vs SPY) and item 3 (≥1-of-5 role-groups) both already cleared per the prior entry and are unchanged/strengthened. Item 7 now clears — equity-thesis R:R computed fresh via `atr_target()`/`risk_reward()` (entry $11.68, stop $11.85, target $11.29075 via 1.5×ATR14(1h)=$0.2595) = **≈2.29:1**, clears the 1.3:1 floor comfortably. **But instrument-fit fails decisively**: checked real live HIMS put quotes at the 2027-01-15 expiration (31 DTE, within the 21-75 window) — $9p (delta -0.2098, ask $0.40, clears the ~0.20 delta floor), $10p (delta -0.3358, ask $0.74), $11p (delta -0.4779, ask $1.21). Using `option_realistic_exit_value()` (first-order delta, price-move-in-favor $0.38925 = the same ATR-based target distance): estimated realistic-exit R:R **~0.204:1 ($9p) / ~0.177:1 ($10p) / ~0.154:1 ($11p)** — richer/more-ITM strikes get worse, not better, confirming this is a genuine economics gap (the move is too small relative to even this cheap premium), not a strike-selection problem. All three far short of §18 item 2's 1.5:1 floor on the option's own economics. No §22 inverse-ETF path exists for HIMS (single-name underlying, not an index/sector fund) and short-selling remains banned (§1/§2). Resolved NO_TRADE: thesis correct and now fully confirmed on a completed-bar basis, but no instrument can express it at an acceptable R:R. Not re-queued — thesis resolved, not pending. | — | — | — | — | — | — |
| ~~PLAB~~ | Equity (put candidate) | **RESOLVED 2026-12-16T16:03:31Z (Fresh Candle) to NO_TRADE — equity-thesis Bearish Mirror Gate cleared in full on a re-confirmed completed bar, instrument-fit fails.** This cycle's completed 1h bar (15:00-16:00Z) closed $19.11, again below the 1h prior swing low ($19.12), with the live quote ($19.03) continuing lower rather than reverting as it did at the First Scan cycle three hours ago — the breakdown has now genuinely held, not merely fired-and-reverted. Volume on the trigger bar is light (103,173 vs. a 151,148 baseline = 0.68x, below the §13.H 1.2x floor) but Trend/State (1h EMA9 19.27<EMA20 19.66) and Momentum (1D RSI14 32.81, MACD hist -0.75, both deteriorating) independently confirm — item 3 clears on 2 role-groups without needing Volume. Item 2 unchanged/strong (-19.40pp RS vs. SPY, last refreshed 15:03:45Z). Item 4 (equity-thesis R:R) comfortably clears using a stop just above the 1h swing high ($19.545) and the §13.F 1.5×ATR(1D)=$1.66 target (~$16.47): R:R well above 1.3:1. **But instrument-fit fails decisively**: checked real live PLAB put quotes at the 2027-01-15 expiration (30 DTE, within §18's 21-75 window) — $20p (delta -0.610, ask $1.75, well past the ~0.20 delta floor) and $17.5p (delta -0.266, ask $0.55). Using a first-order delta estimate against the same 1.5×ATR(1D) target move (~$2.49 in PLAB's favor): $20p estimated realistic-exit R:R **~0.77:1**; $17.5p **~1.16:1** — both well short of §18 item 2's 1.5:1 floor on the option's own economics, and the richer/more-ITM strike is worse, not better (same "not a strike-selection problem" pattern as the HPE/NOW/IREN/ANT precedents). No §22 inverse-ETF path exists for PLAB (single-name underlying, not an index/sector fund) and short selling remains banned. Resolved NO_TRADE: thesis correct and now genuinely confirmed/held on a completed-bar basis, but no instrument can express it at an acceptable R:R. Not re-queued — thesis resolved, not pending. | — | — | — | — | — | — |
| ~~ORCL~~ | Equity (bullish candidate) | **REMOVED 2026-12-16T16:03:31Z (Fresh Candle) — INVALIDATED, the hourly leg has weakened further rather than confirming, and live price has fully given back this morning's breakout attempt.** Fresh completed 1h bar (15:00-16:00Z) closed $109.2692 — still below the 1h prior swing high ($110.29), same unconfirmed state as the First Scan cycle, but now the **live quote has reversed to $108.25**, below even this completed bar's own close and essentially back to flat vs. yesterday's $108.32 daily close. One hour ago the live quote was $112.10 (already above the $110.29 trigger level the completed-bar close needed); this cycle that entire move has round-tripped. This is a failed-retest pattern (a push toward the breakout level, rejected, price back near the prior close), not a stalled-but-intact setup — the daily breakout remains a true historical fact (yesterday's completed daily bar did close above $103.845), but today's attempt to build on it via the hourly trigger has now reversed twice within the queue's own tracking (unconfirmed → live spike above trigger → live full reversion below even the prior close). Item 2 (catalyst/RS) was never independently verified across either cycle this ticker was tracked — moot now regardless. Removed as invalidated rather than carried forward a third time on an increasingly stale thesis. | — | — | — | — | — |
| ~~AMD~~ | **RESOLVED 2026-12-17T16:03:22Z (Fresh Candle) to NO_TRADE — item 7's daily leg finally clears (yesterday's daily bar completed), item 4 now fails instead.** Daily role-group: `current_above_prior_swing_high: True` ($454.45 close vs. $446.5 prior daily high) — Location confirms; Momentum also confirms (RSI14(1D) 58.4, MACD hist +3.02). Item 7 fully satisfied (daily setup + hourly trigger, live quote $490.785 well above the broken hourly level $460.44). But `finalize_candidate()` from the fresh quote: stop placed just beyond the broken hourly level ($458.14) → distance 6.65% of entry, **exceeds the §16 item 2 6%-of-entry-price ceiling** (translated to an ATR-multiple ceiling for the check) — the move has simply run too far intraday (+7.79% today) for this stop reference to still fit. Not re-queued — item 7 is permanently resolved; a fresh evaluation tomorrow starts clean rather than reopening this cycle's now-stale stop reference. | — | — | — | — | — | — |
| ~~MU~~ | **RESOLVED 2026-12-17T16:03:22Z (Fresh Candle) to NO_TRADE — item 7 clears, item 4 clears (R:R 4.13:1), blocked instead by a same-day earnings report.** Daily Trend/State confirms (EMA9>EMA20) and Momentum confirms (RSI 69.7, MACD hist +18.67); item 7 fully satisfied. `finalize_candidate()`: entry $827.76, stop $807.05 (just beyond the broken 1h swing high $811.11), target $913.20 (1.5×ATR14(1D)), R:R **4.13:1**, 1 share sizes (risk-budget-bound at the account's current 1%-of-equity throttled rate). **But `get_earnings_calendar(MU)` shows MU reports 2026-12-17 (today) after market close (pm, verified)** — entering a new Mode B swing position hours before an unhedged overnight earnings gap is a real item-6-category conflict even though the literal 30-minute window doesn't mechanically trigger yet (the report is hours away, not imminent). Resolved NO_TRADE on this basis rather than placed. Not re-queued — this is a same-day, one-time conflict, not a recurring near-miss; MU may re-qualify fresh on a future cycle once earnings has passed. | — | — | — | — | — | — |
| ~~STM~~ | **CLEARED 2026-12-17T16:03:22Z (Fresh Candle) — full gate clear, TRADED.** Daily Location confirms (`current_above_prior_swing_high: True`, yesterday's $43.84 close vs. prior daily high $41.92) and Momentum confirms (RSI 59.1, MACD hist +0.268); item 7 satisfied (hourly broke $44.22, live $45.79+). RS vs. SPY +2.15pp, no earnings conflict (`get_earnings_calendar` returned nothing for STM). `finalize_candidate()`: entry $45.79→$45.767 fill, stop $44.00 (just beyond the broken 1h level), target $48.77 (1.5×ATR14(1D)), R:R **1.67:1**, clears the 1.3:1 floor. 22 shares (risk-budget-bound, 1% throttled rate). **Bought 22 sh @ avg $45.7678; protective stop placed and confirmed resting @ $44.00.** See trades_log.md for the full Trade Card. Not re-queued — traded. | — | — | — | — | — | — |
| ~~CRWV~~ | **RESOLVED 2026-12-17T16:03:22Z (Fresh Candle) to NO_TRADE — item 7 clears (Momentum role-group on daily), item 4 fails on stop-distance.** Daily close $47.16 is just below the prior daily swing high ($47.8, Location narrowly misses) but Momentum confirms (RSI 55.9>45, MACD hist +0.397) — item 7 satisfied via Momentum + the hourly trigger (live $51.90 above the broken 1h level $47.47). `finalize_candidate()`: stop $47.23 (just beyond the broken hourly level) → distance 8.99% of entry, **exceeds the 6%-of-entry-price ceiling** — same over-extension pattern as AMD today (+9.63% intraday already priced in). Not re-queued — item 7 permanently resolved; tomorrow starts fresh. | — | — | — | — | — | — |
| ~~HOOD~~ | **REMOVED 2026-12-18T16:03:29Z (Fresh Candle) — INVALIDATED, item 7's hourly leg finally clears but item 2 fails outright.** First completed hourly bar of the day (15:00-16:00Z) closed $73.04, above the prior hourly swing high ($72.55) — the hourly trigger this entry had been waiting on for 5 cycles has now fired. But item 2 (catalyst/RS) fails on the evidence actually gathered: fresh quote $72.85 vs. yesterday's close $72.43 = **+0.58% vs. SPY's +1.10% today = RS -0.52pp** — HOOD is underperforming the broad market on its own breakout day, not outperforming it, and no dated catalyst is on file (TradingView news tools EXHAUSTED). This is a real, specific, checkable RS reading that fails item 2's own terms, not an unverified deferral. Removed as invalidated rather than carried forward on a now-resolved-but-failing gate. | — | — | — | — | — | — |
| ~~CRCL~~ | **RESOLVED 2026-12-18T16:03:29Z (Fresh Candle) — full gate clear, order blocked by a permission-layer denial, not a trading-rule failure.** First completed hourly bar (15:00-16:00Z) closed $45.68, above the prior hourly swing high ($44.985) — hourly trigger fires. Daily Momentum role-group confirms (MACD hist +0.66, improving). Item 2: RS +0.30pp vs SPY (thin but real and checkable). `finalize_candidate()` at fresh quote $45.47: stop $44.895 (just beyond the broken hourly level), target $50.407 (1.5×ATR14(1D)), R:R **8.59:1**, stop-distance 1.26% (well under the 2.5×ATR ceiling, no structural-justification flag) — **READY**, 35 shares cap-bound, resized to 31 for actual buying power ($1,423.28 after this cycle's ONDS/TQQQ fills). `review_equity_order` came back clean (no alerts) at 31 shares, but the subsequent `place_equity_order` call was **denied by the session's own auto-mode permission classifier** ("Destructive or Unwanted Actions") — not a CLAUDE.md gate failure, a broker rejection, or a risk-limit breach. Per the denial's own instructions, the rest of this cycle's mandatory work was completed first and the identical order call was retried once, as the cycle's last action — see this cycle's trades_log.md entry for the retry's outcome. Not re-queued here regardless of the retry's result: if filled, it is a real trade (logged separately); if blocked again, the setup is resolved (cleared), not a pending near-miss. | — | — | — | — | — | — |
| ~~INTC~~ | **REMOVED 2026-12-18T16:03:29Z (Fresh Candle) — INVALIDATED, the bullish thesis this entry was tracking is dead; the live reversal flagged as top-priority at the First Scan cycle has now been confirmed by a completed bar.** First completed hourly bar (15:00-16:00Z) closed $56.8752, **below** the prior hourly swing low ($57.135) — a confirmed breakdown, not merely the live-price dip flagged 55 minutes ago. Daily Trend/State has also flipped bearish (EMA9 $55.32 < EMA20 $57.46). This directly contradicts the bullish structure (Location: above-prior-high) this entry was originally queued under. **A mirror bearish thesis has real supporting evidence this cycle** — daily Trend/State bearish, RS vs. SPY a specific -2.11% to -3.75pp depending on the exact quote used (live price has partially recovered to $57.355 since the breakdown bar, still net negative vs. SPY's +1.10%) — but instrument-fit (no §22 inverse-ETF path exists for a single underlying like INTC; a §18 put would need a fresh chain pull) was not checked this cycle, budget having been prioritized on the cycle's unusually heavy real-trade load (ONDS/TQQQ filled, CRCL blocked/retried, the full §22 9-ETF screen). Removed rather than carried forward on the now-dead bullish framing; a fresh bearish near-miss would need its own instrument-fit check before being queued, not inherited from this row. | — | — | — | — | — | — |
| ZETA | Equity (bullish) | Still item 7 — gap to $39.34, unchanged on a real structural basis. | **Reassessed 2026-12-31T20:03Z (Fresh Candle, last cycle of the day), fuller recheck with fresh Robinhood-native hourly historicals (24 bars) pulled this cycle rather than just a live quote — TradingView still EXHAUSTED.** `swing_points()` on the fresh 1h completed bars: prior swing high $36.445, current close (19:00Z bar) $36.105 — no change in kind from recent cycles, nowhere near the $39.34 breakout level (live quote $36.20, gap ≈$3.14). No breakout, no breakdown confirmed either direction this cycle. Still a genuine near-miss, item 7 the sole unresolved item. Not expired (expires 2027-01-02). | 2026-12-31T20:03Z fresh Robinhood-native hourly historicals (24 bars) + live quote | 2026-12-17T17:03:36Z | 38 | 2027-01-02 (7 sessions) |
| ~~VRT~~ | Equity (bearish/put candidate) | **EXPIRED 2026-12-31T15:08Z (First Scan of Day) — 7-trading-session window elapsed with item 7 never confirmed; removed per this file's own expiration rule.** Real Robinhood-native daily/hourly historicals pulled (TradingView EXHAUSTED). Last completed daily bar (2026-12-30) close $180.58 — `current_below_prior_swing_low: False` on both daily and hourly; the breakdown trigger ($177.82) never fired on a completed bar across the full tracked window (2026-12-22 through today), despite the live quote approaching within $0.655 at one point (2026-12-30). Fresh live quote this cycle $178.36, continuing to drift lower intraday but still above the trigger and — more importantly — today is this row's stated 2026-12-31 expiration date. Removed as expired, not invalidated: the thesis was never disproven, it simply never confirmed within the tracking window. Not re-queued — a fresh VRT bearish setup would need to re-qualify from scratch on a new completed-bar breakdown. | 2026-12-31T15:08Z Robinhood-native daily (8 bars)/hourly (33 bars) historicals | 2026-12-22T15:08:36Z | 23 | EXPIRED |
| ~~VST~~ | Equity (bullish) | **REMOVED 2026-12-31T15:08Z (First Scan of Day) — INVALIDATED, not merely expired: price broke down through its own daily structure, moving decisively away from (not toward) the original bullish trigger.** Real Robinhood-native daily/hourly historicals pulled (TradingView EXHAUSTED). Last completed daily bar (2026-12-30) close $142.48 — `current_below_prior_swing_low: True` (broke below the prior daily swing low $145.76), a structural reversal directly against this row's original bullish thesis ($151.73 trigger, now $9.25 away and widening). The mirror bearish read does not itself clear: hourly does not confirm (`current_below_prior_swing_low: False` on the last completed hourly bar) — item 7 fails for a bearish thesis too. Fresh live quote $141.60, continuing lower. Also today is this row's stated 2026-12-31 expiration date, but logged as invalidated rather than merely expired since the underlying structure actively moved against the original thesis rather than just failing to confirm it. Removed, not re-queued — neither direction clears item 7. | 2026-12-31T15:08Z Robinhood-native daily (8 bars)/hourly (33 bars) historicals | 2026-12-23T15:18:41Z | 22 | INVALIDATED |
| ~~NBIS~~ | **REMOVED 2026-12-30T16:03:34Z (Fresh Candle) — CLEARED the equity-thesis Bearish Mirror Gate in full for the first time, resolved to NO_TRADE, not re-queued (same category as the HPE/NOW/2026-11-12-NBIS precedents above).** Today's first completed hourly bar (14:30-15:30 ET, Robinhood-labeled 15:00Z) closed **$89.17**, decisively below the $90.715 trigger this row tracked since 2026-12-22 (17 cycles) — item 7's hourly leg finally confirms on a genuine completed bar, not an intrabar dip. Daily Trend/State confirms (EMA9 $94.56 < EMA20 $97.99, 63 real daily bars). Item 2 via RS: NBIS -2.23% vs. SPY -0.38% same session = -1.85pp relative weakness. Equity-thesis R:R (entry $89.08 fresh quote, stop $90.715 the broken level, target $77.90 via 1.5×ATR14(1D)=$7.452) = **6.84:1** — clears easily. **But instrument-fit fails decisively, same pattern as HPE/NOW/the original NBIS entry**: no §22 inverse-ETF path exists for NBIS; the only paths are a §18 long put or a §24 paper spread. $80p (2027-01-22, 23 DTE, delta -0.273, ask $4.05 — the only strike clearing both the ~0.20 delta floor and the 12%-of-equity $430.37 cap) gives realistic-exit R:R (`option_realistic_exit_value`) of only **0.753:1** — fails §18 item 2's 1.5:1 floor. Checked a §24 paper bear-put-spread too (long $80p/short $75p, net debit $1.76, width $5): max-profit-AT-EXPIRATION basis is 1.84:1 (would misleadingly appear to clear 1.5:1) but the realistic-exit basis (`vertical_spread_realistic_exit_value`) is only **0.528:1** — fails §24 item 4's floor on the correct basis, same lesson as the 2026-11-12 NBIS/§12-change-log correction. Resolved NO_TRADE: thesis fully correct and proven, no instrument (put or spread) clears at an acceptable R:R at current option pricing. A fresh evaluation on a future cycle would need either materially cheaper puts (lower IV/richer delta-per-dollar) or §24 going live to re-open this. | 2026-12-30T16:03Z Robinhood-native daily/hourly historicals + live option chain (TradingView TOOL_QUOTA_EXCEEDED mid-cycle, 10-min cooldown) | 2026-12-22T15:08:36Z | 17 | RESOLVED |
| ~~PLTR~~ | **CLEARED 2026-12-31T15:08Z (First Scan of Day) — full gate clear, TRADED.** Last completed daily bar (2026-12-30) close $212.92, `current_above_prior_swing_high: True` vs. prior daily swing high $209.9225 — Location confirms, plus Trend/State (EMA9 $204.29>EMA20 $194.81), Volume (2.03x the §13.H 3-bar baseline), and Momentum (RSI14 72.36, MACD hist improving) — 4 of 5 role-groups. Hourly lacked its own fresh breakout but showed price holding above both rising hourly EMAs (EMA9 $210.63>EMA20 $209.33) following a genuine ~70% pullback — satisfies §5B item 7's own named "hourly pullback holding a rising short-term average" trigger pattern. `finalize_candidate()` at fresh quote $212.51: stop $207.80 (just below the hourly pullback low), target $223.37 (1.5×ATR14(1D)=$7.239), R:R **2.31:1** (clears 1.3:1). Sizing: 40%-of-equity per-position cap ($1,430.50) bound tighter than the 1%-throttled risk budget — 6 shares. No earnings conflict (`get_earnings_calendar` empty). **Bought 6 sh @ avg $211.7368 (order id `6b3671b0-...`, filled); protective stop placed and confirmed resting @ $207.80 (order id `6b3671cc-...`, state confirmed).** See trades_log.md for the full Trade Card. Not re-queued — traded. | — | — | — | — | — | — |
| ~~ZS~~ | **CLEARED 2026-12-31T15:08Z (First Scan of Day) — full gate clear, TRADED.** Last completed daily bar (2026-12-30) close $304.39, `current_above_prior_swing_high: True` vs. prior daily swing high $298.1789 — Location confirms, plus Trend/State (EMA9 $302.87>EMA20 $297.69 on hourly; daily EMAs also bullishly aligned), Volume (2.75x baseline), and Momentum (RSI14 68.57, MACD hist improving) — same 4-of-5 role-group strength as PLTR. No clean fractal pullback on either timeframe (`pullback_depth()` returned `None` both daily and hourly) — a genuine §13.G breakout-continuation setup, not a pullback entry: stop placed just beyond the broken daily level per §13.G item 4. `finalize_candidate()` at fresh quote $308.05: stop $297.50, target $326.81 (1.5×ATR14(1D)=$12.507), R:R **1.78:1** (clears 1.3:1). Sizing: 1%-throttled risk budget bound at 3 shares (tighter than the 40%-of-equity cap). No earnings conflict. **Bought 3 sh @ avg $306.9471 (order id `6b3671b2-...`, filled); protective stop placed and confirmed resting @ $297.50 (order id `6b3671cd-...`, state confirmed).** See trades_log.md for the full Trade Card. Not re-queued — traded. | — | — | — | — | — | — |
| ~~OSCR~~ | **RESOLVED 2026-12-31T15:08Z (First Scan of Day) — Bearish Mirror Gate cleared in full on the equity-thesis basis (both daily and hourly legs confirmed), resolved to NO_TRADE on instrument-fit, same category as HIMS/PLAB/HPE/NOW/NBIS.** Last completed daily bar (2026-12-30) close $24.38, `current_below_prior_swing_low: True` vs. prior daily swing low $25.24 — Location confirms on daily; last completed hourly bar close $24.39, also `current_below_prior_swing_low: True` vs. the prior hourly swing low $24.42 — **both legs confirm**, the only one of the 7 large-decliner rotation names to do so. Trend/State confirms (daily EMA9 $25.32<EMA20 $25.63); Volume confirms (daily volume 1.776x the baseline on the down day) — 3 of 5 role-groups via Location+Trend/State+Volume alone. Item 2 via RS: OSCR -4.69% vs. SPY/QQQ roughly -0.9%/-0.75% the same session ≈ -3.8pp relative weakness. No earnings conflict. Equity-thesis R:R: entry $24.31 (fresh quote), stop $25.24 (the broken daily level), target $22.674 (1.5×ATR14(1D)=$1.0906), R:R **1.76:1** — clears the 1.3:1 floor. **But instrument-fit fails decisively**: no §22 inverse-ETF path exists for OSCR (single-name underlying, not an index/sector fund) and short-selling remains banned. Checked real live OSCR put quotes at the 2027-02-05 expiration (36 DTE, within the 21-75 window): $22p (delta -0.2534, ask $1.10, clears the ~0.20 delta floor) and $23p (delta -0.3345, ask $1.20). Using `option_realistic_exit_value()` against the same $1.636 ATR-based move: estimated realistic-exit R:R **~0.377:1 ($22p) / ~0.456:1 ($23p)** — both far short of §18 item 2's 1.5:1 floor on the option's own economics. Resolved NO_TRADE: thesis correct and fully confirmed on both completed-bar legs, but no instrument can express it at an acceptable R:R. Not re-queued — thesis resolved, not pending. | — | — | — | — | — | — |
| ~~RGTI~~ | **CLEARED 2026-12-29T16:06Z (Fresh Candle) — full gate clear, TRADED.** First completed hourly bar of the day (15:00-16:00Z, Robinhood convention): open $11.25, high $11.415, low $10.845, close $10.905, volume 4,232,928 vs. a 3-prior-completed-bar baseline (2026-12-28's 18:00/19:00/20:00Z bars, avg 1,013,370) = **4.18x — Volume confirms decisively**, satisfying item 3 on its own. Item 7's hourly trigger: this bar's close ($10.905) sits decisively above the entirety of the prior completed daily bar's range (2026-12-28 high $10.63) — a real, completed-bar break above the immediately preceding session's high, on confirmed elevated volume (the Location-role-group reclaim/breakout pattern, same principle used for SPCX/DIS 2026-12-23). Item 2: catalyst independently confirmed (Rigetti 108-qubit India acceptance + FY2026 revenue reaffirmation) plus RS ≈+6.4pp vs. SPY at the fresh entry price (RGTI +6.0% vs. SPY -0.3% today). No earnings conflict (checked at the prior cycle). `finalize_candidate()`-equivalent at fresh quote $10.85: stop $10.60 (just below the broken prior-day high — the level that, if given back, fully invalidates the breakout; flagged tight vs. 0.5×ATR but independently structurally justified, not arbitrary), target $12.35 (1.5×ATR14(1D)≈$1.00), R:R **≈6.0:1**, clears 1.3:1 with substantial margin. Stop-distance 2.3% of entry, well under the 6% ceiling. Sizing: 1%-of-equity risk budget (throttled — insufficient round-trip history under the 2026-11-03 counting rule) binds at 145 shares; 40%-of-equity per-position cap ($1,450.06) binds tighter at 133 shares — took the smaller. **Bought 133 sh @ avg $10.839 (order id `6b33da5b-...`, filled); protective stop placed and confirmed resting @ $10.60 (order id `6b33da79-...`, state confirmed).** See trades_log.md for the full Trade Card. Not re-queued — traded. | — | — | — | — | — | — |
| ~~DIS~~ | **RESOLVED 2026-12-23T16:03:26Z (Fresh Candle) — full gate clear, order blocked by a permission-layer denial, not a trading-rule failure.** First hourly bar (15:00-16:00Z): open $134.3075, close $134.98, low $134.11 — the entire bar traded above the $132.45 swing high, item 7 fires. Item 2 via RS driver (+1.76pp vs. SPY, unchanged). Item 3: Trend/State confirms (EMA9 $130.01>EMA20 $128.55). Volume baseline (§13.H, 3 prior completed hourly bars, 2026-12-22 17:00/18:00/19:00 avg 319,439): today's bar volume 681,012 = 2.13x, confirms. Daily ATR14 = $2.615. `finalize_candidate()`-equivalent at fresh quote/limit $134.85: stop $132.40 (just beyond the broken level), target $138.77 (1.5×ATR14), R:R **1.60:1** (clears 1.3:1). Stop-distance $2.45 vs. 0.5×ATR=$1.31 — not tight-flagged; structural basis (the actual broken swing-high level) independently verified. Sizing: 40%-of-equity per-position cap ($1,540.86) binds at 11 shares ($1,483.35) — well under the 2%-risk-budget-implied size, settled cash ($2,867.33) ample. No earnings conflict (`get_earnings_calendar` empty window). `review_equity_order` came back clean (no alerts) — but `place_equity_order` was **denied by the session's own auto-mode permission classifier** ("Destructive or Unwanted Actions") — not a CLAUDE.md gate failure, broker rejection, or risk-limit breach. Per the denial's own instructions, the rest of this cycle's mandatory work was completed first; this specific call was not re-attempted a second time this cycle (SPCX below was prioritized as the stronger candidate for the single permitted retry) — see trades_log.md. Not re-queued: the setup is resolved (cleared), not a pending near-miss, regardless of placement outcome. | — | — | — | — | — | — |
| ~~SPCX~~ | **RESOLVED 2026-12-23T16:03:26Z (Fresh Candle) — full gate clear, order attempt pending as this cycle's final action.** First hourly bar (15:00-16:00Z): open $157.46, close $158.1582, low $157.0501 — the entire bar traded above the $156.97 swing high, item 7 fires. Item 2: verified dated catalyst (Nvidia/SpaceX $250B AI-chip deal) plus RS +4.9pp vs. SPY. Item 3: Trend/State and Momentum both confirm (RSI14 61.6, MACD hist +1.88 as of the last daily read). Volume baseline (§13.H, 3 prior completed hourly bars, 2026-12-22 18:00/19:00/20:00 avg 5,580,725): today's bar volume 14,417,108 = 2.58x, confirms. Daily ATR14 = $6.624. `finalize_candidate()`-equivalent, re-priced fresh at $158.70 after the market moved past the first $158.05 attempt: stop $156.50 (just beyond the broken level, a real structural level — not tight-flagged despite the distance being under 0.5×ATR, since the structural basis is independently verified), target $168.64 (1.5×ATR14), R:R **4.52:1** (clears 1.3:1 with substantial margin). Sizing: 40%-of-equity per-position cap ($1,540.86) binds at 9 shares ($1,428.30). No earnings conflict. **Order placed 2026-12-23T16:33:18Z** (`place_equity_order` succeeded after the user explicitly granted one-time permission for this exact call, following the auto-mode classifier's denial during the scheduled cycle) — buy 9 sh limit $158.70 GFD, order id `6b2bf7ce-ea4c-4728-9952-7e7021a6c006`, state `confirmed`, **unfilled** as of placement (price had moved to $158.95/ask $158.96 by execution time, above this resting limit) — day order, fills only if price retraces to $158.70 or below before close; no position open yet, no protective stop needed until a fill occurs. See trades_log.md. Not re-queued regardless of fill outcome: the setup is resolved (cleared), not a pending near-miss. | — | — | — | — | — | — |
| ~~KEEL~~ | Equity (put candidate) | **REMOVED 2026-12-14T20:03:20Z (Fresh Candle) — INVALIDATED, two items now fail, not one.** Reassessed with fresh hourly bars: live/last-bar close $1.245-1.25, now **10.2% above** the confirmed 1h swing low $1.13 (up sharply from 2.43% away last cycle) — a strong bounce essentially back to Friday's close, not a continuation toward breakdown. Item 2 (relative weakness) has also now failed: KEEL $1.25 vs. Friday's close $1.25 = ~0% today vs. SPY's -0.451% = **RS now +0.45pp**, i.e. KEEL is now showing relative *strength*, not weakness — the opposite of the bearish thesis's own direction, not merely a smaller edge. Item 7 remains unmet and item 2 has flipped — two items fail, not one, per this file's own standing criterion (a genuine near-miss fails exactly one item). Removed as invalidated, not re-queued — a fresh breakdown with a clean single-item gap would need to re-qualify from scratch. | — | — | — | — | — |
| ~~TSLA~~ | **RESOLVED 2026-12-07T18:03:35Z (Fresh Candle) to NO_TRADE — equity-thesis gate cleared, instrument-fit fails.** Item 4 resolved this cycle using a real "most-recent-unretested-swing-high" stop (a genuine declining-highs sequence across today's three completed hourly bars: 369.37→368.98→367.35) rather than a stale multi-day high or an arbitrarily tight intraday one: entry $365.905, stop $369.50, target (1.5×ATR) $353.80 — equity-thesis R:R **3.37:1**, clears §5B Bearish Mirror item 4 easily. But no §18 strike satisfies both the ~0.20 delta floor and the 12%-of-equity premium cap (~$491.66): Jan 15 $320p (delta -0.194, $795/contract) and the cheaper Dec 31 $320p (delta -0.158, $505) both miss on one side or the other; every strike checked at both expirations either fell short of 0.20 delta or exceeded the cap. Same instrument-fit failure pattern as HPE/NOW/NBIS (2026-11-12/17). No §22 inverse-ETF path exists for this underlying. Not re-queued — thesis resolved, not pending. | — | — | — | — | — | — |
| ~~BE~~ | **RESOLVED 2026-12-07T19:03:35Z (Fresh Candle) to NO_TRADE — equity-thesis gate cleared (R:R 2.42:1, see the now-superseded 17:03:29Z entry text), instrument-fit fails.** Checked Dec 31 (24 DTE) puts: $160p (delta -0.220, clears floor, $770/contract — $279 over the ~$491.19 cap) and $155p (delta -0.159, under cap at $520... still $29 over cap, and below delta floor) and $150p (delta -0.134, $430, under cap but well below floor). No strike clears both constraints — 3rd consecutive confirmed instrument-fit failure today (after TSLA, NBIS), same elevated-post-crash-IV pattern. No §22 inverse-ETF path exists for BE. Not re-queued. | — | — | — | — | — | — |
| ~~VRT~~ | **RESOLVED 2026-12-07T19:03:35Z (Fresh Candle) to NO_TRADE — equity-thesis gate cleared (R:R 2.43:1), instrument-fit fails.** Checked Dec 31 (24 DTE) puts: $155p (delta -0.240, clears floor, $590/contract — $99 over the ~$491.19 cap) and $150p (delta -0.195, just under the 0.20 floor by a hair, $460 — under cap but doesn't clear delta). Held to the same strict ≥0.20 threshold used for TSLA/NBIS/BE's near-miss deltas rather than rounding a close miss up. No strike clears both — 4th consecutive confirmed instrument-fit failure today. No §22 inverse-ETF path exists for VRT. Not re-queued. | — | — | — | — | — | — |
| ~~NBIS~~ | **RESOLVED 2026-12-07T18:03:35Z (Fresh Candle) to NO_TRADE — equity-thesis gate cleared, instrument-fit fails.** Item 4 resolved this cycle (entry $94.45, stop ~$96.84 at the day's high, target via 1.5×ATR $88.18 → equity-thesis R:R **2.62:1**, clears easily). But no §18 strike clears both the delta floor and the cap at either DTE checked: Jan 15 $75p (delta -0.214, $600/contract — $108 over the ~$491.66 cap) and $70p (delta -0.172, under cap but below delta floor); Dec 31 $80p (delta -0.243, $540 — $48 over cap) and $75p (delta -0.189, under cap but below delta floor). No strike threads both needles at either expiration — closest miss of the two resolved this cycle, but still a genuine gap. No §22 inverse-ETF path exists for this underlying. Not re-queued. | — | — | — | — | — | — |
| ~~ANT~~ | **RESOLVED 2026-12-07T19:03:35Z (Fresh Candle) to NO_TRADE — different failure mode from the other four.** Fresh quote $115.57 (down from $116.4578, bar3's earlier bounce did not continue — bearish thesis held up). Equity-thesis R:R recomputed from the fresh price: entry $115.57, stop $120.25 (day's high), target $108.30 (1.5×ATR, ATR14=4.8467) → **1.55:1**, still clears 1.3:1. **This is the one name today where a cap-compliant, delta-qualifying strike actually exists** — Dec 31 $100p, delta -0.227 (clears the ~0.20 floor), ask $4.10/contract = $410 (under the ~$491.19 cap). But the option's own economics fail: `option_realistic_exit_value` (first-order delta estimate, price move in favor $7.27) gives an estimated option-value gain of only ~$1.65 against the $4.10 premium paid — realistic R:R **~0.40:1**, far short of §18 item 2's 1.5:1 floor on the option's own economics. Resolved NO_TRADE on option-economics grounds, not instrument-fit — same category as the 2026-11-12 NBIS/HPE precedents (thesis correct, no instrument expresses it at an acceptable R:R). No §22 inverse-ETF path exists for ANT. Not re-queued. | — | — | — | — | — | — |
| ~~CBRS~~ | Equity (bullish candidate — reframed) | **REMOVED 2026-12-09T20:03:20Z (Fresh Candle) — INVALIDATED, a failed retest replaces the extension/pullback ambiguity.** The just-completed 19:00-20:00Z hourly bar made a real attempt at the highs (high $103.915) but **failed to exceed last hour's $104.14 peak** and reversed hard, closing at $102.70 — a real distribution/rejection candle at resistance, on volume 2.04x the 3-bar baseline (confirmed elevated, not noise). Live quote has since drifted to $102.44. This is a different, more decisive kind of failure than the prior several cycles' "too extended" or "mid-pullback" findings: the breakout has now been actively rejected at the level it needed to clear, on real volume, not merely stalled. The underlying bullish-continuation thesis this entry has been tracking since 16:03:28Z no longer has a clean single-item gap to describe — the setup itself has failed. Catalyst/RS was never independently verified across any of the six reassessment cycles today (deferred each time for budget conservation) — moot now regardless. Not re-queued. | **Historical record of the prior six reassessments, left as originally written:** 15:03:39Z (First Scan): item 1 ambiguous (superseded). 16:03:28Z (Fresh Candle): real breakout confirmed above the $99.71/$99.12 consolidation on 2.1x volume, but item 4 (R:R) failed at 1.12:1 — too extended for a defensible stop to clear 1.3:1. 17:03:25Z: extension continued, same conclusion. 18:03:28Z: extension reversed into a pullback, but the only computed stop ($95.91) was too wide (R:R 0.52:1, exceeds the ATR ceiling). 19:03:20Z: a fresh intraday high ($104.14) printed but closed fractionally below the confirmed swing high; same stop-geometry problem (wide stop fails R:R, tight stop lacks structural justification). This cycle's rejection candle is what finally ends the ambiguity. | 2026-12-09 Robinhood-native hourly bars + live quotes | 2026-12-07T17:03:29Z | 7 | 2026-12-16 |
| ~~IREN~~ | Equity (put candidate) | **Hygiene fix, 2026-12-16T15:03:45Z: this row's own text already records RESOLVED 2026-12-14T16:03:20Z to NO_TRADE (instrument-fit fails, see the end of this cell) — the symbol was never struck through at the time. Struck through now for consistency with every other resolved/removed row in this table; no new reassessment performed, substance unchanged.** item 7 (no bearish hourly trigger — price bouncing, not breaking down), item 4 still not reached | **Reassessed 2026-12-09T15:03:39Z (First Scan of Day).** Real 1D/1h OHLCV pulled. Trend/State still technically bearish: EMA9 $14.41 < EMA20 $16.14, price $13.995-14.02 below both. But IREN has bounced +23% off its $11.34 low (3 sessions ago) and today's final hourly bars are green/climbing with no rejection or breakdown candle — the bearish thesis's entry trigger (item 7) does not fire this cycle despite the structural read still leaning bearish. RSI(daily) 37.8, improving from 35.12 at the last check — momentum softening, not strengthening. **Re-checked again 2026-12-09T16:03:28Z (Fresh Candle), Robinhood-native hourly bars (TradingView budget <10% remaining, conserved) — live quote $14.125, today's hourly high $14.15 technically exceeds the minor recent intraday swing high ($13.958, 2026-12-07), but the daily-level Trend/State (price still well below daily EMA9/EMA20) is unchanged and this remains a weak, minor-level breakout inside an otherwise still-bearish daily structure, not the kind of daily-chart setup §5B item 3/§13.G contemplates. Not advanced; same blocker.** **Reassessed again 2026-12-09T17:03:25Z (Fresh Candle):** this hour's bar (open $13.995, close $13.84, high $14.14) shows a mild pullback off the recent high, not a continuation — the daily-level Trend/State read is unchanged. Not advanced; same blocker. **Reassessed again 2026-12-09T18:03:28Z (Fresh Candle), Robinhood-native hourly bars (TradingView now hard-exhausted mid-cycle, TOOL_QUOTA_EXCEEDED with a 10-minute cooldown — conserved):** the mild pullback continued one more hour — latest completed 1h bar closed $13.73 (down from $13.84), live quote $13.795. 1h EMA bias has flipped to bearish (EMA9 $13.566 < EMA20 $13.710, a mechanical lag effect from the recent chop, not a fresh breakdown) and RSI14(1h) sits neutral at 49.69. No breakdown trigger (`current_below_prior_swing_low: False`, still well above the $13.13 prior swing low) and no bullish reclaim trigger either (`current_above_prior_swing_high: False` against $14.15) — still sitting mid-range with neither side's item 7 confirming. Not advanced; same blocker (item 7, no trigger either direction). **Reassessed again 2026-12-09T19:03:20Z (Fresh Candle), Robinhood-native hourly bars (TradingView confirmed EXHAUSTED for today, no call attempted):** the just-completed 18:00-19:00Z bar closed $13.885 (up slightly from $13.73), live $13.825. RSI14(1h) improved to 56.77 (crossing back above neutral), but EMA bias is still nominally bearish (lag) and neither `current_above_prior_swing_high` ($14.15) nor `current_below_prior_swing_low` ($13.1501) has triggered — still sitting mid-range. Not advanced, cycles_checked now 7, same blocker. **Reassessed again 2026-12-09T20:03:20Z (Fresh Candle), Robinhood-native hourly bars:** a wide, volatile hour — the just-completed bar ranged from a high of $13.9487 down to a low of $13.46 before closing $13.835, on volume 2.48x the baseline, but net essentially flat vs. last hour's close ($13.885→$13.835). `pullback_depth()` now returns `None` (the wide range broke the existing 5-bar fractal structure); neither `current_above_prior_swing_high` ($14.15) nor `current_below_prior_swing_low` ($13.17) has triggered. Still no directional resolution despite the volatility. Not advanced, cycles_checked now 8, same blocker (item 7). **Reassessed again 2026-12-10T16:03:21Z (Fresh Candle), Robinhood-native hourly bars (TradingView EXHAUSTED for today):** live quote $13.56, EMA9/EMA20 still bearish-lagging, RSI14(1h) 55.47 (neutral). Neither `current_above_prior_swing_high` nor `current_below_prior_swing_low` has triggered — still sitting mid-range. Not advanced, cycles_checked now 9, same blocker (item 7). **Reassessed again 2026-12-10T17:03:21Z (Fresh Candle), Robinhood-native hourly bars:** a real bounce this hour — live quote $14.225 (+4.9% from the prior cycle's $13.56), RSI14(1h) jumped to 61.27, but still no confirmed trigger either direction (`current_above_prior_swing_high` false against the $14.15-area recent high, `current_below_prior_swing_low` false). Not advanced, cycles_checked now 10, same blocker (item 7). **Reassessed again 2026-12-10T19:03:26Z (Fresh Candle), Robinhood-native hourly bars:** continued lower — last completed bar (18:00-19:00Z) closed $13.5567, live quote $13.5193. RSI14(1h) 58.05 (neutral, down from 61.27), EMA9/EMA20 essentially flat/converging ($13.777/$13.785). Neither `current_above_prior_swing_high` ($14.34) nor `current_below_prior_swing_low` ($13.46) has triggered — still sitting mid-range. Not advanced, cycles_checked now 11, same blocker (item 7). **Reassessed again 2026-12-10T20:03:25Z (Fresh Candle, final regular-session cycle of the day), Robinhood-native hourly bars:** last completed bar (19:00-20:00Z) closed $13.608, fresh quote $13.675. Still sitting mid-range (prior swing high $14.34, prior swing low $13.46) — neither `current_above_prior_swing_high` nor `current_below_prior_swing_low` has triggered. `orb_breakout()` also checked: `no_breakout_yet: true` all session. Not advanced, cycles_checked now 12, same blocker (item 7). **Reassessed 2026-12-11T15:03:45Z (First Scan of Day), real TradingView 1D/1H OHLCV pulled — item 7 MAY NOW BE CLEARING, flagged for priority full re-verification next cycle, not yet promoted to a Trade Card.** IREN gapped down hard overnight (today's daily bar: close $12.58 vs. yesterday's $13.74 close, -9.1% per Stage-1 triage) — a genuine gap-through-range event, not a gradual move. Completed-bar daily structure: EMA9 $13.99 < EMA20 $15.60 (bearish Trend/State, confirmed), `current_below_prior_swing_low: True` (close $12.58 vs. prior swing low $12.68 — Location role-group now confirms bearish for the first time this queue's history). Completed-bar hourly structure (last fully-completed 1h bar, same $12.58 close): `current_below_prior_swing_low: True` against prior 1h swing low $13.47, RSI14(1h) 31.54 (below 55, falling — Momentum confirms), MACD hist -0.065 (deteriorating). This is the first cycle where BOTH the daily setup and the hourly trigger have genuinely confirmed bearish together — item 7 (daily-chart setup + hourly trigger) looks satisfied on structure alone. **Not resolved this cycle because:** (a) item 2 (verified catalyst/headwind/RS driver for the -9.1% move) was not checked — TradingView daily quota dropped to <10% remaining mid-cycle (per the tool's own usage_notice) immediately after this OHLCV pull, and further calls were deliberately conserved to protect the day's remaining mandatory crypto/equity cycles rather than spent chasing a news lookup; (b) item 4's final R:R was not computed against a fresh live quote (gap risk — a name that just gapped 9% needs its *current* tradable price, not the stale daily-bar close, before sizing); (c) instrument-fit (§18 put delta/cap, or a §22 inverse-ETF path — none exists for IREN specifically) was not checked. **Flagged as this cycle's highest-priority item for the next eligible cycle (Fresh Candle, ~1h out)**: pull a fresh quote, run `get_news`/`get_news_story` for a dated catalyst, and run `finalize_candidate()` for the final stop/R:R/instrument-fit check, before concluding either a Trade Card or a NO_TRADE. Not advanced to PROPOSE this cycle — structure alone is not the full gate. cycles_checked now 13, same recorded blocker label retained (item 7) pending next cycle's confirmation that it has genuinely cleared rather than reverted again. **Reassessed again 2026-12-14T15:03:45Z (First Scan of Day, first eligible weekday cycle since 2026-12-11 — the Friday 2nd-stop-out same-day cooldown is formally cleared by this firing, see this cycle's trades_log.md entry):** fresh 1D/1H OHLCV pulled. Last completed daily bar closed $12.06 (down from $13.74 the session before) — continued grinding weakness since the Dec-11 gap, not a fresh sharp trigger; last completed hourly bar closed $12.055 (down from $12.39, $12.515, $12.645 the three hours before), a continued-weakness sequence rather than a clean rejection/failed-bounce candle. Structural bias (Trend/State, Location) remains bearish — price sits at/near the 60-day low ($11.3429) with no reclaim attempt. **Not resolved again this cycle, for two reasons disclosed plainly rather than forced to a conclusion:** (1) the Robinhood MCP connector reported an authentication interruption mid-cycle, blocking the fresh live-quote/broker-verification step item 4/instrument-fit would need (resolved by reload for the account-state checks done earlier this same cycle, but not re-attempted for this specific name given the interruption's timing); (2) this cycle's TradingView budget was allocated across 8 Stage-2 names' full daily+hourly OHLCV pulls plus the two Stage-1 full-universe batches, leaving no calls for a dated catalyst/news check (item 2) on IREN specifically. Item 7 remains **unresolved, not re-confirmed and not reverted** — the daily+hourly structure still reads bearish but without a clean fresh trigger candle this cycle. **Expiration flagged as urgent: only 2 calendar days (2026-12-16) remain under the 7-trading-session clock** — this is now the top-priority name for the very next eligible cycle's full `finalize_candidate()` pass (fresh quote, news/catalyst check, §18 put delta/cap) before it expires untested. cycles_checked now 14, same blocker (item 7, unresolved) retained. **RESOLVED 2026-12-14T16:03:20Z (Fresh Candle) to NO_TRADE — equity-thesis gate finally cleared in full, instrument-fit fails.** TradingView hit TOOL_QUOTA_EXCEEDED mid-cycle, so this reassessment used Robinhood's own `get_equity_historicals`/`get_equity_quotes` fallback instead. Fresh daily+hourly bars confirm a real, clean breakdown today: last completed hourly bar (15:00-16:00 UTC) closed $11.8157 on volume 9,933,006 vs. the §13.H 3-bar baseline of ~5,501,338 (1.81x — confirms Volume), below the prior confirmed swing low ($12.03, set 2026-12-11) — confirms Location/item-7's breakdown trigger, the first time this queue's history shows a clean break rather than ambiguous chop. Trend/State remains bearish (price well below both daily EMAs after a sustained multi-week decline). Item 2 (relative weakness): IREN -2.33% vs. QQQ +0.96% over the same session (Friday's close to now) — a real, specific, checkable RS gap of -3.29pp, satisfying item 2 on its own. Item 4 computed from the fresh live quote (ask $11.78): stop $12.27 (today's own session high, just above the broken level), target $9.83 (1.5×ATR(14,daily)≈$1.3), equity-thesis R:R **≈3.97:1** — clears §5B Bearish Mirror item 4 easily, the first time every other equity-side item has also genuinely cleared alongside it. **But instrument-fit fails decisively**: checked real live IREN put quotes at the 2027-01-15 expiration (32 DTE, within window) across $10/$11/$12 strikes — delta -0.265/-0.353/-0.535 respectively, each clearing the ~0.20 floor — but IV is extremely elevated (120-171% across the chain) and the realistic pre-expiration exit value (`|delta| × price_move_in_favor`, using the same $1.95 target move) comes to only ~$0.52/$0.69/$1.04 against premiums of $0.90/$1.30/$2.45 — estimated R:R **~0.57:1 / 0.53:1 / 0.43:1**, all far short of §18 item 2's 1.5:1 floor on the option's own economics, and richer/more-ITM strikes make it worse, not better, confirming this isn't a strike-selection problem. Same decisive instrument-fit-failure pattern as TSLA/BE/VRT/NBIS (2026-12-07). No §22 inverse-ETF path exists for IREN (not an index/sector underlying). Resolved NO_TRADE on option-economics grounds — not re-queued; this closes the single remaining blocker this entry had been tracking for 14 cycles across 10 days. | 2026-12-14 Robinhood-native historicals/quotes + live option chain (TradingView quota-exhausted mid-cycle) | 2026-12-07T17:03:29Z | 14 | RESOLVED |
| ~~MU~~ | **INVALIDATED 2026-12-09T15:03:39Z (First Scan of Day) — bearish thesis broken by a sharp reversal.** Real 1D/1h OHLCV pulled (last queued at a stale $671.15 read). MU has since rallied hard off a $548.13 low (2 sessions ago) to a live $727+ today (+9.15% on today's daily bar alone, +8.4% above the last queued price) and has reclaimed BOTH daily EMAs (price $727.48 > EMA20 $719.00 > EMA9 $701.92) — item 1's bearish Trend/State confirmation, the only thing keeping this queued, no longer holds. RSI(daily) 48.84, no longer sub-45. Checked the bullish side too for completeness: even using the (invalid) bullish frame, the nearest real structural target ($761, 9 sessions back) against a reasonable stop (~$654, yesterday's intraday low) gives R:R ≈0.47:1 — fails outright; an ATR-based target (1.5×ATR=$92.50) gets only to ≈1.27:1, still short of the 1.3:1 floor, and chasing a stock already +29% off its 1h-window low into a single green day is exactly the extension-avoidance caution §13.E flags. Not re-queued in either direction. | — | — | — | — |
| ~~DRAM~~ | **INVALIDATED 2026-12-09T15:03:39Z (First Scan of Day) — bearish thesis broken by a bullish EMA reclaim.** Real 1D/1h OHLCV pulled (last queued at a stale $39.74 read). DRAM has rallied off a $31.92 low (8 sessions ago) to $41.55-41.63 today and has genuinely reclaimed its daily EMA20 (price $41.55 > EMA20 $41.20 > EMA9 $40.78) — item 1's bearish Trend/State confirmation no longer holds; this is a real EMA-reclaim-after-pullback structure (§13.B), the opposite of the bearish setup it was queued under. **Not promoted to a bullish Trade Card this cycle**: item 2 (a verified catalyst or a specific, checkable relative-strength comparison vs. SPY/sector) was not independently verified this cycle — no news/catalyst lookup was run (TradingView-call budget conserved per this cycle's mid-cycle quota warning), and this system has no live CDS/RS-computation shortcut for DRAM on file. The technical side (items 1/3/4/7) looks genuinely supportive — price>EMA9>EMA20, elevated hourly volume on today's bar (~1.34M vs. a recent-hourly baseline well under half that), stop below today's low ($39.70, risk ~4.5%) against the prior swing high ($44.89, 12 sessions back) gives R:R ≈1.69:1, clearing 1.3:1 — but item 2 is a real, unmet gate requirement, not a formality, so this stays unexecuted. Flagged as a genuine missed-opportunity risk if item 2 would have cleared; worth a dedicated catalyst/RS check next cycle rather than re-queuing under the now-wrong bearish framing. | — | — | — | — |
| ~~ZS~~ | **REJECTED 2026-12-07T17:03:29Z — item 3 fails.** EMA9=287.11 still above EMA20=280.93 (bullish state, lagging today's -7.6% drop), RSI=54.93 borderline/not clearly falling, no confirmed breakdown (`current_below_prior_swing_low: False`), no elevated volume. Per §13.I, checked role-groups independently of the obvious price decline rather than inferring bearish confirmation from price action alone — none of the 5 role-groups genuinely confirms today despite the large daily move. Not queued; a fresh look needed if price action changes. | — | — | — | — | — | — |
| ~~SQQQ~~ | **RESOLVED 2026-12-07T20:03:16Z (Fresh Candle) — CLEARED into a real live trade.** Full fresh `tv_structure.py` check on real hourly bars: underlying (QQQ) EMA9 $648.20 < EMA20 $655.53 (bearish, Trend/State) and RSI14 18.17 (Momentum), both confirming the Bearish Mirror Gate's item 2/3 legs — QQQ down ~4.5% over the week (672.11 Dec-3 close → 641.52), the relative-weakness driver for item 2. SQQQ's own chart: EMA9 $46.11 > EMA20 $44.67 (bullish, Trend/State) and a genuine pullback-and-reclaim (impulse high $47.475 → pullback low $46.76, depth 36.9% → closed back at $47.435), satisfying item 7's hourly trigger. `finalize_candidate()` at the freshest quote (ask $47.19): stop $46.75 (just below the tested intraday pullback low — real structural level, `needs_structural_justification: True` flagged since distance (0.93% of entry) sits under 0.5×ATR but is still a genuinely tested level, not arbitrary), 1.5×ATR target $48.69, R:R **3.42:1**, stop-distance 0.93% (well under the 8% ceiling) — **READY**, position-cap-bound at 13 shares (15%-of-equity $614.98 cap binds well before the 1%-of-equity risk budget would). Portfolio heat checked first: one pre-existing open crypto position (HBAR, current open-risk $33.58) plus this trade's $4.88 actual risk = $38.46, far under the 6%-of-equity ($245.99) cap. Bought 13 shares @ avg fill $47.125; protective GTC stop_market placed and confirmed resting at $46.75. Actual fill R:R ≈4.01:1. See `trades_log.md`'s 2026-12-07T20:03:16Z entry for the full Trade Card. | — | — | — | — | — | — |
| ~~TZA~~ | **REMOVED 2026-12-10T19:03:26Z (Fresh Candle) — SUPERSEDED, not cleared/invalidated/expired.** This row (a stale near-miss dated 2026-12-07T20:03:16Z, never reassessed since) is moot: TZA is now a real open §22 position, entered fresh 2026-12-10T16:03:21Z via an independently-computed pullback-reclaim-and-extend structure unrelated to this old row's blocked pullback/volume reading. §22 positions are re-screened for management (not re-entry) every cycle via the mandatory 9-ETF step directly, not via this queue — removed for hygiene, not re-queued. | — | — | — | — | — | — |
| ~~SOXS/SPXU~~ | **REMOVED 2026-12-10T19:03:26Z (Fresh Candle) — misplaced duplicate, cleaned up.** This row duplicated the §22 leveraged/inverse-ETF table's own tracking (see "Current queue — §22 leveraged/inverse ETFs" below) in the wrong table and had gone stale since 2026-12-07 with items never actually re-verified (`reused_from_prior_cycle: true` carried forward unchanged for 3 days). §22's mandatory 9-ETF screen already re-checks SOXS and SPXU fresh every cycle independent of this file — removed here to avoid a second, divergent record; see this cycle's trades_log.md entry for SOXS/SPXU's current fresh status (SOXS no breakout; SPXU cleared the gate but is capacity-blocked, §22's 2-position cap already full with TZA+SQQQ). | — | — | — | — | — | — |
| ~~TQQQ/SOXL/SPXL/TNA/AMDG~~ | **REJECTED 2026-12-07T20:03:16Z (Fresh Candle) — item 2 (bullish entry structure) fails, continued downtrend confirmed, not merely still-absent.** Fresh quotes vs. Thursday 12/4's close: TQQQ -5.6% ($49.39→$46.62), SOXL -13.6% ($38.20→$33.02), SPXL -3.4% ($233.27→$225.23), TNA -5.0% ($53.86→$51.15), AMDG -11.0% ($57.57→$51.21) — all five continuing the broad-market decline tracked all window, no bullish reversal on any. No bullish Trend/State or Location confirmation possible on any of the five while price is making fresh lower lows. Not re-queued as near-misses — this is a continued structural absence, same conclusion as every prior check this window, now with larger confirming moves. | — | — | — | — | — | — |
| ~~CRCL~~ | **REMOVED 2026-11-24T20:40Z (chat-requested options check, prompted directly by the user asking "No puts?") — options path now actually checked for the first time today; resolved NO_TRADE, not re-queued (same category as HPE/NOW/NBIS above).** The equity-side item 4 failure logged all day (no stop fits both inside 0.5×ATR and under the 6%-of-entry-price ceiling) is a §16-item-2 equity-position-sizing constraint, not a bar to the options path — §18 item 2 computes a put's R:R on the option's own economics instead. Pulled the live 2026-12-18 chain (24 DTE, within §18 item 3's 21-75 window) and live quotes for every near-the-money strike $44-$48 (delta -0.34 to -0.48, ask $2.97-$4.85, IV ~90-93%). Using `option_realistic_exit_value()` against the same §13.F-style 1.5×ATR(1h) target (ATR 1.547, target move $2.32 from the $47.38-47.40 live quote): estimated realistic-exit R:R ran from **~0.23:1 ($48p) to ~0.26:1 ($44.5p)** across every strike checked — not close to §18 item 2's 1.5:1 floor at any delta/strike combination, and the gap (roughly 6x) is far too wide to be closed by reasonable variation in target distance or strike choice. Richly-priced IV (~90%+) is the main driver: premium paid is too large relative to the achievable move for first-order delta gain to clear the floor. Resolved NO_TRADE: thesis (bearish structure, breakdown accelerating into a new session low) remains directionally plausible, but no instrument — equity (blocked by the stop-sizing ceiling) or option (blocked by economics) — can express it at an acceptable R:R today. Not flagged as a missed trade; no CONFIRM ORDER phrase was given and this was a chat-requested research turn with no autonomous order authority in any case (Universal Safety Kernel item 12). | — | — | — | — | — | — |
| ~~TEM~~ | **REMOVED 2026-11-11T16:04Z (Fresh Candle) — invalidated, item 2 (catalyst/RS) now contradicted, not merely a stop-distance near-miss anymore.** Last completed 1h bar (today's opening hour): close 81.01, high 85.03 — price has continued rallying for 3+ consecutive sessions off the original crash low (~67 → ~82+, +22%), with Stage-1 data now showing **StrongBuy aligned on both 1D and 1h** (RSI60 59.6, bullish MACD cross, +2.35% today, live price 82.54). The stop-distance ceiling item that had been the sole blocker actually **cleared this cycle** (distance to the 85.705 swing high narrowed to 5.80%, now under the 6% ceiling) — but that's now moot: per §5B Bearish Mirror Gate item 2's directional-catalyst rule, a persistent, strengthening bullish move that negates the only bearish catalyst/RS evidence on file fails item 2 on its own terms, not via an unwritten veto. Three consecutive up-sessions with no bearish reversal signal is exactly that negating evidence. Removed as invalidated rather than left queued on a technicality that no longer reflects the real thesis. | — | — | — | — | — | — |
| ~~TEM~~ | **REMOVED 2026-11-13T16:48Z (Fresh Candle) — INVALIDATED, bullish thesis dead; fresh bearish check also fails.** Today TEM gapped down hard and continued falling: last completed 1h bar (t=1794583800) closed $69.56 (low $68.485), down from yesterday's ~$75.9 close — a confirmed breakdown well below the entire recent 75-77 consolidation range, moving sharply AWAY from the $79.41 reclaim level the queued bullish thesis needed (change -8.59% today, `MARating_1h: StrongSell`). The bullish reclaim thesis is now dead, not merely still-pending. Checked the mirror bearish breakout-continuation setup too (stop just above the broken ~$75.47 swing low, ATR-based target): R:R computed at **~0.50:1** on the genuine structural stop — fails item 4 outright, same "crashed stock, stop too far from entry relative to achievable target" pattern as HPE below. No qualifying trade either direction. Removed as invalidated. | — | — | — | — | — | — | — |
| ~~TEM-OLD~~ | **REMOVED 2026-11-19T16:03:39Z (Fresh Candle) — stale orphaned duplicate, cleaned up.** This row was never updated after 2026-11-12 while a separate, newer "TEM" row (added later, now itself removed/invalidated twice — see entries dated 2026-11-11T16:04Z and 2026-11-13T16:48Z above) superseded it. TEM's real current status is "invalidated" per those later entries, not "still a near-miss" per this stale row. Removed for hygiene; not re-evaluated fresh this cycle (budget was prioritized on the market-reversal re-check — see trades_log.md). | — | — | — | — | — | — |
| ~~IGV~~ | **REMOVED 2026-11-13T16:26Z (First Scan/Fresh Candle gap closure) — EXPIRED, time-based removal independent of price data.** Added 2026-11-04, 7-trading-session expiry window reached (today, 2026-11-13, is the 7th-plus trading session since; 25+ cycles checked without ever clearing the dual-leg structural absence). Removed per this file's own rule 5 — not invalidated, not cleared, simply timed out. If IGV develops a genuine computable setup on a future cycle it is re-added fresh, not restored from this entry. | — | — | — | — | — | — |
| ~~HPE~~ | **REMOVED 2026-11-17T16:03Z (Fresh Candle) — CLEARED the equity-thesis Bearish Mirror Gate in full, resolved to NO_TRADE, not re-queued (same category as the 2026-11-12 NBIS entry below).** Today's first completed hourly bar (15:00-16:00Z) closed $45.64 (open $46.6825, low $44.84) — a genuine bearish breakdown-continuation candle, volume 775,834 vs. a real §13.H baseline (Friday's final 3 hours) of 583,427 = 1.33x, confirming. Item 7 now clears. Equity-thesis R:R (entry $46.00, stop $46.83 just above the bar's high, target $42.25 via 1.5x ATR≈2.5) = **4.52:1** — excellent. But HPE has no inverse-ETF path and short selling is banned, so the only executable instrument is a §18 long put — and no cap-compliant strike clears the OPTION's own 1.5:1 floor on a realistic (first-order delta) basis: the $44p (Dec 18, delta -0.380, ask $4.00) gives estimated R:R **0.356:1** against the same $42.25 target — nowhere close. Resolved NO_TRADE: thesis correct, no instrument can express it at an acceptable R:R. | — | — | — | — | — | — |
| ~~DUOL~~ | **REMOVED 2026-11-17T16:03Z (Fresh Candle) — INVALIDATED.** Today's first completed hourly bar (15:00-16:00Z) printed a low of $158.67 — well below the $162.00 structural low flagged at the last cycle as the level a confirmed reclaim would need to hold above. Price moved through the level that would have been the stop before any reclaim trigger ever confirmed. The bullish pullback-to-support thesis is dead; one bad day of RS data is not enough evidence to open a fresh bearish thesis instead, so this is logged as invalidated/disqualified for now, not flipped to a new near-miss. | — | — | — | — | — | — |
| ~~DIS~~ | **REMOVED 2026-11-17T16:03Z (Fresh Candle) — INVALIDATED, failed breakout.** Today's first completed hourly bar (15:00-16:00Z): high $122.10 (briefly exceeded the $120.44 breakout level this thesis needed to hold above) but closed $119.47 — back BELOW $120.44, and below the day's own open, on a broad market selloff (SPY -1.1%+ today). This is a rejected breakout, not a confirmed continuation. Removed as invalidated. | — | — | — | — | — | — |
| ~~FIG~~ | **REMOVED 2026-11-17T17:03Z (Fresh Candle) — INVALIDATED.** Second completed hourly bar (16:00-17:00Z) closed $18.465, up from bar1's $18.20 close — a second consecutive hour moving AWAY from the $18.08 floor rather than confirming a breakdown, now +2.3% off bar1's close. Two hours without a break, the second one a real recovery, outweighs the original momentum confirmation (RSI/MACD readings that are themselves now stale). Removed as invalidated. | — | — | — | — | — | — |
| ~~NOW~~ | **REMOVED 2026-11-17T16:03Z (Fresh Candle) — CLEARED the equity-thesis Bearish Mirror Gate in full, resolved to NO_TRADE, not re-queued (same category as HPE above and the 2026-11-12 NBIS entry below).** Today's first completed hourly bar (15:00-16:00Z) closed $93.12 (open $95.70, low $92.254) — a strong bearish breakdown-continuation candle, volume 2,022,410 vs. a real §13.H baseline of 416,392 = **4.86x**, decisively confirming. Item 7 clears. Equity-thesis R:R (entry $93.415, stop $95.82 just above the bar's high, target $88.3 via 1.5x ATR≈3.4, post-crash structure per §13.F) = **2.13:1** — clears easily. No inverse-ETF path, short banned → only a §18 long put. The $86p (Dec 18, delta -0.372, ask $4.35) gives realistic-exit R:R **0.438:1** against the same target — fails decisively. Checked a §24 paper bear-put-spread too (long $86p/short $80p, net debit $2.91, width $6): even the MAX-PROFIT-AT-EXPIRATION basis is only **1.06:1** (`vertical_spread_risk_reward`), already short of §24's 1.5:1 floor before even computing the realistic-exit figure, which would be lower still — not logged as a §24 PAPER candidate since it fails before reaching that step. Resolved NO_TRADE: thesis correct, no instrument (single put or spread) clears at an acceptable R:R. | — | — | — | — | — | — |
| ~~ZS~~ | **REMOVED 2026-11-17T18:03Z (Fresh Candle) — INVALIDATED.** Third consecutive completed hourly bar (17:00-18:00Z) closed $184.43 (high $184.699, low $182.76) — a third straight hour holding/grinding higher off the original $180.47 breakdown low (bar1 $183.77 → bar2 $184.28 → bar3 $184.43), with the live quote now $184.77, the highest read yet. Three hours without any continuation lower, each one slightly higher than the last, is no longer "a stale trigger awaiting confirmation" — it is active evidence the breakdown itself failed to hold. Removed as invalidated rather than carried forward a third time. | — | — | — | — | — | — |
| ~~BE~~ | **REMOVED 2026-11-17T18:03Z (Fresh Candle) — INVALIDATED, same pattern as ZS.** Third consecutive completed hourly bar (17:00-18:00Z) closed $169.70 (high $171.91, low $166.91) — the highest close of the three bars (bar1 $168.09 → bar2 $168.055 → bar3 $169.70), with the live quote now $169.25. Three hours of holding/recovering off the $162.93 breakdown low, not continuing lower. Removed as invalidated. | — | — | — | — | — | — |
| ~~UBER~~ | **Removed 2026-11-16T18:06Z (Fresh Candle) — CLEARED into a real live trade.** Price pulled back from the breakout high ($70.62) toward the originally-broken level, bringing the entry close enough to a principled stop (just beyond the $69.685 pre-today high, at $69.60) that R:R recomputed to **~1.57:1**, clearing the 1.3:1 floor for the first time this ticker was queued. Bought 31 shares @ avg fill $70.1999, protective GTC stop_market placed and confirmed resting at $69.60. See `trades_log.md`'s 2026-11-16T18:03:39Z entry for the full real-fill Trade Card. | — | — | — | — | — | — | — |
| ~~HPE-OLD~~ | **REMOVED 2026-11-19T16:03:39Z (Fresh Candle) — stale orphaned duplicate, cleaned up.** Superseded by the separate, newer "HPE" row above, which already cleared the equity-thesis Bearish Mirror Gate in full and resolved to NO_TRADE (2026-11-17T16:03Z — no option strike cleared the economics floor). This row was never updated after 2026-11-12. Removed for hygiene. | — | — | — | — | — | — |
| ~~NBIS~~ | **REMOVED 2026-11-12T16:04Z (Fresh Candle) — CLEARED the equity-thesis Bearish Mirror Gate in full, but resolved to NO_TRADE, not queued further.** Today's opening-hour bar (t=1794493800) completed with a close of $126.38 (vs. the prior completed bar's $155.05) — a decisive, now-confirmed hourly breakdown below the prior 1h swing low ($153.48), on volume 2,087,103 vs. a real §13.H baseline of 380,040 = **5.49x** (clears item 3's Volume floor emphatically). Daily Trend/State (9<20 EMA, 145.21 vs 159.37) and catalyst (item 2, already verified) both hold. **Items 1-3, 5-7 all clear — this is not a near-miss on the equity thesis, it is a full clear.** Resolved to NO_TRADE anyway because Mode B has no instrument to express a cleared bearish equity thesis at the size this account can actually use: NBIS is not on the §22 allowlist, so the only path is a §18 long put, and **no put strike that fits the 12%-of-equity premium cap (~$676) also clears item 2's own ≥1.5:1 R:R-on-the-option's-economics floor** — tested the $110 strike (Dec 18 expiry, delta -0.234, ask $6.55, fits the cap) and the $115 strike (Dec 4 expiry, delta -0.260, ask $6.05, fits the cap); using a first-order delta-based estimate of option-value gain to the equity-thesis target ($113.30, prior swing low) and to the more aggressive §13.F ATR target ($105.46), the best estimated R:R was ~1.07:1 — short of 1.5:1 at every cap-compliant strike. This is a genuine instrument-fit failure, the same category as the AMD pending-eligibility resolution below (§19, 2026-11-04) — not a rejection of the thesis itself. **A real bear put spread was found and logged separately as a §24 PAPER — NOT EXECUTED candidate** (long $115p/short $105p, Dec 18, net debit $3.55, R:R 1.82:1 — clears §24's floor even though the single-leg put didn't clear §18's) — see trades_log.md, 2026-11-12T16:04:23Z entry. Not re-queued: the thesis is resolved (cleared), not pending. **Addendum, 2026-11-12 later same day (see CLAUDE.md §12 change log, "AMDG/NBIS repair"):** the 1.82:1 figure cited above for the §24 paper spread is the max-profit-**at-expiration** basis (`vertical_spread_risk_reward()`), not a realistic planned-exit figure — recomputed via the new `vertical_spread_realistic_exit_value()`, the spread's realistic early-exit R:R is only **~0.425:1** (equity-thesis target) to **~0.62:1** (aggressive ATR target), well short of the 1.5:1 floor on the basis that actually matters for a 2-15 session swing exit. The single-leg put conclusion above (NO_TRADE, ~1.07:1 best case) is unaffected and was already computed on a realistic-exit basis. This entry is left as originally written; this addendum does not retroactively change it. | — | — | — | — | — | — |
| ~~PGY~~ | **REMOVED 2026-11-10T16:04Z — invalidated, not a near-miss anymore.** Last cycle (15:05Z) recorded a real 60m `pullback_long` setup (R:R 2.39:1) with only item 3 (confirmation role-groups, vs. a contradicting Stage-1 bearish-leaning score) genuinely unresolved. This cycle's fresh candle: **both legs now show `setup: null`** — 60m pullback deepened to 100.7% ("very_deep"/overextended, was a healthy/computable structure last cycle), 1D pullback 89.4% (also overextended, `setup: null`). Checked the §13.G breakout-continuation alternative on both legs too: `current_above_max_swing_high` is `false` on both (60m -19.87% vs. its own 21.09 max swing high; 1D -36.94% vs. 26.8) — no fresh-high condition either, so there is no computable entry under any currently-permitted method on either timeframe. This is a different, more fundamental item failing (no stop/target to compute from at all) than last cycle's item-3 ambiguity — a structural invalidation per this file's own rule 4, not a continuing near-miss. Removed rather than left queued; item 3's unresolved role-group question is now moot until a real setup reappears. | — | — | — | — |
| ~~GDX~~ | **REMOVED 2026-11-10T15:05Z — invalidated, not a single-item near-miss anymore.** Last cycle (2026-11-09T20:03Z) had item 4 (R:R) clearing at 1.42:1 with only item 7 (hourly trigger) blocking — a genuine single-item near-miss. This cycle: the 1D `pullback_short` setup's own computed R:R **dropped to 0.81:1** (entry 86.585, stop 107.44, target 69.74) — now failing item 4's 1.3:1 floor outright, a real deterioration in the underlying price geometry, not a stale read (fresh `analyze_structure_batch` data, 1D bar 2026-11-10). 60m still shows `setup: null` (100% overextended) — item 7 still fails too. With two items now failing simultaneously (R:R and the hourly trigger), this is no longer a true single-item near-miss per this file's own entry criteria — removed as invalidated rather than left queued. Items 2/3 (catalyst, confirmation role-groups) were never independently re-verified beyond the swing-structure read at any point this ticker was queued — flagged for the record, not a basis for removal here. | — | — | — | — |
| ~~PLTR~~ | **REMOVED 2026-11-04T17:17Z — invalidated, not a near-miss anymore.** Price moved 176.48→171.37 (-2.9%) between the 16:13Z and 17:17Z checks (63 min). The 1D pullback deepened from "deep" (75.3%) to "very_deep/overextended" (85.9%), and **the tool's own daily `setup` object is now `null`** — the computable pullback_long structure PLTR was queued on no longer exists at all, not merely still-unconfirmed. 60m also now shows price **below its own recent swing low** (`current_below_min_swing_low: true`, -7.6%). This is a real, structural invalidation (a different item now genuinely fails: there is no stop/target to compute from), not a stale repeat of the 16:13Z read — the user's own instruction not to reuse quotes beyond their freshness limits is exactly why this was re-pulled fresh rather than restated. | — | — | — | — |
| ~~ZETA~~ | **REMOVED 2026-11-04T17:23Z — resolved to REJECTED, not merely unverified.** Item 2 research
completed this cycle (`get_news`, `get_politician_trades`, dated daily-bar RS computation vs SPY
— all 2026-11-04) rather than deferred: **no real catalyst** — the only news since 10/26 is a
generic investor-conference notice (11/3), an earnings-estimate preview (11/2), and a headline
literally reporting the stock "trading down" (10/30); next earnings 11/9 (5 days out, a real
disclosed event-risk for a multi-session hold, though not itself a today-blocker under §4's
30-minute window). **RS is contradictory, not a clean pass**: the 5-week window (9/29→11/3, 25
sessions) shows ZETA +6.61% vs SPY -1.63% (+8.24pp) — but that figure is entirely carried by a
9/30 gap-up over a month ago. The most recent week (10/28→11/3, 4 sessions) shows ZETA **-7.4%
vs SPY -2.33% (-5.07pp)** — ZETA underperforming badly in the period immediately preceding today.
No politician-trade signal. **Item 2 fails on the evidence actually gathered — this is a real
rejection, not an "unverified, defer to next cycle" case.** See the full reasoning in
`trades_log.md`, 2026-11-04T17:23Z entry, including what the entry/invalidation/target/R:R would
have been had item 2 cleared (it didn't, so no trade follows from this). | — | — | — | — |

**SOFI — REMOVED 2026-11-04T19:04Z (Fresh Candle 20:04:04Z) — resolved to REJECTED (invalidated),
not a near-miss anymore.** Structure data alone (`analyze_structure_batch`) still showed
`pullback_short` setups on both TFs (60m R:R 2.48 "ok", 1D R:R 1.37), which on its face looked like
item 7 might now clear — worth checking items 2/3 before concluding that, which the queue's own
reassessment rule requires. `get_news` (6 most recent headlines, 2026-11-04) and `get_technicals_rating`
(requested 60m, **tool silently returned interval "1D" instead** — noted, not treated as a 60m
read) both show the opposite of a bearish thesis: Q3 earnings beat with analyst price-target raises
(UBS $21→$22 on 10/29, Truist $16→$17 on 11/3, both reiterating/raising, not cutting), a
"SoFi Stock Rises" headline (11/2), price +3.44% intraday today, RSI 60.8 and rising, MACD positive
and improving, moving-averages "Strong Buy," overall "Buy" recommendation. **No bearish catalyst,
headwind, or relative-weakness driver remains on file — item 2 fails outright on its own terms**
(§5B Bearish Mirror Gate item 2's explicit directional-catalyst rule: a bullish headline that
negates the only bearish evidence fails item 2, not an unwritten veto). This is a real structural
invalidation, not a stale repeat — the bearish `pullback_short` structure read is real but not
actionable without a bearish catalyst to pair it with. Removed from the queue as rejected, not
merely expired or still-pending.

**CVX, ZS, DIS — RESOLVED this cycle (2026-11-04T17:04Z), removed from the queue for real this
time.** A new completed hourly candle (`latest_bar_time` advanced from 1793806200 to 1793809800)
gave each of these a genuine fresh read rather than a repeat of stale data:
- **CVX**: now shows a real computable setup — 1D `pullback_long`, R:R **0.12:1**. The §13.G
  ambiguity from the prior two cycles is resolved: there IS a pullback leg to measure from, it's
  just a very poor one. **Rejected with evidence — item 4 (R:R 0.12:1, far below the 1.3:1 floor).**
- **DIS**: confirmed above its own prior max swing high on BOTH 1D (+3.06%) and 60m (+5.47%) — a
  genuine two-timeframe fresh-high condition, the cleanest §13.G candidate seen this session.
  Checked for real this time: `get_equity_historicals` (hourly, today) returns only 2 completed
  regular-session bars (15:00Z vol 1,007,951; 16:00Z vol 610,019) — insufficient for a full
  3-prior-bar §13.H baseline, so the reduced-sample rule applies (baseline = the 1 available prior
  bar). Volume on the bar being tested (16:00Z, 610,019) vs. that baseline (1,007,951) = **0.61x**
  — fails the ≥1.2x §13.G item 2 floor outright, even on the generously small sample. **Rejected
  with evidence — §13.G item 2 (volume 0.61x of a 1-bar-reduced baseline, explicitly noted as
  reduced).**
- **ZS**: still no pullback setup and no fresh-high/low condition on either TF (60m overextended
  pullback, `setup: null`, `current_above_max_swing_high: false`; 1D `ranging/neutral`, same).
  Having now checked both the pullback-based and fresh-high/breakout-continuation paths on two
  separate fresh candles without finding either, this is a genuine, now-confirmed structural
  absence rather than an unresolved pending state. **Rejected with evidence — no computable entry
  under any currently-permitted Mode B method (checked twice, two different candles).**

~~DELL~~ — **REMOVED 2026-12-03T16:03:52Z (Fresh Candle) — CLEARED into a real live trade.** Today's
first completed hourly bar (15:00-16:00Z) closed $379.30 (open $374.50, high $379.61, low $372.39)
— a decisive continuation of the breakout, confirming a fresh break above the 11/23 high ($379.03)
on real volume (526,156 vs. a 3-bar baseline computed from 12/2's final 3 hours, 407,126 = 1.29x,
confirming). Item 7 (the hourly trigger) clears. Item 2 (catalyst/RS) satisfied via relative
strength: DELL +44% (11/25 low $265 → live $382) vs. SPY +3.1% over the same window — a specific,
checkable +41pp outperformance (catalyst itself unverified — TradingView news tool still
quota-exhausted). Confirmation role-groups: Trend/State, Location (breakout), Momentum, and Volume
all independently confirm (well above the 1-of-5 floor). Stop placed below today's opening-hour
low ($372.00, a defensible intraday structural level — the $379.03 prior-high stop was judged too
tight relative to the live price). R:R at fill ≈4.3:1 using a conservative ATR-based target.
Bought 4 shares @ avg fill $381.825 ($1,527.30 total — sized down from the risk-budget's 9-share
allowance by the 40%-of-equity per-position cap, $1,806.89, which was the binding constraint given
DELL's high share price). Protective GTC stop_market placed and confirmed resting at $372.00. See
`trades_log.md`'s 2026-12-03T16:03:52Z entry for the full Trade Card.

**NOW — added 2026-12-03T15:04:18Z (First Scan of Day), bearish re-confirmation, not a fresh
candidate.** Already fully cleared the Bearish Mirror Gate and resolved NO_TRADE on 2026-11-17
(no instrument — put or spread — cleared economics; see the removed NOW entry below). Today's
Stage-1 snapshot shows a fresh leg down (-5.08% intraday, StrongSell/StrongSell, live price
$85.47) — below the 11/20 swing low ($87.61) on an intraday basis, but this is live/forming data,
not a completed-bar confirmation (no-forming-candle rule), and the last *completed* daily bar
(12/2, close $90.04) still sits above that swing low. Flagged as a live watch item for the next
Fresh Candle cycle; the prior instrument-fit NO_TRADE conclusion (no put/spread clears §18/§24
economics) likely still applies and was not re-tested this cycle given the TradingView quota
exhaustion.

**NOW — carried forward 2026-12-03T16:03:52Z (Fresh Candle), not re-tested.** Still at the live-only
bearish watch stage flagged at First Scan; this cycle's capacity was spent on the DELL trade and
the mandatory §22 screen, so NOW's completed-bar structure was not refreshed. Live price $86.14
(vs. $90.04 prior close, -4.33%) remains below the 11/20 swing low ($87.61) on a live basis. Priority
re-check at the next cycle.

**2026-12-28T15:08:43Z (First Scan of Day) — ZETA/CRWV/VRT/NBIS/VST reassessment attempted; no new
completed bar exists for any of the 5 (or any other equity) since 2026-12-24T17:00Z.** 2026-12-25
was a NYSE holiday (Christmas); 12/26-27 was the weekend; today's session opened 9:30am ET and this
cycle fires only ~39 minutes in, before the first hourly bar of the new week completes (~10:30am
ET/15:30Z). Per the no-forming-candle/no-lookahead rule, re-running the full gate against the same
already-logged completed bar would not change any item's status — this is not a fresh reassessment,
it is the identical 2026-12-24T17:03:31Z evaluation. Live quotes checked for directional context
only (not a completed-bar confirmation): ZETA $36.73 (still far below the $39.34 breakout level);
CRWV $56.925 (still below the $57.99 target, gap essentially unchanged); VRT $185.575 (still well
above the $177.82 bearish swing low); NBIS $92.4637 (closing in on the $90.715 bearish trigger —
live-only, not confirmed); VST $146.845 (gap to the $151.73 bullish breakout widening on a live
basis). All 5 remain queued, unchanged, pending the next cycle with a genuinely fresh completed bar.

**2026-12-28T16:03:17Z (Fresh Candle) — genuine reassessment on the first fresh completed hourly
bar of the week (15:00-16:00Z/10:00-11:00am ET); all 5 remain near-miss, none cleared.** Today's
first completed bar exists now, but the DAILY-chart-setup leg of §5B item 7 is still frozen at
2026-12-24's close (today's daily bar doesn't complete until ~4pm ET) — so even a qualifying hourly
read could not complete both legs of the gate this cycle; this reassessment is nonetheless genuine
for the hourly-trigger leg itself.
- **ZETA** (failed item 7, bullish): hourly close $36.55, still well below the $39.34 breakout
  level — no change. Cycles checked: 21.
- **CRWV** (failed item 4, R:R): hourly close $55.5995, down from Thursday's $57.11 — the gap to
  the $57.99 R:R target basis widened, not narrowed. Still fails. Cycles checked: 13.
- **VRT** (failed item 7, bearish): hourly close $184.89, still well above the $177.82 bearish
  breakdown level — no change. Cycles checked: 11.
- **NBIS** (failed item 7, bearish): hourly close $91.0827 — closest approach yet (the bar's
  intrabar low, $90.61, actually dipped below the $90.715 trigger, but the close reclaimed above
  it, so per the no-forming-candle/close-confirms rule this is NOT a breakdown confirmation). Still
  fails, narrowest margin on record. Cycles checked: 11.
- **VST** (failed item 7, bullish): hourly close $146.61, down from $148.84 Thursday — gap to the
  $151.73 breakout widened. Still fails. Cycles checked: 10.

**2026-12-28T17:03:26Z (Fresh Candle) — second completed hourly bar (16:00-17:00Z); all 5 bounced
modestly off the prior hour's level but none cleared.** ZETA $36.69 (still <$39.34); CRWV $56.37
(up from $55.60, still <$57.99 R:R target basis); VRT $185.89 (up, still >$177.82 bearish trigger);
NBIS $91.80 (up from $91.08, receding further from the $90.715 bearish trigger); VST $146.995 (up,
still <$151.73). All 5 remain queued, unchanged. Cycles checked: ZETA 22, CRWV 14, VRT 12, NBIS 12,
VST 11.

**2026-12-28T18:03:25Z (Fresh Candle) — third completed hourly bar (17:00-18:00Z); all 5 still
near-miss, no change.** ZETA $36.29 (<$39.34); CRWV $56.5816 (<$57.99); VRT $184.975 (>$177.82);
NBIS $91.725 (>$90.715); VST $147.08 (<$151.73). Cycles checked: ZETA 23, CRWV 15, VRT 13, NBIS 13,
VST 12.

**2026-12-28T19:03:23Z (Fresh Candle) — fourth completed hourly bar (18:00-19:00Z); broad market
recovery this bar, but all 5 still near-miss.** ZETA $36.36 (<$39.34); CRWV $56.915 (narrowing
toward $57.99); VRT $185.7318 (>$177.82); NBIS $91.81 (>$90.715); VST $146.905 (<$151.73, gap
widened again). Cycles checked: ZETA 24, CRWV 16, VRT 14, NBIS 14, VST 13.

**2026-12-28T20:03:46Z (Fresh Candle) — fifth completed hourly bar (19:00-20:00Z), last of
today's window; all 5 still near-miss, NBIS moved further from its bearish trigger.** ZETA
$36.38 (<$39.34); CRWV $57.18 (narrowing further toward $57.99); VRT $186.15 (>$177.82, moving
away); NBIS $92.9471 (>$90.715, moving further away — this was its biggest bar of the day, still
bullish not bearish); VST $147.44 (<$151.73). Cycles checked: ZETA 25, CRWV 17, VRT 15, NBIS 15,
VST 14.

## Current queue — §22 leveraged/inverse ETFs (tracked for history only — already re-screened every cycle via the existing mandatory §22 step; no separate reserved slot needed)

**2026-12-31T16:03Z (Fresh Candle) — a genuine broad equity selloff (SPY ~-0.96%, QQQ ~-1.30%, IWM ~-1.17%, SOXX ~-1.50% intraday vs. 12/30 close) produced one real near-miss (TZA) and 8 clean rejections; full 9/9 coverage. Real daily EMA9/20/RSI14/MACD/ATR14 pulled via `get_equity_technical_indicators` (TradingView still EXHAUSTED, 5 attempts) plus hourly historicals for the one promising pair.** Leveraged-long ETFs (TQQQ/SOXL/SPXL/TNA/AMDG) all rejected: TQQQ's own daily Trend/State is bullish (EMA9 $52.18>EMA20 $51.47) but today's hourly action is an unambiguous continuing decline (QQQ -1.30%, TQQQ-equivalent far worse) with no bullish hourly trigger — rejected item 7. SOXL/SPXL/TNA/AMDG all show flat-to-bearish own-chart daily Trend/State (EMA9<EMA20, or within noise of it) plus today's sharp declines — rejected item 3/7, wrong direction entirely. Inverse ETFs SQQQ/SOXS/SPXU all show **bearish** own-chart daily Trend/State (EMA9<EMA20) — the wrong direction for the required bullish-on-own-chart entry leg — rejected item 3 outright, despite today's price strength.
- **TZA (inverse small-caps) — genuine near-miss, item 4.** Underlying IWM clears the Bearish Mirror Gate's threshold test: daily Trend/State bearish (EMA9 $265.61<EMA20 $266.90), daily volume 1.62x the 3-bar baseline, a real intraday breakdown continuing on today's one completed hourly bar (15:00-16:00Z close $259.51, below yesterday's $262.45 close), and a checkable RS driver (IWM underperforming SPY intraday). TZA's own chart independently confirms the required bullish entry-timing leg: daily Trend/State bullish (EMA9 $52.11>EMA20 $51.66), Volume 1.69x baseline, RSI14 57.15 (>45). But **item 4 fails on a structural-justification basis, not a bare R:R shortfall**: TZA's daily ATR14 is $2.371 — any stop tighter than 0.5×ATR ($1.19) from the fresh entry (~$55.91 ask) needs independent structural support per the `needs_structural_justification` discipline. The only stop tight enough to clear the §22 8%-of-entry ceiling ($4.47) is today's single completed hourly bar's low ($55.15, distance $0.76 ≈1.36%) — too thin (one bar) to count as a validated swing point. The genuinely structural stop (below the real daily higher-low sequence, 12/30's low $51.38, distance $4.53 ≈8.1%) **exceeds the 8% ceiling** by a small margin. Neither stop choice clears both tests simultaneously — classified **NO_TRADE**, not sized, per the §22/§21 geometry-failure discipline (never widen the stop to fit, never substitute an unvalidated intrabar low for a real structural level). Queued here as a genuine near-miss in case a subsequent completed hourly bar either tightens IWM's/TZA's structure enough to validate a tighter stop, or the position pulls back to a level where the existing higher-low clears the ceiling.
§22 coverage: 9/9 — 8 rejected with evidence, 1 near-miss (TZA, item 4), 0 traded.

**2026-12-31T20:03Z (Fresh Candle, last cycle of the day) — fuller recheck of the standing TZA/IWM near-miss with fresh Robinhood-native hourly historicals (24 bars each) pulled this cycle, not just quotes — a real weakening found on the hourly leg.** Group EQUITY's cooldown remains active (unchanged, 3 stop-outs today) — no new §22 entry can be placed today regardless. `swing_points()` on fresh completed 1h bars: **TZA** prior swing high $56.715, current close (19:00Z bar) $56.00 — NOT above (`current_above_prior_swing_high: False`); **IWM** prior swing low $258.08, current close $259.285 — NOT below (`current_below_prior_swing_low: False`). Both legs of the hourly execution trigger have reverted to unconfirmed this cycle — a genuine change from the 16:03Z cycle's finding (daily leg confirmed, hourly leg was the gap that produced the item-4 analysis below), though the daily leg itself was not re-pulled this cycle to confirm whether it still holds. ATR14(1h): TZA $0.6513, IWM $1.0737 (both recomputed fresh, for tomorrow's reference). Live quotes: TZA $55.92-56.08 (ask $55.96), IWM $259.37. **Item 4 (stop/R:R) still not recomputed** — now doubly moot, since item 7's hourly leg no longer confirms on this cycle's own fresh data either. Carried forward for tomorrow's First Scan to re-evaluate completely fresh (both legs, both timeframes) rather than resume from this cycle's partial state. Other 8 §22 names not re-checked this cycle. §22 coverage this cycle: 1/9 (TZA/IWM, full hourly recompute).

**2026-12-31T18:03Z (Fresh Candle) — light quote-level reassessment of the standing TZA near-miss only (not a fresh 9-name gate pass), same reduced scope as 17:03Z.** Group EQUITY's cooldown remains active (unchanged, 3 stop-outs today) — no new §22 entry can be placed for the rest of today regardless of outcome. Fresh quotes only: **TZA $56.49 (+4.71% vs. 12/30 close $53.95) / IWM $258.50 (-1.51% vs. close $262.45)** — both legs have moved further in the near-miss's favor since the 17:03Z reading (TZA $56.15, IWM $259.01). **Item 4 (stop/R:R) not recomputed this cycle** — carried forward as a genuine, strengthening near-miss for tomorrow's First Scan to re-evaluate fresh with full indicators. Other 8 §22 names not re-checked this cycle. §22 coverage this cycle: 1/9 (TZA/IWM only, quote-level).

**2026-12-31T17:03Z (Fresh Candle) — light quote-level reassessment of the standing TZA near-miss only (not a fresh 9-name gate pass).** Group EQUITY's same-day 2-stop-out cooldown became active this cycle (3rd stop-out, PLTR — see trades_log.md) — no new §22 entry can be placed for the rest of today regardless of outcome, so budget was not spent re-pulling full daily indicators for all 9 names. Fresh quotes only: **TZA $56.15 (+4.08% vs. 12/30 close $53.95) / IWM $259.01 (-1.31% vs. close $262.45)** — both legs have moved further in the near-miss's favor since the 16:03Z reading (TZA $55.17, IWM $261.81): IWM's continued decline strengthens the Bearish Mirror Gate underlying leg, and TZA's own rally strengthens the bullish-entry-leg confirmation on its own chart. **Item 4 (stop/R:R) not recomputed this cycle** — even a clearing result is non-actionable today under the active cooldown; carried forward as a genuine, strengthening near-miss for tomorrow's First Scan (once the cooldown clears) to re-evaluate fresh with full indicators. Other 8 §22 names not re-checked this cycle (cooldown-non-actionable). §22 coverage this cycle: 1/9 (TZA/IWM only, quote-level).

**2026-12-23T20:03:28Z (Fresh Candle) — abbreviated quote-level pass again, same disclosed scope; full 9/9 coverage. Last Fresh Candle cycle of the day.** TradingView still EXHAUSTED. Underlyings: SPY +0.56%, QQQ +0.89%, IWM +0.26%, SOXX +0.86%. Per-ETF check against expected multiple: TQQQ +2.61% vs. QQQ×3≈+2.67% (in line); SQQQ -4.33% (QQQ up, not qualifying); SOXL +2.29%/SOXS -2.17% vs. SOXX×±3≈+2.58% (in line); SPXL +1.65%/SPXU -1.67% vs. SPY×±3≈+1.68% (in line); TNA +0.73%/TZA -0.64% vs. IWM×±3≈+0.78% (in line); AMDG +1.67%. **Rejected with evidence, all 9** — every ETF tracking in line, no independent breakout. §22 coverage: 9/9, 0 traded.

**2026-12-23T19:03:24Z (Fresh Candle) — abbreviated quote-level pass again, same disclosed scope; full 9/9 coverage.** TradingView still EXHAUSTED. Underlyings: SPY +0.57%, QQQ +0.86%, IWM +0.33%, SOXX +0.65%. Per-ETF check against expected multiple: TQQQ +2.57% vs. QQQ×3≈+2.58% (in line); SQQQ -4.27% (QQQ up, not qualifying); SOXL +1.64%/SOXS -1.52% vs. SOXX×±3≈+1.94% (roughly in line); SPXL +1.68%/SPXU -1.67% vs. SPY×±3≈+1.70% (in line); TNA +0.90%/TZA -0.83% vs. IWM×±3≈+0.98% (in line); AMDG +1.40%. **Rejected with evidence, all 9** — every ETF tracking in line, no independent breakout. §22 coverage: 9/9, 0 traded.

**2026-12-23T18:03:31Z (Fresh Candle) — abbreviated quote-level pass again, same disclosed scope; full 9/9 coverage.** TradingView still EXHAUSTED. Underlyings: SPY +0.38%, QQQ +0.72%, IWM +0.004%, SOXX +0.35%. Per-ETF check against expected multiple: TQQQ +1.72% vs. QQQ×3≈+2.17% (underperforming); SQQQ -3.78% (QQQ is up, not qualifying); SOXL +0.76%/SOXS -0.58% vs. SOXX×∓3≈∓1.05% (roughly in line); SPXL +1.13%/SPXU -0.33% vs. SPY×±3≈+1.13% (in line); TNA -0.06%/TZA +0.13% vs. IWM×∓3≈flat (in line); AMDG +0.10%. **Rejected with evidence, all 9** — every ETF tracking roughly in line, no independent breakout. §22 coverage: 9/9, 0 traded.

**2026-12-23T17:03:30Z (Fresh Candle) — abbreviated quote-level pass again, same disclosed scope; full 9/9 coverage.** TradingView still EXHAUSTED. Underlyings: SPY +0.22%, QQQ +0.49%, IWM -0.12%, SOXX -0.26%. Per-ETF check against expected multiple: TQQQ +1.02% vs. QQQ×3≈+1.47% (underperforming); SQQQ -3.12% (QQQ is up, not a qualifying bearish-underlying thesis); SOXL -1.07%/SOXS +1.19% vs. SOXX×∓3≈∓0.78% (roughly in line, SOXX's move too mild to be a confirmed breakdown); SPXL +0.63%/SPXU -0.63% vs. SPY×±3≈+0.66% (in line, no independent signal); TNA -0.35%/TZA +0.40% vs. IWM×∓3≈∓0.36% (in line); AMDG +0.24%. **Rejected with evidence, all 9** — every ETF tracking roughly in line with its underlying's move, no independent breakout confirmed on any. §22 coverage: 9/9, 0 traded.

**2026-12-23T16:03:26Z (Fresh Candle) — abbreviated quote-level pass again, same disclosed scope as the prior cycle; full 9/9 coverage.** TradingView still EXHAUSTED (confirmed via `should_attempt_tradingview`, routed straight to the quote-level fallback). Underlyings mildly negative/flat today: SPY +0.02%, QQQ +0.27%, IWM -0.33%, SOXX -0.59%. Per-ETF check against each underlying's expected multiple: TQQQ +0.36% vs. QQQ×3≈+0.81% (underperforming the multiple, no independent breakout); SQQQ -2.47% vs. (-QQQ)×3≈-0.81% (overshooting, but QQQ is up so this is not a qualifying bearish-underlying thesis); SOXL -2.03%/SOXS +2.13% vs. SOXX×∓3≈∓1.77% (roughly in line, no independent confirmation); SPXL -0.02%/SPXU +0.03% vs. SPY×±3≈flat (no signal); TNA -0.92%/TZA +1.11% vs. IWM×∓3≈∓0.98% (roughly in line, IWM's -0.33% move too mild to be a confirmed breakdown); AMDG +0.51% (not independently gated against AMD's own chart this cycle, budget). **Rejected with evidence, all 9** — no underlying independently clears its Bearish-Mirror-Gate thesis and no leveraged-long shows a confirmed breakout at the quote level. §22 coverage: 9/9, 0 traded. Same flag as last cycle: reduced-depth pass, re-run full OHLCV-based screen once TradingView budget allows.

**2026-12-23T15:18:41Z (First Scan of Day) — abbreviated quote-level pass only, disclosed explicitly; full 9/9 coverage still achieved.** TradingView quota exhausted mid-cycle (budget prioritized on the Mode B/C near-miss reassessment and rotation above); this step used live quotes only (not full OHLCV/indicator computation) for the 9 ETFs and their 4 underlyings, given remaining cycle time. All 4 underlyings are flat-to-mild today: SPY -0.01%, QQQ +0.21%, IWM -0.27%, SOXX -0.55% — none shows a decisive bearish or bullish move strong enough to anchor either side of the §22 item 2 underlying-thesis test on a quote-level read alone. Each leveraged/inverse ETF's own move today was checked against its underlying's expected multiple and found broadly in line with normal tracking (TQQQ +0.23% vs QQQ×3≈+0.64%; SOXL -1.96%/SOXS +2.05% vs SOXX×∓3≈∓1.65%; SPXL -0.06%/TNA -0.84%/TZA +0.92% all roughly in line) — AMDG +1.14% standalone. **Rejected with evidence, all 9**: no underlying clears the Bearish-Mirror-Gate's own daily-structure/momentum test on a flat/mild day, and no leveraged-long ETF's own chart shows a decisive independently-confirmed breakout at the quote level alone. §22 coverage: 9/9, 0 traded. **Flagged**: this is a reduced-depth pass (quotes only, no EMA/RSI/MACD/swing-structure computation) — the next cycle with TradingView budget available should re-run the full OHLCV-based screen rather than repeat this shortcut.

**2026-12-22T15:08:36Z (First Scan of Day) — a genuine semiconductor-sector crash today (SOXX -6.15% vs. SPY -0.72%) produced three near-misses across the §22 allowlist, none traded; full 9/9 coverage.** TradingView EXHAUSTED all day — Robinhood-native daily+hourly historicals used throughout.
- **SOXS (inverse semis)**: underlying SOXX bearish thesis **clears** — daily Momentum confirms (RSI14 51.91, falling from 57.19, below 55), hourly trigger confirms (`current_below_prior_swing_low: True`, broke $138.4812), relative weakness vs. SPY checkable (-5.43pp today). But SOXS's own entry-timing leg only half-confirms: hourly bullish (EMA9>EMA20, RSI 94.9 extremely overbought, broke above its own prior hourly swing high) but **daily EMA9<EMA20 still bearish** — no established daily uptrend in SOXS itself yet, only a single extreme hourly spike. Not traded — the entry-timing leg needs a daily-level confirmation, not just an hourly spike, before this is treated as more than a single near-term reaction. **Near-miss, item: SOXS's own daily entry-structure unconfirmed.**
- **SPXU (inverse S&P 500)**: underlying SPY bearish thesis **partially clears** — daily Momentum confirms (RSI14 46.39, falling from 47.41, below 55) — but SPY's own hourly leg has NOT yet confirmed a break (`current_below_prior_swing_low: False`, `current_above_prior_swing_high: False`) despite being oversold (hourly RSI 16.6). SPXU's own chart is fully confirmed both daily and hourly (EMA9>EMA20 on both, hourly broke above its own prior swing high). Not traded — item 7's hourly-trigger-on-the-underlying leg is the missing piece, not SPXU's own entry timing. **Near-miss, item: SPY's own hourly confirmation still pending.**
- **TZA (inverse small-caps)**: underlying IWM bearish thesis **clears** — daily Trend/State confirms (EMA9<EMA20) AND daily Momentum confirms (RSI14 39.22, falling from 41.04); relative weakness vs. SPY checkable over 5/10/20 sessions (IWM underperformed SPY by 2.32pp/2.85pp/1.76pp respectively, not just today's single-day move); hourly trigger confirms (`current_below_prior_swing_low: True`, broke $266.05). TZA's own chart: fully bullish both daily and hourly, hourly broke above its own prior swing high ($51.6715, now $51.80-51.87). **But item 4 (R:R) fails on a consistent-timeframe basis**: pairing the natural tight stop just beyond the broken hourly level (~$51.60, only 0.48% of entry / 0.097x hourly ATR — itself a `needs_structural_justification` flag) with a wider daily-ATR target produced an inflated, untrustworthy R:R (~15.5:1) at first pass; recomputed consistently on the hourly timeframe (2x-ATR stop, 1.5x-ATR target) gives R:R ≈0.34-0.74:1, well below the 1.3:1 floor — most of today's easy reward has already been captured in the pre-existing one-hour spike, leaving little room before a realistic stop/target pairing clears the floor. Not traded. **Near-miss, item 4 — R:R insufficient on a consistent basis once the inflated mismatched-timeframe figure is discounted.**
§22 coverage: 9/9 — TQQQ/SQQQ/SOXL/SPXL/TNA/AMDG rejected with evidence (underlying/own-chart direction doesn't support the needed gate in full), SOXS/SPXU/TZA near-miss (above), 0 traded.

**2026-12-16T20:03:31Z (Fresh Candle, last cycle before close) — TZA now within ~0.7% of its own stop; no new §22 entry; capacity remains 1/2.** TZA live $55.91/ask $55.93 vs. entry $57.8846, stop $55.50 (resting/confirmed, `get_equity_orders` checked this cycle) — the closest it has been to its stop all session. TZA's own 1h chart is neutral this cycle (no fresh break either direction, close $55.98 vs. swing high $58.465), not yet at breakeven (+1R ≈$59.27) — no action beyond the existing resting stop; this is purely a proximity observation for the next cycle (End-of-Day Protective Check, 20:55 UTC) to pick up. Re-screened the 9-name allowlist: SQQQ/SOXL/AMDG/TQQQ/SPXL all show a minor intrahour pullback from their fresh highs (same pattern as the equity-side AMD/STM/CRWV this cycle) — still blocked by an unconfirmed/bearish-arranged daily chart, no change in conclusion. TNA/SOXS/SPXU remain rejected (no qualifying bullish structure on own chart this cycle). No new §22 entry. §22 coverage: 9/9.

**2026-12-16T19:03:31Z (Fresh Candle) — SPXU STOPPED OUT this cycle (real fill, not a reassessment); the broad equity rally that produced the hourly-confirmed-but-daily-pending pattern all session has now also taken out the first open §22 position.** SPXU's resting stop (id `6b22aa3c-...`, $44.30) filled at avg $44.295 (13 shares) at `2026-12-16T18:49:40.887Z`, between the 18:37:27Z crypto cycle and this one — see trades_log.md for the full Trade Card. SPY $696.90 vs. yesterday's $692.78... (see trades_log for exact figures) — QQQ now +2.04% intraday cumulative. Re-screened SPXU as a fresh candidate per standing practice (any allowlist name is eligible for re-entry once flat): **rejected** — SPXU's own 1h chart has now broken DOWN (`current_below_prior_swing_low: True`, close $44.125), the wrong direction for the bullish-on-own-chart leg a long SPXU position needs. **TZA (the one remaining open position) management-only, getting closer to its own stop but not there.** Live $56.30/hourly-close $56.0702 vs. entry $57.8846, stop $55.50 — about 1.4% away. TZA's own 1h chart has also broken down this cycle (`current_below_prior_swing_low: True`) — consistent pressure from the rally, not yet at breakeven (+1R ≈$59.27), no action required beyond the existing resting stop. **§22 capacity now 1/2 — re-screened the 9-name allowlist with the freed slot:** SQQQ now **rejected** (reversal from prior cycles) — underlying QQQ thesis unchanged (still bullish, still fails the Bearish-Mirror-Gate underlying leg) AND SQQQ's own 1h chart has now broken down (`belowSwL: True`), the wrong direction for the required bullish-on-own-chart leg — a genuine structural flip, not merely still-pending. SOXL, AMDG, TQQQ, and SPXL all now show a **fresh 1h breakout** this cycle (SOXL $35.69>$35.19 prior high; AMDG $57.19>$54.37; TQQQ $45.605>$44.95; SPXL $193.80>$191.86) — all four riding the same broad rally that lifted AMD/MU/STM/CRWV — but all four remain blocked by an unconfirmed/bearish-arranged daily chart (yesterday's completed daily bar, EMA9<EMA20 on all four) and by sub-1.2x hourly volume (SOXL 0.69x, AMDG 0.68x) — same hourly-confirmed/daily-pending pattern as the equity side, not yet eligible even with capacity free. TNA/SOXS remain rejected (no qualifying structure on own chart; SOXS's underlying SOXX itself is rallying, same problem as SQQQ). No new §22 entry this cycle. §22 coverage: 9/9.

**2026-12-16T17:03:23Z (Fresh Candle) — a real intracycle equity rally (SPY +0.53%, QQQ +0.90% vs. yesterday's close) is pressuring both open inverse-ETF positions; §22 coverage otherwise unchanged from last cycle.** Fresh Robinhood-native daily+hourly bars (TradingView still EXHAUSTED):
- **SPXU (open, 13 shares, stop $44.30 resting/confirmed)**: live $45.14 (down from $45.775 last cycle), now below entry ($45.2982) — a small unrealized loss, not yet near the stop. 1D structure still confirms (above_prior_swing_high True); 1h shows no fresh break this cycle. Management only, no action.
- **TZA (open, 10 shares, stop $55.50 resting/confirmed)**: live $57.21 (down from $58.255), now below entry ($57.8846) — small unrealized loss. 1D still confirms; 1h no fresh break. Management only.
- **SQQQ**: 1D still confirms bullish-on-own-chart (unchanged from yesterday's completed bar); 1h no fresh break this cycle. Same daily-confirmed/hourly-pending split, capacity-blocked (cap full).
- **SOXL**: 1h close $33.95 (flat vs. $33.885 last cycle, no fresh high); 1D still unconfirmed (bearish-arranged). Same split as last cycle, capacity-blocked.
- **AMDG**: 1h close $53.32 (flat vs. $53.33 last cycle); 1D still unconfirmed. Unchanged, capacity-blocked + illiquid.
- **TQQQ, SPXL, TNA**: all three still show 1D `below_prior_swing_low: True` (bearish/declining, yesterday's completed bar) — rejected with evidence, unchanged.
- **SOXS**: neutral on both legs this cycle (no bullish structure on its own chart despite SOXX's own daily-leg bearish-Mirror-Gate thesis technically still standing from yesterday's close) — rejected, no entry structure.
§22 coverage: 9/9 (2 managed, 3 hourly-fired-earlier/daily-pending + capacity-blocked, 4 rejected).

**2026-12-16T16:03:31Z (Fresh Candle) — SPXU/TZA (open positions) managed, not re-entered; SQQQ and SOXL both show a genuine hourly-confirmed/daily-pending split, mirroring the equity-side AMD/MU/STM/CRWV finding this same cycle; TQQQ/SOXS/SPXL/TNA rejected outright; AMDG hourly-confirmed but capacity-blocked and already-flagged illiquid.** Fresh daily+hourly Robinhood-native bars (TradingView still EXHAUSTED, attempts 16, confirmed via `data_budget.should_attempt_tradingview()` at cycle start):
- **SPXU (open position, 13 shares, stop $44.30 resting/confirmed)**: live $45.775, +1R level $46.2964 not yet reached, no breakeven move this cycle. 1h shows no fresh break this cycle (close $45.61, not above the 1h prior swing high $45.91) but 1D structure remains intact (above_prior_swing_high True). Management only.
- **TZA (open position, 10 shares, stop $55.50 resting/confirmed)**: live $58.255, +1R level $60.2692 not yet reached, no breakeven move this cycle. 1h shows a fresh confirmed break this cycle (close $58.0602 > prior 1h swing high $57.785, RSI14(1h) 83.58 — very overbought) and 1D confirms too. Already at full §22 position size; no add (no averaging-up mechanic exists in this policy regardless).
- **SQQQ**: 1h close $49.43, not above the 1h prior swing high ($50.70) — no fresh hourly trigger this cycle. But 1D confirms (close $50.64 > prior 1D swing high $49.51, EMA9(1D)>EMA20(1D) bullish) — the inverse-ETF-side bullish daily setup is in place; only the hourly leg is pending. Underlying QQQ's own bearish-thesis leg (§22 item 2) not independently re-verified this cycle (budget prioritized on the chip-sector equity screen). Capacity-blocked regardless (§22 2-position cap full with SPXU+TZA) — logged for continuity, not queued as a separate near-miss row per this section's own convention.
- **SOXL** (leveraged-long, bullish-on-own-chart test): 1h close $33.885, above the 1h prior swing high ($32.7274) on volume 1.73x baseline — hourly trigger confirmed. 1D close $30.14 remains below the 1D prior swing high ($37.35), EMA9(1D)<EMA20(1D) bearish-arranged — daily setup not established, same hourly-confirmed/daily-pending split as SQQQ (opposite leg) and as AMD/MU/STM/CRWV on the equity side this cycle. Capacity-blocked regardless.
- **AMDG**: 1h close $53.33, above the 1h prior swing high ($50.08) on volume 3.56x baseline — hourly trigger confirmed, strongest volume signal of the §22 names this cycle. Live quote check showed a notably wide bid/ask ($52.38/$52.70) versus the $53.33 last-trade print — consistent with this name's already-documented extreme illiquidity (32,274 daily shares, flagged in the 14:07:49Z Premarket Prep shortlist). 1D close $48.14 remains below the 1D prior swing high ($55.00) — daily setup not established either. Even setting liquidity aside, this is hourly-confirmed/daily-pending like SQQQ/SOXL, and the §22 2-position cap is already full — would-qualify-but-capacity-blocked, not actionable regardless of the daily leg's status.
- **TQQQ**: 1h not above prior swing high, 1D below prior swing low (bearish, tracking a declining underlying) — rejected outright, consistent with prior cycles.
- **SOXS**: 1h below prior swing low (close $47.73 vs. $54.53, a continuation of the same SOXX counter-move that invalidated SOXS/SQQQ at the First Scan cycle three hours ago) — rejected, correctly-signed decline for a bearish-leaning position but the wrong direction for this bullish-on-own-chart test.
- **SPXL**: 1h not above prior swing high, 1D below prior swing low — rejected outright (bearish, tracking a declining underlying).
- **TNA**: 1h below prior swing low, 1D below prior swing low — rejected outright (bearish, tracking declining small-caps).
§22 coverage this cycle: 9/9 (2 managed, 2 hourly-confirmed/daily-pending + capacity-blocked, 1 hourly-confirmed/illiquid/capacity-blocked, 4 rejected with evidence).

**2026-12-15T20:03:28Z (Fresh Candle) — SPXU/SPY's hourly leg has reverted again (daily leg
still confirms); SQQQ/QQQ has fully reverted to no confirmation on either leg; TZA/IWM unchanged
at daily-only; SOXS/SOXX unchanged at no confirmation. Scope correction flagged below — AMDG
showed a real, volume-confirmed ORB breakout on the Mode C tracked-symbol scan this cycle, but
AMDG (and the other 8 §22 names) are Mode-B-only instruments and were never eligible for a Mode C
entry in the first place; see the note at the end of this entry.** Today's fifth completed hourly
bar (19:00-20:00Z):
- **SPXU/SPY**: SPY closed $693.215, **not** below its prior 1h swing low (reverted from the last
  two cycles' confirmation) but still below its prior 1D swing low (daily leg holds). SPXU closed
  $45.0241, **not** above its prior 1h swing high but still above its prior 1D swing high. Same
  daily-only pattern now shared with TZA/IWM below, down from the full dual-leg confirmation held
  at the 18:03Z and 19:03Z cycles. Item 2 unchanged — SPY is the benchmark, no RS comparison
  applies, no catalyst reachable (TradingView still exhausted).
- **SQQQ/QQQ**: QQQ closed $631.83, not below its prior 1h OR 1D swing low — the 1h-only
  confirmation seen last cycle has now fully reverted. No confirmation on either leg or either
  timeframe this cycle. Item 2 also still fails independently (QQQ outperforming SPY over 5
  sessions, wrong sign).
- **SOXS/SOXX**: unchanged — no confirmation on either leg, either timeframe, same as the last
  two cycles. SOXX also still shows relative strength vs. SPY, same wrong-sign item-2 problem.
- **TZA/IWM**: unchanged from last cycle — IWM confirms on 1D only (below prior 1D swing low),
  not on 1h; TZA confirms on 1D only (above prior 1D swing high), not on 1h. Item 2: IWM's RS gap
  vs. SPY remains too thin (~-0.6pp) to call "clear," no catalyst reachable.
- **TQQQ/SOXL/SPXL/TNA** (leveraged-long): all four still reject outright on Trend/State — EMA9
  below EMA20 on both 1h and 1D for every one, RSI readings 17.9-34.7 (weak, not "above 45 and
  improving").
- **AMDG**: still rejects on Trend/State under §22's own bullish-gate test (EMA9<EMA20 on both 1h
  and 1D, despite a sharp intraday run to $49.19 — the lagging EMA read hasn't caught up to this
  session's real move yet). RSI(1h) has improved sharply to 47.9 (up from 40.5 last full daily
  check), worth flagging as a real strengthening signal even though it doesn't flip the Trend/State
  verdict this cycle.
- **Scope correction, logged for future cycles, not acted on retroactively**: this cycle's Mode C
  ORB scan (run separately from this §22 step, on the same 16-symbol tracked list used throughout
  today) found a genuine, volume-confirmed fresh ORB long breakout on **AMDG** (`is_fresh: True`).
  AMDG is **not** Mode-C-eligible — §20's own text restricts Mode C to "long common stocks/
  non-leveraged ETFs only," and §22's leveraged/inverse-ETF carve-out is explicitly "Scope: Mode B
  only... Not extended to Mode C." AMDG and the other 8 §22 names should never have been included
  in the Mode C ORB tracked-symbol list in the first place — this was a standing methodological
  error carried across every Fresh Candle cycle today that happened not to matter until a real
  breakout actually fired on one of these 9 names. AMDG's breakout is correctly rejected as
  instrument-ineligible for Mode C, not treated as a missed trade; going forward, the Mode C ORB
  scan should track only genuine Mode C-eligible names (common stocks and non-leveraged ETFs) and
  drop the 9 §22 leveraged/inverse names from that specific list (they remain fully covered by
  this mandatory §22 step on the Mode B side). The same cycle's ORB scan also found a fresh
  **short**-direction breakout on SPY — also correctly rejected, since short selling is banned
  outright under §1/§2 with no carve-out for any instrument, Mode C included.

**2026-12-15T19:03:23Z (Fresh Candle) — SPXU/SPY HOLDS its full dual-leg, dual-timeframe
confirmation for a second straight cycle; SQQQ/QQQ and TZA/IWM each confirm on only one
timeframe this cycle (opposite timeframes from each other); SOXS/SOXX confirms on neither.**
Today's fourth completed hourly bar (18:00-19:00Z), `swing_points()`-based (same method as every
prior entry in this section):
- **SPXU/SPY**: SPY closed $691.64, below its prior 1h swing low (`current_below_prior_swing_low:
  True`) AND below its prior 1D swing low (True) — underlying bearish thesis confirmed on both
  timeframes. SPXU closed $45.3115, above its prior 1h swing high (`current_above_prior_swing_high:
  True`) AND above its prior 1D swing high (True) — the correctly-signed entry structure holds on
  both timeframes too. Full dual-leg structure intact for the second consecutive cycle. **Item 2
  still the honest, unchanged blocker**: SPY is itself the broad-market benchmark, so no
  differentiating RS comparison applies to it, and no catalyst source was reachable this cycle
  (TradingView EXHAUSTED for 2026-12-15, fallback has no news/catalyst tool) — same universal
  pattern identified every prior cycle this window.
- **SQQQ/QQQ**: confirms on 1h only (QQQ closed $630.28, below its prior 1h swing low; SQQQ closed
  $49.7787, above its prior 1h swing high) — but NOT on 1D (QQQ $631.80 is not below its prior 1D
  swing low; SQQQ $49.38 is not above its prior 1D swing high). Item 7 (both legs, both timeframes)
  fails on the daily leg. Separately, item 2 also fails this cycle on its own terms: QQQ is actually
  outperforming SPY over the last 5 sessions (-1.92% vs. -3.29%, i.e. **relative strength, not
  weakness**) — the wrong sign for a bearish thesis, and no catalyst was reachable either.
- **SOXS/SOXX**: confirms on neither leg this cycle (SOXX $129.92 not below its prior 1h low and
  $129.36 not below its prior 1D low; SOXS $52.5799 not above its prior 1h high and $53.47 not
  above its prior 1D high) — structural absence, not merely a blocked item. SOXX also shows
  relative strength vs. SPY (-1.90% over 5 sessions vs. SPY's -3.29%), the same wrong-sign item-2
  problem as QQQ.
- **TZA/IWM**: confirms on 1D only (IWM $260.92 below its prior 1D swing low; TZA $55.57 above its
  prior 1D swing high) — but NOT on 1h (IWM $258.45 not below its prior 1h low; TZA $56.48 not
  above its prior 1h high) — the opposite timeframe gap from SQQQ/QQQ this same cycle. Item 2:
  IWM shows only a modest, borderline relative-weakness gap vs. SPY over 5 sessions (-3.88% vs.
  -3.29% = -0.59pp) — too thin to call a "clear" differentiating driver on its own, and no catalyst
  was reachable.
TQQQ/SOXL/SPXL/TNA/AMDG (leveraged-long, own-chart bullish gate): all five reject outright —
EMA9(1h and 1D) below EMA20 on every one (bearish Trend/State), RSI readings 17.9-41.8 (not
"above 45 and improving") — no qualifying bullish structure on either timeframe for any of the
five this cycle.

**2026-12-15T18:03:30Z (Fresh Candle) — SPXU/SPY's dual-leg structure RE-CONFIRMED this cycle
after reverting last cycle; TZA/IWM's hourly leg remains unconfirmed.** Today's third completed
hourly bar (17:00-18:00Z): SPY closed $692.355, back below its prior 1h swing low
(`current_below_prior_swing_low: True` again) and SPXU closed $45.18, back above its prior 1h
swing high (`current_above_prior_swing_high: True` again) — the full dual-leg structure that
weakened last cycle has re-confirmed, not merely held. **TZA/IWM did not follow**: IWM's 1h leg
stayed neutral (`below_prior_low: False`, closed $258.79, essentially flat) and TZA's 1h leg
likewise stayed neutral — only the unchanged daily leg confirms for that pair this cycle, same
item-7 blocker as last cycle. **Item 2 unchanged for SPXU/SPY — SPY is itself the broad-market
benchmark, so no differentiating RS comparison exists for it, and no catalyst source was
reachable this cycle (TradingView/news still exhausted)** — same honest, universal blocker
identified repeatedly for this exact pattern. TQQQ/SQQQ/SOXL/SOXS/SPXL/TNA/AMDG/SOXX: no
qualifying structure on either leg, rejected with evidence.

**2026-12-15T17:03:38Z (Fresh Candle) — SPXU/SPY and TZA/IWM's dual-leg structure has WEAKENED,
not strengthened, this cycle. The 1h leg has reversed for both pairs; only the daily leg still
confirms.** The last two cycles (First Scan 15:13Z, Fresh Candle 16:03Z) both found a genuine
full dual-leg, dual-timeframe confirmation for these two pairs. This cycle's second completed
hourly bar (16:00-17:00Z) shows SPY ($694.65) and IWM ($258.73) have both bounced back into their
prior range — `current_below_prior_swing_low` is now **False** on 1h for both underlyings (was
True the last two cycles), and SPXU/TZA have correspondingly bounced back inside their own range
too (`current_above_prior_swing_high: False` on 1h for both). **The daily leg is unchanged and
still confirms** (SPY/IWM still `below_prior_low: True` on 1D; SPXU/TZA still `above_prior_high:
True` on 1D) — only the hourly execution-trigger leg has reverted. Item 7 (both legs required)
now fails for both pairs, a genuine weakening from the last two cycles' full clear, not a
technicality — logged honestly rather than silently carried forward as still-confirmed. All
other §22 names (TQQQ, SQQQ, SOXL, SOXS, SPXL, TNA, AMDG and SOXX/QQQ) show no qualifying
structure on either leg this cycle either (mostly flat/neutral on 1h after the broader market's
intraday bounce) — rejected with evidence, structural absence.

**2026-12-15T15:13Z (First Scan of Day) — SPXU/SPY and TZA/IWM BOTH confirm the full correctly-signed
dual-leg, dual-timeframe structure §22 item 2 requires; neither promoted — item 2 (RS/catalyst) is
the blocker for both, same universal-broad-decline pattern as 2026-12-14.** Fresh daily+hourly bars
(TradingView EXHAUSTED for 2026-12-15, Robinhood-native fallback):
- **SPXU/SPY**: SPY confirms a bearish breakdown on BOTH 1h (`current_below_prior_swing_low: True`)
  and 1D (same, True) — underlying bearish thesis structurally confirmed on both timeframes, not
  just intraday noise. SPXU itself confirms a bullish breakout on BOTH 1h and 1D
  (`current_above_prior_swing_high: True` both) — the correctly-signed entry structure on the
  traded inverse ETF's own chart. **Item 2 checked specifically**: SPY is itself the broad-market
  benchmark, so no differentiating RS comparison exists for it the way one exists for a sector ETF
  vs. SPY — and no catalyst tool was available this cycle (TradingView/news exhausted). This reads
  as a broad, undifferentiated market decline, not an idiosyncratic SPY-specific weakness event —
  the same honest, universal blocker already identified for this exact pattern on 2026-12-14.
- **TZA/IWM**: IWM confirms a bearish breakdown on both 1h and 1D. TZA confirms a bullish breakout
  on both 1h and 1D. **Item 2 checked with a real comparison this time** (IWM vs. SPY and vs. QQQ,
  1/3/5-session windows): IWM-SPY ranges -0.59pp to +0.22pp, IWM-QQQ ranges -1.96pp to +0.48pp —
  nowhere near this file's own ~4-5pp bar for a genuine specific driver across any window checked.
  Small-caps are not differentially weak vs. large-caps right now; this is the same broad decline,
  not a small-cap-specific story.
- **SQQQ/QQQ and SOXS/SOXX**: both pairs confirm the correctly-signed structure on 1h ONLY — the
  daily leg has not confirmed for either underlying (QQQ/SOXX) or either inverse ETF (SQQQ/SOXS) —
  item 7 needs both legs, not a 1h-only read. Rejected with evidence (item 7), not queued — this is
  a structural absence on the daily leg, not a single-item gap (item 2 would also need checking and
  was not reached, given item 7 already fails outright).
Neither SPXU/TZA pair is added as an individual near-miss row — same principle as 2026-12-14's
combined finding: this would imply independently differentiated near-misses when the actual
situation is one shared, undifferentiated blocker (item 2) across a broad market decline. Logged
here as a single combined finding instead. Flagged as the top-priority check for the next eligible
cycle: if a real catalyst (a scheduled macro print, a rate scare, a credit event) surfaces, either
pair could clear on that basis alone, since items 1/3/4/7 are already fully in place for both.

~~TNA~~ — **REMOVED 2026-12-03T16:03:52Z (Fresh Candle) — INVALIDATED, the fresh-high basis itself
is gone.** Today's first completed hourly bar: IWM closed $275.67 (high $276.40), BELOW 12/2's own
close ($276.97) and high ($277.78) — a flat/slightly-down open, not a continuation to a fresh
high. TNA closed $53.81 (high $54.215), also below 12/2's close ($54.54) and high ($55.03). The
specific evidence that qualified this near-miss (fresh sequential highs on both legs, blocked only
on volume) no longer holds — there is no fresh high to even check volume on this morning. Removed
as invalidated rather than left queued on a technicality.

~~SOXL/SOXX~~ — **REMOVED 2026-12-03T17:03:20Z (Fresh Candle) — CLEARED into a real live trade.**
Second completed hourly bar confirmed the continuation (SOXL close $47.75, high $48.67; SOXX close
$147.46, high $148.45 — both fresh highs beyond bar1's already-broken level). §13.H volume baseline
computed from 12/2's final 3 hours (avg 8.55M) — bar1 19.9M (2.33x), bar2 21.2M (2.48x), both
confirming. R:R at fill ≈2.20:1. Bought 14 shares @ avg fill $47.8183 ($669.46 total — sized by
the §22 15%-of-equity per-position cap, not the 1% risk budget). Protective GTC stop_market placed
and confirmed resting at $46.70. See trades_log.md's 2026-12-03T17:03:20Z entry for the full Trade
Card.

**TZA/IWM — carried forward 2026-12-14T17:03:20Z (Fresh Candle), genuine single-item near-miss on
the Bearish Mirror Gate's item 2, not advanced.** This cycle's fresh Robinhood-native recompute
(TradingView still EXHAUSTED) shows IWM has confirmed a real daily+hourly breakdown
(`current_below_prior_swing_low: True` on both timeframes, close $262.68→$262.44 live vs. the
broken 4h/1h swing low ~$263.13; daily Trend/State also bearish, EMA9 $269.45<EMA20 $271.35) and
TZA has independently confirmed a bullish daily+hourly breakout on its own chart
(`current_above_prior_swing_high: True` on both, close $54.50→live ask $54.66 vs. the broken
level $54.18) — the correctly-signed dual-leg structure §22 item 2 requires for an inverse-ETF
entry, and a genuine change from last cycle's (16:03:20Z) rejection, which found both legs still
chopping/pulling back. **The one unresolved item is item 2's catalyst/RS driver**: a quick
3-session peak-to-current RS check (IWM -3.37% vs. SPY -2.69% over the same window, a modest
-0.69pp gap) falls well under this file's own standing ~4-5pp bar for a genuine specific driver,
and no catalyst check was possible this cycle (TradingView/`get_news` also exhausted). Computed
the full hypothetical sizing to characterize this near-miss properly: entry (live ask) $54.66,
stop $54.18 (the broken level TZA needs to hold above), 1.5×ATR(1h)=$1.255 target → $55.915,
**R:R ≈2.615:1** — clears the §22 1.3:1 floor with real room; stop-distance $0.48 (0.88% of
entry) is comfortably under the 8% ceiling. Not promoted to a Trade Card this cycle — item 2 is a
real, unmet gate requirement, not a formality. Flagged as the top-priority §22 candidate for the
next eligible cycle, specifically to re-run the RS/catalyst check once a data source becomes
available again. **Reassessed 2026-12-14T18:03:30Z (Fresh Candle) — IWM/TZA both extended further
(IWM close $261.81, TZA close/ask $55.17), item 7 still clears on both legs, item 2 still
unresolved** — folded into the broader finding immediately below rather than repeated here.

**ALL FOUR §22 inverse-ETF pairs (SQQQ, SOXS, SPXU, TZA) confirmed full dual-leg item 7 this
cycle (2026-12-14T18:03:30Z, Fresh Candle) — a genuine, broad market-wide risk-off move, not an
idiosyncratic single-name setup. None promoted; item 2 is the universal, honest blocker for all
four.** Fresh hourly bars (today's 15:00/16:00/17:00 UTC bars, Robinhood-native, TradingView
still EXHAUSTED) show every underlying has now broken its recent hourly swing low **and** every
inverse ETF has independently broken its own recent hourly swing high, the exact correctly-signed
dual-leg structure §22 item 2 requires:
- **SQQQ/QQQ**: QQQ close $636.04 < prior swing low $638.456 (`current_below_prior_swing_low:
  True`); SQQQ close $48.46 > prior swing high $47.92 (`current_above_prior_swing_high: True`).
- **SOXS/SOXX**: SOXX close $131.25 < prior swing low $132.16; SOXS close $51.46 > prior swing
  high $50.50.
- **SPXU/SPY**: SPY close $700.5664 < prior swing low $702.435; SPXU close $43.665 > prior swing
  high $43.2701.
- **TZA/IWM**: see the entry above — IWM close $261.81 < prior swing low $262.51; TZA close
  $55.04 > prior swing high $54.59.
Computed full hypothetical sizing for all four at fresh live quotes, to characterize this finding
properly — every one clears comfortably: SQQQ (entry $48.51, stop $47.92, R:R≈2.826:1), SOXS
(entry $51.64, stop $50.50, R:R≈2.929:1), SPXU (entry $43.67, stop $43.2701, R:R≈2.431:1), TZA
(entry $55.17, stop $54.59, R:R≈2.207:1) — all `validate_stop_distance` checks pass cleanly, no
ceiling breach, no tight-stop flag on any of the four. **Item 2 checked specifically for a
differentiating edge, not just "the market is down" (which would trivially apply to all four
identically and prove nothing):** today's 3-hour decline is SOXX -3.08% vs. QQQ -1.70%/SPY
-1.24%/IWM -1.13% — SOXX is falling meaningfully faster than the other three, but even that
gap (roughly 1.3-1.95pp) is well under this file's ~4-5pp bar for a genuine specific driver, and
over the longer 5-day peak-to-current window the gap narrows further (SOXX -3.17% vs. QQQ
-2.70%, only -0.47pp). No catalyst check was possible for any of the four (TradingView/news still
exhausted). **Read plainly: this looks like a genuine, broad beta-driven market decline, not a
sector- or name-specific weakness event** — which is itself useful, honest information, not
merely an unresolved gate. None of the four is queued as an individual near-miss row (that would
imply four independent, differentiated near-misses when the actual situation is one shared,
undifferentiated blocker) — logged here as a single combined finding instead, flagged as the
top-priority check for the next cycle: if a real catalyst (a Fed/macro headline, a rate scare,
etc.) surfaces once TradingView/news recovers, any of the four could clear on that basis alone,
since items 1/3/4/7 are already in place for all of them.

**AMDG — carried forward 2026-12-03T17:03:20Z (Fresh Candle), still a watch item, not advanced.**
Continuation holds (live $68.65-68.80, +14%+), but AMDG trades only ~2,000-5,000 shares/hour —
real liquidity risk at any meaningful size, and the §22 15%-of-equity cap would still require a
position larger than this name's thin book comfortably absorbs without material slippage.
Deliberately not sized into a trade this cycle for that reason, not a gate failure. Re-assess next
cycle; if liquidity remains this thin, treat as structurally unsuitable for this instrument rather
than keep re-flagging indefinitely.

**TNA, SPXL, SPXU, TZA — REMOVED 2026-11-06T20:03:47Z, invalidated (not merely reassessed).** The
persistent "insufficient bars (0)" tool failure these four carried for 3 consecutive cycles is
now resolved (corrected AMEX exchange prefixes persisted to `watchlist.md` this session) — this
cycle's `analyze_structure_batch` call succeeded for all 9 §22 names with no tool failure. The
real result: the setups that produced their queued R:R figures (TNA 1D 1.9:1, SPXL 1D 1.9:1,
SPXU 60m 2.38:1, TZA 60m 2.4:1, each from the stale 2026-11-04T19:04Z data) **no longer exist** —
all four now show `setup: null` on both 1D and 60m (deeper, overextended pullbacks, 80–150%
depth). This is a structural invalidation per this file's own rule (a different, more
fundamental item now fails), not a continuing near-miss — removed rather than left queued.

| Symbol | Instrument | Failed item (exact) | Other items' status | Data timestamp used | Added | Cycles checked |
|---|---|---|---|---|---|---|
| ~~TQQQ~~ | **REMOVED 2026-12-01T15:04:11Z (First Scan of Day) — INVALIDATED, the daily leg's "ambiguous" status has resolved to a clear structural failure, not merely still-pending.** Fresh daily bars (via Robinhood `get_equity_historicals` + `tv_structure.py`, TradingView fully exhausted this cycle — see trades_log.md): EMA9 $49.40 < EMA20 $54.01 < EMA50 $63.08 — decisively bearish alignment, the opposite of what a leveraged-long bullish thesis needs. RSI14 41.46 (below 45, not improving). Last bar's volume 99.79M vs. a real 3-bar baseline of 133.5M = 0.75x — below average, no confirming surge either. Every §5B bullish role-group now fails or is unconfirmed, not just the daily-setup timing that made this a near-miss on 2026-11-30. Removed as invalidated. No order ever placed against this candidate. | — | — | — | — | — | — |
| ~~SPXL~~ | **REMOVED 2026-12-01T15:04:11Z (First Scan of Day) — INVALIDATED, same pattern as TQQQ.** EMA9 $234.12 < EMA20 $245.94 < EMA50 $264.46 — decisively bearish alignment. RSI14 39.75. MACD histogram -0.627 (negative). The daily leg's structural picture has clearly reversed from "ambiguous" to bearish since the last check. Removed as invalidated. No order ever placed against this candidate. | — | — | — | — | — | — |
| ~~AMDG~~ | **REMOVED 2026-11-13T16:48Z (Fresh Candle) — INVALIDATED, structural reversal, not merely still-failing stop-distance.** Today's §22 mandatory screen (Stage A): `MARating_1D: "Sell"`, `MARating_1h: "StrongSell"`, change **-19.57%** — AMDG/AMD cratering hard today, the opposite direction from the bullish structure this ticker needs for a leveraged-long entry. The near-miss blocker had always been a tight-but-closing stop-distance ceiling on an otherwise-clearing bullish setup; today that setup itself no longer exists. Removed as invalidated, not carried forward as a technicality. No order ever placed against this candidate. | — | — | — | — | — | — | — |
| ~~AMDG-OLD~~ | §22 leveraged-long | **Reassessed 2026-11-12T16:04Z (Fresh Candle), full `tv_structure.py` on real Stage-B OHLCV — a GENUINE REVERSAL from every prior check: cleared items 1-3/5-7 in full, failed only on the stop-distance ceiling, and only because of how far price ran during the evaluation itself.** Real, dated, same-day catalyst confirmed (`get_news(AMD)`: "AMD Shares Jump on Stunning Upgrade Amid Nvidia Turmoil," GuruFocus, and a Barron's AI-trade-rotation piece, both published today) — item 2 clears cleanly for the first time this ticker has been queued. Daily: last completed bar (11/11) closed $94.87, `current_above_prior_swing_high: true` (broke above the prior $90.05 high) — Location confirmed. 1h: EMA9/20 = 93.59/87.69 (bullish alignment) — Trend/State confirmed. RSI14(1h) 62.7, improving — Momentum confirmed. Breakout-bar volume 5,362 vs. a real 3-bar baseline of 309 = **17.4x** — Volume confirmed emphatically. At the entry price used for the gate check ($97.61), stop (1h swing low $94.80) sat at 2.88% of entry — well inside the 8% ceiling — and R:R on the §13.F ATR target ($117.95) came to **7.24:1**, far above the 1.3:1 floor. **Resolved to NO_TRADE anyway**: by the time sizing/tradability were checked moments later, the live price had already run to $106.68 (the stock moved ~9% intraday during this cycle's own evaluation) — recomputing `validate_stop_distance()` at that price against the same real structural stop ($94.80) put the distance at **11.14% of entry, now exceeding the 8% ceiling**. Per §22 item 4's own text, this is a hard reject — never widen the debit/ceiling, never chase with a tighter artificial stop that isn't independently structurally justified. This is the first time this ticker's blocker has been a single item (and only because of intra-cycle price movement, not a structural flaw) rather than two independent, structural failures — logged as a genuine near-miss, not the same persistent double-failure as every prior check. **Addendum, 2026-11-12 later same day (see CLAUDE.md §12 change log, "AMDG/NBIS repair"):** diagnosed as a stale-anchor-price bug, not real-time price outrunning a careful check — the $97.61 figure was the last-completed-hourly-bar close (correct for the structure/confirmation checks), reused as "current price" for the stop-distance/R:R math even though a fresher live quote (~$106.5, from the §22 Stage-A batch pulled *before* the completed-bar OHLCV) was already in hand. Fixed via `dev_scanner.tv_structure.finalize_candidate()` (atomic fresh-price stop-distance/R:R/sizing, tested 85/85) and a matching update to the Fresh Candle trigger's prompt; not yet applied to the First Scan or Crypto 24/7 triggers (flagged as the remaining gap). This entry is left as originally written; this addendum does not retroactively change it. **Reassessed again 2026-11-12T17:04Z (Fresh Candle), first real use of the now-fixed `finalize_candidate()` pipeline on this ticker.** One further completed 1h bar exists (t=1794497400: open $96.50, high $106.98, low $96.50, close $106.52, volume 10,292 vs. a 3-bar baseline of 2,054 = 5.01x, confirming Volume again) — `swing_points()` on the full 60-bar set confirms the structural stop is unchanged at $94.80 (still the deeper, governing swing low) and the swing high extended to $106.98 (`current_above_prior_swing_high: true` holds). ATR14(1h) recomputed at $4.00; 1h EMA9/20 = 96.17/89.48 (bullish, Trend/State still confirmed); RSI14(1h) 79.0 (very extended, but §13.F's RSI-exhaustion veto was removed 2026-10-29 — not a block). Pulled one fresh quote ($104.3937, last trade) and called `finalize_candidate()` once, atomically: **still NO_TRADE, `stop_distance_exceeds_ceiling`** — distance $9.59 = **9.19% of entry**, vs. the 8% ceiling (ceiling $8.35) — improved from 11.14% (at the $106.68 price checked last cycle) as price has pulled back from its intrabar high, but still over. No order placed. This is now a real, atomic single-call result (not a two-pass sequence) and still lands on the identical conclusion: everything but the stop-distance ceiling clears, and the ceiling itself is closer to passing than last cycle but not there yet. **Reassessed again 2026-11-12T18:04Z (Fresh Candle).** One further completed 1h bar (t=1794501000: O107.21/H107.25/L103.53/C103.53, a pullback off the 108.8 intrabar high) — `swing_points()` unchanged: stop still $94.80, swing high now $108.8. ATR14 $4.08. Fresh quote $104.62 → `finalize_candidate()`: **still NO_TRADE, `stop_distance_exceeds_ceiling`** — 9.39% vs. 8% (essentially flat vs. last cycle's 9.19%, chopping in the same 9-11% band as price oscillates $103-108). No order placed. **Reassessed again 2026-11-12T19:04Z (Fresh Candle) — closest yet to clearing.** Next completed 1h bar (t=1794504600) closed $104.84 (a bounce off the $102.60 intrabar low). `swing_points()` unchanged, stop still $94.80. Fresh quote $103.275 → distance $8.475 = **8.21% of entry** vs. the 8% ceiling ($8.262) — still `stop_distance_exceeds_ceiling`, but now the closest of any check yet (was 11.14% → 9.19% → 9.39% → **8.21%** as price has pulled back from its $108.80 high toward the stop). No order placed; still correctly rejected per the hard ceiling. | Item 4 — stop-distance ceiling only (8.21% vs. 8% this cycle — closest yet; has ranged 8.21-11.14% across the last four checks), purely a function of where price sits right now; every other item cleared | 2026-11-12T19:04Z (Fresh Candle, live-authority), via `dev_scanner.tv_structure.finalize_candidate()`, last completed 1h bar t=1794504600; fresh quote $103.275 | 2026-11-05 | 13 |
| ~~TNA~~ | **REMOVED 2026-11-13T16:48Z (Fresh Candle) — INVALIDATED, structural reversal.** Today's §22 mandatory screen (Stage A): `MARating_1D: "StrongSell"`, `MARating_1h: "StrongSell"`, change **-2.18%** — small-caps falling broadly today (IWM also StrongSell, -0.70%), the opposite direction from the bullish structure TNA needs. The prior blocker (R:R 0.33:1, stop-distance 12.8%) was itself already a double structural failure, not a close near-miss; today's outright reversal removes any remaining ambiguity. Removed as invalidated. No order ever placed. | — | — | — | — | — | — | — |
| ~~TNA-OLD~~ | §22 leveraged-long | **Refreshed 2026-11-11T18:03Z (Fresh Candle, first live-authority cycle) — still NO_TRADE; item 4 (R:R) and the 8% stop-distance ceiling both still fail despite today's continued rally (+2.8%).** Daily last completed bar unchanged (t=1794321000, close 57.69 — today's forming daily bar at $59.34 correctly dropped). 1H last completed (t=1794414600, close 59.40). Real 5-day `swing_points()`: unchanged prior swing high 61.90 / prior swing low 51.775 (the 2026-11-05 crash levels). `risk_reward()` at the current price: **0.33:1**, still far short of 1.3:1. `validate_stop_distance()`: real stop distance now **12.8% of entry — still over the 8% ceiling**. No order placed — this is a real, live-authority NO_TRADE on the actual math. | Item 4 (R:R, 0.33:1) AND the §22 8% stop-distance ceiling (12.8% actual) both still fail | 2026-11-11T18:03Z (Fresh Candle, live-authority), via `tv_structure.py`, last completed daily bar t=1794321000 / 1h bar t=1794414600 | 2026-11-11 | 6 |
| ~~SQQQ~~ | **Removed 2026-11-16T16:03Z (Fresh Candle) — CLEARED into a real live trade.** The item-7 blocker logged at 15:04Z (First Scan) resolved the moment the first hourly bar of the session (14:30-15:30 UTC) actually completed: fresh OHLCV confirmed a completed-bar close at $44.72, above the $43.56 swing high, on 3.55x §13.H baseline volume. Underlying (QQQ) bearish thesis re-verified unchanged. Bought 18 shares @ avg fill $44.8071, protective GTC stop_market placed and confirmed resting at $43.90, R:R 1.664:1 at fill. See `trades_log.md`'s 2026-11-16T16:03:23Z entry for the full real-fill Trade Card. | — | — | — | — | — | — | — |
| ~~SOXS~~ | **Removed 2026-11-16T16:03Z (Fresh Candle) — CLEARED into a real live trade.** The item-7 blocker logged at 15:04Z (First Scan) resolved the moment the first hourly bar of the session (14:30-15:30 UTC) actually completed: fresh OHLCV confirmed a completed-bar close at $56.80, above the $55.36 swing high, on 5.79x §13.H baseline volume. Underlying (SOXX) bearish thesis re-verified unchanged. Bought 14 shares @ avg fill $57.7599, protective GTC stop_market placed and confirmed resting at $55.65, R:R 2.043:1 at fill. See `trades_log.md`'s 2026-11-16T16:03:23Z entry for the full real-fill Trade Card. | — | — | — | — | — | — | — |
| ~~SPXU~~ | **REMOVED 2026-11-19T20:03:17Z (Fresh Candle) — INVALIDATED, a different/additional structural item now fails, not merely still-failing R:R.** Structural stop unchanged at today's first-hour low $38.24. Fresh ask $41.68 → risk $3.44 = **8.25% of entry, now EXCEEDS the 8% stop-distance ceiling** (was 7.37% at 19:03:26Z) — a new, additional failure on top of the already-failing R:R, which also deteriorated further (fresh 3-bar ATR(1h) proxy $0.927 → 1.5x target $43.07, reward $1.39 → R:R ≈0.40:1, worse than 19:03:26Z's 0.57:1). Two independent items now fail simultaneously. Removed as invalidated rather than carried forward as a technicality, same principle as AMDG-OLD/TNA-OLD above. No order ever placed against this candidate. | — | — | — | — | — | — |
| ~~TZA~~ | **REMOVED 2026-11-23T15:04:06Z (First Scan) — INVALIDATED, decisive reversal.** A massive broad-market rally today (SPY +4.6%, QQQ +6.77%, IWM +2.88% vs. Friday's close, per Stage-A batch) confirms IWM strength, not weakness, for a 6th consecutive check — item 2's relative-weakness driver is now decisively dead, not merely still-unresolved. Removed as invalidated. No order ever placed. | — | — | — | — | — | — |
| ~~SQQQ~~ | **REMOVED 2026-11-23T15:04:06Z (First Scan) — INVALIDATED, structural reversal after fully clearing Friday.** Friday's close (2026-11-20T20:03:22Z) had this ticker fully clearing every §22/Bearish-Mirror-Gate item, blocked only by the market-shock breaker. Today's huge rally (QQQ +6.77% vs. Friday's close, per Stage-A batch) completely reverses the underlying bearish thesis — price has moved decisively against the level that was the stop basis. A genuine structural invalidation, not a stale repeat of Friday's evidence. Removed rather than carried forward. No order ever placed. | — | — | — | — | — | — |
| ~~SOXS~~ | **REMOVED 2026-11-23T15:04:06Z (First Scan) — INVALIDATED, decisive reversal.** SOXX up +12.7% today (Stage-A batch) — a massive bullish reversal in the underlying, decisively failing item 2 (bearish thesis) on top of the already-failing item 7 (volume) from Friday. Removed as invalidated. No order ever placed. | — | — | — | — | — | — |

**SPXU — rejected with evidence, 2026-11-23T15:04:06Z (First Scan), Stage A only.** SPY up +4.6%
today — item 2 (bearish thesis on SPY) fails decisively. Never formally queued as a near-miss, so
no removal entry needed; logged here for the record alongside TZA/SQQQ/SOXS above since all four
inverse names reversed together on the same broad rally.

**TQQQ, SOXL, SPXL, TNA, AMDG — NOT_EVALUATED this cycle (First Scan, 2026-11-23T15:04:06Z),
Stage A only.** All five show a genuine, large same-direction move today (TQQQ +18.6%, SOXL
+37.8%, SPXL +13.1%, TNA +8.4%, AMDG +12.1%), but 1h MA ratings read Sell/StrongSell across the
board (likely an overbought-extension read after such a large single-day move, not a rejection of
the underlying direction) — a real Stage-2 read is needed to know whether a genuine, structurally
valid entry exists today or whether this is simply too extended to enter. **Full Stage-2
evaluation deferred this cycle, not silently skipped**: two independent circuit breakers are
active (the cross-mode same-day 2-stop-out cooldown, which blocks every new entry across Mode
B/C/crypto for the rest of the UTC day regardless of what Stage-2 would find, and the market-shock
breaker, independently active this cycle on SPY/QQQ's own moves) — spending ~20 further
TradingView calls on a full Stage-B dive for five names that cannot trade today under either
breaker was judged a poor use of that budget. Flagged explicitly to the user in this cycle's chat
report as a resource-management choice, not a hidden gap. These five are not added to the queue
as near-misses (no gate evaluation was actually run) — they will get ordinary fresh coverage at
the next eligible Mode B/C cycle once a new UTC day begins and the 2-stop-out cooldown lifts.

**SPXU, TZA — same underlying-bearish-thesis-confirmed / inverse-ETF-bullish / item-7-unconfirmable
pattern as SQQQ/SOXS above, not separately deep-dived this cycle (Stage A only) to avoid spending
a second Stage-2 slot re-confirming an identical, already-established finding.** SPY (SPXU's
underlying) and IWM (TZA's underlying) both show Stage A StrongSell on both timeframes; SPXU and
TZA both show Stage A StrongBuy on both timeframes — directionally identical to SQQQ/SOXS. Not
added as separate near-miss rows; flagged here for the next cycle's screen to deep-dive properly
once a completed hourly bar exists.

**TQQQ, SQQQ, SOXL, SOXS, SPXL, SPXU, TZA — checked 2026-11-11T15:05Z (First Scan of Day), not near-misses, no entry.** Full mandatory 9-name §22 screen this cycle (Stage-1 snapshot, TRADING_VIEW_2): **SQQQ, SOXS, SPXU, TZA (the 4 inverse names) all fail at the gate's first step** — each one's required underlying is itself clearly bullish today, not bearish, so the Bearish Mirror Gate's underlying-thesis leg fails outright regardless of the inverse ETF's own chart: QQQ (SQQQ's underlying) Buy-rated 1h, MACD bullish cross, +1.68% today; SOXX (SOXS's underlying) 1h RSI 68.0 and +4.24% today despite a stale "StrongSell" 1D label; SPY (SPXU's underlying) Buy-rated 1h, MACD bullish cross, +0.81%; IWM (TZA's underlying) StrongBuy both 1D and 1h, +0.44%. **TQQQ, SOXL, SPXL (the 3 other leveraged-long names) show mixed consensus** (1D StrongSell/Sell vs. 1h Buy) with no clean same-direction alignment — structural absence on their own chart, not queued. (AMDG and TNA — see the table above, both reassessed/added this cycle with real near-miss evidence.)

**TQQQ, SQQQ — checked 2026-11-05T16:04:53Z (Fresh Candle cycle), not near-misses, no entry.**
TQQQ: mixed consensus (1D bullish weak but no setup/inactive pullback; 60m bearish moderate, no
setup) — no bullish-aligned structure either TF, structural absence, not queued. SQQQ: underlying
QQQ's own consensus is itself mixed (1D bullish weak, 60m bearish moderate) — the required
underlying-bearish-thesis leg (§22 item 2) is not established, so SQQQ fails at the gate's first
step regardless of SQQQ's own chart (which is also mixed: 60m bullish no setup, 1D bearish no
setup) — structural absence, not queued. SOXL, SOXS, SPXL, SPXU, TNA, TZA this cycle: see the
table above (TNA/SPXL/SPXU/TZA already queued, reassessment blocked by tool failure this cycle;
SOXL/SOXS not queued, same tool-failure block applies to them too — both retried once, same
"insufficient bars (0)" result both times).

**SOXL, SOXS — checked 2026-11-04T19:04Z (Fresh Candle 20:04:04Z), not near-misses, no entry.** SOXL: no setup on either TF (1D bullish moderate but pullback overextended/`setup: null`; 60m bearish weak, `setup: null`) — structural absence, not queued. SOXS: no setup on either TF either (60m bullish moderate but inactive pullback/`setup: null`; 1D bearish moderate/`setup: null`) — structural absence, not queued. TQQQ, SQQQ, AMDG: **not evaluated — tool failure**, `analyze_structure_batch` returned "insufficient bars (0)" for all three this cycle.

**Removed 2026-11-04T16:08Z — SQQQ, SOXS, reassessed and invalidated: their underlying bearish thesis no longer holds.** Fresh `analyze_structure_batch` data: **QQQ's 1D read is now bullish** (weak, pullback overextended) — not bearish, so SQQQ's required "bearish thesis on the underlying" (Bearish Mirror Gate) fails outright, a reversal from the 19:55:33Z note ("underlying bearish thesis holds"). Same for SOXS: **SOXX's 1D read is now bullish** (moderate) — SOXS's underlying bearish thesis also no longer holds. Neither ETF's own chart shows a qualifying bullish entry either (SQQQ: 60m `pullback_long` setup is null; 1D is bearish, wrong direction. SOXS: 60m bullish but setup null; 1D bearish, wrong direction). Both removed as invalidated, not near-misses — re-add if the underlying flips bearish again on a future cycle.

## Current queue — Crypto (§21)

**2026-12-31T16:37:42Z (Crypto 24/7 Scan) — queue now EMPTY: the remaining 4 pairs (BTC, ETH, SOL, LINK) all confirmed the same 1H structural swing-low break that removed XRP/AAVE/HBAR/AVAX last cycle — applying this file's own established precedent consistently, all 4 are removed this cycle as INVALIDATED, not carried forward as near-misses.** 4H cache was not fresh for any pair this cycle (all 8 required a fresh fetch, 8 Kraken network calls; 1H likewise required a fresh fetch for all 8, 8 more Kraken calls, 16 total, all `status: OK`, 0 cache hits either timeframe — unusual versus recent cycles' partial 4H cache hits, but not itself a data-quality concern). TradingView not attempted (`should_attempt_tradingview()` False — still EXHAUSTED for 2026-12-31, 5 attempts recorded, unchanged). **BTC**: 1H close $49,582.50 vs. prior 1H swing low $50,406.70 — **1.635% below, a genuine break** (`current_below_prior_swing_low: True`); RSI14(1H) 31.23. **ETH**: 1H close $1,608.04 vs. prior swing low $1,624.48 — **1.012% below, genuine break**; RSI14(1H) 32.63; RS vs. BTC 3/3 positive (+0.945/+0.776/+0.506pp) — strongest RS read on the allowlist this cycle, moot given the structural break. **SOL**: 1H close $59.81 vs. prior swing low $60.52 — **1.173% below, genuine break**, reversing its multi-cycle near-miss status entirely (last cycle's 1H gap was 2.023% to the upside swing high, now broken the opposite direction through the low); RSI14(1H) 41.15; RS vs. BTC 2/3 positive (+1.179/+0.739/-1.697pp), moot. **LINK**: 1H close $7.47115 vs. prior swing low $7.60471 — **1.756% below, genuine break** (confirms the prior cycle's own flag that LINK was closest to this outcome); RSI14(1H) 23.39; RS vs. BTC 0/3 (-0.503/-1.760/-1.625pp), also failing independently. Also notable, logged for context though moot either way (XRP/AAVE/HBAR/AVAX already off the queue): **HBAR's 4H leg also now shows `current_below_prior_swing_low: True`** (close $0.04357 vs. 4H prior swing low $0.04388, -0.71%) — the only pair breaking down on both timeframes simultaneously this cycle. RSI14(1H) readings across the full 8-pair allowlist this cycle: BTC 31.2, ETH 32.6, SOL 41.1, XRP 24.8, LINK 23.4, AAVE 15.7, HBAR 14.8, AVAX 21.0 — uniformly weak to oversold, consistent with a broad, order-wide decline rather than an isolated pair event. Coincides with continued equity softness (SPY $721.24 vs. 12/30 close $729.61, -1.147%; QQQ $659.37 vs. $669.63, -1.532%) — both cycle-over-cycle deltas versus the 16:03Z Fresh Candle reading (SPY -0.96%, QQQ -1.30%) are modest (-0.19pp/-0.23pp), so the SPY/QQQ 1.5%-intraday-shock circuit breaker is not triggered (that check is cycle-over-cycle, not cumulative-vs-yesterday's-close) — but the cumulative move itself is now the largest of the session. No order placed; 0 open crypto positions (confirmed via `get_crypto_positions`); Group CRYPTO cooldown not active (0 crypto stop-outs today, confirmed against today's full `trades_log.md` history). Item 2 catalyst sub-branch not attempted for any pair (TradingView unavailable) — moot regardless, since item 7 now fails (via confirmed structural break) for every one of the 8 allowlisted pairs. **The near-miss queue below is empty as of this cycle — no pair is currently queued.**

**BTC — REMOVED, INVALIDATED (confirmed 1H structural breakdown).** 1H close $49,582.50, `current_below_prior_swing_low: True` (prior 1H swing low $50,406.70) — 1.635% below, a genuine break, not a widened gap to the high. RSI14(1H) 31.23. RS N/A (BTC never compared to itself). Removed, not carried forward.

**ETH — REMOVED, INVALIDATED (confirmed 1H structural breakdown).** 1H close $1,608.04, `current_below_prior_swing_low: True` (prior 1H swing low $1,624.48) — 1.012% below, a genuine break. RSI14(1H) 32.63. RS vs. BTC 3/3 positive (+0.945/+0.776/+0.506pp) — strongest RS on the allowlist this cycle, moot given the structural break. Removed, not carried forward.

**SOL — REMOVED, INVALIDATED (confirmed 1H structural breakdown).** 1H close $59.81, `current_below_prior_swing_low: True` (prior 1H swing low $60.52) — 1.173% below, a genuine break — reverses the prior several cycles' near-clear-on-the-upside status entirely. RSI14(1H) 41.15. RS vs. BTC 2/3 positive (+1.179/+0.739/-1.697pp), moot. Removed, not carried forward.

**LINK — REMOVED, INVALIDATED (confirmed 1H structural breakdown).** 1H close $7.47115, `current_below_prior_swing_low: True` (prior 1H swing low $7.60471) — 1.756% below, a genuine break — confirms last cycle's own flag that LINK was closest to this outcome. RSI14(1H) 23.39. RS vs. BTC 0/3 (-0.503/-1.760/-1.625pp), also failing independently. Removed, not carried forward.

**2026-12-31T15:37:38Z (Crypto 24/7 Scan) — major shift: 4 of 8 pairs INVALIDATED this cycle on a confirmed 1H swing-low break, coinciding with a broader equity risk-off move (SPY -0.83%, QQQ -1.10% vs. yesterday's close as of this cycle).** 4H cache remained fresh for all 8 pairs (same completed 4H candle as the 08:37:41Z-14:37:39Z cycles, 0 network calls); 1H needed a fresh fetch for all 8 (8 Kraken network calls, all `status: OK`, 0 cache hits). TradingView was not attempted this cycle (`should_attempt_tradingview()` returned False — quota recorded EXHAUSTED for 2026-12-31, 5 attempts today, unchanged). **XRP, AAVE, HBAR, and AVAX all show `current_below_prior_swing_low: True` on the fresh 1H chart** — a genuine break below the swing low that had been anchoring each pair's bullish pullback-holding thesis, not merely a widened gap to the swing high. Per this file's own established precedent (see the 2026-12-08 entries below removing BTC/XRP on the identical `current_below_prior_swing_low: True` signal), this is treated as a structural invalidation, not a continuing near-miss — **all four removed from the queue this cycle.** The remaining four pairs (BTC, ETH, SOL, LINK) stay queued, still near-miss on item 7, with every 1H gap widening this cycle (a broad pullback, not isolated to one pair) — none show a swing-low break of their own. Item 2 (RS vs. BTC, 1H completed closes, this cycle's own fresh fetch, 6h/12h/24h): SOL 2/3 positive (+1.814/+0.692/-1.561pp, clears, weaker than last cycle's +3.348/+2.555), ETH 1/3 (+0.402/-0.332/-0.238pp, unchanged in kind), LINK 0/3 (-0.222/-1.815/-1.992pp, newly fully negative, down from 1/3), XRP 0/3 (-0.925/-1.783/-3.792pp, moot — invalidated on item 7 regardless), AAVE 0/3 (-0.758/-2.282/-2.734pp, sixth consecutive negative cycle, moot), HBAR 0/3 (-2.009/-3.138/-5.589pp, moot), AVAX 0/3 (-1.553/-2.252/-3.938pp, reverted from last cycle's 1/3, moot). Catalyst sub-branch not attempted for any pair (TradingView unavailable) — moot regardless since item 7 fails or the pair is invalidated for every one of the 8. No order placed this cycle; 0 open crypto positions; Group CRYPTO cooldown not active (checked, zero crypto stop-outs today).**

**XRP — REMOVED, INVALIDATED (confirmed 1H structural breakdown).** 4H: close $0.75838 vs. prior 4H swing high $0.77676 — 2.366% below (unchanged bar). 1H: close $0.75074, `current_below_prior_swing_low: True` (prior 1H swing low $0.75358) — a genuine break, not just a widened gap to the high ($0.76162, 1.428% below). RSI14(1H) 29.02 (down from recent cycles, confirming weakness, not oversold-bounce territory yet). RS vs. BTC 0/3 (-0.925/-1.783/-3.792pp) — also failing independently. Removed, not carried forward.

**AAVE — REMOVED, INVALIDATED (confirmed 1H structural breakdown).** 4H: close $96.62 vs. prior 4H swing high $100.15 — 3.525% below (unchanged bar, still widest on the allowlist). 1H: close $95.54, `current_below_prior_swing_low: True` (prior 1H swing low $95.90) — a genuine break. RSI14(1H) 16.28 — the single weakest read of the entire allowlist this cycle, deeply oversold, not a bullish signal. RS vs. BTC 0/3 (-0.758/-2.282/-2.734pp) — sixth consecutive cycle fully negative. Removed, not carried forward.

**HBAR — REMOVED, INVALIDATED (confirmed 1H structural breakdown).** 4H: close $0.0451 vs. prior 4H swing high $0.04697 — 3.981% below (unchanged bar, still worst on the allowlist). 1H: close $0.04445, `current_below_prior_swing_low: True` (prior 1H swing low $0.04485) — a genuine break. RSI14(1H) 24.50. RS vs. BTC 0/3 (-2.009/-3.138/-5.589pp) — consistently, increasingly negative. Removed, not carried forward.

**AVAX — REMOVED, INVALIDATED (confirmed 1H structural breakdown).** 4H: close $5.681 vs. prior 4H swing high $5.838 — 2.689% below (unchanged bar). 1H: close $5.593, `current_below_prior_swing_low: True` (prior 1H swing low $5.638) — a genuine break, reversing last cycle's tightening trend. RSI14(1H) 24.66. RS vs. BTC 0/3 (-1.553/-2.252/-3.938pp) — reverted from last cycle's 1/3 positive read. Removed, not carried forward.

**SOL — item 7 still fails (widened sharply); item 2 still clears (RS, 2/3).** 4H: close $61.32 (same bar, unchanged 49.3% pullback structure intact, higher low $60.25 not broken). 1H: close $61.49 vs. prior 1H swing high $62.76 — **2.023% below** (widened sharply from last cycle's 0.048% near-clear — the close near-miss fully reverted on this fresh 1H bar). `current_below_prior_swing_low: False` (61.49 > prior swing low $60.25 — structure not broken, just pulled back from the near-clear). RS vs. BTC: 6h +1.814pp, 12h +0.692pp, 24h -1.561pp — 2/3 positive, clears (weaker than last cycle's +3.348/+2.555 but still clears). Stays queued, both legs pending, failed item unchanged at 7.

**ETH — item 7 still fails (widened); RS holds 1-of-3.** 4H: close $1,640.06 (same bar, unchanged). 1H: close $1,632.58 vs. prior 1H swing high $1,642.31 — 0.593% below (widened from 0.424%). `current_below_prior_swing_low: False` (1,632.58 > prior swing low $1,626.19). RS vs. BTC: 6h +0.402pp, 12h -0.332pp, 24h -0.238pp — 1/3 positive, unchanged in kind. Stays queued, both legs pending.

**LINK — item 7 still fails (widened sharply); RS newly fails outright (was 1/3).** 4H: close $7.71249 (same bar, unchanged). 1H: close $7.65174 vs. prior 1H swing high $7.79265 — 1.808% below (widened sharply from 0.296%). `current_below_prior_swing_low: False` but close (7.65174 vs. prior swing low $7.64599 — only $0.00575 above it, the tightest margin on the allowlist this cycle short of an actual break). RS vs. BTC: 6h -0.222pp, 12h -1.815pp, 24h -1.992pp — 0/3, newly fully negative (down from 1/3 last cycle). Stays queued, both legs pending — flagged as the pair closest to its OWN structural invalidation next cycle if the 1H close drops another ~0.08%.

**BTC — item 7 still fails (widened).** 4H: close $51,002.40 (same bar, unchanged). 1H: close $50,678.00 vs. prior 1H swing high $51,099.00 — 0.824% below (widened from 0.691%). `current_below_prior_swing_low: False` (50,678.00 > prior swing low $50,631.20). RS N/A (BTC never compared to itself). Stays queued, both legs pending.

**2026-12-31T14:37:39Z (Crypto 24/7 Scan) — reassessment on genuinely fresh bars (4H cache still fresh for all 8 pairs, 0 network calls, same completed 4H candle as the 08:37:41Z-13:37:50Z cycles; 1H needed a fresh fetch for all 8, 8 Kraken network calls, all `status: OK`, 0 cache hits on the 1H side). SOL's 1H-leg breakout from last cycle is no longer new: the rolling 5-bar swing window has now absorbed that breakout bar's own high ($62.64) as the new prior-high target, and SOL's fresh close ($62.61) sits just **0.048% below it** — the tightest gap any pair/leg has shown all session, but technically still a fail (`current_above_prior_swing_high: False`). Item 7 therefore reverts to FAIL for SOL this cycle (regressed from last cycle's genuine clear) — both legs effectively pending again, though the 4H pullback structure itself (49.3% retrace into the same unchanged higher low, $60.25) is still intact. SOL's RS-vs-BTC strengthened further despite this: 6h **+3.348pp**, 12h **+2.555pp** — 2/3 positive, clearing the RS sub-branch more decisively than last cycle. No other pair's 1H leg broke through either: ETH 0.424% (tightened from 0.506%), LINK 0.296% (widened from 0.099%, the former tightest), AVAX 0.557% (tightened from 0.870%), AAVE 0.687% (unchanged-ish from 0.790%), XRP 0.972% (widened from 0.852%), BTC 0.691% (widened from 0.600%), HBAR 1.721% (widened sharply from 1.285%). 4H legs unchanged for every pair (same completed 4H candle as last cycle). RS-vs-BTC otherwise: ETH 1/3 (unchanged in kind), LINK 1/3 (unchanged), AVAX newly 1/3 (up from 0/3), AAVE 0/3 (fifth consecutive cycle fully negative), HBAR 0/3, XRP 0/3 — all consistently negative. Catalyst sub-branch not attempted for any pair (TradingView quota still EXHAUSTED for 2026-12-31, 5 attempts recorded today, including a Premarket Prep cycle's own failed attempt) — moot regardless since item 7 fails for every pair this cycle, SOL included. Item 1 (`get_currency_pairs`) returned an unrelated, unfiltered catalog page again this cycle (no symbol-specific filter available) — not independently re-verified, moot while item 7 fails everywhere. 1H RSI remains strongly bullish across the board (49.5-71.5 range) — no pair's action reads as a structural breakdown. Account-state note (not this file's concern, logged for context only): the account's one Mode B equity position (STM) was stopped out at today's market open — Group EQUITY, not Group CRYPTO, no effect on this queue or this trigger's own cooldown.**

**SOL — item 7 REVERTS TO FAIL (regressed from last cycle's clear); item 2 still clears (RS, now 2/3 and stronger); item 3 still clears (5-of-6 role-groups unchanged in kind).** 4H: close $61.32 (same bar as last cycle, unchanged) — confirmed pullback structure intact (49.3% retrace from impulse high $62.04 into higher low $60.25). 1H: fresh close $62.61 vs. the newly-rolled-forward prior 1H swing high $62.64 (which now includes last cycle's own breakout bar) — **0.048% below**, the closest any pair/leg has come to clearing all session, but a genuine fail on the mechanical test (`current_above_prior_swing_high: False`). RS vs. BTC: 6h +3.348pp, 12h +2.555pp, 24h -0.646pp — 2/3 positive, clears (stronger than last cycle's +2.272pp/+1.633pp). Item 4 not evaluated this cycle (item 7 is the controlling gate and fails). Stays queued, failed item changed back from 4 to 7, cycles_checked incremented — still the pair closest to a live entry, now by an even tighter margin on the 1H leg specifically.

**LINK — item 7 fails both legs; 1H gap widened back out from last cycle's near-clear.** 4H: close $7.71249 vs. prior 4H swing high $7.9375 — 2.835% below (unchanged bar). 1H: close $7.76923 vs. prior 1H swing high $7.79231 — **0.296% below** (widened from 0.099%). RS vs. BTC: 6h +0.779pp, 12h -0.764pp, 24h -1.185pp — 1/3 positive, fails. Stays queued, both legs pending.

**ETH — item 7 fails both legs; 1H gap tightened; RS holds 1-of-3.** 4H: close $1,640.06 vs. prior 4H high $1,657.78 — 1.069% below (unchanged bar). 1H: close $1,638.8 vs. prior 1H high $1,645.78 — 0.424% below (tightened from 0.506%). RS vs. BTC: 6h +0.320pp, 12h -0.231pp, 24h -0.589pp — 1/3 positive, unchanged in kind. Stays queued, both legs pending.

**BTC — item 7 fails both legs; 1H gap widened.** 4H: close $51,002.40 vs. prior 4H swing high $51,674.00 — 1.300% below (unchanged bar). 1H: close $50,892.50 vs. prior 1H swing high $51,246.80 — 0.691% below (widened from 0.600%). RS N/A (BTC never compared to itself). Stays queued, both legs pending.

**XRP — item 7 fails both legs; 1H gap widened.** 4H: close $0.75838 vs. prior 4H high $0.77676 — 2.366% below (unchanged bar). 1H: close $0.7593 vs. prior 1H high $0.76675 — 0.972% below (widened from 0.852%). RS vs. BTC: 6h -0.275pp, 12h -1.027pp, 24h -3.755pp — 0/3, fails. Stays queued, both legs pending.

**AAVE — item 7 fails both legs, still widest 4H gap on the allowlist; RS branch remains fully negative for a fifth consecutive cycle.** 4H: close $96.62 vs. prior 4H high $100.15 — 3.525% below (unchanged bar, still widest). 1H: close $96.84 vs. prior 1H high $97.51 — 0.687% below (roughly unchanged from 0.790%). RS vs. BTC: 6h -0.042pp, 12h -1.312pp, 24h -2.006pp — 0/3 positive, still fully negative. Stays queued, both legs pending, RS still failing.

**HBAR — item 7 fails both legs, still worst 4H gap on the allowlist; 1H gap widened sharply.** 4H: close $0.0451 vs. prior 4H high $0.04697 — 3.981% below (unchanged bar, still worst). 1H: close $0.04511 vs. prior 1H high $0.0459 — 1.721% below (widened sharply from 1.285%). RS vs. BTC: 6h -1.011pp, 12h -2.485pp, 24h -4.506pp — 0/3, fails, consistently negative. Stays queued, both legs pending.

**AVAX — item 7 fails both legs; 1H gap tightened; RS newly 1/3 positive.** 4H: close $5.681 vs. prior 4H high $5.838 — 2.689% below (unchanged bar). 1H: close $5.712 vs. prior 1H high $5.744 — 0.557% below (tightened from 0.870%). RS vs. BTC: 6h +0.258pp, 12h -0.881pp, 24h -2.863pp — 1/3 positive, newly clearing one lookback (was 0/3 last cycle) but still fails the sub-branch overall. Stays queued, both legs pending.

**2026-12-31T13:37:50Z (Crypto 24/7 Scan) — notable shift: SOL cleared item 7 for the first time this session, on a genuine 1H breakout (close $62.41, +5.21x §13.H volume baseline) above its prior confirmed 1H swing high, combined with a confirmed 4H pullback structure (49.3% retrace into a higher low). Item 2 also newly cleared for SOL — RS vs. BTC flipped to 2-of-3 positive (6h +2.272pp, 12h +1.633pp). SOL's queued failure reason changes from item 7 to item 4: evaluated at the real, fresh `get_crypto_quotes` ask ($63.19022, vs. mark $62.59577 — an unusually wide ~1.9% spread, Market Maker Routing), R:R came in at 0.826:1 at the tightest defensible stop (breakout-bar low $61.15) and 0.573:1 at the 4H-pullback-low stop ($60.25) — both far below the 1.5:1 floor; the pullback-low stop also independently exceeds the loosest 2.5x-ATR(4h) stop-distance ceiling. Even at the stale completed-bar close ($62.41) instead of the fresh ask, R:R would only reach 1.337:1 — still short of the floor, so this is a genuine R:R shortfall, not purely a stale-price/spread artifact (the live spread made it meaningfully worse, not solely responsible). Still queued, failed item changed 7→4, cycles_checked incremented — the closest any pair has come to a live entry all session. 4H cache held fresh for all 8 pairs (same completed 4H candle as the 08:37:41Z-12:37:32Z cycles, 0 network calls); 1H needed a fresh fetch for all 8 (8 Kraken network calls, all `status: OK`, 0 cache hits). The other 7 pairs' 4H legs are unchanged from last cycle (same bar); their 1H gaps all tightened on the fresh completed 1H candle (a broad short-term bounce) without breaking through — LINK came closest (1H gap 0.099%, the narrowest on the allowlist all session short of SOL's own actual clear) but did not break. RS-vs-BTC otherwise unchanged in kind: ETH 1/3 (12h +0.336pp), every other non-BTC/non-SOL pair 0/3 (AAVE still fully negative, fourth consecutive cycle). Catalyst sub-branch not attempted for any pair (TradingView quota still EXHAUSTED for 2026-12-31) — moot for the 7 pairs still failing item 7 regardless; moot for SOL too since item 4 is the actual decisive blocker there. 1H RSI remains strongly bullish for every pair (58.1-74.5 range) — no pair's dip read as a structural breakdown.**

**SOL — item 7 CLEARS; item 2 clears (RS); item 3 clears (5-of-6 role-groups: Trend/State, Location, Volume, Momentum, Relative strength). Rejected at item 4 (R:R).** 4H: close $61.32, confirmed pullback structure (49.3% retrace from impulse high $62.04 into higher low $60.25) — a genuine 4H setup via the pullback path. 1H: close $62.41 (high $62.64) breaks above the prior confirmed 1H swing high $61.38, on 5.21x §13.H baseline volume — a genuine 1H breakout/retest trigger via `swing_points()`. RS vs. BTC: 6h +2.272pp, 12h +1.633pp, 24h -1.183pp — 2/3 positive, clears. **Item 4 at the real, fresh ask ($63.19022, mark $62.59577, ~1.9% spread — Market Maker Routing):** stop A (breakout-bar low $61.15) → distance $2.0402 (3.23%), exceeds both 2.0x/2.5x ATR(1h)=$0.6729 ceilings ($1.3458/$1.6823) but clears both 2.0x/2.5x ATR(4h)=$1.123 ceilings ($2.2460/$2.8075); R:R to the default 1.5x-ATR(4h) target ($64.8747) = **0.826:1**. Stop B (4H pullback low $60.25) → distance $2.9402 (4.65%), **exceeds even the loosest 2.5x-ATR(4h) ceiling** ($2.8075); R:R = **0.573:1**. Both far below the 1.5:1 floor. Sanity check at the stale completed-1h-bar close ($62.41, stop A): R:R = 1.337:1 — still below floor, confirming this is a genuine shortfall, not purely a live-spread artifact. **Rejected with evidence — item 4.** Queued failure item changed from 7 to 4 this cycle — the closest any pair has come to clearing the full gate all session.

**LINK — item 7 fails both legs, but 1H gap is now the narrowest on the allowlist short of SOL's actual clear.** 4H: close $7.71249 vs. prior 4H swing high $7.93750 — 2.835% below (unchanged bar). 1H: close $7.78463 vs. prior 1H swing high $7.79230 — **0.099% below** (tightened sharply from 1.509%). RS vs. BTC: 6h +0.179pp, 12h -0.682pp, 24h -1.184pp — 1/3 positive, fails. Stays queued, both legs pending — flagged as the pair next-closest to clearing item 7.

**ETH — item 7 fails both legs; RS holds 1-of-3.** 4H: close $1,640.06 vs. prior 4H high $1,657.78 — 1.069% below (unchanged bar). 1H: close $1,637.45 vs. prior 1H high $1,645.78 — 0.506% below (tightened from 0.825%). RS vs. BTC: 6h -0.254pp, 12h +0.336pp, 24h -0.874pp — 1/3 positive, unchanged in kind. Stays queued, both legs pending.

**BTC — item 7 fails both legs.** 4H: close $51,002.40 vs. prior 4H swing high $51,674.00 — 1.300% below (unchanged bar). 1H: close $50,939.30 vs. prior 1H swing high $51,247.30 — 0.600% below (tightened from 0.720%). RS N/A (BTC never compared to itself). Stays queued, both legs pending.

**XRP — item 7 fails both legs.** 4H: close $0.75838 vs. prior 4H high $0.77676 — 2.366% below (unchanged bar). 1H: close $0.76022 vs. prior 1H high $0.76675 — 0.852% below (tightened from 1.318%). RS vs. BTC: 6h -0.620pp, 12h -0.792pp, 24h -4.016pp — 0/3, fails. Stays queued, both legs pending.

**AAVE — item 7 fails both legs, still widest 4H gap on the allowlist; RS branch remains fully negative for a fourth consecutive cycle.** 4H: close $96.62 vs. prior 4H high $100.15 — 3.525% below (unchanged bar, still widest). 1H: close $96.74 vs. prior 1H high $97.51 — 0.790% below (tightened from 2.008%). RS vs. BTC: 6h -1.001pp, 12h -2.255pp, 24h -1.131pp — 0/3 positive, still fully negative. Stays queued, both legs pending, RS still failing.

**HBAR — item 7 fails both legs, still worst 4H gap on the allowlist.** 4H: close $0.04510 vs. prior 4H high $0.04697 — 3.981% below (unchanged bar, still worst). 1H: close $0.04531 vs. prior 1H high $0.04590 — 1.285% below (tightened from 2.318%). RS vs. BTC: 6h -1.195pp, 12h -1.392pp, 24h -4.196pp — 0/3, fails, consistently negative. Stays queued, both legs pending.

**AVAX — item 7 fails both legs.** 4H: close $5.681 vs. prior 4H high $5.838 — 2.689% below (unchanged bar). 1H: close $5.694 vs. prior 1H high $5.744 — 0.870% below (tightened from 1.286%). RS vs. BTC: 6h -0.892pp, 12h -1.401pp, 24h -3.344pp — 0/3, fails, consistently negative. Stays queued, both legs pending.

**2026-12-31T12:37:32Z (Crypto 24/7 Scan) — reassessment on genuinely fresh bars. Both the 4H and 1H caches had gone stale this cycle (a new completed 4H candle rolled over for every pair on top of the already-expected new 1H candle) — all 16 pair/interval fetches went through Kraken, 0 cache hits, all `status: OK`. Item 7 still fails both legs for every pair. Net pattern: every pair's 4H gap widened (the new 4H candle put the recent local high back inside the 5-bar swing window, same mechanism as the 08:37:41Z cycle), while every pair's 1H gap tightened (a short-term bounce within the broader pullback). SOL stands out: its 1H gap narrowed to 0.163%, the closest any pair/leg has come to clearing this session, and its RS-vs-BTC flipped to 1-of-3 positive (6h +0.791pp, newly positive). ETH holds its 1-of-3 RS read (12h +0.751pp). Every other non-BTC pair (XRP, LINK, AAVE, HBAR, AVAX) remains 0-of-3. Catalyst sub-branch not attempted (TradingView quota still EXHAUSTED for 2026-12-31) — moot regardless since item 7 fails everywhere. 1H RSI remains strongly bullish for every pair (60.1-78.1 range) — no pair's dip is read as a structural breakdown. Stays queued, same reason, unchanged in kind.**

**BTC — item 7 fails both legs.** 4H: close $51,002.40 vs. prior 4H swing high $51,674.00 — 1.300% below (widened from 0.893%, new 4H bar). 1H: close $51,002.40 vs. prior 1H swing high $51,372.30 — 0.720% below (tightened from 1.100%). RS N/A (BTC never compared to itself). Stays queued, both legs pending.

**ETH — item 7 fails both legs; RS holds 1-of-3.** 4H: close $1,640.06 vs. prior 4H high $1,657.78 — 1.069% below (widened from 0.843%). 1H: close $1,640.06 vs. prior 1H high $1,653.71 — 0.825% below (tightened from 1.372%). RS vs. BTC: 6h -0.051pp, 12h +0.751pp, 24h -0.961pp — 1/3 positive, consistent with last cycle. Stays queued, both legs pending.

**SOL — item 7 fails both legs, but 1H gap is now the narrowest on the allowlist this session; RS flipped to 1-of-3 positive.** 4H: close $61.32 vs. prior 4H high $62.04 — 1.161% below (tightened from 1.757%). 1H: close $61.32 vs. prior 1H high $61.42 — **0.163% below** (tightened sharply from 1.189%). RS vs. BTC: 6h **+0.791pp** (newly positive, was -0.092pp), 12h -0.512pp, 24h -3.231pp — 1/3 positive, a genuine improvement. Stays queued, both legs pending — flagged as the pair closest to a potential clear if the 1H gap closes further next cycle.

**XRP — item 7 fails both legs.** 4H: close $0.75838 vs. prior 4H high $0.77676 — 2.366% below (widened from 1.361%). 1H: close $0.75838 vs. prior 1H high $0.76851 — 1.318% below (tightened from 2.018%). RS vs. BTC: 6h -0.518pp, 12h -1.835pp, 24h -4.509pp — 0/3, fails. Stays queued, both legs pending.

**LINK — item 7 fails both legs.** 4H: close $7.71249 vs. prior 4H high $7.93750 — 2.835% below (widened from 2.270%). 1H: close $7.71249 vs. prior 1H high $7.83067 — 1.509% below (tightened from 2.256%). RS vs. BTC: 6h -0.690pp, 12h -0.929pp, 24h -2.778pp — 0/3, fails, consistently negative. Stays queued, both legs pending.

**AAVE — item 7 fails both legs, still widest 4H gap on the allowlist; RS branch remains fully negative for a third consecutive cycle.** 4H: close $96.62 vs. prior 4H high $100.15 — 3.525% below (widened from 2.656%, still widest). 1H: close $96.62 vs. prior 1H high $98.60 — 2.008% below (roughly flat from 2.079%). RS vs. BTC: 6h -0.876pp, 12h -2.212pp, 24h -0.750pp — 0/3 positive, still fully negative. Stays queued, both legs pending, RS still failing.

**HBAR — item 7 fails both legs, still worst 4H gap on the allowlist.** 4H: close $0.04510 vs. prior 4H high $0.04697 — 3.981% below (widened from 2.363%, still worst). 1H: close $0.04510 vs. prior 1H high $0.04617 — 2.318% below (tightened from 2.873%). RS vs. BTC: 6h -1.092pp, 12h -2.208pp, 24h -4.489pp — 0/3, fails, consistently negative. Stays queued, both legs pending.

**AVAX — item 7 fails both legs.** 4H: close $5.681 vs. prior 4H high $5.838 — 2.689% below (widened from 1.799%). 1H: close $5.681 vs. prior 1H high $5.755 — 1.286% below (tightened from 1.978%). RS vs. BTC: 6h -0.524pp, 12h -0.962pp, 24h -3.624pp — 0/3, fails, consistently negative. Stays queued, both legs pending.

**2026-12-31T11:37:41Z (Crypto 24/7 Scan) — reassessment on genuinely fresh bars. 4H cache still fresh (0 network calls, same completed 4H candle as the 08:37:41Z-10:37:37Z cycles — gaps unchanged on that leg); 1H needed a fresh fetch for all 8 pairs (8 Kraken network calls, all `status: OK`, 0 cache hits on the 1H side). Item 7 still fails both legs for every pair, unchanged in kind from last cycle. 1H gaps mixed this cycle (some tightened, some widened, a choppy consolidation rather than a clean continuation): BTC -1.100% (roughly flat from -1.110%), ETH -1.372% (widened from -1.276%), SOL -1.189% (tightened from -1.368%), XRP -2.018% (widened sharply from -1.512%), LINK -2.256% (widened from -1.970%), AAVE -2.079% (tightened slightly from -2.140%), HBAR -2.873% (widened further from -2.284%, still worst), AVAX -1.978% (widened from -1.388%). RS-vs-BTC: ETH improved to a clearer 1-of-3 positive (12h +0.849pp, up from a marginal +0.059pp last cycle; 6h -0.023pp, 24h -0.888pp). Every other non-BTC pair (SOL, XRP, LINK, AAVE, HBAR, AVAX) remains 0-of-3, AAVE included (still negative across all three: -0.617pp/-0.598pp/-0.540pp). Catalyst sub-branch not attempted (TradingView quota still EXHAUSTED for 2026-12-31) — moot regardless since item 7 fails everywhere. 1H RSI remains strongly bullish for every pair (63.1-78.3 range) — no pair's dip is read as a structural breakdown. Stays queued, same reason, unchanged in kind.**

**BTC — item 7 fails both legs.** 4H: close $51,212.40 vs. prior 4H swing high $51,674.00 — 0.893% below (unchanged bar). 1H: close $50,832.90 vs. prior 1H swing high $51,398.30 — 1.100% below (roughly flat from 1.110%). RS N/A (BTC never compared to itself). Stays queued, both legs pending.

**ETH — item 7 fails both legs, 1H gap widened; RS branch improved to a clearer 1-of-3.** 4H: close $1,643.81 vs. prior 4H high $1,657.78 — 0.843% below (unchanged, same 4H bar). 1H: close $1,631.02 vs. prior 1H high $1,653.71 — 1.372% below (widened from 1.276%). RS vs. BTC: 6h -0.023pp, 12h +0.849pp, 24h -0.888pp — 1/3 positive, fails the sub-branch but less marginally than last cycle. Stays queued, both legs pending.

**SOL — item 7 fails both legs, 1H gap tightened.** 4H: close $60.95 vs. prior 4H high $62.04 — 1.757% below (unchanged). 1H: close $60.69 vs. prior 1H high $61.42 — 1.189% below (tightened from 1.368%). RS vs. BTC: 6h -0.092pp, 12h -0.992pp, 24h -3.710pp — 0/3, fails. Stays queued, both legs pending.

**XRP — item 7 fails both legs, 1H gap widened sharply.** 4H: close $0.76619 vs. prior 4H high $0.77676 — 1.361% below (unchanged). 1H: close $0.75402 vs. prior 1H high $0.76955 — 2.018% below (widened from 1.512%). RS vs. BTC: 6h -1.084pp, 12h -2.343pp, 24h -4.610pp — 0/3, fails. Stays queued, both legs pending.

**LINK — item 7 fails both legs, 1H gap widened.** 4H: close $7.75729 vs. prior 4H high $7.93750 — 2.270% below (unchanged). 1H: close $7.65402 vs. prior 1H high $7.83067 — 2.256% below (widened from 1.970%). RS vs. BTC: 6h -1.419pp, 12h -0.764pp, 24h -2.902pp — 0/3, fails, consistently negative. Stays queued, both legs pending.

**AAVE — item 7 fails both legs, 1H gap tightened slightly, still widest 4H gap; RS branch remains fully negative.** 4H: close $97.49 vs. prior 4H high $100.15 — 2.656% below (unchanged, still widest 4H gap on the allowlist). 1H: close $96.55 vs. prior 1H high $98.60 — 2.079% below (tightened slightly from 2.140%). RS vs. BTC: 6h -0.617pp, 12h -0.598pp, 24h -0.540pp — 0/3 positive, still fully negative (now two consecutive cycles failing the RS branch outright after several cycles clearing it). Stays queued, both legs pending, RS still failing.

**HBAR — item 7 fails both legs, 1H gap widened further, still worst on allowlist.** 4H: close $0.04586 vs. prior 4H high $0.04697 — 2.363% below (unchanged, still worst 4H gap on the allowlist). 1H: close $0.04497 vs. prior 1H high $0.04630 — 2.873% below (widened from 2.284%). RS vs. BTC: 6h -1.864pp, 12h -2.028pp, 24h -4.235pp — 0/3, fails, consistently negative. Stays queued, both legs pending.

**AVAX — item 7 fails both legs, 1H gap widened.** 4H: close $5.733 vs. prior 4H high $5.838 — 1.799% below (unchanged). 1H: close $5.649 vs. prior 1H high $5.763 — 1.978% below (widened from 1.388%). RS vs. BTC: 6h -1.092pp, 12h -1.369pp, 24h -3.710pp — 0/3, fails, consistently negative. Stays queued, both legs pending.

**2026-12-31T10:37:37Z (Crypto 24/7 Scan) — reassessment on genuinely fresh bars. 4H cache still fresh (0 network calls, same completed 4H candle as the 08:37:41Z/09:37:42Z cycles — gaps essentially unchanged on that leg, sub-0.01pp rounding only); 1H needed a fresh fetch for all 8 pairs (8 Kraken network calls, all `status: OK`, 0 cache hits on the 1H side). Item 7 still fails both legs for every pair, unchanged in kind from last cycle — 1H gaps widened further across the board (a continuation of the pullback, not a reversal): BTC -1.110% (from -0.901%), ETH -1.276% (from -1.182%), SOL -1.368% (from -1.219%), XRP -1.512% (from -1.149%), LINK -1.970% (from -1.878%), AAVE -2.140% (from -1.891%), HBAR -2.284% (from -1.776%), AVAX -1.388% (from -0.928%). RS-vs-BTC: ETH ticked back to 1-of-3 positive (12h +0.059pp, barely; 6h -0.168pp, 24h -0.704pp) after reading 0-of-3 last cycle — a marginal, inside-rounding flip, not treated as newly clearing the sub-branch given item 7 fails regardless. Every other non-BTC pair (SOL, XRP, LINK, AAVE, HBAR, AVAX) remains 0-of-3, AAVE included (still negative across all three: -1.101pp/-0.875pp/-0.661pp). Catalyst sub-branch not attempted (TradingView quota still EXHAUSTED for 2026-12-31) — moot regardless since item 7 fails everywhere. 1H RSI remains strongly bullish for every pair (61.7-78.3 range) — no pair's dip is read as a structural breakdown. Stays queued, same reason, unchanged in kind, gaps widened further.**

**2026-12-31T09:37:42Z (Crypto 24/7 Scan) — reassessment on genuinely fresh bars. 4H cache still fresh (0 network calls, same completed 4H candle as the 08:37:41Z cycle — gaps unchanged on that leg); 1H needed a fresh fetch for all 8 pairs (8 Kraken network calls, all `status: OK`, 0 cache hits on the 1H side). Item 7 still fails both legs for every pair, unchanged in kind from last cycle. RS-vs-BTC deteriorated further: AAVE's last remaining positive lookback (24h, +0.726pp last cycle) flipped negative — every one of the 7 non-BTC pairs now reads 0-of-3 positive, the first cycle this session with zero pairs clearing the RS sub-branch. Four pairs (ETH, SOL, LINK, AAVE) show their 1H close sitting fractionally below the prior 5-bar 1H swing low — not treated as a structural breakdown/invalidation, since 1H RSI remains strongly bullish for all four (71-80 range, not the deeply-oversold 16-24 range that has previously warranted reclassifying a near-miss as "invalidated" in this log) — read as a shallow consolidation dip within an intact uptrend, logged as a worsened near-miss, same category as before.**

**BTC — item 7 fails both legs, 1H gap widened.** 4H: close $51,212.40 vs. prior 4H swing high $51,674.00 — 0.901% below (same bar as last cycle, unchanged). 1H: close $50,939.30 vs. prior 1H swing high $51,398.30 — 0.901% below (widened from 0.363% — coincidentally the same value as the 4H gap this cycle, not a data error). RS N/A (BTC never compared to itself). Stays queued, both legs pending.

**ETH — item 7 fails both legs, 1H gap widened; 1H close actually dipped below its prior swing low this cycle (RSI remains strongly bullish, not treated as invalidation).** 4H: close $1,643.81 vs. prior 4H high $1,657.78 — 0.850% below (unchanged, same 4H bar). 1H: close $1,634.39 vs. prior 1H high $1,653.71 — 1.182% below (widened from 0.602%); 1H close also sits fractionally below the prior 1H swing low ($1,636.68) — 1H RSI 79.6 (strongly overbought, not a bearish signal) and 4H MACD histogram still positive (+9.54), so read as a shallow dip, not a reversal. RS vs. BTC: 6h −0.735pp, 12h −0.681pp, 24h −0.825pp — 0/3, fails (still negative across the board). Stays queued, both legs pending.

**SOL — item 7 fails both legs, 1H gap widened; 1H close dipped below its prior swing low (RSI strongly bullish, not treated as invalidation).** 4H: close $60.95 vs. prior 4H high $62.04 — 1.788% below (unchanged). 1H: close $60.70 vs. prior 1H high $61.44 — 1.219% below (widened from 0.919%); 1H close also sits fractionally below the prior 1H swing low ($60.73) — 1H RSI 71.1 (overbought, bullish), read as a shallow dip. RS vs. BTC: 6h −1.107pp, 12h −2.287pp, 24h −4.377pp — 0/3, fails, consistently negative and widening. Stays queued, both legs pending.

**XRP — item 7 fails both legs, 1H gap widened.** 4H: close $0.76619 vs. prior 4H high $0.77676 — 1.380% below (unchanged). 1H: close $0.76169 vs. prior 1H high $0.77044 — 1.149% below (widened from 0.683%; no 1H swing-low breach this cycle). RS vs. BTC: 6h −0.871pp, 12h −2.692pp, 24h −3.844pp — 0/3, fails. Stays queued, both legs pending.

**LINK — item 7 fails both legs, 1H gap widened; 1H close dipped below its prior swing low (RSI strongly bullish, not treated as invalidation).** 4H: close $7.75729 vs. prior 4H high $7.93750 — 2.323% below (unchanged). 1H: close $7.70841 vs. prior 1H high $7.85320 — 1.878% below (widened from 1.344%); 1H close also sits fractionally below the prior 1H swing low ($7.72634) — 1H RSI 76.7 (overbought, bullish), read as a shallow dip. RS vs. BTC: 6h −1.604pp, 12h −1.027pp, 24h −2.035pp — 0/3, fails, consistently negative. Stays queued, both legs pending.

**AAVE — item 7 fails both legs, 1H gap widened; 1H close dipped below its prior swing low (RSI strongly bullish, not treated as invalidation); RS branch now fails fully for the first time this session.** 4H: close $97.49 vs. prior 4H high $100.15 — 2.728% below (unchanged, still widest 4H gap on the allowlist). 1H: close $96.77 vs. prior 1H high $98.60 — 1.891% below (widened from 1.139%); 1H close also sits fractionally below the prior 1H swing low ($96.89) — 1H RSI 72.6 (overbought, bullish), read as a shallow dip. RS vs. BTC: 6h −1.544pp, 12h −0.644pp, 24h −0.563pp — 0/3 positive (the 24h lookback, the last one still positive at +0.726pp last cycle, has now flipped to −0.563pp) — RS sub-branch fails outright for the first time this session, after clearing 2-of-3 for several consecutive cycles. Stays queued, both legs pending, RS now fully failing.

**HBAR — item 7 fails both legs, 1H gap widened.** 4H: close $0.04586 vs. prior 4H high $0.04697 — 2.420% below (unchanged, still worst 4H gap on the allowlist). 1H: close $0.0456 vs. prior 1H high $0.04641 — 1.776% below (widened from 1.199%). RS vs. BTC: 6h −1.159pp, 12h −1.893pp, 24h −3.048pp — 0/3, fails, consistently negative. Stays queued, both legs pending.

**AVAX — item 7 fails both legs, 1H gap widened.** 4H: close $5.733 vs. prior 4H high $5.838 — 1.832% below (unchanged). 1H: close $5.711 vs. prior 1H high $5.764 — 0.928% below (widened from 0.611%; no 1H swing-low breach this cycle). RS vs. BTC: 6h −0.715pp, 12h −1.503pp, 24h −2.645pp — 0/3, fails, consistently negative. Stays queued, both legs pending.

**2026-12-31T08:37:41Z (Crypto 24/7 Scan) — reassessment on genuinely fresh bars (0 cache hits, all 16 pair/interval fetches via Kraken fallback, TradingView daily quota still EXHAUSTED for 2026-12-31). Notable shift: item 7's 4H leg, which had cleared for every pair across the last four-plus cycles, now ALSO fails for every single pair — not just the 1H leg as before. The recent local high that previously sat just outside the trailing 5-bar swing-detection window is now inside it, so each pair must clear a tighter, more recent high than last cycle. RS-vs-BTC recomputed for all 7 non-BTC pairs regardless; AAVE's RS branch fails for the first time this session (1-of-3 positive, down from 2-of-3), the rest all 0-of-3. Catalyst sub-branch not attempted (quota exhausted) — moot regardless since item 7 fails everywhere.**

**BTC — item 7 now fails both legs (reversed from 1H-leg-only last cycle).** 4H leg now fails: close $51,212.40 vs. prior confirmed 4H swing high $51,674.00 — 0.901% below (previously cleared). 1H leg still fails: close $51,212.40 vs. prior confirmed 1H swing high $51,398.30 — 0.363% below (tightened from 1.460%, but the 4H leg reversal is the dominant change). RS N/A (BTC never compared to itself). Stays queued, reason worsened to both-legs-pending.

**ETH — item 7 now fails both legs (reversed from 1H-leg-only).** 4H leg now fails: close $1,643.81 vs. prior 4H high $1,657.78 — 0.850% below. 1H leg still fails: close $1,643.81 vs. prior 1H high $1,653.71 — 0.602% below (tightened from 1.013%). RS vs. BTC: −0.555pp (6h), −0.448pp (12h), −0.948pp (24h) — 0 of 3 positive, fails. Stays queued, both legs now pending.

**SOL — item 7 still fails both legs, gaps tightened.** 4H leg fails: close $60.95 vs. prior 4H high $62.04 — 1.788% below (improved from last cycle's clearing-then-failing pattern; this is the first cycle SOL's 4H leg has been independently tracked at this specific gap). 1H leg fails: close $60.95 vs. prior 1H high $61.51 — 0.919% below (tightened from 1.676%). RS vs. BTC: −0.798pp (6h), −2.165pp (12h), −3.837pp (24h) — consistently negative, moot. Stays queued.

**XRP — item 7 still fails both legs, gaps tightened.** 4H leg fails: close $0.76619 vs. prior 4H high $0.77676 — 1.380% below. 1H leg fails: close $0.76619 vs. prior 1H high $0.77142 — 0.683% below (tightened from 1.558%). RS vs. BTC: −0.757pp (6h), −2.939pp (12h), −4.060pp (24h) — consistently negative, moot. Stays queued.

**LINK — item 7 now fails both legs (reversed from 1H-leg-only).** 4H leg now fails: close $7.75729 vs. prior 4H high $7.93750 — 2.323% below. 1H leg still fails: close $7.75729 vs. prior 1H high $7.86152 — 1.344% below (tightened from 2.139%). RS vs. BTC: −1.547pp (6h), −0.654pp (12h), −1.848pp (24h) — 0 of 3 positive, fails (slipped further from last cycle's 1-of-3). Stays queued, both legs now pending.

**AAVE — item 7 now fails both legs (reversed from 1H-leg-only), still widest 1H gap.** 4H leg now fails: close $97.49 vs. prior 4H high $100.15 — 2.728% below. 1H leg still fails: close $97.49 vs. prior 1H high $98.60 — 1.139% below (tightened from 2.466%). RS vs. BTC: −1.278pp (6h), −0.143pp (12h), +0.726pp (24h) — 1 of 3 positive, now fails the RS sub-branch for the first time this session (down from 2-of-3 clearing every prior cycle). Stays queued, both legs now pending, RS branch newly failing.

**HBAR — item 7 still fails both legs.** 4H leg fails: close $0.04586 vs. prior 4H high $0.04697 — 2.420% below. 1H leg fails: close $0.04586 vs. prior 1H high $0.04641 — 1.199% below (tightened from 2.406%). RS vs. BTC: −1.491pp (6h), −2.674pp (12h), −2.980pp (24h) — consistently negative, moot. Stays queued.

**AVAX — item 7 now fails both legs (reversed from 1H-leg-only).** 4H leg now fails: close $5.733 vs. prior 4H high $5.838 — 1.832% below. 1H leg still fails: close $5.733 vs. prior 1H high $5.768 — 0.611% below (tightened from 1.627%). RS vs. BTC: −1.146pp (6h), −1.788pp (12h), −2.567pp (24h) — consistently negative, moot. Stays queued, both legs now pending.

**2026-12-31T07:37:38Z (Crypto 24/7 Scan) — reassessment on fresh completed bars, TradingView daily quota still EXHAUSTED for 2026-12-31 (`should_attempt_tradingview` returned False — no TradingView calls attempted this cycle either), full 8-pair coverage via the Kraken fallback: the 4H bars for all 8 pairs were still fresh in the shared cache (same completed 4H candle as the last several cycles, 0 network calls), but 1H bars needed a fresh fetch for all 8 pairs (a new completed 1H candle had formed since the last fetch, 8 fresh Kraken network calls, all `status: OK`). Every pair's 4H leg still clears (unchanged from last cycle); item 7 remains the sole blocker for all 8, purely on the 1H leg. Uniform widening this cycle (a mild broad pullback, consistent with SPY/QQQ both softening ~0.2-0.3% overnight): BTC -1.460% (from -0.611%), ETH -1.013% (from -0.327%), SOL -1.676% (from -1.257%), XRP -1.558% (from -1.169%), LINK -2.139% (from -1.472%), AAVE -2.466% (from -1.987%, still widest), HBAR -2.406% (from -2.235%), AVAX -1.627% (from -1.490%). RS-vs-BTC recomputed for all 7 non-BTC pairs: only AAVE clears this cycle (2-of-3 positive, unchanged); ETH (1-of-3) and LINK (1-of-3) both still fail; SOL/XRP/HBAR/AVAX all 0-of-3. Catalyst sub-branch not attempted (TradingView quota exhausted) — moot regardless since item 7 fails for every pair.**

**BTC — item 7 still fails, 1H leg only, gap widened.** 4H leg clears (close $51,062.60 > prior 4H swing high $50,146.10, unchanged). 1H leg fails on fresh close $50,919.40 vs. prior confirmed 1H swing high $51,674.00 — 1.460% below (widened from 0.611%). RS N/A (BTC never compared to itself). Catalyst not attempted (quota exhausted; moot). Stays queued, same reason, gap widened.

**ETH — item 7 still fails, 1H leg only, gap widened.** 4H leg clears (close $1,642.92 > prior 4H swing high $1,601.00, unchanged). 1H leg fails on fresh close $1,640.98 vs. prior 1H high $1,657.78 — 1.013% below (widened from 0.327%). RS vs. BTC: +0.591pp (6h), -0.124pp (12h), -0.247pp (24h) — 1 of 3 positive, still fails the RS sub-branch (moot). Stays queued, gap widened.

**SOL — item 7 still fails, 1H leg only, gap widened.** 4H leg clears (close $61.13 > prior 4H swing high $60.86, unchanged). 1H leg fails on fresh close $61.00 vs. prior 1H high $62.04 — 1.676% below (widened from 1.257%). RS vs. BTC: -0.623pp (6h), -1.465pp (12h), -3.072pp (24h) — consistently negative, moot. Stays queued.

**XRP — item 7 still fails, 1H leg only, gap widened.** 4H leg clears (close $0.76858 > prior 4H swing high $0.76013, unchanged). 1H leg fails on fresh close $0.76466 vs. prior 1H high $0.77676 — 1.558% below (widened from 1.169%). RS vs. BTC: -0.174pp (6h), -2.418pp (12h), -3.347pp (24h) — consistently negative, moot. Stays queued.

**LINK — item 7 still fails, 1H leg only, gap widened.** 4H leg clears (close $7.83622 > prior 4H swing high $7.64896, unchanged). 1H leg fails on fresh close $7.76770 vs. prior 1H high $7.93750 — 2.139% below (widened from 1.472%). RS vs. BTC: -0.859pp (6h), +0.292pp (12h), -0.556pp (24h) — 1 of 3 positive, fails the RS sub-branch. Stays queued.

**AAVE — item 7 still fails, 1H leg only, still widest gap on the allowlist, widened further.** 4H leg clears (close $98.02 > prior 4H swing high $97.14, unchanged). 1H leg fails on fresh close $97.68 vs. prior 1H high $100.15 — 2.466% below (widened from 1.987%). RS vs. BTC: -1.267pp (6h), +0.529pp (12h), +2.080pp (24h) — 2 of 3 positive, clears the RS sub-branch (moot while item 7 fails). Stays queued.

**HBAR — item 7 still fails, 1H leg only.** 4H leg clears (close $0.04634 > prior 4H swing high $0.04567, unchanged). 1H leg fails on fresh close $0.04584 vs. prior 1H high $0.04697 — 2.406% below (roughly unchanged from 2.235%, slightly widened). RS vs. BTC: -0.200pp (6h), -1.503pp (12h), -2.091pp (24h) — consistently negative, moot. Stays queued.

**AVAX — item 7 still fails, 1H leg only, gap widened.** 4H leg clears (close $5.737 > prior 4H swing high $5.672, unchanged). 1H leg fails on fresh close $5.743 vs. prior 1H high $5.838 — 1.627% below (widened from 1.490%). RS vs. BTC: -0.514pp (6h), -0.864pp (12h), -1.334pp (24h) — consistently negative, moot. Stays queued.

**2026-12-31T06:37:43Z (Crypto 24/7 Scan) — reassessment on fresh completed bars, TradingView daily quota still EXHAUSTED for 2026-12-31 (`should_attempt_tradingview` returned False — no TradingView calls attempted this cycle either), full 8-pair coverage via the Kraken fallback: the 4H bars for all 8 pairs were still fresh in the shared cache (same completed 4H candle as the last several cycles, 0 network calls), but 1H bars needed a fresh fetch for all 8 pairs (a new completed 1H candle had formed since the last fetch, 8 fresh Kraken network calls, all `status: OK`). Every pair's 4H leg still clears (unchanged from last cycle); item 7 remains the sole blocker for all 8, purely on the 1H leg. Mixed movement this cycle: BTC -0.611% (from -0.731%, tightened), ETH -0.327% (from -0.694%, tightened sharply, now tightest on the allowlist), SOL -1.257% (from -1.193%, widened slightly), XRP -1.169% (from -0.959%, widened slightly), LINK -1.472% (from -1.279%, widened), AAVE -1.987% (from -2.107%, tightened slightly, still widest), HBAR -2.235% (from -1.533%, widened further, now worst on the allowlist), AVAX -1.490% (from -1.268%, widened slightly). RS-vs-BTC recomputed for all 7 non-BTC pairs: only AAVE clears this cycle (2-of-3 positive, unchanged); ETH slipped from 1-of-3-but-close to 1-of-3 clearly failing; LINK slipped from clearing last cycle (2-of-3) to failing this cycle (0-of-3, all three lookbacks now negative). Catalyst sub-branch not attempted (TradingView quota exhausted) — moot regardless since item 7 fails for every pair.**

**BTC — item 7 still fails, 1H leg only, gap tightened.** 4H leg clears (close $51,062.60 > prior 4H swing high $50,146.10, unchanged from last cycle — same 4H bar). 1H leg fails on fresh close $51,358.50 vs. prior confirmed 1H swing high $51,674.00 — 0.611% below (improved from 0.731%). RS N/A (BTC never compared to itself). Catalyst not attempted (TradingView quota exhausted; moot while item 7 fails). Stays queued, same reason, gap narrowed.

**ETH — item 7 still fails, 1H leg only, gap tightened sharply (now tightest on allowlist).** 4H leg clears (close $1,642.92 > prior 4H swing high $1,601.00, unchanged). 1H leg fails on fresh close $1,652.36 vs. prior 1H high $1,657.78 — 0.327% below (improved sharply from 0.694%). RS vs. BTC: +0.809pp (6h), -0.044pp (12h), -0.630pp (24h) — 1 of 3 positive, still fails the RS sub-branch (moot regardless). Stays queued, gap narrowed considerably.

**SOL — item 7 still fails, 1H leg only, gap widened slightly.** 4H leg clears (close $61.13 > prior 4H swing high $60.86, unchanged). 1H leg fails on fresh close $61.26 vs. prior 1H high $62.04 — 1.257% below (worsened slightly from 1.193%). RS vs. BTC: -1.324pp (6h), -2.077pp (12h), -3.678pp (24h) — consistently negative, moot. Stays queued.

**XRP — item 7 still fails, 1H leg only, gap widened slightly.** 4H leg clears (close $0.76858 > prior 4H swing high $0.76013, unchanged). 1H leg fails on fresh close $0.76768 vs. prior 1H high $0.77676 — 1.169% below (worsened slightly from 0.959%). RS vs. BTC: -1.318pp (6h), -2.827pp (12h), -4.055pp (24h) — consistently negative, moot. Stays queued.

**LINK — item 7 still fails, 1H leg only, gap widened.** 4H leg clears (close $7.83622 > prior 4H swing high $7.64896, unchanged). 1H leg fails on fresh close $7.82068 vs. prior 1H high $7.93750 — 1.472% below (worsened from 1.279%). RS vs. BTC: -0.223pp (6h), -0.267pp (12h), -1.216pp (24h) — now 0 of 3 positive, slipped further from last cycle's RS clear. Stays queued, gap widened.

**AAVE — item 7 still fails, 1H leg only, gap tightened slightly (still widest).** 4H leg clears (close $98.02 > prior 4H swing high $97.14, unchanged). 1H leg fails on fresh close $98.16 vs. prior 1H high $100.15 — 1.987% below (improved slightly from 2.107%). RS vs. BTC: -1.333pp (6h), +0.171pp (12h), +1.595pp (24h) — 2 of 3 positive, clears the RS sub-branch (moot while item 7 fails). Stays queued, gap narrowed slightly, remains widest on the allowlist.

**HBAR — item 7 still fails, 1H leg only, gap widened further (now worst on allowlist).** 4H leg clears (close $0.04634 > prior 4H swing high $0.04567, unchanged). 1H leg fails on fresh close $0.04592 vs. prior 1H high $0.04697 — 2.235% below (worsened from 1.533%). RS vs. BTC: -1.104pp (6h), -2.556pp (12h), -3.558pp (24h) — consistently negative, moot. Stays queued, gap widened further.

**AVAX — item 7 still fails, 1H leg only, gap widened slightly.** 4H leg clears (close $5.737 > prior 4H swing high $5.672, unchanged). 1H leg fails on fresh close $5.751 vs. prior 1H high $5.838 — 1.490% below (worsened slightly from 1.268%). RS vs. BTC: -0.428pp (6h), -1.834pp (12h), -2.394pp (24h) — consistently negative, moot. Stays queued.

**2026-12-31T05:37:39Z (Crypto 24/7 Scan) — reassessment on fresh completed bars, TradingView daily quota still EXHAUSTED for 2026-12-31 (`should_attempt_tradingview` returned False — no TradingView calls attempted this cycle either), full 8-pair coverage via the Kraken fallback: the 4H bars for all 8 pairs were still fresh in the shared cache (same completed 4H candle as last cycle, 0 network calls), but 1H bars needed a fresh fetch for all 8 pairs (a new completed 1H candle had formed since the last fetch, 8 fresh Kraken network calls, all `status: OK`). Every pair's 4H leg still clears (unchanged from last cycle); item 7 remains the sole blocker for all 8, purely on the 1H leg, with gaps mostly narrowing: BTC 0.731% (from 1.197%), ETH 0.694% (from 0.904%, tightest), SOL 1.193% (from 1.489%), XRP 0.959% (from 1.064%), LINK 1.279% (from 1.292%), AAVE 2.107% (from 2.173%, widest), HBAR 1.533% (worsened from 1.360%), AVAX 1.268% (from 1.761%). RS-vs-BTC recomputed for all 7 non-BTC pairs: only AAVE clears this cycle (2-of-3 positive); ETH and LINK each slipped from clearing last cycle to failing this cycle (1-of-3 positive each). Catalyst sub-branch not attempted (TradingView quota exhausted) — moot regardless since item 7 fails for every pair.**

**2026-12-31T04:37:34Z (Crypto 24/7 Scan) — reassessment on fresh completed bars, TradingView daily quota still EXHAUSTED for 2026-12-31 (`should_attempt_tradingview` returned False — no TradingView calls attempted this cycle either), full 8-pair coverage via the Kraken fallback (0 cache hits — the prior cycle's cached bars were no longer fresh enough per `is_cache_fresh_enough`; all 16 pair/interval fetches were fresh network calls). Notable shift this cycle: every single allowlisted pair's 4H leg now clears (the broad rally resumed enough to break each pair's own prior 4H swing high) — this is the first cycle where the 4H leg clears across the board. Item 7 remains the sole blocker for all 8, now purely on the 1H leg: every pair's 1H close sits 0.90%-2.17% below its own prior confirmed 1H swing high, a genuine but not-yet-closed gap. RS-vs-BTC computed for all 7 non-BTC pairs regardless; ETH/LINK/AAVE each clear the RS sub-branch (2-of-3 positive lookbacks) but it's moot while item 7 fails. Catalyst sub-branch not attempted for any pair this cycle (TradingView quota exhausted, and `mcp-tv-get-news` shares the same exhausted TRADING_VIEW_2 connector/quota) — moot regardless since item 7 fails for every pair.**

**BTC — item 7 still fails, 1H leg only, gap tightened.** 4H leg clears (close $51,062.60 > prior 4H swing high $50,146.10, unchanged from last cycle — same 4H bar). 1H leg fails on fresh close $51,296.20 vs. prior confirmed 1H swing high $51,674.00 — 0.731% below (improved from 1.197%). RS N/A (BTC never compared to itself). Catalyst not attempted (TradingView quota exhausted; moot while item 7 fails). Stays queued, same reason, gap narrowed.

**ETH — item 7 still fails, 1H leg only, gap tightened (tightest on allowlist).** 4H leg clears (close $1,642.92 > prior 4H swing high $1,601.00, unchanged). 1H leg fails on fresh close $1,646.27 vs. prior 1H high $1,657.78 — 0.694% below (improved from 0.904%). RS vs. BTC: +0.881pp (6h), -0.557pp (12h), -0.365pp (24h) — 1 of 3 positive, now fails the RS sub-branch (slipped from clearing last cycle). Stays queued, gap narrowed.

**LINK — item 7 still fails, 1H leg only, gap tightened slightly.** 4H leg clears (close $7.83622 > prior 4H swing high $7.64896, unchanged). 1H leg fails on fresh close $7.836 vs. prior 1H high $7.9375 — 1.279% below (improved slightly from 1.292%). RS vs. BTC: +0.720pp (6h), -0.055pp (12h), -0.760pp (24h) — 1 of 3 positive, now fails the RS sub-branch (slipped from clearing last cycle). Stays queued, gap narrowed slightly.

**AAVE — item 7 still fails, 1H leg only, gap tightened slightly (still widest).** 4H leg clears (close $98.02 > prior 4H swing high $97.14, unchanged). 1H leg fails on fresh close $98.04 vs. prior 1H high $100.15 — 2.107% below (improved slightly from 2.173%). RS vs. BTC: +0.041pp (6h), -0.401pp (12h), +2.147pp (24h) — 2 of 3 positive, clears the RS sub-branch (moot while item 7 fails). Stays queued, gap narrowed slightly, remains widest on the allowlist.

**HBAR — item 7 still fails, 1H leg only, gap widened (the one exception this cycle).** 4H leg clears (close $0.04634 > prior 4H swing high $0.04567, unchanged). 1H leg fails on fresh close $0.04625 vs. prior 1H high $0.04697 — 1.533% below (worsened from 1.360%). RS vs. BTC: -0.103pp (6h), -1.781pp (12h), -3.054pp (24h) — consistently negative, moot regardless. Stays queued, gap widened.

**AVAX — item 7 still fails, 1H leg only, gap tightened.** 4H leg clears (close $5.737 > prior 4H swing high $5.672, unchanged). 1H leg fails on fresh close $5.764 vs. prior 1H high $5.838 — 1.268% below (improved from 1.761%). RS vs. BTC: -0.245pp (6h), -1.942pp (12h), -2.403pp (24h) — consistently negative, moot. Stays queued, gap narrowed.

**SOL — item 7 still fails, 1H leg only, gap tightened.** 4H leg clears (close $61.13 > prior 4H swing high $60.86, unchanged). 1H leg fails on fresh close $61.30 vs. prior 1H high $62.04 — 1.193% below (improved from 1.489%). RS vs. BTC: -0.906pp (6h), -2.369pp (12h), -3.316pp (24h) — consistently negative, moot. Stays queued, gap narrowed.

**XRP — item 7 still fails, 1H leg only, gap tightened slightly.** 4H leg clears (close $0.76858 > prior 4H swing high $0.76013, unchanged). 1H leg fails on fresh close $0.76931 vs. prior 1H high $0.77676 — 0.959% below (improved slightly from 1.064%). RS vs. BTC: -1.246pp (6h), -2.392pp (12h), -4.254pp (24h) — consistently negative, moot. Stays queued, gap narrowed slightly.

**ETH — item 7 fails, 1H leg only (4H leg newly clearing, reversed from failing last cycle).** 4H leg clears (close $1,642.92 > prior 4H swing high $1,601.00). 1H leg fails: close $1,642.92 vs. prior 1H high $1,657.78 — 0.904% below, tightest gap on the allowlist this cycle. RS vs. BTC: +0.237pp (6h), -0.311pp (12h), +0.149pp (24h) — 2 of 3 positive, clears the RS sub-branch (moot while item 7 fails). Stays queued, reason improved from both-legs-pending to 1H-leg-only.

**LINK — item 7 fails, 1H leg only, gap tightened.** 4H leg clears (close $7.83622 > prior 4H swing high $7.64896). 1H leg fails: close $7.83622 vs. prior 1H high $7.93750 — 1.292% below (slightly worse than last cycle's 1.267%). RS vs. BTC: +0.879pp (6h), +0.226pp (12h), -0.148pp (24h) — 2 of 3 positive, clears the RS sub-branch (moot while item 7 fails). Stays queued, same reason.

**AAVE — item 7 fails, 1H leg only, gap widened further.** 4H leg clears (close $98.02 > prior 4H swing high $97.14). 1H leg fails: close $98.02 vs. prior 1H high $100.15 — 2.173% below, now the widest 1H gap on the allowlist (worsened from 1.827%). RS vs. BTC: +0.281pp (6h), -1.219pp (12h), +2.679pp (24h) — 2 of 3 positive, clears the RS sub-branch (moot while item 7 fails). Stays queued, same reason, gap worsened.

**HBAR — item 7 fails, 1H leg only (4H leg newly clearing, reversed from failing last cycle).** 4H leg clears (close $0.04634 > prior 4H swing high $0.04567). 1H leg fails: close $0.04634 vs. prior 1H high $0.04697 — 1.360% below. RS vs. BTC: -0.149pp (6h), -1.675pp (12h), -2.372pp (24h) — consistently negative, moot regardless. Stays queued, reason improved from both-legs-pending to 1H-leg-only.

**AVAX — item 7 fails, 1H leg only (4H leg newly clearing, reversed from failing last cycle).** 4H leg clears (close $5.737 > prior 4H swing high $5.672). 1H leg fails: close $5.737 vs. prior 1H high $5.838 — 1.761% below. RS vs. BTC: -0.897pp (6h), -2.005pp (12h), -2.086pp (24h) — consistently negative, moot. Stays queued, reason improved from both-legs-pending to 1H-leg-only.

**SOL — item 7 fails, 1H leg only (4H leg newly clearing, reversed from failing last cycle).** 4H leg clears (close $61.13 > prior 4H swing high $60.86). 1H leg fails: close $61.13 vs. prior 1H high $62.04 — 1.489% below. RS vs. BTC: -1.095pp (6h), -2.525pp (12h), -3.143pp (24h) — consistently negative, moot. Stays queued, reason improved from both-legs-pending to 1H-leg-only.

**XRP — item 7 fails, 1H leg only (4H leg newly clearing, reversed from failing last cycle).** 4H leg clears (close $0.76858 > prior 4H swing high $0.76013). 1H leg fails: close $0.76858 vs. prior 1H high $0.77676 — 1.064% below. RS vs. BTC: -1.595pp (6h), -1.913pp (12h), -3.876pp (24h) — consistently negative, moot. Stays queued, reason improved from both-legs-pending to 1H-leg-only.

**2026-12-31T03:37:37Z (Crypto 24/7 Scan) — reassessment on fresh completed bars, TradingView daily quota still EXHAUSTED for 2026-12-31 (`should_attempt_tradingview` returned False — no TradingView calls attempted), full 8-pair coverage via the Kraken fallback (4 pairs served from the still-fresh within-cycle cache, 12 fresh Kraken fetches for the rest). Item 7 remains the active blocker for every pair; the broad consolidation deepened further this cycle — ETH, HBAR, and XRP's 1H leg, which cleared last cycle, now also fails, so those three joined AVAX/SOL on a both-legs-pending read. RS-vs-BTC computed for all 7 non-BTC pairs regardless; ETH/LINK/AAVE each clear the RS sub-branch (2-of-3 or 3-of-3 positive lookbacks) but it's moot while item 7 fails.**

**BTC — item 7 still fails, 1H leg only, gap widened.** 4H leg clears (close $49,944.10 > prior 4H high $49,183.10). 1H leg fails: close $50,956.00 vs. prior confirmed 1H swing high $51,674.00 — 1.389% below (widened from 0.615% last cycle). RS N/A (BTC never compared to itself). Catalyst not re-checked this cycle (moot while item 7 fails). Stays queued, same reason, gap worsened.

**LINK — item 7 still fails, 1H leg only, gap widened.** 4H leg clears (close $7.62183 > prior 4H high $7.60683). 1H leg fails: close $7.83671 vs. prior 1H high $7.93750 — 1.267% below (widened from 0.420%). RS vs. BTC: +0.68pp (6h), -0.11pp (12h), +0.505pp (24h) — 2 of 3 positive, clears the RS sub-branch this cycle (moot while item 7 fails). Stays queued, gap worsened.

**AAVE — item 7 still fails, 1H leg only, gap widened.** 4H leg clears (close $96.71 > prior 4H high $96.39). 1H leg fails: close $98.32 vs. prior 1H high $100.15 — 1.827% below (widened from 1.498%). RS vs. BTC: +1.003pp (6h), -0.375pp (12h), +2.679pp (24h) — 2 of 3 positive, clears the RS sub-branch (moot while item 7 fails). Stays queued, gap worsened — now the widest 1H gap among the three "4H clears" pairs.

**ETH — item 7 now fails both legs (1H leg newly failing, reversed from clearing last cycle).** 4H leg fails: close $1,594.31 vs. prior 4H high $1,597.23 — 0.183% below (tightest gap on the allowlist, essentially unchanged). 1H leg now fails too: close $1,647.04 vs. prior 1H high $1,657.78 — 0.648% below (previously cleared at 02:37:29Z). RS vs. BTC: +0.097pp (6h), +0.108pp (12h), +0.94pp (24h) — consistently positive (3 of 3), clears the RS sub-branch (moot while item 7 fails). Stays queued, both legs now pending — worth watching given the 4H leg's persistent tightness.

**HBAR — item 7 now fails both legs (1H leg newly failing).** 4H leg fails: close $0.04514 vs. prior 4H high $0.04567 — 1.161% below (unchanged). 1H leg now fails too: close $0.04615 vs. prior 1H high $0.04697 — 1.746% below (previously cleared). RS vs. BTC: -0.676pp (6h), -2.419pp (12h), -2.365pp (24h) — consistently negative, moot regardless. Stays queued, both legs now pending.

**AVAX — item 7 still fails both legs, 1H gap widened further.** 4H leg fails: close $5.616 vs. prior 4H high $5.672 — 0.988% below (essentially unchanged). 1H leg fails: close $5.754 vs. prior 1H high $5.838 — 1.439% below (widened from 0.502% two cycles ago). RS vs. BTC: -0.754pp (6h), -1.645pp (12h), -1.323pp (24h) — consistently negative, moot. Stays queued, unchanged pattern, 1H gap worsened.

**SOL — item 7 still fails both legs.** 4H leg fails: close $60.35 vs. prior 4H high $60.86 — 0.838% below (essentially unchanged). 1H leg fails: close $61.40 vs. prior 1H high $62.04 — 1.031% below (widened slightly from 0.925%). RS vs. BTC: -1.13pp (6h), -2.276pp (12h), -2.334pp (24h) — consistently negative, moot. Stays queued, unchanged.

**XRP — item 7 now fails both legs (1H leg newly failing, reversed from clearing last cycle).** 4H leg fails: close $0.75623 vs. prior 4H high $0.76013 — 0.513% below (worsened slightly from 0.486%). 1H leg now fails too: close $0.76864 vs. prior 1H high $0.77676 — 1.045% below (previously cleared). RS vs. BTC: -1.788pp (6h), -1.987pp (12h), -3.269pp (24h) — consistently negative, moot. Stays queued, both legs now pending.

**2026-12-31T02:37:29Z (Crypto 24/7 Scan) — broad shallow pullback after the rally: item 7 (the 4H-setup-plus-1H-trigger requirement) is now the active blocker for every single allowlisted pair, and every failing leg this cycle is within 0.14%-1.50% of clearing — tighter, more uniform gaps than any prior cycle this session. TradingView Stage A + 4 pairs' Stage B (BTC/ETH/SOL/XRP) succeeded before the daily call quota was hit mid-cycle (10-min cooldown); LINK/AAVE/HBAR/AVAX's Stage B came from the Kraken public-OHLC fallback per the existing 2026-11-17 routing — same completed-bar discipline, same `tv_structure.py` functions, only the bar source differs. RS-vs-BTC computed for all 7 non-BTC pairs regardless of item 7's outcome, for the record.**

**BTC — item 7 now fails (reversed from clearing last cycle).** 4H leg still clears (close $50,000.00 > prior 4H high $49,249.99). **1H leg now fails**: completed 1H close $50,855.01 vs. prior confirmed 1H swing high $51,169.94 — 0.615% below, a genuine pullback after the forming-candle high seen last cycle. Items 2/3/4 not independently evaluated this cycle (moot while item 7 fails) — RS is N/A for BTC regardless. **Newly added to the queue** — closest of the "reversed" group to clearing.

**LINK — item 7 now fails (reclassified from last cycle's item-4 R:R/ceiling failure — a different, more fundamental block).** 4H leg clears (close $7.622 > prior 4H high $7.607). **1H leg now fails**: completed 1H close $7.816 vs. prior confirmed 1H high $7.849 — 0.420% below. RS vs. BTC (for the record): +0.997pp (6h), -0.381pp (12h), +0.261pp (24h) — not consistently positive, so RS would not have independently cleared item 2 even if item 7 passed; catalyst not re-checked this cycle (moot). **Stays queued, reason changed to item 7.**

**AAVE — item 7 now fails (reclassified from last cycle's item-4 R:R-floor failure).** 4H leg clears (close $96.71 > prior 4H high $96.39). **1H leg now fails**: completed 1H close $97.96 vs. prior confirmed 1H high $99.45 — 1.498% below, the widest gap of the four reclassified pairs. RS vs. BTC: +1.224pp (6h), -0.636pp (12h), +2.181pp (24h) — not consistently positive this cycle (2 of 3 lookbacks would need to agree; here only 6h/24h are positive with 12h negative, same inconsistent pattern as last cycle's +1.92/+1.31/+2.44pp read, now flipped sign at 12h) — RS does not independently clear item 2 this cycle. Catalyst not re-checked (moot while item 7 fails). **Stays queued, reason changed to item 7.**

**AVAX — item 7 still fails, both legs now pending (worsened from one leg last cycle).** 4H leg fails (close $5.616 < prior 4H high $5.672, 0.987% below). **1H leg now also fails** (previously cleared): close $5.753 < prior 1H high $5.782, 0.502% below. RS vs. BTC: -0.568pp (6h), -1.948pp (12h), -1.159pp (24h) — consistently negative, moot regardless. **Stays queued, both legs now pending.**

**ETH — item 7 still fails, unchanged leg (4H pending).** 4H close $1,596.18 vs. prior 4H high $1,598.48 — 0.144% below, the tightest gap on the allowlist. 1H leg clears (close $1,641.48 > prior 1H high $1,641.00, barely). RS vs. BTC: +0.133pp (6h), -0.329pp (12h), +1.007pp (24h) — not consistently positive, moot. **Stays queued, unchanged.**

**HBAR — item 7 still fails, unchanged leg (4H pending).** 4H close $0.04514 vs. prior 4H high $0.04567 — 1.161% below. 1H leg clears (close $0.04618 > prior 1H high $0.04606). RS vs. BTC: -1.096pp (6h), -1.952pp (12h), -1.984pp (24h) — consistently negative, moot. **Stays queued, unchanged.**

**SOL — newly added, item 7 fails both legs, now within near-miss range (tighter than previously treated as a clean miss).** 4H close $60.40 vs. prior 4H high $60.92 — 0.854% below. 1H close $61.01 vs. prior 1H high $61.58 — 0.925% below. RS vs. BTC: -1.330pp (6h), -3.228pp (12h), -2.892pp (24h) — consistently negative, moot. **Added** — both gaps are now under 1%, tight enough to track rather than dismiss as a clean miss.

**XRP — newly added, item 7 fails on the 4H leg only, now within near-miss range.** 4H close $0.7571 vs. prior 4H high $0.7608 — 0.486% below, tighter than SOL's. 1H leg clears (close $0.7685 > prior 1H high $0.7605). RS vs. BTC: -1.575pp (6h), -2.453pp (12h), -3.302pp (24h) — consistently negative, moot. **Added.**

**2026-12-31T01:37:44Z (Crypto 24/7 Scan) — reassessment on a fresh completed bar; item-2 RS branch (`relative_strength_pct()`) exercised live for the first time via the newly-edited trigger prompt, logged for every pair that reached item 2. Robinhood MCP began requiring re-authorization mid-cycle — no live bid/ask spread check available this cycle; all R:R below uses the fresh TradingView Stage A quote as entry, which is the same or more favorable than a realistic Robinhood fill would be, so this does not change any verdict.**

**BTC — still rejected, not queued. Both blockers deepened.** 4H close $49,999.98 (>prior high $49,249.99) and 1H close $51,037.86 (>prior high $50,150) — item 7 still clears, more decisively. Item 2 still fails: `mcp-tv-get-news` unchanged, top headlines still neutral/mixed ("Crypto Attempts Year-End Rally Against Tough Backdrop," "$51,000 Still Blocks the Way: Glassnode") — no verifiable catalyst; RS N/A for BTC (never computed against itself). Item 4 worsened: fresh entry $51,047.98 vs. prior-4H-swing-low stop $47,703.30, distance 6.55% — now **exceeds** the 2.5×ATR ceiling (was within it last cycle at 3.1%); even the tighter pullback-low stop ($48,226.85, 5.53%) also exceeds. R:R 0.34-0.41:1 on whichever stop is used. Not re-queued.

**AAVE — kept queued, reason changed from spread-driven R:R to a straight R:R-floor failure.** Item 2 clears via both sub-branches this cycle: catalyst unchanged ("Aave Clears $83.72M in Bad Debt," still the governing dated catalyst) AND, newly computed, RS vs. BTC +1.92pp/+1.31pp/+2.44pp (6h/12h/24h) — consistently positive across all three lookbacks (the first allowlisted pair to clear item 2 via RS this session). Item 3 clears (Trend/State, Momentum). Item 7 clears (4H close $96.76>$96.58; 1H close $99.24>$97.26). Item 4: using the tighter pullback-low stop ($92.08, 6.54% of entry) — within the 2.5×ATR ceiling ($7.4679) — R:R = 1.5×ATR target ($4.4807) / $6.44 stop distance = **0.696:1**, far below the 1.5:1 floor regardless of spread. Structure/catalyst/RS all intact; the gap is purely that price has run too far past any stop tight enough to produce a favorable ratio. Re-check next cycle.

**LINK — kept queued, reason worsened from R:R-floor-only to stop-distance-ceiling failure.** Item 2 still clears (catalyst: Chainlink reserve-add story, unchanged); RS vs. BTC newly computed: +1.19pp (6h) but -0.47pp (12h) and -0.03pp (24h) — not consistently positive, so RS does not independently clear item 2 for LINK (catalyst alone carries it). Item 7 clears (4H $7.636>$7.62; 1H $7.856>$7.659). Item 4: pullback-low stop ($7.356, 6.35% of entry) now **exceeds** the 2.5×ATR ceiling ($0.4273) — last cycle this pair failed on R:R alone with the stop still inside the ceiling; this cycle the price extension has pushed the stop distance itself past the ceiling, a harder failure. Re-check next cycle.

**ETH/HBAR/AVAX — unchanged, still near-miss on item 7 (4H leg pending).** ETH: 4H $1,596.18 < prior high $1,598.48 (1H clears, $1,636.48>$1,603.30). HBAR: 4H $0.0452 < prior high $0.04572 (1H clears, $0.04604>$0.04562). AVAX: 4H $5.63 < prior high $5.681 (1H clears, $5.786>$5.646). RS vs. BTC computed for all three for the record (ETH -0.65/-1.15/+0.28pp; HBAR -1.26/-2.76/-3.43pp; AVAX -0.32/-1.91/-0.95pp) — none consistently positive, moot regardless since item 7 is the active blocker.

**SOL/XRP — unchanged, not queued (clean 4H misses).** SOL: 4H $60.40 < prior high $60.92 (1H clears, $61.50>$60.55). XRP: 4H $0.7571 < prior high $0.7608 (1H clears, $0.7678>$0.7605). RS vs. BTC: SOL -0.86/-2.90/-2.56pp; XRP -2.23/-3.20/-3.75pp — both negative, moot.

**2026-12-31T00:37:40Z (Crypto 24/7 Scan) — TradingView quota RECOVERED for the new UTC date (2026-12-31); real Stage A + full Stage B (16 `mcp-tv-get-ohlcv` calls) run for all 8 pairs. Re-evaluated every queued name against genuinely completed bars only (the prior 23:37Z cycle's "item 7 clears" read for BTC/AAVE/AVAX included the still-forming 4H/1H candle — a no-lookahead violation; corrected here by dropping the forming bar before computing `swing_points()`/`pullback_depth()`). Also pulled real `mcp-tv-get-news` for the item-2 catalyst gap that blocked this group last cycle.**

**BTC — REMOVED, rejected (fails items 2 and 4 decisively, not a near-miss).** On genuinely completed bars (last closed 4H bar 20:00-00:00Z, close $49,999.98; last closed 1H bar 23:00-00:00Z, same close): item 7 DOES clear — 4H close above the prior confirmed 4H swing high ($49,249.99) and 1H close above the prior confirmed 1H swing high ($49,999, by $0.98). Item 3 clears easily (Trend/State: EMA9 $48,798>EMA20 $48,718; Momentum: RSI 63.53>45, MACD hist +57.18; Location: breakout). **Item 2 fails**: real `mcp-tv-get-news` pulled — top headlines are neutral/mixed ("Bitcoin Could Survive a Zombie Apocalypse," "$51,000 Still Blocks the Way: Glassnode," a mining-regulation story) — no verifiable bullish catalyst, and RS-vs-BTC is structurally unavailable for BTC itself. **Item 4 fails independently and decisively**: fresh entry (live quote ~$50,795) vs. stop just below the broken 4H level (~$49,200) = ~$1,595 distance (3.1% of entry, within the 2-2.5×ATR=$1,633-$2,042 ceiling); 1.5×ATR(4H)=$816.75×1.5=$1,225 target → **R:R ≈0.77:1**, far below the 1.5:1 floor — price has already extended well past the breakout level with no 2x-ATR-target exception available (the exception requires ≥5pp RS outperformance vs. BTC, which doesn't apply to BTC itself). Not re-queued — both blockers are structural at the current extension, not a data gap.

**AAVE — kept queued, reason changed from item 2 to item 4 (spread-driven R:R failure).** Item 7 clears on completed bars (4H close $96.76 > prior confirmed 4H high $96.58; 1H close $96.76 > prior confirmed 1H high $96.12). Item 2 now resolved via real `mcp-tv-get-news`: "Aave Clears $83.72 Million in Bad Debt Following rsETH Exploit" (Coindar, published 2026-12-30 ~15:16 UTC, ~9.7h before this cycle) — genuine, dated, verifiable catalyst. Item 3 clears (Trend/State barely bullish EMA9 $93.75>EMA20 $93.74; Momentum RSI 58.95>45, MACD hist +0.117; Location breakout) — volume alone (0.97x baseline) does not confirm, but 1-of-5 groups is all that's required. **Item 4 fails once a realistic fill price is used**: live crypto quote (Robinhood) bid $97.98/ask $99.95 (~2.0% spread, Market Maker Routing) — at the mark ($98.96) R:R computes to 1.757:1 (clears), but a marketable limit near the ask (needed for prompt execution) gives entry ≈$99.95, stop ≈$96.40 (just below the broken level), distance $3.55, 1.5×ATR target $4.655 → **R:R ≈1.31:1**, below the 1.5:1 floor. Same spread-driven degradation pattern already disclosed in the 2026-12-24T04:37Z XRP incident (Kraken-close-based stop/target math doesn't see Robinhood's live spread). **No order placed this cycle** — re-check next cycle in case the spread narrows; structure/catalyst remain intact.

**AVAX — reverted to item 7 pending (corrected from the prior cycle's forming-candle misread).** On genuinely completed bars, 4H close $5.63 is still below the prior confirmed 4H swing high ($5.681) and 1H close $5.63 is still below the prior confirmed 1H swing high ($5.646) — no confirmed breakout yet; the apparent breakout in the 23:37Z log was only in the then-still-forming candle. Item 2/3/4 not evaluated — moot while item 7 fails.

**ETH — reverted to item 7 pending (same forming-candle correction as AVAX).** Completed-bar 4H close $1,596.18 is below the prior confirmed 4H high ($1,598.48); completed-bar 1H close $1,596.18 is below the prior confirmed 1H high ($1,598.01). No confirmed breakout yet. Item 2/3/4 not evaluated.

**HBAR — still near-miss on item 7, unchanged.** Completed-bar 4H and 1H closes ($0.0452) both remain below their respective prior confirmed swing highs ($0.04572 / $0.04562). No 4H pullback/breakout pattern.

**LINK — ADDED, new near-miss, reason: item 4 (spread-driven R:R failure), same shape as AAVE.** Item 7 clears on completed bars (4H close $7.636 > prior confirmed 4H high $7.62; 1H close $7.636 > prior confirmed 1H high $7.6). Item 2 clears via real `mcp-tv-get-news`: "Chainlink Adds 580,000 LINK to Its Reserve" (NewsBTC, published 2026-12-30 ~13:08 UTC). Item 3 clears (Momentum RSI 55.81>45 + MACD hist turning positive; Location breakout) — Trend/State and Volume (1.17x, just under 1.2x) do not confirm, 1-of-5 is sufficient regardless. **Item 4 fails on a realistic fill**: Robinhood live quote bid $7.717/ask $7.868 (~1.9% spread); at mark ($7.792) R:R≈1.55:1 (barely clears), but at a realistic marketable-limit entry near the ask (~$7.868) vs. stop ~$7.60 (just below the broken level), distance $0.268, 1.5×ATR(4H, $0.1777) target $0.2666 → **R:R ≈0.99:1**, below the 1.5:1 floor. No order placed — re-check next cycle.

**SOL — rejected with evidence, not queued (mixed timeframe, not a near-miss).** 1H completed-bar close $60.4 is above the prior confirmed 1H swing high ($60.3) — that leg clears — but the 4H completed-bar close $60.4 is still below the prior confirmed 4H swing high ($60.92). Item 7 requires both legs; the 4H leg is a clean miss, not a close call (price is well below the 4H breakout level), so not added to the queue.

**XRP — rejected with evidence, not queued.** Both completed-bar legs fail: 4H close $0.7571 below prior confirmed 4H high $0.7608; 1H close $0.7571 below prior confirmed 1H high $0.7605.

**2026-12-30T23:37:38Z (Crypto 24/7 Scan) — NOTABLE: a broad, simultaneous 1H breakout fired across all 8 allowlisted pairs on this fresh bar, the strongest development this lane has seen all session. BTC/AAVE/AVAX's near-miss reason changes from "item 7 pending" to "item 7 now clears — item 2 (catalyst/RS) unresolved, no news/catalyst source reachable this cycle." ETH added new, same reason. HBAR's near-miss continues on item 7 (no 4H setup confirmed this cycle). — NOTE, added 2026-12-31T00:37:40Z: the "item 7 clears" read for BTC/AAVE/AVAX/ETH below was computed including the still-forming candle, a no-lookahead violation — see the 2026-12-31T00:37:40Z entry above for the corrected, completed-bars-only re-evaluation.**

**BTC** — reason changed to item 2. 1h close $49,594.40, decisively above the prior 1h swing high $49,024.00, on 4.33x baseline volume, RSI 62.31, MACD hist +54.67 — item 7's 1H leg clears. A genuine 4H pullback structure is in place (impulse high $49,183.10 → pullback low $48,140.10, 67% retracement) — item 7's 4H leg also clears. **Item 2 (catalyst/RS) is the sole remaining blocker**: no catalyst/news source reachable this cycle (TradingView gated, no Robinhood crypto news tool), and RS-vs-BTC is not meaningful for BTC itself. Closest this pair has come to clearing all session.

**AAVE** — reason changed to item 2. 1h close $94.75, above prior swing high, but volume only 1.05x baseline (borderline, not clearly elevated). 4H pullback structure confirmed (impulse high $96.39 → pullback low $91.54, 69%). Item 7 clears on balance; item 2 unresolved, same data gap as BTC.

**AVAX** — reason changed to item 2. 1h close $5.586, above prior swing high, 2.15x volume. 4H pullback structure confirmed (impulse high $5.672 → pullback low $5.472, 95%). Item 7 clears; item 2 unresolved.

**ETH** — ADDED (new near-miss, same reason as BTC/AAVE/AVAX). 1h close $1,578.21, above prior swing high, 2.21x volume. 4H pullback structure confirmed (impulse high $1,597.23 → pullback low $1,547.21, 77%). Item 7 clears; item 2 (catalyst/RS) unresolved — same data gap.

**HBAR** — still near-miss on item 7. 1h close $0.04476, above prior swing high, but volume only 0.86x (below baseline) and no 4H pullback/breakout pattern detected this cycle (`pullback_depth(4h)` returned None, 4H structure flat/neutral). Item 7's 4H leg still unconfirmed.

**2026-12-30T20:37:31Z (Crypto 24/7 Scan) — Kraken fallback again (TradingView gated off via `gate_tradingview_attempt()`, exhausted today, no same-day recovery probe). The bearish lean of the prior three cycles has eased back toward neutral across all four queued names.**

**BTC** — still near-miss, both legs pending. 1h close $48,362.70 — neutral (neither above prior swing high nor below prior swing low; was `below_prior_low: True` last cycle). 4h close $48,362.70, no.

**HBAR** — still near-miss. 1h close $0.04443 — neutral (was `below_prior_low: True` last cycle). 4h close $0.04443, no.

**AAVE** — still near-miss. 1h close $92.19 — neutral (was `below_prior_low: True`, elevated volume, last cycle). 4h close $92.19, no.

**AVAX** — still near-miss. 1h close $5.507 — neutral (was `below_prior_low: True` last cycle). 4h close $5.507, no.

**2026-12-30T19:37:41Z (Crypto 24/7 Scan) — Kraken fallback again (TradingView still EXHAUSTED). The broad bearish-leaning move deepens, now with confirming elevated volume on AAVE/AVAX — coincides with the equity market's largest cumulative decline of the session (SPY -1.23%, QQQ -1.31%).**

**BTC** — still near-miss, continuing to weaken. 1h close $48,277.60, `below_prior_low: True` ($48,277.60 < $48,312.10). 4h unchanged, no.

**HBAR** — still near-miss, weakening. 1h close $0.04409, `below_prior_low: True` ($0.04409 < $0.04425). 4h unchanged, no.

**AAVE** — still near-miss, weakening materially, now on confirming elevated volume (2.11x baseline). 1h close $92.15, `below_prior_low: True` ($92.15 < $92.29). 4h unchanged, no.

**AVAX** — still near-miss, also on elevated volume (2.19x). 1h close $5.49, `below_prior_low: True` ($5.49 < $5.503). 4h close $5.594 vs. prior 4h swing high $5.654 — no.

**2026-12-30T18:37:40Z (Crypto 24/7 Scan) — Kraken fallback again (TradingView still EXHAUSTED). Broad move: ALL 8 allowlisted pairs now read `below_prior_low: True` on the fresh 1h bar, not just the 4 queued names — coincides with continued equity softness (SPY/QQQ both ~-0.85% today).**

**BTC** — still near-miss, weakening materially. 1h close $48,365.00, `below_prior_low: True` ($48,365.00 < $48,500.00) — first bearish-leaning 1h read this entry has shown. 4h unchanged (same bar as last cycle), still no.

**HBAR** — still near-miss, weakening. 1h close $0.04431, `below_prior_low: True` ($0.04431 < $0.04456). 4h unchanged, no.

**AAVE** — still near-miss, weakening materially — a reversal from the strong bullish 1h breakout two cycles ago. 1h close $92.29, `below_prior_low: True` ($92.29 < $92.66). 4h unchanged, no.

**AVAX** — still near-miss. 1h close $5.511, `below_prior_low: True` ($5.511 < $5.558) — continuing its own bearish-leaning reversal, now against a lower prior-low reference. 4h close $5.594 vs. prior 4h swing high $5.654 — no.

**2026-12-30T17:37:37Z (Crypto 24/7 Scan) — TradingView still EXHAUSTED; Kraken fallback again. 1h rolled to a fresh bar; 4h unchanged (same bar as last cycle, next close ~20:00Z).**

**BTC** — still near-miss, both legs pending. 1h close $48,630.80 vs. prior 1h swing high $49,183.10 — no. 4h close $48,835.10 vs. prior 4h swing high $48,949.30 — no (unchanged bar).

**HBAR** — still near-miss, weakening. 1h now `below_prior_low: True` ($0.0446 < $0.04476) — a bearish-leaning read, moving away from the bullish 1h trigger needed. 4h close $0.04504 vs. prior 4h swing high $0.04532 — no.

**AAVE** — still near-miss, weakening. 1h close $93.30 vs. prior 1h swing high $96.39 — gap widened from $94.85 last cycle. 4h unchanged, still no (MACD hist still negative).

**AVAX** — still near-miss, both legs now pending/contrary. 1h `below_prior_low: True` ($5.567 < $5.573), continuing the bearish-leaning reversal flagged last cycle. 4h close $5.594 vs. prior 4h swing high $5.654 — no.

**2026-12-30T16:37:37Z (Crypto 24/7 Scan) — TradingView recorded EXHAUSTED for today; routed to Kraken fallback for all 8 pairs. Cross-venue discontinuity flagged: Kraken's own price series does not reproduce the TradingView-based "confirmed" legs tracked below — re-verified fresh per this trigger's own no-carry-forward rule, not reconciled against the prior reads.**

**BTC** — still near-miss, but under Kraken data BOTH legs now read unconfirmed (was 1H-confirmed last cycle on TradingView data). 1h close $48,835.10 vs. prior 1h swing high $49,183.10 — no. 4h close $48,835.10 vs. prior 4h swing high $48,949.30 — no.

**HBAR** — still near-miss, both legs unconfirmed under Kraken data (was 1H-confirmed last cycle). 1h close $0.04504 vs. prior 1h swing high $0.04567 — no. 4h close $0.04504 vs. prior 4h swing high $0.04532 — no.

**AAVE** — still near-miss, both legs unconfirmed under Kraken data (was 1H-confirmed, strengthening, last cycle). 1h close $94.85 vs. prior 1h swing high $96.39 — no (RSI14(1h) 73.17). 4h close $94.85 vs. prior 4h swing high $95.30 — no (MACD hist -0.119, flipped negative).

**AVAX** — still near-miss, but the previously-confirmed 4H leg now reads unconfirmed under Kraken data, and the 1H leg reads a bearish signal (`current_below_prior_swing_low: True`, $5.594 vs. prior 1h swing low $5.597) — the opposite of the bullish 1h trigger this thesis needs. 4h close $5.594 vs. prior 4h swing high $5.654 — no. Flagged for extra scrutiny next cycle: genuine reversal vs. cross-venue pricing artifact is not yet resolved; re-check with TradingView once its quota resets.

**2026-12-30T15:37:51Z (Crypto 24/7 Scan) — broad 1H breakout across the allowlist on heavy volume. BTC and HBAR added as NEW near-misses (1H confirms, 4H pending). AAVE reassessed still near-miss, strengthening. AVAX reassessed still near-miss, 4H leg confirmed, 1H gap narrowed. Today's 4H candle is still forming (closes ~16:00Z, ~20 minutes from this cycle) — none of the four has its 4H leg confirmed yet.**

**BTC** — NEW near-miss (1H leg). 1H close $49,068.10 > prior 1h swing high $48,949.30, volume **4.77x** baseline, RSI14(1h) 69.53, MACD hist +86.44 — strong Momentum/Volume confirmation. 4H leg unconfirmed (cached, candle not yet closed): close $48,625 vs. prior 4h swing high $48,826.9.

**HBAR** — NEW near-miss (1H leg). 1H close $0.04550 > prior 1h swing high $0.04523, volume 1.71x baseline, RSI14(1h) 60.14. 4H leg unconfirmed: close $0.04492 vs. prior 4h swing high $0.04548.

**AAVE** — still near-miss (1H leg), strengthening. 1H close $95.02 > prior 1h swing high $94.62 (margin widened from $1.13 to $0.40... correction: new margin $0.40), volume **8.43x** baseline, RSI14(1h) 69.79, MACD hist +0.512. 4H leg still unconfirmed: close $92.78 vs. prior 4h swing high $95.77 (cached).

**AVAX** — still near-miss (1H leg). 4H setup remains confirmed, unchanged ($5.61 > $5.606). 1H close $5.63 vs. prior 1h swing high $5.654 — gap narrowed to $0.024 (from $0.027 last cycle).

Queue now holds 4 entries (BTC, HBAR, AAVE, AVAX) — three mirror-image near-misses (1H confirmed/4H pending: BTC, HBAR, AAVE) plus one (4H confirmed/1H pending: AVAX). **The next cycle's freshly-completed 4H bar (closes ~16:00Z) is the key test for BTC/HBAR/AAVE.** SOL, ETH, XRP, LINK remain rejected on both legs, not queued.

**AAVE** — 1H leg confirms: close $94.60 > prior 1h swing high $93.47 (margin $1.13), RSI14(1h) 71.55, MACD hist +0.455. 4H leg does not confirm: close $92.78 vs. prior 4h swing high $95.77 (cached 4h data, candle not yet rolled over).

**AVAX** — close $5.627 vs. prior 1h swing high $5.654 (gap $0.027, narrower than $0.039 last cycle). 4H setup remains confirmed, unchanged ($5.61 > $5.606).

Queue now holds 2 entries (AAVE, AVAX) — both mirror-image near-misses (one leg confirmed, the other pending). BTC/SOL/XRP/LINK/HBAR remain rejected on both legs; SOL's 4h gap is notably tight ($60.32 vs. $60.34, $0.02).

**AVAX** — close $5.615 vs. prior 1h swing high $5.654 (gap $0.039, from $0.015 last cycle). 4H setup remains confirmed, unchanged ($5.61 > $5.606). RSI14(1h) 73.11 — overbought. AAVE came close on its own 1h leg this cycle ($93.36 vs. prior swing high $93.38, a $0.02 gap) but did not confirm — not queued, watch next cycle.

Queue holds 1 entry (AVAX). BTC/SOL/XRP/AAVE/HBAR/LINK remain rejected on both legs, not queued.

**2026-12-30T12:37:34Z (Crypto 24/7 Scan) — the 4H candle finally rolled over (first fresh completed 4H bar since 08:00Z). ETH and LINK both REMOVED as INVALIDATED (both legs now fail for each). AVAX added as a fresh near-miss — its 4H setup confirms for the first time this session.**

**ETH** — invalidated. The 4H setup this near-miss was queued on has reverted: the swing high recomputed higher to $1,579.52 and the fresh 4h close ($1,578.07) now sits just below it (`current_above_prior_swing_high: False`) — MACD hist did flip positive (+0.358), but the Location confirmation no longer holds. The 1H leg still doesn't confirm either ($1,578.07 vs. prior 1h swing high $1,583.02). Both legs fail — removed.

**LINK** — invalidated. The 1H breakout this near-miss was queued on has reverted: close $7.55303 is now below its own recomputed prior swing high $7.55702 (was confirmed at $7.55665 > $7.551 last cycle — a very thin margin that didn't hold a second time). 4H leg still unconfirmed ($7.55303 vs. $7.59157). Both legs fail — removed.

**AVAX** — NEW near-miss (1H leg). **4H setup confirms for the first time this session**: close $5.610 > prior 4h swing high $5.606 (margin $0.004), volume 1.58x baseline, RSI14(4h) 46.39 (just above 45, improving), MACD hist +0.0041 (just turned positive). 1H leg does not independently confirm: close $5.610 vs. prior 1h swing high $5.625.

Queue now holds 1 entry (AVAX). BTC/SOL/XRP/AAVE/HBAR remain rejected on both legs, not queued.

**AVAX** — invalidated. 1h close $5.622 now just below its own recomputed prior swing high $5.625 (margin -$0.003) — the confirmed breakout from the last 2 cycles has reverted. 4H leg still unconfirmed ($5.573 vs. $5.618). Both legs fail — removed.

**LINK** — re-added as a new single-item near-miss (4H leg). Fresh 1h breakout this cycle: close $7.55665 > prior 1h swing high $7.551 (margin $0.00565), RSI14(1h) 71.42, MACD hist +0.0224. 4H setup still unconfirmed ($7.48852 vs. $7.66024).

**ETH** — REASSESSED, still near-miss (1H leg). Close $1,578.88 vs. prior 1h swing high $1,583.02 — gap narrowed to $4.14 (from $7.17). 4H setup remains confirmed. RSI14(1h) 77.93 — still overbought.

Queue now holds 2 entries (ETH, LINK). BTC/SOL/XRP/AAVE/HBAR remain rejected on both legs, not queued.

**2026-12-30T10:37:32Z (Crypto 24/7 Scan) — 2 still near-miss, 3 REMOVED as INVALIDATED. The 1H breakout each of AAVE/SOL/LINK was queued on has reverted — price pulled back below its own freshly-recomputed 1h swing high, so now BOTH legs fail (not just the original 4H gap) — same criterion as the earlier 6-pair invalidation at 07:37:38Z.**

**AAVE** — invalidated. 1h close $92.89 now below its own recomputed prior swing high $93.17 (last cycle's confirmed breakout level). 4H leg still unconfirmed too ($91.83 vs. $96.45). Both legs fail — removed.

**SOL** — invalidated. 1h close $60.18 now below its own recomputed prior swing high $60.68. 4H leg still unconfirmed ($59.99 vs. $60.00). Both legs fail — removed.

**LINK** — invalidated. 1h close $7.52328 now below its own recomputed prior swing high $7.53584 (was confirmed at $7.52831 vs. $7.52483 last cycle — a very thin margin that didn't hold). 4H leg still unconfirmed. Both legs fail — removed.

**ETH** — REASSESSED, still near-miss (1H leg, unchanged basis). Close $1,572.35 vs. prior 1h swing high $1,579.52 — gap widened slightly to $7.17 (from $1.95 two cycles ago); this leg has never actually confirmed, so no invalidation criterion applies. 4H setup remains confirmed, unchanged. RSI14(1h) 77.00 — still overbought.

**AVAX** — REASSESSED, still near-miss (4H leg, unchanged basis). 1H leg re-confirmed on another fresh marginal high: close $5.613 > prior 1h swing high $5.611. 4H setup remains unconfirmed ($5.573 vs. $5.618).

Queue now holds 2 entries (ETH, AVAX). BTC/XRP/HBAR remain rejected on both legs, not queued.

**ETH** — REASSESSED, still near-miss (1H leg). Close $1,577.57 vs. prior 1h swing high $1,579.52 — gap narrowed to $1.95 (from $6.34 last cycle). 4H setup still confirms unchanged. RSI14(1h) 79.77 — remains strongly overbought.

**AAVE** — REASSESSED, still near-miss (4H leg). 1H leg re-confirmed on a fresh higher high: close $93.17 > prior 1h swing high $92.19 (`current_above_prior_swing_high: True`), RSI14(1h) 60.45, MACD hist +0.217. 4H setup unchanged, still well below ($91.83 vs. prior 4h swing high $96.45, RSI14(4h) 43.82).

**SOL** — NEW near-miss (4H leg). 1H trigger confirms: close $60.67 > prior 1h swing high $60.34, RSI14(1h) 72.92, MACD hist +0.138. 4H setup does not confirm: close $59.99 (cached, unchanged this cycle) vs. prior 4h swing high $60.00 — essentially flat/just below.

**LINK** — NEW near-miss (4H leg). 1H trigger confirms, narrowly: close $7.52831 > prior 1h swing high $7.52483 (margin $0.00348), RSI14(1h) 64.91, MACD hist +0.0173. 4H setup does not confirm: close $7.48852 vs. prior 4h swing high $7.66024 — well below.

**AVAX** — NEW near-miss (4H leg). 1H trigger confirms: close $5.611 > prior 1h swing high $5.594, RSI14(1h) 68.42, MACD hist +0.013. 4H setup does not confirm: close $5.573 vs. prior 4h swing high $5.618.

BTC, XRP, HBAR — no leg confirms this cycle (BTC 1h close $48,779.90 vs. prior swing high $48,826.90, gap narrowing but not yet confirmed, RSI14(1h) 70.72; XRP/HBAR both below their own 1h swing highs). Rejected with evidence, not queued.

**2026-12-30T08:37:38Z (Crypto 24/7 Scan) — 2 new single-item near-misses added, mirror-image gaps on the 4H-setup-plus-1H-trigger requirement. The 4H candle finally rolled over (closed ~08:00Z) with the first fresh completed 4H bar since the rally began.**

**ETH** — 4H setup CONFIRMS: `swing_points()` 4h close $1,573.18 > prior confirmed 4h swing high $1,564.20 (`current_above_prior_swing_high: True`). **1H trigger does NOT independently confirm**: 1h close $1,573.18 is below its own prior 1h swing high $1,579.52 (`current_above_prior_swing_high: False`) — 1h RSI14 78.36 (strongly overbought), MACD hist +4.81 (still positive). Queued — item 3/7 near-miss (1H leg).

**AAVE** — **1H trigger CONFIRMS**: 1h close $91.83 > prior confirmed 1h swing high $91.71 (`current_above_prior_swing_high: True`), volume 2.93x baseline, MACD hist +0.061 (just flipped positive). **4H setup does NOT confirm**: 4h close $91.83 is well below the 4h prior swing high $96.45, RSI14(4h) 43.82 (below 45, not yet qualifying Momentum). Queued — item 3/7 near-miss (4H leg).

Other 6 pairs (BTC, SOL, XRP, LINK, HBAR, AVAX) — no leg confirms this cycle (BTC 4h close $48,571.30 just under its own fresh prior swing high $48,800.90, similar pause/consolidation pattern as the invalidated group below; the rest show no breakout on either timeframe). Rejected with evidence, not queued.

**2026-12-30T07:37:38Z (Crypto 24/7 Scan) — all 6 queued pairs REMOVED, INVALIDATED. The 1H breakout confirmation each was queued on no longer holds: each pair's `swing_points()` has recomputed a fresh, higher local high formed during the rally itself (an intrabar peak in the last few 1H bars), and the latest completed 1H close now sits just below that new reference level — same mechanism as the BTC 2026-12-24T07:37:40Z precedent (pause/consolidation near the highs, not a reversal — no pair closed below a prior confirmed swing low). 4H bars remain unchanged/stale (last completed bar still 00:00Z) — item 3's 4H setup is therefore moot since item 7-equivalent (1H trigger) no longer confirms either. Queue is now empty.**

**BTC** — invalidated. Close $48,607.70 vs. fresh prior swing high $48,750.00 (was last confirmed broken at $48,623.20 one cycle ago). Pullback within the same leg — still well above the original pre-rally resistance (~$47,233-48,229 range).

**ETH** — invalidated. Close $1,570.19 vs. fresh prior swing high $1,577.06.

**SOL** — invalidated. Close $59.99 vs. fresh prior swing high $60.25.

**XRP** — invalidated. Close $0.75404 vs. fresh prior swing high $0.76013.

**LINK** — invalidated. Close $7.45462 vs. fresh prior swing high $7.52353.

**AVAX** — invalidated. Close $5.55300 vs. fresh prior swing high $5.59400.

**2026-12-30T06:37:43Z (Crypto 24/7 Scan) — sharp, simultaneous 1H breakout across 6 of 8 allowlisted pairs (BTC/ETH/SOL/XRP/LINK/AVAX), but the completed 4H bars for every pair still predate the move entirely — the rally is happening inside the still-forming 4H candle (started ~04:00Z, closes ~08:00Z). Item 3's required 4H setup is therefore unconfirmed for all six despite a decisive 1H trigger (swing-high breaks, volume 1.6x-8.2x baseline, RSI climbing into the 50s-70s). Queued as single-item near-misses (item 3 — 4H setup) pending the 4H candle's close. AAVE/HBAR excluded — both remain structurally weak (AAVE still below its confirmed 4H swing low, RSI 32.69; HBAR RSI 47.92 but no 1H breakout either).**

**BTC** — 1h close $48,623.20 > prior confirmed 1h swing high; volume 2.88x baseline; RSI14 1h 58.93 (up from 35.11 last cycle); MACD hist 1h +48.40 (strongly positive). 4H: last completed bar close $47,848.10, still RSI 26.98/MACD hist -173.66 — no 4H setup confirmed. Item 3 near-miss.

**ETH** — 1h close $1,573.75 > prior swing high; volume 3.86x; RSI14 1h 70.07 (approaching overbought); MACD hist +3.11. 4H unchanged, still bearish-posture (RSI 32.07). Item 3 near-miss.

**SOL** — 1h close $60.09 > prior swing high; volume 1.59x; RSI14 1h 58.26; MACD hist +0.041 (just turned positive). 4H unchanged (RSI 34.40). Item 3 near-miss.

**XRP** — 1h close $0.75581 > prior swing high; volume 8.23x baseline (largest of the six); RSI14 1h 62.56; MACD hist +0.0012. 4H unchanged (RSI 17.05, the weakest 4H reading of the allowlist). Item 3 near-miss.

**LINK** — 1h close $7.49039 > prior swing high; volume 4.32x; RSI14 1h 49.16; MACD hist +0.0037 (just turned positive). 4H unchanged (RSI 26.66). Item 3 near-miss.

**AVAX** — 1h close $5.57100 > prior swing high; volume 2.69x; RSI14 1h 53.91; MACD hist +0.0047. 4H unchanged (RSI 22.03). Item 3 near-miss.

**2026-12-27T22:37:37Z (Crypto 24/7 Scan) — continued pullback; SOL closed below its tracked stop ($60.21 vs. $60.34) — invalidated, removed. Queue is now empty — no breakouts anywhere this cycle.**

**SOL** — invalidated. Last close $60.21 fell below the tracked structural stop ($60.34). Removed from queue.

**2026-12-27T21:37:32Z (Crypto 24/7 Scan) — market-wide pullback; ETH, AAVE, and HBAR each closed below the structural stop level their near-miss setup was tracked against — invalidated, removed from queue. SOL barely holds ($60.40 vs. stop $60.34, ~0.1% margin) — still near-miss.**

**ETH** — invalidated. Last close $1,589.18 closed below the tracked structural stop ($1,593.09, the tightest pre-breakout consolidation low this setup's R:R was computed against) — the structure that supported the near-miss no longer holds. Removed from queue.

**AAVE** — invalidated. Last close $94.89 closed below the tracked structural stop ($94.93) — same mechanism. Removed from queue (third tracked attempt at this general level this session, now invalidated).

**HBAR** — invalidated. Last close $0.04698 closed below the tracked structural stop ($0.04699) — same mechanism. Removed from queue.

**SOL** — still near-miss. Last close $60.40, barely above its tracked stop ($60.34, ~0.1% margin) — not yet invalidated, but the margin is now the thinnest of any queued pair this session.

**2026-12-27T19:37:37Z (Crypto 24/7 Scan) — LINK fresh breakout evaluated and rejected (item 2 — no same-day catalyst, RS vs. BTC flat/negative) despite a very strong technical picture; ETH/SOL/AAVE/HBAR reassessed — still near-miss (no breakout for any this cycle, all remain above their structural stops).**

**LINK** — fresh breakout this cycle ($7.92128 > prior 24h high $7.92076). Trend/State ✓ (1h/4h EMA9>EMA20), Location ✓ (1h swing_points confirms breakout above prior swing high $7.92076), Momentum ✓ (RSI 1h 68.34/4h 45.30, both ≥45), **Volume strongly confirms — 11.17x the §13.H baseline**, the strongest volume signal seen this session. **4 of 6 role-groups confirm, comfortably.** Item 2 checked via `WebSearch`: no same-day (2026-12-27) catalyst found for LINK — most recent coverage dated months earlier (Aug/Sep/June 2026: Schwab listing, Standard Chartered forecast, Chainlink Reserve growth). RS vs. BTC computed directly: +0.05pp (6h), -0.06pp (12h), -0.40pp (24h) — essentially flat, trending negative, not a qualifying "specific, checkable" outperformance. **Rejected with evidence — item 2** (no verified catalyst or RS driver), despite the strongest confirmation/volume picture of any candidate checked this session. Not queued — a catalyst/RS gap is not the kind of numeric near-miss that resolves with price/spread changes (same treatment as BTC's earlier item-2 rejection this session).

**ETH** — fresh breakout ($1,608.75 1h close > prior high $1,601.53). Full gate: Trend/State ✓, Location ✓ (1h swing_points confirms breakout), Momentum ✓ (RSI 1h 69.17/4h 56.97, both >45), Volume ✓ (1.61x baseline) — 4 of 6 confirm. RS vs. BTC +0.29pp(6h)/+0.58pp(24h), consistently positive. **Item 4 at the real ask ($1,620.78):** structural stop = tightest recent pre-breakout low ($1,593.09) → distance $27.69 (1.71%), exceeds the 2.0x ATR(1h) ceiling ($24.27) but clears 2.5x ($30.34); R:R at the 1.5x-ATR(4h) target = **1.3747:1 — below the 1.5:1 floor.** **Rejected — item 4.**

**SOL** — fresh breakout ($60.98 > prior high $60.93). Trend/State ✓, Location ✓, Momentum confirms on 1h only (RSI 71.96; 4h 39.19 does not), Volume does not confirm (0.98x, below 1.2x). RS vs. BTC mixed (+0.14pp 6h, -0.09pp 24h) — weak. **Item 4 at the real ask ($61.53):** stop $60.34 → distance $1.19 (1.93%), exceeds even the 2.5x ceiling ($1.075); R:R = **1.09:1**. **Rejected — item 4** (fails the ceiling outright, not just R:R).

**AAVE** — fresh breakout ($96.07 > prior high $95.89, the third distinct breakout attempt at/near this level this session). Trend/State ✓, Location ✓, Momentum confirms both TF (RSI 1h 62.54/4h 47.58), Volume does not confirm (1.05x). RS vs. BTC mixed (-0.39pp 6h, +0.36pp 24h) — weak. **Item 4 at the real ask ($97.09):** stop $94.93 → distance $2.16 (2.23%), exceeds even the 2.5x ceiling ($1.96); R:R = **1.30:1**. **Rejected — item 4** (fails the ceiling outright).

All three remain queued (already tracked) — the persistent ~2% Market Maker Routing spread continues to be the binding constraint across every structurally-sound candidate this session, now confirmed on 7 separate rejection events across 5 distinct pairs (AAVE ×3, ETH ×2, SOL, HBAR).

**2026-12-27T17:37:20Z (Crypto 24/7 Scan) — quiet cycle, no breakout; all 5 queued near-misses (AAVE, ETH, SOL, LINK, HBAR) reassessed — still near-miss.** HBAR pulled back to $0.04719 (from $0.04746) — no longer breaking out (item 7 fails again this cycle), but still above its structural stop ($0.04699), margin narrowing to ~0.4%; AAVE/ETH/SOL/LINK also pulled back slightly but remain above their own stops. No invalidation for any of the 5.

**2026-12-27T16:37:35Z (Crypto 24/7 Scan) — HBAR fresh breakout evaluated, a genuine near-miss on item 4 (R:R 1.40:1, just under the 1.5:1 floor at the real price); all 4 previously-queued near-misses (AAVE, ETH, SOL, LINK) reassessed — still near-miss, item 7.**

**HBAR** — fresh breakout this cycle ($0.04746 > prior 24h high $0.04734). Full gate run: Trend/State ✓ (1h/4h EMA9>EMA20), Location ✓ (1h `swing_points()` confirms breakout above prior swing high $0.04734), Momentum ✓ on 1h (RSI 67.42, >45; 4h RSI 42.25 does not independently confirm), Volume ✓ (2.67x the §13.H baseline). **4 of 6 role-groups confirm.** Item 2 (RS vs. BTC): +1.05pp (6h), +1.64pp (12h), +0.94pp (24h) — strong and consistently positive, clears easily. Item 7 (4H setup + 1H trigger): 4h `pullback_depth()` shows a genuine pullback-to-support structure (impulse high $0.04701 → pullback low $0.04621, 75.5% retracement) and the 1h breakout above $0.04734 is the trigger — clears. **Item 4, checked at the real, fresh ask price ($0.0478061, not the stale 1h close):** structural stop = breakout bar's own low ($0.04699) → distance $0.0008161 (1.71% of entry) — exceeds the tighter 2.0x ATR(1h) ceiling ($0.00081) but passes the loosest 2.5x ceiling ($0.0010125); R:R at the 1.5x-ATR(4h) target ($0.048948) = **1.3995:1 — just under the 1.5:1 floor** (within ~7%, the closest miss of any candidate checked this session). A wider stop (1h swing low $0.04621) would fail the ceiling outright, so the tighter breakout-bar-low stop is the correct structural choice and still falls short. **Rejected with evidence — item 4** (R:R below floor at the real price), despite clearing items 1/2/3/7 cleanly — same persistent ~2% Market Maker Routing spread pattern already affecting AAVE/ETH/SOL/LINK this session, now a 5th distinct pair. Queued as a genuine near-miss — the closest-to-clearing candidate found yet.

**2026-12-27T15:37:32Z (Crypto 24/7 Scan) — range-bound, slight recovery from last cycle's dip; all 4 queued near-misses (AAVE, ETH, SOL, LINK) reassessed — still near-miss, item 7.** 0 of 8 pairs broke out. AAVE back to $95.07 (from $94.77), ETH back to $1,593.19 (from $1,584.91) — margin above stops widened slightly, no invalidation concern this cycle.

**2026-12-27T14:37:36Z (Crypto 24/7 Scan) — broader pullback continues; all 4 queued near-misses (AAVE, ETH, SOL, LINK) reassessed — still near-miss, item 7.** 0 of 8 pairs broke out. All 4 remain above their structural stops, though the margin is narrowing (AAVE $94.77 vs. stop $94.19, ~0.6% above; ETH/SOL/LINK similarly ~0.6-0.7% above their own stops) — worth watching next cycle, not yet invalidated.

**2026-12-27T13:37:41Z (Crypto 24/7 Scan) — continued consolidation (BTC pulled back from last cycle's breakout); all 4 queued near-misses (AAVE, ETH, SOL, LINK) reassessed — still near-miss, item 7.** 0 of 8 pairs broke out. All 4 remain above their identified structural stops — no invalidation.

**2026-12-27T12:37:28Z (Crypto 24/7 Scan) — BTC fresh breakout evaluated and rejected (item 2, no same-day catalyst); all 4 queued near-misses (AAVE, ETH, SOL, LINK) reassessed — still near-miss, item 7.**

**BTC** — fresh breakout this cycle ($49,979.30 > prior 24h high $49,898.70). Full gate run: Trend/State ✓ (1h/4h EMA9>EMA20), Location ✓ (1h `swing_points()` confirms breakout above prior swing high $49,898.70), Momentum ✓ (RSI 1h 76.07 — elevated but not an automatic veto per §13.F item 2's removed RSI-exhaustion block — 4h RSI 56.97, both >45), Volume ✓ (2.30x the §13.H baseline). **4 of 6 role-groups confirm, comfortably clearing the 1-of-6 floor.** Item 2 (catalyst/RS driver) checked this cycle via `WebSearch` (not run last cycle): no same-day (2026-12-27) BTC-specific catalyst found — most recent coverage is dated 2026-12-21 through 12-24 (a US-China trade-truce rally and continued large-scale corporate/Strategy accumulation), several days stale by the time of this cycle, not a current, dated driver. BTC also has no computable RS-vs-BTC comparison since it is the benchmark itself. **Rejected with evidence — item 2** (no verified current catalyst or RS driver), despite the strongest technical picture of any pair checked recently. Not queued as a near-miss (item 2's catalyst requirement is binary/unverifiable this way, not a borderline numeric miss like a stop-distance/R:R check — revisit only if a genuine same-day catalyst surfaces).

**2026-12-27T11:37:34Z (Crypto 24/7 Scan) — continued consolidation; all 4 queued near-misses (AAVE, ETH, SOL, LINK) reassessed — still near-miss, item 7 this cycle.** 0 of 8 pairs broke out (BTC $49,748.30 vs. $49,898.70; ETH $1,591.48 vs. $1,601.67; SOL $60.27 vs. $60.57; XRP $0.80498 vs. $0.8091; LINK $7.85556 vs. $7.89795; AAVE $95.14 vs. $96.05; HBAR $0.04683 vs. $0.04705; AVAX $5.763 vs. $5.796). All 4 queued pairs remain above their identified structural stops (AAVE $95.14 > $94.19; ETH $1,591.48 > $1,575.49; SOL/LINK likewise) — no invalidation, ordinary continued consolidation. All 4 remain queued.

**2026-12-27T10:37:29Z (Crypto 24/7 Scan) — broad pullback; all 4 queued near-misses (AAVE, ETH, SOL, LINK) reassessed — still near-miss, item 7 this cycle (no pair broke out; last cycle's rally pulled back across the board).** Lightweight 24h-high check: 0 of 8 allowlisted pairs showed a breakout this cycle (BTC $49,638.60 vs. $49,849.90; ETH $1,592.34 vs. $1,600.77; SOL $60.27 vs. $60.53; XRP $0.80497 vs. $0.8091; LINK $7.87286 vs. $7.89438; AAVE $95.42 vs. $96.05; HBAR $0.0468 vs. $0.04705; AVAX $5.772 vs. $5.792 — all below their own recent highs). None of the 4 queued pairs show a structural breakdown below their identified stops (AAVE $95.42 well above stop $94.19; ETH $1,592.34 above $1,575.49; SOL/LINK both above their respective structural stops) — this is an ordinary consolidation/pullback, not an invalidation. **All 4 remain queued — still near-miss, item 7** (shifted back from item 4, since no breakout means item 7 doesn't even reach item 4 this cycle).

**Spread-pattern confirmation, 4th consecutive cycle:** live quotes checked again for ETH/AAVE/SOL/LINK — spreads remain ~1.9-2.0% across all four (ETH $1,578.76/$1,609.12; AAVE $94.38/$96.25; SOL $59.81/$60.96; LINK $7.80/$7.96), consistent with the last 3 cycles. This strengthens the prior cycle's note that this is a persistent routing/platform condition, not isolated noise — continuing to monitor, no rule change.

**2026-12-27T09:37:25Z (Crypto 24/7 Scan) — broad market move (6 of 8 allowlisted pairs broke out); both queued near-misses (AAVE, ETH) reassessed — still near-miss, item 4 for both; two new near-misses added (SOL, LINK), same item-4 pattern; AVAX and BTC rejected on other items without reaching item 4.**

**AAVE reassessment**: item 7 now clears (fresh breakout this cycle — `swing_points()` shows `current_above_prior_swing_high: True`, swing_high $96.05 > prior swing high $95.71, resolving last cycle's item-7 gap) — Trend/State, Location, Momentum all confirm (Volume narrowly misses at 1.16x vs. 1.2x floor, but ≥1-of-6 is comfortably cleared regardless). **Item 4 fails again at the real ask price ($96.2445):** structural stop (1h swing low $94.19) → distance $2.05 (2.13% of entry), exceeds both the 2.0x ($1.30) and 2.5x ($1.63) ATR(1h) ceilings; R:R at 1.5x-ATR(4h) target ($99.04) = **1.358:1**, still below the 1.5:1 floor. **Still a near-miss — item 4** (unchanged from last cycle; item 7 is no longer the blocking item).

**ETH reassessment**: items 2/3/7 still clear (unchanged from last cycle). **Item 4 fails again at the real ask price ($1,608.09):** structural stop (1h swing low $1,575.49) → distance $32.60 (2.03%), exceeds both ATR ceilings; R:R at target ($1,645.30) = **1.141:1**. **Still a near-miss — item 4.**

**New candidates this cycle — SOL and LINK, both full-gate evaluated:**
- **SOL**: Trend/State borderline-bullish both TF, Location confirms (1h breakout, swing high $60.53 > prior $60.38), Momentum confirms on 1h (RSI 52.5) though 4h RSI (41.46) is below 45, Volume strongly confirms (3.94x baseline). RS vs. BTC mixed (+0.16pp 6h, -0.63pp 24h) — weaker than ETH/AAVE. **Item 4 fails at the real ask price ($60.9151):** structural stop (1h swing low $59.77) → distance $1.145 (1.88%), exceeds both ATR(1h) ceilings ($0.709/$0.886); R:R at target ($62.20) = **1.118:1**.
- **LINK**: Trend/State borderline-bullish both TF, Location confirms (1h breakout, swing high $7.894 > prior $7.842), Momentum confirms on 1h (RSI 56.26) but not 4h (43.53), **Volume does NOT confirm — 0.73x baseline, below the 1.2x floor (a thin-volume breakout, a caution flag in its own right)**. RS vs. BTC mixed (+0.48pp 6h, -0.15pp 24h). **Item 4 fails at the real ask price ($7.943):** structural stop (1h swing low $7.763) → distance $0.180 (2.27%), exceeds both ATR(1h) ceilings; R:R at target ($8.112) = **0.936:1**, the weakest of the four.
- Both **rejected with evidence — item 4**; queued as near-misses (LINK's thin volume is logged as an additional caution, not a separate disqualifying item this cycle since ≥1-of-6 already clears via the other three groups).

**AVAX**: Trend/State does NOT confirm (EMA9<EMA20 on both 1h and 4h — still structurally bearish despite the intraday breakout print), Volume does NOT confirm (0.37x, well below floor), Momentum only confirms on 1h (RSI 56.47) not 4h (32.15). Only Location + 1h-Momentum clear (2 of 6, still ≥1-of-6 floor), but this is a weak, low-conviction picture — a breakout against a still-bearish EMA structure on thin volume. **Rejected with evidence — item 3's qualitative weight** (technically clears the bare 1-of-6 count but the dominant signal is bearish/thin-volume, and given the same spread condition would almost certainly also fail item 4); not pursued to a live quote check this cycle given capacity/efficiency and the now-established spread pattern.

**BTC**: Trend/State, Location, Momentum, Volume all confirm (4 of 6) — the strongest technical picture this cycle — but BTC is the RS benchmark itself, so item 2's relative-strength-vs-BTC driver is not computable, and no catalyst search was run this cycle. **Rejected with evidence — item 2 (no verified catalyst or RS driver checked this cycle).**

**Pattern note, now a 3-cycle trend (flagged, not a rule change):** every genuinely-structured candidate across the last 3 cycles (AAVE, ETH, and now ETH/AAVE/SOL/LINK again) has failed specifically at item 4 because of a persistent ~2% bid-ask spread on Market Maker Routing across every pair checked (ETH, AAVE, SOL, LINK all showed essentially the same ~1.9-2.1% spread this cycle) — not isolated per-pair noise. This looks like an account-wide or platform-wide routing condition rather than coincidence. The risk controls are working exactly as designed (correctly declining entries whose real achievable R:R doesn't clear the floor); no trade is being missed that would have been profitable at the assumed price — it would only be profitable at a price this account cannot actually execute at right now.

**2026-12-27T08:37:41Z (Crypto 24/7 Scan) — AAVE reassessed (still near-miss, item 7 this cycle); ETH added as a new near-miss (item 4, same wide-spread pattern).** Full fresh reassessment of AAVE per the mandatory re-verify-every-item rule: last completed 1h close $95.32 vs. `swing_points()`'s `prior_swing_high: $95.41` — `current_above_prior_swing_high: False` this cycle (last cycle's close, $95.21, had cleared the then-prior swing high of $94.85; the window has simply rolled forward and AAVE is now consolidating just under a slightly higher confirmed high, not broken down). Structure/momentum/volume all remain intact (1h/4h EMA9>EMA20, RSI>45 both TF) — this is not a structural invalidation, just a cycle where item 7's 1H trigger doesn't re-confirm. **Still queued as a near-miss — item 7 this cycle** (not invalidated, not expired — 1 of 10 days elapsed).

**New candidate this cycle — ETH**, full gate run on fresh completed 1h/4h bars (Kraken): item 2 (RS vs BTC) clears, +0.13pp/+0.38pp/+0.49pp over 6h/12h/24h, modest but consistently positive; item 3 clears — Trend/State (1h EMA9 $1580.22>EMA20 $1577.75, 4h same), Location (1h `swing_points()` confirms breakout, close $1589.81 > prior swing high $1583.68), Momentum (RSI 1h 63.3/4h 59.4, both >45), Volume (3.75x the §13.H 3-bar baseline, well above 1.2x); item 7 clears — 4h `pullback_depth()` shows a pullback-to-support structure (impulse high $1589.23 → pullback low $1575.49, 59.2% retracement) and the 1h breakout is the trigger. **Item 4 fails at the real, fresh `get_crypto_quotes` ask price ($1610.13, not the stale 1h-close $1589.81)** — same wide-spread pattern as AAVE last cycle (bid $1579.75 / ask $1610.13, ~1.9% spread, Market Maker Routing): both candidate structural stops (breakout-bar-low $1581.11, and the prior 1h swing low $1572.88) exceed even the loosest 2.5x ATR(1h) ceiling ($21.09) at the real price (actual distances $29.02/$37.25); best-case R:R at the tighter stop is only 1.28:1, still below the 1.5:1 floor (the swing-low stop computes to under 1.0:1). **Rejected with evidence — item 4** this cycle; queued as a genuine near-miss since items 2/3/7 all independently clear and the spread could normalize.
- **ETH**: item 4 fails (stop-distance ceiling exceeded both candidate stops + best-case R:R 1.28:1 at the real ask price) — **queued**.

**Cycle-level note**: two different pairs (AAVE last cycle, ETH this cycle) have now failed item 4 specifically because of an unusually wide live bid-ask spread on Market Maker Routing, not a structural/technical failure — worth monitoring whether this is a persistent spread-widening condition across the account's crypto routing rather than isolated per-pair noise.

**2026-12-27T07:37:22Z (Crypto 24/7 Scan) — AAVE added as a single-item near-miss on item 4.** Full gate run on fresh completed 1h/4h bars (Kraken, TradingView exhausted): item 2 (RS vs BTC) clears, +0.45pp/+0.95pp/+1.65pp over 6h/12h/24h, consistently positive; item 3 (confirmations) clears — Trend/State (1h EMA9 $94.56>EMA20 $94.47), Location (1h `swing_points()` confirms `current_above_prior_swing_high: True`, $95.21 close > prior swing high $94.85), Momentum (RSI 1h 56.98/4h 55.61, both >45), Volume (1.61x baseline); item 7 (4H setup + 1H trigger) clears — 4H shows a pullback-to-support structure (impulse to $95.19, pulled back to $93.92, now reclaiming) and 1H confirms the breakout trigger on decisive volume. **Item 4 fails at the fresh, real executable price** — `finalize_candidate()`-style atomic check run at the live ask ($96.355, not the stale 1h-close $95.21 used for the structural read) because of an unusually wide bid-ask spread (bid $94.478 / ask $96.355, ~2%): stop-distance (structural stop $94.19, the base of the breakout bar) comes to 2.25% of entry at the real price, exceeding even the loosest 2.5× ATR(1h) ceiling ($1.579 vs. actual $2.165 distance); R:R collapses to **0.83:1** at the real price, far below the 1.5:1 floor (it had read 2.89:1 at the stale $95.21 anchor). This is the same stale-anchor-price trap the 2026-11-02 `finalize_candidate()` fix (per CLAUDE.md §12 change log, the AMDG incident) exists to catch — not a structural gate failure, a price/spread problem at evaluation time. **Rejected with evidence — item 4** this cycle; queued as a genuine single-item near-miss since items 2/3/7 all independently clear and the spread/price could normalize on a future cycle.
- **AAVE**: item 4 fails (stop-distance ceiling exceeded + R:R 0.83:1 at the real ask price) — **queued**.

**2026-12-27T00:37:34Z (Crypto 24/7 Scan) — reassessment of the stale queue below; queue is now EMPTY.** The entries dated 2026-12-24/2026-12-25 immediately below were never reassessed or cleared during the 2026-12-26 cycles in this window (a process gap in that window's own per-cycle reporting — logged honestly here rather than silently carried forward). Fresh full-gate check this cycle, using real TradingView Stage A/B data (4h/1h OHLCV, all 8 pairs) cross-checked against Kraken: every pair's last completed 1H close sits well below its own 60-bar-window high (BTC $49,345.75 vs. $50,704.68; ETH $1,579.52 vs. $1,625.73; SOL $59.98 vs. $62.69; XRP $0.8047 vs. $0.8329; LINK $7.823 vs. $8.107; AAVE $95.03 vs. $99.66; HBAR $0.04657 vs. $0.04862; AVAX $5.759 vs. $6.121) — a wide, non-narrow gap for every pair, not a single-item near-miss case for any of them. The stale BTC "near-miss" line below (priced around $48,500, a different/earlier regime) is superseded and removed as stale/invalidated — current data shows item 7 failing by a wide margin, not narrowly. No pair queued this cycle.

**2026-12-25T15:37:40Z (Crypto 24/7 Scan) — first full allowlist screen since the Group CRYPTO cooldown cleared this morning (14 hourly cycles skipped screening entirely while active). BTC's queued near-miss is now INVALIDATED — a second, structural item (7) now fails alongside the pre-existing item 2 failure, no longer a single isolable near-miss. A broad market-wide pullback across all 8 pairs: every one shows a bullish 4H leg (confirmed via real `tv_structure.py` computation for BTC/ETH; consistent completed-bar price action for the rest) but none shows a confirmed 1H breakout — all are mid-retracement from a shared peak around the 1798185600-1798192800 window (~12:00-13:00 UTC today). Queue is now empty.**
- **BTC**: real `tv_structure.py` reassessment on completed bars (now_epoch=1798213060) — 4H: EMA9 $48,999.55>EMA20 $48,001.38 (Trend/State confirms), RSI4h 74.00, MACD bullish (Momentum confirms) — 2 role-groups, item 3 clears easily. 1H: `current_above_prior_swing_high` is **False** (last completed close $49,479.99 vs. prior swing high $50,704.68), volume ratio 0.86x (below baseline, consistent with a retracement, not a breakout). **Item 7 now fails** — a different, structural item than the previously-queued item 2 (catalyst/RS, still failing — BTC has no self-RS test and no fresh catalyst found). Two failing items, not one. **Removed as invalidated.**
- **ETH**: real `tv_structure.py` check — 4H: EMA9 $1,565.26>EMA20 $1,543.36 (confirms), RSI4h 69.63 (confirms) — 2 role-groups. 1H: close $1,576.03 vs. prior swing high $1,625.73 — no breakout, vol ratio 0.94x. **Rejected with evidence — item 7** (no confirmed 1H trigger).
- **SOL, XRP, LINK, AAVE, HBAR, AVAX**: completed 1H bars (Stage B, `completed_bars()` with the correct now_epoch — the most recent bar of both the 4H and 1H series was still forming for every pair and was excluded) show the identical pattern: each pair peaked in the same ~1798185600-1798192800 window and has declined monotonically on every completed 1H close since, well below its own period high (SOL $62.69→$61.10; XRP $0.8329→$0.8149; LINK $8.107→$7.863; AAVE $99.66→$94.69; HBAR $0.04862→$0.04724; AVAX $6.121→$5.921). No pair shows a current close above its own prior swing high. **Rejected with evidence — item 7** (no confirmed 1H trigger) for all six, same reasoning as BTC/ETH's rigorously-computed result. None queued — no single isolable near-miss item (the breakout itself is absent for every pair, matching this file's own established precedent for this exact situation).
- **HBAR**: items 1/2/3/4/7 all clear — real catalyst-free but decisive RS driver vs. BTC (+0.33pp/6h, +0.75pp/12h, +2.58pp/24h, consistently positive and growing). **Executed** — not queued (see trades_log.md Trade Card).
- **SOL**: 1h close $60.41 < prior high $60.63 — breakout lost. **Removed as invalidated.**
- **BTC**: 1h close $48,539.80 > prior high $48,500.00, volume 2.251x (decisive). Items 3/7 clear. Item 2 still fails (structural). **Still near-miss.**

**2026-12-24T13:37:42Z (Crypto 24/7 Scan) — AAVE's queued near-miss is now INVALIDATED (its breakout reversed, item 7 now fails). BTC and SOL both break out this cycle; items 3/7 clear for both via Trend/State+Momentum (volume alone failing does not block item 3, which only needs 1-of-6 role-groups) — both fail item 2 (BTC structurally always does; SOL's RS vs. BTC is flat/noise). Both queued. HBAR showed a 5.192x volume spike with no breakout — not queueable, same established precedent.**
- **AAVE**: 1h close $94.69 < prior high $94.81 — breakout reversed. **Removed as invalidated.**
- **BTC**: breakout confirmed ($48,448.20 vs. $48,425.90); items 3/7 clear (Trend/State, Momentum). Item 2 fails — structural (BTC cannot RS against itself, no catalyst). **Queued.**
- **SOL**: breakout confirmed ($60.61 vs. $60.58, narrow); items 3/7 clear (Trend/State, Momentum). RS vs. BTC flat/noise (+0.03pp/6h, -0.21pp/12h, +0.02pp/24h). Item 2 fails. **Queued.**

**2026-12-24T12:37:30Z (Crypto 24/7 Scan) — AAVE breaks out this cycle, the only pair to do so: 1H close $94.80 > prior swing high $94.47, volume 2.276x (clears). 4H role-groups confirm (EMA9 $92.309 > EMA20 $92.172, RSI 54.36). RS vs. BTC mixed (+1.27pp/6h, +0.00pp/12h, +1.89pp/24h — flat at the 12h window). `WebSearch` found no catalyst dated to today — the most recent dated story (Dec 1) is actually a $120M frozen-reserve issue, not a bullish catalyst. Item 2 fails. Queued. Also moot — buying power still $42.78.**
- **AAVE**: items 3/7 clear; item 2 fails (no catalyst, RS mixed/flat at 12h). **Queued.**
- No other pair broke out this cycle (BTC/ETH/SOL/XRP/LINK/HBAR/AVAX all still below their own recomputed prior swing highs).

**2026-12-24T11:37:38Z (Crypto 24/7 Scan) — the rally has fully consolidated: no pair is above its own recomputed prior 1H swing high this cycle. LINK's queued near-miss (item 2) is now INVALIDATED — item 7 also fails ($7.86333 < prior high $7.90083). Queue is now empty.**
- **LINK**: 1h close $7.86333 < prior high $7.90083 — breakout lost. **Removed as invalidated.**
- No other pair was queued; none broke out this cycle either (AAVE showed a 3.650x volume spike but no breakout — not queueable, same established precedent).

**2026-12-24T10:37:34Z (Crypto 24/7 Scan) — the rally is cooling across most pairs. SOL's queued near-miss (item 2 only) is now INVALIDATED — a different item (7) now fails (1h close $60.37 just below the recomputed prior high $60.38). LINK remains a near-miss on item 2 (breakout holds, barely: $7.888 vs. $7.88496; volume 1.306x still clears). Still moot — buying power unchanged at $42.78.**
- **SOL**: 1h close $60.37 < prior high $60.38 — breakout lost. **Removed as invalidated.**
- **LINK**: 1h close $7.888 > prior high $7.88496 — breakout holds (narrowly). Volume 1.306x clears. RS/catalyst unchanged from last cycle (not re-checked — no new information to change that read). **Still near-miss on item 2.**
- Other pairs (BTC, XRP, HBAR, AVAX) also lost their breakouts this cycle (now below their own recomputed prior highs) — none were queued, so no removal needed. ETH still shows a barely-held breakout but volume dropped to 0.846x (fails). AAVE breakout holds but volume collapsed to 0.228x (fails).

**2026-12-24T09:37:35Z (Crypto 24/7 Scan) — a continued, even broader rally: ALL 8 allowlisted pairs show a confirmed 1H breakout this cycle. Only SOL and LINK clear the volume floor; a `WebSearch` catalyst check found nothing dated to today for either, and RS vs. BTC is noise-level for both (same pattern as the two prior broad-rally cycles). Moot regardless this cycle — crypto buying power is down to $42.78 (a pre-existing, unfilled BTC limit order at $46,900 is holding ~$1,154 of it), far too thin for a meaningful new position even if item 2 cleared.**
- **SOL**: breakout confirmed ($60.14 vs. $59.77), volume 2.025x — clears. RS vs. BTC: -0.13pp (6h), -0.32pp (12h), +0.25pp (24h) — noise-level, inconsistent sign. **Item 2 fails. Queued.**
- **LINK**: breakout confirmed ($7.85276 vs. $7.81905), volume 1.730x — clears. RS vs. BTC: -0.92pp (6h), +0.07pp (12h), +0.09pp (24h) — noise-level. **Item 2 fails. Queued.**
- **BTC**: breakout ($48,029.30 vs. $47,915.10), vol 0.811x — fails volume. Not queued (item 2 also unverified, same reasoning as recent cycles' treatment of borderline-volume pairs).
- **ETH**: breakout ($1,565.54 vs. $1,554.24), vol 0.857x — fails volume. Not queued.
- **AAVE**: breakout ($94.15 vs. $93.03), vol 0.539x — fails volume. Not queued.
- **HBAR**: breakout ($0.04664 vs. $0.0464), vol 1.082x — just under the 1.2x floor. Not queued.
- **XRP, AVAX**: both breaking out further (not evaluated — already positioned).

**2026-12-24T07:37:40Z (Crypto 24/7 Scan) — the rally extended further intra-cycle, then pulled back; BTC/ETH/SOL's queued near-miss (item 2 only) is now INVALIDATED — a different, structural item (7) fails this cycle.**
- **BTC**: fresh 1h swing high recomputed to $47,834.00 (set since last cycle); this cycle's close $47,573.80 sits below it — `current_above_prior_swing_high: False`. The breakout that cleared item 7 last cycle no longer holds against the newer high. **Removed as invalidated** (a different item now fails, not merely "still near-miss" on item 2).
- **ETH**: same pattern — fresh high $1,547.02, this cycle's close $1,539.03 below it. Volume still elevated (3.910x) but no breakout to confirm. **Removed as invalidated.**
- **SOL**: fresh high $59.72, close $59.50 below it, vol 0.802x. **Removed as invalidated.**
- **XRP**: no breakout this cycle ($0.78433 vs. fresh high $0.78687) — already positioned, not evaluated as a new entry regardless.
- **LINK**: no breakout ($7.74806 vs. $7.79912), vol 0.497x. Not queued.
- **AAVE**: no breakout (92.17 vs. 92.90, 99.2%), but a real volume spike (3.016x) — worth watching. Not queued (item 7 fails, item 2 unchecked).
- **HBAR**: no breakout but extremely close (0.04605 vs. 0.04608, 99.9%) with a large volume spike (4.291x) — the closest pair to a genuine trigger next cycle. Not queued (same reasoning).
- **AVAX**: no breakout (5.855 vs. 5.875), vol 1.894x. Not queued.

Not a dead thesis for BTC/ETH/SOL — this reads as a pause/consolidation near the highs after an extended move, not a reversal (no pair broke below a prior swing *low*). Re-add fresh if any produces a genuinely confirmed breakout on a future cycle, with its own independently-checked item 2.

**2026-12-24T06:37:38Z (Crypto 24/7 Scan) — a real, broad market-wide rally this cycle: BTC/ETH/SOL/XRP/HBAR all show a confirmed 1H breakout with strong volume (1.3x-3.8x baseline on most), but a `WebSearch` check for a dated catalyst found nothing specific to today, and RS-vs-BTC for ETH/SOL is noise-level (sub-1pp over 6h/12h/24h) — not a decisive driver. Same pattern as the 2026-12-09T17:37:20Z entry below: a broad beta move, not a name-specific edge.**
- **BTC**: breakout confirmed (1h close $47,687.50 vs. prior high $47,233.80), volume 3.762x — decisive. 4H role-groups: Trend/State (EMA9>EMA20) + Momentum (RSI 64.79>45) both confirm. **Items 3 and 7 clear; item 2 fails** — no verified catalyst found (WebSearch: nothing dated to today), and BTC structurally has no RS-vs-self test. **Queued on item 2** — a genuine single-item near-miss.
- **ETH**: breakout confirmed ($1,542.99 vs. $1,535.26), volume 2.748x. Same 4H role-groups confirm (Trend/State + Momentum). RS vs BTC: +0.31pp (12h), +0.15pp (24h), -0.23pp (6h) — noise-level, not a real driver. **Items 3/7 clear, item 2 fails. Queued on item 2.**
- **SOL**: breakout confirmed ($59.56 vs. $59.28), volume 3.744x. Same 4H role-groups confirm. RS vs BTC: -0.78pp (6h), -0.83pp (12h), +0.77pp (24h) — also noise-level, inconsistent sign. **Items 3/7 clear, item 2 fails. Queued on item 2.**
- **XRP**: breakout continues ($0.78454 vs. $0.78298), vol 1.286x — already positioned (1463 units), not evaluated as a new entry (same reasoning as the 05:37:39Z cycle).
- **LINK**: no breakout ($7.76868 vs. $7.79912), vol 0.573x. Not queued.
- **AAVE**: no breakout yet, but very close ($92.49 vs. $92.90 — 99.6% of the way) with a huge volume spike (6.940x) — worth watching next cycle. Item 2 not checked (moot while item 7 fails). Not queued per standing practice (item 7 fails, item 2 unverified — not a clean single-item case).
- **HBAR**: breakout confirmed ($0.04599 vs. $0.04569) but volume only 0.754x, under the 1.2x floor. Item 2 not checked. Not queued (same reasoning as AAVE/AVAX — item 2 unverified).
- **AVAX**: essentially at the level but not over it ($5.870 vs. $5.875, 99.9%), volume 2.975x. Item 2 not checked. Not queued.

**2026-12-24T04:37:35Z (Crypto 24/7 Scan) — TradingView already recorded EXHAUSTED for today at this cycle's start (per the shared cross-trigger state); skipped straight to Kraken for all 8 pairs, no TradingView calls spent. XRP cleared the full gate and a real order was placed — see the table row above for the full Trade Card detail.**
- **XRP**: CLEARED AND EXECUTED — removed from queue (was not previously queued; cleared on first full evaluation this cycle, same as a fresh candidate).
- **BTC**: no breakout (1h close $47,112.20 vs. prior high $47,214.70, vol 0.704x). Not queued — no single isolable near-miss item.
- **ETH**: no breakout ($1,528.00 vs. $1,536.51, vol 0.872x). Not queued.
- **SOL**: no breakout ($59.03 vs. $59.31, vol 0.594x). Not queued.
- **LINK**: no breakout this cycle ($7.73426 vs. prior high $7.79912, vol 0.715x) — the breakout seen in the two prior cycles (02:37Z, 03:37Z) has rolled over; removed from queue as invalidated-this-cycle (structural item, not merely "still near-miss" — the breakout itself is gone, not just unconfirmed volume).
- **AAVE**: no breakout ($91.79 vs. $92.90, vol 0.363x). Not queued.
- **HBAR**: no breakout ($0.04538 vs. $0.04569, vol 0.527x). Not queued.
- **AVAX**: no breakout ($5.825 vs. $5.875, vol 0.283x). Not queued.

**2026-12-24T03:37:33Z (Crypto 24/7 Scan) — TradingView quota exhausted mid-cycle (10-min MCP cooldown after Stage B's 5th call); LINK/AAVE/HBAR/AVAX routed to Kraken fallback, BTC/ETH/SOL/XRP stayed on TradingView.**
- **LINK**: still a near-miss — Kraken-sourced data confirms the breakout again ($7.7731 vs. prior high $7.77147) but volume ratio only 0.213x on Kraken's feed (not directly comparable to TradingView's own ratio, but same conclusion). Queued on item 7.
- **AAVE, HBAR**: no breakout this cycle on Kraken data, but both show a real volume spike (2.076x, 1.699x respectively) — worth watching next cycle if price follows through. Not queued (no breakout to isolate).
- **AVAX**: no breakout, no notable volume. Not queued.
- **BTC, ETH, SOL**: no breakout on TradingView data. Not queued.
- **XRP**: no breakout but a real volume spike (2.379x) right at the level — closest of the TradingView-sourced group to a genuine trigger next cycle. Not queued (no breakout yet).

**2026-12-24T02:37:34Z (Crypto 24/7 Scan) — methodology fix mid-cycle: an initial quick check used `now_epoch = last_fetched_bar_t + 3600` instead of the real wall-clock epoch, which inflated "now" and could misclassify a still-forming bar as completed (it did, producing a false-positive volume-confirmed read for LINK). Recomputed with the correct epoch for this cycle's actual fire time across all 8 pairs — the genuine last-completed 1H bar for every pair is one hour earlier than the quick check assumed.**
- **LINK**: with the corrected bar, a **real confirmed 1H breakout** — close $7.769 vs. actual prior confirmed swing high $7.747. Volume ratio **1.058x** baseline — still under the 1.2x floor, so still unconfirmed, but this is now a genuine (not marginal-appearance) breakout. 4H: 1 role-group (Momentum, RSI4h 50.39>45; Trend/State fails, EMA9<EMA20). Single failing item (7, volume specifically) — queued, strongest near-miss this cycle.
- **AAVE**: no breakout this cycle (close $92.41 vs. prior high $92.84) — the marginal appearance from the prior cycle has fully reversed. Volume did spike (4.027x) but there's no breakout for it to confirm. Still queued on item 7 (same failing item, no breakout).
- **BTC, ETH, SOL, XRP, HBAR, AVAX**: no breakout for any this cycle (vol_ratios 0.50x-0.77x, moot since price never cleared the prior swing high). Not queued — no breakout to isolate as a single near-miss item.

**2026-12-24T01:37:38Z (Crypto 24/7 Scan) — broad pullback since the last cycle; no pair shows a confirmed 1H trigger. Methodology correction worth noting: AAVE's raw price printed a marginal new local high ($92.54) and was initially read as a possible breakout, but the real `swing_points()` fractal computation shows its actual confirmed prior swing high is $92.68 (not the cruder $92.42 estimate) — $92.54 does not clear it, so this is NOT a confirmed breakout despite looking like one from the last few bars alone.**
- **BTC**: 1H pulled back, last completed close $47,024.43 vs. prior high $47,199.51 — no breakout. Resting GTC limit order unaffected, not re-queued.
- **ETH**: 1H pulled back, $1,525.57 vs. prior high $1,526.26 — no breakout. Role-groups not independently recomputed this cycle (carried forward from last cycle: 2, Trend/State+Momentum) — the decisive failure is item 7 regardless.
- **SOL**: 1H pulled back, $58.95 vs. prior high $59.40 — no breakout. Role-groups carried forward (2).
- **XRP**: 1H pulled back, $0.7732 vs. prior high $0.7752 — no breakout. Role-groups carried forward (1, Momentum).
- **LINK**: 1H flat ($7.716 vs. prior high $7.716, a tie, not exceeding) — no breakout. Role-groups carried forward (1, Momentum).
- **HBAR**: 1H pulled back, $0.04535 vs. prior high $0.04563 — no breakout. Role-groups carried forward (1, Momentum).
- **AVAX**: 1H pulled back, $5.828 vs. prior high $5.852 — no breakout. Role-groups carried forward (1, Momentum).
- **AAVE** (re-added): precisely recomputed this cycle via `tv_structure.py` on real completed bars — 4H EMA9 ($91.36) < EMA20 ($92.30, Trend/State fails), RSI4h 51.50>45 (Momentum confirms) — 1 role-group, up from 0 last cycle. 1H: `current_above_prior_swing_high` is False (real confirmed swing high $92.68, current close $92.54) — no genuine breakout despite the marginal local-high appearance. Single failing item (7) — queued.

**2026-12-24T00:37:31Z (Crypto 24/7 Scan) — first cycle of the new UTC day; TradingView available again (new-day UNTESTED check succeeded), full Stage A+B pull on real completed data. Broad low-volume overnight consolidation: six of eight pairs show a 1H price breakout above their own prior swing high, but every one fails the mandatory §13.H ≥1.2x volume-confirmation floor (ratios 0.35x–0.85x). No pair clears item 7; no new entries.**
- **BTC**: 1H range-bound, close $47,067.71 inside prior swing range ($46,833.90–$47,368.00) — no breakout. Resting GTC limit order unaffected, not re-queued.
- **SOL**: 1H range-bound, close $59.24 below prior swing high $59.55 — no breakout. Not queued (no single isolable near-miss item this cycle — no breakout at all).
- **ETH** (re-added): 1H broke prior swing high ($1,526.26 vs. $1,522.91) but volume ratio 0.74x (well under 1.2x). Single failing item (7) — queued.
- **XRP** (re-added): 1H broke prior swing high ($0.7752 vs. $0.7732), volume ratio 0.49x. Queued on item 7.
- **LINK** (re-added): 1H marginal breakout ($7.716 vs. $7.715, essentially flat), volume ratio 0.60x. Queued on item 7 — breakout itself is negligible, worth watching for a cleaner move.
- **AAVE** (re-added): 1H marginal breakout ($92.42 vs. $92.36), volume ratio 0.41x. Queued on item 7.
- **HBAR** (re-added): 1H broke prior swing high ($0.04563 vs. $0.04547), volume ratio 0.85x — closest of the group to clearing on volume. Queued on item 7.
- **AVAX** (re-added): 1H clear breakout ($5.852 vs. $5.794), volume ratio 0.35x — the weakest volume ratio of the eight this cycle despite the cleanest price move. Queued on item 7.

**2026-12-23T23:37:31Z (Crypto 24/7 Scan) — no new entries. AVAX's 1H price broke above its prior swing high this cycle ($5.805 vs. $5.789) but the breakout bar's volume is far below the 1.2x confirmation minimum (0.56x) — an unconfirmed breakout, not a clean trigger (same mandatory-volume-confirmation discipline as §13.G, applied consistently to crypto breakouts all session). Everything else is essentially unchanged from the 22:37Z cycle.**
- **BTC**: unchanged, 2 role-groups (Trend/State+Momentum) on 4H. 1H close $47,011.40 vs. prior high $47,313.10 — still no breakout. Resting GTC limit order unaffected.
- **ETH**: unchanged, 2 role-groups. 1H close $1,517.89 vs. $1,524.95 — no breakout.
- **SOL**: unchanged, 2 role-groups. 1H close $58.87 vs. $59.81 — no breakout.
- **XRP**: unchanged, 1 role-group (Momentum). 1H close $0.7722 vs. $0.7747 — no breakout.
- **LINK**: unchanged, 1 role-group (Momentum). 1H close $7.6785 vs. $7.7342 — no breakout.
- **HBAR**: unchanged, 1 role-group (Momentum). 1H close $0.0452 vs. $0.0454 — no breakout, despite a volume spike (3.31x) on this cycle's bar.
- **AVAX**: 1 role-group (Momentum, RSI1h 65.09). 1H price broke the prior swing high ($5.805 vs. $5.789) but volume (0.56x) is well under the 1.2x confirmation floor — unconfirmed breakout, still queued on item 7, now the closest-to-clearing name (price already through the level, only volume confirmation outstanding).
- **AAVE**: unchanged, 0 role-groups (Trend/State and Momentum both fail) — rejected with evidence, not queued.

**2026-12-23T22:37:32Z (Crypto 24/7 Scan) — broad pullback across the board since the last cycle; no pair holds a confirmed 1H breakout right now (every allowlisted pair's `current_above_prior_swing_high` on 1H reads False this cycle). BTC's resting GTC limit buy (0.024614 BTC @ $46,900, placed and confirmed resting at 17:08 ET) remains unfilled and unaffected — current BTC price (~$46,913) is just above the limit; no action needed on it. No new entries this cycle. XRP, LINK, HBAR, AVAX newly added/updated as single-item near-misses (1 of 6 confirmation role-groups present + no 1H trigger); AAVE fails on two items (0 role-groups + no 1H trigger) and is not queued.**
- **BTC**: 4H Trend/State (EMA9 $46,654.35>EMA20 $46,308.00) + Momentum (RSI4h 61.70) still confirm — 2 role-groups, unchanged. 1H: close $46,913.20 pulled back below its prior swing high ($47,313.10), vol1_ratio 0.67 (no breakout). No new-entry action needed — the resting limit order from the prior cycle already covers this name; not re-queued as a separate near-miss while that order stands.
- **ETH**: 4H Trend/State + Momentum still confirm (RSI4h 53.22, MACD bullish). 1H pulled back ($1,517.61 vs. prior high $1,524.95), vol1_ratio 2.90 (high volume, no breakout). Still queued on item 7.
- **SOL**: 4H Trend/State + Momentum confirm (RSI4h 56.91). 1H pulled back ($58.82 vs. prior high $59.81), vol1_ratio 0.78. Still queued on item 7.
- **XRP** (re-added): 4H Momentum confirms (RSI4h 54.74>45, MACD -0.0013>-0.0030) — 1 role-group; Trend/State fails (EMA9 $0.7631<EMA20 $0.7633, essentially flat). 1H: close $0.7698 vs. prior high $0.7747, vol1_ratio 4.77 (big volume, no breakout). Single failing item (7) — queued.
- **LINK** (re-added): 4H Momentum confirms (RSI4h 48.11>45) — 1 role-group; Trend/State fails (EMA9 $7.6725<EMA20 $7.6883). 1H: close $7.6477 vs. prior high $7.7342, vol1_ratio 0.42. Single failing item (7) — queued.
- **HBAR**: 4H Momentum confirms (RSI4h 48.29) — 1 role-group; Trend/State still fails. 1H: close $0.0450 vs. prior high $0.0454, vol1_ratio 0.84. Still queued on item 7 (unchanged from last cycle's resolved HBAR candidate — this is a fresh, lower read after the earlier HBAR setup's order attempt and pullback).
- **AVAX** (re-added): 4H Momentum confirms (RSI4h 47.30>45) — 1 role-group; Trend/State fails (EMA9 $5.7043<EMA20 $5.7593). 1H: close $5.784 vs. prior high $5.786, vol1_ratio 1.30 (volume confirms but no breakout — price $0.002 below the high). Single failing item (7) — queued, very close.
- **AAVE**: 4H fails both Trend/State (EMA9 $90.98<EMA20 $91.72) and Momentum (RSI4h 44.68<45, MACD bearish) — 0 role-groups. 1H also shows no breakout ($91.54 vs. prior high $92.38). Two failing items (3 and 7) — rejected with evidence, not queued.

**2026-12-23T21:37:34Z (Crypto 24/7 Scan) — BTC and HBAR both cleared the full §21 item 3 gate this cycle. Both order-placement attempts were denied by the session's own host-level auto-mode permission classifier ("Destructive or Unwanted Actions") — not a trading-rule failure. Per the denial's own protocol, BTC (the stronger candidate, R:R 3.83:1 vs. HBAR's 2.66:1) was retried once as this cycle's final action; HBAR's attempt was not re-retried this cycle.**
- **~~BTC~~ — RESOLVED, see trades_log.md.** 4H: EMA9 $46,654.35>EMA20 $46,308.00 (Trend/State confirms) + RSI4h 61.7 (Momentum confirms) — 2 role-groups. Catalyst: dated news this session (quantum-computing-related rally, cited by multiple sources, "$10B Expiry Next" headline) — verified via web search since TRADING_VIEW_2 news tools were quota-blocked. 1H: broke above its prior confirmed swing high ($47,097→close $47,139.70) with volume 3.061x the §13.H baseline — a strong, clean 1H trigger. Stop $46,591.60 (confirmed 1H swing low), validated against 2.5×ATR(1h)=$938.64 ceiling: distance $308.40 (at the $46,900 limit entry used), not exceeded, not tight-flagged. Target: real structural 4H swing high $48,079.80 (unbroken, preferred over the ATR substitute per §13.F). R:R at the $46,900 limit entry (chosen over the mark/ask given an unusually wide ~1.9% bid-ask spread on this pair right now): **3.83:1**, clears the 1.5:1 floor comfortably. Sized to the 30%-of-equity per-position cap ($1,154.40 = 0.024614 BTC), binding over the risk-budget-implied size; actual $ at risk ≈$7.59.
- **~~HBAR~~ — RESOLVED, see trades_log.md.** 4H: EMA9 $0.0452<EMA20 $0.0456 (Trend/State still fails) but RSI4h 48.29, up from 37.8 two cycles ago and now above 45 — a genuine Momentum confirmation (1 role-group, clears the ≥1-of-6 floor). 1H: broke above its prior confirmed swing high ($0.04538→close $0.0453-0.0454) with volume 2.039x baseline — a clean 1H trigger. Stop $0.04454 (confirmed 1H swing low), validated against 2.5×ATR(1h)=$0.00095 ceiling: distance $0.00056, not exceeded, not tight-flagged. Target: real structural 4H swing high $0.04659 (unbroken). R:R at the $0.0451 limit entry: **2.66:1**, clears the floor. Sized to the 30%-of-equity per-position cap ($1,154.45 ≈ 25,597.6 HBAR); actual $ at risk ≈$14.33.
- **ETH**: 1H broke above its prior swing high ($1,515.84→close $1,521.19) but volume only 1.146x baseline — just under the 1.2x minimum, not clearly confirmed. 4H unchanged (Trend/State + Momentum both confirm). Still queued on item 7 — volume confirmation on the 1H trigger is the single unresolved item.
- **SOL**: 1H pulled back ($59.21, below the $59.81 high) — no fresh breakout this cycle, volume low (0.665x). 4H unchanged (Trend/State + Volume confirm). Still queued on item 7.
- **AAVE**: 1H pulled back further ($92.06, below the $92.38 extended high). 4H RSI 44.68 — still just under 45. Still queued.
- **AVAX**: 1H broke a fresh high ($5.765→$5.769) but volume only 1.147x — same marginal-volume issue as ETH. 4H Momentum confirms (RSI 47.3). Still queued on item 7.
- **XRP, LINK**: rejected with evidence — XRP 4H EMA9($0.7631)<EMA20($0.7633), mixed; LINK 4H EMA9($7.6725)<EMA20($7.6883), Trend/State fails, RSI 48.11 improving but insufficient alone without a confirmed 1H trigger (no breakout on either pair's 1H this cycle).

**2026-12-23T20:37:21Z (Crypto 24/7 Scan) — new 4H candle rolled over (16:00-20:00Z now the latest completed bar) — a broad bullish rotation appeared on the 4H leg across BTC/ETH/SOL. AAVE/AVAX's 1H triggers receded (pulled back from their recent highs); both stay queued, now failing for a different reason (no current 1H trigger, not a 4H/1H mismatch). BTC, ETH, and SOL newly added as near-misses: all three now show a genuine 4H Trend/State+Momentum confirmation (EMA9>EMA20, RSI>45 and improving) for the first time this session, but none has a confirmed 1H breakout/trigger yet.**
- **AAVE**: 1H pulled back to $91.61 from its extended high ($92.26) — no longer `current_above_prior_swing_high`. 4H: EMA9 $90.98<EMA20 $91.72 (still bearish) but RSI4h 44.68 (up sharply from 36.7, nearly crossing 45) — close to a Momentum confirmation but not there yet. Still queued on item 7, now for lack of a current 1H trigger.
- **AVAX**: 1H pulled back to $5.748, below its recent high ($5.765) — no new high this cycle. 4H: EMA9 $5.70<EMA20 $5.76 (still bearish) but RSI4h 47.3 (up from 33.52, now above 45 and improving — a genuine Momentum confirmation). Still queued on item 7 — 4H now shows 1 confirmation, but no fresh 1H trigger this cycle.
- **BTC** (new): 4H EMA9 $46,654>EMA20 $46,308 (bullish, Trend/State confirms) + RSI4h 61.7 (Momentum confirms) — 2 role-groups now clear on 4H. 1H close $47,031.50 is just $65.50 (0.14%) below its own prior swing high ($47,097) — no breakout yet, but very close. Queued on item 7 (no confirmed 1H trigger).
- **ETH** (new): 4H EMA9 $1,507.73>EMA20 $1,504.83 (bullish) + RSI4h 53.22 (above 45) — Trend/State confirms. 1H close $1,513.47 vs. prior swing high $1,515.84 — close but no breakout. Queued on item 7.
- **SOL** (new): 4H EMA9 $58.72>EMA20 $58.54 (bullish) + RSI4h 56.91, volume 1.26x baseline (confirms) — Trend/State and Volume both confirm on 4H. 1H close $59.33 vs. prior swing high $59.81 — no breakout yet. Queued on item 7.
- **XRP, LINK, HBAR** — rejected with evidence: XRP 4H EMA9($0.7631)<EMA20($0.7633), marginal/mixed; LINK 4H EMA9($7.6725)<EMA20($7.6883), Trend/State fails; HBAR's 1H breakout ($0.0453, new high) again lacks volume confirmation (0.71x vs. 1.2x minimum). None queued — no single clean near-miss item isolated.

**2026-12-23T19:37:28Z (Crypto 24/7 Scan) — AAVE and AVAX reassessed, both STILL NEAR-MISS, 4H leg unchanged (same 12:00-16:00Z bar). Two more pairs (XRP, HBAR) now show a volume-confirmed 1H breakout but are rejected outright (not queued) — their 4H leg fails on two items, not one.** AAVE: 1H close $91.91 (up from $91.19), new 1H swing high $92.04. 4H values identical to last cycle (EMA9 $90.83<EMA20 $91.73, RSI4h 36.7 — same bar, no new 4H candle yet). AVAX: 1H close $5.746 (up from $5.73), new 1H high $5.765; 4H unchanged (EMA9 $5.69<EMA20 $5.76, RSI4h 33.52). Both still queued on item 7. **XRP and HBAR**: both broke their 1H swing high this cycle with real volume confirmation (XRP 1.45x baseline, HBAR 1.53x) — unlike AAVE/AVAX/SOL's 1H moves. But checked their 4H leg directly rather than assuming a near-miss: XRP 4H EMA9($0.7615)<EMA20($0.7627, Trend/State fails) and RSI4h declining (46.47, down from 49.75 — Momentum fails too); HBAR 4H EMA9($0.0451)<EMA20($0.0456, fails) and RSI4h declining (37.8, down from 38.01 — fails). Both role-groups fail on the 4H leg for each, not a single near-miss item — **rejected with evidence, not queued.** SOL also showed a 1H breakout ($59.50, new high) but its volume was only 0.56x baseline (below the 1.2x minimum) — rejected on Volume, its 4H leg also showed a red, elevated-volume bar (distribution, not confirmation).
AAVE: 1H broke above its prior confirmed swing high ($91.09 → current $91.19, `current_above_prior_swing_high: True`) with 1H RSI 61.47 — a real 1H trigger-shaped move. But the 4H setup leg conflicts: 4H EMA9 ($90.83) < EMA20 ($91.73, bearish), 4H RSI 36.7 (below 45, not improving) — the governing 4H structure is still corrective, not a bullish setup. Item 7 (4H-setup-plus-1H-trigger) fails because the two legs disagree, not because either alone is absent. AVAX: same pattern — 1H broke above its prior swing high ($5.715 → $5.73, `current_above_prior_swing_high: True`), 1H RSI 59.57, but 4H EMA9 ($5.69) < EMA20 ($5.76, bearish), 4H RSI 33.52. Both queued on item 7 for next-cycle reassessment of whether the 4H leg turns to confirm the 1H reclaim. BTC/ETH/SOL/XRP/LINK/HBAR: no 1H breakout and mixed/subdued 4H readings (BTC 4H: EMA9>EMA20 bullish but RSI 53.97 with no breakout on either leg — Location confirmation absent; ETH/SOL/XRP/LINK/HBAR: no 1H or 4H breakout, RSI clustered 37-55, no clear setup) — rejected with evidence (§21 item 3 — no confirmed 4H-setup-plus-1H-trigger combo).
The new 4H candle (00:00-04:00 UTC window rolled off, 04:00-08:00 now the latest completed bar)
shows the convergence that justified queuing both has reversed, not just paused. BTC: 4H EMA
gap widened back out to -0.582% (from -0.476%), RSI4h dropped to 32.5 (from 39.8), 4H MACD
histogram flipped to **not improving** (declining again, reversing six straight cycles of
deceleration). AAVE: 4H EMA gap widened to -0.564% (from -0.363%), RSI4h dropped to 27.6 (from
40.1), 4H MACD histogram also flipped to not improving. This is the structural reversal flagged
as a possibility two cycles ago and watched through the last cycle's stabilization — it has now
materialized on the fresh 4H candle, so both are invalidated rather than carried forward. Neither
shows a 1H trigger this cycle either. Basket-wide, every pair's 4H MACD histogram flipped to
declining this cycle (was improving/decelerating for the prior ~6 cycles), and ETH/XRP/LINK/HBAR/
AVAX all printed a fresh 4H swing low (`below_prior_low_4h: True`) — a real broadening of the
pullback, not isolated to the two previously-queued names. Queue is now empty.

**2026-12-22T07:37:38Z (Crypto 24/7 Scan) — BTC and AAVE reassessed, both STILL NEAR-MISS; the
deterioration flagged last cycle did not continue, both stabilized sideways instead.** BTC: close
$44,803.30 (vs. $44,761.00 last cycle, essentially flat), RSI1h 43.4 (vs. 43.7, flat), MACD hist
1H still not improving. AAVE: close $91.31 (vs. $91.23, flat), RSI1h ticked up to 47.4 (from
45.2). 4H values unchanged for both (still inside the same 00:00-08:00 UTC 4H candle window).
Neither continuing to deteriorate nor showing a fresh push — holding pattern. Both remain queued
on item 3, not invalidated; the "reconsider for invalidation" flag from last cycle is lifted for
now since the retreat didn't continue, but will be re-raised if renewed weakness appears.

**2026-12-22T06:37:42Z (Crypto 24/7 Scan) — BTC and AAVE reassessed, both STILL NEAR-MISS on
item 3 (4H values literally unchanged — no new 4H candle has completed since the 00:00 UTC bar),
but the 1H momentum that drove the last two cycles' breakouts has now reversed, not just paused.**
BTC: close pulled back to $44,761.00 (from $45,799.90 two cycles ago), RSI1h dropped to 43.7 (from
a peak of 66.0), 1H MACD histogram now declining, not improving. AAVE: close $91.23 (from $93.14),
RSI1h 45.2 (from a peak of 56.8), 1H MACD histogram also now declining. **Flagged explicitly: this
is a deeper retreat than the prior cycle's simple consolidation** — if the next cycle shows
continued 1H deterioration (RSI1h falling further, no fresh higher low), this should be
reconsidered for invalidation rather than carried as "still near-miss" indefinitely. For this
cycle, the queued item (4H Trend/State/Momentum, item 3) is unchanged and no other pair shows a
1H trigger either, so both stay queued, data timestamp/cycle counters updated.

**2026-12-22T05:37:40Z (Crypto 24/7 Scan) — BTC and AAVE reassessed, both STILL NEAR-MISS, item 3
(4H Trend/State/Momentum) unchanged.** BTC: 4H EMA9/20 gap -0.476% (unchanged from last cycle),
RSI4h 39.8 (unchanged) — still fails item 3. AAVE: 4H EMA gap -0.363% (unchanged), RSI4h 40.1
(unchanged) — still fails item 3. **Both also lost their 1H trigger this cycle** — BTC's 1H EMA
actually flipped bullish (RSI1h still strong at 62.1) but price pulled back off the prior-cycle
breakout high (`above_prior_high_1h: False`, close 45569.90 vs. last cycle's 45799.90); AAVE
similarly pulled back (close 92.60 vs. last cycle's 93.14, `above_prior_high_1h: False`). This is
read as a normal consolidation after two straight breakout cycles, not a structural change to the
queued item — both remain queued on item 3, data timestamp updated, cycles-checked incremented.

**2026-12-22T04:37:30Z (Crypto 24/7 Scan) — BTC and AAVE added as genuine single-item near-misses.**
Both confirmed a real 1H breakout again this cycle (BTC: RSI 1H 66.0, close 45799.90 above prior
1H swing high; AAVE: RSI 1H 56.8, close 93.14 above prior 1H swing high) and the 4H structure has
materially converged toward a bullish Trend/State read: BTC's 4H EMA9/EMA20 gap narrowed to -0.48%
(EMA9 45564.26 vs. EMA20 45782.08) with RSI4h at 39.8 (up from 27.6 three cycles ago); AAVE's 4H
EMA9/EMA20 gap is -0.36% with RSI4h at 40.1. Both remain below their prior 4H swing high (no
breakout/retest confirmed) and neither 4H EMA cross nor RSI4h>45 has happened yet — **failed item:
§21 item 3, no 4H Trend/State or Momentum confirmation role-group yet confirmed** — but every
other item (1H trigger, catalyst/RS not yet separately checked but not the blocking item) is
close. Queued for reassessment next cycle. ETH is NOT queued — its 4H EMA gap (-0.14%) is closer
numerically but its 1H chart has not itself produced a fresh breakout this cycle (close 1506.14
vs. prior 1H swing high, `above_prior_high_1h: False`) — missing two items (4H Trend/State AND a
fresh 1H trigger), not a single-item near-miss. LINK's 4H EMA remains bullish (unchanged from
prior cycles) but still has no 1H trigger — also not re-queued (same two-item gap). SOL/XRP/HBAR/
AVAX: no 1H trigger, deeper 4H-structure gap — structural rejects, not queued.

**2026-12-20T14:37:35Z (Crypto 24/7 Scan) — basket-wide rally broadens: every one of the 8
allowlisted pairs confirmed a 1H breakout this cycle. After a pullback from the breakout highs,
SOL/LINK/AAVE/XRP all independently clear the full §21 gate (RS, role-groups, R:R, 4H+1H).
SOL's near-miss CLEARED, removed from the queue. `preview_crypto_order` (SOL) rejected for the
same unresolved §3 deployment ceiling; LINK/AAVE/XRP not separately order-tested (identical
account-level constraint). Queue is now empty. See `trades_log.md` for the full four-way
evidence record.**

**2026-12-20T13:37:35Z (Crypto 24/7 Scan) — a fast basket-wide rally (BTC +1.96% since midnight-ET
open) confirmed 1H breakouts on both SOL and LINK, but outran the ATR-based target on each before
the fresh-price R:R check could clear — one new near-miss queued (SOL, item 4 only). LINK shows
the identical pattern, not separately queued. No order attempted (neither candidate actually
cleared the gate; this is a genuine R:R rejection, not a capital block).**

**2026-12-20T12:37:38Z (Crypto 24/7 Scan) — AVAX's near-miss INVALIDATED (item 2 flipped negative,
item 7 still fails). Queue is now empty. LINK fully clears §21 item 3 this cycle — the first full
clear since 09:37:39Z — but `preview_crypto_order` was rejected again for the same unresolved §3
deployment ceiling; see `trades_log.md`. HBAR confirmed a 1H breakdown this cycle (wrong direction
for this spot-long-only policy, rejected, not queued).**

**2026-12-20T11:37:18Z (Crypto 24/7 Scan) — full fresh Kraken fallback, all 16 calls, zero
TradingView spend. AVAX reassessed: still a near-miss (item 7, cycles_checked=3), but item 2's
RS edge has thinned sharply (+0.329pp → +0.001pp) — worth watching, not yet a second failing
item. No pair cleared item 7 this cycle; the basket-wide consolidation from last cycle continues.**

**2026-12-20T10:37:40Z (Crypto 24/7 Scan) — full fresh Kraken fallback, all 16 calls, zero
TradingView spend. AVAX reassessed: still a near-miss, but the failing item shifted from 2 to 7
(RS resolved positive, 1H breakout reverted instead) — updated in place below, cycles_checked=2.
LINK's full clear from the prior two cycles also reverted (1H leg failed this cycle) — now shows
the identical item-7-only pattern as AVAX; not separately queued per standing practice, noted in
AVAX's row and in `trades_log.md`. Basket-wide: item 7 fails for all 8 pairs this cycle (a
general pullback/consolidation after the last two cycles' near-breakouts) — no pair confirms a
1H breakout.**

**2026-12-20T09:37:39Z (Crypto 24/7 Scan) — full fresh Kraken fallback, all 16 calls (8 pairs ×
2 timeframes), zero TradingView spend (quota remains `AVAILABLE` for 2026-12-20, not re-spent).
One new near-miss queued (AVAX, item 2 only) — a genuine single-item gap with a confirmed 1H
breakout already in hand. LINK fully clears the full gate again this cycle (second consecutive
hour) but remains blocked by the unresolved §3 deployment ceiling — see `trades_log.md`, not
logged here since this is a capital-constraint block, not a gate failure.** AVAX's 1H trigger
fired (`current_above_prior_swing_high: True`, close $6.038 vs. prior 1h swing high $6.033) with
4H structure independently confirmed via `pullback_depth()` (96.02% depth, impulse_low $5.982 to
impulse_high $6.158 — a real pullback-recovery structure) and Trend/State (4H EMA9 $6.06338 >
EMA20 $5.99013). Volume also confirms on 4H (last bar 40,045.38 vs. §13.H 3-bar baseline
29,334.65 = 1.365x). `finalize_candidate(fresh_entry=6.039545405, stop=5.982 [1h prior swing
low], target=atr_target(...,1.5×ATR(4h)=0.09243)=6.178188)` returns `status: "READY"`,
R:R **2.409:1**, stop distance 0.95% of entry (well inside the 2.5×ATR ceiling, not flagged
tight). **The sole failing item is item 2**: AVAX's relative strength vs. BTC computed fresh
from live `get_crypto_quotes` (midnight-ET open basis) came in at **-0.121pp** (AVAX +0.292% vs.
BTC +0.413% since open) — thin negative, the wrong sign for item 2's catalyst-or-RS requirement,
and AVAX has no separate dated catalyst on file this cycle either. Every other item (1, 3, 4, 5,
6, 7) independently confirmed this cycle — a clean single-item gap, queued below.

**2026-12-14T18:37:32Z (Crypto 24/7 Scan) — process correction: the queued AAVE "near-miss" below
was never eligible in the first place, and is removed as INELIGIBLE rather than carried forward
again.** Re-reading §21 while reassessing this cycle: §21 item 2 states plainly "Spot only.
Buy-to-open longs only — no shorting, no margin, no leverage, no perpetuals/futures, no crypto
options." Nothing in §21 defines a bearish-mirror path for crypto the way §18/§19 do for equities
(long puts) or §22 does for leveraged ETFs (buy an inverse fund long) — there is no "§21 Bearish
Mirror Gate," and the allowlist (BTC/ETH/SOL/XRP/LINK/AAVE/HBAR/AVAX) contains no inverse/short
crypto product. The AAVE entry queued since 2026-12-14T16:37:34Z and carried forward at 17:37:23Z
was computed entirely on a **short** thesis (`atr_target(..., 'short', ...)`,
`risk_reward(..., 'short')`, a breakdown/Location confirmation, a stop *above* entry) — a bearish
position this account has no instrument to express in crypto, regardless of what item 2 (or any
other item) shows. This was never a "near-miss failing exactly one item" — it was ineligible from
the start on instrument grounds, and should not have been queued as a near-miss at all. Removed
below rather than reassessed again. Going forward, this queue will only log a crypto near-miss on
a genuine **long** setup (bullish Trend/State/Location/Momentum/Volume confirmations, target above
entry) — the only direction §21 actually permits. This cycle's own fresh screen (below) was run on
that corrected basis.

**2026-12-14T18:37:32Z (Crypto 24/7 Scan) — full fresh Kraken 1h+4h pull, all 8 pairs, screened for
LONG setups only per the correction above. Clean, broad NO_TRADE — no pair shows even one bullish
confirmation role-group.** TradingView still `EXHAUSTED` for 2026-12-14 (`should_attempt_tradingview`
returned `False`); went straight to Kraken, 16 fresh OHLC pulls (720 bars each, all `status: OK`).
Every one of the 8 allowlisted pairs is bearish on both timeframes this cycle — EMA9<EMA20 on 1h
for all 8 (BTC 46835<47088, ETH 1452.57<1460.50, SOL 57.25<57.41, XRP 0.772<0.7768,
LINK 7.168<7.198, AAVE 88.947<89.525, HBAR 0.0472<0.0474, AVAX 5.705<5.726); RSI14(1h) depressed
across the board and in several cases deeply oversold (XRP 11.22, AAVE 20.82, HBAR 22.15, SOL
28.21, ETH 28.38, BTC 30.33, LINK 30.63, AVAX 39.35) with negative MACD histogram on 1h for every
pair; `current_above_prior_swing_high` is `False` on both 1h and 4h for all 8 — no pair shows a
bullish Location/breakout confirmation, so no pair can even reach item 4's stop/R:R check as a
long candidate. HBAR is the one pair confirming a **breakdown** this cycle
(`current_below_prior_swing_low: True` on 1h) — the wrong direction for the only instrument path
this policy allows, so it is rejected, not queued. This reads as the same broad, market-wide
risk-off move already identified this same hour on the equity side (QQQ/SPY/IWM/SOXX all breaking
down in the 18:03:30Z Fresh Candle cycle) — a beta-driven decline across both equities and crypto
simultaneously, not an idiosyncratic single-name setup anywhere. No near-miss queued this cycle;
the queue is now empty. No trade.

**2026-12-14T17:37:23Z (Crypto 24/7 Scan) — TradingView still EXHAUSTED; 4h Kraken cache fresh
(reused, no new 4h calls), fresh 1h Kraken pull for all 8 pairs. Broader bearish move this cycle,
echoing the same-hour equity-side decline (QQQ/SPY/IWM) — but no new near-miss, AAVE's existing
one reassessed and still unresolved on the same item.** **XRP, LINK, and HBAR all newly show a
confirmed 1H breakdown this cycle** (`current_below_prior_swing_low: True`) — but **none confirms
on 4h** (all three still `False` there), so item 7 fails outright for all three (needs both legs,
not a 1H-only read). RS vs. BTC checked for completeness on all three anyway: XRP -0.325pp (weak,
still under the bar), LINK +0.662pp and HBAR +0.905pp (both show relative *strength*, the wrong
direction for a bearish thesis) — none would have cleared item 2 even if item 7 had. Rejected,
not queued. **BTC, ETH, SOL, AVAX** show no breakout/breakdown confirmation on either timeframe —
rejected with evidence, item 7 fails, continued chop. **AAVE reassessed** (see the queue row
below) — still a clean single-item near-miss, item 2 unresolved and, if anything, slightly
weaker than last cycle's read (+0.466pp RS now vs. -0.18pp then — AAVE has drifted from
"marginally underperforming" to "marginally outperforming" BTC, neither clearing the bar). No
trade.

**2026-12-14T16:37:34Z (Crypto 24/7 Scan) — TradingView EXHAUSTED for the day, full Kraken
fallback for all 8 pairs/both timeframes; one new near-miss queued (AAVE).** Robinhood confirmed
flat ($4,026.21, 100% cash, 0 crypto positions). `should_attempt_tradingview()` correctly
returned `False` (state recorded `EXHAUSTED` by the prior Fresh Candle cycle), so this cycle went
straight to Kraken with no TradingView call spent re-discovering the same exhaustion. Fresh
Kraken OHLC pulled for all 8 allowlisted pairs × both timeframes (16 calls, 720 bars each,
`status: OK` throughout); shared candle cache updated. **AAVE confirmed a genuine breakdown on
both 4H and 1H** (`current_below_prior_swing_low: True` on each, with 4H volume at 2.82x the
§13.H baseline and bearish 1H Trend/State + Momentum) — a real, dual-timeframe item-7 clear, not
a 1H-only read — but **fails item 2** (24h RS vs. BTC only -0.18pp, no catalyst check possible
with TradingView/news also exhausted). Items 1/3/4/7 all independently verified clearing
(stop-distance and R:R computed at the fresh live mark: entry $87.63, stop $88.97, target
$84.65565, R:R≈2.22:1) — a clean, isolated single-item gap, queued below. **HBAR rejected**, not
queued: it showed a 1H-only break (`current_below_prior_swing_low: True` on 1h but **False** on
4h — item 7 needs both legs, and the 4H setup leg never confirmed), and its RS vs. BTC was
actually *positive* (+1.22pp over 24h) — contradicting rather than supporting a bearish case, a
second independent failure alongside item 7, so this does not qualify as a single-item near-miss.
**BTC, ETH, SOL, XRP, LINK, AVAX all rejected with evidence** — none showed a confirmed
breakout/breakdown on either timeframe this cycle (`current_above_prior_swing_high`/
`current_below_prior_swing_low` both False on 4h and 1h for all six); continued choppy/
range-bound action, no item-7 trigger to evaluate further against. No trade.

**2026-12-10T07:37:37Z (Crypto 24/7 Scan) — broad 5-of-8 breakout; one entry taken (AAVE), four
cleared-but-not-entered, zero queued as near-misses (none failed a gate item).** XRP, LINK, AAVE,
AVAX, and HBAR all confirmed a fresh 1H breakout this cycle (BTC/ETH/SOL stayed mid-pullback, no
trigger). Full gate evaluation found **all five genuinely clear §21 item 3/4** — see
`trades_log.md`'s full writeup for each one's confirmations, RS-vs-BTC figure, stop, and R:R.
**AAVE was entered** (8.8174 units @ avg $94.411709, stop $91.14 resting, R:R 1.83:1 via the
documented 2x-ATR(4H) exception — RS +5.84pp and 2 confirmed rejections at the ~$94 level both
independently verified). HBAR/LINK/XRP/AVAX were **not entered**, not because any of them failed
an item, but because (a) this is one correlated altcoin-bounce event, not five independent bets,
and (b) a real cash check showed taking all five at full risk-budget/per-position sizing isn't
even mechanically possible (~$4,939 combined for the other four's capped notional vs. $3,187.91
total cash available, before AAVE's own $832.47). **Not queued here** — this file's near-miss
criterion is "cleared every item except exactly one"; these four cleared everything and were
simply not acted on this cycle. Each gets a fresh, independent full-gate check next cycle on that
cycle's own data — none of today's clearance is carried forward as a standing pass.

**2026-12-10T00:37:29Z (Crypto 24/7 Scan) — LINK's watch item resolved: real 1H breakout, but
fails item 2 (catalyst/RS), so still no trade. TradingView quota confirmed reset for the new UTC
day; this cycle sourced from live TradingView data, not Kraken.** LINK's most recent completed 1H
bar closed $7.556, above its prior 1H swing high ($7.541) — `current_above_prior_swing_high:
true`, with bullish 1H EMA9/20 alignment (7.476/7.429) and RSI 65.76. This clears item 7's 1H
trigger and at least one role-group confirmation (Trend/State). **But item 2 fails outright**: no
dated catalyst on file, and a direct 10-bar (4H) relative-strength check against BTC shows LINK
underperforming (+1.93%) not outperforming BTC (+5.92%) over the same window — the opposite of
the relative-strength driver a bullish thesis needs. Volume also unconfirmed on both timeframes
(0.63x/0.69x baseline, well under 1.2x). Not queued as a near-miss — this fails two independent
items (2 and the volume role-group), not the single-item-gap pattern this file reserves for a
real near-miss. AAVE, XRP, HBAR (the next-closest from the prior cycle's note) did not confirm a
breakout this cycle either. No new near-miss. Nothing else on the allowlist shows a confirmed
breakout/breakdown on either timeframe.

**2026-12-09T23:37:38Z (Crypto 24/7 Scan) — grinding back toward the highs, Kraken fallback
(TradingView still EXHAUSTED for today).** Several pairs' 1H pullback_depth has shrunk notably
this cycle (climbing back toward their recent swing highs rather than sitting mid-range): LINK
26.4%(AAVE)/23.6%(LINK)/20.8%(XRP)/24.0%(HBAR), down from the 60-95% range most showed last
cycle. **LINK is now just 0.12% below its own prior 1H swing high** ($7.51429 vs. $7.52341) —
the closest any pair has come to a confirmed breakout since the regime shift two cycles ago.
AAVE (1.07% away) and XRP (0.40% away) are the next-closest. None has actually closed above yet
— no trade this cycle — but LINK specifically is the one to watch most closely next cycle. No new
near-miss queued (nothing has failed a single distinguishing item yet; this is a watch-list note,
not a near-miss).

**2026-12-09T21:37:28Z (Crypto 24/7 Scan) — stabilization after last cycle's reversal, Kraken
fallback (TradingView still EXHAUSTED for today).** LINK, HBAR, and AVAX's fresh bearish
breakdowns from last cycle have un-confirmed — all 3 bounced back above their prior 1H swing
lows (`current_below_prior_swing_low: False` now, for every pair). No pair shows a 1H or 4H
breakout either — the whole allowlist is sitting mid-range (pullback_depth 73.8-95.5% on most
pairs, i.e. close to the impulse low end of the recent range, not near a fresh high). This reads
as a stabilization after last cycle's sharp risk-off move, not a resumption of the prior bullish
structure. No new near-miss — uniform item-7 miss, nothing distinguishes any pair.

**2026-12-09T20:37:31Z (Crypto 24/7 Scan) — real regime shift this cycle, Kraken fallback
(TradingView still EXHAUSTED for today).** The 4-cycle-long broad 4H structural breakout
(BTC/ETH/SOL/XRP/LINK/AVAX all confirming `current_above_prior_swing_high: True` on 4H) has
**fully reversed — all 8 pairs now read False on the 4H chart.** This lines up with the same-hour
broad-market reversal already logged on the equity side (CBRS's failed retest, SPY's confirmed
breakdown) — crypto moved with it. On the 1H chart, **LINK, HBAR, and AVAX now confirm fresh
bearish breakdowns** (`current_below_prior_swing_low: True`) — real, dated signals, not noise —
while BTC/ETH/SOL/XRP/AAVE sit mid-range with `pullback_depth()` returning `None` for most
(the sharp move broke the existing 5-bar fractal structure, same effect seen on IREN's chart this
hour). **None of this produces a trade**: §21 is spot, buy-to-open-longs-only with no bearish
instrument for crypto (unlike equities' inverse-ETF path) — a confirmed breakdown here is simply
"no bullish case," not an opportunity. No new near-miss queued. Flagged as the clearest evidence
yet that this was a real, cross-asset risk-off move this hour, not an equity-only event.

**2026-12-09T19:37:41Z (Crypto 24/7 Scan) — fourth consecutive cycle, same pattern, Kraken
fallback (TradingView still EXHAUSTED for today).** Item 7 still fails for all 8 pairs; the 4H
breakout on BTC/ETH/SOL/XRP/LINK/AVAX is unchanged. BTC's 1h pullback_depth improved slightly to
23.0% (from 38.0% last cycle, 0.36% from its own prior swing high) but still hasn't triggered on
a closing basis. No new near-miss — nothing distinguishes any pair from a uniform item-7 miss.

**2026-12-09T18:37:38Z (Crypto 24/7 Scan) — third consecutive cycle with the same broad pattern,
full fresh Kraken fallback (TradingView confirmed EXHAUSTED for today via the shared
`data_budget` state — recorded this cycle after last cycle's real `TOOL_QUOTA_EXCEEDED` hit was
never actually written to the shared state file; no TradingView call attempted this cycle).**
Item 7 (1H execution trigger) still fails for **all 8 pairs** — no pair's 1H chart shows
`current_above_prior_swing_high: True`. The 4H structural picture is unchanged: BTC, ETH, SOL,
XRP, LINK, AVAX still show a confirmed 4H breakout; AAVE and HBAR still do not. BTC remains
closest on a dollar basis (last_close $50,782.10 vs. prior_swing_high $50,967.10 — 0.36% away)
but its 1h `pullback_depth` has widened to 38.0% (from 17.1% last cycle) — it pulled back rather
than closed the gap this hour, and BTC still cannot clear item 2 regardless (no RS-vs-self, no
catalyst on file). No pair's picture changed enough this cycle to add a new near-miss or alter
the priority list below. Not re-queuing any pair — a bare, uniform item-7-only miss across the
whole allowlist is not logged as a near-miss per this file's standing practice.

**2026-12-09T17:37:20Z (Crypto 24/7 Scan) — full fresh Kraken fallback, all 16 calls (8 pairs ×
2 timeframes), zero TradingView spend, real `tv_structure.py` computation for every pair.**
No queued near-miss (AAVE removed this cycle, see row below). **Full-allowlist screen**: item 7
(4H setup + 1H execution trigger) fails for **every one of the 8 pairs** — no pair's 1H chart
shows `current_above_prior_swing_high: True` this cycle. But a broad 4H structural breakout has
now confirmed on **6 of 8** (BTC, ETH, SOL, XRP, LINK, AVAX all show `current_above_prior_swing_high:
True` on the 4H chart) — only AAVE and HBAR do not. This reads as a market-wide rally that has
already cleared its daily-equivalent (4H) setup and is now consolidating/pausing on the 1H
timing chart, with the 1H trigger the only thing standing between several pairs and a full gate
clear. **BTC is closest to a 1H trigger** (1h pullback_depth 17.1%, last_close 50668.2 vs.
prior_swing_high 50888.0 — 0.43% away) — but BTC structurally can never clear item 2 (no
RS-vs-self, and no catalyst currently on file), so even a 1H trigger there would still need a
real catalyst to qualify. ETH/SOL/XRP/LINK/AVAX are the ones worth watching for a genuine,
catalyst-or-RS-eligible full clear if their own 1H trigger fires next cycle — logged here as the
priority list for the next firing rather than re-stated per-symbol in the table below (none of
the 8 failed on a second distinguishable item this cycle beyond item 7, so none is queued as a
near-miss; a bare item-7-only miss with no other item independently confirmed is not logged as a
near-miss per this file's standing practice — only AAVE's 15:37:19Z entry, which had every other
item independently confirmed, qualified for that).

| Symbol | Instrument | Failed item (exact) | Other items' status | Data timestamp used | Added | Cycles checked | Expires (10 days) |
|---|---|---|---|---|---|---|---|
| ~~BTC~~ | Crypto (§21) | **REMOVED 2026-12-24T07:37:40Z — INVALIDATED, a different item (7) now fails.** The fresh 1h swing high recomputed to $47,834.00 (set since last cycle); this cycle's close $47,573.80 sits below it — breakout no longer confirmed. Not a reversal (no break below a prior swing low), just a pause/consolidation near the highs. See 2026-12-24T06:37:38Z row below for the original item-2 near-miss basis.** | — | — | — | — | — | — |
| BTC | Crypto (§21) | **REASSESSED 2026-12-24T06:37:38Z — item 7 has now CLEARED (a different item fails).** 1H close $47,687.50 broke above the confirmed prior 1H swing high $47,233.80 on decisive volume (3.762x baseline); 4H role-groups confirm (EMA9>EMA20 Trend/State, RSI 64.79>45 Momentum). Part of a broad, simultaneous allowlist-wide rally (BTC/ETH/SOL/XRP/HBAR all breaking out together) — a `WebSearch` check found no catalyst dated to today, and BTC has no RS-vs-self test available. **Item 2 is now the sole failing item** — queued on a different basis than before. | Items 3/7 clear (see above); item 4 not computed (moot — no order would be placed without item 2). | Kraken 1H close $47,687.50, 4H EMA/RSI as above (2026-12-24T06:37Z) | 2026-12-23T04:37Z | 15 | 2027-01-03 |
| ~~ETH~~ | Crypto (§21) | **CLEARED AND EXECUTED 2026-12-23T00:45Z — full gate clear, real live order placed.** Item 7 cleared (4H close $1,544.50 > prior swing high $1,513.61, RSI 51.91 up from 37.08, 1H trigger already fired). Item 2 cleared via independent catalyst (Finance Magnates/U.Today: Coinbase, BitGo, Kraken joining Bitmine to quantum-proof Ethereum, published 15:15-17:43 UTC 2026-12-22) — not RS (ETH actually underperformed BTC over the move, +4.25% vs. BTC's +5.68%, same window). Item 3 cleared (Location/breakout, Momentum RSI-improving, Volume 3.01x). Item 4 cleared: fresh entry $1,534.42, stop $1,505.00 (just below the broken level), target via 1.5×ATR(4h) (ATR=40.10) = $1,591.52 → **R:R 2.045:1**, clears 1.5:1 with real margin; stop-distance passes ceiling (2×ATR=$80.21 > $29.42 risk), not tight-flagged. **Executed**: bought 0.76 ETH @ avg $1,548.46 ($1,176.83 notional, 30.2% of equity — binding constraint was the 30% per-position cap, not the 0.75%-throttled risk budget). Resting stop placed and confirmed: sell 0.76 ETH @ $1,505.00 stop, `gtc`, order id `6b2b1995-5224-4f75-94dd-d447b40bf796`, state `confirmed`. See trades_log.md for the full Trade Card. | All items cleared — see above. | Live quote $1,534.42 (2026-12-23T00:44Z); fill avg $1,548.46 | 2026-12-22T22:48Z | 2 | — |
| ~~SOL~~ | Crypto (§21) | **REMOVED 2026-12-24T07:37:40Z — INVALIDATED, a different item (7) now fails.** Fresh 1h swing high recomputed to $59.72; this cycle's close $59.50 sits below it. Same pause/consolidation pattern as BTC/ETH.** | — | — | — | — | — | — |
| SOL | Crypto (§21) | **REASSESSED 2026-12-24T06:37:38Z — item 7 has now CLEARED (a different item fails).** 1H close $59.56 broke above the confirmed prior 1H swing high $59.28 on decisive volume (3.744x baseline); 4H role-groups confirm (EMA9>EMA20, RSI 59.14>45). RS vs. BTC is noise-level and inconsistent in sign (-0.78pp 6h, -0.83pp 12h, +0.77pp 24h) — not a real driver; same broad allowlist-wide rally as BTC/ETH, no dated catalyst found. **Item 2 is now the sole failing item.** | Items 3/7 clear; item 4 not computed. | Kraken 1H close $59.56, 4H EMA/RSI as above (2026-12-24T06:37Z) | 2026-12-23T04:37Z | 15 | 2027-01-03 |
| ~~ETH~~ | Crypto (§21) | **REMOVED 2026-12-24T07:37:40Z — INVALIDATED, a different item (7) now fails.** Fresh 1h swing high recomputed to $1,547.02; this cycle's close $1,539.03 sits below it, despite volume staying elevated (3.910x). Same pause/consolidation pattern as BTC/SOL.** | — | — | — | — | — | — |
| ETH | Crypto (§21) | **RE-ADDED 2026-12-24T06:37:38Z (prior row above, 2026-12-23T00:45Z, was executed and has since closed — current crypto positions hold only XRP).** Fresh near-miss on the same item: 1H close $1,542.99 broke above the confirmed prior swing high $1,535.26 on decisive volume (2.748x). 4H role-groups confirm (EMA9>EMA20, RSI 59.41>45). RS vs. BTC noise-level (+0.31pp 12h, +0.15pp 24h, -0.23pp 6h) — not a real driver; no dated catalyst found (WebSearch). **Item 2 is the sole failing item.** | Items 3/7 clear; item 4 not computed. | Kraken 1H close $1,542.99, 4H EMA/RSI as above (2026-12-24T06:37Z) | 2026-12-24T06:37Z | 1 | 2027-01-03 |
| ~~XRP~~ | Crypto (§21) | **CLEARED AND EXECUTED 2026-12-24T04:37:35Z — full gate clear, real live order placed (Kraken-sourced data, TradingView quota exhausted for the day).** Item 7 cleared on both timeframes: 1H close $0.77825 > confirmed prior 1H swing high $0.77691 (breakout, volume 2.727x baseline — clears the 1.2x floor decisively); 4H also shows `current_above_prior_swing_high: True` against the same $0.77691 level (a more recent, lower confirmed pivot than the $0.80000 level this row tracked in earlier cycles — swing structure evolved; the governing level this cycle is the one `swing_points()` actually returns on fresh data, not the stale figure). Item 2 cleared via relative strength vs. BTC: XRP +2.20% / BTC +0.27% over 24h (+1.93pp RS outperformance), +2.27%/+1.06% over 12h (+1.21pp) — no separate news catalyst needed. Item 3 cleared: 2 role-groups (Trend/State — 4H EMA9 $0.76795 > EMA20 $0.76570; Momentum — 4H RSI 62.33>45) plus Volume/Location via the breakout itself. Item 4: `finalize_candidate()` run atomically at the fresh pre-order quote (entry $0.7868, stop $0.7760 — just below the broken level, ATR4h=$0.016154) → stop-distance 1.37% of entry vs. 4.04% ceiling (2.5×ATR, not exceeded, not tight-flagged), target via 1.5×ATR = $0.8110, **R:R 2.24:1** at finalization, clears the 1.5:1 floor. `shares=1463`, binding constraint = 30%-of-equity position cap (not the 0.75%-throttled risk budget). **Execution note, disclosed plainly**: the stop could not actually be placed at $0.7760 — Robinhood's stop-sell validation rejected it as at-or-above the live bid ($0.773), a consequence of this pair's unusually wide bid-ask spread on Market Maker Routing (~1.9%, ask $0.787 vs. bid $0.773) that the pre-trade analysis (computed off Kraken's own OHLC closes, not Robinhood's live book) didn't anticipate. Stop re-placed at $0.765 (below the live bid with a safety margin) to get real protection in place immediately — this widened the realized risk and dropped realized R:R to ~1.09:1 against the entry fill ($0.78726), below the 1.5:1 floor that was cleared pre-fill. The R:R floor governs entry screening; once filled, the mandatory-stop requirement (Universal Safety Kernel item 4) takes priority regardless — not re-sized after the fact, same precedent as the AVAX spread-widening entry (see trades_log.md). **Executed**: bought 1463 XRP @ avg $0.78726261 ($1,151.77 notional, 30.01% of equity — binding constraint was the 30% per-position cap). Resting stop placed and confirmed: sell 1463 XRP @ $0.765 stop, `gtc`, order id `6b2ca2a4-06cc-4577-9b43-8519f32598ba`, state `confirmed`. Realized risk at the actual stop: $32.57 (0.85% of equity, above the 0.75% throttled target due to the forced wider stop). See trades_log.md for the full Trade Card. | All items cleared — see above. | Kraken 1H close $0.78825→fill $0.78726261 (2026-12-24T04:40Z) | 2026-12-23T04:37Z | 15 | — |
| ~~LINK~~ | Crypto (§21) | **REMOVED 2026-12-24T11:37:38Z — INVALIDATED, item 7 now also fails.** 1H close $7.86333 sits below the recomputed prior swing high $7.90083 — breakout lost.** | — | — | — | — | — | — |
| LINK | Crypto (§21) | **STILL NEAR-MISS 2026-12-24T10:37:34Z — item 7 continues to clear, narrowly.** 1H close $7.888 vs. recomputed prior swing high $7.88496 — breakout holds by a thin margin. Volume 1.306x still clears. RS/catalyst not re-checked this cycle (no new information since last read). **Item 2 remains the sole failing item.** Moot regardless — buying power unchanged at $42.78. | Item 7 clears; item 4 not computed. | Kraken 1H close $7.888 (2026-12-24T10:37Z) | 2026-12-23T04:37Z | 16 | 2027-01-03 |
| ~~SOL~~ | Crypto (§21) | **REMOVED 2026-12-24T10:37:34Z — INVALIDATED, a different item (7) now fails.** 1H close $60.37 sits just below the recomputed prior swing high $60.38 — breakout lost.** | — | — | — | — | — | — |
| SOL | Crypto (§21) | **RE-ADDED 2026-12-24T09:37:35Z (prior row above, 2026-12-24T07:37:40Z, was invalidated).** Fresh near-miss: 1H close $60.14 broke above the confirmed prior swing high $59.77 on confirmed volume (2.025x). RS vs. BTC noise-level (-0.13pp/6h, -0.32pp/12h, +0.25pp/24h), no catalyst found. **Item 2 is the sole failing item.** Also moot practically this cycle (buying power $42.78). | Item 7 clears; item 4 not computed. | Kraken 1H close $60.14 (2026-12-24T09:37Z) | 2026-12-24T09:37Z | 1 | 2027-01-03 |
| ~~AAVE~~ | Crypto (§21) | **REMOVED 2026-12-24T13:37:42Z — INVALIDATED, item 7 now fails again.** 1H close $94.69 sits below the recomputed prior swing high $94.81 — breakout reversed.** | — | — | — | — | — | — |
| ~~AAVE~~ | Crypto (§21) | **REMOVED 2026-12-24T17:37:38Z — INVALIDATED, item 7 now also fails.** 1H close $95.16 sits below the recomputed prior swing high $96.58 — the earlier breakout has pulled back/cooled off; this is now a two-item gap (item 2 RS still negative too), not a clean single-item near-miss. | — | — | — | — | — |
| ~~BTC~~ | Crypto (§21) | **CLEARED AND EXECUTED 2026-12-24T15:37:45Z — full gate clear, real live order placed.** Item 2 finally cleared via a real, dated catalyst found via `WebSearch`: Anthropic's quantum-security research easing fears around Bitcoin's long-term defenses, plus a short squeeze ($362M in liquidations over 12h) — reported same-day (2026-12-24) by crypto.news and cryptonews.net. Items 3/7 continued clearing decisively (4H/1H both above their confirmed prior swing highs, Trend/State EMA9>EMA20, Momentum RSI 65.34/94.11, Location breakout). Item 4: entry (live quote) $49,825.33 fill, stop $48,702.80 (just below the broken 1H level), target via 1.5×ATR(4h) (ATR=1013.61) = $50,843.81 → **R:R 2.45:1 at finalization pre-fill**, stop-distance 1.26% of entry vs. 5.14% ceiling (2.5×ATR), not tight-flagged. **Executed**: bought 0.00009499 BTC @ avg $49,825.32794903 ($4.74 notional) — sized to the account's entire remaining buying power ($4.78), the binding constraint, not the risk budget or position cap; a deliberately trivial position given the account-wide buying-power exhaustion flagged repeatedly this session (the pre-existing unfilled BTC limit order, order id `6b2c4652-...`, remains resting separately and unaffected by this new order). Resting stop placed and confirmed: sell 0.00009499 BTC @ $48,702.80 stop, `gtc`, order id `6b2d3d4f-edf3-45a8-ba45-13e71f7d0d2b`, state `confirmed`. **Realized R:R dropped to ~1.354:1** against the actual fill (higher than the price used for pre-fill finalization) — below the 1.5:1 floor cleared pre-fill, same precedent as every prior degraded-fill incident this session (XRP/AVAX/HBAR) — not re-sized after the fact, Universal Safety Kernel item 4 (mandatory stop) takes priority once filled. Crypto position count now 4/4 (full cap) — no further crypto entries possible this cycle or until a position closes. See trades_log.md for the full Trade Card. | All items cleared — see above. | Live quote $49,825.33 (2026-12-24T15:41Z); fill avg $49,825.32794903 | 2026-12-23T04:37Z | 16 | — |
| ~~SOL~~ | Crypto (§21) | **REMOVED 2026-12-24T14:37:39Z — INVALIDATED, item 7 fails again.** 1H close $60.41 sits below the recomputed prior swing high $60.63 — breakout reversed.** | — | — | — | — | — | — |
| ~~SOL~~ | Crypto (§21) | **REMOVED 2026-12-24T17:37:38Z — INVALIDATED, item 7 fails again.** 1H close $61.46 sits below the recomputed prior swing high $62.19 — breakout pulled back. Item 2's decisive-negative RS persists but is moot now that item 7 also fails. | — | — | — | — | — |
| ~~LINK~~ | Crypto (§21) | **REMOVED 2026-12-24T17:37:38Z — INVALIDATED, item 7 fails again, one cycle after being re-added.** 1H close $7.99338 sits below the recomputed prior swing high $8.09763 — breakout pulled back. | — | — | — | — | — |
| HBAR | Crypto (§21) | **STILL NEAR-MISS 2026-12-23T12:37:26Z — the fresh 4H candle closed; item 7 continues to fail.** 4H close $0.04502 (down from $0.04557), still below swing high $0.04749; RSI 38.01 (from 38.52), MACD hist flat at ~0. 1H leg actually broke its own local 1h swing low this cycle — momentum weakening, not improving, on this pair. | Item 2/3/4 not recomputed — moot while item 7 fails. | 4H close $0.04502 (2026-12-23T08:00Z, newly completed) | 2026-12-23T04:37Z | 14 | 2027-01-03 |
| AVAX | Crypto (§21) | **STILL NEAR-MISS 2026-12-23T12:37:26Z — the fresh 4H candle closed; item 7 continues to fail.** 4H close $5.675 (from $5.709), still below swing high $5.990; RSI 36.78 (from 35.48), MACD hist still negative at -0.0125. | Item 2/3/4 not recomputed — moot while item 7 fails. | 4H close $5.675 (2026-12-23T08:00Z, newly completed) | 2026-12-23T04:37Z | 14 | 2027-01-03 |

**2026-12-22T22:48Z (Crypto 24/7 Scan) — all 8 allowlisted pairs added to the queue, all on the identical gap: a real, broad, volume-confirmed 1H breakout (1.7x-4.3x normal volume on every pair) that has not yet been confirmed by a completed 4H bar.** The last completed 4H bar (16:00-20:00 UTC) predates the acceleration, which happened inside the still-forming 20:00-24:00 UTC 4H candle; every pair's 4H RSI sits well under 45 (18.7-41.3) with a negative MACD histogram, so the 4H chart itself still reads bearish/oversold, not bullish. This is a genuine no-lookahead gap, not a technical deficiency in the move itself — the next 4H candle closes at 00:00 UTC and should be checked fresh at that point, likely within 1-2 more hourly cycles. Logged in full in `trades_log.md` for this cycle; no order placed, no gate loosened.

**2026-12-22T23:37:32Z (Crypto 24/7 Scan) — all 8 reassessed on a fresh 1H bar (22:00-23:00 UTC); all STILL NEAR-MISS, same 4H leg (the 20:00-24:00 UTC 4H candle has not closed yet).** BTC/ETH/SOL/XRP/LINK/HBAR/AVAX all continued extending on the 1H chart with real volume, not fading. AAVE is the one exception: its 1H close stalled essentially flat while a newer local high printed, so it now also fails the 1H leg against that fresh pivot (not invalidated — the underlying move hasn't broken down, just paused — but it's now a two-leg gap rather than one). Next 4H candle closes 00:00 UTC, ~23 minutes after this cycle; the next 1-2 cycles should see the 4H leg actually get a fresh read.

**2026-12-23T01:37:30Z (Crypto 24/7 Scan) — all 7 remaining entries reassessed on a fresh 1H bar (00:00-01:00 UTC); 4H leg unchanged (still the same 20:00-24:00 UTC bar — the next 4H candle doesn't close until 04:00 UTC), so BTC/SOL/XRP/LINK/HBAR/AVAX remain requeued on item 2 (RS vs. BTC unchanged, same 4H window) and AAVE remains requeued on item 7 (4H still unconfirmed, RSI still 42.74).** The broad 1H pullback that triggered ETH's stop-out this cycle (see trades_log.md) shows up across the board — every pair's 1H `current_above_prior_swing_high` flipped to False as price retraced from the post-breakout highs — consistent with a market-wide cooldown after the initial breakout extension, not a fresh structural break. No near-miss cleared, none newly invalidated. Cycle count bumped on all 7.

**2026-12-23T02:37:28Z (Crypto 24/7 Scan) — all 7 reassessed again on a fresh 1H bar (01:00-02:00 UTC); still unchanged.** 4H leg identical (same bar, same values). 1H pullback continued (every pair's close drifted lower vs. last cycle; AAVE's 1H RSI cooled further to 47.26). Kraken returned a transient `FETCH_ERROR` for XRP and LINK on the first attempt this cycle — retried once, both succeeded cleanly on the retry (`status: "OK"`), not logged as a tool failure since a successful retry resolved it within the same cycle. No near-miss cleared, none invalidated. Cycle count bumped on all 7.

**2026-12-23T03:37:31Z (Crypto 24/7 Scan) — all 7 reassessed on a fresh 1H bar (02:00-03:00 UTC); still unchanged.** 4H leg identical for all 8 pairs (same 20:00-24:00 UTC bar). AAVE's 1H close ($90.32) broke below its own prior 1H swing low ($90.51) for the first time this episode — a fresh data point worth noting (the weakest pair confirming further weakness), but it doesn't change AAVE's queue status: still blocked on the 4H item 7 leg (RSI 42.74, unchanged), same as every cycle since 00:37:29Z. BTC/SOL/XRP/LINK/HBAR/AVAX remain requeued on item 2 (RS vs. BTC, unchanged same 4H window). All 8 Kraken fetches succeeded cleanly this cycle, no retries needed. No near-miss cleared, none invalidated. Cycle count bumped on all 7.

**2026-12-23T04:37:18Z (Crypto 24/7 Scan) — the 00:00-04:00 UTC 4H candle closed, and the move that cleared item 7 at 00:37:29Z has fully round-tripped: ALL 7 remaining queue entries reverted to item 7 (the structural 4H leg), none to item 2 any longer.** The 1H pullback tracked over the last three cycles (01:37:30Z-03:37:31Z) deepened enough that every pair's fresh 4H close landed back below its own breakout swing high — BTC $46,986.80 vs. $49,500.00, SOL $58.32 vs. $62.44, XRP $0.76152 vs. $0.80000, LINK $7.64357 vs. $8.11104, HBAR $0.04530 vs. $0.04749, AVAX $5.668 vs. $5.990 — with RSI falling 9-12 points on each and pullback depth 59.6-80.2% of the impulse (deep retracements, not clean shallow pullbacks). This is a genuine re-invalidation, not a bookkeeping correction: these 6 entries are logged as INVALIDATED AGAIN, cycle counts reset to 1, expiry reset to 2027-01-03. AAVE (never cleared item 7 to begin with) simply reconfirms the same failure more decisively (4H close $89.72, RSI 32.17, down from $92.58/42.74) — logged as STILL NEAR-MISS, cycle count continues (6). No near-miss cleared. ETH's earlier 00:37:29Z entry/stop-out at 01:10:27Z is unaffected by this — already resolved and struck through.

**2026-12-23T05:37:20Z (Crypto 24/7 Scan) — all 7 reassessed on a fresh 1H bar (04:00-05:00 UTC); still unchanged, item 7 governs for all.** 4H leg identical (same 00:00-04:00 UTC bar, next close 08:00 UTC). A mild 1H bounce showed up on most pairs (prices ticked up slightly vs. last cycle) but nothing structurally decisive — every pair's 1H close remains below its own recent swing high, and the 4H leg (what actually governs) is unchanged. No near-miss cleared, none invalidated. Cycle count bumped on all 7.

**2026-12-23T06:37:37Z (Crypto 24/7 Scan) — all 7 reassessed on a fresh 1H bar (05:00-06:00 UTC); still unchanged, item 7 governs for all.** 4H leg identical (same 00:00-04:00 UTC bar, next close 08:00 UTC). 1H chart roughly stable across the board, nothing structurally decisive. No near-miss cleared, none invalidated. Cycle count bumped on all 7.

**2026-12-23T07:37:30Z (Crypto 24/7 Scan) — all 7 reassessed on a fresh 1H bar (06:00-07:00 UTC); still unchanged, item 7 governs for all.** 4H leg identical (same 00:00-04:00 UTC bar, next close 08:00 UTC). 1H chart continues roughly stable, nothing structurally decisive. No near-miss cleared, none invalidated. Cycle count bumped on all 7.

**2026-12-23T08:37:37Z (Crypto 24/7 Scan) — the 04:00-08:00 UTC 4H candle closed; all 7 remaining entries reassessed on the fresh bar — item 7 still governs for every pair, but momentum is broadly recovering.** RSI rose on all 7 (BTC 50.84→55.4, SOL 41.15→48.68, XRP 39.29→48.53, LINK 38.11→44.0, AAVE 32.17→39.1, HBAR 34.23→38.52, AVAX 30.33→35.48), several MACD histograms flipped positive (SOL, XRP), and pullback depths shallowed somewhat on BTC/AAVE. None of the 7 reclaimed its own 4H swing high though — every pair's close remains below it, so item 7 fails for all 7, same as the prior two cycles. No near-miss cleared, none invalidated. Cycle count bumped on all 7 (AAVE reaches 10 cycles, still well inside its 10-day expiry window since it was added 2026-12-22).

**2026-12-23T09:37:24Z (Crypto 24/7 Scan) — all 7 reassessed on a fresh 1H bar (08:00-09:00 UTC); still unchanged, item 7 governs for all.** 4H leg identical (same 04:00-08:00 UTC bar, next close 12:00 UTC). 1H chart roughly stable, nothing structurally decisive. No near-miss cleared, none invalidated. Cycle count bumped on all 7.

**2026-12-23T10:37:39Z (Crypto 24/7 Scan) — all 7 reassessed on a fresh 1H bar (09:00-10:00 UTC); still unchanged, item 7 governs for all.** 4H leg identical (same 04:00-08:00 UTC bar, next close 12:00 UTC). AAVE's 1H leg broke its own local 1H swing high ($91.26 vs. prior $90.93), but item 7's governing 4H structure remains below its own $95.83 swing high — a 1H-only break does not clear item 7, which requires the 4H setup first. No near-miss cleared, none invalidated. Cycle count bumped on all 7.

**2026-12-23T11:37:29Z (Crypto 24/7 Scan) — all 7 reassessed on a fresh 1H bar (10:00-11:00 UTC); still unchanged, item 7 governs for all.** 4H leg identical (same 04:00-08:00 UTC bar, next close 12:00 UTC). 1H chart drifted slightly lower across the board (BTC/SOL/LINK/AAVE/HBAR/AVAX RSI down from last cycle's highs), nothing structurally decisive either way. No near-miss cleared, none invalidated. Cycle count bumped on all 7.

**2026-12-23T12:37:26Z (Crypto 24/7 Scan) — the 08:00-12:00 UTC 4H candle closed; all 7 remaining entries reassessed on the fresh bar — item 7 still governs for every pair.** BTC/SOL/XRP continued improving on RSI/MACD; LINK's RSI crossed the 45 Momentum threshold but its 4H close still sits below its swing high; AAVE continued its slow recovery; HBAR and AVAX both ticked down (HBAR's 1H leg actually broke its own local 1h swing low this cycle — genuine weakening, not improving). None of the 7 reclaimed its own 4H swing high. No near-miss cleared, none invalidated. Cycle count bumped on all 7 (AAVE now 2 calendar days from its 2027-01-01 expiry).

**2026-12-23T13:37:41Z (Crypto 24/7 Scan) — all 7 reassessed on a fresh 1H bar (12:00-13:00 UTC); still unchanged, item 7 governs for all.** 4H leg identical (same 08:00-12:00 UTC bar, next close 16:00 UTC). 1H RSI dropped sharply across the board (into the 15-30 range) with negative MACD histograms — a real 1H pullback, but the governing 4H structure is unaffected. HBAR again broke its own local 1h swing low. No near-miss cleared, none invalidated. Cycle count bumped on all 7.

**2026-12-23T14:37:31Z (Crypto 24/7 Scan) — a broad, genuine 1H breakdown: all 8 allowlisted pairs broke their own prior 1H swing low this cycle (not just HBAR), RSI crashed into the 15-30 range across the board, every MACD histogram negative.** Checked SPY/QQQ for a market-shock trigger — both essentially flat (-0.08%/-0.19%), so this is crypto-specific, not macro-driven. The bullish gate's governing item (item 7, the 4H structural leg) is unaffected and remains below its own swing high for all 7 queued pairs — this breakdown makes the bullish thesis weaker, not closer to clearing; no reclaim anywhere. No near-miss cleared, none invalidated by this move (a bearish breakdown isn't itself a disqualifying structural change to a bullish near-miss's failed item). Cycle count bumped on all 7.

**2026-12-23T15:37:26Z (Crypto 24/7 Scan) — a partial 1H recovery off last cycle's breakdown lows; 4H leg unchanged (same 08:00-12:00 UTC bar, next close 16:00 UTC), item 7 still governs for all 7.** RSI ticked up on every pair from last cycle's lows (BTC 29.91→32.59, ETH 26.65→28.12, SOL 29.6→37.29, XRP 30.1→35.82, LINK 26.19→30.74, AAVE 29.12→30.39, HBAR 15.22→16.79, AVAX 24.09→27.3) but none reclaimed its own 1H swing high, and none came close to its 4H swing high. HBAR remains the weakest pair, still deeply oversold. Checked SPY/QQQ for market-shock (+0.09%/+0.31% since the prior cycle — no shock). No near-miss cleared, none invalidated. Cycle count bumped on all 7.

**2026-12-23T16:37:35Z (Crypto 24/7 Scan) — the 12:00-16:00 UTC 4H candle closed; item 7 continues to fail for all 7.** None of the 7 reclaimed its own 4H swing high: BTC $46,619.70 vs. $49,500.00; ETH $1,499.14 vs. $1,584.77; SOL $58.44 vs. $62.44; XRP $0.76101 vs. $0.80000; LINK $7.61659 vs. $8.11104; AAVE $89.33 vs. $95.83; AVAX $5.641 vs. $5.990. 1H continues recovering toward neutral (RSI 34-43 on most pairs, up from last cycle's 27-37) but no 1H reclaim anywhere either. Checked SPY/QQQ (+0.17%/+0.50% since the prior cycle — no shock). No near-miss cleared, none invalidated. Cycle count bumped on all 7.

**2026-12-23T17:37:31Z (Crypto 24/7 Scan) — 4H leg unchanged (same 12:00-16:00 UTC bar, next close 20:00 UTC); item 7 still governs for all 7.** 1H continues its gradual recovery (RSI now 29-49 across the 7, AAVE leading at 48.49) but none reclaimed its own 1H swing high either. Checked SPY/QQQ (+0.26%/+0.25% since the prior cycle — no shock). No near-miss cleared, none invalidated. Cycle count bumped on all 7.
| ~~SOL~~ | Crypto (§21) | **CLEARED 2026-12-20T14:37:35Z (Crypto 24/7 Scan) — item 4 has resolved. Full gate clear — removed from the queue, logged as WOULD-CLEAR, BLOCKED BY DEPLOYMENT CEILING in `trades_log.md`, not a near-miss anymore.** Price pulled back toward the breakout level since last cycle, shrinking the stop distance and improving R:R: `finalize_candidate(fresh_entry=60.126654025, stop=59.49 [1h prior swing low], target=atr_target(...,1.5×ATR(4h)=1.15643)=61.861297)` → **R:R 2.725:1**, stop distance 1.06% of entry (not tight-flagged). `preview_crypto_order` was rejected for insufficient crypto buying power — the unresolved §3 deployment ceiling, same root cause blocking every other fully-clearing candidate this session. See `trades_log.md` for the complete evidence record, including LINK/AAVE/XRP's identical full clears this same cycle (not separately logged here). | **Historical record of the original entry, left as originally written:** queued on item 4 (R:R 0.925:1, a fast intra-hour rally had pushed price past the ATR target before the check). | 2026-12-20T13:37Z fresh Kraken 1h+4h bars (`fetch_kraken_ohlc`, both `status: "OK"`) + live `get_crypto_quotes` (all 8 pairs) | 2026-12-20T13:37:35Z | 2 | — |
| ~~AVAX~~ | Crypto (§21) | **REMOVED 2026-12-20T12:37:38Z — INVALIDATED, two items now fail simultaneously.** Item 2 (RS vs. BTC) flipped negative this cycle (-0.022pp, down from +0.001pp last cycle — AVAX +0.228% vs. BTC +0.250% since midnight-ET open) AND item 7's 1H leg still fails (close $6.032 vs. prior 1h swing high $6.041, gap persists). The thinning flagged last cycle as "at genuine risk of flipping negative" has now happened. Not re-queued as-is — a fresh, independently-confirmed single-item gap would need to re-qualify from scratch. | **Historical record of the prior 3 cycles' entries, left as originally written:** queued 2026-12-20T09:37:39Z on item 2 (R:R 2.409:1→2.855:1→2.734:1 as price drifted); item 2 cleared at 10:37:40Z (failing item shifted to 7); item 7 remained the sole gap through 11:37:18Z while item 2 thinned from +0.329pp to +0.001pp. | 2026-12-20T12:37Z fresh Kraken 1h+4h bars (`fetch_kraken_ohlc`, both `status: "OK"`) + live `get_crypto_quotes` (all 8 pairs) | 2026-12-20T09:37:39Z | 4 | REMOVED |
| ~~HBAR~~ | Crypto (§21) | **REMOVED 2026-12-19T23:37:43Z — INVALIDATED, two items now fail simultaneously.** 1H leg reverted (close $0.04874 vs. new prior 1h swing high $0.04876, the bar that fired last cycle's own breakout) AND item 2 (RS vs. BTC) flipped negative (-0.1855pp, down from +0.2861pp last cycle: HBAR +0.2335% vs. BTC +0.4190% from today's open). Item 4 (R:R) actually improved and now clears (1.897:1, up from 1.446:1 — price pulled back toward the stop) but that no longer matters with two other items failing. Not re-queued as-is — a fresh, independently-confirmed single-item gap would need to re-qualify from scratch. | **Historical record of the prior cycle's entry, left as originally written:** item 4 was the sole failing item at R:R 1.446:1; items 2/3/7 all cleared then. | 2026-12-19T23:37Z fresh Kraken 1h+4h bars (`fetch_kraken_ohlc`, both `status: "OK"`) | 2026-12-19T22:37:38Z | 1 | REMOVED |
| ~~SOL~~ | Crypto (§21) | **REMOVED 2026-12-20T02:37:31Z — INVALIDATED, two items now fail simultaneously.** A broad basket-wide pullback this cycle (BTC -0.39%, SOL -0.20% since midnight ET, every allowlisted pair down) dropped SOL's live mark ($59.5477) to essentially its own candidate stop level (1h prior swing low $59.56) — `finalize_candidate(fresh_entry=59.547739655, stop=59.56, ...)` now returns `status: "NO_TRADE", reason: "risk_reward_below_floor", risk_reward: None` because entry no longer sits above the stop at all (a basic validity failure, not merely a weak ratio). Item 7's 1H leg also still fails (close $60.01 vs. prior swing high $60.46). Two items (4 and 7) now fail simultaneously — no longer a clean single-item gap. Not re-queued as-is — a fresh, independently-confirmed single-item gap (with a valid entry-above-stop ordering) would need to re-qualify from scratch. | **Historical record of the prior 3 cycles' entries, left as originally written:** item 7 was the sole failing item across 2026-12-19T23:37:43Z-2026-12-20T01:37:44Z, with item 4 R:R ranging 1.720:1→3.867:1 as price drifted. | 2026-12-20T02:37Z fresh Kraken 1h+4h bars (`fetch_kraken_ohlc`, both `status: "OK"`) + live `get_crypto_quotes` (all 8 pairs) | 2026-12-19T23:37:43Z | 3 | REMOVED |
| ~~ETH~~ | Crypto (§21) | **REMOVED 2026-12-19T02:37:32Z — INVALIDATED, two items now fail simultaneously (no longer a clean single-item gap).** 1H leg reverted (close $1,560.75 vs. new prior 1h swing high $1,567.33, gap $6.58) AND item 4 R:R also fails (0.877:1, worse than last cycle's borderline 1.188:1). Item 2 RS still clears (+3.771pp). Not re-queued as-is — a fresh, independently-confirmed single-item gap would need to re-qualify from scratch. | **Historical record of the prior cycle's entry, left as originally written:** item 7 fully cleared 2026-12-19T01:37:47Z, item 4 was the sole failing item at R:R 1.188:1. | 2026-12-19T02:37Z fresh Kraken 1h bars (4h cache-fresh, `fetch_kraken_ohlc`, `status: "OK"`) | 2026-12-18T23:37:36Z | 3 | REMOVED |
| ~~ETH~~ | Crypto (§21) | **CLEARED 2026-12-18T22:37:47Z (Crypto 24/7 Scan) — the 1H execution trigger has now fired. Full gate clear — removed from the queue, logged as WOULD-CLEAR, BLOCKED BY NEW-ENTRY PAUSE in `trades_log.md`, not a near-miss anymore.** Fresh Kraken 1h bars this cycle confirmed `current_above_prior_swing_high: True` against the prior 1H swing high — the exact gap this entry was queued on. Item 2 (RS vs. BTC) recomputed fresh: ETH +6.567% vs. BTC +2.747% = +3.820pp, clears. Item 3 role-groups (Trend/State, Momentum, Volume, Location) all confirm. Item 4 (R:R): real nearby structural target ($1,527.2) was already essentially touched at the fresh entry — used the next real historical 4H high ($1,541.45) per §13.F's real-target-first rule; R:R 2.392:1, clears the 1.5:1 floor. No order placed; the NEW-ENTRY PAUSE remains fully in force. See `trades_log.md` for the complete evidence record. | **Historical record of the original entry, left as originally written:** item 7's 1H leg pending, 4H leg confirmed same window. | 2026-12-18 fresh Kraken 1h bars (`fetch_kraken_ohlc`, `status: "OK"`) | 2026-12-18T12:37:42Z | 10 | — |
| ~~LINK~~ | Crypto (§21) | **REMOVED 2026-12-19T03:37:39Z — INVALIDATED, two items now fail simultaneously.** 1H leg reverted (close $7.98338 vs. new prior 1h swing high $8.08304, gap $0.09966 — wider than the near-touches earlier this session) AND item 4 R:R also fails (0.924:1). Item 2 RS still clears but thinner (+1.34pp, down from +2.123pp). Not re-queued as-is — a fresh, independently-confirmed single-item gap would need to re-qualify from scratch. Ends a 34-cycle tracking run (the longest in this file's history) without a clean clear. | **Historical record of the prior cycles' entries, left as originally written:** item 7 fully cleared 2026-12-19T01:37:47Z-02:37:32Z, item 4 was the sole failing item (R:R 1.015:1 → 0.766:1). Before that, tracked as an item-7-only miss since 2026-12-17T17:37:35Z. | 2026-12-19T03:37Z fresh Kraken 1h bars (4h cache-fresh, `fetch_kraken_ohlc`, `status: "OK"`) | 2026-12-17T17:37:35Z | 35 | REMOVED |
| ~~AAVE~~ | Crypto (§21) | **REMOVED 2026-12-19T02:37:32Z — INVALIDATED, two items now fail simultaneously.** 1H leg reverted (close $99.18 vs. new prior 1h swing high $99.8, gap $0.62) AND item 4 R:R also fails (0.746:1). Item 2 RS still clears (+3.722pp). Not re-queued as-is. | **Historical record of the prior cycle's entry, left as originally written:** item 7 fully cleared 2026-12-19T01:37:47Z, item 4 was the sole failing item at R:R 0.763:1. | 2026-12-19T02:37Z fresh Kraken 1h bars (4h cache-fresh, `fetch_kraken_ohlc`, `status: "OK"`) | 2026-12-19T00:37:45Z | 2 | REMOVED |
| ~~AVAX~~ | Crypto (§21) | **REMOVED 2026-12-19T02:37:32Z — INVALIDATED, two items now fail simultaneously, including a reversal on item 2.** Item 2 RS vs. BTC has gone negative (-0.676pp, down from +0.215pp last cycle — AVAX is no longer even nominally outperforming BTC) AND item 4 R:R has worsened to 0.974:1 (down from 1.299:1). Item 7 still technically clears (1H close $6.164 > prior 1h high $6.16) but with two other items now failing, this is no longer a clean single-item gap. Not re-queued as-is. | **Historical record of the prior cycle's entry, left as originally written:** item 7 fully cleared 2026-12-19T01:37:47Z, item 4 was the sole failing item at R:R 1.299:1, item 2 was thin but still positive at +0.215pp. | 2026-12-19T02:37Z fresh Kraken 1h bars (4h cache-fresh, `fetch_kraken_ohlc`, `status: "OK"`) | 2026-12-19T00:37:45Z | 2 | REMOVED |
| ~~AAVE~~ | Crypto (§21) | **CLEARED 2026-12-18T22:37:47Z (Crypto 24/7 Scan) — the 1H execution trigger has now fired. Full gate clear — removed from the queue, logged as WOULD-CLEAR, BLOCKED BY NEW-ENTRY PAUSE in `trades_log.md`, not a near-miss anymore.** Fresh Kraken 1h bars this cycle confirmed `current_above_prior_swing_high: True` against the prior 1H swing high — the exact gap this entry was queued on. Item 2 (RS vs. BTC) recomputed fresh: AAVE +5.051% vs. BTC +2.747% = +2.305pp, clears. Item 3 role-groups (Trend/State, Momentum, Volume, Location) all confirm. Item 4 (R:R): the real nearby level ($97.03, tested 2026-11-27/2026-12-02) was already essentially touched at the fresh entry (R:R against it only 1.08:1) — no further real structural level was found between there and the raw ATR projection, so used the 1.5×ATR(4H) projection ($100.158) per §13.F's fallback clause; R:R 8.241:1, clears the 1.5:1 floor with substantial margin. No order placed; the NEW-ENTRY PAUSE remains fully in force. See `trades_log.md` for the complete evidence record. | **Historical record of the original entry, left as originally written:** item 7's 1H leg pending — gap widened across the prior two cycles before reverting this cycle. | 2026-12-18 fresh Kraken 1h+4h bars (`fetch_kraken_ohlc`, `status: "OK"`) | 2026-12-18T20:37:26Z | 3 | — |
| ~~AAVE~~ | Crypto (§21) | **REMOVED 2026-12-18T16:37:37Z (Crypto 24/7 Scan) — INVALIDATED, the 1H leg that made this a near-miss has reverted.** Fresh Kraken 1h bars this cycle: last completed close $93.55, now `current_above_prior_swing_high: False` against the $94.13 prior 1h swing high — the confirmed 1H breakout this entry was queued on one cycle ago is gone; price has pulled back inside the range (4h: close $93.55 also now below the 4h prior swing high $94.87, consistent). The basket-wide bounce that produced this near-miss and ETH/LINK's breakouts last cycle has partially faded for AAVE specifically, while ETH/LINK both held or extended. Not re-queued — a fresh, independently-confirmed 1H breakout with R:R still the sole gap would need to re-qualify from scratch. | **Historical record of the original entry, left as originally written:** Added 2026-12-18T15:37:25Z, item 4 (structural-target R:R 1.199:1 vs. the 1.5:1 floor, using the real 4H prior swing high $94.87 per §13.F's structural-target-priority rule) — see the superseded cell above for full detail. | 2026-12-18T15:37:25Z Kraken fallback 1h bars fresh, 4h cache-fresh | 2026-12-18T15:37:25Z | 1 | REMOVED |
| ~~XRP~~ | Crypto (§21) | **REMOVED 2026-12-18T14:37:30Z (Crypto 24/7 Scan) — INVALIDATED, confirmed structural breakdown.** Fresh Kraken 1h bars this cycle: `swing_points()` now reads `current_below_prior_swing_low: True` — 1h close $0.75034 vs. prior 1h swing low $0.75296, a genuine break, not a near-approach. This is part of a basket-wide breakdown this cycle: BTC, SOL, AAVE, HBAR, and AVAX all independently confirmed the same `current_below_prior_swing_low: True` condition on their own 1h charts simultaneously (see cycle note in `trades_log.md`) — XRP joining them negates the bullish near-miss thesis this entry was tracking (looking for an upside breakout), regardless of the unchanged bullish 4H Trend/State read (EMA9 0.76207>EMA20 0.74926) or the still-positive RS vs. BTC (+1.64pp, 24h: XRP -1.56% vs. BTC -3.20%) — a confirmed downside structural break overrides both per this file's standing practice (same treatment as the BTC/XRP 2026-12-08T01:37:35Z removals). Not re-queued — a fresh, independently-confirmed upside 1H breakout would need to re-qualify from scratch. | **Historical record of the near-miss tracking below, left as originally written.** | 2026-12-18T14:37:30Z Kraken fallback 1h bars fresh, 4h cache-fresh (`fetch_kraken_ohlc`, `status: "OK"`) | 2026-12-17T20:37:35Z | 19 | — |
| ~~AVAX~~ | Crypto (§21) | **REMOVED 2026-12-17T19:37:37Z (Crypto 24/7 Scan) — INVALIDATED, the confirmed 1H trigger from last cycle has reverted, and a second item has independently failed too.** Fresh Kraken 1h bars this cycle: the bar that fired last cycle's marginal breakout (t=1797526800, close $6.038, high $6.068) is now itself the new `prior_swing_high` ($6.068) — the current completed bar closed $6.051, which does **not** exceed that newly-set high, so `swing_points()` now reads `current_above_prior_swing_high: False` and item 7's 1H leg is pending again, not cleared. Separately, item 4's R:R, recomputed fresh from the current stop/target (stop = 1h prior swing low $5.914, target via 1.5×ATR14(1h)=$0.0525→$6.1324), came in at **0.594:1** (worse than last cycle's already-failing 0.664:1), and `validate_stop_distance()` now also shows the stop distance (2.26% of entry) **marginally exceeding** the 2.5×ATR ceiling (`exceeds_ceiling: True`) for the first time — a stop-distance condition that previously passed. Two items (7 and 4) now fail simultaneously, and the confirming evidence that made this a single-item gap last cycle has itself reversed — both independently meet this file's "invalidated" criterion. Not re-queued — a fresh, independently-confirmed 1H breakout with a passing R:R would need to re-qualify from scratch. | **Historical record of the prior two cycles' entries, left as originally written:** Added 2026-12-17T17:37:35Z citing item 7 pending (4H Location + Trend/State confirmed, 1H leg not yet fired). Reassessed 2026-12-17T18:37:48Z — item 7 fired for the first time (close $6.038 vs. prior 1h high $6.036, 2.87x §13.H volume baseline), shifting the sole failing item to 4 (R:R 0.664:1 vs. 1.5:1 floor; stop distance 2.05% of entry, within ceiling at that time). Item 2 RS vs. BTC at removal recomputed = +2.268pp (24h: AVAX +8.73% vs. BTC +6.47%), still a real if narrower driver than at original queuing (+2.25pp). Items 5/6 clean throughout. | 2026-12-17 fresh Kraken 1h+4h bars (`fetch_kraken_ohlc`, both `status: "OK"`) | 2026-12-17T17:37:35Z | 3 | 2026-12-27 |
| ~~AVAX~~ | Crypto (§21) | **CLEARED 2026-12-17T01:37:43Z (Crypto 24/7 Scan) — the 1H execution trigger has now fired. Full gate clear — removed from the queue, logged as WOULD-CLEAR, BLOCKED BY NEW-ENTRY PAUSE in `trades_log.md`, not a near-miss anymore.** A fresh completed 1H bar (t=1797465600) closed $5.733, clearing the prior 1H swing high $5.687 by 0.81% on 2.34x baseline volume — the exact gap this entry was queued on. No order placed; the NEW-ENTRY PAUSE remains fully in force. See `trades_log.md` for the complete evidence record. | **Historical record of the original entry, left as originally written:** item 7's 1H leg pending — `pullback_depth()` returned a real structure on both timeframes (4H depth 43.5%, 1H depth 25.0%), but neither completed bar had yet closed above its own prior swing high (4H $5.684 vs. $5.69; 1H $5.684 vs. $5.687). Item 2 (catalyst) confirmed via `get_news` (NYSE/Clear Street tokenization). Item 3: 3 of 5 role-groups cleared. Item 4 projected R:R 1.92-5.55:1 depending on stop reference. Items 5/6 clean. | 2026-12-17 fresh TradingView 1h+4h bars (`mcp-tv-get-ohlcv`, 80 bars each, first real TradingView success since the 2026-12-16 quota exhaustion) | 2026-12-17T00:37:20Z | 1 | 2026-12-27 |
| ~~AVAX~~ | Crypto (§21) | **REMOVED 2026-12-16T09:37:20Z (Crypto 24/7 Scan) — INVALIDATED, the 1H leg that made this a near-miss has reverted.** Fresh Kraken 1h bars this cycle: last completed close pulled back to $5.599 (from $5.631 last cycle), and `swing_points()` now reads `current_above_prior_swing_high: False` against the $5.642 prior swing high — the confirmed breakout is gone, price has round-tripped back inside the range (this pair's third breakout attempt this session to fade, after the one that filled-then-gap-exited and the one invalidated two cycles ago under AAVE's own prior queue slot). Not re-queued — a fresh, independently-confirmed 1H breakout with R:R still the sole gap would need to re-qualify from scratch. | **Historical record of the original entry, left as originally written:** Added 2026-12-16T08:37:22Z citing item 4 (R:R) — fails at realistic execution price given this pair's wide bid-ask spread. Breakout bar (07:00-08:00Z) closed $5.631 above the prior 1h swing high $5.628; stop at the breakout bar's own low ($5.53, same methodology as this pair's actual entry 3 cycles ago); target via 1.5×ATR(1h)=$0.0872 → $5.718. R:R at the stale breakout-bar close itself was already only 0.86:1, 1.17:1 at the fresh mark ($5.617), 0.34:1 at the realistic ask ($5.671) — all below the 1.5:1 floor. `validate_stop_distance()`: distance 1.54% of entry vs. a 2.59% ceiling — not exceeding, not flagged tight; the failure was on the reward side, not the stop. Item 2 cleared on both legs (RS vs. BTC +2.07 to +3.68pp across windows; catalyst still the NYSE/Clear Street Avalanche tokenization story). Item 3 4H Momentum confirmed via a 6-bar monotonic improving MACD histogram per §13.I. Items 5/6 clean. | 2026-12-16 fresh Kraken 1h bars (last completed bar t=1797404400 at queueing; t=1797408000 at removal, close $5.599 vs. prior swing high $5.642) | 2026-12-16T08:37:22Z | 2 | 2026-12-26 |
| ~~AAVE~~ | Crypto (§21) | **REMOVED 2026-12-16T06:37:18Z (Crypto 24/7 Scan) — INVALIDATED, the 1H leg that made this a near-miss has reverted.** Fresh Kraken 1h bars this cycle: last completed close pulled back to $86.76 (from $87.51/$87.12 the prior two cycles), and `swing_points()` now reads `current_above_prior_swing_high: False` against the $87.77 swing high set two cycles ago — the confirmed 1H breakout is gone; price has round-tripped back inside the range. This matches the basket-wide reversal that also stopped out the AVAX position taken last cycle (see `trades_log.md`, 2026-12-16T06:37:18Z). Not re-queued — a fresh, independently-confirmed 1H breakout with R:R still the sole gap would need to re-qualify from scratch. | **Historical record of the original and reassessment entries, left as originally written:** Added 2026-12-16T04:37:34Z (item 4, R:R 1.42:1 vs. 1.5:1 at a fresh mark price, vs. 2.11:1 on the stale completed-bar close — the `finalize_candidate()` staleness check). Reassessed 2026-12-16T05:37:20Z — still a near-miss, but worsened: live price had slipped to just below the candidate stop ($87.085 mark vs. $87.11 candidate stop). The 1h breakout continued one more bar (close $87.51, new swing high $87.77, new breakout-bar low $87.11), which would have been the tighter stop — but a fresh `get_crypto_quotes` call this cycle returned mark **$87.085026775** (bid $86.229 / ask $87.94105355), already **below** that $87.11 candidate stop. A long entry priced below its own candidate stop is not a valid setup at all this cycle — not merely a failed R:R, but price has round-tripped back through the level that would have protected it. Not advanced to item 4 scoring on this basis; still logged as the single open item (4) since items 1/2/3/5/6 are otherwise unchanged from the prior cycle's pass, but flagged that the gap has widened, not narrowed. | Item 1 presumed tradable (unchanged). Item 2: RS vs. BTC over 24h recomputed this cycle = AAVE +2.579% vs. BTC +0.648% = **+1.93pp** — weaker than last cycle's +3.33pp, since BTC itself is now rallying alongside the whole basket (the divergence that supported the RS case has narrowed). Item 3/7 — 4H Momentum still confirms (same monotonic-improving MACD histogram trend, unchanged bar). 1H Location still confirms (new breakout, `above_prior_high: True`), but this cycle's breakout bar's own volume (66.35) was far below the §13.H baseline (485.42) = **0.14x** — does NOT confirm Volume this bar (unlike the prior bar's 2.29x) — Momentum/Location still independently sufficient regardless. Items 5/6 clean. | 2026-12-16 fresh Kraken 1h+4h bars, last completed 1h bar t=1797393600; live `get_crypto_quotes` mark $87.085026775/bid $86.229/ask $87.94105355 at evaluation | 2026-12-16T04:37:34Z | 2 | 2026-12-26 |
| ~~LINK~~ | Crypto (§21) | **REMOVED 2026-12-15T21:37:29Z (Crypto 24/7 Scan) — INVALIDATED, the 1H leg that made this a single-item near-miss has reverted.** Fresh Kraken 1h bars this cycle: last completed close fell to $7.06471 (from $7.12064 last cycle), and `swing_points()` now reads `current_above_prior_swing_high: False` (close $7.06471 vs. prior swing high $7.1793) — the confirmed 1H breakout that was the entire basis for queuing this is gone; price pulled back below it. 4H leg is unchanged (same last-completed 4h bar, 16:00-20:00Z, still hasn't rolled — EMA9<EMA20, RSI14 45.52, no breakout), so item 3 now fails on **both** legs, not the single isolated 4H leg originally logged. Per this file's own stated criterion (applied consistently to the AAVE 2026-12-09 and 2026-12-14 removals above: a genuine near-miss fails exactly one named item), this no longer qualifies. Not re-queued — a fresh, independently-confirmed 1H breakout with 4H still the sole gap would need to re-qualify from scratch. | **Historical record of the original entry, left as originally written:** Added 2026-12-15T20:37:29Z (Crypto 24/7 Scan), full real `tv_structure.py` computation on fresh Kraken bars. Item 3's 4H-setup leg failed — the compound "4H setup plus 1H trigger" requirement was only half met. 4H: EMA9<EMA20 (bearish), RSI14(4h) 45.52, no confirmed 4h breakout, `pullback_depth()`(4h) 44.5%. Item 1 presumed from standing allowlist membership. Item 2: RS vs. BTC over 24h = LINK +0.17% vs. BTC -2.90% = +3.07pp, judged a genuine checkable RS driver despite sitting below the informal ~4-5pp bar applied to a different AAVE case. Item 3's 1H leg fully confirmed all four checkable role-groups: Trend/State (EMA9>EMA20), Location (`current_above_prior_swing_high: True`, close $7.12064 vs. prior 1h swing high $7.11748), Momentum (RSI14(1h) 78.07, MACD(1h) hist +0.03413), Volume (breakout-bar volume 53,033 vs. §13.H 3-bar baseline 13,704.7 = 3.87x). Item 4: entry $7.12064, stop at breakout bar's own low $7.05283 (distance 0.95% of entry, clears ceiling), target via 1.5×ATR(1h) $7.24841, R:R 1.884:1, clears the 1.5:1 floor. Items 5/6 clean. | 2026-12-15 fresh Kraken 1h+4h bars (`fetch_kraken_ohlc`, both `status: "OK"`, merged into cache) | 2026-12-15T20:37:29Z | 2 | — |
| ~~AAVE~~ | Crypto (§21) | **REMOVED 2026-12-14T18:37:32Z (Crypto 24/7 Scan) — INELIGIBLE, not a near-miss at all: no instrument path.** This entry's every computation (`atr_target(..., 'short', ...)`, `risk_reward(..., 'short')`) was for a **short/bearish** AAVE position — but §21 item 2 permits spot, buy-to-open longs only, with no shorting, no margin, no inverse/short crypto product on the allowlist, and no §21 equivalent of §18/§19's put-option bearish path or §22's inverse-ETF path. A bearish AAVE thesis has never had any way to be executed under this policy, regardless of what item 2 (RS/catalyst) showed on any prior cycle — this was never "failing exactly one item," it was ineligible on instrument grounds from the moment it was queued. See the queue narrative above for the full correction. Not re-queued; a future AAVE entry here must be a genuine **long** setup. | **Historical record of the original (mistaken) entries, left as originally written:** first queued 2026-12-14T16:37:34Z citing a confirmed breakdown (`current_below_prior_swing_low: True` on both 4H/1H), bearish Trend/State and Momentum, and R:R computed on a short basis (entry $87.63, stop $88.97 above entry, target $84.65565 below entry, R:R≈2.22:1) — all correctly computed as a short thesis, which is exactly the problem. Reassessed 2026-12-14T17:37:23Z on the same (ineligible) short basis, R:R recomputed to ≈2.573:1, item 2 (RS vs. BTC) still cited as the blocker at +0.466pp. Both cycles' technical work was real and accurate; the error was treating a bearish crypto setup as queueable at all. | 2026-12-14 1h/4h completed Kraken bars + live `get_crypto_quotes` | 2026-12-14T16:37:34Z | 2 | — |
| ~~AAVE~~ | Crypto (§21) | **REMOVED 2026-12-09T17:37:20Z (Crypto 24/7 Scan) — INVALIDATED, two items now fail, not one.** Fresh Kraken recompute this cycle: 1H `current_above_prior_swing_high` is still False (last_close 91.34, prior_swing_high 94.15, pullback_depth 49.2%) — item 7 fails for the second consecutive cycle (first failed at 16:37:31Z). 4H also no longer confirms a breakout (`current_above_prior_swing_high: False`, close 92.58 vs. prior_swing_high 92.63 — essentially flat, not above). RSI14(1h) cooling further, 78.13→74.46 since the original 15:37:19Z entry. Per this file's own stated criterion (a genuine near-miss fails *exactly one* named item, applied consistently to every other removal in this table — XRP/SOL/BTC/LINK above), this entry stopped qualifying the moment item 7 failed alongside item 4 at 16:37:31Z; that cycle's update correctly narrated the item-7 failure but left the "Failed item (exact)" column showing only item 4, which this entry now corrects honestly rather than silently. Not re-queued — a fresh breakout with a clean single-item gap would need to re-qualify from scratch. | **Historical record of the original entry below, left as originally written:** **Added 2026-12-09T15:37:19Z (Crypto 24/7 Scan), full real `tv_structure.py` computation, not estimated.** Item 1 (liquid, not halted) presumed from standing allowlist membership (not separately re-checked via `get_currency_pairs` this cycle, since the trade never reached order placement). Item 2 (catalyst) CONFIRMED via `get_news`: "Aave Monthly Revenue Tops $16 Million for First Time, Setting Record" (published ~2026-12-08) and "Aave Was Integrated with Balance DeFi" (published ~2026-12-09, most recent) — two genuine, dated, protocol-specific positive developments, not generic price commentary. (RS vs. BTC checked too and does NOT independently clear: AAVE underperforms BTC over 24h, -7.02pp; marginally outperforms over 6h, +0.53pp — well under the ~4-5pp bar for a genuine edge — but item 2 only needs ONE of catalyst/RS/sector-tailwind, and the catalyst leg clears on its own.) Item 3 (confirmations): ALL FOUR checkable role-groups confirm on 1h — Trend/State (EMA9 89.89>EMA20 89.31, price 92.86 above both), Momentum (RSI14 78.13, MACD 0.533>signal 0.228, both improving), Location/breakout (`current_above_prior_swing_high: True`, swing_high 93.46 > prior_swing_high 91.0), Volume (last bar 9017.16 vs. 3-bar §13.H baseline 4896.04 = 1.84x). 4H setup also confirms (EMA9 88.28>EMA20 86.97, RSI14 57.34, MACD 0.987>signal 0.470, all bullish) — item 7 clears (4H setup + 1H breakout trigger). **Item 4 is the real, isolated blocker**: `validate_stop_distance` confirms the stop itself is fine either way (distance 2.22-2.92% of entry, under the 2.5×ATR ceiling of 3.025, no tight-stop flag) — the problem is R:R, not stop placement. At entry 92.86 with the 1.5×ATR(1h)=1.815 target (94.675): a stop just beyond the broken level (90.80) gives **R:R 0.88:1**; a stop below the breakout bar's own low (90.15) gives **R:R 0.67:1**. Neither clears 1.5:1. The nearest real structural target (4H prior swing high 94.48, 9 bars back) does no better (R:R ≈0.60:1 at the wider stop). This is a genuine, computed single-item near-miss — a real catalyst and a clean, fully-confirmed breakout that simply doesn't have enough room to the nearest realistic target relative to the stop this volatility requires. **Reassessed 2026-12-09T16:37:31Z (Crypto 24/7 Scan), Kraken fallback (TradingView budget <10% remaining, conserved):** the breakout has faded rather than continued — 1h `current_above_prior_swing_high` is now False (price pulled back below the prior swing high), live mark $91.70 is now below even the completed-bar pullback_low ($92.41), and the live mark trails BTC's move off the same reference point (AAVE +4.3% vs. BTC +6.7% since the last session boundary) — no fresher RS edge has opened up. Item 4 remains unmet; if anything the setup has weakened rather than improved. Still queued, cycles_checked=2. | 2026-12-09 1h/4h completed bars (TradingView + Kraken) + live quotes/`get_news` | 2026-12-09T15:37:19Z | 2 | 2026-12-19 |
| ~~XRP~~ | **REMOVED 2026-12-08T10:37:32Z (Crypto 24/7 Scan) — INVALIDATED, full re-verification finds a second failing item.** This cycle used TradingView (available today, not quota-exhausted) rather than the Kraken fallback used in recent cycles — per the queue's own mandatory full-item re-check ("never just re-check the one item that previously failed"), item 2 (catalyst/RS vs. BTC) was recomputed directly rather than carried forward as presumed-passing: XRP shows RS vs. BTC of -0.934pp over 24h and only +0.085pp over 48h — both well below the ~4-5pp bar this queue has applied consistently all session to separate a genuine name-specific edge from noise, and no catalyst is on file for XRP. Item 7 also still fails (1H close $0.7934, 0.63% below prior swing high $0.7984). With two items failing rather than exactly one, this is not a genuine near-miss by this file's own entry criteria — removed as invalidated. Flagged honestly: it is not clear item 2 was ever fully re-verified on a prior cycle rather than carried forward unchecked: the RS/catalyst field was never populated in this table's own "Other items' status" column for XRP. Not re-queued. | — | — | — | — | — | — |
| ~~SOL~~ | **REMOVED 2026-12-08T06:37:24Z (Crypto 24/7 Scan) — INVALIDATED (a different item now fails).** Item 7 cleared this cycle (1H close $59.87 broke above prior swing high $59.72), but item 2 (RS/catalyst) now fails: SOL underperforms BTC on both the 6h (+1.60% vs. BTC +1.24%, nominally +0.36pp — but see confirmation weakness below) and 24h window (-3.04% vs. BTC -1.20%, -1.84pp) — net a weak, inconsistent case, and confirmation is also weak: only Location confirms (Trend/State EMA9<EMA20 still bearish; Momentum RSI14(1H) 29.19, well below 45 and declining further from 33.42; Volume only 1.05x, under the 1.2x baseline). A marginal (+0.25%) breakout on weak volume/momentum/no clear RS edge — removed, not carried forward as a near-miss (the failing item changed from "no trigger" to "no qualifying driver," a different kind of gap, not a closer approach to clearing). | — | — | — | — | — | — |
| ~~BTC~~ | **REMOVED 2026-12-08T09:37:30Z (Crypto 24/7 Scan) — INVALIDATED (a different item now fails, same shape as SOL's 06:37:24Z removal).** Item 7 cleared this cycle: 1H close $47,773.70 broke above the prior 1H swing high $47,712.1 (`current_above_prior_swing_high: True`, new swing high $47,954.80). But item 2 (catalyst/RS) still fails as it structurally always does for BTC itself — no RS-vs-BTC comparison is possible against itself, and no catalyst has been verified. The failing item changed from "no trigger" to "no qualifying driver" — a different kind of gap, not a closer approach to clearing. Removed, not carried forward as a near-miss. | — | — | — | — | — | — |
| ~~LINK~~ | **REMOVED 2026-12-08T09:37:30Z (Crypto 24/7 Scan) — INVALIDATED (a different item now fails, same shape as SOL's 06:37:24Z removal).** Item 7 cleared this cycle: 1H close $7.47167 broke above the prior 1H swing high $7.46938 (`current_above_prior_swing_high: True`, new swing high $7.49149). But item 2 (RS/catalyst) now fails: LINK underperforms BTC over 24h (LINK -3.381% vs. BTC -1.614%, RS -1.766pp) — no qualifying driver. Removed, not carried forward as a near-miss. | — | — | — | — | — | — |
| ~~AAVE~~ | **CLEARED 2026-12-08T04:37:23Z (Crypto 24/7 Scan) — real breakout confirmed, entry taken.** 1H close $86.00 broke above the prior 1H swing high $85.98 (`current_above_prior_swing_high: True`) — the Location/breakout confirmation. Trend/State confirmed (1H and 4H EMA9>EMA20). Momentum confirmed (RSI14(1H) 67.96, up sharply and clearly improving over the last 3 cycles: 50.15→61.73→67.96). RS vs. BTC: AAVE +3.63% off its 24h low vs. BTC +2.15% (+1.48pp), a specific, checkable driver. Stop placed at the confirmed 1H swing low ($84.59, not the broken level itself, since the live bid had already fallen below the broken-level stop candidate — a wide ~2% bid/ask spread, flagged). `validate_stop_distance` at the actual fill ($86.83613528): distance $2.24613528 (2.59% of entry) vs. 2.5×ATR14(1h) ceiling $2.457 — clears; above the 0.5×ATR flag threshold — no tight-stop flag. R:R at the actual fill via 1.5×ATR(4h) target: **1.586:1** — clears the 1.5:1 floor. See `trades_log.md` for the full Trade Card. Removed from queue — a live position now, not a near-miss. | — | — | — | — | — | — |
| ~~BTC~~ | **REMOVED 2026-12-08T01:37:35Z (Crypto 24/7 Scan) — INVALIDATED, confirmed structural breakdown.** `swing_points()` on the 1H chart now shows `current_below_prior_swing_low: True` (prior 1H swing low $47,296.3, 1H close now $46,933.9, below it) — a genuine break, joining the broader session-wide breakdown. RSI14(1H) 40.89 (~flat vs. 40.71), EMA9(47384)>EMA20(47266) still nominally bullish but the swing-low break controls. Removed, not carried forward. | — | — | — | — | — | — |
| ~~XRP~~ | **REMOVED 2026-12-08T01:37:35Z (Crypto 24/7 Scan) — INVALIDATED, confirmed structural breakdown.** `swing_points()` on the 1H chart now shows `current_below_prior_swing_low: True` (prior 1H swing low $0.78578, 1H close now $0.78455, below it). RSI14(1H) 39.10 (up slightly from 35.82) but the structural break controls. Removed, not carried forward. | — | — | — | — | — | — |
| ~~ETH~~ | **Still removed, confirmed again this cycle.** 1H close $1,434.15, still below prior swing low $1,441.71 (`current_below_prior_swing_low: True`). RSI14(1H) 29.06 (down from 26.48 last cycle — essentially unchanged, still weak). Not re-queued. | — | — | — | — | — | — |
| ~~LINK~~ | **Still removed, confirmed again this cycle.** 1H close $7.37763, still below prior swing low $7.41623 (`current_below_prior_swing_low: True`). RSI14(1H) 29.82 (~flat vs. 28.98). Not re-queued. | — | — | — | — | — | — |
| ~~AVAX~~ | **Still removed, confirmed again this cycle.** 1H close $5.566, still below prior swing low $5.569 (`current_below_prior_swing_low: True`). RSI14(1H) 30.02 (~flat vs. 26.72). Not re-queued. | — | — | — | — | — | — |
| ~~HBAR~~ | **Stopped out this cycle (between the 00:37:27Z and 01:37:35Z firings) — resting stop filled at avg $0.04829693, 11,220.53 units, realized P&L ≈-$33.62.** Now flat and re-eligible as an ordinary allowlist candidate. Screened fresh this cycle: 1H close $0.04873, below prior swing low $0.04901 (`current_below_prior_swing_low: True`) — confirmed breakdown, same as the rest of the allowlist. Not queued (no bullish case). See `trades_log.md` for the full stop-out record. | — | — | — | — | — | — |
| ~~SOL~~ | **Still not re-queued as of 2026-12-08T01:37:35Z (Crypto 24/7 Scan).** 1H close $58.93, essentially sitting at its prior swing low $58.91 (`current_below_prior_swing_low` False — has not yet broken, but offers no margin). RSI14(1H) 13.64 — extremely oversold, the weakest read of the entire allowlist. No bullish case to queue. | — | — | — | — | — | — |

**Note on this cycle's reassessment:** the structural breakdown that began with ETH/LINK/AVAX last cycle **spread to BTC and XRP this cycle** — both now show `current_below_prior_swing_low: True` on the 1H chart, leaving **AAVE as the only pair on the entire 8-name allowlist still structurally intact** (not broken below its own prior 1H swing low), though its near-breakout condition keeps drifting further away rather than closer (1.22% below swing high, vs. 1.1% last cycle). **HBAR's resting stop fired between cycles**, closing the account's one open crypto position at a realized loss of ≈-$33.62 — the structural softening flagged on HBAR's own chart over the prior several cycles played out as designed via the resting broker stop, with no cycle-level action needed or possible (the stop executes at the broker the moment price trades through it, independent of the hourly check). This is the account's first crypto stop-out of the new UTC day (2026-12-08) — the §6 same-day 2-stop-out cooldown is NOT triggered (1 of 2 needed).

**Methodology, this cycle:** all 16 Kraken fallback calls (8 pairs × 2 timeframes) — zero
TradingView calls spent, proactively conserving the still-low daily quota. Real computed
EMA9/20, RSI14, ATR14, `swing_points()`, `pullback_depth()`, and §13.H volume baseline for every
pair — no fabricated values. **AAVE is the one to watch most closely next cycle** — nearest to a
genuine breakout of the seven.

**Reassessed again 2026-12-07T17:37:41Z (Crypto 24/7 Scan) — fully fresh Kraken data, all 16
calls, zero TradingView spend.** The anticipated bounce referenced in the 16:37Z methodology
note below did **not** broadly materialize by this hour — momentum (1H RSI) fell across the
board (BTC 59.18→52.53, ETH 59.88→42.29, SOL 52.14→36.86, XRP 63.57→52.72, LINK 49.12→36.28,
AAVE 47.22→32.17, AVAX 50.60→35.42), consistent with the same broad equity-market risk-off
decline logged on the Mode B/C Fresh Candle trigger this hour (`trades_log.md`,
2026-12-07T17:03:29Z entry). **SOL deteriorated into a genuinely different failure** — broke
below its prior 1H swing low (`current_below_prior_swing_low: True`), invalidating the
pullback-to-support thesis rather than merely deepening it; `pullback_depth()` now returns
`None`. **AAVE moved further from breakout** ($1.65 away vs. last cycle's $0.25), reversing its
"closest of the 7" status. BTC and XRP are the two bright spots — both show a genuinely
*shallower* pullback this hour (BTC 74.3%→39.3%, XRP 73.1%→58.8%) even as momentum cooled,
suggesting a higher low is forming on those two specifically while the rest of the group
weakens. No pair confirms a breakout/reclaim this cycle — item 7 still blocks every one.
HBAR's one open position (11,220.53 units, cost basis $575.53/avg $0.05129) remains protected
by its resting stop (confirmed, $0.0483, full quantity) and is currently at an unrealized loss
(~-2.8%, mark $0.049836) — not yet profitable, so the breakeven-at-+1R rule has not triggered;
no action needed this cycle.

**Methodology note for this cycle's reassessment:** a `get_ohlcv` call mid-cycle returned a
`usage_notice`: *"Less than 10% of your daily tool-call quota remains."* Every pair's verdict
above rests on real, already-fetched completed-bar price data (no fabricated RSI/MACD/ATR) — the
full `tv_structure.py` EMA/RSI/MACD/ATR/`validate_stop_distance` pipeline was not run this cycle
to conserve the remaining quota. All 7 pairs above show the **identical structural pattern**: a
multi-hour pullback/decline across the last several *completed* 1H bars, with the *currently
forming* 1H candle (closes ~16:00 UTC, i.e. the very next Crypto 24/7 cycle) showing a sharp
reversal higher that cannot be used as evidence yet. This looks like a real, synchronized
market-wide bounce — but §21 item 7 requires a confirmed completed-bar trigger, and none exists
yet for any pair. **High priority for the very next cycle** — the deciding candle closes before
it fires.

**§6 circuit breaker ACTIVE as of this cycle (2026-12-06T19:37:43Z) — same-day 2-stop-out
cooldown.** AAVE's $82.40 re-entry stop (placed 18:37:42Z) was itself triggered and filled at
avg $82.38062602 (14.76135 units) at 2026-12-06T18:45:33.829Z — realized P&L **-$26.54**, only
~8 minutes after that re-entry. This is the account's **second stop-out of the calendar day
across Mode B/C/crypto combined** (both on AAVE: first at 17:16:56.816Z, -$30.50; second at
18:45:33.829Z, -$26.54 — combined AAVE round-trip losses today: **-$57.04**). Per §6, this
triggers "no new entries in any mode for the remainder of that day" — this cooldown **lifts
only at the next "Mode B/C First Scan of Day" trigger (trig_01RN6ZbtgxKpoDApzmGswWAs)**, which
will not fire until Monday (2026-12-06 is a Sunday), **never automatically at UTC midnight**.
The five reassessments above are therefore informational only this cycle and every cycle until
that trigger explicitly clears it — no new crypto entry can be placed regardless of gate
status, even for a pair that would otherwise fully clear. See `trades_log.md`'s
2026-12-06T19:37:43Z entry for the full exit Trade Card and circuit-breaker declaration.

**UPDATE 2026-12-07T15:03:44Z (Mode B/C First Scan of Day): this cooldown is now CLEARED** —
that First Scan cycle was the first to fire since the second stop-out above, and per §6/§14 it
is the designated clearing point. New crypto entries are possible again as of that cycle,
subject to every other gate/breaker independently (see the table above for this cycle's own
fresh reassessment, which found a different, unrelated blocker — item 7 — on every pair).

**AAVE — removed from the queue this cycle, CLEARED INTO A REAL RE-ENTRY TRADE
(2026-12-06T18:37:42Z), ~1h20m after this same ticker's stop-out.** RS vs BTC strengthened back
above the real-driver bar (+3.40pp → **+4.69pp**, AAVE +18.95% vs BTC +14.26%) — item 2 clears.
Every other item already held (R:R 4.097:1, item 3 2/5, item 7 pullback-hold). **This is the
re-entry explicitly flagged as a possibility in the prior two queue entries** — §21 carries no
same-day/same-ticker-after-a-loss restriction, so it proceeded per current written policy.
**Real-world complication found at placement, not anticipated**: the intended stop ($82.59, the
same broken-level pivot used on both the original entry and this one) was REJECTED by the broker
— "Stop sell orders can't have a stop price above the current bid price" — because the bid had
fallen to $82.554 by the time the stop was placed (~12 seconds after the market-buy fill, during
which the bid continued drifting down through the intended stop level). Placed instead at
**$82.40**, the nearest practical level that cleared the immediate-trigger guard with a small
buffer — a real, structural-rationale compromise (not arbitrary), logged explicitly as a
deviation from the intended $82.59. See `trades_log.md`'s 2026-12-06T18:37:42Z entry for the
full Trade Card, including the bid-ask-spread risk this incident surfaced (the stop sits closer
to the live bid than the ask-based R:R math implies).

**XRP — existing position, re-screened as if fresh this cycle (informational only, no add).**
R:R 1.867:1 (passes), but RS vs BTC -3.08pp (negative) — item 2 fails, same conclusion as last
cycle. Not at breakeven either. Not queued.

**AAVE — never re-queued, CLEARED INTO A REAL TRADE this cycle (2026-12-06T16:37:50Z).** On
the fresh 12:00-16:00Z 4H bar (a broad breakout across nearly the entire allowlist), AAVE's
stop reset to the newly-broken level ($82.59, much closer to live price than the stale $79.17
used the last 3 cycles) — R:R recovered to **2.367:1**. RS vs BTC +4.43pp, above the real-driver
bar — item 2 clears too. Every item now passes: item 1 ✓, item 2 (+4.43pp) ✓, item 3
(Location/breakout + Volume, 2.05x baseline — 2 of 5) ✓, item 4 (stop $82.59, R:R 2.367:1,
distance 3.27% clean) ✓, item 5/6 ✓, item 7 (1H pullback holding EMA9) ✓. Bought 11.24103 AAVE
@ avg $85.29756642 ($958.84), stop placed and confirmed resting at $82.59. See `trades_log.md`'s
2026-12-06T16:37:50Z entry for the full Trade Card.

**Removed 2026-12-06T16:37:50Z — SOL, reassessed and invalidated.** The fresh 12:00-16:00Z 4H
bar reset SOL's stop to the newly-broken level ($60.26, closer than the stale $59.73) — but R:R
still fell below the floor: 1.660:1 → **1.442:1** (entry ask $63.44352314, distance 5.02% of
entry). RS vs BTC +3.54pp, still below the ~4pp real-driver bar — item 2 fails too. Two items
now fail simultaneously (item 2 and item 4), where previously only item 2 did. Removed as
invalidated.

**XRP — existing position, re-screened as if fresh (informational only, no add).** On the new
4H bar, R:R barely clears (1.538:1, stop reset to $0.75499), but RS vs BTC is now negative
(-2.96pp) — item 2 fails. Consistent with not adding to the existing position (not yet at
breakeven either). Not queued — this ticker already has a real position; the near-miss queue
tracks unentered candidates only.

**AVAX — rechecked, still an ordinary reject, not queued.** R:R 1.453:1 (fails) and RS -0.02pp
(essentially flat/negative) — two failures, same as last cycle's invalidation. Remains out of
the queue.

**Removed 2026-12-06T15:37:48Z — AAVE, reassessed and invalidated after 3 consecutive
single-item cycles.** Price extended further (live ask $84.64665, up from $84.23804 last cycle)
while the fixed $79.17 stop stayed unchanged, widening the stop distance to 6.47% of entry — R:R
fell back below the floor (1.284:1 → **1.188:1**). At the same time, RS vs BTC narrowed again as
BTC itself kept pace (AAVE +19.57% vs BTC +16.09% = **+3.49pp**, back below the ~4pp real-driver
bar). For the first time across AAVE's 4 cycles in this queue, **both item 2 and item 4 fail
simultaneously** — every prior check had exactly one failing, alternating. This is a genuine
invalidation of the single-item-near-miss premise, not a continuation of the oscillation.
Removed. Re-add fresh if a future cycle shows exactly one item failing again.

**Removed 2026-12-06T15:37:48Z — LINK, reassessed and invalidated.** RS vs BTC remains
meaningfully negative (-3.76pp, essentially unchanged), but R:R has now also failed for the
first time this ticker was queued: 1.729:1 → **1.419:1** (stop $7.32373 unchanged, entry ask
$7.71201544, distance widened to 5.03% of entry). Two items now fail simultaneously (item 2 and
item 4) where previously only item 2 did. Removed as invalidated.

**Removed 2026-12-06T14:37:25Z — AVAX, reassessed and invalidated after just 1 cycle queued.**
Queued last cycle as a single-item near-miss (item 2 only, R:R passing at 1.883:1). This cycle,
as price bounced back toward $5.70 (live ask $5.69600, up from $5.62816 last cycle) while the
stop stayed fixed at $5.422, R:R fell back below the floor (1.883:1 → **1.417:1**) — a second
item now fails simultaneously alongside item 2's still-negative RS (-0.69pp this cycle). Unlike
AAVE (which has shown exactly one failing item on every check, alternating which one), AVAX now
has two failing items at once on its very first reassessment — a genuine invalidation of the
single-item-near-miss premise, not a continuing near-miss. Removed. Re-add fresh if a future
cycle shows exactly one item failing again.

**BTC — rechecked again this cycle, still an ordinary reject, not queued.** R:R flipped back to
failing (1.501:1 → 1.316:1) as price bounced off its own 40h-window low. Item 3 (0 of 5
confirmation role-groups on the unchanged 4H bar) and item 2 (no RS-vs-self possible) still both
fail regardless — three total failures this cycle, the least-close to qualifying of any pair
checked.

**XRP — never queued, cleared into a real trade this cycle (2026-12-06T13:37:47Z).** RS vs BTC
+4.88pp (XRP +17.51% vs BTC +12.63% over the 40h bounce) — above the ~4-5pp bar this file
applies to distinguish a real driver from noise (same bar AAVE's +3.83pp this cycle fell below).
Item 3 (Momentum, MACD hist improving), item 4 (stop $0.73823 — 4H pullback low — entry ask
$0.7712128, distance 4.28% of entry, target $0.83773, R:R 1.671:1), and item 7 (1H fresh bar
EMA9>EMA20 bullish, RSI14(1h) 78.20) all cleared. Bought 945.654 XRP @ avg $0.774401802
($732.32), stop placed and confirmed resting at $0.739. See `trades_log.md`'s
2026-12-06T13:37:47Z entry for the full Trade Card.

**BTC — rechecked this cycle, still an ordinary reject, not queued.** Item 4 (R:R) flipped to
passing (1.041:1 → 1.501:1, same pullback-driven effect as AAVE/SOL/ETH/LINK/AVAX above), but
two items still fail: item 3 (0 of 5 confirmation role-groups on the unchanged 4H bar — Trend/
State, Location, Volume, and Momentum all fail outright, no computable 4H setup at all) and item
2 (no relative-strength comparison is possible against BTC for BTC itself, and no catalyst has
been checked — TradingView news exhausted). Two independent failures, not a single-item
near-miss — not queued.

**Removed 2026-12-06T01:37Z — HBAR, reassessed and invalidated: the breakout that justified queuing it has rolled over.** Queued at the 00:37:31Z cycle on a clean breakout (4H close $0.05326 above the prior 4H swing high $0.04718, 1H close above the then-prior 1H swing high $0.05179). This cycle's full re-gate using the FULL current test (not just the previously-failed R:R item), on fresh completed bars: the 4H picture is unchanged (same last-completed 4H bar, t=1796500800 — a new 4H bar hasn't closed yet; EMA9 0.047184 < EMA20 0.047936, Trend/State still fails; RSI14(4H) 52.76, MACD hist +0.000324, Momentum still clears). But the **1H execution trigger has failed on fresh data**: the newly-completed 1H bar (t=1796515200, close $0.05309) sits *below* the most recent confirmed 1H swing high ($0.05373, set by the intervening bar at t=1796511600) — `current_above_prior_swing_high: False`, versus the clean breakout read at queue time. RSI14(1H) is now 78.70 — extremely overbought, not a fresh momentum confirmation. A fresh live quote at reassessment time (mark $0.05086519, ask $0.05138338, as of 2026-12-05T20:41:59 ET) confirms price has kept falling — down from the $0.0552594 ask at queue time, through the $0.05183665 mark checked earlier this hour, to $0.05087 now: a ~45% giveback of the entire breakout's intraday range (high $0.05537 down to current mark, relative to the pre-breakout base ~$0.04536). This is a real, continuing reversal, not noise — the Location/1H-trigger confirmation the near-miss relied on no longer holds, and chasing a fading move here would violate the no-chasing discipline already applied once at queue time. Removed as invalidated rather than left as a stale near-miss. Re-add fresh if HBAR produces a new, independently-confirmed breakout/reclaim on a future cycle — this is not a ban on the name.


**tvremix recovered since this file's creation** — 8 consecutive successful crypto cycles logged
(2026-11-03T22:38Z through 2026-11-04T05:38Z, `tvremix_consecutive_failed_cycles: 0` throughout);
the "DATA_BLOCKED" note below is now stale history, left only for audit context.

| Symbol | Instrument | Failed item (exact) | Other items' status | Data timestamp used | Added | Cycles checked | Expires (10 days) |
|---|---|---|---|---|---|---|---|
| ~~SOL~~ | **REMOVED 2026-12-01T08:37:39Z (Crypto 24/7 Scan) — INVALIDATED, the 4H leg itself is now gone, not just the 1H trigger.** Through the last 5 cycles this near-miss's defining feature was a confirmed 4H setup (above the $72.76 level) waiting on a 1H trigger. This cycle the 4H swing-high recomputed to $73.97 (the same level the 1h leg had been stuck under) and the last completed 4h bar closed $73.10 — now below it, `above_sh: False` on **both** timeframes. This is a different, more structural failure than the one that qualified this as a near-miss (a confirmed daily-equivalent setup just waiting on timing) — item 7 now fails completely, not narrowly. Consistent with a broader allowlist-wide pullback this cycle: ETH, XRP, LINK, AAVE, HBAR, and AVAX all lost their 4H confirmation too (only BTC's 4H setup held, and BTC still has no catalyst/RS-vs-self to clear item 2 regardless). Removed per protocol rather than left queued on a technicality — not a dead thesis necessarily, but a genuinely different gap than what was being tracked. | — | — | — | — | — | — |
| ~~AAVE~~ | **REMOVED 2026-12-01T05:38:01Z (Crypto 24/7 Scan) — CLEARED (passes every gate item on paper), but NOT entered — capacity cap (2/2, AVAX+LINK) blocks any new position this cycle.** Fresh completed 1h bar closed $97.80, now above the recomputed swing high ($97.79, `above_sh: True` — confirmed, not just a live tick). Ask $98.1112674, stop $97.70 (just below the broken level), distance $0.4113 (0.419% of entry) — within the 2.5×ATR(1h) ceiling ($2.934) but inside 0.5×ATR ($0.587) → `needs_structural_justification: True`; independently checked and the level IS a genuine confirmed swing-high pivot (not an arbitrary tight placement), so this flag is resolved, not a blocker. Target $99.8716 (entry+1.5×ATR=$1.7604), reward $1.7604 → **R:R 4.28:1** on paper. RS vs. BTC still strongly positive. **Not removed as a trade — removed because it no longer fits this file's near-miss definition (a single failing gate item); it is now capacity-blocked, a different kind of constraint.** Per the queue's own no-fast-track rule, if a slot frees up (AVAX or LINK closes), AAVE must be re-evaluated completely fresh next cycle, not fast-tracked from this entry — and that fresh check should weigh plainly that this result rests on a very tight (sub-0.5×ATR) stop on a pair with thin 1h breakout-bar volume (0.35x baseline) and an extreme RSI (82.39), on the same wide-spread (~1.95% bid/ask) pair class that has degraded as-executed R:R on every recent fill this session (SOL, AVAX, LINK) — the planned 4.28:1 should not be assumed to survive contact with a live bid the way it reads on paper. | — | — | — | — | — | — |
| ~~AAVE~~ | **REMOVED 2026-12-01T00:38:03Z (Crypto 24/7 Scan) — INVALIDATED, a different item now blocks (item 7, not item 4).** Price stalled right at its own 1h resistance this cycle: fresh completed 1h bar (t=1796079600) closed $95.59, still just under the prior 1h swing high ($95.66) — `current_above_prior_swing_high: False`, the first time in 3 cycles this pair has NOT confirmed a fresh 1h breakout. The 4H chart did clear its own breakout ($95.59 > 4h prior swing high $93.59) and every confirmation role-group remains strong (RSI14(1h) 71.8, now quite extended; MACD histogram +0.29047; EMA9>20>50 bullish). R:R is no longer the blocker — this is a genuine item-7 gap (4H setup confirmed, but no independently-confirmed 1H execution trigger this cycle), not the R:R-only gap that qualified this near-miss the last two cycles. Removed as invalidated per protocol (a different structural item now fails) — **not a dead thesis**, extremely close (within $0.07 of the 1h trigger level with RSI already extended), re-add immediately if a future cycle's 1h close clears $95.66. | — | — | — | — | — | — |
| ~~ETH~~ | **REMOVED 2026-12-01T00:38:03Z (Crypto 24/7 Scan) — INVALIDATED, breakout did not hold.** Fresh completed 1h bar (t=1796079600) closed $1663.45, below the freshly-recomputed prior 1h swing high ($1668.60) — `current_above_prior_swing_high: False`, reversing last cycle's confirmed breakout. Item 7 (the 1H trigger) is the new blocker, not item 4 (R:R), which was this near-miss's basis — a different structural item, removed per protocol rather than left stale. RSI/MACD/EMA all still constructive (RSI14(1h) 56.05, MACD histogram +1.57412, bullish-ish), so this is a pause/consolidation read, not a broken thesis — re-add if a fresh breakout confirms. | — | — | — | — | — | — |
| ~~XRP~~ | **REMOVED 2026-12-01T00:38:03Z (Crypto 24/7 Scan) — INVALIDATED, breakout did not hold.** Fresh completed 1h bar (t=1796079600) closed $0.94189, below the freshly-recomputed prior 1h swing high ($0.94596) — `current_above_prior_swing_high: False`. Same reasoning as ETH: item 7 now blocks instead of item 4, a different structural item, removed per protocol. RSI14(1h) 56.89 still constructive. | — | — | — | — | — | — |
| ~~LINK~~ | **REMOVED 2026-12-01T00:38:03Z (Crypto 24/7 Scan) — INVALIDATED, breakout did not hold.** Fresh completed 1h bar (t=1796079600) closed $9.20805, below the freshly-recomputed prior 1h swing high ($9.25087) — `current_above_prior_swing_high: False`. Same reasoning as ETH/XRP: item 7 now blocks instead of item 4. RSI14(1h) 64.22 — among the strongest momentum readings on the allowlist, so this looks like a brief pause well within an intact uptrend, not an invalidated thesis. | — | — | — | — | — | — |
| ~~SOL~~ | **REMOVED 2026-12-01T00:38:03Z (Crypto 24/7 Scan) — CLEARED into a real live trade.** Fresh completed 1h bar (t=1796079600) closed $72.57, confirming breakout on BOTH the 4H (above 4h prior swing high $72.24) and 1H (above 1h prior swing high $72.35) timeframes — the first fully dual-timeframe-confirmed setup this session. RS vs. BTC +2.33pp over 24h. All of Trend/State, Location, Momentum, Volume confirmed on 1h. `validate_stop_distance` at the live ask ($72.78416, stop $72.30 just below the broken level) passed cleanly; R:R computed at **2.481:1**, comfortably clearing the 1.5:1 floor. Bought 18.9648 SOL @ avg fill $72.76337582 ($1379.95 total). **Disclosed plainly**: the protective stop initially rejected at $72.30 ("would trigger immediately" — the live bid had already dropped to $71.387 in the few seconds between evaluation and placement) and had to be widened to $71.25 to clear the bid, which drops the *as-executed* R:R to ~0.794:1, below the floor the entry decision was actually made on. See `trades_log.md`'s 2026-12-01T00:38:03Z entry for the full incident writeup and Trade Card. | — | — | — | — | — | — |
| ~~AVAX~~ | **REMOVED 2026-12-01T00:38:03Z (Crypto 24/7 Scan) — CLEARED into a real live trade.** Same cycle, same dual-timeframe-confirmed pattern as SOL: fresh completed 1h bar (t=1796079600) closed $6.545, confirming breakout on both 4H (above $6.473) and 1H (above $6.558) timeframes. RS vs. BTC +3.80pp over 24h. Location+Momentum confirmed strongly; Volume thin on both timeframes (flagged, not a formal blocker given the 1-of-N floor). R:R computed at **2.279:1** at the live ask ($6.6007651, stop $6.550). Bought 209.1418 AVAX @ avg fill $6.59818471 ($1379.96 total). **Same stop-widening incident as SOL**: initial stop at $6.550 rejected (bid had dropped to $6.47422706), widened to $6.45, as-executed R:R ~0.781:1. See `trades_log.md`'s 2026-12-01T00:38:03Z entry for the full incident writeup and Trade Card. | — | — | — | — | — | — |
| ~~HBAR~~ | **REMOVED 2026-12-01T01:38:12Z (Crypto 24/7 Scan) — INVALIDATED, breakout did not hold.** Fresh completed 1h bar (t=1796083200) closed $0.0517, below the freshly-recomputed prior 1h swing high ($0.05221) — `current_above_prior_swing_high: False`, reversing the prior cycle's confirmed breakout. Item 7 (the 1H trigger) is now the blocker, not item 4 (R:R), which was this near-miss's original basis — a different structural item, removed per protocol. Part of a broad, allowlist-wide pullback this cycle (every one of the 8 pairs, including the two just-entered real positions, pulled back off its recent high — SOL's resting stop was hit during this same move, see `trades_log.md`). Not a dead thesis on its own terms, just swept up in the same hour's broader retracement — re-add if a fresh breakout confirms. | — | — | — | — | — | — |
| ~~AAVE~~ | **REMOVED 2026-11-28T03:37Z (Crypto 24/7 Scan) — INVALIDATED, 1H structure broke down instead of up.** After 6 cycles of consolidating just under its own rolling 1h swing high without ever confirming a 4H setup, this cycle's fresh completed 1h bar (02:00Z) closed $94.48 — now BELOW the pair's own prior 1h swing low ($95.01, `current_below_prior_swing_low: True`), a real -1.26% move from the prior cycle's $95.69 close. The bullish breakout thesis this near-miss was tracking is dead, not merely still-unconfirmed — a different, structural item (Location/Trend) now fails, not the original item-7 gap. Spot-only, long-only (§21 item 2) — no instrument exists to express the resulting bearish read, so this is not replaced with a new candidate, just removed. No order ever placed against this candidate. | — | — | — | — | — | — |
| ~~SOL~~ | **REMOVED 2026-11-27T15:38Z (Crypto 24/7 Scan) — INVALIDATED, broad market-wide reversal.** A sharp crypto-wide selloff this hour: all 8 allowlist pairs (BTC, ETH, SOL, XRP, LINK, AAVE, HBAR, AVAX) broke BELOW their prior confirmed 1h swing low simultaneously (`current_below_prior_swing_low: True` for every pair) — BTC itself fell from a 4h close of $61,577 to a 1h close of $59,126. SOL's own 1h close $70.82 is now well below its prior swing low ($72.81), the opposite of the bullish breakout this near-miss needed. A different, structural item (Location/Trend, not merely the still-pending item 7) now fails — removed as invalidated rather than left queued on a stale bullish read. | — | — | — | — | — | — |
| ~~SOL~~ | **REMOVED 2026-11-25T00:38Z (Crypto 24/7 Scan) — INVALIDATED, failed retest.** Queued last cycle on a fresh 1h breakout (close $69.89 > prior swing high $69.75, volume 2.74x). This cycle's fresh completed 1h bar (TradingView-sourced, quota available today) closed $69.69 with a low of $69.67 — back BELOW the broken $69.75 level, a failed retest rather than a hold, and also below the new prior-high ($70.08) the breakout itself had set. 1h RSI still 42.8 (<45), volume ratio back down to 1.06x (no longer confirming). 4h unchanged: still bearish 9/20, inside range, no setup, volume 0.37x. The breakout that qualified this near-miss did not hold through the very next completed bar — removed as invalidated rather than left queued or treated as "still near-miss," since the specific evidence that justified queuing it no longer holds. | — | — | — | — | — | — |
| ~~LINK~~ | **REMOVED 2026-11-27T03:38Z (Crypto 24/7 Scan) — CLEARED into a real live trade.** The next completed 1h bar (t=1795744800) closed $9.45758 (high $9.56103), finally confirming `current_above_prior_swing_high: True` against the $9.40994 level — the item 7 trigger this pair had been queued on for 3 cycles. Used a §13.G breakout-continuation stop just below the broken level ($9.40, not the farther breakout-bar low) — `validate_stop_distance()` at the live ask ($9.5901768) confirmed `exceeds_ceiling: False` (distance $0.190 vs. ceiling $0.230 at 2.5×ATR14(1h)=$0.092). R:R computed against a genuine recent (20-day) structural resistance cluster ($10.14-10.50, used $10.139 conservatively) came to **2.89:1** — the standard 1.5×ATR target alone would have failed (0.75:1), confirming the real structural target was the right basis, not a stretch to the 2x-ATR exception. Bought 152 LINK @ avg fill $9.59601235 ($1458.60 total, within the 30%-of-equity per-position cap), protective GTC stop placed and confirmed resting at $9.40. See `trades_log.md`'s 2026-11-27T03:38Z entry for the full Trade Card. | — | — | — | — | — | — |
| ~~SOL~~ | **REMOVED 2026-11-27T03:38Z (Crypto 24/7 Scan) — resolved to NO_TRADE, not re-queued (genuine stop-distance ceiling failure, not an unresolved near-miss).** The item 7 trigger also cleared this cycle (last completed 1h bar t=1795744800 closed $72.28, high $72.87, confirming `current_above_prior_swing_high: True` against $71.74) — but unlike LINK, **every structurally-sound stop option fails the ATR ceiling at the current price**: breakout-bar-low stop ($71.41) → distance $2.11 vs. ceiling $1.51 (2.5×ATR14(1h)=$0.605); broken-level stop ($71.70) → distance $1.82, still over. Price ran too far ahead of its own breakout level by the time the confirming candle closed. Per §21/§22's own "never widen the stop to fit" principle, this is a hard reject, not a sizing choice — removed as a genuine item-4 (stop-distance) failure on a since-cleared item-7, not left queued on a technicality. No order placed. | — | — | — | — | — | — |

**INVALIDATED 2026-11-24T16:38:03Z — BTC, ETH, HBAR, AVAX, all removed from the queue (structural deterioration, not the original single-item gap).** Robinhood MCP had been unauthenticated since ~15:04Z this date (3 consecutive blocked cycles: First Scan, this trigger's 15:37Z and 16:03Z firings — see trades_log.md); the user reauthorized it and this cycle (16:38Z) is the first since reconnection. TradingView's daily quota was found exhausted on this cycle's first real attempt (`TOOL_QUOTA_EXCEEDED`, 10-minute cooldown) — routed to the Kraken fallback path per CLAUDE.md §21's 2026-11-17 addition; all 8 pairs got clean, fresh Kraken 1h/4h bars (720 completed bars each, `status: "OK"`). Fresh structure for all 4 queued pairs now shows a materially different, broader failure than each one's original single-item block: every one is now priced below its own EMA9/EMA20/EMA50 on BOTH 1h and 4h (a genuine Trend/State failure, not present when each was first queued), 1h RSI14 in the 26-38 range with no "above 45 and improving" reading anywhere (Momentum failure), and no breakout above any prior swing high on either timeframe (Location/breakout failure) — HBAR and AVAX have in fact broken BELOW their prior 1h swing low, the literal opposite of the breakout either had when queued. This is consistent with a broad, severe market-wide decline evident across every other instrument screened this date (the §22 leveraged-ETF Stage-B pull taken a few cycles earlier showed TQQQ -32.7%/SOXL -68%/SPXL -20% drawdowns over the same lookback, with the inverse funds SQQQ/SOXS/SPXU/TZA all up sharply over the same window) — not a BTC/crypto-specific event. Per the near-miss-queue protocol's own "invalidated (a different, structural item now fails)" category, all 4 are removed rather than left as stale near-misses; none is re-added this cycle because none is a single-item-only gap anymore (each now fails 2-3 role-groups at once). See trades_log.md's 2026-11-24T16:38:03Z entry for the full per-pair data.

**CLEARED 2026-11-23T06:21:44Z — LINK, removed from the queue — cleared into a real live trade (re-entry, ~5 hours after being stopped out on the prior entry at a similar level).**
A broad allowlist-wide rally this cycle (+1.9% to +5.1% across all 8 pairs in 24h) gave LINK a
fresh 1h breakout (close $8.93624 > prior 1h swing high $8.91652) alongside a 4H Momentum
confirmation via 5 consecutive rising MACD histogram values ($0.0409→$0.0654) and 1H Volume
confirmation (1.6x the 3-bar baseline). RS vs BTC +0.353pp — weak but positive, the only pair on
the allowlist with a positive RS reading this cycle; every other pair's RS vs BTC was negative
despite the broad rally. `finalize_candidate()` at the live ask returned READY: R:R 1.658:1 (fill
recomputed R:R 1.737:1), stop-distance 2.12-2.22% of entry, well inside the 2.5x-ATR ceiling.
Bought 160 LINK @ avg fill $8.98067452, protective GTC stop_market placed and confirmed resting at
$8.79. **Disclosed plainly, not hidden**: this is the same pair that was stopped out ~5 hours
earlier at a materially similar level (prior entry $8.89075/stop $8.70/exit $8.69905) — a real,
elevated whipsaw risk on this specific pair, though no rule in §21 blocks a same-pair crypto
re-entry the way §17 item 4 does for Mode B equities, and both setups independently cleared the
gate on their own fresh data. See `trades_log.md`'s 2026-11-23T06:21:44Z entry for the full Trade
Card.

**CLEARED 2026-11-22T09:37:30Z — SOL, removed from the queue — cleared into a real live trade.**
After 12 cycles queued, the broad allowlist-wide bounce this cycle gave SOL a genuine 1h breakout
(close $69.77 > prior 1h swing high $69.68) alongside its already-improving 4H Momentum (hist
+0.0642, up from +0.0558 the prior 4h bar). Live-ask `finalize_candidate()` R:R came to **1.511:1**
(entry $70.49127, stop $68.4401, target $73.5909) — clearing the 1.5:1 floor, though narrowly.
RS vs BTC +0.36pp (modest but positive). Bought 17 SOL @ avg fill $70.56179, protective GTC
stop_market placed and confirmed resting at $68.45. See `trades_log.md`'s 2026-11-22T09:37:30Z
entry for the full Trade Card, including the live-ask R:R comparison for all 7 other pairs that
also broke out this cycle but failed on R:R, catalyst/RS, or the 4H setup.

**CLEARED 2026-11-21T20:37:37Z — XRP, removed from the queue — cleared into a real live trade (2nd trade this session).**
After 4 cycles of its 4H setup confirming but R:R failing at the live ask (widening each cycle,
1.31:1→1.13:1), XRP's 4h candle rolled over this cycle and the pair **broke out on both the 4h and
1h charts simultaneously** — close $0.93549 > prior 4h swing high $0.9329, and > prior 1h swing
high $0.93525. This genuinely cleared every §21 item 3 item: Location (4h+1h) and Momentum
(4h via MACD-improving, 1h via RSI 79.93/hist +0.00631) confirmed; RS vs BTC +1.68pp over 24h (a
real, computed, positive driver); R:R ≈1.69:1 at the live fill price, clean stop-distance
validation (risk comfortably clear of both the ATR ceiling and the tight-stop flag). **Flagged
explicitly, not hidden**: 1h RSI at 79.93 is extremely overbought — a real elevated reversal risk,
the same category of risk that preceded AAVE's stop-out two cycles ago — but §21 item 3 has no RSI
ceiling, only a floor (>45), so this is a disclosed judgment call, not a gate exception. Full
detail and the Trade Card are in `trades_log.md`'s 2026-11-21T20:37:37Z entry. No other pair
showed a fresh breakout on either timeframe this cycle.

**CLEARED 2026-11-21T16:38:10Z — AAVE, removed from the queue — cleared into a real live trade.**
After 7 consecutive cycles as a near-miss (first queued 2026-11-21T10:37:53Z), the 4h candle
finally rolled over this cycle and AAVE's 4h chart showed a genuine breakout (close $100.15 >
prior confirmed 4h swing high $99.94) with 4h MACD improving (hist -0.388, up from -0.788) —
Location and Momentum (via MACD-improving) both confirmed on 4H for the first time, alongside the
already-strong 1h Momentum (RSI 56.30, hist +0.973) and a real, computed RS-vs-BTC driver (+2.6pp
over 24h, the strongest of any allowlisted pair). Full detail and the Trade Card are in
`trades_log.md`'s 2026-11-21T16:38:10Z entry. **Key finding that shaped this decision**: using the
Kraken-derived close as "entry" initially showed BTC, ETH, SOL, XRP, and AAVE all confirming a 4H
setup simultaneously — but once the live Robinhood ask price was used (the actual realistic fill
price, given a real, material bid-ask spread on this account's market-maker routing), only AAVE's
R:R still cleared the 1.5:1 floor (≈2.07:1); ETH (≈1.40:1), SOL (≈1.22:1), and XRP (≈1.31:1) all
fell short at the real tradable price and were correctly rejected despite looking identical on
the Kraken chart. BTC was separately excluded on the catalyst/RS item — RS-vs-BTC is inapplicable
to BTC itself and no catalyst was verified. This distinction (chart-derived technical levels vs.
the live execution price) is the same category of lesson as the AMDG stale-anchor-price incident
logged in CLAUDE.md §12 — now applied prospectively rather than discovered after the fact.

**Added 2026-11-21T14:38:01Z — ALL 8 ALLOWLISTED PAIRS now confirm a 1h breakout simultaneously; a
sharp, broad-based rally hit the entire crypto allowlist within this single hourly cycle.** BTC
jumped from $58,768 to $60,462 (+2.9% in the hour), and every other pair moved comparably — ETH
+2.98% to $1699.19, SOL +3.09% to $70.66, XRP +3.33% to $0.930, LINK +2.82% to $8.67, AAVE +2.21%
to $101.44, HBAR +3.26% to $0.0518, AVAX +3.82% to $6.66. Every pair's 1h close is now above its
own prior confirmed swing high, and RSI sits between 51.68 (HBAR) and 67.22 (ETH) — well clear of
the 45 Momentum threshold — with every MACD histogram strongly positive. **6 of 8 pairs (BTC, ETH,
SOL, XRP, AAVE, AVAX) now confirm all three role-groups (Location/Momentum/Volume) on 1h** — LINK
and HBAR confirm Location+Momentum only, Volume still cooling off from an earlier spike (LINK) or
simply below baseline (HBAR), but that's still above the 1-role-group floor. **Despite this,
still no trade — the 4h chart has not caught up.** The 4h candle is the same one cached since the
last roll (`last_t` 1795248000, only ~1 hour old) and reflects conditions *before* this rally —
every 4h read still shows a bearish EMA stack and sub-35 RSI. §21 item 3 requires a confirming 4H
setup in addition to the 1H trigger; this rally happened entirely within one hourly candle and the
4H timeframe has not yet absorbed it. **AAVE remains the most mature candidate** — 5 consecutive
cycles as a near-miss, now with its strongest read yet (MACD hist +0.97) and all three role-groups
confirming for a 3rd straight cycle — still blocked purely on the missing 4H confirmation. Every
other previously-near-miss pair (ETH, which had invalidated 4 cycles ago; XRP; HBAR — previously
never queued) now also qualifies on the same 1h basis. This is the strongest, broadest signal
logged this session; worth flagging to the user as notable even with zero trades placed, given how
close the entire allowlist now sits to the only remaining gate item.

**Added 2026-11-21T13:37:36Z — BTC, new near-miss with a clean fresh breakout; SOL/LINK/AAVE/AVAX
all reassessed, all remain near-misses with an ambiguous (pullback, not reversal) Location
reading.** The 4h chart is unchanged this cycle (same cached candle, `last_t` 1795248000, only 1
hour elapsed since its roll). **BTC itself broke out on 1h for the first time this session** —
close $58,768.10 > prior confirmed swing high $58,579.40 — with all three role-groups (Location,
Momentum RSI 48.18/hist +230.6, Volume 1.63x baseline) confirming cleanly on the first read, same
strength AAVE and LINK showed at their own best moments. Meanwhile SOL, LINK, AAVE, and AVAX each
pulled back slightly under their own most-recently-set 1h swing high this cycle (a normal
consolidation within an ongoing move, the same pattern AVAX showed two cycles ago) — none reversed
through the level that originally qualified them, so all four stay in the queue as near-misses
rather than being invalidated. AAVE remains the most mature candidate (4 consecutive cycles).
ETH/XRP/HBAR showed no breakout this cycle either; none added. **Still no trade** — the 4H setup
remains the sole blocker for every candidate.

**Added 2026-11-21T12:38:01Z — SOL and LINK, two new near-misses; AAVE and AVAX reassessed and
both still near-misses, strengthening.** The 4h candle finally rolled over this cycle (`last_t`
1795248000, first new bar in 4 consecutive cycles) — 4h RSI improved materially for every pair
(e.g. AAVE 24.71→33.75, AVAX 19.13→26.30, SOL 24.24→29.34, LINK 27.65→31.49) but remains well
below the 45 Momentum threshold for all 8, and no pair shows a 4h breakout or bullish EMA
alignment — **still no confirmed 4H setup anywhere**, despite the real improvement. On 1h, the
breakout structure broadened materially this cycle: SOL and LINK both closed through their prior
confirmed 1h swing highs for the first time ($68.75 > $68.41; $8.44 > $8.44 respectively), each
with RSI>45-and-rising and a positive/improving MACD histogram — Location + Momentum confirmed on
1h for both, same basis as every other near-miss this session. LINK additionally cleared Volume
convincingly (79412 vs. baseline 12154, 6.53x — the strongest volume confirmation logged this
session). AAVE's breakout continued for a 3rd consecutive cycle (now $99.45 > $97.67) with all
three role-groups (Location/Momentum/Volume) confirming for a 2nd straight cycle — **the closest
candidate to qualifying this session**, pending only the 4H setup. AVAX's breakout resumed after
last cycle's ambiguous pause ($6.422 > $6.412), though its 1h RSI dipped just under 45 this cycle
(43.04, down from 47.04) — MACD improving still independently satisfies the Momentum role-group.
No other pair (BTC, ETH, XRP, HBAR) showed a 1h breakout this cycle — BTC/XRP/HBAR remain just
under their respective prior swing highs, ETH remains below the level its own breakout failed at
2 cycles ago. None of those four added. **Still no trade** — every candidate remains blocked on
the 4H setup, which is improving in the right direction (RSI climbing broadly) but has not yet
produced a qualifying confirmation on any of the 8 charts.

**Added 2026-11-21T10:37:53Z — AAVE and AVAX, both new near-misses, same shape as ETH's prior
near-miss (now invalidated, see the removal note below).** The 4h chart is unchanged from the
last two cycles (same cached candle, `last_t` 1795233600, still decisively bearish across all 8
pairs) — this is purely a 1h-timeframe development. Both names closed through their prior
confirmed 1h swing high this cycle (AAVE: $96.57 vs. $96.41; AVAX: $6.39 vs. $6.364), with RSI
climbing through/toward 45 over the last 2-3 cycles and MACD histogram turning clearly positive
in both cases — genuinely confirming two role-groups (Location + Momentum) on the 1h execution-
trigger timeframe, same basis ETH had. **Not a qualifying entry for either**: §21 item 3 requires
a confirming 4H setup, and the 4H chart has not rolled over to a new candle since this near-miss
precedent first appeared — it still shows the same decisively bearish structure (bearish EMA
stacks, RSI 19-25, no breakout) that has produced every rejection this session. Volume fails the
baseline check for both on 1h (below the 3-bar average) — not itself blocking, since Location/
Momentum already clear the role-group floor, but noted for completeness. No catalyst/RS verified
this cycle for either. Worth tracking closely as the 4h candle eventually rolls — not acted on
until the 4H setup itself independently confirms. No other pair showed a comparably concrete 1h
structural break this cycle (BTC/ETH/SOL/XRP/LINK/HBAR all showed Momentum strengthening but no
`current_above_prior_swing_high`); none of those added.

**Removed 2026-11-21T08:37:36Z — ETH, invalidated this cycle (a different, structural item now
fails — the 1h Location/breakout confirmation that was this near-miss's basis has reversed, not
merely "still missing the 4H setup").** Fresh data this cycle: the 4h candle finally rolled over
(`last_t` 1795233600, first new bar in 6 consecutive cycles vs. the prior stale 1795219200) — 4h
RSI improved to 29.97 (from 21.86) but remains well below the 45 Momentum threshold, EMA stack
still fully bearish (9<20<50: 1674.67<1736.70<1803.54), MACD still below signal (-57.72 vs.
-43.16, hist -14.56) and no breakout/retest on the 4h swing structure
(`current_above_prior_swing_high: false`) — still no genuine 4H setup, same as before. But on the
1h chart, the close ($1627.57) has fallen back **below** the prior swing high ($1654.99) that it
had broken through last cycle ($1637.61 close vs. $1625.72 level) —
`current_above_prior_swing_high` is now `false` where it was `true` last cycle. The breakout
failed to hold through the next completed candle: a false breakout, not a continuing one. Momentum
(1h) still technically passes (RSI 49.58, up from 48.55 and >45; MACD hist +3.81, up from +0.66,
still macd>signal) — but with Location's confirmation reversed, ETH now has only one role-group
(Momentum) instead of two, and no 4H setup regardless. Removed as invalidated rather than
re-logged as "still a near-miss" since the specific structural evidence that made it one no longer
holds. Re-add if a fresh breakout forms and holds through a subsequent candle. No other pair
showed a 4H setup or a confirmed 1h breakout this cycle either (full detail in `trades_log.md`'s
2026-11-21T08:37:36Z entry) — queue is empty.

**Added 2026-11-21T07:38:09Z — ETH, first near-miss since the 16:38:03Z invalidation (see the
removal note below).** After ~5 consecutive cycles of a decisively bearish, unchanged 4h candle
across all 8 allowlisted pairs, this cycle's fresh 1h data shows a broad stabilization/bounce:
every pair's 24h change improved materially (e.g. BTC -8.77%→-6.49%, AVAX -10.36%→-8.35%), and ETH
specifically closed through its prior confirmed 1h swing high with RSI crossing back above 45 and
MACD flipping positive — two real role-group confirmations (Location, Momentum) on the 1h
execution-trigger timeframe. **Not yet a qualifying entry**: §21 item 3 requires a genuine 4H
setup in addition to the 1H trigger, and the 4H chart has not rolled over to a new candle in 5
cycles — it still shows the same decisively bearish structure (RSI 21.86, bearish EMA stack,
below prior swing low) that produced every rejection this session. This is the first concrete
sign this session that the broader selloff may be stabilizing, worth tracking closely on the next
few cycles as the 4h candle eventually rolls — but not acted on until the 4H setup itself
independently confirms. No other pair showed a comparably concrete 1h structural break this
cycle (SOL/XRP/LINK/HBAR/AAVE/AVAX all showed RSI recovering toward/through 45 but no
`above_prior_swing_high`/`pullback_depth()` structural confirmation); none added.

**Removed 2026-11-20T16:38:03Z — ETH, AVAX, both invalidated this cycle (Momentum, their sole
remaining confirming role-group, has now flipped to failing — a different, harder item, not
merely still-failing Location) — on a genuine fresh 4h candle (the first new 4h bar in 4
consecutive cycles, last_t 1795176000 vs. the prior 1795161600).** A broad, severe market-wide
crash hit every one of the 8 allowlisted pairs this cycle simultaneously with a sharp equity
selloff (SPY -1.67%/QQQ -3.23% vs. yesterday's close) — all 8 pairs now show 24h changes of
-5.76% (BTC) to -7.72% (LINK), all bearish EMA9<EMA20<EMA50 stacks, all RSI in the 12.8-21.0 range,
all closed below their prior 4h swing low (`current_below_prior_swing_low: true`), 0 confirming
role-groups across the board:
- **ETH**: Momentum flipped decisively (MACD hist +0.32418→**-5.57777**, now macd<signal; RSI
  35.72→**20.98**, collapsing, not improving — both legs of the Momentum test now fail). Location
  still fails independently (no pullback structure, straight breakdown). Trend/State fails
  (EMA9 1742.28<EMA20 1772.13<EMA50 1850.25). Volume fails in the bullish sense (3.05x baseline,
  but this is abnormal selling pressure on a breakdown bar, not bullish confirmation). RS vs BTC
  -1.37pp (underperforming). Zero confirming role-groups remain.
- **AVAX**: Momentum flipped decisively (MACD hist +0.00869→**-0.01748**, now macd<signal; RSI
  31.61→**17.78**, collapsing). Location still fails independently. Trend/State fails
  (EMA9 6.8668<EMA20 7.0067<EMA50 7.3517). Volume fails in the bullish sense (4.78x baseline on a
  breakdown bar). RS vs BTC -1.31pp (underperforming). Zero confirming role-groups remain.

Neither qualifies as a fresh single-item near-miss on this cycle's data (both now fail every
role-group, not just Location/4H-setup), so neither is re-added. Re-add either if a future cycle's
fresh data independently re-establishes a confirming role-group.

**Removed 2026-11-20T12:38:17Z — SOL, XRP, HBAR, all invalidated this cycle on a genuine fresh 4h
candle (the first new 4h bar in 5 consecutive cycles, last_t 1795161600 vs. the prior 1795147200).**
A broad bearish 4h move hit every one of the 8 allowlisted pairs this cycle (BTC -3.34% over 24h,
alts ranging -3.25% to -7.09%) — each of these three lost the single confirming role-group that
had kept it queued:
- **SOL**: Momentum flipped (hist +0.0354→**-0.05647**, now macd<signal; RSI 31.84→29.86, falling).
  0 confirming role-groups remain (Trend/State, Location, Volume already failed).
- **XRP**: Momentum flipped (hist +0.000149→**-0.00072**, now macd<signal; RSI 42.76→40.54,
  falling). 0 confirming role-groups remain.
- **HBAR**: Volume collapsed (1.905x→**0.302x** baseline, well under the 1.2x floor). Momentum
  still fails independently (RSI 24.91, MACD hist -0.00014, macd<signal, unchanged). 0 confirming
  role-groups remain.

None of the three qualify as a fresh single-item near-miss on this same cycle's data (all three
now fail multiple items, not just Location/4H-setup), so none is re-added. Re-add any of them if a
future cycle's fresh data independently re-establishes a confirming role-group.

**Removed 2026-11-20T09:37:42Z — BTC, invalidated this cycle (data-convergence correction, not a new rule).**
Last cycle logged BTC's Momentum role-group as confirming via "MACD hist +6.60, macd>signal."
Recomputing this cycle on the SAME unchanged 4h candle (last_t 1795147200) found that figure was
an artifact of computing `macd()` over only the minimum 60-bar window (the 60-bar window actually
produces +6.5976 here, matching the prior log almost exactly) — MACD's 26+9 smoothing has not
fully converged at 60 bars. Recomputed on the full 736-bar cached history (and independently
confirmed stable from ~100 bars onward), the same candle's MACD histogram is **-18.15
(macd<signal)** — Momentum does NOT confirm. Checked every other queued/off-queue pair's
histogram sign at both 60-bar and 200+/full-bar windows: all stable (magnitude varies slightly,
sign does not) — only BTC flips. With Momentum now failing, BTC has 0 confirming role-groups
(Trend/State, Location, Volume already failed; RS vs BTC is not applicable to BTC itself) — same
as AAVE/LINK. Removed as invalidated, not a near-miss. **Methodology note for future cycles:**
when computing `macd()` from cached/merged bar history, prefer a window long enough to have
converged (verified stable by 100 bars here) over the bare minimum `count>=60` — this is a
computation best-practice, not a change to any gate, confirmation count, or threshold.

**Re-verified 2026-11-20T10:37:46Z — BTC correction holds.** Same unchanged 4h candle
(last_t 1795147200); full-736-bar MACD still hist -18.15 (macd<signal) vs. the 60-bar window's
+6.5976 — divergence unchanged, confirming this isn't a one-off computation glitch. BTC remains
correctly off-queue (0 confirming role-groups). AAVE and LINK also re-verified off-queue this
cycle (0 confirming role-groups each, unchanged).

**Removed 2026-11-20T08:37:58Z — LINK, invalidated this cycle.** Last cycle LINK had 2 confirming
role-groups (Momentum + Volume). This cycle's new 4h candle (close 8.87043, last_t 1795147200)
shows both have failed: Momentum (MACD hist -0.00348, macd<signal) and Volume (0.3475x baseline,
down from 1.466x) — 0 confirming role-groups remain, same as AAVE. Removed as invalidated, not a
near-miss; re-add if a future cycle shows a genuine confirming role-group again.

**Removed 2026-11-20T04:37:20Z — HBAR, invalidated this cycle.** Last cycle HBAR qualified on
Volume alone (2.058x baseline). This cycle's new 4h candle (close 0.05309, last_t 1795132800)
shows Volume has fallen to 0.7696x baseline (fails), Trend/State fails (EMA9 0.05495<EMA20
0.05612<EMA50 0.05884, bearish), Momentum fails (RSI 31.48<45, MACD hist -0.0001727, deteriorating
not improving), and relative strength vs BTC is negative on both 24h (-4.87% vs BTC -1.66%) and
96h (-9.96% vs BTC -4.55%) — HBAR is underperforming BTC, not outperforming, so no RS confirmation
either. Zero confirming role-groups remain — genuinely invalidated, not merely still-blocked-on-
Location. current_below_prior_swing_low is also True (a bearish breakdown, not a bullish setup,
so Location fails on its own separate terms too).

**Added 2026-11-20T04:37:20Z — AVAX, newly qualifies as a near-miss.** Previously 0 confirming
role-groups (correctly excluded from the queue). This cycle's new 4h candle (close 6.903) shows
MACD improving (hist +0.01587, macd -0.13537 > signal -0.15124) — Momentum now confirms. Trend/
State still fails (EMA9 7.0096<EMA20 7.1018<EMA50 7.4292, bearish); Volume fails (0.5729x
baseline); RS vs BTC mixed/marginal (96h -4.47% vs BTC -4.55%, essentially flat-to-slightly-better,
not a clean outperformance claim). Location fails (no breakout past prior swing high 7.164 or
below prior swing low 6.88, pullback_depth() None) — the sole binding failure, 1 confirming
role-group (Momentum) clears the 1-of-6 floor.

**Removed 2026-11-20T00:38Z — ETH, AAVE, AVAX, all three invalidated this cycle (a different,
harder item now fails for each — not merely still near-misses), computed via a full fresh pull
on `dev_scanner/tv_structure.py` against real TradingView 4h bars (TradingView's quota reset for
the new UTC date, 17 calls spent, no Kraken needed this cycle). Each had been clearing the
confirmation-count floor as of the 23:37:43Z cycle via exactly one or two role-groups; this cycle
every one of those confirming role-groups independently re-checked and failed, dropping each to
zero confirming role-groups (Location/4H-setup already failed for all three regardless, unchanged).**
- **ETH**: last cycle cleared via Momentum (MACD improving) + Volume (2.18x). This cycle: Momentum
  fails (RSI 43.98<45; MACD histogram declining for several bars, 6.75→5.81→4.48→2.81 — fading, not
  improving, despite staying barely positive) AND Volume fails (1.115x, down from 2.18x, below the
  1.2x floor). Trend/State also fails (EMA9 1782.6<EMA20 1799.52). Zero confirming role-groups.
- **AAVE**: last cycle cleared via Volume alone (3.24x). This cycle: Volume collapsed to 0.449x
  (well below the 1.2x floor — a sharp reversal, not noise). Momentum still fails (RSI 29.98<45,
  MACD histogram negative -0.472, declining). Trend/State fails (EMA9 107.49<EMA20 108.79). Zero
  confirming role-groups.
- **AVAX**: last cycle cleared via Momentum (MACD improving, RSI 39.47). This cycle: RSI rose to
  44.96 (improving, bar-over-bar from 40.07) but fell **0.04 short** of the required ">45" — flagged
  explicitly as an extremely marginal miss, not a clean rejection. MACD histogram is positive but
  declining (0.0344→0.0274→0.0264→0.0245 — fading, not improving), so the alternate "MACD improving"
  leg also fails. Volume fails (0.527x). Trend/State fails (EMA9 7.0414<EMA20 7.1285). Zero
  confirming role-groups under the current reading, despite being the closest of the three to
  re-qualifying — worth re-adding quickly if RSI clears 45 on fresh data, since the broader RSI
  trend (39.86→40.07→44.96) is a real, strengthening uptick, not noise.

All three removed from the queue; re-add fresh (not reinstated) if a future cycle's full gate
check finds a genuine confirming role-group again.

**Removed 2026-11-18T01:37Z — XRP, invalidated (structural reversal, not merely still a
near-miss).** Reassessed with fresh TradingView data (same session as last cycle's own Stage B
pull, no re-fetch needed for this pair before the quota re-exhausted mid-cycle). The 1H execution
trigger that qualified this candidate last cycle — close $0.9837 above the broken level $0.9793 —
has now reversed: the next completed 1H bar (t=1794960000) closed **$0.9781, back below** that
same $0.9793 level. The breakout failed to hold. 4H itself hasn't produced a fresh close yet
(still the same $0.9837 bar), but the 1H leg of the dual-timeframe test is what this candidate's
qualification actually depended on, and that leg has now flipped to the opposite side of the
level. Removed as invalidated per the same "different, harder item now fails" principle used for
AAVE's 2026-11-17 and 2026-11-12 removals — not carried forward as a lingering near-miss.

**Cleared 2026-11-18T00:37Z — SOL, cleared into a real live trade.** Both 4H (close $75.19 >
prior 4H swing high ~$73.54, bar t=1794945600) and 1H (close $75.19 > prior 1H swing high $74.20,
bar t=1794952800) breakouts confirmed on fresh TradingView/Binance data (TradingView's daily quota
reset for the new UTC day, used per protocol instead of the Kraken fallback). 1H volume 2.08x the
§13.H baseline; RS vs. BTC +1.91pp/6h — a real, checkable edge. Stop placed at $74.10 (just below
the broken level, §13.G item 4), passing both `validate_stop_distance` checks (within the 2-2.5x
ATR(1h) ceiling at $0.9569 ATR, and above the 0.5x-ATR tight-stop threshold). R:R at the actual
fill (19.9 SOL @ avg $75.8949) = 1.60:1, clearing the 1.5:1 floor. See the
2026-11-18T00:37:28Z trades_log.md entry and Trade Card for the full detail. Removed from the
queue — this is the referenced live trade, not carried forward as a near-miss.

**Removed 2026-11-17T17:38Z — AAVE, invalidated (not merely still a near-miss — a different,
harder item now fails).** First reassessment using the new Kraken-fallback data path (TradingView
confirmed quota-exhausted this cycle via a real Stage-A attempt — `TOOL_QUOTA_EXCEEDED`, recorded
in the shared `dev_scanner/data_budget.py` state; fell back to `dev_scanner/kraken_fallback.py`
for real OHLC on all 8 allowlist pairs, 1h/4h, 720 bars each — the first live use of today's
newly-enabled fallback). The prior recorded blocker (item 4, R:R ~1.17:1 on the ask-side spread)
is now moot: price has fallen through the structure that blocker was computed against. Fresh
4H close (t=1794916800) $112.50 with `pullback_low` $110.92 (the 4H pullback's own support) and
a confirmed 1H breakdown — last completed 1H bar (t=1794931200) closed $110.27, **below** the
prior confirmed 1H swing low ($110.63) — `current_below_prior_swing_low: true`. A fresh live
quote (`get_crypto_quotes`, updated 17:41:12Z) shows bid $108.304 / ask $110.3897 / mark
$109.3468 — **already trading below both the 4H pullback-low ($110.92) and the 1H swing low
($110.63)** that would have served as this setup's stop. The bullish pullback-hold thesis (which
cleared items 1/2/3/5/6 — RS vs. BTC still +4.23%/24h and +4.07pp/7d outperformance, several
confirmation role-groups on the 4H) no longer holds on the one item that matters most: item 7's
1H execution trigger has flipped from "awaiting" to a confirmed opposing breakdown, and live
price is now through the level a stop would sit at. Per the same principle used for AVAX's
2026-11-12 invalidation, this is a structural reversal, not a technicality — removed outright
rather than carried forward. No order was ever placed against this candidate this time around
(0 crypto positions held). If AAVE reclaims $110.63+ on a fresh completed 1H bar with a newly
confirmed higher low, it is re-added fresh on that new evidence, not restored from this entry.

**Removed 2026-11-16T04:38Z — AAVE, CLEARED into a real live trade (§21, Crypto 24/7 Scan, genuine
scheduled-trigger authority, `trigger_id trig_01UUXAtYHjn7nBgzkdvZU4Rv`).** A fresh completed 4H
bar (t=1794787200, 00:00-04:00 UTC, close $109.37) and enough subsequent 1H bars confirmed a new,
tighter structural swing low at $107.93 (1H bar t=1794790800) — verified as a genuine 5-bar
fractal (two confirmed higher-low bars on each side: t=1794783600/1794787200 before, t=1794794400/
1794798000 after). This let the position use a materially tighter stop than the prior $105.70
level that had been failing the ATR stop-distance ceiling as price ran away from it. Real
executable price via `preview_crypto_order`/`place_crypto_order`: filled at average $110.42726627.
Stop distance at the real fill: $2.52727 (2.288% of entry) — comfortably inside the 2-2.5x
ATR(1H) ceiling (~2.77-3.46% at this ATR reading) and above the 0.5x-ATR tight-stop-flag floor, so
no flag and a clean ceiling pass. R:R via the newly-authorized §21 ATR-target rule (1.5x ATR(4H),
no need to invoke the 2x alternative): target $115.2375, R:R = **1.903:1**, clearing the 1.5:1
floor without stretching. RS vs. BTC still holds (+7.45pp recomputed fresh: AAVE +8.72% vs. BTC
+1.27% from the same crash-trough basis used throughout this candidate's life). Confirmation
role-groups (Location, Volume, Momentum) all still independently confirm. See `trades_log.md`'s
2026-11-16T04:38Z entry for the full real-fill Trade Card. | 14.48831 AAVE @ avg fill
$110.42726627 ($1,599.90 notional); resting GTC stop_loss, qty 14.48831, stop $107.90, order id
`6afa891e-9403-4840-9ac6-4c2f9344e4c8`, confirmed resting.

*(Prior entry note: AAVE was removed as invalidated at 02:38Z when price ran to $110.63 and blew well past the ceiling; re-added at 03:38Z as price pulled back to the boundary; now cleared for real at 04:38Z once a fresh, tighter confirmed stop became available.)*

**Removed 2026-11-16T02:38Z — AAVE, invalidated (not merely still a near-miss).** A different, harder item now fails than the one previously recorded. Price has continued running up with no new confirmed structural stop forming: fresh `preview_crypto_order` resolved the real executable price at **$110.6349** (up from $109.16 the prior two cycles), while the only confirmed structural stop remains $105.70 (the same 5-bar-fractal swing low at $105.72 — no fresher fractal low has confirmed; the recent 1H retest low of $107.93 is only 1 bar past, not yet the required 2 bars, so it cannot be used). Stop distance at the new price: $4.9349 = **4.46% of entry — now exceeds the 2-2.5x ATR(1H) stop-distance ceiling outright** (ATRP|60 1.446% × entry ≈ $1.60 ATR; 2.5x ceiling ≈ $4.00 = 3.62% of entry). Per §21 item 4's own hard rule, a stop exceeding the ceiling is a reject, never resized or widened to fit, and never routed around with an unconfirmed tighter stop. This is a genuine structural deterioration from last cycle's marginal R:R-only shortfall (1.45:1 vs. 1.5:1, stop-distance ceiling still passing then) — now the stop-distance check itself fails, a different and more fundamental item. Removed as invalidated rather than carried forward as a technicality; items 1/2/3/5/6/7 (catalyst/RS, confirmations, timing, 4H+1H trigger) are unaffected and still would hold, but item 4 now fails on a harder basis than before. No order was ever placed against this candidate (0 crypto positions held throughout its 3 cycles in the queue). If AAVE pulls back toward a level where the existing $105.70 stop again fits inside the ATR ceiling, or a fresh, confirmed tighter swing low forms, it is re-added fresh on its own new evidence, not restored from this entry.

**Removed 2026-11-12T13:38:16Z — AVAX, invalidated (not merely still-near-miss).** Last cycle
(12:38:13Z) had already found two genuinely new structural failures — item 2 (relative strength,
now weakness not strength) and item 7 (a confirmed 1H bearish breakdown) — while holding off on
formal invalidation because no completed bar had yet closed below the $8.379 structural stop.
This cycle removes that last hesitation: the last completed 4H bar is still t=1794470400 (no new
4H close yet — next due 16:00:00Z), but the broader decline has continued and deepened on every
available measure. Stage A shows AVAX live at $8.3424 — already trading **below** the $8.379
stop level intraday (not yet a completed-bar close below it, but the forming 4H/1H candles both
show lows well through it: 4H forming bar low $8.243, 1H forming bar low $8.243 too). Relative
strength has not just failed to recover but worsened: AVAX down ~1.54% from the last completed
close ($8.473→$8.3424 live) vs. BTC down ~0.58% over the same window ($72,909→$72,484.52) —
continued, deepening underperformance, the opposite of the relative-strength driver item 2
requires. The last completed 1H bar (t=1794484800, close $8.412) confirms the 1H breakdown
identified last cycle was real and continuing, not a one-bar wobble. **Given two structurally
different items (RS and the 1H trigger) have now failed for two consecutive cycles, with price
having fallen through the stop level itself on an intracandle basis and continuing to deteriorate
on every completed read available, waiting for the technicality of one more completed-bar close
below $8.379 before calling this invalidated would be a distinction without a difference — the
original bullish thesis (confirmed 4H uptrend, bullish momentum, RS-driven entry) no longer holds
on any dimension.** Removed as invalidated rather than carried forward as a technically-still-
near-miss. No order was ever placed against this read (0 crypto positions held throughout). | 1H
confirmed bearish breakdown (12:38:13Z) + RS weakness, now deepening (13:38:16Z) + live price
trading through the $8.379 structural stop intraday | 2026-11-12T13:38:16Z (Crypto 24/7 Scan),
last completed 4H bar t=1794470400 (unchanged) / 1H bar t=1794484800, via
`dev_scanner/tv_structure.py` | — | 10 (final) | invalidated, not expired |

**Removed 2026-11-11T23:37:54Z — HBAR, invalidated (not cleared, not merely still-near-miss).**
Reassessed on fresh completed bars (4H t=1794412800 close 0.0664, unchanged from the prior cycle;
1H t=1794434400 close 0.06536, down from 0.06595). The 1H chart now shows a **confirmed completed-
bar breakdown**, not just a forming-candle wobble: `swing_points()` reports
`current_below_prior_swing_low: true` with prior_swing_low 0.06607 broken on a completed bar (the
prior cycle's version of this same signal was only visible in the still-forming bar). 1H RSI14 fell
to 49.00 (from 58.10) and 1H MACD flipped bearish (macd −0.00004 < signal −0.00002, a fresh
bearish cross — the prior cycle had this bullish). The 4H completed-bar reading is technically
unchanged (same last completed bar as last cycle — Momentum/Volume/Location still nominally clear
on that stale bar), but the practical effect of the price drop is that entry would now sit only
~0.00035 above the 4H swing-low stop (0.06501) — i.e. a fresh entry would be opened almost directly
on top of its own invalidation level, which is not a viable trade regardless of what the resulting
R:R arithmetic says. **Invalidated on a structural basis (confirmed 1H breakdown + entry-collapsed-
onto-stop), not merely "still short of a numeric floor" — removed from the queue rather than carried
forward.** No order placed, no new near-miss added in its place this cycle (the other 7 allowlisted
pairs all rejected cleanly on Stage A). | 1H confirmed breakdown below prior swing low (bearish
MACD cross, RSI14 1H 49.00 falling); entry has collapsed onto the only defensible 4H stop level |
2026-11-11T23:37:54Z (Crypto 24/7 Scan), last completed 4H bar t=1794412800 / 1H bar t=1794434400,
via `dev_scanner/tv_structure.py` | — | 4 (final) | invalidated, not expired |

**Removed 2026-11-11T21:37:41Z — AVAX, cleared into a real live trade (§21, Crypto 24/7 Scan,
genuine scheduled-trigger authority, `trigger_id trig_01UUXAtYHjn7nBgzkdvZU4Rv`).** Reassessed on
fresh Stage B completed-bar structure: items 1/2/3/6/7 all cleared decisively (catalyst strongly
reconfirmed via the real NYSE-infrastructure-partnership news cluster; Trend/State and Momentum
both independently confirming on 4H and 1H). Item 4 (R:R), the queue's standing blocker, computed
at **1.76:1** on the structurally-defensible 4H swing-low stop (8.376) against the last-completed-
1H-close entry basis (8.618) used for the gate decision — clearing the 1.5:1 floor for the first
time this candidate has been checked. **Material note on execution, logged honestly rather than
glossed over:** by the time broker verification and order placement actually ran a few minutes
later, AVAX's live price had drifted up to a real fill of 8.69710511 — at that higher real entry,
the same 4H swing-low stop (8.376) would have computed to only ~1.33:1, short of the floor. Rather
than treat the gate's own last-completed-bar R:R as still valid at execution, the stop actually
placed was re-derived from the real fill price using a different, equally real structural level —
the 1H prior swing low — landing at **8.50** (broker-rounded to the $0.01 increment from the
underlying 8.507 level) for a real-fill R:R of **~2.16:1**, comfortably past the floor and backed
by an independently-confirmed (not reverse-engineered) swing point. See `trades_log.md`'s
2026-11-11T21:37:41Z entry for the full real-fill Trade Card. | 129.9225 AVAX @ avg fill
8.69710511 ($1,129.95 notional); resting GTC stop_loss, qty 129.9225, stop $8.50, order id
`6af4e561-3267-4f8d-816d-ea503ab60d3a`, confirmed resting.

**Removed 2026-11-04T07:38:39Z — BTC, reassessed and invalidated on a methodology correction, not
a market change.** Queued last cycle (06:38:39Z) as a near-miss failing only item 2 (catalyst),
with items 3/4/7 noted as clearing via a `pullback_short` structural setup. On reassessment this
cycle it became clear that framing was wrong at a more basic level, independent of the catalyst
question: **§21 is spot-only, buy-to-open-longs-only — there is no shorting, margin, or inverse
instrument anywhere in the crypto lane (§21 item 2; unlike equities, crypto has no §22-style
inverse-ETF workaround for a bearish thesis).** A `pullback_short` structural read, however clean
its R:R or timeframe alignment, describes a trade direction this account can never actually place
— it was never an executable candidate, not a near-miss on one item. Standing correction, applied
from this cycle forward: **only a `pullback_long`/`breakout_long` (bullish) structural setup, on
both the 4H and 1H timeframe, is ever a candidate for a crypto trade here.** A bearish-aligned 4H/1H
read on an allowlisted pair means stand aside on that pair, not a queued near-miss. No order was
ever placed under the prior framing (this account held 0 crypto positions the entire time BTC was
queued) — this is a logging/reasoning correction only, not a trade-error correction. Flagged to the
user in chat as worth a possible drafting-clarification addition to CLAUDE.md §21 item 3.

---

Prior note (historical, now stale): no crypto candidate qualified as a true single-item near-miss
while the lane was DATA_BLOCKED (tvremix connector-wide outage) for 7+ consecutive hourly cycles as
of this file's creation (2026-11-03T21:38:26Z).

| ~~SOL~~ | Crypto (§21) | **REMOVED 2026-12-19T11:37:27Z — INVALIDATED, two items now fail simultaneously (no longer a clean single-item gap).** Item 7's 1H leg still fails (close $60.109 vs. prior 1h swing high $60.6, gap 0.82%) AND item 2 (RS vs. BTC) now fails too: SOL +0.701% vs. BTC +0.770% from today's open = **-0.068pp**, a genuine (if thin) underperformance versus BTC after five cycles of clearing. Item 4 (R:R) was never the blocker and remains moot. Not re-queued as-is — a fresh, independently-confirmed single-item gap would need to re-qualify from scratch. | **Historical record of the prior cycle's entry, left as originally written:** item 7 was the sole failing item for five consecutive cycles, gap last measured at 1.07%, item 2/4 both clearing. | 2026-12-19T11:37Z fresh Kraken 1h bars (`fetch_kraken_ohlc`, `status: "OK"`; 4h cache-fresh) | 2026-12-19T06:37:29Z | 5 | REMOVED |

| ~~XRP~~ | Crypto (§21) | **REMOVED 2026-12-19T13:37:50Z — INVALIDATED, two items now fail simultaneously (no longer a clean single-item gap).** Item 7 still fails both legs (1H gap 1.12%, 4H gap 0.82%) AND item 2 (RS vs. BTC) now fails too: XRP +0.316% vs. BTC +0.684% from today's open = **-0.368pp**, after its RS margin had already thinned to +0.165pp last cycle. Item 4 was never the blocker and remains moot. Not re-queued as-is — a fresh, independently-confirmed single-item gap would need to re-qualify from scratch. | **Historical record of the prior cycle's entry, left as originally written:** item 7 alone was the failing item for five consecutive cycles while item 2/3/4 all independently confirmed each time, RS margin narrowing from +0.417pp to +0.165pp across that stretch before finally flipping negative this cycle. | 2026-12-19T13:37Z fresh Kraken 1h bars (`fetch_kraken_ohlc`, `status: "OK"`; 4h cache-fresh) | 2026-12-19T08:37:36Z | 5 | REMOVED |
| ~~HBAR~~ | Crypto (§21) | **REMOVED 2026-12-19T11:37:27Z — INVALIDATED, two items now fail simultaneously (no longer a clean single-item gap).** Item 7's 1H leg still fails (close $0.04875 vs. prior 1h swing high $0.04915, gap 0.82%) AND item 2 (RS vs. BTC) now fails too: HBAR +0.688% vs. BTC +0.770% from today's open = **-0.082pp**, a genuine (if thin) underperformance versus BTC after clearing the last two cycles. Item 4 (R:R) was never the blocker and remains moot. Not re-queued as-is — a fresh, independently-confirmed single-item gap would need to re-qualify from scratch. | **Historical record of the prior cycle's entry, left as originally written:** the failing item had cycled 2→4→7 across three cycles while every other item independently confirmed each time; item 4 was last computed clearing at 2.889:1. | 2026-12-19T11:37Z fresh Kraken 1h bars (`fetch_kraken_ohlc`, `status: "OK"`; 4h cache-fresh) | 2026-12-19T08:37:36Z | 3 | REMOVED |
| ~~ETH~~ | Crypto (§21) | **REMOVED 2026-12-19T12:37:37Z — INVALIDATED, two items now fail simultaneously (no longer a clean single-item gap).** Item 7 fails on both legs now (1H gap 1.71%, 4H leg also reverted, gap 1.20%) AND item 2 (RS vs. BTC) now fails too: ETH +0.382% vs. BTC +0.496% from today's open = **-0.115pp**, after its RS margin had already thinned to the weakest-tracked +0.053pp last cycle. Item 4 was never the blocker and remains moot (sizing still floors to 0 shares against this account's cash regardless). Not re-queued as-is — a fresh, independently-confirmed single-item gap would need to re-qualify from scratch. | **Historical record of the prior cycle's entry, left as originally written:** item 7's 1H leg alone was the failing item for three consecutive cycles while item 2/3/4 all independently confirmed each time, RS margin narrowing from +0.371pp to +0.053pp across that stretch. | 2026-12-19T12:37Z fresh Kraken 1h+4h bars (`fetch_kraken_ohlc`, both `status: "OK"`) | 2026-12-19T09:37:35Z | 3 | REMOVED |

| ~~SOL~~ | Crypto (§21) | **REMOVED 2026-12-19T13:37:50Z — INVALIDATED, two items now fail simultaneously (no longer a clean single-item gap), only one cycle after being re-added.** Item 7's 1H leg still fails (gap 0.90%; 4H leg still confirms on the completed-bar basis, unchanged) AND item 2 (RS vs. BTC) now fails too: SOL +0.622% vs. BTC +0.684% from today's open = **-0.062pp**, a thin but genuine underperformance, reversing last cycle's +0.394pp. Item 4 was never the blocker and remains moot. Not re-queued as-is. | **Historical record of the prior cycle's entry, left as originally written:** re-added fresh last cycle after re-confirming its 4H leg (barely, by $0.01) and clearing item 2 at +0.394pp; lasted exactly one cycle before RS flipped negative again — this pair has now been added and invalidated twice in three cycles (11:37:27Z and again here), underscoring how thin its RS margin genuinely is. | 2026-12-19T13:37Z fresh Kraken 1h bars (`fetch_kraken_ohlc`, `status: "OK"`; 4h cache-fresh) | 2026-12-19T12:37:37Z | 2 | REMOVED |
| ~~SOL~~ | Crypto (§21) | **REMOVED 2026-12-19T17:37:19Z — INVALIDATED, two items now fail simultaneously (no longer a clean single-item gap).** Item 7 still fails both legs (4H: close $47248.03-equivalent-basis i.e. SOL 4H close $60.31 vs. prior 4H swing high $60.69, gap 0.63%; 1H: close $60.22 vs. prior 1h swing high $60.69, gap 0.78% — no breakout/reclaim on either timeframe) AND item 2 (RS vs. BTC) now fails too: SOL -0.383% vs. BTC -0.082% from today's open (TradingView `get_symbol_data`/`get_ohlcv`-derived, session-open basis) = **-0.301pp**, reversing last cycle's +0.286pp. Item 4 was never the blocker and remains moot. Not re-queued as-is — a fresh, independently-confirmed single-item gap would need to re-qualify from scratch. | **Historical record of the prior cycle's entry, left as originally written:** item 7 was the sole failing item last cycle (both legs, after the 4H leg reverted on a fresh bar), item 2 (+0.286pp) and item 4 (R:R 4.246:1) both independently confirming at that time. | 2026-12-19T17:37Z fresh TradingView OHLCV (`get-ohlcv`, `interval` confirmed 4h/1h, both pairs' responses verified — TradingView quota available, no Kraken fallback needed this cycle) | 2026-12-19T14:37:22Z | 4 | REMOVED |

No pair qualifies as a single-item near-miss this cycle — every allowlisted pair failed on BOTH item 2 (no verified catalyst; RS vs. BTC negative for all 7 altcoins, broad altcoin underperformance vs. BTC this cycle) AND item 7 (no 4H/1H breakout or reclaim trigger on any pair — all 8 showed a mid-range pullback with no fresh high/low break). Item 3 (Trend/State: EMA9>EMA20, both rising on 4H) independently confirmed for all 8 pairs; item 4 was not computed since items 2/7 already disqualify. Queue is empty as of this cycle.

## Options/LEAPS Sourcing Queue (§18 item 11 / §19 item 8 — persistent rotation, added 2026-11-11)

**Repairs a real coverage gap, not a gate or risk change.** Options/LEAPS candidate sourcing
(§18 item 11, §19 item 8) was previously only ever evaluated out of whatever TradingView-call
budget was left after the Mode B equity rotation — on a tight-budget cycle it could silently
disappear entirely, with no distinct record that it had been skipped rather than evaluated and
cleared. Two fixes, both pure coverage/accounting, neither touching any CLAUDE.md gate, R:R
floor, confirmation count, position cap, or instrument permission:
1. `dev_scanner/tv_structure.py::allocate_scan_budget()` now reserves
   `options_leaps_calls_needed` calls for this sourcing step, ranked ahead of the Mode B equity
   rotation (priority 3 of 4, after the mandatory §22 ETF screen and Mode C) — it can only be
   reduced below what it asked for if the higher-priority reservations already exhausted the
   cycle's total budget, and that specific case is flagged via `options_leaps_deferred`, never
   silently zeroed.
2. `rotate_options_leaps_sourcing_queue()` gives this sourcing step the same persistent,
   least-recently-sourced-first rotation `watchlist.md`'s own equity rotation already uses — this
   table is that rotation's persisted state across cycles. A symbol with no row below (never
   sourced) ranks oldest and is always selected before any symbol with a real timestamp, however
   old.

**Four-way labeling, never conflated** (`validate_options_leaps_sourcing_label()`): every symbol
this step touches this cycle gets exactly one of **evaluated** (a real chain pull + full §18
item 2/§19 item 2 gate check ran), **rejected** (evaluated and failed a named gate item — cite
it), **data_blocked** (a tool failure prevented evaluation — never logged as a rejection), or
**deferred** (rotation/budget didn't reach this symbol this cycle — never logged as a rejection
or a tool failure). A tool failure and an unreached rotation slot are both honest non-results,
not disqualifications — same principle as the existing §5B Screening Coverage methodology's
tool-failure/rotation-skip distinction.

| Symbol | Last sourced (UTC) | Last label | Notes |
|---|---|---|---|
| TTD | 2026-12-14T19:03:28Z | rejected | Daily Stage-1 triage this cycle: bullish bias (EMA9>EMA20, RSI14 63.57) but no confirmed daily breakout (`current_above_prior_swing_high: False`) — underlying has not cleared §5B item 7 this cycle, so no option chain was pulled. Rejected on the prerequisite gate, not on option economics. |
| ONDS | 2026-12-14T19:03:28Z | rejected | Daily Stage-1 triage: bearish bias (EMA9<EMA20, RSI14 56.67) but no confirmed daily breakdown (`current_below_prior_swing_low: False`) — underlying has not cleared the Bearish Mirror Gate item 7 this cycle. No chain pulled. |
| RKLB | 2026-12-14T19:03:28Z | rejected | Daily Stage-1 triage: bullish bias (EMA9>EMA20, RSI14 65.58) but no confirmed daily breakout (`current_above_prior_swing_high: False`) — underlying has not cleared §5B item 7 this cycle. No chain pulled. |
| AMD | 2026-12-14T19:03:28Z | rejected | Daily Stage-1 triage: bearish bias (EMA9<EMA20, RSI14 49.33), no confirmed daily breakdown or breakout either direction. Does not clear either gate's item 7 this cycle. No chain pulled. |
| AVAV | §18 put | evaluated — rejected | **Evaluated 2026-11-19T18:03:47Z.** Equity-side bearish thesis still clear (confirmed earlier cycles). Pulled the 2026-12-18 chain (29 DTE, within window); checked 3 strikes meeting the ~0.20+ delta floor: $85 (delta -0.249, ask $4.90), $90 (delta -0.318, ask $6.60), $95 (delta -0.392, ask $8.90) — all within the 12%-of-equity premium cap (~$598). Computed daily ATR14 from real bars (10/29-11/17) ≈$9.117; 1.5x-ATR downside target from live price ~$98.35 ≈$84.67 (price_move_in_favor ≈$13.68). Realistic pre-expiration exit value (delta-based estimate, `option_realistic_exit_value` method) for each strike: $85 → reward≈$3.41, R:R≈0.70:1; $90 → reward≈$4.35, R:R≈0.66:1; $95 → reward≈$5.36, R:R≈0.60:1. **All three fail the 1.5:1 floor on the option's own realistic economics** (the naive intrinsic-at-expiration figure would look better but is explicitly not the basis per §18 item 11/item 2). Rejected on R:R — not deferred, not data_blocked. |
| STM | 2026-12-17T16:03:22Z | evaluated — rejected | **Evaluated out of rotation (prioritized — STM independently cleared the full §5B gate and was traded this cycle, see trades_log.md).** Pulled 2027-01-22 chain (36 DTE, within window); checked $48c (delta 0.386, ask $3.30), $49c (delta 0.338, ask $1.70), $50c (delta 0.304, ask $2.60) — all clear the ~0.20 delta floor and the 12%-of-equity premium cap (~$475). Realistic pre-expiration exit value (price_move_in_favor = $2.98, the same 1.5×ATR(1D) target distance used for the equity entry): $48c R:R≈0.35:1, $49c≈0.59:1, $50c≈0.35:1 — all far short of §18 item 2's 1.5:1 floor on the option's own economics. Same instrument-fit-failure pattern as the AVAV/TSLA/BE/VRT/NBIS precedents (equity thesis real, option economics too thin at this DTE/strike combination). §24 paper spread also checked: $48c/$50c bull call spread — `validate_vertical_spread` rejected it outright (net debit $3.15 exceeds the $2 width, not a structurally valid spread at these strikes); a wider-width combination was not pursued further this cycle. No LEAPS check — STM's setup is a short-term technical breakout, not a durable multi-quarter thesis, so §19 item 2's research gate doesn't apply. Rejected on option/spread economics, not deferred. | — | — | — |
| *(all other symbols — table seeded 2026-11-11; not yet sourced, rank oldest-first)* | — | — | — |

## Pending-eligibility (timing-restricted, not a gate near-miss — priority on eligibility, not a queued gate failure)

| Symbol | Instrument focus | Restriction | Restriction basis | Re-check method | Expected clear |
|---|---|---|---|---|---|
*(AMD row removed 2026-11-19T15:04:08Z First Scan — re-verified clear via `get_earnings_results(AMD)`: next report 2027-02-02, unverified/tentative, ~75 days out, no §4 conflict. §19 LEAPS re-evaluated fresh: daily RSI14 50.76 (neutral), EMA9 519.46 < EMA20 522.91 (still not a clean uptrend-or-basing per item 2's research gate — AMD remains in a wide post-crash recovery swing, $404 low on 11/5 to $544 today, not a settled structure), MACD improving (-7.69 vs sig -11.98). Still does not clear §19 item 2's research gate cleanly. Not re-queued — eligibility itself is resolved and stays resolved; this is an ordinary fresh re-evaluation, not a pending-eligibility matter anymore.)*

Once clear: AMD gets a **prioritized** full §18/§19 Stage-2 slot (via the existing §18 item
11/§19 item 8 options/LEAPS sourcing steps) at the next eligible cycle, ahead of ordinary rotation
— not an automatic pass. It must still independently clear the full §5B/Bearish Mirror Gate and
§18/§19's own sizing/DTE/delta/R:R requirements like any other candidate.

## Change log

- **2026-11-11 (later same day): added the Options/LEAPS Sourcing Queue table** (development/
  read-only, per the user's own scope — "reserve a bounded screening budget and persist
  unfinished candidates so options/LEAPS sourcing cannot silently disappear behind equity
  rotation... Log evaluated, rejected, data-blocked and deferred separately"). No gate, R:R
  floor, confirmation count, position cap, or instrument permission changed — same "tracks WHICH
  candidates get priority and WHEN, never a shortcut" principle as every other table in this
  file. See CLAUDE.md §12 change log and `dev_scanner/tv_structure.py`'s
  `allocate_scan_budget()`/`rotate_options_leaps_sourcing_queue()`/
  `validate_options_leaps_sourcing_label()` for the mechanism this table persists state for.
- **2026-11-03: File created, user-approved** ("Authorize the near-miss queue repair only...
  Persist unresolved candidates with their failed/pending gate and data timestamp. Automatically
  prioritize their reassessment on fresh completed data in the existing eligible cycles, while
  preserving required coverage and the current budget. Recheck the full current gate before any
  entry. Remove candidates when invalidated or expired under an explicit documented rule. Do not
  lower volume thresholds, alter §13.G, or change risk limits or permissions... Keep AMD
  prioritized for options research once its existing earnings restrictions permit evaluation.").
  Seeded entirely from `trades_log.md`'s own logged evidence (TEM/CVX from 17:55:31Z; ZS/SOFI from
  18:55:15Z; DIS/TNA/SQQQ/SOXS from 19:55:33Z) — no entry invented without a specific,
  already-logged item-level failure to cite; AMD's earnings timing verified live via
  `get_earnings_results` at file-creation time, not estimated. All three screening triggers
  (first-scan, entry-screening, crypto) updated in the same pass to read, reassess, and update this
  file every eligible cycle, within existing Stage-2/allowlist budgets.
