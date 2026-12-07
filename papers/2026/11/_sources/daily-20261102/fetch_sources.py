"""Download only the current Daily's raw source responses, never classify them."""
import concurrent.futures
import datetime
import json
from pathlib import Path
import urllib.request
import sys

BASE = Path(__file__).resolve().parent
SOURCES = {
    'openai': 'https://openai.com/research/',
    'openai_news': 'https://openai.com/news/research/',
    'anthropic': 'https://www.anthropic.com/research',
    'deepmind': 'https://deepmind.google/research/',
    'deepmind_news': 'https://deepmind.google/blog/',
    'google_pubs': 'https://research.google/pubs/?year=2026',
    'meta': 'https://ai.meta.com/research/',
    'qwen': 'https://qwen.ai/blog',
    'qwen_retrieval': 'https://qwen.ai/api/v1/blog/retrieval?type=qwen_ai&language=en-US',
    'deepseek': 'https://www.deepseek.com/',
    'kimi': 'https://platform.kimi.com/blog',
    'moonshot_repos': 'https://api.github.com/orgs/MoonshotAI/repos?sort=updated&per_page=100',
    'hunyuan': 'https://hunyuan.tencent.com/research',
    'zai': 'https://www.zhipuai.cn/zh/research',
    'zai_release': 'https://docs.z.ai/release-notes/new-released',
    'seed_research': 'https://seed.bytedance.com/en/research',
    'seed_papers': 'https://seed.bytedance.com/en/public_papers',
    'ernie': 'https://ernie.baidu.com/blog/zh/',
    'mimo': 'https://mimo.xiaomi.com/',
    'mimo_model': 'https://mimo.xiaomi.com/docs/en-US/updates/model',
    'minimax_en': 'https://www.minimax.io/blog',
    'minimax_zh': 'https://www.minimaxi.com/blog',
    'minimax_agent': 'https://agent.minimax.io/docs/techblog',
    'arxiv_rules': 'https://info.arxiv.org/help/availability.html',
}

def fetch(item):
    key, url = item
    receipt = {'url': url, 'checked_at': datetime.datetime.now().astimezone().isoformat()}
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 AI-System-Design research', 'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8'})
        with urllib.request.urlopen(req, timeout=35) as response:
            body = response.read()
            receipt.update(status=response.status, final_url=response.url, content_type=response.headers.get('Content-Type'), bytes=len(body))
        (BASE / (key + '.raw')).write_bytes(body)
    except Exception as error:
        receipt['error'] = str(error)
    (BASE / (key + '.receipt.json')).write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
    return key, receipt

if __name__ == '__main__':
    if len(sys.argv) == 3:
        print(fetch((sys.argv[1], sys.argv[2])))
        raise SystemExit
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
        for key, receipt in executor.map(fetch, SOURCES.items()):
            print(key, json.dumps(receipt, ensure_ascii=False), flush=True)
