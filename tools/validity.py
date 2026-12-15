"""Does the screener's selection add anything beyond the market and the exit rules?

The backtest (screener.backtest) follows only the screener's own signals, so it cannot tell whether the
result comes from the selection or from the exit rules and the period. This script follows random
entries from wider groups with the same exit rules and the same data, and compares:

  L   liquid names (turnover over the screener's minimum), any day
  T   L + the trend template and 6-month return above the benchmark (the screener's base)
  TF  T + the market filters without a trigger (JP: ATR <= 4%, RSI <= 80, < 40% over the 200-day SMA,
      RS rating < 95; US: RS rating >= 90, benchmark uptrend, < 5 distribution days, breadth >= 60%)
  A   trigger days (a/b/c for JP, a for US) that pass screener.rules.check: the screener's A list

Entries are at the next open; one entry per stock within 20 sessions (as the backtest). L, T and TF are
random samples of the qualifying days. Because every group shares the same universe (today's listings),
survivorship bias affects them alike, and the differences are fairer than the levels.

Also reported: the earnings exit with estimated dates against no earnings exit, and the benchmark.

Usage: python tools/validity.py --market jp [--years 5] [--n 30000] [--events]
Writes data/eval/validity_<market>.md and .json.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from screener import backtest as bt  # noqa: E402
from screener import earnings, rules, simulate  # noqa: E402
from screener import indicators as ind  # noqa: E402
from screener.fetch import download  # noqa: E402
from screener.run import CFG  # noqa: E402
from screener.universe import jp_universe, us_universe  # noqa: E402

OUT = Path("data/eval")
SPACING = bt.REFRACTORY
SEED = 7


def log(*a):
    print(dt.datetime.now().strftime("%H:%M:%S"), *a, file=sys.stderr, flush=True)


def spaced_random(idx: np.ndarray, rng: np.random.Generator, spacing: int = SPACING) -> list[int]:
    """Random days from idx with no two chosen within `spacing` sessions."""
    taken: list[int] = []
    occupied = set()
    for i in rng.permutation(idx):
        if any((i + d) in occupied for d in range(-spacing + 1, spacing)):
            continue
        taken.append(int(i))
        occupied.add(int(i))
    return sorted(taken)


def first_spaced(idx: np.ndarray, spacing: int = SPACING) -> list[int]:
    """As the backtest: the first qualifying day, then none within `spacing` sessions."""
    out, last = [], -10 ** 9
    for i in idx:
        if i - last >= spacing:
            out.append(int(i))
            last = i
    return out


def masks(market: str, df: pd.DataFrame, bench6m, regime: pd.DataFrame, breadth: pd.Series, rs: pd.Series,
          min_turnover: float):
    c = df["Close"]
    rows = pd.Series(np.arange(1, len(df) + 1), index=df.index)
    liquid = (rows >= ind.MIN_ROWS) & ((c * df["Volume"]).rolling(20).mean() >= min_turnover)
    base, _, _ = bt._base_masks(df, bench6m, min_turnover)
    rsr = rs.reindex(df.index)
    if market == "jp":
        atrp = ind.atr(df) / c
        hot = (ind.rsi(c) > ind.RSI_HOT) | (c > c.rolling(200).mean() * 1.4)
        extra = (atrp <= 0.04) & ~hot & ~(rsr >= rules.JP_MAX_RS)
    else:
        rg = regime.reindex(df.index)
        br = breadth.reindex(df.index) * 100
        extra = (rsr >= rules.US_MIN_RS) & (rg["regime_state"] == "uptrend") & (rg["dist_days"] < rules.US_MAX_DIST_DAYS) \
            & (br >= rules.US_MIN_BREADTH)
    return liquid.fillna(False), base.fillna(False), (base & extra).fillna(False)


def outcome(df, i, edays):
    """Signal day i, entry at the next open. Current rules (with the earnings exit) and without it."""
    r = simulate.follow(df, i + 1, earn_days=edays)
    ne = simulate.exit_rules(df, i + 1, "close", earn_days=None, earn_mode=None)
    return {"r20": r.get("r20"), "r60": r.get("r60"), "intraday": r.get("intraday_ret"),
            "close": r.get("close_ret"), "close_noearn": ne["ret"], "close_exit": r.get("close_exit")}


def summarize(g: pd.DataFrame) -> dict:
    def m(col):
        s = g[col].dropna()
        return None if s.empty else round(100 * float(s.mean()), 2)
    s = g["close"].dropna()
    return {"n": int(len(g)), "r20": m("r20"), "r60": m("r60"), "intraday": m("intraday"), "close": m("close"),
            "close_noearn": m("close_noearn"), "win_close": None if s.empty else round(100 * float((s > 0).mean()), 1),
            "top10_share": None if s.empty or s[s > 0].sum() <= 0 else
            round(100 * float(s.sort_values(ascending=False).head(max(1, len(s) // 10)).clip(lower=0).sum() / s[s > 0].sum()), 1)}


def matched_diff(a: pd.DataFrame, b: pd.DataFrame, col: str = "close") -> dict:
    """Mean of (A - group) within the same entry month, weighted by A's count: removes market timing."""
    am = a.groupby("month")[col].agg(["mean", "count"])
    bm = b.groupby("month")[col].mean()
    j = am.join(bm.rename("b"), how="inner").dropna()
    if j.empty:
        return {}
    d = (j["mean"] - j["b"])
    w = j["count"]
    out = {"all": round(100 * float((d * w).sum() / w.sum()), 2), "months": int(len(j)),
           "months_above": int((d > 0).sum())}
    years = {}
    for y, jj in j.groupby(j.index.str[:4]):
        dd, ww = jj["mean"] - jj["b"], jj["count"]
        years[y] = round(100 * float((dd * ww).sum() / ww.sum()), 2)
    out["years"] = years
    return out


