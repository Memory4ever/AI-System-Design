"""Bounded Jul02 discovery downloads, not an automatic contribution classifier."""
import concurrent.futures, json, urllib.parse, urllib.request
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).parent
TOPICS = {
 'MODEL': '(cat:cs.CL OR cat:cs.LG) AND (all:"language model" OR all:Transformer OR all:"mixture of experts" OR all:"foundation model" OR all:"long context")',
 'TRAIN': '(cat:cs.CL OR cat:cs.LG) AND (all:pretraining OR all:"post training" OR all:"reinforcement learning" OR all:optimization OR all:distillation) AND (all:model OR all:Transformer)',
 'SYSTEM': '(cat:cs.DC OR cat:cs.AR OR cat:cs.PL OR cat:cs.OS OR cat:cs.PF) AND (all:"language model" OR all:GPU OR all:inference OR all:training)',
 'AGENT': '(cat:cs.AI OR cat:cs.MA OR cat:cs.IR) AND (all:"language model" OR all:agent OR all:RAG OR all:"tool use" OR all:memory)',
 'MULTI': '(cat:cs.CV OR cat:cs.RO) AND (all:"foundation model" OR all:"world model" OR all:"vision language action" OR all:"video generation" OR all:"diffusion model" OR all:multimodal)',
 'EVAL': '(cat:cs.CL OR cat:cs.AI OR cat:cs.LG) AND (all:"language model" OR all:Transformer) AND (all:evaluation OR all:reliability OR all:representation OR all:theory)',
}

def fetch(pair):
 name, terms = pair
 q = 'submittedDate:[202606301800 TO 202607011800] AND ('+terms+')'
 url='https://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':q,'start':0,'max_results':100,'sortBy':'submittedDate','sortOrder':'ascending'})
 try:
  data=urllib.request.urlopen(url,timeout=45).read()
  (ROOT/f'SUP_OFFICIAL_{name}_P1_20261106.xml').write_bytes(data)
  tree=ET.fromstring(data); ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
  entries=[{'id':e.findtext('a:id',namespaces=ns),'title':e.findtext('a:title',namespaces=ns),'summary':e.findtext('a:summary',namespaces=ns),'published':e.findtext('a:published',namespaces=ns),'updated':e.findtext('a:updated',namespaces=ns)} for e in tree.findall('a:entry',ns)]
  return {'topic':name,'url':url,'total':tree.findtext('o:totalResults',namespaces=ns),'entries':entries}
 except Exception as exc:return {'topic':name,'url':url,'error':str(exc)}

if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
  result=list(pool.map(fetch,TOPICS.items()))
 (ROOT/'SUP_QUERY_20261106.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
 for row in result:
  print(row['topic'],row.get('total'),row.get('error',''))
  for e in row.get('entries',[]):print(e['id'],e['title'].replace('\n',' '))
