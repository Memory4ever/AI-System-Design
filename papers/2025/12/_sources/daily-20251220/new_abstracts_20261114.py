"""Fetch exact-v1 abstracts for ambiguous/relevant newly discovered titles only."""
import concurrent.futures
import argparse
import datetime as dt
import json
import pathlib
import urllib.request

from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--title-ids", default="")
args = parser.parse_args()
discovery = json.loads((ROOT / "DISCOVERY_NEW_20261114.json").read_text())
outside = {
    "2512.15728", "2512.15738", "2512.15739", "2512.15753", "2512.15781", "2512.15787",
    "2512.15838", "2512.15862", "2512.15867", "2512.15930", "2512.15931", "2512.15977",
    "2512.16003", "2512.16036", "2512.16063", "2512.16075", "2512.16193", "2512.16224",
    "2512.16266", "2512.16267", "2512.16311", "2512.16315", "2512.16394", "2512.16414",
    "2512.16417", "2512.16448", "2512.16454", "2512.16644", "2512.16657", "2512.16758",
    "2512.16802", "2512.16807", "2512.16840", "2512.16887",
}
prefix = "NEW_AB_"
index_name = "NEW_AB_INDEX_20261114.json"
if args.title_ids:
    discovery = {identifier: {} for identifier in args.title_ids.split(",")}
    outside = set()
    prefix = "TITLE_AB_"
    index_name = "TITLE_AB_INDEX_20261114.json"


def fetch(identifier):
    target = ROOT / (prefix + identifier + "v1_20261114.json")
    if target.exists():
        return json.loads(target.read_text())
    url = "https://arxiv.org/abs/" + identifier + "v1"
    result = {"id": identifier, "url": url, "checked": dt.datetime.now(dt.timezone.utc).isoformat()}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "AI-System-Design-abstracts/1.0"})
        with urllib.request.urlopen(req, timeout=45) as response:
            body = response.read().decode()
            result.update(status=response.status, raw=body)
        soup = BeautifulSoup(body, "html.parser")
        result["title"] = soup.select_one("h1.title").get_text(" ", strip=True)
        result["abstract"] = soup.select_one("blockquote.abstract").get_text(" ", strip=True)
        result["history"] = soup.select_one(".submission-history").get_text(" ", strip=True)
        result["comments"] = [x.get_text(" ", strip=True) for x in soup.select(".metatable tr")]
        result["links"] = [{"text": a.get_text(" ", strip=True), "href": a.get("href")} for a in soup.select("blockquote.abstract a, .metatable a")]
    except Exception as error:
        result["error"] = str(error)
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    return result


with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
    results = list(pool.map(fetch, sorted(set(discovery) - outside)))
(ROOT / index_name).write_text(json.dumps([{k: v for k, v in x.items() if k != "raw"} for x in results], ensure_ascii=False, indent=2) + "\n")
print("exact-v1 abstracts", len(results), "errors", [(x["id"], x["error"]) for x in results if "error" in x])
print("title-only outside", len(outside), sorted(outside))
