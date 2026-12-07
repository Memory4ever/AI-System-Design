"""Read-only navigation over the saved official Atom response; not a work queue."""
import gzip
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as E

arguments = sys.argv[1:]
source = 'ARXIV_QUERY_20261114'
if arguments[0] == '--source':
    source = arguments[1]
    arguments = arguments[2:]
root = E.fromstring(gzip.open(Path(__file__).parent / (source + '.raw.gz')).read())
ns = {'a': 'http://www.w3.org/2005/Atom'}
items = []
for entry in root.findall('a:entry', ns):
    def field(name):
        return ' '.join((entry.findtext('a:' + name, namespaces=ns) or '').split())
    if source.startswith('EXTRA') or '2026-07-22T18:00:00Z' < field('published') <= '2026-07-23T18:00:00Z':
        items.append((field('id').split('/')[-1], field('title'), field('summary'), field('published')))
items.sort()
if arguments[0] == 'titles':
    start, end = map(int, arguments[1:])
    for index, item in enumerate(items[start:end], start):
        print(index, item[0], item[1])
else:
    for item in items:
        if re.sub('v[0-9]+$', '', item[0]) in arguments:
            print('\nIDENTITY:', item[0], '\nTITLE:', item[1], '\nABSTRACT:', item[2], '\nSUBMITTED:', item[3])
