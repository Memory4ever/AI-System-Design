import gzip
import html
import json
import re
import sys
from pathlib import Path
ROOT=Path(__file__).parent
def text(s): return html.unescape(re.sub('<[^>]+>',' ',s)).strip()
def rawtext(name):
 b=(ROOT/f'RAW_{name}.gz').read_bytes()
 while b.startswith(b'\x1f\x8b'): b=gzip.decompress(b)
 return b.decode(errors='replace')
def navigation():
 found={}
 for f in sorted(ROOT.glob('RAW_arxiv*.gz')):
  s=gzip.decompress(f.read_bytes()).decode()
  s=s.split('<h3>Fri, 13 Nov 2026',1)[1].split('<h3>',1)[0]
  for ident,title in re.findall(r'href ="/abs/([^"]+)".*?list-title mathjax.*?</span>(.*?)</div>',s,re.S):
   found.setdefault(ident,{'id':ident,'title':text(title),'categories':[]})['categories'].append(f.stem[10:])
 return found
if __name__=='__main__':
 if len(sys.argv)>1 and sys.argv[1]=='sections':
  name=sys.argv[2]
  s=gzip.decompress((ROOT/f'RAW_{name}.gz').read_bytes()).decode(errors='replace')
  s=re.sub(r'<(script|style)[\s\S]*?</\1>','',s)
  parts=re.split(r'(<h[234][^>]*>.*?</h[234]>)',s,flags=re.S)
  for i in range(1,len(parts)-1,2):
   title=text(parts[i]);body=re.sub(r'\s+',' ',text(parts[i+1]))
   if not sys.argv[3:] or any(q.lower() in title.lower() for q in sys.argv[3:]): print(title+'\n'+body+'\n')
  sys.exit()
 if len(sys.argv)>1 and sys.argv[1]=='text':
  for name in sys.argv[2:]:
   s=rawtext(name)
   s=re.sub(r'<(script|style)[\s\S]*?</\1>','',s)
   print(name, re.sub(r'\s+',' ',text(s)))
  sys.exit()
 if len(sys.argv)>1 and sys.argv[1]=='abstracts':
  for f in sorted(ROOT.glob('RAW_2611*.gz')):
   if sys.argv[2:] and f.stem[4:] not in sys.argv[2:]: continue
   s=gzip.decompress(f.read_bytes()).decode()
   print('\n'+f.stem, text(re.search(r'<blockquote[^>]*>(.*?)</blockquote>',s,re.S).group(1)))
  sys.exit()
 data=navigation()
 (ROOT/'NAVIGATION.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
 print(len(data))
 for row in data.values():
  if any(c in row['categories'] for c in ['cs.CL','cs.DC','cs.AR','cs.OS','cs.PF']): print(row['id'],row['title'])
