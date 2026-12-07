"""Bounded Dec09 evidence capture. No month-wide crawl or catchup."""
import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import sys
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "scripts"))
from arxiv_publication_date import publication_date_envelope


def capture(name, url):
    target = HERE / (name + ".json")
    if target.exists():
        return json.loads(target.read_text())
    record = {"url": url, "checked_at": datetime.now().astimezone().isoformat()}
    try:
        with urlopen(Request(url, headers={"User-Agent": "AI-System-Design/1.0"}), timeout=35) as response:
            body = response.read()
            record.update(status=response.status, content_type=response.headers.get("Content-Type"), body=body.decode("utf-8", "replace"))
    except HTTPError as error:
        record.update(status=error.code, body=error.read().decode("utf-8", "replace"))
    except Exception as error:
        record.update(error=repr(error))
    target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    return record


def dates():
    old = (HERE / "SUP_DATE_20261014.md").read_text()
    ids = sorted(set(re.findall(r"2512\.\d{5}(?=v1)", old)))
    assert len(ids) == 65, len(ids)
    for identity in ids:
        raw = capture("REPAIR_RAW_DC_" + identity + "_20261113", "https://api.datacite.org/dois/10.48550/arxiv." + identity)
        try:
            payload = json.loads(raw["body"])
            envelope = publication_date_envelope(payload, identity)
            fields = envelope["source_fields"]
            print(identity, envelope["status"], envelope["bounded_bjt_date"], fields.get("submitted_v1"), fields.get("registered"), json.dumps(envelope["reasons"]), flush=True)
        except (KeyError, ValueError) as error:
            print(identity, "ERROR", repr(error), flush=True)


def discover():
    themes = {
        "model": '"language model" OR "language models" OR LLM OR LLMs OR transformer OR transformers OR "mixture of experts" OR MoE',
        "training": '"foundation model" OR "foundation models" OR pretraining OR "post-training" OR "reinforcement learning" OR "gradient descent" OR optimizer OR optimization',
        "systems": 'inference OR quantization OR "KV cache" OR GPU OR kernel OR compiler OR "model serving" OR "distributed training"',
        "multimodal": 'multimodal OR "vision language" OR "video generation" OR diffusion OR "world model" OR "world models" OR VLA OR "vision action"',
        "agent": 'agent OR agents OR "tool use" OR "tool calling" OR retrieval OR "agent memory" OR "language model evaluation"',
    }
    for theme, terms in themes.items():
        query = 'registered:[2025-12-08T16:00:00Z TO 2025-12-09T16:00:00Z] AND (' + terms + ')'
        params = {"client-id": "arxiv.content", "query": query, "page[size]": 100, "page[number]": 1, "sort": "registered"}
        raw = capture("REPAIR_RAW_DISCOVERY_" + theme + "_p1_20261113", "https://api.datacite.org/dois?" + urlencode(params))
        try:
            data = json.loads(raw["body"])
            print(theme, raw.get("status"), "total", data.get("meta", {}).get("total"), "returned", len(data.get("data", [])), "next", data.get("links", {}).get("next"), flush=True)
            total = data.get("meta", {}).get("total", 0)
            if total > 400:
                print(theme, "REFINE_QUERY_REQUIRED", flush=True)
                continue
            for page in range(2, (total + 99) // 100 + 1):
                params["page[number]"] = page
                raw = capture("REPAIR_RAW_DISCOVERY_" + theme + "_p" + str(page) + "_20261113", "https://api.datacite.org/dois?" + urlencode(params))
                data = json.loads(raw["body"])
                print(theme, page, "total", data.get("meta", {}).get("total"), "returned", len(data.get("data", [])), "next", data.get("links", {}).get("next"), flush=True)
        except (ValueError, KeyError):
            print(theme, "ERROR", raw.get("error"), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["dates", "discover"])
    args = parser.parse_args()
    if args.mode == "dates":
        dates()
    else:
        discover()
