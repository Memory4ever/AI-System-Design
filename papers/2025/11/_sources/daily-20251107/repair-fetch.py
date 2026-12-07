"""Capture bounded primary-source requests and their execution metadata."""
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode

BASE = Path(__file__).parent

def get(name, url, body=None, headers=()):
    path = BASE / (name + '.raw')
    args = ['curl', '-L', '--max-time', '60', '-sS', url, '-o', str(path), '-w', '%{json}']
    for header in headers:
        args += ['-H', header]
    if body is not None:
        args += ['-H', 'content-type: application/json', '--data', json.dumps(body)]
    started = datetime.now(timezone.utc).isoformat()
    result = subprocess.run(args, capture_output=True, text=True)
    try:
        meta = json.loads(result.stdout)
        meta.pop('certs', None)
    except ValueError:
        meta = {'stdout': result.stdout}
    meta.update(started=started, url=url, body=body, headers=list(headers), status=result.returncode, stderr=result.stderr)
    (BASE / (name + '.request.json')).write_text(json.dumps(meta, ensure_ascii=False, indent=2))
    print(name, result.returncode, meta.get('http_code'), meta.get('size_download'), flush=True)
    try:
        return json.loads(path.read_text())
    except (ValueError, OSError):
        return None

if sys.argv[1] == 'discover':
    topics = {
        'model': '("language model" OR "language models" OR LLM OR LLMs OR transformer OR transformers OR "foundation model" OR "foundation models" OR "mixture of experts" OR "mixture-of-experts")',
        'system': '(inference OR serving OR decoding OR "KV cache" OR "KV-cache" OR GPU OR kernel OR kernels OR compiler OR "distributed training" OR parallelism OR quantization)',
        'agent': '(agent OR agents OR "tool calling" OR "tool use" OR "retrieval augmented" OR RAG OR "reinforcement learning" OR "preference optimization")',
        'multimodal': '(multimodal OR "vision language" OR "vision-language" OR diffusion OR "world model" OR "world models" OR "vision-language-action" OR tokenizer OR tokenization)',
    }
    for name, topic in topics.items():
        query = 'registered:[2025-11-05T16:00:00Z TO 2025-11-06T15:59:59Z] AND ' + topic
        url = 'https://api.datacite.org/dois?' + urlencode({'client-id': 'arxiv.content', 'query': query, 'page[size]': 100, 'page[number]': 1})
        data = get('repair-discover-' + name, url)
        if data:
            print(name, 'total', data.get('meta', {}).get('total'), 'next', data.get('links', {}).get('next'), flush=True)
    get('repair-hunyuan-zh', 'https://api.hunyuan.tencent.com/api/blog/publicList', {'pageNum': 1, 'pageSize': 100, 'renderType': 0}, ['accept-language: zh'])
    get('repair-google-pubs', 'https://research.google/pubs/?category=2025&search=language%20model')
    get('repair-rules-2025', 'https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md')
elif sys.argv[1] == 'dois':
    for identity in sys.argv[2:]:
        get('repair-doi-' + identity, 'https://api.datacite.org/dois/10.48550/arXiv.' + identity)
elif sys.argv[1] == 'url':
    get(sys.argv[2], sys.argv[3])
elif sys.argv[1] == 'page2':
    data = json.loads((BASE / 'repair-discover-model.raw').read_text())
    get('repair-discover-model-p2', data['links']['next'])
    for name, term in [('singular', '"language model"'), ('plural', '"language models"'), ('synonym', 'LLMs')]:
        query = 'registered:[2025-11-05T16:00:00Z TO 2025-11-06T15:59:59Z] AND ' + term
        data = get('repair-control-' + name, 'https://api.datacite.org/dois?' + urlencode({'client-id': 'arxiv.content', 'query': query, 'page[size]': 100}))
        if data:
            print(name, data['meta']['total'], [(x['id'], x['attributes']['titles'][0]['title']) for x in data['data'][:3]], flush=True)
elif sys.argv[1] == 'google-details':
    slugs = [
        'a-scalable-framework-for-evaluating-health-language-models',
        'the-role-of-outgoing-connection-heterogeneity-in-feedforward-layers-of-large-language-models',
        'analyzing-similarity-metrics-for-data-selection-for-language-model-pretraining',
        'heart-emotionally-driven-test-time-scaling-of-language-models',
        'plan-tuning-post-training-language-models-to-learn-step-by-step-planning-for-complex-problem-solving',
        'radar-benchmarking-language-models-on-imperfect-tabular-data',
        'tracing-the-representation-geometry-of-language-models-from-pretraining-to-post-training',
        'escaping-collapse-the-strength-of-weak-data-for-large-language-model-training',
        'quantifying-cross-modality-memorization-in-vision-language-models',
        'latent-concept-disentanglement-in-transformer-based-language-models',
        'scaling-embedding-layers-in-language-models',
        'communication-efficient-language-model-training-scales-reliably-and-robustly-scaling-laws-for-diloco',
        'how-does-code-pretraining-affect-language-model-task-performance',
        'asking-clarifying-questions-for-preference-elicitation-with-large-language-models',
        'item-language-model',
        'language-models-know-more-than-they-show-exploring-hallucinations-from-the-models-viewpoint',
    ]
    for i, slug in enumerate(slugs, 1):
        get('repair-google-detail-%02d' % i, 'https://research.google/pubs/' + slug + '/')
elif sys.argv[1] == 'html':
    for identity in sys.argv[2:]:
        get('repair-html-' + identity, 'https://arxiv.org/html/' + identity)
elif sys.argv[1] == 'v1':
    ids = ['2511.' + x + 'v1' for x in sys.argv[3:]]
    get(sys.argv[2], 'https://export.arxiv.org/api/query?' + urlencode({'id_list': ','.join(ids), 'max_results': len(ids)}))