def main(market: str, years: int, n: int, events: bool = False) -> int:
    cfg = CFG[market]
    rng = np.random.default_rng(SEED)
    uni = jp_universe() if market == "jp" else us_universe()
    bench = ind._clean(download([cfg["bench"]], period=f"{years}y", auto_adjust=False, intraday=False)[cfg["bench"]])
    bench6m = bench["Close"] / bench["Close"].shift(ind.LOOKBACK_6M) - 1
    regime = bt.regime_series(bench)
    prices = download(uni["ticker"].tolist(), period=f"{years}y", auto_adjust=False, intraday=False)
    prices = {t: ind._clean(df) for t, df in prices.items() if df is not None and len(df) > ind.MIN_ROWS + 5}
    bad = [t for t, df in prices.items() if ((df["Close"].pct_change() > 2) | (df["Close"].pct_change() < -0.9)).any()]
    for t in bad:
        prices.pop(t)
    log(f"with history: {len(prices)} (dropped {len(bad)})")

    raw, liquid = {}, {}
    for t, df in prices.items():
        raw[t] = bt._rs_raw(df["Close"])
        liquid[t] = (df["Close"] * df["Volume"]).rolling(20).mean() >= cfg["min_turnover"]
    raw = pd.DataFrame(raw)
    raw = raw.where(pd.DataFrame(liquid).reindex(raw.index).fillna(False).astype(bool))
    rs_rating = (raw.rank(axis=1, pct=True) * 98 + 1).round()
    breadth = (pd.DataFrame({t: df["Close"] > df["Close"].rolling(50).mean() for t, df in prices.items()})
               .where(raw.notna()).mean(axis=1))

    # pass 1: candidate days per group
    cand = {"L": [], "T": [], "TF": []}
    a_days = []
    trig_fns = [("a_breakout", bt.candidate_days)]
    if market == "jp":
        trig_fns += [("b_near_high", bt.near_high_days), ("c_pullback", bt.pullback_days)]
    for k, (t, df) in enumerate(prices.items()):
        L, T, TF = masks(market, df, bench6m, regime, breadth, rs_rating[t], cfg["min_turnover"])
        last = len(df) - 2  # an entry needs the next session
        for g, msk in (("L", L), ("T", T), ("TF", TF)):
            idx = np.flatnonzero(msk.to_numpy())
            idx = idx[idx <= last]
            cand[g] += [(t, i) for i in spaced_random(idx, rng)]
        for kind, fn in trig_fns:
            idx = np.flatnonzero(fn(df, bench6m, cfg["min_turnover"]).to_numpy())
            idx = idx[idx <= last]
            a_days += [(t, i, kind) for i in first_spaced(idx)]
        if (k + 1) % 500 == 0:
            log(f"masks {k + 1}/{len(prices)}")
    for g in cand:
        log(f"{g}: {len(cand[g])} candidate entries")
        if len(cand[g]) > n:
            sel = rng.choice(len(cand[g]), n, replace=False)
            cand[g] = [cand[g][j] for j in sorted(sel)]

    edays = {}

    def ed(t):
        if t not in edays:
            edays[t] = earnings.reaction_days(prices[t], market)
        return edays[t]

    rows = []
    for g, items in cand.items():
        for k, (t, i) in enumerate(items):
            df = prices[t]
            rows.append({"group": g, "ticker": t, "date": str(df.index[i].date()), **outcome(df, i, ed(t))})
            if (k + 1) % 5000 == 0:
                log(f"{g} {k + 1}/{len(items)}")
    for k, (t, i, kind) in enumerate(a_days):
        df = prices[t]
        d = df.index[i]
        b6 = float(bench6m.get(d, np.nan))
        m = ind.compute(df.iloc[: i + 1], None if np.isnan(b6) else b6)
        rs = rs_rating.at[d, t] if d in rs_rating.index else np.nan
        rec = {"flags": [f for f in m.flags if f != "fin_unknown"], "rs_rating": None if pd.isna(rs) else float(rs)}
        reg = {"benchmark_state": str(regime.at[d, "regime_state"]) if d in regime.index else None,
               "benchmark_distribution_days_25": float(regime.at[d, "dist_days"]) if d in regime.index and not pd.isna(regime.at[d, "dist_days"]) else None,
               "pct_above_sma50": None if pd.isna(breadth.get(d, np.nan)) else 100 * float(breadth[d])}
        if not rules.check(market, rec, reg)[0]:
            continue
        rows.append({"group": "A", "trigger": kind, "ticker": t, "date": str(d.date()), **outcome(df, i, ed(t))})
        if (k + 1) % 5000 == 0:
            log(f"A {k + 1}/{len(a_days)}")
    ev = pd.DataFrame(rows)
    ev["year"] = ev["date"].str[:4]
    ev["month"] = ev["date"].str[:7]

    res = {"groups": {}, "by_year": {}, "matched_vs_A": {}}
    for g in ("L", "T", "TF", "A"):
        gg = ev[ev["group"] == g]
        res["groups"][g] = summarize(gg)
        res["by_year"][g] = {y: summarize(gy) for y, gy in gg.groupby("year")}
    if market == "jp":
        res["A_by_trigger"] = {k: summarize(gk) for k, gk in ev[ev["group"] == "A"].groupby("trigger")}
    a = ev[ev["group"] == "A"]
    for g in ("L", "T", "TF"):
        res["matched_vs_A"][g] = {c: matched_diff(a, ev[ev["group"] == g], c) for c in ("close", "r60")}
    # the benchmark over each calendar year and its average 60-session return from random days
    bc = bench["Close"]
    res["bench_year"] = {str(y): round(100 * float(s.iloc[-1] / s.iloc[0] - 1), 1) for y, s in bc.groupby(bc.index.year)}
    r60 = (bc.shift(-59) / bench["Open"].shift(-1) - 1).dropna()
    res["bench_r60_mean"] = round(100 * float(r60.mean()), 2)

    meta = {"generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "market": market,
            "years": years, "sample_cap": n, "span": [ev["date"].min(), ev["date"].max()]}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"validity_{market}.json").write_text(json.dumps({**meta, "results": res}, indent=1, default=str))
    if events:
        ev.to_csv(OUT / f"validity_events_{market}.csv.gz", index=False, compression="gzip")

    names = {"L": "liquid, any day", "T": "+ trend template and RS > benchmark", "TF": "+ market filters, no trigger",
             "A": "screener A (trigger + rules)"}
    md = [f"# Selection check {market.upper()} ({meta['span'][0]} to {meta['span'][1]})", "",
          "Returns in % of the entry, mean per trade. close = current exit rules with the stop checked on the close; "
          "noearn = the same without the earnings exit; r20/r60 = plain holding returns.", "",
          "| group | n | r20 | r60 | intraday | close | noearn | win% (close) | top10% share |",
          "|---|---|---|---|---|---|---|---|---|"]
    for g in ("L", "T", "TF", "A"):
        s = res["groups"][g]
        md.append(f"| {g}: {names[g]} | {s['n']} | {s['r20']} | {s['r60']} | {s['intraday']} | {s['close']} | "
                  f"{s['close_noearn']} | {s['win_close']} | {s['top10_share']} |")
    yrs = sorted(set(ev["year"]))
    md += ["", "## close (current rules) by entry year", "", "| group | " + " | ".join(yrs) + " |",
           "|---|" + "---|" * len(yrs)]
    for g in ("L", "T", "TF", "A"):
        md.append(f"| {g} | " + " | ".join(f"{res['by_year'][g].get(y, {}).get('close')} ({res['by_year'][g].get(y, {}).get('n', 0)})"
                                            for y in yrs) + " |")
    md += ["", "## A minus each group, same entry month (removes market timing)", "",
           "| vs | close: all | months above | " + " | ".join(yrs) + " | r60: all |", "|---|---|---|" + "---|" * len(yrs) + "---|"]
    for g in ("L", "T", "TF"):
        mc, mr = res["matched_vs_A"][g]["close"], res["matched_vs_A"][g]["r60"]
        if not mc:
            continue
        md.append(f"| {g} | {mc['all']} | {mc['months_above']}/{mc['months']} | "
                  + " | ".join(str(mc["years"].get(y)) for y in yrs) + f" | {mr.get('all')} |")
    if market == "jp":
        md += ["", "## A by trigger", "", "| trigger | n | r60 | close | noearn |", "|---|---|---|---|---|"]
        for k, s in res["A_by_trigger"].items():
            md.append(f"| {k} | {s['n']} | {s['r60']} | {s['close']} | {s['close_noearn']} |")
    md += ["", f"Benchmark ({cfg['bench']}) by calendar year: " + ", ".join(f"{y} {v}%" for y, v in res["bench_year"].items())
           + f"; mean 60-session return from a random day {res['bench_r60_mean']}%."]
    (OUT / f"validity_{market}.md").write_text("\n".join(md) + "\n")
    log("done")
    return 0


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--market", choices=["jp", "us"], required=True)
    p.add_argument("--years", type=int, default=5)
    p.add_argument("--n", type=int, default=30000)
    p.add_argument("--events", action="store_true", help="also write the per-entry table (validity_events_<m>.csv.gz)")
    a = p.parse_args()
    sys.exit(main(a.market, a.years, a.n, a.events))
