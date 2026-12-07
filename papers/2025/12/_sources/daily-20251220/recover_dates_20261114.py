"""Recover only date/identity layers for the day's existing potential set."""
import concurrent.futures
import argparse
import datetime as dt
import json
import pathlib
import re
import urllib.request

from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--ids", default="")
parser.add_argument("--index-name", default="")
args = parser.parse_args()
text = (ROOT / "ADMISSION_ADDITIONS.md").read_text()
ids = set(re.findall(r"^\| (\d{4}\.\d{4,5}) [^\n]*\| potential", text, re.M))
ids.update(["2512.16275", "2512.16494", "2512.16214"])
assert len(ids) == 154, len(ids)
index_name = "DATE_INDEX_20261114.json"
if args.ids:
    ids = set(args.ids.split(","))
    index_name = "EXTRA_DATE_INDEX_20261114.json"
if args.index_name:
    index_name = args.index_name


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "AI-System-Design-date-recovery/1.0"})
    with urllib.request.urlopen(req, timeout=45) as response:
        return response.status, response.read().decode("utf-8")


def recover(identifier):
    target = ROOT / ("DATE_" + identifier + "_20261114.json")
    if target.exists():
        return json.loads(target.read_text())
    result = {"id": identifier, "checked": dt.datetime.now(dt.timezone.utc).isoformat()}
    for kind, url in [
        ("doi", "https://api.datacite.org/dois/10.48550/arXiv." + identifier),
        ("abs", "https://arxiv.org/abs/" + identifier),
    ]:
        try:
            status, body = get(url)
            result[kind] = {"url": url, "status": status, "raw": body}
            if kind == "doi":
                data = json.loads(body)["data"]
                a = data["attributes"]
                result["fields"] = {k: a.get(k) for k in ["doi", "state", "registered", "created", "dates", "titles", "url"]}
                result["fields"]["client"] = data["relationships"]["client"]["data"]["id"]
            else:
                soup = BeautifulSoup(body, "html.parser")
                result["history"] = soup.select_one(".submission-history").get_text(" ", strip=True)
                result["title"] = soup.select_one("h1.title").get_text(" ", strip=True)
                result["abstract"] = soup.select_one("blockquote.abstract").get_text(" ", strip=True)
                result["comments"] = [x.get_text(" ", strip=True) for x in soup.select(".metatable tr")]
        except Exception as error:
            result[kind] = {"url": url, "error": str(error)}
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    return result


with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
    results = list(pool.map(recover, sorted(ids)))
rows = []
for result in results:
    f = result.get("fields", {})
    submitted = [x for x in f.get("dates", []) if x.get("dateType") == "Submitted" and x.get("dateInformation") == "v1"]
    rows.append({"id": result["id"], "title": result.get("title"), "doi": f.get("doi"), "client": f.get("client"), "state": f.get("state"), "registered": f.get("registered"), "v1": submitted, "history": result.get("history"), "comments": result.get("comments"), "errors": [result[k] for k in ["doi", "abs"] if "error" in result[k]]})
(ROOT / index_name).write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
for row in rows:
    print(json.dumps(row, ensure_ascii=False), flush=True)
