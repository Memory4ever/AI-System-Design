from html.parser import HTMLParser
from pathlib import Path
import sys

class Cards(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth = 0
        self.capture = False
        self.rows = []
        self.text = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'div' and a.get('class') == 'row-card':
            self.capture = True
            self.depth = 0
            self.text = []
            self.links = []
        if self.capture:
            if tag == 'div':
                self.depth += 1
            if tag == 'a' and a.get('href'):
                self.links.append(a['href'])

    def handle_data(self, text):
        if self.capture and text.strip():
            self.text.append(text.strip())

    def handle_endtag(self, tag):
        if self.capture and tag == 'div':
            self.depth -= 1
            if self.depth == 0:
                self.rows.append((' | '.join(self.text), self.links))
                self.capture = False

for name in ['repair-google-pubs.raw', 'repair-google-pubs-p2.raw', 'repair-google-pubs-p3.raw']:
    parser = Cards()
    parser.feed((Path(__file__).parent / name).read_text())
    print('\nPAGE', name, 'rows', len(parser.rows))
    for text, links in parser.rows:
        if '--compact' in sys.argv:
            head = text.split(' | Preview')[0]
            print(head.split(' | ')[0], ' | ', ' | '.join(head.split(' | ')[-2:]), links[0])
        elif not any(x.startswith('--page=') for x in sys.argv) or '--page=' + name in sys.argv:
            print(text)
            print(links)
