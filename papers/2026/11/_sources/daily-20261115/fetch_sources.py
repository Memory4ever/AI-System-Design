"""Bounded raw-source capture for Daily 2026-11-15; no Hunyuan directory access."""
import concurrent.futures
import datetime
import gzip
import json
from pathlib import Path
import sys
import urllib.error
import urllib.request

ROOT = Path(__file__).parent
SOURCES = {
    'openai': 'https://openai.com/research/',
    'anthropic': 'https://www.anthropic.com/research',
    'deepmind': 'https://deepmind.google/research/',
    'googlepubs': 'https://research.google/pubs/',
    'meta': 'https://ai.meta.com/research/',
    'qwen': 'https://qwenlm.github.io/',
    'deepseek': 'https://www.deepseek.com/',
    'kimi': 'https://platform.kimi.com/blog',
    'moongithub': 'https://api.github.com/orgs/MoonshotAI/repos?sort=updated&per_page=100&page=1',
    'zai': 'https://www.zhipuai.cn/zh/research',
    'zairelease': 'https://docs.z.ai/release-notes/new-released',
    'seed': 'https://seed.bytedance.com/en/research',
    'seedpapers': 'https://seed.bytedance.com/en/public_papers',
    'ernie': 'https://ernie.baidu.com/blog/zh/',
    'mimo': 'https://mimo.xiaomi.com/',
    'minimax': 'https://www.minimax.io/blog',
    'minimaxcn': 'https://www.minimaxi.com/blog',
    'minimaxagent': 'https://agent.minimax.io/docs/techblog',
    'arxivavailability': 'https://info.arxiv.org/help/availability.html',
    'arxivCL': 'https://arxiv.org/list/cs.CL/recent?skip=0&show=2000',
    'openairss': 'https://openai.com/news/rss.xml',
    'deepmindblog': 'https://deepmind.google/blog/',
    'googleblog': 'https://research.google/blog/',
    'qwenresearch': 'https://qwen.ai/research',
    'kimiresearch': 'https://www.kimi.com/research',
    'deepseeknews': 'https://www.deepseek.com/news/',
    'ernieresearch': 'https://ernie.baidu.com/research/',
    'mimojs': 'https://cdn.cnbj1.fds.api.mi-img.com/aife/mimo-blog-fe/doc_build/static/js/index.9b3a41f5.js',
    'qwenjs': 'https://g.alicdn.com/qwenweb/qwen-ai-fe/0.0.89/js/p_home-index.js',
    'qwenapi': 'https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US',
    'qwenapi_zh': 'https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN',
    'qwen_exact_empty': 'https://qwen.ai/api/v2/article/8e98ee65-9e60-4c9b-a688-fc150e3dab2a',
    'mimorepeat': 'https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition',
    'mimoseries': 'https://mimo.xiaomi.com/mimo-v2-6',
    'gdmhydrogen': 'https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/',
    'gdmcode': 'https://deepmind.google/blog/introducing-alphaproof-code/',
    'kimicode_releases': 'https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=20&page=1',
    'kimiblog': 'https://www.kimi.com/blog',
}

def fetch(item):
    name, url = item
    meta = {'name': name, 'url': url, 'started': datetime.datetime.now().astimezone().isoformat()}
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 DailyResearch/1.0'})
        with urllib.request.urlopen(req, timeout=40) as response:
            raw = response.read()
            meta.update(status=response.status, final_url=response.url, headers=dict(response.headers))
    except urllib.error.HTTPError as err:
        raw = err.read()
        meta.update(status=err.code, final_url=err.url, error=str(err))
    except Exception as err:
        raw = b''
        meta.update(status=None, error=repr(err))
    meta.update(bytes=len(raw), finished=datetime.datetime.now().astimezone().isoformat())
    (ROOT / f'RAW_{name}.gz').write_bytes(gzip.compress(raw))
    (ROOT / f'REQUEST_{name}.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2) + '\n')
    return {k: meta[k] for k in ('name', 'status', 'bytes', 'finished')}

if __name__ == '__main__':
    selected = {key: SOURCES[key] for key in sys.argv[1:]} if len(sys.argv) > 1 else SOURCES
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        for result in pool.map(fetch, selected.items()):
            print(json.dumps(result, ensure_ascii=False), flush=True)
