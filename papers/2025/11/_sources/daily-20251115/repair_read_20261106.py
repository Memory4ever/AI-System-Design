"""Read selected primary HTML sections without changing captured originals."""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.skip += 1
        if tag in ('p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'tr', 'figcaption'):
            self.parts.append('\n')

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = max(0, self.skip - 1)

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def lines(path):
    parser = Text()
    parser.feed(path.read_text())
    return [re.sub(r'\s+', ' ', part).strip() for part in ''.join(parser.parts).splitlines() if part.strip()]


root = Path(__file__).parent
mode = sys.argv[1]
for identity in sys.argv[2:]:
    paper, _, version = identity.partition('@')
    version = version or 'v1'
    if not re.fullmatch(r'v\d+', version):
        raise ValueError('Expected an exact arXiv version')
    path = root / (f'REPAIR_AB_{paper}_20261106.html' if mode == 'notice' else f'REPAIR_CORE_{paper}{version}_20261106.html')
    print('\nIDENTITY', identity)
    if not path.exists():
        print('NOT CAPTURED')
        continue
    text = lines(path)
    if mode == 'abstract':
        indices = [i for i, value in enumerate(text) if value.rstrip('.:').lower() == 'abstract']
        if indices:
            index = indices[-1]
            end = next((i for i in range(index+1, min(index+70, len(text)))
                        if re.match(r'^(?:1[ .]|I |Introduction$|Index Terms)', text[i])), index+10)
            print('\n'.join(f'{i}: {v}' for i, v in enumerate(text[index:end], index)))
        else:
            print('\n'.join(f'{i}: {v}' for i, v in enumerate(text[:80])))
    elif mode == 'notice':
        selected = set()
        for index, line in enumerate(text):
            if re.search(r'Comments:|Journal reference:|Submission history|\[v\d+\]|withdraw|corrig|retract|revis', line, re.I):
                selected.update(range(max(0, index-1), min(len(text), index+3)))
        print('\n'.join(f'{i}: {text[i]}' for i in sorted(selected)))
    elif mode.startswith('find:'):
        for index, line in enumerate(text):
            if re.search(mode[5:], line):
                print(index, line)
    elif mode == 'headings':
        for index, line in enumerate(text):
            if re.match(r'^(?:\d+(?:\.\d+)*|[IVX]+(?:-[A-Z])?)\s', line) and len(line) < 180:
                print(index, line)
    else:
        start, end = map(int, mode.split(':'))
        print('\n'.join(f'{i}: {v}' for i, v in enumerate(text[start:end], start)))
