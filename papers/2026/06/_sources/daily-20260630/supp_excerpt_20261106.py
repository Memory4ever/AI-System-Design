"""Read selected official HTML sections without duplicate MathML annotations."""
import pathlib, sys, re
from html.parser import HTMLParser
class SectionText(HTMLParser):
 def __init__(self, wanted):
  super().__init__();self.wanted=set(wanted);self.depth=0;self.active=None;self.skip=0;self.text=[]
 def handle_starttag(self, tag, attrs):
  if tag=='section':
   self.depth+=1
   if dict(attrs).get('id') in self.wanted:
    self.active=self.depth;self.text.append('\nSECTION '+dict(attrs)['id']+'\n')
  if tag in ('script','style','annotation'):self.skip+=1
  if self.active and tag in ('p','tr','h2','h3','h4'):self.text.append('\n')
 def handle_endtag(self, tag):
  if tag in ('script','style','annotation'):self.skip=max(0,self.skip-1)
  if tag=='section':
   if self.active==self.depth:self.active=None
   self.depth-=1
 def handle_data(self, data):
  if self.active and not self.skip:self.text.append(data)
p=SectionText(sys.argv[2:]);p.feed(pathlib.Path(sys.argv[1]).read_text())
print(re.sub(r'\s+',' ',''.join(p.text)))
