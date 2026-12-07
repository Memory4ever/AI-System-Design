import argparse
import json
from html.parser import HTMLParser
from pathlib import Path


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.ignore = 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.ignore += 1
        if tag in ('p', 'div', 'section', 'h1', 'h2', 'h3', 'h4', 'li', 'tr', 'br'):
            self.parts.append('\n')

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.ignore = max(0, self.ignore - 1)
        if tag in ('p', 'div', 'section', 'h1', 'h2', 'h3', 'h4', 'li', 'tr'):
            self.parts.append('\n')

    def handle_data(self, data):
        if not self.ignore:
            self.parts.append(data)

    def text(self):
        return '\n'.join(' '.join(line.split()) for line in ''.join(self.parts).splitlines() if line.strip())


class Compact(Text):
    def __init__(self):
        super().__init__()
        self.math = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'math' and a.get('alttext'):
            self.parts.append(' ' + a['alttext'] + ' ')
            self.math += 1
            return
        if not self.math:
            super().handle_starttag(tag, attrs)
            if tag == 'td':
                self.parts.append(' | ')

    def handle_endtag(self, tag):
        if tag == 'math' and self.math:
            self.math -= 1
            return
        if not self.math:
            super().handle_endtag(tag)

    def handle_data(self, data):
        if not self.math:
            super().handle_data(' '.join(data.split()) + ' ' if data.strip() else ' ')


class Titles(HTMLParser):
    def __init__(self):
        super().__init__()
        self.current = ''
        self.capture = False
        self.parts = []
        self.rows = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'a' and a.get('href', '').startswith('/abs/'):
            self.current = a['href'].split('/abs/')[-1]
        if tag == 'div' and 'list-title' in a.get('class', ''):
            self.capture = True
            self.parts = []
        if tag == 'a' and 'row-card__heading' in a.get('class', ''):
            self.current = a['href']
            self.capture = True
            self.parts = []

    def handle_endtag(self, tag):
        if self.capture and tag in ('div', 'a'):
            title = ' '.join(' '.join(self.parts).split()).removeprefix('Title:').strip()
            self.rows.append((self.current, title))
            self.capture = False

    def handle_data(self, data):
        if self.capture:
            self.parts.append(data)


root = Path(__file__).parent
parser = argparse.ArgumentParser()
parser.add_argument('mode', choices=['text', 'compact', 'abstracts', 'v1', 'titles'])
parser.add_argument('target', nargs='?', default='0')
parser.add_argument('end', nargs='?', default='15')
args = parser.parse_args()
if args.mode == 'titles':
    for path in sorted(root.glob(args.target)):
        p = Titles()
        p.feed(path.read_text())
        print('\nFILE', path.name, 'ROWS', len(p.rows))
        for row in p.rows:
            print(*row, sep=' | ')
elif args.mode == 'v1':
    paths = sorted(root.glob('repair-abs-*-v1.raw'))
    for path in paths[int(args.target):int(args.end)]:
        p = Text()
        p.feed(path.read_text())
        lines = p.text().splitlines()
        start = next((i for i, s in enumerate(lines) if s.startswith('Title:')), 0)
        end = next((i for i, s in enumerate(lines[start:], start) if s == 'Submission history'), len(lines))
        print('\nFILE', path.name)
        print('\n'.join(lines[start:end]))
elif args.mode in ('text', 'compact'):
    p = Compact() if args.mode == 'compact' else Text()
    p.feed((root / args.target).read_text())
    print(p.text())
else:
    records = {}
    for path in sorted(root.glob('repair-dc-*-registered-p*.raw')):
        for d in json.loads(path.read_text()).get('data', []):
            records[d['id']] = d
    rows = sorted(records.values(), key=lambda d: d['id'])
    for i in range(int(args.target), min(int(args.end), len(rows))):
        d = rows[i]
        a = d['attributes']
        print(f"\n[{i}] {d['id']} v{a.get('version')} {a['titles'][0]['title']}")
        print('SUBMITTED', '; '.join(x['date'] + ' ' + x.get('dateInformation', '') for x in a.get('dates', []) if x['dateType'] == 'Submitted'))
        print('REGISTERED', a.get('registered'), 'STATE', a.get('state'), 'CLIENT', d['relationships']['client']['data']['id'])
        for x in a.get('descriptions', []):
            print(x['descriptionType'], x['description'])
