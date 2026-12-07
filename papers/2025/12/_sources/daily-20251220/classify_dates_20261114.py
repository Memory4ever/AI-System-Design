"""Recompute date bounds and exact-ID duplicate pointers, not semantic acceptance."""
import collections
import importlib.util
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parents[4]
spec = importlib.util.spec_from_file_location("dates", REPO / "scripts/arxiv_publication_date.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
results = []
for path in sorted(ROOT.glob("DATE_[0-9]*_20261114.json")):
    raw = json.loads(path.read_text())
    if raw.get("doi", {}).get("raw"):
        bound = module.publication_date_envelope(json.loads(raw["doi"]["raw"]), raw["id"])
    else:
        bound = {"status": "missing", "reasons": [raw.get("doi")]}
    results.append({"id": raw["id"], "title": raw.get("title"), "bound": bound, "comments": raw.get("comments"), "history": raw.get("history")})
(ROOT / "DATE_BOUNDS_20261114.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
print(collections.Counter((x["bound"].get("status"), x["bound"].get("bounded_bjt_date")) for x in results))
for x in results:
    print(x["id"], x["bound"].get("bounded_bjt_date") or ",".join(x["bound"].get("reasons", [])), x["title"])
ids = {x["id"] for x in results}
discovery = json.loads((ROOT / "DISCOVERY_INDEX_20261114.json").read_text())
old = set()
for name in ["ARXIV_LANGUAGE.md", "ARXIV_SYSTEM.md", "ARXIV_MULTIMODAL.md", "ARXIV_COMPUTE_CONTEXT.md", "ADMISSION_ADDITIONS.md"]:
    old.update(re.findall(r"\b\d{4}\.\d{4,5}\b", (ROOT / name).read_text()))
new = {key: value for key, value in discovery.items() if key not in old}
(ROOT / "DISCOVERY_NEW_20261114.json").write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n")
all_ids = ids | set(new)
duplicate_rows = []
for path in sorted((REPO / "papers/2025").glob("*/*/README.md")):
    if path == REPO / "papers/2025/12/20/README.md":
        continue
    for line in path.read_text().splitlines():
        if line.startswith("| ["):
            matches = all_ids & set(re.findall(r"\b\d{4}\.\d{4,5}\b", line))
            if matches:
                duplicate_rows.append({"path": str(path.relative_to(REPO)), "ids": sorted(matches), "row": line})
(ROOT / "DUPLICATE_POINTERS_20261114.json").write_text(json.dumps(duplicate_rows, ensure_ascii=False, indent=2) + "\n")
print("new", len(new), "duplicate rows", len(duplicate_rows))
for row in duplicate_rows:
    print(json.dumps(row, ensure_ascii=False))
print("NEW TITLES")
for identifier, item in sorted(new.items()):
    print(identifier, item["data"]["attributes"]["titles"][0]["title"])
