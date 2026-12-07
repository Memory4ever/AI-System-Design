"""Finite title-topic discovery, preserving pagination and date-field differences."""
import json
import sys
from urllib.parse import urlencode
from repair_fetch import fetch

TOPICS = {
    "MODEL": ["language model", "language models", "LLM", "LLMs", "Transformer", "Transformers", "MoE", "state space", "foundation model", "foundation models", "reward model", "preference optimization", "model merging"],
    "SYSTEM": ["inference", "GPU", "kernel", "KV cache", "speculative decoding", "prefill", "distributed training", "tensor parallel", "pipeline parallel", "LLM compiler", "collective", "all-reduce", "accelerator"],
    "MULTIMODAL": ["world model", "world models", "vision language", "vision-language", "VLA", "video generation", "diffusion model", "diffusion models", "flow matching", "multimodal", "embodied"],
    "AGENT": ["agent", "agents", "agentic", "RAG", "retrieval augmented", "retrieval-augmented", "tool use", "tool calling", "prompt injection", "model memory"],
    "EXTRA": ["attention", "quantization", "quantized", "low-rank", "compression", "reinforcement learning", "pretraining", "pre-training", "post-training", "training dynamics", "optimizer", "model parallel", "serving", "checkpoint", "DPLR", "Kimi Linear", "LoRA", "memory retrieval"],
}

if __name__ == "__main__":
    field = sys.argv[1]
    for group, terms in TOPICS.items():
        if len(sys.argv) > 2 and group != sys.argv[2]:
            continue
        title = " OR ".join("titles.title:" + json.dumps(term) for term in terms)
        query = f"{field}:[2025-10-30T16:00:00Z TO 2025-10-31T15:59:59Z] AND ({title})"
        for page in range(1, 5):
            params = {"client-id": "arxiv.content", "query": query, "page[size]": 100, "page[number]": page, "sort": field}
            raw = fetch(f"REPAIR_{field.upper()}_{group}_V2_{page}", "https://api.datacite.org/dois?" + urlencode(params))
            try:
                data = json.loads(raw)
            except ValueError:
                break
            print(group, field, "total", data.get("meta", {}).get("total"), "page", page, "returned", len(data.get("data", [])), flush=True)
            if not data.get("links", {}).get("next"):
                break
