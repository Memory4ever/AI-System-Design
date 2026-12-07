import concurrent.futures,runpy,urllib.parse
from pathlib import Path
m=runpy.run_path(str(Path(__file__).with_name('fetch_sources.py')))
groups={
 'language':'(ti:"language model" OR ti:LLM OR ti:transformer OR ti:MoE OR ti:pretraining OR ti:"post-training") AND (cat:cs.CL OR cat:cs.LG)',
 'systems':'(all:"large language" OR all:"foundation model" OR all:GPU OR all:"neural network") AND (cat:cs.DC OR cat:cs.AR OR cat:cs.PL OR cat:cs.OS OR cat:cs.PF)',
 'agent':'(ti:agent OR ti:"tool use" OR ti:"tool calling" OR ti:RAG OR ti:"retrieval augmented" OR ti:memory) AND (cat:cs.AI OR cat:cs.CL OR cat:cs.IR OR cat:cs.MA)',
 'multimodal':'(ti:"world model" OR ti:"vision language" OR ti:VLA OR ti:"vision-language" OR ti:multimodal OR ti:"video generation" OR ti:"diffusion model" OR ti:"action model") AND (cat:cs.CV OR cat:cs.RO OR cat:cs.LG)',
}
items=[]
for name,q in groups.items():
 query='('+q+') AND submittedDate:[202611131900 TO 202611161859]'
 url='https://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':query,'start':0,'max_results':300,'sortBy':'submittedDate','sortOrder':'descending'})
 items.append(('ax_'+name,url))
items.append(('ax_list','https://arxiv.org/list/cs.CL/2026-11?skip=0&show=2000'))
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
 for result in pool.map(m['fetch'],items):print(result,flush=True)
