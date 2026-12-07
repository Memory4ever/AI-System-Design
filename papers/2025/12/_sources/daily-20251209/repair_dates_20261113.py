"""Recover only the 113 named pending identities, never a month inventory."""

import importlib.util
import json
from datetime import datetime
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
spec = importlib.util.spec_from_file_location("date_envelope", ROOT / "scripts/arxiv_publication_date.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
ids = list(dict.fromkeys(re.findall(r"2512\.\d{5}(?=v1)", (HERE / "SUP_DATE_20261014.md").read_text())))
assert len(ids) == 113, len(ids)
results = []
for start in range(0, len(ids), 30):
    batch = ids[start:start + 30]
    url = "https://api.datacite.org/dois?" + urlencode({
        "client-id": "arxiv.content", "query": " OR ".join("doi:10.48550/arxiv." + item for item in batch),
        "page[size]": 100, "page[number]": 1,
    })
    raw_path = HERE / f"repair-datacite-batch-{start // 30 + 1}-20261113.json"
    if raw_path.exists():
        payload = json.loads(raw_path.read_text())["payload"]
    else:
        with urlopen(Request(url, headers={"User-Agent": "AI-System-Design historical bounded recovery"}), timeout=60) as response:
            payload = json.load(response)
        raw_path.write_text(json.dumps({"url": url, "fetched_at": datetime.now().astimezone().isoformat(), "payload": payload}, ensure_ascii=False, indent=2) + "\n")
    records = {item["id"].lower().removeprefix("10.48550/arxiv."): item for item in payload.get("data", [])}
    assert set(records) == set(batch), (batch, list(records), payload.get("meta"))
    assert payload["meta"]["total"] == len(batch)
    for identity in batch:
        result = module.publication_date_envelope(records[identity], identity + "v1")
        result["raw"] = raw_path.name
        result["title"] = records[identity]["attributes"].get("titles")
        result["dates"] = records[identity]["attributes"].get("dates")
        results.append(result)
    print(start, len(batch), "closed exact identity batch", flush=True)
(HERE / "repair-date-results-20261113.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
for result in results:
    print(result["arxiv_id"], result["status"], result["bounded_bjt_date"], result["earliest_announcement_utc"], result["registered_upper_utc"], result["reasons"])
