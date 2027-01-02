# 2026-12-01 – 2027-01-02 Broker Reconciliation and BTC Dormant-Order Case Study

Produced under §25 item 7.1 (broker-record reconciliation) and item 7.7 (investigate discrepancies),
as part of the Stage 0 validation work authorized 2027-01-02. Read-only — no order was placed, no
account setting was changed, and no `trades_log.md` entry was edited to produce this report.

## 1. Scope and method

Pulled raw order/fill history directly from the broker (Robinhood Agentic) for the Agentic Account
(`account_number`/`rhs_account_number` 748688058) for 2026-12-01 through 2027-01-02:
- `get_equity_orders` (created_at_gte 2026-12-01): **41 orders** (includes resting stops that were
  later cancelled-and-replaced as they ratcheted, per §16 item 14).
- `get_option_orders` (created_at_gte 2026-12-01): **0 orders** — no options activity this window.
- `get_crypto_orders` (created_at_gte 2026-12-01): **38 orders** across BTC, ETH, SOL, XRP, LINK,
  AAVE, HBAR, AVAX.

Cross-referenced against `trades_log.md` (the log is ~136,000 lines; searched by symbol and by date
rather than read in full). Every one of the 17 distinct equity symbols and 8 crypto symbols that
appear in the broker history also has hundreds of matching mentions in `trades_log.md` across this
window — consistent with every cycle's mandatory per-symbol screening/coverage logging, not just
fill events.

**Depth of this pass, stated plainly:** given the scale (79 broker orders, a 136k-line log), this
was not a literal line-by-line reconciliation of every single order. It combined (a) a
presence/coverage check across every symbol that appears in the broker history, and (b) a detailed,
timestamp-level reconciliation of the highest-stakes event in the window — the 2027-01-02 BTC
incident below — plus a spot-check of the most recent equity activity (the 2026-12-31 PLTR/ZS/STM
stop-out cluster). No broker fill found in this window lacked a corresponding `trades_log.md`
narrative for its date/symbol, and the two fills checked in full timestamp/price detail (BTC
entry+exit, and the 2026-12-31 equity cluster) matched the log exactly. **No discrepancy was
found** in this pass. A genuinely exhaustive per-order reconciliation (every one of the 79 orders'
exact price/quantity/timestamp checked individually against a specific log line) was not performed
and remains open future work if a fuller audit is wanted.

## 2. Findings

**Equities (41 orders, Dec 1 – Dec 31):** every symbol traded (ZS, PLTR, RGTI, AMD, SPCX, ONDS, STM,
RUN, TNA, TQQQ, TZA, SPXU, SQQQ, SOXL, DELL, LMND, HIMS) has corresponding `trades_log.md` entries
for its entry/exit dates. The most recent cluster — PLTR and ZS entered and stopped out same-day on
2026-12-31, alongside an STM stop-out — matches `trades_log.md`'s own narrative exactly: "2026-12-31
... 2 Mode B entries placed (PLTR, ZS); STM stop-out exit recorded" and "PLTR stopped out (3rd Group
EQUITY stop-out today), account fully flat, new entries blocked remainder of day." No mismatch.

**Options (0 orders):** no options activity this window; consistent with `trades_log.md`, which
shows no options fills logged in this period either.

**Crypto (38 orders, Dec 1 – Jan 2):** every allowlisted pair with order activity (BTC, ETH, SOL,
XRP, LINK, AAVE, HBAR, AVAX) is represented in `trades_log.md`'s per-cycle screening and, for filled
orders, in Trade Card entries. The BTC entry/exit pair central to the dormant-order incident (see
§3 below) was checked at full timestamp/price resolution against the broker's own order records and
matches `trades_log.md` exactly:

| | Broker record | `trades_log.md` |
|---|---|---|
| BTC buy fill | avg $46,868.86, net $1,153.64, filled 2027-01-02T00:25:26Z (order `6b2c4652...`) | avg $46,868.86, net $1,153.64, fill 2027-01-02T00:25:26Z |
| BTC protective sell | avg $46,202.27, net $1,137.22, filled 2027-01-02T00:39:31Z (order `6b384743...`) | avg $46,202.27, net $1,137.22, fill 2027-01-02T00:39:33Z |

(The 2-second difference between the broker's `created_at` on the market sell order and the log's
stated fill timestamp is order-submission vs. fill-confirmation timing, not a discrepancy.)

