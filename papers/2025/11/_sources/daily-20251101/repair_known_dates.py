"""Exact-identity date recovery for previously calibrated, unresolved leads."""
import json
import re
from urllib.parse import urlencode
from repair_fetch import fetch, ROOT
from repair_inspect import records

if __name__ == "__main__":
    review = (ROOT / "supplement-first-review-20261007.md").read_text()
    block = review.split("144项精确ID")[1].split("```text")[1].split("```")[0]
    known = set(re.findall(r"\d{5}", block))
    known.update(re.findall(r"\| \[(\d{5})", (ROOT / "advanced-resume-20261007.md").read_text()))
    known.update("25701,25904,26546,26254,26104,26173,25810".split(","))
    missing = sorted(known - records().keys())
    for start in range(0, len(missing), 50):
        group = missing[start:start + 50]
        query = "doi:(" + " OR ".join(json.dumps("10.48550/arxiv.2510." + key) for key in group) + ")"
        raw = fetch(f"REPAIR_OLD_IDENTITIES_{start}", "https://api.datacite.org/dois?" + urlencode({
            "client-id": "arxiv.content", "query": query, "page[size]": 100}))
        data = json.loads(raw)
        actual = {entry["id"].rsplit(".", 1)[-1] for entry in data.get("data", [])}
        print("exact requested", len(group), "returned", len(actual), "missing", sorted(set(group) - actual),
              "unexpected", sorted(actual - set(group)), "meta", data.get("meta"), flush=True)
