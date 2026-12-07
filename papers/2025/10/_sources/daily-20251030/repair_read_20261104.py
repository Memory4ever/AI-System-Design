"""Print primary-source text without modifying evidence files."""
from html.parser import HTMLParser
from pathlib import Path
import json
import sys

class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "annotation"):
            self.skip += 1
        if tag in ("p", "div", "section", "h1", "h2", "h3", "h4", "tr", "li", "blockquote"):
            self.parts.append("\n")
    def handle_endtag(self, tag):
        if tag in ("script", "style", "annotation"):
            self.skip -= 1
        if tag in ("p", "div", "section", "h1", "h2", "h3", "h4", "tr", "li", "blockquote"):
            self.parts.append("\n")
    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)

root = Path(__file__).resolve().parent
name = sys.argv[1]
if name == "v1":
    for identity in sys.argv[2:]:
        raw = (root / ("repair-v1-" + identity + ".raw")).read_text()
        parser = Text()
        begin = raw.find("<blockquote")
        end = raw.find("</blockquote>", begin)
        parser.feed(raw[begin:end])
        print(identity, " ".join("".join(parser.parts).split()))
    raise SystemExit(0)
start = int(sys.argv[2]) if len(sys.argv) > 2 else 1
stop = int(sys.argv[3]) if len(sys.argv) > 3 else start + 100
raw = (root / name).read_text()
if "datacite" in name:
    records = json.loads(raw)["data"]
    for index, record in enumerate(records, 1):
        if start <= index <= stop:
            a = record["attributes"]
            print(index, record["id"], a["titles"])
            print(a.get("descriptions"))
else:
    parser = Text()
    parser.feed(raw)
    lines = [" ".join(line.split()) for line in "".join(parser.parts).splitlines() if line.strip()]
    print("TOTAL", len(lines))
    for index, line in enumerate(lines, 1):
        if start <= index <= stop:
            print(index, line)
