"""Bounded theme discovery for the Dec08 registration window, not public-date proof."""

from datetime import datetime
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
date_filter = "registered:[2025-12-07T16:00:00Z TO 2025-12-08T15:59:59Z]"
groups = {
    "positive": "doi:10.48550/arxiv.2512.05665",
    "model-training": '"language model" OR transformer OR "foundation model" OR "mixture of experts" OR "model training" OR "post-training"',
    "serving-systems": '"LLM inference" OR "KV cache" OR "GPU kernel" OR "model parallel" OR "quantization" OR "speculative decoding" OR "model serving"',
    "agent-evaluation": '"language agent" OR "LLM agent" OR "tool calling" OR "retrieval augmented" OR "LLM evaluation" OR "language model safety"',
    "multimodal": '"multimodal" OR "vision language" OR "video diffusion" OR "world model" OR "vision language action"',
    "plural-synonyms": '"language models" OR "foundation models" OR "world models" OR "vision-language models" OR "LLM agents" OR "GPU kernels"',
    "system-synonyms": '"KV-cache" OR "speculative sampling" OR "tensor parallelism" OR "distributed training" OR "retrieval-augmented generation" OR "multi-agent" OR "vision-language-action"',
}
for name, theme in groups.items():
    query = f"{date_filter} AND ({theme})"
    page = 1
    while True:
        url = "https://api.datacite.org/dois?" + urlencode({"client-id": "arxiv.content", "query": query, "page[size]": 100, "page[number]": page})
        target = HERE / f"repair-discovery-{name}-p{page}-20261113.json"
        if target.exists():
            payload = json.loads(target.read_text())["payload"]
        else:
            with urlopen(Request(url, headers={"User-Agent": "AI-System-Design bounded topic discovery"}), timeout=60) as response:
                payload = json.load(response)
            target.write_text(json.dumps({"url": url, "query": query, "fetched_at": datetime.now().astimezone().isoformat(), "payload": payload}, ensure_ascii=False, indent=2) + "\n")
        total = payload.get("meta", {}).get("total")
        print(name, "page", page, "total", total, "returned", len(payload.get("data", [])), flush=True)
        for record in payload.get("data", []):
            print(record["id"], record["attributes"].get("titles"), flush=True)
        if name == "positive":
            assert total == 1 and payload["data"][0]["id"].lower() == "10.48550/arxiv.2512.05665"
        if total > 300:
            print("BOUNDARY: narrow theme before continuing, not a screening queue", flush=True)
            break
        if page * 100 >= total:
            break
        page += 1
