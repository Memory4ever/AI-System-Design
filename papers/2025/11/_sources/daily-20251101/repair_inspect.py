"""Read saved originals without executing page scripts."""
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
import re

ROOT = Path(__file__).resolve().parent


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "math" and not self.skip:
            formula = dict(attrs).get("alttext")
            if formula:
                self.parts.append("$" + formula + "$")
        if tag in ("script", "style", "math"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "math"):
            self.skip = max(0, self.skip - 1)

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.parts.append(data.strip())


def text(raw):
    parser = Text()
    parser.feed(raw)
    return "\n".join(parser.parts)


def records():
    return {entry["id"].rsplit(".", 1)[-1]: entry
            for path in ROOT.glob("REPAIR_REGISTERED_*_V2_1.raw")
            for entry in json.loads(path.read_text())["data"]}


if __name__ == "__main__":
    if sys.argv[1] == "event":
        for name in sys.argv[2:]:
            print("\n###", name)
            page = text((ROOT / name).read_text())
            print(page.split("Full-text links:", 1)[0])
    elif sys.argv[1] == "sections":
        for name in sys.argv[2:]:
            raw = (ROOT / name).read_text()
            print("###", name)
            for match in re.finditer(r'<h([234])\b[^>]*>(.*?)</h\1>', raw, re.S):
                print(text(match.group(2)).replace("\n", " "))
    elif sys.argv[1] == "slice":
        raw = (ROOT / sys.argv[2]).read_text()
        start = raw.index('<section id="' + sys.argv[3] + '"')
        end = raw.index('<section id="' + sys.argv[4] + '"') if len(sys.argv) > 4 else len(raw)
        print(text(raw[start:end]))
    elif sys.argv[1] == "metadata":
        data = records()
        keys = sorted(data) if len(sys.argv) < 3 else sys.argv[2].split(",")
        for key in keys:
            item = data[key]["attributes"]
            print("\n###", key, item["titles"][0]["title"])
            print("subjects:", [s["subject"] for s in item.get("subjects", [])])
            print("dates:", item.get("dates"), "registered:", item.get("registered"))
            for abstract in item.get("descriptions", []):
                print(abstract["description"])
    else:
        for name in sys.argv[1:]:
            print("\n###", name)
            print(text((ROOT / name).read_text()))
