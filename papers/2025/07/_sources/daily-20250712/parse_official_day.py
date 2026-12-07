"""Print a bounded discovery slice of the archived official CS daily list."""

import argparse
import json
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "arxiv-cs-20250711-official-wayback.html"
CATEGORIES = set("CL LG DC AI CV RO AR PL OS PF IR MA".split())
TOPICS = {
    "model": r"language models?|foundation models?|\bllms?\b|transformer|attention|mixture.of.experts|\bmoe\b|tokeniz|pre.train|fine.tun|post.train|alignment|preference|reasoning|representation|stochastic gradient|natural.gradient|curriculum|dropout",
    "systems": r"long.context|\bkv\b|cache|\bgpus?\b|kernel|parallel|communication|schedul|compil|quanti[sz]|compress|inference|serving|split.learning|accelerat",
    "multimodal": r"multi.modal|vision.language|video.language|\bvlms?\b|speech|audio|image generation|diffusion|world.model|\bvla\b|embodied|robotic|motion.track",
    "agent": r"\bagents?\b|\bagentic\b|tool.call|tool.use|planning|memory|retriev|\brag\b|evaluat|benchmark|hallucinat|calibrat|uncertainty|reliability|jailbreak|prompt.injection|watermark|unlearning",
}


class OfficialList(HTMLParser):
    def __init__(self):
        super().__init__()
        self.row = {}
        self.rows = []
        self.header = None
        self.section = None
        self.date = None
        self.field = None
        self.part = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get("class", "").split()
        if tag == "h3":
            self.header = []
        if tag == "dt":
            self.row = {"section": self.section}
        if tag == "a" and attrs.get("title") == "Abstract":
            self.row["id"] = attrs["id"]
        if tag == "a" and attrs.get("title") == "View HTML":
            self.row["html"] = attrs["href"]
        if tag == "dd":
            self.field = None
        if tag == "div":
            for key in ("title", "subjects", "comments", "journal-ref"):
                if f"list-{key}" in classes:
                    self.field = key
                    self.part = []
        if tag == "p" and "mathjax" in classes and self.row.get("id"):
            self.field = "abstract"
            self.part = []

    def handle_data(self, data):
        if self.header is not None:
            self.header.append(data)
        if self.field:
            self.part.append(data)

    def handle_endtag(self, tag):
        if tag == "h3" and self.header is not None:
            heading = "".join(self.header).strip()
            self.header = None
            if heading.startswith("Showing new listings for "):
                self.date = heading.rsplit(" for ", 1)[-1]
            else:
                self.section = heading.split(" ", 1)[0].lower()
        if self.field and (
            (tag == "div" and self.field != "abstract") or (tag == "p" and self.field == "abstract")
        ):
            value = " ".join("".join(self.part).split())
            if self.field != "abstract":
                value = value.partition(": ")[2]
            self.row[self.field] = value
            self.field = None
        if tag == "dd" and self.row.get("id"):
            self.rows.append(self.row)
            self.row = {}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--section", choices=("new", "cross", "replacement"))
    parser.add_argument("--unseen", action="store_true", help="omit IDs with a local v1 abstract")
    parser.add_argument("--all-titles", action="store_true", help="do not require a theme match")
    parser.add_argument("--ids", nargs="+", help="exact arXiv IDs, irrespective of category")
    args = parser.parse_args()

    day = OfficialList()
    day.feed(SOURCE.read_text())
    assert day.date == "Friday, 11 July 2025"
    assert Counter(row["section"] for row in day.rows) == {"new": 412, "cross": 50, "replacement": 272}
    assert len({row["id"] for row in day.rows}) == len(day.rows)
    selected = []
    for row in day.rows:
        if args.section and row["section"] != args.section:
            continue
        if args.ids:
            if row["id"] not in args.ids:
                continue
        elif not CATEGORIES.intersection(re.findall(r"\(cs\.([A-Z]+)\)", row.get("subjects", ""))):
            continue
        if args.unseen and row["id"].startswith("2507.") and (ROOT / f"{row['id'][5:]}v1-abs.html").exists():
            continue
        query_text = " ".join(row.get(key, "") for key in ("title", "abstract", "comments"))
        row["topics"] = [name for name, query in TOPICS.items() if re.search(query, query_text, re.I)]
        if args.all_titles or args.ids or row["topics"]:
            selected.append(row)
    print(json.dumps({"date": day.date, "selected": len(selected), "entries": selected}, ensure_ascii=False))


if __name__ == "__main__":
    main()
