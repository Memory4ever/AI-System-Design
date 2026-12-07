"""Bounded retrieval and exact-identity date envelopes for this Daily only."""

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlencode
from urllib.request import Request, urlopen


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "scripts"))
from arxiv_publication_date import publication_date_envelope


def fetch(label, url):
    path = HERE / ("REPAIR_RAW_20261114_" + label)
    side = path.with_name(path.name + ".request.json")
    if path.exists() or side.exists():
        raise RuntimeError("Refusing to overwrite: " + str(path))
    record = {"url": url, "checked_at": datetime.now(timezone.utc).isoformat()}
    try:
        with urlopen(Request(url, headers={"User-Agent": "AI-System-Design bounded research"}), timeout=55) as response:
            raw = response.read()
            record.update(status=response.status, final_url=response.url,
                          bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
        path.write_bytes(raw)
    except Exception as exc:
        record["error"] = str(exc)
        raw = None
    side.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    print(label, record.get("status", record.get("error")), flush=True)
    return raw


def dates(extra=False):
    old = (HERE / "ADMISSION_ADDITIONS.md").read_text()
    ids = set(re.findall(r"2512\.\d{5}", old))
    multi = (HERE / "SUP_SOURCES_20261015.md").read_text().split("## 3.")[0]
    ids.update("2512." + x for x in re.findall(r"\b(1\d{4})\b", multi))
    ids.update(re.findall(r"2512\.\d{5}", multi))
    if extra:
        ids = {x for x in ids if not (HERE / ("REPAIR_RAW_20261114_doi_" + x + ".json")).exists()}
    rows = []
    for identity in sorted(ids):
        raw = fetch("doi_" + identity + ".json", "https://api.datacite.org/dois/10.48550/arxiv." + identity)
        if not raw:
            rows.append({"id": identity, "status": "fetch_failed"})
            continue
        data = json.loads(raw)
        envelope = publication_date_envelope(data, identity)
        attr = data["data"]["attributes"]
        rows.append({"id": identity, "title": attr.get("titles"), "envelope": envelope,
                     "relatedIdentifiers": attr.get("relatedIdentifiers"),
                     "descriptions": attr.get("descriptions"), "version": attr.get("version")})
    target = HERE / ("REPAIR_DATE_EXTRA_20261114.json" if extra else "REPAIR_DATE_20261114.json")
    if target.exists():
        raise RuntimeError("Refusing overwrite")
    target.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
    for row in rows:
        e = row.get("envelope", {})
        print(row["id"], e.get("bounded_bjt_date"), e.get("earliest_announcement_utc"),
              e.get("registered_upper_utc"), e.get("reasons"), flush=True)


def discovery(narrow=False):
    groups = {
        "language": '"language model" OR "language models" OR LLM OR LLMs OR transformer OR transformers OR "foundation model" OR "foundation models"',
        "training": '"mixture of experts" OR "mixture-of-experts" OR "model training" OR "reinforcement learning" OR "pre-training" OR pretraining OR "post-training" OR "scaling law" OR "scaling laws"',
        "systems": '"GPU" OR "GPUs" OR "kernel" OR "kernels" OR "compiler" OR "compilers" OR "distributed training" OR "inference" OR "speculative decoding"',
        "multimodal": '"multimodal" OR "multi-modal" OR "world model" OR "world models" OR "vision-language" OR "video generation" OR "audio generation" OR "vision-language-action"',
        "agent": '"agent" OR "agents" OR "tool calling" OR "tool use" OR "retrieval augmented" OR "retrieval-augmented" OR "memory"',
    }
    if narrow:
        model = '"language model" OR "language models" OR LLM OR LLMs OR "foundation model" OR "foundation models" OR VLM OR VLMs OR "large model" OR "large models"'
        groups = {
            "language": model,
            "systems": '(' + groups["systems"] + ') AND (' + model + ' OR "deep learning" OR "neural network" OR "neural networks" OR "machine learning")',
            "training": '(' + groups["training"] + ') AND (' + model + ' OR transformer OR "generative model" OR "generative models")',
            "multimodal": '(' + groups["multimodal"] + ') AND (' + model + ' OR "video generation" OR "audio generation" OR "world model" OR "world models" OR "vision-language-action" OR "diffusion model" OR "diffusion models")',
            "agent": '(' + groups["agent"] + ') AND (' + model + ')',
        }
    for label, terms in groups.items():
        query = 'prefix:10.48550 AND created:[2025-12-16T00:00:00Z TO 2025-12-16T15:59:59Z] AND (' + terms + ')'
        number = 1
        while True:
            url = "https://api.datacite.org/dois?" + urlencode({"query": query, "client-id": "arxiv.content", "page[size]": 100, "page[number]": number})
            raw = fetch(("narrow_" if narrow else "discover_") + label + "_" + str(number) + ".json", url)
            if not raw:
                break
            payload = json.loads(raw)
            print(label, number, "rows", len(payload.get("data", [])), "meta", payload.get("meta"), flush=True)
            if not payload.get("links", {}).get("next"):
                break
            number += 1
            if number > 8:
                raise RuntimeError("Unexpected broad source; narrow before continuing")


parser = argparse.ArgumentParser()
parser.add_argument("mode", choices=["dates", "dates-extra", "discovery", "narrow", "url", "text", "captions", "definitions", "inventory", "evidence", "abs", "doi", "abs-text", "abstracts", "qualifications", "list-titles", "list-fetch"])
parser.add_argument("--label")
parser.add_argument("--url")
parser.add_argument("--start", type=int, default=0)
parser.add_argument("--end", type=int, default=100)
parser.add_argument("--ids")
parser.add_argument("--outline", action="store_true")
args = parser.parse_args()
if args.mode == "dates":
    dates()
elif args.mode == "dates-extra":
    dates(extra=True)
elif args.mode == "discovery":
    discovery()
elif args.mode == "narrow":
    discovery(narrow=True)
elif args.mode == "evidence":
    for identity in args.ids.split(","):
        fetch("html_" + identity + "v1.html", "https://arxiv.org/html/" + identity + "v1")
elif args.mode == "abs":
    for identity in args.ids.split(","):
        fetch("abs_" + identity + "v1.html", "https://arxiv.org/abs/" + identity + "v1")
elif args.mode == "doi":
    for identity in args.ids.split(","):
        fetch("doi_" + identity + ".json", "https://api.datacite.org/dois/10.48550/arxiv." + identity)
elif args.mode == "list-fetch":
    for category in args.ids.split(","):
        fetch("list_" + category.replace(".", "") + "_2025-12.html",
              "https://arxiv.org/list/" + category + "/2025-12?skip=0&show=2000")
elif args.mode == "list-titles":
    known = set()
    for path in HERE.glob("REPAIR_RAW_20261114_narrow_*.json"):
        if not path.name.endswith("request.json"):
            known.update(x["id"].rsplit("arxiv.", 1)[-1] for x in json.loads(path.read_text())["data"])
    spec = importlib.util.spec_from_file_location("old_fetch", HERE / "fetch_sources.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    parser = module.Parser()
    parser.feed((HERE / args.label).read_text())
    lists = parser.root.find(lambda n: n.attrs.get("id") == "articles")
    assert len(lists) == 1
    nodes = [n for n in lists[0].children if isinstance(n, module.Element)]
    assert len(nodes) % 2 == 0
    rows = []
    for dt, dd in zip(nodes[::2], nodes[1::2]):
        assert dt.tag == "dt" and dd.tag == "dd"
        links = dt.find(lambda n: n.tag == "a" and n.attrs.get("title") == "Abstract")
        titles = dd.find(lambda n: "list-title" in n.attrs.get("class", "").split())
        assert len(links) == len(titles) == 1
        rows.append((links[0].attrs["href"].rsplit("/", 1)[-1], titles[0].text()))
    print("paging", [n.text() for n in parser.root.find(lambda n: n.attrs.get("class") == "paging")])
    print("received", len(rows), "first", rows[0][0], "last", rows[-1][0])
    selected = [(identity, title) for identity, title in rows
                if identity.startswith("2512.") and args.start <= int(identity.split(".")[1]) < args.end]
    print("bounded title clues only, not public dates", len(selected), "known narrow", sum(i in known for i, _ in selected))
    for identity, title in selected:
        if identity not in known:
            print(identity, title)
elif args.mode == "qualifications":
    items = {}
    for path in sorted(HERE.glob("REPAIR_RAW_20261114_narrow_*.json")):
        if not path.name.endswith("request.json"):
            items.update({x["id"].rsplit("arxiv.", 1)[-1]: x for x in json.loads(path.read_text())["data"]})
    for identity in args.ids.split(","):
        if identity not in items:
            path = HERE / ("REPAIR_RAW_20261114_doi_" + identity + ".json")
            items[identity] = json.loads(path.read_text())["data"]
    spec = importlib.util.spec_from_file_location("old_fetch", HERE / "fetch_sources.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for identity in args.ids.split(","):
        envelope = publication_date_envelope(items[identity], identity)
        print(identity, json.dumps(envelope, ensure_ascii=False))
        parser = module.Parser()
        parser.feed((HERE / ("REPAIR_RAW_20261114_abs_" + identity + "v1.html")).read_text())
        for n in parser.root.find(lambda n: n.tag == "td" and any(c.startswith("tablecell") for c in n.attrs.get("class", "").split()) or n.attrs.get("class") == "submission-history"):
            print(n.text())
elif args.mode == "abs-text":
    spec = importlib.util.spec_from_file_location("old_fetch", HERE / "fetch_sources.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for identity in args.ids.split(","):
        parser = module.Parser()
        parser.feed((HERE / ("REPAIR_RAW_20261114_abs_" + identity + "v1.html")).read_text())
        print("\n" + identity)
        for n in parser.root.find(lambda n: n.tag == "blockquote" or n.attrs.get("class") in {"title mathjax", "dateline", "comments", "submission-history"}):
            print(n.text())
elif args.mode == "abstracts":
    items = {}
    for path in sorted(HERE.glob("REPAIR_RAW_20261114_narrow_*.json")):
        if not path.name.endswith("request.json"):
            items.update({x["id"].rsplit("arxiv.", 1)[-1]: x for x in json.loads(path.read_text())["data"]})
    for identity in args.ids.split(","):
        item = items[identity]
        a = item["attributes"]
        print("\n", identity, a["titles"], "version", a.get("version"))
        print("dates", a.get("dates"), "related", a.get("relatedIdentifiers"))
        print("abstract", a.get("descriptions"))
elif args.mode == "inventory":
    items = {}
    for path in sorted(HERE.glob("REPAIR_RAW_20261114_narrow_*.json")):
        if path.name.endswith("request.json"):
            continue
        for item in json.loads(path.read_text())["data"]:
            items[item["id"]] = item
    print("unique", len(items))
    for index, (key, item) in enumerate(sorted(items.items())):
        if args.start <= index < args.end:
            a = item["attributes"]
            env = publication_date_envelope(item, key.rsplit("arxiv.", 1)[-1])
            print(index, key.rsplit("arxiv.", 1)[-1], env["bounded_bjt_date"], a.get("version"), a["titles"][0]["title"])
elif args.mode in {"text", "captions", "definitions"}:
    spec = importlib.util.spec_from_file_location("old_fetch", HERE / "fetch_sources.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    parser = module.Parser()
    parser.feed((HERE / args.label).read_text())
    tags = {"figcaption"} if args.mode == "captions" else {"h1", "h2", "h3", "h4", "h5", "h6", "p", "table"}
    nodes = parser.root.find(lambda n: "ltx_theorem" in n.attrs.get("class", "").split()) if args.mode == "definitions" else parser.root.find(lambda n: n.tag in tags)
    for index, node in enumerate(nodes):
        if args.start <= index < args.end and (not args.outline or node.tag.startswith("h")):
            print(index, node.attrs.get("id", ""), node.text())
else:
    fetch(args.label, args.url)
