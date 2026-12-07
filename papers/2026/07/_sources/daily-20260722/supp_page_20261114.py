"""Fetch official page and emit text/link evidence as an apply_patch."""
import sys,json,urllib.request,re,html
from html.parser import HTMLParser
class Page(HTMLParser):
 def __init__(self):super().__init__();self.text=[];self.links=[];self.skip=0
 def handle_starttag(self,t,a):
  d=dict(a)
  if t in ('script','style','svg'):self.skip+=1
  if t=='a' and 'href' in d:self.links.append(d['href'])
 def handle_endtag(self,t):
  if t in ('script','style','svg'):self.skip=max(0,self.skip-1)
 def handle_data(self,d):
  if not self.skip and d.strip():self.text.append(d.strip())
label,url=sys.argv[1:3]
try:
 r=urllib.request.urlopen(url,timeout=30);raw=r.read().decode('utf-8',errors='replace');p=Page();p.feed(raw)
 obj={'url':url,'final_url':r.url,'status':r.status,'html_bytes':len(raw),'text':'\n'.join(p.text),'links':p.links,'script_urls':re.findall(r'<script[^>]+src="([^"]+)"',raw),'json_scripts':re.findall(r'<script[^>]+type="application/(?:ld\+)?json"[^>]*>(.*?)</script>',raw,re.S)}
except Exception as e:obj={'url':url,'error':repr(e)}
out=json.dumps(obj,ensure_ascii=False,indent=2)
print('*** Begin Patch\n*** Add File: papers/2026/07/_sources/daily-20260722/SUP_PAGE_'+label+'_20261114.json\n'+''.join('+'+x+'\n' for x in out.splitlines())+'*** End Patch')
