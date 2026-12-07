import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).parent
def plain(s):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', s)).split())
for ident in sys.argv[1:]:
    text = (ROOT / ('abs-' + ident + '.raw')).read_text()
    print('\n', ident)
    for pattern in [r'<h1[^>]*>(.*?)</h1>',r'<blockquote[^>]*>(.*?)</blockquote>',r'<td class="tablecell comments">(.*?)</td>',r'<div class="submission-history">(.*?)</div>']:
        found = re.search(pattern, text, re.S)
        if found:
            print(plain(found[1]))
    print('SIGNALS', re.findall(r'.{0,50}(?:withdrawn|correction|erratum|retract|previously|earlier version).{0,120}',text,re.I)[:4])
