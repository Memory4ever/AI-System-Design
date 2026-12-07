"""Show only Nov02 official daily headings and title-navigation; not an AB queue."""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).parent
def plain(s):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', s)).split())

for path in sorted(ROOT.glob('arxiv-*-week.raw')) if __name__ == '__main__' else []:
    if sys.argv[1:] and path.name.split('-')[1] not in sys.argv[1:]:
        continue
    raw = path.read_text()
    sections = re.split(r'(<h3[^>]*>.*?</h3>)', raw, flags=re.S)
    print('\nCATEGORY', path.stem)
    for i in range(1, len(sections), 2):
        if '2 Nov 2026' not in sections[i] or '12 Nov' in sections[i]:
            continue
        print(plain(sections[i]))
        for dt, dd in re.findall(r'(<dt>.*?</dt>)\s*(<dd>.*?</dd>)', sections[i+1], re.S):
            identity = re.search(r'/abs/([^"\s]+)', dt)
            title = re.search(r'<div class=[\'\"]list-title[^>]*>(.*?)</div>', dd, re.S)
            if identity and title:
                print(identity[1], plain(title[1]).removeprefix('Title:').strip())
