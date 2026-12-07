"""Render captured HTML text/anchors for bounded manual inspection."""
import gzip
from html.parser import HTMLParser
from pathlib import Path
import sys

class Visible(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.parts = []
        self.links = []
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'svg'):
            self.skip += 1
        if tag == 'a':
            self.links.append(dict(attrs).get('href', ''))
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'svg') and self.skip:
            self.skip -= 1
    def handle_data(self, data):
        if not self.skip and data.strip():
            self.parts.append(data.strip())

for name in sys.argv[1:]:
    raw_bytes = gzip.decompress((Path(__file__).parent / f'RAW_{name}.gz').read_bytes())
    if raw_bytes.startswith(b'\x1f\x8b'):
        raw_bytes = gzip.decompress(raw_bytes)
    raw = raw_bytes.decode(errors='replace')
    parser = Visible()
    parser.feed(raw)
    print(f'\nSOURCE {name}\n' + '\n'.join(parser.parts))
    print('LINKS\n' + '\n'.join(dict.fromkeys(parser.links)))
