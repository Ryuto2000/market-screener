"""Follow every live candidate (A and B lists in data/history) forward, whether or not it was bought.

Until 2026-12-15 the history kept only the first 40 A names of each day (lowest ATR first), while most days
had 50-110; those dates follow a low-volatility subset. From then on "A_more" holds the rest.

Entry is the next session's open after the list date. Outputs data/eval/live_<market>.{json,md}
and the per-signal table live_events_<market>.csv.

Usage: python -m screener.evaluate --market jp
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

import pandas as pd

from . import indicators as ind
from . import earnings, simulate, stats
from .fetch import download

HIST = Path("data/history")
OUT = Path("data/eval")


def log(*a):
    print(dt.datetime.now().strftime("%H:%M:%S"), *a, file=sys.stderr, flush=True)


FIRST_GAP = 4  # an A name counts as new when it was not on the A list in the previous 4 list dates


def load_signals(market: str) -> pd.DataFrame:
    rows = []
    for f in sorted(HIST.glob(f"*_{market}.json")):
        d = json.loads(f.read_text())
        reg = d.get("market_regime") or {}
        picks = set(d.get("picks") or [])
        b50 = reg.get("pct_above_sma50")
        for rank, key in (("A", "A"), ("A", "A_more"), ("B", "B")):
            for r in d.get(key, []):
                rows.append({"ticker": r["ticker"], "signal_date": r.get("date") or f.name[:10], "rank": rank,
                             "rs_rating": r.get("rs_rating"), "triggers": r.get("triggers") or [],
                             "flags": [x for x in (r.get("flags") or []) if x != "fin_unknown"],
                             "plus": r.get("plus") or [], "close": r.get("close"),
                             "picked": rank == "A" and r["ticker"] in picks,
                             "regime_state": reg.get("benchmark_state"),
                             "dist_days": reg.get("benchmark_distribution_days_25"),
                             "breadth50": None if b50 is None else b50 / 100})
    ev = pd.DataFrame(rows)
    if ev.empty:
        return ev
    # one row per ticker and signal date (A wins over B)
    ev = ev.sort_values("rank").drop_duplicates(["ticker", "signal_date"]).reset_index(drop=True)
    return mark_first(ev)


def mark_first(ev: pd.DataFrame) -> pd.DataFrame:
    """first_a: an A row whose ticker was not on the A list in the previous FIRST_GAP list dates."""
    dates = sorted(ev["signal_date"].unique())
    pos = {d: i for i, d in enumerate(dates)}
    last: dict[str, int] = {}
    first = []
    for _, r in ev.sort_values("signal_date").iterrows():
        if r["rank"] != "A":
            first.append((r.name, False))
            continue
        i = pos[r["signal_date"]]
        prev = last.get(r["ticker"])
        first.append((r.name, prev is None or i - prev > FIRST_GAP))
        last[r["ticker"]] = i
    ev["first_a"] = pd.Series(dict(first))
    return ev


def main(market: str) -> int:
    sig = load_signals(market)
    OUT.mkdir(parents=True, exist_ok=True)
    if sig.empty:
        log("no signals yet")
        return 0
    first = pd.Timestamp(sig["signal_date"].min())
    days = (pd.Timestamp.now() - first).days + 30
    period = "1y" if days < 330 else ("2y" if days < 700 else "5y")
    prices = download(sorted(sig["ticker"].unique()), period=period, auto_adjust=False, intraday=False)
    rows = []
    for _, s in sig.iterrows():
        df = prices.get(s["ticker"])
        if df is None or df.empty:
            continue
        df = ind._clean(df)
        later = df.index > pd.Timestamp(s["signal_date"])
        if not later.any():
            continue  # no session after the signal yet
        entry_i = int(later.argmax())
        f = simulate.follow(df, entry_i, earn_days=earnings.reaction_days(df, market))
        gap = (f["entry"] / s["close"] - 1) if f.get("entry") and s.get("close") else None
        rows.append({**s.to_dict(), **f, "stock_gap": gap})
    ev = pd.DataFrame(rows)
    log(f"followed: {len(ev)} of {len(sig)}")
    a = ev[ev["rank"] == "A"] if len(ev) else ev
    res = {"A": stats.breakdown(a) if len(ev) else {},
           "A_first": stats.breakdown(a[a["first_a"].fillna(False).astype(bool)]) if len(ev) else {},
           "picks": stats.breakdown(a[a["picked"].fillna(False).astype(bool)]) if len(ev) else {},
           "picks_first": stats.breakdown(a[a["picked"].fillna(False).astype(bool) & a["first_a"].fillna(False).astype(bool)])
           if len(ev) else {},
           "B": stats.summarize(ev[ev["rank"] == "B"]) if len(ev) else {}}
    notes = [f"market: {market}, live lists from {sig['signal_date'].min()} to {sig['signal_date'].max()}",
             "every A and B name is followed whether or not it was bought; entry at the next open after the list date",
             "young signals have only a few sessions; horizons without data are left out"]
    meta = {"generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "market": market,
            "signals": int(len(ev)), "notes": notes}
    (OUT / f"live_{market}.json").write_text(json.dumps({**meta, "results": res}, ensure_ascii=False, indent=1, default=str))
    md = stats.markdown(f"Live A-candidates {market.upper()}", res["A"], notes) if res["A"] else "# no A signals\n"
    # every day's A list repeats the same names; these sections count each name once per appearance
    for key, title in (("A_first", f"Live A, first appearance only (not on A in the previous {FIRST_GAP} lists)"),
                       ("picks", "Live picks (the up to 3 names the daily report shows), every day"),
                       ("picks_first", "Live picks, first appearance only")):
        if res[key].get("all", {}).get("n"):
            md += "\n\n" + stats.markdown(title, res[key], [])
    if res["B"].get("n"):
        b = res["B"]
        ri = b.get("rules_intraday", {})
        md += (f"\n## B-candidates (no trigger yet)\n\nn={b['n']}, 20d mean "
               f"{b.get('r20', {}).get('mean')}, rules expectancy {ri.get('expectancy')}\n")
    (OUT / f"live_{market}.md").write_text(md)
    if len(ev):
        ev.to_csv(OUT / f"live_events_{market}.csv", index=False)
    return 0


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--market", choices=["jp", "us"], required=True)
    sys.exit(main(p.parse_args().market))
