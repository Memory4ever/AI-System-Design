"""Read-only checks for this daily's preserved baseline and current report."""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parent
repo = root.parents[4]
report = root.parent.parent / "30" / "README.md"
baseline = root / "baseline-before-supplement-20261104.md"
text = report.read_text()
old = baseline.read_text()
rows = [line for line in text.split("## 3.", 1)[1].split("## 4.", 1)[0].splitlines() if line.startswith("| [")]
old_rows = [line for line in old.split("## 3.", 1)[1].split("## 4.", 1)[0].splitlines() if line.startswith("| [")]
old_body = re.search(r"^## 4\..*\n([\s\S]*?)(?=^## 5\.)", old, re.M)[1]
evidence = text.split("## 4.", 1)[1].split("## 5.", 1)[0]
complete = [line for line in rows if line.split(" | ")[3] in ("深入完成", "标准完成", "已关闭")]
counts = {key: sum(line.split(" | ")[4].startswith(key) for line in rows) for key in ("整合", "已有覆盖", "仅报告")}
counts["ordinary"] = len(rows) - sum(counts.values())
missing_links = []
local_links = 0
for href in re.findall(r"\]\(([^)]+)\)", text):
    if href.startswith(("http:", "https:", "#", "mailto:")):
        continue
    local_links += 1
    target = href.strip("<>").split("#", 1)[0]
    if target and not (report.parent / target).exists():
        missing_links.append(href)
pattern = r"\b(?:WORLDVIEW|MODEL|MULTIMODAL|TRAIN|INFER|PLATFORM|AGENT)-[A-Z0-9-]+\b"
owners = set(re.findall(pattern, (repo / "ROADMAP.md").read_text()))
unknown = sorted(set(re.findall(pattern, text + (root / "REPAIR_20261104.md").read_text())) - owners)
candidate_lines = text.split("## 3.", 1)[1].split("## 4.", 1)[0].splitlines()
row_positions = [index for index, line in enumerate(candidate_lines) if line.startswith("| [")]
new_integrations = []
book_paths = set()
book_failures = []
for row in rows:
    columns = row.split(" | ")
    identity = re.search(r"arxiv.org/abs/(2510\.\d+)v1", row)
    if not identity or not columns[4].startswith("整合"):
        continue
    href = re.search(r"\]\(([^)]*books/[^)]+)\)", columns[4])[1]
    path = (report.parent / href).resolve()
    body, notes = path.read_text().split("\n## Review notes\n", 1)
    family = "SF-2025-ARXIV-" + identity[1].replace(".", "-")
    new_integrations.append(identity[1])
    book_paths.add(str(path.relative_to(repo)))
    if family not in body or family not in notes or "**Status:** Draft" not in body:
        book_failures.append(identity[1])
discovery = json.loads((root / "repair-datacite-registered.raw").read_text())
discovery_ids = {item["id"].split("arxiv.")[-1] for item in discovery["data"]}
formal = set(re.findall(r"^\|.*https://arxiv.org/abs/(2510\.\d+)v1", text, re.M))
cross = {"2510." + value for value in "23633 23631 23671 23649 23658 23665 23691 23682 23652 23629 23642 23630 23675 23650".split()}
early = {"2510." + value for value in "24051 24383 23674 24034 24014 24259".split()}
date_other = {"2510.24606", "2510.24700", "2510.24188"}
withdrawn = {"2510.24030"}
closed = discovery_ids - formal - cross - early - date_other - withdrawn
v1_files = {path.name.removeprefix("repair-v1-").removesuffix(".raw") for path in root.glob("repair-v1-*.raw")}
print(json.dumps({
    "families": len(rows), "unique_urls": len({re.search(r"\]\(([^)]+)\)", line)[1] for line in rows}),
    "completed": len(complete), "books": counts,
    "completed_without_evidence": [re.search(r"\]\(([^)]+)\)", line)[1] for line in complete if re.search(r"\]\(([^)]+)\)", line)[1] not in evidence],
    "baseline_sha256": hashlib.sha256(baseline.read_bytes()).hexdigest(),
    "old_rows_preserved": [line in rows for line in old_rows],
    "old_evidence_contiguous": old_body in evidence,
    "entire_baseline_section4_body_bytes": len(old_body.encode()),
    "entire_baseline_section4_body_sha256": hashlib.sha256(old_body.encode()).hexdigest(),
    "entire_baseline_section4_occurrences": evidence.count(old_body),
    "candidate_rows_contiguous": row_positions == list(range(row_positions[0], row_positions[0] + len(rows))),
    "old_window_preserved": next(line for line in old.splitlines() if line.startswith("**窗口：**")) in text,
    "local_references": local_links, "missing_local_references": missing_links,
    "unknown_roadmap_ids": unknown,
    "sections": re.findall(r"^## ([1-6])[.]", text, re.M),
    "new_integrated_families": len(new_integrations),
    "new_integration_book_files": sorted(book_paths),
    "book_marker_note_draft_failures": book_failures,
    "discovery_partition": {"raw_unique": len(discovery_ids), "formal": len(formal), "cross_date": len(cross), "other_date": len(date_other), "earlier_event": len(early), "withdrawn": len(withdrawn), "scope_contribution_closed": len(closed)},
    "exact_v1_abstract_originals": len(v1_files),
    "closed_exact_v1_abstract_originals": len(closed & v1_files),
    "closed_without_exact_v1_file": len(closed - v1_files),
    "report_sha256": hashlib.sha256(report.read_bytes()).hexdigest(),
}, ensure_ascii=False, indent=2))
