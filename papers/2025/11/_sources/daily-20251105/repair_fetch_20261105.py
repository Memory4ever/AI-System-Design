"""Finite primary metadata recovery for this day only; never edits old captures."""
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent


def fetch(name, url, data=None, headers=None):
    target = ROOT / name
    if target.exists():
        return target.read_bytes()
    request = urllib.request.Request(url, data=data, headers=headers or {})
    receipt = {"url": url, "at": datetime.now(timezone.utc).isoformat(),
               "method": request.get_method(), "headers": headers, "body": data.decode() if data else None}
    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            raw = response.read()
            receipt["status"] = response.status
        target.write_bytes(raw)
        receipt["bytes"] = len(raw)
    except Exception as error:
        raw = b""
        receipt["error"] = str(error)
    (ROOT / (name + ".receipt.json")).write_text(json.dumps(receipt, indent=2))
    return raw


if __name__ == "__main__":
    ns = {"a": "http://www.w3.org/2005/Atom"}
    entries = {}
    for name in ["SUP_ARXIV_MODEL_20261013.raw", "SUP_ARXIV_SYSTEM_20261013.raw",
                 "SUP_MONTH_RELATED_20261013.raw", "SUP_MONTH_THREE_20261013.raw",
                 "SUP_OLD_CURRENT_ATOM_20261013.raw"]:
        for entry in ET.fromstring((ROOT / name).read_bytes()).findall("a:entry", ns):
            identity = entry.findtext("a:id", namespaces=ns).split("/abs/")[-1]
            entries[re.sub(r"v\d+$", "", identity)] = identity
    ids = sorted(entries)
    records = {}
    for start in range(0, len(ids), 50):
        query = " OR ".join("doi:10.48550/arxiv." + identity for identity in ids[start:start+50])
        url = "https://api.datacite.org/dois?" + urllib.parse.urlencode({
            "client-id": "arxiv.content", "query": query, "page[size]": 100})
        raw = fetch(f"REPAIR_DATACITE_BATCH_{start:03d}_20261105.json", url)
        if raw:
            result = json.loads(raw)
            print("batch", start, "total", result.get("meta", {}).get("total"), flush=True)
            for record in result.get("data", []):
                records[record["id"].lower().split("arxiv.")[-1]] = record
    if "--discovery" in sys.argv:
        records = {}
        for path in ROOT.glob("REPAIR_DISCOVERY_*_20261105.json"):
            payload = json.loads(path.read_bytes())
            if not isinstance(payload, dict):
                continue
            for record in payload.get("data", []):
                records[record["id"].lower().split("arxiv.")[-1]] = record
        ids = sorted(records)
        entries = {identity: identity + "v" + str(record["attributes"]["version"]) for identity, record in records.items()}
    rows = []
    for identity in ids:
        record = records.get(identity)
        if not record:
            rows.append({"id": identity, "error": "not returned"})
            continue
        a = record["attributes"]
        submitted = [d["date"] for d in a["dates"] if d["dateType"] == "Submitted" and d.get("dateInformation") == "v1"]
        row = {"id": identity, "current": entries[identity], "title": a["titles"],
               "client": record["relationships"]["client"]["data"]["id"],
               "state": a["state"], "registered": a.get("registered"), "v1Submitted": submitted,
               "dates": a["dates"]}
        if len(submitted) == 1 and a.get("registered"):
            dt = datetime.fromisoformat(submitted[0].replace("Z", "+00:00")).astimezone(ZoneInfo("America/New_York"))
            # Friday before cutoff announces Sunday; later weekend submissions Monday.
            day = dt.date()
            if dt.hour >= 14:
                day += timedelta(days=1)
            while day.weekday() >= 5:
                day += timedelta(days=1)
            if day.weekday() == 4:
                day += timedelta(days=2)
            lower = datetime(day.year, day.month, day.day, 20, tzinfo=ZoneInfo("America/New_York"))
            upper = datetime.fromisoformat(a["registered"].replace("Z", "+00:00"))
            bj = ZoneInfo("Asia/Shanghai")
            row["earliestScheduled"] = lower.isoformat()
            row["latestRegistered"] = upper.isoformat()
            row["boundedBJT"] = str(lower.astimezone(bj).date()) if lower <= upper and lower.astimezone(bj).date() == upper.astimezone(bj).date() and row["client"] == "arxiv.content" and row["state"] == "findable" else None
        rows.append(row)
    output = "REPAIR_DISCOVERY_BOUNDS_20261105.json" if "--discovery" in sys.argv else "REPAIR_DATE_BOUNDS_20261105.json"
    (ROOT / output).write_text(json.dumps(rows, ensure_ascii=False, indent=2))
    from collections import Counter
    print(Counter(row.get("boundedBJT", "error") for row in rows))
