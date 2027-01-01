# Watchlist

Source: TradingView — https://www.tradingview.com/watchlists/190302653/
Imported: 2026-08-13

This is a **candidate ticker pool**, not a pre-approved trading list. Per `CLAUDE.md` Section 2
("Do not hard-code a ticker list"), every symbol below still requires independent, current LUC/FTA
verification and a verified catalyst before it can appear on a Trade Card. Inclusion here means
"eligible to be checked," not "eligible to be bought."

## Eligible candidate pool
(long common stocks / non-leveraged ETFs — matches Section 2 instrument rules)

TTD, ONDS, RKLB, AMD, TSLA, IREN, AMZN, SHOP, LMND, PATH, ARKG, NFLX, RGTI, AAPL, VRT, PLAB, HIMS,
GOOG, RUN, MU, RDW, ASTS, KTOS, AVA, STM, SPY, DUOL, PLTR, OSCR, QQQ, NVDA, OKLO, ZETA, HOOD, TEM,
AVAV, TSM, NOW, ORCL, PURR, BMNR, CVX, KEEL, DRAM, DELL, UBER, HPE, NBIS, CRWV, ZS, SOFI, FIG, GDX,
IGV, CRCL, CBRS, GLD, SLV, PGY, IWM, TPST, INTC, VST, BE, DIS, IBIT, ETHA, CORZ, CAI, AMDG, SE,
SPCX, LLY, XLI, ANT, CHIP

**Note on prioritizing IGV/HOOD/SOFI (2026-11-10):** user asked to prioritize independent evaluation
of these three on normal scan cycles, after sharing a "Monday Q&A + Charts - November 09" investment-
group call transcript — **context per §9, never a signal**; the call's trade framing (call spreads,
specific price levels, a Jensen Huang/Chinese-spy allegation) carries no weight here and was not
copied into any gate check. Independently re-verified same day via fresh `analyze_structure_batch`
(1D/60), `get_news`, the LUC Buy Zones sheet, and live option chains/quotes — not the call's own
numbers:
- **IGV**: mixed consensus (1D bullish but overextended, `setup: null`, no computable stop; 60m
  bearish real setup but R:R 0.16:1, far below the 1.3:1 floor). Not LUC-covered. Already tracked in
  `near_miss_queue.md` (both legs blocked) and as this account's one open position (§18-provisional,
  2027-03-19 $110 call, stop $4.08 vs. mark $4.35, not breached).
- **HOOD**: mixed consensus (60m bearish strong, real setup R:R 0.98:1 — fails floor; 1D bullish
  moderate but overextended, no computable stop). LUC not color-confirmed (sheet text has no cell
  colors; price-threshold inference only, not relied on). Catalyst mixed, not clean: a real dated
  legal/regulatory headwind (California court curbing Kalshi sports contracts, 2026-11-09) alongside
  positive expansion news (UK IPO access, 2026-11-10) — net ambiguous, not a clearing catalyst either
  way. Option economics checked for completeness (12/18 exp, 38 DTE, fits §18): $90C delta 0.34,
  mark $3.45, OI 4,238 (liquid); $95C delta 0.25, mark $2.24, OI 3,921. Liquidity is real but moot —
  no qualifying technical/catalyst clear exists to size a trade against.
