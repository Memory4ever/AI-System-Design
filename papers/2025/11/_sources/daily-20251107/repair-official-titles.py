"""Read only a bounded identity slice of saved official title lists."""
from html.parser import HTMLParser
from pathlib import Path
import sys


class Titles(HTMLParser):
    def __init__(self):
        super().__init__()
        self.identity = None
        self.title = None
        self.depth = 0
        self.rows = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'a' and a.get('href', '').startswith('/abs/'):
            self.identity = a['href'].split('/')[-1]
        if tag == 'div' and 'list-title' in a.get('class', '').split():
            self.title = []
            self.depth = 1
        elif self.depth and tag == 'div':
            self.depth += 1

    def handle_endtag(self, tag):
        if tag == 'div' and self.depth:
            self.depth -= 1
            if self.depth == 0:
                title = ' '.join(''.join(self.title).split()).removeprefix('Title:').strip()
                self.rows.append((self.identity, title))
                self.title = None

    def handle_data(self, data):
        if self.title is not None:
            self.title.append(data)


for filename in sys.argv[1:]:
    p = Titles()
    p.feed(Path(filename).read_text())
    selected = [(i, title) for i, title in p.rows if i and '2511.02800' <= i <= '2511.03800']
    print(Path(filename).name, 'bounded-title-slice', len(selected))
    for identity, title in selected:
        print(identity, title)
