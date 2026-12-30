"""
Persistent, cross-trigger data-layer state for the §21 crypto lane, added
2026-11-17 at explicit user instruction after TradingView introduced a daily
MCP call quota (effective 2026-11-17) and the crypto lane — which has no
Robinhood-native OHLC fallback, unlike equities — started logging consecutive
DATA_BLOCKED cycles.

Two jobs, kept separate on purpose:
  1. A shared TradingView call-budget record so the Crypto 24/7 trigger, the
     Mode B/C First Scan trigger, and the Mode B/C Fresh Candle trigger all
     read and write the SAME persisted state instead of each independently
     re-discovering (and re-spending calls to discover) that the quota is
     already exhausted for the day. "Shared across triggers" means shared
     via this one state file on disk, read fresh at the start of a cycle and
     written back at the end — not an in-memory object, since each trigger
     fires as its own fresh turn.
  2. A completed-candle cache so a symbol/interval whose last completed bar
     hasn't changed since it was last fetched does not need a fresh network
     call at all this cycle — real call-budget relief, not just outage
     bookkeeping.

Explicit, load-bearing rule (per the task that created this module): NEVER
assume a midnight UTC reset. An exhausted-today flag is cleared ONLY when a
fresh real attempt actually succeeds — not by the calendar date rolling over
on its own. A new UTC date with no recorded entry yet is "untested," which
still means "try once, record the real result" — it is never silently
treated as "N calls available," because no one has verified that.

Pure logic lives in plain functions over plain dicts, independently testable
without touching disk. The on-disk file itself is a thin JSON blob at
STATE_PATH / cache files under CACHE_DIR — load_state()/save_state() are the
only functions that touch the filesystem.
"""

from __future__ import annotations

import json
import os
from dataclasses import asdict, is_dataclass
from typing import Dict, List, Optional, Sequence

STATE_DIR = os.path.join(os.path.dirname(__file__), "state")
STATE_PATH = os.path.join(STATE_DIR, "data_budget_state.json")
CACHE_DIR = os.path.join(STATE_DIR, "candle_cache")

_EMPTY_STATE = {"tradingview": {}, "cache_meta": {}}


def _ensure_dirs() -> None:
    os.makedirs(STATE_DIR, exist_ok=True)
    os.makedirs(CACHE_DIR, exist_ok=True)


def load_state(path: str = STATE_PATH) -> dict:
    """Returns the persisted state dict, or a fresh empty one if the file doesn't exist yet (cold start)."""
    if not os.path.exists(path):
        return {"tradingview": {}, "cache_meta": {}}
    with open(path, "r") as f:
        data = json.load(f)
    data.setdefault("tradingview", {})
    data.setdefault("cache_meta", {})
    return data


def save_state(state: dict, path: str = STATE_PATH) -> None:
    _ensure_dirs()
    tmp_path = path + ".tmp"
    with open(tmp_path, "w") as f:
        json.dump(state, f, indent=2, sort_keys=True)
    os.replace(tmp_path, path)  # atomic on POSIX — never leaves a half-written state file


# ---------------------------------------------------------------------------
# TradingView quota tracking (pure functions over the "tradingview" sub-dict)
# ---------------------------------------------------------------------------

def should_attempt_tradingview(state: dict, utc_date: str) -> bool:
    """
    False only if THIS utc_date already has a recorded quota-exhaustion event.
    True for a date with no entry yet (untested — the caller must still make
    one real attempt and record the result via record_tradingview_result;
    this function never licenses skipping that attempt, it only tells the
    caller whether a PRIOR attempt today already proved the quota is dead).
    """
    entry = state.get("tradingview", {}).get(utc_date)
    if entry is None:
        return True
    return not entry.get("exhausted", False)


