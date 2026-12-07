"""Bounded Dec11 discovery and exact pending-identity date recovery."""
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlencode

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / 'scripts'))
from arxiv_publication_date import publication_date_envelope


def fetch(label, url, payload=None, headers=None):
    path = HERE / (label + '.raw')
    if path.exists():
        return path.read_bytes()
    now = datetime.now().astimezone().isoformat()
    command = ['curl', '-L', '--max-time', '75', '-sS',
               '-A', 'Mozilla/5.0', '-w', '\n%{http_code}']
    for key, value in (headers or {}).items():
        command += ['-H', key + ': ' + value]
    if payload is not None:
        command += ['-H', 'Content-Type: application/json', '--data-binary', json.dumps(payload)]
    command.append(url)
    result = subprocess.run(command,
                            capture_output=True)
    body, _, status = result.stdout.rpartition(b'\n')
    path.write_bytes(body)
    meta = dict(url=url, checked_at=now, status=status.decode(),
                exit_code=result.returncode, stderr=result.stderr.decode(),
                bytes=len(body), sha256=hashlib.sha256(body).hexdigest(),
                method='POST' if payload is not None else 'GET', payload=payload, headers=headers)
    (HERE / (label + '.request.json')).write_text(json.dumps(meta, indent=2) + '\n')
    if result.returncode or status != b'200':
        raise RuntimeError(meta)
    return body


