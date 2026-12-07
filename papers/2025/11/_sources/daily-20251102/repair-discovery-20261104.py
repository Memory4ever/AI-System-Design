"""Bounded day/topic network snapshots, never a manuscript-review queue."""

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parent
TOPICS = {
    "model": ['language model', 'language models', 'LLM', 'LLMs', 'Transformer',
              'Transformers', 'MoE', 'mixture of experts', 'state space',
              'reward model', 'preference optimization', 'model merging'],
    "system": ['GPU', 'GPUs', 'kernel', 'kernels', 'LLM compiler',
               'speculative decoding', 'prefill', 'disaggregated',
               'distributed training', 'inference serving', 'tensor parallel',
               'pipeline parallel', 'KV cache', 'expert parallel'],
    "multimodal": ['multimodal', 'multi-modal', 'vision language',
                   'vision-language', 'video generation', 'image generation',
                   'diffusion model', 'diffusion models', 'flow matching',
                   'world model', 'world models', 'VLA', 'embodied'],
    "agent": ['agent', 'agents', 'RAG', 'retrieval augmented',
              'retrieval-augmented', 'tool use', 'tool calling',
              'prompt injection', 'computer use', 'agent memory'],
}


def fetch(name, url):
    start = datetime.now(timezone.utc).isoformat()
    request = Request(url, headers={"User-Agent": "AI-System-Design historical day review"})
    with urlopen(request, timeout=60) as response:
        content = response.read()
        receipt = {"url": url, "start": start, "end": datetime.now(timezone.utc).isoformat(),
                   "status": response.status, "final_url": response.url, "bytes": len(content)}
    (ROOT / name).write_bytes(content)
    (ROOT / (name + ".receipt.json")).write_text(json.dumps(receipt, indent=2) + "\n")
    result = json.loads(content)
    print(json.dumps({"file": name, "total": result.get("meta", {}).get("total"),
                      "rows": len(result.get("data", [])), "links": result.get("links")}), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--control", action="store_true")
    parser.add_argument("--navigation", action="store_true")
    args = parser.parse_args()
    if args.navigation:
        selected = set()
        for cat, indices in {"cl": [0, 2, 3, 8, 9, 12, 18, 22, 24],
                             "dc": [3, 4, 5, 18, 20]}.items():
            text = (ROOT / f"repair-20261104-arxiv-{cat}-nov-head.html").read_text()
            blocks = re.findall(r"<dt>(.*?)</dd>", text, re.S)
            for index in indices:
                identity = re.search(r'/abs/(\d{4}\.\d+)', blocks[index]).group(1)
                selected.add(identity)
        query = " OR ".join("doi:10.48550/arxiv." + identity for identity in sorted(selected))
        payload = fetch("repair-20261104-dc-navigation.json", "https://api.datacite.org/dois?" +
                        urlencode({"client-id": "arxiv.content", "query": "(" + query + ")",
                                   "page[size]": 100, "page[number]": 1}))
        for item in payload["data"]:
            attrs = item["attributes"]
            print(json.dumps({"doi": item["id"], "title": attrs["titles"],
                              "created": attrs.get("created"), "registered": attrs.get("registered"),
                              "state": attrs.get("state"), "dates": attrs.get("dates")}), flush=True)
        return
    window = "[2025-10-31T16:00:00Z TO 2025-11-01T15:59:59.999Z]"
    groups = TOPICS
    fields = ("registered", "created")
    if args.control:
        window = "[2025-10-30T16:00:00Z TO 2025-10-31T15:59:59.999Z]"
        groups = {"singular": ["language model"], "plural": ["language models"],
                  "synonym": ["LLM", "LLMs", "Transformer", "Transformers"]}
        fields = ("registered",)
    for topic, terms in groups.items():
        title_query = " OR ".join('titles.title:"' + term + '"' for term in terms)
        for field in fields:
            page = 1
            while True:
                params = {"client-id": "arxiv.content", "query": f"{field}:{window} AND ({title_query})",
                          "page[size]": 100, "page[number]": page}
                name = f"repair-20261104-dc-{'control-' if args.control else ''}{topic}-{field}-p{page}.json"
                payload = fetch(name, "https://api.datacite.org/dois?" + urlencode(params))
                if not payload.get("links", {}).get("next"):
                    break
                if page >= 10:
                    raise RuntimeError("bounded pagination limit reached; record unfinished")
                page += 1


if __name__ == "__main__":
    main()
