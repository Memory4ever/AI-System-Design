"""Bounded current-window navigation and positive controls; no candidate decisions."""
from fetch_sources import fetch
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlencode

items = [
    ('qwen_homejs', 'https://g.alicdn.com/qwenweb/qwen-ai-fe/0.0.86/js/p_home-index.js'),
    ('qwen_commonjs', 'https://g.alicdn.com/qwenweb/qwen-ai-fe/0.0.86/js/6043.js'),
    ('deepseek_news', 'https://www.deepseek.com/news/'),
    ('ernie_pubs', 'https://ernie.baidu.com/blog/zh/publication/'),
    ('mimo_blogjs', 'https://cdn.cnbj1.fds.api.mi-img.com/aife/mimo-blog-fe/doc_build/static/js/index.9b3a41f5.js'),
    ('openai_rss', 'https://openai.com/news/rss.xml'),
    ('seed_foundation', 'https://seed.bytedance.com/en/blog_list/foundation'),
    ('seed_visual', 'https://seed.bytedance.com/en/blog_list/visual'),
    ('seed_audio', 'https://seed.bytedance.com/en/blog_list/audio'),
    ('seed_aiinfra', 'https://seed.bytedance.com/en/blog_list/ai-infra'),
    ('seed_frontier', 'https://seed.bytedance.com/en/blog_list/frontier-research'),
]
for cat in ['cs.CL', 'cs.LG', 'cs.DC', 'cs.AI', 'cs.CV', 'cs.RO', 'cs.AR', 'cs.PL', 'cs.OS', 'cs.PF', 'cs.IR', 'cs.MA']:
    items.append(('arxiv_recent_' + cat.replace('.', '_'), 'https://arxiv.org/list/' + cat + '/pastweek?show=2000'))
    items.append(('arxiv_nov_' + cat.replace('.', '_'), 'https://arxiv.org/list/' + cat + '/2026-11?show=2000'))

topics = {
    'model': '(titles.title:("language model" OR transformer OR "mixture of experts" OR attention))',
    'training': '(titles.title:("pretraining" OR "post-training" OR "reinforcement learning" OR distillation OR "fine-tuning"))',
    'inference': '(titles.title:(inference OR serving OR decoding OR "KV cache"))',
    'agent': '(titles.title:(agent OR "tool calling" OR memory OR "retrieval augmented"))',
    'multimodal': '(titles.title:(multimodal OR "vision language" OR "world model" OR "vision-language-action" OR diffusion))',
    'system': '(titles.title:(GPU OR kernel OR compiler OR distributed OR accelerator OR scheduling))',
    'evaluation': '(titles.title:(evaluation OR benchmark OR safety OR alignment OR reliability))',
}
for key, query in topics.items():
    params = {'client-id': 'arxiv.content', 'query': 'registered:[2026-10-31T16:00:00Z TO 2026-11-01T15:59:59Z] AND ' + query, 'page[size]': 100}
    items.append(('dc_topic_' + key, 'https://api.datacite.org/dois?' + urlencode(params)))
for key, query in {
    'control_registered': 'registered:[2026-11-02T00:00:00Z TO 2026-11-02T23:59:59Z]',
    'control_title_plural': 'titles.title:"language model"',
    'control_title_singular': 'title:"language model"',
    'window_created': 'created:[2026-10-31T16:00:00Z TO 2026-11-01T15:59:59Z]',
}.items():
    items.append(('dc_' + key, 'https://api.datacite.org/dois?' + urlencode({'client-id': 'arxiv.content', 'query': query, 'page[size]': 100})))

with ThreadPoolExecutor(max_workers=8) as executor:
    for key, receipt in executor.map(fetch, items):
        print(key, receipt, flush=True)