def dates():
    text = (HERE / 'SUP_DATE_20261014.md').read_text()
    ids = sorted(set(re.findall(r'\[?(2512\.\d{5})v1', text)) - {'2512.10987'})
    assert len(ids) == 185, len(ids)
    recovered = {}
    for i in range(0, len(ids), 45):
        chunk = ids[i:i+45]
        query = '(' + ' OR '.join('doi:10.48550/arxiv.' + x for x in chunk) + ')'
        url = 'https://api.datacite.org/dois?' + urlencode({'query': query, 'page[size]': '100'})
        label = 'REPAIR_DATE_BATCH_%02d_20261114' % (i // 45 + 1)
        raw = json.loads(fetch(label, url))
        assert raw['meta']['total'] == len(chunk), (len(chunk), raw['meta'])
        assert len(raw['data']) == len(chunk)
        for item in raw['data']:
            identity = item['id'].lower().split('arxiv.')[1]
            assert identity in chunk and identity not in recovered
            result = publication_date_envelope(item, identity)
            result['raw'] = label + '.raw'
            result['title_current'] = item['attributes']['titles']
            result['descriptions_current'] = item['attributes'].get('descriptions', [])
            result['relatedIdentifiers'] = item['attributes'].get('relatedIdentifiers', [])
            recovered[identity] = result
        print(label, len(raw['data']), flush=True)
    out = HERE / 'REPAIR_DATE_RESULTS_20261114.json'
    out.write_text(json.dumps(recovered, ensure_ascii=False, indent=2) + '\n')
    from collections import Counter
    print(Counter((x['status'], x['bounded_bjt_date']) for x in recovered.values()))


def discovery():
    topics = {
        'model': '"language model" OR "language models" OR "foundation model" OR "foundation models" OR transformer OR transformers OR "mixture of experts" OR MoE',
        'system': '"distributed training" OR "distributed inference" OR "LLM inference" OR "KV cache" OR "GPU kernel" OR "GPU kernels" OR "model serving" OR "model compiler" OR accelerator',
        'multimodal': '"multimodal" OR "multi-modal" OR "vision language" OR "vision-language" OR "world model" OR "world models" OR "vision language action" OR VLA OR "diffusion model" OR "diffusion models"',
        'agent': '"language agent" OR "language agents" OR "LLM agent" OR "LLM agents" OR "agentic" OR "retrieval augmented" OR "tool use" OR "tool calling" OR "multi-agent"',
    }
    for label, terms in topics.items():
        query = 'registered:[2025-12-10T16:00:00Z TO 2025-12-11T15:59:59Z] AND (' + terms + ')'
        url = 'https://api.datacite.org/dois?' + urlencode({'client-id': 'arxiv.content', 'query': query, 'page[size]': '1000'})
        raw = json.loads(fetch('REPAIR_DISCOVERY_FIXED_' + label.upper() + '_20261114', url))
        print(label, raw['meta']['total'], len(raw['data']), 'next', raw.get('links', {}).get('next'), flush=True)
        assert len(raw['data']) == raw['meta']['total']


def abstracts(extra=False):
    from html.parser import HTMLParser
    class Text(HTMLParser):
        def __init__(self):
            super().__init__()
            self.parts = []
            self.skip = 0
        def handle_starttag(self, tag, attrs):
            if tag in ('script', 'style'):
                self.skip += 1
        def handle_endtag(self, tag):
            if tag in ('script', 'style'):
                self.skip -= 1
            if tag in ('p', 'div', 'tr', 'h1', 'blockquote', 'li'):
                self.parts.append('\n')
        def handle_data(self, data):
            if not self.skip and data.strip():
                self.parts.append(data.strip() + ' ')
    dates = json.loads((HERE / 'REPAIR_DATE_RESULTS_20261114.json').read_text())
    ids = sorted(k for k,v in dates.items() if v['bounded_bjt_date'] == '2025-12-11' or v['status'] != 'bounded')
    if extra:
        source = (HERE / 'REPAIR_DISCOVERY_SELECTION_20261114.md').read_text().split('## 需完整AB的精确身份')[1]
        rows = re.findall(r'^([0-9 ]+)$', source, re.M)
        ids = ['2512.' + x for row in rows for x in row.split()]
    for identity in ids:
        label = 'REPAIR_ABS_' + identity + 'v1_20261114'
        try:
            body = fetch(label, 'https://arxiv.org/abs/' + identity + 'v1')
            parser = Text()
            parser.feed(body.decode())
            text = re.sub(r'[ \t]+', ' ', ''.join(parser.parts))
            (HERE / (label + '.txt')).write_text(text)
            print(identity, len(body), flush=True)
        except Exception as error:
            print(identity, str(error), flush=True)


def paper(ids):
    from html.parser import HTMLParser
    class Text(HTMLParser):
        def __init__(self):
            super().__init__()
            self.parts = []
            self.skip = 0
        def handle_starttag(self, tag, attrs):
            if tag in ('script', 'style'):
                self.skip += 1
            if tag in ('h1', 'h2', 'h3', 'h4', 'p', 'tr', 'figcaption'):
                self.parts.append('\n')
        def handle_endtag(self, tag):
            if tag in ('script', 'style'):
                self.skip -= 1
            if tag in ('h1', 'h2', 'h3', 'h4', 'p', 'tr', 'figcaption'):
                self.parts.append('\n')
        def handle_data(self, data):
            if not self.skip and data.strip():
                self.parts.append(data.strip() + ' ')
    for identity in ids:
        identity = '2512.' + identity if '.' not in identity else identity
        label = 'REPAIR_PAPER_' + identity + 'v1_20261114'
        try:
            raw = fetch(label, 'https://arxiv.org/html/' + identity + 'v1')
            parser = Text()
            parser.feed(raw.decode())
            text = re.sub(r'\n\s*\n', '\n', ''.join(parser.parts))
            (HERE / (label + '.txt')).write_text(text)
            print(identity, 'HTML', len(raw), flush=True)
        except Exception:
            try:
                raw = fetch(label + '_PDF', 'https://arxiv.org/pdf/' + identity + 'v1')
                import io
                sys.path.insert(0, '/tmp/dec12-repair-deps')
                from pypdf import PdfReader
                reader = PdfReader(io.BytesIO(raw))
                text = '\n'.join('\n## PDF PAGE %d\n%s' % (i+1, p.extract_text()) for i,p in enumerate(reader.pages))
                (HERE / (label + '.txt')).write_text(text)
                print(identity, 'PDF', len(reader.pages), flush=True)
            except Exception as error:
                print(identity, str(error), flush=True)


def new_dates():
    source = (HERE / 'REPAIR_DISCOVERY_SELECTION_20261114.md').read_text().split('## 需完整AB的精确身份')[1]
    ids = {'2512.' + x for row in re.findall(r'^([0-9 ]+)$', source, re.M) for x in row.split()}
    assert len(ids) == 107
    records = {}
    for path in HERE.glob('REPAIR_DISCOVERY_FIXED_*.raw'):
        for item in json.loads(path.read_text())['data']:
            identity = item['id'].lower().split('arxiv.')[1]
            if identity in ids:
                result = publication_date_envelope(item, identity)
                result['raw'] = path.name
                records[identity] = result
    assert set(records) == ids
    (HERE / 'REPAIR_NEW_DATE_RESULTS_20261114.json').write_text(json.dumps(records, indent=2) + '\n')
    from collections import Counter
    print(Counter((x['status'], x['bounded_bjt_date']) for x in records.values()))


def google_titles():
    from html.parser import HTMLParser
    class Headings(HTMLParser):
        def __init__(self):
            super().__init__()
            self.active = None
            self.rows = []
        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            if tag == 'a' and 'row-card__heading' in a.get('class', ''):
                self.active = [a.get('href'), []]
        def handle_data(self, data):
            if self.active:
                self.active[1].append(data)
        def handle_endtag(self, tag):
            if tag == 'a' and self.active:
                self.rows.append({'url': self.active[0], 'title': ' '.join(''.join(self.active[1]).split())})
                self.active = None
    all_rows = []
    for page in [1, 2, 3]:
        label = 'REPAIR_GOOGLE_PUBS_LANG_20261114_P' + str(page)
        parser = Headings()
        parser.feed((HERE / (label + '.raw')).read_text())
        for row in parser.rows:
            row['page'] = page
            all_rows.append(row)
        print(page, len(parser.rows), flush=True)
    (HERE / 'REPAIR_GOOGLE_PUBS_TITLES_20261114.json').write_text(json.dumps(all_rows, indent=2) + '\n')
    for row in all_rows:
        print(row['page'], row['title'], row['url'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['dates', 'discovery', 'rules', 'abs', 'extra', 'paper', 'newdates', 'google'])
    parser.add_argument('ids', nargs='*')
    args = parser.parse_args()
    if args.mode == 'dates':
        dates()
    elif args.mode == 'discovery':
        discovery()
    elif args.mode == 'abs':
        abstracts()
    elif args.mode == 'extra':
        abstracts(extra=True)
    elif args.mode == 'paper':
        paper(args.ids)
    elif args.mode == 'newdates':
        new_dates()
    elif args.mode == 'google':
        google_titles()
    else:
        fetch('REPAIR_RULES_20250106', 'https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md')
        fetch('REPAIR_DATACITE_RULES_20261114', 'https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api')
