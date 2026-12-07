"""Bounded original-source captures for the Nov 15 BJT repair only."""

import datetime as dt
import json
from pathlib import Path
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).parent


def fetch(name, url, data=None, headers=None):
    target = ROOT / ("repair-" + name + "-20261106.raw")
    request = Request(url, data=data, headers={"User-Agent": "AI-System-Design historical research", **(headers or {})})
    record = {"url": url, "checked_at": dt.datetime.now(dt.timezone.utc).isoformat(), "request_headers": headers, "request_body": data.decode() if data else None}
    try:
        with urlopen(request, timeout=25) as response:
            body = response.read()
            target.write_bytes(body)
            record.update(status=response.status, headers=dict(response.headers), bytes=len(body))
    except Exception as error:
        record["error"] = repr(error)
    (ROOT / ("repair-" + name + "-20261106.request.json")).write_text(json.dumps(record, indent=2))
    print(name, record.get("status"), record.get("bytes"), record.get("error", ""), flush=True)
    return target if "status" in record else None


if __name__ == "__main__":
    import sys
    if sys.argv[1] == "dates":
        ids = "2601.08833 2512.00042 2511.17575 2511.16688 2511.12008 2511.11922 2511.11831 2511.11821 2511.11810 2511.11790 2511.11526 2511.11502 2511.11438 2511.11410 2511.11407 2511.11389 2511.11299 2511.11298 2511.11018 2511.09385 2408.14033 2511.11939 2511.08086 2511.13759 2511.11789 2511.11788 2511.11770 2511.11567 2511.11552 2511.11373 2511.11370 2511.11287 2511.11252 2511.11169 2511.11040 2511.11035 2511.08172".split()
        for paper in ids:
            fetch("dc-" + paper, "https://api.datacite.org/dois/10.48550/arXiv." + paper)
            time.sleep(0.3)
    elif sys.argv[1] == "discover":
        groups = {
            "language": 'titles.title:("language model" OR "language models" OR LLM OR LLMs OR "foundation model" OR "foundation models" OR transformer OR transformers OR "mixture of experts")',
            "training": 'titles.title:("reinforcement learning" OR "post-training" OR pretraining OR "pre-training" OR "model training" OR distillation OR quantization OR "test-time" OR "test time" OR "fine-tuning" OR "fine tuning" OR alignment OR "preference optimization")',
            "systems": 'titles.title:(GPU OR GPUs OR "KV cache" OR "KV-cache" OR inference OR serving OR kernel OR kernels OR compiler OR compilation OR "distributed training" OR scheduling OR parallelism OR accelerator OR accelerators OR attention)',
            "agent": 'titles.title:(agent OR agents OR RAG OR "retrieval augmented" OR "retrieval-augmented" OR "tool use" OR "tool calling" OR "long context" OR "long-context" OR memory OR reasoning)',
            "multimodal": 'titles.title:(multimodal OR "multi-modal" OR "vision language" OR "vision-language" OR "world model" OR "world models" OR VLA OR "diffusion model" OR "diffusion models" OR "flow matching")',
        }
        bound = 'registered:[2025-11-14T16:00:00Z TO 2025-11-15T15:59:59Z]'
        for name, topic in groups.items():
            params = {"client-id": "arxiv.content", "query": bound + " AND " + topic, "page[size]": 100, "page[number]": 1}
            fetch("discover-expanded-" + name + "-p1", "https://api.datacite.org/dois?" + urlencode(params))
    elif sys.argv[1] == "sources":
        fetch("availability-2025", "https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md")
        fetch("datacite-dates", "https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api.md")
        fetch("google-pubs-p0", "https://research.google/pubs/?category=2025&search=language%20model")
        fetch("hunyuan-shell", "https://hunyuan.tencent.com/research", headers={"accept-language": "zh"})
    elif sys.argv[1] == "sources-tail":
        fetch("google-js", "https://research.google/gr/static/js/googleresearch.js?id=2c4aafebc784bd73ac97d684da739c10")
        fetch("google-pubs-p2", "https://research.google/pubs/?category=2025&search=language%20model&page=2")
        fetch("google-pubs-p3", "https://research.google/pubs/?category=2025&search=language%20model&page=3")
        fetch("hunyuan-zh-all-p1", "https://api.hunyuan.tencent.com/api/blog/publicList", data=b'{"pageNum":1,"pageSize":100,"renderType":0}', headers={"accept-language": "zh", "Content-Type": "application/json"})
    elif sys.argv[1] == "controls":
        checks = {
            "singular": ("2511.09385", '"language model"', '2025-11-13'),
            "plural": ("2511.11922", '"language models"', '2025-11-18'),
            "agent": ("2511.11370", 'agent', '2025-11-17'),
            "agents": ("2511.11287", 'agents', '2025-11-17'),
            "gpu": ("2511.11939", 'GPU', '2025-11-18'),
            "multimodal": ("2511.11438", 'multimodal', '2025-11-17'),
            "multi-modal": ("2511.11299", '"multi-modal"', '2025-11-17'),
            "rl": ("2511.11373", '"reinforcement learning"', '2025-11-17'),
            "llm": ("2511.11788", 'LLM', '2025-11-18'),
        }
        for name, (paper, term, day) in checks.items():
            query = 'doi:"10.48550/arxiv.' + paper + '" AND titles.title:' + term + ' AND registered:[' + day + 'T00:00:00Z TO ' + day + 'T23:59:59Z]'
            fetch("control-" + name, "https://api.datacite.org/dois?" + urlencode({"client-id": "arxiv.content", "query": query, "page[size]": 10}))
    elif sys.argv[1] == "official-title":
        params = {"advanced": "", "terms-0-operator": "AND", "terms-0-term": '"language model" OR "language models" OR LLM OR transformer OR agent OR agents OR GPU OR multimodal OR "world model" OR "diffusion model" OR "reinforcement learning"', "terms-0-field": "title", "classification-computer_science_archives": "all", "classification-include_cross_list": "include", "date-filter_by": "date_range", "date-from_date": "2025-11-15", "date-to_date": "2025-11-15", "date-date_type": "announced_date_first", "abstracts": "show", "size": 50, "order": "-announced_date_first"}
        fetch("official-title-nov15", "https://arxiv.org/search/advanced?" + urlencode(params))
    elif sys.argv[1] == "official-title-fallback":
        params = {"advanced": "", "terms-0-operator": "AND", "terms-0-term": 'LLM OR LLMs OR transformer OR transformers OR "foundation model" OR "foundation models" OR agent OR agents OR GPU OR multimodal OR "multi-modal" OR "world model" OR "world models" OR diffusion OR "reinforcement learning"', "terms-0-field": "title", "classification-computer_science": "y", "classification-computer_science_archives": "all", "classification-include_cross_list": "include", "date-filter_by": "date_range", "date-from_date": "2025-11-14", "date-to_date": "2025-11-16", "date-date_type": "submitted_date_first", "abstracts": "hide", "size": 200, "order": "-announced_date_first"}
        fetch("official-title-submitted-first-p1", "https://arxiv.org/search/advanced?" + urlencode(params))
