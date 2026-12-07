"""Bounded primary-source requests for this daily supplement only."""
import datetime
import json
from pathlib import Path
import urllib.request
import urllib.parse

ROOT = Path(__file__).resolve().parent

def fetch(name, url, body=None, headers=None):
    request = urllib.request.Request(url, data=None if body is None else json.dumps(body).encode(), headers={"User-Agent": "DailyResearch/1.0", **(headers or {})})
    meta = {"url": url, "body": body, "headers": headers, "checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        with urllib.request.urlopen(request, timeout=55) as response:
            raw = response.read()
            meta.update(status=response.status, final_url=response.url, bytes=len(raw))
            (ROOT / (name + ".raw")).write_bytes(raw)
    except Exception as exc:
        meta["error"] = str(exc)
    (ROOT / (name + ".request.json")).write_text(json.dumps(meta, ensure_ascii=False, indent=2))
    print(name, meta, flush=True)

if __name__ == "__main__":
    import sys
    mode = sys.argv[1]
    if mode == "discovery":
        themes = '("language model" OR "language models" OR LLM OR LLMs OR transformer OR transformers OR "foundation model" OR "foundation models" OR multimodal OR "world model" OR "world models" OR "vision language" OR "vision-language" OR "mixture of experts" OR "mixture-of-experts" OR "GPU kernel" OR "GPU kernels" OR "model serving" OR "distributed training" OR "speculative decoding" OR "reinforcement learning" OR agent OR agents OR diffusion OR "state space model" OR "state space models")'
        for field in ("registered", "created"):
            params = {"client-id": "arxiv.content", "query": f'{field}:[2025-10-28T16:00:00Z TO 2025-10-29T15:59:59Z] AND {themes}', "page[size]": "1000"}
            fetch("repair-datacite-" + field, "https://api.datacite.org/dois?" + urllib.parse.urlencode(params))
    elif mode == "official":
        fetch("repair-google-pubs-p1", "https://research.google/pubs/?category=2025&search=language%20model")
        fetch("repair-hunyuan-zh-all", "https://api.hunyuan.tencent.com/api/blog/publicList", {"pageNum": 1, "pageSize": 100, "renderType": 0}, {"Accept-Language": "zh", "Content-Type": "application/json"})
        fetch("repair-availability-2025", "https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md")
    elif mode == "google-next":
        from html.parser import HTMLParser
        class Links(HTMLParser):
            def handle_starttag(self, tag, attrs):
                href = dict(attrs).get("href", "")
                if tag == "a" and "page=" in href:
                    print(href)
                    if "page=2" in href:
                        fetch("repair-google-pubs-p2", urllib.parse.urljoin("https://research.google/", href))
        Links().feed((ROOT / "repair-google-pubs-p1.raw").read_text())
    elif mode == "exact":
        for identity in sys.argv[2:]:
            fetch("repair-exact-" + identity, "https://api.datacite.org/dois/10.48550/arxiv." + identity)
            fetch("repair-abs-" + identity, "https://arxiv.org/abs/" + identity)
    elif mode == "url":
        fetch(sys.argv[2], sys.argv[3])
    elif mode == "batch-v1":
        for identity in sys.argv[2:]:
            fetch("repair-v1-" + identity, "https://arxiv.org/abs/" + identity + "v1")
    elif mode == "batch-body":
        for identity in sys.argv[2:]:
            fetch("repair-body-" + identity + "v1", "https://arxiv.org/html/" + identity + "v1")
    elif mode == "batch-current":
        for identity in sys.argv[2:]:
            fetch("repair-abs-" + identity, "https://arxiv.org/abs/" + identity)
    elif mode == "controls":
        for name, theme in [("singular", '"language model"'), ("plural", '"language models"'), ("synonym", '("large language" OR LLM OR LLMs)')]:
            params = {"client-id": "arxiv.content", "query": 'registered:[2025-10-28T16:00:00Z TO 2025-10-29T15:59:59Z] AND ' + theme, "page[size]": "1000"}
            fetch("repair-positive-" + name, "https://api.datacite.org/dois?" + urllib.parse.urlencode(params))
