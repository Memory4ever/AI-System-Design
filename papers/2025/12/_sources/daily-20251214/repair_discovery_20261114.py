"""Bounded target-day discovery, controls, and specific date holds only."""
from datetime import datetime
from html import unescape
import json
from pathlib import Path
import re
from urllib.parse import urlencode
from repair_dates_20261114 import fetch

HERE = Path(__file__).resolve().parent
TOPICS = {
    "models": '"language model" OR "language models" OR "foundation model" OR "foundation models" OR transformer OR transformers OR "mixture of experts" OR MoE',
    "systems": '"LLM inference" OR "LLM training" OR "distributed training" OR GPU OR GPUs OR kernel OR kernels OR "KV cache" OR "speculative decoding" OR accelerator OR accelerators OR compiler OR compilers OR "model serving"',
    "multimodal": 'multimodal OR "multi-modal" OR "world model" OR "world models" OR "vision language" OR "vision-language" OR "video generation" OR "diffusion model" OR "diffusion models" OR "diffusion policy" OR VLA',
    "agents": '"LLM agent" OR "LLM agents" OR "language agent" OR "language agents" OR "retrieval augmented" OR "retrieval-augmented" OR "agent memory" OR "tool use" OR "tool calling" OR "multi-agent" OR "multiagent" OR agentic OR "hierarchical memory" OR "invokes tools"',
    "learning": '"representation learning" OR "learning theory" OR "neural network" OR "neural networks" OR "neural tangent" OR "gradient descent" OR "model optimization" OR "self-supervised" OR "self supervised" OR "pre-training" OR pretraining OR "post-training" OR "reinforcement learning" OR "federated learning" OR "generative replay"',
}


def query(label, terms, start, end, identity=None):
    predicate = f"(titles.title:({terms}) OR descriptions.description:({terms}))"
    q = f"registered:[{start} TO {end}] AND {predicate}"
    if identity:
        q += " AND doi:10.48550/arxiv." + identity
    params = {"client-id": "arxiv.content", "query": q, "page[size]": "100", "page[number]": "1"}
    url = "https://api.datacite.org/dois?" + urlencode(params)
    info, raw = fetch("discovery-" + label, url)
    row = {"label": label, "query": q, "request": info}
    if info["status"] == 200:
        data = json.loads(raw)
        row.update(total=data["meta"]["total"], returned=len(data["data"]), next=data.get("links", {}).get("next"), ids=[x["id"] for x in data["data"]])
    print(json.dumps(row), flush=True)
    return row


if __name__ == "__main__":
    rows = []
    for label, terms in TOPICS.items():
        rows.append(query(label, terms, "2025-12-12T16:00:00Z", "2025-12-13T15:59:59.999Z"))
    for label, identity, start, end, topic in [
        ("positive-systems", "2512.12279", "2025-12-15T16:00:00Z", "2025-12-16T15:59:59.999Z", "systems"),
        ("positive-models", "2512.12121", "2025-12-15T16:00:00Z", "2025-12-16T15:59:59.999Z", "models"),
        ("positive-multimodal", "2512.12372", "2025-12-15T16:00:00Z", "2025-12-16T15:59:59.999Z", "multimodal"),
        ("positive-agents", "2512.12360", "2025-12-15T16:00:00Z", "2025-12-16T15:59:59.999Z", "agents"),
        ("positive-learning", "2512.12022", "2025-12-15T16:00:00Z", "2025-12-16T15:59:59.999Z", "learning"),
    ]:
        rows.append(query(label, TOPICS[topic], start, end, identity))
    (HERE / "repair-discovery-20261114.json").write_text(json.dumps(rows, indent=2) + "\n")
    dates = json.loads((HERE / "repair-date-envelopes-20261114.json").read_text())
    unresolved = [row["id"] for row in dates if row["envelope"]["status"] != "bounded"]
    for identity in unresolved:
        info, _ = fetch("current-" + identity, "https://arxiv.org/abs/" + identity)
        print("current", identity, info["status"], flush=True)
    for label, url in [
        ("mixturekit-openreview-specific", "https://api2.openreview.net/notes?" + urlencode({"id": "bVyCzNDNX8"})),
        ("mats11949-specific", "https://www.matsprogram.org/research/neural-chameleons-language-models-can-learn-to-hide-their-thoughts-from-unseen-activation-monitors"),
    ]:
        info, _ = fetch(label, url)
        print(label, info, flush=True)
