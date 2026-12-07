"""Bounded primary-metadata recovery for this Daily only."""

import json
from pathlib import Path
import sys
import time
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "scripts"))
from arxiv_publication_date import publication_date_envelope

OUT = Path(__file__).resolve().parent
IDS = "04320 00740 01363 02410 03248 03466 03694 04653 05447 06432 07011 00602 04988 06645 00719 00705 00902 01357 01549".split()


def fetch(name, url):
    path = OUT / name
    if path.exists():
        return json.loads(path.read_text())
    with urlopen(Request(url, headers={"User-Agent": "AI-System-Design bounded historical research"}), timeout=45) as response:
        body = response.read()
        meta = {"url": url, "status": response.status,
                "fetched_at": datetime.now(timezone.utc).isoformat(),
                "bytes": len(body), "headers": dict(response.headers)}
    path.write_bytes(body)
    path.with_suffix(".request.json").write_text(json.dumps(meta, indent=2))
    return json.loads(body)


def main():
    results = []
    for short in IDS:
        identity = "2512." + short
        try:
            raw = fetch("repair-datacite-" + identity + ".json",
                        "https://api.datacite.org/dois/10.48550/arXiv." + identity)
            result = publication_date_envelope(raw, identity)
            a = raw["data"]["attributes"]
            result["title"] = a.get("titles")
            result["current_metadata_dates"] = a.get("dates")
            results.append(result)
            print(identity, result["status"], result["bounded_bjt_date"],
                  result["earliest_announcement_utc"], result["registered_upper_utc"],
                  result["reasons"], flush=True)
        except Exception as error:
            results.append({"arxiv_id": identity, "error": str(error)})
            print(identity, type(error).__name__, str(error), flush=True)
        time.sleep(0.5)
    (OUT / "repair-date-envelopes-20261113.json").write_text(json.dumps(results, indent=2))


def discover():
    window = "registered:[2025-12-06T16:00:00Z TO 2025-12-07T15:59:59.999Z]"
    topics = {
        "formation": '("language model" OR "language models" OR LLM OR LLMs OR transformer OR transformers OR MoE OR "mixture of experts" OR pretraining OR "pre-training" OR "foundation models")',
        "posttraining": '("reinforcement learning" OR "fine tuning" OR "fine-tuning" OR finetuning OR "post-training" OR posttraining OR distillation OR alignment)',
        "inference": '(inference OR serving OR "KV cache" OR "KV caches" OR sampling OR "speculative decoding")',
        "systems": '(GPU OR GPUs OR kernel OR kernels OR compiler OR compilers OR "distributed training" OR collective OR collectives OR accelerator OR accelerators)',
        "multimodal": '(multimodal OR "vision language" OR "vision-language models" OR "world model" OR "world models" OR "vision language action" OR VLA OR "video generation")',
        "agent": '("language agent" OR "language agents" OR "tool use" OR "multi agent" OR "multi-agent systems" OR agents OR "tool calling")',
        "retrieval": '("retrieval augmented" OR "retrieval-augmented" OR "agent memory" OR "agent memories" OR RAG OR "context management" OR evaluation OR evaluations)',
    }
    queries = {
        "positive": 'doi:10.48550/arxiv.2512.07011 AND registered:[2025-12-09T00:00:00Z TO 2025-12-09T23:59:59.999Z]',
        "offday-control": 'doi:10.48550/arxiv.2512.07011 AND ' + window,
        "plural-positive": 'doi:10.48550/arxiv.2512.07011 AND "language models"',
        **{name: window + " AND " + topic for name, topic in topics.items()},
    }
    for name, query in queries.items():
        params = {"client-id": "arxiv.content", "query": query,
                  "page[size]": 100, "page[number]": 1}
        url = "https://api.datacite.org/dois?" + urlencode(params)
        try:
            raw = fetch("repair-discovery-variants-" + name + ".json", url)
            print(name, "total", raw.get("meta", {}).get("total"),
                  "records", len(raw.get("data", [])), "next", raw.get("links", {}).get("next"), flush=True)
        except Exception as error:
            print(name, type(error).__name__, str(error), flush=True)
        time.sleep(0.5)


if __name__ == "__main__":
    discover() if "--discover" in sys.argv else main()
