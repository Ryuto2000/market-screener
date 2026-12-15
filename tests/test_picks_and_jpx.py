import datetime as dt
import io

import pandas as pd

from screener import jpx_earnings, rules
from screener.evaluate import mark_first


def test_jp_rank_runway_then_rs_near_75():
    near = {"bdays_to_earnings": 8, "rs_rating": 75, "atr_pct": 0.01}
    far = {"bdays_to_earnings": 40, "rs_rating": 60, "atr_pct": 0.03}
    unknown = {"bdays_to_earnings": None, "rs_rating": 78, "atr_pct": 0.02}
    hot = {"bdays_to_earnings": 30, "rs_rating": 94, "atr_pct": 0.02}
    order = sorted([near, far, unknown, hot], key=lambda r: rules.rank_key("jp", r), reverse=True)
    assert order == [unknown, far, hot, near]


def test_picks_one_per_sector():
    a = [{"ticker": "1", "sector": "化学"}, {"ticker": "2", "sector": "化学"}, {"ticker": "3", "sector": "小売業"},
         {"ticker": "4", "sector": None}, {"ticker": "5", "sector": "銀行業"}]
    assert rules.picks("jp", a) == ["1", "3", "4"]
    assert rules.picks("jp", []) == []


def test_us_breadth_rule():
    up = {"benchmark_state": "uptrend", "benchmark_distribution_days_25": 2}
    assert rules.check("us", {"flags": [], "rs_rating": 92}, {**up, "pct_above_sma50": 65})[0]
    assert not rules.check("us", {"flags": [], "rs_rating": 92}, {**up, "pct_above_sma50": 55})[0]
    assert rules.check("us", {"flags": [], "rs_rating": 92}, up)[0]  # breadth unknown: not excluded


def _xlsx(rows):
    buf = io.BytesIO()
    pd.DataFrame(rows).to_excel(buf, header=False, index=False)
    return buf.getvalue()


def test_jpx_parse_finds_header_and_codes():
    rows = [["決算発表予定日一覧", None, None], [None, None, None],
            ["決算発表予定日", "コード", "会社名"],
            [dt.datetime(2027, 1, 14), 3543, "コメダ"],
            ["2027/02/05", "71640", "全国保証"],
            ["未定", "4665", "ダスキン"],
            [dt.datetime(2027, 2, 10), "130A", "テスト"]]
    got = jpx_earnings.parse(_xlsx(rows))
    assert got == {"3543": dt.date(2027, 1, 14), "7164": dt.date(2027, 2, 5), "130A": dt.date(2027, 2, 10)}


def test_jpx_file_urls():
    html = '<a href="/listing/event-schedules/financial-announcement/x-att/kessan10_1204.xlsx">a</a>'
    assert jpx_earnings.file_urls(html) == [
        "https://www.jpx.co.jp/listing/event-schedules/financial-announcement/x-att/kessan10_1204.xlsx"]


def test_mark_first_gap():
    dates = ["2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04", "2026-12-07", "2026-12-08", "2026-12-09"]
    rows = []
    for i, d in enumerate(dates):
        rows.append({"ticker": "X", "signal_date": d, "rank": "A" if i in (0, 1, 6) else "B"})
        rows.append({"ticker": "Y", "signal_date": d, "rank": "A"})
    ev = mark_first(pd.DataFrame(rows))
    x = ev[(ev["ticker"] == "X") & (ev["rank"] == "A")].sort_values("signal_date")["first_a"].tolist()
    assert x == [True, False, True]  # back after 5 lists without A
    y = ev[ev["ticker"] == "Y"].sort_values("signal_date")["first_a"].tolist()
    assert y == [True] + [False] * 6


def test_live_reads_a_more(tmp_path, monkeypatch):
    import json
    from screener import evaluate
    day = {"market_regime": {}, "picks": ["1.T"],
           "A": [{"ticker": "1.T", "date": "2026-12-15"}],
           "A_more": [{"ticker": "2.T", "date": "2026-12-15"}],
           "B": [{"ticker": "3.T", "date": "2026-12-15"}]}
    (tmp_path / "2026-12-15_jp.json").write_text(json.dumps(day))
    monkeypatch.setattr(evaluate, "HIST", tmp_path)
    ev = evaluate.load_signals("jp").set_index("ticker")
    assert ev.loc["2.T", "rank"] == "A" and bool(ev.loc["2.T", "first_a"])
    assert bool(ev.loc["1.T", "picked"]) and not bool(ev.loc["2.T", "picked"])
    assert ev.loc["3.T", "rank"] == "B"
