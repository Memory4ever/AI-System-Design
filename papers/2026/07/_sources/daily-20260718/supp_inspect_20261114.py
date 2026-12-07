"""Inspect explicitly selected raw leads; no admission decisions or writes."""
import importlib.util
import json
from pathlib import Path
import sys
import re
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parent

class PlainText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "svg", "noscript"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "svg", "noscript"):
            self.skip = max(0, self.skip - 1)

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.parts.append(data.strip())


if "--html" in sys.argv:
    for arg_index, identity in enumerate(sys.argv[1:], start=1):
        if not identity.isdigit() or sys.argv[arg_index - 1] in ("--limit", "--start"):
            continue
        raw = json.loads((ROOT / f"SUP_RAW_HTML_{identity}_20261114.json").read_text())
        parser = PlainText()
        source = raw.get("text", "")
        if "--abstract" in sys.argv:
            abstract = re.search(r'<div[^>]*class="[^"]*\bltx_abstract\b[^"]*"[^>]*>.*?</div>', source, re.S)
            if abstract:
                source = abstract.group()
            else:
                raise ValueError(f"No exact abstract container for {identity}; inspect explicit section instead")
        parser.feed(source)
        body = " \n".join(parser.parts)
        if "--start" in sys.argv:
            body = body[int(sys.argv[sys.argv.index("--start") + 1]):]
        print("\nEXACT HTML v1", identity, raw.get("url"), raw.get("error", ""))
        print(body[:int(sys.argv[sys.argv.index("--limit") + 1])] if "--limit" in sys.argv else body)
    raise SystemExit

SPEC = importlib.util.spec_from_file_location("date_rules", ROOT.parents[4] / "scripts/arxiv_publication_date.py")
RULES = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RULES)
records = []
for page in (1, 2):
    raw = json.loads((ROOT / f"SUP_RAW_DATACITE_REG_P{page}_20261114.json").read_text())
    records.extend(json.loads(raw["text"])["data"])
for record in records:
    identity = record["id"].split("arxiv.")[-1]
    if identity.split(".")[-1] not in sys.argv[1:]:
        continue
    attrs = record["attributes"]
    bound = RULES.publication_date_envelope(record, identity)
    print("\n", identity, "; ".join(x["title"] for x in attrs["titles"]))
    print("DATE", attrs.get("version"), attrs.get("registered"), attrs.get("dates"), bound["bounded_bjt_date"], bound["reasons"])
    for description in attrs.get("descriptions", []):
        print(description.get("descriptionType"), description.get("description"))
