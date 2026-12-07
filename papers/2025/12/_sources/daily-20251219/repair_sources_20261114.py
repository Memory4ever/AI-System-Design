"""Bounded date/topic discovery or exact-version source recovery for Dec19."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lines = []
        self.buffer = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        if tag in ("p", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "li", "figcaption"):
            self.flush()

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)
        if tag in ("p", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "li", "figcaption"):
            self.flush()

    def handle_data(self, data):
        if not self.skip:
            self.buffer.append(data)

    def flush(self):
        line = " ".join("".join(self.buffer).split())
        if line:
            self.lines.append(line)
        self.buffer = []


def get(url, path):
    if path.exists():
        return path.read_bytes()
    with urlopen(Request(url, headers={"User-Agent": "AI-System-Design/1.0"}), timeout=45) as r:
        body = r.read()
    path.write_bytes(body)
    return body


def exact(identity, kinds=("abs", "html")):
    result = {"identity": identity, "checked_at": datetime.now().astimezone().isoformat()}
    for kind in kinds:
        url = "https://arxiv.org/" + kind + "/" + identity + "v1"
        path = HERE / ("REPAIR_" + kind.upper() + "_" + identity + "v1_20261114.raw.html")
        try:
            body = get(url, path)
            parser = Text()
            parser.feed(body.decode("utf-8"))
            parser.flush()
            lines = parser.lines
            textpath = path.with_suffix(".txt")
            textpath.write_text("\n".join(f"{i+1}: {s}" for i, s in enumerate(lines)) + "\n")
            result[kind] = {"url": url, "lines": len(lines), "path": str(textpath.name)}
        except Exception as error:
            result[kind] = {"url": url, "error": str(error)}
    (HERE / ("REPAIR_FETCH_" + identity + "_20261114.json")).write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    )
    print(json.dumps(result), flush=True)


def discovery():
    topics = {
        "language-agent": '(titles.title:("language model" OR LLM OR transformer OR agent OR RAG OR reasoning OR "large language models") OR descriptions.description:("language model" OR "LLM" OR "language models"))',
        "multimodal-world": '(titles.title:(multimodal OR "vision-language" OR diffusion OR "world model" OR "video generation" OR "vision language action" OR VLA OR "generative model" OR "foundation model") OR descriptions.description:("foundation models" OR "world models" OR "vision-language-action"))',
        "systems-learning": '(titles.title:("GPU" OR "inference" OR "pretraining" OR "attention" OR "memory" OR "kernel" OR "compiler" OR "distributed training" OR "reinforcement learning" OR "representation learning" OR "continual learning" OR "flow matching" OR "state space" OR "embedding"))',
        "synonyms-control": '(titles.title:("AI agents" OR "generative modeling" OR "generative models" OR "concept decoders" OR "fictional" OR "phase information" OR "portrait" OR "SAM3" OR "kernels" OR "compilers" OR "accelerators" OR "serving" OR "scheduling" OR "communication" OR "collectives" OR "MoE" OR "experts" OR "tokenizer" OR "tokenization" OR "pre-training" OR "post-training" OR "retrieval" OR "SSM"))',
    }
    for name, topic in topics.items():
        query = 'registered:[2025-12-17T16:00:00Z TO 2025-12-18T15:59:59Z] AND ' + topic
        url = "https://api.datacite.org/dois?" + urlencode({
            "client-id": "arxiv.content", "query": query,
            "page[size]": 1000, "page[number]": 1,
        })
        path = HERE / ("REPAIR_DISCOVERY_" + name + "_20261114.json")
        try:
            payload = json.loads(get(url, path))
            total = payload.get("meta", {}).get("total")
            result = {"name": name, "request_url": url, "checked_at": datetime.now().astimezone().isoformat(),
                      "query": query, "total": total, "received": len(payload.get("data", [])),
                      "links": payload.get("links"), "closed": total == len(payload.get("data", []))}
            (HERE / ("REPAIR_DISCOVERY_" + name + "_20261114.request.json")).write_text(
                json.dumps(result, ensure_ascii=False, indent=2) + "\n"
            )
            print(json.dumps(result), flush=True)
        except Exception as error:
            print(name, str(error), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--discover", action="store_true")
    parser.add_argument("--abs-only", action="store_true")
    parser.add_argument("identities", nargs="*")
    args = parser.parse_args()
    if args.discover:
        discovery()
    else:
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(lambda identity: exact(identity, ("abs",) if args.abs_only else ("abs", "html")), args.identities))
