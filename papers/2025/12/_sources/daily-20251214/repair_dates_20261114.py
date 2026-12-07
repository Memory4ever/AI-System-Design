"""Fetch only the fixed prior date holds; retain raw responses and bounds."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen
from urllib.error import HTTPError

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
spec = importlib.util.spec_from_file_location("publication", ROOT / "scripts/arxiv_publication_date.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def fetch(label, url):
    raw = HERE / ("repair-" + label + "-20261114.raw")
    meta = raw.with_suffix(".request.json")
    if raw.exists() or meta.exists():
        raise RuntimeError("Refusing to overwrite " + str(raw))
    info = {"url": url, "started_at": datetime.now(timezone.utc).isoformat()}
    try:
        with urlopen(Request(url, headers={"User-Agent": "AI-System-Design historical bounded review"}), timeout=45) as response:
            content = response.read()
            info.update(status=response.status, final_url=response.url)
    except HTTPError as error:
        content = error.read()
        info.update(status=error.code, error=str(error))
    except Exception as error:
        content = b""
        info.update(status=None, error=str(error))
    raw.write_bytes(content)
    info.update(finished_at=datetime.now(timezone.utc).isoformat(), bytes=len(content), sha256=hashlib.sha256(content).hexdigest())
    meta.write_text(json.dumps(info, indent=2) + "\n")
    return info, content


def one(identity):
    info, content = fetch("doi-" + identity, "https://api.datacite.org/dois/10.48550/arxiv." + identity)
    result = {"id": identity, "request": info}
    if info["status"] == 200:
        data = json.loads(content)
        result["envelope"] = module.publication_date_envelope(data, identity)
        a = data["data"]["attributes"]
        result["titles"] = a.get("titles")
        result["dates"] = a.get("dates")
    print(identity, result.get("envelope", {}).get("bounded_bjt_date"), flush=True)
    return result


if __name__ == "__main__":
    source = (HERE / "SUP_DATE_20261014.md").read_text()
    ids = list(dict.fromkeys(re.findall(r"\| \[(2512\.\d+)v1\]", source)))
    assert len(ids) == 100, len(ids)
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(one, ids))
    (HERE / "repair-date-envelopes-20261114.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
    for label, url in [
        ("arxiv-rules-20250106", "https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md"),
        ("datacite-date-definition", "https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api"),
    ]:
        info, _ = fetch(label, url)
        print(label, info, flush=True)
