import importlib.util
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
OUT = HERE / 'repair_raw_20261114'

def get(label, url, extension='html'):
    path = OUT / (label + '.' + extension)
    if path.exists():
        return
    meta = {'url': url, 'checked_at': datetime.now(timezone.utc).isoformat()}
    try:
        with urlopen(Request(url, headers={'User-Agent': 'AI-System-Design-Research/1.0'}), timeout=60) as response:
            body = response.read()
            meta.update(status=response.status, final_url=response.url, bytes=len(body))
            path.write_bytes(body)
    except Exception as error:
        meta['error'] = str(error)
    (OUT / (label + '.request.json')).write_text(json.dumps(meta, indent=2) + '\n')
    print(label, meta.get('status'), meta.get('bytes'), meta.get('error'), flush=True)

originals = {
    'rules-20250106': 'https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md',
    'datacite-definitions': 'https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api',
    'adjudicator-google': 'https://research.google/pubs/adjudicator-correcting-noisy-labels-with-a-kg-informed-council-of-llm-agents/',
    'loopbench-author': 'https://ali-parsaee.github.io/',
    'valuepilot-author': 'https://www.zlz.link/publication/conf_neurips25_value_pilot/',
}
for label, url in originals.items():
    get(label, url)
for identity in ('2512.11826', '2512.13704', '2512.13713', '2512.13716', '2409.10918'):
    get('abs-' + identity, 'https://arxiv.org/abs/' + identity + 'v1')
get('memoria-crossref', 'https://api.crossref.org/works/10.1109/AIMLSystems67835.2025.11330332', 'json')
get('fsl-prior-datacite', 'https://api.datacite.org/dois/10.48550/arxiv.2409.10918', 'json')

topics = {
    'model-v2': 'titles.title:("language model" OR "language models" OR "foundation model" OR "foundation models" OR transformer OR transformers OR "mixture of experts" OR "model training" OR "model optimization" OR "representation learning")',
    'system-v2': 'titles.title:("LLM inference" OR "LLM serving" OR "large language model serving" OR "GPU kernel" OR "GPU kernels" OR "distributed training" OR "GPU communication" OR "KV cache" OR "KV caches" OR accelerator OR accelerators OR compiler OR compilers OR "model compression" OR quantization OR "model parallel" OR "memory management")',
    'multimodal-v2': 'titles.title:(multimodal OR "multi-modal" OR "vision language" OR "vision-language" OR "world model" OR "world models" OR "video generation" OR "image generation" OR "vision language action" OR "vision-language-action" OR VLA)',
    'agent-v2': 'titles.title:("LLM agent" OR "LLM agents" OR "language agent" OR "language agents" OR "tool calling" OR "tool use" OR "retrieval augmented" OR "retrieval-augmented" OR "multi-agent" OR multiagent OR "agent memory" OR "agentic memory" OR "agent planning")',
}
for field in ('created', 'registered'):
    window = 'client.client-id:arxiv.content AND ' + field + ':[2025-12-13T16:00:00Z TO 2025-12-14T15:59:59.999Z]'
    for label, expression in topics.items():
        url = 'https://api.datacite.org/dois?' + urlencode({'query': window + ' AND ' + expression, 'page[size]': '1000'})
        get('discover-' + field + '-' + label, url, 'json')
