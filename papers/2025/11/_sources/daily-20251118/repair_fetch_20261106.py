"""Bounded Nov18 repair retrieval; never overwrites an existing source."""
import datetime as dt
import json
from pathlib import Path
import subprocess
import sys
import urllib.parse
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
IDS = "2511.11553 2511.11518 2511.11505 2511.11500 2511.11315 2511.11018 2511.11007 2511.10881 2511.10899 2511.10819 2511.10811 2511.11526 2511.11520 2511.11502 2511.11313 2511.11298 2511.11011 2511.10946 2511.11332 2511.11248 2511.10909 2511.10753 2511.13751 2511.10860 2511.11472 2511.16688 2512.00042 2601.08833 2511.21706 2511.16691 2511.12768 2511.12693 2511.12596 2511.12579 2511.12497 2511.09920 2511.01317 2511.12500 2511.17586 2511.12586".split()
UTC = dt.timezone.utc
NY = ZoneInfo("America/New_York")
BJT = ZoneInfo("Asia/Shanghai")


def fetch(name, url, extra=()):
    dest = ROOT / name
    if dest.exists():
        return dest
    started = dt.datetime.now(UTC).isoformat()
    run = subprocess.run(["curl", "-L", "-sS", "--connect-timeout", "10", "--max-time", "35", "-A", "Mozilla/5.0", *extra, url, "-o", str(dest), "-w", "%{http_code}"], capture_output=True, text=True)
    receipt = {"url": url, "extra": list(extra), "executed_at": started, "http_status": run.stdout, "exit_code": run.returncode, "error": run.stderr, "bytes": dest.stat().st_size if dest.exists() else 0}
    (ROOT / (name + ".receipt.json")).write_text(json.dumps(receipt, indent=2))
    print(json.dumps({"file": name, **receipt}), flush=True)
    return dest


def lower_bound(submitted):
    local = dt.datetime.fromisoformat(submitted.replace("Z", "+00:00")).astimezone(NY)
    cutoff = local.replace(hour=14, minute=0, second=0, microsecond=0)
    if local >= cutoff:
        cutoff += dt.timedelta(days=1)
    while cutoff.weekday() >= 5:
        cutoff += dt.timedelta(days=1)
    # Friday's before-cutoff submissions are announced Sunday evening.
    announce = cutoff.replace(hour=20)
    if cutoff.weekday() == 4:
        announce += dt.timedelta(days=2)
    return announce.astimezone(UTC)


def dates():
    for ident in IDS:
        path = ROOT / ("datacite-" + ident + ".json")
        if not path.exists():
            path = fetch("REPAIR_datacite-" + ident + ".json", "https://api.datacite.org/dois/10.48550/arXiv." + ident)
        d = json.loads(path.read_text())["data"]
        a = d["attributes"]
        v1 = [x["date"] for x in a.get("dates", []) if x.get("dateType") == "Submitted" and x.get("dateInformation") == "v1"]
        assert len(v1) == 1, (ident, v1)
        assert a["doi"].lower() == "10.48550/arxiv." + ident
        assert d["relationships"]["client"]["data"]["id"] == "arxiv.content"
        assert a["state"] == "findable"
        lo = lower_bound(v1[0])
        hi = dt.datetime.fromisoformat(a["registered"].replace("Z", "+00:00"))
        status = "CONFLICT" if lo > hi else (str(lo.astimezone(BJT).date()) if lo.astimezone(BJT).date() == hi.astimezone(BJT).date() else "CROSS")
        print(json.dumps({"id":ident,"title":a["titles"][0]["title"],"v1":v1[0],"lower_bjt":lo.astimezone(BJT).isoformat(),"registered":a["registered"],"upper_bjt":hi.astimezone(BJT).isoformat(),"day":status,"source":path.name},ensure_ascii=False), flush=True)


