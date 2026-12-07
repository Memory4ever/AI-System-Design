"""Bounded Jun29 discovery; raw downloads only, no admission decisions."""
import concurrent.futures, json, pathlib, urllib.request, urllib.parse
P = pathlib.Path(__file__).parent
TOPICS = {
 'MODEL':'"language model" OR "language models" OR transformer OR "foundation model" OR "mixture of experts"',
 'TRAIN':'"language model" AND (training OR optimization OR distillation OR reinforcement OR pretraining OR finetuning)',
 'INFER':'"language model" AND (inference OR serving OR decoding OR cache OR quantization)',
 'AGENT':'"language model" AND (agent OR tool OR memory OR retrieval OR planning)',
 'MULTI':'"foundation model" OR "world model" OR "vision language" OR "vision-language" OR "video generation" OR (diffusion AND (generation OR generative OR language OR transformer))',
 'SYSTEM':'(GPU OR kernel OR compiler OR accelerator OR collective OR communication) AND (model OR transformer OR inference OR training)',
 'EVAL':'"language model" AND (evaluation OR benchmark OR safety OR alignment OR reliability)',
}
def fetch(item):
 name,topic=item
 query='registered:[2026-06-28T16:00:00Z TO 2026-06-29T15:59:59Z] AND ('+topic+')'
 page=1
 while True:
  url='https://api.datacite.org/dois?'+urllib.parse.urlencode({'client-id':'arxiv.content','page[size]':100,'page[number]':page,'query':query})
  with urllib.request.urlopen(url,timeout=45) as r: data=json.load(r)
  (P/f'SUP_NAV_{name}_P{page}_20261106.json').write_text(json.dumps({'url':url,'observed_by':'jun30_supp_author_nov06','response':data},ensure_ascii=False,indent=2))
  print(name,page,len(data['data']),data['meta'].get('total'),flush=True)
  if page>=data['meta'].get('totalPages',1):break
  page+=1
with concurrent.futures.ThreadPoolExecutor(max_workers=7) as ex:
 for result in ex.map(fetch,TOPICS.items()):pass
