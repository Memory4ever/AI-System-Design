"""Sync already-written contribution judgments, never infer research outcomes."""
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parent
repo = root.parents[4]
sys.path.insert(0, str(repo / "scripts"))
from arxiv_publication_date import publication_date_envelope

class Title(HTMLParser):
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta" and a.get("name") == "citation_title":
            self.title = a.get("content", "")

report_path = repo / "papers/2025/10/30/README.md"
report = report_path.read_text()
canonical = (root / "REPAIR_20261104.md").read_text()
records = {x["id"].split("arxiv.")[1]: x for x in json.loads((root / "repair-datacite-registered.raw").read_text())["data"]}
excluded = {"2510.24688", "2510.24028"}
rows = []
seen = set()
for line in canonical.splitlines():
    if not line.startswith("| "):
        continue
    cells = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(cells) != 3:
        continue
    match = re.match(r"(?:(2510)\.)?(\d{5})\b", cells[0])
    score = re.search(r"\b[0-3]\+[0-3]\+[0-3]=[0-9]\b", cells[2])
    if not match or not score:
        continue
    identity = "2510." + match[2]
    if identity in seen or identity in excluded:
        continue
    seen.add(identity)
    url = "https://arxiv.org/abs/" + identity + "v1"
    if url in report:
        continue
    envelope = publication_date_envelope(records[identity], identity)
    if envelope["bounded_bjt_date"] != "2025-10-29":
        raise ValueError((identity, envelope))
    parser = Title()
    parser.feed((root / ("repair-v1-" + identity + ".raw")).read_text())
    title = parser.title.replace("|", " / ").replace("\n", " ")
    rows.append(f"| [{title}]({url}) | 2025-10-29 | {cells[1]}；{score[0]} | 待审阅 | 待具体Books判断（普通待办，非终态保留） |")
anchor = "\n两时间分别来自原Research CMS"
if report.count(anchor) != 1:
    raise ValueError("Report anchor changed")
patch = "*** Begin Patch\n*** Update File: " + str(report_path) + "\n@@\n+" + "\n+".join(rows) + "\n+\n 两时间分别来自原Research CMS publishedOn和官方RSS pubDate原字段，支持本次披露事件，不证明关联论文/产品或权重的全网首次公开。校准包见 [FIRST_CALIBRATION](../_sources/daily-20251030/FIRST_CALIBRATION.md)。未定日期潜力不进入此表、不评分。\n*** End Patch\n"
if rows:
    subprocess.run(["apply_patch", patch], check=True)
print("Added", len(rows), "explicitly judged candidate rows; no outcomes inferred")
