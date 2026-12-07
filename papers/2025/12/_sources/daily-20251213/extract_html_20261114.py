"""Mechanical text extraction retaining headings, paragraphs and table rows."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out = []
        self.hidden = 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.hidden += 1
        if tag in ('p', 'h1', 'h2', 'h3', 'h4', 'tr', 'li', 'blockquote', 'div', 'section'):
            self.out.append('\n')
        if tag in ('td', 'th'):
            self.out.append(' | ')
    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.hidden -= 1
        if tag in ('p', 'h1', 'h2', 'h3', 'h4', 'tr', 'li', 'blockquote', 'div', 'section'):
            self.out.append('\n')
    def handle_data(self, data):
        if not self.hidden:
            self.out.append(data)

for name in sys.argv[1:]:
    path = Path(name)
    parser = Text()
    parser.feed(path.read_text())
    lines = [re.sub(r'\s+', ' ', line).strip() for line in ''.join(parser.out).splitlines()]
    path.with_suffix('.txt').write_text('\n'.join(line for line in lines if line) + '\n')
    print(path.name, '->', path.with_suffix('.txt').name)
