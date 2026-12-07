"""Narrow only the noisy discovery layer; do not discard admitted families."""
import json
import urllib.parse
from repair_fetch_20261105 import fetch

window = 'registered:[2025-11-03T16:00:00Z TO 2025-11-04T15:59:59Z]'
language = '"language model" OR "language models" OR LLM OR LLMs OR transformer OR transformers OR "foundation model" OR "foundation models"'
groups = {
    "LANGUAGE": f'(titles.title:({language}) OR descriptions.description:({language}))',
    "SYSTEM": f'(titles.title:(GPU OR GPUs OR kernel OR kernels OR compiler OR compilation OR serving OR parallel OR scheduling OR cache OR caches) AND descriptions.description:({language} OR "neural network" OR "neural networks"))',
    "MULTIMODAL": '(titles.title:("world model" OR "world models" OR "vision language" OR "vision-language" OR VLA OR "multimodal model" OR "multimodal models" OR "video generation" OR "image generation" OR "flow matching" OR "diffusion model" OR "diffusion models") AND descriptions.description:(generative OR generation OR representation OR robot OR robotic OR robots OR transformer OR transformers OR language))',
    "AGENT": f'(titles.title:(agent OR agents OR RAG OR retrieval OR memory OR "tool calling" OR "tool use") AND descriptions.description:({language} OR "vision language" OR "vision-language"))',
}
for label, topic in groups.items():
    for page in range(1, 6):
        url = "https://api.datacite.org/dois?" + urllib.parse.urlencode({
            "client-id": "arxiv.content", "query": window + " AND " + topic,
            "page[size]": 100, "page[number]": page})
        raw = fetch(f"REPAIR_TOPIC_{label}_P{page}_20261105.json", url)
        if not raw:
            break
        result = json.loads(raw)
        print(label, page, result.get("meta", {}).get("total"), len(result.get("data", [])), bool(result.get("links", {}).get("next")), flush=True)
        if not result.get("links", {}).get("next"):
            break
