import re,sys,html
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def text(s): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s))).strip()
for arg in sys.argv[1:]:
    p=ROOT/f'SUP_ABS_{arg}v1_20261113.html';s=p.read_text()
    print('\nID',arg)
    for key,pattern in [('TITLE',r'<h1[^>]+class="title[^>]*>(.*?)</h1>'),('ABSTRACT',r'<blockquote[^>]+class="abstract[^>]*>(.*?)</blockquote>'),('COMMENTS',r'<td[^>]+class="tablecell comments[^>]*>(.*?)</td>'),('HISTORY',r'<div class="submission-history">(.*?)</div>')]:
        found=re.findall(pattern,s,re.S);print(key, ' / '.join(text(x) for x in found))
    print('SIGNAL', [text(x) for x in re.findall(r'.{0,80}(?:withdrawn|withdrawal|erratum|corrigendum|retract|supersed).{0,200}',s,re.I)])
