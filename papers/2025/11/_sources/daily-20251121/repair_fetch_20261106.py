"""Bounded DataCite discovery/date originals, not a review queue."""
import argparse
import json
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).parent
TOPICS = {
    "MODEL": '"language model" OR "language models" OR LLM OR LLMs OR Transformer OR Transformers OR "foundation model" OR "foundation models" OR "mixture of experts" OR tokenizer OR tokenisation',
    "LEARNING": '"model training" OR "neural network" OR "neural networks" OR "representation learning" OR "gradient descent" OR "reinforcement learning" OR "preference optimization" OR "low rank adaptation" OR distillation',
    "SYSTEM": 'GPU OR GPUs OR "model serving" OR "model inference" OR "distributed training" OR "tensor parallel" OR "pipeline parallel" OR "KV cache" OR "key value cache" OR compiler OR kernel OR accelerator',
    "AGENT": '"language agent" OR "language agents" OR "AI agent" OR "AI agents" OR "tool calling" OR "tool use" OR "retrieval augmented" OR "test time" OR "chain of thought"',
    "MULTIMODAL": 'multimodal OR "multi modal" OR "vision language" OR "audio language" OR "speech language" OR "cross modal"',
    "GENERATION": '"diffusion model" OR "diffusion models" OR "flow matching" OR "autoregressive generation" OR "video generation" OR "image generation" OR "masked generation"',
    "WORLD": '"world model" OR "world models" OR "vision language action" OR VLA OR "robot policy" OR "robot policies" OR "action conditioned"',
}


def fetch(name, url):
    result = subprocess.run([sys.executable, str(ROOT / "fetch_raw.py"), name, url], capture_output=True, text=True)
    print(result.stdout.strip(), flush=True)
    if result.returncode:
        raise RuntimeError(result.stderr)
    return json.loads((ROOT / name).read_text())


parser = argparse.ArgumentParser()
parser.add_argument("mode", choices=["topic", "doi", "control", "recover"])
parser.add_argument("value")
parser.add_argument("--prefix", default="REPAIR_DATE")
args = parser.parse_args()
if args.mode == "recover":
    ids = args.value.split(",")
    for offset in range(0, len(ids), 50):
        group = ids[offset:offset+50]
        query = "doi:(" + " OR ".join("10.48550/arxiv." + identity for identity in group) + ")"
        params = {"client-id": "arxiv.content", "query": query, "page[size]": 100}
        data = fetch(f"{args.prefix}_{group[0]}_{group[-1]}_20261106.json", "https://api.datacite.org/dois?" + urlencode(params))
        print("EXACT DATE", len(group), "returned", len(data.get("data", [])), "total", data.get("meta", {}).get("total"), flush=True)
    sys.exit(0)
elif args.mode == "doi":
    data = fetch(f"REPAIR_DOI_{args.value}_20261106.json", f"https://api.datacite.org/dois/10.48550/arXiv.{args.value}")
    items = [data["data"]]
else:
    terms = TOPICS[args.value] if args.mode == "topic" else args.value
    query = f'(titles.title:({terms}) OR descriptions.description:({terms})) AND registered:[2025-11-19T16:00:00Z TO 2025-11-20T15:59:59Z]'
    items = []
    for page in range(1, 4):
        params = {"client-id": "arxiv.content", "query": query, "page[size]": 100, "page[number]": page, "sort": "registered"}
        label = args.value if args.mode == "topic" else args.value.replace(" ", "_").replace('"', '')
        data = fetch(f"REPAIR_DC_{label}_P{page}_20261106.json", "https://api.datacite.org/dois?" + urlencode(params))
        items.extend(data.get("data", []))
        print("PAGE", page, "total", data.get("meta", {}).get("total"), "returned", len(data.get("data", [])), "next", data.get("links", {}).get("next"), flush=True)
        if not data.get("links", {}).get("next"):
            break
    else:
        print("BOUNDED STOP 3: not exhausted", flush=True)
for item in items:
    a = item["attributes"]
    print(item["id"], a.get("registered"), a.get("state"), a.get("titles", []), flush=True)
