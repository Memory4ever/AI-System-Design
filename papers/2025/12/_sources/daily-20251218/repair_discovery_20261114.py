"""Bounded topic aliases and four named source-family lookups, not a month queue."""
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import json

ROOT = Path(__file__).parent
topics = {
    "MODEL": '"large language model" OR "large language models" OR "foundation model" OR "foundation models" OR "mixture of experts" OR "Transformer architecture" OR "language model training"',
    "SYSTEM": '"LLM inference" OR "LLM serving" OR "distributed training" OR "GPU kernel" OR "GPU kernels" OR "speculative decoding" OR "model compiler" OR "collective communication"',
    "MULTIMODAL": '"vision language model" OR "vision language models" OR "video generation" OR "world model" OR "world models" OR "vision language action" OR "multimodal foundation" OR "audio language model"',
    "AGENT": '"LLM agent" OR "LLM agents" OR "language agent" OR "language agents" OR "retrieval augmented" OR "agent memory" OR "tool calling" OR "tool use"',
}
named = {
    "META_CAPACITY": 'titles.title:"We Can Hide More Bits"',
    "META_REPHRASE": 'titles.title:"How Good is Post-Hoc Watermarking"',
    "META_DISTSEAL": 'titles.title:"Learning to Watermark in the Latent Space"',
    "META_PIXELSEAL": 'titles.title:"Pixel Seal"',
}
for label, terms in {**topics, **named}.items():
    query = '(' + terms + ')'
    if label in topics:
        query = 'registered:[2025-12-16T16:00:00Z TO 2025-12-17T15:59:59Z] AND ' + query
    page = 1
    while True:
        params = {"client-id": "arxiv.content", "query": query, "page[size]": "100", "page[number]": str(page), "sort": "registered"}
        url = "https://api.datacite.org/dois?" + urlencode(params)
        path = ROOT / ("REPAIR_DISCOVERY_" + label + "_P" + str(page) + "_20261114.json")
        try:
            with urlopen(Request(url, headers={"User-Agent": "Research-source-audit/1.0"}), timeout=40) as response:
                raw = response.read()
                status = response.status
            path.write_bytes(raw)
            obj = json.loads(raw)
            result = {"url": url, "checked": datetime.now(timezone.utc).isoformat(), "status": status, "total": obj.get("meta", {}).get("total"), "rows": len(obj.get("data", [])), "next": obj.get("links", {}).get("next")}
            print(label, page, json.dumps(result), flush=True)
            Path(str(path) + ".request.json").write_text(json.dumps(result, indent=2) + "\n")
            if not obj.get("links", {}).get("next"):
                break
            page += 1
        except Exception as exc:
            result = {"url": url, "checked": datetime.now(timezone.utc).isoformat(), "error": str(exc)}
            Path(str(path) + ".request.json").write_text(json.dumps(result, indent=2) + "\n")
            print(label, page, json.dumps(result), flush=True)
            break
