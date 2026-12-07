"""Date responsibility for exact identities already selected for this day's AB."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import json
from pathlib import Path

from repair_dates_20261114 import fetch

HERE = Path(__file__).resolve().parent
old = json.loads((HERE / "REPAIR_DATES_20261114.json").read_text())
old_ids = {row["arxiv_id"] for row in old["results"]}
identities = sorted({p.name.split("_")[2].removesuffix("v1")
                     for p in HERE.glob("REPAIR_ABS_*v1_20261114.raw.html")} - old_ids)
results = []
with ThreadPoolExecutor(max_workers=6) as pool:
    for result in pool.map(fetch, identities):
        results.append(result)
        print(result["arxiv_id"], result["status"], result.get("bounded_bjt_date"),
              result.get("reasons", []), flush=True)
(HERE / "REPAIR_EXTRA_DATES_20261114.json").write_text(
    json.dumps({"checked_at": datetime.now().astimezone().isoformat(),
                "scope": "exact selected AB identities, not an all-list screening queue",
                "results": results}, ensure_ascii=False, indent=2) + "\n"
)
