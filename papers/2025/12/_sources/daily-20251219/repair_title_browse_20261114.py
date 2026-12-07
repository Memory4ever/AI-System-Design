"""Read only a bounded identity/title slice from an official monthly list."""

from html.parser import HTMLParser
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


class Listing(HTMLParser):
    def __init__(self):
        super().__init__()
        self.identity = None
        self.capture = False
        self.title = []
        self.items = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("title") == "Abstract":
            self.identity = a["href"].split("/")[-1]
        if tag == "div" and "list-title" in a.get("class", "").split():
            self.capture = True
            self.title = []

    def handle_endtag(self, tag):
        if tag == "div" and self.capture:
            title = " ".join("".join(self.title).split()).removeprefix("Title:").strip()
            self.items.append({"id": self.identity, "title": title})
            self.capture = False

    def handle_data(self, data):
        if self.capture:
            self.title.append(data)


args = argparse.ArgumentParser()
args.add_argument("category", nargs="?", default="csCL", choices=("csCL", "csDC", "csCV"))
category = args.parse_args().category
display = category[:2] + "." + category[2:]
parser = Listing()
parser.feed((HERE / f"REPAIR_LIST_{category}_2025-12_20261114.raw.html").read_text())
pages = [f"https://arxiv.org/list/{display}/2025-12?skip=0&show=2000"]
if category == "csCV":
    parser.feed((HERE / "REPAIR_LIST_csCV_PAGE2_2025-12_20261114.raw.html").read_text())
    pages.append("https://arxiv.org/list/cs.CV/2025-12?skip=2000&show=2000")
subset = [x for x in parser.items if "2512.14700" <= x["id"] <= "2512.15840"]
out = {"source": f"https://arxiv.org/list/{display}/2025-12?skip=0&show=2000",
       "pages": pages,
       "raw_list_total": len(parser.items), "scope": "identity/title only 2512.14700..15840",
       "warning": "ID range is a bounded discovery slice, not an announcement date test or Methods queue",
       "items": subset}
(HERE / f"REPAIR_TITLE_BROWSE_{category}_20261114.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n"
)
print(json.dumps(out, ensure_ascii=False, indent=2))
