"""Recompute official schedule bounds; no contribution or review decisions."""
import datetime as dt
import json
import re
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).parent
UTC = dt.timezone.utc
NY = ZoneInfo("America/New_York")
BJT = ZoneInfo("Asia/Shanghai")


def timestamp(value):
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))


def lower_bound(submitted):
    local = submitted.astimezone(NY)
    for delta in range(8):
        day = local.date() + dt.timedelta(days=delta)
        if day.weekday() > 4:
            continue
        deadline = dt.datetime.combine(day, dt.time(14), NY)
        if deadline < local:
            continue
        announcement_day = day + dt.timedelta(days=2 if day.weekday() == 4 else 0)
        return dt.datetime.combine(announcement_day, dt.time(20), NY).astimezone(UTC)
    raise ValueError(submitted)


def rows(pattern):
    result = {}
    for path in sorted(ROOT.glob(pattern)):
        data = json.loads(path.read_text())
        for item in data.get("data", []):
            result[item["id"]] = (path.name, item)
    return result


if __name__ == "__main__":
    import sys
    data = rows("REPAIR_DC_*_P*_20261106.json" if sys.argv[1:] == ["discovery"] else "REPAIR_DATE_*_20261106.json")
    if sys.argv[1:] == ["verify"]:
        from repair_read_20261106 import Document
        passed = []
        for doi, (_, item) in sorted(data.items()):
            identity = doi.split("arxiv.")[1]
            values = [d["date"] for d in item["attributes"].get("dates", []) if d.get("dateType") == "Submitted" and d.get("dateInformation") == "v1"]
            candidates = [ROOT / name for name in [f"SUP_AB_{identity}_20261015.html", f"signal_{identity}.html", f"SUP_TAIL_AB_{identity}_20261015.html", f"SUP_TAIL3_AB_{identity}_20261015.html", f"REPAIR_AB_{identity}_20261106.html"]]
            source = next((p for p in candidates if p.exists()), None)
            if source is None:
                print("MISSING ORIGINAL", identity)
                continue
            doc = Document()
            raw = source.read_text()
            doc.feed(raw)
            history = " ".join(n.text() for n in doc.root.walk() if "submission-history" in n.attrs.get("class", ""))
            matches = re.findall(r"\[v1\]\s*([A-Z][a-z]{2},\s*\d{1,2} [A-Z][a-z]{2} \d{4} \d\d:\d\d:\d\d UTC)", history)
            actual = [dt.datetime.strptime(" ".join(m.split()), "%a, %d %b %Y %H:%M:%S UTC").replace(tzinfo=UTC) for m in matches]
            if len(actual) == 1 and len(values) == 1 and actual[0] == timestamp(values[0]) and doi.lower() in raw.lower():
                passed.append(identity)
            else:
                print("VERIFY GAP", identity, source.name, matches, values, "DOI present", doi.lower() in raw.lower())
        print("VERIFIED", len(passed), " ".join(passed))
        sys.exit(0)
    counts = {}
    print("| DOI/arXiv | Submitted v1 UTC | registered UTC | 最早界UTC | 联合日/缺层 | 原件 |")
    print("| --- | --- | --- | --- | --- | --- |")
    for doi, (name, item) in sorted(data.items()):
        a = item["attributes"]
        submitted = [d["date"] for d in a.get("dates", []) if d.get("dateType") == "Submitted" and d.get("dateInformation") == "v1"]
        client = item.get("relationships", {}).get("client", {}).get("data", {}).get("id")
        if len(submitted) != 1 or client != "arxiv.content" or a.get("state") != "findable":
            print("INVALID", doi, submitted, client, a.get("state"))
            continue
        low, high = lower_bound(timestamp(submitted[0])), timestamp(a["registered"])
        ld, hd = low.astimezone(BJT).date(), high.astimezone(BJT).date()
        day = str(ld) if low <= high and ld == hd else "跨日待恢复" if low <= high else "冲突待恢复"
        counts[day] = counts.get(day, 0) + 1
        print(f"| {doi.rsplit('.',2)[-2]}.{doi.rsplit('.',2)[-1]} | {submitted[0]} | {a['registered']} | {low.isoformat()} | {day} | [{name}]({name}) |")
    print("COUNTS", json.dumps(counts, ensure_ascii=False))