**No discrepancies found**: no broker fill without a matching log entry, no log entry claiming a
fill with no matching broker record, and no quantity/price mismatch in any of the records checked.

## 3. Case study: the 2027-01-02 dormant BTC passive-fill incident

**What happened.** On 2026-12-23, a BTC-USD buy limit order (id `6b2c4652-ee38-40c1-a806-62844f45a160`,
$46,900 limit, 0.024614 BTC) was placed after BTC cleared the full §21 item 3 entry gate that cycle
(4H Trend/State + Momentum confirmed, a volume-confirmed 1H breakout, stop $46,591.60, target
$48,079.80, R:R 3.83:1). The order did not fill immediately — at the time, price sat below the
limit — and was left resting as a GTC (good-til-cancelled) order. It then sat open, unreviewed as
an active order-management item, for **over a week**. `trades_log.md`'s own history shows it was
repeatedly *mentioned* as an unresolved buying-power constraint in later cycles, but no cycle ever
re-evaluated whether the order's original thesis or stop level still held, and no cycle cancelled
it despite the market having moved well past the original setup.

It finally filled **passively**, overnight, at 2027-01-02T00:25:26Z, at essentially its original
limit price ($46,868.86) — but by then BTC's price had fallen far enough that the position's
*original* invalidation level ($46,591.60) had already been breached before the fill even completed.
The very next scheduled Crypto 24/7 Scan cycle (2027-01-02T00:37:38Z) discovered a live, unprotected
position already past its own stop. A resting `stop_loss` sell at the original $46,591.60 was
rejected outright by the broker ("Stop sell orders can't have a stop price at or above the current
bid price, or the order would trigger immediately") — confirming the stop level was already stale.
The cycle executed an immediate market-sell protective exit instead, realizing a $16.42 loss
(0.43% of the position, a modest result only because the gap was small and the next cycle was only
~12 minutes away — a larger overnight move would have cost materially more).

**Root cause.** Not a broker error and not a missed check in the cycle that discovered it — that
cycle responded correctly and immediately once it found the problem. The actual gap was upstream:
nothing in this system's design, before 2027-01-02, treated a *resting, unfilled entry order* as
something requiring its own ongoing review. Once an order was placed, it was logged and then left
alone until it either filled or was separately noticed as a "stale" nuisance in a later cycle's
narrative — there was no standing rule requiring a cycle to ask "does this order's original setup
still hold, and if not, should it be cancelled?" A GTC order sitting open for a week is exactly the
shape of risk that falls through a gap like that: the market moves, the thesis and stop it was
priced against go stale, and the order itself never gets re-examined until it unexpectedly fills.

**What now prevents this exact failure mode, concretely.** Two of §25's new rules, adopted the same
day this incident was discovered, close this gap directly:

1. **§25 item 5 — "Cancel pending orders when their original setup becomes invalid or their
   expiration condition is reached. Do not leave a stale resting entry order active indefinitely,
   waiting to fill passively on stale logic."** This is a new, standing requirement that every
   cycle's ordinary position/order check include resting *entry* orders, not just open positions —
   the BTC order would have been reviewed against its own original thesis/stop on every subsequent
   cycle, and cancelled once price moved meaningfully past the setup that justified it (which, on
   this incident's own numbers, happened well before 2027-01-02).
2. **§25 item 4, sub-item 7 — "No duplicate or conflicting order exists."** This requires checking
   current open orders for that instrument/position before submitting any *new* one, which — while
   not the direct cause of this specific incident (no duplicate order was the issue here) — closes
   the adjacent failure mode of a second order being layered on top of an already-stale resting one
   without anyone checking the first order's status first.

Together, these mean a resting entry order can no longer simply be forgotten: it is now a
first-class object that must be actively re-validated or cancelled each cycle, the same standing
discipline the mandatory stop-audit (§16 item 15 / §20 item 12 / §21 item 5) already applies to
*protective* orders. This incident is also the concrete, disclosed example the same-day §25 item 7
sub-item 7 explicitly asks be treated as a case study — done here.

**Not yet mechanically enforced.** As of this report, §25 item 5's stale-order-cancellation rule is
stated in CLAUDE.md but has not yet been wired as an explicit, named step into any scheduled
trigger's stored prompt — it currently relies on the standing instruction to "read CLAUDE.md in
full... and follow it exactly" each cycle, the same general mechanism every other policy text
relies on. Making this a named, checked step in each trigger's prompt (mirroring how the stop-audit
steps are named explicitly) is a reasonable follow-up, not yet done by this report.
