"""Read-only bounded fetch; emit an apply_patch payload, never write files."""
import sys, json, urllib.request, urllib.parse, xml.etree.ElementTree as ET
GROUPS={
 'LM':'(all:"language model" OR all:transformer OR all:"mixture of experts" OR all:"state space") AND (cat:cs.CL OR cat:cs.LG)',
 'TRAININFER':'(all:"large language" OR all:LLM OR all:GPU OR all:transformer) AND (all:training OR all:inference OR all:memory OR all:parallel OR all:quantization OR all:kernel) AND (cat:cs.DC OR cat:cs.AR OR cat:cs.PL OR cat:cs.OS OR cat:cs.PF OR cat:cs.LG OR cat:cs.CL)',
 'AGENT':'(all:"language model" OR all:LLM OR all:agentic OR all:"foundation model") AND (all:agent OR all:planning OR all:retrieval OR all:reasoning OR all:memory) AND (cat:cs.AI OR cat:cs.IR OR cat:cs.MA)',
 'MM':'(all:"foundation model" OR all:multimodal OR all:"world model" OR all:"vision language" OR all:diffusion OR all:"flow matching" OR all:"vision-language-action") AND (cat:cs.CV OR cat:cs.RO)',
}
group=sys.argv[1];start=int(sys.argv[2]) if len(sys.argv)>2 else 0
query='submittedDate:[202607171800 TO 202607201800] AND ('+GROUPS[group]+')'
u='https://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':query,'start':start,'max_results':100,'sortBy':'submittedDate','sortOrder':'ascending'})
raw=urllib.request.urlopen(u,timeout=40).read();root=ET.fromstring(raw);ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
entries=[]
for e in root.findall('a:entry',ns):
 entries.append({k:' '.join(e.findtext('a:'+v,default='',namespaces=ns).split()) for k,v in [('id','id'),('title','title'),('abstract','summary'),('submitted','published'),('updated','updated')] }|{'categories':[c.attrib['term'] for c in e.findall('a:category',ns)]})
obj={'query':query,'url':u,'start':start,'max_results':100,'total':root.findtext('o:totalResults',namespaces=ns),'fetched':len(entries),'entries':entries}
if len(sys.argv)<4 or sys.argv[3]!='full':
 for e in entries:e.pop('abstract',None)
data=json.dumps(obj,ensure_ascii=False,indent=2)
print('*** Begin Patch\n*** Add File: papers/2026/07/_sources/daily-20260722/SUP_TOPIC_'+group+'_'+str(start)+'_20261114.json\n'+''.join('+'+line+'\n' for line in data.splitlines())+'*** End Patch')
