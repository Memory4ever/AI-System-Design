import json
import re
import sys
from html.parser import HTMLParser
from repair_fetch_20261105 import ROOT, fetch


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.ignore = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.ignore += 1
        if tag in {"p", "section", "h1", "h2", "h3", "h4", "tr", "li"}:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"script", "style"}:
            self.ignore -= 1

    def handle_data(self, data):
        if not self.ignore:
            self.parts.append(data)


selected = set()
new_mode = "--new" in sys.argv
selection_file = "REPAIR_20261105.md" if new_mode else "SUP_FIRST_20261013.md"
for line in (ROOT / selection_file).read_text().splitlines():
    cells = line.split("|")
    if len(cells) > 3 and (cells[2].strip().startswith("P") or cells[3].strip().startswith("P：")):
        match = re.search(r"(?:(251[12])\.)?(\d{5})", cells[1])
        if match:
            selected.add((match[1] or "2511") + "." + match[2])
if new_mode:
    selected.update("2511." + x for x in ["00833", "00831", "00821"])
    # Known earlier-publication leads are resolved before full necessary review.
    selected.difference_update("2511." + x for x in ["00831", "00411", "00403", "00346", "01807", "01794", "01077"])
else:
    selected.update("2511." + x for x in ["01188", "01237", "01315", "01482", "01510", "01824", "01805", "01758", "01386", "01059", "01554", "02770", "02776", "02919", "00796", "00807", "01866"])
    selected.difference_update("2511." + x for x in ["01149", "01610", "01175", "02797"])
date_file = "REPAIR_DISCOVERY_BOUNDS_20261105.json" if new_mode else "REPAIR_DATE_BOUNDS_20261105.json"
bounds = json.loads((ROOT / date_file).read_text())
ready = [row for row in bounds if row["id"] in selected and row.get("boundedBJT") == "2025-11-04"]
output = "REPAIR_NEW_POTENTIAL_20261105.json" if new_mode else "REPAIR_POTENTIAL_20261105.json"
(ROOT / output).write_text(json.dumps({"selected": sorted(selected), "inWindow": ready}, ensure_ascii=False, indent=2))
print("potential", len(selected), "in window", len(ready), flush=True)
if "--fetch" in sys.argv:
    for row in ready:
        identity = row["id"]
        name = f"REPAIR_CORE_{identity}v1_20261105.html"
        raw = fetch(name, "https://arxiv.org/html/" + identity + "v1")
        if raw:
            parser = Text()
            parser.feed(raw.decode(errors="replace"))
            text = "".join(parser.parts)
            (ROOT / name.replace(".html", ".txt")).write_text(text)
            print(identity, len(raw), len(text), flush=True)
