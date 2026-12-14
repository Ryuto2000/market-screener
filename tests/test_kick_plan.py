import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import kick_plan as kp  # noqa: E402

UTC = dt.timezone.utc


def at(s):
    return dt.datetime.fromisoformat(s).astimezone(UTC)


def write(d, jp=None, us=None):
    for m, g in (("jp", jp), ("us", us)):
        (d / f"{m}.json").write_text(json.dumps({"generated_at": g} if g else {}))


def test_monday_morning_waits_for_the_tokyo_close(tmp_path):
    # Mon 03:58 JST (the time a late kick dispatched on 12/9): Friday's data is in, nothing to do until 15:40 JST
    write(tmp_path, jp="2026-12-11T23:52:29+00:00", us="2026-12-12T11:47:00+00:00")
    m, t = kp.next_target(tmp_path, t_now=at("2026-12-13T18:58:00+00:00"))
    assert (m, t) == ("jp", at("2026-12-14T06:40:00+00:00"))


def test_late_tokyo_run_still_dispatched_same_evening(tmp_path):
    write(tmp_path, jp="2026-12-11T23:52:29+00:00", us="2026-12-12T11:47:00+00:00")
    m, t = kp.next_target(tmp_path, t_now=at("2026-12-14T09:10:00+00:00"))
    assert (m, t) == ("jp", at("2026-12-14T06:40:00+00:00"))


def test_us_after_jp_is_done(tmp_path):
    write(tmp_path, jp="2026-12-14T06:40:30+00:00", us="2026-12-12T11:47:00+00:00")
    m, t = kp.next_target(tmp_path, t_now=at("2026-12-14T06:50:00+00:00"))
    assert (m, t) == ("us", at("2026-12-14T22:15:00+00:00"))


def test_handled_target_is_skipped(tmp_path):
    # just dispatched, the new data is not on main yet
    write(tmp_path, jp="2026-12-11T23:52:29+00:00", us="2026-12-12T11:47:00+00:00")
    t = at("2026-12-14T06:40:00+00:00")
    m, t2 = kp.next_target(tmp_path, {f"jp@{int(t.timestamp())}"}, t_now=at("2026-12-14T06:41:00+00:00"))
    assert (m, t2) == ("us", at("2026-12-14T22:15:00+00:00"))


def test_weekend_goes_to_monday(tmp_path):
    write(tmp_path, jp="2026-12-11T06:40:30+00:00", us="2026-12-11T22:16:00+00:00")
    m, t = kp.next_target(tmp_path, t_now=at("2026-12-12T09:00:00+00:00"))
    assert (m, t) == ("jp", at("2026-12-14T06:40:00+00:00"))


def test_friday_us_close_counts_on_saturday_morning_jst(tmp_path):
    write(tmp_path, jp="2026-12-11T06:40:30+00:00", us="2026-12-10T22:16:00+00:00")
    m, t = kp.next_target(tmp_path, t_now=at("2026-12-11T23:00:00+00:00"))
    assert (m, t) == ("us", at("2026-12-11T22:15:00+00:00"))


def test_scheduled_jp_run_skipped_while_tokyo_trades(tmp_path):
    # the 12/2 03:24 UTC run produced a half-day bar
    write(tmp_path, jp="2026-12-01T15:52:08+00:00")
    assert kp.should_skip(tmp_path, "jp", t_now=at("2026-12-02T03:24:00+00:00"))


def test_scheduled_run_skipped_when_close_already_screened(tmp_path):
    write(tmp_path, jp="2026-12-07T06:40:30+00:00", us="2026-12-07T22:16:00+00:00")
    assert kp.should_skip(tmp_path, "jp", t_now=at("2026-12-07T15:01:00+00:00"))
    assert kp.should_skip(tmp_path, "us", t_now=at("2026-12-08T07:48:00+00:00"))


def test_scheduled_run_goes_ahead_when_data_is_old(tmp_path):
    write(tmp_path, jp="2026-12-07T20:07:30+00:00", us="2026-12-07T07:00:00+00:00")
    assert not kp.should_skip(tmp_path, "jp", t_now=at("2026-12-08T15:23:00+00:00"))
    assert not kp.should_skip(tmp_path, "us", t_now=at("2026-12-08T07:48:00+00:00"))


def test_missing_file_is_not_fresh(tmp_path):
    assert not kp.fresh(tmp_path, "jp", at("2026-12-14T06:40:00+00:00"))
