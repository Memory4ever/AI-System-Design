import argparse
from html.parser import HTMLParser
from pathlib import Path


class Sections(HTMLParser):
    def __init__(self, element="section"):
        super().__init__()
        self.element = element
        self.stack = []
        self.sections = {}
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("script", "style"):
            self.skip += 1
        if tag == self.element:
            key = attrs.get("id", "anonymous")
            self.stack.append(key)
            self.sections.setdefault(key, [])

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)
        if tag == self.element and self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if not self.skip and data.strip():
            for key in self.stack:
                self.sections[key].append(data.strip())


parser = argparse.ArgumentParser()
parser.add_argument("file")
parser.add_argument("ids", nargs="*")
parser.add_argument("--element", choices=["section", "figure", "table"], default="section")
parser.add_argument("--start", type=int, default=0)
parser.add_argument("--size", type=int)
args = parser.parse_args()
doc = Sections(args.element)
doc.feed(Path(args.file).read_text())
for key, chunks in doc.sections.items():
    value = " ".join(chunks)
    if not args.ids:
        print(key, len(value), value[:130])
    elif key in args.ids:
        print("SECTION", key, "CHARACTERS", len(value))
        end = None if args.size is None else args.start + args.size
        print(value[args.start:end])
