"""Scoped structural, local-link and frozen-block checks for this repair."""

import hashlib
import re
from pathlib import Path
from urllib.parse import unquote


HERE = Path(__file__).resolve().parent
REPORT = HERE.parents[1] / "02" / "README.md"
BASELINE = HERE / "baseline-before-supplement-20261104.md"
CANONICAL = HERE / "REPAIR_20261104.md"
text = REPORT.read_text()
baseline = BASELINE.read_text()
errors = []
links = 0
for path in (REPORT, CANONICAL):
    content = path.read_text()
    for target in re.findall(r"\]\(([^)]+)\)", content):
        target = target.split("#", 1)[0]
        if not target or "://" in target or target.startswith("mailto:"):
            continue
        links += 1
        if not (path.parent / unquote(target)).resolve().exists():
            errors.append(f"Missing local link in {path.name}: {target}")
    if any(line.rstrip() != line for line in content.splitlines()):
        errors.append(f"Trailing whitespace: {path.name}")
    if sum(line.startswith("```") for line in content.splitlines()) % 2:
        errors.append(f"Unclosed fence: {path.name}")

old_block = baseline.split("## 4. 证据与知识整合\n", 1)[1].split("## 5. 缺口与下一步\n", 1)[0]
new_block = text.split("## 4. 证据与知识整合\n", 1)[1]
if not new_block.startswith(old_block):
    errors.append("Frozen contiguous old section 4 changed")
window = lambda value: re.search(r"^\*\*窗口：\*\* (.+)$", value, re.M).group(1)
if window(text) != window(baseline):
    errors.append("Original hourly window changed")
sections = re.findall(r"^## ([1-6])\. ", text, re.M)
if sections != list("123456"):
    errors.append(f"Unexpected sections: {sections}")
sources = re.findall(r"^\| (SRC-[A-Z-]+) \|", text, re.M)
if len(sources) != 14 or len(set(sources)) != 14:
    errors.append(f"Unexpected daily source rows: {sources}")
table = text.split("## 3. 候选与判断", 1)[1].split("## 4.", 1)[0]
candidate_rows = [line for line in table.splitlines() if line.startswith("|")][2:]
if candidate_rows:
    errors.append("This no-confirmed-candidate checkpoint unexpectedly has candidate rows")
print(f"sections={len(sections)} source_rows={len(sources)} local_links={links} errors={len(errors)}")
print("old_section4_sha256=" + hashlib.sha256(old_block.encode()).hexdigest())
print("baseline_sha256=" + hashlib.sha256(BASELINE.read_bytes()).hexdigest())
print("report_sha256=" + hashlib.sha256(REPORT.read_bytes()).hexdigest())
for error in errors:
    print(error)
raise SystemExit(bool(errors))
