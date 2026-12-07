"""Fetch named, bounded identity/date leads; these are not a Methods queue."""
from fetch_sources import fetch
from concurrent.futures import ThreadPoolExecutor

items = [
    ('qwen_930_js', 'https://g.alicdn.com/qwenweb/qwen-ai-fe/0.0.86/js/930.js'),
    ('qwen_b3_js', 'https://g.alicdn.com/qwenweb/qwen-ai-fe/0.0.86/js/b3cb5cc6.js'),
    ('qwen_9e_js', 'https://g.alicdn.com/qwenweb/qwen-ai-fe/0.0.86/js/9e22d361.js'),
    ('qwen_5f_js', 'https://g.alicdn.com/qwenweb/qwen-ai-fe/0.0.86/js/5fb222f6.js'),
    ('google_blog', 'https://research.google/blog/'),
    ('gdm_pubs', 'https://deepmind.google/research/publications/'),
    ('kimi_changelog', 'https://platform.kimi.com/blog/posts/changelog'),
    ('meta_research_rss', 'https://ai.meta.com/blog/rss/'),
    ('mimo_inference', 'https://mimo.xiaomi.com/blog/mimo-v2-5-inference'),
    ('mimo_longhorizon', 'https://mimo.xiaomi.com/blog/mimo-code-long-horizon'),
]
for identity in ['2611.00015', '2611.00244', '2611.00333', '2611.00350', '2611.00403', '2611.00421']:
    items.extend([
        ('abs_' + identity, 'https://arxiv.org/abs/' + identity),
        ('doi_' + identity, 'https://api.datacite.org/dois/10.48550/arxiv.' + identity),
    ])
with ThreadPoolExecutor(max_workers=8) as executor:
    for key, receipt in executor.map(fetch, items):
        print(key, receipt, flush=True)
