"""Bounded recovery of this day's raw metadata, never manuscript acceptance."""
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urlencode
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / 'scripts'))
from arxiv_publication_date import publication_date_envelope

OUT = Path(__file__).resolve().parent

def fetch(name, url, extra=()):
    path = OUT / (name + '.raw')
    if path.exists():
        print(name, 'exists; not overwriting', flush=True)
        return path
    args = ['curl', '-L', '--connect-timeout', '8', '--max-time', '45', '-sS',
            '-o', str(path), '-w', '%{http_code}|%{size_download}|%{url_effective}', *extra, url]
    p = subprocess.run(args, capture_output=True, text=True)
    request = dict(url=url, args=args, checked=datetime.now().astimezone().isoformat(),
                   exit=p.returncode, stdout=p.stdout, stderr=p.stderr)
    (OUT / (name + '.request.json')).write_text(json.dumps(request, indent=2) + '\n')
    print(name, p.returncode, p.stdout, flush=True)
    return path

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'old':
        ids = set()
        for path in OUT.glob('arxiv-exact-v1-*.xml'):
            tree = ET.parse(path)
            for entry in tree.findall('{http://www.w3.org/2005/Atom}entry'):
                ids.add(entry.findtext('{http://www.w3.org/2005/Atom}id').rsplit('/', 1)[-1].split('v')[0])
        ids.update('2511.00315 2511.00489 2511.00576 2511.00606 2511.00819 2511.00050 2511.00056 2511.00086 2511.00101 2511.05730 2511.06051'.split())
        q = ' OR '.join('doi:10.48550/arxiv.' + i for i in sorted(ids))
        path = fetch('R1105_old_dates', 'https://api.datacite.org/dois?' + urlencode({'client-id': 'arxiv.content', 'query': '(' + q + ')', 'page[size]': 1000}))
        raw = json.loads(path.read_text())
        results = [publication_date_envelope(item, item['id'].rsplit('.', 2)[-2] + '.' + item['id'].rsplit('.', 1)[-1]) for item in raw['data']]
        (OUT / 'R1105_old_bounds.json').write_text(json.dumps(dict(expected=sorted(ids), total=raw['meta']['total'], results=results), indent=2) + '\n')
        print('bounds', len(results), {d: sum(x['bounded_bjt_date'] == d for x in results) for d in set(x['bounded_bjt_date'] for x in results)}, flush=True)
    elif mode == 'sources':
        fetch('R1105_google_p1', 'https://research.google/pubs/?category=2025&search=language%20model')
        fetch('R1105_hunyuan_zh', 'https://api.hunyuan.tencent.com/api/blog/publicList', ['-H', 'Content-Type: application/json', '-H', 'accept-language: zh', '--data', '{"pageNum":1,"pageSize":100,"renderType":0}'])
        fetch('R1105_rules2025', 'https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md')
    elif mode in ('discovery', 'discovery8'):
        terms = ['"language model"', '"language models"', 'LLM', 'LLMs', '"foundation model"', '"foundation models"', 'transformer', 'transformers', '"mixture of experts"', '"mixture-of-experts"', '"world model"', '"world models"', '"vision language"', '"vision-language"', '"video generation"', '"diffusion model"', '"diffusion models"', '"vision-language-action"', '"GPU kernel"', '"GPU kernels"', '"distributed training"', '"model serving"', '"test-time"', '"retrieval augmented"', '"retrieval-augmented"', '"multi-agent"']
        dates = '2025-11-10T16:00:00Z TO 2025-11-10T23:59:59Z' if mode == 'discovery8' else '2025-11-11T00:00:00Z TO 2025-11-11T15:59:59Z'
        q = 'registered:[' + dates + '] AND (' + ' OR '.join(terms) + ')'
        fetch('R1105_discovery8_p1' if mode == 'discovery8' else 'R1105_discovery_p1', 'https://api.datacite.org/dois?' + urlencode({'client-id':'arxiv.content', 'query':q, 'page[size]':1000, 'page[number]':1}))
    elif mode == 'moss':
        fetch('R1105_moss_v1', 'https://arxiv.org/html/2511.05811v1')
        fetch('R1105_moss_current', 'https://arxiv.org/abs/2511.05811')
    elif mode == 'googlejs':
        fetch('R1105_google_js', 'https://research.google/gr/static/js/googleresearch.js?id=2c4aafebc784bd73ac97d684da739c10')
    elif mode == 'googlepages':
        for page in (2, 3):
            fetch('R1105_google_p' + str(page), 'https://research.google/pubs/?category=2025&search=language%20model&page=' + str(page))
    elif mode == 'controls':
        for index, term in enumerate(['"language model"', '"language models"', 'LLM', 'LLMs', 'transformer', 'transformers', '"foundation model"', '"foundation models"']):
            fetch('R1105_control_' + str(index), 'https://api.datacite.org/dois?' + urlencode({'client-id':'arxiv.content', 'query':'registered:[2025-11-11T00:00:00Z TO 2025-11-11T15:59:59Z] AND ' + term, 'page[size]':2}))
    elif mode == 'exact':
        name, ids = sys.argv[2:4]
        fetch(name, 'https://export.arxiv.org/api/query?' + urlencode({'id_list':ids, 'max_results':200}))
    elif mode == 'html':
        for identity in sys.argv[2].split(','):
            fetch('R1105_core_' + identity, 'https://arxiv.org/html/' + identity)
    elif mode == 'oldcores':
        bounds = json.loads((OUT / 'R1105_old_bounds.json').read_text())
        days = {item['arxiv_id']:item['bounded_bjt_date'] for item in bounds['results']}
        ids = set()
        for filename in ('ORDINARY_SCREENING.md', 'SECOND_CALIBRATION.md'):
            for line in (OUT / filename).read_text().splitlines():
                match = re.match(r'\| (2511\.\d+)', line)
                if match and ('潜在' in line or filename == 'SECOND_CALIBRATION.md') and days.get(match[1]) == '2025-11-11':
                    ids.add(match[1])
        reused = set('2511.06010 2511.06247 2511.05797 2511.05804 2511.06852 2511.06125 2511.06668 2511.05682 2511.07112 2511.06073'.split())
        for identity in sorted(ids - reused):
            fetch('R1105_core_' + identity + 'v1', 'https://arxiv.org/html/' + identity + 'v1')
    elif mode == 'discoverybounds':
        raw = json.loads((OUT / 'R1105_discovery_p1.raw').read_text())
        results = [publication_date_envelope(item, item['id'].split('arxiv.')[-1]) for item in raw['data']]
        (OUT / 'R1105_discovery_bounds.json').write_text(json.dumps(results, indent=2) + '\n')
        print({day:sum(item['bounded_bjt_date'] == day for item in results) for day in set(item['bounded_bjt_date'] for item in results)})
