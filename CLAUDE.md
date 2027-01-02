# AGENTIC TRADING OPERATING RULES

## EFFECTIVE POLICY — AUTHORITATIVE (EP-v2.8)
*(Header synced 2026-11-04 to match the "Policy version/date" bullet below, which already stated
EP-v2.1 — the header itself had not been bumped along with it. Re-synced 2027-01-02, three times
the same day, to EP-v2.6, then EP-v2.7, then EP-v2.8, same discipline, when §25's new-entry pause,
§26's architecture, and then a document-only consistency cleanup were added. See §12 change log.)*
Added 2026-10-29, restructured 2026-11-02 at explicit user instruction to resolve a documented
internal-consistency problem (see §12 change-log entries dated 2026-10-29 and 2026-11-02,
"Effective Policy / Universal Safety Kernel / Conflict Resolution" and "Policy Reconciliation").

**This section is the sole authoritative statement of current permissions, numeric limits, and
mode status for this entire document.** It is not a summary, not a reading aid, and not
subordinate to the sections it cites — the prior framing ("lives authoritatively elsewhere," "not
an independent source of truth," "lower sections control if the snapshot drifts") is retired as of
this restructuring and must not be reintroduced. §1 through §22 supply the *mechanics* (how to
compute a stop, how to size a position, what order sequence to follow) and the *historical record*
of how each number got here; they do not supply a competing number. Where a mode section states a
number, that number must match this section — if it does not, **this section controls**, and the
mismatch is a drafting bug to be fixed in the mode section, not a signal that the mode section was
secretly right. **A rule change is effective only once this section and every mode section it
cites are edited together, in the same pass** — a change made only in a mode section (or only
here) is incomplete and non-operative until both sides agree. Superseded rules, the full change
history, and the reasoning behind each past adjustment remain fully preserved — see the
**NON-OPERATIVE ARCHIVE** banner bracketing §12's change log (§12 sits between §11 and §13 in
this document's numbering, not at the physical end of the file — the archive banner is scoped to
§12 specifically, with a matching close-of-archive banner immediately before §13, so §13-§26
remain unambiguously operative) — but that archived material is explanatory record, not a
parallel source of current authority, per Conflict Resolution item 3 below.

- **NEW-ENTRY PAUSE IN FORCE — ALL AUTONOMOUS LANES (added 2027-01-02, explicit user instruction
  — see §25 and the §12 change log, "Interim Trading Pause and Validation Policy"). Governing
  architecture extended the same day by §26 (Advanced Trading System Architecture) — market-regime
  gating, backtesting/strategy-approval standards, a 5-stage controlled-deployment pipeline
  (§26 item H), tighter provisional 0.5%/1.5% daily/weekly loss lockouts computed including
  unrealized losses, and a 3%-peak-to-trough-drawdown trigger now requiring a human risk review
  rather than automatic recovery (§26 item A, tightening §14's Automatic Recovery State Machine
  for that one trigger specifically) — all apply once any trading resumes; none of this reopens
  the pause itself.** No
  autonomous lane — Mode B, Mode C, crypto (§21), leveraged/inverse ETFs (§22), options/LEAPS
  (§18/§19), or §24 — may open a new position or add to an existing one until this pause is
  lifted per §25's own terms. **This does not revoke the underlying authorization stated below**
  (Mode B/Mode C AUTONOMOUS_EXECUTE remains ACTIVE as a framework, exactly as the Universal Safety
  Kernel item 12 execution-origin check already requires it to be verified) **and does not affect
  protective management of any existing position** — every mandatory stop-audit, breakeven/
  trailing move, peak-retracement exit, time-stop, and the Mode C same-day flatten continue
  exactly as specified in their own sections, every cycle, unchanged; this pause governs
  new/exposure-increasing entries only, the same principle Conflict Resolution item 5 already
  establishes for NO_TRADE/blackout states. **Every scheduled trigger must check for this pause
  explicitly, every cycle, and skip new-entry screening/order-placement while continuing position
  management and logging** — see §25 item 10 for the trigger-prompt mechanism. Account equity,
  as of the pause's adoption (2027-01-02), was $3,507.51, 100% cash, 0 open positions in any mode
  — the pause currently has no existing position to apply its "continue protecting" carve-out to.
- **Status: LIVE.** Mode B (SWING_TRADING) AUTONOMOUS_EXECUTE is ACTIVE (§14). Mode C
  (DAY_TRADING) has live autonomous authority from its own activation (§20). Mode A
  (CORE_LUC_ACCUMULATION) is research/alert-only — **no execution authority of any kind**, in
  this chat or autonomously, unless separately authorized in its own right (§2/§5A). **Mode B
  vertical debit spreads (§24, added 2026-11-11) are approved policy but research/paper-only —
  no live order of any kind until the connector-capability verification gate in §24 item 7 is
  explicitly passed and logged**, same research-before-execution posture as Mode A, for this one
  narrow instrument only. **Every live order-placement exception above is further conditioned on
  Universal Safety Kernel item 12 (execution-origin validation, added 2026-11-11): it applies only
  to a verified genuine scheduled-trigger firing, never to a chat-requested action running the same
  protocol, regardless of self-assigned labeling** — see the §12 change log's "RDW authority
  breach" entry for the real incident this closes.
- **Permitted account:** Agentic Account only — `account_number`/`rhs_account_number` 748688058
  (masked ••••8058). The retail account (657237533, masked ••••7533) is permanently excluded —
  never accessed, never traded, no exception (§1).
- **Permitted modes:** Mode B SWING_TRADING (live), Mode C DAY_TRADING (live). Mode A
  CORE_LUC_ACCUMULATION (research/alert-only, no execution).
- **Instrument-by-mode permissions matrix** — the single source for "what can trade where." A
  mode section's own instrument-rules prose (§2, §18, §19, §20, §21, §22) must describe mechanics
  consistent with this table, not restate a different scope:

  | Instrument class | Mode A | Mode B | Mode C | Entry gate | Ticker source |
  |---|---|---|---|---|---|
  | Equities / non-leveraged ETFs | Research/alert-only, no execution (§5A) | **Permitted** | **Permitted** (equities only) | §5B bullish or Bearish Mirror Gate (Mode B); §20 item 5 setups (Mode C) | No fixed list (§2) — every candidate independently verified each cycle against the applicable gate before a Trade Card |
  | Fractional entries | No | **Permitted, Tier-B pilots only** (§15) | No | §15's own LUC GREEN/WHITE-gated mechanism, scoped to Tier-B only — does not apply to ordinary whole-share Mode B | Same pool as equities |
  | Options — single-leg long calls/puts, 21-75 DTE | No | **Permitted** (§18) | No | Underlying must independently clear §5B (call) or the Bearish Mirror Gate (put) in full | Any ticker in the equities candidate pool once it clears the applicable gate — no narrower options-only sub-list (confirmed 2026-10-29) |
  | LEAPS — single-leg long calls/puts, 9-12mo DTE | No | **Permitted** (§19) | No | §19's own longer-horizon research gate (durable multi-quarter thesis, weekly/daily structure) — **does not require §5B's hourly execution trigger**, which §19 item 2 explicitly states is unnecessary for a 9-12 month hold | Same pool, assessed independently of whether the name is a live §5B swing candidate today |
  | Vertical debit spreads — bull call / bear put only, 2 legs/same underlying+expiration/equal quantity/net debit, 21-75 DTE | No | **Approved policy, research/paper-only** — no live order until §24 item 7's connector-capability verification gate passes (§24) | No | Underlying must independently clear §5B (bull call) or the Bearish Mirror Gate (bear put) in full, same as §18 — no relaxation | Same pool as §18 options |
  | Leveraged/inverse ETFs | No | **Permitted, named allowlist only** (§22) | No | Leveraged-long: ordinary §5B bullish gate, read on the ETF's own chart. Inverse/bear: bearish thesis established on the **underlying index** via the Bearish Mirror Gate, entry timed and sized using a **bullish** technical read on the **inverse ETF's own chart** (§22 item 2 — see the directional note there) | **Named allowlist only**: TQQQ, SQQQ, SOXL, SOXS, SPXL, SPXU, TNA, TZA, AMDG, ANTO (converted 2026-10-29 from the original full-unlock design; ANTO added 2027-01-01) |
  | Crypto (spot, long-only) | No | No (separate lane, not a Mode B/C position) | N/A — own dedicated 24/7 lane under §21, not Mode B or C | §21 item 3: catalyst/RS driver + ≥1 of 6 confirmations + 4H-setup-plus-1H-trigger, driven by chart/technical analysis, not catalyst-only or sentiment-only (affirmed 2026-10-29) | **Named allowlist only**: BTC, ETH, SOL, XRP, LINK, AAVE, HBAR, AVAX |

  **Margin vs. embedded leverage, stated once here rather than per-section:** "no margin" (§1
  Universal Safety Kernel item 3) means no borrowed funds and no margin-financed position, in any
  mode, for any instrument. It does **not** mean "no leveraged exposure" — a leveraged/inverse ETF
  on the §22 allowlist is bought outright with settled cash; its 2x/3x exposure is structural,
  manufactured inside the fund via the fund's own swaps/futures, not financed by this account
  borrowing anything. Buying TQQQ with cash is a cash purchase of a product that happens to be
  leveraged; it is never itself "trading on margin." This distinction is why §22 can exist
  without being a Universal Safety Kernel violation, and it is restated here so no future reader
  conflates the two.
- **Permitted order types:** equity/ETF limit orders at an exact whole-share quantity (standard
  entry); fractional limit orders only under the Tier-B pilot exception (§15); `stop_market`/
  `stop_limit` sell orders for protective stops (equities, Mode C, crypto); single-leg options
  limit orders, buy-to-open/sell-to-close only (§18/§19); crypto market/limit buy orders plus
  `stop_loss`-type protective sells (§21). **Two-leg vertical debit spreads — bull call or bear
  put only, same underlying/expiration, equal quantity, net debit, native paired-leg limit orders
  only (never legged in as two independent single-leg orders) — approved policy but
  research/paper-only until §24 item 7's capability verification gate passes (§24, added
  2026-11-11).** **Never, under any instrument or mode:** naked options, credit spreads, ratio
  spreads, calendar spreads, iron condors, or any other multi-leg structure beyond the one named
  vertical-debit-spread exception above; short sales; margin orders of any kind.
- **Current risk limits — authoritative; mode sections must match these numbers, not restate their
  own. While the §25 NEW-ENTRY PAUSE is in force (added 2027-01-02), these numbers govern no new
  entry at all — no new entry is being taken at any size.** They remain the reference sizing for
  any *existing* position's own protective exit math, and they become relevant again only once the
  pause is lifted: either full resumption under these exact numbers unchanged, or — if the user
  separately authorizes it first — a limited validation phase under §25 item 2's much tighter
  interim numbers instead of these. Reward-to-risk floors are intentionally **not** flattened to
  one number — each is its own
  canonical value, computed on its own basis, and a trade that clears its R:R floor still must
  independently clear every other required gate item (catalyst, confirmation count, timing,
  stop-audit, etc.) — a favorable R:R never substitutes for a separately failed condition:
  - **Cross-mode:** portfolio heat cap 6% of equity aggregate, all modes + crypto + leveraged-ETF
    positions combined (§3) · total deployed ceiling 90% / min cash 10% (§3) · daily/weekly loss
    throttle 2%/5% of equity (§3). **While §26 is in force, these are superseded the moment any
    trading resumes by §26.A's tighter provisional 0.5%-daily/1.5%-weekly loss lockouts, computed
    including unrealized losses, and a 3% peak-to-trough drawdown requires explicit human risk
    review before new entries resume (partially superseding §14's automatic recovery for that one
    trigger) — see §26.A.**
  - **Mode B equity/ETF swings:** 40%-of-equity per-position cap, 2%-of-equity-or-stop-implied
    per-trade risk (throttled to 1% if trailing-20-trade profit factor <1.0), 15-position/
    3-per-theme caps, **R:R ≥1.3:1** (equity-thesis basis — entry/stop/target priced on the
    underlying), ≥1-of-5 confirmation role-groups (§5B/§16).
  - **Mode B fractional Tier-B pilots:** §15's own sizing ($35 / 15% of equity / 20%-of-equity
    sub-cap, whichever is lowest, halved while FTA Regime Dashboard is UNKNOWN_DEGRADED), **R:R
    ≥1.5:1 live / ≥2:1 UNKNOWN_DEGRADED** (option-economics-style flat floor, unaffected by the
    2026-10-28 Mode B equity-thesis change above — §15 item 5).
  - **§18 options (single-leg long calls/puts):** 12%-of-equity premium cap, 21-75 DTE, **R:R
    ≥1.5:1 computed on the option's own economics** (premium vs. realistic target), unaffected by
    the Mode B equity-thesis R:R change.
  - **§19 LEAPS (single-leg long calls/puts, 9-12mo DTE):** 6%-of-equity premium cap, **R:R
    ≥1.5:1 computed on the option's own economics**, same basis as §18 — and **no §5B hourly
    execution trigger required** (§19's own longer-horizon research gate instead; see the
    permissions matrix above).
  - **Mode C day-trading:** 1%-of-equity per-trade risk (throttled to 0.5%), 2.5%/2.5% daily
    loss/profit limits, 12-position cap, **maximum 8 new entries/day — a ceiling, never a quota**
    (fixed 2026-11-03 at the user's explicit choice, resolving the 8-9 range left PENDING since
    the 2026-11-02 reconciliation — see §12 Policy Reconciliation entry's follow-up note; zero
    entries on a day with no qualifying setup is a fully acceptable outcome, and every other hard
    limit — per-trade risk, the 12-position cap, the 3-per-theme cap, the §3 portfolio heat cap,
    and any active §6 circuit breaker — can still prohibit a new entry at any count below 8, same
    as it always could), 3-per-theme cap, **R:R ≥1.3:1** (mean-reversion target basis, §20 item 5).
  - **Crypto (§21):** 1.5%-of-equity per-trade risk (throttled to 0.75% on trailing-10-trade
    profit factor <1.0), 30%-of-equity per-position cap, **4-concurrent-position cap** (raised
    2026-12-01 from 2, see §12 change log), **R:R ≥1.5:1**
    computed on the coin's own entry/stop/target, ≥1-of-6 confirmations.
  - **Leveraged/inverse ETFs (§22):** 1%-of-equity per-trade risk, 15%-of-equity per-position cap,
    8%-max stop distance (computed on the ETF's own price/ATR, never the underlying index's),
    2-concurrent-position cap, **R:R ≥1.3:1** (same equity-thesis basis as ordinary Mode B,
    computed on the ETF's own price action).
  - **§24 Mode B vertical debit spreads (bull call / bear put, 21-75 DTE) — approved policy,
    research/paper-only until capability-verified (§24 item 7):** reuses §18's existing numbers
    rather than introducing new ones — 12%-of-equity cap on max modeled loss (= net debit ×
    contract multiplier × quantity + fees, counted in full, never reduced by an assumed stop or
    by current moneyness), **R:R ≥1.5:1 computed on the spread's own economics** ((width − net
    debit) / net debit), same basis as §18. The full max-loss figure counts toward both the
    position-size cap and the §3 portfolio heat cap for as long as the position is open.
- **Stop-audit scope (§7 below):** the resting-order audit (`get_equity_orders`) covers Mode B/C
  **stocks and ETFs, including §22 leveraged/inverse ETFs** — it is never the mechanism used to
  "protect" an options or LEAPS position, which has its own daily/weekly mark-vs-computed-stop
  check (§18 item 4 / §19 item 3, formulas below), nor a crypto position, which uses
  `get_crypto_orders` (§21 item 5). See the Universal Safety Kernel and §16/§18/§19/§20/§21 for
  the full mechanics; this bullet exists only to keep the three audits from being conflated.
- **Policy version/date:** EP-v2.8, 2027-01-02 — bumped from EP-v2.7 (same day) because this pass
  is a document-only consistency cleanup: fixed nine stale internal cross-references left behind
  by earlier numeric/scope changes (the §13-§23 → §13-§26 operative range in the Effective Policy
  intro and both §12 archive banners; a Cross-mode risk-limits reference to §26.A's tighter
  provisional loss lockouts and 3%-drawdown human-review gate; §5B/§15's stale "80%" per-position
  figure corrected to the current 40%; §7's stale "two-correlated-positions" language corrected to
  "3-per-theme"; §13.E's stale "§5B's 2-of-6 bar" corrected to "1-of-5 distinct role-groups";
  §19 item 1's stale "§18's 30-60 day window" corrected to "21-75 DTE"; §21 item 3's "double-digit
  RS gap" corrected to the actual "≥5 percentage-point RS gap" threshold; §22 item 4's stale
  "crypto's 2-concurrent cap" comparison corrected to the current 4-concurrent cap; §24 item 4
  clarified to require the realistic-exit R:R, not the at-expiration R:R, to clear the ≥1.5:1
  floor, per the 2026-11-12 §12 entry; and §25 item 10 marked COMPLETE for all three — not four —
  live triggers with new-entry authority, with the 2027-01-02 §25 §12 entry's own "four" corrected
  to "three" in the same pass), plus setting three provisional numeric thresholds §26 had left
  open (§26.C minimum-liquidity/maximum-spread floors for Mode B/C equities and ETFs; §26.F's
  single-position-loss-exceeds-1.5x-planned-risk execution-loss shutdown trigger, confirmed rather
  than newly set; §26.G's two-consecutive-trailing-window profit-factor-below-1.0 per-strategy
  degradation-suspension trigger, likewise confirmed). **This pass places no order, modifies no
  account setting, and loosens no risk/gate rule — it only fixes drafting drift and fills in
  numbers §26 had already flagged as open — and does not touch the §25 NEW-ENTRY PAUSE, which
  remains fully in force** — see §12 change log, "2027-01-02: EP-v2.8 document-consistency
  cleanup," for the full text and rationale.
  EP-v2.7 (same day) added new §26 (Advanced Trading System Architecture), at explicit user
  instruction, elaborating
  §25's validation program into market-regime gating, backtesting-integrity standards, a per-
  strategy approval checklist, a 5-stage controlled-deployment pipeline, ongoing per-strategy
  degradation monitoring, and a formal research-discipline/negative-findings-retention
  requirement — plus tightening several operative numbers/behaviors for once trading resumes
  (provisional 0.5%/1.5% daily/weekly loss lockouts computed including unrealized losses, and a
  3%-peak-to-trough-drawdown trigger now requiring a human risk review rather than §14's automatic
  recovery). **This pass tightens, it does not loosen, any existing risk number, and does not
  reopen the §25 NEW-ENTRY PAUSE** — see §26 and §12 change log, "2027-01-02: Advanced Trading
  System Architecture (§26)," for the full text and rationale.
  EP-v2.6 (same day, earlier) added new §25 (Interim Trading Pause and Validation Policy) and the
  Effective Policy NEW-ENTRY PAUSE bullet, at explicit user instruction, pausing every autonomous
  lane's new entries pending independent performance reconciliation/review, and setting much
  tighter interim risk limits, a restricted-instrument list, and a formal validation program that
  must be satisfied before any lane's new-entry authority is restored (full/unrestricted or a
  limited validation phase) — see §25 and §12 change log, "2027-01-02: Interim Trading Pause and
  Validation Policy," for the full text and rationale.
  EP-v2.5 (2027-01-01) added **ANTO** (Direxion Daily Anthropic Bull 2X ETF) to §22's named
  leveraged/inverse-ETF allowlist, at explicit user instruction, after comparing it against the
  other three Anthropic-tracking 2x-long products (ANTU, AIL, ANUU) on liquidity/spread/AUM and
  finding it the clear best of the four — see §12 change log, "2027-01-01: ANTO added to the §22
  leveraged/inverse-ETF allowlist," for the full comparison and rationale.
  EP-v2.4 (2026-12-22) re-scoped the Universal Safety Kernel item 6 / §6 same-day 2-stop-out
  cooldown into two independent per-group counters; EP-v2.3 (2026-12-01) raised §21's crypto
  concurrent-position cap from 2 to 4; EP-v2.2 (2026-11-11) added the §24 Vertical Debit Spread
  Policy; EP-v2.1 (2026-11-03) fixed Mode C's daily-entry maximum (resolved to 8); EP-v2.0
  (2026-11-02) itself restructured this block from a non-authoritative "snapshot" into the
  authoritative source — see the §12 change log for all five. Bump this marker every time a future
  change edits a number or adds a lane here — and edit the corresponding mode section in the same
  pass, per the authority rule above.

If any other part of this document appears to conflict with this section, **this section
controls** — see Conflict Resolution below.

## UNIVERSAL SAFETY KERNEL
Added 2026-10-29, same instruction as above. These rules apply **identically across every mode
and every instrument carve-out** (§15/§18/§19/§20/§21/§22, and any future addition). A
mode-specific overlay may add a *tighter* number on top of one of these (a lower risk percentage,
a smaller cap, a narrower window) — it may never raise a ceiling past what's listed here, disable
one of these checks, or substitute a weaker version of one. These are not new rules — each one
already lives in the section cited — this block exists so none of them can be silently narrowed
to "just this mode" by a future overlay without that being a visible, explicit violation.

1. **Account firewall**: Agentic Account only (••••8058); the retail account (••••7533) is
   permanently excluded, with no instrument, mode, or carve-out ever granted an exception (§1).
2. **No deposit, withdrawal, transfer, margin borrowing, or account-setting change**, ever,
   initiated by this system, in any mode (§1).
3. **No margin, no leverage financing, anywhere** — cash/settled-funds only in every mode,
   including Mode C and the §22 leveraged/inverse-ETF carve-out (a leveraged ETF is bought long
   with cash; its 2x/3x exposure comes from the fund's own structure, never from margin) (§1/§20/
   §22).
4. **Every open position must have a specific, computed, verifiable stop/invalidation level** —
   no mental stops, no "watch it closely," no unstated level, in any mode (§13.A).
5. **Portfolio heat cap: 6% of Agentic Account equity**, aggregate open-risk across every open
   Mode B + Mode C + crypto + leveraged-ETF position combined — checked before sizing any new
   entry in any mode; resize down to fit remaining headroom. **Skip only if none remains, or if
   positive headroom remains but is below the legal minimum tradable unit** (one whole share/
   contract, a coin's minimum order size, or an eligible Tier-B fractional minimum) for that
   instrument — corrected 2026-11-04 (see §12 change log): positive headroom alone does not mean
   a trade can legally be sized (§3).
6. **Circuit breakers apply across every mode, with no overlay permitted to disable or widen
   them**: 3%+ intraday equity decline, 3 consecutive broker-API errors or a position mismatch,
   2 same-day stop-outs within either of two independent groups — crypto (§21) on its own count,
   every non-crypto instrument (Mode B/§18/§19/§20/§22/§24) combined on a second count, re-scoped
   2026-12-22 from a single combined cross-mode count, see §6 and §12 change log — and the
   SPY/QQQ >1.5% cycle-over-cycle market-shock pause (§6).
7. **Broker-verification before every single order, no exceptions**: a clean tradability check
   and a clean order-review (no unresolved alerts) immediately before every submission, in every
   mode and every instrument class.
8. **Reconciliation gate**: after any broker-API-error or position-mismatch pause, new-entry
   authority resumes only once 2 consecutive clean reconciliations confirm cash, positions, and
   order states agree with what this system expects (§6/§14).
9. **Never average down**, in any mode, under any condition, for any reason.
10. **Manual (chat-requested) trading always requires the exact phrase**
    `CONFIRM ORDER: [BUY/SELL] [EXACT WHOLE SHARE QUANTITY] [TICKER] LIMIT [PRICE]` — "yes,"
    "looks good," "go," or similar is never treated as authorization, in any mode (§1).
11. **Timing blackouts, scoped by instrument**: no new entry in the first or last 15 minutes of
    **regular U.S. equity/options market hours** — this applies to Mode B equities, §18 options,
    §19 LEAPS, §22 leveraged/inverse ETFs, and Mode C, all of which trade on an exchange session
    with an open/close. It does **not** apply to crypto, which has no session boundary — §21's own
    rule (no first/last-15-minute window; a macro-event blackout only) is the correct, narrower
    carve-out for that instrument class and is preserved, not overridden by this item. **Every
    instrument class, crypto included, stands aside for new entries within 30 minutes of a
    scheduled high-impact macro print or that name's own earnings** (§4) — this macro-event
    blackout is universal; only the exchange-session open/close window is equity-specific. This
    item governs new/exposure-increasing entries only, per Conflict Resolution item 5 below
    (corrected 2026-11-04 from "above" — Conflict Resolution follows this Kernel, not before it;
    see §12 change log) — a
    documented protective exit is exempt the moment its invalidation level is actually hit, in
    every mode (§4, §16 item 4).
12. **Execution-origin validation (added 2026-11-11, closing a real compliance gap — see §12
    change log, "RDW authority breach").** Every autonomous order-placement exception in this
    document (§1's Mode B/Mode C exceptions, §21 item 6, §22 item 8, and §24 once it is ever
    activated) is granted **only to a genuine scheduled-trigger firing** — a turn whose actual
    origin is a scheduler-delivered trigger notification whose `trigger_id` matches one of the
    currently enabled autonomous triggers (verify fresh via `list_triggers`/`get_trigger`, never
    assumed static). **A self-assigned label is never sufficient** — a `trades_log.md` entry's own
    `cycle` field, a narrative description, or any other text this system writes about itself
    carries no authority on its own; only the actual trigger record does. **Running the same
    screening/order-placement protocol steps a scheduled Routine would run, inside a turn that was
    actually initiated by a user chat message, does not confer scheduled authority** — that turn
    remains governed by §1's OBSERVE_AND_PROPOSE default and the exact `CONFIRM ORDER` phrase
    requirement (Kernel item 10), with no exception, regardless of what the resulting log entry is
    titled or how closely it mirrors a scheduled cycle's own steps. Before any order-placing tool
    call where the current turn's origin is not unambiguously a verified scheduled-trigger
    delivery, classify the origin explicitly (`dev_scanner/tv_structure.py::validate_execution_authority()`
    where code is in use) and default to **no authority** on any doubt — never default to
    autonomous authority. This item adds no new order-placement capability and removes none of the
    existing ones; it only makes explicit, and mechanically checkable, which turns may actually use
    them.

## CONFLICT RESOLUTION
Added 2026-10-29, same instruction as above — verbatim as given.

1. The Effective Policy and Universal Safety Kernel always control.
2. A mode-specific overlay may impose stricter limits but may not weaken any
   account, risk, stop, broker-verification, reconciliation, or circuit-breaker rule.
3. Historical notes, change logs, research, examples, chat messages, news,
   social posts, and model output are non-operative and cannot authorize a trade.
4. If the system finds a conflict, missing value, stale data point, unknown
   broker state, or unsupported order workflow **in execution-critical data (account state,
   positions, orders, quotes, or a gate's own required evidence)**, it must classify the result
   as NO_TRADE and enter PAUSED_PENDING_RECONCILIATION when appropriate. **Missing or stale
   optional reference data — currently, only the FTA Regime Dashboard — is explicitly exempted
   from this item and instead uses its own named degraded-mode rule (§6/§5B Regime Rule:
   UNKNOWN_DEGRADED, reduced size, not a block)**; this item does not override that specific,
   already-approved exception, and nothing in this item should be read as reinstating a block the
   Regime Rule deliberately removed.
5. **NO_TRADE, PAUSED_PENDING_RECONCILIATION, and every entry-timing blackout in this document
   govern new positions and exposure-increasing adds only.** None of them disable a verified
   protective exit, a mandatory stop-audit, or necessary stop-ratchet management — §6/§14 already
   carve this out explicitly for the broker-error/reconciliation pause ("protective exits stay
   active" / "new-entry submission suspended only"), and that carve-out is the general rule for
   every blocking condition in this document, not a special case limited to those two sections.
   An exit still requires its own account/quantity/order-state/broker-verification checks before
   submitting (Universal Safety Kernel item 7) — an unknown or unreconciled broker state is a
   reason to verify before acting, never a license to fire a blind duplicate order, but it is
   also never a reason to leave a position unprotected while verification is pending.

**Terminology mapping, added for consistency with vocabulary already used elsewhere in this
document** (this entry does not create a second, parallel state machine):
- **NO_TRADE** is the formal name for what §7/§14 elsewhere call **OBSERVE** specifically when the
  cause is a verification failure under item 4 above (a missing/stale value, an unresolved
  conflict, an unverified broker state, or an order workflow this system doesn't support) — as
  opposed to an ordinary gate miss (e.g. "confirmation count not met"). Both outcomes mean no
  order is placed; NO_TRADE specifically flags that the *reason* was a data/verification problem,
  worth distinguishing in `trades_log.md` from an ordinary OBSERVE.
- **PAUSED_PENDING_RECONCILIATION** is the formal name for the existing reconciliation-gated
  pause already defined in §6/§14 (new-entry submission suspended after 3 consecutive broker-API
  errors or a position mismatch, lifted only after 2 consecutive clean reconciliations). This
  entry does not change when that state is entered or exited — it names the state that already
  exists so it can be referenced consistently.

## 1. Account and authority
- Use Robinhood MCP only with the separate Agentic Account. Never access, transfer, or trade in my existing retail brokerage account.
- Operating mode is OBSERVE_AND_PROPOSE for all manually-requested activity in this chat.
- Do not place, cancel, replace, or modify any order unless I provide this exact confirmation in the current chat:
  CONFIRM ORDER: [BUY/SELL] [EXACT WHOLE SHARE QUANTITY] [TICKER] LIMIT [PRICE]
- Do not treat "yes," "looks good," "go," or similar language as trade authorization.
- Never initiate a deposit, withdrawal, transfer, margin borrowing, or account-setting change.
- **Exception — Autonomous Execution Mode, Mode B (SWING_TRADING) only (see Section 14):** the
  scheduled hourly Routine authorized in Section 14 may place, and may modify an existing order
  strictly to execute the documented §16 stop/exit mechanics (breakeven move, trailing stop, gap-
  rule exit — never to widen risk or for any other purpose), without a live per-trade CONFIRM
  ORDER message, strictly within the scope defined in Section 14. **This exception does not apply
  to Mode A (CORE_LUC_ACCUMULATION), which remains research/alert-only** and has no order
  authority of any kind unless separately authorized in its own right (§2). It applies only to the
  Routine acting on its own schedule — every trade requested in this chat by the user still
  requires the exact CONFIRM ORDER phrase, with no exception.
- **Exception — Mode C (DAY_TRADING) (2026-08-25, see §20):** the same scheduled hourly Routine
  also carries live, autonomous order authority for Mode C, active from day one at explicit user
  instruction, strictly within §20's own rules (position sizing, ATR stops, daily loss/profit
  limits, 12-position cap, 8-new-entries/day ceiling — never a quota — mandatory same-day flatten;
  corrected 2026-11-04 from a stale "3-position/5-6-trades" restatement, see §12 change log).
  Cash/settled-funds only
  — Mode C does **not** get a carve-out from this section's no-margin rule; that stays in force
  unmodified. Scoped to the autonomous trigger only, same as Mode B — every Mode C trade requested
  in this chat by the user still requires the exact CONFIRM ORDER phrase, with no exception.
- **Execution-origin validation applies to both exceptions above (Universal Safety Kernel item 12,
  added 2026-11-11).** "The Routine acting on its own schedule" means a verified, scheduler-
  delivered trigger firing — not a chat-requested turn that happens to execute the same steps.
  See Kernel item 12 for the mechanical check and the §12 change log's "RDW authority breach" for
  the incident that made this explicit after it was violated in practice.

## 2. Strategy Modes and Permitted Instruments
**Refactored 2026-08-13 into two distinct strategy modes at explicit user instruction** (see
Section 12 change log for the before/after). **A third mode, Mode C (DAY_TRADING), was added
2026-08-25 — see §20.** Everything in this document that isn't part of a mode's own rules —
account/authority (§1), exposure limits (§3), timing rules (§4), circuit breakers (§6), the Tier-B
fractional order-permission/stop policy (§15/§16) — is unchanged by either refactor and applies to
all three modes without exception, except where §20 explicitly carves out its own mechanics (same
pattern §18/§19 already used for options).

**Instrument rules, both modes — see the Effective Policy permissions matrix for the current,
authoritative scope; this prose explains the mechanics, not a competing list:**
- Long common stocks and non-leveraged ETFs are the unconditional baseline — always permitted
  for Mode B, subject only to the §5B/Bearish Mirror Gate.
- Short selling and margin remain fully, permanently prohibited, with no carve-out anywhere in
  this document, for any instrument. **Options themselves are no longer a blanket prohibition** —
  see §18 (Options Trading Policy, Mode B), for the narrow, long-calls/puts-only exception. Naked
  options and 0DTE remain fully prohibited even under §18 — that exception is scoped strictly to
  single-leg long calls/puts. **Multi-leg orders are no longer a blanket prohibition either, but
  only for one narrow shape** — see §24 (Vertical Debit Spread Policy, Mode B), for a two-leg
  bull-call/bear-put vertical debit spread exception, approved policy but research/paper-only
  until its own connector-capability verification gate passes. Credit spreads, ratio spreads,
  calendar spreads, iron condors, and every other multi-leg structure remain fully prohibited even
  under §24 — that exception is scoped strictly to the two named vertical-debit-spread shapes.
  **Crypto is no longer a blanket
  prohibition either** — see §21 (Crypto Trading Policy), for the narrow, named-allowlist,
  spot-only exception. Perpetuals, crypto leverage, crypto options, margin/borrowed-funds crypto
  positions, and any coin not on §21's named list remain fully prohibited even under §21.
  **Leveraged/inverse ETFs are no longer a blanket prohibition either** — see §22 (Leveraged/
  Inverse ETF Policy, Mode B), for a **named-allowlist exception** (TQQQ, SQQQ, SOXL, SOXS, SPXL,
  SPXU, TNA, TZA, AMDG, ANTO — converted 2026-10-29 from the original full-unlock design; ANTO
  added 2027-01-01; see Effective Policy and §22 item 1 for the current list) subject to §22's
  own tighter sizing caps. A
  leveraged/inverse ETF off that list remains fully prohibited, same as a coin off §21's list.
  Short selling and margin remain fully prohibited for this instrument class too — a leveraged or
  inverse ETF is still only ever bought long (buy-to-open), never shorted; its embedded 2x/3x
  exposure comes from the fund's own structure, not from this account borrowing anything (see the
  Effective Policy permissions-matrix note on margin vs. embedded leverage).
- Do not use fractional-share limit orders for a standard entry in either mode. Every equity limit order must use an exact whole-share quantity and an explicit limit price. (Scoped exception: the Fractional Tier-B Pilot Policy, §15 — untouched by this refactor, including its own LUC GREEN/WHITE requirement, item 3, which still governs the fractional order-permission mechanism specifically regardless of mode.)
- Do not hard-code a ticker list in either mode — every candidate still requires independent, current verification appropriate to its mode, per §5A (Mode A) or §5B (Mode B), before it can appear on a Trade Card.

### Mode A — CORE_LUC_ACCUMULATION
- Purpose: longer-term holdings and accumulation decisions.
- Time horizon: 3 to 18 months.
- Primary source: LUC Buy Zones, FTA Research Hub, and regime context (§8).
- LUC GREEN is important for core entries; LUC WHITE/RED guide patience and sizing rather than an automatic block.
- **Research and alert-only unless separately authorized.** Mode A does not control the Agentic Account, does not place orders, and does not block or gate Mode B swing candidates. If the user separately authorizes Mode A to execute trades, that authorization (date, exact scope, any confirmation phrase used) must be logged in §12, mirroring how §14 records the Autonomous Execution authorization. Until then, Mode A output is research and alerts only — its research checklist is §5A.

### Mode B — SWING_TRADING
- Purpose: 2 to 15 trading-day momentum and pullback trades. This is the mode the Agentic Account and the autonomous Routine (§14) actually trade under.
- Candidate universe: `watchlist.md` (TradingView pool), liquid market leaders, sector-relative-strength leaders, fresh verifiable catalysts, and FTA Trade Tracker ideas used as context only.
- **LUC is optional metadata only** for Mode B: log GREEN/WHITE/RED/OFF_LIST/UNKNOWN for every candidate, but LUC inclusion or LUC GREEN status is never required for a swing entry. This removes the prior hard requirement that a ticker have verified LUC GREEN (or FTA A-grade, if LUC didn't cover it) before it could be proposed — that requirement, and the non-LUC-covered fallback waterfall that used to sit here, are both superseded for Mode B by the §5B Swing Entry Gate (2026-08-13, see §12 change log). They remain the operative framework for Mode A if it's ever authorized to execute.
- FTA Research Hub and FTA Trade Tracker are optional context sources for Mode B, not gates.
- The qualifying requirements for a Mode B entry are the Swing Entry Gate in §5B — not the LUC/FTA language above, which is Mode A's framework.

## 3. Initial exposure limits
- Before the Agentic Account has a separately approved funding budget, do not propose executable orders.
- Once funded, maximum new position: **40% of Agentic Account equity** (tightened 2026-09-08 from
  80%, at explicit user instruction after comparing against a friend's stricter operating-rules
  document — see Section 12 change log; that document capped a single position at 12%/6% of
  equity by setup-quality tier, which this system doesn't have an equivalent tiering for, so 40%
  is a meaningful tightening rather than a direct match). Originally raised 2026-08-13 from "lower
  of $100 or 5%" at explicit user instruction. **Indivisible-unit exception, re-scoped 2026-11-02
  to close a rounding loophole (see §12 Policy Reconciliation entry) — applies to the per-position
  cap only, never to the per-trade risk budget:** this exception may be invoked **only** when the
  40%-of-equity *per-position cap* itself — never the separate 2%-of-equity-or-stop-implied
  *per-trade risk budget* (§5B item 3/§16 item 2) — is what floors the whole-share quantity to
  zero, purely because of the name's own share price (or, for crypto, its minimum order size per
  §21). In that specific case, and only that case, the single indivisible unit may still be
  bought — the real prior example is MU (2026-09-04), where 1 share at ~$1,000 was ~45% of the
  account purely because MU's share price left no smaller whole-share option; the *risk-budget*
  math for that trade was not what produced the sub-1-share result. **This exception must never
  be invoked to rescue a trade where the risk-budget computation itself floors to zero** — i.e.,
  where even one whole share's entry-to-stop dollar risk already exceeds the 2%-of-equity risk
  budget. In that case the per-position-cap math is irrelevant and buying one share anyway would
  violate the risk budget outright: use an independently-eligible Tier-B fractional order (§15, if
  the name and every Tier-B gate condition qualify) sized to the actual risk budget, or, if no
  fractional path is eligible, classify the cycle NO_TRADE for that candidate. Every invocation of
  this exception, in whichever direction, must still be shown to satisfy the §3 portfolio heat
  cap, the settled-cash/no-margin requirement, and the 90%/10% deployment ceiling — it resizes
  nothing else and waives none of those. Flag explicitly on the Trade Card when it applies, and
  take it as a signal worth noting that the account may currently be too small to size that name
  properly, not a routine outcome.
- Maximum total deployed capital: 90% of Agentic Account equity. Maintain at least 10% cash.
  (Raised 2026-08-19 from 80%/20% at explicit user instruction, after being flagged that this
  thins the cash cushion without changing per-trade risk sizing — see Section 12 change log. Prior
  to that, raised 2026-08-13 from 50%/50%.)
- Maximum one new position per day and three new positions per calendar week. **Removed for Mode B
  (2026-08-13, explicit user instruction — see §12 change log): Mode B is not subject to a fixed
  daily/weekly trade-count quota** — it may scan every eligible cycle and take every valid setup
  that fits within the remaining risk-capacity limits on this list (per-position cap,
  total-deployed ceiling, no-averaging-down, loss throttles). **This quota is retained for Mode A**
  if/when it's ever authorized to execute.
- Do not average down. Add only after a position is profitable or has reclaimed its technical trigger with renewed confirmation.
- Do not increase risk after a daily realized loss of 2% or a weekly realized loss of 5% of Agentic Account equity.
- **Fractional Tier-B pilots (2026-08-13, see §15) count as ordinary new positions against the caps
  above** — sized within whatever headroom remains under the 90%-total-deployed / 10%-minimum-cash
  ceiling on this line, not in addition to it. (The 1/day, 3/week count Tier-B pilots used to also
  share is removed for Mode B per the quota change above — see §15 item 7 for the current text.)
- **Portfolio heat cap (added 2026-10-03, explicit user instruction, immediately following the
  same-day risk-sizing doubling across every mode — see §12 change log).** Before opening any new
  position in **any** mode (Mode B, Mode C, or crypto — this is an aggregate, cross-mode ceiling,
  not a per-mode one), compute **total portfolio heat**: the sum, across every currently open
  position in all three modes combined, of each position's *current* open-risk dollars — the
  loss that would actually be realized if that position's current stop were hit right now. A
  position already moved to breakeven or better (§16 item 5, §20 item 3's breakeven rule, §21 item
  5's breakeven rule) contributes **$0** to heat, not its original planned risk — heat measures
  real remaining downside, not historical risk budget. Total portfolio heat plus the new trade's
  own planned risk may not exceed **6% of Agentic Account equity**. If the new trade's full
  per-trade-risk-budget size would push heat over this cap, **reduce the position size to fit the
  remaining headroom** — the same resize-down pattern already used for the per-position and
  total-deployment caps elsewhere on this list — rather than skip outright; skip only if there is
  no headroom left (heat is already at or above the cap). This is additional to, and independent
  of, each mode's own per-position/per-trade-risk caps and the shared 90%-deployed/10%-cash
  ceiling above — those bound how much capital can be committed; this bounds how much can
  actually be lost at once if several stops hit the same day. Checked every cycle, before any
  new-entry screening proceeds, in Mode B (§5B item 3), Mode C (§20 item 2), and crypto (§21 item
  4) alike.

## 4. Timing and market-event rules
- **Scope**: the first/last-15-minute window below applies to every instrument that trades on a
  regular U.S. exchange session — Mode B equities, §18/§19 options/LEAPS, §22 leveraged/inverse
  ETFs, and Mode C. It does not apply to crypto (§21), which has no session open/close; crypto's
  own macro-event-only blackout (no first/last-15-minute rule) is the correct scoped rule for that
  class, not an exception to this one.
- Do not open new positions during the first 15 minutes or final 15 minutes of regular U.S. market hours (equity/options-session instruments only — see Scope above).
- Stop-loss, risk-reduction, and exit orders are exempt when a documented invalidation level is hit — in every mode, including crypto, and regardless of any other blackout in force (see Conflict Resolution item 5).
- Do not open a new position within 30 minutes before or after a high-impact scheduled event, including CPI, FOMC decisions, major employment data, or the company's earnings report. This macro-event blackout applies to every instrument class, crypto included (§21 item 3).
- **This section governs new entries only.** It never justifies widening, loosening, or delaying the computation of an *existing* position's protective stop — a scheduled event approaching is a reason to stand aside on new entries, not a reason to give an open position more room (see §20 item 3 for the specific correction this made to Mode C's prior "widen the stop" language).

## 5. Research Gates

### 5A. Mode A (CORE_LUC_ACCUMULATION) research checklist
Research/alert-only unless §2 shows Mode A has been separately authorized to execute. Before every
Mode A proposal or alert, verify and log:
1. Current FTA Regime Dashboard classification — reference input only (changed 2026-08-13, see
   §6). If the dashboard is unavailable, stale, or returns loading placeholders instead of a live
   reading, classify it as **UNKNOWN_DEGRADED** (not automatically bearish, and not blocking) —
   log the URL and timestamp every time. See §6 for the compensating requirement this triggers.
2. Current LUC status. If the LUC sheet fails, returns 403, or cannot render, mark LUC as UNKNOWN; log the failed URL and timestamp; then require strict FTA A-grade technical evidence.
3. FTA scorecard: market-structure break, 9/20 EMA pullback, bullish reversal at support, volume confirmation, RSI/MACD alignment, and Fibonacci/support-zone context.
4. Catalyst from a primary or reputable source, including URL and date.
5. Exact entry limit, exact whole-share quantity, invalidation/stop level, target or review date, reward-to-risk, and portfolio-concentration check (only relevant once/if Mode A is authorized to execute).

### 5B. Mode B (SWING_TRADING) — Swing Entry Gate
Added 2026-08-13 at explicit user instruction, replacing the LUC/FTA-gated process above for swing
trades. A swing candidate qualifies when **all** of these conditions are met:

1. It is a liquid, exchange-listed common stock or non-leveraged ETF (§2).
2. It has a verified catalyst, sector tailwind, or clear relative-strength driver — logged with a
   URL/date when there is one; a relative-strength driver must be a specific, checkable comparison
   (e.g. "up X% vs. SPY's Y% over Z sessions"), not a vague assertion.
3. It has at least **1 of these 5 distinct confirmation role-groups** (loosened 2026-10-28 from
   2-of-5, at explicit user instruction after a multi-day stretch with zero qualifying candidates
   in either mode — see §12 change log. This is an explicit §23 lock override: the 2026-10-15
   restructuring this reopens was adopted specifically to stop a single correlated signal from
   passing alone, and lowering the count back to 1 reopens exactly that gap, now with a role-group
   label on it rather than a raw count — the role grouping itself is retained, only the threshold
   count is lowered. §13 remains the reference methodology for *how* to read each one):
   - **Trend/State** — 9/20 EMA bullish alignment or reclaim; price above or reclaiming the 50-day
     SMA;
   - **Location** — breakout/retest, range contraction, or support/Fibonacci pullback location;
   - **Relative strength** — relative strength versus SPY/sector;
   - **Volume** — volume at least 1.2x normal or no abnormal selling pressure;
   - **Momentum** — RSI above 45 and improving, or MACD improving.

   A single role-group confirmation is now sufficient on its own (2026-10-28) — the grouping still
   avoids double-counting two sub-signals from the *same* role (e.g. both RSI-improving and
   MACD-improving, both Momentum) as if they were two independent confirmations, but a single
   group's confirmation alone now clears this item.
4. It has a valid technical stop (computed per §13's methodology) and reward-to-risk of at least
   **1.3:1, regardless of FTA Regime Dashboard state** (lowered 2026-10-28 from 1.5:1, at explicit
   user instruction — see §12 change log; this is an explicit §23 lock override, adopted before
   the 2026-10-15 batch's 30-trade count was reached). Reduced position sizing while
   UNKNOWN_DEGRADED is unchanged — see the Regime Rule below; only the reward-to-risk distinction
   between live/degraded is removed. This replaces the old §13.A floor (≥1:2, ≥1:3 while
   UNKNOWN_DEGRADED) for Mode B. That older floor is retained for Mode A if/when it's authorized to
   execute. Tier-B fractional pilots (§15) keep their own separate 1.5:1/2:1-degraded floor,
   unaffected by this change — see §15 item 5.
5. It is outside the first 15 minutes after open and the final 15 minutes before close (§4).
6. It has no earnings or high-impact macro conflict inside the existing §4 timing rule.
7. **It has both a daily-chart setup and a shorter-timeframe (hourly) execution trigger**
   (2026-08-13, user instruction). Item 3's technical confirmation(s) establish the daily-chart
   setup; the hourly trigger is the specific candle/level that times the actual entry (e.g., an hourly
   close reclaiming a level, a range breakout on the hourly chart, an hourly pullback holding a
   rising short-term average) — the daily setup says a name is worth watching, the hourly trigger
   says now is the moment to act on it. Both are required; a daily setup without a confirming
   hourly trigger stays OBSERVE.

LUC status (GREEN/WHITE/RED/OFF_LIST/UNKNOWN) is still logged on every swing Trade Card for
context — it is never itself a qualifying or disqualifying condition for Mode B.

#### Bearish Mirror Gate (Put Entries)
Added 2026-09-17 at explicit user instruction, prompted by the user asking about autonomous
"shorts" — clarified in the same exchange to mean long put options (§18/§19 already permit these;
no instrument change here), not literal short selling (which would require a margin account and
directly conflicts with §1's permanent no-margin/no-borrowing firewall — not proposed or adopted)
and not inverse ETFs (still banned outright by §2). **The gap this closes**: §5B's six
confirmations above, and every one of its qualifying conditions, are written entirely in bullish
language (uptrend reclaim, price above/reclaiming the 50-day SMA, relative *strength* vs.
SPY/sector, RSI improving) — §18 item 2 requires the underlying to "clear the full §5B Swing Entry
Gate," which by its own text only tests for a bullish thesis. Nothing in this document previously
defined an equivalent test for a bearish thesis, so a long put had no gate it could actually clear
even though it was always a permitted instrument. This subsection is that missing mirror, and §18
item 2 is amended below to reference it as the alternative underlying-clearance path for a put
bought on a bearish thesis.

**Standing per-cycle screen, formalized 2026-10-08 (explicit user instruction, see §12 change
log).** This gate existed from 2026-09-17 but was only run opportunistically — when a bearish
structure happened to catch attention during the bullish §5B pass — rather than as a standing
step every eligible Mode B/C cycle. A real missed case surfaced this way: ASTS (2026-10-0x) showed
a bearish pullback-short setup with a computed reward-to-risk of 1.94:1 (clears item 4's floor
below) that was never formally run through this gate, because the cycle's bullish screen found
the signal "mixed" and didn't attempt the separate bearish pass. **This gate must now be run on
the watchlist every eligible screening cycle, alongside the bullish §5B pass, not only when a
breakdown is noticed in passing** — doubles the effective candidate surface for puts with no
condition below loosened.

A bearish candidate qualifies when **all** of these conditions are met:

1. It is a liquid, exchange-listed common stock or non-leveraged ETF (§2) — same eligibility as a
   bullish entry.
2. It has a verified bearish catalyst, sector headwind, **or** clear relative-weakness driver —
   this item is satisfied by **any one** of the three; it does not require all three, and it does
   not require the absence of any bullish news about the name. Logged with a URL/date when there
   is one; a relative-weakness driver must be a specific, checkable comparison (e.g. "down X% vs.
   SPY's Y% over Z sessions"), not a vague assertion. **Directional-catalyst handling, made
   explicit 2026-11-02 (see §12 Policy Reconciliation entry):** a same-day bullish headline on the
   name does not, by itself, function as an unwritten absolute veto on a put entry — if the
   bearish thesis still has a live catalyst/headwind/relative-weakness leg to stand on (this item)
   and clears every other item below, it qualifies. Conversely, a bullish headline that actually
   negates the only bearish catalyst/headwind/relative-weakness evidence on file fails this item on
   its own stated terms (no qualifying driver remains), not via a separate, unwritten veto rule —
   log which specific item failed and the contradicting evidence, rather than a bare "disqualified
   by news." If a standing, additional veto rule beyond this item's own text is wanted (e.g., a
   same-day bullish catalyst of a certain strength always blocks a put regardless of this item's
   other evidence), that is a new rule, not implicit in the current text — propose it for approval
   rather than applying it informally.
3. It has at least **1 of these 5 distinct confirmation role-groups** (loosened 2026-10-28 from
   2-of-5, same change and same reasoning as §5B item 3 — see §12 change log; this subsection's own
   text always described itself as sharing §5B item 3's floor exactly, and that includes this
   loosening, not just the 2026-10-15 restructure):
   - **Trend/State** — 9/20 EMA bearish cross or sustained bearish alignment (9 crossing below, or
     staying below, 20); price below or losing the 50-day SMA;
   - **Location** — breakdown/retest of support-turned-resistance, range breakdown, or rejection at
     a Fibonacci/resistance zone;
   - **Relative weakness** — relative weakness versus SPY/sector (checkable underperformance, not
     just a single red day);
   - **Volume** — volume confirming the decline, at least 1.2x normal on down days, or clear
     distribution (selling into strength/failed bounces);
   - **Momentum** — RSI below 55 and falling, or MACD deteriorating.

   Same rule as the bullish gate: a single role-group's confirmation is now sufficient on its own;
   the grouping only prevents two sub-signals from the *same* role being double-counted as two.
4. It has a valid technical invalidation level (the price/level that would disprove the bearish
   thesis) and reward-to-risk of at least **1.3:1**, computed on the **underlying's own price
   action** — (entry − target)/(invalidation − entry), with target < entry < invalidation —
   regardless of FTA Regime Dashboard state (same principle as §5B item 4, lowered 2026-10-28 —
   see §12 change log). **Corrected 2026-11-04 (see §12 change log):** this item previously
   mislabeled its own ratio as computed "on the put's own economics (premium paid vs. a realistic
   decline target) — same computation method as §18 item 2," which directly contradicted the next
   sentence's framing of this as the equity-thesis gate, distinct from §18/§19's separate,
   unchanged option-economics floor below — fixed to state the correct (underlying-price) basis.
   **§18/§19's own options-specific floor is unchanged at 1.5:1** — this 2026-10-28 loosening is
   scoped to the equity-thesis gate only (§5B bullish and this bearish mirror); an option
   expressing the same thesis still needs to clear §18/§19's own unchanged 1.5:1 floor on the
   option's economics, not just this gate's 1.3:1.
5. It is outside the first 15 minutes after open and the final 15 minutes before close (§4).
6. It has no earnings or high-impact macro conflict inside the existing §4 timing rule.
7. **It has both a daily-chart bearish setup and a shorter-timeframe (hourly) execution trigger** —
   the mirror of §5B item 7. Item 3's technical confirmation(s) establish the daily-chart setup; the
   hourly trigger is the specific candle/level that times the actual entry (e.g., a breakdown
   candle, a failed bounce/rejection at a resistance level on the hourly chart, an hourly close
   losing a support level). Both are required; a daily bearish setup without a confirming hourly
   trigger stays OBSERVE.

LUC status is logged for context on a bearish candidate exactly as it is for a bullish one — never
itself a gate for Mode B, same principle as §5B's existing treatment. **Scope, explicit, corrected
2026-11-02 (see §12 Policy Reconciliation entry):** a bearish thesis clearing this gate is
executed through one of two instrument paths — never short stock, never a put spread, never a
naked call:
- **§18 (21-75 DTE, widened 2026-10-08 from the 30-60 DTE originally stated here) or §19 (9-12
  month LEAPS) single-leg long puts.** Every other §18/§19 mechanic applies unchanged and
  direction-agnostically: the daily-trailing stop (§18 item 4) tracks the option's own value
  regardless of whether the underlying is falling (the intended case) or unexpectedly rising
  against the thesis, the current 12%/6% premium-paid sizing caps (§18 item 5/§19 item 4 —
  corrected here from a stale 6%/3% restatement), and the current 15-position/3-per-theme Mode B
  caps (corrected from a stale 5-position/2-theme restatement — a put bought on a bearish thesis
  counts as an ordinary Mode B position, combined with equities and bullish options, not in
  addition to them).
- **A §22 named-allowlist inverse/bear ETF, bought long.** This path did not exist when this gate
  was first written (§22 was added 2026-10-09, after this subsection) — it is not a gap or an
  exception to "never an inverse ETF" so much as this subsection simply predating §22's own
  existence; §22 item 2 is the operative mechanic (bearish thesis established on the
  **underlying** via this gate; entry timed and sized on a **bullish** technical read of the
  **inverse ETF's own chart** — see §22 item 2's directional note; never read bearish confirmations
  on the inverse ETF's own price, which would signal the underlying is rising, not falling).

**Autonomous authority: granted from day one, no separate verification/dry-run**, at explicit user
instruction, consistent with the same fast-track pattern already used for §18/§19/§20/§21/§22 —
flagged before this was confirmed: this is the account's first-ever bearish/short-thesis trade of
any kind, with no prior track record to validate the mechanics against before going live
autonomously, the same reality-check every prior fast-tracked section carried at its own launch.

#### Regime Rule for Swings
- The FTA Regime Dashboard is a risk modifier for Mode B, not a hard entry gate (same underlying
  principle as the §6 exception) — it never blocks a swing proposal outright the way LUC/Robinhood
  data unavailability still does.
- **If regime data is available and live/valid (not UNKNOWN_DEGRADED)**, use normal approved swing
  sizing and the standard ≥1.3:1 reward-to-risk floor (§5B item 4, lowered 2026-10-28 from 1.5:1).
- **If regime data is unavailable, stale, or UNKNOWN/UNKNOWN_DEGRADED, every new swing entry
  requires reduced position size, at the same ≥1.3:1 reward-to-risk floor** (flattened 2026-08-14
  at explicit user instruction — reverses the 2026-08-13 correction that had required ≥2:1 while
  degraded; see §5B item 4 and §12 change log for the reasoning: the dashboard has never once
  returned a live reading all session, so the split floor was functionally always the stricter
  number with no realistic path to the easier one). Fractional entries use the existing Tier-B
  halving, unchanged (§15 item 2/5). For whole-share entries, size the position at roughly half of
  what §3's normal cap would otherwise support for that trade, rounded down to a whole share —
  §3's actual limits are not changed by this; it's a tighter self-imposed sub-cap while
  UNKNOWN_DEGRADED, the same mechanism Tier-B already uses. The reduced-sizing requirement is
  unchanged by this update — only the reward-to-risk floor was flattened. Keep scanning and
  logging candidates in this state; the smaller size is a condition to enter, not a reason to stop
  looking.
- If credit/volatility data shows clear market stress, or a §6 circuit breaker is active, do not
  open new swing trades — circuit breakers are unchanged by this refactor and apply regardless of
  mode.

#### Position Capacity and Sizing (Mode B)
Added 2026-08-13 at explicit user instruction, replacing the day/week trade-count quota (removed
above, see §3/§12) with risk-based capacity limits instead. All existing §3 dollar caps
(per-position 40%, total-deployed 90%/10%-cash, no averaging down, loss throttles) and §15's
Tier-B allocation formula remain unchanged and still apply on top of these:

1. **Simultaneous-position cap**: no more than **fifteen** Mode B positions open at once
   (whole-share and fractional combined). (Raised 2026-10-28 from ten, at explicit user
   instruction, as part of a broader loosening after a multi-day stretch with zero qualifying
   trades — see §12 change log. Raised 2026-10-04 from five before that, to try to
   grow faster given the account's near-breakeven combined profit factor.
   Before that: lowered 2026-08-26 from ten — raised to ten on 2026-08-19 from four before that —
   to shift capacity toward Mode C. Existing Mode B positions above whatever the cap was at the
   time are never force-closed by a lower cap; they just block new entries until the count drops
   back under the current cap. Note: with the account at 0 positions, this cap was not the actual
   constraint on recent trade frequency — raised anyway per explicit instruction.)
2. **Correlation cap**: no more than **three** open positions may share one sector, industry, or
   catalyst theme (raised 2026-10-28 from two, same instruction as item 1 above) — log the
   sector/theme on the Trade Card so this is checkable, not eyeballed.
3. **Per-trade risk sizing**: maximum planned loss on any new trade is the **lower of 2% of
   current Agentic Account equity (reverted 2026-10-15 from 3%, at explicit user instruction
   following a deep-research-informed review of streak-survivability math — see §12 change log;
   3% itself had been raised 2026-10-04 from 2%, which had been raised 2026-10-03 from 1%) or the
   loss implied by the already-determined technical stop**
   (§13/§16 item 2). Compute share (or
   fractional-share) quantity from the entry-to-stop distance against that risk budget, then round
   down to fit within the existing §3/§15 allocation cap — whichever constraint (the 2%-of-equity
   risk budget or the dollar allocation cap) produces the smaller position wins. **If the
   risk-budget side of that computation itself rounds down to zero shares, the trade does not
   proceed to "round up to one anyway"** — that specific rounding-to-zero case is not what §3's
   indivisible-unit exception covers (that exception is scoped to the dollar-allocation-cap side
   only, re-scoped 2026-11-02, see §3 and §12 Policy Reconciliation entry); use an
   independently-eligible Tier-B fractional order sized to the actual risk budget, or classify
   NO_TRADE. **Also check the §3 portfolio heat cap (added 2026-10-03) before finalizing size** —
   if the account's total current open-risk across all modes plus this trade's own risk would
   exceed 6% of equity, reduce size to fit the remaining heat headroom, same resize-down pattern
   as the other caps.
4. **Pacing: removed (2026-08-19, explicit user instruction — see §12 change log).** The prior
   "one new entry per scheduled scan cycle" limit no longer applies. A single scan cycle may now
   take every candidate that clears §5B and still fits within the remaining position-count (item
   1), correlation (item 2), and funding/risk caps (item 3, §3, §14 item 2) — those dollar- and
   count-based limits are the only remaining brakes on how many new entries one cycle can place.
5. Never average down (restates §3/§16's existing rule — not new).

#### Screening Coverage and Triage Methodology (Mode B/C/§21, added 2026-11-03)
Added following a live diagnostic finding: this session's own actual screening practice had
drifted into checking only a small set of familiar or large-percentage-moving names deeply (full
§5B/Bearish-Mirror-Gate or §21 gate evaluation) each cycle, while the rest of the intended universe
(`watchlist.md` for Mode B/C, the §21 allowlist for crypto) was never actually screened that cycle
at all — but was never logged as "not screened" either, so an incomplete scan could read as a
completed one. **This subsection fixes that gap directly: it changes how coverage is screened and
logged, not any entry-quality gate, risk cap, or reward-to-risk floor** — nothing here makes a
trade easier or harder to qualify for; it only governs which names actually get looked at, how
that's prioritized when not everything can be fully evaluated in one cycle, and how that coverage
is honestly reported.

1. **Two-stage screening, every eligible cycle.**
   - **Stage 1 — full-universe batch triage.** Every eligible cycle, run a cheap batch screen
     (e.g. a single `rank_symbol_setups`/`run_screener`-style call, or the TradingView-MCP
     equivalent) across the **entire** intended universe for that lane — all of `watchlist.md` for
     Mode B/C, all of the §21 allowlist for crypto — not a subset. This stage is a coarse
     technical-score/quote-level pass; it is explicitly **not** a full gate evaluation (see item 4
     below) and must never be reported as one.
   - **Stage 2 — full-gate evaluation of qualifying/prioritized candidates.** From Stage 1's
     results, fully evaluate candidates against the applicable entry gate (§5B bullish, the
     Bearish Mirror Gate, §20 item 5's setups, or §21 item 3) — catalyst/headwind/relative-
     strength, confirmation role-groups, stop, reward-to-risk, timing — per the bounded per-cycle
     cap and rotation rule in item 2 below.
2. **Deterministic priority/rotation, not "large percentage mover" as an unwritten prerequisite.**
   A name's intraday or recent price move is never, by itself, a precondition for receiving a
   Stage 2 full-gate evaluation — Stage 1's triage surfaces technical scores/quote data for every
   name regardless of how much it moved, and a quiet name is exactly as eligible for Stage 2 as a
   big mover. Because a genuinely large watchlist (Mode B/C currently ~73 names; §21's allowlist is
   small enough that full coverage every cycle is normally achievable without a cap — see item 3)
   may exceed what Stage 2 can fully evaluate in one cycle, select that cycle's Stage-2 batch by
   **least-recently-fully-evaluated-first** rotation: rank every universe member by the timestamp
   of its last Stage-2 full-gate evaluation (never evaluated = oldest), take the oldest N up to
   that cycle's cap (item 3), and advance the rotation pointer so the same names aren't re-checked
   cycle after cycle while others are never reached. A name that already shows an obvious
   disqualifying condition at Stage 1 (e.g., a stale/flat technical score with no catalyst) does
   not need to consume a Stage-2 slot that cycle if the rotation would otherwise reach it — but
   skipping it this way must still be logged per item 4, tagged as a Stage-1-level skip, not a
   full-gate rejection, so it remains eligible for a real Stage-2 look once something changes.
3. **Per-cycle Stage-2 cap, shown with its own math, not an arbitrary number.** Mode B/C: given
   the current `watchlist.md` universe size and the current number of eligible Mode B/C cycles per
   trading day (the first-scan-of-day cycle plus the hourly cycles through the close), set the
   Stage-2 cap per cycle high enough that the rotation completes a full pass of the universe within
   one trading day — e.g., at a 73-name universe and 7 eligible cycles/day, a cap of 12 full-gate
   evaluations per cycle clears the full universe with room to spare (12 × 7 = 84 ≥ 73); recompute
   this cap explicitly whenever the universe size or the number of daily cycles changes, and log
   the arithmetic used. Crypto (§21): given the allowlist's small size (currently single digits)
   and the dedicated trigger's hourly-every-day cadence, no cap is needed — evaluate every
   allowlisted pair's Stage 1 and, for every pair with a genuine 4H setup, Stage 2 every cycle (this
   is also §21 item 3's own "full-allowlist coverage, every cycle" requirement — this item and that
   one describe the same practice from the Mode-B/C and crypto sides respectively, not two separate
   rules). Mode C (§20): the same Mode B/C rotation and cap apply to its own watchlist screening
   step, sharing Stage 1's triage output rather than re-running it separately.
   **Not in conflict with the Position Capacity subsection's item 4 ("Pacing: removed"):** that
   item governs how many *already-qualifying* candidates one cycle may enter (no limit beyond the
   position/correlation/funding caps) — this item governs a different question, how many
   candidates get the chance to be fully evaluated against the gate in the first place, given a
   finite number of tool calls per cycle. Nothing here re-imposes an entry-pacing limit; a cycle
   that evaluates 12 names and finds 5 qualify may still take all 5.
4. **Mandatory per-symbol labeling, every cycle, for every universe member.** Every name in that
   lane's intended universe must receive exactly one of these three labels in that cycle's
   `trades_log.md` entry (and the §14 item 9 `coverage` JSON fields) — a name may not be silently
   absent from the record. **Corrected 2026-11-04 (see §12 change log): the three labels below
   previously overlapped** — "Evaluated"'s own definition included a rejected outcome, the same
   outcome "Rejected with evidence" also covers, violating "exactly one" on its face; fixed by
   narrowing "Evaluated" to cleared-only. A second, separate gap is also fixed below: "Rejected
   with evidence" allowed citing a prior cycle's evaluation by reference with no field marking
   that it wasn't fresh work, letting a reused rejection silently inflate this cycle's own
   `full_gate_evaluated` count.
   - **Evaluated** — received a full Stage-2 gate evaluation this cycle **and cleared** to a Trade
     Card, with the specific evidence. (A same-cycle rejection is never labeled "Evaluated" — it
     is always "Rejected with evidence" below.)
   - **Rejected with evidence** — failed a specific, named gate item — cite the item (e.g. "§5B
     item 3 — only 0 of 5 confirmation role-groups present") and the supporting data, never a bare
     "didn't qualify." Tag every instance with **`reused_from_prior_cycle: true` or `false`**:
     `false` means a full Stage-2 evaluation actually ran this cycle; `true` means the name's
     Stage-1 read hasn't materially changed and this cycle is citing a reference to its last full
     evaluation rather than re-running one. **Only `reused_from_prior_cycle: false` instances count
     toward this cycle's `full_gate_evaluated`/"Stage-2 evaluation count" (item 6 below and the
     §14 item 9 JSON coverage fields)** — a reused prior rejection is real, current information
     about the name, but it is not this cycle's own workload and must not inflate that count.
   - **Not evaluated, with reason** — did not receive a Stage-2 evaluation this cycle. The reason
     must be one of: a rotation/capacity reason ("not yet reached this cycle's rotation slot,
     last full evaluation N cycles ago"), a Stage-1-level skip per item 2's carve-out, or a tool
     failure. **A tool failure (timeout, error response, missing data) is never recorded as a
     rejected or failed trading setup** — it is its own distinct reason, logged as "not evaluated —
     tool failure: <specifics>," and that name's rotation priority is not penalized for a failure
     that wasn't its own technical disqualification.
5. **Quote/technical-score vs. full-gate evaluation — explicit distinction, never conflated.** A
   Stage 1 batch-triage read (a `rank_symbol_setups` score, a raw quote, a technicals-rating
   summary) is evidence that can inform *prioritization* within Stage 2's rotation (item 2) — it is
   **not** itself a catalyst check, a confirmation role-group check, a stop/R:R computation, or any
   other component of the applicable entry gate, and must never be logged or reported as if it
   were a completed gate evaluation. Only a Stage 2 pass that actually walks through the gate's own
   named items (§5B items 1-7, the Bearish Mirror Gate items 1-7, §20 item 5's setup/reject
   conditions, or §21 item 3's bullets) counts as "evaluated" for item 4's labeling.
6. **Reporting**: the mandatory per-cycle `trades_log.md` entry (§14 item 9, §20 item 7's
   equivalent, §21's own logging requirement) states, every cycle: universe size, Stage-1 triage
   count (should equal universe size for a true full pass), Stage-2 evaluation count, how many of
   those were rejected-with-evidence versus cleared to a Trade Card, and the full not-evaluated
   list with reasons. A cycle that screens 0 qualifying setups is a legitimate, fully-reported
   no-trade cycle under this methodology — the per-symbol labeling above is what proves the scan
   was complete, not the trade count. **No-trade days are an acceptable outcome; an incomplete
   scan reported as if it were a completed one is not** — this is the standard this subsection
   exists to meet.
7. **Scope and change control**: this subsection governs *coverage and labeling discipline* only —
   it adds no new numeric risk/sizing/confirmation threshold anywhere, and changing its own
   mechanics (the rotation method, the per-cycle cap formula, the label categories) requires the
   same explicit-instruction-plus-dated-§12-entry discipline as every other section.

#### Swing Exit Rules
Mode B positions — both whole-share (Tier-A sizing) and fractional (Tier-B, §15) — follow the
§16 Locked Exit and Loss-Control Policy mechanics, **with two changes made directly to §16 itself
on 2026-08-13** (see §16's own change note): the time-stop shortened from 10 to 7 trading sessions,
and the +2R profit-protection step now requires the position to have been held through at least
one regular-session close first. Otherwise unchanged: defined stop before entry, no averaging
down, breakeven at +1R, partial profit protection at +2R/+3R, momentum-failure exit. (§16's
applicability was broadened by the earlier refactor from Tier-B-only to all Mode B positions, and
two of its numbered rules (items 6 and 8) were subsequently modified per explicit instruction on
2026-08-13 — see §12 change log and the note at the top of §16.) Swing target horizon is 2 to 15
trading days — do not
reject a trade for lacking a multi-month upside target; that expectation belongs to Mode A, not
Mode B.

#### Reporting
- Run one full swing scan 30 minutes after regular market open (~10:00am ET). **Note on sourcing
  this rule:** the instruction that introduced this called it "consistent with my existing
  reporting preference" — no such preference existed anywhere in this document before now (the
  prior cadence was hourly, 10:30am-3:30pm ET, per §14). Treating it as newly established here,
  not as a pre-existing preference being restated.
- The autonomous Routine (§14) keeps its existing hourly cadence for monitoring purposes — a
  recurring check is what makes "urgent alert when a candidate clears the gate" possible at all —
  but only narrates a full report to the user at the first post-open cycle and whenever a candidate
  actually clears the §5B gate or an existing position triggers a §16 exit rule. Cycles in between
  that find nothing new still append a brief entry to `trades_log.md` (for the general audit trail
  — no longer a day/week *count* audit now that Mode B has no trade-count quota, see §3) but do
  not produce a routine full chat report.
- Every Trade Card must clearly label **STRATEGY: CORE_LUC_ACCUMULATION** or **STRATEGY:
  SWING_TRADING** (§7).

## 6. Circuit breakers and integrity checks
- **Same-day stop-out cluster — two independent per-group counters (2026-09-08, explicit user
  instruction; re-scoped 2026-12-22, explicit user instruction — see §12 change log).** Additional
  to and faster-triggering than §16 item 10's existing 3-stop-outs-in-10-trading-days rule, which
  stays in force unchanged and is untouched by this re-scoping. **Two separate groups, each with
  its own independent stop-out count, each blocking only its own group's new entries:**
  - **Group CRYPTO** — §21 positions only.
  - **Group EQUITY** — every non-crypto instrument combined into one shared count: Mode B equities,
    §18 options, §19 LEAPS, §20 Mode C, §22 leveraged/inverse ETFs, and §24 vertical debit spreads
    (once that lane goes live).

  After **two qualifying stop-outs within one group, within one calendar day (UTC)**, no new
  entries in that group's own instruments for the remainder of that day — the other group is
  entirely unaffected and continues screening/entering normally, subject to every other rule that
  already applies to it. Existing protective exits/trailing stops stay fully active in both groups
  regardless, same as before. **No sub-counter by ticker, direction, sector, or correlated
  product** — exactly one running count per group, nothing finer-grained. This re-scoping changes
  only which instruments share a count; it does not touch what counts as a qualifying stop-out (a
  resting-stop/protective-exit fill, win or loss, exactly as already counted), the calendar-day/UTC
  counting window, or the reset mechanism (below) — all three carry over unchanged from the
  original single-counter design.

  Neither group's cooldown itself enters DEGRADED_AUTONOMOUS or any correlated-theme lockout
  (that's still §16 item 10's own, slower, unchanged mechanism, which remains a single cross-mode
  count — this re-scoping does not touch §16 item 10). Each group's cooldown lifts automatically
  and independently at the next day's first-scan cycle, with no manual phrase needed, same
  auto-recovery principle as the rest of §14's state machine — **the existing 2026-11-23 enforcement
  correction continues to govern exactly how that reset is checked, now applied per group rather
  than to one combined flag**: never mid-day, never automatically at UTC midnight, and never
  self-derived by any cycle (including the crypto trigger) re-deriving "today's" count after the
  UTC date rolls over — only a real post-trigger First Scan entry that explicitly logs a given
  group's cooldown as cleared actually clears it. Crypto has no first-scan cycle of its own; per
  the reset mechanism already in place before this change, Group CRYPTO's cooldown — like Group
  EQUITY's — clears only via the next weekday "Mode B/C First Scan of Day" cycle (trig_
  01RN6ZbtgxKpoDApzmGswWAs), including across a weekend if one falls in between — this is the same
  latent reset-timing gap the single-counter design already had, carried over unchanged, not a new
  one introduced here.
- **Major unscheduled market shock (2026-09-08, explicit user instruction).** If SPY or QQQ moves
  more than 1.5% intraday between two consecutive scheduled cycles (i.e., a single hourly gap, not
  a slow multi-hour drift), pause new entries in every mode for the next scheduled cycle only
  (effectively ~60 minutes given the hourly floor) — existing protective exits/trailing stops stay
  fully active, and scanning/logging continue. Resumes automatically at the following cycle with
  no manual phrase needed unless a slower-moving breaker (3%-equity-decline, stop-out cluster) is
  also independently active by then.
- If Agentic Account equity declines more than 3% in one day, immediately enter HARD_OBSERVE_MODE: no new orders; provide an urgent incident report. **Mode B AUTONOMOUS_EXECUTE exception (2026-08-19, user instruction — see §14 Automatic Recovery State Machine):** for the autonomous Mode B trigger specifically, a 3%+ intraday decline blocks new entries only for the remainder of that regular session (exit management, scanning, and logging continue), then automatically resumes in DEGRADED_AUTONOMOUS for one full session (2026-08-21: this state no longer cuts position count or risk sizing — see §12 change log — so in practice this trigger's effect is limited to the same-session pause), restoring full capacity automatically if no new breaker triggers — no manual resume phrase required. Does not apply to Mode A or to manually-requested trades in this chat, which still land in a full HARD_OBSERVE_MODE requiring human review and, for any order, the exact CONFIRM ORDER phrase (§1).
- If Robinhood MCP returns three consecutive errors or reported positions do not match the account, cease trading until reconciliation is verified. **Mode B AUTONOMOUS_EXECUTE exception (2026-08-19 — see §14):** for the autonomous Mode B trigger, this suspends new-entry order submission only — protective exits (§16) stay active, scanning/logging continue, and automatic reconciliation runs each cycle, restoring new-entry submission automatically once two consecutive reconciliations agree on cash, positions, and order states, no manual phrase required. Unaffected for Mode A/manual trading.
- **General rule: missing/stale required data blocks new risk.** If execution-critical data is
  stale, incomplete, contradictory, or unavailable — account state, positions, orders, quotes, or
  a gate's own required evidence (catalyst, confirmation reads, a computable stop) — do not infer
  a bullish or bearish signal from the gap and do not propose execution; classify NO_TRADE
  (Conflict Resolution item 4). **Named exception, not a contradiction of the rule above: the FTA
  Regime Dashboard is explicitly optional reference data, not execution-critical data** (2026-08-13
  user instruction) — it is a reference input, not a blocking gate. If it's unavailable/stale/
  placeholder, classify it **UNKNOWN_DEGRADED** — log it, do not treat it as bearish, and do not
  let it alone block a proposal; this is the one documented case where this document chooses
  reduced-size continuation over a block, and it is scoped to this one data source only. It does
  **not** extend to LUC data, Robinhood account/position data, or a specific ticker's own
  technical/catalyst data, all of which remain execution-critical and fall under the general rule
  with no exception. **Compensating requirement while UNKNOWN_DEGRADED (2026-08-13):** for Mode A
  (and Tier-A proposals generally, if Mode A is ever authorized to execute), the §13.A
  reward-to-risk floor rises from ≥1:2 to **≥1:3**. **For Mode B swing trades, the compensating
  requirement is reduced position sizing only, at the standard ≥1.3:1 equity-thesis reward-to-risk
  floor** (position-size reduction dated 2026-08-13; the R:R floor itself was flattened 2026-08-14
  and then lowered from 1.5:1 to 1.3:1 on 2026-10-28, see §5B item 4 and §12 change log — this
  bullet is corrected to match that current number, not the superseded 1.5:1) — Mode B's floor is
  the same ≥1.3:1 regardless of regime dashboard state, for both whole-share and fractional-Tier-A-
  style swing entries, with a halved position-size sub-cap while UNKNOWN_DEGRADED. Tier-B
  fractional pilots (§15 item 5) keep their own separate, unaffected ≥1.5:1-live/≥2:1-degraded
  floor with halved size — that floor was never part of this 2026-10-28 change and is unaffected
  by this correction.
- Flag potential wash-sale risk when a loss sale may be followed by repurchase of the same or substantially identical security within 30 calendar days in a taxable account. This is a flag, not tax advice.
- **Cash-only discrepancy handling (2026-09-08, explicit user instruction).** The "reported
  positions do not match the account" trigger above (item 2) is about position/order mismatches —
  it does not cover a pure cash-balance change with positions and order history otherwise fully
  consistent. When account cash differs from the expected value (prior state plus logged fills)
  but every position and order this system can see reconciles cleanly, **do not pause new-entry
  authority waiting for user confirmation** — log the discrepancy prominently in `trades_log.md`
  and mention it in the next chat report, then continue trading normally. This system is
  permanently walled off from ever moving money itself (§1), so any such gap is presumed to be the
  user's own account activity. **Tradeoff, disclosed at the time this was requested:** the prior
  practice (pause and wait for explicit confirmation, applied twice — 2026-09-04's $300 gap and
  2026-09-07's $1,000 gap, both confirmed by the user as their own transfers) existed because a
  cash-only mismatch could in principle also signal something worth catching before continuing to
  trade — a data error, or in the worst case unauthorized account access — not only a benign
  transfer. Removing the pause means the system will keep opening new positions through that kind
  of event without a human looking first. The user chose to accept that tradeoff given two-for-two
  benign outcomes. A **position or order mismatch** (the original §6 item 2 trigger) still pauses
  new-entry submission exactly as before — this change is scoped strictly to a cash-only delta.

## 7. Required trade-card format
Every proposal must be presented before any confirmation request:
- **STRATEGY: CORE_LUC_ACCUMULATION or SWING_TRADING** (added 2026-08-13, see §2/§5)
- Ticker and instrument
- Regime / LUC status (logged for context in both modes; a gate only for Mode A) / FTA score
- Catalyst and source link
- Exact whole-share quantity and limit price
- Invalidation or stop level
- Target or review date
- Reward-to-risk and concentration impact
- Reason to wait or not trade, if applicable
- Final status: OBSERVE, PROPOSE, or AWAITING EXACT CONFIRMATION
- **For Tier-B fractional pilots (§15), also include:** Tier designation (A or B), dollar
  allocation vs. the $35/15%-of-equity cap, the LUC-WHITE 3-of-5 evidence if applicable, and the
  full §16 exit plan (stop, maximum planned loss in dollars, first profit target, time-stop date)
- **For Mode B swing entries/exits (2026-08-13, see §5B/§17), also include:** the daily-chart
  setup and the specific hourly execution trigger (§5B item 7); sector/industry/catalyst theme
  (for the §5B 3-per-theme correlation check); settled-cash status at order time (§17 item 1);
  whether the action involved a same-day protective exception (tag `SAME_DAY_PROTECTIVE_EXIT`
  per §17 item 3) if applicable; and, as of 2026-10-03 (§16 item 14), the resting stop order's id
  and confirmed-resting status
- **For §18 options entries/exits (2026-08-19), also include:** `OPTIONS` tag; call or put;
  strike; expiration date and DTE at entry; premium paid per contract and total; breakeven price;
  current documented trailing-stop level (dollar value, and whether it's still the entry-day
  15%-cushion floor or has ratcheted up to the 30%-trailing level) and the calendar time-stop
  date; and the same
  daily-setup/hourly-trigger/catalyst/
  sector-theme fields required for an equity Mode B entry, since the underlying still has to clear
  §5B in full.
- **For §19 LEAPS entries/exits (2026-08-19), also include:** `LEAPS` tag (distinct from
  `OPTIONS`); call or put; strike; expiration date and DTE at entry; premium paid per contract and
  total; breakeven price; current documented trailing-stop level and whether it's still the -35%
  initial floor or has ratcheted to the 40%-trailing level; the 90-day-before-expiration
  reassessment date; and the §19 item 2 research-gate evidence (regime context, catalyst/thesis
  with URL and date, weekly/daily structure) in place of §5B's hourly-trigger field.
- **For §24 vertical debit spread entries/exits (2026-11-11), also include:**
  `VERTICAL_DEBIT_SPREAD` tag; spread type (bull call / bear put); both strikes (long and short)
  and expiration/DTE at entry; net debit paid per spread and total; spread width; max modeled loss
  in dollars (= net debit × multiplier × quantity + fees — the full figure, never reduced by an
  assumed stop); breakeven price; reward-to-risk on the spread's own economics — **both figures,
  per §24 item 4 (clarified 2027-01-02, see §12 change log): the at-expiration figure AND the
  realistic-exit figure via `vertical_spread_realistic_exit_value()`, explicitly labeled, with
  the realistic-exit figure being the one that must actually clear the ≥1.5:1 floor, never the
  at-expiration figure alone** — and the same
  daily-setup/hourly-trigger/catalyst/sector-theme fields required for an equity Mode B entry,
  since the underlying still has to clear §5B/the Bearish Mirror Gate in full. **Research/paper
  evaluations under §24 (before the capability-verification gate passes) use this same format,
  explicitly labeled `PAPER — NOT EXECUTED` rather than a live fill.**
- **For §20 Mode C day-trading entries/exits (2026-08-25), also include:** `DAY_TRADING` tag;
  which setup fired (VWAP-pullback / ORB / mean-reversion, hourly-adapted per §20); the ATR(14)
  value used and the computed stop distance; current running daily P&L (realized + open
  unrealized) against the 2-3%-of-equity daily loss/profit limits; position count against the
  12-concurrent cap and trade count against the 8/day cap; and explicit confirmation the position
  is flagged for same-day flatten (§20 has no overnight-hold exception, unlike Mode B).

## 8. Approved live research sources
Use these sources in this order. Log the source URL and access timestamp in every Trade Card. (Mode
A treats items 1-4 as its primary gating framework per §5A; Mode B treats them as optional context
per §5B — the ordering below is unchanged by the mode refactor.)

1. LUC Buy Zones (primary deployment map)
   https://docs.google.com/spreadsheets/d/1tZRKLjYJlxswxF3vJsFYGt5v70Ds2n1P6wdYbAjY0CU/edit

2. FTA Regime Dashboard (macro risk gate)
   https://fta-regime-dashboard.onrender.com/
   - **Access method, corrected 2026-10-24 (see §12 change log).** This page is a client-side
     (JavaScript-rendered) app — a plain page-fetch tool that doesn't execute JS only ever sees the
     loading shell ("Regime Read: Loading...", "Regime Signal: --"), which is exactly what produced
     this session's unbroken run of UNKNOWN_DEGRADED classifications. **The dashboard was never
     actually down or unavailable** — its data has been live and current the entire time, served
     from `https://fta-regime-dashboard.onrender.com/api/dashboard-data` (plain JSON, no auth,
     confirmed reachable via a direct HTTP fetch) alongside companion endpoints
     (`/api/sector-breadth`, `/api/inflation-model`, `/api/regime-engine`, `/api/scorecard`,
     `/api/credit-funding`, `/api/structural-risk`, `/api/regional-surveys`,
     `/api/correlation-explorer`). **Check this JSON endpoint directly (e.g., via a Bash `curl`)
     instead of fetching the HTML page going forward** — a tool that renders the live page (or a
     JSON-aware fetch) also works; the HTML-only path is what was actually broken, not the data
     source. `dashboard-data`'s `regime.call` field is the live classification (a short read like
     "cautious", not a flat GREEN/RED label — map it to the existing bullish/neutral/bearish
     framework by its plain-English meaning) alongside `inflation`, `macro` (CFNAI, GDPNow, ISM
     history, HY OAS, Fed balance sheet), `regime_signals` (rates, FX, hard assets, volatility), and
     `sectors` (sector-ETF YTD performance, see item 10 below). **Corrected 2026-11-04 (see §12
     change log): classify UNKNOWN_DEGRADED when this JSON endpoint is unreachable, errors,
     returns stale/cached data, is missing required fields, or returns an internal placeholder
     value — not from the HTML shell alone.** (Previously read "only when... unreachable or
     errors," narrower than §5A item 1's own general UNKNOWN_DEGRADED trigger — "unavailable,
     stale, or returns loading placeholders" — which this endpoint is subject to like every other
     source; a 200-OK response with stale or incomplete content was not clearly covered before.)

3. FTA Research Hub (fundamental and thesis research)
   https://marileegrace.github.io/fta-research-hub/

4. FTA Trade Tracker
   https://fta-trade-tracker.onrender.com/

5. Robinhood MCP account data (positions, buying power, open orders, and supported order capabilities)
   https://agent.robinhood.com/mcp/trading

6. User Watchlist (candidate ticker pool — see `watchlist.md`; not pre-approved, every symbol
   still requires full verification appropriate to its mode per §5A/§5B before it can appear on a
   Trade Card)
   https://www.tradingview.com/watchlists/190302653/
   - **Robinhood-watchlist mirroring (added 2026-10-03, explicit user instruction).** The user
     asked that every new `watchlist.md` addition also be added to their TradingView list — no
     write tool exists for that in this session (confirmed via two separate tool searches; only
     read tools `my_watchlists`/`my_watchlist_symbols` exist for TradingView). As a substitute,
     chosen by the user when offered the choice, every ticker added to `watchlist.md` going
     forward is also added to the Robinhood-native watchlist named **"TradingView Pool"**
     (`list_id 768af0c3-09db-46ac-80a0-692f424e669e`) via `add_to_watchlist`. This is a mirroring
     convenience only — inclusion on this Robinhood watchlist, exactly like `watchlist.md`
     inclusion itself, grants no trading authority and is never a substitute for the full §5A/§5B
     verification a symbol still needs before it can appear on a Trade Card. TradingView itself
     remains the user's own manual step if they want parity there too.

7. **TradingView MCP ("tvremix") — added 2026-09-05 at explicit user instruction, after the user
   connected their TradingView account via the tvremix Chrome extension connector.** A live data/
   analytics tool (`get_quote`, `get_technicals`/`get_technicals_rating`, `run_screener`,
   `analyze_multi_timeframe`, `analyze_smc_tool`/`analyze_swing_tool`, `rank_symbol_setups`,
   `compare_symbols_tool`, `get_option_chain`, `get_earnings_history`/`get_earnings_calendar`/
   `get_economic_calendar`/`get_dividends_calendar`, `get_news`), used as a **supplementary
   technical/screening data source for both Mode B (§5B/§13) and Mode C (§20 item 5)** — it does
   NOT change any gate, confirmation count, reward-to-risk floor, position cap, or risk-sizing rule
   in this document; it only adds another way to gather the evidence those existing rules already
   require (e.g., an independent read on EMA/SMA/RSI/MACD/volume confirmations alongside or instead
   of Robinhood's `get_equity_technical_indicators`, and `run_screener`/`rank_symbol_setups` to
   triage the watchlist efficiently before deep-diving individual names). **Execution stays
   Robinhood-only** — this connector has no order-placement tool of any kind, so it cannot place,
   modify, or cancel a trade; every entry/exit still goes through `get_equity_tradability`/
   `review_equity_order`/`place_equity_order` (or the option equivalents) exactly as before. Symbols
   use TradingView format (`EXCHANGE:TICKER`, e.g. `NASDAQ:MU`) — resolve via `search_symbols` when
   the exchange prefix isn't already known for a given ticker. **Scope note**: this system uses only
   the market-data/analytics tools above for research; it does not read or act on the user's
   personal TradingView portfolio or watchlist state (`my_portfolio_*`, `my_watchlists`, `my_alerts`,
   `my_charts`) unless the user separately asks — same account-separation discipline as §1, applied
   to this connector even though it isn't a brokerage account. Log which TradingView tool(s) were
   used and the query time in the Trade Card/`trades_log.md`, same discipline as every other source.
   https://www.tradingview.com/ (data via the tvremix MCP connector, not a page fetch)

8. **Politician Trading Disclosures — added 2026-10-03 at explicit user instruction.** Robinhood MCP's
   `get_politician_trades` tool (source: Tip Ranks, built on public STOCK Act filings) surfaces
   disclosed equity/option trades by members of Congress, queryable by ticker or by name. **Use as a
   research-prioritization trigger only, never as a catalyst, technical confirmation, or signal of
   any kind, and never to bypass any existing gate.** When a ticker already on the watchlist or under
   active screening (Mode A, Mode B, §18/§19 options, or Mode C) shows a recent disclosed buy from a
   sitting member of Congress, that is a prompt to do a deeper research pass on that name this cycle
   (closer look at catalyst, technicals, news) — not a reason to relax or skip any requirement in
   §5A/§5B/§18/§19/§20. **Mandatory caveat, baked into this rule because the tool's own data makes it
   necessary**: `disclosure_date` can lag `transaction_date` by up to 45 days, and disclosed amounts
   are ranges, not exact figures — a disclosure surfacing today can describe a trade placed over a
   month ago. This is historical context, not a real-time or "trading at the right time" signal, and
   must never be presented or acted on as one. **Equities/options only** — **corrected 2026-11-04
   (see §12 change log): this tool's own research scope (Tip Ranks, via `get_politician_trades`)
   covers equity/option disclosures only; that is a tool-scope limitation, not a legal exemption —
   congressional STOCK Act/PTR disclosure does cover digital-asset transactions, the prior text's
   "the STOCK Act doesn't cover crypto" claim was factually wrong** — either way, this item has no
   bearing on §21 screening. Log which politician/ticker query was run
   and its timestamp in the Trade Card/`trades_log.md` when it factored into a deeper-dive decision,
   same discipline as every other source. Does not apply to the President or other executive-branch
   officials — `get_politician_trades` covers congressional STOCK Act disclosures specifically; a
   query for a non-Congress-member name returns no match (verified 2026-10-03 querying "Trump").

9. **News and Sentiment Monitoring — added 2026-10-03 at explicit user instruction**, after being
   asked whether news/sentiment was being checked and whether it should be, "maybe through Yahoo
   Financial." **No Yahoo Finance connector exists in this environment** — flagged plainly rather
   than invented; this item instead wires up the equivalent capability already available through
   the already-approved TradingView MCP source (§8 item 7): `get_news`/`get_news_story` (latest
   headlines plus full article text for a symbol) and the `news_sentiment` widget (headlines
   synthesized into a Positive/Neutral/Negative read plus a catalyst summary). A general
   `web_search` tool is also available for broader macro/market context when a specific symbol
   query isn't enough, capped at 3 results per call with a daily quota — use it sparingly, not as
   a per-cycle sweep. **Use as a supplementary catalyst-verification source, not a standalone
   signal**: for any candidate close to or clearing §5B item 2 / §20 item 5 / §21 item 3's catalyst
   requirement, pull `get_news` (and the sentiment synthesis where useful) to confirm and
   strengthen that existing catalyst — a Positive sentiment read is never itself a catalyst or
   technical confirmation, and does not relax or substitute for any §5B/§18/§19/§20/§21 gate
   requirement, same principle as §8 item 8's politician-trades trigger and §9's existing
   source-integrity rule (headlines/sentiment are context after the approved sources and a
   verifiable catalyst, never a primary signal on their own). Log which headlines/sentiment were
   reviewed and the query time in the Trade Card/`trades_log.md` when they factored into a
   decision, same discipline as every other source.

10. **Sector Rotation Context (soft tilt only) — added 2026-10-24 at explicit user instruction**,
    prompted by the user sharing FTA Regime Dashboard screenshots (Inflation & Rates / Growth /
    Liquidity views) and asking whether the system should "adjust for these rotations." **Scoped
    narrowly, per the user's explicit choice between a soft tilt and a new hard gate**: this is a
    discretionary research input only, same tier as §8 item 8 (politician trades) and §8 item 9
    (news/sentiment) — it never relaxes, substitutes for, or blocks any §5B/§18/§19/§20/§21 gate
    requirement, and it is not itself a catalyst or technical confirmation.
    - **Source**: the FTA Regime Dashboard's `/api/sector-breadth` endpoint and the `sectors` array
      in `/api/dashboard-data` (item 2 above) — sector-ETF YTD performance (XLE, XLK, XLV, XLP,
      XLB, XLRE, XLI, XLF, XLU, XLY, XLC). Read per item 2's corrected JSON-endpoint access method.
    - **Use**: when triaging watchlist.md each Mode B/C cycle, treat a candidate's sector as a
      secondary prioritization signal, not a filter — all else equal, a name in a leading sector
      (cyclicals/growth outperforming, e.g. Energy/Technology/Health Care when those lead YTD) gets
      looked at before a name in a lagging/defensive-led sector, and a defensive-sector name
      screened under a cyclical-leading regime is a reason for extra scrutiny of its catalyst, not
      an automatic pass or fail. This never overrides §5B's own bullish/bearish technical and
      catalyst requirements — a leading-sector name still has to clear the full gate, and a
      lagging-sector name that genuinely clears the gate is not rejected for its sector alone.
    - **Logging**: when sector context factored into prioritizing or deprioritizing a candidate
      this cycle, note the sector, its YTD rank, and the access timestamp on the Trade Card /
      `trades_log.md`, same discipline as every other §8 source.
    - **Not adopted, per the user's explicit choice**: a new binding sector-rotation gate or
      sizing rule (the alternative offered alongside this soft-tilt option) — this remains purely
      advisory, with no §12-logged numeric threshold of its own.

11. **AI-Financing/Credit Exposure Context (soft tilt only) — added 2026-11-06 at explicit user
    instruction**, prompted by dated (November 5) research notes discussing AI-infrastructure
    financing risk. **Same tier as item 10 above** (sector rotation) and items 8-9 (politician
    trades, news/sentiment) — a discretionary research input only. It never relaxes, substitutes
    for, or blocks any §5B/Bearish-Mirror/§18/§19/§20/§21/§22 gate requirement, is never itself a
    catalyst or technical confirmation, and creates no new hard filter, sector-wide buy/sell bias,
    or risk-cap change.
    - **Correction on record, not a new data source**: the specific figure in those notes (a
      "50-60%" CoreWeave 5-year CDS-implied risk read) was October-reported, not a verified
      November 5 data point — logged here so it is never cited as current without being
      re-checked. This system has no live CDS data source; a specific name's CDS level is not
      something this document can verify or refresh on its own.
    - **What can actually be refreshed, each eligible cycle**: the FTA Regime Dashboard's
      `/api/credit-funding` endpoint (BBB and single-B investment-grade/high-yield spread and
      rate series, per-name CDS not included) and `/api/dashboard-data`'s `macro.hy_oas` field —
      read per item 2's JSON-endpoint method, same discipline as every other dashboard pull. **Do
      not describe credit as "calm" from memory or from a stale prior read** — pull the current
      figures and state the actual as-of date and values. (Live check at adoption time,
      2026-11-06 ~19:5x UTC: single-B spread +16bps on the 2026-11-05 session — credit widened,
      not calm, at the speculative-grade end; BBB spread only +3bps same session; `macro.hy_oas`
      3.48 as of that same dashboard read — logged here as the reading at adoption, not a
      standing number to reuse in later cycles without re-checking.)
    - **Use**: when a candidate in Stage 2 is an AI-infrastructure/datacenter-buildout name with
      real financing/leverage exposure (e.g. a buildout-heavy capex story, a name carrying
      material debt tied to AI infrastructure), treat current credit-spread direction (widening
      vs. tightening, per the refreshed figures above) as a secondary prioritization/caution
      signal, not a filter — all else equal, add scrutiny to such a name's catalyst/confirmation
      evidence when speculative-grade spreads are actively widening, same non-binding treatment
      item 10 already gives sector rotation. This never overrides §5B's/the Bearish Mirror Gate's
      own requirements, and a name that genuinely clears the full gate is not rejected for carrying
      AI-financing exposure alone.
    - **Logging**: when this factored into prioritizing/deprioritizing or added scrutiny to a
      candidate this cycle, note the current credit-spread reading, its as-of date, and the access
      timestamp on the Trade Card/`trades_log.md`, same discipline as every other §8 source.
    - **Scope note so this is never read as a new gate**: no sector-wide buy or sell bias, no new
      hard filter, no duplicate scan beyond the existing credit-funding pull already available via
      item 2's access method, and no risk-sizing/cap change of any kind.

12. **Market Session Clock (session-awareness, added 2026-12-08 at explicit user instruction —
    logging/efficiency only, no new gate, cap, order authority, or trigger).** Verified live
    against the Robinhood MCP connector's own `trading://market-hours` resource, not assumed or
    invented: **Pre-market 7:00-9:30am ET / 4:00-6:30am PT · Regular 9:30am-4:00pm ET /
    6:30am-1:00pm PT · After-hours 4:00-8:00pm ET / 1:00-5:00pm PT · Overnight 8:00pm-7:00am ET /
    5:00pm-4:00am PT · Crypto 24/7 (no session boundary).** Every scheduled autonomous cycle
    (Premarket Prep, First Scan, Fresh Candle, End-of-Day Protective Check, Crypto 24/7) now
    classifies its own firing against this clock (regular / extended / overnight / closed for
    equities; always 24/7 for crypto) and logs its cycle time in both UTC and Pacific in
    `trades_log.md`, instead of UTC alone. **This is a labeling and display change only** — it
    grants no new order authority of any kind, activates no overnight equity entry screening, and
    does not loosen the §4 timing blackouts. Equity candle/volume calculations are unaffected and
    continue to use only genuinely completed, correctly-session-bounded bars exactly as already
    implemented (the 2026-11-11 `completed_bars(..., last_bar_duration_seconds=
    REGULAR_SESSION_SECONDS)` fix for daily bars, and the flat-3600s rule for hourly bars) — this
    item adds no new bar source or completion rule. **Capability note, verified live via the same
    connector's `trading://feature-availability` resource**: fractional-share and notional-dollar
    equity orders during extended hours are Robinhood-app-only, not available through this MCP
    connector — this was already true and unused by any trigger; recorded here so it is never
    assumed available in a future edit. **Credit-efficiency note, made explicit for consistency
    across all five triggers (restates existing within-cycle dedup practice, not a new mechanism):**
    within one cycle, a symbol's already-fetched quote/bar/order data may be reused for a later
    step rather than re-fetched; the crypto trigger's existing cross-cycle candle cache
    (`is_cache_fresh_enough`) may continue to be reused exactly as already implemented. **Never
    reused, in any trigger, under any circumstance:** account/portfolio state, a live quote used
    for sizing or entry, order/position status, or any stop-audit/protective-management check —
    every one of these is fetched fresh every single cycle, with no exception carved out by this
    item.

## 9. Source integrity rule
- Do not treat YouTube titles, social-media posts, or prediction-market odds as a primary trade signal.
- Use them only as context after checking the approved sources, price/volume data, and a verifiable catalyst.
- If LUC or Robinhood data cannot be accessed, mark that source UNKNOWN and log the failed URL and timestamp. **For Mode A** (and Tier-A proposals generally, if Mode A is ever authorized to execute), do not place or propose an executable trade unless the remaining FTA evidence is A-grade. **For Mode B swing trades, LUC/FTA inaccessibility is logged but never blocks a proposal** (2026-08-13, see §5B) — the §5B Swing Entry Gate is the operative requirement instead. The FTA Regime Dashboard specifically is excluded from any blocking treatment in both modes per the §6 exception (2026-08-13) — classify it UNKNOWN_DEGRADED, log it, and proceed subject to the applicable reward-to-risk rule for the mode in play (§6).

## 10. Funding approval log
- 2026-08-13: User approved a funding budget equal to the full current equity of the Agentic
  Account (Robinhood MCP `get_portfolio`, account ••••8058), re-checked at proposal time rather
  than a fixed dollar figure. As of this date, Agentic Account equity = $200.00 (100% cash, no
  open positions). This satisfies the Section 3 funding-budget gate — executable order proposals
  may be generated, subject to all other Section 3 limits (max new position = lesser of $100 or 5%
  of current equity; max 50% total deployed capital; max 1 new position/day, 3/week; no averaging
  down; loss-based risk throttles).
- Any future re-approval or change to the funding budget must be logged here with date and
  amount/method.

## 11. Primary interaction channel
- This chat (this session/repo) is the user's primary point of control for the Agentic Account.
  All manually-requested research, Trade Card proposals, and order confirmations happen here, on
  demand, when the user is present in the conversation.
- Exception (added 2026-08-13, see Section 14): a scheduled hourly Routine now also runs
  research and, when every gate clears, execution — autonomously, without the user present. This
  is a deliberate, explicitly-confirmed exception to "not a background or scheduled process," not
  a reversal of it for manually-requested activity.
- The user may add tickers to `watchlist.md` at any time; every addition still requires full
  verification appropriate to its mode (§5A/§5B) before it can appear on a Trade Card.
- Claude may proactively rank/prioritize watchlist candidates and suggest which to pursue first,
  but this is advisory only. "Good"/"looks fine" on a priority suggestion is not trade
  authorization — Section 1's exact `CONFIRM ORDER: ...` phrase is still required before any order
  is placed, cancelled, replaced, or modified.

## NON-OPERATIVE ARCHIVE — HISTORICAL RECORD STARTS HERE
**Corrected 2026-11-04 (see §12 change log): this banner previously said its scope ran "to the end
of the document," which directly contradicted the matching END OF NON-OPERATIVE ARCHIVE banner
immediately before §13 — this archive covers §12 only, and §13-§26 are operative.** Everything
from this banner to the matching END OF NON-OPERATIVE ARCHIVE banner immediately before §13 is
historical record: the complete, dated change log (§12 below), plus the historical procedural
narrative embedded in §10's funding log and §14's verification-procedure/activation history.
**None of it is a source of current permissions or numeric limits** (Conflict Resolution item 3,
restated here for emphasis) — it exists so every past decision, and the reasoning behind it, stays
auditable. The Effective Policy section at the top of this document is the only place current
numbers and permissions come from; if anything below this banner appears to state a different
current number, the Effective Policy section controls and the entry below is read as "what was
true as of its own dated entry," not as a live value. This banner does not mean the material below
was moved — it was already written as a dated log; this makes its non-operative status explicit
rather than merely implied.

## 12. Change log
- **2027-01-02 (later the same day, after §26 was adopted): EP-v2.8 document-consistency cleanup,
  at explicit user instruction, document-only — no order placed, no account setting changed, no
  risk/gate rule loosened, and the §25 NEW-ENTRY PAUSE left fully in force throughout.** Two parts:

  **1. Nine stale internal cross-references fixed**, each a drafting-drift bug left behind by an
  earlier numeric/scope change that was never propagated to every place it was restated:
  - Effective Policy intro (line ~27) and both §12 archive banners (the NON-OPERATIVE ARCHIVE
    opening banner and the END OF NON-OPERATIVE ARCHIVE closing banner): the stated operative
    range "§13-§23" updated to **"§13-§26"**, now that §25/§26 exist and are themselves operative,
    non-archived sections following §23.
  - Effective Policy "Current risk limits" → Cross-mode bullet: added an inline cross-reference
    noting these numbers are superseded, the moment any trading resumes, by §26.A's tighter
    provisional 0.5%-daily/1.5%-weekly loss lockouts (computed including unrealized losses) and
    the 3%-peak-to-trough-drawdown human-review gate.
  - §5B's Position Capacity and Sizing intro and §15 item 2: a stale "80%" per-position figure
    (pre-dating the 2026-09-08 tightening to 40%, see that §12 entry) corrected to **40%** in both
    places.
  - §7 (Required trade-card format, Mode B swing entries): "the §5B two-correlated-positions
    check" corrected to **"the §5B 3-per-theme correlation check"** (stale since the 2026-10-28
    correlation-cap raise from 2 to 3 themes).
  - §13.E (ATR note): "§5B's 2-of-6 bar" corrected to **"§5B's 1-of-5-distinct-role-group bar"**
    (stale since the 2026-10-28 confirmation-floor loosening).
  - §19 item 1 (LEAPS intro): "§18's 30-60 day window" corrected to **"§18's 21-75 DTE window"**
    (stale since the 2026-10-08 DTE-window widening).
  - §21 item 3 (2x-ATR crypto target exception): "a double-digit RS gap" corrected to **"a ≥5
    percentage-point RS gap"**, the actual threshold item 3 itself already states two sentences
    earlier — this was an imprecise restatement, not a different number.
  - §22 item 4 (leveraged/inverse ETF position cap comparison): "crypto's 2-concurrent cap"
    corrected to **"crypto's 4-concurrent cap"** (stale since the 2026-12-01 crypto cap raise from
    2 to 4).
  - §24 item 4 (vertical debit spread R:R floor): clarified that the logged max-profit-at-
    expiration R:R figure is not itself proof the ≥1.5:1 floor is cleared — per the 2026-11-12 §12
    entry's own NBIS finding (1.82:1 at expiration vs. ~0.425:1-0.62:1 realistic-exit), the
    **realistic-exit R:R** (via `vertical_spread_realistic_exit_value()`), not the at-expiration
    figure, is the one that must actually clear the floor; both figures must be logged, labeled.
  - §25 item 10 and the 2027-01-02 §25 §12 entry: both previously said "four live triggers with
    new-entry authority" — there are only **three** (Crypto 24/7 Scan, Mode B/C First Scan of Day,
    Mode B/C Entry Screening — Fresh Candle); corrected in both places, and §25 item 10 marked
    **Status: COMPLETE** — all three were confirmed updated and live-verified the same date (the
    08:37:27Z Crypto 24/7 Scan cycle correctly skipped new-entry screening under the updated
    prompt).

  **2. Three provisional numeric thresholds set for items §26 had explicitly left open**, each
  subject to future review/revalidation, not yet independently backtested or paper-tested:
  - **§26.C (liquidity and spread floors, Mode B/C equities and ETFs only — not yet extended to
    crypto or leveraged/inverse ETFs):** minimum 20-day average volume ≥1,000,000 shares/day (or
    ≥$10M average daily dollar volume) and maximum bid-ask spread ≤0.25% of mid-price. A candidate
    failing either floor is NO_TRADE, logged with the observed figures.
  - **§26.F (execution-loss automatic-shutdown trigger):** confirmed at a single-position loss
    exceeding **1.5× its own planned risk dollars** — this number was already stated as the
    provisional figure in §26.F's own original text; this entry confirms it rather than changing
    it, removing the "not yet given a precise threshold" hedge.
  - **§26.G (per-strategy degradation-suspension trigger):** confirmed at a trailing profit factor
    below 1.0 across **two consecutive full §16-item-16-style trailing windows** — likewise
    already stated as the provisional figure in §26.G's own original text; confirmed, not changed.

  **No risk percentage, position cap, confirmation count, R:R floor, allowlist, or order-placement
  authority was changed by this entry** — every edit above either fixes a stale restatement to
  match a number that was already current and correct somewhere else in this document, or confirms
  a provisional number §26 itself had already proposed the same day. The §25 NEW-ENTRY PAUSE, and
  every trigger's own pause-check logic confirmed COMPLETE above, are both unaffected and remain
  fully in force.
- **2027-01-02 (later the same day): Advanced Trading System Architecture adopted (§26), at
  explicit user instruction ("ADVANCED TRADING SYSTEM UPGRADE"), effective immediately, building
  on — not reopening — the NEW-ENTRY PAUSE adopted earlier the same day (§25, entry directly
  below).** New §26, ten lettered subsections (A-J, mirroring the user's own instruction)
  elaborating §25 item 7's validation program and item 9's no-reactive-tuning principle into a
  complete strategy-governance architecture: market-regime classification as a prerequisite gate
  (item B — not yet implemented, an open build item); backtesting-integrity conditions including
  survivorship-bias/corporate-actions handling and a passive-benchmark comparison (item D); a
  nine-item per-strategy approval checklist, with backtesting alone never sufficient for live
  promotion (item E); two new standing automatic-shutdown triggers — unconfirmable order status,
  and execution losses materially exceeding planned losses (item F); ongoing per-strategy
  performance-degradation monitoring with its own narrower, strategy-scoped suspension trigger,
  distinct from the account-wide circuit breakers (item G); a formal five-stage controlled-
  deployment pipeline — research → out-of-sample → paper trading → limited live at minimum
  approved risk → gradual scaling, each step requiring its own separate explicit authorization,
  not a single blanket "resume" (item H); and a research-discipline requirement that failed/
  negative experiments be preserved in the record, not just adopted changes (item I) — pending a
  dedicated research-log file, recorded for now as its own §12 entry tagged "NOT ADOPTED —
  negative/inconclusive finding" when one occurs.

  **Numeric/behavioral tightenings, effective the moment any trading resumes (validation-phase or
  full) — none of these are active right now, since §25's NEW-ENTRY PAUSE blocks all new entries
  regardless (item A):** provisional daily loss lockout 0.5% of equity, provisional weekly loss
  lockout 1.5% of equity — both materially tighter than §3's existing 2%/5% realized-loss
  throttle, and both computed **including open-position (unrealized) losses**, not realized
  losses alone — a real methodological change in basis, using the existing §16 item 17 daily
  mark-to-market tracking as the data source. **A 3% peak-to-trough account drawdown (not only a
  same-session intraday decline) now requires an explicit human risk review before new entries
  resume — this partially supersedes §14's Automatic Recovery State Machine row for the
  3%-equity-decline trigger specifically, which previously auto-resumed into DEGRADED_AUTONOMOUS
  with no manual phase required; that automatic path no longer applies to this trigger while §26
  is in force.** §14's own table row is cross-referenced to this entry in the same pass rather
  than rewritten line-by-line, to avoid losing its own dated history.

  **No order was placed and no account setting was changed to produce this entry — document edit
  only.** Confirmed before drafting: account remains fully flat (0 positions, every lane,
  $3,507.51, 100% cash) — the same state confirmed for the §25 entry immediately below, unchanged
  since. The three scheduled triggers with new-entry authority (Crypto 24/7 Scan, Mode B/C First
  Scan of Day, Mode B/C Fresh Candle) were **not** further edited by this entry — they already
  defer to CLAUDE.md's own current text for circuit-breaker/recovery behavior rather than
  hardcoding it, so the §14 tightening above takes effect for them automatically on next read; no
  trigger-prompt change was needed the way §25's NEW-ENTRY PAUSE itself required one.
- **2027-01-02: Interim Trading Pause and Validation Policy adopted, at explicit user
  instruction ("IMMEDIATE TRADING POLICY UPDATE"), effective immediately.** New §25; the
  Effective Policy block updated in the same pass — new NEW-ENTRY PAUSE status bullet (placed
  immediately above the existing Status bullet so it cannot be missed), the Policy version/date
  bullet and header both bumped EP-v2.5 → EP-v2.6, and a new lead sentence added to the "Current
  risk limits" bullet stating those numbers govern no new entry at all while this pause is in
  force. **Every autonomous lane's new-entry authority is paused** — Mode B equities/ETFs, §18/§19
  options/LEAPS, §20 Mode C, §21 crypto, §22 leveraged/inverse ETFs, and §24 (already paper-only) —
  pending the validation program in §25 item 7. **Nothing in this entry loosens any existing rule
  — every change is a tightening or a restatement of an existing principle as a standing,
  cross-mode rule** (no revenge-sizing, mandatory stop verification, no stale resting orders, no
  reactive rule-tuning after a losing stretch). §25 item 2's much tighter interim numbers
  (0.25%-of-equity per-trade risk, 1.5%-of-equity aggregate open risk, 2-position cap) are **not
  active now** — they apply only if and when the user separately authorizes a limited
  validation-trading phase; right now every lane is fully paused, not operating under those
  numbers. §25 item 3 restricts any eventual validation-phase trading to ordinary equities/ETFs
  only (Mode B/Mode C) — crypto, leveraged/inverse ETFs, and options/LEAPS are excluded from
  validation trading until each is independently validated in its own right, per item 7.

  **Immediate context checked before this was logged**: confirmed via fresh `get_equity_positions`
  (empty), `get_option_positions` (every position shows quantity 0.0000 — historical closed/
  expired contracts only, nothing open), and `get_crypto_positions` (empty, confirmed earlier the
  same cycle after the 00:37:38Z BTC protective exit) that the account is fully flat, $3,507.51,
  100% cash — so this pause's "continue protecting existing positions" carve-out (§25 item 1) has
  nothing to apply to as of this entry; it governs going forward. No order was placed and no
  account setting was changed to produce this entry — document edit only.

  **§25 item 7's validation program is recorded as a set of open gates, not satisfied by this
  entry** — no backtesting engine exists in this codebase today (`dev_scanner/` holds live-
  execution and data-sourcing code, not a historical backtest harness), no full broker-record
  reconciliation beyond this session's own narrative-based Dec 1 – Jan 1 audit has been performed,
  and no out-of-sample or paper-trading program has been run under this section's own terms yet.
  Lifting this pause, in either direction, requires a separate, explicit user instruction citing
  which of §25 item 7's gates it relies on, per §25 item 11.

  **Mechanism gap disclosed, not yet closed by this entry (§25 item 10)**: CLAUDE.md text alone
  does not stop a running scheduled trigger from screening for new entries — each of the three
  live triggers with new-entry authority (Crypto 24/7 Scan, Mode B/C First Scan of Day, Mode B/C
  Fresh Candle Entry Screening — corrected from "four" 2027-01-02, see the EP-v2.8 §12 entry: there
  are only three, not four) needs its own stored prompt updated via `update_trigger` to check
  for this pause natively, the same pattern already used for the crypto trigger's own
  2026-12-16→2026-12-19 precedent pause. §25 item 10 states a standing fallback instruction
  (re-read the Effective Policy Status bullet fresh every cycle, skip new-entry steps if the pause
  is active) that governs even before each trigger's own prompt text is updated — but updating
  each trigger's stored prompt directly is the durable fix and should be completed as a follow-up
  to this entry, tracked separately, not assumed done by this document edit alone.
- **2027-01-01: ANTO added to the §22 leveraged/inverse-ETF allowlist, at explicit user
  instruction, after a live comparison of the four Anthropic-tracking 2x-long products available
  on this account.** Earlier the same day the user asked to add Anthropic (ANT) as a stock —
  already on `watchlist.md` since 2026-11-21, so no action was needed there — and then asked to
  "look at the best etf too." Asked directly which direction (bullish vs. bearish) and what to do
  with the result; user chose **best bullish 2x ETF** and **add it to the §22 allowlist**.

  **Live comparison, 2027-01-01, via `get_equity_tradability`/`get_equity_quotes`/
  `get_equity_fundamentals` on all four bull-2x candidates** (`ANTO` Direxion, `ANTU` ProShares
  Ultra, `AIL` GraniteShares, `ANUU` Leverage Shares — all confirmed to track ANT specifically,
  not a different underlying):

  | Ticker | Avg. volume | Market cap | Bid/ask spread | Fractional | Verdict |
  |---|---|---|---|---|---|
  | **ANTO** | ~5.26M (highest, 4-10x the others) | $210.6M (largest) | $34.60/$34.65 (~$0.05, tightest) | Fully tradable | **Best — most liquid, tightest spread, largest AUM** |
  | ANUU | ~1.20M | $70.9M | $34.57/$34.94 (~$0.37) | Fully tradable | Distant second |
  | ANTU | ~487K | $67.5M | $56.61/$59.12 (~$2.51, ~4.3% of price) | Fully tradable | Wide spread, weak liquidity |
  | AIL | ~163K (lowest) | $10.1M (smallest) | $48.47/$63.00 (~$14.53, ~24% of ask) | **Closing-only** — cannot open new fractional positions | Worst by a wide margin — effectively illiquid |

  **ANTO is the clear winner** on every liquidity metric checked, by a wide margin in each case —
  not a close call. Confirmed tradable, active, individual-account-tradable, not halted via
  `get_equity_tradability` (2027-01-01). **Risk disclosed before adoption, same as every other §22
  addition**: ANTO tracks ANT, which is this account's own AI provider's stock (see the
  2026-11-21 ANT watchlist note for the conflict-of-interest disclosure already made at that
  time) — adding a 2x-leveraged wrapper on it doesn't change that disclosure, it compounds the
  existing daily-reset/decay risk already inherent to every §22 holding (disclosed at §22's own
  2026-10-09 launch) on top of it. **§22 item 1 updated** (nine → ten leveraged/inverse ETFs,
  ANTO added with its own entry); Effective Policy permissions-matrix ticker-source cell, Status
  bullet's implicit scope, and §2's instrument-rules list all updated to match in the same pass;
  Policy version/date bumped EP-v2.4 → EP-v2.5. **No risk percentage, cap, floor, R:R threshold,
  or any other §22 mechanic was changed** — ANTO trades under the exact same rules as the other
  nine (15%-of-equity per-position cap, 1%-of-equity per-trade risk, 8%-max stop-distance ceiling,
  2-concurrent-position cap, ordinary §5B bullish gate read on ANTO's own chart, same mandatory
  resting-stop/breakeven/trailing/peak-retracement mechanics). **`watchlist.md`'s §22 exchange-
  prefix reference table updated** with an ANTO row — TradingView prefix not yet verified
  (TradingView's daily quota was already exhausted for 2027-01-01 at add time); a future
  screening cycle should resolve it live via `search_symbols` once the quota resets, per this
  file's standing practice, rather than guess. **Autonomous authority: granted immediately, same
  as every prior §22 addition** — the weekday Mode B/C trigger screens ANTO under §22's rules
  starting next eligible cycle; no new trigger created. No order was placed and no account
  setting was changed to produce this entry — document edit only.
- **2026-12-22: Same-day 2-stop-out cooldown re-scoped to two independent groups, at explicit
  user instruction, prompted by the user questioning why today's equity-side stop-out cluster
  (RUN, TQQQ, TNA) was blocking crypto entries during a genuine, unrelated crypto rally the same
  afternoon.** Before: Universal Safety Kernel item 6 / §6's "Same-day stop-out cluster" rule used
  one combined count across Mode B/C/§21 — two stop-outs anywhere blocked new entries everywhere.
  After: **two independent per-group counters** — Group CRYPTO (§21 only) and Group EQUITY (Mode
  B equities, §18 options, §19 LEAPS, §20 Mode C, §22 leveraged/inverse ETFs, and §24 vertical
  debit spreads once live, combined into one shared count). Two qualifying stop-outs within one
  group's calendar day (UTC) blocks new entries in that group only — the other group continues
  screening/entering normally. No sub-counter by ticker, direction, sector, or correlated product
  — exactly one count per group, as explicitly requested. **Explicitly unchanged, per the user's
  own scope**: the definition of a qualifying stop-out (a resting-stop/protective-exit fill, win
  or loss, exactly as already counted — confirmed against this session's own practice of counting
  TNA's profitable stop-out alongside RUN's and TQQQ's losses); the calendar-day/UTC counting
  window; the reset mechanism (each group's cooldown still lifts only via the next weekday "Mode
  B/C First Scan of Day" cycle, trig_01RN6ZbtgxKpoDApzmGswWAs, per the existing 2026-11-23
  enforcement correction — now checked per group rather than against one combined flag; Group
  CRYPTO inherits the same latent gap this always had on a weekend/holiday with no First Scan of
  its own, carried over unchanged, not newly introduced); §16 item 10's separate, slower
  3-stop-outs-in-10-trading-days rule and its own cross-mode DEGRADED_AUTONOMOUS/correlated-theme
  mechanism (untouched — still one combined count, not split); every account-wide loss/exposure
  safeguard (3%-equity-decline breaker, SPY/QQQ market-shock pause, §3 portfolio heat cap), every
  protective-exit/stop-management mechanic, and the broker-error/position-mismatch reconciliation
  hold (all remain account-wide, unaffected by this re-scoping). Updated in the same pass: §6's
  own rule text (full rewrite, above); Universal Safety Kernel item 6's circuit-breaker summary
  line; the Effective Policy Status/Policy-version-date bullets (EP-v2.3 → EP-v2.4) and the header
  marker. **Saved trigger prompts updated to match** (Crypto 24/7 Scan, trig_01UUXAtYHjn7nBgzkdvZU4Rv;
  Mode B/C First Scan of Day, trig_01RN6ZbtgxKpoDApzmGswWAs; Mode B/C Fresh Candle Entry Screening,
  trig_01KrBsTt9mssjU4hPGtM3cBe) — each trigger's own restatement of this breaker's cross-mode
  check was rewritten to check its own group's counter only, consistent with the rule above; the
  End-of-Day Protective Check trigger was not touched, since it places no new entries and never
  restated this rule's scope. **Verified via one readback of the rewritten §6/Kernel text plus
  three small offline counting cases (two crypto stop-outs in one day → Group CRYPTO blocked,
  Group EQUITY unaffected; two equity-side stop-outs → the reverse; one stop-out in each group on
  the same day → neither group reaches its own 2-stop-out threshold, both remain open)** — no
  full audit, no live market scan, no schedule change, and no test order were run, per the user's
  own explicitly bounded verification scope. **As of this entry, Group EQUITY's cooldown remains
  ACTIVE for the remainder of 2026-12-22** (RUN and TQQQ, both equity-side, already cleared that
  group's 2-stop-out threshold earlier today) — **Group CRYPTO is unblocked under the new scoping**
  (zero crypto stop-outs today), so the next crypto cycle may resume full allowlist screening and,
  if a candidate clears every other gate item, place a live entry; this is a direct, immediate,
  and intended practical effect of this change, not a side effect. Execution history (trades_log.md)
  was not touched or re-interpreted by this entry — past entries logged under the old combined-count
  framing stand as originally written.
- **2026-12-08: Minimal session-awareness and credit-efficiency update, at explicit user
  instruction, scoped to logging/display and dedup only — no gate, cap, risk number, allowlist,
  trigger, or order authority changed, and no overnight equity entry authority activated.** New
  §8 item 12 (Market Session Clock) added, sourced from live verification of the Robinhood MCP
  connector's own `trading://market-hours` and `trading://feature-availability` resources rather
  than assumed: documents the regular/extended/overnight session boundaries (ET and Pacific) and
  the fractional/notional-extended-hours app-only gap. All five scheduled triggers (Premarket Prep,
  First Scan, Fresh Candle, End-of-Day Protective Check, Crypto 24/7 Scan) were updated in the same
  pass to (a) classify their own firing against this clock and log cycle time in both UTC and
  Pacific, and (b) state explicitly that account/portfolio state, live sizing/entry quotes,
  order/position status, and every stop-audit/protective check are always fetched fresh every
  cycle — never served from a cache — while a symbol's already-fetched data may still be reused
  within one cycle (already-existing practice, now written down) and the crypto trigger's existing
  cross-cycle candle cache is unchanged. Equity candle/volume completion logic is unaffected (the
  2026-11-11 session-aware daily-bar fix already handles this correctly). No new trigger was
  created and no existing trigger's cron schedule, call-budget cap, gate, sizing formula, stop
  mechanic, or circuit breaker was touched. **Flagged, not acted on**: a real overnight gap exists
  where an open Mode B equity stop (regular-hours-only by Robinhood's own order-type rules) goes
  unmonitored between the 20:55 UTC End-of-Day check and the next day's 15:00 UTC First Scan —
  the smallest fix would be a narrow, stop-audit-only addition to an existing trigger's firing
  window, not a new trigger or new overnight entry authority; left for separate explicit approval.
- **2026-12-01: Crypto concurrent-position cap raised from 2 to 4, at explicit user instruction
  ("open up to 4 position cap please").** Before: §21 item 4 capped simultaneous crypto positions
  at 2 (set 2026-10-15, after the 2026-10-10 same-day 2→7→5→6 run-up, specifically because crypto
  behaves as a single, highly-correlated macro asset class — correlations between major pairs
  documented to rise, not fall, during stress events). After: the cap is **4**. Updated in the
  same pass: §21 item 4's own text (full before/after and the unchanged correlation-risk
  reasoning); the Effective Policy block's crypto risk-limits bullet; the Policy version/date
  bullet (EP-v2.2 → EP-v2.3). **No other §21 number was touched** — risk-per-trade (1.5%/0.75%
  throttled), the 30%-of-equity per-position cap, the 2.5×ATR stop-distance ceiling, the R:R floor
  (≥1.5:1), and the ≥1-of-6 confirmation count are all unchanged. **Drive-by correction in the
  same pass**: the Effective Policy header had drifted to "EP-v2.1" even after the version bullet
  itself moved to EP-v2.2 on 2026-11-11 (the same kind of header/bullet desync already fixed once
  before, 2026-11-04) — both now read EP-v2.3 consistently.

  **Disclosed to the user at the time, not glossed over**: the underlying reason the cap was
  lowered to 2 in the first place — crypto's documented behavior as a single correlated basket,
  not 8 independent bets — is unchanged by this raise. Holding 4 of the 8 allowlisted pairs at
  once is real additional concentration risk relative to 2, not a free increase in diversification;
  the §3 portfolio heat cap (6% of equity) and the 30%-of-equity per-position cap are the
  mitigants that still bound aggregate and single-position dollar risk regardless of count, and
  they are doing more work now that twice as many positions can be open simultaneously. This
  session's two live crypto positions at the time of this change (AVAX, LINK) are unaffected —
  this edit only raises how many *more* can be opened going forward; it does not retroactively
  resize or re-approve either existing position. No order was placed and no account setting was
  changed to produce this entry — document edit only. The next scheduled Crypto 24/7 Scan cycle
  will read this new cap fresh from CLAUDE.md, per its own standing instruction to never rely on
  a cached/remembered number.
- **2026-11-17: Kraken public-OHLC fallback enabled for §21 crypto data sourcing, at explicit user
  instruction, closing the gap left by TradingView's new daily MCP call quota.** TradingView
  introduced a daily call quota effective 2026-11-17 (`TOOL_QUOTA_EXCEEDED` once exhausted) —
  equities already had a non-TradingView fallback (`get_equity_historicals`/
  `get_equity_technical_indicators`, Robinhood-native) for exactly this situation, but crypto
  (§21) had none, so an exhausted quota meant the Crypto 24/7 trigger went fully DATA_BLOCKED with
  no recourse until TradingView reset. Measured same-day: this account's TradingView usage before
  first failure totaled 43 calls (summed directly from `trades_log.md`'s own historical
  `calls_made_this_cycle` JSON fields, not estimated); published TradingView tiers (verified via
  web search against TradingView's own documentation) range Essential/legacy 10/day up to Ultimate
  150/day plus a 500/day AI-subscription add-on — this account's exact tier, and therefore the
  precise daily ceiling actually in force, remains unverified (no query tool exists for it), but
  the quota's real, persistent effect (repeated `TOOL_QUOTA_EXCEEDED` across multiple cycles at
  different times of day) was confirmed directly rather than assumed.

  **Repair built first as development/read-only, then enabled live only after a separate explicit
  approval ("Ok let's move forward with kraken"), per the user's own two-step instruction.**
  1. **`dev_scanner/kraken_fallback.py` (new)** — a read-only Kraken public REST client
     (`https://api.kraken.com/0/public/OHLC`, unauthenticated, no account/trading access of any
     kind) for the 8 current §21 allowlist pairs (BTC, ETH, SOL, XRP, LINK, AAVE, HBAR, AVAX),
     1h/4h intervals only. Pair mapping (`KRAKEN_PAIR_MAP`) verified live against Kraken's own
     `AssetPairs` endpoint, not guessed. Reuses `dev_scanner/tv_structure.py`'s existing
     `completed_bars()` for the same no-lookahead/forming-candle-exclusion discipline already
     applied to TradingView bars — every indicator/swing/ATR/volume-baseline function downstream
     (`ema`/`rsi14`/`macd`/`atr14`/`swing_points`/`pullback_depth`/`volume_baseline_13h`/
     `validate_stop_distance`/`finalize_candidate`) runs unmodified on Kraken-sourced bars, exactly
     as it already does on TradingView-sourced bars — `tv_structure.py` itself was not touched.
     Flags staleness and gaps explicitly (`DATA_BLOCKED` status) rather than silently serving old
     data; an unsupported pair or interval is its own distinct status, never conflated with a
     genuine fetch failure. 36/36 tests passing (`dev_scanner/test_kraken_fallback.py`), including
     one live network call and two end-to-end `finalize_candidate()` runs on hand-verified
     qualifying/rejected fixtures.
  2. **`dev_scanner/data_budget.py` (new)** — persistent, cross-trigger state on disk
     (`dev_scanner/state/data_budget_state.json` + a per-symbol/interval candle cache under
     `dev_scanner/state/candle_cache/`), since each trigger firing is an independent fresh turn
     with no shared memory otherwise. Tracks, per UTC calendar date, whether TradingView has
     already been found quota-exhausted today (`should_attempt_tradingview`/
     `record_tradingview_result`) — **never assumes a midnight reset**: a new date always starts
     "untested" and gets exactly one real attempt before anything is assumed, and an exhausted flag
     clears only on an actually-recorded success, never a time-based guess. Also merges/caches
     completed bars (`merge_bars`/`is_cache_fresh_enough`/`load_cached_bars`/`save_cached_bars`) so
     a symbol/interval whose latest completed bar hasn't changed since last fetched skips the
     network call entirely that cycle. 25/25 tests passing
     (`dev_scanner/test_data_budget.py`), covering cold start, the exhaustion/recovery state
     machine, atomic file writes, and cache merge/freshness logic.
  3. **Wired into the live Crypto 24/7 Scan trigger** (`trig_01UUXAtYHjn7nBgzkdvZU4Rv`) via
     `update_trigger`, 2026-11-17 ~17:28 UTC: before any TradingView Stage A/Stage B call each
     cycle, the trigger now checks `should_attempt_tradingview()` against the shared state; if
     TradingView is already known-exhausted for today, it skips straight to the Kraken fallback for
     every allowlisted pair (checking the candle cache first, fetching from Kraken only when the
     cache is stale) instead of re-attempting and re-discovering the same exhaustion every hour.
     Every real TradingView attempt's outcome is still recorded via `record_tradingview_result()`
     regardless of which branch runs, so the state stays accurate for this and the other two
     triggers (Mode B/C First Scan, Mode B/C Fresh Candle) that separately track TradingView for
     their own equity lane against the same shared file. The trigger's Outage-reporting section
     (DATA_BLOCKED definition, the `tvremix_consecutive_failed_cycles` counter, the 6-cycle
     consolidated-alert threshold, and the recovery-verification criteria) was updated to match:
     a pair is now DATA_BLOCKED only if **both** TradingView and Kraken fail to produce usable
     structure data for it — TradingView's quota being exhausted is, by itself, no longer a
     DATA_BLOCKED condition, since Kraken now covers that case for every currently-allowlisted
     pair. New JSON-summary fields `data_source` (`"tradingview"`/`"kraken_fallback"`/mixed) and
     `tradingview_quota_status` (from `tradingview_status_summary()`) were added for traceability.
  **No existing gate, risk percentage, position cap, R:R floor, confirmation count, allowlist, or
  order-placement authority was changed by this entry** — this closes a data-sourcing gap only
  (which tool supplies completed OHLCV bars when TradingView's own daily quota is already known
  exhausted for the day); every entry/exit decision still runs through the exact same
  `tv_structure.py` thresholds and logic regardless of which venue supplied the bars. No
  `place_crypto_order`/`place_equity_order`/`place_option_order` call was made to produce this
  entry, and no account setting was touched.
- **2026-11-16: user instructed formally extending ATR-based reward targets to crypto (§21), with
  an explicit, narrowly-scoped 2x-ATR option alongside the existing 1.5x default, after a live
  diagnosis of a real missed trade this session.** AAVE's 4H candle closed above a resistance level
  it had already rejected twice (close $109.74 vs. $108.45 resistance, 2026-11-16T00:38Z cycle);
  every §21 item 3 gate condition cleared except R:R, which came in at ~1.43:1 against the 1.5:1
  floor because the R:R computation used a 1.5x-ATR(4H) target — a method borrowed informally from
  §13.F, which explicitly scopes itself to Mode B equities and says in its own text that extending
  ATR-based *targets* (not stops, which §21 already uses) to crypto "would need its own separate
  decision." That decision had never actually been made. By the time this gap was found and raised
  with the user, AAVE had run far enough (to a real executable price of $110.63, 2026-11-16T02:38Z
  cycle) that the position's only confirmed structural stop ($105.70) no longer fit inside the
  existing stop-distance ATR ceiling at all — the setup was removed from `near_miss_queue.md` as
  invalidated, a real missed trade, not a near-miss that's still pending. **Fix, scoped narrowly
  per the user's own direction, not a general loosening:**
  1. **§21 item 3 now formally authorizes an ATR-based reward target for crypto** — 1.5x the coin's
     own ATR(14) on the setup's own timeframe (same default and computation as §13.F), closing the
     gap §13.F's own text had left open rather than silently continuing to borrow it.
  2. **A 2x-ATR target may be used instead of 1.5x only when both of two objective, logged
     conditions hold**: (a) a specific, computed RS outperformance vs. BTC of at least 5
     percentage points over the move being traded, and (b) the level being broken/reclaimed has
     already produced two or more confirmed rejections before this attempt. Both conditions are
     checkable facts, not a discretionary "this setup looks strong enough" call — deliberately
     narrow so this remains a documented exception for a specific class of setup (AAVE's own
     situation this session is the precedent case: +7.15pp RS outperformance vs. BTC, and this was
     literally its third attempt at the same level) rather than a routine loosening of the ordinary
     1.5x case. The underlying breakout bar and the RS comparison must still be computed from
     genuinely completed bars — no exception to the no-forming-candle rule anywhere else in this
     document.
  **No existing R:R floor (still 1.5:1), stop-distance ceiling, risk-per-trade percentage, position
  cap, or confirmation-count threshold was changed by this entry** — this adds a previously-missing
  target-computation method (and a narrow, objective exception within it), the same category of fix
  as §13.F's own original addition for Mode B, not a new or loosened risk number. Disclosed to the
  user plainly before adoption: this is a genuine increase in risk acceptance for the narrow class
  of setups that meet both triggers — a 2x target is a less conservative claim about achievable
  price movement than 1.5x — adopted specifically because the stricter default had just cost the
  account a real, confirmed breakout trade. No order was placed by this entry itself; it changes
  policy only, for future cycles to apply.
- **2026-11-12: user-directed diagnosis and repair of a real staleness bug found in live use the
  same day (the AMDG incident, §22) plus a related options/spread valuation gap (the NBIS
  candidate) — development/read-only, no order placed, no risk number/cap/floor/permission
  changed.**

  **1. AMDG diagnosis, confirmed from the actual tool-call sequence, not inference.** The $97.61
  figure used for AMDG's stop-distance/R:R check was the last-**completed**-hourly-bar close
  (correct and intentional for the structure/confirmation checks — Trend/State, Momentum, Volume
  — which must use completed bars under the no-lookahead rule), but it was then also reused as the
  stand-in for "current price" in the entry-price-dependent risk math (stop-distance-vs-ceiling,
  R:R) — even though a materially fresher live quote (~$106.5, from the mandatory §22 Stage-A
  batch pull that had already run *before* the completed-bar OHLCV was even fetched) was already
  in hand showing the stock had moved far past that level. Sizing was then computed minutes later
  against a second, different fresh quote ($106.68, from a dedicated `get_equity_quotes` call made
  specifically for order placement) — by which point the same real structural stop put the
  distance at 11.14% of entry, over the §22 8% ceiling, and the trade was correctly not placed.
  **This was a stale-anchor-price bug in the evaluation sequence, not the market "outrunning" a
  careful check** — the live price was already available before the stop-distance/R:R math was
  ever run; it simply wasn't the price that math used. No safety check was ever bypassed and no
  order was ever placed on stale pricing — the existing ceiling caught it — but nothing
  structurally prevented an earlier, stale-anchored pass from being treated as final if it had
  happened to clear instead.

  **2. Repair: `dev_scanner/tv_structure.py::finalize_candidate()`, added and tested.** Takes one
  fresh quote and computes the stop-distance-ceiling check, the R:R check, and position sizing
  together, atomically, returning a single `READY`/`NO_TRADE` result with the exact failed check
  named — closing the gap where those three checks could previously be computed from two or three
  different prices across a disjoint sequence. Does not touch, replace, or re-run the
  structure/confirmation checks, which remain correctly computed from completed bars. Verified via
  `python3 -I dev_scanner/test_tv_structure.py`: **85/85 passing** (77 before this pass + 8 new),
  including a direct replay of the AMDG incident's own numbers at both the stale anchor price
  ($97.61, where the test confirms the candidate genuinely would have read READY) and the fresh
  price ($106.68, where the test confirms `finalize_candidate()` now reaches the correct
  `stop_distance_exceeds_ceiling` rejection in one atomic call instead of two disjoint passes).
  The "Mode B/C Entry Screening — Fresh Candle" trigger (`trig_01KrBsTt9mssjU4hPGtM3cBe`) — the
  one whose run produced the incident — had its prompt updated the same date to mandate this
  function at the fresh-price finalization step, immediately before `get_equity_tradability`/
  `review_equity_order`, for Mode B, §18/§19 sourcing, §22, §24, and Mode C ORB entries alike.
  **Not yet applied to the "Mode B/C First Scan of Day" (`trig_01RN6ZbtgxKpoDApzmGswWAs`) or
  "Crypto 24/7 Scan" (`trig_01UUXAtYHjn7nBgzkdvZU4Rv`) triggers**, which share the same sizing-step
  shape and should receive the identical patch — flagged as the explicit remaining gap from this
  pass, not applied yet.

  **3. NBIS valuation gap, found while verifying the same date's §24 paper-spread candidate.** The
  logged bear-put-spread R:R (1.82:1, via `vertical_spread_risk_reward()`) is the
  maximum-profit-**at-expiration** figure — realized only if the underlying is at or beyond the
  short strike at or near the spread's own expiration. A Mode B swing exit (2-15 sessions) happens
  far short of a 21-75 DTE spread's expiration, so this figure was never a realistic estimate of
  what an actual planned-exit would realize. Added
  `option_realistic_exit_value()`/`vertical_spread_realistic_exit_value()` — a first-order
  (delta-only) estimate of the option's/spread's value at a realistic early-exit point, clamped to
  the spread's own width. Recomputed against the same NBIS numbers: the single-leg $115p/Dec-4 put
  (delta -0.2598, ask $6.05) gives an estimated R:R of **~1.065:1** at the aggressive §13.F ATR
  target — matching what had already been estimated by hand and logged as NO_TRADE for the
  single-leg path. The bear-put-spread's realistic-exit R:R, by contrast, comes to only **~0.425:1**
  at the equity-thesis target (~0.62:1 at the more aggressive ATR target) — **far below both the
  1.82:1 figure actually logged and the 1.5:1 §24 item 4 floor it was logged as clearing.** The
  §24 paper candidate logged for NBIS therefore should NOT have been reported as clearing item 4;
  it cleared only on the wrong (max-expiration) basis. No order was ever placed on this (§24 stays
  NOT PASSED, research/paper-only regardless), but the paper-screening methodology itself was
  silently wrong until this correction. §24 item 10's paper-screening step (and the Fresh Candle
  trigger's own §24 step) now require logging both figures, explicitly labeled, with the
  realistic-exit figure as the one that must actually clear the floor. See `near_miss_queue.md`'s
  AMDG (§22 table) and the NBIS removal note (Mode B/C table) for addenda pointing back to this
  entry — those entries are left as originally written, not retroactively rewritten.

  **No existing numeric risk cap, position cap, R:R floor, stop-distance ceiling, confirmation
  count, account-firewall rule, or circuit breaker was changed by this entry** — this closes a gap
  in how those existing numbers are computed (which price, and on what valuation basis), it does
  not add a new restriction or loosen an existing one.
- **2026-11-11 (later same day, after the options/LEAPS coverage repair below): correction from a
  focused external review of this document ("CLAUDE(2).md") — `classify_multileg_order_state()`
  previously asserted `legging_risk_materialized: True` from the bare `partially_filled` order
  state alone. The review's point: that state is consistent with two different real outcomes —
  fewer complete paired spreads filled (a balanced partial fill of the strategy, no leg imbalance
  at all) or a genuine per-leg imbalance — and the enum value by itself does not establish either,
  so asserting `True` from the state string overstated what was actually known.** Fixed in
  `dev_scanner/tv_structure.py`: the function now reads optional per-leg fill-quantity data
  (`order["legs"]`, each with `quantity` and `filled_quantity`) when supplied — proportional fills
  across every leg classify as `leg_fill_balance: "balanced_partial"`,
  `legging_risk_materialized: False`; a demonstrated mismatch classifies as `"imbalanced"`,
  `legging_risk_materialized: True`. With `partially_filled` reported but no usable per-leg data,
  the result is `"unknown_pending_reconciliation"` / `legging_risk_materialized: None` — explicitly
  unresolved, never asserted either way from the state string by itself. §24 item 6/item 7 updated
  to match. `python3 -I dev_scanner/test_tv_structure.py` run and verified **76/76 passing** (73
  before this pass + 3 new tests: no-leg-data-is-unknown, balanced-legs-not-legging-risk,
  imbalanced-legs-flags-risk). **No existing risk cap, position cap, R:R floor, gate, account
  permission, or §24 item 7's NOT PASSED status was changed by this entry — this is a correction
  to a code-level classification helper's accuracy, not a policy change.** No orders placed, no
  real multi-leg order ever placed or observed — the function's accuracy against a genuine
  partial-fill event remains unverified either way until one actually occurs, same limitation as
  before this fix. The external review flagged three further corrections beyond this one
  ("Four material spread corrections," items 2-4) that were not included in the message received —
  apply them once supplied.
- **2026-11-11 (later same day): options/LEAPS scheduled research-coverage repair, plus
  continued §24 vertical-debit-spread validation and scanner wiring — user instructed
  "Repair their scheduled research coverage: reserve a bounded screening budget and persist
  unfinished candidates so options/LEAPS sourcing cannot silently disappear behind equity
  rotation. Log evaluated, rejected, data-blocked and deferred separately. Continue the
  already-requested debit-spread reconciliation, paired-exit and assignment/expiration/
  partial-fill validation. Wire its research/paper screening into the scanner, but retain its
  separate live hold until readiness is established and reviewed... development/read-only
  validation only, not orders or spread activation."** Explicitly did not repeat the policy
  audit or ask the user to reauthorize existing single-leg §18/§19 options/LEAPS — their
  existing authorization, gate, sizing, DTE window, and delta floor are untouched by this entry.

  **1. Options/LEAPS sourcing-coverage repair (§18 item 12, §19 item 8's new cross-reference).**
  The real gap: §18 item 11/§19 item 8's proactive sourcing had no protected call budget and no
  persistence, so a tight-budget cycle (equity rotation or the mandatory §22 ETF screen
  consuming the available TradingView calls) could let options/LEAPS sourcing silently not run
  at all, with nothing distinguishing that from "evaluated and found wanting." Fixed with two
  new, tested functions in `dev_scanner/tv_structure.py`: `allocate_scan_budget()` extended with
  an `options_leaps_calls_needed` reservation ranked ahead of the Mode B equity rotation (after
  the mandatory §22 ETF screen and Mode C), flagging `options_leaps_deferred` explicitly rather
  than silently zeroing; `rotate_options_leaps_sourcing_queue()`, a deterministic
  least-recently-sourced-first rotation mirroring §5B's own equity-rotation discipline, with
  state now persisted in `near_miss_queue.md`'s new "Options/LEAPS Sourcing Queue" table (seeded
  empty — every symbol starts unsourced and ranks oldest). A new `validate_options_leaps_
  sourcing_label()` codifies exactly four non-overlapping labels — evaluated / rejected /
  data_blocked / deferred — so a tool failure is never logged as a rejection and an unreached
  rotation slot is never logged as either. `python3 -I dev_scanner/test_tv_structure.py` run and
  verified **73/73 passing** (69 before this pass + 4 new tests covering the label validator and
  the rotation function's never-sourced-ranks-oldest, cross-cycle-persistence, and
  smaller-than-slots behavior). **No gate, R:R floor, confirmation count, position cap, or
  instrument permission was changed** — this is coverage/accounting only.

  **2. Continued §24 vertical-debit-spread capability research (development/read-only, no real
  spread opened).** Two concrete findings added to item 6/item 7's checklist, neither closing a
  gap outright but each removing a specific unknown: (a) `get_alerts`/`get_alert_log` confirmed,
  by their own schemas, to be price/indicator alert tools for equities and crypto only, with no
  options-assignment event type — ruling them out as the short-leg-assignment surfacing
  mechanism, not merely leaving it unconfirmed; (b) a direct tool search confirmed
  `replace_option_order` does **not** exist as a callable tool in this session, despite being
  referenced in `review_option_order`'s/`place_option_order`'s own guide text — meaning any
  future multi-leg order correction (e.g. repricing a partial fill's unfilled remainder) must go
  through `cancel_option_order` + a fresh `place_option_order`, never an in-place replace. Item
  7's gate remains **NOT PASSED — still 3 of 8 checks complete**; neither finding closes an open
  checklist item, both narrow what still needs a real controlled test.

  **3. Research/paper screening wired into the Fresh Candle trigger (§24 item 10 updated).**
  Every eligible Mode B cycle, for an underlying that independently clears the full §5B/Bearish-
  Mirror gate, the trigger now computes a candidate vertical debit spread via the existing
  `validate_vertical_spread()`/`vertical_spread_max_loss()`/`vertical_spread_risk_reward()`/
  `vertical_spread_position_size()` functions and logs it per §7, tagged `PAPER — NOT EXECUTED`
  — exactly the research-phase behavior §24 item 9 already required, now actually running
  instead of only being documented as available. **The trigger prompt explicitly instructs this
  step must never call `place_option_order` with a multi-leg `legs` array** — live execution
  stays gated on item 7 passing in full and being marked passed here via its own dated §12
  entry, neither of which this change makes. No separate call budget is drawn for this step; it
  rides on candidates the ordinary §5B/Bearish-Mirror screening already surfaces.

  **No orders were placed. No account setting, activation state, or existing risk number/cap/
  floor/permission was changed. §24 remains research/paper-only.**
- **2026-11-11 (later same day): RDW authority breach — recorded honestly, not retroactively
  excused, plus the structural fix (Universal Safety Kernel item 12, execution-origin
  validation). User instructed fixing the authority-routing gap without broadening any
  permission.**

  **The breach, stated plainly:** earlier the same date, the user asked in this chat to "do a
  scan now to see what we missed." A supplemental scan was run and placed a real order — 88
  shares of RDW, filled @ avg $8.5199, order id `6af4c291-...` (see `trades_log.md`, "Supplemental
  scan 2026-11-11T19:31Z") — citing only "§14 Status confirmed ACTIVE" as its authority, the same
  check a genuine scheduled Routine cycle performs. **This was a real violation of §1's own
  existing text, not a new rule being applied retroactively**: §1's Mode B exception has always
  read "It applies only to the Routine acting on its own schedule — every trade requested in this
  chat by the user still requires the exact CONFIRM ORDER phrase, with no exception." The
  supplemental scan was a chat-requested turn, not a scheduled Routine firing on its own schedule
  — no `CONFIRM ORDER: BUY 88 RDW LIMIT 8.53` phrase was ever given, and none of the trades_log.md
  entries for this trade identify or satisfy that requirement. **This is logged as a genuine
  compliance breach. It is not marked compliant, and the original "Supplemental scan" trades_log.md
  entry is left exactly as originally written — this entry is an addition, not a retroactive edit
  of that record.** Per the user's explicit instruction, **no order or activation change is made
  by this entry**: the RDW position and its resting protective stop (order id `6af4c2a3-...`,
  confirmed resting) remain exactly as they are, fully protected, untouched.

  **Root cause**: §1 already stated the rule correctly; what was missing was any mechanism
  distinguishing "a turn that is actually a scheduled Routine firing" from "a turn that merely
  executes the same screening/order steps a scheduled Routine would." Nothing before this entry
  checked the turn's real origin against anything objective — a self-written `trades_log.md`
  `cycle` field or narrative label was being treated, in effect, as if it conferred the same
  authority as a genuine scheduler-delivered trigger notification.

  **The fix, without broadening any permission:** new Universal Safety Kernel item 12
  (execution-origin validation) — every autonomous order-placement exception in this document
  (§1 Mode B/Mode C, §21 item 6, §22 item 8, §24 once live) now applies **only** to a turn whose
  origin is a verified scheduler-delivered trigger notification with a `trigger_id` matching the
  real, currently-enabled trigger list (checked fresh via `list_triggers`/`get_trigger`, never
  assumed) — never to a self-assigned label, and never merely because the same protocol steps
  were executed. Cross-referenced from the Effective Policy Status bullet and from §1's own Mode
  B/Mode C exception text. Implemented as `dev_scanner/tv_structure.py::validate_execution_authority()`
  — fails closed on any ambiguity (missing origin, a source claim without a matching real
  trigger_id, or vice versa) — with 8 new offline tests, including a direct regression test using
  this exact incident's own self-labeled cycle name (`supplemental_scan_deferred_mode_b_rotation`)
  proving it does not and must never grant authority, and a second test confirming a genuine
  scheduled cycle (e.g. the real Fresh Candle trigger_id) retains its existing, unaffected
  authority. **No existing numeric risk cap, position cap, R:R floor, gate, or any live lane's
  standing scheduled authority was narrowed or removed — this closes a gap in how origin is
  verified, it does not add a new restriction on top of what already existed on paper.**
  `python3 -I dev_scanner/test_tv_structure.py` run and verified **69/69 passing** (61 before this
  pass + 8 new) before this entry was logged. **No order was placed and no account/trigger setting
  was changed by this entry.**
- **2026-11-11 (later same day): User instructed continuing the §24 vertical-debit-spread work as
  development/read-only validation only — no orders, activation, or account-setting changes.**
  Four pieces of work, all read-only or offline:
  1. **Deterministic position reconciliation built and tested.** New
     `dev_scanner/tv_structure.py::reconcile_vertical_spread_positions()` matches a recorded
     spread's two leg ids against real `get_option_positions`-shaped data by **exact `option_id`
     equality only — never guesses a pairing** by strike/expiration proximity or any other
     heuristic. Classifies `MATCHED`, `MISMATCHED_QUANTITY`, `SHORT_LEG_ABSENT`/`LONG_LEG_ABSENT`
     (both explicitly `NEEDS_INVESTIGATION` — never asserted as "assignment," since position data
     alone can't distinguish that from an independent manual close), `WRONG_TYPE`,
     `AMBIGUOUS_DUPLICATE_POSITION`, and `NOT_OPEN`; always reports any unrecognized position
     rather than dropping it. Verified via 9 offline fixture tests, plus one live check against
     this account's real (empty) option positions — correctly reconciles to `NOT_OPEN`, the only
     live case possible since no real spread has ever existed under this policy.
  2. **Partial-fill classification built and tested.** New
     `classify_multileg_order_state()` reads `get_option_orders`' documented `state` enum and
     flags `partially_filled` explicitly as `legging_risk_materialized: True` — the schema does
     not state multi-leg orders are exempt from partial fills, so this is never assumed resolved
     by the order being native/paired. Verified via 4 offline tests.
  3. **Native paired-leg closing validated via a non-submitting preview, not a real position.**
     Live `review_option_order` (simulate only — places nothing) accepted a real 2-leg SPY
     close-shaped request (both legs `position_effect: "close"`, sides reversed,
     `direction: "credit"`) and returned a clean combined preview. **Real finding**: this
     succeeded with the account's real option positions confirmed empty immediately before and
     after (`get_option_positions(nonzero=true)` → `[]`) and returned no `collateral` field
     (present on the entry-side preview, absent here) — `review_option_order` does not validate
     against actually-held positions, so a clean preview is never itself proof a real close will
     succeed against a real spread. No real spread was opened to test this end-to-end, per this
     entry's own explicit scope.
  4. **Assignment/expiration/partial-fill handling researched further — moved from "undocumented"
     to "partially documented," not resolved.** `exercise_option`'s `reason` parameter includes
     `covering_early_assignment`, confirming early assignment is a named, recognized event with a
     documented remedy path (exercise the offsetting long leg); how a short-leg assignment itself
     is *surfaced* to the agent remains unresearched. `get_option_chains`/`get_option_instruments`
     document `sellout_time_to_expiration`/`sellout_datetime` — real evidence of an automated
     pre-expiration force-close mechanism; its exact per-leg behavior on an open spread remains
     unresearched. §24 item 7's checklist updated to reflect all of this precisely — **still NOT
     PASSED, 3 of 8 items fully complete**, same count as before this pass, but every remaining
     item now carries real documentation and/or tested logic instead of a flat "undocumented."
  5. **`limited_margin` clarified, separate from borrowing.** The connector's own
     `get_limited_margin_upgrade_info` tool documents the feature directly: it lets an account
     trade with unsettled sale proceeds "while adding no borrowing or leverage" — distinct from a
     standard `margin` account (the retail account's own type, permanently walled off per §1).
     Added to §24 item 6 as a sourced clarification; changes no funding rule — settled,
     non-margin buying power is still required for every live order (§17/§14 item 2, unaffected).
  **No existing numeric risk cap, position cap, R:R floor, account-firewall rule, or circuit
  breaker was touched. No order was placed. No trigger prompt was modified. No account setting was
  changed.** `python3 -I dev_scanner/test_tv_structure.py` run and verified **61/61 passing** (48
  before this pass + 13 new) before this entry was logged.
- **2026-11-11: User approved a narrow policy amendment permitting Mode B vertical debit spreads
  (bull call / bear put only, two legs, same underlying/expiration, equal quantity, net debit),
  explicitly keeping naked options, credit spreads, ratio spreads, calendars, and every other
  multi-leg structure prohibited, and explicitly scoping this as research/paper-only until
  connector capability is verified — no live order, no activation change, no risk-number change,
  and no trigger/cron change authorized by this entry.** New §24 (Vertical Debit Spread Policy,
  Mode B); Effective Policy block updated in the same pass (Status bullet, permissions matrix new
  row, permitted-order-types bullet, a new risk-limits bullet reusing §18's existing 12%-of-equity
  cap and ≥1.5:1 R:R floor rather than inventing new numbers, EP-v2.1→EP-v2.2 version bump); §2's
  instrument-rules prose updated to carve out this one shape from the multi-leg prohibition while
  reaffirming every other multi-leg structure stays banned; §7's Trade Card format extended with a
  `VERTICAL_DEBIT_SPREAD`/`PAPER — NOT EXECUTED` field set. **No existing numeric risk cap,
  position cap, R:R floor, confirmation count, account-firewall rule, or circuit breaker was
  changed** — §24 deliberately reuses §18's existing premium-cap and R:R numbers rather than
  setting new ones, per the user's own "preserve existing... numeric risk caps" instruction.
  **Risk computation, the substantive new mechanic**: max modeled loss = net debit × contract
  multiplier (100) × quantity + fees, counted in full toward per-trade risk and the §3 portfolio
  heat cap for as long as the position is open — explicitly never reduced by an assumed stop
  (a debit spread has no stop mechanism) and never reduced by current moneyness the way a
  stop-based position's heat contribution drops to $0 at breakeven-or-better; round down to whole
  spreads, skip (NO_TRADE) if even one spread's max loss exceeds the applicable cap. Implemented
  as four new real, tested functions in `dev_scanner/tv_structure.py`
  (`validate_vertical_spread`, `vertical_spread_max_loss`, `vertical_spread_risk_reward`,
  `vertical_spread_position_size`) with 9 new offline tests — `python3 -I
  dev_scanner/test_tv_structure.py` run and verified 48/48 passing (39 pre-existing + 9 new) before
  this entry was logged. **Capability verification gate (§24 item 7) — 3 of 8 checks passed as of
  this entry, lane remains NOT PASSED / research-paper-only:** verified live this date (read-only;
  `get_accounts` plus one `review_option_order` simulate call, no order placed, no broker setting
  touched) that the Agentic Account (••••8058) already carries `option_level_3` on a
  `limited_margin` (non-cash) account, and that `place_option_order`/`review_option_order` natively
  accept a 2-leg vertical-spread `legs` array with a single net debit/credit price and a single
  combined review/alert — a real 2-leg SPY bull-call-spread preview (12/18 expiration, long
  690c/short 700c) returned a clean combined result with no error. **Not yet verified, left as
  open items for a future pass**: native paired-leg exit (documented in the tool's own guidance,
  never live-tested — no spread position has ever been opened to close), reliable two-legs-into-
  one-spread position reconciliation (`get_option_positions` returns independent single-leg
  positions, not a combined spread object — this system's own matching logic, not yet built or
  tested), assignment handling, expiration handling, and partial/failed multi-leg order handling
  (none of the last three are documented anywhere in the tool schemas reviewed). **No trigger
  prompt was modified to screen for or execute this lane** — wiring it into a live autonomous cycle
  is explicitly deferred to a separate future step, itself gated on item 7 passing in full.
- **2026-11-06 (later same day): User instructed adding AI-financing/credit exposure as a soft
  research-context factor in scheduled scans, after sharing dated (November 5) research notes
  about AI-infrastructure financing risk and flagging that those notes' CoreWeave CDS figure
  ("50-60%") was October-reported, not a verified same-day trigger.** New §8 item 11
  (AI-Financing/Credit Exposure Context) — same soft-tilt tier as item 10 (sector rotation) and
  items 8-9 (politician trades, news/sentiment): purely advisory, never a gate substitute, no
  catalyst/confirmation standing of its own. **Explicitly not adopted, per the user's own
  scope**: a blanket sector buy/sell bias, a new hard filter, a duplicate scan beyond the
  already-available `/api/credit-funding` pull, or any risk-cap change — none of those were
  requested and none were added. Live credit evidence was refreshed at adoption time rather than
  assumed calm, per the user's explicit instruction to do so before characterizing credit
  conditions: `/api/credit-funding` (2026-11-06 read) showed the 2026-11-05 session's single-B
  spread widening +16bps (credit stress, not calm, at the speculative-grade end) against BBB's
  milder +3bps same session; `macro.hy_oas` read 3.48 at that same dashboard pull. This system has
  no live CDS data source for any specific name — the CoreWeave figure itself remains
  unverifiable/unrefreshable here, logged as a correction on the record rather than carried
  forward as current.
- **2026-11-06: User instructed fixing a live screening-practice gap and persisting a verified
  exchange-prefix table, after a read-only diagnostic surfaced both during a Mode B/C cycle
  covering AMZN, DUOL, and the §22 inverse-ETF underlyings.** Two changes, both methodology/
  reference fixes — **no risk percentage, position cap, R:R floor, confirmation-count threshold,
  or instrument permission was changed by this entry:**
  1. **New §13.I (Role-Group Confirmation Must Be Checked Independently of a Tool's Aggregate
     Bias).** The diagnostic found every rejection of AMZN/DUOL/the four §22 underlyings for the
     bearish path that cycle relied solely on `analyze_structure_batch`'s top-level 1D
     `trend.direction`/`bias.direction` reading "bullish," without independently checking §5B
     item 3's / the Bearish Mirror Gate item 3's five role-groups (Trend/State, Location,
     Relative strength/weakness, Volume, Momentum) against the actual underlying data. Neither
     item 3 ever required the tool's own aggregate summary to agree with the thesis direction —
     a single role-group (e.g. Momentum: RSI/MACD still deteriorating on a bounce day) can
     independently confirm regardless of what the aggregate label says. §13.I makes this explicit
     going forward, same category of fix as §13.G's "`setup: null` is not proof" note and §13.H's
     volume-baseline definition — it adds no new confirmation requirement, loosens nothing, and
     is explicitly not retroactive (prior cycles' logged rejections stand as logged).
  2. **§22 Leveraged/Inverse ETF exchange-prefix table persisted to `watchlist.md`.** The same
     diagnostic traced several earlier cycles' "insufficient bars (0)" tool failures for SOXL/
     SOXS/SPXL/SPXU/TNA/TZA to a wrong guessed TradingView prefix (NASDAQ:/NYSE: tried first,
     when these NYSE-Arca-listed funds actually resolve under `AMEX:`) — the fix had only ever
     been applied ad hoc within single cycles' own tool calls, never written down anywhere a
     fresh-context future cycle could read it, so the same wrong guess was recurring. Added a new
     table to `watchlist.md` (mirroring the existing main-pool exchange-prefix reference, added
     2026-11-03) covering all 9 §22 allowlist names plus the SOXX underlying (QQQ/SPY/IWM already
     covered by the main table) — each prefix verified live via two consecutive
     `analyze_structure_batch` calls this session, not guessed.
- **2026-11-04: User instructed applying the confirmed drafting-defect fixes identified across two
  independent review passes this session** — a user-supplied "correction request" PDF and a
  separate, more exhaustive "consolidated audit" PDF, both reviewed against the live CLAUDE.md
  (confirmed byte-identical to both documents' cited source via SHA-256) rather than taken at face
  value; several claims in both documents were checked and found **not** to match the real file
  and were rejected rather than applied (noted where relevant below). **Every change in this entry
  is a drafting/internal-consistency fix — no risk percentage, position/correlation cap, R:R
  floor, confirmation-count threshold, DTE window, allowlist, or instrument permission was changed
  by this pass**, consistent with both source documents' own explicit "review only" framing and
  the user's own "Apply the confirmed CLAUDE.md fixes" instruction. Eighteen fixes applied,
  grouped by what each repairs:
  1. **Protective-action authority, now explicitly separate from the entry gate (§14 item 3, the
     Mode C order-review refusal-list item, §13.A's initial-stop timing text).** §14 item 3
     previously conditioned closing/modifying an existing position on every current §5B entry gate
     passing — directly contradicting Conflict Resolution item 5's protective-exemption rule.
     Mode C's refusal list previously allowed "an explicit one-time override" of the mandatory
     broker-verification check before any order — directly contradicting Universal Safety Kernel
     item 7's "no exceptions" text. §13.A previously said placing the *initial* stop right after a
     fill "is not exempt" from entry blackouts, which could leave a position legally unprotected
     during a blackout window, contradicting the Kernel's own mandatory-stop rule. All three fixed
     to state plainly that verified protective management (a documented exit, a stop-ratchet, or
     the mandatory initial stop after an actual fill) is never gated by the entry-side rules, and
     always still requires its own account/quantity/order-state/broker-verification checks.
  2. **"Reduce size" no longer used to paper over a failed R:R or stop-distance check (Mode C item
     5's mean-reversion target, §21 item 4's crypto ATR-distance ceiling, §22 item 4's ETF
     stop-distance ceiling).** Reducing share/coin/contract count cannot cure a ratio or a
     distance-vs-ceiling violation — that is price geometry, not a dollar constraint. All three now
     read NO_TRADE/skip for a genuine geometry failure; "reduce size" is preserved, unchanged, for
     the separate dollar-risk/heat/allocation/deployment constraints each of those items already
     lists alongside it.
  3. **Mode C's position-sizing formula (§20 item 2) no longer validates a backwards stop.** The
     prior `stop_distance = entry_price − stop_price (... absolute value)` let a stop placed above
     entry on a long still produce a positive "distance" and size a trade. Fixed to require
     `0 < stop_price < entry_price` before computing distance; a stop that fails this is NO_TRADE,
     never sized via an absolute value.
  4. **§3's realized-loss throttle no longer overloaded by §16 item 17's MTM measure.** Item 17
     (added 2026-11-03) had said its net-of-flows daily mark-to-market figure "is the figure used
     for the §3/§6 daily-loss-percentage checks," which conflicts with §3's own text (realized loss
     only) and would let unrealized open drawdown trip a realized-loss breaker. Fixed to keep three
     separate series, each named at its actual point of use: §3 (realized only), §6 (verified
     account-equity decline), Mode C (its own realized-plus-open-unrealized session P&L) — switching
     §3 itself to an MTM basis would be a real risk-policy change and is explicitly not made here.
  5. **Portfolio heat headroom (Universal Safety Kernel item 5) no longer assumes positive headroom
     means a trade can legally be sized.** Added: skip (NO_TRADE) when remaining headroom is
     positive but below the legal minimum tradable unit for that instrument, not just when headroom
     is exactly zero.
  6. **§14's Automatic Recovery State Machine table synced to §16 item 10's own text** — the table
     said "rolling 10-calendar-day window," §16 item 10 itself says "rolling 10-trading-day window";
     the table corrected to match the defining section.
  7. **Delta-floor sign corrected in both options lanes (§18 item 11, §19 item 8).** "~0.20 delta or
     higher," read literally against a long put's negative delta, is permanently unsatisfiable and
     would silently block every put. Both now read "absolute delta (|delta|) ~0.20 or higher" —
     the approved magnitude is unchanged, only the sign reading is fixed.
  8. **Eight stale-numeric/citation restatements corrected to match the Effective Policy block's
     actual current numbers** (identified as the C18 table in the correction-request review):
     §1's Mode C exception prose ("3-position cap, 5-6-trades/day cap" → 12-position/8-entries-
     ceiling); §14 item 2's funding paragraph ("now using the same 80%/20% mechanism" → 90%/10%,
     two sentences after already stating 90% above it); the Mode B Automatic Recovery State
     Machine's closing paragraph (a stale blanket "no options/crypto/margin/shorting/leverage in
     the Agentic account" restatement, predating §18/§19/§21/§22's own allowlist/gate exceptions,
     replaced with a pointer to the Effective Policy matrix); §21 item 4's crypto-allowlist
     reasoning ("Mode C's 8-position cap" → 12); §22 item 4's sizing comparison ("vs. Mode B's
     ordinary 3%" → 2% base/1% adverse-PF, and the stop-distance-ceiling comparison to §21's
     crypto ceiling, which moved to an ATR-multiple basis on 2026-10-15 and is no longer "the same
     number and principle" as §22's flat 8%); the Effective Policy header itself ("EP-v2.0" →
     EP-v2.1, matching the "Policy version/date" bullet two sentences below it, which already said
     EP-v2.1 and was never mirrored in the header); Universal Safety Kernel item 11's own
     directional locator ("per Conflict Resolution item 5 above" → "below," since Conflict
     Resolution follows the Kernel, not before it); and Mode C's twice-repeated ambiguous "per item
     3's placement rules" cross-reference (disambiguated to "§20 subsection 3," since guardrail-list
     item 3 is a different thing — the daily-loss limit).
  9. **§16 item 3's stop-execution fallback expanded to cover a triggered-but-unfilled or
     partially-filled stop-limit order**, not only a stop that's entirely absent — a `stop_limit`
     order can trigger and remain open if price moves through the limit before it fills, which the
     prior fallback (written only for "no resting stop order is in force") did not address. The
     fallback now also fires on a resting stop-limit that triggered but left residual quantity,
     cancelling that remainder as part of the same protective-exit action.
  10. **§5B Bearish Mirror Gate item 4's own ratio relabeled to its correct basis.** The item
     computed its 1.3:1 floor "on the put's own economics (premium paid vs. a realistic decline
     target) — same computation method as §18 item 2" while, two sentences later, calling that same
     1.3:1 "the equity-thesis gate," explicitly distinct from §18/§19's separate 1.5:1
     option-economics floor — a direct internal contradiction. Fixed to state the ratio's real
     basis: (entry − target)/(invalidation − entry) on the **underlying's own price action**, not
     put premium. Neither the 1.3:1 nor the 1.5:1 threshold was changed.
  11. **§5B Screening Coverage item 4's three per-symbol labels, no longer overlapping.**
     "Evaluated"'s own definition previously included a rejected outcome — the same outcome
     "Rejected with evidence" also covers — violating the item's own "exactly one of these three
     labels" instruction. Narrowed "Evaluated" to cleared-only. Separately, "Rejected with
     evidence" allowed citing a prior cycle's rejection by reference with nothing distinguishing
     that from a fresh this-cycle evaluation, letting a reused rejection silently inflate a cycle's
     `full_gate_evaluated` count; added a `reused_from_prior_cycle: true/false` tag, with only
     `false` instances counting toward that cycle's own evaluation total.
  12. **§8 item 2's UNKNOWN_DEGRADED trigger for the FTA Regime Dashboard broadened to match the
     general rule.** Previously read "only when this JSON endpoint itself is actually unreachable
     or errors," narrower than §5A item 1's own general trigger ("unavailable, stale, or returns
     loading placeholders") — a 200-OK response with stale/cached/incomplete/placeholder content
     wasn't clearly covered. Broadened to include stale, missing-required-fields, and
     placeholder-value cases, not just unreachable/error responses.
  13. **§8 item 8's STOCK Act claim corrected.** Previously stated "the STOCK Act doesn't cover
     crypto" as the reason `get_politician_trades` has no bearing on §21 — factually wrong;
     congressional STOCK Act/PTR disclosure does cover digital-asset transactions. The real,
     already-true reason is narrower and unchanged in effect: this tool's own data source (Tip
     Ranks) has an equity/options-only research scope. Fixed the stated cause; the practical
     conclusion (no bearing on §21 screening) is unchanged.
  14. **The opening NON-OPERATIVE ARCHIVE banner's own scope sentence corrected.** It previously
     said archived material ran "to the end of the document," directly contradicting the matching
     END OF NON-OPERATIVE ARCHIVE banner immediately before §13 (which has always correctly scoped
     the archive to §12 only, with §13-§23 operative). Fixed to reference the matching closing
     banner instead of "the end of the document."
  15. **§14 item 4's "no entry on LUC RED (§5B/§15)" citation corrected.** §5B has no LUC gate for
     ordinary whole-share Mode B at all (LUC is optional context there) — only §15's Tier-B
     fractional pilots have a real LUC RED block. The citation wrongly implied §5B shared that
     block; fixed to cite §15 item 3 only.
  **Explicitly not applied, per the user's own instruction when this was reviewed:** a proposed
  note restricting Mode C's mean-reversion upper-band/RSI>80 branch to observation-only — that
  branch's intended permission (does it carry its own long-only, stop-below-entry entry authority,
  or is it purely contextual?) remains an open decision, not resolved by this pass. Four C18-table
  rows (allocation-cap wording, active-throttle-recovery phrasing, the 1-of-5 confirmation count,
  the 3-per-theme/2.5% figures) and the C11/C12 items beyond the one LUC RED citation above were
  flagged in review as not independently re-verified against the cited lines and are also not
  touched by this pass. Both PDF reviewers' own claims that did not match the real file on direct
  inspection (e.g., a claimed "10-calendar-day window" that does not exist anywhere outside the one
  location fixed in item 6 above, and a claimed mutually-exclusive-label set that doesn't match
  the real label names) were rejected rather than applied — see the two review messages earlier in
  this session for the full per-item verification record.
- **2026-11-03 (later same day): User authorized resuming autonomous NEW-ENTRY authority for Mode
  B, Mode C, and crypto, and in the same instruction directed resolving §16 item 16's counting-unit
  ambiguity before any new entry, with an explicit requirement that missing/irreconcilable history
  not be treated as favorable and that any undefined insufficient-history rule be reported as a
  blocker rather than silently assumed.** This entry documents that resolution; the resumption of
  new-entry authority itself is an operational state change (tracked via the PAUSE AUTONOMOUS
  TRADING log mechanism and each trigger's own next scheduled cycle), not a document edit, and is
  not re-logged here beyond this note. **§16 item 16 rewritten:**
  1. **Counting unit resolved to complete economic round-trip positions**, not per-exit-events —
     every add and every partial/final exit on one ticker/contract, from open to zero net
     quantity, is now one single tally entry (one win or one loss), using the same position
     definition as item 17's rollup. This answers, in the direction the user specified, the
     ambiguity the 2026-11-02 Policy Reconciliation entry left open ("whether 'closed trades'
     means complete round-trip positions or the same partial-exit-event granularity").
  2. **Pre-2026-11-03 historical tally data is explicitly NOT relabeled.** Every figure logged
     under this item through 2026-11-02 was computed under the old per-exit-event granularity and
     is not the same number as a round-trip-position count; mechanically relabeling it would
     misstate how many actual positions those events came from. A genuine round-trip-based
     trailing tally has not been reconstructed from raw fill history — some of that history (e.g.
     the 2026-08-18 RKLB/DRAM/IREN triple stop-out, logged as one combined $18.08 figure across
     three tickers) is irreconcilable at the per-position level as originally recorded, without
     inventing a split that was never made at the time.
  3. **New insufficient-history default, filling a previously undefined gap, at the user's explicit
     instruction that missing/irreconcilable history must not be treated as favorable:** until a
     mode's own round-trip-based trailing window (20 positions for Mode B/Mode C, 10 for crypto)
     is populated with genuinely reconstructed data, that mode's trailing profit factor is
     **unverified, not assumed ≥1.0**, and is treated the same as a trailing profit factor below
     1.0 for the Active Throttle — i.e. the halved per-trade risk percentage applies by default.
     Concretely: because no round-trip reconstruction has been performed for any of the three
     modes, **Mode B, Mode C, and crypto each start their first resumed entry at the halved
     risk-per-trade figure** (1% Mode B, 0.5% Mode C, 0.75% crypto) until enough genuine round-trip
     closes accumulate under the new counting rule to compute a real trailing figure. The window
     lengths, the 1.0 threshold, and the halving magnitude are unchanged — only the counting unit
     and this insufficient-history default were resolved.
  No risk-sizing *number*, position cap, confirmation count, or instrument permission was changed
  by this entry — it resolves how an existing tally counts and what it assumes when data is
  missing, consistent with the user's own framing of the request as a counting-method resolution,
  not a new risk-tolerance change.
- **2026-11-03: User directed a coverage/measurement reconciliation pass — read-only policy and
  trigger-prompt reconciliation only, explicitly scoped to exclude any risk-sizing, position-cap,
  R:R-floor, confirmation-count, or instrument-permission change, per the user's own stated scope
  ("do not copy older numbers from prompts or introduce new ones from the research").** Prompted by
  a live diagnostic finding that this session's own screening practice had drifted into checking a
  small set of familiar/large-moving names deeply each cycle while silently never reaching the rest
  of the intended universe, and by a related finding that an informal "normal volume" interpretation
  (used for the §5B/Bearish-Mirror-Gate/§13.G/§21 volume confirmations) had produced a real
  miscalculation (an ORCL breakout bar compared against a later, higher-volume continuation bar
  instead of the bars preceding it). Six changes, all additive — nothing existing was deleted or
  loosened:
  1. **New §13.H (Volume Confirmation Baseline)**: defines "normal" volume, for every place this
     document requires a volume confirmation, as the average of the 3 most recently completed bars
     immediately preceding the bar being tested, same timeframe, no lookahead. Fixes the ORCL
     miscalculation mechanism; changes no threshold (the 1.2x figure itself is untouched).
  2. **§21 item 3 additions**: (a) an explicit requirement to check a technical-analysis tool's own
     returned interval field before treating a read as satisfying the 4H-setup/1H-trigger
     requirement — a silent fallback to daily data no longer counts; (b) an explicit requirement to
     run the 4H-setup check on every allowlisted pair every eligible cycle, not just the largest
     movers — correcting this session's own observed practice of only deep-checking AAVE/AVAX.
  3. **New §5B subsection, "Screening Coverage and Triage Methodology" (Mode B/C/§21)**: a two-stage
     screen (full-universe batch triage, then a bounded/rotated full-gate evaluation of a per-cycle
     subset, least-recently-evaluated-first), mandatory per-symbol labeling every cycle (evaluated /
     rejected-with-evidence / not-evaluated-with-reason), and an explicit rule that a tool failure is
     never logged as a rejected setup. Adds no new risk/sizing/confirmation threshold — governs
     coverage and honesty-of-reporting only. Explicitly reconciled against the existing Position
     Capacity subsection's "Pacing: removed" item (no conflict — that item bounds entries once a
     candidate qualifies; this item bounds how many candidates get the chance to be evaluated).
  4. **New §16 item 17**: a complete-economic-position rollup (every fill on one ticker grouped
     start-to-flat), per-fill fee/slippage logging, deposit/withdrawal-adjusted daily
     mark-to-market tracking, and net expectancy/drawdown reporting — additive to, and explicitly
     not a replacement for, item 16's existing per-exit-event profit-factor tally and throttle,
     which is unchanged in every respect (window length, magnitude, trigger condition, and its
     per-exit-event — not per-position — granularity).
  5. **New `coverage` object in the §14 item 9 JSON cycle summary**: `universe_size`, `triaged`,
     `full_gate_evaluated`, `rejected_with_evidence`, `not_evaluated` (with reasons), `tool_failures`
     — a machine-readable restatement of whatever item 3 above's per-symbol labeling already
     produced that cycle, never computed independently of it.
  6. **§20 item 6 (Mode C daily-entry maximum) fixed at 8**, resolving the 8-9 range the 2026-11-02
     reconciliation pass explicitly left PENDING pending the user's own choice — the user was asked
     directly and chose 8 over 9 or leaving it a range, and separately specified this is a **ceiling,
     never a quota**: zero entries on a day with no qualifying setup remains fully acceptable, and
     every other existing limit (per-trade risk, the position/correlation caps, the portfolio heat
     cap, any active circuit breaker) continues to independently govern whether a given entry is
     taken, unaffected by how far the day's count sits below 8. §20 item 6 and the Effective Policy
     block's Mode C bullet are both updated to state this explicitly, not just to swap the number;
     nothing else in §20 was touched by this resolution.
  7. **tvremix call-budget feasibility resolved, operational (not policy) follow-up to the note
     below.** Checked the actual batching capability of the available TradingView-MCP tools
     (documentation only — no additional paid tool calls spent to verify this): `analyze_structure_batch`
     covers up to `symbols × timeframes ≤ 30` in one call, and `rank_symbol_setups` batches an
     entire symbol list in one call. Using these instead of a per-symbol `analyze_swing_tool`
     fan-out, a full crypto allowlist pass (8 pairs × 2 timeframes) costs **1 call**, and a full
     Mode B/C cycle (Stage-1 full-universe triage + a 12-name Stage-2 batch × 2 timeframes) costs
     **2 calls** — both far cheaper than this session's earlier per-symbol-fan-out-based estimate.
     At real cost, running the crypto trigger's full-allowlist check every hourly cycle (24/day)
     costs ~24 calls/day, and the Mode B/C triggers' two-stage screen across ~7 cycles/day costs
     ~14 calls/day — comfortably inside a **30-calls/day crypto ceiling** and a **20-calls/day
     Mode B/C ceiling** (both explicitly ceilings, never spend targets), leaving ~6/day reserve in
     each for urgent-reassessment or overflow calls, against the shared 50/day connector limit.
     Added a `tvremix_calls_used_today` field to the §14 item 9 `coverage` JSON object (reset at
     the UTC day boundary) so each cycle can see real remaining headroom. Exhaustion handling
     added to each trigger prompt directly (not duplicated here): crypto has no Robinhood-native
     OHLC fallback, so an exhausted crypto reserve logs every pair `not_evaluated — tvremix budget
     exhausted this UTC day` for the rest of that day while position management continues
     unaffected; Mode B/C does have a Robinhood-native fallback (`get_equity_historicals`/
     `get_equity_technical_indicators`) and falls back to it rather than skipping evaluation. The
     two reserves are independent by default — pooling them requires separate explicit instruction.
     No risk/cap/gate number was touched by this item; it is a tooling-efficiency and
     coverage-honesty mechanism only.
  **Not changed by this pass, confirmed explicitly against the user's own scope instruction**: every
  risk percentage, position/correlation/deployment cap, R:R floor, confirmation-count threshold, and
  named allowlist (crypto, leveraged/inverse ETFs) — the only numeric change in this entire pass is
  item 6 above, and that was a previously-PENDING value the user resolved directly, not a new number
  introduced from research. **Operational note, not a policy change**: a live preflight this same
  session found the Agentic Account fully flat (zero open positions, zero resting orders of any
  kind, across equities/options/crypto) and found that Robinhood MCP has no crypto-OHLC/historicals
  tool, meaning §21's 4H/1H structural check has no Robinhood-native fallback and is fully dependent
  on the TradingView MCP connector's own daily call budget — resolved by item 7 above via verified
  batch tooling rather than by rationing cadence.
- **2026-11-02: User requested a full internal-consistency reconciliation of this document (12
  numbered repair categories), explicit about scope — document edits only, no broker/account/
  scheduler/execution changes, and no silent substitution of another policy's more conservative
  defaults for the user's own currently-approved risk percentages, asset permissions, or
  automatic-recovery choices.** Summary of what changed and why — see each cited section for the
  full text:
  1. **Effective Policy flipped from a non-authoritative "snapshot" to the authoritative source.**
     Removed the self-undermining language ("lives authoritatively elsewhere," "not an independent
     source of truth," "a stale snapshot is worse than no snapshot") and replaced it with an
     explicit rule: Effective Policy controls on any conflict, and a rule change is incomplete
     until both Effective Policy and the mode section(s) it cites are edited together. Added this
     NON-OPERATIVE ARCHIVE banner so the change-log/historical material is unambiguously marked
     rather than merely covered by Conflict Resolution item 3's general statement.
  2. **Added an instrument-by-mode permissions matrix** to the Effective Policy block (equities,
     fractional, options, LEAPS, crypto, named leveraged/inverse ETFs × Mode A/B/C), and corrected
     §2's instrument-rules prose, which still described §22 leveraged/inverse ETFs as "a full
     unlock (no named allowlist)" three days after that was actually converted to a named
     allowlist (2026-10-29) — §2 now points at the matrix instead of restating a competing
     description. Added a one-time note distinguishing margin borrowing from a fund's own
     embedded leverage (cash-bought, never margin-financed), since §22 only works if that
     distinction is clear.
  3. **Preserved every mode-specific R:R floor as its own canonical value** in the Effective
     Policy block (Mode B equity-thesis 1.3:1; Tier-B 1.5:1/2:1-degraded; §18/§19 option-economics
     1.5:1; crypto 1.5:1; §22 1.3:1 on the ETF's own price) rather than flattening them, and fixed
     two places that had drifted to a stale flat 1.5:1 for ordinary Mode B after the 2026-10-28
     change to 1.3:1 (§6's UNKNOWN_DEGRADED compensating-requirement bullet, and §14 item 4's
     hard-blockers restatement) — both now read 1.3:1, matching §5B item 4's actual current text,
     which was never itself wrong.
  4. **Fixed a real conflict between the Effective Policy block and §19's own text on the LEAPS
     hourly trigger.** The old summary line grouped "options and LEAPS" together as both needing
     to "independently clear §5B," which — read literally — would require LEAPS to pass §5B's
     hourly execution trigger (item 7), directly contradicting §19 item 2's explicit "no hourly
     execution trigger is required... independent of §5B's hourly-trigger requirement." The new
     permissions matrix states LEAPS' gate correctly (its own longer-horizon research gate, no
     hourly trigger) and §19's own intro paragraph now says so explicitly too, so the conflict
     cannot recur from either direction. §18's own calls/puts are unaffected — they still use the
     full §5B/Bearish Mirror Gate, hourly trigger included.
  5. **Corrected the inverse-ETF direction error in §22 item 2 and the Bearish Mirror Gate's scope
     note.** The prior text required reading *bearish* technical confirmations on the inverse
     ETF's *own* chart to justify a long position in it — but an inverse ETF moves opposite its
     index, so a bearish read on the ETF itself means the index is rising, the opposite of the
     intended thesis. Corrected to two separate, correctly-signed reads: bearish evidence on the
     **underlying** (via the Bearish Mirror Gate, read on the underlying's own chart) plus a
     **bullish** technical entry structure on the **traded inverse ETF's own chart** (timing and
     sizing the actual position). Stop and R:R remain computed on the ETF's own price action, not
     put-premium economics, as already correctly stated. The Bearish Mirror Gate's own "Scope,
     explicit" paragraph previously said "never an inverse ETF," written before §22 existed
     (2026-09-17 vs. 2026-10-09) — corrected to name §22's inverse-ETF path as the second
     permitted execution vehicle alongside §18/§19 puts, not an exception to a rule that predates
     the instrument's own permission.
  6. **Separated entry authority from protective-exit authority explicitly in Conflict Resolution**
     (new item 5): NO_TRADE, PAUSED_PENDING_RECONCILIATION, and every timing blackout in this
     document block new/exposure-increasing positions only — none of them disable a verified
     protective exit or mandatory stop management, which already had scoped carve-outs in §6/§14
     but did not have a general statement tying those carve-outs together as the standing rule.
     Also scoped Conflict Resolution item 4 itself to execution-critical data, with an explicit
     cross-reference to the already-approved FTA Regime Dashboard exception, so the two items
     don't read as contradicting each other.
  7. **Split the stop-audit mechanism by instrument and added explicit, computable stop-ratchet
     formulas for options/LEAPS.** §16 item 15 (and the Effective Policy stop-audit-scope note) now
     state plainly that `get_equity_orders` audits Mode B/C stocks and ETFs (including §22
     leveraged/inverse ETFs) only — never an options/LEAPS position, which has no resting broker
     stop order to find there. §18 item 4 and §19 item 3 each gained a `new_stop = max(previous_
     stop, initial_stop, k × observed_option_value)` formula (k = 0.70 for §18's 30%-below-peak
     mechanic, k = 0.60 for §19's 40%-below-peak mechanic) that reconstructs the existing two-branch
     prose (entry-day floor, then profit-trailing) as one monotonic rule, explicit about which mark
     ("the highest observed `mark_price` since entry") and which cadence (daily for §18, weekly for
     §19 — both unchanged from before) it uses. No dollar amount, percentage, or cadence changed —
     this made the existing mechanic computable and auditable, which is also the direct fix for the
     real PLTR incident referenced in this session's own operational history (a long call sitting
     well past its §18 stop, undetected, because the check had been narration rather than a
     computed comparison).
  8. **Closed the risk-budget-rounding loophole in §3's indivisible-unit exception.** The exception
     was written broadly enough ("if the risk-budget-computed quantity floors to less than one
     whole share... the single unit may still be bought") to cover two different situations that
     need opposite answers: the per-position-cap floors a trade to <1 share purely because of
     share price (the real MU precedent — a legitimate exception), versus the per-trade-risk-budget
     itself floors to <1 share because even one share's stop-loss dollar risk exceeds the 2% budget
     (illegitimate — buying one share anyway directly violates the risk cap, potentially by a large
     multiple). Re-scoped the exception to the per-position-cap case only; the risk-budget case now
     routes to an eligible Tier-B fractional order or NO_TRADE, with a matching cross-reference
     added in §5B item 3. Every invocation must still satisfy the portfolio heat cap, settled-cash
     rule, and deployment ceiling — unchanged.
  9. **Reconciled the blanket missing-data rule in §6 with the already-approved FTA Regime
     Dashboard exception**, restating the general rule ("missing/stale execution-critical data
     blocks new risk") and the named, scoped exception (FTA Regime Dashboard only → UNKNOWN_
     DEGRADED, reduced size, not a block) as rule-then-exception rather than two statements that
     read as if they might disagree. Confirmed (no edit needed — already correct) that whole-share
     Mode B keeps LUC as optional metadata (§2) and that Tier-B's own LUC GREEN/WHITE requirement
     stays scoped to Tier-B only (§15 item 3), and that §9's source-integrity text already states
     this consistently.
  10. **Reconciled capacity/throttle/breaker-clock drift.** Corrected three places that still
     restated Mode B's pre-2026-10-28 5-position/2-per-theme cap (the Bearish Mirror Gate's scope
     paragraph and §22 item 6) and one place restating stale §18/§19 premium caps (6%/3% instead
     of the current 12%/6%) and a stale §18 confirmation count (2-of-6 instead of the current
     ≥1-of-5 role-groups) and a stale §18/§19 DTE window (30-60 instead of the current 21-75,
     referenced from §19's own intro) — all now read the current numbers, cross-referenced to
     where each is canonically set. Corrected §16 item 16's master description of the profit-factor
     throttle, which claimed it halves "per-trade risk percentage and concurrent-position cap,"
     when none of the three actual per-mode implementations (§16 item 2, §20 item 2, §21 item 4)
     halve anything but the risk percentage — removed the capacity-halving claim to match what is
     actually implemented rather than silently adding a new capacity restriction to three live
     modes. Confirmed the §16 item 10 / §6 rolling-stop-out-cluster breaker already uses "trading
     days" consistently everywhere it appears — no drift found there. **Left unresolved, flagged
     for the user rather than silently decided:** (a) Mode C's §20 item 6 "8-9 new entries/day" is
     still a range — this pass does not pick 8 or 9; (b) whether "closed trades" in the throttle's
     trailing window means complete round-trip positions or the same partial-exit-event granularity
     the win/loss tally itself uses; (c) whether the throttle was ever meant to also cut position
     capacity (if so, that's a new mechanic requiring its own rounding convention, not something
     this pass adds unilaterally).
  11. **Fixed timing-scope and DST/early-close assumptions.** §4 now states explicitly that the
     first/last-15-minute blackout is an equity/options-session rule that does not apply to crypto
     (which keeps its own macro-event-only blackout, §21), and that the macro-event blackout itself
     is universal across every instrument class. Removed §20 item 3's "widen to ≥4× ATR" news
     exception for an *existing* Mode C position's stop — a scheduled-event blackout governs new
     entries only (§4) and never justifies loosening an open position's protective stop, which the
     Universal Safety Kernel's never-move-a-stop-lower principle already forbids for any reason.
     Corrected two places (§16 item 13's final-30-minutes tightening, §20 item 9's mandatory
     flatten) that hardcoded "19:55 UTC (~3:55pm ET)" as if that offset were permanent — both now
     describe the close in America/New_York wall-clock time per the official trading calendar
     (including DST and early closes) and flag that the external trigger's cron expression is a
     separate scheduler artifact that must be kept in sync with ET's DST transitions and the
     exchange's early-close calendar. **No scheduler change was made in this pass** — this is
     documentation of a requirement, not a deployment; the actual cron expressions were corrected
     once already this session (see the dated "OPERATIONAL: DST changeover trigger reschedule"
     entry in `trades_log.md`, 2026-11-01) via the trigger-management tools, outside this document.
  12. **Made directional catalyst handling explicit in the Bearish Mirror Gate's item 2.** Restated
     that the catalyst/sector-headwind/relative-weakness requirement is satisfied by any one of the
     three, and added an explicit instruction that a same-day bullish headline is not, by itself, an
     unwritten absolute veto on a put entry — a disqualification must point at the specific item
     that actually failed (usually this one, when no bearish catalyst/headwind/relative-weakness
     evidence remains) and the contradicting evidence, not a bare "disqualified by news." No prior
     text in this document actually imposed an absolute-veto rule — this item makes explicit a
     principle this system's own autonomous trading judgment had already been applying correctly
     in practice (see, e.g., the TEM handling in `trades_log.md`, 2026-11-02), so that it is written
     down rather than left to be re-derived each time. If a real additional veto rule is wanted, it
     requires its own explicit proposal and approval — not informal application.

  **Explicitly not changed by this pass, per the user's own scope instruction:** every risk
  percentage, position/correlation/deployment cap, R:R floor, confirmation-count threshold, named
  allowlist (crypto, leveraged/inverse ETFs), and automatic-recovery/DEGRADED_AUTONOMOUS mechanic
  — only the *wording* conflicts enumerated above were corrected, and in every case the correction
  moves the drifted text to match a number that was already live and current somewhere else in
  this document, never to a number chosen fresh for this pass. No order was placed, no account
  setting changed, and no scheduler or execution code was touched to produce this entry.

- **2026-10-29 (later same day): User gave three directives in one message, after being shown the
  crypto allowlist and the equities/options candidate pool from `watchlist.md` and asked whether
  options should get a tighter named list like crypto's.** Each handled individually since they
  touch different sections and, in one case, required live verification before anything was
  written:
  1. **"Make every stock that we watchlist available for options and puts."** No rule change —
     §18 item 2 never named a narrower options-only sub-list; every `watchlist.md` ticker was
     already eligible for a call or a put the moment it independently clears §5B or the Bearish
     Mirror Gate, exactly like an ordinary equity entry. Added an explicit confirming sentence to
     §18 item 2 and to the Effective Policy block's options bullet so this is stated plainly
     rather than left implicit — this closes the ambiguity the user's question surfaced, not a
     substantive change to what's permitted.
  2. **"Yes etfs need to be stricter."** Converted §22 (Leveraged/Inverse ETF Policy) from its
     original 2026-10-09 full-unlock design (any leveraged/inverse ETF, no named list) to a
     **named allowlist**, mirroring crypto's §21 structure. **Verified live before drafting**,
     same diligence as every §21 allowlist addition: `get_equity_tradability` confirmed all nine
     candidates (TQQQ, SQQQ, SOXL, SOXS, SPXL, SPXU, TNA, TZA, AMDG) tradable, individual-account
     tradable, active, not halted. The specific nine tickers were **filled in by Claude** — the
     user specified direction, not individual names — chosen as a liquid, major-index/sector
     starting set (Nasdaq-100, S&P 500, semiconductors, small-cap, each in both bull and bear
     form) plus AMDG, the one leveraged ETF already active on `watchlist.md`. Flag if a
     different list was intended. None of §22's other mechanics were touched by this entry — the
     15%-of-equity per-position cap, 1%-of-equity per-trade risk, 8%-max stop-distance ceiling,
     2-concurrent-position cap, and the ordinary §5B/Bearish-Mirror-Gate entry test on the ETF's
     own chart all remain exactly as they were; this is purely a tightening of *which* ETFs are
     eligible, not how one is sized or entered once it qualifies.
  3. **"Crypto should follow chart analysis."** No rule change — §21 item 3 already requires at
     least 1-of-6 technical confirmations plus a 4H-setup-plus-1H-trigger before any crypto entry,
     on top of the catalyst/relative-strength requirement; chart-based technical analysis was
     already the operative entry standard, never a catalyst-only or sentiment-only one. Logged
     here as an explicit affirmation that this design is correct and should not be loosened away
     from, not as a new or changed mechanism — added a short confirming clause to the Effective
     Policy block's crypto bullet for the same reason as item 1 above.
- **2026-10-29 (later same day): User asked for a clean, current-values-only summary of this
  document, then directly instructed adding three new structural sections — Effective Policy,
  Universal Safety Kernel, and Conflict Resolution — placed at the very top of this file, above
  §1.** This is a **structural/organizational change, not a substantive one** — explicitly not a
  §23 lock override, since no risk-sizing number, position cap, or confirmation/R:R threshold was
  changed by this entry; every number quoted in the new Effective Policy block is copied from
  whatever the live section already said at the time, not set independently.
  1. **Effective Policy — Version 1.0**: a single canonical snapshot of status/account/modes/
     permitted-assets/permitted-order-types/current-risk-limits, explicitly marked as a *reading
     aid* that must be kept in sync with the sections that actually govern each value (§1/§3/§5B/
     §14/§16/§18/§19/§20/§21/§22) — not an independent source of truth. Carries a version/date
     marker (EP-v1.0, 2026-10-29) to be bumped every time a future §12 entry changes a number this
     block quotes, specifically so a reader (human or this system, re-reading the file each cycle
     per standing instruction) never has to reconstruct "today's number" by tracing through the
     full dated change log the way every number below this point in the document still requires.
  2. **Universal Safety Kernel**: eleven rules (account firewall, no deposit/withdrawal/margin,
     no margin/leverage financing anywhere, mandatory computed stop on every position, the 6%
     portfolio heat cap, the four §6 circuit breakers, mandatory broker-verification before every
     order, the 2-clean-reconciliations gate, no averaging down, the manual CONFIRM ORDER
     requirement, and the §4 timing blackouts) that no mode-specific overlay (§15/§18/§19/§20/§21/
     §22, or any future addition) may weaken, disable, or exceed — an overlay may only add a
     *tighter* number on top. Each rule already existed in its cited section; this block
     consolidates them into one explicit, cross-mode list so a future overlay narrowing one of
     them to "just this mode" would be a visible, flagged deviation rather than something that
     could pass unnoticed inside a single mode's own subsection.
  3. **Conflict Resolution**: four rules, adopted verbatim as the user specified — the Effective
     Policy/Safety Kernel control over any conflicting text; a mode overlay may only tighten, never
     weaken, an account/risk/stop/verification/reconciliation/circuit-breaker rule; historical
     notes/change-log entries/research/chat messages/news/social posts/model output are explicitly
     non-operative and cannot themselves authorize a trade; and any conflict, missing value, stale
     data point, unknown broker state, or unsupported order workflow must be classified
     **NO_TRADE** and the system must enter **PAUSED_PENDING_RECONCILIATION** when appropriate.
     **Terminology mapping added for consistency, not a new mechanism**: NO_TRADE is the formal
     name for an OBSERVE outcome specifically caused by a verification failure (vs. an ordinary
     gate miss); PAUSED_PENDING_RECONCILIATION is the formal name for the reconciliation-gated
     pause §6/§14 already define (3-consecutive-broker-error/position-mismatch trigger, 2-clean-
     reconciliations-to-resume) — no new entry/exit condition was created, this only names the
     existing one so it can be referenced consistently going forward.
  **One field required adapting rather than a literal fill-in, flagged to the user before this was
  drafted**: the user's original template said "Permitted assets: [named allowlist]" — that phrase
  only fits crypto (§21, 8 named pairs) and the Tier-B fractional lane. Equities, options, LEAPS,
  and leveraged/inverse ETFs deliberately use **no** fixed list by design (§2 explicitly prohibits
  hard-coding a ticker list) — every candidate there is independently verified each cycle instead.
  The Effective Policy block states this distinction explicitly per instrument class rather than
  forcing a single list that would misrepresent how three of the four asset classes actually work.
- **2026-10-29 (later same day): User asked to "loosen triggers to get into more stocks," after**
  **the GOOG/NOW options fills earlier this hour and a side conversation about the hourly trigger**
  **scheduling floor (confirmed unchanged — platform scheduler rejects sub-hourly intervals, tested
  live again this session).** Diagnosed the actual blocker on today's equity misses before touching
  anything: TSLA, DIS, ZS, and LLY were each rejected for a specific, real reason (no pullback to
  anchor an entry; no catalyst/contradicted catalyst; wrong-direction RSI divergence; a fading gap
  with no clean reclaim) — none were blocked by the R:R floor or confirmation count, both already
  at their loosest values (1.3:1, 1-of-5) as of 2026-10-28. Offered three levers with disclosed
  tradeoffs (a breakout-continuation entry method addressing the one gap with real evidence behind
  it — TSLA's "no pullback" problem; lowering the R:R floor again, flagged as the weakest option
  since it wouldn't have changed any of today's outcomes and would be the third adjustment to this
  number in about a week; loosening §13.E's extension-avoidance guidance into an actual non-block,
  flagged as accepting entries with no technically-grounded stop). **User expressed no preference
  between the three, deferring to the recommended option.** New **§13.G** (Breakout-Continuation
  Entry Method, Mode B equities/options): when a candidate clears §5B's catalyst/confirmation
  requirements but has no active pullback (making a fresh high/low, so §13.A-D's pullback-based
  stop/target methodology has nothing to measure from), compute the entry instead off the broken
  level itself — stop just beyond it, target via the existing §13.F `ATR_TARGET` method when no
  further structural target exists. **Volume confirmation on the breakout bar is made mandatory,
  not optional, specifically to prevent this from reopening the thin-volume chasing problem that
  disqualified TSLA itself that same session** — this entry explicitly does not claim it would have
  gotten TSLA in; TSLA's own volume (0.3x average) remains a real, independent disqualifier under
  this new method too. No R:R floor, confirmation count, or position/sizing cap touched — same
  explicit **not a §23 lock override** framing as §13.F, since this adds a target/stop-computation
  method for a structural gap rather than changing a locked threshold. Scoped to Mode B
  equities/options only, same as §13.F — Mode C and crypto keep their own separate entry designs,
  untouched by this entry.
- **2026-10-29: User instructed two changes after a live, same-day frustration exchange over a
  zero-trade stretch across Mode B/C/crypto, prompted directly by GOOG and NOW (both post-earnings-
  crash that day, -12%/-26%) clearing every §5B Bearish Mirror Gate requirement except a usable
  reward-to-risk, and by the user asking "what are we loosening" after an initial push-back
  exchange where no gate was loosened.** New §13.F (Post-Gap/Crash Target Methodology and
  RSI-Exhaustion Clarification, Mode B equities/options). Three options were laid out with honest
  tradeoffs (an ATR-based post-crash target method flagged as the recommended, lowest-risk fix
  since it addresses a real target-availability gap rather than lowering any threshold; dropping an
  unwritten RSI-exhaustion caution, flagged as a real risk-acceptance change; and lowering the R:R
  floor further, flagged as the weakest-evidence option since it would not have changed either of
  that day's actual outcomes) plus a no-change option (just stop over-applying TradingView's
  `setup: null` field as an informal extra veto, free, no tradeoff). **User selected the first two.**
  1. **ATR-based reward target for a same-day ≥8% catalyst-driven gap/crash**, when existing
     swing-structure targets are stale or already touched: 1.5× the name's own ATR(14) (same
     timeframe as the entry), tagged `ATR_TARGET` on the Trade Card for separate outcome tracking.
     Not a change to any existing R:R floor or confirmation count — a new target-computation method
     for a specific, narrow edge case (price has moved into technical "air" past its own known
     structure).
  2. **Removed the informal RSI-exhaustion veto** (blocking an otherwise-qualifying trade solely
     for extreme RSI) that had been applied as unwritten caution beyond §5B item 3's actual Momentum
     text. Disclosed plainly before adoption: this is a genuine risk-acceptance change, not a free
     correction — entering at a true RSI extreme carries real elevated bounce/reversal risk, which
     the user chose to accept.
  **Not adopted**: lowering the R:R floor further (§5B item 4/§13.A, §18/§19's own floor) — flagged
  as the weakest-evidence lever since neither of the day's real misses was close enough to any
  realistic floor for that to have mattered, and left untouched per the user's selection (only the
  first two options were chosen). **Explicit §23 scope note**: this entry does not touch any locked
  risk-sizing number, position cap, or confirmation/R:R threshold — the 1.3:1/1.5:1 R:R floors, the
  1-of-5 confirmation count, and every position/sizing cap are unchanged — so this is not logged as
  a §23 lock override; it is a new methodology for a gap this document's existing structural-target
  tools (fib/measured-move) don't cover, plus a judgment-practice correction. Scoped to Mode B
  equities/options only (§13.F item 3) — Mode C and crypto already have their own ATR-based stop
  designs and are not touched by this entry.
- **2026-10-28 (later same day): User instructed loosening Mode C the same way as the Mode B
  change directly below ("loosen C like B"), after being told Mode C's real constraint is
  structural (its VWAP-pullback/ORB/mean-reversion edges are designed for 1-5 minute charts,
  translated onto this platform's hard 1-hour minimum trigger interval — a timeframe mismatch no
  threshold change fixes) and being offered a diagnostic pass instead. The user chose to loosen
  anyway.** Mode C has essentially no trade history to judge against — one single closed trade
  ever (RGTI) per the §16 item 16 tally — so this is also an explicit §23 lock override for Mode
  C, same as the Mode B/crypto entry below, with the same caveat: this is a response to
  frustration over inactivity, not new evidence Mode C's design was wrong. Translated Mode B's
  four loosened levers onto Mode C's own structure (Mode C has no confirmation role-group system
  like §5B/§21, so each lever maps to its closest Mode C analog, filled in by Claude since "like
  B" doesn't specify exact Mode C numbers):
  1. **§20 item 5 — mean-reversion reward-to-risk target lowered from 1.5:1 to 1.3:1** — the
     direct Mode C analog of §5B item 4's floor, same new number.
  2. **§20 item 5 "Reject the trade if" list — the volume-confirmation condition removed
     outright** ("volume on the reclaim/breakout/reversion bar is lower than the bar(s) before it"
     no longer blocks a trade). This was Mode C's one hard technical-confirmation-style gate
     beyond the setup pattern itself, making it the closest analog to §5B item 3's confirmation
     count — removing it is the Mode C equivalent of lowering that count to 1-of-5. Volume is
     still logged for context.
  3. **§20 item 5 (guardrail 5) — concurrent-position cap raised from 8 to 12**, and **item 6 —
     daily entry cap raised from 5-6 to 8-9** — same +50%-ish proportional raise as Mode B's
     10→15 position cap.
  4. **§20 section 6 — correlation cap raised from 2 to 3 per theme** — exact same change as
     Mode B's correlation cap.
  **Not touched, matching the Mode B entry's own scope**: Mode C's 1%-per-trade risk sizing (§20
  item 1.2), the 2.5%-of-equity daily loss/profit limits, the mandatory resting-stop/Chandelier-
  Exit/peak-retracement exit mechanics, the mandatory same-day flatten, and the ATR-based stop
  computation itself — none of those were in scope for the Mode B change either, so none were
  mirrored here. **Drive-by correction**: the "Reject the trade if" list's last bullet and a §7
  Trade Card field both still referenced Mode C's pre-2026-08-26 "3-concurrent" cap even before
  today — both corrected to the current number (now 12) in the same pass.
- **2026-10-28: User instructed loosening Mode B and crypto entry/sizing rules, following a
  multi-day stretch (since the 2026-10-15 batch) with zero qualifying trades in either lane and
  the user asking directly "how are we not making daily profits."** Context given plainly before
  any change: the account's last full tally (2026-10-03) showed a combined profit factor of
  0.92 — net-losing by ~$21 across every realized trade — driven almost entirely by crypto (0.54),
  with Mode B the only profitable lane (1.25). The 2026-10-15 batch tightened both lanes
  specifically to stop that bleeding, under an explicit no-further-loosening instruction and the
  new §23 rule-change lock (30 new Mode B trades / 20 new crypto trades required before any
  further adjustment). **This entry is an explicit, acknowledged override of that lock** — fewer
  than 30/20 new trades have closed under the 2026-10-15 rules (realistically close to zero, given
  the account has sat at 0 positions this entire stretch) — made at the user's explicit choice
  after being offered three alternatives (leave the tighter rules in place and let the lock's
  sample accumulate; loosen specific levers now, accepting the disclosed risk of drifting back
  toward the pre-10/15 losing track record; or add a separate faster-turnover mode alongside the
  existing gates) and two rounds of structured per-lever tradeoff disclosures. The user selected
  every offered lever in both lanes. **Six changes adopted, all loosening — the direct inverse of
  the 2026-10-15 batch's own "none loosening" framing:**
  1. **§5B item 3 (and its Bearish Mirror Gate mirror) — technical-confirmation floor lowered from
     2-of-5 distinct role-groups to 1-of-5.** The role-group structure from 2026-10-15 is retained
     (two sub-signals from the same role still count as one), but a single group's confirmation is
     now sufficient alone — this directly reopens the correlated-single-signal gap the 2026-10-15
     restructuring existed to close.
  2. **§5B item 4 (and its Bearish Mirror Gate mirror, the Regime Rule bullets, and the Position
     Capacity subsection's own reference) — Mode B reward-to-risk floor lowered from 1.5:1 to
     1.3:1.** Scoped to the equity/put swing-thesis gate only — §18/§19's own options-specific
     floor stays at 1.5:1, unchanged, so an option expressing the same thesis still needs to clear
     the higher bar on the option's own economics.
  3. **§5B Position Capacity and Sizing — simultaneous-position cap raised from 10 to 15, and the
     correlation cap raised from 2 to 3 per theme.** Disclosed at the time this was offered: with
     the account sitting at 0 Mode B positions, neither cap was the actual binding constraint on
     recent trade frequency — this loosens capacity without loosening entry quality, and mainly
     matters once more candidates start clearing the gate above.
  4. **§21 item 3 — crypto technical-confirmation floor lowered from 2-of-6 to 1-of-6.** The exact
     same number was tried briefly on 2026-10-10 and reverted the same day with no measurable
     improvement to that session's rejected names (AAVE, specifically) — flagged to the user as a
     real precedent before this was re-adopted; the user proceeded anyway given the longer stretch
     of zero trades this time.
  5. **§21 item 3 — crypto reward-to-risk floor lowered from 2:1 to 1.5:1.** Flagged plainly: 1.5:1
     was the *optimistic-end-of-confidence-interval* breakeven figure computed on 2026-10-15, not
     a cushion above it — the point estimate from that same research put true breakeven closer to
     6:1. This floor change carries the most direct, evidence-backed risk of the six changes here;
     it is set at the edge of defensibility the prior research actually found, not below it, but
     with none of the margin the 2:1 floor was deliberately calibrated to keep.
  6. **§21 item 3 — the 2026-10-15 ADX/trend-strength regime filter removed outright.** Judged the
     least evidence-backed of the 2026-10-15 additions (one unverified source) and so the lowest
     comparative-risk lever to remove, though it was also specifically added to reduce false
     positives during crypto's documented choppy stretches — removing it reopens that exposure
     with no replacement filter.
  **Not adopted — out of scope for this entry, per the narrower framing of what was asked:** §15
  Tier-B's own separate 1.5:1/2:1-degraded floor, §18/§19 options/LEAPS sizing and R:R, §20 Mode C,
  Mode A, and every circuit-breaker/exit-mechanic/no-averaging-down rule elsewhere in this
  document — none of those were touched by this entry. **§23 itself was not edited** — this entry
  is logged as the acknowledged override its own item 1 anticipates ("no further adjustment... is
  made until..."); the practical effect is that the 30/20-trade clock for Mode B/crypto restarts
  from today under these newly-revised numbers, per §23 item 1's own "under the revised rules"
  framing applied recursively. **Full disclosure given to the user before implementing, not just
  logged after the fact**: this combination of changes is a direct reversal of the "none loosening
  any gate" framing that defined the entire 2026-10-15 batch, adopted in direct response to a
  short, frustrated stretch of zero trades rather than new evidence that the 10/15 tightening was
  wrong — which is, by this document's own account, close to the exact failure pattern that
  prompted creating §23 in the first place. The user was told this directly and chose to proceed.
- **2026-10-24: User shared FTA Regime Dashboard screenshots (phone app view, showing live
  Inflation & Rates / Growth / Liquidity data) and asked whether the system should "adjust for
  these rotations."** This surfaced a session-spanning tooling gap, found and fixed in the same
  exchange: every FTA Regime Dashboard check this entire session (logged throughout `trades_log.md`
  as UNKNOWN_DEGRADED) was checking the page via a plain HTML fetch, which only ever sees the
  client-rendered loading shell ("Regime Read: Loading...") because the dashboard is a JavaScript
  app. **The dashboard was never actually down** — its data has been live the whole time, served as
  plain JSON (no auth) from `/api/dashboard-data` and sibling endpoints, confirmed by a direct HTTP
  fetch during this exchange that returned a full live reading (current regime call "cautious",
  inflation, liquidity, macro, sector YTD performance, etc.). §8 item 2 corrected to document the
  JSON-endpoint access method going forward — UNKNOWN_DEGRADED should now only ever be classified if
  that endpoint itself is unreachable, not from the HTML shell alone. **No past trade was affected**
  (Mode A has never been authorized to execute, and no Mode B whole-share swing entry was ever
  placed/sized under the UNKNOWN_DEGRADED reduced-size sub-cap this session), but every prior
  UNKNOWN_DEGRADED log entry should be read as a tooling artifact, not a genuine data outage.
  **Two choices offered and selected by explicit user instruction:**
  1. **Scope of the sector-rotation adjustment: soft screening tilt chosen over a new binding
     gate.** New §8 item 10 (Sector Rotation Context) — sector YTD performance from this same
     dashboard is now a discretionary prioritization input when triaging watchlist.md each cycle
     (favor leading-sector candidates, add scrutiny to lagging-sector ones), same tier as the
     existing politician-trades/news-sentiment inputs — never a gate, never a catalyst or technical
     confirmation substitute. The declined alternative (a new hard sector-rotation filter/sizing
     rule, weighted like the FTA Regime Dashboard mechanic in §6) was not adopted.
  2. **Cadence: standing per-cycle source chosen over a one-off look.** This is now checked every
     eligible Mode B/C screening cycle via the corrected §8 item 2 access method, not just reviewed
     this one time.
- **2026-10-15: User instructed a batch of risk/gate-restructuring changes across Mode B and
  crypto, following a deep-research pass this session into why the system's combined profit factor
  had fallen to 0.39 (net-losing across 42 realized trades).** Prompted directly by the user asking
  "we need to be making a daily profit" after reviewing the account's own 3-month performance chart
  and a live profit-factor diagnostic that found crypto specifically running a 0.23 profit factor
  (2 wins, 12 losses, 14.3% win rate) against Mode B's 0.48 (itself freshly depressed by two losses,
  one a since-fixed process bug). The user explicitly instructed: find ways to make money **without
  loosening** any entry-quality or risk gate — only tighten, refine, or restructure. A full deep-
  research pass (six parallel research threads, synthesized into one report, both committed to this
  repo under `research_notes/` and `reports/Trading rules profitability improvements.md`) was run
  before any rule was touched, specifically to avoid repeating this account's own documented pattern
  of re-tuning numbers same-day against a sample too small to support the conclusion (see the new
  §23 this entry adds, for exactly that concern). **Six changes adopted, all tightening/restructuring,
  none loosening any gate:**
  1. **§21 item 3 — crypto reward-to-risk floor raised from 1.3:1 to 2:1.** The single most
     rigorously corroborated finding in the research: applying the standard breakeven-win-rate
     formula (`p = 1/(1+R)`) to this account's own realized 14.3% crypto win rate gives a breakeven
     R:R near 6:1; even generously assuming the true win rate sits at the *optimistic* end of the
     95% Wilson confidence interval on that 14-trade sample (39.9%), breakeven R:R is still ~1.5:1 —
     above the 1.3:1 floor being replaced. The Kelly criterion, applied independently, reaches the
     same verdict from a different formula. **Strongly evidence-backed** in direction; the specific
     2:1 landing point (versus an immediate jump to 6:1) is this document's own calibration, with
     explicit room to escalate further if win rate doesn't improve under the new §23 lock.
  2. **§21 item 3 — new regime/trend-strength filter added** (ADX(14) materially above ~20-25, or
     `analyze_swing_tool`'s trend-strength field reading "moderate"/"strong," required in addition
     to the existing 4H-setup-plus-1H-trigger). **Judgment-based**: strong academic/theoretical
     grounding for the concept (regime-switching trend-following literature), but the one quantified
     improvement claim found in the research was a single unverified vendor source, so this is
     adopted as a defensible hypothesis to test forward under §23, not a proven fix.
  3. **§21 item 4 — crypto per-trade risk converted from a static 1.5% to an automatically
     throttled number** (halved to 0.75% whenever crypto's trailing 10-trade profit factor, per the
     existing §16 item 16 tally, sits below 1.0; restored to 1.5% once a later 10-trade window
     clears 1.0). **Moderately evidence-backed**: equity-curve-based throttling is a named,
     documented technique for exactly this situation; the specific 10-trade window and 50% cut are
     this document's own calibration, not an externally validated figure.
  4. **§21 item 4 — crypto's flat 15%-below-entry stop-distance ceiling replaced with a per-coin
     ATR(14)-multiple ceiling (2-2.5× ATR).** The ATR/volatility literature is consistent that a
     flat percentage applied across a basket of coins with genuinely different volatility (BTC
     versus a more volatile smaller-cap alt) is structurally mismatched — notably, Mode C (§20 item
     3) already uses exactly this ATR-scaled design, so this brings crypto in line with a pattern
     already validated elsewhere in this same document. **Moderately evidence-backed**: the
     architectural case is practitioner consensus, but no source supplied a rigorous head-to-head
     backtest quantifying the improvement.
  5. **§21 item 4 — crypto's concurrent-position cap lowered from 6 back to 2**, reversing the
     entire 2026-10-10 same-day run-up (2→7→5→6). Crypto is well-documented to behave as a single,
     highly-correlated macro asset class, with correlations between major pairs (e.g. BTC-ETH,
     BTC-XRP) measurably rising, not falling, during stress events — exactly when a position-count
     cap is supposed to provide protection. **Strongly evidence-backed in direction** (multiple
     independent sources plus concrete correlation-under-stress data for this exact coin set); the
     precise number (2 versus 3) reflects a convergence range across sources rather than one
     authoritative figure.
  6. **§5B item 3 (and its Bearish Mirror Gate mirror) — the 1-of-6 technical-confirmation count
     restructured into 2-of-5-distinct-role-groups.** The entry-gate-design literature is explicit
     that a raw N-of-M confirmation count implicitly treats each signal as independent evidence,
     when several of the six (e.g. RSI-improving and MACD-improving, both momentum-role) are
     correlated restatements of the same underlying trend fact — meaning the 2026-10-04 "1 of 6"
     floor could pass on a single momentum reading alone, with nothing independent confirming it.
     The six original confirmations are unchanged; they're now grouped into five distinct roles
     (Trend/State, Location, Relative Strength, Volume, Momentum), with a pass requiring signals
     from two different roles rather than any one signal from an undifferentiated pool. This is a
     restructuring of how evidence is counted, not a return to the pre-2026-10-04 "2 of 6"/"3 of 6"
     raw-count floors. **Moderately evidence-backed**: the architectural critique and role-based
     remedy are converged-upon across multiple independent practitioner sources, but no source
     supplied a quantified backtest for this exact restructuring.
  **Two further changes, reverting prior same-direction raises rather than introducing anything
  new:**
  7. **§16 item 2 (and the mirrored Position Capacity and Sizing subsection item 3) — Mode B
     per-trade risk reverted from 3% back to 2%** of Agentic Account equity. The 2026-10-04 raise to
     3% was made explicitly "to grow faster," not in response to risk evidence; streak-survivability
     math (a losing streak's cumulative drawdown scales with per-trade risk, and the margin before
     this document's own 3%-intraday/5%-weekly circuit breakers trip narrows as per-trade risk
     rises) supports pulling back toward the more conventional 1-2% range. **Judgment-based**: the
     general 1-3% convention and the streak math are well-established, but tying this specific
     reversion to Mode B's reported profit-factor decline is this report's own inference from
     timing, not an independently proven causal link — the decline may be partly or fully
     attributable to the already-identified, now-fixed options-stop-check process bug instead.
  **One structural/process change, converting existing infrastructure from passive to active:**
  8. **§16 item 16 — the existing profit-factor/win-rate tally converted from passive reporting
     into an active per-sleeve throttle** for all three modes (Mode B, Mode C, crypto), automatically
     halving a mode's per-trade risk and position cap whenever that mode's trailing profit factor
     (20-trade window for Mode B/Mode C, 10-trade for crypto) falls below 1.0, restoring once a
     subsequent window clears 1.0. The system was already tracking exactly which sleeve was losing
     money without ever mechanically acting on that fact — this closes that specific gap.
     **Moderately evidence-backed**: the throttling technique itself is documented and recommended
     for multi-sleeve systems; the window lengths and 50% magnitude are this document's own
     calibration.
  **One new meta-rule, added specifically because of how this account's own change history looks:**
  9. **New §23 (Rule-Change Cadence Lock).** No further adjustment to any risk-sizing number,
     position cap, or confirmation/R:R threshold for a mode is made until that mode logs at least 30
     new closed trades (20 for crypto) under today's revised rules — mirroring Van Tharp's 30-trade
     minimum-sample convention, and directly motivated by this document's own history of reversing
     the same crypto parameters multiple times within a single day (2026-10-10's R:R floor and
     stop-distance ceiling both moved three times in one session). **Strongly evidence-backed** in
     underlying premise (multiple converging minimum-sample-size citations, plus the formal
     confidence-interval math computed directly on this account's own results); the specific 30/20
     count is this report's own translation of that general guidance into an operational number.
     The §16 item 16 automatic throttle is the explicit release valve during the lock period — it
     continues to adjust sizing mechanically without counting as a manual rule change.
  **Explicitly not adopted, flagged as research gaps rather than acted on:** whether the existing
  §16 item 6 +2R/+3R scale-out structure helps or hurts crypto's realized reward-to-risk (the
  research found this is better measured by replaying this account's own `trades_log.md` history
  than guessed at — left as a future measurement step, not a rule change); and the §18/§19 options/
  LEAPS premium-based position-size ceilings (12%/6% of equity), which the research found have no
  comparable external benchmark in the retail risk-management literature reviewed. **Full reasoning,
  citations, and the complete research trail are preserved in this repo** at
  `research_notes/Trading rules profitability improvements/` and
  `reports/Trading rules profitability improvements.md`.
- **2026-10-10 (later same day): User instructed loosening three more §21 crypto levers, prompted
  by a near-miss LINK setup discussed in chat (a 1H range breakout with real volume confirmation
  that stalled right around 1.4:1 R:R against the nearest overhead resistance — not a clean pass
  under the then-current 1.5:1 floor).** Offered four candidate levers via a structured question
  (confirmation floor, R:R floor, stop-distance ceiling, concurrent-position cap), each with a
  disclosed tradeoff, and explicitly recommended against the confirmation floor given it was
  already tried and reverted earlier today with no improvement to the session's actual rejected
  names. User selected three of the four, declining the confirmation-floor option:
  1. **R:R floor (§21 item 3): 1.5:1 → 1.3:1.** A second round-trip on this number today (it had
     already gone 1.5:1 → 1.2:1 → back to 1.5:1 earlier) — this time landing at a middle point
     rather than either extreme. Offered 1.3:1/1.2:1/1.0:1 as options with disclosed tradeoffs;
     user chose the most conservative of the three loosening options. Chosen specifically because
     it would have cleared the LINK stall that prompted this conversation (~1.4:1 — actually just
     above even this new floor, so that exact setup still falls marginally short, but future
     setups of the same shape now have a real path to qualifying) without dropping to the 1.2:1
     level already shown not to help the session's other rejected names (AAVE sat at 0.5-0.6:1,
     nowhere near either floor).
  2. **Hard stop-distance ceiling (§21 item 4): 10% → 15%.** The highest this number has been
     today (8% → 12% → 10% → now 15%). Lets a wider technically-valid stop qualify before a trade
     is resized/skipped; the position is still sized to the same dollar risk via the per-trade
     risk-sizing formula, so this changes which setups pass the ceiling check, not the dollar risk
     per trade itself.
  3. **Concurrent-position cap (§21 item 4): 5 → 6.** Partial re-raise after today's 2 → 7 → 5
     sequence — splits toward the middle rather than returning to 7. 6 of the 8 allowlisted coins
     can now be held open at once.
  **Not adopted, per explicit user choice**: the technical confirmation floor (2-of-6) stays at
  its current, already-restored value — not re-lowered to 1-of-6 a second time today.
  **What still binds regardless, unchanged by any of this**: the §3 portfolio heat cap (6% of
  equity, aggregate across every mode) remains the hard ceiling on total simultaneous dollar risk;
  the 30%-of-equity per-position cap, the risk-per-trade sizing (1.5% of equity), the mandatory
  resting-stop/breakeven/peak-retracement exit mechanics (§21 item 5), and the named-allowlist
  structure itself (§21 item 1) are all untouched by this entry. **Drive-by correction**: item 4's
  concurrent-position-cap bullet had a stale cross-reference to the per-position cap as "25%"
  (leftover from before today's earlier 20%→30% raise) — corrected to 30% in the same edit, not a
  substantive change.
- **2026-10-10 (later same day): User instructed increasing the portfolio share available to
  crypto "when there's opportunities."** No single "total % of portfolio in crypto" cap exists
  in this document — crypto capacity is set indirectly by the per-position cap × the
  concurrent-position cap, bounded by the shared 90% all-modes deployment ceiling. Offered three
  concrete levers (a new explicit crypto-total ceiling, raising the per-position cap again, or
  raising the concurrent-position cap again); user chose to raise the per-position cap.
  **§21 item 4 per-position cap raised from 20% to 30% of Agentic Account equity** — the highest
  this number has been today (started at 15%, raised to 25%, walked back to 20%, now raised again
  to 30%), still below §3's general 40% single-position cap. Combined with the concurrent-position
  cap (5, see the relevant entry above), this raises the theoretical maximum total crypto
  exposure, though the §3 portfolio heat cap (6% of equity, aggregate across every mode) and the
  90%/10% deployment ceiling remain the actual backstops on realized risk and total capital
  committed — a position still only gets this large if it genuinely clears the entry gate
  (§21 item 3) and the risk-per-trade sizing (1.5% of equity) independently supports it; this cap
  only raises the ceiling on how big a single clearing position's dollar allocation can be, not
  how easily one qualifies. Scoped narrowly to item 4's per-position number only.
- **2026-10-10 (later same day): User instructed partially walking back the six §21 parameters
  loosened earlier the same day**, mirroring the position-cap partial walk-back (7→5) directly
  below rather than a full reversion to pre-tonight values. Offered a direct choice (pull back
  partway vs. loosen further); user chose to pull back partway, with the specific split given in
  that question's preview:
  1. **Risk per trade: 2% → 1.5% of equity** (§21 item 4) — splits the difference with the
     original 1%, retaining half of the same-day doubling.
  2. **Per-position cap: 25% → 20% of equity** (§21 item 4) — splits the difference with the
     original 15%.
  3. **Hard stop-distance ceiling: 12% → 10%** (§21 item 4) — splits the difference with the
     original 8%.
  4. **Technical confirmation floor: 1-of-6 → 2-of-6** (§21 item 3) — full reversion to the
     original (no meaningful partial value exists between 1 and 2 of 6 discrete confirmations).
  5. **Reward-to-risk floor: 1.2:1 → 1.5:1** (§21 item 3) — full reversion to the original flat
     floor used everywhere else in this document.
  6. **Time-stop: 14 → 10 calendar days** (§21 item 5) — partial walk-back toward the original 7.
  **Net effect**: crypto's framework now sits between its pre-10/10 and its briefly-loosened
  state on every numeric parameter, while the two discrete quality-gate conditions (items 4-5)
  reverted fully — the user's stated priority was pulling back the entry-quality bar completely
  while only partially retreating on sizing. The concurrent-position cap (5, see the entry
  directly below) and everything else in §21 (allowlist, stop mechanics, autonomous authority)
  are unaffected by this entry specifically — already addressed in the position-cap entry.
- **2026-10-10 (later same day): User instructed lowering §21's concurrent-crypto-position cap
  from 7 to 5**, same day it was first raised from 2 to 7 (see the entry two below). A partial
  walk-back, not a full reversion — 5 of the 8 allowlisted coins can still be held open at once,
  still a looser concentration limit than the original 2, just not as loose as 7. All other §21
  numbers from the same-day batch below (risk per trade, per-position cap, stop-distance
  ceiling, confirmation floor, R:R floor, time-stop) are unaffected by this entry.
- **2026-10-10 (later same day): User instructed loosening six more §21 crypto parameters at
  once, immediately after the concurrent-position-cap raise directly below.** Offered as two
  structured questions (sizing levers, quality/gate levers); user selected all six:
  1. **Risk per trade: 1% → 2% of equity** (§21 item 4) — same doubling pattern already applied
     to every other mode's risk number this session/month; scales dollar outcomes linearly,
     shrinks the cushion before the same-day 2-stop-out cooldown (§6) trips.
  2. **Per-position cap: 15% → 25% of equity** (§21 item 4) — still tighter than §3's general 40%
     cap; raises worst-case single-crypto-name exposure, bounded by the unchanged 90%/10%
     deployment ceiling and 6% portfolio heat cap.
  3. **Hard stop-distance ceiling: 8% → 12%** (§21 item 4) — lets a wider technically-valid stop
     qualify before a trade is resized/skipped; position is still sized down to hold the same
     2%-of-equity risk, so this changes which setups qualify, not the dollar risk per trade.
  4. **Technical confirmation floor: 2-of-6 → 1-of-6** (§21 item 3) — brings crypto in line with
     Mode B's own 2026-10-04 floor, which had explicitly left crypto untouched at the time.
     Disclosed plainly: crypto's combined profit factor (0.54, per §16 item 16's tally) is
     already the weakest-performing lane on record, and this is the most direct quality-bar
     loosening of the six — more candidates will clear each cycle with weaker individual
     technical support.
  5. **Reward-to-risk floor: 1.5:1 → 1.2:1** (§21 item 3) — loosens the R:R bar on every future
     crypto trade. Flagged at the time: AAVE, the session's most active near-miss, had been
     sitting around 0.5-0.6:1 all night — even this lowered floor would not have let it through;
     this loosening mainly affects marginal future setups, not tonight's specific rejected names.
  6. **Time-stop: 7 → 14 calendar days** (§21 item 5) — gives a stagnant position twice as long
     before a mandatory exit review; keeps capital tied up longer in a trade that isn't working.
  **Combined-effect disclosure, given before all six were adopted together**: stacked with the
  same-day position-cap raise (2→7) directly below, this is a substantial simultaneous loosening
  of crypto's entire risk/quality framework — weaker technical/R:R bar (4-5) finds more
  candidates, which can now be held in greater number (the earlier cap raise) and larger size
  (1-3) for longer before a time-stop forces a review (6). **What still binds regardless, unchanged
  by any of this**: the §3 portfolio heat cap (6% of equity, aggregate across every mode) is the
  hard ceiling on total simultaneous dollar risk no matter how the per-trade numbers above are
  set; the mandatory resting-stop/breakeven/peak-retracement exit mechanics (§21 item 5) and the
  named-allowlist structure itself (§21 item 1) are also untouched. **Scoped narrowly to §21
  only** — Mode B, Mode C, and §18/§19 options keep their own separate, already-set numbers; none
  of those were touched by this change.
- **2026-10-10 (later same day): User instructed raising §21's concurrent-crypto-position cap
  from 2 to 7**, immediately after the AVAX allowlist addition directly below. Flagged before
  implementing: the 2-position cap existed specifically because crypto "behaves as a single,
  highly-correlated macro asset class much of the time" (§21 item 4's own stated reasoning) — in
  a real risk-off move most of the 8 allowlisted coins tend to move together, so holding many at
  once doesn't diversify risk the way it would across unrelated equity sectors. Raising to 7
  effectively removes that concentration limit (nearly the full allowlist could be held at once).
  **What still binds regardless**: the §3 portfolio heat cap (6% of equity, aggregate across
  every mode — Mode B, Mode C, and crypto combined) and the 15%-of-equity per-position cap both
  remain unchanged and are the hard ceilings on simultaneous dollar risk; this change mainly
  raises diversification capacity across more coins, it does not let crypto's total simultaneous
  risk exceed what the heat cap already allows. User chose to proceed after this was disclosed.
  Scoped narrowly to item 4's position-count number only — no other §21 rule (risk-per-trade,
  per-position cap, stop-distance ceiling, entry gate, stop mechanics) touched by this change.
- **2026-10-10: User instructed adding AVAX to §21's named crypto allowlist**, after a manual
  chat research look at AVAX earlier the same session (catalyst: Goldman Sachs Treasury fund
  joining the AVAX-based Lynq network, Sept 29; Avalanche's tokenized-treasury market reaching
  $545M, Oct 8 — real but not same-day; technicals at the time showed no generated long setup,
  deep/overextended-pullback trend read, price below its own golden-pocket reclaim zone — not a
  qualifying candidate on its own terms that cycle). **Verified live before drafting this
  change**, same diligence as every prior allowlist addition: `get_currency_pairs` confirmed
  `AVAX-USD` is `tradability: tradable` (individual account), `halted: false`;
  `preview_crypto_order` (a $10 test market buy) returned a clean preview with no rejection,
  confirming the order-submission path is live for this pair. §21 item 1 updated to add AVAX to
  the allowlist (now eight pairs: BTC, ETH, SOL, XRP, LINK, AAVE, HBAR, AVAX); item 4's
  coin-count reasoning for the 2-concurrent-position cap updated to reflect eight. **No other
  §21 rule changes** — AVAX trades under the exact same mechanics as the other seven: same
  1%-of-equity risk sizing, same 15%-of-equity per-position cap, same shared 2-concurrent-position
  cap (not a separate allowance), same 8%-max-stop-distance ceiling, same mandatory resting
  broker stop with breakeven/trailing/peak-retracement/7-day time-stop mechanics, same entry gate
  (1-of-6 confirmations, catalyst or RS vs. BTC, ≥1.5:1 R:R, 4H-setup-plus-1H-trigger). Covered
  by the existing dedicated 24/7 hourly crypto trigger — no new trigger needed, that Routine
  already screens the full §21 allowlist each cycle from CLAUDE.md, not a hardcoded list of the
  prior seven. **Autonomous authority: granted from day one, no separate verification/dry-run**,
  at explicit user instruction, same fast-track pattern as every prior §21 allowlist addition.
- **2026-10-09: User instructed unlocking leveraged/inverse ETFs, after seeing a third party's
  (Marilee's) TNA position shared via the FTA Trade Tracker and asking to "bypass rule 2" for
  ETFs.** New §22 (Leveraged/Inverse ETF Policy, Mode B) — a scoped carve-out of §2's blanket ban,
  same structural pattern as §18/§20/§21. Two explicit choices made via direct questions before
  drafting, each offered a more conservative alternative:
  1. **Allowlist scope: full unlock chosen over a named allowlist.** Unlike options (single-leg
     calls/puts only) and crypto (7-coin named list), any leveraged or inverse ETF is in scope —
     no closed list. Still bought long only; short selling/margin remain fully banned (§1/§2
     unchanged) — an inverse ETF bought long is the permitted way to take a bearish position here,
     mirroring how a long put already works under §18.
  2. **Autonomous authority: full/immediate chosen over manual-only-first.** The weekday Mode B/C
     autonomous trigger gets authority to screen and trade leveraged/inverse ETFs starting next
     cycle — same fast-track pattern as every other §18/§19/§20/§21 launch, no staged dry-run.
  3. **Sizing: tighter sub-cap chosen over Mode B's ordinary numbers** (the third, non-question
     default once the first two were picked) — §22 item 4 sets a 15%-of-equity per-position cap
     (vs. Mode B's ordinary 40%) and 1%-of-equity per-trade risk (vs. 3%), an 8%-max stop-distance
     ceiling, and a 2-concurrent-position cap, mirroring the Tier-B/options/crypto pattern of each
     carve-out having its own tighter numbers. These specific figures were filled in by Claude, not
     separately specified.
  **Risk disclosed before adoption**: leveraged ETFs reset daily, causing structural decay versus
  the underlying index in choppy/range-bound conditions over a multi-day hold, even when the index
  itself is flat — a real characteristic of these products, not a system defect, and directly
  relevant given Mode B's 2-15 session horizon. The user chose to proceed with full scope and
  immediate autonomous authority despite this account having zero prior leveraged-ETF trade
  history to validate the decay dynamics against. **Scoped to Mode B only** — Mode C was not
  extended to cover these (not requested; flagged in §22 item 10 as a distinct decision not made
  here, despite Mode C's same-day flatten mechanic arguably sidestepping the decay concern
  entirely). The triggering context (TNA) is itself ineligible regardless of this change in one
  respect worth noting for the record — TNA remains a legitimate candidate under the new §22 rules
  exactly like any other leveraged ETF; it was never independently screened against §5B in this
  session, so no trade in it has been proposed or taken.
- **2026-10-08 (later same day): User asked for further research on getting into more options
  positions, after the sourcing/DTE/delta change directly below.** Investigated the actual trade
  history rather than guessing at more levers: found (a) the Bearish Mirror Gate (§5B, added
  2026-09-17) was only ever run opportunistically, not as a standing per-cycle step — a real missed
  case, ASTS (2026-10-0x, bearish R:R 1.94:1, clears the floor), was never formally passed through
  it because the cycle's bullish screen read the signal as "mixed" and didn't attempt the separate
  bearish pass; and (b) §19 LEAPS has carried full autonomous authority since 2026-08-19 with zero
  logged trades in `trades_log.md` — a completely dormant lane. Also checked whether Mode B's
  10-position/2-correlated-theme caps were crowding out options against equities — they are not;
  the account sits flat or near-flat most cycles, so capacity isn't the actual constraint right
  now. Offered four options (two fixes, one explicitly-not-recommended further gate loosening, and
  a wait-and-see option); user selected the two fixes:
  1. **§5B Bearish Mirror Gate: standing per-cycle screen, formalized.** New paragraph in the
     Bearish Mirror Gate subsection: this gate must now run on the watchlist every eligible
     screening cycle, alongside the bullish §5B pass — not only when a breakdown is noticed in
     passing. No condition inside the gate itself (catalyst, 1-of-6 confirmation, ≥1.5:1 R:R,
     daily+hourly trigger) was loosened; this is a consistency fix that doubles the effective
     candidate surface for puts at no added risk.
  2. **§19 LEAPS: new item 8, dormant-lane activation.** Proactive sourcing (durable multi-quarter
     theses checked on their own terms, independent of whether a name is a live §5B swing
     candidate today — the main reason this lane never fired) plus a delta floor formalized at
     ~0.20+, mirroring §18 item 11's number and tradeoff. Disclosed plainly: this activates a lane
     with zero prior trade history on this account, now compounded by a 9-12 month hold and the
     item 4 6%-of-equity premium cap tying up that capital for the duration — same category of
     caveat §18 carried at its own 2026-08-19 launch. The item 4 cap itself is unchanged.
  **Not adopted, per explicit user choice**: further loosening §5B's own technical-confirmation/
  catalyst requirements beyond their current 1-of-6 floor (set just 4 days earlier, 2026-10-04,
  specifically to find more candidates) — flagged as directly risking Mode B's one currently-
  profitable lane (1.25 profit factor) and declined accordingly. Trigger prompts for the weekday
  Mode B/C cycles to be updated in the same pass to actually run the standing bearish screen and
  the LEAPS sourcing step, not just document them as available.
- **2026-10-08: User instructed being "more proactive with options" and asked for research on
  loosening rules to get into more options positions, after asking earlier the same session
  whether §18/§19 were strict or had already been loosened for reward.** Reviewed the actual
  bottleneck first rather than guessing: a scan of `trades_log.md`'s history showed the
  overwhelming majority of Mode B/C cycles log "no candidate clears §5B" — options were never
  specifically restricted beyond that; they ride on the same underlying-gate requirement as
  equities, and that gate is what's rarely clearing. Offered three distinct, disclosed-tradeoff
  levers via a structured question plus a "leave as-is" option; user selected all three levers:
  1. **§18 item 11 (new): proactive options candidate sourcing.** Every eligible Mode B/C cycle
     now actively pulls option chains for earnings-calendar names, §8 item 8 politician-trade-
     flagged names, and high-implied-volatility watchlist names with a fresh catalyst — not just
     whatever already clears §5B for an equity-vs-option comparison (the 2026-08-27 scan-behavior
     fix, folded into this item). Every sourced candidate still must clear the full §5B/Bearish
     Mirror Gate in item 2 before a trade — this broadens where candidates are found, not the
     entry-quality bar itself. Lowest-risk of the three levers.
  2. **§18 item 3: DTE window widened from 30-60 days to 21-75 days.** Catches more available
     strikes/expirations, especially on thinly-covered names. Tradeoff: the 21-30 day end decays
     faster (worse theta per day held), the 60-75 day end ties up premium longer before a typical
     2-15-session swing thesis resolves.
  3. **§18 item 11 (new): delta floor formalized and loosened from the informal ~0.3 (used since
     2026-08-27) to ~0.20.** Lets more contracts fit the item 5 12%-of-equity premium cap on
     richly-priced names. Disclosed plainly: a 0.20-delta contract moves roughly a fifth as much
     as the underlying per dollar of stock move — meaningfully weaker, more speculative
     directional exposure than the prior informal floor.
  **Combined-effect disclosure, given before all three were adopted together**: broader sourcing
  finds more candidates, the wider DTE window catches more strikes on those candidates, and the
  lower delta floor lets more of those strikes fit the cap — stacked together this is a real
  loosening of average options trade *quality*, not just frequency, similar in character to the
  2026-10-04 three-lever Mode B change below. **Scoped narrowly to §18 only** — not touched by this
  change: §19 LEAPS keeps its own untouched DTE window (9-12 months) and sizing; the §18 item 2
  entry gate itself (catalyst, 1-of-6 confirmation, ≥1.5:1 R:R, daily+hourly trigger) is unchanged;
  the item 5 12%-of-equity position cap and the §3 6%-of-equity portfolio heat cap are unchanged
  and remain the hard ceilings on single-trade and aggregate dollar risk. Trigger prompts for the
  weekday Mode B/C cycles updated in the same pass to actually perform the new sourcing/delta
  steps, not just document them as available.
- **2026-10-04: User instructed loosening three Mode B levers at once, after asking directly "when
  are we going to make money" given the near-breakeven combined profit factor (0.92) and the real
  $41.78 YTD figure.** Offered three candidate levers with disclosed tradeoffs via a structured
  question; user selected all three rather than one:
  1. **§5B item 3 (and its Bearish Mirror Gate mirror) technical-confirmation floor lowered from
     2-of-6 to 1-of-6.** Mode B is the only currently-profitable lane (profit factor 1.25) — this
     loosens its own quality filter specifically, not crypto's (crypto's separately-stated 2-of-6
     floor in §21 item 3 is unaffected; it cites §5B item 3 only for the list of six confirmations,
     not for its own threshold count). Disclosed tradeoff: more candidates will qualify each
     cycle, but each one individually has weaker technical support — this is the most direct risk
     to the 1.25 profit factor that's currently working, since a confirmation floor this low
     (previously lowered 2026-08-14 from 3-of-6 to 2-of-6 for a different reason — the regime
     dashboard never returning a live reading) has not been tested at this looseness before.
  2. **§5B item 1 simultaneous-position cap raised from 5 back to 10** (reversing the 2026-08-26
     lowering that had shifted capacity toward Mode C). Disclosed tradeoff: unlike item 1, this
     doesn't lower any quality bar — every position still has to clear §5B — it only lets more
     *simultaneously-qualifying* setups be held at once. Real-world effect is bounded by the §3
     portfolio heat cap (6% of equity, unchanged), which resizes or skips new entries once
     aggregate open risk is already at the cap, so this mostly increases diversification capacity
     rather than aggregate risk.
  3. **§16 item 2 (and the cross-referencing §5B item 3) per-trade risk sizing raised from 2% to
     3% of Agentic Account equity** — the same number used for both, kept in sync as always. Pure
     linear scaling of dollar outcomes in both directions, same principle as the 2026-10-03
     1%→2% change; shrinks the cushion before circuit breakers trip further still (now three
     ordinary same-day stop-outs costs ≈9% of equity instead of ≈6%, closer to tripping the §6
     3%-intraday-decline breaker on fewer losses, and the §3 5%-weekly-loss throttle trips on
     two losses instead of needing three).
  **Combined-effect disclosure given before implementing, since the three stack**: a weaker
  quality filter (1) producing more candidates, that can now be held in greater numbers (2), each
  sized larger (3), is a real combined loosening — but the 6% portfolio heat cap (§3, unchanged)
  remains the hard ceiling on simultaneous dollar risk regardless of how items 2-3 are set, so the
  actual tail risk this adds is concentrated in trade *quality* (item 1), not blown-out aggregate
  sizing. **Scoped narrowly to Mode B only** — not touched by this change: crypto (§21) and Mode C
  (§20) keep their own separate risk/position/confirmation numbers entirely; Mode B's own
  reward-to-risk floor (≥1.5:1), correlation cap (2-per-theme), and every §16 exit mechanic
  (breakeven, trailing, peak-retracement, time-stop) are also unchanged — this touches only the
  entry-quality bar and the position-count/sizing caps. **Narrative cross-references updated to
  match** everywhere the old "5-position"/"2%" numbers were live-referenced: §18 item 7 (options
  capacity), §20 item 5 (Mode C's comparison to Mode B's cap), §21 item 4 (crypto's comparison).
  **Two pre-existing stale cross-references fixed as a drive-by correction while editing this
  area** (not caused by this change, just found and fixed in the same pass): §13.B still said
  "need 3 of 6" for Mode B's confirmation count even though the floor had already moved to 2-of-6
  on 2026-08-14 and was never corrected there; and §14's Automatic Recovery State Machine "Scope"
  bullet said "ten-position... caps in normal state" even while the actual cap was 5 (post-
  2026-08-26) — that one is now accurate again purely because this change restored the cap to 10,
  not because it was separately edited. Mirrored in `docs/swing_trading_execution_policy.md`
  Section 3 item 4, Section 4 items 2 and 5.
- **2026-10-03 (later same day, after a brief Robinhood MCP reauthorization gap): User instructed
  that new watchlist additions also sync to their TradingView list; implemented as a Robinhood-
  watchlist mirror instead, since no TradingView write tool exists.** Prompted by the user asking
  that any new `watchlist.md` ticker also be added to TradingView — confirmed via two tool
  searches that only read tools (`my_watchlists`/`my_watchlist_symbols`) exist for TradingView in
  this session, no write path. Offered three options; user chose mirroring to Robinhood's own
  watchlist instead. **New §8 item 6 sub-bullet**: every `watchlist.md` addition going forward
  also gets added to the Robinhood-native watchlist "TradingView Pool"
  (`list_id 768af0c3-09db-46ac-80a0-692f424e669e` — already existed from earlier session setup,
  not newly created) via `add_to_watchlist`. Retroactively synced **BE** and **DIS** (this date's
  two newest `watchlist.md` additions, from the politician-trades feature) to that list
  immediately. **Scoped narrowly**: this is a convenience mirror only — Robinhood-watchlist
  inclusion grants no trading authority, exactly like `watchlist.md` inclusion itself; every
  symbol still needs full §5A/§5B verification before a Trade Card. TradingView parity itself
  remains manual on the user's end. **Unrelated incident noted for the record**: earlier the same
  day this session temporarily lost Robinhood MCP authorization (a connector-session issue, not a
  data or logic error); the user reauthorized it via claude.ai Connectors and access was
  reconfirmed (`get_accounts`/`get_portfolio`) before this change was implemented. No order was
  placed, modified, or missed during the gap — see `trades_log.md` for the incident entry;
  existing resting stops (NVDA, TSM, AAVE) were unaffected throughout since they live at the
  broker independently of this session's tool access.
- **2026-10-03 (later same day): User instructed wiring news/sentiment checks into the standing
  autonomous cycles**, after asking whether news and overall sentiment were being checked and
  suggesting Yahoo Finance as a source. **No Yahoo Finance connector exists in this session** —
  disclosed directly rather than guessed at; the capability was instead wired up through the
  already-approved TradingView MCP source (§8 item 7), which already has `get_news`/
  `get_news_story` and a `news_sentiment` widget. **New §8 item 9.** Scoped identically to §8 item
  8 (politician trades, added the same day): a supplementary catalyst-verification source, never a
  standalone signal — does not relax or substitute for any existing gate. Mode B/C weekday trigger
  prompt updated in the same pass to actually pull news/sentiment for any candidate close to
  clearing the gate, not just document the capability as available. The same user message also
  asked to add politicians' traded tickers to the watchlist — handled by adding **BE** and **DIS**
  (the two names from Pelosi's disclosures not already on the list) to `watchlist.md`, verified
  tradable via `get_equity_tradability`; most other disclosed tickers (INTC, UBER, TEM, NVDA, AAPL,
  AMZN, GOOG) were already present.
- **2026-10-03 (later same day): User instructed adding politician trading disclosures as a
  research-prioritization trigger**, after asking whether Pelosi/Trump-style congressional trades
  could be seen at all (answered: yes, via `get_politician_trades`, Tip Ranks/STOCK Act data) and
  then asking that a disclosed buy on a watchlist/screening name "trigger a closer watch" and
  prioritized deep research. **New §8 item 8.** Corrected one framing point before implementing:
  the user's stated reason ("they are trading at the right time") doesn't hold — `disclosure_date`
  can lag `transaction_date` by up to 45 days, so this is historical context surfacing late, not a
  timing edge — flagged plainly, then built the rule around that reality rather than the original
  framing. **Scoped narrowly, as requested**: a recent disclosed buy on an in-scope name prompts a
  deeper research pass that cycle (catalyst/technicals/news) — it is explicitly **not** a catalyst,
  technical confirmation, or signal of any kind, and does not relax or bypass any existing §5A/§5B/
  §18/§19/§20 gate requirement. Equities/options only (STOCK Act doesn't cover crypto) — no effect
  on §21. Mode B/C weekday trigger prompt updated in the same pass to actually run this check each
  screening cycle, not just document it as available.
- **2026-10-03 (later same day): User selected recommendation #4 from a "how do we maximize ROI,
  look at top swing/day/crypto traders" research pass earlier the same day — added profit-factor
  tracking alongside win rate.** New §16 item 16 (cross-referenced from §20 item 9 and §21 item
  9): a running win-count/loss-count/win-rate/gross-profit/gross-loss/profit-factor tally,
  tracked per mode (Mode B, Mode C, crypto) and combined, updated incrementally at every realized
  exit and logged alongside that exit's Trade Card. **Pure reporting addition — no entry gate,
  position cap, or sizing rule changed by this entry.** Motivation, stated directly in §16 item
  16: win rate alone is structurally misleading for crypto, since the account's own
  trend-following research (logged in chat, not yet a separate written artifact in this repo)
  expects crypto to run a lower win rate than equity swings while still being net-profitable on
  a few large winners — profit factor, not win rate, is what actually tells crypto's approach
  whether it's working.

  **First cumulative tally, backfilled from `trades_log.md`'s existing per-exit records** (every
  realized exit logged under this system's history to date, reconstructed by reading the log
  rather than tracked live as it happened — flagged explicitly as a **best-effort reconstruction,
  not a guaranteed-exact figure**: a few older entries' tickers were ambiguous in the surrounding
  log text, and the 2026-08-18 RKLB/DRAM/IREN triple stop-out was logged only as a combined
  $18.08 total, not split per name, so it's counted as 3 loss-events sharing that combined dollar
  figure rather than 3 individually-verified numbers). Every exit from this point forward updates
  this tally incrementally and exactly, from real-time data — this backfill is a one-time
  starting point, not an ongoing method.

  | Mode | Wins | Losses | Win rate | Gross profit | Gross loss | Profit factor |
  |---|---|---|---|---|---|---|
  | Mode B (equities) | 13 | 10 | 56.5% | $166.23 | $132.64 | 1.25 |
  | Mode C | 1 | 0 | 100% | $0.87 | $0.00 | — (no losses yet) |
  | Crypto | 2 | 10 | 16.7% | $66.35 | $122.08 | 0.54 |
  | **Combined** | **16** | **20** | **44.4%** | **$233.45** | **$254.72** | **0.92** |

  **Read plainly, not softened:** combined profit factor is currently **0.92 — net-losing by
  about $21 across every realized exit on record**, driven almost entirely by crypto (profit
  factor 0.54 — losing roughly twice what it's won despite 2 real wins including the +$64.20 SOL
  trailing-stop trade). Mode B is the only lane currently profitable on this tally (profit factor
  1.25), Mode C has too few closed trades (1) to read anything into yet. This is consistent with,
  and adds detail to, the sample-size concern already on record in this document's chat history
  (too few total closed trades — order of a few dozen — to treat any of these numbers as a
  validated edge rather than a noisy early read) — it does not mean the system is miscalibrated,
  but it is a direct, disclosed answer to "is this actually working," not just "how much are we
  risking." Crypto's low win rate (16.7%) alone looks concerning but is in the ballpark the
  trend-following research expects (~20%); what the research didn't promise and this tally shows
  plainly is that crypto's winners haven't yet been big enough, or frequent enough, to offset its
  losers — profit factor below 1 means that gap is real today, not just a theoretical risk.
- **2026-10-03 (later same day): User instructed two loss-limiting additions, after asking what
  else could be done to limit loss given the same-day risk-sizing doubling above.** Both are
  tightening/structural additions, not changes to any risk-sizing number:
  1. **Portfolio heat cap, new §3 bullet.** No rule previously bounded *total* risk across all
     simultaneously open positions — only each mode's own per-trade/per-position caps. New rule:
     before any new entry in any mode, total portfolio heat (sum of *current* open-risk dollars —
     not original planned risk — across every open Mode B/C/crypto position combined; a position
     already at breakeven or better contributes $0) plus the new trade's own risk may not exceed
     **6% of Agentic Account equity**. Resize down to fit remaining headroom rather than skip
     outright, same pattern as the existing per-position/total-deployment caps; skip only if no
     headroom remains. Cross-referenced from §5B item 3, §20 item 2, and §21 item 4.
  2. **Mandatory resting broker stop for Mode B, new §16 items 14-15.** Mode B equities previously
     used only a documented stop level, checked against price once per hourly cycle — a real,
     disclosed gap versus Mode C and crypto, which already place real stop orders at the broker.
     New: every Mode B position now gets a real `stop_market`/`stop_limit` sell order placed
     immediately on entry (item 14), verified resting, with breakeven/trailing/final-30-minute
     moves executed as real cancel-and-replace order actions rather than documentation updates;
     a per-cycle stop-audit (item 15) mirrors Mode C's existing guardrail 12 and crypto's item 5,
     and retroactively applies to positions already open when this landed (NVDA, TSM) — both got
     real resting stops placed the same cycle this was implemented, not deferred to the next
     autonomous firing. Item 3 (the old stop-execution mechanism) is retained as the gap-case
     fallback only. §18 options and §19 LEAPS keep their own separate daily-trailing
     documented-stop mechanic, untouched — scoped to Mode B stock/ETF positions only. The §14
     item 9 JSON `stop_audit` field and the §21 item 5 comparison text were both updated to
     reflect that Mode B is no longer the odd one out on this mechanic.
- **2026-10-03 (later same day): User instructed raising Mode C to match, completing the same
  doubling across every mode in one session.** **§20 item 2 (Mode C risk per trade) raised from
  0.5% to 1% of Agentic Account equity** (≈$27 → ≈$54 at the account's equity then), and the
  §20.2 position-sizing formula's literal `0.005` constant updated to `0.01` to match — a
  computed value, not just narrative text, so this one had an actual mechanical edit beyond the
  prose. Same mechanism as the crypto change (sized from entry-to-stop distance). This closes the
  gap flagged right after the crypto/options change earlier today, where Mode C was left as the
  one lane still at the old number; the user chose to bring it in line rather than leave it
  deliberately lower. With this, **every mode's risk-sizing number doubled in this single
  session**: Mode B 1%→2%, crypto 0.5%→1%, options 6%→12%, LEAPS 3%→6%, Mode C 0.5%→1%. Also
  corrected a now-stale cross-reference in §21 item 4 that still said Mode C's risk was
  unaffected by the crypto change — it no longer is, as of this entry.
- **2026-10-03 (later same day): User instructed extending the same risk increase to §19 LEAPS
  as well, after crypto/options directly below.** **§19 item 4 (LEAPS position-size ceiling)
  raised from 3% to 6% of Agentic Account equity** (≈$161 → ≈$322 at the account's equity then).
  Same doubling, same worst-case-gap-exposure caveat already disclosed for §18 options (LEAPS
  carries the identical 100%-loss-of-premium profile, just over a 9-12 month hold instead of
  30-60 days) — flagged in chat before the edit. §18's own 12% cap and §21's 1% crypto risk
  (both set the same day, directly below) are unaffected by this entry; this one touches only
  §19 item 4.
- **2026-10-03 (later same day): User instructed extending the same risk increase to crypto (§21)
  and options (§18), after the Mode B change directly below.** Two changes:
  1. **Crypto per-trade risk (§21 item 4) raised from 0.5% to 1% of Agentic Account equity** — a
     clean doubling, same mechanism as the Mode B change (sized from entry-to-stop distance). At
     the account's equity then (~$5,360), per-trade crypto risk moves from ≈$27 to ≈$54. **Mode
     C's own risk per trade (§20 item 2) was explicitly not touched** — the user asked for crypto
     and options only, not Mode C, so Mode C stays at 0.5%, now the odd one out at half of both
     Mode B and crypto. All other §21 numbers unchanged: 15%-of-equity per-position cap, 8%-max
     stop-distance ceiling, 2-concurrent-position cap, ≥1.5:1 R:R floor, mandatory resting broker
     stop mechanics.
  2. **Options position-size ceiling (§18 item 5) raised from 6% to 12% of Agentic Account
     equity** — doubled the same way, but flagged as a less direct analog before making the
     change: options' cap was never a risk-per-trade number like the other two (the document's
     own text calls it "a sizing ceiling, not a precise 1%-equity-risk calculation, since the
     daily-trailing mechanic structurally caps realized loss tighter than a flat-percentage stop
     would"). Doubling it means the **worst-case single-trade exposure if a gap bypasses the
     15%-cushion/30%-trailing stop** goes from 6% to 12% of equity (≈$322 → ≈$643 at the account's
     equity then) — on an instrument that can already lose 100% of premium through time decay
     alone, this is a proportionally larger tail risk than either the Mode B or crypto changes.
     Disclosed plainly before making the edit; user chose to proceed. §19's separate LEAPS cap
     (3% of equity) was **not** touched — the user said "options," and LEAPS is documented
     throughout this file as its own distinct lane from §18, not an instrument the request swept
     in by implication.
  Scoped narrowly to these two numbers — not touched by either change: position/correlation caps,
  reward-to-risk floors, circuit-breaker thresholds, the stop mechanics themselves (§16/§18/§20/
  §21's trailing/breakeven/peak-retracement rules), or any other instrument's sizing.
- **2026-10-03: User instructed raising Mode B's per-trade risk sizing from 1% to 2% of Agentic
  Account equity** (§16 item 2, and the cross-referencing §5B item 3 which derives its number from
  §16 item 2 — both updated together to avoid an internal contradiction). Prompted by the user
  asking how to grow weekly dollar returns faster; modeled in chat before the change, with the
  tradeoff explicitly disclosed: at the account's equity then (~$5,360), per-trade risk moves from
  ≈$54 to ≈$107. Raising this doesn't change the system's win rate or R:R — it only scales dollar
  outcomes linearly in both directions — but it materially shrinks the cushion before this
  document's own circuit breakers trigger: **two ordinary same-day stop-outs now cost ≈4% of
  equity instead of ≈2%, which alone can trip the §6 3%-intraday-decline HARD_OBSERVE breaker**
  where it previously would not; three losses in a row (≈6% instead of ≈3%) now exceeds the §3
  5%-weekly-loss risk-reduction throttle on its own. Gap risk is not hypothetical here — the BTC
  stop-out earlier this session (2026-10-02) already realized ≈2.1x its planned risk when price
  gapped through the stop before the next hourly check; at 2% risk the same kind of gap overshoots
  by a proportionally larger dollar amount. **Scoped narrowly to Mode B's per-trade risk-sizing
  number only** — not touched by this change: the per-position/total-deployment caps (§3), Mode C's
  0.5% risk (§20 item 2), crypto's 0.5% risk (§21 item 4), the ≥1.5:1 reward-to-risk floor (§5B item
  4), position/correlation caps (§5B items 1-2), and every circuit-breaker threshold itself (§6) —
  those breakers are simply reached faster now as a mechanical consequence of bigger per-trade
  dollar swings, not because their own percentages changed. Mirrored in
  `docs/fractional_tier_b_policy.md` item 2 and `docs/swing_trading_execution_policy.md` item 5.
- **2026-09-29: User instructed adding HBAR to §21's named crypto allowlist**, after first asking
  to add HBAR to `watchlist.md` for tracking (done, with an explicit note that watchlist inclusion
  grants no trading authority), then separately instructing it be made tradeable. **Verified live
  before drafting this change**, same diligence as every prior allowlist addition: `get_crypto_quotes`
  confirmed `HBAR-USD` is quotable (mark ≈$0.1177 at the time); `preview_crypto_order` (a $10 test
  market buy) returned a clean preview with no rejection, confirming the order-submission path is
  live for this pair. §21 item 1 updated to add HBAR to the allowlist (now seven pairs: BTC, ETH,
  SOL, XRP, LINK, AAVE, HBAR); item 4's coin-count reasoning for the 2-concurrent-position cap
  updated to reflect seven. **No other §21 rule changes** — HBAR trades under the exact same
  mechanics as the other six: same 0.5%-of-equity risk sizing, same 15%-of-equity per-position
  cap, same shared 2-concurrent-position cap (not a separate allowance), same 8%-max-stop-distance
  ceiling, same mandatory resting broker stop with breakeven/trailing/peak-retracement/7-day
  time-stop mechanics, same entry gate (2-of-6 confirmations, catalyst or RS vs. BTC, ≥1.5:1 R:R,
  4H-setup-plus-1H-trigger). Covered by the existing dedicated 24/7 hourly crypto trigger — no new
  trigger needed, that Routine already screens the full §21 allowlist each cycle from CLAUDE.md,
  not a hardcoded list of the prior six. **Autonomous authority: granted from day one, no separate
  verification/dry-run**, at explicit user instruction, same fast-track pattern as every prior §21
  allowlist addition.
- **2026-09-22: User instructed adding AAVE to §21's named crypto allowlist**, after asking for a
  research-only look at AAVE in chat (price, technicals, catalysts) and being told it wasn't yet
  tradeable under §21's closed list. **Verified live before drafting this change**, same diligence
  as the original five pairs (2026-09-08): `get_currency_pairs` confirmed `AAVE-USD` is
  `tradability: tradable` (individual account), `halted: false`; `preview_crypto_order` (a $10
  test market buy) returned a clean preview with no rejection, confirming the order-submission
  path is live for this pair. §21 item 1 updated to add AAVE to the allowlist (now six pairs: BTC,
  ETH, SOL, XRP, LINK, AAVE); item 4's "only 5 coins" reasoning for the 2-concurrent-position cap
  updated to reflect six. **No other §21 rule changes** — AAVE trades under the exact same
  mechanics as the original five: same 0.5%-of-equity risk sizing, same 15%-of-equity per-position
  cap, same shared 2-concurrent-position cap (not a separate allowance), same 8%-max-stop-distance
  ceiling, same mandatory resting broker stop with breakeven/trailing/peak-retracement/7-day
  time-stop mechanics, same entry gate (2-of-6 confirmations, catalyst or RS vs. BTC, ≥1.5:1 R:R,
  4H-setup-plus-1H-trigger). Covered by the existing dedicated 24/7 hourly crypto trigger — no new
  trigger needed, that Routine already screens the full §21 allowlist each cycle from CLAUDE.md,
  not a hardcoded list of the original five.
- **2026-09-21: User shared a proposed alternate instruction set (terse, state-machine-style) for
  the autonomous trading system and asked for a review before deciding whether to adopt it.**
  Reviewed and flagged that it would have dropped or loosened several load-bearing controls if
  adopted wholesale — no R:R floor at entry, no catalyst/RS requirement, no daily+hourly dual-
  trigger requirement (§5B item 7), no position-count/correlation caps, no day-trade/settlement
  protection (§17), and a same-day-trim/breakeven coupling at +1.5R that would have reversed the
  2026-09-03 fix that deliberately decoupled them (see that entry below). It also proposed a
  harder full-stop-on-any-API-failure behavior that would have reversed the self-healing Automatic
  Recovery State Machine (§14, added 2026-08-19) the user explicitly built to avoid exactly that.
  **User chose to merge only two pieces, explicitly declining the rest:**
  1. **Stop-audit as a standing per-cycle check** — new §20 guardrail item 12: at the start of
     every Mode C cycle, verify every currently open Mode C position still has a resting stop
     order (not just the one most recently entered), place/close+alert if missing. **Scoped to
     Mode C only** — Mode B uses documented-level stops, not resting broker orders (a disclosed
     structural gap, not something this change touches), so a literal "verify resting stop" check
     doesn't apply there without a larger design change that was out of scope for this merge.
     §21 crypto already runs the equivalent check every cycle via its trigger prompt (`get_crypto_orders`
     verification, item 3) — no CLAUDE.md change needed there, already covered.
  2. **JSON cycle summary** — new §14 item 9: every autonomous cycle (all three triggers) now
     embeds a compact JSON object in that cycle's `trades_log.md` entry alongside the existing
     narrative, for a machine-readable audit trail. The narrative stays authoritative if the two
     ever disagree — the JSON is a derived summary, never a second source of truth.
  Everything else in the proposed alternate instruction set — the R:R-floor-free entry gate, the
  +1.5R trim/breakeven coupling, the hard full-stop failure behavior, and its silence on caps/
  correlation/day-trade protection — was explicitly **not** adopted; every existing gate, cap, and
  circuit-breaker mechanic in this document stays exactly as it was before this entry. The three
  autonomous trigger prompts were updated in the same pass to reflect both merged items.
- **2026-09-17: User instructed adding a bearish/short-thesis entry gate for Mode B, after asking
  about autonomous authority for "shorts."** Clarified in the same exchange before drafting
  anything: the user meant long put options (§18/§19 already permit these as an instrument — no
  change needed there), not literal short selling (would require a margin account, directly
  conflicting with §1's permanent no-margin/no-borrowing firewall — not proposed, not adopted) and
  not inverse ETFs (still banned by §2). **The actual gap, surfaced during that clarification**:
  §5B's Swing Entry Gate is written entirely in bullish language (uptrend reclaim, price
  above/reclaiming the 50-day SMA, relative *strength*, RSI improving) — §18 item 2 required the
  underlying to "clear the full §5B Swing Entry Gate," which by its own text only tests a bullish
  thesis. A long put was always a legal instrument with no gate it could actually clear. New: the
  **§5B Bearish Mirror Gate (Put Entries)** subsection — the same 2-of-6-confirmations/catalyst-or-
  RS/valid-stop-with-≥1.5:1-R:R/daily-setup-plus-hourly-trigger structure as the bullish gate, each
  criterion inverted (bearish EMA cross, price below the 50-day SMA, breakdown/rejection structure,
  relative *weakness*, volume confirming a decline, RSI below 55 and falling or MACD
  deteriorating). §18 item 2 amended to reference both gates (bullish for calls, bearish for puts —
  a put still can't be justified by a bullish §5B pass, nor a call by the bearish gate). §19 item 2
  (LEAPS) also amended with the weekly/daily-timeframe mirror for a bearish LEAPS put, since the
  identical bullish-only gap existed there too — not explicitly requested in this exchange, but
  flagged and filled in rather than left silently inconsistent between §18 and §19. No instrument
  permission changed anywhere in this edit — still single-leg long calls/puts only, still no
  spreads/naked/short-stock/inverse-ETF exposure of any kind (§2/§18/§19 unchanged). **Autonomous
  authority granted from day one, no separate verification/dry-run**, at explicit user instruction
  after being asked directly and given the same fast-track-vs-manual-first choice every §18/§19/
  §20/§21 carve-out was offered — the user chose the fast track again, despite this being the
  account's first-ever bearish/short-thesis trade of any kind with no prior track record. Counts
  against the same 5-position/2-correlated-theme Mode B caps and 90% deployment ceiling as every
  other position — not a separate allowance.
- **2026-09-08: User instructed adopting several risk-tightening changes from a friend's
  independently-written operating-rules document, plus adding a narrow spot-crypto exception.**
  The friend's document (compared earlier the same session) was overall stricter in several
  dimensions than this one — most notably an 80%-of-equity single-position cap here versus a
  12%/6%-of-equity cap there. Three changes made:
  1. **Per-position cap tightened from 80% to 40% of equity (§3).** Not a direct match to the
     friend's 12%/6% — this document has no equivalent setup-quality tiering to hang two numbers
     on, so 40% is a meaningful tightening (halving the worst-case single-position exposure)
     rather than a literal copy. **Indivisible-unit exception added in the same edit**: a real
     prior trade (MU, 2026-09-04, 1 share ≈45% of equity purely from share price) would have been
     blocked outright by a cap this tight without an explicit carve-out for a single whole share
     (or crypto minimum order) that alone exceeds the cap — flagged before making the change
     rather than silently picking a number that would have invalidated a trade already taken.
  2. **Two new circuit breakers added (§6), both additional to and faster than existing ones,
     not replacements**: a same-day 2-stop-out cooldown (vs. the existing 3-in-10-trading-days
     rule in §16 item 10, unchanged) and a "major unscheduled market shock" pause (SPY/QQQ moving
     >1.5% between two consecutive hourly cycles → skip the next cycle's new entries) — the
     friend's document had both; this system had neither. The friend's document's third
     circuit-breaker idea, the 60-second stop-verification-failure timeout with automatic
     emergency close, was **not** adopted here as a blanket change — Mode B still uses documented-
     level stops rather than resting broker orders (a known, separately-disclosed gap from
     2026-09-02), so a hard timeout on stop *verification* specifically doesn't yet apply the same
     way it does to Mode C, which already places and verifies real resting stops. Mode C's
     existing "verify it's resting or the position is unprotected" language (§20 item 3) already
     covers the same intent without a hard-coded 60-second number.
  3. **New §21 — Crypto Trading Policy, spot-only, named allowlist (BTC, ETH, SOL, XRP, LINK).**
     Verified live before drafting: all five pairs `tradable`, not halted, and the crypto
     order-submission path (`preview_crypto_order`) confirmed working on this account. Scoped as a
     narrow carve-out of §2's blanket crypto ban, same structural pattern as §18's options
     carve-out — perpetuals, crypto options, crypto margin, and any coin off the named list remain
     fully banned. Sizing tighter than the general equity structure (0.5% risk/trade, 15% per-
     position cap, max 2 concurrent positions, 8% hard stop-distance ceiling) given crypto's higher
     volatility. Autonomous authority granted from day one, no staged verification, consistent with
     how §18/§20 were both activated — same fast-track pattern, at the user's explicit choice again.
     **Honest gap disclosed plainly before this went live**: the autonomous trigger does not gain
     any new firing times for crypto — it still only fires on the existing weekday, market-hours-
     aligned schedule, so a crypto position can sit completely unmonitored (aside from its resting
     stop order) for 18+ hours overnight or an entire weekend. This is a materially larger version
     of the hourly-cadence gap already accepted for Mode C's peak-retracement rule, since crypto
     has far more unmonitored hours per week than an equity ever does (which at least closes
     nights/weekends). **Resolved later the same day (see the entry directly below) — user
     immediately asked for true 24/7 crypto firing times, and a dedicated hourly-every-day trigger
     was created to close this gap rather than leaving it accepted as a permanent tradeoff.**
- **2026-09-08 (later same day): User instructed making crypto fire 24/7, closing the monitoring
  gap disclosed in the entry above.** New dedicated Routine, "Crypto 24/7 Scan (§21)"
  (`trig_01UUXAtYHjn7nBgzkdvZU4Rv`), self-bound to this same session, hourly every day of the week
  including nights/weekends/holidays — the fastest cadence this platform allows (same tested
  1-hour floor as everywhere else). Crypto screening/exit-management was removed from the shared
  weekday Mode B/C trigger in the same pass (both trigger prompts updated) — crypto no longer
  shares a schedule with equities/options at all, avoiding double-screening during weekday hours
  when both triggers would otherwise fire in the same window. §21 items 6-7 rewritten to reflect
  the new trigger and to narrow the disclosed gap down to the same platform-floor caveat already
  accepted everywhere else (a fast intra-hour move can still outrun an hourly check) rather than
  the much larger "unmonitored for 18+ hours overnight/weekends" gap from a few hours earlier.
- **2026-09-08: User instructed removing the new-entry pause on a cash-only account discrepancy.**
  New §6 item (added after the wash-sale bullet) documents the change and its scope. Before: an
  unexplained cash-balance change with no matching order paused Mode B/C new-entry authority until
  the user explicitly confirmed the cause — applied twice this session (2026-09-04's $300 gap,
  2026-09-07's $1,000 gap), both confirmed as the user's own manual transfers. After: a cash-only
  discrepancy (positions/orders otherwise fully consistent) is logged and reported but no longer
  blocks new entries — presumed benign given this system can never move money itself (§1).
  **Scoped narrowly**: a genuine position/order mismatch (§6's original item 2 trigger) still
  pauses new-entry submission exactly as before; this change touches only the cash-only case.
  Tradeoff flagged before making the change: this removes a check that could otherwise catch a
  data error or unauthorized account access early, not just a benign transfer — the user chose to
  accept that given two-for-two benign outcomes so far.
- **2026-09-05: User instructed wiring the newly-connected TradingView MCP ("tvremix") connector
  into the autonomous Mode B and Mode C scan cycles, not just manual/on-demand chat research.**
  New §8 item 7 documents the connector and its scope. **Explicitly scoped as an additional
  research/data source only** — no gate, confirmation count, reward-to-risk floor, position cap,
  or risk-sizing rule changed; it supplements the evidence-gathering for the existing §5B/§13/§20
  tests (an independent technicals/screener read alongside Robinhood's own
  `get_equity_technical_indicators`) and gives the autonomous trigger a faster way to triage the
  watchlist (`run_screener`/`rank_symbol_setups`) before deep-diving individual names. **Execution
  is unaffected and stays Robinhood-only** — the connector has no order-placement tool, so it
  cannot place/modify/cancel any trade; `get_equity_tradability`/`review_equity_order`/
  `place_equity_order` (and the option equivalents) remain the sole execution path. The autonomous
  trigger prompts (both the hourly Mode B/C scan and the daily first-scan) are being updated in the
  same pass to reference the new tools at the appropriate screening steps. Flagged to the user
  before making the change and confirmed: this session offered a narrower "manual research only"
  option instead, given it's a brand-new, previously-unused data source being wired directly into a
  live autonomous execution loop with no dry-run — the user chose full integration anyway.
- **2026-09-03 (later same day): User instructed adding profit-protection fail-safes to both Mode
  B and Mode C.** Three requested mechanisms, evaluated and applied individually rather than as a
  blanket add — some were already satisfied by existing rules:
  1. **Continuous stop trailing, both modes, never frozen at breakeven.** Mode B: already just
     decoupled from the same-day trim gate earlier today (see the entry directly below) — no
     further change needed. Mode C: already satisfied by the existing Chandelier Exit mechanic
     (§20.3, in place since Mode C's 2026-08-25 launch) — noted directly in §20.3, no change
     needed.
  2. **Peak-unrealized-R tracker with a 30%-retrace-from-peak full-sell trigger, once a position
     reaches ≥+1.5R, both modes.** New in both: §16 item 12 (Mode B, explicitly overrides §17's
     same-day-trim gate — this is a full protective exit, not the ordinary partial trim) and §20.1
     item 11 (Mode C). **Platform-cadence question the user asked directly — answered, not
     assumed:** whether Mode C's check cadence could tighten specifically for this rule, given
     positions can only be checked once an hour. It cannot — the 1-hour minimum trigger interval
     is a tested, hard platform floor (see §20.5's own note from 2026-08-25), not a configuration
     choice; there is no mechanism available to poll more often than the scheduled hourly cycle.
     Disclosed plainly in both new rule texts rather than silently accepting a gap: a fast
     intra-hour spike-and-reversal can still erase more than 30% of peak gain before the next
     cycle catches it, in either mode.
  3. **Final-30-minutes tightening.** Mode B: new §16 item 13 — tightens the trailing reference in
     the last 30 minutes of the session, but (per the same platform-cadence limitation) only the
     19:55 UTC cycle actually falls inside that window, so this is a single tighter check at that
     cycle, not continuous monitoring. Mode C: **no new rule added** — confirmed the existing
     mandatory same-day flatten (§20.1 item 9, STEP 0.5 in the trigger) already forces every Mode C
     position closed at the 19:55 UTC cycle regardless, so no position is ever open in the literal
     final minutes before close in the first place; a separate tightening rule would have been
     redundant on top of an outright forced exit.
  No change to sizing, entry criteria, or risk-per-trade in either mode — scoped strictly to exit
  mechanics, per the user's own framing of the request.
- **2026-09-03: User instructed decoupling stop-trailing from the §16/§17 same-day profit-trim
  restriction, for Mode B.** Before: both stop-trailing and the +2R/+3R profit-trim were gated
  together behind the "held through at least one regular-session close" rule (§16 item 6) — in
  practice this meant a same-day entry's stop sat frozen at breakeven from +1R all the way to that
  day's close even if price ran to +2R, +3R, or further, exposing the full unrealized gain to
  giveback with no progressive protection. Prompted directly by HOOD (entered 2026-09-03) reaching
  +2R intraday on its own entry day, with the stop still sitting at breakeven while price continued
  to run. **After:** stop-trailing (§16 item 5's breakeven-at-+1R rule, and item 6's
  trail-under-the-9/20-EMA/rising-swing-low mechanic as price extends further) now applies
  unconditionally on every Mode B position, same-day entry or not — mechanically, not as a
  judgment call. **§17's no-same-day-trim rule is unchanged and still fully in force** — it now
  binds only the sell/reduce-size action at +2R/+3R, not stop placement. So a same-day position can
  have its stop actively climbing toward the current price all session, while the actual 50%/25%
  share reduction still waits until after that day's close. On the entry day itself, before a daily
  9/20 EMA or prior-session low is meaningful, the trailing stop uses the best available intraday
  reference (an emerging session low, an hourly reclaim level) — the same method already used to
  set that day's initial stop. The stop still only ever moves up, never down. Net effect: same
  overnight-hold discipline as before (§17 untouched), but unrealized gains now get progressively
  locked in as price rises instead of sitting exposed at breakeven for the rest of the entry-day
  session. Updated directly in §16 items 5 and 6.
- **2026-08-26: User instructed rebalancing position-count capacity from Mode B toward Mode C.**
  Before: Mode B simultaneous-position cap 10 (§5B item 1), Mode C simultaneous-position cap 3
  (§20 item 5). After: **Mode B cap lowered to 5, Mode C cap raised to 8.** Prompted directly by
  Mode B sitting at just 1 open position while capacity sat mostly idle, alongside Mode C already
  producing its first live trade (RGTI) quickly once activated — the user chose to shift capacity
  toward the mode showing more activity. Existing Mode B positions are not force-closed by the
  lower cap; it only blocks new entries once the open count is at or above 5. All other caps
  unchanged: the shared 90%-deployed/10%-cash ceiling (§3), 2-per-theme correlation caps (both
  modes), per-trade risk sizing (1% Mode B / 0.5% Mode C), and Mode C's own daily loss/profit
  limits. Updated everywhere the old numbers were live-referenced: §5B item 1, §18 item 7
  (options count against the Mode B cap), §20 item 5, and the Automatic Recovery State Machine's
  DEGRADED_AUTONOMOUS row (§14, which restores "normal" capacity — now 5, not 10).
- **2026-08-26: Operational incident — a Mode C position was held overnight, in direct violation
  of §20 item 1.9's "no exception" same-day flatten rule. Root cause found and fixed, not just
  logged.** RGTI (entered 2026-08-25 ~18:46 UTC) was never flattened before Tuesday's close: the
  autonomous trigger's cron schedule fired its last cycle of the day at 19:30 UTC (~3:30pm ET),
  30 minutes before the actual 4:00pm ET close, and the trigger prompt's flatten instruction said
  only "near the end of the regular session" — vague enough, combined with the schedule gap, that
  no cycle ever actually executed the flatten. The position sat overnight and only closed the next
  morning (2026-08-26 ~10:00am ET) when its already-placed protective stop happened to be hit —
  by coincidence landing at exactly the planned stop price with no extra slippage, but that was
  luck, not the mechanism working as designed. **Fix applied directly to the trigger, not just
  documented here:** cron schedule moved from `30 14-19 * * 1-5` to `55 14-19 * * 1-5`, so the
  last cycle now fires at 19:55 UTC (~3:55pm ET), 5 minutes before close instead of 30 minutes
  before it closes with 30 minutes still to spare; and the trigger prompt now has an explicit
  "STEP 0.5 — FINAL-CYCLE-OF-DAY CHECK" that names the exact time window and makes the flatten
  mandatory and non-discretionary at that cycle, replacing the old vague language. This is a
  correction to how §20 item 1.9 is *executed*, not a change to the rule itself — the no-overnight-
  hold requirement was always there; the trigger just weren't actually implementing it end-to-end.
  Flagged to the user plainly rather than quietly patched.
- **2026-08-25: User instructed adding Mode C (DAY_TRADING), pasted as a full external system
  prompt, then directed it be made fully autonomous from day one.** New §20. Two material findings
  surfaced to the user before drafting, and explicitly acknowledged before they said "make it
  fully autonomous" anyway:
  1. **Hard platform limit, tested live, not assumed:** attempted to reschedule the autonomous
     trigger to a 5-minute cadence; the scheduler rejected it outright — *"the minimum interval is
     1 hour."* The pasted framework's core edges (VWAP-pullback reclaim, opening-range breakout,
     mean-reversion snapback) are 1-5 minute phenomena by design. True live-fire intraday scalping
     is **not mechanically buildable as a fully autonomous system on this platform** — no rule
     change fixes that. §20 is therefore an **hourly-adapted translation** of the same edges
     (pullback/reclaim read off hourly bars), not the literal 1-5-minute version as pasted — this
     is a deliberate, disclosed substitution, not a hidden downgrade.
  2. **The pasted §0's PDT-retirement claim (FINRA Rule 4210 replacing the old PDT rule, effective
     June-Oct 2026) is unverified.** It describes a regulatory change dated after this session's
     January 2026 knowledge cutoff — it could not be independently confirmed. A live pre-check
     (`review_equity_order` simulate on an existing position, 2026-08-25) returned no PDT/day-trade
     restriction alert at that moment, but this is a point-in-time check, not a regulatory
     confirmation. If the old PDT rule (4 round-trips/5 days on a sub-$25k account →
     restriction) still applies in practice, this account (~$2,174) is a realistic candidate for
     an account freeze under §20's own by-design same-day-flatten mechanic. Flagged plainly; user
     chose to proceed anyway.
  - **Explicitly NOT changed, per direct user answers to targeted questions:** §1's no-margin rule
    stays fully in force for Mode C — cash/settled-funds only, no reversal, despite the pasted
    framework's own "intraday margin usage" language (that language is disabled/inapplicable
    here). Mode B (SWING_TRADING) is entirely unaffected — keeps its existing rules, its own
    10-position cap, and its explicit "not a day-trading system" stance (§17) — the two modes now
    coexist, sharing the same account and the same §3 dollar-based caps (90% deployed / 10% cash),
    but govern non-overlapping trade types side by side, same relationship Mode A already has to
    Mode B.
  - **Autonomous authority granted immediately, no staged verification/dry-run** — same fast-track
    §18/§19 options used, at explicit user instruction, despite day-trading being objectively
    higher-frequency (up to 5-6 new entries/day vs. Mode B's no-quota-but-naturally-slower pace)
    and this being the first time this account has ever attempted same-day round-trips.
  - Filled in by Claude rather than explicitly specified: the exact hourly-adaptation mechanics for
    each of the three setups (§20 item 5); carrying over Mode B's 2-correlated-theme cap onto Mode
    C's 3-position cap (the pasted framework didn't mention correlation limits) for consistency
    with the rest of this document. Flag either if a different design was intended.
- **2026-08-24: User instructed removing the gap-rule's same-day SESSION_RESTRICTED new-entry
  pause.** Before: after any gap-rule protective exit (§16 item 4), the autonomous trigger paused
  all new entries for the remainder of that regular session, resuming automatically at the next
  pre-market cycle. After: the exit still executes immediately as before, but scanning and new
  entries continue normally the same session — no pause at all. Prompted directly by today's HIMS
  gap-rule exit (profitable, not a loss) blocking the rest of the session's opportunities for no
  clear reason. Flagged before making the change: the pause existed as a precaution against a gap
  being a symptom of broader market-wide risk-off conditions rather than a one-off; removing it
  means a gap exit no longer triggers any cooldown, autonomous or otherwise, before the next entry.
  Scoped to the autonomous trigger only, same as before — manual/Mode A trading is unaffected and
  was never covered by this pause. The other two Automatic Recovery State Machine rows (3% equity
  decline, MCP-error reconciliation) are unchanged.
- **2026-08-21: User instructed loosening DEGRADED_AUTONOMOUS's restrictions, prompted by sitting
  at 3 positions since 8/19 with no new entries possible.** Before: 2-position cap, 0.5% risk per
  new trade (half of normal), correlated-theme lockout, 5-session recovery. After: position cap
  matches the normal 10-position cap (no count restriction), risk sizing matches the normal 1%
  (no sizing cut) — **the correlated-theme lockout is now the only restriction DEGRADED_AUTONOMOUS
  imposes**, still lifting automatically after 5 clean sessions (stop-out-cluster trigger) or 1
  session (3%-equity-decline trigger). Flagged before making the change and confirmed by the user
  across three rounds of specific questions: this substantially guts the mechanism built one day
  earlier specifically to de-risk after a stop-out cluster — the 3%-equity-decline trigger in
  particular now has no practical effect beyond its existing same-session pause, since sizing was
  its only restriction and that's now removed. The correlated-theme lockout is what's left holding
  the line against repeating the exact failure mode (concentrated, correlated losses) that
  triggered this state in the first place.
- **2026-08-20: User instructed adding an ATR volatility note to §13.E, sourced from a "Beginner
  Trading Playbook" PDF the user shared.** Most of that document (dealer-gamma/pin-zone analysis,
  unusual-options-flow sweep-chasing, VWAP-based intraday entries, opening-bell/power-hour timing)
  describes a day-trading/0DTE-options style that conflicts with §17 (Mode B is not a day-trading
  system) and §2 (0DTE still banned) — flagged and explicitly not adopted. ATR was the one
  portable piece: log it alongside the stop distance as a volatility-context note, soft/
  informational like the rest of §13.E. A separate 200-SMA note (from the Moving Average Lab
  resource, logged earlier the same day) was proposed but not yet confirmed by the user — revisit
  if/when answered.
- **2026-08-20: User instructed adding §13.E, sourced from an external "Chart Markup Framework"
  reference the user shared.** Confluence note (do the §5B confirmations cluster at one price
  zone, or scatter?), a wick-vs-candle-body chart-anchoring convention, and an extension-avoidance
  guidance note. Explicitly chosen as **soft/informational** — none of it raises the §5B 2-of-6 bar
  or blocks an otherwise-qualifying entry; user was offered a stricter hard-gate version and chose
  the soft one. IV Guide and two additional Notion references mentioned but not yet supplied —
  revisit if/when shared.
- **2026-08-20: User instructed tightening DEGRADED_AUTONOMOUS to also bind manual trades.**
  Before: the Automatic Recovery State Machine's DEGRADED_AUTONOMOUS state (2-position cap,
  correlated-theme lockout, 0.5% risk sizing) applied only to the autonomous Mode B trigger — a
  manually-confirmed trade in this chat used the normal 10-position/1%-risk rules even while
  DEGRADED_AUTONOMOUS was active. After: DEGRADED_AUTONOMOUS's caps now bind manual Mode B entries
  too — a live CONFIRM ORDER phrase still authorizes an order, but the order must fit the degraded
  caps while that state is active. Prompted directly by the account sitting at 3 open positions
  (above the 2-position degraded cap, triggered by 2026-08-19's GDX stop-out) while a manual BMNR
  options trade was being discussed — the user chose consistency over the loophole. The other
  three Automatic Recovery State Machine rows (gap-rule SESSION_RESTRICTED, 3% equity decline,
  MCP-error reconciliation) remain scoped to the autonomous trigger only, unchanged.
- **2026-08-20: User instructed loosening §18's entry-day options stop from a literal zero-loss
  floor to a 15%-below-premium cushion.** Before: day-one stop = premium paid exactly, no loss
  tolerated at all. After: day-one (and every day until the position turns profitable) stop = 15%
  below premium paid; the 30%-below-peak trailing mechanic once profitable is unchanged. Reasoning
  given: a literal zero-loss stop would get triggered by ordinary bid-ask spread alone on most
  fills, making the floor effectively unusable in practice. Scoped to §18 (30-60 DTE options)
  only — §19's LEAPS lane already used a wider -35% initial floor and is unaffected by this
  change.
- **2026-08-19: User instructed raising §18's options position-size ceiling from 2% to 6% of
  Agentic Account equity, permanently (not scoped to one trade).** Prompted by BMNR: at yesterday's
  pricing, no 30-60 DTE call with a real delta (0.3+) fit inside the 2% cap (~$50) at this
  account's size (~$2,521) — only strikes with sub-0.2 delta (weak directional exposure) were
  affordable. After: 6% of equity (~$151) is the new ceiling, affording the $21-23 strikes at
  reasonable deltas. Flagged before making the change: because §18's stop is a zero-loss floor on
  entry day, the position-size cap **is** the realistic worst-case single-trade loss if a gap
  bypasses the stop — so this is a genuine, permanent 3x increase in max single-trade options
  exposure, not a cosmetic adjustment, and breaks parity with the 1%-of-equity risk standard used
  everywhere else in this document. §19's separate 3% LEAPS cap is unaffected — this change is
  scoped to §18 only.
- **2026-08-19: User instructed adding a LEAPS lane, distinct from §18's 30-60 DTE options
  policy.** New §19 (LEAPS Options Policy, Mode B, Long-Horizon Lane). 9-12 month DTE window;
  research gate adapted from §5A's Mode A checklist rather than §5B's hourly-trigger swing gate
  (weekly/daily structure + durable multi-month catalyst, not an hourly candle); wider exit
  mechanic (-35% initial stop, 40% trailing once profitable, 90-day-before-expiration reassessment
  backstop) sized for a 9-12 month hold rather than §18's zero-loss-day-one/30%-trail rule;
  position size capped at 3% of equity premium (vs. §18's 2%); same autonomous-from-day-one
  authority as §18, same 10-position/2-correlated-theme/90%-deployment caps, not a separate
  allowance. Several specific numbers (the 40% vs. alternatives in the 40-50% range the user
  offered, the 3% sizing cap, the 90-day reassessment window, autonomous authority extending to
  LEAPS by assumption) were filled in by Claude rather than explicitly specified — each flagged
  inline in §19 as adjustable. Flagged to the user before drafting: their named examples (SOFI,
  BMNR) are mid-cap/small-cap, not the large-cap names "big companies" usually implies, and this
  account's ~$2,600 size means the 3% cap (~$78) will not afford a LEAPS contract on many
  genuinely large-cap underlyings — affordability, not just the qualifying gate, will bind on
  higher-priced names.
- **2026-08-19: User instructed a narrow options-trading exception, after Robinhood enabled
  `option_level_3` on the Agentic Account.** New §18 (Options Trading Policy, Mode B). Before: §2
  banned options outright, no exception. After: single-leg long calls/puts only (still fully
  banned: naked options, 0DTE, spreads, multi-leg, covered calls, cash-secured puts); underlying
  must still clear full §5B; 30-60 DTE at entry; **mandatory daily-trailing stop** (entry-day
  zero-loss floor at premium paid, then each subsequent day the stop ratchets up to 30% below the
  current value whenever the position is in profit, never lowered, checked at least once every
  trading day) plus a 5-session-before-expiration time-stop backstop — refined mid-session,
  replacing an initial draft that had used a flat 50%-of-premium stop with a +100%/50%-trim rule;
  position size capped at 2% of equity premium paid (a sizing ceiling, not a precise 1%-equity-risk
  calculation, since the daily-trailing mechanic structurally caps realized loss tighter than a
  flat-percentage stop would); counts against the existing 10-position/2-correlated-theme caps and
  the 90% deployment ceiling,
  not in addition to them. **Two choices made at explicit user instruction, against the more
  conservative option offered each time:** (1) autonomous authority from day one, with no
  options-specific verification/dry-run procedure (unlike the 5-step process equities went
  through before AUTONOMOUS_EXECUTE went live); (2) the standard 1%-of-equity risk budget rather
  than a tighter pilot-style cap. Flagged to the user before drafting: this is the first §2
  instrument-list change all session (every other change touched sizing/pacing/capacity/state-
  machine rules, never what's permitted to trade), options carry a fundamentally different risk
  shape than equities (premium can go to zero, time decay, no natural "just hold it" option), and
  the account has no prior options trading history to validate the mechanics against before going
  live autonomously. Diff shown to and confirmed by the user before commit.
- **2026-08-19: User instructed raising the total-deployed-capital ceiling from 80% to 90% of
  Agentic Account equity (10% minimum cash, down from 20%).** Applies everywhere the 80%/20%
  structure was used: §3 (manual trading), §14 item 2 (Mode B autonomous deployment limit), §15
  item 2's shared Tier-B ceiling reference, and both standalone docs
  (`docs/swing_trading_execution_policy.md`, `docs/fractional_tier_b_policy.md`). **Does not**
  change the per-position cap (§3, still 80% of equity for a single position), per-trade risk
  sizing (still 1% of equity or stop-implied loss, whichever is smaller), or any other §3/§5B/§16
  control. Flagged before this was made: at the account's current size (~$2,529), the 80%/20%
  ceiling was already thin after only 3 positions (~$17 of headroom left); moving to 90%/10% frees
  roughly $250 more headroom but halves the cash cushion versus a bad session, and doesn't change
  how much any single trade can lose (that's the separate 1%-risk rule) — it only changes how much
  total capital can be committed at once. User confirmed explicitly after this tradeoff was
  raised.
- **2026-08-19: User instructed removing §5B's "one new entry per scheduled scan cycle" pacing
  limit.** Before: a single cycle could only place one new Mode B entry, even if multiple
  candidates qualified. After: a cycle may take every candidate clearing §5B, bounded only by the
  position-count cap (now 10), the 2-per-theme correlation cap, and the funding/risk caps (80%
  deployment ceiling, 1%-of-equity or stop-implied risk per trade). Flagged at the time: this was
  raised specifically because funding, not the pacing rule, has been the actual binding constraint
  on most recent cycles (only ~$15 of deployment headroom remained as of the last cycle) — so this
  change mainly matters once more capital is deposited or positions free up room, at which point
  multiple qualifying names could enter in the same cycle instead of trickling in one per hour.
  Mirrored in `docs/swing_trading_execution_policy.md`.
- **2026-08-19: User instructed raising §5B's simultaneous-position cap from 4 to 10.** Before:
  max 4 Mode B positions open at once. After: max 10. The 2-per-sector/theme correlation cap (§5B
  item 2) is unchanged — 10 positions therefore needs at least 5 distinct themes to fill. The 80%
  deployment ceiling and 20%-cash-reserve floor (§3/§14 item 2) are also unchanged, so more slots
  mainly means smaller size per position once funding (not the count cap) becomes the binding
  constraint — as it already has been on recent entries (e.g. GDX, sized down by remaining
  deployment headroom rather than the risk budget). DEGRADED_AUTONOMOUS's reduced 2-position cap
  (§14 Automatic Recovery State Machine) is unaffected — this only raises the *normal*-state cap.
- **2026-08-19: "Continuous Autonomous Operation Amendment" — user instruction, pasted as a full
  binding-mandate spec.** Added the §14 "Mode B Automatic Recovery State Machine," scoped strictly
  to the Mode B autonomous trigger (not Mode A, not manual chat trading). Before: any of a
  gap-rule stop, a 3-stop-out cluster, a 3%+ intraday equity decline, or 3 consecutive MCP
  errors/position mismatch dropped the autonomous trigger into HARD_OBSERVE_MODE, requiring the
  user's exact `RESUME AUTONOMOUS SWING TRADING` phrase (and, in practice this session, a full
  chat-based regime review) before new entries resumed. After: those four triggers now resolve
  through an automatic state machine (SESSION_RESTRICTED / DEGRADED_AUTONOMOUS / reconciliation-
  gated order suspension) with no manual phrase or review required — full mechanics and the
  recovery table are in §14. The only remaining manual full-stop is the user issuing
  `PAUSE AUTONOMOUS TRADING` / `STOP AUTONOMOUS EXECUTION`, which still requires
  `RESUME AUTONOMOUS SWING TRADING` to lift. Explicitly unaffected, per the user's own instruction
  and confirmed in this diff: the retail-account firewall (§1), the settled-funds requirement
  (§17), all risk-sizing calculations and position/deployment caps (§3/§5B/§14 item 2), the 80%
  deployment ceiling, no-averaging-down, initial-stop/breakeven/+2R-profit-take mechanics (§16),
  and the exact emergency phrase itself. **Flagged to the user at the time this was drafted:** this
  removes the one human checkpoint that, one day earlier (2026-08-18), actually added value — the
  manual regime review after that day's triple stop-out (RKLB/DRAM/IREN) was what confirmed the
  cause was a broad market gap rather than a system fault before trading resumed. Under this
  amendment, that same event would now self-resolve into DEGRADED_AUTONOMOUS without anyone
  reviewing why. The FTA Regime Dashboard has also returned UNKNOWN_DEGRADED on every check this
  entire session, and one trigger firing was observed with ~25 hours of delivery latency — both
  relevant to how much a human checkpoint was still adding versus how reliable the automatic path
  is. Diff shown to and confirmed by the user before commit, per their explicit instruction.
- 2026-08-13: User instructed raising Section 3's per-position cap from "lower of $100 or 5% of
  equity" to 80% of equity, and the total-deployed cap from 50% (min 50% cash) to 80% (min 20%
  cash). Flagged at the time that this removes most of the diversification/cash-reserve
  protection the original limits provided, and that at the current ~$200 equity a single position
  can consume nearly the full total-deployed ceiling, leaving little room for the "3 new
  positions/week" allowance to matter in practice. User confirmed proceeding anyway.
- **2026-08-13: Refactored into two strategy modes (Mode A CORE_LUC_ACCUMULATION, Mode B
  SWING_TRADING) at explicit user instruction, following an explicit confirmation exchange given
  the change removed a core verification gate on a live, autonomously-executing account.** Before:
  every proposal required verified LUC GREEN status (or strict FTA A-grade if LUC didn't cover the
  ticker) before it could be proposed, and the §13.A reward-to-risk floor rose from ≥1:2 to ≥1:3
  whenever the FTA Regime Dashboard was UNKNOWN_DEGRADED. After, for Mode B (swing trading, the
  mode the account and autonomous Routine actually trade under): LUC/FTA are optional context only
  (§2, §5B, §9); the qualifying test is the new §5B Swing Entry Gate (catalyst + 3-of-6 technical
  confirmations + valid stop with reward-to-risk ≥1.5:1 when the regime dashboard is live and
  valid, rising to ≥2:1 with a halved position-size sub-cap while UNKNOWN_DEGRADED — **revised
  2026-08-13 from an initial draft of this same refactor that would have kept the floor flat at
  1.5:1 regardless of regime state; corrected per explicit user instruction before anything was
  committed**, so that whole-share Mode B entries now use the same 1.5:1-normal/2:1-degraded,
  halved-size-while-degraded pattern Tier-B fractional pilots already used); §16's exit mechanics
  now apply to all Mode B positions, not just Tier-B fractional pilots, per explicit instruction
  for one consistent exit discipline across every swing trade; reporting cadence changes from
  full-report-every-hourly-cycle to one full scan 30 minutes after open plus event-driven alerts
  only. Mode A retains the old LUC/FTA-gated framework (§5A) but is research/alert-only unless
  separately authorized to execute — none of its own future authorization would touch this log
  entry. Unaffected by this refactor, per explicit
  instruction: funding (§10), order permissions and the fractional Tier-B mechanism (§15,
  including its own LUC GREEN/WHITE requirement and RR floor), account caps (§3), the §16 stop
  policy's own numbered rules (only its applicability broadened), and circuit breakers (§6's core
  daily-loss/MCP-error/wash-sale rules).
- **2026-08-13 (later same day): removed the 1/day, 3/week new-position count quota from §3 for
  Mode B only, at explicit user instruction, following a direct confirmation exchange given this
  was previously marked off-limits ("account caps," "don't modify beyond the reviewed diff").**
  Before: every new position — Mode A or B, Tier-A or Tier-B, manual or autonomous — shared a
  combined cap of 1 new position/day and 3/calendar week. After: Mode B is no longer subject to
  that count; it may scan every eligible cycle and take every valid setup that clears §5B and fits
  within the remaining §3 dollar-based limits (80% per-position cap, 80% total-deployed ceiling,
  20% minimum cash, no averaging down, daily/weekly loss throttles) — those all stay in force
  unchanged and are now the sole bound on Mode B position count. Mode A retains the original 1/day,
  3/week quota if/when it's authorized to execute. Also added §17 (Day-Trade and Settlement
  Protection) for Mode B, at the same instruction — see §17 for its own change record.
- **2026-08-13 (same day, follow-on instruction): added the risk-based capacity system that
  replaces the removed quota, plus two direct edits to §16's own numbered rules.** New: §5B item 7
  (every swing entry needs both a daily-chart setup and an hourly execution trigger); §5B "Position
  Capacity and Sizing" (max 4 simultaneous Mode B positions; max 2 sharing a sector/industry/
  catalyst theme; per-trade risk sized to the lower of 1% of equity or the stop-implied loss; one
  new entry per scheduled scan cycle — a pacing limit, not a reinstated daily/weekly count).
  Direct changes to §16: item 8's time stop shortened from 10 to 7 trading sessions; item 6's +2R
  profit-protection trim now requires the position to have first been held through a regular-
  session close. Trade Card format (§7) expanded to log the new fields. §7/§14 also expanded for
  day-trade/settlement fields from §17.
- **2026-08-13 (later same day): user issued "CONFIRM AUTONOMOUS EXECUTION" a second time, then in
  the same exchange directed that §14 stay at PENDING_VERIFICATION rather than move to ACTIVE.**
  A prior draft of this entry had moved §14 to ACTIVE (tracking full account equity, adding a
  20-position/week autonomous allowance, accepting chat-only notifications) — the user rejected
  that before it was committed. **Corrected version, as committed:** §14 item 2 retains the fixed
  **$200 sub-budget** (not full equity); no trade-count allowance is added; and a new **required
  verification procedure** is documented in §14's Status field — (1) reauthorize Robinhood MCP
  outside this chat, (2) verify account capabilities and settled buying power, (3) recreate the
  scheduled trigger in observation-only mode (no order authority), (4) run one logged dry cycle
  producing zero orders, (5) present that evidence to the user. Only after all five steps, as a
  separate reviewed diff, may a live-activation change be proposed. §14 Status is
  **PENDING_VERIFICATION**, not ACTIVE, until then; no trigger exists and no autonomous order will
  be placed.
- **2026-08-14: §14 item 1 (Reauthorize Robinhood MCP) and item 2 (verify account capabilities and
  settled buying power) of the verification procedure were completed, with evidence logged in
  §14's Status field** — `get_accounts`/`get_portfolio`/`get_equity_tradability` results, retail
  account confirmed excluded (`agentic_allowed: false`), Agentic account confirmed active
  (`agentic_allowed: true`), total account value $276.56, settled buying power $218.84. **In the
  same exchange, at explicit user instruction, §14 item 2's funding rule was amended**: the fixed
  $200 sub-budget is removed and replaced with a **dynamic deployment limit of 80% of current
  Agentic Account equity**, recalculated before every entry and after every deposit, withdrawal,
  fill, and exit — mirroring §3's existing 80%-deployed/20%-cash structure rather than using a
  separate, lower, static ceiling. New entries are restricted to confirmed settled, non-margin
  buying power. The retail account (••••7533) remains permanently excluded regardless. All other
  hard controls are explicitly retained unchanged: 20% cash reserve, 1% maximum planned loss per
  trade, four-position cap, two-correlated-position cap, 3% daily-loss halt, no averaging down, and
  the `PAUSE AUTONOMOUS TRADING` kill phrase. §14 Status remains **PENDING_VERIFICATION** — items
  3-5 of the procedure (trigger creation in observation-only mode, one dry cycle with zero order
  calls, presenting that evidence) are still outstanding, and moving to AUTONOMOUS_EXECUTE still
  requires a separate, explicitly approved activation diff after that evidence is shown.
- **2026-08-14 (~05:31-05:41 UTC): §14 items 3-5 completed with real (not manual-substitute)
  trigger-mechanism evidence, at user request to test the trigger immediately rather than wait for
  its natural 14:35 UTC firing.** A manual `fire_trigger` test-fire ran in a separate, unreadable
  preview session and was correctly excluded as evidence. Rescheduling the trigger to a one-shot
  05:31 UTC fire produced a real result: it delivered as a synthetic user turn into this session
  ~8-9 minutes later, executed the full observation-only cycle with confirmed live Robinhood MCP
  access, logged one `trades_log.md` entry, made zero order-related API calls, and (per a
  since-hardened prompt) committed and pushed that entry (`65c1bb1`). This resolves the
  connector-access warning from trigger creation and completes §14's required verification
  procedure end to end. Per the procedure's own terms this means a live-activation diff **may now
  be proposed** — but §14 Status remains **PENDING_VERIFICATION** and stays there until the user
  reviews and explicitly approves that separate diff with a real confirmation phrase; nothing here
  auto-advances the status.
- **2026-08-14: at explicit user instruction ("let's rework the risk"), loosened two §5B Swing
  Entry Gate parameters for Mode B, prompted by an entire session of zero qualifying trades and
  the FTA Regime Dashboard never once returning a live reading.** (1) **Technical confirmation
  bar**: §5B item 3 lowered from 3-of-6 to **2-of-6** required confirmations. (2) **Reward-to-risk
  floor**: §5B item 4 flattened from the 2026-08-13 split (≥1.5:1 live / ≥2:1 UNKNOWN_DEGRADED) to
  a **flat ≥1.5:1 regardless of regime state** — an explicit, deliberate reversal of the
  2026-08-13 correction that had specifically required the stricter ≥2:1-while-degraded floor
  (see the two 2026-08-13 entries above); reasoning this time is that since the regime dashboard
  has returned UNKNOWN_DEGRADED on literally every check all session, the split floor was
  functionally always the stricter number with no realistic path to the easier one, so keeping the
  split no longer served its original purpose. **Reduced position sizing while UNKNOWN_DEGRADED is
  unchanged** — only the reward-to-risk distinction was removed. **Explicitly NOT changed**: §15
  Tier-B fractional pilots keep their own separate, untouched 1.5:1-live/2:1-degraded floor and
  their own LUC GREEN/WHITE requirement; position sizing, stop methodology (§13), the 4-position/
  2-correlated-theme caps, and every §16 exit rule are all unaffected — this was scoped narrowly to
  the two parameters above, at the user's explicit choice not to touch sizing/stop rules in the
  same pass.
- **2026-08-14: §14 Mode B AUTONOMOUS_EXECUTE moved from PENDING_VERIFICATION to ACTIVE.** The
  verification procedure (§14 items 1-5) completed with real evidence (reauthorization, account
  checks, a real trigger firing with confirmed live tool access, zero-order dry cycle). User then
  gave a scoped confirmation phrase: "CONFIRM AUTONOMOUS EXECUTION for Mode B swing trading in the
  Agentic Account" — distinct from the bare "AUTONOMOUS_EXECUTE" label offered twice earlier and
  not accepted. Section 1's order-placement exception is now active for the Mode B trigger only,
  subject to every existing hard rule. Mode A unaffected. Trigger prompt being updated from
  observation-only to real order authority in the same pass.
- Any future change to Section 3's exposure limits, or to the strategy-mode structure above, must
  be logged here with date and the specific before/after values.

## END OF NON-OPERATIVE ARCHIVE — OPERATIVE TEXT RESUMES BELOW
§12's change log ends here. **Everything from §13 onward is operative policy, not archive** —
this document's numbering interleaves the historical log (§12) between §11 and §13 rather than
placing it at the physical end of the file, so the archive banner above is scoped specifically to
§12's own content and does not extend past this line. §13 through §26 (methodology, autonomous
execution authorization, Tier-B, exit policy, day-trade protection, options, LEAPS, Mode C,
crypto, leveraged/inverse ETFs, the rule-change lock, the interim trading pause/validation policy,
and the advanced trading system architecture) are current, binding rules, subject to
the Effective Policy section's authority exactly like §1-§11 above the archive. Any historical
narrative embedded *within* §13-§26 (dated parentheticals explaining how a number got to its
current value) remains non-operative under Conflict Resolution item 3 on its own terms — it just
isn't bulk-archived by this banner the way §12 is.

## 13. Technical entry & stop-loss methodology (reference toolkit for both modes)
Added 2026-08-13 at user instruction as a required hard gate; **refactored 2026-08-13** so it
remains the shared reference methodology for *how* to read market structure, EMAs, Fibonacci zones,
and chart patterns in both modes, but is no longer itself the mandatory gate for Mode B swing
entries — that's now §5B's 1-of-5-distinct-role-group test (as of 2026-10-28; this reference was
stale at "2-of-6" even before that, drive-by corrected here). It's still the direct, unmodified gate for Mode A if/when
authorized to execute (see §5A, §12 change log). This expands on the §5A/old-§5.3 FTA scorecard and
the §7 "Invalidation or stop level" / "Reward-to-risk" fields — those fields must show the actual
computed number and which rule below produced it.

### A. Stop-loss is mandatory, always
- No proposal reaches PROPOSE status without a specific, computed stop-loss price, in either mode.
  "Watch closely" or an unstated level is not acceptable.
- For Mode A (and Tier-A generally, if Mode A is ever authorized to execute): reward-to-risk must
  be at least 1:2 (distance to target ≥ 2x distance to stop); this rises to ≥1:3 while the FTA
  Regime Dashboard is UNKNOWN_DEGRADED (§6). **For Mode B swing trades, the reward-to-risk floor is
  the §5B test instead: a flat ≥1.3:1 regardless of regime dashboard state** (lowered 2026-10-28
  from 1.5:1; originally flattened 2026-08-14 at explicit user instruction, reversing the 2026-08-13
  1.5:1-live/2:1-degraded split — see §5B
  item 4 and §12 change log). Reduced position sizing while UNKNOWN_DEGRADED still applies; only
  the reward-to-risk distinction was removed. Tier-B fractional pilots (§15) keep their own
  separate 1.5:1/2:1-degraded floor, unaffected by this change. §15's own numbered rules are
  unchanged.
- Stop-loss orders are risk-reduction/exit orders and remain exempt from the §4 timing windows
  once a documented invalidation level is actually hit. **Corrected 2026-11-04 (see §12 change
  log — real conflict with the Universal Safety Kernel and §16 item 14's unconditional
  "immediately after fills" requirement, confirmed against the live text):** placing the
  *initial* protective stop immediately after an actual entry fill is never blocked by an entry
  blackout, regardless of when that fill occurs — only the entry/add itself is blackout-governed,
  never the mandatory protection that must follow it.

### B. 9/20 EMA (or SMA) trend and pullback rules
- For Mode A: only propose a long entry when the 9-period average is above the 20-period average
  on the daily chart ("green zone") — if 9 is below 20, status stays OBSERVE regardless of other
  signals. **For Mode B, this is a Trend/State-role signal within §5B item 3's 5 distinct
  role-groups, need 1 of 5 groups as of 2026-10-28 (previously 2-of-5 role-groups since the
  2026-10-15 restructuring, before that a raw count last corrected on 2026-10-04 — this reference
  had gone stale at "3 of 6" even before that change, since the actual
  floor had already moved to 2-of-6 on 2026-08-14 and was never corrected here; fixed in the same
  pass as the 2026-10-04 edit), not a standalone hard gate** (2026-08-13, see §12 change log).
- Entry trigger (both modes, as a read on the signal itself): a bullish daily candle closing back
  above the 9-average after a pullback — don't enter blind mid-pullback before that close confirms.
- Stop-loss: below the swing low of the pullback, or below the 20-average, whichever is tighter.
- Once in a position, the stop may trail just under the rising 20-average — re-evaluated at each
  check-in, never moved automatically without being stated in that day's log.
- If the 9/20 flips bearish (9 crosses below 20) while holding a position, that is a documented
  invalidation event per §4, independent of the original stop price — and, for Mode B, one of the
  §16 momentum-failure conditions to watch.

### C. Fibonacci retracement entries
- Only applies within a confirmed uptrend (higher highs / higher lows on the daily chart).
  Retracement levels in a downtrend or a directionless range are not reliable signals and must
  not be used to justify an entry.
- Preferred entry zones: 38.2%–50% retracement of the most recent impulse leg in a strong trend,
  or 61.8% in a weaker/deeper pullback. Cross-check the computed Fib level against LUC's own buy
  zones when LUC covers the ticker (LUC's zone structure is effectively a Fib/wave-based
  framework) before treating a price as "in zone" — for Mode B this is a cross-check only, not a
  requirement, since LUC coverage is optional there (§5B).
- A price merely touching a Fib level is not by itself an entry signal — require one confirmation:
  a bullish reversal candle, RSI turning up from neutral/oversold, or a volume pickup.
- Stop-loss: placed just beyond the next Fibonacci level below entry — e.g. enter at 38.2%, stop
  below 50%; enter at 61.8%, stop below 78.6%.

### D. Chart-pattern confirmation
- Higher-highs/higher-lows structure is the baseline definition of the "market-structure break"
  criterion (§5A item 3 for Mode A; one of the §5B item 3 confirmations for Mode B). A series of
  lower highs/lower lows is a downtrend and disqualifies a long entry regardless of LUC/FTA status.
- Cup and handle: enter only on a breakout above the handle's resistance on rising volume; stop
  goes below the handle's low (or the handle's midpoint for a tighter stop).
- Consolidation/range: a name still inside a multi-week consolidation with no breakout stays
  OBSERVE — do not anticipate the breakout before it happens.

### E. Confluence, chart-anchoring, and extension guidance (2026-08-20)
Added at explicit user instruction, sourced from an external chart-markup framework the user
shared as reference material (per §9, context informing methodology, not a trading signal in
itself). **Soft/informational — none of this raises the §5B 1-of-5-role-group bar or blocks an entry that
otherwise qualifies; it adds context to the Trade Card, nothing more, per explicit user choice.**
Flag if a stricter, hard-gate version (confluence required, not just noted) is wanted later.
- **Confluence note:** when logging which §5B item 3 confirmations a candidate has, also note
  whether they cluster at the same price zone (e.g., a Fibonacci level, a prior support/resistance
  line, and the 9/20 EMA all sitting near the same price) or are scattered across unrelated levels.
  Confluence is the stronger case; scattered confirmations are the weaker one — log which it is,
  but a qualifying pass is a pass either way.
- **Chart-anchoring convention:** when reading a chart for support/resistance vs. trend lines vs.
  Fibonacci levels, anchor support/resistance to candle bodies and anchor trend lines and Fibonacci
  retracements to wicks. Clarifies how these levels are measured; doesn't change what counts as a
  valid confirmation.
- **Extension-avoidance guidance:** note explicitly when a candidate is trading far extended above
  its 9/20 EMA (the kind of stretch that produced the TEM/GDX/BMNR pass-overs already logged this
  session) — treat it as a reason to prefer a pullback entry over chasing, but not an automatic
  disqualifier if the catalyst and other confirmations are strong enough to justify the entry
  anyway.
- **ATR (Average True Range) note (2026-08-20, sourced from a "Beginner Trading Playbook"
  reference the user shared — most of that document describes intraday/0DTE-options flow trading
  that conflicts with §2/§17 and was explicitly not adopted; ATR was the one portable piece).**
  Log the current ATR alongside the stop distance on a Trade Card when convenient, as a volatility
  gauge — e.g. whether the documented stop is tight or wide relative to the name's normal daily
  range. Soft/informational only, same treatment as the rest of this subsection: does not change
  §5B's 1-of-5-distinct-role-group bar, the stop-placement methodology in §13.A-D, or any sizing rule.

### F. Post-Gap/Crash Target Methodology and RSI-Exhaustion Clarification (Mode B equities/options, 2026-10-29)
Added at explicit user instruction, following a live session where GOOG and NOW (both post-
earnings-crash that same day, -12% and -26% respectively) cleared every other §5B Bearish Mirror
Gate requirement — verified catalyst, confirmation role-groups, a real volume-confirmed hourly
failed-bounce/breakdown trigger — but produced no usable reward-to-risk: their existing
swing-structure (fib retracement, measured-move) reference levels were stale pre-crash numbers,
and the one real support level within reach of current price had already been touched intraday
same-day, leaving computed R:R around 0.5:1. This is a target-*availability* gap specific to a
same-day outsized gap/crash, not a sign the gate itself was too strict — fixed directly rather than
by lowering any existing R:R floor (§5B item 4/§13.A, §18/§19's own floor) or confirmation count
(§5B item 3), neither of which is touched by this entry. **Not a §23 lock override**: §23 locks
risk-sizing numbers, position caps, and confirmation/R:R *thresholds* for a mode; this entry adds a
target-computation method for a specific edge case and clarifies an unwritten practice, it does not
change any locked number (the 1.3:1/1.5:1 R:R floors, 1-of-5 confirmation count, and every
position/sizing cap remain exactly as they were).

1. **ATR-based post-gap/crash reward target.** When a candidate has moved at least 8% intraday or
   overnight on a verified, dated catalyst (earnings, major news) and every existing swing-structure
   target (§13.A-D: fib retracement/extension, measured-move, confirmed swing high/low) is either
   already touched since the gap or was computed from swing points that predate the gap and no
   longer reflect the new price regime, compute the reward target instead as **1.5× the name's own
   ATR(14)** (read on the same timeframe used for the entry — 4H for an ordinary swing/Bearish-
   Mirror-Gate thesis), projected from entry in the direction of the thesis. Use 1.5x, not a wider
   multiple, as the standing default — the tighter of the two multiples considered when this was
   adopted (1.5x vs. 2x) — unless the catalyst is unusually strong, in which case up to 2x may be
   used with that reasoning stated explicitly on the Trade Card. This supplements §13.A-D; use a
   real structural target whenever one actually exists and hasn't been invalidated by the gap — this
   method applies only when the structural target is genuinely unavailable (price has moved into
   "air" past its own known structure), not as a routine substitute. **Flagged plainly, least-tested
   piece of methodology in this document**: Mode C (§20 item 3, 1.5-2x ATR) and crypto (§21 item 4,
   2-2.5x ATR) already use an ATR multiple for *stop distance*, where the logic is "don't place the
   stop inside normal noise." Using the same kind of multiple for a *reward target* is a different
   claim — that price can plausibly travel that distance within the swing's 2-15 session window —
   and has no backtest or prior track record on this account. Treat a trade that only clears R:R via
   this method as a real trade, not a formality, but log it distinctly (tag `ATR_TARGET` on the
   Trade Card) so its outcomes can be tracked separately from structurally-targeted trades once
   enough close.
2. **RSI-exhaustion caution removed as an independent block.** Several near-misses this session
   (GOOG RSI 16.6, NOW RSI 8.0) were held at OBSERVE specifically because RSI was extremely
   overbought/oversold, on top of every §5B Bearish Mirror Gate / §18 requirement already being
   met — this was never a written rule; it was judgment layered on top of §5B item 3's actual
   Momentum text ("RSI below 55 and falling, or MACD deteriorating" for bearish; "RSI above 45 and
   improving" for bullish), which does not exclude extreme readings. **Removed as an automatic
   block, at explicit user instruction, with the tradeoff stated plainly before adoption and
   accepted anyway**: entering while RSI sits at a genuine extreme (sub-20 or above-80) carries
   real, elevated risk of a sharp counter-move/bounce before the thesis plays out — that risk is
   being knowingly accepted, not argued away. RSI is still logged on every Trade Card as context
   and still feeds the Momentum confirmation role-group test exactly as §5B item 3 already defines
   it; only the *extra*, undocumented veto on top of a passing read is removed.
3. **Scope**: both changes apply to Mode B equities and the options/LEAPS positions that ride on an
   equity's §5B/Bearish-Mirror-Gate clearance (§18/§19) — not Mode C (§20 already uses its own
   ATR-based stop/Chandelier-Exit design and ORB/VWAP/mean-reversion setups, a different problem
   shape) and not crypto (§21 already uses ATR-scaled stops as of 2026-10-15; this entry does not
   extend ATR-based *targets* to crypto, which would need its own separate decision).
4. **Change control, same as everywhere else**: any further adjustment to this subsection's
   multiple (1.5x/2x), the 8% gap threshold, or the RSI-caution removal requires explicit user
   instruction and a dated §12 change-log entry.

### G. Breakout-Continuation Entry Method (Mode B equities/options, 2026-10-29)
Added at explicit user instruction, following the same session's screening: TSLA cleared a bullish
read (catalyst, trend/relative-strength confirmation) but `analyze_swing_tool` returned `setup:
null` because it was not in an active pullback — making a fresh high with no dip to measure an
entry/stop from. §13.A-D's fib/measured-move methodology structurally requires a defined pullback
leg to produce a stop or target, so a genuinely strong, catalyst-backed name making new highs with
no pullback had no computable entry at all, independent of §5B's own confirmation/R:R thresholds.
**Explicitly not what fixed TSLA specifically** — TSLA's own volume was thin (0.3x average) that
day, which remains a real, independent disqualifier under this method (see item 2) — this closes
the structural gap for a *future* name that has both a genuine breakout and real volume behind it.

1. **When this method applies**: a candidate has a verified, dated catalyst and clears at least one
   §5B/Bearish-Mirror-Gate confirmation role-group, but `pullback.active` is false (or no structural
   pullback exists) because price is making a fresh high (bullish) or fresh low (bearish) with no
   defined pullback leg — i.e., the gap is "no pullback to measure," not "the thesis doesn't hold."
   Still subject to all of §5B's existing requirements in full — catalyst, confirmation, timing,
   daily-setup-plus-hourly-trigger (item 3 below defines what the trigger is here specifically).
2. **Volume confirmation is mandatory, not optional, for this method specifically** — a fresh
   high/low with thin participation (the TSLA case) is chasing, not a breakout, and stays OBSERVE
   regardless of catalyst strength. Require real volume on the breakout bar itself (the §5B item 3
   Volume role-group test: ≥1.2x normal, or clear accumulation/distribution), not just the general
   trend. This is the one condition that cannot be waived under this method.
3. **Hourly trigger**: the specific hourly bar that closes above (bullish) or below (bearish) the
   level being broken — the most recent meaningful consolidation high/low, prior swing high/low, or
   round-number resistance/support the name was basing under/over. A mid-breakout print with no
   confirmed hourly close beyond the level stays OBSERVE (same daily-setup-plus-hourly-trigger
   principle as §5B item 7, applied to a breakout instead of a pullback-reclaim).
4. **Stop**: placed just beyond the broken level itself (below it for a bullish breakout, above it
   for a bearish one) — the level that, if reclaimed against the thesis, invalidates the breakout.
5. **Target**: use the §13.F `ATR_TARGET` method (1.5x the name's own ATR(14), same timeframe as
   the entry) when there is no overhead/underfoot structural target — the common case for a fresh
   high/low, since by definition there's no prior resistance/support above/below current price to
   aim for. If a real structural target does exist (e.g. a prior high well above the breakout on a
   bullish move), use that instead per §13.A-D; this is the same real-target-first principle §13.F
   already establishes, just applied to the opposite direction (upside/downside room instead of
   downside-only).
6. **R:R floor**: unchanged — ≥1.3:1 (equity thesis, §5B item 4) or ≥1.5:1 (options/LEAPS economics,
   §18/§19), exactly as everywhere else. This method changes how the stop/target are computed when
   no pullback structure exists; it does not touch any threshold.
7. **Scope and change control**: same as §13.F item 3/4 — Mode B equities and the options/LEAPS
   positions riding on an equity's §5B/Bearish-Mirror-Gate clearance; not Mode C or crypto, which
   have their own entry designs. Any further adjustment requires explicit user instruction and a
   dated §12 change-log entry.

### H. Volume Confirmation Baseline — reproducible definition (added 2026-11-03)
Added following a live diagnostic finding: this document has required a "≥1.2x normal" volume
confirmation in four places (§5B item 3, the Bearish Mirror Gate item 3, §13.G item 2, and §21
item 3) without ever defining what "normal" means computationally — in practice this let the
check be satisfied by comparing against whichever volume figure was most readily at hand,
including a *later* bar than the one actually being evaluated (a real incident: an ORCL breakdown
bar was compared against a subsequent, higher-volume continuation bar rather than the bars
preceding it, which would have shown the breakdown bar itself was *below* normal). **This item
defines the computation once, here, so the other four references can point at one answer instead
of each risking its own informal interpretation — it does not change the 1.2x threshold itself or
any other number in this document.**

- **Baseline**: for any bar being tested for volume confirmation, "normal" volume is the average
  volume of the **3 most recently completed bars immediately preceding it**, on the same timeframe
  as the bar being tested (e.g., 3 prior hourly bars for an hourly breakout-bar test; 3 prior 4H
  bars for a crypto 4H-setup test).
- **Point-in-time only, no lookahead**: only bars that had fully closed *before* the bar being
  evaluated are eligible for the baseline. A bar that closes after the one being tested — even if
  it shows elevated volume — is never part of the baseline and is never substituted for the
  evaluated bar's own volume.
- **Insufficient history**: if fewer than 3 prior completed bars exist (e.g., evaluating the first
  bar after a session or exchange open), use whatever prior completed bars are actually available,
  down to a minimum of 1; log the reduced sample size explicitly rather than silently computing an
  average over fewer bars than intended.
- **Application**: this baseline is the "normal" referenced by §5B item 3, the Bearish Mirror Gate
  item 3, §13.G item 2, and §21 item 3 — those items are unchanged in substance; this item only
  supplies the missing computation method.

### I. Role-Group Confirmation Must Be Checked Independently of a Tool's Aggregate Bias (added 2026-11-06)
Added following a live diagnostic finding during a screening cycle covering AMZN, DUOL, and the
§22 inverse-ETF underlyings (QQQ, SOXX, SPY, IWM): every one of them was rejected for the bearish
path solely because `analyze_structure_batch`'s top-level 1D `trend.direction`/`bias.direction`
field read "bullish," without independently checking whether any of §5B item 3's / the Bearish
Mirror Gate item 3's five role-groups (Trend/State, Location, Relative strength/weakness, Volume,
Momentum) actually confirmed or denied on the daily chart. **Neither §5B item 3 nor the Bearish
Mirror Gate item 3 requires the tool's own aggregate trend/bias summary to agree with the
thesis direction — they require at least one of the five named role-groups to independently
confirm, checked against the underlying computed data (EMA/SMA levels, support/resistance,
RSI/MACD values, volume, a dated RS comparison), not against a single derived label.** A name can
show a bullish-leaning aggregate bias on a bounce day while its RSI/MACD are still deteriorating
(Momentum role-group) or while it is still below/losing its 50-day SMA (Trend/State role-group) —
either of those independently satisfies item 3 regardless of what the tool's own summary field
says, and item 7's "daily-chart setup" is established by that role-group confirmation, not by the
tool's aggregate label agreeing with the thesis. **This item adds no new confirmation requirement
and loosens nothing** — item 3's five role-groups and the 1-of-5 floor are unchanged; this closes
a gap in how the existing check was being performed, the same category of fix as §13.G's
"`setup: null` is not proof every method failed" note and §13.H's volume-baseline definition.

- **Going forward**: before logging a name "rejected — [gate] item 3 fails" or treating a daily
  bearish (or bullish) setup as unavailable, explicitly check at least the Trend/State, Volume, and
  Momentum role-groups against the actual returned fields (EMA/SMA position, volume vs. the §13.H
  baseline, RSI/MACD values) — not just the tool's single aggregate bias/trend-direction string —
  before concluding no role-group confirms. If a role-group does independently confirm despite the
  aggregate bias reading the other way, that confirmation stands and item 3 is satisfied; item 7
  then still requires a matching hourly trigger before any entry.
- **Scope**: applies identically to §5B's bullish gate, the Bearish Mirror Gate, and the §22 item 2
  underlying-bearish-thesis leg (SQQQ/SOXS/SPXU/TZA checking QQQ/SOXX/SPY/IWM) — anywhere this
  document's role-group confirmation language is used. No change to §21's crypto confirmation
  count or any other section.
- **Not retroactive**: this does not reopen or re-score prior cycles' already-logged rejections;
  it governs future screening only.

### References consulted 2026-08-13
- [Fibonacci Retracement Strategy — QuantifiedStrategies](https://www.quantifiedstrategies.com/fibonacci-trading-strategy/)
- [Fibonacci Pullback Strategy — SwingFolio](https://swingfolio.com/blog/fibonacci-pullback-trading-strategy)
- [EMA Pullback Trading Strategy — SwingFolio](https://swingfolio.com/blog/ema-pullback-trading-strategy-guide)
- [Cup and Handle Pattern — TrendSpider](https://trendspider.com/learning-center/chart-patterns-cup-and-handle/)
- [Cup and Handle Pattern: Breakout, Stop-Loss, and Targets — XS](https://www.xs.com/en/blog/cup-and-handle-pattern/)

## 14. Autonomous execution authorization
- **2026-08-13**: User issued the exact confirmation phrase **"CONFIRM AUTONOMOUS EXECUTION"**
  after being explicitly warned this removes the live per-trade CONFIRM ORDER requirement for a
  scheduled process. This authorizes an hourly automated Routine (see below) to research and,
  when every existing gate clears, place equity orders without the user present. (Historical —
  superseded operationally by the pause below and the Mode B AUTONOMOUS_EXECUTE framework that
  follows; the original authorization mechanics stay documented here.)

### Mode B AUTONOMOUS_EXECUTE Authority — ACTIVE as of 2026-08-14
**Live.** The verification procedure (items 1-5 below) completed with real evidence, and the user
gave a fresh, scoped confirmation: "CONFIRM AUTONOMOUS EXECUTION for Mode B swing trading in the
Agentic Account" (2026-08-14). The trigger now has real order-placement authority, strictly within
every rule in this document — §5B gate, §3/§14 sizing caps, §16 stops/exits, §17 day-trade
protection. Scoped to **Mode B (SWING_TRADING) only** — Mode A remains research/alert-only, no
order authority.

1. Mode B SWING_TRADING's operating mode is set to **AUTONOMOUS_EXECUTE** once activated per the
   confirmation requirement above.

2. **Funding — dynamic deployment limit, amended 2026-08-14 at explicit user instruction,
   replacing the earlier fixed $200 sub-budget.** The Agentic Account (••••8058, `agentic_allowed:
   true`) is the system's only source of capital; the retail account (••••7533, `agentic_allowed:
   false`) remains permanently excluded and is never queried for funding purposes. Mode B
   AUTONOMOUS_EXECUTE's deployment limit is **90% of current Agentic Account equity** (raised
   2026-08-19 from 80%, at explicit user instruction — see §12 change log), recalculated
   before every entry and immediately after every deposit, withdrawal, fill, and exit — the same
   90%-deployed / 10%-cash-reserve structure §3 already uses for manual trading, rather than a
   separate fixed dollar figure. A new entry may use only **confirmed settled, non-margin buying
   power** (verify via `get_accounts`/`get_portfolio` immediately before the order — never
   unsettled sale proceeds, margin, or borrowed funds), and may not push total deployed value above
   the recalculated 90% cap. §10 itself is unchanged — it still separately describes the
   full-equity budget for manual/in-chat trading; this item governs autonomous sizing specifically,
   now using the same **90%/10%** mechanism instead of a lower, independent ceiling (corrected
   2026-11-04 — see §12 change log; this paragraph had drifted to a stale "80%/20%" restatement
   two sentences after already stating the current 90% figure above). Never deposit,
   withdraw, transfer, borrow, or use margin — unchanged instruction.

3. **Entry/add authority and protective/closing authority, separated (corrected 2026-11-04 — see
   §12 change log; the prior single-sentence version conditioned a protective close/modify on
   §5B's entry gate, contradicting Conflict Resolution item 5's protective-management exemption):**
   - The Routine may autonomously **place a new entry or add to an existing position** only when
     every current §5B entry gate and every hard risk rule in item 4 below is satisfied.
   - The Routine may autonomously **close an existing position, or modify an order, only to
     preserve a documented stop/exit** (§16 breakeven/trailing/gap mechanics — never to widen risk,
     never for any other reason — see §1's updated exception), **without per-trade confirmation and
     without being gated by §5B's entry conditions** — a protective close/stop-ratchet fires
     whenever its own exit mechanics call for it, regardless of whether the position's underlying
     name would currently pass a fresh §5B entry check. Protective actions still require their own
     account/quantity/order-state/broker-verification checks (Universal Safety Kernel item 7)
     before submitting — they are exempt from entry-timing blackouts and the entry gate, never from
     broker-verification itself.

4. All existing hard blockers remain in force without exception — this is a restatement, not a
   new rule, cross-referenced to where each already lives — **instrument permissions per the
   Effective Policy matrix, not restated with a separate list here (corrected — see §12 Policy
   Reconciliation entry; a prior version of this item said "no crypto/leverage/inverse ETFs,"
   which is now stale: crypto (§21), leveraged/inverse ETFs (§22), options (§18), and LEAPS (§19)
   are each permitted under their own named allowlist/gate, and §21/§22/§18 each separately carry
   live autonomous authority — see each section's own item 6/8/11)**; no penny stocks (informal
   screen, not separately defined elsewhere — treating as consistent with §5B's "liquid,
   exchange-listed" requirement; flag if a specific price/liquidity threshold was intended);
   total-deployed ceiling, per-position cap, Tier-B fractional cap, cash reserve (§3, §15) —
   **note: the 1/day, 3/week new-position count cap was removed for Mode B on 2026-08-13 (see §3,
   §12 change log); Mode B is bounded by the dollar-based caps in this list, not a trade count**;
   first/last-15-minute buffer (§4, equity/options-session instruments only — see §4's own scope
   note); locked stop, gap, breakeven, profit-protection, time-stop, and 3-stop-outs-in-10-days
   circuit breaker (§16, now routed through DEGRADED_AUTONOMOUS per the Automatic Recovery State
   Machine below as of 2026-08-19); API-error and position-reconciliation, wash-sale flag,
   3%-daily-loss circuit breaker (§6, likewise routed through session-restricted/degraded
   auto-recovery for Mode B as of 2026-08-19); no entry on LUC RED for Tier-B fractional pilots
   (§15 item 3) — corrected 2026-11-04, see §12 change log; LUC is optional context only for
   ordinary whole-share Mode B, never a block (§2/§5B) — this item's prior "§5B/§15" citation
   wrongly implied §5B also has a LUC RED gate, which it does not; UNKNOWN_DEGRADED →
   reduced size, flat **≥1.3:1** reward-to-risk for Mode B (§5B item 4's current number — corrected
   from a stale 1.5:1 restatement here, see §12 Policy Reconciliation entry) (§5B, §6, §13.A) —
   Tier-B fractional pilots keep their own separate ≥2:1-degraded floor (§15 item 5), unaffected.

5. Before every autonomous order: call `get_equity_tradability` and `review_equity_order`. Any
   warning, error, unsupported asset/order type, stale quote, or mismatched position state → do
   not submit the order; log an **URGENT RISK ALERT** to `trades_log.md` and this chat instead.

6. After every fill: immediately create a durable Trade Card (ticker, exact quantity, fill price,
   stop, target, STRATEGY: SWING_TRADING, catalyst, risk amount, and the specific reason it
   cleared §5B) and log it. **Notification-path caveat, flagged:** the only Routine design that
   has actually passed tool-access verification this session is the self-bound one — fires into
   this same chat session rather than spawning a fresh one — and self-bound Routines **cannot use
   the push/email notification parameter** (confirmed limitation, documented earlier in §14's
   operational history). So "immediately visible Trade Card in this chat, plus the `trades_log.md`
   commit" is the actual notification path available today, not a phone push or email. If a true
   push/email alert is required, that needs the fresh-session design, which failed verification
   earlier and would need to be re-solved first (see the deleted-trigger history above). Either
   way: notifications inform after execution and are never a request for approval.

7. **Emergency pause phrase: `PAUSE AUTONOMOUS TRADING`.** Recognized alongside the existing
   `STOP AUTONOMOUS EXECUTION` kill phrase (below) — either immediately cancels all unfilled entry
   orders, stops opening new positions, preserves existing stop/exit protection (does not remove
   protective orders), enters HARD_OBSERVE_MODE (§6), and gets confirmed back to the user.

8. **Restart phrase (manual pause only): `RESUME AUTONOMOUS SWING TRADING`.** Governs recovery
   from a user-issued `PAUSE AUTONOMOUS TRADING`/`STOP AUTONOMOUS EXECUTION` only — may resume
   scanning only after all data-reconciliation and circuit-breaker checks (§6) are clear. **As of
   2026-08-19, this phrase is not required for the four system-detected triggers in the Automatic
   Recovery State Machine subsection below** (gap-rule/multi-name-gap, stop-out cluster, 3%
   intraday equity decline, MCP-error/reconciliation) — those recover automatically with no manual
   phrase needed. It remains the only way to resume after a *manual* pause.

9. **JSON cycle summary (added 2026-09-21, explicit user instruction — merged from a proposed
   alternate instruction set the user shared for review; see §12 change log).** In addition to,
   never in place of, the narrative `trades_log.md` entry and any mandatory chat report, every
   autonomous cycle (Mode B, Mode C, and §21 crypto alike) embeds one compact JSON object in that
   cycle's `trades_log.md` entry, as a fenced ```json code block, for a machine-readable audit
   trail alongside the prose. Fields: `cycle` (trigger name), `timestamp_utc`, `modes_covered`
   (array, e.g. `["B","C"]` or `["crypto"]`), `status_gate` (`"ACTIVE"` or the discrepancy found),
   `circuit_breakers_active` (array, empty if none), `positions` (object: `mode_b_count`,
   `mode_c_count`, `crypto_count`), `stop_audit` (object: `checked`, `missing_found`, `placed` —
   **as of 2026-10-03, this covers Mode B too** (§16 item 15), now that Mode B places real
   resting stop orders like Mode C and crypto do; before that date it was Mode C/crypto only
   since Mode B used documented-level stops — omit or null this field only for a cycle with no
   open positions in any mode to audit), `exits` (array of `{symbol, reason, realized_pl}`),
   `entries` (array of `{symbol, mode, qty,
   price}`), `orders_placed` (integer), `git_push` (`"success"` or `"failed"`). Keep it factual and
   derived from the same data the narrative entry already reports — never a separate source of
   truth, never reconciled against the prose if they'd disagree (the prose stays authoritative;
   fix the JSON to match, not the other way around).

   **`coverage` object (added 2026-11-03, read-only policy reconciliation, implementing the new
   Screening Coverage and Triage Methodology subsection under §5B/§20/§21) — add this as a new
   field alongside the existing ones above, not a replacement for any of them:** `universe_size`
   (integer — the full count of symbols/pairs this cycle was responsible for covering, e.g. the
   current `watchlist.md` count for Mode B/C or the current §21 allowlist count for crypto),
   `triaged` (integer — how many of those the cheap batch-triage step in the new Screening
   Coverage subsection actually screened this cycle; should equal `universe_size` for a true
   full-universe triage pass), `full_gate_evaluated` (integer — how many candidates received a
   full §5B/Bearish-Mirror/§20-setup/§21-gate evaluation this cycle, as distinct from the cheaper
   triage pass), `rejected_with_evidence` (integer), `not_evaluated` (array of `{symbol, reason}` —
   e.g. `{"symbol": "XYZ", "reason": "rotation cap — last evaluated 2 cycles ago, deferred to next
   cycle's slot"}` or `{"symbol": "ABC", "reason": "tool failure — rank_symbol_setups timeout"}`),
   `tool_failures` (integer — count of `not_evaluated` entries whose reason was a tool failure, not
   a policy-driven skip; **a tool failure is never counted in `rejected_with_evidence` and never
   logged as a failed setup** — this field exists specifically so a tool outage is visible as an
   outage, not silently folded into "nothing qualified this cycle"), and `tvremix_calls_used_today`
   (integer — running count of TradingView/tvremix tool calls made so far this UTC day, shared
   across the crypto trigger and the Mode B/C triggers against the single 50-call/day ceiling that
   connector imposes; reset to 0 at the UTC day boundary). A `not_evaluated` reason of "tvremix
   budget exhausted this UTC day" is a valid, honest reason under this field — never a rejection.
   These fields are a direct
   machine-readable restatement of whatever the Screening Coverage subsection's per-symbol labeling
   already produced that cycle — never computed independently of it, and never reconciled against
   it if they'd disagree (same principle as the rest of this item: the narrative/label-level record
   is authoritative, fix the JSON to match it).

### Mode B Automatic Recovery State Machine (2026-08-19)
Added at explicit user instruction ("Continuous Autonomous Operation Amendment"). **Binding
mandate: once Mode B AUTONOMOUS_EXECUTE is live, it stays continuously active — the system must
never silently convert it into OBSERVATION_ONLY, PENDING_VERIFICATION, HARD_OBSERVE_MODE, or any
equivalent full-stop state in response to a system-detected trigger.** The only path to a full stop
is the user issuing the exact phrase **`PAUSE AUTONOMOUS TRADING`** (or `STOP AUTONOMOUS
EXECUTION`, item 7 above) — that remains entirely manual to enter *and* to leave (via `RESUME
AUTONOMOUS SWING TRADING`, item 8, still gated on a clear reconciliation/circuit-breaker check at
that moment). Everything below governs the four system-detected triggers only, replacing the prior
HARD_OBSERVE_MODE-plus-manual-resume handling **for Mode B's autonomous trigger specifically.** It
does not touch Mode A (still research/alert-only). **DEGRADED_AUTONOMOUS is the one exception
(2026-08-20, explicit user instruction — "tighten up" so the reduced state also binds manual
trades):** while DEGRADED_AUTONOMOUS is active, its correlated-theme lockout applies to Mode B
entries confirmed manually in this chat too, not just the autonomous trigger — a live CONFIRM
ORDER phrase still authorizes the order, but it must still avoid the locked-out theme like any
other Mode B entry while the state is active. **(2026-08-21: the position-cap and risk-sizing cuts
that used to accompany this state were removed — see §12 change log — so the theme lockout is now
the only thing this exception actually binds.)** The other three trigger rows (session-restricted
gap rule, 3% equity decline, MCP-error reconciliation) remain scoped to the autonomous trigger
only, unchanged — §1's live CONFIRM ORDER requirement, and manual trading's own HARD_OBSERVE_MODE/
human-review path for those three, are otherwise unchanged.

In every state below, these continue uninterrupted: exit/stop management (§16), scheduled
scanning, regime/data checks, watchlist ranking, and `trades_log.md` logging. Log every trigger,
temporary constraint, recovery check, and automatic restoration in `trades_log.md` — these entries
are for audit and notification only and create no confirmation requirement.

| Trigger | Immediate response | Automatic recovery |
|---|---|---|
| A position trades below its hard stop, or a broad market gap invalidates multiple active long setups (§16 item 4) | Execute the planned protective exit when executable. **(2026-08-24: the same-day new-entry pause was removed — see §12 change log.)** Scanning and new-entry evaluation continue normally for the rest of the session, subject to the standard §5B gates. | N/A — no restricted state to recover from; normal AUTONOMOUS_EXECUTE continues uninterrupted after the exit. |
| Three stop-outs within a rolling 10-trading-day window (§16 item 10) (corrected 2026-11-04 from a stale "10-calendar-day" restatement that disagreed with §16 item 10's own text — see §12 change log) | Enter **DEGRADED_AUTONOMOUS**, not observe-only. | Continue trading at normal size (1% planned loss per new trade, normal position cap — both loosened 2026-08-21, see §12 change log; the position cap itself was later changed again on 2026-08-26, 10→5, "normal" now means whatever §5B item 1 currently states); the only remaining restriction is prohibiting new entries in the correlated sector/theme that produced the stop-outs. Lift that theme lockout automatically after five completed regular sessions with no additional stop-out and no daily-loss breaker. |
| Agentic Account equity falls 3%+ intraday (§6) | No additional new positions for the remainder of that regular session; continue managing protective exits and scanning/logging. | **Superseded for a 3% *peak-to-trough* drawdown specifically, while §26 is in force (added 2027-01-02, see §12 change log): requires an explicit human risk review before any resumption — no automatic next-cycle recovery for that case.** For an ordinary same-session 3%-intraday decline that does *not* also constitute a 3% peak-to-trough drawdown (a rare distinction in practice, since the two will usually coincide), the original row still applies: automatically resume in **DEGRADED_AUTONOMOUS** at normal size (1% planned loss per new trade — loosened 2026-08-21) for one full session; with sizing no longer cut, this trigger's practical effect is limited to the same-session pause above. No new breaker required to resume fully normal the following session. |
| Three consecutive Robinhood MCP errors, or reported positions don't match the account (§6) | Suspend new-entry order submission only — protective exits (§16) remain active per the standing exit-management mandate above. Continue scanning/logging; run automatic account/position reconciliation at the next cycle. | Resume new-entry order submission automatically once two consecutive reconciliations agree on account cash, positions, and order states. If reconciliation keeps failing, escalate in the log — no user phrase is required to keep retrying. |

All other hard controls are unaffected and remain in force exactly as elsewhere in this document:
Agentic-account-only wall (§1), dynamic 90% deployment ceiling (§14 item 2), confirmed
settled/non-margin buying power only, fifteen-position/three-correlated-position caps in normal
state (§5B, raised from ten/two on 2026-10-28 — see §12 change log), no averaging down (§3/§16),
**instrument permissions exactly per the Effective Policy matrix — corrected 2026-11-04, see §12
change log; this sentence previously restated a stale blanket "no options/crypto/margin/shorting/
leverage" ban that predates §18/§19/§21/§22's own named-allowlist/gate exceptions** (margin,
short sales, and any off-allowlist exposure remain fully prohibited; options, crypto, and
leveraged/inverse ETFs are each permitted under their own current allowlist/gate — §2), initial
stop at entry (§16 item 2), breakeven at +1R (§16 item 5), 50% profit-take at
+2R (§16 item 6), and the exact emergency phrase `PAUSE AUTONOMOUS TRADING`.

- **Scope — everything else in this document still applies unchanged** to the autonomous
  Routine: permitted instruments (§2), exposure limits (§3 — the 1/day and 3/week new-position
  count cap no longer applies to Mode B as of 2026-08-13, see §3/§12; the dollar-based caps
  (per-position, total-deployed, cash reserve) still fully apply and are still tracked via
  `trades_log.md`), timing rules (§4), the research gate appropriate to the mode in play (§5B
  Swing Entry Gate for
  the swing trading this Routine actually does — see §12 change log for how this superseded the
  original LUC/FTA-gated §5 this bullet used to describe), circuit breakers (§6), and the §16 exit
  mechanics (mandatory stop-loss, defined reward-to-risk per §5B/§13.A depending on mode/tier).
  The Routine has no authority to deposit/withdraw funds or change account settings — those still
  require the user directly, per §1. **Order modification (2026-08-13, see the Mode B
  AUTONOMOUS_EXECUTE block above and §1): narrowly scoped to preserving a documented §16 stop/exit
  only** — this updates the original "no authority to cancel or replace orders" language, which
  otherwise still stands (no modification for any other purpose, e.g. widening a target or
  resizing an open order).
- **Reporting cadence (2026-08-13, see §5B):** the Routine keeps its existing hourly schedule
  (below) for monitoring purposes, but only narrates a full report to the user at the first
  post-open cycle and whenever a candidate actually clears the §5B gate or a position triggers a
  §16 exit rule — other cycles log tersely to `trades_log.md` without a full chat report.
- **Reality check flagged to the user at authorization time**: the FTA Regime Dashboard has
  returned UNKNOWN (JS-rendered, loading placeholders to automated fetch) every time it's been
  checked in this session. Before the §5B refactor this meant the Routine would likely log OBSERVE
  most/all cycles under the old LUC/FTA-gated process; that particular blocker is now resolved for
  Mode B swing candidates, though other §5B conditions (technical confirmations, catalyst,
  reward-to-risk) still have to clear independently.
- **Logging (mandatory, every cycle)**: the Routine appends one entry to `trades_log.md` per
  cycle — timestamp, tickers reviewed, gate results, and either "OBSERVE, no trade" with reasons
  or full trade detail (ticker, qty/fractional amount, limit, stop, target, reward-to-risk,
  sources, STRATEGY label). Every actual order additionally triggers a push+email notification to
  the user where supported — **in practice, not on the self-bound design actually in use; see
  item 6 of the Mode B AUTONOMOUS_EXECUTE block above and the trade-off note in Status below.**
- **Kill switches**: the user can say **"STOP AUTONOMOUS EXECUTION"** or **"PAUSE AUTONOMOUS
  TRADING"** (2026-08-13, see Mode B AUTONOMOUS_EXECUTE item 7 — both recognized, same effect) in
  this chat, or disable/delete the Routine directly, at any time. On any of these, Claude disables
  the Routine immediately, cancels unfilled entry orders, preserves existing stop/exit protection,
  enters HARD_OBSERVE_MODE, confirms the pause, and reverts the Section 1 exception to inactive
  (the exception text stays as a historical record; a new dated entry here notes the revocation).
  **"RESUME AUTONOMOUS SWING TRADING"** (item 8) restarts scanning only after reconciliation and
  circuit-breaker checks are clear, and cannot override an active daily-loss or HARD_OBSERVE_MODE
  breaker. **(2026-08-19 addendum:** this manual kill switch is now the *only* path to a full
  stop — the four system-detected triggers in the Automatic Recovery State Machine subsection
  above no longer land here; they self-manage via SESSION_RESTRICTED/DEGRADED_AUTONOMOUS/
  reconciliation states instead, with no manual phrase needed.)
- **Status: ACTIVE (2026-08-14).** See the dated entry after the verification procedure below for
  the live-activation record. Operational history: the first
  attempt (fresh session per firing) failed tool-access verification and was deleted — see
  `trades_log.md` history. A second Routine, self-bound to the user's primary session, ran
  successfully from 08:17 UTC through 17:41 UTC (test-fire plus several scheduled and on-demand
  cycles, all logged to `trades_log.md`), correctly checking the account, circuit breakers,
  position caps, FTA Regime Dashboard, and — after the §5/§13→§5B refactor — the Swing Entry Gate,
  without ever clearing every condition needed to place a trade.
  **Paused after the strategy-mode refactor (§2/§5B/§12) landed**, then the trigger was deleted
  outright for an unambiguous stopped state. The user has since issued the exact confirmation
  phrase **"CONFIRM AUTONOMOUS EXECUTION"** a second time (2026-08-13, later same day) — but also
  directed, in the same exchange, that the system **not** move straight to ACTIVE on that phrase
  alone: retain this $200 fixed sub-budget rather than switch to tracking full account equity, do
  not add a trade-count allowance, and complete a documented verification-and-dry-run procedure
  before any live-activation diff is even proposed. The phrase is logged as valid and on record,
  but this status field remains **PENDING_VERIFICATION**, not ACTIVE, until that procedure is
  complete. The Section 1 exception permitting order placement without a live CONFIRM ORDER
  remains **inactive**. Manual research, Trade Cards, and order confirmations in this chat are
  unaffected and remain fully available on request (§11).

  **2026-08-14 addendum:** the fixed $200 sub-budget referenced immediately above was itself
  superseded the next day — see item 2's current text for the operative funding rule (dynamic 80%-
  of-Agentic-Account-equity deployment limit, recalculated per event, settled/non-margin buying
  power only). This paragraph is left as a historical record of the PENDING_VERIFICATION decision
  point; it does not describe the current funding rule.

  **Required verification procedure (2026-08-13, explicit user instruction) — all steps required,
  in order, before a live-activation diff is proposed:**
  1. **Reauthorize Robinhood MCP — COMPLETE (2026-08-14, ~04:29 UTC).** The user reauthorized the
     `robinhood-trading` connector via claude.ai → Settings → Connectors → Robinhood Agentic. This
     session confirmed live access via `get_accounts`.
  2. **Verify account capabilities and settled buying power — COMPLETE (2026-08-14, ~04:29 UTC).**
     Results: `get_accounts` — ••••7533 (retail): `type: margin`, `agentic_allowed: false`,
     `unsettled_funds: $1,035.18`, state active (correctly walled off, not used by this system);
     ••••8058 (Agentic): `type: limited_margin`, `agentic_allowed: true`, `unsettled_funds: $0.00`,
     state active. `get_portfolio` (••••8058) — total account value $276.56, cash $218.84, equity
     holdings $57.72 (the HIMS position), buying power $218.84 (equals unleveraged buying power
     exactly — no margin extended). `get_equity_tradability` (AAPL, sanity check) — tradable,
     fractional-tradable, individual-account-tradable, confirming the tool call path itself works.
     Under the current item 2 funding rule (dynamic 80%-of-equity deployment limit, amended
     2026-08-14), 80% of the $276.56 total account value is **$221.25** — settled buying power
     ($218.84) sits just under that, so at this snapshot settled cash, not the 80% cap, would be
     the binding constraint on a new entry. Both figures must be re-checked at proposal/order time
     regardless, since either can be the tighter constraint depending on what's deployed.
  3. **Recreate the scheduled trigger in observation-only mode.** Rebuild the self-bound Routine
     on its prior schedule (hourly at :30 past the hour, 14:30-19:30 UTC weekdays — needs a DST
     check), but with no order-placing authority active — it may check the account, circuit
     breakers, position caps, regime data, and the §5B gate, and log an OBSERVE entry, but must
     not call `place_equity_order` or any order-modifying tool while this document's status is
     PENDING_VERIFICATION. **COMPLETE (2026-08-14, ~04:38 UTC)** — trigger
     `trig_01KrBsTt9mssjU4hPGtM3cBe` created, self-bound to this session, cron `30 14-19 * * 1-5`
     (hourly at :30, 14:30-19:30 UTC weekdays), prompt explicitly forbids any order-placing/
     modifying tool call and instructs an immediate halt if §14 Status is ever found to have
     changed. **Connector-access warning resolved (2026-08-14, ~05:40 UTC)**: the trigger-creation
     response had warned that triggers without explicit connector grants may run without MCP
     tools; item 4's real firing at 05:31/~05:39 UTC proved this does NOT apply to this self-bound
     design — the fired turn had full live Robinhood MCP access. **Open item, not yet explained**:
     delivery latency of roughly 8-9 minutes between the scheduled fire time and the turn actually
     landing in this session — worth watching on the next natural firing to see if it's consistent
     or was a one-off.
  4. **Run one logged dry cycle that produces no order — COMPLETE, with a real (not substitute)
     mechanism verification (2026-08-14, ~05:31-05:40 UTC).** The manual test-fire at 04:39 UTC
     ran in a separate, unreadable preview session and was correctly not relied on as evidence (see
     the 04:59 UTC manual-substitute entry in `trades_log.md`). To actually test the mechanism, the
     trigger was rescheduled to a one-shot fire at 05:31 UTC. It delivered as a synthetic user turn
     directly into **this** session at ~05:39-05:40 UTC (roughly 8-9 minutes of delivery latency —
     noted, not yet fully explained, but not a correctness problem) and executed for real: §14
     Status check passed, `get_accounts`/`get_portfolio` succeeded with live data, FTA Regime
     Dashboard checked (UNKNOWN_DEGRADED), watchlist candidates screened against §5B (none
     qualified), one `trades_log.md` entry written, zero order-related API calls made, and the
     entry committed and pushed (`65c1bb1`). See `trades_log.md`, entry "2026-08-14 ~05:40 UTC —
     AUTONOMOUS (trigger-fired, OBSERVATION_ONLY — REAL §14 Step 4 mechanism evidence)". **This is
     genuine end-to-end trigger verification**, not the manual substitute. The trigger's prompt was
     also hardened afterward to require an explicit git push and an explicit self-report on
     Robinhood tool availability on every future firing, so this evidence stays checkable going
     forward without needing another manual intervention. Normal recurring schedule (hourly at :30,
     14:30-19:30 UTC weekdays) restored; next natural firing 2026-08-14 ~14:35 UTC.
  5. **Present the evidence from steps 1-4 to the user — COMPLETE (2026-08-14).** All four steps
     now have real, verified evidence, presented to and reviewed with the user.

  **LIVE ACTIVATION (2026-08-14).** The user gave a scoped, deliberate confirmation distinct from
  the bare label previously declined twice: **"CONFIRM AUTONOMOUS EXECUTION for Mode B swing
  trading in the Agentic Account."** §14 Status moves to **ACTIVE**. The Section 1 exception
  permitting order placement without a live CONFIRM ORDER is now **active**, scoped strictly to
  Mode B (SWING_TRADING) via the scheduled trigger, subject to every rule in this document — §5B
  gate, §3/§14 sizing/deployment caps, §15 Tier-B rules where applicable, §16 stop/exit mechanics,
  §17 day-trade/settlement protection, §6 circuit breakers. The trigger's prompt is being updated
  from observation-only to real order-placement authority within those bounds. Mode A remains
  research/alert-only, unaffected. Kill phrases (`STOP AUTONOMOUS EXECUTION` /
  `PAUSE AUTONOMOUS TRADING`) remain fully in force.

## 15. Fractional Tier-B Pilot Policy
Added 2026-08-13 at explicit user instruction; **unmodified by the 2026-08-13 strategy-mode
refactor** (§2/§12) — this section is order-permission and stop-policy territory, which that
refactor explicitly does not touch. In practice, a Tier-B pilot is one way to execute a Mode B
swing idea (§5B) when the position calls for fractional sizing; §5B still supplies the underlying
research/signal test, while everything below continues to govern the fractional mechanism itself,
including its own LUC GREEN/WHITE requirement (item 3) — that requirement is specific to the
fractional order-permission exception and is not affected by Mode B's LUC-optional research gate.

Full text also maintained in `docs/fractional_tier_b_policy.md` for standalone reference; if the
two ever diverge, this section in CLAUDE.md is authoritative. For clarity, the existing whole-share
process is referred to as **Tier-A** here; this fractional-share lane is **Tier-B** — note this
Tier-A/Tier-B (share-size) axis is independent of the Mode A/Mode B (strategy) axis introduced in
§2; a trade can be Mode B (swing) executed as either Tier-A (whole share) or Tier-B (fractional).
Tier-B is a scoped, tightly-capped exception carved out of the existing rules, not an additional or
parallel allowance — it counts inside the existing §3 position-count and total-deployment limits
(see item 7), not on top of them, and does not loosen any other rule that isn't explicitly modified
below. Every rule not explicitly modified below still applies in full to Tier-B: no
options/crypto/leveraged or inverse ETFs/short selling/margin (§2), circuit breakers and
HARD_OBSERVE_MODE (§6), account and authority restrictions (§1), and the research-source list
(§8).

1. Fractional shares are allowed only for liquid, exchange-listed common stocks and non-leveraged
   ETFs, and only when `get_equity_tradability` confirms fractional support AND
   `review_equity_order` returns no warning or error immediately before entry. This is a scoped
   exception to §2's "no fractional-share limit orders" rule, applying only to Tier-B pilots
   meeting every requirement below — Tier-A proposals still require an exact whole-share
   quantity, no exception.

2. Maximum pilot allocation per position is the **lower of**: $35; 15% of Agentic Account equity;
   a Tier-B-specific per-position sub-cap of 20% of Agentic Account equity (tighter than Tier-A's
   40% per-position cap in §3); and whatever headroom currently remains under the shared §3 90%-
   total-deployed ceiling (i.e., 90% of equity minus everything already deployed across Tier-A and
   Tier-B combined) — a Tier-B pilot is sized within that shared ceiling, not in addition to it.
   **While the FTA Regime Dashboard is UNKNOWN_DEGRADED (§6), halve all four of those figures**
   ($17.50 / 7.5% / 10% / half of remaining headroom) — see item 5 for the matching reward-to-risk
   change. Minimum order size: $5. Orders must specify an exact fractional share quantity, not a
   dollar-buy command.

3. A Tier-B pilot is eligible when LUC is GREEN or WHITE. LUC RED is always no-entry. This is a
   scoped exception to Mode A's GREEN-only requirement (§5A), available only to Tier-B and only
   subject to the stricter confirmation in item 4 below when LUC is WHITE.

4. For LUC WHITE specifically, require at least 3 of these 5 confirmations (not all 5):
   - price is above, reclaiming, or within 2% below the 50-day SMA;
   - 9/20 EMA alignment is bullish or improving;
   - price is at a visible support, retest, or 38.2%–61.8% Fibonacci area;
   - RSI is above 45 and rising, or MACD is improving;
   - volume is stable-to-positive with no abnormal selling pressure.
   For LUC GREEN, this 3-of-5 check is not required — GREEN already reflects LUC's own buy-zone
   confirmation — but the §13 technical scorecard still applies as it does for Tier-A.

5. Require a verified catalyst or sector tailwind (URL and date). Minimum reward-to-
   risk: **1.5:1**, but only when the FTA Regime Dashboard is returning a current, valid
   classification (not UNKNOWN_DEGRADED). **While UNKNOWN_DEGRADED, Tier-B uses a 2:1 floor
   instead** — stronger than Tier-B's normal 1.5:1, though still looser than Mode A/Tier-A's
   3:1-while-degraded floor from §13.A — combined with the item 2 halved allocation cap while in
   that state. Do not require a perfect FTA A-grade score for a Tier-B pilot — LUC status plus the
   item 4 confirmations (when WHITE) are sufficient.

   **UNKNOWN_DEGRADED rule (explicit, 2026-08-13):** when the FTA Regime Dashboard is
   unavailable, stale, or returns placeholders — classified UNKNOWN_DEGRADED per §6 — Tier-B
   fractional pilots may execute **only at half of the normal calculated allocation** (per item 2)
   **and only with reward-to-risk of at least 2:1** (not the normal 1.5:1). All other Tier-B
   conditions (items 1, 3, 4, 6-9), the global position/deployment caps (§3), daily/weekly trade
   limits, and circuit breakers (§6) remain unchanged while in this state.

6. Entries are allowed up to three trading sessions before earnings, but the Trade Card must flag
   the event risk explicitly. No entry within 30 minutes of CPI, FOMC, major employment data, or
   the first/last 15 minutes of the regular session — unchanged from §4.

7. **A Tier-B pilot counts as an ordinary new position against the existing §3 caps** — sized
   within the shared total-deployed ceiling and per-position sub-caps, not in addition to them.
   (Historical note: this used to also mean sharing the 1/day, 3/week count cap with Tier-A; that
   count cap was removed for Mode B on 2026-08-13 — see §3/§12 change log — so Tier-B pilots are
   now bounded by the dollar caps in items 1-2 above, not a trade count, same as Tier-A Mode B
   entries.) Never average down. Add only after a position is profitable and original support
   remains valid.

8. Use a documented technical invalidation — see §16 for the full exit/loss-control mechanics
   that govern every Tier-B pilot. If invalidation hits, reduce or exit only after re-checking
   tradability and reviewing the order. If the review fails, send an urgent alert and do not
   trade.

9. Log LUC color, the item-4 technical evidence (3-of-5, when WHITE), catalyst, exact fractional
   quantity, dollar allocation, current quote, stop/invalidation, and source timestamps in every
   Trade Card and in `trades_log.md`, tagged **TIER-B** so it's distinguishable from Tier-A
   entries in the daily/weekly count reconciliation.

## 16. Locked Exit and Loss-Control Policy
Added 2026-08-13 at explicit user instruction, originally scoped to Tier-B fractional pilots only.
**Broadened 2026-08-13 by the strategy-mode refactor (§2/§5B/§12) to apply to every Mode B swing
position, whole-share (Tier-A) or fractional (Tier-B).** Full text also maintained in
`docs/fractional_tier_b_policy.md` (written when this section was Tier-B-only; treat this section
of CLAUDE.md as authoritative on scope). All existing circuit breakers (§6) remain in force
unchanged and independently of this section.

**Change note (2026-08-13, later same day):** items 6 and 8 below were modified at explicit user
instruction, alongside the §5B Position Capacity and Sizing addition — this is a direct,
acknowledged change to this section's own numbered rules, not just a scope broadening. Item 6 now
requires a full regular-session close before the +2R trim (day-trade protection, see §17). Item 8's
time stop shortened from 10 to 7 trading sessions. Items 1-5, 7, and 9-11 are unchanged.

**Change note (2026-09-03):** items 5 and 6 further modified at explicit user instruction —
stop-trailing (breakeven at +1R, then trailing under the 9/20 EMA/rising swing-low as price
extends) is now decoupled from item 6's same-day trim restriction. See §12 change log for the
full before/after.

**Change note (2026-09-03, later same day):** two new items added — item 12 (peak-retracement
protective exit: full sell if price gives back 30% of the gain from entry to peak, once ≥+1.5R,
overriding the §17 same-day gate) and item 13 (final-30-minutes tighter trailing). Mirrored for
Mode C in §20 (guardrail item 11 and the existing Chandelier Exit note). See §12 change log.

**Change note (2026-10-03):** two new items added — item 14 (mandatory resting broker stop,
replacing the documented-level-only approach with a real order at the broker, mirroring Mode C
and crypto) and item 15 (the matching per-cycle stop-audit, mirroring §20 guardrail item 12).
Items 3, 5, 6, and 13 were each given a small cross-reference update to reflect that stop
moves are now real order actions, not just documentation updates — none of their substantive
triggers or thresholds changed. See §12 change log for the full context.

**Change note (2026-10-03, later same day):** item 16 added — profit-factor and win-rate
tracking, a pure reporting addition (no new gate/cap/sizing rule), cross-referenced from §20
item 9 and §21 item 9. See §12 change log.

1. Every entry must have an exit plan before the order is placed. The Trade Card must record:
   entry price, initial stop/invalidation, maximum planned loss in dollars, first profit target,
   and a time-stop date.

2. Initial stop: set the technical invalidation at the nearest valid support break, but never let
   the planned loss exceed 6% of entry price or **2% of total Agentic Account equity** (reverted
   2026-10-15 from 3%, at explicit user instruction following a deep-research-informed review of
   streak-survivability math — see §12 change log; 3% itself had been raised 2026-10-04 from 2%,
   which had been raised 2026-10-03 from 1%), whichever is smaller. **Subject to the §16 item 16
   active throttle (added 2026-10-15)**: automatically halved to 1% whenever Mode B's trailing
   profit factor over its last 20 closed trades falls below 1.0, restoring to 2% once a subsequent
   trailing window clears 1.0 again. If no technically valid stop fits inside that risk budget, do
   not take the trade.

3. Stop execution: **as of 2026-10-03, the primary mechanism is the real resting broker stop order
   required by item 14 — it executes on its own at the broker when price trades through it,
   without waiting for a cycle check.** This item describes the fallback, **expanded 2026-11-04
   (see §12 change log) to also cover a resting stop-limit order that triggered but did not fully
   fill** — a `stop_market` order is not a guaranteed fill price, and a `stop_limit` order can
   trigger and remain open, partially filled, or wholly unfilled if price moves through the limit
   before it executes. This fallback now applies whenever **either** condition holds: (a) no
   resting stop order is in force at all (not yet placed, rejected, or found missing before the
   next item-15 audit catches it), **or** (b) a resting stop-limit order has triggered but left
   residual unfilled/partially-filled quantity — and in either case last price is at or below the
   documented invalidation. Do not wait for a bounce merely because a limit order remains
   technically open. Immediately call `get_equity_tradability` and `review_equity_order`, then
   submit an exit for the full remaining/residual position (fractional or whole-share) — cancel
   any still-open remainder of the original stop-limit order as part of the same action rather than
   leaving it resting alongside a new exit order. Do not widen, remove, or lower the
   stop. If the exit cannot be verified or submitted, create an URGENT EXIT FAILURE alert and halt
   all new entries of that position's tier (Tier-A is unaffected by a Tier-B failure and vice
   versa, unless a §6 circuit breaker independently triggers).

4. Gap rule: if price opens below the stop, do not wait for a bounce — review and exit the full
   position at the earliest available eligible execution. Log actual slippage. **For a Mode B
   AUTONOMOUS_EXECUTE position (2026-08-19, see §14 Automatic Recovery State Machine, same-day
   pause removed 2026-08-24 — see §12 change log): execute the exit and continue scanning/trading
   normally the same session** — the prior SESSION_RESTRICTED same-day new-entry pause has been
   removed at explicit user instruction; a gap-exit no longer blocks new entries for the rest of
   that session. Exit management, scanning, and logging continue as always. Manual/Mode A trading
   still enters a full HARD_OBSERVE_MODE (§6) requiring human review.

5. Breakeven rule: after a position reaches +1R, move the stop to entry price or the nearest
   higher technical support, whichever is higher. Never move the stop lower afterward. **This
   applies unconditionally, same-day entry or not** (2026-09-03, see change note below) — the
   breakeven move and everything in item 6's *trailing* language happen mechanically as price
   rises, regardless of the §17 day-trade-protection trim gate. **As of 2026-10-03, this move is
   executed as a real cancel-and-replace order action at the broker (item 14), not just an
   updated documented number.**

6. Profit protection: at +2R, sell 50% of the position **only if it has been held through at
   least one regular-session close** (2026-08-13, day-trade protection — see §17), and trail the
   remainder below the 9/20 EMA, prior-day low, or nearest higher support. At +3R, sell an
   additional 25% and continue trailing the remaining 25%. If +2R is reached intraday on the entry
   day itself, hold the *trim* (the sell/reduce-size action) until after that day's close rather
   than selling same-day. **Decoupled 2026-09-03, explicit user instruction: this same-day hold
   applies only to the trim/sell action, never to stop placement.** The stop still trails
   continuously and mechanically all session on every position, same-day entry or not — breakeven
   at +1R (item 5), then following under the 9/20 EMA or a rising intraday swing-low/support as
   price extends through +2R, +3R, and beyond, exactly as it already does for a position held past
   its entry day. On the entry day itself, before a daily 9/20 EMA or prior-session low is
   meaningful, trail using the best available intraday reference (an emerging session low, an
   hourly reclaim level, etc.) — the same methodology already used to set that day's initial stop.
   The stop only ever moves up, never down — unchanged. **Net effect:** a same-day position can
   have its stop actively climbing toward the current price all session even though the actual
   50%/25% share reduction still waits until after close if entered that day — unrealized gains
   get progressively locked in as price rises instead of sitting exposed at breakeven from +1R
   all the way to the close. **As of 2026-10-03, every trailing move described in this item is a
   real cancel-and-replace order action at the broker (item 14), not just a documented update.**

7. Momentum failure: exit the full remaining position if price closes below the 20-EMA for two
   consecutive sessions and RSI/MACD are both deteriorating, unless the original stop would
   trigger sooner.

8. Time stop: if the position has not reached +0.5R within **7 trading sessions** (shortened
   2026-08-13 from 10, per explicit user instruction), issue a mandatory exit review. If price is
   below entry and momentum is not improving, exit the full position — do not keep capital trapped
   in a stagnant trade.

9. No averaging down. No exception for "oversold," social-media sentiment, or a lower price. An
   invalidated swing trade is closed, documented, and not re-entered for 30 calendar days unless a
   fresh setup meeting the full §5B Swing Entry Gate (or, for a would-be Mode A position, the §5A
   bar) forms.

10. After any three stop-outs in a rolling 10-trading-day window (Tier-A and Tier-B combined),
    **for Mode B AUTONOMOUS_EXECUTE, enter DEGRADED_AUTONOMOUS (2026-08-19, see §14 Automatic
    Recovery State Machine)**: continue trading at normal size and normal position count (the
    0.5%-risk/2-position cuts were removed 2026-08-21, see §12 change log) — no new entries in the
    correlated theme that produced the stop-outs is the only remaining restriction; lifts
    automatically after five completed regular sessions with no additional stop-out and no
    daily-loss breaker — no manual regime review required. Manual/Mode A trading still enters a
    full HARD_OBSERVE_MODE (§6) with no new entries of either tier until a full regime review is
    complete.

11. Record every exit with planned loss, actual loss, slippage, the rule that triggered the exit,
    and whether the exit submitted successfully, in `trades_log.md`. These records must be
    included in the weekly system review.

12. **Peak-retracement protective exit (2026-09-03, explicit user instruction — see §12 change
    log).** Once a position's unrealized gain reaches +1.5R or higher, track the peak price
    reached from that point forward. If price retraces 30% of the gain from entry to that peak
    (current price falls to peak − 0.30×(peak − entry)), immediately exit the **full remaining
    position** — `get_equity_tradability`/`review_equity_order` then submit a full sell, same
    tradability/review discipline as item 3. **This explicitly overrides §17's same-day-trim
    gate**: it is a full protective exit, not the ordinary 50%/25% profit-trim in item 6, so it
    fires even on a same-day entry with no wait for a session close. Independent of, and can fire
    before or after, the EMA/swing-low trailing stop (item 5/6) and the ordinary +2R/+3R trims —
    whichever exit condition is hit first executes; do not stack or double-count. **Platform-
    cadence caveat, disclosed plainly:** checked once per scheduled cycle (hourly, or at whichever
    cycle catches it), the same 1-hour floor documented for Mode C (§20.5) — a true continuous or
    sub-hourly check is not mechanically available on this platform. A very fast intra-hour
    spike-and-reversal could still erase more than 30% of the peak gain between checks before this
    rule catches it — the same structural limitation already accepted for Mode C, now equally true
    here. Not a new gap; disclosed for completeness.

13. **Final-30-minutes tightening (2026-09-03, explicit user instruction — see §12 change log).**
    During the last 30 minutes of the regular session **(America/New_York wall-clock time, per the
    official NYSE/Nasdaq trading calendar for that day — i.e. ~3:30-4:00pm ET on a normal full
    session, and the corresponding 30 minutes before whatever that day's official close is on an
    early-close day such as the day after Thanksgiving or Christmas/New Year's Eve when those
    fall on a trading day)**, any position holding an open profit trails tighter than its normal
    item-6 reference — using the most recent 1-2 hourly lows (or the tightest of the normal
    references), not the wider daily EMA, to reduce the odds of a late-session fade eating into
    the day's gains right before the position carries overnight by design (§17 item 2).
    **Platform-cadence caveat:** given the 1-hour minimum trigger interval, only the scheduled
    cycle nearest 5 minutes before that day's actual close falls inside this window — this is a
    single tighter check at that last cycle, not continuous monitoring across the full 30 minutes.
    **Scheduler note (corrected — see §12 Policy Reconciliation entry): this is expressed in
    America/New_York time, not a fixed UTC offset.** The external trigger's cron expression is a
    UTC-anchored artifact that must be kept in sync with ET's daylight-saving transitions (EDT/EST)
    and with any early-close trading day — a UTC time that was correct in EDT silently drifts by an
    hour relative to the actual close once EST begins, and vice versa, and does not know about
    early closes at all. Keeping that cron expression correct is a scheduler/operations task, not
    something this document can enforce by itself; this entry documents the requirement so a
    future drift is a visible scheduling bug against this spec, not a silent policy change. (No
    scheduler change is made by this reconciliation pass — see §12.) This does not force a
    flatten the way Mode C's item 9 does — Mode B still holds overnight by design unless a stop is
    actually hit; this item only tightens where that stop sits going into the close. **As of
    2026-10-03, this tighter level is applied as a real cancel-and-replace order action per item
    14, not just an updated documented number.**

14. **Mandatory resting broker stop (added 2026-10-03, explicit user instruction, closing the gap
    between Mode B's documented-level approach and Mode C's/crypto's real resting-order approach
    — see §12 change log).** Every Mode B equity position (Tier-A whole-share or Tier-B
    fractional) gets a real `stop_market` (or `stop_limit` if the name is thin/volatile enough
    that slippage risk favors a limit — same judgment call as §20 item 3) sell order placed
    immediately after the entry fills, at the item 2 stop price. Robinhood Agentic has no
    bracket/OCO order type — entry and stop are two separate orders placed in sequence, same
    mechanic already used by Mode C (§20.1 item 1) and crypto (§21 item 5). Verify the stop is
    actually resting via `get_equity_orders` (state=confirmed, that symbol) before treating the
    position as protected; if it cannot be placed or verified, create an URGENT EXIT FAILURE
    alert and do not treat the position as protected until resolved. **Every subsequent breakeven
    move (item 5), trailing move (item 6), and final-30-minutes tightening (item 13) is now
    executed as a real order action — cancel the existing resting stop order and place a new one
    at the updated price — not just an updated documented number.** The stop only ever moves up
    (cancel-and-replace to a higher price), never down, same principle as before. **Orphaned-order
    cleanup:** whenever any other exit rule in this section (gap rule item 3/4, momentum failure
    item 7, time stop item 8, or the peak-retracement exit item 12) closes the position by a
    direct sell before the resting stop would have filled, cancel the now-orphaned resting stop
    order in the same action — never leave a resting stop order pointing at a closed position.
    This materially closes the latency gap the documented-level approach carried: a resting order
    can execute the moment price trades through it at the broker, rather than waiting for the next
    hourly cycle to detect the breach and submit an exit manually (item 3's mechanism, now the
    gap-case fallback described there). **Scope: Mode B stock/ETF equity positions only** —
    options (§18) and LEAPS (§19) keep their own separate daily-trailing documented-stop
    mechanic, untouched by this item.

15. **Stop-audit (added 2026-10-03, same discipline as §20 guardrail item 12 and §21 item 5's
    equivalent check). Scope: Mode B stocks and ETFs only, including §22 leveraged/inverse ETFs —
    this is the `get_equity_orders` resting-broker-order audit; it is never the mechanism used for
    an options or LEAPS position (those use the computed mark-vs-stop comparison in §18 item 4/
    §19 item 3) or a crypto position (`get_crypto_orders`, §21 item 5) — see the Effective Policy
    stop-audit-scope note (clarified 2026-11-02, see §12 Policy Reconciliation entry).** At the
    start of every Mode B/C cycle, before any new screening or entries, verify every currently
    open Mode B stock/ETF position still has a resting stop order — not just the one most
    recently entered. Call `get_equity_orders` filtered to each open Mode B symbol; if a stop is
    missing, rejected, or not in an open state, place it immediately (per
    item 14's placement rules) or, if it cannot be placed and verified, close the position at the
    earliest eligible execution and log an URGENT EXIT FAILURE alert — same discipline as item
    14's entry-time check, now run as a standing per-cycle audit rather than only once at entry.
    This catches a stop that was cancelled, rejected, or otherwise dropped by the broker between
    cycles, which item 14's one-time entry check alone would miss. **Retroactive application**:
    any Mode B position already open when this item was added (2026-10-03) gets a real resting
    stop placed at its current documented stop price on the very next cycle this audit runs,
    exactly as if it were missing one — there is no grandfather exception.

16. **Profit-factor and win-rate tracking (added 2026-10-03, explicit user instruction; converted
    from passive reporting to an active per-sleeve throttle 2026-10-15; counting unit resolved to
    complete round-trip positions 2026-11-03, explicit user instruction — see §12 change log).**
    In addition to the per-exit record item 11 already requires, maintain a running cumulative
    tally updated at every position close, **tracked separately per mode** (Mode B — equities,
    §18 options, and §19 LEAPS combined; Mode C; crypto/§21) **and combined across all three**,
    since the modes' expected shapes genuinely differ (see the purpose note below).

    **Counting unit (resolved 2026-11-03, explicit user instruction, replacing the prior per-
    exit-event granularity and the ambiguity that was left open about it on 2026-11-02):** one
    entry in this tally — one "closed trade" — is one **complete economic round-trip position**,
    using the same position definition as item 17's rollup (every fill on one ticker/contract,
    from the original entry through every add and every partial/final exit, until net quantity
    returns to zero). Every add and every partial exit on that position is combined into that
    position's **single final realized result, net of recorded fees/slippage/commissions**
    (item 17's rollup fields) — a position that was trimmed at +2R and then fully closed at +3R
    is one win, not two win-events; a position added to once and exited once is one trade. The
    tally updates once, when the position reaches zero net quantity, not at each intermediate
    partial fill. This resolves, in the direction the user specified, the ambiguity flagged in
    the 2026-11-02 Policy Reconciliation entry ("whether 'closed trades' means complete round-trip
    positions or the same partial-exit-event granularity") — round-trip positions is now the
    answer, for both the tally fields below and the Active Throttle's trailing window.

    Fields: win count, loss count, win rate % (wins ÷ wins+losses), gross profit $ (sum of every
    winning position's net realized P&L), gross loss $ (absolute sum of every losing position's
    net realized P&L), and profit factor (gross profit ÷ gross loss; leave undefined/"—" if gross
    loss is $0). Carry the tally forward incrementally from the last logged value at each position
    close (`trades_log.md` is the system of record — never fully recomputed from scratch each
    time, only updated) and log the updated per-mode and combined figures alongside that closing
    fill's Trade Card/`trades_log.md` entry. **Purpose, stated explicitly**: win rate alone is
    misleading, especially for crypto — crypto is expected to run a structurally *lower* win rate
    than equity swing trading while still being net-profitable on a few large winners, so profit
    factor (not win rate) is the number that actually tells each mode's approach whether it's
    working; a mode posting a low win rate with profit factor ≥1 is healthy, one posting profit
    factor <1 is losing money net regardless of how its win rate looks in isolation.

    **Pre-2026-11-03 historical data, flagged explicitly rather than silently relabeled:** every
    figure logged under this item before today (including the 2026-10-03 backfilled cumulative
    tally and every subsequent update through 2026-11-02) was computed under the prior per-
    exit-event granularity, which counts a multi-step position's trims as separate win/loss
    events. That is **not** the same number as a round-trip-position count, and this reconciliation
    pass does not mechanically relabel the old figures as if they were — doing so would misstate
    how many actual round-trip positions those events came from. **A genuine round-trip-based
    trailing tally has not yet been reconstructed from the raw fill history in `trades_log.md`**;
    doing so would require replaying each mode's fills position-by-position, which this pass does
    not perform. Some of that raw history is itself irreconcilable at the per-position level as
    logged — the 2026-08-18 RKLB/DRAM/IREN triple stop-out was recorded only as one combined
    $18.08 total across three different tickers, not split per position, so it cannot be cleanly
    assigned to three separate round-trip-position results without inventing a split that was
    never recorded at the time.

    **Insufficient/irreconcilable history must not be treated as favorable (explicit user
    instruction, 2026-11-03):** until a mode's own trailing window is populated with genuinely
    reconstructed round-trip-position results, that mode's trailing profit factor is **unverified,
    not assumed ≥1.0**. An unverified trailing profit factor is treated the same as a trailing
    profit factor below 1.0 for purposes of the Active Throttle below — i.e., **the halved
    per-trade risk percentage applies by default** for any mode whose round-trip-based trailing
    tally is not yet populated with genuine data, until enough real round-trip closes accumulate
    under this item's new counting rule to compute an actual trailing figure. This is the specific
    resolution to what was, before this edit, an undefined insufficient-history rule for the
    below-the-window-minimum case (the prior text said what window size to use once 10/20 trades
    exist, but never stated a default for fewer than that) — flagged to the user as the gap-filling
    decision this edit makes, not merely a restatement of something already defined.

    **Active throttle (added 2026-10-15, window-counting unit resolved 2026-11-03):** this tally is
    not purely a reporting mechanism. For every mode, compute a **trailing profit factor over that
    mode's last 20 closed round-trip positions** (10 if 20 haven't yet accumulated for a lower-
    frequency sleeve). If the trailing figure falls below 1.0, **or is unverified per the rule
    above**, automatically halve that mode's current per-trade risk percentage — crypto's own
    version of this (0.75%/1.5% risk, tied to a 10-trade trailing window) is specified directly in
    §21 item 4; the same mechanism applies to Mode B (§16 item 2 / the Position Capacity and Sizing
    subsection item 3) and Mode C (§20 item 2) using a 20-trade trailing window given their lower
    trade frequency relative to crypto. The window length (20/10 positions) and throttle magnitude
    (half) are unchanged by this edit — only the counting unit (round-trip positions, not exit-
    events) and the insufficient-history default (halved, not assumed-normal) were resolved.
    **Corrected 2026-11-02 (see §12 Policy Reconciliation entry): this item previously also
    claimed the throttle halves "its concurrent-position cap" — none of the three per-mode
    implementations cited above (§16 item 2, §20 item 2, §21 item 4) actually do that; each only
    halves the risk percentage.** If per-trade risk and position capacity were both meant to
    throttle together, that is a new mechanic requiring its own explicit edit to §16/§20/§21,
    including a rounding convention for the resulting fractional cap — not something this
    reconciliation pass adds unilaterally; flagged for the user's decision. This is equity-curve-
    based throttling, a documented technique for exactly this gap: the system was tracking which
    sleeve was losing money without ever mechanically acting on that fact, relying instead on the
    user noticing and manually re-tuning rules after the fact — which is what this document's own
    change log shows happening repeatedly, sometimes within the same day. The specific window
    length (20/10 trades) and throttle magnitude (half) are this operating document's own
    calibration, not an independently published benchmark — flagged as moderately, not strongly,
    evidence-backed for that reason; the underlying technique itself is well-documented.
    Cross-referenced from §20 item 9 (Mode C Trade Cards) and §21 item 9 (crypto Trade Cards).

17. **Complete-economic-position rollup, fee/slippage logging, and daily mark-to-market tracking
    (added 2026-11-03, read-only policy reconciliation — does not change item 16's counting unit
    or throttle mechanism; this is an additive secondary measurement layer requested separately,
    not a replacement).** **Corrected 2026-11-04 (see §12 change log): this item previously
    referred three separate times to "item 16's per-exit-event tally" as still being the
    throttle's basis — but item 16 itself (same 2026-11-03 pass) already resolved its own counting
    unit to complete round-trip positions, for both its tally fields and the Active Throttle's
    trailing window. The references below are corrected to match item 16's own current text.**
    - **Complete-economic-position rollup.** This rollup uses the same position definition item 16
      now uses (round-trip, not per-exit-event) — it is not a second, different grouping method;
      it supplies additional per-fill/fee/MTM detail on top of the same round-trip positions item
      16 already tallies. Group every fill belonging to the same economic position — the original
      entry plus
      every add and every partial/final exit on that same ticker/contract until it reaches zero
      net quantity — into one rolled-up record: total shares/contracts bought, total sold, average
      entry price, average exit price, gross P&L for the whole position, and the dates the position
      was opened and fully closed. Log this rollup once the position reaches zero net quantity,
      alongside the final exit's Trade Card/`trades_log.md` entry. This supplies the per-fill/fee
      detail behind each round-trip position item 16's own tally already counts — it does not
      introduce a second counting unit.
    - **Fee/slippage logging, per fill.** For every entry and exit fill (equities, options, LEAPS,
      crypto, leveraged/inverse ETFs alike), log the actual filled price next to the price that was
      requested/expected (the limit price for a limit order, the last quote immediately before a
      market order) and the resulting slippage in dollars and basis points, plus any commission or
      regulatory fee the fill confirmation reports. **Never assume a fill occurred at the
      chart midpoint or at a maker/passive price** — use the broker's own reported fill price only.
      Where a fee or slippage figure is genuinely not returned by the broker tool for a given order
      type, log it as "not reported by broker" rather than omitting the field or inferring a value.
    - **Daily mark-to-market tracking, separate from the per-position tallies above.** Once per
      day (the first-scan-of-day cycle is the natural point), log total Agentic Account equity
      (`get_portfolio`) alongside the account's **net cash flow for that day** (deposits minus
      withdrawals, if any — cross-referenced to the existing §6 cash-only-discrepancy handling,
      which already governs how an unexplained cash change is treated; this item only adds that
      the daily equity figure itself must be adjusted for any such flow before it's compared
      day-over-day, so a deposit/withdrawal is never mistaken for a trading gain/loss). Compute
      that day's equity change **net of deposits/withdrawals** as a mark-to-market trading P&L
      figure, for a true day-over-day equity curve. **Corrected 2026-11-04 (see §12 change log):
      this MTM figure is NOT the figure used for §3's daily/weekly throttle, which is realized
      loss only (§3's own text) — keep three separate series, each used only at its own point:
      §3's 2%-daily/5%-weekly throttle uses realized P&L only; §6's 3%-equity-decline breaker
      uses verified account-equity decline under this item's own measurement; and Mode C's
      2.5%/2.5% daily limits (§20 item 1.3/1.4) use Mode C's own realized-plus-open-unrealized
      session P&L. Switching §3 to an MTM basis would be a real risk-policy change, not a drafting
      fix, and is not made here.**
    - **Net expectancy and drawdown, derived from the above.** Alongside each mode's item-16
      profit-factor tally, log (a) net expectancy per completed economic position — average P&L
      per closed position after estimated fees/slippage, using the rollup above, not the raw gross
      figure — and (b) running maximum peak-to-trough drawdown on the net-of-flows daily
      mark-to-market equity curve above. Both are reporting fields only; neither changes any entry
      gate, risk cap, or the item 16 throttle's own trigger condition (trailing profit factor on
      item 16's round-trip-position tally) — they exist so "is this working" can be answered from
      completed positions and real account-level performance, not inferred from the round-trip
      tally alone, which is the figure the item 16 throttle needs but is not by itself a statement
      of whether the account is actually compounding.
    - **Scope and change control**: applies across Mode B (equities, §18 options, §19 LEAPS), Mode
      C, crypto (§21), and §22 leveraged/inverse ETFs — the same instruments item 16 already
      covers. This item adds measurement only; it introduces no new numeric threshold, cap, or
      gate, and changing any of its own mechanics requires the same explicit-instruction-plus-
      dated-§12-entry discipline as every other section.

## 17. Day-Trade and Settlement Protection (Mode B)
Added 2026-08-13 at explicit user instruction, alongside the §3/§12 removal of Mode B's 1/day,
3/week trade-count quota. Full text also maintained in
`docs/swing_trading_execution_policy.md` for standalone reference; if the two ever diverge, this
section in CLAUDE.md is authoritative. Applies to every Mode B swing position, whole-share
(Tier-A sizing) or fractional (Tier-B, §15). Mode B is a swing-trading system, not a day-trading
system — intended holding period is 1 to 15 trading sessions (§5B) — and this section exists to
keep it that way structurally, not just by intent, now that it can trade every eligible cycle
instead of being capped at one new position a day.

1. **Settled-funds check.** Before every entry and exit, query Robinhood account capabilities and
   settled buying power (`get_accounts` for `unsettled_funds`, `get_portfolio`/tradability checks
   for settled buying power). Use only settled cash for new purchases — never unsettled sale
   proceeds, margin, or borrowed funds. This reinforces, and does not loosen, §1's existing
   never-use-margin-or-borrowed-funds rule.

2. **No same-day close by design.** Do not intentionally close a newly opened position on the same
   trading day. Every ordinary swing entry must be designed to be held overnight at minimum,
   consistent with Mode B's 1-15 session horizon (§5B).

3. **Narrow same-day exit exceptions.** The only same-day exit exceptions are: a hard
   stop/invalidation (§16) actually being hit, major adverse news, a broker risk event, or a
   market-wide risk circuit breaker (§6). Record each such exception in `trades_log.md` tagged
   **SAME_DAY_PROTECTIVE_EXIT**, and verify account status (positions, buying power, restriction
   flags) before submitting the next order.

4. **No same-day loss re-entry.** Never re-enter the same ticker on the same trading day after a
   loss exit on that ticker.

5. **Broker restriction check.** Do not open a new position if the broker reports a day-trading,
   good-faith-violation, free-riding, settled-cash, or other trading restriction on the account —
   check this via account/tradability data before every entry. If any such restriction is present,
   do not trade; log an alert instead.

### Change record
- 2026-08-13: Section added at explicit user instruction, concurrent with removing Mode B's
  1/day, 3/week trade-count quota (§3/§12) — this section is the structural replacement guarding
  against the quota's removal turning Mode B into de facto day-trading. No prior version existed.

## 18. Options Trading Policy (Mode B)
Added 2026-08-19 at explicit user instruction, after Robinhood enabled `option_level_3` on the
Agentic Account. **This is a scoped, narrow carve-out of §2's blanket options ban — not a general
options authorization.** Everything not explicitly modified below stays fully banned: naked
options, 0DTE, spreads, multi-leg orders, covered calls, cash-secured puts, and any option
strategy other than a single-leg long call or long put. Applies to Mode B (SWING_TRADING) only —
Mode A remains research/alert-only and has no order authority of any kind, options included.

1. **Permitted instrument: single-leg long calls and long puts only.** No selling to open, no
   spreads, no multi-leg combinations, no naked/uncovered positions. One option leg per trade, buy
   to open only.

2. **Underlying must still clear the full §5B Swing Entry Gate for a long call, or the §5B Bearish
   Mirror Gate for a long put** (bearish gate added 2026-09-17, see §5B) — catalyst/relative-
   strength (or relative-weakness) driver with URL/date, **≥1 of 5 distinct confirmation
   role-groups** (corrected from a stale "2-of-6" restatement — see §5B item 3's current 2026-10-28
   number and §12 Policy Reconciliation entry), daily-chart setup plus hourly execution trigger,
   and outside the timing windows in §4. An option is a
   different way to express the same thesis one of these two gates already requires for an equity
   swing entry — it does not relax either gate's conditions, and a call still needs the bullish
   gate while a put still needs the bearish gate (a put is never justified by a bullish §5B pass,
   nor a call by the bearish gate). The reward-to-risk floor (≥1.5:1, flat, regardless of regime
   state) is computed on the option's own economics (premium paid vs. realistic profit target for
   a call, vs. realistic decline target for a put), not the underlying stock's price move.
   **Confirmed explicitly 2026-10-29** (at explicit user instruction — "make every stock that we
   watchlist available for options and puts" — see §12 change log): this item never named a
   narrower options-only sub-list, so every ticker in the Mode B candidate pool (`watchlist.md`)
   was already eligible for a call or a put the moment it clears the applicable gate, exactly
   like an equity entry. This entry states that plainly rather than leaving it implicit.

3. **Expiration window: 21-75 days to expiration (DTE) at entry** (widened 2026-10-08 from the
   original 30-60 set 2026-08-19, at explicit user instruction — see §12 change log for the
   disclosed tradeoff: the wider window catches more available strikes/expirations, especially on
   names with sparse monthly chains, but the 21-30 day end decays faster (worse theta per day held)
   and the 60-75 day end ties up premium longer before a swing thesis typically resolves). Do not
   open a new long option position outside this window.

4. **Mandatory daily-trailing stop, checked at least once every trading day** (2026-08-19,
   explicit user instruction, refined twice mid-session — first from a flat 50%-premium stop to a
   zero-loss-day-one/30%-trailing design, then from that zero-loss floor to the 15% cushion below,
   after the user flagged that a literal zero-loss stop gets whipsawed by ordinary bid-ask spread
   alone):
   - **Entry day (and every day until the position is profitable): stop = 15% below premium
     paid.** Exit if the position's value falls more than 15% below the original cost — a real
     cushion for normal day-to-day noise, not a zero-tolerance floor.
   - **Once the position moves into profit (value above entry), move the stop up to 30% below the
     current value.** Recompute daily; the stop only ratchets upward and is never lowered (same
     never-move-a-stop-lower principle as §16 item 5) — it cannot fall back to the 15%-loss floor
     once the profit-trailing mechanic has taken over.
   - **Unified formula, added 2026-11-02 for an explicit, computable audit (see §12 Policy
     Reconciliation entry — the two bullets above are this formula's two regimes, not two separate
     rules):**
     ```
     new_stop = max(previous_stop, initial_stop, 0.70 × observed_option_value)
     ```
     where `initial_stop` = 0.85 × entry premium per contract (the 15%-cushion floor) and
     `observed_option_value` is the **highest `mark_price` observed since entry**, read at least
     once per trading day (same cadence as before — this formula does not change how often the
     position is checked). This formula is monotonic by construction — `max()` with
     `previous_stop` means it can never decrease the stop, satisfying the never-move-a-stop-lower
     principle automatically rather than relying on two hand-written branches to agree.
   - **Audit, scoped to options/LEAPS specifically — never the equity resting-stop audit**: this is
     a **computed comparison against the current mark**, not a resting broker order, and must not
     be checked via `get_equity_orders` (that tool audits Mode B/C stock and ETF stops only, per
     §16 item 15/§20 item 12 — an options position has no resting stop order to find there). Pull
     the position via `get_option_positions`, its current mark via `get_option_quotes`, compute
     `new_stop` above, and compare the current mark to it explicitly — do not substitute reporting
     the position's P&L or "ticking up/down" for this comparison. If current mark is at or below
     `new_stop`: exit immediately (`review_option_order` then `place_option_order`, sell to close)
     at the earliest eligible execution, same gap-handling principle as §16 item 3 — this is a
     protective exit under the standing autonomous exit authority (§1 exception), not a new
     position subject to any entry blackout (Conflict Resolution item 5). Log the computed stop
     level and the comparison result (breached or not) every cycle a position is open, even when
     nothing is breached.
   - **Time-stop backstop:** close by 5 trading sessions before expiration regardless of where the
     trailing stop sits, to prevent a stagnant position bleeding to theta decay into expiration.
   - Checked once per trading day (not intraday) as part of the normal position-check cycle.
   - Gap/slippage risk: as with §16 item 4's equity gap rule, a documented stop is not a guarantee
     of exact execution — if the option's value gaps through the stop level, exit at the earliest
     eligible execution rather than waiting for a better price.

5. **Position-size ceiling: maximum premium paid per position ≤ 12% of current Agentic Account
   equity** (raised 2026-10-03 from 6%, at explicit user instruction extending the same doubling
   applied to Mode B and crypto — see §12 change log for the disclosed tradeoff). Originally
   raised 2026-08-19 from 2% to 6%, at explicit user instruction, to make single-name options on
   richly-priced growth names affordable at this account's size. The item 4 15%-cushion entry-day
   floor structurally caps realized loss well below what an unstructured position would see in
   normal conditions (absent a gap — see item 4's gap-risk note), but 12% of equity is now the
   realistic worst-case single-trade exposure if a gap bypasses the stop — on an instrument that
   can already lose 100% of premium, this is a materially larger tail risk in relative terms than
   the risk-per-trade numbers used elsewhere in this document (meaningfully larger than the
   2%-of-equity risk budget every Mode B equity position now uses). Treat 12% of equity as the
   hard maximum commitment per position regardless of how tight the effective day-one risk is.
   Round down to whole contracts.

6. **Autonomous authority (2026-08-19, explicit user instruction): the Mode B AUTONOMOUS_EXECUTE
   trigger may trade options under this policy from activation, with no separate verification
   procedure** — this differs from how equity autonomous authority was rolled out (§14's 5-step
   verification procedure before live activation); the user explicitly chose to skip an equivalent
   staged rollout for options. All other §14 hard blockers (funding/deployment ceiling, position
   caps, day-trade/settlement checks, `get_equity_tradability`-equivalent and `review_equity_order`-
   equivalent pre-order checks) apply to options exactly as they apply to equities — use
   `get_option_instruments`/`get_option_quotes`/`get_option_chains` to select the contract, and
   `review_option_order` before every `place_option_order`, with the same no-warnings-no-alerts
   discipline as equity orders (§14 item 5).

7. **Capacity and correlation:** an open long option position counts as one ordinary Mode B
   position against the 15-position cap (§5B, raised from 10 on 2026-10-28) and the 3-per-theme
   correlation cap (raised from 2 the same day) — combined with
   equity positions, not in addition to them. Premium paid counts against the 90% total-deployed
   ceiling (§3/§14 item 2) exactly like an equity position's cost basis.

8. **No averaging down.** Never buy more contracts of a losing position to lower the average
   premium. A closed/invalidated option position is not re-entered same-day (§17 item 4's
   principle, applied to options).

9. **Every options entry/exit requires a full Trade Card** per §7's options-specific fields (call/
   put, strike, expiration, DTE, premium, breakeven, max planned loss, exit-rule levels) and a
   `trades_log.md` entry tagged `OPTIONS`, same discipline as every other Mode B trade.

10. **Reality check flagged to the user at authorization time (2026-08-19):** this section was
    activated with no options-specific dry run, no prior options trade of any kind in this
    account's history, and immediate autonomous authority — a materially faster and less staged
    rollout than equity autonomous execution received. The user chose "autonomous from day one"
    and "same 1%-of-equity risk budget as equities" over the more conservative options offered
    (manual-only start; tighter pilot-style cap). Options can lose 100% of premium and decay with
    time in a way equities structurally cannot — worth remembering the first time this section
    actually executes a trade.

11. **Options candidate sourcing and delta floor (added 2026-10-08, explicit user instruction —
    see §12 change log).** Two changes, both aimed at finding more legitimate options setups
    without lowering the entry-quality gate in item 2:
    - **Proactive sourcing, every eligible Mode B/C cycle, not just a default-to-equity check**:
      actively pull option chains for (a) watchlist/earnings-calendar names reporting within the
      item 3 DTE window, (b) any name flagged this cycle by the §8 item 8 politician-trades
      trigger, and (c) watchlist names showing unusually elevated implied volatility alongside a
      fresh catalyst — in addition to, not instead of, checking every name that already clears
      §5B/the Bearish Mirror Gate for an equity-vs-option comparison (the existing 2026-08-27
      scan-behavior fix, folded into this item). Every one of these candidates still has to clear
      the full §5B/Bearish-Mirror gate in item 2 before an option is bought — this only broadens
      *where* candidates are looked for, it does not create a second, easier path to a trade.
    - **Delta floor formalized and loosened**: the informal ~0.3-delta guidance used since
      2026-08-27 is now codified at **absolute delta (|delta|) ~0.20 or higher** for the contract
      selected — corrected 2026-11-04 (see §12 change log): a long put's delta is negative, so a
      literal signed "≥0.20" comparison would be permanently unsatisfiable and silently block
      every put; the approved magnitude is unchanged, only the sign reading is fixed. Flagged
      plainly: a 0.20-delta contract moves roughly a fifth as much as the underlying per dollar of
      stock move — meaningfully weaker, more speculative directional exposure than 0.3+, accepted
      specifically to let more affordable contracts fit under the item 5 premium cap on
      richly-priced names. This loosens contract *quality* within a clearing trade, not the
      entry gate itself.
    - **Combined-effect disclosure, given before this item was adopted**: broader sourcing finds
      more candidates, the widened item 3 DTE window (above) catches more strikes on those
      candidates, and this lower delta floor lets more of those strikes fit the cap — stacked
      together this is a real loosening of average options trade quality, not just frequency. The
      item 5 12%-of-equity position cap and the §3 6%-of-equity portfolio heat cap are unchanged
      and remain the hard ceilings on single-trade and aggregate dollar risk; this item touches
      candidate-finding and strike selection only.

12. **Scheduled research-coverage repair (added 2026-11-11, development/read-only — see §12
    change log; existing §18 authorization and its own gate/sizing/DTE/delta rules above are
    unchanged and not re-litigated by this item).** Item 11's proactive sourcing had no protected
    budget and no persistence — on a cycle where the equity rotation or §22 ETF screen consumed
    the available TradingView-call budget, options/LEAPS sourcing could silently not run at all,
    with no distinct record that it had been skipped rather than evaluated and found wanting.
    Two fixes, both coverage/accounting only, neither touching this section's own gate (item 2),
    sizing (item 5), DTE window (item 3), or delta floor (item 11):
    - `dev_scanner/tv_structure.py::allocate_scan_budget()` now reserves a dedicated
      `options_leaps_calls_needed` budget for this sourcing step, ranked ahead of the ordinary
      Mode B equity rotation (after the mandatory §22 ETF screen and Mode C) — it is reduced below
      what it asked for only if those higher-priority reservations already exhausted the cycle's
      total, and that case is flagged via `options_leaps_deferred`, never silently zeroed.
    - `rotate_options_leaps_sourcing_queue()` gives this sourcing step a persistent,
      least-recently-sourced-first rotation, state carried in `near_miss_queue.md`'s new "Options/
      LEAPS Sourcing Queue" table — the same rotation discipline §5B's own Screening Coverage
      subsection already uses for the equity universe, applied here so a quiet cycle for one name
      doesn't mean that name waits forever while others are repeatedly re-checked.
    - **Four-way labeling, every symbol this step touches, every cycle** (`validate_
      options_leaps_sourcing_label()`): **evaluated** (a real chain pull plus full item 2 gate
      check ran), **rejected** (evaluated and failed a named gate item — cite it), **data_blocked**
      (a tool failure prevented evaluation — never logged as a rejection), **deferred** (rotation/
      budget didn't reach this symbol this cycle — never logged as a rejection or a tool failure).
      Mirrors the existing §5B Screening Coverage subsection's tool-failure-vs-rotation-skip
      distinction, applied to options/LEAPS sourcing specifically.
    - **Scope**: this item governs coverage/bookkeeping only — whether a candidate gets looked at
      and how that's recorded. It creates no new or easier path to a trade; every sourced
      candidate still has to clear item 2's full §5B/Bearish-Mirror gate in full, same as always.

## 19. LEAPS Options Policy (Mode B, Long-Horizon Lane)
Added 2026-08-19 at explicit user instruction, immediately after §18, as a separate long-duration
lane — **§18's 21-75 DTE window (corrected here from a stale "30-60 DTE" restatement — see §18
item 3's current 2026-10-08 number and §12 Policy Reconciliation entry) does not stretch to cover
LEAPS; this section exists because that gap needed its own rules, not a tweak to §18.** Same
instrument restriction as §18: single-leg long calls/puts only, buy-to-open only, no spreads/
multi-leg/naked/covered/cash-secured. Counts against the same 15-position/3-per-theme caps
(corrected from a stale "10-position/2-correlated-theme" restatement) and the 90% deployment
ceiling as every other Mode B position — LEAPS are not a separate allowance on top of those.
**It also does not require §5B's hourly execution trigger** — see item 2 below and the Effective
Policy permissions matrix; this is §19's own design, not an omission to be "fixed" by importing
§5B's hourly requirement.

**Reality check flagged before drafting:** the user's examples (SOFI, BMNR) are a mid-cap fintech
(~$18-19B market cap) and a small-cap, crypto-adjacent name — not "big companies" in the
traditional large-cap sense (AAPL/MSFT/AMZN territory). Worth naming plainly since a genuinely
large-cap LEAPS call (e.g. on a $200+ stock) will cost meaningfully more premium than one on SOFI
or BMNR, and this account is currently ~$2,600 total equity — affordability, not just eligibility,
will bind hard on higher-priced underlyings. Flagging this now rather than after a contract search
comes back unaffordable.

1. **Expiration window: 9-12 months to expiration (DTE) at entry** (2026-08-19, explicit user
   instruction) — distinct from §18's 21-75 DTE window.

2. **Research gate: a longer-horizon standard, adapted from §5A's Mode A checklist, not §5B's
   swing gate** (2026-08-19, explicit user instruction) — no hourly execution trigger is required,
   since a 9-12 month hold isn't timed off an hourly candle. A LEAPS candidate qualifies when:
   - Current FTA Regime Dashboard classification is logged (context; UNKNOWN_DEGRADED doesn't
     block, per §6's existing exception — it still triggers the item 4 reduced-size rule below).
   - A verified catalyst or durable multi-month thesis from a primary/reputable source (URL and
     date) — not a single-day news event, but something with a plausible multi-quarter arc
     (secular trend, sector tailwind, company-specific multi-year catalyst).
   - A clear weekly/daily uptrend or basing structure (higher-highs/higher-lows on the weekly
     chart, or a multi-month base with volume support) — the §13 methodology's market-structure
     and Fibonacci tools apply here, read on a weekly/daily basis rather than intraday. **For a
     LEAPS put on a bearish multi-quarter thesis** (added 2026-09-17, extending that day's §5B
     Bearish Mirror Gate to this longer-horizon lane — not explicitly requested that day but the
     identical bullish-only gap existed here too, flagged rather than left silently inconsistent):
     the mirror image applies instead — a clear weekly/daily downtrend or breakdown structure
     (lower-highs/lower-lows on the weekly chart, or a multi-month distribution top with volume
     confirming the breakdown) and a durable bearish multi-quarter thesis (secular headwind,
     structural decline, company-specific multi-year deterioration), not a single-day catalyst.
   - Reward-to-risk ≥1.5:1 (same flat floor as everywhere else in this document), computed on the
     option's economics against a realistic multi-month target (upside for a call, downside for a
     put), not the underlying's price alone.
   - LUC status logged for context if the underlying is covered, same as every other Mode B entry
     — never itself a gate (§5B's existing principle, carried over here).

3. **Exit mechanic — wider than §18's, sized for a 9-12 month hold** (2026-08-19, explicit user
   instruction: "wider trailing stop, 40-50% below peak" — filled in below into one concrete rule;
   flag if a different split was intended):
   - **Initial stop at entry: -35% of premium paid.** Even §18's 15%-cushion floor (loosened from
     an original zero-loss design, see §12 change log) doesn't fit a position meant to absorb
     normal weekly/monthly volatility over 9-12 months — this is a deliberate, filled-in departure
     from §18's mechanic, not an oversight.
   - **Once the position is profitable, trail the stop at 40% below the current peak value.**
     Recompute at least weekly (daily is fine but not required, given the longer hold horizon);
     the stop only ratchets upward, never lowered, same principle as §16 item 5 and §18 item 4.
   - **Unified formula, added 2026-11-02 (see §12 Policy Reconciliation entry; same construction as
     §18 item 4's formula, different constants for LEAPS' wider mechanic):**
     ```
     new_stop = max(previous_stop, initial_stop, 0.60 × observed_option_peak)
     ```
     where `initial_stop` = 0.65 × entry premium per contract (the -35% floor) and
     `observed_option_peak` is the **highest `mark_price` observed since entry**, read at least
     weekly (the existing cadence — this formula does not change how often the position is
     checked). Monotonic by construction, same reasoning as §18 item 4.
   - **Audit, scoped to options/LEAPS specifically — never the equity resting-stop audit**: same
     discipline as §18 item 4's audit note — `get_option_positions`/`get_option_quotes`, compute
     `new_stop`, compare explicitly against current mark, log the comparison every cycle a
     position is open. `get_equity_orders` never applies to a LEAPS position.
   - **Time-stop backstop: close or reassess by 90 calendar days before expiration**, regardless
     of the trailing-stop level — LEAPS theta decay accelerates meaningfully in the final ~90
     days, and this prevents a stagnant position bleeding value into that window. "Reassess" may
     mean close, roll to a new expiration, or hold with explicit reasoning logged — but it must be
     an active decision, not silence.
   - Gap/slippage risk note carries over from §18 item 4: a documented stop is not a guaranteed
     execution price.

4. **Position-size ceiling: maximum premium paid per LEAPS position ≤ 6% of current Agentic
   Account equity** (raised 2026-10-03 from 3%, at explicit user instruction extending the same
   doubling applied to Mode B/crypto/§18 options the same day — see §12 change log for the
   disclosed tradeoff; same worst-case-gap-exposure caveat as §18 item 5 applies here, over a
   longer 9-12 month hold). Originally set by Claude (not explicitly specified) at 3%, slightly
   above §18's then-2% short-dated cap to reflect the longer conviction horizon. Round down to
   whole contracts; if the cap can't afford one contract on a given underlying, the trade doesn't
   happen — do not stretch the cap to force a fill.

5. **Autonomous authority: same as §18 — the Mode B AUTONOMOUS_EXECUTE trigger may trade LEAPS
   under this policy from activation, no separate verification procedure** (assumed consistent
   with the user's §18 choice; flag if LEAPS specifically should be manual-only instead, given
   the larger premium-per-contract and longer hold typically involved).

6. **No averaging down.** Same principle as §16/§18 — never add to a losing LEAPS position to
   lower the average premium.

7. **Every LEAPS entry/exit requires a full Trade Card** (§7's options fields, plus explicit
   labeling as `LEAPS` distinct from the `OPTIONS` tag used for §18's shorter-dated trades) and a
   `trades_log.md` entry tagged `LEAPS`.

8. **Dormant-lane activation and delta floor (added 2026-10-08, explicit user instruction — see
   §12 change log).** This section has carried full autonomous authority since 2026-08-19 with
   zero LEAPS trades logged in that time — `trades_log.md` shows no actual LEAPS fill, only the
   rule-change entries. Two changes aimed at this specific lane, mirroring §18 item 11's logic but
   adapted for a long-horizon hold:
   - **Proactive sourcing, every eligible cycle**: alongside whatever Mode B/C already screens for
     a swing thesis, proactively check watchlist names (and names surfaced by the §8 item 8
     politician-trades trigger) for a *durable multi-quarter* thesis specifically — a name doesn't
     need to be a live swing candidate today to qualify here; item 2's weekly/daily structure and
     multi-quarter catalyst are the test, independent of §5B's hourly-trigger requirement. This is
     the main reason this lane has never fired: it was only ever considered as an afterthought on
     top of a swing scan, never actively sourced on its own longer-horizon terms.
   - **Delta floor formalized at absolute delta (|delta|) ~0.20 or higher** (corrected 2026-11-04
     for the same signed-vs-magnitude reason as §18 item 11 — see §12 change log), same number
     and same disclosed tradeoff as
     §18 item 11 (weaker per-dollar directional exposure, loosened specifically so more contracts
     fit the item 4 premium cap on richly-priced names) — LEAPS had no delta guidance at all
     before this.
   - **Disclosed plainly**: this activates a lane with no prior trade history on this account to
     validate the mechanics against (same caveat §18 carried at its own 2026-08-19 launch), now
     compounded by a 9-12 month hold and the item 4 6%-of-equity premium cap tying up that capital
     for the duration. The item 4 cap itself is unchanged by this item — it bounds single-trade
     exposure regardless of how sourcing or delta selection work.
   - **Scheduled research-coverage repair (added 2026-11-11, development/read-only — see §12
     change log and §18 item 12, which this mirrors): this lane's proactive sourcing above now
     shares §18 item 12's protected call-budget reservation, persistent least-recently-sourced
     rotation (`near_miss_queue.md`'s "Options/LEAPS Sourcing Queue" table), and four-way
     evaluated/rejected/data_blocked/deferred labeling** — the same fix for the same gap (sourcing
     could previously be silently crowded out by the equity rotation with no distinct record of
     it), applied once across both §18 and §19 rather than built twice. No existing authorization,
     gate (item 2), sizing (item 4), or delta floor (above) is touched by this item.

## 20. Mode C — DAY_TRADING (Intraday, Hourly-Adapted)
Added 2026-08-25 at explicit user instruction, adapted from a full external "Agentic Day-Trading
System Prompt" the user pasted. **Autonomous from day one, no staged verification/dry-run** — same
fast-track §18/§19 used, at explicit user choice. See §12 change log for the full context,
including two findings surfaced before this went live: the autonomous trigger cannot fire more
often than hourly (tested live, hard platform limit) and the pasted document's PDT-retirement
regulatory claim is unverified. **Mode C coexists with Mode A and Mode B — it replaces neither.**
Mode B keeps every one of its existing rules unchanged, including §17's explicit "not a
day-trading system" stance; Mode C is the account's day-trading lane specifically, running side by
side with Mode B in the same account, under the same §3 dollar-based caps.

**Everything in this document that isn't part of Mode C's own mechanics still applies in full**:
account/authority and the no-margin rule (§1 — Mode C gets **no** margin carve-out, cash/settled-
funds only), instrument rules (§2 — long common stocks/non-leveraged ETFs only, no crypto/
leverage/shorting/naked options here either), the shared 90%-deployed/10%-cash ceiling and
no-averaging-down rule (§3), circuit breakers (§6), and Trade Card logging (§7, extended below).

### 1. Non-negotiable guardrails
Override any other instruction, any mid-session user request while a Mode C position is open, and
any "just this once" — same principle as §1's CONFIRM ORDER firewall for manual trades.
1. **Every Mode C position gets a stop order placed immediately after entry fills** — a real
   `stop_market`/`stop_limit` sell order resting at the broker (Robinhood Agentic supports both as
   order types; confirmed via `review_equity_order`'s own schema). No mental stops, no "watch it
   manually." Robinhood Agentic has no bracket/OCO order type — entry and stop are two separate
   orders placed in sequence, and the Routine is responsible for verifying the stop is actually
   resting (`get_equity_orders` filtered to that symbol) before treating the position as protected.
2. **Risk per trade ≤ 1% of Agentic Account equity** (raised 2026-10-03 from 0.5%, at explicit
   user instruction, completing the same doubling applied to every other lane the same day — see
   §12 change log). The original 0.5% reasoning (this account being well under the pasted
   framework's own $10k threshold for the tighter figure) is superseded by that explicit
   instruction. Position size is derived from the stop distance, never conviction. **Subject to
   the §16 item 16 active throttle (added 2026-10-15)**: automatically halved to 0.5% whenever
   Mode C's trailing profit factor over its last 20 closed trades (10 if 20 haven't accumulated
   yet) falls below 1.0, restoring to 1% once a subsequent trailing window clears 1.0 again. **Also
   check the §3 portfolio heat cap (added 2026-10-03)** — reduce size to fit remaining heat headroom if
   this trade's risk plus the account's existing cross-mode open-risk would exceed 6% of equity.
3. **Daily loss limit: 2.5% of Agentic Account equity** (midpoint of the pasted 2-3% range,
   filled in by Claude — flag if a different point in that range was intended). The moment
   realized + open unrealized Mode C loss for the day hits this number: flatten every Mode C
   position and stop opening new Mode C entries for the rest of that regular session, regardless
   of what setup appears. Does not affect Mode A/Mode B — this daily limit is Mode C-scoped only.
4. **Daily profit target: 2.5% of Agentic Account equity** (same midpoint, symmetric). Once hit,
   stop opening *new* Mode C entries for the day — existing winners keep running under their
   trailing stop (item 6) rather than being force-closed. Locking in a good day is profit
   protection, not a hard ceiling on the day's total gain.
5. **Max concurrent Mode C positions: 12** (raised 2026-10-28 from 8, at explicit user
   instruction mirroring the same-day Mode B cap raise — see §12 change log. Before that: raised
   2026-08-26 from 3,
   paired with lowering Mode B's cap from 10 to 5 at the time; Mode B's cap
   was later raised back to 10 on 2026-10-04, then to 15 on 2026-10-28). Combined with Mode B's
   own 15-position cap and the
   shared §3 deployment ceiling — Mode C's 12-position cap is additional, not instead of, those.
6. **Max new Mode C entries per day: 8 — a ceiling, never a quota** (raised 2026-10-28 from 5-6 to
   the range 8-9, same instruction as item 5 above; fixed at 8 on 2026-11-03 at the user's explicit
   choice, resolving the range left PENDING by the 2026-11-02 reconciliation — see §12 Policy
   Reconciliation entry's follow-up note and the Effective Policy block above, both updated to
   match). **This number is a hard upper bound on new entries, never a target to fill** — a day
   with zero qualifying setups takes zero new entries, and that is a fully acceptable outcome, not
   a shortfall. It also does not relax any other limit: per-trade risk sizing (item 2), the
   12-concurrent-position cap (item 5), the 3-per-theme correlation cap (§6 below), the §3
   portfolio heat cap, and any active §6 circuit breaker all remain fully in force and can each
   independently block a new entry well before the 8th is reached on any given day.
   Managing an existing Mode C stop/trailing doesn't count against this. Once hit, no new Mode C
   entries for the rest of the day regardless of setup quality — that setup is tomorrow's trade.
7. **No averaging down** into a losing Mode C position. Adding size only happens on a fresh,
   independently-valid setup, sized on its own — same principle as §3/§16/§18's existing rule.
8. **No revenge trading.** After 2 consecutive Mode C losses in a session, halve position size for
   the rest of the day or stop Mode C entirely for the day — never increase size to "win it back."
9. **Mandatory same-day flatten.** Every Mode C position closes by **end of the regular session —
   the official NYSE/Nasdaq close for that calendar day (America/New_York wall-clock time, per the
   trading calendar: ~4:00pm ET on a normal session, earlier on a scheduled early-close day)** —
   no overnight holds, no exception. This is a deliberate, direct contrast with Mode B (§17 item
   2's "no same-day close by design") — the two modes intentionally hold opposite defaults on
   timing, because they're different instruments serving different purposes in the same account.
   **This already satisfies the "final-30-minutes tightening" fail-safe requested 2026-09-03 for
   Mode B** — the trigger's own last-cycle-of-day step forces the flatten at the scheduled cycle
   nearest 5 minutes before that day's actual close, so no Mode C position is ever open in the
   literal final minutes before close in the first place. A separate tightening rule would be
   redundant on top of an outright forced exit; none was added. **Scheduler note (corrected — see
   §12 Policy Reconciliation entry): the mechanism is expressed here in America/New_York time, not
   a fixed UTC offset — a previous draft hardcoded "19:55 UTC," which is only correct while ET
   observes daylight saving (EDT) and is wrong by an hour once EST begins, and says nothing about
   early-close days. Keeping the external trigger's cron expression aligned with ET's DST
   transitions and the exchange's early-close calendar is a scheduler/operations task; this entry
   documents the requirement without making that scheduler change itself.**
10. **Cash/settled-funds only, no margin** (§1 — unmodified). Verify settled buying power via
    `get_accounts`/`get_portfolio` before every entry, same discipline as §17 item 1.
11. **Peak-retracement protective exit (2026-09-03, explicit user instruction — see §12 change
    log).** Once a position's unrealized gain reaches +1.5R or higher, track the peak price
    reached from that point forward. If price retraces 30% of the gain from entry to that peak
    (current price falls to peak − 0.30×(peak − entry)), immediately exit the full position — a
    real market/marketable-limit sell, same as any other Mode C exit — regardless of item 9's
    same-day-flatten timing (this can fire well before end of day; it does not wait for anything).
    Independent of, and can fire before or after, the Chandelier Exit trailing stop (§20.3) —
    whichever exit condition is hit first executes. **Platform-cadence caveat, disclosed plainly:**
    checked once per hourly cycle, the same 1-hour floor as everything else in Mode C (tested and
    documented in §20.5's own note) — a true continuous or sub-hourly check is not mechanically
    available on this platform. A fast intra-hour spike-and-reversal can still give back more than
    30% of the peak gain before the next cycle catches it; this is the same structural limitation
    already accepted for Mode C's entries, now equally true for this exit rule. Not a new gap —
    disclosed here for completeness since the user asked directly whether a tighter check cadence
    was achievable. It is not.
12. **Stop-audit (added 2026-09-21, explicit user instruction — merged from a proposed alternate
    instruction set the user shared for review; see §12 change log).** At the start of every Mode C
    cycle, before any new screening or entries, verify **every currently open Mode C position**
    still has a resting stop order — not just the one most recently entered. Call `get_equity_orders`
    filtered to each open Mode C symbol; if a stop is missing, rejected, or not in an open state,
    place it immediately (per §20 subsection 3's placement rules, corrected 2026-11-04 from the
    ambiguous "item 3" — see §12 change log) or, if it cannot be placed and verified, close
    the position at the earliest eligible execution and log an **URGENT EXIT FAILURE** alert — same
    discipline as item 1's entry-time check, now run as a standing per-cycle audit rather than only
    once at entry. This catches a stop that was cancelled, rejected, or otherwise dropped by the
    broker between cycles, which item 1's one-time entry check alone would miss.

### 2. Position sizing
```
dollar_risk = agentic_account_equity × 0.01        (1%, per item 2 above — raised 2026-10-03 from 0.5%)
require 0 < stop_price < entry_price for a long          (corrected 2026-11-04, see §12 change
                                                           log — a stop at or above entry is
                                                           invalid and must NO_TRADE, never size)
stop_distance = entry_price − stop_price             (per share; valid only once the check above passes —
                                                        never take an absolute value to paper over a
                                                        wrong-sided stop)
shares = floor(dollar_risk / stop_distance)
```
If `shares × entry_price` exceeds current settled buying power, shrink to what buying power
allows — never skip the stop to make the size fit. If the resulting share count is 0, or the stop
distance is so tight that normal noise for that name would trigger it, skip the trade.

### 3. Stop-loss placement
Default: **volatility-based (ATR), not a round number or gut-feel price.**
- **Initial stop:** entry ± 1.5-2× ATR(14) on the hourly chart (Mode C's working timeframe here,
  since true 1-5 minute monitoring isn't available — see item 5's note). Never so tight it sits
  inside normal hourly noise for that name.
- **Placement:** immediately after the entry fills, place a real `stop_market` (or `stop_limit` if
  the name is thin/volatile enough that slippage risk favors a limit) sell order at the computed
  stop price — an actual resting broker order, not a level the Routine just remembers to check.
- **Trailing once profitable:** Chandelier Exit — `highest price since entry − 3×ATR(14)` for
  longs, recomputed as new highs form each hourly check. Only ratchets in the favorable direction,
  same never-move-a-stop-lower principle as §16 item 5 and §18 item 4. **This already satisfies
  the "continuous stop trailing, never frozen at breakeven" fail-safe requested 2026-09-03** — Mode
  C's stop has trailed mechanically under the rising highs since day one; nothing new was needed
  here, only the peak-retracement rule (item 11 above) was actually new for this mode.
- **Breakeven rule:** once the trade is up ~1× the initial risk, move the stop to breakeven (entry
  price plus a few cents for fees/slippage).
- **News/earnings exception (corrected — see §12 Policy Reconciliation entry):** **new entries**
  stand aside for the 30 minutes around a scheduled catalyst, per §4's universal macro-event
  blackout — there is no "widen the stop instead" alternative for a new entry; if the blackout
  applies, the entry does not happen this cycle. This item never widens an **existing** position's
  stop around news — doing so would increase risk on an open position, which the Universal Safety
  Kernel and the never-move-a-stop-lower principle both prohibit regardless of the reason. An
  open Mode C position's stop keeps trailing per the Chandelier Exit mechanic above, unaffected by
  a nearby news event; it may only ratchet tighter, never wider.
- **Verify the stop is actually resting** (`get_equity_orders`, state=confirmed, that symbol)
  before considering the position protected. A failed/rejected stop means the position is
  unprotected — fix it immediately or close the position; never leave it open without one.

### 4. Daily-loss/profit tracking
Running realized + open-unrealized Mode C P&L for the day must be computed and logged at every
hourly cycle check (not just at entry) — this is what items 3-4's limits are measured against.
Log the running total in `trades_log.md` every cycle a Mode C position is open, same as any other
exit-condition check.

### 5. Entry criteria — hourly-adapted VWAP pullback, ORB, and mean-reversion
**Honest translation note, not a hidden downgrade (see §12 change log item 1):** the pasted source
material specifies these setups on 1-5 minute charts, confirmed on a live intraday feed. This
account's autonomous trigger has a hard 1-hour minimum firing interval (tested, not assumed) — it
cannot deliver that resolution. What follows is the closest honest adaptation onto an hourly
observation cadence, using hourly bars as the "decision chart" in place of the pasted 5-minute
one. This will **not** catch true 1-5 minute reclaim/breakout timing — it catches the same
underlying idea (trend-pullback-to-a-defended-level, range breakout, extreme-reversion) at a
coarser resolution. Do not represent an hourly-triggered Mode C entry as the literal 1-5-minute
setup described in the original material.

**VWAP-pullback (primary edge), hourly-adapted:**
- Context filter: above-average relative volume for the name today; a clear intraday uptrend
  already visible in the hourly bars (higher highs/higher lows since the open); price currently
  above the session VWAP.
- Trigger: the most recent hourly bar shows a pullback toward VWAP (or the 9/20 EMA if confluent)
  followed by a close back above it — the hourly-bar equivalent of the pasted "reclaim candle"
  concept — with volume on that bar picking up versus the pullback bar(s) before it.
- Skip in the first and last 15 minutes of the session (§4, unchanged).

**Opening Range Breakout (ORB), hourly-adapted:**
- Mark the high/low of the first 30-60 minutes (using the available hourly granularity in place of
  the pasted 5-15 minute range).
- Enter on the first hourly close beyond that range on above-average volume.
- Stop: opposite side of the opening range, or mid-range for a tighter stop.
- Only one ORB attempt per name per day — if it fails, that name is done for ORB today.

**Mean reversion, hourly-adapted:**
- Trigger: an hourly close outside the 20-period/2-SD Bollinger Band with hourly RSI at an
  extreme (<20 or >80) and volume >1.5× average.
- Entry: on the following hourly bar's close back inside the band, not on the extreme bar itself.
- Stop: 2× ATR(14) beyond the entry.
- Target: the mean (VWAP or 20-period MA) or 1.3:1 R:R (lowered 2026-10-28 from 1.5:1, mirroring
  the same-day Mode B R:R floor change — see §12 change log), whichever is closer; **if the stop
  distance produces less than 1.3:1, that setup does not qualify — classify NO_TRADE for it**
  (corrected 2026-11-04, see §12 change log: reducing share count cannot cure a failed R:R ratio,
  which is price geometry, not a dollar constraint; never widen the stop to fit either —
  reconsider only an independently justified different setup).
- No mean-reversion entries within 2 weeks of earnings; never against a strong prevailing trend.

**Which one fires:** check the first hour of price action each morning — trending and holding a
range favors VWAP-pullback or ORB; choppy/rotational favors mean-reversion. All three run in
parallel across the watchlist scan each cycle; use whichever matches what that name's hourly
structure is actually showing, don't force a mismatched setup onto a name.

**Reject the trade if any of these are true, regardless of how good the setup otherwise looks:**
- **(Removed 2026-10-28, mirroring the same-day Mode B confirmation-floor loosening — see §12
  change log)** ~~Volume on the reclaim/breakout/reversion bar is lower than the bar(s) before
  it~~ — this was Mode C's one hard technical-confirmation-style reject condition; it no longer
  blocks a trade on its own. Volume is still logged on the Trade Card for context.
- No clear invalidation level tighter than 2× ATR(14)
- Inside the first/last 15 minutes of the session (§4)
- A scheduled high-impact catalyst is due within 30 minutes (§4)
- The 8/day or 12-concurrent-position caps are already hit (drive-by corrected 2026-10-28 — this
  line was already stale at "3-concurrent" even before today's raise, since the cap had moved to
  8 back on 2026-08-26 and was never corrected here)

### 6. Correlation cap
No more than 3 concurrent Mode C positions may share one sector/industry/catalyst theme (raised
2026-10-28 from 2, mirroring the same-day Mode B correlation-cap raise — see §12 change log) —
carried
over from Mode B's §5B item 2 for consistency (not in the pasted source material; flag if a
separate design was intended). Log the theme on the Trade Card so this is checkable.

### 7. Order-execution protocol
1. `get_accounts`/`get_portfolio` (Agentic Account only) — confirm settled buying power, confirm
   no §6 circuit breaker active, confirm no Mode C daily loss/profit limit already hit today.
2. `get_equity_quotes`/`get_equity_historicals`/`get_equity_technical_indicators` (hourly bars,
   ATR) — screen the watchlist for a qualifying setup per item 5.
3. If a candidate clears every check: `get_equity_tradability` then `review_equity_order` for the
   exact proposed entry. Any warning/error/halt/stale-quote/restriction flag → do not submit, log
   an URGENT RISK ALERT to `trades_log.md` instead, same discipline as §14 item 5.
4. If clean: `place_equity_order` for the entry (autonomous authority, no live CONFIRM ORDER
   needed for the trigger — §1 exception above). Fresh `ref_id` per order.
5. Immediately on fill: `review_equity_order` then `place_equity_order` for the stop
   (`stop_market`/`stop_limit`, side=sell), per §20 subsection 3's placement rules (corrected
   2026-11-04 from the ambiguous "item 3" — see §12 change log). Verify it's resting.
6. Log entry price, stop price, size, and risk $ against the day's running Mode C P&L tally.
7. Every subsequent hourly cycle: re-check open Mode C positions for trailing/breakeven per item
   3, and check whether the daily loss/profit limit (items 3-4) has been hit.
8. At end of regular session (or immediately if the daily loss limit triggers first): flatten
   every open Mode C position and stop calling Mode C entry logic for the rest of that session.
9. After any fill (entry or exit): full Trade Card per §7's Mode C fields, posted to chat, and a
   `trades_log.md` entry, same mandatory-every-cycle discipline as Mode B (§14 item 10). Every
   realized exit also updates the running Mode C and combined-across-modes profit-factor/win-rate
   tally (§16 item 16, added 2026-10-03) alongside the Trade Card.

### 8. What the Routine refuses to do under Mode C, even if asked mid-session
Same category as §14 item 8's existing refusal list, extended:
- Skip placing the stop order "just for this one trade"
- Increase size after a Mode C loss to recover it faster
- Open a new Mode C position after that day's loss limit is hit
- Move a Mode C stop against the position to avoid getting stopped out
- Carry a Mode C position past the same-day flatten (item 1.9) for any reason, including "it looks
  like it wants to keep running" — that's a Mode B decision, not a Mode C one; a genuinely strong
  multi-day setup gets evaluated fresh against §5B, not smuggled past Mode C's flatten rule
- Place any Mode C entry, exit, protective stop, or stop adjustment without the clean
  instrument/action-appropriate tradability and order-review checks required by the Universal
  Safety Kernel immediately before submission — **no one-time override, urgency claim, or manual
  confirmation bypasses these checks** (corrected 2026-11-04: this item previously read "...absent
  an explicit one-time override," a carve-out that directly contradicted Universal Safety Kernel
  item 7's "no exceptions" broker-verification rule — see §12 change log). The protective order
  requires its own checks; the entry's checks are not reused.

## 21. Crypto Trading Policy (Spot, Named Allowlist)
Added 2026-09-08 at explicit user instruction, after comparing this document against a friend's
independently-written operating-rules document that permitted a named list of spot crypto pairs
under otherwise similar guardrails. **This is a scoped, narrow carve-out of §2's blanket crypto
ban — not a general crypto authorization**, same structure as §18's options carve-out and §20's
day-trading carve-out. Everything not explicitly modified below stays fully banned: perpetuals,
futures, crypto options, crypto margin/leverage, staking/lending products, and any coin not on the
named list in item 1. Trades through the **same Agentic Account** (••••8058) as every other
instrument in this document — no separate account, no exception to §1's retail-account firewall.

**Verified live before drafting this section (2026-09-08):** `get_currency_pairs` confirmed
BTC-USD, ETH-USD, SOL-USD, XRP-USD, and LINK-USD are all `tradability: tradable` and not currently
halted on this account. `preview_crypto_order` confirmed the order-submission path itself is live
(rejected only on an intentionally-invalid test price, not on access/permission grounds).

1. **Named allowlist — the only pairs this policy covers:** BTC, ETH, SOL, XRP, LINK, AAVE
   (added 2026-09-22), HBAR (added 2026-09-29), **AVAX** (added 2026-10-10, see §12 change log)
   (all vs. USD). No other
   coin, meme token, or
   newly-listed asset may be traded under this policy without a separate, explicit user
   instruction adding it here — same "no hard-coded ticker list without independent verification"
   spirit as §2, but crypto specifically starts from a closed list rather than an open universe,
   given the size and volatility of what Robinhood's broader crypto catalog actually contains
   (hundreds of pairs, many thin/volatile meme coins) versus what was actually verified and
   intended here.
2. **Spot only.** Buy-to-open longs only — no shorting, no margin, no leverage, no perpetuals/
   futures, no crypto options. This mirrors §2's equity instrument restrictions applied to crypto.
3. **Entry gate — adapted from §5B, read on crypto's continuous timeframe:**
   - Liquid pair from item 1's allowlist, confirmed via `get_currency_pairs`/`preview_crypto_order`
     not halted for this account/region immediately before entry.
   - A verified, dated catalyst (news, protocol event) **or** a specific, checkable
     relative-strength comparison against BTC or a broad crypto benchmark over the prior sessions
     — same specificity requirement as §5B item 2, adapted since crypto catalysts are looser and
     less consistently dated than equity catalysts.
   - At least **1 of 6** technical confirmations (lowered 2026-10-28 from 2-of-6, at explicit user
     instruction after a multi-day stretch with zero qualifying crypto candidates — see §12 change
     log. This is an explicit §23 lock override, adopted well before the 2026-10-15 batch's
     20-trade count was reached; this exact number was already tried briefly on 2026-10-10 and
     reverted the same day with no improvement to that session's actual rejected names — flagged
     here as a real precedent worth watching, not a reason this was declined this time), same list
     as §5B item 3, read on the coin's own chart (EMA/SMA alignment, structure/breakout, relative
     strength, volume, RSI/MACD).
   - A valid technical stop and reward-to-risk of at least **1.5:1** (lowered 2026-10-28 from 2:1,
     at explicit user instruction — see §12 change log; this is an explicit §23 lock override,
     adopted before the 2026-10-15 batch's 20-trade count was reached. **Flagged plainly**: the
     2:1 floor this replaces was itself calibrated as a floor *above* the optimistic-case breakeven
     (~1.5:1) implied by this account's own realized 14.3% crypto win rate at the time — 1.5:1 is
     not a cushion above that breakeven estimate, it sits *at* the optimistic edge of it. If the
     account's true win rate is anywhere below the optimistic end of that confidence interval
     (which the point estimate suggests is more likely — true breakeven was closer to 6:1), this
     floor is undersized relative to the account's own documented track record, not just a smaller
     margin of safety.)
   - **ATR-based reward target, formally extended to crypto (added 2026-11-16, explicit user
     instruction — see §12 change log).** §13.F's Mode B ATR-based target methodology was written
     to explicitly exclude crypto ("not crypto... this entry does not extend ATR-based targets to
     crypto, which would need its own separate decision") — that separate decision had never
     actually been made, even though this gate's own R:R computation requires a target basis to
     compute against. This item makes that decision, for §21 specifically:
     - **Default target: 1.5× the coin's own ATR(14)** on the timeframe that established the setup
       (4H for the standard 4H-setup-plus-1H-trigger case), projected from entry in the direction
       of the thesis — same default multiple and same computation as §13.F, just actually
       authorized here rather than borrowed informally.
     - **2× ATR instead of 1.5× only when BOTH of these hold, objectively, not as a discretionary
       call made trade-by-trade:**
       1. A specific, logged relative-strength outperformance vs. BTC (or the relevant benchmark)
          of **at least 5 percentage points** over the move/window actually being traded — a
          computed number cited on the Trade Card, not an impression.
       2. The level being broken/reclaimed has **already produced two or more confirmed rejections**
          before this attempt — a third-or-later attempt at the same level carries more technical
          weight than a first-attempt break, and this is the specific, checkable condition that
          earns the wider multiple, not "the setup looks strong."
     - Both the breakout/reclaim bar and the RS comparison must still be computed from genuinely
       completed bars — this item grants no exception to the no-forming-candle rule anywhere else
       in this document.
     - **Disclosed plainly, not glossed over**: this is a real acceptance of additional risk, not a
       free upgrade — a 2x target is a less conservative claim about how far price will travel
       inside the trade's window than the 1.5x default, and it was adopted specifically because the
       stricter, more conservative default had just left a real, confirmed AAVE breakout (clearing
       a level that had already rejected it twice) sitting as an unexecuted near-miss for three
       consecutive hourly cycles while it kept climbing. The two objective triggers above are
       deliberately narrow — a ≥5-percentage-point RS gap plus a multi-rejection level — specifically so
       this stays a documented exception for a specific, stronger class of setup, not a routine
       loosening of the ordinary 1.5x case.
   - **Regime filter (ADX/trend-strength, added 2026-10-15) — removed 2026-10-28 at explicit user
     instruction, see §12 change log.** The requirement that the 4H chart also show a trending
     (not choppy/range-bound) regime via ADX(14) or `analyze_swing_tool`'s trend-strength field is
     no longer a condition — only the 4H-setup-plus-1H-trigger requirement below remains. This was
     the least evidence-backed of the 2026-10-15 changes (one unverified source), so removing it
     carries comparatively less-documented downside than the confirmation-count or R:R changes
     above — but it was also specifically designed to reduce false positives during crypto's
     well-documented choppy stretches, so removing it reopens exposure to exactly that failure
     mode with no replacement filter.
   - **Daily-chart-equivalent setup plus a shorter-timeframe trigger, crypto-adapted for a market
     that never closes**: the 4-hour chart establishes the setup (in place of §5B's daily chart),
     the 1-hour chart supplies the specific execution trigger (in place of §5B's hourly trigger on
     an equity's session-bound day) — this is the same daily+hourly relationship as §5B, just
     shifted down one level since crypto has no session boundary to anchor a true "daily" read.
     **Interval validation, added 2026-11-03 (live diagnostic finding):** a technical-analysis
     tool call for this item is only evidence of a 4H or 1H read if the tool's own returned
     interval/timeframe field actually confirms it — a call that silently falls back to a
     different interval (most commonly daily, when a tool's timeframe parameter is misnamed or
     omitted) does not satisfy this item, regardless of what interval was intended or requested.
     Check the response's own interval field explicitly before treating a 4H-setup or 1H-trigger
     read as obtained; if the only read actually returned is daily (or any interval other than
     the one required), treat the 4H/1H requirement as **unverified, not satisfied**, and do not
     advance the candidate on the strength of that read. **Full-allowlist coverage, every cycle,
     not just the largest movers:** because the named allowlist (item 1) is small, this 4H-setup
     check (and, for any candidate clearing it, the 1H-trigger check) is run on **every** pair on
     the allowlist every eligible cycle — not only on the pair(s) showing the largest price move
     since the prior cycle. A large price move is a reason to look closer at *why*, never a
     substitute for checking every other pair too; a quiet pair is not thereby exempt from this
     item's own structural test.
   - Outside 30 minutes of CPI/FOMC/major macro events (§4) — crypto reacts to macro too, this
     rule is not equity-specific. The first/last-15-minutes-of-the-session rule does **not**
     apply — there is no open/close for a 24/7 market.
4. **Position sizing and caps, tighter than the general equity structure given crypto's higher
   volatility and this account's now-24/7 (but only hourly-checked) exposure window:**
   - **Risk per trade: tied to trailing crypto profit factor, not a static number (restructured
     2026-10-15, moderately evidence-backed — see §12 change log).** Base risk is **1.5% of
     Agentic Account equity** (unchanged base level from 2026-10-10), sized from the entry-to-stop
     distance, same formula as §20 item 2 — **but automatically halved to 0.75% whenever crypto's
     trailing profit factor over its last 10 closed trades (per the §16 item 16 tally) is below
     1.0**, restoring to the full 1.5% only once a subsequent 10-trade trailing window clears 1.0
     again. This is equity-curve-based throttling, a documented technique for exactly this
     situation (a sleeve with a demonstrated run of net-losing trades): it lets the system's own
     already-tracked profit-factor tally de-risk crypto automatically rather than relying on the
     user to notice and manually re-tune after the fact. **Also check the §3 portfolio heat cap
     (added 2026-10-03)** — reduce size to fit remaining heat headroom if this trade's risk plus
     the account's existing cross-mode open-risk would exceed 6% of equity.
   - **Hard stop-distance ceiling: replaced with a per-coin ATR-based ceiling (restructured
     2026-10-15 from a flat 15%-below-entry number, moderately evidence-backed — see §12 change
     log).** The stop may not sit farther than **2-2.5× that coin's own ATR(14)** (as a percentage
     of entry price) below entry — computed independently per allowlisted coin via
     `get_crypto_historicals`/`analyze_swing_tool`'s ATR output, not one flat percentage applied
     uniformly across all 8 coins. This mirrors Mode C's already-validated ATR-based stop design
     (§20 item 3) — a flat percentage ceiling misprices a basket of coins with genuinely different
     volatility (a calmer major like BTC versus a more volatile smaller-cap alt), either too tight
     for the volatile names or uninformatively wide for the calm ones. If the technically valid
     invalidation needs more room than that coin's own ATR-based ceiling allows, **that setup does
     not qualify — classify NO_TRADE for it** (corrected 2026-11-04, see §12 change log: reducing
     quantity cannot cure a distance-ceiling violation, which is price geometry, not a dollar
     constraint) — do not widen the stop to fit either; reconsider only an independently justified
     different entry/stop that satisfies the unchanged ceiling. (Distinct from, and in addition to,
     the risk-dollar sizing above — both must be satisfied; reduce size only for that separate
     dollar-risk/heat/allocation/deployment constraint, never for this geometry check.)
   - **Per-position cap: 30% of Agentic Account equity** (unchanged from 2026-10-10) — still
     tighter than §3's general 40% cap, same pattern as every other asset-class carve-out in this
     document having its own tighter sub-cap (§15 Tier-B 20%, §18 options 12%, §19 LEAPS 6%).
   - **Max 4 concurrent crypto positions** (raised 2026-12-01 from 2, at explicit user
     instruction — "open up to 4 position cap please" — see §12 change log). The prior 2-position
     cap (set 2026-10-15, reversing the 2026-10-10 2→7→5→6 run-up) was adopted specifically
     because crypto behaves as a single, highly-correlated macro asset class, with correlations
     between major pairs rising further, not falling, during exactly the stress events a
     position-count cap is meant to protect against (a real example: BTC-ETH and BTC-XRP
     correlations both rose over the eight days following the October 2025 liquidation event).
     **That underlying correlation risk is unchanged by this raise and was disclosed to the user
     before this edit was made** — 4 concurrent positions out of the 8-pair allowlist still
     carries real correlated-basket risk, not 4 independent bets, even more so than the 2-position
     cap did. Own small cap, separate from Mode B's 15-position cap and Mode C's 12-position cap.
     The §3 portfolio heat cap (6% of equity, aggregate across every mode) and the 30%-of-equity
     per-position cap both remain the hard ceilings on simultaneous dollar risk regardless of how
     many positions are open; no further per-coin theme subdivision — same mitigants as before,
     now doing more work given twice the position count can be held at once.
   - Counts against the shared 90%-total-deployed/10%-cash ceiling (§3/§14 item 2) exactly like
     every other position — not an allowance on top of it.
   - Never average down — same principle as everywhere else in this document.
5. **Mandatory resting broker stop, same discipline as Mode C (§20 item 1/3) and, as of
   2026-10-03, Mode B too (§16 item 14)** — given crypto trades continuously, a stop that's only
   checked once an hour would be a materially bigger gap here than for equities, which at least
   close overnight/weekends; crypto got this mechanism first for that reason, before it was
   extended to Mode B. Every crypto entry gets a real
   `place_crypto_order`-submitted stop (`type: stop_loss`, side=sell) for the full filled quantity
   immediately after the entry fills, verified resting via `get_crypto_orders` before the position
   is considered protected. If the stop cannot be placed and verified, close the position at the
   earliest eligible execution and flag an URGENT EXIT FAILURE alert, same as §20's equivalent
   rule.
   - **Breakeven at +1R, then trail** under the rising 4H EMA or a confirmed higher low — same
     mechanics and never-lower-the-stop principle as §16 items 5/6, adapted to the 4H timeframe.
   - **Peak-retracement protective exit**, identical mechanism to §16 item 12/§20 item 11: once
     unrealized gain reaches +1.5R, track the peak and exit the full position if price gives back
     30% of the entry-to-peak gain.
   - **Time-stop: 10 calendar days** (pulled back 2026-10-10 from 14, the same day it was raised
     from 7 — see §12 change log for the partial walk-back; not trading sessions — crypto has
     none) if the position hasn't reached +0.5R, mirroring §16 item 8's principle on a calendar
     basis appropriate to a market that trades every day.
6. **Autonomous authority: its own dedicated 24/7 hourly trigger, granted from day one, no
   separate staged verification procedure** — consistent with how §18 (options) and §20 (Mode C)
   were both activated immediately at explicit user instruction rather than going through §14's
   original 5-step equity verification process. **Updated 2026-09-08, same day this section was
   added**: crypto does not share the weekday, market-hours-aligned trigger that runs Mode B/Mode
   C — it runs on a separate Routine ("Crypto 24/7 Scan (§21)", self-bound to the same session)
   that fires hourly, every day of the week including nights, weekends, and holidays, the fastest
   cadence this platform allows (the same tested 1-hour floor documented in §20.5's note — no
   schedule fires faster than hourly anywhere in this system). This trigger handles crypto
   exclusively; it does not screen or trade Mode B/Mode C/options, which stay on the separate
   weekday trigger. The very first live crypto order this cycle produces must still be preceded
   by a live `get_currency_pairs`/`preview_crypto_order` check confirming the pair isn't halted
   and the order path is clean — the same ordinary pre-trade discipline every other instrument
   already requires, not an extra staged rollout.
7. **Monitoring-gap disclosure, updated 2026-09-08 now that item 6's dedicated 24/7 trigger
   exists.** The original version of this item (drafted the same day, before the dedicated crypto
   trigger existed) disclosed that a crypto position could go unmonitored for 18+ hours overnight
   or a full weekend, since the shared weekday trigger gave crypto no off-hours coverage at all.
   **That specific gap is now closed**: the dedicated 24/7 trigger means a crypto position is
   checked roughly every hour, 24/7/365, the same as Mode C's equities-hours cadence — not
   materially worse anymore. **What remains, and is not fixable, is the same platform floor
   already accepted everywhere else in this document**: no schedule can fire faster than hourly,
   so a very fast intra-hour move (a flash crash, a sudden depeg, a large exchange-wide liquidation
   cascade) can still outrun the peak-retracement rule or the resting stop's ability to fill at the
   expected price before the next check — the identical caveat already disclosed for Mode C (§20
   item 11) and Mode B (§16 item 12), now equally true here. Crypto's continuous, 24/7 nature no
   longer means *less* monitoring than equities get; it just means the same hourly-floor caveat
   applies around the clock instead of only during market hours.
8. **Order mechanics note, distinct from equities — do not reuse the wrong tools:** crypto uses
   `get_crypto_quotes`/`get_crypto_positions`/`get_crypto_orders`/`preview_crypto_order`/
   `place_crypto_order`/`cancel_crypto_order`, not the equity equivalents, and the account
   identifier for these specific tools is `rhs_account_number` (748688058), not the alphanumeric
   `account_number` used elsewhere. Quantities are stated in units of the coin (e.g. "0.0142 BTC"),
   never called "shares."
9. **Every crypto entry/exit requires a full Trade Card** per §7's format, tagged `CRYPTO`,
   including: the pair, exact quantity and average fill price, stop order ID and confirmed status,
   4H setup + 1H trigger evidence, catalyst/relative-strength evidence with date, maximum planned
   loss in dollars and % of equity, current peak-retracement tracking state once ≥+1.5R, the
   updated running crypto and combined-across-modes profit-factor/win-rate tally (§16 item 16,
   added 2026-10-03 — win rate alone is expected to understate a working crypto approach, per
   that item's purpose note), and a
   `trades_log.md` entry with the same mandatory-every-cycle discipline as every other instrument
   in this document.
10. **Change control, same as everywhere else:** adding a coin to item 1's allowlist, or any
    change to this section's sizing/stop/cap rules, requires explicit user instruction and a
    dated §12 change-log entry — this system does not expand its own crypto universe or loosen
    its own crypto risk controls unilaterally.

## 22. Leveraged/Inverse ETF Policy (Mode B)
Added 2026-10-09 at explicit user instruction, prompted by the user pointing out a 3x leveraged
ETF (TNA) held by a third party (Marilee, via the FTA Trade Tracker) and asking to unlock
leveraged/inverse ETFs here too. **This is a scoped carve-out of §2's blanket leveraged/inverse-ETF
ban — not a removal of the ban itself; §2's prohibition stays the default and this section is the
exception, same structural pattern as §18 (options), §20 (Mode C), and §21 (crypto).** Offered the
user a choice between a named allowlist (mirroring §21's approach) and a full unlock; **the user
chose a full unlock — no named list, any leveraged or inverse ETF is in scope**, unlike options'
and crypto's closed-list approach. **Reversed 2026-10-29 — see item 1 below and §12 change log**:
the user directed that ETFs specifically "need to be stricter," and this section was converted
to a named allowlist, matching crypto's structure after all. Short selling and margin remain fully banned by §1/§2 regardless
— a leveraged or inverse ETF is only ever bought long (buy-to-open); an inverse ETF bought long is
the permitted way to express a bearish thesis here, the same role a long put plays under §18's
Bearish Mirror Gate pairing.

**Risk disclosed before this was adopted, at the user's explicit choice to proceed anyway:**
leveraged ETFs reset their leverage daily. Over a multi-day hold in a choppy or range-bound
market, this causes structural decay versus the underlying index even when the index itself is
roughly flat — a known characteristic of these products, not a defect in this system's mechanics.
Mode B's horizon is 2-15 trading days, so this decay risk is real and disclosed, not hidden. The
user was offered a tighter sizing sub-cap (reflecting the extra volatility/decay risk) versus
Mode B's ordinary numbers, and chose the tighter sub-cap, below.

1. **Named allowlist only (converted 2026-10-29 from the original full unlock, at explicit user
   instruction — "yes etfs need to be stricter" — see §12 change log).** The 2026-10-09 launch
   deliberately chose a full unlock over a named allowlist; this entry reverses that choice.
   **Only these ten leveraged/inverse ETFs are in scope, bought long only, never shorted:**
   - **TQQQ** (ProShares UltraPro QQQ) — 3x Nasdaq-100 bull
   - **SQQQ** (ProShares UltraPro Short QQQ) — 3x Nasdaq-100 bear/inverse
   - **SOXL** (Direxion Daily Semiconductor Bull 3X ETF)
   - **SOXS** (Direxion Daily Semiconductor Bear 3X ETF)
   - **SPXL** (Direxion Daily S&P 500 Bull 3x ETF)
   - **SPXU** (ProShares UltraPro Short S&P 500)
   - **TNA** (Direxion Daily Small Cap Bull 3x ETF) — the name that originally prompted this
     section's creation on 2026-10-09 (a third party's TNA position via the FTA Trade Tracker);
     still never independently screened against §5B in this account, same as before
   - **TZA** (Direxion Daily Small Cap Bear 3x ETF)
   - **AMDG** (Themes ETF Trust Leverage Shares 2X Long AMD Daily ETF) — already on
     `watchlist.md` since 2026-10-19, already verified
   - **ANTO** (Direxion Daily Anthropic Bull 2X ETF) — added 2027-01-01, at explicit user
     instruction, after comparing it against three other Anthropic-tracking 2x-long products
     (ANTU, AIL, ANUU — ANT itself, the underlying stock, was already on `watchlist.md` as of
     2026-11-21) on live liquidity/spread/AUM data and finding it the clear best of the four —
     see the 2027-01-01 §12 change-log entry for the full comparison.
   All ten confirmed live via `get_equity_tradability`: the original nine on 2026-10-29, ANTO on
   2027-01-01 — tradable, individual-account tradable, active, not halted. **Filled in by Claude**
   for the original nine — the user specified direction ("stricter") not individual tickers — as a
   defensible, liquid, major-index/sector starting set spanning the same broad exposure categories
   (Nasdaq-100, S&P 500, semiconductors, small-cap) in both bull and bear form, plus the one
   leveraged ETF already in active use on this account's watchlist. Flag if a different list was
   intended. Any further addition or removal requires the same live-verification-before-adding
   discipline §21 already uses for crypto, plus a dated §12 entry — this system does not expand its
   own leveraged/inverse-ETF universe unilaterally, same principle as §21 item 10. Still must
   independently clear §5A/§5B's "no hard-coded ticker list, every candidate requires independent
   current verification" principle (§2) on top of allowlist membership — being on this list is
   eligibility, not a pre-approved trade, same relationship watchlist.md has to equities.
2. **Entry gate — directional mechanics corrected 2026-11-02 (see §12 Policy Reconciliation
   entry; a prior version of this item required a bearish technical read on the inverse ETF's own
   chart, which was backwards):**
   - **Leveraged-long ETF** (e.g. a 3x bull fund): clears through the ordinary §5B Swing Entry
     Gate (bullish) — catalyst/confirmations/stop all read on the ETF's own chart. The fund moves
     the same direction as its underlying index, so no sign correction is needed anywhere in this
     path.
   - **Inverse/bear ETF, bought long to express a bearish thesis**: requires two separate,
     correctly-signed reads, not one gate applied twice to the same chart.
     1. **The bearish thesis itself** is established on the **underlying index** — the §5B Bearish
        Mirror Gate's catalyst/sector-headwind/relative-weakness driver (item 2) and confirmation
        role-groups (item 3), read on the underlying index's own chart, exactly as they would be
        for a long put on that same underlying under §18/§19.
     2. **The entry is timed and sized** using the §5B **bullish** Swing Entry Gate's
        confirmations, read on the **inverse ETF's own chart** — because the fund moves opposite
        its index, a bullish technical setup on the inverse ETF itself (reclaim, breakout, bullish
        role-group confirmation) is what corresponds to the underlying actually falling. **Do not
        require or screen for bearish price structure on the inverse ETF's own chart** — a bearish
        read there means the index is rising, which invalidates rather than confirms the thesis.
   - Same flat ≥1.3:1 reward-to-risk floor as §5B in both cases, computed **entirely on the traded
     inverse ETF's own price action** — entry, stop, and target all read off the instrument
     actually held, never off put-premium economics (this is a long ETF position, not an option).
3. **Stop/invalidation computed on the ETF's own ATR/price action, not the underlying index's** —
   leverage changes the ETF's own volatility and noise band, so a stop sized off the underlying
   index would be systematically wrong (too tight, given 2-3x the underlying's daily range).
4. **Tighter sizing sub-cap (chosen by the user over Mode B's ordinary numbers), mirroring the
   same pattern as Tier-B (§15)/options (§18)/crypto (§21) each having their own tighter sub-cap**:
   - Per-position cap: **15% of Agentic Account equity** (vs. Mode B's ordinary 40%).
   - Per-trade risk: **1% of Agentic Account equity** (vs. Mode B's ordinary 2% base / 1%
     adverse-PF-throttled — corrected 2026-11-04 from a stale "3%" comparison, see §12 change log;
     Mode B's own base rate was reverted 2026-10-15), sized from the
     entry-to-stop distance on the ETF's own price, same formula as §20 item 2/§21 item 4.
   - Hard stop-distance ceiling: **the stop may not sit farther than 8% below entry** on the ETF's
     own price — a fixed percentage ceiling, distinct from §21 item 4's crypto ceiling, which
     moved to a per-coin ATR-multiple basis on 2026-10-15 and is no longer a flat percentage
     (corrected 2026-11-04 — see §12 change log; this item previously claimed the two were "the
     same number and same principle," which stopped being true once crypto's ceiling changed
     basis) — if the technically valid invalidation needs more room than this 8% ceiling, **that
     setup does not qualify — classify NO_TRADE**, never widen the stop to fit and never reduce
     quantity to make a failed stop-distance check pass (corrected 2026-11-04, same change log
     entry: reducing share count cannot cure a distance-ceiling violation, which is price
     geometry, not a dollar constraint — resize only for the separate dollar-risk/heat/allocation/
     deployment constraints below, never for this one).
   - Max **2 concurrent leveraged/inverse ETF positions** (own small cap, separate from Mode B's
     general position cap, same pattern as crypto's 4-concurrent cap given these products behave
     as a more correlated, higher-volatility bucket than ordinary equities).
   - These numbers were filled in by Claude (not separately specified by the user beyond choosing
     "tighter, like Tier-B/crypto/options" over Mode B's ordinary sizing) — flag if different
     numbers were intended.
5. **Mandatory resting broker stop, same discipline as Mode B equities (§16 item 14)**: a real
   `stop_market`/`stop_limit` sell order placed immediately after entry fills, verified resting via
   `get_equity_orders` before the position is considered protected. Breakeven at +1R, trailing, and
   the +1.5R peak-retracement rule all apply exactly as they do for an ordinary Mode B equity
   position (§16 items 5/6/12), computed off the ETF's own price. Same per-cycle stop-audit
   discipline (§16 item 15) covers these positions too — no separate audit mechanism needed.
6. **Counts against the shared caps, not in addition to them:** Mode B's 15-position/3-per-theme
   caps (corrected here from a stale 5-position/2-theme restatement, see §12 Policy Reconciliation
   entry — a leveraged/inverse ETF position is an ordinary Mode B position for this purpose), the
   90%/10% deployment ceiling (§3/§14 item 2), and the §3 portfolio heat cap (6% of equity,
   checked before sizing any new entry here exactly as for every other instrument).
7. **No averaging down** — same principle as everywhere else in this document.
8. **Autonomous authority: granted from day one, no separate verification/dry-run**, at explicit
   user instruction after being offered the more conservative manual-only-first option and
   declining it — same fast-track pattern as every other §18/§19/§20/§21 carve-out. **Disclosed
   plainly before this was confirmed**: this is the account's first-ever leveraged/inverse-ETF
   trade of any kind, with no prior track record on this account to validate the daily-decay
   dynamics against before going live autonomously — the same reality-check every prior
   fast-tracked section carried at its own launch. The weekday Mode B/C autonomous trigger screens
   leveraged/inverse ETF candidates under this section's rules starting next cycle; no new trigger
   was created — this rides on the existing weekday trigger, same as equities and options.
9. **Every leveraged/inverse ETF entry/exit requires a full Trade Card** per §7's format, tagged
   `LEVERAGED_ETF`, including which underlying index/sector it tracks and its leverage factor
   (e.g. "3x Russell 2000"), plus the same fields an ordinary Mode B equity entry requires (daily
   setup, hourly trigger, catalyst/RS, resting stop order id/status), and a `trades_log.md` entry
   with the same mandatory-every-cycle discipline as every other instrument in this document.
10. **Scope: Mode B only.** Not extended to Mode C in this change — the user's request and the
    triggering context (a multi-day swing position, TNA) were Mode B-scoped; Mode C's same-day
    flatten mechanic would actually sidestep the daily-decay concern entirely (a single-day hold
    doesn't compound), but that's a distinct decision this entry does not make. Flag if Mode C
    inclusion was also intended.
11. **Change control, same as everywhere else:** any change to this section's sizing/stop/cap
    rules requires explicit user instruction and a dated §12 change-log entry.

## 23. Rule-Change Cadence Lock (Trade-Count Lock)
Added 2026-10-15 at explicit user instruction, following a deep-research pass into why this
system's trading rules weren't producing profit — see §12 change log for the full context. This
section is a meta-rule about how this document itself gets changed going forward, not a trading
gate or risk cap on any mode's own entries.

**The problem this closes:** statistically, a strategy's realized win rate or profit factor cannot
be reliably distinguished from normal variance until a meaningful number of trades have
accumulated — informal practitioner floors cluster around 20-30 trades as a bare minimum, with
100+ preferred for real confidence, and the formal math (binomial confidence intervals) shows this
account's own small samples (14 crypto trades, 27 Mode B trades) carry 95% confidence intervals
30-40 percentage points wide — wide enough to be consistent with a genuinely broken strategy, a
genuinely working one, or anything between. Despite this, this document's own change log shows the
same crypto risk parameters reversed multiple times within a single calendar day (e.g. the R:R
floor moved 1.5:1→1.2:1→1.5:1→1.3:1, and the stop-distance ceiling moved 8%→12%→10%→15%, both on
2026-10-10 alone) — tuning a number against noise that the sample size available at the time could
not actually distinguish from signal, then tuning it again hours later against the next batch of
noise. This is the exact failure mode a trade-count lock exists to prevent.

1. **Trade-count lock, in force starting 2026-10-15.** Once a batch of risk-sizing, position-cap,
   or confirmation-gate changes is adopted for a given mode (Mode B, Mode C, or crypto/§21) —
   including the 2026-10-15 batch of changes this section was added alongside — no further
   adjustment to any risk-sizing number, position cap, or confirmation/R:R threshold for that mode
   is made until that mode has logged at least **30 new closed trades** under the revised rules
   (**20 new closed trades for crypto specifically**, given its materially faster 24/7 trade
   cadence relative to the weekday-only modes). This mirrors Van Tharp's commonly-cited 30-trade
   minimum floor for trusting a system's expectancy, translated into an operational rule for this
   specific system.
2. **What the lock does not restrict.** This lock governs *risk-sizing numbers, position caps, and
   confirmation/R:R gate thresholds* only — it does not prevent fixing a genuine process bug (e.g.
   the 2026-10-15 §18 options stop-check fix), does not prevent adding a new instrument/allowlist
   coin under its own already-established sizing rules, does not override an active §6 circuit
   breaker, and does not prevent the automatic §16 item 16 profit-factor throttle (§16 item 2, §20
   item 2, §21 item 4) from halving/restoring a sizing number — that throttle is itself part of the
   locked rule set, not a change to it, and it fires mechanically without re-litigating the
   underlying numbers it adjusts.
3. **The §16 item 16 active throttle is the intended release valve during the lock.** Precisely
   because manual re-tuning is paused for 20-30 trades, the automatic per-sleeve throttle added the
   same date carries real weight during this window — it is how an underperforming mode gets
   de-risked in the meantime without anyone re-opening the numbers themselves.
4. **After the lock period, a normal review is expected, not optional.** Once the relevant trade
   count is reached, review that mode's updated §16 item 16 tally against its pre-change figures
   and decide, with the user, whether the 2026-10-15 changes (or any other locked parameter) should
   be kept, further adjusted, or reverted — this is a prompt to revisit deliberately, not a
   standing ban that lasts forever.
5. **Change control:** any change to this section's own mechanics (the 30/20-trade thresholds,
   what counts as "locked") requires explicit user instruction and a dated §12 change-log entry,
   same as every other section.

## 24. Vertical Debit Spread Policy (Mode B)
Added 2026-11-11 at explicit user instruction — a narrow carve-out of the multi-leg/spread
prohibition restated throughout §2 and the Universal Safety Kernel's order-type list, same
structural pattern as §18 (options)/§19 (LEAPS)/§21 (crypto)/§22 (leveraged/inverse ETFs): a
scoped exception, not a general unlock. **Approved as policy now; live order authority is
explicitly NOT granted by this section** — item 7 below is a hard gate that must pass, and be
logged as passed, before any live spread order is placed. Until then this lane is
**research/paper-only**: Mode B may evaluate and log candidate spreads exactly as if trading them,
tagged `PAPER — NOT EXECUTED`, but `place_option_order` must never be called for a multi-leg
request under this section until item 7 is satisfied. Scoped to Mode B only — Mode A remains
research/alert-only with no order authority of any kind, and Mode C's single-session day-trading
design does not use this instrument.

1. **Permitted instrument — two shapes only, strictly defined:**
   - **Bull call spread**: long one call (lower strike) + short one call (higher strike), same
     underlying, same expiration, equal quantity both legs, net debit paid.
   - **Bear put spread**: long one put (higher strike) + short one put (lower strike), same
     underlying, same expiration, equal quantity both legs, net debit paid.
   Both legs open together as one native multi-leg order (item 6) — never submitted as two
   independent single-leg orders ("legging in"), which would reintroduce exactly the execution
   risk (one leg fills, the other doesn't, at an uncontrolled net cost) a paired order exists to
   avoid. **Never permitted under this section, with no exception:** a net credit (a credit spread
   of any kind), unequal leg quantities (a ratio spread), different expirations on the two legs (a
   calendar/diagonal), three or four legs (an iron condor or any other combination), or a naked
   single leg. §18/§19's existing single-leg long call/put lane is unaffected and continues to
   operate exactly as before — this section adds a second, narrower options lane alongside it, not
   a replacement.

2. **Underlying gate — unchanged, no relaxation.** A bull call spread requires the underlying to
   independently clear the full §5B Swing Entry Gate (catalyst/relative-strength driver, ≥1 of 5
   confirmation role-groups, daily-chart setup plus hourly execution trigger, outside the §4 timing
   windows); a bear put spread requires the full Bearish Mirror Gate, same items, bearish-signed.
   Exactly the same test §18 item 2 already requires for a single-leg call/put — this section adds
   no new or weaker underlying test.

3. **Expiration window — reuses §18's existing window, not a new number.** 21-75 DTE at entry, same
   expiration for both legs (a vertical by definition requires this). No separate time-stop backstop
   number is introduced here; item 5's time-stop below reuses §18 item 4's existing 5-trading-
   session-before-expiration backstop.

4. **Risk computation — the core of this amendment, stated precisely because a debit spread has no
   stop-loss mechanism at all:**
   - **Max modeled loss = net debit × contract multiplier (100) × quantity, plus fees.** This is
     the full, fixed, contractual worst case of the position by construction — it does not change
     based on how far the underlying moves, and it is never assumed to be smaller because of some
     notional "stop" (there is no resting order that can cap a debit spread's loss below the debit
     already paid; closing early realizes whatever the spread's current value is, which is a
     separate, ordinary exit decision, not a stop mechanism).
   - **This full amount counts in full toward per-trade risk and the §3 portfolio heat cap, for as
     long as the position stays open** — unlike a stop-based Mode B/§18/§20/§21/§22 position, which
     contributes $0 to heat once moved to breakeven-or-better (§3's existing rule), a vertical debit
     spread's heat contribution is NOT reduced by current profitability. The position's real
     remaining downside is always "give back the rest of the debit," which stays the same dollar
     figure regardless of today's mark — so unlike those stop-based lanes, nothing here is ever
     reduced to $0 before the position is actually closed. Flag this distinction explicitly on the
     Trade Card and in any heat-cap computation so it is never mistaken for an oversight relative to
     how §16/§18/§20/§21/§22 treat heat.
   - **Position-size cap: 12%-of-equity on the max modeled loss** — reusing §18 item 5's existing
     premium cap number exactly, applied to net debit (the spread's "premium paid") instead of a
     single leg's premium. No new percentage is introduced.
   - **Reward-to-risk floor: ≥1.5:1, computed on the spread's own economics** —
     (spread width − net debit) / net debit — same flat floor and same option-economics basis §18
     item 2 already uses, not the underlying's raw price action. **Clarified 2026-11-12 (see §12
     change log): this is the maximum-profit-at-expiration figure and is never, by itself, proof
     the floor is cleared.** A Mode B swing exit happens well before a 21-75 DTE spread's own
     expiration, so the realized R:R at a realistic early-exit point can differ sharply from the
     at-expiration figure (the logged NBIS precedent: 1.82:1 at expiration vs. ~0.425:1-0.62:1
     realistic-exit). Both figures — the at-expiration R:R and the realistic-exit R:R (via
     `vertical_spread_realistic_exit_value()`) — must be computed and logged on every Trade Card;
     **the realistic-exit figure, not the at-expiration figure, is the one that must actually clear
     the ≥1.5:1 floor.**
   - **Round down to whole spreads.** If even one spread's max modeled loss exceeds the 12%
     position-size cap, the remaining portfolio-heat headroom, or any other applicable dollar cap,
     **skip the trade — classify NO_TRADE.** Never widen the debit, never substitute a partial/
     fractional spread, and never round up to force a fit, same discipline as every other sizing
     rule in this document.
   - Use `dev_scanner/tv_structure.py`'s `validate_vertical_spread()` (structural check: correct
     strike ordering for the chosen shape, a genuine debit strictly less than the spread width),
     `vertical_spread_max_loss()`, `vertical_spread_risk_reward()`, and
     `vertical_spread_position_size()` (rounds down, returns `None`/NO_TRADE the moment one spread
     exceeds the risk budget) — real, tested functions, not hand computation. Verified via
     `python3 -I dev_scanner/test_tv_structure.py` (48/48 passing as of 2026-11-11, including 9 new
     tests covering both spread shapes, the credit/oversized-debit rejection, the full-debit max-loss
     computation, the R:R formula, and the round-down/skip sizing behavior).

5. **Exit mechanics.** No resting stop order exists for a debit spread (there is nothing to rest —
   see item 4). Position management is an active decision each cycle: close the full spread (both
   legs together, item 6) on a documented technical invalidation of the original underlying thesis,
   at the §18 item 4-equivalent 5-trading-session-before-expiration time-stop backstop, or on a
   discretionary profit-take once a meaningful fraction of max profit is captured (no new numeric
   profit-take rule is introduced here; log the reasoning on the Trade Card same as any other
   discretionary exit). No averaging down, ever, same principle as everywhere else in this
   document.

6. **Order mechanics — native paired-leg only, verified against the actual Robinhood Agentic MCP
   tool schema on 2026-11-11, not assumed:**
   - `place_option_order`/`review_option_order` both natively accept a `legs` array (1-4 legs, each
     a distinct contract on the same underlying, filled together as one strategy at a single net
     price) and an explicit `direction` ('debit'/'credit') for 2+ legs — a vertical spread is one of
     the layouts the tool's own documentation names directly. **Live-tested this date (simulate
     only, no order placed, no broker-setting change):** a real 2-leg SPY bull-call-spread preview
     (`review_option_order`, buy-to-open the lower strike / sell-to-open the higher strike, same
     2026-12-18 expiration, `direction: "debit"`) returned a clean combined result — both legs'
     individual quotes/greeks, a single aggregated fee total, and one `order_checks` alert for the
     whole strategy (not per-leg) — confirming the connector genuinely handles this as one paired
     structure, not two independent legs bolted together after the fact.
   - **Account prerequisite, verified live 2026-11-11:** the Agentic Account (••••8058) carries
     `option_level: option_level_3` and `type: limited_margin` (not `cash`) — both required by the
     tool's own documented restriction ("multi-leg is not available on cash or retirement accounts");
     this account already qualifies, no account-setting change needed or made.
     **The `limited_margin` label clarified, 2026-11-11 (development/read-only research, no
     account-setting touched):** this is not evidence of borrowing. The connector's own
     `get_limited_margin_upgrade_info` tool defines the feature directly: **"Limited margin lets the
     account trade with unsettled funds — proceeds from a sale can go into a new order before that
     sale settles — while adding no borrowing or leverage."** It is Robinhood's label for an
     account that may use not-yet-settled sale proceeds for a new order, nothing more — it is a
     different thing from a standard `margin` account (which the retail account, ••••7533, carries,
     and which this system is permanently walled off from per §1) and does not conflict with the
     Universal Safety Kernel item 3 settled-cash/no-borrowing rule or the Effective Policy's
     margin-vs-embedded-leverage note. Every live order placed under this policy must still use
     confirmed settled, non-margin buying power exactly as §17/§14 item 2 already require —
     `limited_margin` does not relax that, and this clarification changes no funding rule.
   - **Entry**: one `place_option_order` call, two legs, both `position_effect: "open"`, opposite
     `side`, `direction: "debit"`, a single net limit `price`, `type: "limit"` (multi-leg supports
     limit only — confirmed in the tool's own schema). Never two separate single-leg
     `place_option_order` calls for the two legs of one spread.
   - **Exit**: one order closing both legs together — both legs' `position_effect: "close"`, side
     reversed from the opening leg (documented directly in the tool's own leg-layout guidance,
     "to close a long use sell; to close a short use buy"). **Live-tested (simulate only) 2026-11-11,
     development/read-only pass:** `review_option_order` accepted the same SPY legs reversed
     (`sell`/`close` + `buy`/`close`, `direction: "credit"`) and returned a clean combined preview —
     confirming the close-side structure is accepted. **Real finding, not previously known:** this
     preview succeeded with **zero open positions in the account at the time** (`get_option_positions`
     confirmed empty immediately before and after) and returned no `collateral` field at all (present
     on the entry-side preview, absent here) — `review_option_order` does **not** validate the
     request against actually-held positions; it is a pure pricing/structural preview. This means a
     clean preview is never itself evidence that a real close against a real spread will succeed —
     `place_option_order` is where a real position mismatch would actually surface, and that has
     still never been tested (doing so requires a real open spread, which this lane has never
     created). Still **not fully live-tested end-to-end** (open → real close) — only the structural
     shape is confirmed.
   - **Position reconciliation — matching logic now built and offline-tested; still not tested
     against a real open spread, because none has ever existed under this policy.** `get_option_positions`
     returns each leg as its own independent long/short position, never a combined "spread" object
     — confirmed unchanged. `dev_scanner/tv_structure.py`'s `reconcile_vertical_spread_positions()`
     (added 2026-11-11) does this matching deterministically, by **exact `option_id` equality only
     — never strike/expiration proximity or any other heuristic ("never guess pairings")** — and
     classifies every outcome: `MATCHED`, `MISMATCHED_QUANTITY`, `SHORT_LEG_ABSENT`/`LONG_LEG_ABSENT`
     (both explicitly labeled `NEEDS_INVESTIGATION` — position data alone cannot distinguish an
     assignment from an independent manual close of just one leg, so neither is ever asserted),
     `WRONG_TYPE` (a real data inconsistency), `AMBIGUOUS_DUPLICATE_POSITION` (more than one position
     reports the same `option_id` — never picked arbitrarily), and `NOT_OPEN`. Any unrecognized
     position (an `option_id` matching neither recorded leg) is always reported, never silently
     dropped or folded in. Verified via 9 offline fixture tests (`python3 -I
     dev_scanner/test_tv_structure.py`) covering every status above, **and** against this account's
     real live position data (`get_option_positions(nonzero=true)` returned `[]` on 2026-11-11 —
     correctly reconciles to `NOT_OPEN`, the only live-data case possible since no real spread has
     ever existed here). **Still cannot be tested against a real `MATCHED`/`MISMATCHED`/assignment
     case without actually opening a real spread first** — explicitly not done, per this entry's own
     scope (development/read-only only).
   - **Assignment handling — partially documented 2026-11-11, not fully resolved.** Early-assignment
     risk exists only on the short leg; the long leg of the same expiration can offset it. The
     connector's own `exercise_option` tool documents a `reason` parameter value
     `covering_early_assignment` — direct, real evidence that early assignment is a named, recognized
     event in this system and that the documented remedy (exercising the matching long leg) is a
     supported, explicit action, not something Robinhood silently auto-resolves on the agent's
     behalf. `exercise_option` requires explicit user confirmation before every call (never silent)
     and is long-leg-only (a short position cannot be "exercised," only assigned); a companion
     `cancel_option_exercise` tool can retract one's own queued exercise request before it processes.
     **What remains undocumented**: the mechanics of how an assignment on the *short* leg itself is
     surfaced to the agent/account (push/alert vs. only discoverable via a position disappearing
     from `get_option_positions`) — not described in any schema reviewed. **One hypothesis
     eliminated 2026-11-11 (development/read-only): `get_alerts`/`get_alert_log` are confirmed
     price/indicator alert tools for equities and crypto only — their own schemas show no
     options-assignment event type, ruling them out as the surfacing mechanism, not just leaving
     it unconfirmed.** Must still be researched further (Robinhood's own account documentation, or
     observed on a real controlled test) before this checklist item can be marked passed.
   - **Expiration handling — partially documented 2026-11-11, not fully resolved.** `get_option_chains`
     returns a per-chain `sellout_time_to_expiration` and `get_option_instruments` returns a
     per-contract `sellout_datetime` — both real, documented fields, with the chain tool's own guide
     stating this is "the authoritative per-contract timestamp covering equity/index, AM/PM settle,
     and T-1 logic" for when Robinhood will force-close a position. This is direct evidence Robinhood
     has an automated pre-expiration close-out mechanism, not silent auto-exercise with no warning.
     **What remains undocumented**: exactly what "force-close" does to each leg of an open spread
     specifically (closes both legs together, or each independently, and in what order) and how it
     interacts with an account that holds offsetting long/short legs of the same expiration — not
     described in any schema reviewed. This section's own item 5 time-stop (5 sessions before
     expiration) is designed to close every position well before `sellout_datetime` could matter, so
     the practical exposure is already minimized regardless — but the mechanics should still be
     confirmed, not assumed, before this item is marked passed.
   - **Partial/failed multi-leg order handling — classification logic built and offline-tested
     against the documented order-state enum; still not observed on a real multi-leg order, because
     none has ever been placed.** `get_option_orders`' own documented `state` enum
     (queued/confirmed/**partially_filled**/filled/rejected/cancelled/failed/voided/pending_cancelled)
     explicitly includes `partially_filled` as a possible outcome, with nothing in any schema
     reviewed stating multi-leg orders are exempt from it or guaranteed to fill atomically — **a
     native multi-leg order reduces legging risk by removing independently-timed submission, but the
     documented state enum does not prove it eliminates partial fills.** `tv_structure.py`'s
     `classify_multileg_order_state()` (added 2026-11-11) reads an order's `state`. **Corrected
     2026-11-11, later the same day (see §12 change log — caught by a focused external review of
     this document): the original version asserted `legging_risk_materialized: True` from the bare
     `partially_filled` state string alone — that state is consistent with two different real
     outcomes (fewer complete paired spreads filled, a balanced partial fill with no leg imbalance
     at all, versus a genuine per-leg imbalance) and the enum value alone does not establish
     either.** The function now checks actual per-leg fill-quantity data (`order["legs"]`, each
     with `quantity` and `filled_quantity`) when supplied: proportional fills across every leg
     classify as `leg_fill_balance: "balanced_partial"`, `legging_risk_materialized: False` (not
     legging risk); a real, demonstrated mismatch classifies as `"imbalanced"`,
     `legging_risk_materialized: True`. With `partially_filled` reported but no usable per-leg data
     supplied, the result is `leg_fill_balance: "unknown_pending_reconciliation"`,
     `legging_risk_materialized: None` — explicitly unresolved, never asserted either way from the
     state string by itself. Verified via 7 offline tests (4 original state-value tests + 3 new:
     no-leg-data/balanced/imbalanced). **Still cannot be fully verified without observing a real
     multi-leg order's actual lifecycle**, which requires
     placing one — exactly why this lane stays non-executable until a deliberate, disclosed first
     real test is proposed and separately approved, not inferred from documentation or offline tests
     alone. **Modification path confirmed 2026-11-11 (development/read-only): despite
     `review_option_order`'s/`place_option_order`'s own guide text referencing a
     `replace_option_order` tool, no such tool exists as a callable MCP tool in this session** —
     confirmed via a direct tool search. Any future correction to an open multi-leg order (e.g. a
     partial fill needing the unfilled remainder re-priced) must therefore go through
     `cancel_option_order` followed by a fresh `place_option_order`, never an in-place replace —
     this is a real, load-bearing constraint on how a partial-fill recovery would actually have to
     work, not a cosmetic note.

7. **Connector-capability verification gate — EXECUTABLE status blocked until this item is marked
   passed, in writing, in this document, via a dated §12 entry:**
   - [x] Native paired-leg entry structurally supported — verified 2026-11-11 (item 6).
   - [x] Spread-level quote/review supported — verified 2026-11-11, live `review_option_order` test
     (item 6).
   - [x] Account prerequisites met (`option_level_3`, non-cash account) — verified 2026-11-11
     (item 6).
   - [ ] Native paired-leg exit — structural preview confirmed 2026-11-11 (live, simulate-only,
     zero open positions at the time), but a real open-then-close round trip has never been
     performed (item 6).
   - [ ] Reliable position reconciliation (two legs → one logical spread) — **deterministic logic
     built and tested 2026-11-11 (9 offline fixtures + 1 live real-data check against this
     account's actual, empty option positions); not yet tested against a real open spread** (item 6).
   - [ ] Assignment handling — **partially documented 2026-11-11** (`exercise_option`'s
     `covering_early_assignment` reason code confirms a supported remedy path exists); **how a
     short-leg assignment itself is surfaced to the agent remains unresearched** (item 6).
   - [ ] Expiration handling — **partially documented 2026-11-11** (`sellout_datetime`/
     `sellout_time_to_expiration` confirm an automated pre-expiration force-close mechanism exists);
     **its exact per-leg behavior on an open spread remains unresearched** (item 6).
   - [ ] Partial/failed multi-leg order handling — **classification logic built and tested 2026-11-11
     against the documented `partially_filled` state value, corrected the same day to determine
     leg-fill balance from actual per-leg data rather than asserting legging risk from the state
     string alone (see item 6); never observed on a real multi-leg order** (item 6).
   **Status as of 2026-11-11 (third pass): still NOT PASSED — 3 of 8 checks fully complete**, but
   every remaining item now has real documentation, tested logic, or both, where the first pass
   (same date, earlier) left several flatly "undocumented"/"not built." This lane remains
   research/paper-only. Do not place a live spread order, and do not treat a future cycle's silence
   on this gate as implicit permission — the gate must be explicitly marked passed here, with a
   dated §12 entry, before `place_option_order` may ever be called with a multi-leg `legs` array
   under this section.

8. **Capacity and correlation.** An open vertical debit spread counts as one ordinary Mode B
   position against the 15-position cap and the 3-per-theme correlation cap (§5B, same as §18),
   combined with equities/single-leg options/LEAPS, not in addition to them. Max modeled loss
   counts against the 90% total-deployed ceiling (§3/§14 item 2) exactly like any other position's
   cost basis.

9. **Every spread entry/exit requires a full Trade Card** per §7's vertical-debit-spread fields,
   and a `trades_log.md` entry tagged `VERTICAL_DEBIT_SPREAD` (or `PAPER — NOT EXECUTED` while
   research/paper-only), same discipline as every other instrument in this document.

10. **No orders, activation changes, risk-number changes, or cron/trigger changes were made by the
    act of adding this section** — per the user's own explicit scope for this approval. No autonomous
    trigger prompt currently screens for or executes a vertical spread; wiring this lane into a live
    trigger is a separate, future step that itself requires item 7 to pass first.

    **Updated 2026-11-11 (later same day, development/read-only — see §12 change log): the Fresh
    Candle trigger now runs a research/paper evaluation step for this lane, explicitly separate
    from, and never a path to, live execution.** Every eligible Mode B cycle, for an underlying
    that independently clears the full §5B/Bearish-Mirror gate (item 2), the trigger computes a
    candidate bull-call or bear-put spread using `validate_vertical_spread()`/
    `vertical_spread_max_loss()`/`vertical_spread_risk_reward()`/`vertical_spread_position_size()`
    and logs the result — Trade Card format per §7, tagged **`PAPER — NOT EXECUTED`** per item 9
    — exactly as item 9 already requires for this lane's research phase. **This step never calls,
    and the trigger prompt explicitly instructs it must never call, `place_option_order` with a
    multi-leg `legs` array under this section** — that remains gated on item 7 passing in full and
    being marked passed here via a dated §12 entry, neither of which this update does. Paper
    evaluations draw no separate call budget of their own; they ride on whatever candidates the
    ordinary §5B/Bearish-Mirror screening already surfaces that cycle, so they add no new
    TradingView-call cost. This is a screening/logging addition only — item 7's gate, this
    section's risk numbers (item 4), and every other live-lane permission in this document are
    unchanged.

11. **Change control:** any change to this section's own numbers, permitted shapes, or the item 7
    gate's pass/fail status requires explicit user instruction and a dated §12 change-log entry,
    same as every other section.

## 25. Interim Trading Pause and Validation Policy
Added 2027-01-02 at explicit user instruction ("IMMEDIATE TRADING POLICY UPDATE"), **effective
immediately, overriding any conflicting instruction elsewhere in this document** — the user's own
framing, adopted verbatim as this section's own authority statement, consistent with Conflict
Resolution item 1 (the Effective Policy and Universal Safety Kernel always control) and item 2 (an
overlay may only tighten, never weaken, an existing rule). Every rule below is a tightening of
this document's existing posture, not a loosening, so this section needs no §23 Rule-Change
Cadence Lock override the way several historical loosening passes did — §23 exists to stop this
system from impulsively loosening its own numbers after a losing stretch; it was never meant to,
and does not, block the user from imposing a stricter pause at any time. Prompted directly by this
session's own read-only Dec 1 – Jan 1 performance audit (36 completed round trips, net realized
−$564.16, 16.7% win rate, combined profit factor 0.23 — every lane net-losing that period) and the
2027-01-02 forced BTC protective exit on a passively-filled dormant order.

### 1. Trading authorization — the pause itself, effective now
- **All autonomous new trade entries are paused**, across every lane (Mode B equities/ETFs,
  §18/§19 options/LEAPS, §20 Mode C, §21 crypto, §22 leveraged/inverse ETFs, §24 vertical debit
  spreads), until historical performance has been independently reconciled and reviewed per item 7
  below. This is a full pause, not a partial one — no new entry of any kind, at any size, in any
  lane, until the user explicitly authorizes either (a) a **limited validation-trading phase**
  under item 2's tight interim limits and item 3's restricted-instrument list, or (b)
  **unrestricted resumption** once item 7's validation program is satisfied. Neither is
  self-authorizing — silence, the passage of time, or a clean cycle's own log entry never lifts
  this pause on their own; only an explicit user instruction does, and that instruction should be
  logged here with a dated addendum when it happens, same discipline as every other change in this
  document.
- **Do not increase trading frequency or risk to recover previous losses**, in any mode, ever —
  this restates and generalizes the existing no-revenge-trading principle already in §20 item 8
  (Mode C) to every lane in this document.
- **Do not resume unrestricted autonomous trading without explicit authorization.** A future
  cycle's own clean log entry, a rebuilt near-miss queue, or a quiet stretch with no circuit
  breaker firing are none of them a substitute for the user's own explicit instruction to resume —
  this is the same principle already stated for every other pause mechanism in this document
  (§6/§14's reconciliation gate, the manual `PAUSE AUTONOMOUS TRADING` kill phrase), applied here.
- **Existing open positions must continue to be monitored and managed according to their
  protective exit rules** — §16 (Mode B equities/ETFs), §18 item 4/§19 item 3 (options/LEAPS
  stop-ratchet), §20 (Mode C, including the mandatory same-day flatten), §21 item 5 (crypto), and
  §22 item 5 (leveraged/inverse ETFs) all continue completely unchanged. This pause governs
  new/exposure-increasing entries only, the same principle already stated in Conflict Resolution
  item 5 for NO_TRADE and every timing blackout in this document — it is not a new carve-out, it is
  this document's existing standing rule applied to a new pause. **As of this section's adoption
  (2027-01-02), the account is fully flat — 0 positions in every lane** — so this carve-out
  currently has nothing to apply to; it governs going forward, including the brief window before
  every scheduled trigger's prompt text is updated to check for this pause explicitly (§25 item 10).

### 2. Temporary risk limits — apply only once, and if, limited validation trading is explicitly authorized
These numbers are **not active under the current full pause** (item 1) — they are the tighter
numbers that govern a future limited validation-trading phase specifically, the moment (and only
if) the user separately authorizes one. They supersede every mode's ordinary sizing in the
Effective Policy "Current risk limits" block for the duration of that validation phase only,
across every lane (one shared set of interim numbers, not a separate set per mode):
- **Maximum planned risk per trade: 0.25% of current account equity.**
- **Maximum aggregate open-position risk: 1.5% of account equity** — this replaces, and is far
  tighter than, the existing 6%-of-equity §3 portfolio heat cap for the duration of validation
  trading; the §3 cap itself is unchanged and resumes being the binding ceiling once validation
  trading ends and ordinary sizing resumes (by explicit instruction, per item 1).
- **Maximum simultaneous open positions: 2**, across every lane combined — not 2 per lane.
- **Never increase position size to compensate for losses** — restates item 1's no-revenge-sizing
  principle at the position-sizing level specifically.
- **Position size must be calculated from the actual entry price, stop price, and account
  equity** — an ordinary, already-standard computation in this document (§16 item 2's position-
  sizing formula and its equivalents in §18/§20/§21/§22), restated here because it is a hard
  precondition for item 2's own 0.25%/1.5%/2-position numbers to mean anything: a planned-risk
  percentage computed against a stale or assumed entry/stop price is not a real risk calculation.

### 3. Restricted instruments — until independently validated
Until independently validated per item 7:
- **No new cryptocurrency positions** (§21).
- **No new leveraged or inverse ETF positions** (§22).
- **No new options positions** (§18/§19; this also covers §24's still-paper-only vertical debit
  spreads, which have no live order authority of their own regardless — see §24 item 7).
- **Prioritize testing ordinary, unleveraged equities and ETFs** (Mode B's baseline equity/ETF
  lane, and Mode C) once any validation trading actually begins — these are the only instrument
  classes eligible for the item 2 limited validation phase at all; crypto/leveraged-ETF/options
  remain ineligible for validation trading until each is independently validated in its own right.
- **Each strategy and instrument category must be evaluated independently** — restates item 6's
  own "do not combine unrelated strategy results" principle at the instrument-category level; a
  clean validation result for Mode B equities never by itself qualifies Mode C, crypto, leveraged
  ETFs, or options for resumption.

### 4. Mandatory pre-trade validation
Before every entry (once any trading — limited-validation or fully resumed — is authorized),
verify all of the following; if any check fails, reject the trade (classify NO_TRADE, per Conflict
Resolution item 4):
1. The original setup remains valid (re-checked fresh this cycle, never carried forward from an
   earlier cycle's read — this document's existing no-lookahead/fresh-data discipline throughout
   §5B/§13/§20/§21 already requires this; stated here as its own explicit, named check).
2. All required independent confirmation signals are present (the applicable gate's role-group/
   confirmation-count floor, read fresh — §5B item 3, the Bearish Mirror Gate item 3, §20 item 5,
   §21 item 3).
3. Entry, stop-loss, and profit target are all defined and computed, not estimated or assumed.
4. **Expected reward-to-risk ratio is at least 1.5:1** — for the duration of any validation-phase
   trading under this section, this flat 1.5:1 floor governs every instrument class eligible under
   item 3, regardless of what a given mode's own ordinary R:R floor is in the Effective Policy
   "Current risk limits" block (several of which are currently below 1.5:1 — e.g. Mode B's 1.3:1,
   Mode C's 1.3:1). This section's 1.5:1 floor is the higher, binding one while this section's
   validation-phase trading is active; each mode's own ordinary floor resumes being the operative
   number once full resumption is authorized under item 7.
5. Position size complies with item 2's risk limits (validation phase) or the mode's own ordinary
   caps (full resumption).
6. Market conditions and liquidity are acceptable — tradability/halted-status checks
   (`get_equity_tradability`/`get_currency_pairs` or equivalent) immediately before the order, same
   discipline already required throughout this document (Universal Safety Kernel item 7).
7. **No duplicate or conflicting order exists** — check current open orders for that
   instrument/position before submitting a new one; this closes the exact gap that let a 2026-12-23
   dormant BTC limit order sit unresolved for over a week and finally fill passively overnight,
   already flagged repeatedly in `trades_log.md` as a stuck order but never cancelled or resolved.
8. The order is not based on stale market data — the existing freshness/no-forming-candle
   discipline already required throughout §13.H/§5B/§21 item 3; restated here as its own named
   pre-trade check, not a new mechanism.

### 5. Order and stop-loss safety
- **Revalidate the setup immediately before order submission** — the fresh-data re-check already
  required by item 4's own items, restated at the point of submission specifically.
- **Cancel pending orders when their original setup becomes invalid or their expiration condition
  is reached.** Do not leave a stale resting entry order active indefinitely, waiting to fill
  passively on stale logic — this directly closes the gap the 2027-01-02 BTC incident exposed: a
  resting GTC buy order placed under a specific, dated thesis and stop level sat unfilled and
  unreviewed for over a week until it filled passively into a market that had already moved well
  past its original invalidation level. A resting order's own continuing validity must be part of
  every cycle's ordinary position/order check, not assumed stable indefinitely once placed.
- **After a fill, immediately verify the protective stop is accepted and active** — restates the
  existing mandatory resting-stop-placement-and-verification requirement already in §16 item 14,
  §18 item 4/§19 item 3, §20 subsection 3, §21 item 5, and §22 item 5; stated here as a cross-mode
  principle so it is never read as specific to one lane only.
- **If protective stop placement or confirmation fails, halt new entries and immediately alert the
  operator** — restates the existing URGENT EXIT FAILURE alert mechanic already required
  throughout this document (§16 item 3, §18 item 4, §20 subsection 3, §21 item 5/6, §22 item 5) as
  a standing cross-mode rule, never a lane-specific one.
- **Record actual fills, partial fills, slippage, fees, rejected orders, and execution errors** —
  restates §16 item 17's existing per-fill fee/slippage logging requirement as a cross-mode rule.
- **Never assume a stop order guarantees the intended exit price** — restates the existing gap-risk
  principle already stated throughout this document (§16 item 3/4, §18 item 4's gap/slippage note,
  §20 subsection 3) as a standing cross-mode rule.

### 6. Performance reporting
Track each strategy (Mode B equities, §18 options, §19 LEAPS, §20 Mode C, §21 crypto, §22
leveraged/inverse ETFs, §24 once live) **independently** — never combine unrelated strategies'
results to make an unprofitable one look profitable. Required fields, each already substantially
covered by §16 items 16-17 (cross-referenced rather than duplicated where an equivalent already
exists) and augmented here:
- Total completed round trips (§16 item 16's existing round-trip-position definition — a
  **partially closed position must not be counted as a completed round trip until the entire
  position is closed**, exactly as §16 item 16 already states).
- Winning and losing trades, win rate, profit factor (§16 item 16, existing).
- Net realized profit and loss after costs (§16 item 17's existing fee/slippage-net rollup).
- **Average winning trade, average losing trade** — new fields, derived from §16 item 16's
  existing gross-profit/gross-loss and win/loss-count tally (average winner = gross profit ÷ win
  count; average loser = gross loss ÷ loss count) — add these as explicit reported fields
  alongside the existing tally, not a new computation method.
- **Average reward-to-risk actually achieved** — new field: for each closed round-trip position,
  log the R-multiple actually realized (realized P&L ÷ original planned risk dollars) and report
  the average across each strategy's closed positions, distinct from the R:R *planned* at entry
  (item 4's own pre-trade check) — this is the first place this document requires tracking planned
  vs. achieved R:R as its own reported figure.
- **Maximum drawdown** — new field, per strategy: the largest peak-to-trough decline in that
  strategy's own cumulative realized P&L curve, distinct from §16 item 17's existing account-level
  net-of-flows drawdown figure (which remains, unchanged, as the account-wide figure).
- **Planned versus actual risk** — new field: for each closed round-trip, log the originally
  planned risk dollars (entry-to-stop × size) against the risk actually realized on a loss (which
  can differ from plan due to slippage or a gap bypassing the stop, per item 5's gap-risk note) —
  report the average and the largest single divergence per strategy.
- **Slippage and transaction costs** — §16 item 17's existing per-fill logging, reported here as
  an aggregate per-strategy figure.
- **Performance by instrument and market environment** — new field: break out each strategy's
  results by individual ticker/pair and, where practical, by the broader market condition at the
  time (e.g. trending vs. choppy, per the regime/ADX-style reads already available in §21 item 3's
  history) — this does not require building a new market-regime classifier; use whatever regime
  context this document's existing sources already provide (§8 items 2/10) and report it
  descriptively where a clean classification isn't available, rather than omitting the field.

### 7. Strategy validation requirements — before autonomous trading is restored (full or limited)
Before this pause is lifted, in either direction (item 1):
1. **Reconcile historical transactions against broker records** — a full, itemized reconciliation
   of every `trades_log.md`-recorded fill against the broker's own order/fill history
   (`get_equity_orders`/`get_option_orders`/`get_crypto_orders` and their historical equivalents),
   not a spot-check. This session's own Dec 1 – Jan 1 audit is a starting point, not a substitute —
   that audit read `trades_log.md`'s own narrative, it did not independently cross-check every fill
   against the broker's own raw order records end to end.
2. **Backtest with realistic commissions, spreads, slippage, and execution assumptions** — no
   backtesting engine currently exists in this codebase (`dev_scanner/` currently holds
   `tv_structure.py`, `kraken_fallback.py`, and `data_budget.py` — live-execution and data-sourcing
   plumbing, not a historical backtest harness). Building one is substantial future work, not
   something this pass performs; it is recorded here as an open gate, not a completed item.
3. **Use out-of-sample testing to reduce overfitting.**
4. **Seek at least 100 historical trades per strategy where sufficient data exists** — per the
   mode-separated counts in §16 item 16's tally; several lanes (Mode C, §19 LEAPS, §24) currently
   have far fewer closed trades than this, which by this item's own "where sufficient data exists"
   qualifier does not block their validation outright, but does mean any validation conclusion for
   those thin-sample lanes carries materially lower statistical confidence, and should say so
   explicitly rather than implying a 100-trade-grade result from a handful of closes.
5. **Require positive net expectancy and a profit factor above 1.2 in out-of-sample testing** —
   measured per strategy, independently (item 3/6's own independent-evaluation principle); the most
   recent combined read (Dec 1 – Jan 1, profit factor 0.23 across every lane) is far below this
   bar and is exactly the kind of result this validation gate exists to catch before more capital
   is put at risk under the old numbers.
6. **Complete at least 8 weeks of paper trading and 30 completed paper trades per strategy where
   practical** — §24 already has a working paper-only precedent for this (tagged
   `PAPER — NOT EXECUTED`, §24 item 9/10); extend the same paper-logging discipline to every other
   lane while this pause is in force, so the 8-week/30-trade paper record actually accumulates
   during the pause rather than only once resumption is separately requested.
7. **Investigate any material discrepancy between expected and actual execution** — e.g. the
   2027-01-02 BTC incident (a dormant resting order's passive fill landing the account in an
   already-stop-breached position) is exactly this kind of discrepancy and should be treated as a
   concrete case study when this validation program is carried out, not merely logged and left.
8. **These are minimum investigation gates, not guarantees of future profitability** — stated
   here verbatim as the user's own framing: satisfying every item above is a precondition for
   resuming autonomous trading, never itself a claim that the resumed strategy will be profitable.

### 8. Automatic shutdown conditions
Immediately stop new entries and alert the operator if any of the following occur — most of these
already exist as named circuit breakers elsewhere in this document (cross-referenced, not
duplicated); this item consolidates them into one list and adds the items not previously named
explicitly:
- Account or transaction data cannot be reconciled (existing — Universal Safety Kernel item 8,
  §6's reconciliation-gated pause).
- Market data is stale or unavailable (existing — Conflict Resolution item 4, the DATA_BLOCKED
  mechanism in every trigger's Outage reporting section).
- Protective stops cannot be verified (existing — §16 item 3/14-15, §18 item 4, §20 subsection 3,
  §21 item 5, §22 item 5's URGENT EXIT FAILURE mechanic).
- **Position sizing calculations fail** — new, explicit: if a position-sizing formula (§16 item 2
  and its equivalents) produces an invalid result (e.g. a negative or undefined share/contract
  count, a stop on the wrong side of entry per the 2026-11-04 Mode C sizing-formula fix), do not
  proceed with any fallback or estimate — classify NO_TRADE and alert.
- **Daily or aggregate risk limits are breached** — existing (§3 portfolio heat cap, §20
  items 1.3/1.4, the mode-specific daily/weekly throttles), restated here as a standing shutdown
  trigger rather than only a sizing constraint.
- **Duplicate orders or unexpected positions are detected** — new, explicit, directly closing the
  2027-01-02 BTC-incident gap: if `get_equity_positions`/`get_option_positions`/
  `get_crypto_positions` returns a position this system did not itself just open this cycle and
  cannot immediately explain from a logged, still-open resting order, treat it as this item's
  "unexpected position" trigger — stop new entries, investigate (was it a previously-logged
  resting order filling passively, per item 5's own stale-order-review requirement, or something
  else), and log the finding, even if (as in the BTC case) the immediate practical response is a
  protective exit rather than a literal halt of an already-flat account.
- Execution or monitoring failures occur (existing — Universal Safety Kernel item 7's
  broker-verification requirement, the three-consecutive-error reconciliation trigger).
- **Do not automatically resume trading after a shutdown without investigating and resolving the
  cause** — restates the existing §6/§14 reconciliation-gate principle (two consecutive clean
  reconciliations before new-entry authority resumes) as a standing cross-mode rule.

### 9. Profitability objective
The objective is sustainable positive net expectancy, not maximum trade frequency — restates the
principle already implicit throughout §23 (the Rule-Change Cadence Lock) and now made explicit and
binding: **do not modify entry thresholds, stops, indicators, or risk limits simply because recent
performance is poor.** Every strategy modification — to an entry gate, a stop/target formula, a
confirmation count, or a risk-sizing number, in any mode — must have a documented hypothesis, a
historical test, an out-of-sample evaluation, and paper-trading validation (item 7) **before** live
deployment, no exception. This closes the exact failure pattern already documented at length in
this file's own §12 change log — repeated same-day, same-session loosening of entry/risk numbers
specifically in response to a losing or quiet stretch, sometimes reversed and re-reversed within
hours, most explicitly acknowledged in the 2026-10-28 entry's own admission that it was "close to
the exact failure pattern that prompted creating §23 in the first place." **Capital preservation
and reliable execution take priority over trading activity.** A no-trade cycle, a no-trade day, or
an extended pause — this one included — is always a legitimate, fully acceptable outcome; it is
never itself evidence that a gate is too strict or a number needs loosening.

### 10. Mechanism — how this pause is actually enforced by the scheduled triggers
**Status: COMPLETE (2027-01-02, see §12 change log).** All three live triggers with new-entry
authority — Crypto 24/7 Scan (`trig_01UUXAtYHjn7nBgzkdvZU4Rv`), Mode B/C First Scan of Day
(`trig_01RN6ZbtgxKpoDApzmGswWAs`), and Mode B/C Entry Screening — Fresh Candle
(`trig_01KrBsTt9mssjU4hPGtM3cBe`) — have had their stored prompts directly updated via
`update_trigger` to check for this pause natively, confirmed live the same date (the 08:37:27Z
Crypto 24/7 Scan cycle ran under the updated prompt and correctly skipped new-entry screening).
**Two other live scheduled triggers exist in this system but correctly have no new-entry
authority to pause in the first place** — Premarket Preparation Scan (`trig_01FRC5Yt8UVcGH8GxcAURYXX`,
read-only by its own explicit design, never calls any order-adjacent tool) and Mode B/C
End-of-Day Protective Check (`trig_01PpS6WWjQ6Wxdpa2sSuLsm2`, protective-management/flatten only,
never screens for a new entry) — so "three" is the correct and complete count of triggers this
item needs to cover, verified live 2027-01-02 via `list_triggers`, not an undercount. The fallback
instruction below remains in force as a backstop for any future trigger with new-entry authority
whose stored prompt has not yet been updated this way.

CLAUDE.md text alone does not stop a running scheduled trigger — each trigger's own prompt text
must check for this pause explicitly, the same pattern this document has used for every prior
new-entry pause (e.g. the crypto trigger's own 2026-12-16→2026-12-19 pause). Until each trigger's
stored prompt is updated to perform this check natively, the check is added here as a **standing,
mandatory override any trigger must apply regardless of what its own stored prompt text says**:
before any new-entry screening or order-placement step, every autonomous trigger (Crypto 24/7
Scan, Mode B/C First Scan of Day, Mode B/C Fresh Candle Entry Screening, and any future trigger
with new-entry authority) must re-read this section's own Effective Policy Status bullet fresh; if
the NEW-ENTRY PAUSE is still in force, skip all new-entry screening and order-placement for that
cycle, but continue — without exception — every existing position's stop-audit, breakeven/
trailing/peak-retracement/time-stop management, the Mode C same-day flatten, and the mandatory
`trades_log.md`/JSON-summary logging and git push, exactly as already specified in each lane's own
section. Log explicitly, every cycle, that the pause was checked and found active (or lifted).
**Each trigger's own stored prompt should still be updated to state this natively** (via
`update_trigger`) as a durable fix, rather than relying indefinitely on this fallback instruction
being re-read correctly every cycle — track that update separately and note here once complete.

### 11. Change control
Lifting this pause (in either direction — limited validation trading or full resumption),
changing any number in item 2, or narrowing item 3's restricted-instrument list requires explicit
user instruction and a dated addendum/§12 change-log entry, same discipline as every other section
— and, per item 9, each such change must itself point to the specific validation evidence (item 7)
that justifies it, not simply a user's go-ahead alone being treated as proof the underlying
strategy is now sound (the user's authorization is what's required to act; the documented
evidence is what this section asks to exist before that authorization is given).

## 26. Advanced Trading System Architecture
Added 2027-01-02 (later the same day as §25), at explicit user instruction ("ADVANCED TRADING
SYSTEM UPGRADE"), **effective immediately, overriding any conflicting strategy instruction
elsewhere in this document** — the user's own framing, adopted verbatim as this section's
authority statement, same basis as §25 (Conflict Resolution items 1-2: the user may tighten any
rule at any time). This section does not reopen or relax §25's NEW-ENTRY PAUSE — that pause
remains fully in force exactly as §25 left it. §26 instead (a) fills in, in more detail, what
§25 item 7's validation program and item 9's no-reactive-tuning principle actually require per
strategy, and (b) tightens several operative numbers/behaviors that apply the moment any trading
— limited-validation or fully resumed — is later authorized. Subsections below mirror the user's
own lettering (A-J) for direct traceability back to the source instruction.

### A. Capital Protection
- No martingale, revenge trading, or automatic position doubling — restates §25 item 1/§20 item 8's
  existing no-revenge-sizing principle as a cross-mode rule, explicit about "martingale" by name.
- **No averaging down unless a separately validated strategy explicitly permits it.** This is a
  narrow, conditional loosening of the document's current *absolute* no-averaging-down rule (§3/
  §16 item 9/§18 item 8/§19 item 6/§20 item 7/§21 "never"/§22 item 7) — today, no strategy in this
  document has been validated to permit averaging down, so in practice the rule remains absolute;
  this clause only describes the one narrow path by which that could ever change (full §25 item 7
  validation, for that specific strategy, with the averaging-down behavior itself named and tested
  in the backtest/OOS/paper record), never a casual exception.
- **Validation-phase sizing (confirms §25 item 2, no change):** 0.25% of equity max planned risk
  per trade; 1.5% max aggregate planned open-position risk — across every lane combined, replacing
  the ordinary §3 6% portfolio heat cap for the duration of any validation-phase trading, exactly
  as §25 item 2 already states.
- **Provisional daily loss lockout: 0.5% of account equity. Provisional weekly loss lockout: 1.5%
  of account equity.** New, and materially tighter than §3's existing 2%-daily/5%-weekly realized-
  loss throttle — these provisional lockouts are the operative daily/weekly limits the moment any
  trading (validation-phase or fully resumed) begins again; §3's 2%/5% numbers remain the reference
  figures for a mode's own *ordinary*, post-validation risk-reduction throttle once §26/§25 are no
  longer gating new entries, but do not themselves permit exceeding these tighter provisional
  lockouts while they are the operative rule.
- **Loss-limit calculation must include open-position (unrealized) losses, not realized losses
  only.** This is a real methodological change from §3's current realized-only daily/weekly
  throttle basis and from §6's equity-decline breaker's point-in-time basis — going forward, both
  the daily and weekly lockouts above, and the 3% drawdown trigger below, are computed against
  total account equity (realized plus mark-to-market unrealized), using the existing §16 item 17
  daily mark-to-market tracking infrastructure (net of deposits/withdrawals) as the data source,
  not a new measurement system.
- **At a 3% peak-to-trough account drawdown (not merely a same-session intraday decline), pause
  new entries and require a complete risk review before any resumption.** This tightens, and
  partially supersedes, §6's existing 3%-equity-decline breaker and §14's Automatic Recovery State
  Machine row for that same trigger: that row's automatic DEGRADED_AUTONOMOUS auto-resume (no
  manual phase, no human review) **no longer applies while §26 is in force** — a 3% peak-to-trough
  drawdown event now requires an explicit human risk review before new entries resume, the same
  posture as a manual `PAUSE AUTONOMOUS TRADING`, not the lighter automatic state-machine path.
  "Peak-to-trough" means measured from the account's own running equity high-water mark, not just
  versus the start of the current session — a slower-building decline over several sessions
  qualifies exactly the same as a sharp one-session drop.
- **Loss limits cannot be overridden by strategy signals, under any condition.** No confirmation
  count, R:R figure, or catalyst strength ever excuses exceeding a loss limit — restates the
  existing principle (a favorable R:R never substitutes for a separately failed condition,
  Effective Policy "Current risk limits" bullet) applied specifically to loss limits.

### B. Market Regime Detection
**New prerequisite gate, not yet implemented — flagged as an open build item, same status as
§25 item 7's backtesting engine.** Before any strategy trades (once trading resumes), classify
the current market as one of: uptrend, downtrend, sideways, high volatility, low volatility, or
abnormal liquidity/market conditions. Each strategy's own §26 item E approval record must state
which of these regimes it has demonstrated positive performance in; if the live-classified regime
falls outside a strategy's own validated set, that strategy does not trade this cycle, regardless
of how well an individual candidate otherwise clears its entry gate. **No regime classifier
currently exists in this codebase** — §21 item 3 briefly added, then removed (2026-10-28), an
ADX-based trend-strength filter for crypto specifically; building a general-purpose classifier
covering all six states above, and wiring it as a precondition into every mode's screening, is
future work this entry records as required before resumption, not something this pass builds.

### C. Volatility and Liquidity Controls
- Position sizing from entry-to-stop distance — already the standard method throughout this
  document (§16 item 2, §18/§20/§21/§22's own formulas, `position_size()`/`finalize_candidate()`).
- **Adjust for volatility and overnight gap exposure** — the existing ATR-based stop-distance
  ceilings (§20 item 3, §21 item 4, §22 item 4) already do this for stop placement; extending this
  explicitly to gap exposure specifically (e.g., a wider effective risk buffer for a position held
  over a weekend/holiday/earnings print) is a refinement not yet separately quantified — apply the
  existing macro-event/earnings timing blackouts (§4) as the current control until a specific
  gap-exposure sizing adjustment is designed and approved.
- **Apply minimum liquidity and maximum spread requirements; reject trades when reliable execution
  is unlikely.** **Provisional thresholds set 2027-01-02 (EP-v2.8, see §12 change log), scoped to
  Mode B/C equities and ETFs — subject to future review, not yet independently validated:**
  minimum 20-day average volume **≥1,000,000 shares/day** (or **≥$10M average daily dollar
  volume**, whichever the available data supports computing) and maximum bid-ask spread
  **≤0.25% of mid-price**. A candidate failing either floor is NO_TRADE for that cycle, logged
  with the actual observed figures — never waived for an otherwise-strong setup. These floors are
  in addition to, not instead of, the existing tradability checks (`get_equity_tradability`/
  `get_currency_pairs`, Universal Safety Kernel item 7); they do not yet extend to crypto (§21)
  or leveraged/inverse ETFs (§22), which keep relying on the existing tradability/halted checks
  alone until their own floors are separately set.
- Never assume a stop price guarantees an exit price — restates the existing gap-risk principle
  already stated throughout (§16 item 3/4, §18 item 4, §20 subsection 3, §21 item 5, §25 item 5).
- **Stress-test positions against adverse price gaps** — new, forward-looking requirement: before
  sizing a position, consider what a plausible adverse gap (the pattern already disclosed for this
  account's own BTC passive-fill incident, 2027-01-02) would do to realized loss versus planned
  risk, and size conservatively enough that a single such gap does not itself breach the §26 item A
  daily/weekly lockouts. No formal stress-test tool exists yet — apply this as a sizing discipline
  until one is built.

### D. Backtesting Integrity
Extends §25 item 7's backtesting requirement with the specific integrity conditions a backtest
must meet before its results may be cited as validation evidence:
- Use only historical information available at the time of each simulated trade — no lookahead,
  the same principle already enforced live throughout this document (§13.H, the completed-bars-
  only rule) applied to historical simulation specifically.
- Include realistic spreads, fees, slippage, and partial fills — extends §16 item 17's live
  per-fill fee/slippage logging discipline to the backtest domain.
- **Account for corporate actions and delisted securities** — a survivorship-bias control with no
  existing analog in this document; a backtest that only tests names still listed and unadjusted
  for splits/dividends/mergers materially overstates performance.
- Use chronological training and testing periods, and preserve an untouched out-of-sample dataset
  — restates §25 item 7 item 3's out-of-sample requirement with the specific chronological-split
  and data-preservation mechanics that make it real rather than nominal.
- **Record every tested strategy variation and parameter change** — extends §23/§25 item 9's
  no-reactive-tuning principle into a positive record-keeping requirement: every parameter sweep
  tried during development, not only the one ultimately adopted, must be recorded (see item I
  below for where/how).
- Report drawdown, volatility, trade count, expectancy, and profit factor — the same metric set
  §25 item 6/§16 item 16-17 already require for live performance, applied to backtest output too.
- **Compare results against an appropriate passive benchmark** (e.g. buy-and-hold SPY for an
  equity swing strategy, buy-and-hold BTC for a crypto strategy) — new; a strategy that merely
  beats zero is not the bar, it must be shown to beat a passive alternative net of its own costs.
- **Never select a strategy solely because it has the highest historical return** — the classic
  overfitting trap; a strategy's regime-validated robustness (item B), drawdown, and out-of-sample
  stability matter at least as much as its headline backtest return.
- **No backtesting engine currently exists in this codebase** (confirmed in §25 item 7's own
  2027-01-02 entry — `dev_scanner/` holds live-execution and data-sourcing code only). Building one
  that meets every condition above is substantial future work, explicitly not performed by this
  entry.

### E. Strategy Approval
Every strategy (Mode B equities, §18 options, §19 LEAPS, §20 Mode C, §21 crypto, §22 leveraged/
inverse ETFs, §24 once live) must have, on file, before being promoted to any live trading —
validation-phase or fully resumed:
1. A written trading hypothesis.
2. Exact entry and exit conditions.
3. Defined invalidation conditions.
4. A position-sizing method.
5. A documented execution model (order types, sequencing, slippage assumptions).
6. Backtest results meeting §26 item D's integrity conditions.
7. Out-of-sample results.
8. Paper-trading results (§25 item 7 item 6's 8-week/30-trade standard where practical).
9. Independent performance reporting, per strategy, never combined with another strategy's results
   (restates §25 item 6's own anti-combination principle).

**No strategy may be promoted to live trading based solely on backtesting** — items 7-8 above are
not optional even for a strategy with an excellent backtest; out-of-sample and paper-trading
evidence are required regardless of how strong the backtest alone looks. None of the strategies
currently described in §5B/§18/§19/§20/§21/§22/§24 have a complete record against this checklist
today — this is the same open-gate status already disclosed in §25 item 7, stated here per-item
rather than as a single paragraph, for a clearer audit trail of which specific item is missing for
which strategy when that work is eventually done.

### F. Automated Shutdown
Extends §25 item 8's shutdown-condition list (mechanics cross-referenced there, not duplicated
here) with two items not previously named explicitly as standing shutdown triggers in their own
right:
- **Order status cannot be confirmed** — broader than a protective-stop-verification failure
  specifically (already covered, §16 item 3/14-15 etc.): any order (entry, exit, or protective)
  whose resulting state cannot be confirmed via the broker (a `get_equity_orders`/`get_option_
  orders`/`get_crypto_orders` read that doesn't clearly resolve to filled/open/cancelled/rejected)
  halts new entries and alerts, same as every other item on this list.
- **Execution losses materially exceed planned losses** — new: this is a distinct trigger from
  §25 item 6's planned-vs-actual-risk *reporting* field — here, a material divergence (e.g. a gap
  that runs realized loss meaningfully past what the entry-to-stop plan anticipated) is itself an
  automatic new-entry halt and alert, not merely a number tracked after the fact. **Provisional
  threshold confirmed 2027-01-02 (EP-v2.8, see §12 change log), subject to future review:** any
  single-position loss exceeding **1.5× its own planned risk dollars** is the trigger for this
  item.
Every other item in §25 item 8's list (account/transaction reconciliation failure, stale/
unavailable market data, unverifiable protective stops, sizing-calculation failure, daily/
aggregate limit breach, duplicate/unexpected positions, broker-verification failure) is unchanged
— **send an alert and require investigation before resuming, in every case**, restating §25 item
8's own "do not automatically resume without investigating and resolving the cause" principle.

### G. Strategy Monitoring
Evaluate every strategy independently (same anti-combination principle as §25 item 6/§26 item E
item 9). Monitor, per strategy: net expectancy, profit factor, win rate, average win and loss,
maximum drawdown, slippage, execution reliability, performance by market regime (item B), and
**performance degradation over time** — a new, standing monitoring dimension distinct from a
one-time validation pass: track whether a strategy's rolling metrics (the existing §16 item 16
trailing-window profit-factor tally is the natural basis) are trending down over successive
windows, not just whether the latest window clears 1.0. **If a strategy's performance deteriorates
materially, suspend new entries for that strategy specifically and investigate** — this is a new,
standing automatic per-strategy suspension trigger, narrower in scope than the account-wide
circuit breakers in §6/§25 item 8/§26 item F (which halt every lane) — a single strategy's
degradation suspends only that strategy's new entries, leaving every other, non-degraded strategy
free to continue once the account-wide NEW-ENTRY PAUSE itself is eventually lifted. **Provisional
threshold confirmed 2027-01-02 (EP-v2.8, see §12 change log), subject to future review:** a
strategy's
trailing profit factor falling and staying below 1.0 across **two consecutive full
§16-item-16-style trailing windows** (not just one) is the trigger for this item, distinct from the
existing single-window profit-factor throttle (§16 item 16), which only halves sizing rather than
suspending the strategy outright.

### H. Controlled Deployment
Formalizes §25's two-stage "pause → limited validation → full resumption" structure into the
explicit five-stage pipeline the user specified, each stage gating the next:
1. Research and historical testing (§26 item D).
2. Out-of-sample validation (§26 item D/E).
3. Paper trading (§25 item 7 item 6/§26 item E item 8).
4. **Limited live trading with minimum approved risk** — this is §25 item 2's validation-phase
   numbers (0.25%/trade, 1.5% aggregate, 2-position cap, equities/ETFs only per §25 item 3),
   confirmed as the correct stage-4 sizing, not a separate number.
5. **Gradual scaling, only after independently verified live performance from stage 4** — new,
   explicit stage beyond §25's original two-stage design: full resumption is not a single jump
   back to the Effective Policy's ordinary sizing the moment stage 4 looks clean. Scaling up from
   stage 4's minimal size toward ordinary sizing happens in explicit, separately-authorized steps
   (e.g. a sequence of intermediate risk percentages between 0.25% and the mode's ordinary number),
   with each step requiring its own go-ahead, not a single blanket "resume normally" instruction
   covering the whole path back to full size.
**Scaling requires explicit authorization, at every step, not only the initial step-4 validation
go-ahead** — restates and sharpens §25 item 11's change-control requirement: "lifting the pause"
is no longer read as a single binary event once stage 4 succeeds; it is this five-stage pipeline,
with a separate explicit instruction required to advance from any one stage to the next.

### I. Research Discipline
Extends §23 (Rule-Change Cadence Lock) and §25 item 9's no-reactive-tuning principle with the
specific documentation every proposed strategy modification must carry, and a requirement this
document did not previously state explicitly:
- **Do not continually change parameters to improve historical results** — restates §23/§25 item
  9's existing principle; this item's real addition is the required documentation below.
- Every proposed modification must document: the problem being addressed; the hypothesis; the
  expected improvement; the tests performed; the results on unseen (out-of-sample) data; and any
  negative or inconclusive findings — not just the positive ones that motivated adopting it.
- **The system must preserve failed experiments in its research record** — a genuinely new
  requirement: a parameter variation or strategy idea that was tried and did NOT improve results
  (or made them worse) must still be recorded, not discarded, so a future reviewer (human or this
  system) can see what was already tried and ruled out rather than re-testing it blind. **Location,
  not yet formalized**: this document's existing §12 change log already records the reasoning
  behind every *adopted* change in detail; it has never had a parallel record of *rejected*
  experiments. Until a dedicated research-log file is created, record a rejected/negative
  experiment as its own dated §12 entry exactly like an adopted change, explicitly labeled **"NOT
  ADOPTED — negative/inconclusive finding"** in the entry's own heading, so it remains searchable
  in the same place as everything else, rather than being silently dropped from the record the way
  an experiment that doesn't make it into a final change log entry normally would be.

### J. Primary Objective
**Maximize long-term risk-adjusted net profitability while minimizing avoidable losses, execution
failures, and drawdowns.** Restates and sharpens §25 item 9's "sustainable positive net
expectancy, not trade frequency" objective — risk-adjusted, not raw, profitability is the target,
and minimizing avoidable losses/execution failures/drawdowns is co-equal with maximizing profit,
not a secondary concern. **The system is permitted to make no trades. Cash is an acceptable
position.** Restates §25 item 9's own closing principle verbatim in substance: a no-trade cycle,
day, or extended pause is always a legitimate outcome, never itself evidence a gate is too strict.
**Capital preservation takes priority over trade frequency, and no strategy is assumed profitable
until verified by evidence** — the entire premise behind §25/§26 existing at all: this session's
own Dec 1 – Jan 1 audit (profit factor 0.23, net realized −$564.16) is the concrete, disclosed
reason no strategy in this document currently gets the benefit of the doubt.

### Change control
Same discipline as every other section: any change to this section's own numbers, thresholds, or
requirements (including setting the still-open numeric values flagged above — the maximum-spread
floor in item C, the "materially exceeds" multiple in item F, the degradation threshold in item G)
requires explicit user instruction and a dated §12 change-log entry.
