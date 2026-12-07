"""Mechanical projections of original records; stdout is not a review verdict."""
import argparse
import json
import pathlib
import re
import xml.etree.ElementTree as ET
import datetime as dt
from zoneinfo import ZoneInfo
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.skip += 1
        if tag in {"p", "h1", "h2", "h3", "h4", "tr", "li", "section", "div"}:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"script", "style"}:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def old_ids():
    namespace = {}
    source = (ROOT / "SUP_extract_arxiv_20261015.py").read_text()
    exec(source[:source.index("root =")], namespace)
    identities = set()
    for name in ["MODEL", "LEARNING", "SYSTEM", "AGENT", "MULTI", "MODEL_NARROW", "LEARNING_NARROW"]:
        parser = namespace["Search"]()
        parser.feed((ROOT / f"SUP_ARXIV_{name}_20261015.html").read_text())
        identities.update(row["id"] for row in parser.rows)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for name in ["arxiv_batch_v1.xml", "arxiv_tail_v1.xml"]:
        tree = ET.parse(ROOT / name)
        identities.update(re.search(r"(\d{4}\.\d{5})", entry.find("a:id", ns).text)[1]
                          for entry in tree.findall("a:entry", ns))
    excluded = "15061 15074 14233 14181 14227 14435 14903 14722 14632 14600 15733 14688 14606 14528 16700 14446 14554 14445 14977 14967 14210 14365 14738 15005 17624 17604 15029 14918 14897 14865 14860 14618 14601 14286 15090 14900 14685 14638 14631 14481 14642 14661 15083".split()
    identities -= {"2511." + suffix for suffix in excluded}
    identities.discard("2512.00049")
    return sorted(identities)


parser = argparse.ArgumentParser()
parser.add_argument("mode", choices=["text", "abstract", "old-ids", "date-fields", "discover-titles", "joint"])
parser.add_argument("file", nargs="?")
parser.add_argument("--start", type=int, default=0)
parser.add_argument("--end", type=int, default=30000)
args = parser.parse_args()
if args.mode in {"text", "abstract"}:
    p = Text()
    p.feed((ROOT / args.file).read_text())
    lines = [re.sub(r"\s+", " ", line).strip() for line in "".join(p.parts).splitlines()]
    text = "\n".join(line for line in lines if line)
    if args.mode == "abstract":
        start = text.find("[Submitted")
        end = text.find("Full-text links:")
        if start < 0 or end < 0:
            raise SystemExit("Abstract bounds unavailable")
        text = text[start:end]
    print(text[args.start:args.end])
    print("TOTAL_CHARACTERS", len(text))
elif args.mode == "old-ids":
    print(" ".join(old_ids()))
    print("COUNT", len(old_ids()))
elif args.mode == "date-fields":
    for identity in old_ids():
        p = ROOT / f"REPAIR_datacite-{identity}.json"
        if not p.exists():
            print(identity, "MISSING")
            continue
        x = json.loads(p.read_text())["data"]
        a = x["attributes"]
        print(json.dumps(dict(id=identity, client=x["relationships"]["client"]["data"]["id"],
                              state=a["state"], registered=a["registered"], dates=a["dates"],
                              title=a["titles"][0]["title"]), ensure_ascii=False))
elif args.mode == "discover-titles":
    rows = {}
    for p in ROOT.glob("REPAIR_discover-*.json"):
        if "receipt" not in p.name:
            for row in json.loads(p.read_text()).get("data", []):
                rows[row["id"]] = row
    for key, row in sorted(rows.items()):
        print(key, row["attributes"]["titles"][0]["title"])
    print("UNIQUE", len(rows))
elif args.mode == "joint":
    rows = {}
    paths = {}
    for p in ROOT.glob("REPAIR_discover-*.json"):
        if "receipt" not in p.name:
            for row in json.loads(p.read_text()).get("data", []):
                identity = row["id"].split("arxiv.")[-1]
                rows[identity] = row
                paths[identity] = p.name
    for prefix in ["datacite", "dc2"]:
        for p in ROOT.glob(f"REPAIR_{prefix}-*.json"):
            if "receipt" in p.name or p.stat().st_size == 0:
                continue
            payload = json.loads(p.read_text())
            row = payload.get("data")
            if row:
                identity = row["id"].split("arxiv.")[-1]
                rows[identity] = row
                paths[identity] = p.name
    for identity in old_ids():
        x = rows.get(identity)
        if x is None:
            print(identity, "MISSING")
            continue
        a = x["attributes"]
        submitted = [d["date"] for d in a["dates"] if d["dateType"] == "Submitted" and d.get("dateInformation") == "v1"]
        if len(submitted) != 1 or "T" not in submitted[0]:
            print(identity, "NONUNIQUE_OR_IMPRECISE", submitted)
            continue
        s = dt.datetime.fromisoformat(submitted[0].replace("Z", "+00:00")).astimezone(ZoneInfo("America/New_York"))
        day = s.date()
        if s.hour >= 14:
            day += dt.timedelta(days=1)
        if day.weekday() == 4:
            day += dt.timedelta(days=2)
        elif day.weekday() == 5:
            day += dt.timedelta(days=2)
        elif day.weekday() == 6:
            day += dt.timedelta(days=1)
        lower = dt.datetime.combine(day, dt.time(20), ZoneInfo("America/New_York")).astimezone(ZoneInfo("Asia/Shanghai"))
        upper = dt.datetime.fromisoformat(a["registered"].replace("Z", "+00:00")).astimezone(ZoneInfo("Asia/Shanghai"))
        ok = x["relationships"]["client"]["data"]["id"] == "arxiv.content" and a["state"] == "findable"
        verdict = "SAME_DAY" if ok and lower <= upper and lower.date() == upper.date() else "CROSS_OR_CONFLICT"
        print(identity, verdict, submitted[0], lower.isoformat(), upper.isoformat(), paths[identity])
