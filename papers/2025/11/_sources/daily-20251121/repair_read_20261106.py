"""Read exact HTML elements or heading inventory without arbitrary text prefixes."""
import argparse
import re
from html.parser import HTMLParser
from pathlib import Path


class Element:
    def __init__(self, tag="", attrs=()):
        self.tag, self.attrs, self.children = tag, dict(attrs), []

    def text(self):
        if self.tag in ("script", "style", "annotation"):
            return ""
        if self.tag == "math" and self.attrs.get("alttext"):
            return re.sub(r"\\color\[rgb\]\{[^}]+\}", "", self.attrs["alttext"])
        return " ".join(c.text() if isinstance(c, Element) else c for c in self.children)

    def walk(self):
        yield self
        for c in self.children:
            if isinstance(c, Element):
                yield from c.walk()


class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.root = Element()
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Element(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Element(tag, attrs))

    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--headings", action="store_true")
    args = parser.parse_args()
    doc = Document()
    doc.feed(Path(args.file).read_text())
    for node in doc.root.walk():
        if args.headings and node.tag in {"h1", "h2", "h3", "h4"}:
            print(node.attrs.get("id", ""), " ".join(node.text().split()))
        elif node.attrs.get("id") in args.ids:
            print("ELEMENT", node.attrs["id"])
            print(" ".join(node.text().split()))
