import os
import re
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import urllib.request
import icalendar
import recurring_ical_events

ICAL_URL = os.environ["ICAL_URL"]
README_PATH = "README.md"
MAX_EVENTS = 10
TZ = ZoneInfo("Asia/Tokyo")

def fetch_events():
    req = urllib.request.Request(ICAL_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as res:
        cal = icalendar.Calendar.from_ical(res.read())

    today = datetime.now(TZ).date()
    end_search = today + timedelta(days=365)
    events = recurring_ical_events.of(cal).between(today, end_search)

    parsed = []
    for ev in events:
        summary = str(ev.get("SUMMARY", "予定あり")).strip()
        # LOCATIONを取得（未設定や空白のみの場合は空文字にする）
        location = str(ev.get("LOCATION", "")).strip()

        dtstart = ev.get("DTSTART").dt
        dtend = ev.get("DTEND").dt if ev.get("DTEND") else dtstart

        if isinstance(dtstart, datetime):
            start_d = dtstart.astimezone(TZ).date()
            end_d = dtend.astimezone(TZ).date()
        else:
            start_d = dtstart
            end_d = dtend - timedelta(days=1) if dtend > dtstart else dtstart

        if end_d < today:
            continue

        parsed.append((start_d, end_d, summary, location))

    parsed.sort(key=lambda x: (x[0], x[1], x[2]))
    return parsed[:MAX_EVENTS]

def format_markdown(events):
    if not events:
        return "- 直近の予定はありません"

    lines = []
    for start_d, end_d, summary, location in events:
        if start_d == end_d:
            date_str = start_d.strftime("%Y/%m/%d (%a)")
        else:
            date_str = f"{start_d.strftime('%Y/%m/%d (%a)')} - {end_d.strftime('%m/%d (%a)')}"

        # 場所が入っていれば全角スペース＋全角カッコで追記
        loc_str = f" （{location}）" if location else ""
        lines.append(f"- **{date_str}**: {summary}{loc_str}")
    return "\n".join(lines)

def update_readme(content_md):
    with open(README_PATH, "r", encoding="utf-8") as f:
        readme = f.read()

    pattern = r"(<!-- CALENDAR:START -->)(.*?)(<!-- CALENDAR:END -->)"
    replacement = f"\\1\n{content_md}\n\\3"
    new_readme = re.sub(pattern, replacement, readme, flags=re.DOTALL)

    if new_readme != readme:
        with open(README_PATH, "w", encoding="utf-8") as f:
            f.write(new_readme)
        print("README updated.")
    else:
        print("No changes.")

if __name__ == "__main__":
    events = fetch_events()
    md = format_markdown(events)
    update_readme(md)
