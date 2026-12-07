"""Read saved originals without optional packages; no evidence inference."""
from html.parser import HTMLParser
from pathlib import Path
import json
import sys

BASE = Path(__file__).resolve().parent

class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hidden = 0
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag == 'math' and not self.hidden:
            self.parts.append(dict(attrs).get('alttext', '[math without alttext]'))
        if tag in ('script', 'style', 'math'):
            self.hidden += 1
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'math') and self.hidden:
            self.hidden -= 1
    def handle_data(self, data):
        if not self.hidden and data.strip():
            self.parts.append(data.strip())

if __name__ == '__main__':
    try:
        for name in sys.argv[1:]:
            parser = Text()
            parser.feed((BASE / (name + '.raw')).read_text())
            print('\nSOURCE', name, '\n', '\n'.join(parser.parts))
    except BrokenPipeError:
        pass
