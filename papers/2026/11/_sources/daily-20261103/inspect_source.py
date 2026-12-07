import html.parser
import pathlib
import sys

class Text(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.hidden = 0
        self.parts = []
        self.links = []
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.hidden += 1
        if tag == 'a':
            self.links += [dict(attrs).get('href','')]
    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.hidden = max(0, self.hidden - 1)
    def handle_data(self, data):
        if not self.hidden and data.strip():
            self.parts.append(data.strip())

for name in sys.argv[1:]:
    path = pathlib.Path(__file__).parent / (name + '.raw')
    parser = Text()
    parser.feed(path.read_text())
    print('\nSOURCE:', name, '\n', ' '.join(parser.parts))
    print('\nLINKS:', '\n'.join(parser.links))
