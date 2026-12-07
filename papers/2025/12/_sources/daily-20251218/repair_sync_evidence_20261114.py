"""Emit a mechanical patch for reviewed evidence blocks, preserving the startup section."""
from pathlib import Path
import re

root = Path(__file__).parent
report_path = root.parents[1] / "18" / "README.md"
report = report_path.read_text()
review = (root / "REPAIR_REVIEW_20261114.md").read_text()
rows = {}
for line in report.splitlines():
    if line.startswith("| ["):
        match = re.search(r"\[(.+?)\]\((https://arxiv.org/abs/2512\.(\d{5})v1)\)", line)
        if match:
            rows[match[3]] = (match[1], match[2])
existing = set(re.findall(r"^### \[.+?\]\(https://arxiv.org/abs/2512\.(\d{5})v1\)", report, re.M))
additions = []
chapters = re.split(r"(?=^## R\d+\.)", review, flags=re.M)
for chapter in chapters:
    heading = re.match(r"## R(\d+)\.", chapter)
    if not heading or not 20 <= int(heading[1]) <= 53:
        continue
    number = heading[1]
    starts = list(re.finditer(r"^\*\*(\d{5}) [^\n]*?\*\*", chapter, re.M))
    for index, match in enumerate(starts):
        identity = match[1]
        if identity not in rows or identity in existing:
            continue
        end = starts[index + 1].start() if index + 1 < len(starts) else len(chapter)
        body = chapter[match.end():end].strip().replace("<!-- reader-append-point -->", "").strip()
        body = body.replace("本人", "独立复核者")
        title, url = rows[identity]
        additions.append(f"### [{title}]({url})\n\n精确v1必要证据由same sole R{number}实际审阅，writer已完整消费；以下保其支持范围与直接反侧，Books待办不由证据同步自动关闭。\n\n{body}")
        existing.add(identity)
if additions:
    print("*** Begin Patch")
    print("*** Update File: " + str(report_path.resolve()))
    print("@@")
    print("-## 5. 缺口与下一步")
    for line in ("\n\n".join(additions) + "\n\n").splitlines():
        print("+" + line)
    print("+## 5. 缺口与下一步")
    print("*** End Patch")
