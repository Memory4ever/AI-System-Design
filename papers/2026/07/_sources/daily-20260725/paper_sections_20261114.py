"""Lossless paragraph/heading/table index for exact v1 HTML; select by indices."""
import gzip
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

BASE = Path(__file__).parent
class Paragraphs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows, self.active, self.hidden = [], None, 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'annotation'):
            self.hidden += 1
        if tag in ('h1','h2','h3','h4','h5','p','table') and not self.active:
            self.active = {'tag':tag,'id':dict(attrs).get('id'), 'text':''}
        if tag in ('td', 'th') and self.active:
            self.active['text'] += ' | '
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'annotation'):
            self.hidden = max(0,self.hidden-1)
        if self.active and self.active['tag'] == tag:
            self.active['text'] = ' '.join(self.active['text'].split())
            if self.active['text']:
                self.rows.append(self.active)
            self.active = None
    def handle_data(self, data):
        if self.active and not self.hidden:
            self.active['text'] += data + ' '

for identity in sys.argv[1].split(','):
    path = BASE / f'V1_{identity}_20261114.raw.gz'
    parser = Paragraphs()
    parser.feed(gzip.open(path).read().decode(errors='replace'))
    rows = parser.rows
    (BASE / f'SECTIONS_{identity}_20261114.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
    if len(sys.argv) == 2:
        print('\n', identity)
        for i,row in enumerate(rows):
            if row['tag'].startswith('h'):
                print(i,row['text'])
    else:
        indexes = set()
        for interval in sys.argv[2:]:
            bounds = list(map(int,interval.split(':')))
            indexes.update(range(bounds[0],bounds[1]) if len(bounds)==2 else bounds)
        for i,row in enumerate(rows):
            if i in indexes:
                print(identity,i,row['tag'],row['text'])
