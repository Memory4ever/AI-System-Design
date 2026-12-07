"""Mechanical day-scoped metadata recovery; decisions stay in REPAIR_20261104.md."""
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
import re
from repair_fetch import fetch

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[4] / 'scripts'))
from arxiv_publication_date import publication_date_envelope

NS = {'a': 'http://www.w3.org/2005/Atom'}


class ArticleText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lines = []
        self.buffer = []
        self.math_depth = 0
        self.skip = 0

    def flush(self):
        line = ' '.join(''.join(self.buffer).split())
        if line:
            self.lines.append(line)
        self.buffer = []

    def handle_starttag(self, tag, attributes):
        data = dict(attributes)
        if tag in ('script', 'style'):
            self.skip += 1
        if tag == 'math':
            self.buffer.append(' ' + data.get('alttext', '') + ' ')
            self.math_depth += 1
        if tag in ('p', 'h1', 'h2', 'h3', 'h4', 'h5', 'tr', 'figcaption', 'li'):
            self.flush()
        if tag in ('td', 'th'):
            self.buffer.append(' | ')

    def handle_endtag(self, tag):
        if tag == 'math':
            self.math_depth -= 1
        if tag in ('script', 'style'):
            self.skip -= 1
        if tag in ('p', 'h1', 'h2', 'h3', 'h4', 'h5', 'tr', 'figcaption', 'li'):
            self.flush()

    def handle_data(self, data):
        if not self.math_depth and not self.skip:
            self.buffer.append(data)


def textify(name, raw):
    parser = ArticleText()
    parser.feed(raw.decode('utf-8', errors='replace'))
    parser.flush()
    (ROOT / (name + '.txt')).write_text('\n'.join(parser.lines) + '\n')


def records(name):
    return json.loads((ROOT / (name + '.raw')).read_text())['data']


if sys.argv[1] == 'extra':
    window = '[2025-10-29T16:00:00Z TO 2025-10-30T15:59:59Z]'
    terms = '(latent OR autoregressive OR compression OR distillation OR prefill OR speculative OR GPU OR CUDA OR accelerator OR accelerators OR compiler OR compilers OR distributed OR checkpoint OR adapter OR adapters OR LoRA OR \"mixture of experts\" OR \"mixture-of-experts\" OR optimization OR optimiser OR optimizer OR routing OR recurrent OR recurrence OR SSM OR VLA OR federated)'
    for field in ('registered', 'created'):
        fetch('REPAIR_DC_EXTRA_' + field.upper(), 'https://api.datacite.org/dois',
              {'client-id': 'arxiv.content', 'query': field + ':' + window + ' AND titles.title:' + terms,
               'page[size]': 1000})
    for suffix, title in [('SINGULAR', '"language model"'), ('PLURAL', '"language models"'),
                          ('AGENT', 'agent'), ('AGENTS', 'agents')]:
        fetch('REPAIR_CONTROL_' + suffix, 'https://api.datacite.org/dois',
              {'client-id': 'arxiv.content', 'query': 'registered:' + window + ' AND titles.title:' + title,
               'page[size]': 1000})
elif sys.argv[1] == 'old':
    tree = ET.parse(ROOT / 'arxiv-v1-abstracts.raw')
    ids = [e.findtext('a:id', namespaces=NS).rsplit('/', 1)[-1][:-2]
           for e in tree.findall('a:entry', NS)]
    ids += ['2510.26104', '2510.26037', '2510.26038', '2510.26241', '2510.26745',
            '2510.26847', '2510.26935']
    for start in range(0, len(ids), 30):
        fetch('REPAIR_OLD_DOI_' + str(start), 'https://api.datacite.org/dois',
              {'query': 'doi:(' + ' OR '.join('10.48550/arxiv.' + i for i in ids[start:start+30]) + ')',
               'page[size]': 1000})
elif sys.argv[1] == 'dates':
    for path in sorted(ROOT.glob('REPAIR_*DOI*.raw')):
        for resource in json.loads(path.read_text())['data']:
            identity = resource['id'].split('arxiv.')[-1]
            result = publication_date_envelope(resource, identity)
            print(identity, result['bounded_bjt_date'], result['reasons'],
                  result['earliest_announcement_utc'], result['registered_upper_utc'])
elif sys.argv[1] == 'unresolved':
    seen = set()
    for name in ['REPAIR_DC_REGISTERED', 'REPAIR_DC_EXTRA_REGISTERED']:
        for resource in records(name):
            identity = resource['id'].split('arxiv.')[-1]
            if identity in seen:
                continue
            seen.add(identity)
            result = publication_date_envelope(resource, identity)
            if result['bounded_bjt_date'] != '2025-10-30':
                print(identity, resource['attributes']['titles'][0]['title'], result['reasons'],
                      result['earliest_announcement_utc'], result['registered_upper_utc'])
elif sys.argv[1] == 'abstracts':
    ids = sys.argv[2].split(',')
    for start in range(0, len(ids), 40):
        fetch(sys.argv[3] + '_' + str(start), 'https://export.arxiv.org/api/query',
              {'id_list': ','.join(i + 'v1' for i in ids[start:start+40]), 'max_results': 40})
elif sys.argv[1] == 'body':
    identities = re.findall(r'^\| (2510\.\d+)v1 \|', (ROOT / 'REPAIR_20261104.md').read_text(), re.M)
    start, end = int(sys.argv[2]), int(sys.argv[3])
    for identity in identities[start:end]:
        for prefix, url in [('CURRENT', 'https://arxiv.org/abs/' + identity),
                            ('BODY', 'https://arxiv.org/html/' + identity + 'v1')]:
            name = 'REPAIR_' + prefix + '_' + identity
            raw = fetch(name, url)
            if raw:
                textify(name, raw)
elif sys.argv[1] == 'text':
    for name in sys.argv[2:]:
        textify(name, (ROOT / (name + '.raw')).read_bytes())
