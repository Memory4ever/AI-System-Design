"""Read-only helpers for this Daily's saved primary sources (not an admission classifier)."""
from pathlib import Path
import html
import gzip
import re
import sys
import xml.etree.ElementTree as ET

BASE = Path(__file__).parent
NS = {'a': 'http://www.w3.org/2005/Atom'}

def read(path):
    data = path.read_bytes()
    return (gzip.decompress(data) if data[:2] == b'\x1f\x8b' else data).decode()

def text(value):
    value = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', '', value, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', value))).strip()

def navigation():
    found = {}
    for path in BASE.glob('ARXIV_*.html'):
        if path.name in ('ARXIV_CL.html', 'ARXIV_CL_OLD.html', 'ARXIV_MAINTENANCE.html'):
            continue
        source = read(path)
        group = re.search(r'<h3>Fri, 30 Oct 2026.*?</h3>(.*?)(?:<h3>|</dl>)', source, re.S)
        if not group:
            continue
        for dt, dd in re.findall(r'<dt>(.*?)</dt>\s*<dd>(.*?)</dd>', group[1], re.S):
            identity = re.search(r'arXiv:(\d+\.\d+)', dt)
            title = re.search(r'<div class=[\'\"]list-title mathjax[\'\"]>(.*?)</div>', dd, re.S)
            if identity and title:
                found[identity[1]] = text(title[1]).removeprefix('Title: ')
    return found

def entries():
    found = {}
    for path in BASE.glob('ARXIV_API*.xml'):
        for entry in ET.fromstring(read(path)).findall('a:entry', NS):
            identity = entry.findtext('a:id', namespaces=NS).split('/abs/')[-1].split('v')[0]
            found[identity] = entry
    return found

if __name__ == '__main__':
    command = sys.argv[1]
    if command == 'titles':
        pattern = sys.argv[2]
        for identity, title in sorted(navigation().items()):
            if re.search(pattern, title, re.I):
                print(identity, title)
    elif command == 'abstracts':
        data = entries()
        for identity in sys.argv[2:]:
            entry = data.get(identity)
            print('\nID', identity)
            if entry is None:
                print('MISSING')
                continue
            for key in ['title', 'published', 'updated', 'summary']:
                print(key.upper(), re.sub(r'\s+', ' ', entry.findtext('a:'+key, namespaces=NS) or '').strip())
            for element in entry:
                if element.tag.endswith(('comment', 'journal_ref')):
                    print(element.tag, element.text)
    elif command == 'html':
        source = read(BASE / sys.argv[2])
        content = text(source)
        start = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        end = int(sys.argv[4]) if len(sys.argv) > 4 else len(content)
        print(content[start:end])
    elif command == 'outline':
        source = read(BASE / sys.argv[2])
        for match in re.finditer(r'<h[1-6]\b[^>]*>.*?</h[1-6]>', source, re.S):
            heading = text(match[0])
            print(len(text(source[:match.start()])), heading)
