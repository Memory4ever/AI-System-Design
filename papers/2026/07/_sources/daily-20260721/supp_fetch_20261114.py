"""Read-only HTTP capture; JSON output is persisted by caller using apply_patch."""
import base64
import concurrent.futures
import datetime
import gzip
import json
import sys
import subprocess
import pathlib
import urllib.request
from html.parser import HTMLParser

class Extract(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.links = []
        self.hidden = 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.hidden += 1
        if tag == 'a':
            d = dict(attrs)
            if d.get('href'):
                self.links.append(d['href'])
    def handle_endtag(self, tag):
        if tag in ('script', 'style') and self.hidden:
            self.hidden -= 1
    def handle_data(self, data):
        if not self.hidden and data.strip():
            self.parts.append(data.strip())

def fetch(url):
    result = {'url': url, 'checked_at': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=25) as response:
            raw = response.read()
            result.update(status=response.status, final_url=response.url, headers=dict(response.headers))
        body = raw.decode('utf-8', errors='replace')
        result['body_gzip_base64'] = base64.b64encode(gzip.compress(raw)).decode()
        if body.lstrip().startswith(('{', '[')):
            result['json'] = json.loads(body)
        else:
            parser = Extract()
            parser.feed(body)
            result['text'] = '\n'.join(parser.parts)
            result['links'] = list(dict.fromkeys(parser.links))
    except Exception as error:
        result['error'] = str(error)
    return result

args = sys.argv[1:]
if args and args[0] == '--save':
    prefix = args[1]
    args = args[2:]
else:
    prefix = None
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    results = list(pool.map(fetch, args))
for index, result in enumerate(results):
    if prefix:
        path = pathlib.Path(__file__).parent / (prefix + '_' + str(index) + '.json')
        payload = json.dumps(result, ensure_ascii=False, indent=2)
        patch = '*** Begin Patch\n*** Add File: ' + str(path.resolve()) + '\n' + '\n'.join('+' + line for line in payload.splitlines()) + '\n*** End Patch\n'
        subprocess.run(['apply_patch'], input=patch, text=True, check=True, capture_output=True)
        parsed = result.get('json')
        print(json.dumps({'path': str(path), 'url': result['url'], 'error': result.get('error'), 'status': result.get('status'), 'text_length': len(result.get('text', '')), 'meta': parsed.get('meta') if isinstance(parsed, dict) else None}, ensure_ascii=False))
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
