import sys,json,urllib.request,re,html
from html.parser import HTMLParser
class Text(HTMLParser):
 def __init__(self):super().__init__();self.data=[];self.skip=0
 def handle_starttag(self,t,a):
  if t=='math' and dict(a).get('alttext'):self.data.append(dict(a)['alttext'])
  if t in ('script','style','svg','math'):self.skip+=1
 def handle_endtag(self,t):
  if t in ('script','style','svg','math'):self.skip=max(0,self.skip-1)
 def handle_data(self,d):
  if not self.skip and d.strip():self.data.append(d.strip())
def plain(s):
 p=Text();p.feed(s);return ' '.join(p.data)
aid=sys.argv[1];label=sys.argv[2];version=next((v.split('=',1)[1] for v in sys.argv[3:] if v.startswith('--version=')),'1');selectors=[int(v) for v in sys.argv[3:] if not v.startswith('--version=')]
url='https://arxiv.org/html/'+aid+'v'+version;raw=urllib.request.urlopen(url,timeout=40).read().decode('utf-8',errors='replace')
heads=list(re.finditer(r'<h([1-6])\b[^>]*>(.*?)</h\1>',raw,re.S));sections=[]
for i,m in enumerate(heads):
 sections.append({'index':i,'title':plain(m.group(2)),'text':plain(raw[m.end():heads[i+1].start() if i+1<len(heads) else len(raw)])})
obj={'id':aid,'url':url,'html_bytes':len(raw),'index':[{'index':x['index'],'title':x['title'],'chars':len(x['text'])} for x in sections], 'sections':[x for x in sections if x['index'] in selectors]}
out=json.dumps(obj,ensure_ascii=False,indent=2)
print('*** Begin Patch\n*** Add File: papers/2026/07/_sources/daily-20260722/SUP_V'+version+'_'+aid+'_'+label+'_20261114.json\n'+''.join('+'+x+'\n' for x in out.splitlines())+'*** End Patch')
