"""Bounded Daily discovery; saves original bytes plus request metadata."""
import concurrent.futures
from datetime import datetime, timezone
import json
from pathlib import Path
import urllib.request
import urllib.parse
import sys
import re

BASE = Path(__file__).resolve().parent
WINDOW = 'registered:[2026-11-02T16:00:00Z TO 2026-11-03T15:59:59Z]'
TOPICS = {
    'model': '"language model" OR "foundation model" OR Transformer OR "mixture of experts" OR "large model" OR "neural scaling"',
    'train': '"language model" AND (pretraining OR "reinforcement learning" OR alignment OR distillation OR optimization OR data)',
    'infer': '(LLM OR "language model" OR Transformer) AND (inference OR decoding OR cache OR quantization OR serving OR speculative)',
    'system': '(GPU OR accelerator OR kernel OR compiler OR collective OR parallel OR scheduling) AND (LLM OR "language model" OR Transformer OR "deep learning")',
    'multi': '"multimodal model" OR "vision language" OR "world model" OR "vision-language-action" OR "video generation" OR "diffusion model" OR "flow matching"',
    'agent': '(agent OR RAG OR retrieval OR memory OR "tool use") AND (LLM OR "language model" OR "foundation model")',
    'eval': '(evaluation OR benchmark OR safety OR reliability OR security) AND (LLM OR "language model" OR "foundation model")',
}
URLS = {
    'openai': 'https://openai.com/research/',
    'openai-index': 'https://openai.com/research/index/',
    'anthropic': 'https://www.anthropic.com/research',
    'deepmind': 'https://deepmind.google/research/',
    'deepmind-blog': 'https://deepmind.google/blog/',
    'google-pubs': 'https://research.google/pubs/?category=2026&search=language%20model',
    'meta': 'https://ai.meta.com/research/',
    'qwen': 'https://qwenlm.github.io/',
    'deepseek': 'https://www.deepseek.com/',
    'moonshot': 'https://platform.kimi.com/blog',
    'moonshot-github': 'https://api.github.com/orgs/MoonshotAI/repos?sort=updated&per_page=100',
    'hunyuan': 'https://hunyuan.tencent.com/research',
    'zai': 'https://www.zhipuai.cn/zh/research',
    'seed-research': 'https://seed.bytedance.com/en/research',
    'seed-papers': 'https://seed.bytedance.com/en/public_papers',
    'ernie': 'https://ernie.baidu.com/blog/zh/',
    'mimo': 'https://mimo.xiaomi.com/',
    'minimax': 'https://www.minimax.io/blog',
    'minimax-zh': 'https://www.minimaxi.com/blog',
    'minimax-agent': 'https://agent.minimax.io/docs/techblog',
}
for topic, expression in TOPICS.items():
    URLS['datacite-' + topic] = 'https://api.datacite.org/dois?' + urllib.parse.urlencode({
        'client-id': 'arxiv.content', 'query': WINDOW + ' AND (' + expression + ')',
        'page[size]': 1000,
    })
for category in ['cs.LG', 'cs.DC', 'cs.AI', 'cs.CV', 'cs.RO', 'cs.AR', 'cs.PL', 'cs.OS', 'cs.PF', 'cs.IR', 'cs.MA']:
    URLS['arxiv-' + category] = f'https://arxiv.org/list/{category}/2026-11?show=2000'

def fetch(item):
    name, url = item
    record = {'url': url, 'checked_utc': datetime.now(timezone.utc).isoformat()}
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'AI-System-Design research', 'Accept-Language': 'zh'})
        with urllib.request.urlopen(request, timeout=45) as response:
            data = response.read()
            record.update(status=response.status, final_url=response.url, bytes=len(data))
        (BASE / (name + '.raw')).write_bytes(data)
    except Exception as exc:
        record['error'] = str(exc)
    (BASE / (name + '.request.json')).write_text(json.dumps(record, ensure_ascii=False, indent=2))
    return name, record

if __name__ == '__main__':
    if sys.argv[1:] == ['--qwen-js']:
        scripts = re.findall(r'<script[^>]+src=["\x27]([^"\x27]+)', (BASE / 'qwen-new.raw').read_text())
        URLS = {'qwen-js-' + url.rsplit('/', 1)[-1]: url for url in scripts if url.startswith('https://g.alicdn.com/qwenweb/')}
    elif len(sys.argv) > 1:
        URLS = {}
        for identity in sys.argv[1:]:
            URLS['abs-' + identity] = 'https://arxiv.org/abs/' + identity
            URLS['html-' + identity + 'v1'] = 'https://arxiv.org/html/' + identity + 'v1'
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for name, result in pool.map(fetch, URLS.items()):
            print(name, result.get('status', result.get('error')), result.get('bytes', ''))
