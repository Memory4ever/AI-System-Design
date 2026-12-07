"""Bounded topic/date discovery; saved results are leads, not publication proof."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parent
spec = spec_from_file_location("capture", ROOT / "repair-fetch-20261104.py")
capture = module_from_spec(spec)
spec.loader.exec_module(capture)

TOPICS = {
    "model": '"language model" OR "language models" OR LLM OR LLMs OR transformer OR transformers OR "foundation model" OR "foundation models" OR "mixture of experts" OR MoE OR pretraining OR "post training" OR "reinforcement learning" OR "representation learning"',
    "multimodal": 'multimodal OR "vision language" OR "world model" OR "world models" OR VLA OR "vision language action" OR "diffusion model" OR "diffusion models" OR "flow matching"',
    "system": 'GPU OR GPUs OR accelerator OR accelerators OR kernel OR kernels OR compiler OR compilation OR "distributed training" OR "model serving" OR "KV cache" OR "inference scheduling" OR "model parallel"',
    "agent": '"language agent" OR "language agents" OR "LLM agent" OR "LLM agents" OR "tool calling" OR "tool use" OR "retrieval augmented" OR RAG OR "agent memory" OR "multi agent"',
}


def dc(name, query, size=100, page=1):
    capture.fetch(name, "https://api.datacite.org/dois?" + urlencode({
        "client-id": "arxiv.content", "query": query,
        "page[size]": size, "page[number]": page,
    }))


if __name__ == "__main__":
    for field in ("registered", "created"):
        for name, terms in TOPICS.items():
            query = f'{field}:[2025-11-01T16:00:00Z TO 2025-11-02T15:59:59.999Z] AND (titles.title:({terms}) OR descriptions.description:({terms}))'
            dc(f"dc-{field}-{name}-p1", query)
    for name, phrase in (("singular", '"language model"'),
                         ("plural", '"language models"'),
                         ("synonym", 'autoregressive')):
        dc("dc-control-" + name,
           f'doi:"10.48550/arxiv.2511.00341" AND registered:[2025-11-03T16:00:00Z TO 2025-11-04T15:59:59.999Z] AND (titles.title:({phrase}) OR descriptions.description:({phrase}))')
    capture.fetch("google-js", "https://research.google/gr/static/js/googleresearch.js?id=2c4aafebc784bd73ac97d684da739c10")
    capture.fetch("availability-2025", "https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md")
    capture.fetch("datacite-dates", "https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api")
