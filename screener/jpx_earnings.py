"""Scheduled earnings dates for Tokyo listings from JPX ("決算発表予定日").

JPX posts Excel files on its financial-announcement page, one per period end, with the scheduled
announcement date of each company that has decided it. Yahoo's calendar is empty for most Tokyo
listings, so this fills next_earnings for Japan. Companies that have not set a date are missing;
those stay unknown (the daily report checks them by hand).
"""
from __future__ import annotations

import datetime as dt
import io
import re

import pandas as pd
import requests

from .universe import UA

PAGE = "https://www.jpx.co.jp/listing/event-schedules/financial-announcement/index.html"


def file_urls(html: str, base: str = PAGE) -> list[str]:
    links = re.findall(r'href="([^"]+\.xlsx?)"', html)
    return sorted({requests.compat.urljoin(base, u) for u in links})


def _code(x) -> str | None:
    s = str(x).strip()
    if s.endswith(".0"):
        s = s[:-2]
    s = s.upper()
    if re.fullmatch(r"[0-9A-Z]{5}", s) and s.endswith("0"):
        s = s[:4]  # 5-character codes carry a trailing check digit "0"
    return s if re.fullmatch(r"[0-9][0-9A-Z]{3}", s) else None


def _date(x) -> dt.date | None:
    if isinstance(x, (dt.datetime, pd.Timestamp)):
        return x.date()
    if isinstance(x, dt.date):
        return x
    m = re.search(r"(20\d\d)[/\-.年](\d{1,2})[/\-.月](\d{1,2})", str(x))
    if m:
        try:
            return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            return None
    return None


def parse(content: bytes) -> dict[str, dt.date]:
    """{code: scheduled date} from one JPX file. The header row is found by its 'コード' cell."""
    out: dict[str, dt.date] = {}
    sheets = pd.read_excel(io.BytesIO(content), header=None, sheet_name=None)
    for raw in sheets.values():
        hdr = None
        for i in range(min(len(raw), 30)):
            cells = [str(c).strip() for c in raw.iloc[i].tolist()]
            if any(c.startswith("コード") for c in cells) and any("予定日" in c for c in cells):
                hdr = i
                break
        if hdr is None:
            continue
        cells = [str(c).strip() for c in raw.iloc[hdr].tolist()]
        ci = next(j for j, c in enumerate(cells) if c.startswith("コード"))
        di = next(j for j, c in enumerate(cells) if "予定日" in c)
        for _, row in raw.iloc[hdr + 1:].iterrows():
            code, day = _code(row.iloc[ci]), _date(row.iloc[di])
            if code and day:
                out[code] = min(day, out[code]) if code in out else day
    return out


def schedule(today: dt.date | None = None) -> dict[str, str]:
    """{code: next scheduled date (ISO)} for dates on or after today. Empty on any failure."""
    today = today or dt.date.today()
    try:
        page = requests.get(PAGE, headers=UA, timeout=60)
        page.raise_for_status()
        urls = file_urls(page.text)
    except requests.RequestException:
        return {}
    best: dict[str, dt.date] = {}
    for u in urls:
        try:
            r = requests.get(u, headers=UA, timeout=60)
            r.raise_for_status()
            got = parse(r.content)
        except Exception:  # noqa: BLE001 - one bad file must not stop the run
            continue
        for code, day in got.items():
            if day >= today and (code not in best or day < best[code]):
                best[code] = day
    return {k: v.isoformat() for k, v in best.items()}
