"""Reuse saved primary DOI records and exact-v1 histories for new potential items."""
import collections
import datetime as dt
import importlib.util
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parents[4]
spec = importlib.util.spec_from_file_location("dates", REPO / "scripts/arxiv_publication_date.py")
dates = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dates)
discovery = json.loads((ROOT / "DISCOVERY_NEW_20261114.json").read_text())
abstracts = {}
for name in ["NEW_AB_INDEX_20261114.json", "TITLE_AB_INDEX_20261114.json"]:
    abstracts.update({x["id"]: x for x in json.loads((ROOT / name).read_text())})
potential = set()
for name in ["NEW_SCREEN_20261114.md", "TITLE_SCREEN_20261114.md"]:
    potential.update(re.findall(r"^\| (\d{4}\.\d+) \| P：", (ROOT / name).read_text(), re.M))
results = []
for identifier in sorted(potential):
    raw_path = ROOT / ("DATE_" + identifier + "_20261114.json")
    if raw_path.exists():
        saved = json.loads(raw_path.read_text())
        raw = json.loads(saved["doi"]["raw"])
        provenance = raw_path.name
    else:
        raw = discovery[identifier]
        provenance = "DISCOVERY_NEW_20261114.json; see original paginated DISCOVERY payloads"
    bound = dates.publication_date_envelope(raw, identifier)
    abstract = abstracts[identifier]
    history = abstract["history"]
    v1 = re.findall(r"\[v1\]\s+([A-Za-z]{3}, \d+ [A-Za-z]{3} \d{4} \d{2}:\d{2}:\d{2}) UTC", history)
    normalized = [dt.datetime.strptime(x, "%a, %d %b %Y %H:%M:%S").isoformat() + "Z" for x in v1]
    history_matches = len(normalized) == 1 and normalized[0] == bound["source_fields"].get("submitted_v1")
    results.append({"id": identifier, "title_v1": abstract["title"], "doi_source": provenance,
                    "bound": bound, "exact_v1_history": history,
                    "history_matches_unique_doi_v1": history_matches,
                    "comments_v1": abstract["comments"], "exact_v1_url": abstract["url"]})
target = ROOT / "EXTRA_DATE_BOUNDS_20261114.json"
target.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
print("Potential only", len(results), collections.Counter((x["bound"]["status"], x["bound"]["bounded_bjt_date"]) for x in results))
print("History mismatches", [x["id"] for x in results if not x["history_matches_unique_doi_v1"]])
for x in results:
    if x["bound"]["bounded_bjt_date"] != "2025-12-19":
        print(x["id"], x["bound"]["earliest_announcement_utc"], x["bound"]["registered_upper_utc"], x["title_v1"])
