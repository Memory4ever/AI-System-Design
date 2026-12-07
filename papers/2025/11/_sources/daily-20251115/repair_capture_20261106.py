"""Capture bounded, explicitly selected primary records for this day only."""

import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent


def capture(name, url, body=None, headers=None):
    target = ROOT / name
    if target.exists():
        return json.loads(target.read_text()) if name.endswith('.json') else target.read_text()
    request = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                     headers={'User-Agent': 'DailyRepair/1.0', **(headers or {})})
    if body:
        request.add_header('Content-Type', 'application/json')
    meta = {'url': url, 'method': request.get_method(), 'body': body,
            'headers': dict(request.header_items()), 'checked_at': datetime.now(timezone.utc).isoformat()}
    try:
        with urllib.request.urlopen(request, timeout=35) as response:
            raw = response.read()
            meta.update(status=response.status, response_url=response.url,
                        response_headers=dict(response.headers), bytes=len(raw))
        target.write_bytes(raw)
    except Exception as error:
        meta['error'] = str(error)
        raw = b''
    (ROOT / (name + '.request.json')).write_text(json.dumps(meta, indent=2) + '\n')
    print(name, meta.get('status'), meta.get('bytes'), meta.get('error', ''), flush=True)
    return json.loads(raw) if raw and name.endswith('.json') else raw.decode(errors='replace')


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'dates':
        ids = '09700 09710 09741 09748 09864 09873 09880 09883 09958 09973 09993 10054 10098 10279 10289 10292 10395 10400 11729 10753 09837 09861 10442 10480'.split()
        for part in range(0, len(ids), 8):
            query = ' OR '.join('doi:10.48550/arxiv.2511.' + value for value in ids[part:part+8])
            url = 'https://api.datacite.org/dois?' + urllib.parse.urlencode({'client-id': 'arxiv.content', 'query': '(' + query + ')', 'page[size]': 100})
            capture(f'REPAIR_DC_DATES_B{part//8+1}_20261106.json', url)
    elif mode == 'source':
        capture('REPAIR_RULES_20250106_20261106.md', 'https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md')
        capture('REPAIR_HUNYUAN_ZH_20261106.json', 'https://api.hunyuan.tencent.com/api/blog/publicList', {'pageNum': 1, 'pageSize': 100, 'renderType': 0}, {'accept-language': 'zh'})
        capture('REPAIR_GOOGLE_P1_20261106.html', 'https://research.google/pubs/?category=2025&search=language%20model')
    elif mode == 'themes':
        themes = {
            'LANGUAGE': 'titles.title:("language model" OR "language models" OR LLM OR LLMs OR transformer OR transformers OR "mixture of experts" OR "foundation model" OR "foundation models")',
            'SYSTEM': 'titles.title:(inference OR serving OR "GPU" OR kernel OR compiler OR distributed OR parallel OR quantization OR checkpoint OR memory OR offloading)',
            'TRAIN': 'titles.title:("reinforcement learning" OR "post-training" OR "pre-training" OR pretraining OR distillation OR alignment OR "fine-tuning" OR optimization OR "test-time")',
            'AGENT': 'titles.title:(agent OR agents OR reasoning OR "tool use" OR retrieval OR RAG OR multimodal OR "vision-language" OR "world model" OR "world models" OR "video generation" OR "diffusion model" OR "diffusion models")',
        }
        for label, theme in themes.items():
            for page in range(1, 5):
                query = 'registered:[2025-11-13T16:00:00Z TO 2025-11-14T15:59:59Z] AND (' + theme + ')'
                url = 'https://api.datacite.org/dois?' + urllib.parse.urlencode({'client-id': 'arxiv.content', 'query': query, 'page[size]': 100, 'page[number]': page, 'sort': 'registered'})
                result = capture(f'REPAIR_DC_{label}_P{page}_20261106.json', url)
                if not result or page >= result.get('meta', {}).get('totalPages', 1):
                    break
    elif mode == 'controls':
        for label, term in [('SINGULAR', 'language model'), ('PLURAL', 'language models'), ('LLM', 'LLM'), ('LLMS', 'LLMs')]:
            query = 'registered:[2025-11-13T16:00:00Z TO 2025-11-14T15:59:59Z] AND titles.title:"' + term + '"'
            url = 'https://api.datacite.org/dois?' + urllib.parse.urlencode({'client-id': 'arxiv.content', 'query': query, 'page[size]': 100})
            capture(f'REPAIR_DC_CONTROL_{label}_20261106.json', url)
    elif mode == 'google':
        capture('REPAIR_GOOGLE_JS_20261106.js', 'https://research.google/gr/static/js/googleresearch.js?id=2c4aafebc784bd73ac97d684da739c10')
        for page in (2, 3):
            capture(f'REPAIR_GOOGLE_P{page}_20261106.html', 'https://research.google/pubs/?category=2025&search=language%20model&page=' + str(page))
    elif mode == 'selected':
        for identity in sys.argv[2:]:
            capture(f'REPAIR_AB_{identity}_20261106.html', 'https://arxiv.org/abs/2511.' + identity)
            capture(f'REPAIR_CORE_{identity}v1_20261106.html', 'https://arxiv.org/html/2511.' + identity + 'v1')
    elif mode == 'exact-url':
        name, url = sys.argv[2:4]
        if Path(name).name != name or not name.startswith('REPAIR_'):
            raise ValueError('Only same-day REPAIR originals are allowed')
        capture(name, url)
    elif mode == 'title-ids':
        ids = sys.argv[2:]
        for part in range(0, len(ids), 8):
            query = ' OR '.join('doi:10.48550/arxiv.2511.' + value for value in ids[part:part+8])
            url = 'https://api.datacite.org/dois?' + urllib.parse.urlencode({'client-id': 'arxiv.content', 'query': '(' + query + ')', 'page[size]': 100})
            capture(f'REPAIR_DC_TITLE_B{part//8+1}_20261106.json', url)
