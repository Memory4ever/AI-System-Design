"""Capture new exact arXiv candidates into this date only; never reuse old dates."""
import concurrent.futures
import datetime
import gzip
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent


def fetch(job):
    kind, paper = job
    urls = {
        "abs": f"https://arxiv.org/abs/2611.{paper}v1",
        "html": f"https://arxiv.org/html/2611.{paper}v1",
        "doi": f"https://api.datacite.org/dois/10.48550/arXiv.2611.{paper}",
    }
    target = ROOT / f"RAW_{kind}_{paper}.gz"
    request_path = ROOT / f"REQUEST_{kind}_{paper}.json"
    if target.exists() or request_path.exists():
        return {"kind": kind, "paper": paper, "preserved_existing": True}
    meta = {"url": urls[kind], "started": datetime.datetime.now().astimezone().isoformat()}
    try:
        with urllib.request.urlopen(urllib.request.Request(urls[kind], headers={"User-Agent": "Mozilla/5.0"}), timeout=35) as response:
            raw = response.read()
            meta.update(status=response.status, final_url=response.url)
    except urllib.error.HTTPError as error:
        raw = error.read()
        meta.update(status=error.code, error=str(error))
    except Exception as error:
        raw = b""
        meta.update(status=None, error=str(error))
    meta.update(bytes=len(raw), finished=datetime.datetime.now().astimezone().isoformat())
    target.write_bytes(gzip.compress(raw))
    request_path.write_text(json.dumps(meta, indent=2) + "\n")
    return {"kind": kind, "paper": paper, **meta}


if __name__ == "__main__":
    jobs = [(kind, paper) for paper in sys.argv[1:] for kind in ("abs", "html", "doi")]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as executor:
        for result in executor.map(fetch, jobs):
            print(json.dumps(result), flush=True)
