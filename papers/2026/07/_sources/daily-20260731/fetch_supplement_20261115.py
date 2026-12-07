"""Bounded original-source retrieval; raw gzip downloads are not screening decisions."""
import concurrent.futures, gzip, hashlib, json, sys, urllib.request, urllib.error
from pathlib import Path
from html.parser import HTMLParser

class TextParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'svg'):
            self.skip += 1
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'svg'):
            self.skip = max(0, self.skip - 1)
    def handle_data(self, data):
        if not self.skip and data.strip():
            self.parts.append(data.strip())

DEST = Path(__file__).parent

def fetch(item):
    key, url = item
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 AI-System-Design research'})
        with urllib.request.urlopen(request, timeout=45) as response:
            raw = response.read()
            status, final = response.status, response.url
        raw_path = DEST / ('RAW_' + key + '_20261115.gz')
        raw_path.write_bytes(gzip.compress(raw, mtime=0))
        parser = TextParser()
        decoded = gzip.decompress(raw) if raw.startswith(b'\x1f\x8b') else raw
        parser.feed(decoded.decode('utf-8', 'replace'))
        lines = parser.parts
        return {'key': key, 'requested': url, 'final': final, 'status': status, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(), 'line_count': len(lines)}
    except Exception as error:
        return {'key': key, 'requested': url, 'error': str(error)}

if __name__ == '__main__':
    inputs = json.loads(sys.argv[1])
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for result in pool.map(fetch, inputs):
            print(json.dumps(result, ensure_ascii=False))
