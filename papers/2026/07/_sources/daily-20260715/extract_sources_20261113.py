"""Read downloaded originals; print bounded source/date navigation, never coverage verdicts."""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts=[]; self.skip=0
    def handle_starttag(self,tag,attrs):
        if tag in ('script','style'): self.skip+=1
    def handle_endtag(self,tag):
        if tag in ('script','style'): self.skip=max(0,self.skip-1)
    def handle_data(self,data):
        if not self.skip and data.strip(): self.parts.append(data.strip())

for label in sys.argv[1:]:
    p=ROOT / ('SUP_RAW_'+label+'_20261113.txt')
    if not p.exists(): p=p.with_suffix('.html')
    s=p.read_text(); h=Text(); h.feed(s); t='\n'.join(h.parts)
    print('\nSOURCE:',label,'bytes',p.stat().st_size)
    lines=t.splitlines()
    hit=[i for i,x in enumerate(lines) if re.search(r'July|Jul |2026-07|2026/07|7月|七月',x,re.I)]
    if hit:
        picked=set()
        for i in hit:
            picked.update(range(max(0,i-3),min(len(lines),i+5)))
        for i in sorted(picked): print(f'{i+1}: {lines[i]}')
    else: print(t[:5500])
    print('DATE FIELDS:', re.findall(r'.{0,100}(?:datePublished|publishedOn|publishTime|2026-07-1[2345]|2026/07/1[2345]).{0,160}',s)[:35])
    print('NAV LINKS:',[(u,tx[:100]) for u,tx in re.findall(r'<a[^>]+href=[\"\']([^\"\']+)[\"\'][^>]*>(.*?)</a>',s,re.S) if re.search(r'page|next|load|archive|2026|July|research|blog',u+tx,re.I)][:35])
