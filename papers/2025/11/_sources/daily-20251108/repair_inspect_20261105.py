"""Extract inspectable text from saved HTML; no research judgment is automated."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import re


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        if tag in ("h1", "h2", "h3", "h4", "h5", "p", "tr", "li", "dt", "dd"):
            self.parts.append("\n")
        values = dict(attrs)
        if values.get("id") and tag in ("section", "div", "table"):
            self.parts.append("\n[" + values["id"] + "] ")

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip -= 1
        if tag in ("h1", "h2", "h3", "h4", "h5", "p", "tr", "li", "dt", "dd"):
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


parser = argparse.ArgumentParser()
parser.add_argument("file")
parser.add_argument("--save", action="store_true")
args = parser.parse_args()
source = Path(args.file)
parsed = Text()
parsed.feed(source.read_text())
lines = [re.sub(r"\s+", " ", x).strip() for x in "".join(parsed.parts).splitlines()]
result = "\n".join(x for x in lines if x) + "\n"
if args.save:
    output = source.with_suffix(source.suffix + ".txt")
    with output.open("x") as handle:
        handle.write(result)
    print(str(output), len(result))
else:
    print(result, end="")
