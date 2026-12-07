"""Bounded downloads for this day's repair; no semantic or completion decisions."""
import argparse
import datetime as dt
import json
import pathlib
import subprocess
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent


def fetch(name, url, headers=(), data=None, allow_missing=False):
    path = ROOT / name
    if path.exists():
        return path.read_bytes()
    command = ["curl", "-L", "-sS", "--max-time", "50", "--connect-timeout", "15",
               "-A", "AI-System-Design bounded historical inspection", "-o", str(path),
               "-w", "%{http_code}\n%{url_effective}\n%{content_type}\n"]
    for header in headers:
        command += ["-H", header]
    if data is not None:
        command += ["--data", data]
    started = dt.datetime.now(dt.timezone.utc).isoformat()
    result = subprocess.run(command + [url], text=True, capture_output=True)
    receipt = dict(url=url, headers=list(headers), data=data, started_utc=started,
                   ended_utc=dt.datetime.now(dt.timezone.utc).isoformat(),
                   exit=result.returncode, response=result.stdout, error=result.stderr,
                   bytes=path.stat().st_size if path.exists() else 0)
    path.with_suffix(path.suffix + ".receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(name, result.stdout.splitlines()[:1], receipt["bytes"], flush=True)
    missing = allow_missing and result.stdout.startswith("404\n")
    if result.returncode or (not result.stdout.startswith("200\n") and not missing):
        raise SystemExit("Request failed; stop this bounded batch without projecting empty coverage")
    return path.read_bytes() if path.exists() else b""


parser = argparse.ArgumentParser()
parser.add_argument("phase", choices=["rules", "discover", "ids", "ids2", "papers", "abstracts", "directories", "controls"])
parser.add_argument("ids", nargs="*")
args = parser.parse_args()
if args.phase == "rules":
    for name, url in [
        ("arxiv-availability-2025.md", "https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md"),
        ("datacite-date-definition.html", "https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api")]:
        fetch("REPAIR_" + name, url)
elif args.phase in {"ids", "ids2"}:
    for identity in args.ids:
        prefix = "datacite" if args.phase == "ids" else "dc2"
        fetch(f"REPAIR_{prefix}-{identity}.json", f"https://api.datacite.org/dois/10.48550/arXiv.{identity}")
elif args.phase == "controls":
    for name, term in [("single", '"language model"'), ("plural", '"language models"'),
                       ("llm", '"LLM"'), ("llms", '"LLMs"')]:
        params = {"client-id": "arxiv.content", "query": 'doi:"10.48550/arxiv.2511.14116" AND ' + term,
                  "page[size]": 10}
        fetch(f"REPAIR_control-{name}.json", "https://api.datacite.org/dois?" + urllib.parse.urlencode(params))
elif args.phase == "papers":
    for identity in args.ids:
        fetch(f"REPAIR_{identity}v1.html", f"https://arxiv.org/html/{identity}v1", allow_missing=True)
elif args.phase == "abstracts":
    for identity in args.ids:
        fetch(f"REPAIR_abs-{identity}v1.html", f"https://arxiv.org/abs/{identity}v1")
elif args.phase == "directories":
    fetch("REPAIR_hunyuan-zh-all.json", "https://api.hunyuan.tencent.com/api/blog/publicList",
          ["Content-Type: application/json", "accept-language: zh"],
          json.dumps(dict(pageNum=1, pageSize=100, renderType=0)))
    fetch("REPAIR_google-pubs-p0.html", "https://research.google/pubs/?category=2025&search=language%20model")
elif args.phase == "discover":
    topics = {
        "model": ['"language model"', '"language models"', '"foundation model"', '"foundation models"',
                  "transformer", "transformers", '"mixture of experts"', '"mixture-of-experts"',
                  "pretraining", '"pre-training"', '"post-training"', '"reinforcement learning"', "distillation"],
        "systems": ['"large model"', '"large models"', "GPU", "GPUs", "kernel", "kernels",
                    '"KV cache"', '"KV-cache"', "quantization", '"distributed training"',
                    '"model serving"', '"tensor parallel"', '"tensor parallelism"', "NCCL"],
        "agents": ['"language agent"', '"language agents"', '"LLM agent"', '"LLM agents"',
                   '"tool calling"', '"tool use"', '"retrieval augmented"', '"retrieval-augmented"',
                   '"agentic"', '"multi-agent"', '"reasoning model"', '"reasoning models"'],
        "multimodal": ["multimodal", '"multi-modal"', '"vision language"', '"vision-language"',
                       '"world model"', '"world models"', '"diffusion model"', '"diffusion models"',
                       '"flow matching"', '"vision-language-action"', '"speech generation"'],
    }
    for topic, terms in topics.items():
        query = 'registered:[2025-11-18T16:00:00Z TO 2025-11-19T15:59:59Z] AND (' + " OR ".join(terms) + ')'
        for page in range(1, 6):
            params = {"client-id": "arxiv.content", "query": query, "page[size]": 100,
                      "page[number]": page, "sort": "created"}
            raw = fetch(f"REPAIR_discover-{topic}-p{page}.json", "https://api.datacite.org/dois?" + urllib.parse.urlencode(params))
            payload = json.loads(raw)
            print(topic, page, payload.get("meta"), flush=True)
            if not payload.get("links", {}).get("next"):
                break
        else:
            raise SystemExit("Bound reached before exhaustion; preserve next as ordinary work")
