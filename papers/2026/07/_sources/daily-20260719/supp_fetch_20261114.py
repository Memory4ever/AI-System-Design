"""Bounded primary-source retrieval for 2026-07-18 BJT supplement.

Network responses are original evidence; running this utility never decides
contribution, date ownership, or coverage.
"""
import concurrent.futures
import datetime
import gzip
import hashlib
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent

def fetch(pair):
    name, url = pair.split("=", 1)
    target = ROOT / ("SUP_RAW_" + name + "_20261114.json")
    record = {"url": url, "checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=40) as response:
            wire_body = response.read()
            body_bytes = (gzip.decompress(wire_body)
                          if response.headers.get("Content-Encoding", "").lower() == "gzip"
                          else wire_body)
            body = body_bytes.decode("utf-8")
            record.update(status=response.status, final_url=response.url,
                          headers=dict(response.headers), body=body,
                          wire_sha256=hashlib.sha256(wire_body).hexdigest(),
                          sha256=hashlib.sha256(body.encode()).hexdigest())
    except Exception as error:
        record.update(error=str(error))
    target.write_text(json.dumps(record, ensure_ascii=False, indent=2))
    return {key: value for key, value in record.items() if key not in ("body", "headers")}

if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        for result in pool.map(fetch, sys.argv[1:]):
            print(json.dumps(result, ensure_ascii=False))
