import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[5]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'scripts'))
from arxiv_publication_date import publication_date_envelope

OUT = HERE / 'repair_raw_20261114'
OUT.mkdir(exist_ok=True)

def fetch(label, url):
    path = OUT / (label + '.json')
    if path.exists():
        return json.loads(path.read_text())
    record = {'url': url, 'checked_at': datetime.now(timezone.utc).isoformat()}
    try:
        with urlopen(Request(url, headers={'User-Agent': 'AI-System-Design-Research/1.0'}), timeout=60) as response:
            raw = response.read().decode()
            record.update(status=response.status, payload=json.loads(raw))
    except Exception as error:
        record['error'] = str(error)
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
    return record

def query(label, expression):
    return fetch(label, 'https://api.datacite.org/dois?' + urlencode({'query': expression, 'page[size]': '1000'}))

ids = list(dict.fromkeys(re.findall(r'\[(\d{4}\.\d{5})v1\]', (HERE / 'SUP_DATE_20261014.md').read_text())))
assert len(ids) == 203, len(ids)
results = []
for start in range(0, len(ids), 20):
    subset = ids[start:start + 20]
    raw = query('known-%03d' % start, 'doi:(' + ' OR '.join('10.48550/arxiv.' + value for value in subset) + ')')
    payload = raw.get('payload', {})
    found = {row['id'].lower().split('arxiv.')[-1]: row for row in payload.get('data', [])}
    for identity in subset:
        row = found.get(identity)
        envelope = publication_date_envelope(row, identity) if row else {'status': 'missing', 'arxiv_id': identity}
        results.append(envelope)
    print(start, 'requested', len(subset), 'returned', len(found), 'total', payload.get('meta', {}).get('total'), flush=True)
    time.sleep(.2)
(OUT / 'known-envelopes.json').write_text(json.dumps(results, indent=2) + '\n')

topics = {
    'model': '(titles.title:("language model" OR "language models" OR "foundation model" OR "foundation models" OR transformer OR transformers OR "mixture of experts") OR descriptions.description:("large language model" OR "large language models"))',
    'system': '(titles.title:("LLM inference" OR "LLM serving" OR "GPU kernel" OR "GPU kernels" OR "distributed training" OR "KV cache" OR accelerator OR compiler OR "model compression" OR quantization))',
    'multimodal': '(titles.title:(multimodal OR "vision language" OR "vision-language" OR "world model" OR "world models" OR "video generation" OR "image generation" OR "vision language action" OR VLA))',
    'agent': '(titles.title:("LLM agent" OR "LLM agents" OR "language agents" OR "tool calling" OR "retrieval augmented" OR "multi-agent" OR "agent memory"))',
}
window = 'client.client-id:arxiv.content AND registered:[2025-12-13T16:00:00Z TO 2025-12-14T15:59:59.999Z]'
for label, terms in topics.items():
    raw = query('discover-' + label, window + ' AND ' + terms)
    print(label, raw.get('status'), raw.get('payload', {}).get('meta', {}).get('total'), flush=True)
query('positive-control', 'doi:10.48550/arxiv.2512.13733 AND ' + topics['model'])
query('negative-control', 'doi:10.48550/arxiv.2512.13733 AND ' + window)
