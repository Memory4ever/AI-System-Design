"""Read original HTML/JSON with stdlib parsers; writes no research state."""
from html.parser import HTMLParser
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


class Node:
    def __init__(self, tag="root", attrs=()):
        self.tag, self.attrs, self.children = tag, dict(attrs), []

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.walk()

    def text(self):
        if self.tag in {"script", "style"}:
            return ""
        if self.tag == "math" and self.attrs.get("alttext"):
            return self.attrs["alttext"]
        return " ".join(" ".join(x.text() if isinstance(x, Node) else x for x in self.children).split())

    def hasclass(self, name):
        return name in self.attrs.get("class", "").split()


class Parser(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.root = Node()
        self.stack = [self.root]
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, attrs))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def read(name):
    return Parser((ROOT / name).read_text(errors="replace")).root


if __name__ == "__main__":
    mode, name, *rest = sys.argv[1:]
    root = read(name)
    if mode == "google":
        for n in root.walk():
            if n.hasclass("row-card"):
                headings = [x for x in n.walk() if x.hasclass("row-card__heading")]
                if headings:
                    print(json.dumps({"title":headings[0].text(),"href":headings[0].attrs.get("href"),**({"metadata":n.text()} if "abstracts" in rest else {})},ensure_ascii=False))
            if "data-page" in n.attrs:
                print("PAGE",n.attrs)
    elif mode == "arxiv":
        for n in root.walk():
            if n.hasclass("arxiv-result"):
                title = next((x.text() for x in n.walk() if x.hasclass("title")), "")
                ident = next((x.text() for x in n.walk() if x.hasclass("list-title")), "")
                full = next((x.text() for x in n.walk() if x.hasclass("abstract-full")), "")
                print(json.dumps({"identity":ident,"title":title,**({"abstract":full} if "abstracts" in rest else {})},ensure_ascii=False))
            if n.tag == "a" and ("next" in n.attrs.get("rel","") or n.hasclass("pagination-next")):
                print("NEXT",n.attrs)
        print("HEADER", " ".join(n.text() for n in root.walk() if n.tag == "h1"))
    elif mode == "paper":
        for n in root.walk():
            if n.tag in {"h1","h2","h3","h4","h5","p","table","figcaption"}:
                if rest and not any(n.attrs.get("id","").startswith(x) for x in rest if x != "notables"):
                    continue
                if "notables" in rest and n.tag == "table":
                    continue
                t=n.text()
                if t:
                    print(n.attrs.get("id",n.tag), t)
    else:
        raise SystemExit("google, arxiv or paper")
