"""Save exact HTTP source responses and readable excerpts for Jul25 only."""
import concurrent.futures
import datetime
import gzip
import json
from pathlib import Path
import sys
import subprocess
import urllib.request
from html.parser import HTMLParser

class Readable(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts, self.links, self.hidden = [], [], 0
        self.anchor = None
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ('script', 'style'):
            self.hidden += 1
        if tag == 'a':
            self.anchor = {'text': '', 'href': attrs.get('href')}
    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.hidden = max(0, self.hidden - 1)
        if tag == 'a' and self.anchor:
            self.links.append(self.anchor)
            self.anchor = None
    def handle_data(self, data):
        if not self.hidden and data.strip():
            self.parts.append(data.strip())
            if self.anchor:
                self.anchor['text'] += data.strip() + ' '

BASE = Path(__file__).parent

def fetch(spec):
    key, url = spec.split('=', 1)
    result = {'url': url, 'checked_at': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        request_headers = {'User-Agent': 'Mozilla/5.0 (research archive)'}
        if key.startswith('SEED_APIUS_'):
            request_headers['x-tt-locale'] = 'US'
        result['request_headers'] = request_headers
        req = urllib.request.Request(url, headers=request_headers)
        with urllib.request.urlopen(req, timeout=35) as response:
            raw = response.read()
            result.update(status=response.status, final_url=response.url, headers=dict(response.headers))
        with gzip.open(BASE / (key + '.raw.gz'), 'wb') as out:
            out.write(raw)
        if raw.startswith(b'\x1f\x8b'):
            result['http_encoded_bytes'] = len(raw)
            raw = gzip.decompress(raw)
        parser = Readable()
        if raw.startswith(b'%PDF'):
            (BASE / (key + '.pdf')).write_bytes(raw)
            helper = 'from pathlib import Path; from pypdf import PdfReader; import sys; r=PdfReader(sys.argv[1]); Path(sys.argv[2]).write_text("\\n\\n".join("PAGE "+str(i+1)+"\\n"+(page.extract_text(extraction_mode="layout") or "") for i,page in enumerate(r.pages)))'
            subprocess.run(['/Users/apple/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3', '-c', helper, str(BASE / (key + '.pdf')), str(BASE / (key + '.txt'))],check=True)
            rendered = (BASE / (key + '.txt')).read_text()
        else:
            parser.feed(raw.decode('utf-8', errors='replace'))
            rendered = '\n'.join(parser.parts)
            (BASE / (key + '.txt')).write_text(rendered, encoding='utf-8')
        links = parser.links
        result.update(bytes=len(raw), text_chars=len(rendered), links=links)
    except urllib.error.HTTPError as error:
        result.update(status=error.code, error=repr(error), final_url=error.url)
        raw = error.read()
        with gzip.open(BASE / (key + '.raw.gz'), 'wb') as out:
            out.write(raw)
        parser = Readable()
        parser.feed(raw.decode('utf-8', errors='replace'))
        rendered = '\n'.join(parser.parts)
        (BASE / (key + '.txt')).write_text(rendered, encoding='utf-8')
        result.update(bytes=len(raw), text_chars=len(rendered))
    except Exception as error:
        result['error'] = repr(error)
    (BASE / (key + '.json')).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    return {k: v for k, v in result.items() if k not in ('links', 'headers')} | {'key': key}

if __name__ == '__main__':
    arguments = sys.argv[1:]
    if arguments and arguments[0] == '--papers':
        arguments = [spec for identity in arguments[1:] for spec in (
            f'V1_{identity}_20261114=https://arxiv.org/html/{identity}v1',
            f'ABS_{identity}_20261114=https://arxiv.org/abs/{identity}',
            f'DATE_{identity}_20261114=https://api.datacite.org/dois/10.48550/arxiv.{identity}',
        )]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        for result in pool.map(fetch, arguments):
            print(json.dumps(result, ensure_ascii=False))
