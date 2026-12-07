"""Recover precise source originals for named potential contributions only."""
import concurrent.futures, json, sys, urllib.request
from pathlib import Path
from html.parser import HTMLParser
sys.path.insert(0,str(Path(__file__).resolve().parents[5]/'scripts'))
from arxiv_publication_date import publication_date_envelope
ROOT=Path(__file__).parent
IDS='00083 00089 00139 00148 00152 00155 00159 00162 00174 00183 00208 00218 00224 00233 00269 00272 00276 00302 00334 00341 00351 00368 00397 00402 00407 00415 00423 00434 00447 00457 00465 00466 00479 00481 00482 00485 00486 00501 00508 00510 00535 00547 00576 00588 00601 00603 00605 00634 00647 00666 00673 00678 00685 00692 00711 00712 00714 00725 00760 00768 00773 00774 00780 00784 00808 00811 00816 00817 00819 00828 00852 00862 00871 00881 00908 00927 00937 00946 00972 00990 01002 01033 01043 01065 01071 01077 01083 01084 01088 01104 01125 01127 01136 01144 01153 01179 01181 01191 01208 01212 01218 01224 01232'.split()
class Text(HTMLParser):
 def __init__(self):super().__init__();self.skip=0;self.parts=[]
 def handle_starttag(self,t,a):
  if t in ('script','style'):self.skip+=1
  if t in ('h1','h2','h3','h4','p','tr','li'):self.parts.append('\n')
 def handle_endtag(self,t):
  if t in ('script','style'):self.skip=max(0,self.skip-1)
 def handle_data(self,d):
  if not self.skip:self.parts.append(d)
def fetch(url,p):
 if p.exists() and p.stat().st_size>100:return p.read_bytes()
 data=urllib.request.urlopen(url,timeout=45).read();p.write_bytes(data);return data
def one(tail):
 ident='2607.'+tail;out={'id':ident}
 try:
  raw=fetch('https://api.datacite.org/dois/10.48550/arxiv.'+ident,ROOT/f'SUP_DATE_{ident}_20261106.json')
  out['date']=publication_date_envelope(json.loads(raw),ident)
 except Exception as exc:out['date_error']=str(exc)
 for tag,url in [('ABS','https://arxiv.org/abs/'+ident+'v1'),('BODY','https://arxiv.org/html/'+ident+'v1')]:
  try:
   b=fetch(url,ROOT/f'SUP_{tag}_{ident}v1_20261106.html');p=Text();p.feed(b.decode(errors='replace'));txt='\n'.join(' '.join(x.split()) for x in ''.join(p.parts).splitlines() if x.strip());(ROOT/f'SUP_{tag}_{ident}v1_20261106.txt').write_text(txt);out[tag]=len(b)
  except Exception as exc:out[tag+'_error']=str(exc)
 return out
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
  results=[]
  for result in pool.map(one,IDS):results.append(result);print(result['id'],result.get('date',{}).get('bounded_bjt_date'),result.get('BODY_error',result.get('BODY')),flush=True)
 (ROOT/'SUP_RECOVERY_20261106.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