def gate_tradingview_attempt(state: dict, utc_date: str) -> dict:
    """
    Single, canonical coordination point. EVERY trigger that may call
    TradingView (Crypto 24/7, Mode B/C First Scan, Mode B/C Fresh Candle)
    must call this — passing the SAME freshly-loaded `state` (load_state())
    and the same utc_date — before issuing ANY TradingView request this
    cycle, instead of each trigger deciding independently (the "multiple
    triggers probing independently" failure this closes: two triggers each
    privately concluding "looks untested, I'll try" wastes calls exactly
    when the quota is most worth conserving — the first test of a new day).

    Returns:
      {"attempt": True,  "reason": ...} — no exhaustion recorded for
          utc_date yet. Make exactly ONE real TradingView call, then record
          the outcome via record_tradingview_result() and persist it with
          save_state() BEFORE doing anything else with the result, so the
          next trigger to check (even moments later) sees it.
      {"attempt": False, "reason": ...} — utc_date is already recorded
          exhausted. Skip TradingView entirely this cycle; route straight
          to the Kraken/Robinhood fallback. Do NOT retry merely because the
          10-minute MCP cooldown attached to TOOL_QUOTA_EXCEEDED has
          elapsed — that cooldown is a per-call minimum retry spacing
          enforced by the connector, not evidence the daily quota itself
          has reset; this module has never observed or been given a
          verified provider reset time and invents none.

    Reports, rather than hides, a real gap: no same-day recovery probe
    exists anywhere in this module. Once exhausted=True is recorded for a
    utc_date, nothing here ever attempts TradingView again for that same
    date — recovery is detected only via the next UTC date's first
    (untested) cycle. If TradingView's quota in fact recovers mid-day, this
    module has no mechanism to discover that until the date rolls over.
    """
    if should_attempt_tradingview(state, utc_date):
        return {"attempt": True, "reason": "untested_or_available_today"}
    return {
        "attempt": False,
        "reason": (
            f"exhausted already recorded for {utc_date}; no same-day recovery "
            "probe exists — next check is the first cycle of the following UTC date"
        ),
    }


def record_tradingview_result(
    state: dict,
    utc_date: str,
    success: bool,
    quota_error: bool,
    at_epoch: float,
) -> dict:
    """
    Records one real TradingView call attempt's outcome for utc_date.
    - quota_error=True sets exhausted=True for utc_date, permanently for that
      date (a later success on the SAME calendar date would be surprising
      given a quota is daily, but if it happens this still only clears the
      flag — see the explicit note below — never assumed in advance).
    - success=True (and quota_error=False) clears exhausted for utc_date and
      records last_success_at — this is the ONLY way exhausted ever clears;
      never a time-based assumption.
    Mutates and returns `state` (caller is responsible for save_state()).
    """
    tv = state.setdefault("tradingview", {})
    entry = tv.setdefault(utc_date, {"exhausted": False, "attempts": 0})
    entry["attempts"] = entry.get("attempts", 0) + 1
    entry["last_attempt_at"] = at_epoch
    if quota_error:
        entry["exhausted"] = True
        entry["exhausted_at"] = at_epoch
    elif success:
        entry["exhausted"] = False
        entry["last_success_at"] = at_epoch
    return state


def tradingview_status_summary(state: dict, utc_date: str) -> dict:
    """Read-only convenience summary for logging — never used to make the attempt/skip decision itself."""
    entry = state.get("tradingview", {}).get(utc_date)
    if entry is None:
        return {"utc_date": utc_date, "status": "UNTESTED_TODAY", "attempts": 0}
    return {
        "utc_date": utc_date,
        "status": "EXHAUSTED" if entry.get("exhausted") else "AVAILABLE",
        "attempts": entry.get("attempts", 0),
        "last_attempt_at": entry.get("last_attempt_at"),
        "exhausted_at": entry.get("exhausted_at"),
        "last_success_at": entry.get("last_success_at"),
    }


# ---------------------------------------------------------------------------
# Completed-candle cache (pure merge/freshness logic; file I/O isolated below)
# ---------------------------------------------------------------------------

def cache_key(symbol: str, interval: str) -> str:
    return f"{symbol.upper()}_{interval.lower()}"


def _bar_to_dict(bar) -> dict:
    """
    Normalize one bar to a plain JSON-serializable dict, whether it arrives
    as a dict (the on-disk/legacy shape) or as a tv_structure.Bar dataclass
    instance (the shape every real caller actually passes — completed_bars()
    and fetch_kraken_ohlc() both hand back List[Bar], never List[dict]).
    This is the fix for the 2026-12-30 bug where save_cached_bars() raised
    "Object of type Bar is not JSON serializable": callers were (correctly,
    per their own real data) passing Bar objects into functions that assumed
    plain dicts.
    """
    if is_dataclass(bar) and not isinstance(bar, type):
        return asdict(bar)
    return dict(bar)


