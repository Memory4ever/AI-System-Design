"""Recover this day's named v1 date responsibilities, not a Methods queue."""

import importlib.util
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
import re
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
spec = importlib.util.spec_from_file_location(
    "publication", ROOT / "scripts/arxiv_publication_date.py"
)
publication = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publication)


def fetch(identity):
    url = "https://api.datacite.org/dois/10.48550/arxiv." + identity
    path = HERE / ("REPAIR_DOI_" + identity + "_20261114.json")
    try:
        if path.exists():
            raw = json.loads(path.read_text())
        else:
            request = Request(url, headers={"User-Agent": "AI-System-Design/1.0"})
            with urlopen(request, timeout=40) as response:
                raw = json.load(response)
            path.write_text(json.dumps(raw, ensure_ascii=False) + "\n")
        result = publication.publication_date_envelope(raw, identity)
        attrs = raw["data"]["attributes"]
        result["titles"] = attrs.get("titles")
        result["dates"] = attrs.get("dates")
        result["request_url"] = url
        return result
    except Exception as error:
        return {"arxiv_id": identity, "status": "fetch_failed", "error": str(error),
                "request_url": url}


def main():
    source = (HERE / "SUP_ADMISSION_20261015.md").read_text()
    section = source.split("## 6.", 1)[1].split("## 7.", 1)[0]
    identities = sorted(set(re.findall(r"`(\d{4}\.\d{5})`", section)))
    assert len(identities) == 124, len(identities)
    results = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        for result in pool.map(fetch, identities):
            results.append(result)
            print(result["arxiv_id"], result["status"], result.get("bounded_bjt_date"),
                  result.get("reasons", []), flush=True)
    output = {"checked_at": datetime.now().astimezone().isoformat(),
              "scope": "124 exact named date responsibilities only", "results": results}
    (HERE / "REPAIR_DATES_20261114.json").write_text(
        json.dumps(output, ensure_ascii=False, indent=2) + "\n"
    )


if __name__ == "__main__":
    main()
