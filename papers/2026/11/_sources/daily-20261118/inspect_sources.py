"""Read saved raw evidence; never changes reports or raw captures."""
import gzip,sys
from pathlib import Path
from html.parser import HTMLParser
class Text(HTMLParser):
 def __init__(self):super().__init__();self.skip=0;self.out=[]
 def handle_starttag(self,tag,attrs):
  if tag in ('script','style'):self.skip+=1
  if tag in ('p','h1','h2','h3','li','tr','section','div'):self.out.append('\n')
 def handle_endtag(self,tag):
  if tag in ('script','style'):self.skip=max(0,self.skip-1)
 def handle_data(self,data):
  if not self.skip:self.out.append(data)
for name in sys.argv[1:]:
 h=Text();h.feed(gzip.decompress(Path(__file__).with_name('RAW_'+name+'.gz').read_bytes()).decode())
 print('\nSOURCE',name,'\n','\n'.join(x.strip() for x in ''.join(h.out).splitlines() if x.strip()))
