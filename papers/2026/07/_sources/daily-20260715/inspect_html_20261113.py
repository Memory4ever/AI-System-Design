import sys,re,html
from pathlib import Path
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parent
class N:
    def __init__(self,tag='',attrs=()): self.tag=tag;self.a=dict(attrs);self.children=[]
    def txt(self):
        if self.tag=='math' and self.a.get('alttext'): return ' '+self.a['alttext']+' '
        return ' '.join(x.txt() if isinstance(x,N) else x for x in self.children)
    def walk(self):
        yield self
        for c in self.children:
            if isinstance(c,N): yield from c.walk()
class P(HTMLParser):
    def __init__(self): super().__init__();self.root=N();self.stack=[self.root]
    def handle_starttag(self,t,a):
        n=N(t,a);n.parent=self.stack[-1];self.stack[-1].children.append(n)
        if t not in ('meta','link','br','hr','img','input','source','wbr','area','base','embed','param'): self.stack.append(n)
    def handle_endtag(self,t):
        for i in range(len(self.stack)-1,0,-1):
            if self.stack[i].tag==t:self.stack=self.stack[:i];break
    def handle_data(self,d):self.stack[-1].children.append(d)
def clean(s): return re.sub(r'\s+',' ',s).strip()
identity=sys.argv[1]; p=P();p.feed((ROOT/f'SUP_HTML_{identity}v1_20261113.html').read_text())
targets=sys.argv[2:]
for n in p.root.walk():
    if not targets and n.tag in ('h2','h3','h4'):
        parent=n
        while not parent.a.get('id') and hasattr(parent,'parent'): parent=parent.parent
        print(parent.a.get('id',''),clean(n.txt()))
    if targets and n.a.get('id') in targets: print('\nID',n.a['id'],clean(n.txt()))
