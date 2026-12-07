"""Render current official metadata for the already selected daily identities."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent
report = (root.parents[4] / "papers/2025/10/30/README.md").read_text()
identities = sorted(set(re.findall(r"^\|.*https://arxiv.org/abs/(2510\.\d+)v1", report, re.M)))
VOID = {"meta", "br", "link", "img", "input", "hr", "source", "wbr"}

class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth = 0
        self.active = None
        self.fields = {}
        self.all_text = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in VOID:
            self.depth += 1
        classes = a.get("class", "").split()
        if tag == "td" and any(x in classes for x in ("comments", "jref", "journal-ref")):
            self.active = (" ".join(classes), self.depth)
        elif tag == "div" and "submission-history" in classes:
            self.active = ("history", self.depth)
        if self.active:
            self.fields.setdefault(self.active[0], [])
    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.active and self.depth == self.active[1]:
            self.active = None
        self.depth -= 1
    def handle_data(self, data):
        if self.active:
            self.fields[self.active[0]].append(data)
        self.all_text.append(data)

selected = sys.argv[2:] if sys.argv[1] == "--ids" else identities[int(sys.argv[1]):int(sys.argv[2])]
for identity in selected:
    path = root / ("repair-abs-" + identity + ".raw")
    if not path.exists():
        print(identity, "MISSING ORIGINAL")
        continue
    parsed = Metadata()
    parsed.feed(path.read_text())
    fields = {key: " ".join(" ".join(value).split()) for key, value in parsed.fields.items()}
    history = fields.pop("history", "")
    versions = re.findall(r"\[v\d+\]", history)
    fields["versions"] = " ".join(versions) or "HISTORY NOT PARSED"
    text = " ".join(" ".join(parsed.all_text).split())
    signals = [text[max(0, match.start()-70):match.end()+180] for match in re.finditer(r"withdrawn|retracted|erratum|corrigendum|correction", text, re.I)]
    print(identity, fields, "SIGNALS", signals)