if __name__ == "__main__":
    if sys.argv[1:] == ["dates"]:
        dates()
    elif sys.argv[1:] == ["rules"]:
        fetch("REPAIR_arxiv-availability-2025.md", "https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md")
        fetch("REPAIR_datacite-date-definition.html", "https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api")
    elif sys.argv[1:] == ["providers"]:
        fetch("REPAIR_google-pubs-p0.html", "https://research.google/pubs/?category=2025&search=language%20model")
        fetch("REPAIR_hunyuan-zh-all.json", "https://api.hunyuan.tencent.com/api/blog/publicList", ["-H", "accept-language:zh", "-H", "Content-Type: application/json", "-d", '{"pageNum":1,"pageSize":100,"renderType":0}'])
    elif sys.argv[1:] == ["discover"]:
        themes = {
            "model": ["language model", "language models", "LLM", "LLMs", "transformer", "transformers", "self-attention", "mixture of experts"],
            "systems": ["GPU", "kernel", "inference", "serving", "distributed training", "parallel training", "quantization", "compilation"],
            "agents": ["agent", "agents", "tool calling", "tool use", "retrieval augmented", "memory", "context"],
            "multimodal": ["vision-language", "vision language", "multimodal", "world model", "world models", "vision-language-action", "foundation model", "foundation models"],
        }
        for name, terms in themes.items():
            params = {"advanced":"", "classification-computer_science":"y", "classification-include_cross_list":"include", "date-filter_by":"date_range", "date-from_date":"2025-11-16", "date-to_date":"2025-11-17", "date-date_type":"announced_date_first", "abstracts":"show", "size":"200", "order":"-announced_date_first"}
            for i, term in enumerate(terms):
                params.update({f"terms-{i}-operator":"OR" if i else "AND", f"terms-{i}-term":term, f"terms-{i}-field":"all"})
            fetch("REPAIR_arxiv-" + name + "-p0.html", "https://arxiv.org/search/advanced?" + urllib.parse.urlencode(params))
    elif sys.argv[1:] == ["google-pages"]:
        fetch("REPAIR_google-pubs.js", "https://research.google/gr/static/js/googleresearch.js?id=2c4aafebc784bd73ac97d684da739c10")
        for page in [2, 3]:
            fetch(f"REPAIR_google-pubs-p{page}.html", "https://research.google/pubs/?category=2025&search=language%20model&page=" + str(page))
    elif sys.argv[1:] == ["joint-discovery"]:
        themes = {
            "model": '"language model" OR "language models" OR LLM OR LLMs OR transformer OR transformers OR "self-attention" OR "mixture of experts"',
            "systems": 'GPU OR "LLM inference" OR "language model inference" OR "model serving" OR "distributed training" OR "tensor parallel" OR "pipeline parallel" OR "GPU kernel" OR "neural compiler"',
            "agents": '"language agent" OR "LLM agent" OR "AI agent" OR "tool calling" OR "tool use" OR "retrieval augmented" OR "agent memory"',
            "multimodal": '"vision language" OR "vision-language" OR multimodal OR "world model" OR "world models" OR "vision-language-action" OR "foundation model" OR "foundation models"',
        }
        for name, term in themes.items():
            q = 'registered:[2025-11-16T16:00:00Z TO 2025-11-17T15:59:59Z] AND (' + term + ')'
            params = {"client-id":"arxiv.content", "query":q, "page[size]":100, "page[number]":1}
            fetch("REPAIR_joint-" + name + "-p1.json", "https://api.datacite.org/dois?" + urllib.parse.urlencode(params))
    elif sys.argv[1:] == ["specific"]:
        fetch("REPAIR_ieee-crossref-10881.json", "https://api.crossref.org/works/10.1109/TASLPRO.2025.3633059")
        fetch("REPAIR_datacite-T2.json", "https://api.datacite.org/dois/10.48550/arXiv.2505.19768")
        fetch("REPAIR_arxiv-positive-announced.html", "https://arxiv.org/search/advanced?terms-0-operator=AND&terms-0-term=2511.11553&terms-0-field=all&date-filter_by=date_range&date-from_date=2025-11-16&date-to_date=2025-11-17&date-date_type=announced_date_first&abstracts=show&size=50")
        fetch("REPAIR_csCL-nav.html", "https://arxiv.org/list/cs.CL/2025-11?skip=650&show=500")
        fetch("REPAIR_csDC-nav.html", "https://arxiv.org/list/cs.DC/2025-11?skip=0&show=500")
    elif sys.argv[1:] == ["more-discovery"]:
        for name, terms in {
            "systems-synonyms": 'attention OR kernels OR accelerator OR compiler OR quantization OR "parallelism" OR "activation offloading"',
            "generative-synonyms": 'diffusion OR "flow matching" OR "latent dynamics" OR "action conditioned" OR VLA',
        }.items():
            params = {"client-id":"arxiv.content", "query":'registered:[2025-11-16T16:00:00Z TO 2025-11-17T15:59:59Z] AND (' + terms + ')', "page[size]":100, "page[number]":1}
            fetch("REPAIR_joint-" + name + "-p1.json", "https://api.datacite.org/dois?" + urllib.parse.urlencode(params))
        fetch("REPAIR_csCL-nav-target.html", "https://arxiv.org/list/cs.CL/2025-11?skip=400&show=250")
        fetch("REPAIR_csLG-nav-target.html", "https://arxiv.org/list/cs.LG/2025-11?skip=1000&show=500")
        for cat in ["cs.AR", "cs.PL", "cs.OS", "cs.PF"]:
            fetch("REPAIR_" + cat + "-nav.html", "https://arxiv.org/list/" + cat + "/2025-11?skip=0&show=500")
    elif sys.argv[1:] == ["core24"]:
        for ident in IDS[:28]:
            if ident in ["2511.13751","2511.16688","2512.00042","2601.08833"]:
                continue
            fetch("REPAIR_core-" + ident + "v1.html", "https://arxiv.org/html/" + ident + "v1")
    elif sys.argv[1:] == ["controls"]:
        controls = [("lm-singular","2511.11518",'"language model"'),("lm-plural","2511.11518",'"language models"'),("transformer","2511.11553","transformer"),("transformers","2511.11553","transformers"),("world-singular","2511.11520",'"world model"'),("world-plural","2511.11520",'"world models"'),("moe-full","2511.11505",'"mixture of experts"'),("moe-short","2511.11505","MoE"),("kernel","2511.11581","kernel"),("kernels","2511.11581","kernels")]
        for name, ident, term in controls:
            params = {"client-id":"arxiv.content", "query":'doi:"10.48550/arxiv.' + ident + '" AND (' + term + ')', "page[size]":10}
            path=fetch("REPAIR_control-" + name + ".json", "https://api.datacite.org/dois?" + urllib.parse.urlencode(params))
            j=json.loads(path.read_text())
            print("CONTROL",name,j.get("meta"),[x["id"] for x in j.get("data",[])],flush=True)
    else:
        raise SystemExit("dates, rules, providers, discover or google-pages")
