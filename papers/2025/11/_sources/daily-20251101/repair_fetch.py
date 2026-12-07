"""Bounded retrieval with original response and request provenance."""
import argparse
import datetime
import json
from pathlib import Path
import urllib.request
import urllib.error

ROOT = Path(__file__).resolve().parent


def fetch(name, url, body=None, headers=None):
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    headers = {"User-Agent": "AI-System-Design historical research", **(headers or {})}
    data = None if body is None else json.dumps(body).encode()
    if data is not None:
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=data, headers=headers)
    record = {"url": url, "body": body, "headers": headers, "started": started}
    try:
        with urllib.request.urlopen(request, timeout=40) as response:
            raw = response.read()
            record.update(status=response.status, final_url=response.url,
                          response_headers=dict(response.headers), bytes=len(raw))
    except urllib.error.HTTPError as error:
        raw = error.read()
        record.update(status=error.code, error=str(error), bytes=len(raw))
    except Exception as error:
        raw = b""
        record.update(status=None, error=str(error), bytes=0)
    record["finished"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    (ROOT / (name + ".raw")).write_bytes(raw)
    (ROOT / (name + ".request.json")).write_text(json.dumps(record, indent=2) + "\n")
    print(name, record.get("status"), len(raw), flush=True)
    return raw


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("name")
    parser.add_argument("url")
    parser.add_argument("--body")
    parser.add_argument("--language")
    args = parser.parse_args()
    fetch(args.name, args.url, json.loads(args.body) if args.body else None,
          {"accept-language": args.language} if args.language else None)
