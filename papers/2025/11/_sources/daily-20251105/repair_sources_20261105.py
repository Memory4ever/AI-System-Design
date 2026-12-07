import json
import re
import urllib.parse
from repair_fetch_20261105 import fetch, ROOT

fetch("REPAIR_ARXIV_RULE_20250106.md", "https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md")
fetch("REPAIR_DATACITE_RULE_20261105.html", "https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api")
fetch("REPAIR_HUNYUAN_ZH_20261105.json", "https://api.hunyuan.tencent.com/api/blog/publicList",
      json.dumps({"pageNum": 1, "pageSize": 100, "renderType": 0}).encode(),
      {"accept-language": "zh", "Content-Type": "application/json"})
base = "https://research.google/pubs/?category=2025&search=language%20model"
raw = fetch("REPAIR_GOOGLE_PUBS_P1_20261105.html", base).decode()
scripts = re.findall(r'<script[^>]+src="([^"]+)"', raw) + re.findall(r'var scriptUrl = "([^"]+)"', raw)
for index, source in enumerate(scripts):
    if "research" in source or "/static/" in source:
        fetch(f"REPAIR_GOOGLE_JS_{index}_20261105.js", urllib.parse.urljoin(base, source))
for page in range(2, 4):
    fetch(f"REPAIR_GOOGLE_PUBS_P{page}_20261105.html", base + "&page=" + str(page))
print("source captures ready", flush=True)

groups = {
    "MODEL": '"language model" OR "language models" OR LLM OR LLMs OR transformer OR transformers OR "foundation model" OR "foundation models" OR "world model" OR "world models" OR "vision language" OR diffusion OR "flow matching"',
    "SYSTEM": 'GPU OR "model parallel" OR "distributed training" OR "KV cache" OR "KV caches" OR kernel OR kernels OR "inference serving" OR "agent workflow" OR "agent workflows" OR "retrieval augmented" OR "retrieval-augmented" OR "mixture of experts" OR "mixture-of-experts"',
}
for label, terms in groups.items():
    query = 'registered:[2025-11-03T16:00:00Z TO 2025-11-04T15:59:59Z] AND (' + terms + ')'
    for page in range(1, 6):
        url = "https://api.datacite.org/dois?" + urllib.parse.urlencode({"client-id": "arxiv.content", "query": query, "page[size]": 100, "page[number]": page})
        raw = fetch(f"REPAIR_DISCOVERY_{label}_P{page}_20261105.json", url)
        if not raw:
            break
        result = json.loads(raw)
        print(label, page, result.get("meta", {}).get("total"), len(result.get("data", [])), flush=True)
        if not result.get("links", {}).get("next"):
            break
