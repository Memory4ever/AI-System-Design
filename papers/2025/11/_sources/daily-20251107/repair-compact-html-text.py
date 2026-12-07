"""Extract primary HTML text with one TeX rendering per math element."""
from html.parser import HTMLParser
from pathlib import Path
import sys


class CompactText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.math = 0
        self.parts = []
        self.current = []

    def flush(self):
        value = " ".join("".join(self.current).split())
        if value:
            self.parts.append(value)
        self.current = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        if self.skip:
            return
        if tag == "math":
            if not self.math:
                self.current.append(" $" + dict(attrs).get("alttext", "") + "$ ")
            self.math += 1
            return
        if not self.math and tag in ("p", "h1", "h2", "h3", "h4", "h5", "tr", "li", "figure"):
            self.flush()

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)
        if tag == "math":
            self.math = max(0, self.math - 1)
        if not self.skip and not self.math and tag in ("p", "h1", "h2", "h3", "h4", "h5", "tr", "li", "figure"):
            self.flush()

    def handle_data(self, data):
        if not self.skip and not self.math:
            self.current.append(data)


for filename in sys.argv[1:]:
    path = Path(filename)
    parser = CompactText()
    parser.feed(path.read_text())
    parser.flush()
    output = path.with_suffix(".compact.txt")
    output.write_text("\n\n".join(f"{i:04d} {part}" for i, part in enumerate(parser.parts, 1)))
    print(output, len(parser.parts))
