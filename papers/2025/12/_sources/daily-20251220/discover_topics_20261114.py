"""Bounded date-and-topic discovery; metadata does not establish first public text."""
import datetime as dt
import json
import pathlib
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
BASE = "https://api.datacite.org/dois"
WINDOW = "registered:[2025-12-18T16:00:00Z TO 2025-12-19T15:59:59Z]"
GROUPS = {
    "language_agent": '"language model" OR "language models" OR LLM OR LLMs OR "foundation model" OR "foundation models" OR "agent memory" OR "tool calling" OR "context engineering" OR "retrieval augmented"',
    "systems": '(GPU OR kernel OR kernels OR compiler OR compilation OR collective OR communication OR scheduling OR quantization OR speculative OR "mixture of experts" OR MoE) AND (model OR models OR training OR inference OR transformer OR transformers)',
    "multimodal": '"vision language" OR "vision-language" OR "vision-language-action" OR "world model" OR "world models" OR "video generation" OR "image generation" OR "diffusion model" OR "diffusion models" OR "flow matching" OR "audio language" OR "speech language"',
    "learning": '(transformer OR transformers OR "foundation model" OR "foundation models" OR "language model" OR "language models") AND (optimization OR optimizer OR learning OR training OR alignment OR representation)',
}
found = {}
for group, terms in GROUPS.items():
    query = WINDOW + " AND (descriptions.description:(" + terms + ") OR titles.title:(" + terms + "))"
    url = BASE + "?" + urllib.parse.urlencode({"client-id": "arxiv.content", "query": query, "page[size]": 100})
    page = 0
    while url:
        page += 1
        req = urllib.request.Request(url, headers={"User-Agent": "AI-System-Design-topic-discovery/1.0"})
        with urllib.request.urlopen(req, timeout=60) as response:
            raw = response.read().decode()
        payload = json.loads(raw)
        record = {"url": url, "checked": dt.datetime.now(dt.timezone.utc).isoformat(), "payload": payload}
        (ROOT / f"DISCOVERY_{group}_{page}_20261114.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
        print(group, page, len(payload["data"]), payload.get("meta"), "next", bool(payload.get("links", {}).get("next")), flush=True)
        for item in payload["data"]:
            identifier = item["id"].split("arxiv.")[-1]
            found.setdefault(identifier, {"data": item, "groups": []})["groups"].append(group)
        url = payload.get("links", {}).get("next")
(ROOT / "DISCOVERY_INDEX_20261114.json").write_text(json.dumps(found, ensure_ascii=False, indent=2) + "\n")
for identifier, item in sorted(found.items()):
    a = item["data"]["attributes"]
    print(identifier, a["titles"][0]["title"], ";".join(item["groups"]), flush=True)
