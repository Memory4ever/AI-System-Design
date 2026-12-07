"""Print readable HTML blocks with source anchors; raw HTML stays authoritative."""
from html.parser import HTMLParser
from pathlib import Path
import sys

class Blocks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hidden = 0
        self.parts = []
        self.anchor = ''

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'math' and not self.hidden:
            self.parts.append(' [' + attrs.get('alttext', 'math without alttext') + '] ')
        if tag in ('script', 'style', 'math', 'svg'):
            self.hidden += 1
        if not self.hidden and tag in ('p', 'h1', 'h2', 'h3', 'h4', 'table', 'figcaption'):
            self.flush()
            self.anchor = attrs.get('id', '')

    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'math', 'svg'):
            self.hidden -= 1
        if not self.hidden and tag in ('p', 'h1', 'h2', 'h3', 'h4', 'table', 'figcaption'):
            self.flush()

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)

    def flush(self):
        text = ' '.join(' '.join(self.parts).split())
        if text:
            print(self.anchor + ': ' + text)
        self.parts = []

if __name__ == '__main__':
    parser = Blocks()
    parser.feed(Path(sys.argv[1]).read_text())
    parser.flush()
