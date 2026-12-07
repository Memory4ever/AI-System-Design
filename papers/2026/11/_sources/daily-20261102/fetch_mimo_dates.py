"""Close dates for the current MiMo blog links actually observed in site config."""
from concurrent.futures import ThreadPoolExecutor
from fetch_sources import fetch
from pathlib import Path
import re
import sys

routes = [
    'mimo-v2-5-asr', 'mimo-v2-5-pro', 'mimo-v2-5-tts', 'mimo-v2-5',
    'mimo-v2-flash', 'mimo-v2-omni', 'mimo-v2-pro', 'mimo-v2-tts',
    'mimo-v2-6-material-research', 'mimo-v2-flash-hss', 'mimo-tilert-1000tps',
]
items = [('mimo_date_' + route, 'https://mimo.xiaomi.com/blog/' + route) for route in routes]
items.append(('mimo_v26', 'https://mimo.xiaomi.com/mimo-v2-6/'))
config = (Path(__file__).parent / 'mimo_homeconfig.raw').read_text()
runtime = (Path(__file__).parent / 'mimo_blogjs.raw').read_text()
for route in routes[:9] + ['mimo-v2-6/']:
    path = '/' + route if route.endswith('/') else '/blog/' + route
    match = re.search(r'path:"' + re.escape(path) + r'",(.*?)(?:lang:"en")', config)
    if match:
        chunks = re.findall(r't\.e\("(\d+)"\)', match[1])
        if chunks:
            chunk = chunks[-1]
            digest = re.search(r'(?:\{|,)' + chunk + r':"([a-f0-9]+)"', runtime)
            if digest:
                url = 'https://cdn.cnbj1.fds.api.mi-img.com/aife/mimo-blog-fe/doc_build/static/js/async/' + chunk + '.' + digest[1] + '.js'
                items.append(('mimo_chunk_' + route.replace('/', ''), url))
if '--iframes' in sys.argv:
    items = []
    for source in Path(__file__).parent.glob('mimo_chunk_*.raw'):
        for iframe in re.findall(r'src:"(/[^"]+\.html)"', source.read_text()):
            items.append((source.stem.replace('chunk', 'iframe'), 'https://mimo.xiaomi.com' + iframe))
with ThreadPoolExecutor(max_workers=6) as executor:
    for key, receipt in executor.map(fetch, items):
        print(key, receipt, flush=True)
