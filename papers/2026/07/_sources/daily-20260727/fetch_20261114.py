"""Bounded native-source acquisition for the Jul 26 omission window."""
import concurrent.futures, datetime, gzip, hashlib, json, pathlib, sys, urllib.request
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent

class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.out = []; self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'): self.skip += 1
        if tag in ('p', 'li', 'article', 'h1', 'h2', 'h3', 'time', 'br'): self.out.append('\n')
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip = max(0, self.skip - 1)
    def handle_data(self, data):
        if not self.skip and data.strip(): self.out.append(data.strip() + ' ')

def fetch(pair):
    key, url = pair
    record = {'url': url, 'checked_at': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (research source check)'})
        with urllib.request.urlopen(request, timeout=35) as response:
            raw = response.read(); record.update(status=response.status, final_url=response.url, content_type=response.headers.get('Content-Type'))
        record.update(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
        with gzip.open(ROOT / (key + '_20261114.raw.gz'), 'wb') as handle: handle.write(raw)
        payload = gzip.decompress(raw) if raw.startswith(b'\x1f\x8b') else raw
        record['gzip_encoded_response'] = payload is not raw
        source = payload.decode('utf-8', 'replace')
        parser = Text(); parser.feed(source)
        (ROOT / (key + '_20261114.txt')).write_text(''.join(parser.out), encoding='utf-8')
    except Exception as error:
        record['error'] = str(error)
    (ROOT / (key + '_20261114.json')).write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'key': key, **record}, ensure_ascii=False), flush=True)

if __name__ == '__main__':
    items = [argument.split('=', 1) for argument in sys.argv[1:]]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool: list(pool.map(fetch, items))
