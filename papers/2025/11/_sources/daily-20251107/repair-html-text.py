"""Derive numbered text blocks for reading saved primary HTML, not evidence adjudication."""
from html.parser import HTMLParser
from pathlib import Path
import sys

class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.parts = []
        self.current = []

    def flush(self):
        text = ' '.join(''.join(self.current).split())
        if text:
            self.parts.append(text)
        self.current = []

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.skip += 1
        if self.skip:
            return
        if tag in ('p', 'h1', 'h2', 'h3', 'h4', 'h5', 'tr', 'li', 'figure'):
            self.flush()
        a = dict(attrs)
        if tag == 'math' and a.get('alttext'):
            self.current.append(' [TEX: ' + a['alttext'] + '] ')

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = max(0, self.skip - 1)
        if not self.skip and tag in ('p', 'h1', 'h2', 'h3', 'h4', 'h5', 'tr', 'li', 'figure'):
            self.flush()

    def handle_data(self, data):
        if not self.skip:
            self.current.append(data)

for name in sys.argv[1:]:
    path = Path(name)
    parser = Text()
    parser.feed(path.read_text())
    parser.flush()
    output = path.with_suffix('.txt')
    output.write_text('\n\n'.join('%04d %s' % (i, text) for i, text in enumerate(parser.parts, 1)))
    print(output, len(parser.parts))
