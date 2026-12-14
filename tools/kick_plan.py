"""When to run the screen: right after each close (used by .github/workflows/kick.yml and screen.yml).

Targets, Mon-Fri only (exchange holidays are not modelled; a holiday run just repeats the last session):
  jp  15:40 JST (06:40 UTC) on a Tokyo weekday, late runs allowed for 12 h
  us  22:15 UTC on a UTC weekday (after the 16:00 New York close in summer and winter), late runs allowed for 8 h
A target counts as done when data/<market>.json was generated at or after 10 minutes before it.

  python tools/kick_plan.py next DATA_DIR [market@epoch ...]  -> "market epoch" of the next target still to do
  python tools/kick_plan.py fresh DATA_DIR market epoch       -> exit 0 if that target is already done
  python tools/kick_plan.py skip DATA_DIR market              -> exit 0 if a scheduled run should not screen now

KICK_NOW (ISO time) overrides the clock for tests.
"""
import datetime as dt
import json
import os
import sys

UTC = dt.timezone.utc
JST = dt.timezone(dt.timedelta(hours=9))
EARLY = dt.timedelta(minutes=10)
# market: (time zone whose weekday counts, UTC hour, UTC minute, how late a run is still useful)
TARGETS = {
    "jp": (JST, 6, 40, dt.timedelta(hours=12)),
    "us": (UTC, 22, 15, dt.timedelta(hours=8)),
}


def now():
    s = os.environ.get("KICK_NOW")
    return dt.datetime.fromisoformat(s).astimezone(UTC) if s else dt.datetime.now(UTC)


def targets(t_now, markets=TARGETS):
    """All targets from yesterday to a week ahead, oldest first."""
    out = []
    for m in markets:
        tz, hh, mm, _ = TARGETS[m]
        for i in range(-1, 9):
            day = (t_now.astimezone(tz) + dt.timedelta(days=i)).date()
            if day.weekday() >= 5:
                continue
            out.append((dt.datetime(day.year, day.month, day.day, hh, mm, tzinfo=UTC), m))
    return sorted(out)


def generated_at(data_dir, m):
    try:
        with open(os.path.join(data_dir, f"{m}.json"), encoding="utf-8") as f:
            return dt.datetime.fromisoformat(json.load(f)["generated_at"]).astimezone(UTC)
    except (OSError, ValueError, KeyError, TypeError):
        return None


def fresh(data_dir, m, t):
    g = generated_at(data_dir, m)
    return g is not None and g >= t - EARLY


def next_target(data_dir, handled=(), t_now=None):
    t_now = t_now or now()
    for t, m in targets(t_now):
        if t + TARGETS[m][3] < t_now:  # too late to be useful
            continue
        if f"{m}@{int(t.timestamp())}" in handled or fresh(data_dir, m, t):
            continue
        return m, t
    raise SystemExit("no target found")


def should_skip(data_dir, m, t_now=None):
    """A scheduled (and therefore late) screen run: skip it while Tokyo is trading, or when
    the latest close is already screened."""
    t_now = t_now or now()
    if m == "jp":
        j = t_now.astimezone(JST)
        if j.weekday() < 5 and dt.time(8, 0) <= j.time() < dt.time(15, 35):
            return True
    passed = [t for t, mm in targets(t_now, [m]) if t <= t_now]
    return bool(passed) and fresh(data_dir, m, passed[-1])


def main(argv):
    cmd, data_dir = argv[1], argv[2]
    if cmd == "next":
        m, t = next_target(data_dir, set(argv[3:]))
        print(m, int(t.timestamp()))
        return 0
    if cmd == "fresh":
        return 0 if fresh(data_dir, argv[3], dt.datetime.fromtimestamp(int(argv[4]), UTC)) else 1
    if cmd == "skip":
        return 0 if should_skip(data_dir, argv[3]) else 1
    raise SystemExit(f"unknown command {cmd}")


if __name__ == "__main__":
    sys.exit(main(sys.argv))
