"""Read a downloaded HTML response as text or links without changing originals."""
from html.parser import HTMLParser
from pathlib import Path
import sys
import gzip

class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hidden = 0
        self.parts = []
        self.links = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ('script', 'style'):
            self.hidden += 1
        if tag in ('p', 'div', 'article', 'h1', 'h2', 'h3', 'li', 'time', 'tr'):
            self.parts.append('\n')
        if tag == 'a' and attrs.get('href'):
            self.links.append(attrs['href'])
    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.hidden = max(0, self.hidden - 1)
    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)

for name in sys.argv[1:]:
    parser = Text()
    raw = (Path(__file__).parent / name).read_bytes()
    if raw.startswith(b'\x1f\x8b'):
        raw = gzip.decompress(raw)
    parser.feed(raw.decode(errors='replace'))
    print('\nSOURCE:', name)
    print('\n'.join(line.strip() for line in ''.join(parser.parts).splitlines() if line.strip()))
    print('LINKS:', '\n'.join(dict.fromkeys(parser.links)))