- **SOFI**: aligned_bearish structurally (both legs), but no bearish catalyst survives independent
  checking — ARK bought $6.8M of SOFI same day (2026-11-10), Truist raised its PT to $17 (2026-11-03,
  still Hold), Q3 revenue/EPS both rose — same invalidation basis already logged 2026-11-04 ("no
  bearish catalyst remains on file"). R:R also fails outright on both legs (0.35:1/0.55:1). $19C
  (12/18 exp) delta 0.17 (below the ~0.20 floor), mark $0.22, OI 14,898 — liquid and cheap, but moot
  for the same reason.

**None of the three clears any current CLAUDE.md gate for a real trade as of this check** — logged
as a prioritized re-evaluation, not a trade. §19 LEAPS (no hourly trigger required) was not a live
alternative for any of the three this cycle either, since IGV/HOOD/SOFI's blockers are catalyst/R:R-
level, not a missing hourly trigger. **Explicitly not adopted from the source call**: call spreads
(multi-leg, banned outright, §2/§18), DLLL (leveraged Dell ETF, not on the §22 allowlist, stays
excluded), and IREN using 2028+ LEAPS (outside §19's 9-12-month DTE window) — all research-only per
the user's own instruction, no CLAUDE.md change made or needed since each was already out of scope
under existing rules. No price level from the call was copied into any gate check; no new hard
filter was added; no trade was forced.

**Note on XLI:** added 2026-11-03 per explicit user instruction. Confirmed via
`get_equity_tradability`: **XLI** = State Street Industrial Select Sector SPDR ETF — active,
tradeable, individual-account tradable, fractional-tradable. Non-leveraged sector ETF, matches
§2 instrument rules. Not pre-approved — same as every other name in this pool, it still requires
full independent §5B Swing Entry Gate (or Bearish Mirror Gate) verification, including a current
catalyst/sector-tailwind/relative-strength driver, before it can appear on a Trade Card.

**Note on PGY:** added 2026-09-03 per user instruction, after a Slack community call (source:
"stockinvesting" channel, trader "J-Griff" — context per §9, never a signal) flagged a golden
cross. Independently deep-dive-verified same day (full technicals, Fibonacci, Elliott Wave,
volume, options chain) before adding — not added on the call's word alone. Findings at add time:
real 50-SMA/200-SMA golden cross confirmed, 7-consecutive-quarter earnings-beat streak (last beat
2026-07-30, +51% EPS surprise, next report ~2026-11-09), 4-of-6 §5B technical confirmations
(EMA/50-SMA/Fib-pullback-location/RSI all pass; volume does NOT confirm — today's bounce printed
below-average volume), MACD not yet confirming the bounce, near-term R:R marginal (~1.27:1 to the
recent high, needs a $24+ target for 1.5:1+). Verdict at add time: **OBSERVE, not yet a qualifying
entry** — watching for volume/MACD confirmation. Options chain checked (10/16 exp, 43 DTE, fits
§18): thin liquidity, wide spreads, only 1 contract affordable under the 6%-of-equity cap at this
account size — flagged as a real constraint, not a blocker. Same as every other name here: being
watched is not pre-approval — still needs full independent re-verification against current §5B on
whatever cycle actually proposes a trade.

**Note on GLD and SLV:** added 2026-08-28 per explicit user instruction ("put gold and silver on
for B" — Mode B). Confirmed via `get_equity_tradability` as real, active, individual-account
tradable instruments:
- **GLD** = SPDR Gold Trust (SPDR Gold Shares) — physically-backed, single-commodity, non-leveraged
  grantor trust. Structurally a "trust," not a registered ETF, but functionally the same for §2
  purposes (long, unleveraged, exchange-listed exposure to one commodity) — same treatment already
  extended to GDX (gold miners ETF). Not to be confused with any leveraged/inverse gold product
  (e.g. UGL, DGP), which would remain excluded per §2.
- **SLV** = iShares Silver Trust — same structure and treatment, silver instead of gold.
- **Not added, but also confirmed tradable if preferred later**: **IAU** (iShares Gold Trust,
  lower-expense-ratio gold alternative to GLD) and **SIVR** (abrdn Physical Silver Shares ETF,
  silver alternative to SLV). Flag if either should replace or supplement GLD/SLV.

Like every other name in this pool, GLD and SLV are **not pre-approved** — each still requires its
own independent §5B Swing Entry Gate verification (catalyst, 2-of-6 technical confirmations, valid
stop/reward-to-risk, daily-setup-plus-hourly-trigger) before either can appear on a Trade Card.
Direct physical/spot/futures gold or silver remain excluded (§2, futures/FX are not a permitted
instrument type at all, and this system has no order path for them regardless).

**Note on CVX and KEEL:** added 2026-08-13 per explicit user instruction. Both confirmed as real,
tradable Robinhood equity instruments (CVX = Chevron Corporation; KEEL = Keel Infrastructure Corp.
Common Stock — not to be confused with KEEX, a 2x leveraged ETF on KEEL, which is excluded per
Section 2's no-leveraged-ETF rule). KEEL also appears in LUC's "Stock Watchlist" section
(Bitcoin Mining + AI Data Storage + HPC) without buy-zone thresholds, so it currently falls under
the non-LUC-covered fallback in Section 2 rather than a GREEN/WHITE/RED rating. Neither has been
verified yet — same as everything else in this pool, both still require full LUC/FTA verification
and a catalyst before appearing on a Trade Card.

**Note on PURR:** listed on the source watchlist as `NASDAQ:PURR`. Resolved 2026-08-13 as a real,
tradable Robinhood equity instrument (added successfully to the synced "TradingView Pool"
watchlist via Robinhood MCP) — the earlier concern about mislabeling did not hold up. Still
requires full LUC/FTA verification and a catalyst per Section 2 before it can appear on a Trade
Card, same as everything else in the pool.

**Note on DRAM, DELL, UBER, HPE, NBIS, CRWV, ZS, SOFI, FIG:** added 2026-08-14 per explicit user
instruction, sourced from an investment-group market call the user shared as context (per §9,
used only as a starting pool — never a signal; every name here still needs its own independent
§5B verification same as everything else). All nine confirmed as real, tradable Robinhood
instruments via `search`:
- **DRAM** = Roundhill Memory ETF (non-leveraged, rule-permitted). Not to be confused with **RAM**
  (Roundhill T-REX 2X Long DRAM Daily Target ETF) or **RAML** (Leverage Shares 2X Long Memory
  Daily ETF) — both leveraged, both excluded per Section 2.
- **DELL** = Dell Technologies Inc. common stock. Not **DLLL** (2x leveraged), excluded.
- **UBER** = Uber Technologies, Inc. common stock. Not **UBEW** or **UBRL** (leveraged/derivative
  products on UBER), excluded.
- **HPE** = Hewlett Packard Enterprise Company common stock. Not **HPEL** (2x leveraged), excluded.
- **NBIS** = Nebius Group N.V. Class A common stock. Not **NEBX/NBIL/NBIZ/NBIG/NBIC** (all
  leveraged or inverse ETFs on NBIS), excluded.
- **CRWV** = CoreWeave, Inc. Class A common stock. The source material referred to this as "CORE"
  informally — CoreWeave's actual ticker is CRWV, not a literal "CORE" symbol. Not
  **CRWG/CORD/CRWU/CWVX/CRWX/CWY** (all leveraged, inverse, or derivative-income ETFs on CRWV),
  excluded.
- **ZS** = Zscaler, Inc. common stock. Single unambiguous match.
- **SOFI** = SoFi Technologies, Inc. common stock. Not **SOFX/SOFA/SOFC** (all 2x leveraged ETFs
  on SOFI), excluded.
- **FIG** = Figma, Inc. common stock. Not **FIGG** (2x leveraged), excluded.

None of these nine have been verified yet — same as everything else in this pool, all still
require full §5B (or §5A, for Mode A) verification and a catalyst before appearing on a Trade
Card. Two other ideas from the same source material — an IAU LEAPS call option and a CVX call
option — were excluded outright and never considered for this list, since §2 prohibits options
entirely regardless of setup quality.

**Note on GDX, IGV, CRCL, CBRS:** added 2026-08-17 per explicit user instruction, sourced from an
investment-group market call the user shared as context (per §9, context only — never a signal;
each still needs its own independent §5B verification). Confirmed via `search`:
- **GDX** = VanEck Gold Miners ETF (non-leveraged). Not **GDXU** (3x leveraged) or **GDXD** (3x
  inverse), excluded.
- **IGV** = iShares Expanded Tech-Software Sector ETF (non-leveraged). Single unambiguous match.
- **CRCL** = Circle Internet Group, Inc. common stock ("Circle" in the call notes). Single
  unambiguous match.
- **CBRS** = Cerebras Systems Inc. Class A common stock ("Cerebris" in the call notes — resolved
  to Cerebras). Not **CBRG/CBRX/CBRZ** (all leveraged/inverse ETFs on CBRS), excluded.

**TBT excluded, not added:** ProShares UltraShort 20+ Year Treasury — a 2x inverse ETF, prohibited
by §2.

## Excluded — instrument type not permitted (Section 2: no leveraged/inverse ETFs; crypto is a
narrow named exception, not this pool)
- Crypto pairs: ETHUSD, SOL, XRPUSD, LINK, BTCUSD, BTC.D, PYRUSDC — **note (2026-09-08):** §2's
  blanket crypto ban now has a narrow, separate exception — §21 (Crypto Trading Policy) permits
  spot BTC, ETH, SOL, XRP, and LINK specifically, under their own tighter sizing/stop rules. This
  watchlist pool is still equities/ETFs only; §21's crypto allowlist is managed directly in
  CLAUDE.md §21 itself, not here — do not add crypto pairs to this pool's "eligible candidate
  pool" section above, and do not treat this list's remaining crypto rows (or PYRUSDC, still
  fully excluded — not on §21's named list) as anything other than still-banned.
- Leveraged ETFs: SOXL (3x semiconductors), UCO (2x crude oil)
- Futures/FX (not a stock or ETF, not a permitted instrument at all): GOLD, USOIL, SILVER, USDJPY, US10Y

## Excluded — user call
- BLOK (ETF, crypto/blockchain-themed)
- CPER (commodity-linked ETF — copper)
- BMOOF (OTC-listed)

These three are rule-permitted instrument types (stock/ETF) but were excluded at the user's
discretion rather than by rule. Revisit if priorities change.

**Note on BMNR:** equity, crypto-adjacent (Bitmine Immersion Technologies). Rule-permitted as a
long common stock; included per explicit user instruction despite the crypto-adjacent theme.

**Note on IWM, TPST, INTC:** added 2026-09-25 per explicit user instruction, sourced from a
"Market Overview & Charts" investment-group call the user shared as context (per §9, used only as
a starting pool — never a signal; each still needs its own independent §5B/§18 verification before
appearing on a Trade Card). Confirmed via `search`/`get_equity_tradability`:
- **IWM** = iShares Russell 2000 ETF (non-leveraged, rule-permitted small-cap benchmark). Not to
  be confused with **TNA** (Direxion Daily Small Cap Bull 3X) or **TZA** (Direxion Daily Small Cap
  Bear 3X) — both leveraged/inverse, excluded per §2.
- **TPST** = Tempest Therapeutics, Inc. common stock (the call referred to it informally as
  "Tempest"). Tradable, individual-account tradable; fractional trading is position-closing-only
  and it is not all-day/extended-hours tradable — fine for a standard whole-share Tier-A entry
  during regular hours, just not eligible for a Tier-B fractional pilot (§15) or extended-hours
  order.
- **INTC** = Intel Corporation common stock. Not **INTW** (GraniteShares 2x Long INTC Daily),
  **LINT** (Direxion Daily INTC Bull 2X), **INT** (Corgi INTC 2x Daily), or **INYY** (YieldMax
  INTC Option Income Strategy ETF, a derivative-income product) — all excluded per §2/§18's
  single-leg-only instrument rules.

None of these three have been verified against §5B yet — same as everything else in this pool,
all still require full independent verification and a catalyst before appearing on a Trade Card.
The call's other names (IGV, IWM aside, TSLA, CRCL, INTC aside, ZETA, SOFI, HOOD, RKLB, GOOG) were
already on this list; two ideas from the call (a specific TSLA June 2027 LEAPS call and a CRCL
short put) were noted as context only, per §9 — a short (cash-secured) put is not a permitted §18
instrument (single-leg long calls/puts only) and was not adopted as a proposal.

**Note on VST:** added 2026-09-26 per explicit user instruction, after a screenshot of another
trader's options/shares portfolio was shared as context (per §9, never a signal — that trader's
own positions in VST 180C Jan 2027, IGV 110C Jan 2027, CRCL 150C Jan 2027, COIG shares, and UBER
90C Jan 2027 informed only which tickers to check, not any trade decision). Of that portfolio:
IGV, CRCL, and UBER were already on this watchlist; **COIG was explicitly not added** — the source
material itself described it as "2X leveraged COIN" exposure, excluded outright per §2's
leveraged-instrument ban, no verification needed to reach that conclusion. User confirmed adding
VST via direct approval ("Yes, add VST"). Confirmed via `search`/`get_equity_tradability`:
- **VST** = Vistra Corp. common stock (independent power producer/retail electricity). Tradable,
  fractional-tradable, individual-account tradable, all-day tradable. Not **VSTL** (Tidal Trust II
  Defiance Daily Target 2X Long VST ETF) — leveraged, excluded per §2.

VST has not been verified against §5B yet — same as everything else in this pool, still requires
full independent verification, a catalyst, and a confirmed hourly execution trigger before it can
appear on a Trade Card.

**Note on NBIS and VRT (Investment Research Hub source, 2026-09-27):** user asked to add both
after sharing screenshots of the FTA Research Hub / "Investment Research Hub" (an approved §8
source) showing FTA-style scores — NBIS 8/10 (as of 2026-07-16) and VRT 7.5/10 (as of 2026-07-23).
**Both were already on this watchlist** — NBIS since 2026-08-14 (see the DRAM/DELL/UBER/HPE/NBIS/
CRWV/ZS/SOFI/FIG note above) and VRT since the original 2026-08-13 import — so nothing was added;
this note just records the additional source now pointing at both. Re-confirmed tradable via
`get_equity_tradability` (2026-09-27): **NBIS** = Nebius Group N.V. Class A Ordinary Shares,
tradable/fractional-tradable/all-day-tradable/individual-account-tradable. **VRT** = Vertiv
Holdings Co Class A Common Stock, same tradability profile. Neither has a §5B (or §5A, if Mode A)
verification on file yet — same as everything else in this pool, both still require full
independent verification, a catalyst, and a confirmed technical trigger before either can appear
on a Trade Card. The Research Hub screenshots also showed other already-listed and not-yet-listed
names (LITE 6/10, TSLA 5/10, AMBA 7/10, TER 7/10, ALAB 6/10) — not added, no instruction given for
those.

**Note on HBAR (2026-09-29):** user asked to add HBAR to the watchlist. HBAR (Hedera Hashgraph)
is a cryptocurrency, not an equity — it doesn't fit this file's equity/ETF Mode A/B candidate
pool, but is recorded here as the tracking note per the user's request. Confirmed via
`get_crypto_quotes`: HBAR-USD is listed and quotable on Robinhood (mark ≈$0.1177, up ~24% vs.
today's open ≈$0.0952). **Update, same day:** the user then separately instructed making HBAR
tradeable — verified via `preview_crypto_order` (clean $10 test buy, no rejection) and added to
the §21 named crypto allowlist (CLAUDE.md §21 item 1, dated §12 change-log entry). HBAR is now
live under the same mechanics as every other allowlisted pair (0.5%-of-equity risk sizing, 15%
per-position cap, shared 2-concurrent-position cap, 8%-max-stop-distance ceiling, mandatory
resting stop, the full §21 entry gate) — the autonomous crypto trigger will screen and may trade
it starting with its next scheduled cycle.

**Note on BE and DIS (2026-10-03):** added per explicit user instruction, sourced from CLAUDE.md
§8 item 8's politician-trades research trigger (added the same day) — both appeared in Rep. Nancy
Pelosi's recently disclosed trades (BE: multiple equity/option buys, 2026-07-23 through 2026-07-28;
DIS: equity sell, 2025-12-30), pulled via `get_politician_trades`. Per §8 item 8, this is a
research-prioritization source only, never a catalyst or signal — both still require full
independent §5B verification before appearing on a Trade Card, same as everything else in this
pool. Confirmed via `get_equity_tradability`:
- **BE** = Bloom Energy Corporation, tradable, fractional-tradable, individual-account-tradable,
  all-day tradable. Searching "BE" by company name surfaces only leveraged derivative ETFs
  (**BEX** 2x long, **BEZ** 2x short, **BEG** 2x long, **BEC** 2x daily) — all excluded per §2; the
  base ticker itself was confirmed clean via a direct tradability check, not the name search.
- **DIS** = The Walt Disney Company, tradable, fractional-tradable, individual-account-tradable,
  all-day tradable. Single unambiguous match.

Most other tickers in Pelosi's disclosed trades (INTC, UBER, TEM, NVDA, AAPL, AMZN, GOOG) were
already on this watchlist — only BE and DIS were new additions.

**Note on IBIT and ETHA:** added 2026-10-16 per explicit user instruction, after asking for my
take on the two tickers in chat. **Scope, explicit:** these are spot-crypto-tracking **equity
ETFs** (iShares Bitcoin Trust, iShares Ethereum Trust), not crypto pairs — they are NOT added to
§21's crypto allowlist (that section is wired to crypto-specific tools — `get_crypto_quotes`,
`place_crypto_order`, the dedicated 24/7 trigger — none of which apply to a NASDAQ-listed share).
They sit in this pool as ordinary Mode B equity candidates instead, subject to the full §5B Swing
Entry Gate like every other name here — inclusion grants no trading authority. Confirmed via
`get_equity_tradability`:
- **IBIT** = iShares Bitcoin Trust ETF, tradable, fractional-tradable, individual-account-tradable,
  all-day tradable.
- **ETHA** = iShares Ethereum Trust ETF, tradable, fractional-tradable, individual-account-tradable.
  `all_day_tradability: untradable` — regular-hours trading only, no extended-hours session for
  this one specifically (distinct from IBIT).
No independent §5B technical/catalyst screen run yet — that happens on whichever cycle actually
considers these as a live candidate, same as any other new watchlist addition.

**Note on CORZ and CAI (2026-10-16):** added per explicit user instruction, sourced from an
investment-group "Market Overview & Charts" call shared as context (per §9, never a signal — the
call's own framing, including its specific trade recommendations, has no bearing on whether either
name actually clears §5B; each still needs its own independent verification before appearing on a
Trade Card). Confirmed via `search`/`get_equity_tradability`:
- **CORZ** = Core Scientific, Inc. Common Stock (the call referred to it informally as "Core
  Scientific," in the same AI-compute/data-center theme as IREN/CRWV/NBIS, already on this list).
  Tradable, fractional-tradable, individual-account-tradable, all-day tradable. Not **CORZW**/
  **CORZZ** (Core Scientific warrants — not a permitted instrument type) or **COZX** (Tradr 2x
  Long CORZ Daily ETF — leveraged, excluded per §2 unless/until screened under §22's full unlock,
  which would require its own separate decision; the plain long common stock CORZ is what was
  added here).
- **CAI** = Caris Life Sciences, Inc. Common Stock (the call's "biotech" reference — a molecular
  science/diagnostics company, confirmed as the correct match over several other CAI-adjacent
  tickers: **CAIE**/**CAIQ**, Calamos autocallable-income ETFs, and **CAII**, an unrelated SPAC).
  Tradable, fractional-tradable, individual-account-tradable; `all_day_tradability: untradable` —
  regular-hours trading only, same limitation already noted for ETHA.

Neither has a §5B verification on file yet. Per the same user instruction, the next eligible
screening cycle(s) will also specifically prioritize checking **IREN, KEEL, TPST, and HIMS** for a
Morning Star (or other bullish reversal) candle pattern at the next session open — the call's
suggested setup after yesterday's capitulation-style flush in AI/compute names. This is a
prioritization instruction only: any resulting trade still requires full, independent §5B
verification (catalyst, confirmation role-groups, valid stop, reward-to-risk, daily-setup-plus-
hourly-trigger) exactly as for any other candidate — the call's bullish framing does not substitute
for or relax any of that.

**Note on AMDG (2026-10-19):** added per explicit user instruction, after the user shared a trade
post from a third party (Marilee Cordova, via a "Trades" community feed) showing a long AMDG
position with a $98 stop — context per §9, never a signal; the post's framing has no bearing on
whether AMDG clears any gate here. Confirmed via `search`/`get_equity_tradability`: **AMDG** =
Themes ETF Trust Leverage Shares 2X Long AMD Daily ETF — a **leveraged** (2x) single-stock ETF,
tradable, fractional-tradable, individual-account-tradable; `all_day_tradability: untradable`
(regular-hours only). This is **not** the old blanket-banned category it would have been before
2026-10-09 — §22 (Leveraged/Inverse ETF Policy, Mode B) unlocked leveraged/inverse ETFs with no
named allowlist, bought long only, subject to §22's own tighter sub-caps (15%-of-equity
per-position, 1%-of-equity per-trade risk, 8%-max stop-distance ceiling, 2-concurrent-position
cap) rather than Mode B's ordinary numbers. AMDG has **no §5B/§22 verification on file yet** — same
as everything else in this pool, it still requires its own independent entry-gate clearance (read
on AMDG's own chart/ATR, not AMD's) before it can appear on a Trade Card. The RDDT short put also
shown in the same post was not considered for adoption — a short (cash-secured) put is not a
permitted §18 instrument (single-leg long calls/puts only) and selling options to open is banned
outright regardless of underlying.

**Note on SE (2026-10-21):** added per explicit user instruction, after the user shared a post from
trader "J-Griff" in the "stockinvesting" Slack channel ("Adding to $SE here. An incredible entry
opp on an incredible- yet misunderstood- company, IMO") — context per §9, never a signal; the
post's framing has no bearing on whether SE clears any gate here. Confirmed via `search`/
`get_equity_tradability`: **SE** = Sea Limited American Depositary Shares (each representing one
Class A Ordinary Share) — single unambiguous match, no leveraged/inverse-derivative ticker
confusion risk. Tradable, fractional-tradable, individual-account-tradable, all-day tradable.
SE has **no §5B verification on file yet** — same as everything else in this pool, it still
requires its own independent catalyst/technical confirmation/stop/reward-to-risk clearance before
it can appear on a Trade Card.

**Note on ANT (2026-11-21):** added per explicit user instruction ("Add ANT to our watch list and
options"). Confirmed via `get_equity_tradability`/`search`: **ANT = Anthropic, PBC Class A Common
Stock** — tradable, active, individual-account-tradable. Yes, this is the stock of Anthropic, the
company that built the Claude model operating this autonomous trading system — flagged explicitly
to the user before adding, given the inherent conflict-of-interest optics of an Anthropic AI
autonomously trading Anthropic's own stock in this account. **The user was asked directly whether
ANT should carry full autonomous live-order authority (same as every other watchlist name) or be
carved out as manual-only (research/alert, CONFIRM ORDER required for any trade) — the user chose
full autonomous authority, same as everything else.** ANT is therefore subject to the exact same
§5B Swing Entry Gate / Bearish Mirror Gate / §18 options eligibility as any other name in this
pool, with no special carve-out, exception, or extra restriction — inclusion here grants no
trading authority on its own, same as every other addition; it still requires full independent
catalyst/confirmation/stop/reward-to-risk verification before it can appear on a Trade Card.
**On "and options":** confirmed 2026-10-29 (see CLAUDE.md §18 item 2 and §12 change log), every
name in this pool is already automatically eligible for single-leg long calls/puts under §18 the
moment it clears the applicable gate — there is no separate options-only list to add to, so no
further action was needed for that part of the request. Live price at add time: $88.44
(2026-11-20 20:59:59Z trade), down from the prior session's $97.17 close (~-9%, consistent with
that day's broad market selloff) — noted for context, not a catalyst or signal.

**Note on CHIP (2026-11-30):** added per explicit user instruction ("Add chip to the watchlist").
Resolved via `search` (single unambiguous match, no leveraged variant alongside it) and confirmed
via `get_equity_tradability`: **CHIP = REX ETF Trust REX AI Chipmaking ETF** — a basket (non-
leveraged) thematic fund tracking AI-chipmaking-related companies, tradable, active,
individual-account-tradable (fractional: closing-only, no new fractional buys — not a blocker for
ordinary whole-share Mode B entries). Same as every other addition, inclusion here grants no
trading authority on its own — it still requires full independent §5B Swing Entry Gate / Bearish
Mirror Gate catalyst/confirmation/stop/reward-to-risk verification before it can appear on a Trade
Card. **TradingView exchange prefix not yet verified** (TradingView's daily call quota was
exhausted at add time) — a future screening cycle should resolve it live via `search_symbols`
rather than guess, per this file's standing practice, and add it to the exchange-prefix table below
once confirmed.

**Note on SPCX and LLY (2026-10-21):** added per explicit user instruction, after two more posts
in the same "stockinvesting" Slack channel — context per §9, never a signal:
- **SPCX** — Nick Lowry shared a Yahoo Finance (X/Twitter) post on SPCX's (SpaceX) earnings
  results: revenue $14.58B vs. $12.87B estimated, space revenue $1.8B vs. $1.4B estimated, AI
  revenue $7.56B vs. $6.3B estimated, net income $4.40B vs. $1.88B estimated — a real, dated
  earnings beat, but still just a research-prioritization trigger, not a gate-clearing catalyst on
  its own. Confirmed via `search`: **SPCX** = Space Exploration Technologies Corp. Class A Common
  Stock. A name/company search for "SpaceX" surfaces only a long list of leveraged derivative
  products on SPCX (**SPCH** 2x long, **SSPC** 2x short, **DSPC** 1x short, **SPAX** 2x long,
  **SPCU** 2x long, **SPCQ** 2x short, **YSPC** option-income, **ELOL** TSLA+SPCX combo, **LOFF**
  2x bull, **LOFD** 2x bear, **SPCF** "ProShares Ultra SpaceX") — the plain base stock itself only
  resolved via a direct ticker search. All of those derivative tickers are excluded per §2 unless
  separately screened under §22 (not done here — the base SPCX common stock is what was added).
  Confirmed tradable, fractional-tradable, individual-account-tradable, all-day tradable via
  `get_equity_tradability`.
- **LLY** — a separate long-form research piece ("The GLP-1 Manhattan Project," a bullish
  multi-year thesis on Eli Lilly's metabolic-drug cash flow and AI ambitions) was also shared in
  the same channel. Confirmed via `search`: **LLY** = Eli Lilly & Co. — same pattern as SPCX, a
  name search surfaces mostly leveraged derivatives (**LLYX** 2x long, **ELIL** 2x bull) plus two
  unrelated Liberty Live Holdings share classes (LLYVK/LLYVA, coincidental ticker collision, not
  Eli Lilly at all); the plain **LLY** ticker itself is the correct, unambiguous match. Confirmed
  tradable, fractional-tradable, individual-account-tradable, all-day tradable, and extended-hours
  fractional-tradable (distinct from most names in this pool).

Neither SPCX nor LLY has a §5B verification on file yet — same as everything else in this pool,
both still require full independent gate clearance (their own catalyst/technical confirmation/
stop/reward-to-risk, read on each name's own chart) before either can appear on a Trade Card. The
Eli Lilly piece in particular reads as a multi-quarter thesis rather than a single-day catalyst —
worth evaluating against §19's LEAPS research gate (durable thesis, weekly/daily structure) in
addition to the ordinary §5B swing gate, on whichever future cycle actually considers it.

## TradingView exchange-prefix reference (added 2026-11-03)

Added after a live diagnostic found that guessing a bare ticker's TradingView exchange prefix
(`NYSE:`/`NASDAQ:`/etc.) produced 8 outright failures out of 73 when run through `rank_symbol_setups`
— not because the names don't exist, but because the guessed exchange was wrong (e.g. Shopify and
Palantir are `NASDAQ:`, not `NYSE:`; several ETFs resolve to `CBOE:`/`AMEX:`, not `NASDAQ:`). This
table is the **verified-working prefix for each name in the eligible candidate pool above**, confirmed
via `search_symbols`/`rank_symbol_setups` on 2026-11-03. It exists purely to save screening cycles
from re-discovering the same 8 failures and burning tvremix's call budget on retries — **it grants no
trading authority and changes no gate**, exactly like inclusion in the pool itself. If TradingView
later relists a name under a different exchange, this table can drift stale; a screening cycle that
gets a "missing" result for a name listed below should re-resolve it via `search_symbols` rather than
assume the table is wrong about everything else.

| Ticker | TradingView symbol | Ticker | TradingView symbol | Ticker | TradingView symbol |
|---|---|---|---|---|---|
| TTD | NASDAQ:TTD | ONDS | NASDAQ:ONDS | RKLB | NASDAQ:RKLB |
| AMD | NASDAQ:AMD | TSLA | NASDAQ:TSLA | IREN | NASDAQ:IREN |
| AMZN | NASDAQ:AMZN | SHOP | NASDAQ:SHOP | LMND | NYSE:LMND |
| PATH | NYSE:PATH | ARKG | CBOE:ARKG | NFLX | NASDAQ:NFLX |
| RGTI | NASDAQ:RGTI | AAPL | NASDAQ:AAPL | VRT | NYSE:VRT |
| PLAB | NASDAQ:PLAB | HIMS | NYSE:HIMS | GOOG | NASDAQ:GOOG |
| RUN | NASDAQ:RUN | MU | NASDAQ:MU | RDW | NYSE:RDW |
| ASTS | NASDAQ:ASTS | KTOS | NASDAQ:KTOS | AVA | NYSE:AVA |
| STM | NYSE:STM | SPY | AMEX:SPY | DUOL | NASDAQ:DUOL |
| PLTR | NASDAQ:PLTR | OSCR | NYSE:OSCR | QQQ | NASDAQ:QQQ |
| NVDA | NASDAQ:NVDA | OKLO | NYSE:OKLO | ZETA | NYSE:ZETA |
| HOOD | NASDAQ:HOOD | TEM | NASDAQ:TEM | AVAV | NASDAQ:AVAV |
| TSM | NYSE:TSM | NOW | NYSE:NOW | ORCL | NYSE:ORCL |
| PURR | NASDAQ:PURR | BMNR | NYSE:BMNR | CVX | NYSE:CVX |
| KEEL | NASDAQ:KEEL | DRAM | CBOE:DRAM | DELL | NYSE:DELL |
| UBER | NYSE:UBER | HPE | NYSE:HPE | NBIS | NASDAQ:NBIS |
| CRWV | NASDAQ:CRWV | ZS | NASDAQ:ZS | SOFI | NASDAQ:SOFI |
| FIG | NYSE:FIG | GDX | AMEX:GDX | IGV | CBOE:IGV |
| CRCL | NYSE:CRCL | CBRS | NASDAQ:CBRS | GLD | AMEX:GLD |
| SLV | AMEX:SLV | PGY | NASDAQ:PGY | IWM | AMEX:IWM |
| TPST | NASDAQ:TPST | INTC | NASDAQ:INTC | VST | NYSE:VST |
| BE | NYSE:BE | DIS | NYSE:DIS | IBIT | NASDAQ:IBIT |
| ETHA | NASDAQ:ETHA | CORZ | NASDAQ:CORZ | CAI | NASDAQ:CAI |
| AMDG | NASDAQ:AMDG | SE | NYSE:SE | SPCX | NASDAQ:SPCX |
| LLY | NYSE:LLY | XLI | AMEX:XLI¹ | ANT | NASDAQ:ANT² |
| CHIP | NASDAQ:CHIP³ | | | | |

³ CHIP's prefix resolved 2026-12-02 (First Scan of Day) via `search_symbols` — the quota
exhaustion noted when CHIP was added 2026-11-30 had prevented resolving it then. Confirmed
single unambiguous match: `NASDAQ:CHIP` (REX AI Chipmaking ETF), matching the name's own
2026-11-30 identification via `get_equity_tradability`. This brings the table's coverage to all
76 of the pool's 76 names.

¹ XLI's prefix was missing from this table since it was added (gap found and fixed 2026-11-04,
read-only diagnostic) — added now and independently verified via `search_symbols` (2026-11-04),
not part of the original 2026-11-03 verification pass. This also corrects the table's count: it
previously covered only 73 of the pool's 74 names (XLI was the gap); it now covers all 74.

² ANT added 2026-11-21, verified live via `search_symbols` at add time (not guessed) — resolves
cleanly to `NASDAQ:ANT`. Note: the search also surfaced `AMEX:ANTW` ("Anthropic AI Lab Ecosystem
ETF," a thematic fund, not the same instrument) and several non-US-exchange listings
(`TSX:ANTH`, `XETR:1ANT`, `SIX:ANT`, etc.) — none of those were added; this pool uses the
NASDAQ-listed common stock only. This brings the table's count to 75 of the pool's 75 names.

**Note, same diagnostic:** `analyze_swing_tool`'s timeframe parameter is named `interval`, not
`timeframe` — passing `timeframe` is silently ignored and the tool defaults to `interval: "1D"`. This
matters most for crypto (§21), which requires a genuine 4H setup plus a 1H trigger; for Mode B/C
equities, `"1D"` is already §13's intended default, so this bug didn't corrupt equity screening the
same way. See CLAUDE.md §12 change-log / the 2026-11-03 trigger updates for the operational fix.

## §22 Leveraged/Inverse ETF and underlying exchange-prefix reference (added 2026-11-06)

Added after a live diagnostic found the §22 named allowlist's own TradingView prefixes had been
guessed wrong on prior cycles (NASDAQ:/NYSE: tried first) for every NYSE-Arca-listed fund in the
list, producing "insufficient bars (0)" tool failures logged as NOT_EVALUATED across several
earlier cycles this session. Corrected prefixes verified live via two consecutive
`analyze_structure_batch` calls this session (18:03:58Z cycle: original guess failed for all 7
names below; 19:03:47Z and 18:03:58Z retries with the corrected prefixes both returned real 1D/60
structure data for all of them) — not guessed, confirmed working.

| Ticker | TradingView symbol | Ticker | TradingView symbol | Ticker | TradingView symbol |
|---|---|---|---|---|---|
| TQQQ | NASDAQ:TQQQ | SQQQ | NASDAQ:SQQQ | SOXL | AMEX:SOXL |
| SOXS | AMEX:SOXS | SPXL | AMEX:SPXL | SPXU | AMEX:SPXU |
| TNA | AMEX:TNA | TZA | AMEX:TZA | AMDG | NASDAQ:AMDG |
| ANTO | **not yet verified**³ | | | | |

³ ANTO added 2027-01-01 (see CLAUDE.md §22 item 1 and §12 change log) — TradingView exchange
prefix not yet verified, since TradingView's daily call quota was already exhausted for that UTC
date at add time. A future screening cycle should resolve it live via `search_symbols` once the
quota resets, per this file's standing practice, rather than guess.

**Underlyings used for the §22 item 2 bearish-thesis leg** (SQQQ→QQQ, SOXS→SOXX, SPXU→SPY,
TZA→IWM — already in the main table above for QQQ/SPY/IWM; SOXX is not part of the main
watchlist pool and is listed here instead):

| Ticker | TradingView symbol |
|---|---|
| SOXX | NASDAQ:SOXX |

**Why the guess was wrong**: SOXL/SOXS/SPXL/SPXU/TNA/TZA are Direxion/ProShares leveraged products
that list on NYSE Arca, which TradingView resolves under the `AMEX:` prefix, not `NASDAQ:`/`NYSE:`
— the same pattern already documented above for GDX/GLD/SLV/IWM/XLI in the main pool. TQQQ, SQQQ,
and AMDG do resolve under `NASDAQ:` as originally assumed. If TradingView later relists any of
these, a screening cycle that gets "missing"/"insufficient bars" for a name listed here should
re-resolve it via `search_symbols` rather than assume this table is wrong about everything else —
same standing rule as the main exchange-prefix table.
