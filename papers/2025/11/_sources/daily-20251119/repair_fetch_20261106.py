import argparse
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parent


def fetch(name, url, data=None, headers=()):
    path = ROOT / name
    if path.exists():
        print('reuse', name, flush=True)
        return path
    args = ['curl', '-L', '-sS', '--connect-timeout', '12', '--max-time', '50',
            '--retry', '0', '-A', 'Mozilla/5.0', '-o', str(path), '-w', '%{http_code}\n%{url_effective}']
    for header in headers:
        args += ['-H', header]
    if data is not None:
        args += ['--data', json.dumps(data)]
    result = subprocess.run(args + [url], capture_output=True, text=True)
    receipt = dict(url=url, checked=datetime.now(timezone.utc).isoformat(),
                   method='POST' if data is not None else 'GET', headers=headers,
                   data=data, exit=result.returncode, status=result.stdout,
                   error=result.stderr, bytes=path.stat().st_size if path.exists() else 0)
    path.with_name(path.name + '.receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(name, result.stdout, receipt['bytes'], result.stderr, flush=True)
    return path


parser = argparse.ArgumentParser()
parser.add_argument('mode', choices=['rules', 'sources', 'dates', 'queries', 'google', 'control', 'titles', 'core', 'first', 'ai-tail', 'pdf'])
parser.add_argument('ids', nargs='*')
opts = parser.parse_args()
if opts.mode == 'ai-tail':
    fetch('REPAIR_official-cs.AI-p2.html', 'https://arxiv.org/list/cs.AI/2025-11?skip=2000&show=2000')
elif opts.mode == 'pdf':
    for aid in opts.ids:
        fetch(f'REPAIR_{aid}v1.pdf', f'https://arxiv.org/pdf/{aid}v1')
elif opts.mode == 'rules':
    fetch('REPAIR_arxiv-2025-rules.md', 'https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md')
    fetch('REPAIR_datacite-date-definition.html', 'https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api')
elif opts.mode == 'core':
    for aid in opts.ids:
        fetch(f'REPAIR_{aid}v1.html', f'https://arxiv.org/html/{aid}v1')
        fetch(f'REPAIR_abs-{aid}.html', f'https://arxiv.org/abs/{aid}')
elif opts.mode == 'first':
    fetch('REPAIR_miro-readme.md', 'https://raw.githubusercontent.com/MiroMindAI/MiroThinker/main/README.md')
    fetch('REPAIR_rope-openreview.json', 'https://api2.openreview.net/notes?' + urlencode({'content.title': 'Decoupling Positional and Symbolic Attention Behavior in Transformers'}))
    fetch('REPAIR_nand-crossref.json', 'https://api.crossref.org/works/10.1109/ICCD65941.2025.00040')
    fetch('REPAIR_nand-ieee.html', 'https://ieeexplore.ieee.org/document/11310987')
elif opts.mode == 'sources':
    fetch('REPAIR_google-pubs-p0.html', 'https://research.google/pubs/?category=2025&search=language%20model')
    fetch('REPAIR_hunyuan-zh-all.json', 'https://api.hunyuan.tencent.com/api/blog/publicList',
          {'pageNum': 1, 'pageSize': 100, 'renderType': 0}, ['Content-Type: application/json', 'accept-language:zh'])
elif opts.mode == 'google':
    fetch('REPAIR_google-pubs.js', 'https://research.google/gr/static/js/googleresearch.js?id=2c4aafebc784bd73ac97d684da739c10')
    for page in (2, 3):
        fetch(f'REPAIR_google-pubs-p{page}.html', f'https://research.google/pubs/?category=2025&search=language%20model&page={page}')
elif opts.mode == 'control':
    for label, term in [('singular', '"language model"'), ('plural', '"language models"'), ('llm', 'LLM'), ('llms', 'LLMs'), ('agent', 'agent'), ('agents', 'agents')]:
        params = {'client-id': 'arxiv.content', 'query': 'registered:[2025-11-17T16:00:00Z TO 2025-11-18T15:59:59Z] AND titles.title:' + term, 'page[size]': 100, 'page[number]': 1}
        fetch(f'REPAIR_control-{label}.json', 'https://api.datacite.org/dois?' + urlencode(params))
elif opts.mode == 'titles':
    for label in ('cs.CL', 'cs.LG', 'cs.DC', 'cs.AI', 'cs.CV', 'cs.RO', 'cs.AR', 'cs.PL', 'cs.OS', 'cs.PF', 'cs.IR', 'cs.MA'):
        fetch(f'REPAIR_official-{label}.html', f'https://arxiv.org/list/{label}/2025-11?skip=0&show=2000')
elif opts.mode == 'dates':
    old = ['2511.12573', '2511.12609', '2511.12728', '2511.12828', '2511.12860',
           '2511.12928', '2511.12997', '2511.13091', '2511.13254', '2511.13368',
           '2511.13646', '2511.13676', '2511.13061', '2511.13274', '2511.12638',
           '2511.13207', '2511.13630', '2511.12823']
    script = (ROOT / 'SUP_FETCH_20261015.mjs').read_text()
    current = re.findall(r"'([0-9]{4}\.[0-9]{5})'", script.split('const current = ')[1].split('.map(id')[0])
    for aid in dict.fromkeys(old + current):
        existing = []
        for path in ROOT.glob('*datacite.json'):
            if aid in path.name or (aid == '2511.13254' and path.name == 'soce_datacite.json'):
                existing.append(path)
        if existing:
            print('existing-date', aid, existing[0].name, flush=True)
        else:
            fetch('REPAIR_datacite-' + aid + '.json', 'https://api.datacite.org/dois/10.48550/arxiv.' + aid)
elif opts.mode == 'queries':
    groups = {
        'model': 'titles.title:("language model" OR "language models" OR LLM OR LLMs OR transformer OR transformers OR "foundation model" OR "foundation models" OR "mixture of experts" OR MoE)',
        'systems': 'titles.title:(GPU OR GPUs OR kernel OR kernels OR inference OR serving OR quantization OR quantized OR compiler OR compilation OR checkpoint OR checkpoints OR distributed OR parallelism)',
        'agents': 'titles.title:(agent OR agents OR "tool calling" OR "tool use" OR RAG OR "retrieval augmented" OR "long context" OR memory OR memories)',
        'multimodal': 'titles.title:("vision language" OR "vision-language" OR multimodal OR "multi-modal" OR "world model" OR "world models" OR VLA OR "vision language action" OR "diffusion model" OR "diffusion models" OR "flow matching" OR "generative model" OR "generative models")',
    }
    date = 'registered:[2025-11-17T16:00:00Z TO 2025-11-18T15:59:59Z]'
    for name, query in groups.items():
        for page in range(1, 8):
            params = {'client-id': 'arxiv.content', 'query': date + ' AND (' + query + ')', 'page[size]': 100, 'page[number]': page}
            path = fetch(f'REPAIR_joint-{name}-p{page}.json', 'https://api.datacite.org/dois?' + urlencode(params))
            try:
                obj = json.loads(path.read_text())
                print('query-total', name, obj.get('meta', {}).get('total'), 'page', page, 'items', len(obj.get('data', [])), flush=True)
                if not obj.get('links', {}).get('next'):
                    break
            except (ValueError, OSError):
                break
