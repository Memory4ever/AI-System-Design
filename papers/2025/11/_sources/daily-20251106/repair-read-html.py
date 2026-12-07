import sys
from html.parser import HTMLParser
from pathlib import Path


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.parts = []
        self.heading = None
        self.headings = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'a' and 'row-card__heading' in attrs.get('class', ''):
            self.heading = [attrs.get('href'), []]
        if tag in ('script', 'style'):
            self.skip += 1
        if tag in ('p', 'h1', 'h2', 'h3', 'h4', 'tr', 'li'):
            self.parts.append('\n')

    def handle_endtag(self, tag):
        if tag == 'a' and self.heading is not None:
            self.headings.append((self.heading[0], ' '.join(''.join(self.heading[1]).split())))
            self.heading = None
        if tag in ('script', 'style'):
            self.skip -= 1

    def handle_data(self, data):
        if self.heading is not None:
            self.heading[1].append(data)
        if not self.skip:
            self.parts.append(data)


parser = Text()
parser.feed(Path(sys.argv[1]).read_text())
if '--titles' in sys.argv:
    for href, title in parser.headings:
        print(title, href)
    sys.exit()
text = '\n'.join(' '.join(line.split()) for line in ''.join(parser.parts).splitlines() if line.strip())
if '--notice' in sys.argv:
    print(text.split('Abstract:', 1)[0])
    ends = [text.find(marker) for marker in ('\nComments:', '\nSubjects:') if marker in text]
    if ends:
        print(text[min(ends):].split('Full-text links:', 1)[0])
    for line in text.splitlines():
        if any(word in line.lower() for word in ('withdraw', 'retract', 'erratum', 'correction')):
            print('NOTICE TEXT:', line)
    sys.exit()
start = int(sys.argv[2]) if len(sys.argv) > 2 else 0
size = int(sys.argv[3]) if len(sys.argv) > 3 else len(text)
print('TOTAL CHARACTERS', len(text), 'RANGE', start, start + size)
print(text[start:start + size])
