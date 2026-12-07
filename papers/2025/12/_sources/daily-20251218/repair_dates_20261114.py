"""Recover finite, named event dates; do not make contribution decisions."""
from datetime import datetime, timedelta, time, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from html.parser import HTMLParser
from zoneinfo import ZoneInfo
import json
import re

ROOT = Path(__file__).parent
NEW = "13001 13008 13015 13019 13030 13040 13043 13055 13063 13070 13072 13074 13080 13090 13109 13169 13177 13240 13250 13276 13278 13279 13281 13285 13286 13290 13313 13330 13337 13360 13380 13438 13465 13472 13492 13494 13510 13534 13559 13573 13586 13598 13604 13608 13609 13618 13632 13636 13644 13655 13671 13676 13752 13762 13771 13860 13884 13914 13953 13961 13980 14017 14019 14031 14044 14064 14067 14068 14157 14628 14755 14762 15784 15790 20647".split()
OLD = "14100 14118 14142 14151 14220 14233 14256 14273 14313 14427 14448 14481 14527 14600 14661 14666 14681 14879 14880 14895 14946 15000 14217 14284 14699 14938 14614 14691 14141 14257 14320 14766 20649 14252 14336 14792 14474 14565 19720 14806 14244 14531 14332 14856 14652 14754 14865 14982 15047 15068 14237 14549 14954 15052 14391 14698 14925 14645 14801 15033 15641 14770 14166 14177 14395 14420 14654 14944 14805 14870 15011 14860 15076 15793 14917 14253 15002 14234 22147 14757 13488 13194 14080 13996 13525 14102 14884 15003 14500 14990 14706 14503".split()
IDS = sorted({"2512." + x for x in NEW + OLD + ["14442"]} | {"2601.11557", "2602.22224", "2601.19910", "2602.22225", "2601.03263", "2601.08837"})


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def fetch(url, name):
    path = ROOT / name
    if path.exists():
        return path.read_bytes()
    started = datetime.now(timezone.utc).isoformat()
    try:
        with urlopen(Request(url, headers={"User-Agent": "Research-date-audit/1.0"}), timeout=35) as response:
            raw = response.read()
            status = response.status
        path.write_bytes(raw)
        outcome = {"url": url, "started": started, "status": status, "bytes": len(raw)}
    except Exception as exc:
        outcome = {"url": url, "started": started, "error": str(exc)}
        raw = None
    (ROOT / (name + ".request.json")).write_text(json.dumps(outcome, indent=2) + "\n")
    return raw


def lower_bound(submitted):
    eastern = submitted.astimezone(ZoneInfo("America/New_York"))
    day = eastern.date()
    if eastern.time() > time(14):
        day += timedelta(days=1)
    while day.weekday() > 4:
        day += timedelta(days=1)
    if day.weekday() == 4:
        day += timedelta(days=2)
    return datetime.combine(day, time(20), ZoneInfo("America/New_York"))


rows = []
for identity in IDS:
    raw = fetch("https://api.datacite.org/dois/10.48550/arXiv." + identity, "REPAIR_DC_" + identity + "_20261114.json")
    row = {"id": identity, "old77": identity in {"2512." + x for x in NEW} | {"2601.11557", "2602.22224"}}
    if raw:
        data = json.loads(raw)["data"]
        attrs = data["attributes"]
        row.update({key: attrs.get(key) for key in ("doi", "state", "created", "registered", "version")})
        row["client"] = data["relationships"]["client"]["data"]["id"]
        row["title"] = attrs["titles"][0]["title"]
        row["dates"] = attrs.get("dates", [])
    files = list(ROOT.glob("RAW_AB_" + identity + "v1_20261015.html"))
    absraw = files[0].read_bytes() if files else fetch("https://arxiv.org/abs/" + identity + "v1", "REPAIR_AB_" + identity + "v1_20261114.html")
    if absraw:
        parser = Text()
        parser.feed(absraw.decode("utf-8", errors="replace"))
        content = " ".join(" ".join(parser.parts).split())
        row["abs_source"] = files[0].name if files else "REPAIR_AB_" + identity + "v1_20261114.html"
        history = content.split("Submission history", 1)[-1]
        match = re.search(r"\[v1\]\s*(?:\S{3}, )?(\d{1,2} \S{3} \d{4} \d{2}:\d{2}:\d{2}) UTC", history)
        if match:
            submitted = datetime.strptime(match[1], "%d %b %Y %H:%M:%S").replace(tzinfo=timezone.utc)
            row["v1_submitted_utc"] = submitted.isoformat()
            lower = lower_bound(submitted)
            row["earliest_schedule_bjt"] = lower.astimezone(ZoneInfo("Asia/Shanghai")).isoformat()
            if row.get("registered") and row.get("client") == "arxiv.content" and row.get("state") == "findable":
                upper = datetime.fromisoformat(row["registered"].replace("Z", "+00:00"))
                row["upper_registered_bjt"] = upper.astimezone(ZoneInfo("Asia/Shanghai")).isoformat()
                if lower <= upper:
                    lowerday = lower.astimezone(ZoneInfo("Asia/Shanghai")).date()
                    upperday = upper.astimezone(ZoneInfo("Asia/Shanghai")).date()
                    row["bounded_day"] = str(lowerday) if lowerday == upperday else None
                else:
                    row["conflict"] = "schedule lower is later than registered upper"
        row["comments_history"] = content[content.find("Comments:"):content.find("Submission history") + 500] if "Comments:" in content else history[:500]
        row["notice_terms"] = [term for term in ("withdrawn", "retracted", "erratum", "correction") if term in content.lower()]
    rows.append(row)
    (ROOT / "REPAIR_DATE_FIELDS_20261114.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: row.get(k) for k in ("id", "title", "v1_submitted_utc", "registered", "bounded_day", "conflict", "notice_terms")}, ensure_ascii=False), flush=True)