def merge_bars(existing: Sequence, fresh: Sequence) -> List[dict]:
    """
    Union of existing and fresh bars, deduplicated by timestamp `t` (fresh
    wins on a timestamp collision — a re-fetched bar is assumed more
    authoritative than a cached one at the same t, since exchanges can
    revise a very recent bar's volume shortly after it closes), sorted
    ascending. Never drops a previously-cached bar that isn't superseded —
    the cache only grows (modulo the trim the caller applies) across cycles.

    Accepts either dicts or tv_structure.Bar instances in either sequence
    (normalized via _bar_to_dict) — the return type is always List[dict],
    unchanged, since that is what save_cached_bars persists and what
    is_cache_fresh_enough already expects.
    """
    by_t: Dict[int, dict] = {b["t"]: b for b in (_bar_to_dict(x) for x in existing)}
    for b in (_bar_to_dict(x) for x in fresh):
        by_t[b["t"]] = b
    return [by_t[t] for t in sorted(by_t.keys())]


def is_cache_fresh_enough(
    cached_bars: Sequence,
    interval_seconds: int,
    now_epoch: float,
    min_completed_bars: int = 20,
) -> dict:
    """
    Decides whether the cache alone can serve this cycle WITHOUT a new
    network call — true only if (a) there are enough bars, and (b) the most
    recent bar in the cache already covers the latest bar that SHOULD exist
    as completed right now (i.e. a fresh fetch would not reveal a newer
    completed bar than what's cached). This is a real freshness check
    against now_epoch, never a blind "cache exists so use it."

    Accepts either dicts or tv_structure.Bar instances (load_cached_bars now
    returns Bar instances — see its docstring). Threshold/logic unchanged.

    Returns {"fresh_enough": bool, "reason": str}.
    """
    if len(cached_bars) < min_completed_bars:
        return {"fresh_enough": False, "reason": f"only {len(cached_bars)} cached bars, need {min_completed_bars}"}
    most_recent_t = max(_bar_to_dict(b)["t"] for b in cached_bars)
    # The latest bar that should already exist as a COMPLETED bar is the one
    # whose start time is <= now_epoch - interval_seconds (it has fully
    # closed). If the cache's most recent bar already covers that boundary
    # (i.e. no full extra interval has elapsed since it), nothing newer is
    # available to fetch yet — the cache is current, not merely old-but-unchecked.
    if most_recent_t + interval_seconds >= now_epoch - interval_seconds:
        return {"fresh_enough": True, "reason": "cached most-recent completed bar already covers the current interval"}
    return {"fresh_enough": False, "reason": "a newer completed bar should exist beyond what's cached"}


def load_cached_bars(symbol: str, interval: str, cache_dir: str = CACHE_DIR) -> "List[Bar]":
    """
    Returns the cached bars in the expected Bar format (tv_structure.Bar
    instances) — the same type completed_bars()/fetch_kraken_ohlc() hand
    back — so a caller can feed the result directly into ema/rsi14/atr14/
    swing_points/volume_baseline_13h/etc. with no extra conversion step.
    Timestamps and OHLCV fields are preserved exactly as stored; an empty/
    missing cache file returns [] (unchanged from before this fix).
    """
    from dev_scanner.tv_structure import Bar  # local import: no import-time coupling

    path = os.path.join(cache_dir, cache_key(symbol, interval) + ".json")
    if not os.path.exists(path):
        return []
    with open(path, "r") as f:
        raw = json.load(f)
    return [Bar(t=b["t"], o=b["o"], h=b["h"], l=b["l"], c=b["c"], v=b.get("v", 0.0)) for b in raw]


def save_cached_bars(symbol: str, interval: str, bars: Sequence, cache_dir: str = CACHE_DIR) -> None:
    """
    Persists bars for this symbol/interval (source/timeframe identity is the
    cache_key(symbol, interval) filename, unchanged). Accepts either dicts or
    tv_structure.Bar instances — each is normalized via _bar_to_dict() before
    JSON serialization, which is the actual fix for the 2026-12-30 crash
    ("Object of type Bar is not JSON serializable"): real callers pass Bar
    objects (that is what fetch_kraken_ohlc()/completed_bars() return), and
    this function previously assumed plain dicts with no conversion.
    """
    os.makedirs(cache_dir, exist_ok=True)
    path = os.path.join(cache_dir, cache_key(symbol, interval) + ".json")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w") as f:
        json.dump([_bar_to_dict(b) for b in bars], f)
    os.replace(tmp_path, path)
