"""How much does the order of the A list matter? Compare 3-a-day selections on the backtest signals.

Reads data/eval/backtest_events_all_triggers_<market>.csv (signals passing the market rules, triggers a/b/c,
one row per ticker and day) and compares, per year, the close-stop result of:
- all A signals (weighted by how many there were each day),
- three picked at random each day (mean of 40 draws) - the yardstick,
- the current order (RS rating closest to 75) and the previous one (lowest ATR first).
Earnings dates and sectors are not in the backtest, so the runway and one-per-sector parts of the
live picks are not replayed.

Usage: python tools/pick_eval.py --market jp   (writes data/eval/picks_<market>.md)
"""
from __future__ import annotations

import argparse
import csv
import random
import statistics as st
from collections import defaultdict
from pathlib import Path

EVAL = Path("data/eval")
TRIG = {"a_breakout": 0, "c_pullback": 1, "b_near_high": 2}
DRAWS = 40


def load(path: Path) -> dict[str, list[dict]]:
    best: dict[tuple, dict] = {}
    with path.open() as f:
        for r in csv.DictReader(f):
            if r.get("passes_rules") != "True" or r["trigger"] not in TRIG or not r.get("close_ret"):
                continue
            k = (r["signal_date"], r["ticker"])
            if k not in best or TRIG[r["trigger"]] < TRIG[best[k]["trigger"]]:
                best[k] = r
    days: dict[str, list[dict]] = defaultdict(list)
    for r in best.values():
        r["ret"] = float(r["close_ret"])
        r["atr"] = float(r["atr_pct"] or 0.03)
        r["rs"] = float(r["rs_rating"] or 0)
        days[r["signal_date"]].append(r)
    return days


def by_year(rows: list[dict]) -> dict[str, list[float]]:
    out: dict[str, list[float]] = defaultdict(list)
    for r in rows:
        out[r["signal_date"][:4]].append(r["ret"])
    return out


def top3(days, key=None, seed=None, n=3):
    rnd = random.Random(seed)
    sel = []
    for d in sorted(days):
        lst = days[d][:]
        if key is None:
            rnd.shuffle(lst)
        else:
            lst.sort(key=key)
        sel += lst[:n]
    return sel


def main(market: str) -> int:
    path = EVAL / f"backtest_events_all_triggers_{market}.csv"
    if not path.exists():
        print("no backtest events")
        return 0
    days = load(path)
    allrows = [r for v in days.values() for r in v]
    years = sorted(by_year(allrows))
    rand: dict[str, list[float]] = defaultdict(list)
    rand_all = []
    for s in range(DRAWS):
        sel = top3(days, seed=s)
        rand_all.append(st.mean(r["ret"] for r in sel))
        for y, v in by_year(sel).items():
            rand[y].append(st.mean(v))
    base = {y: st.mean(v) for y, v in rand.items()}
    rows = [("all A (every signal)", allrows), ("current order: RS closest to 75, top 3 a day", top3(days, key=lambda r: abs(r["rs"] - 75))),
            ("previous order: lowest ATR, top 3 a day", top3(days, key=lambda r: r["atr"]))]
    lines = [f"# Picks {market.upper()}: does the order of the A list matter?", "",
             "Close-stop result per signal (S-kabu rules). 'vs random' = minus the mean of three random names a day "
             f"({DRAWS} draws). Earnings runway and one-per-sector are not replayed (no data in the backtest).", "",
             "| selection | n | mean | " + " | ".join(years) + " | years above random |",
             "|---|---|---|" + "---|" * len(years) + "---|",
             f"| random 3 a day | {len(top3(days, seed=0))} | {100 * st.mean(rand_all):.2f}% | "
             + " | ".join(f"{100 * base[y]:+.1f}" for y in years) + " | - |"]
    for name, sel in rows:
        yy = by_year(sel)
        diffs = {y: st.mean(yy[y]) - base[y] for y in years if yy.get(y)}
        above = sum(d > 0 for d in diffs.values())
        lines.append(f"| {name} | {len(sel)} | {100 * st.mean(r['ret'] for r in sel):.2f}% | "
                     + " | ".join(f"{100 * st.mean(yy[y]):+.1f} ({100 * diffs[y]:+.1f})" if yy.get(y) else "-" for y in years)
                     + f" | {above}/{len(diffs)} |")
    lines += ["", f"Draws of three random names a day: sd of the mean {100 * st.pstdev(rand_all):.2f} pt."]
    out = EVAL / f"picks_{market}.md"
    out.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--market", choices=["jp", "us"], required=True)
    raise SystemExit(main(p.parse_args().market))
