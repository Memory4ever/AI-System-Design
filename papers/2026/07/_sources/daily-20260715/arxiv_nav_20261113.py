"""Bounded topic navigation from this day's raw DataCite pages, no admission decisions."""
import sys, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parents[4]/'scripts'))
from arxiv_publication_date import publication_date_envelope
records=[]
for name in ('SUP_RAW_DATACITE_REG_20261113.json','SUP_RAW_DATACITE_REG_P2_20261113.json','SUP_RAW_DATACITE_REG_P3_20261113.json'):
    j=json.loads((ROOT/name).read_text()); records+=j['data']
seen={r['id']:r for r in records}
print('raw/unique',len(records),len(seen))
for r in seen.values():
    a=r['attributes']; identity=r['id'].split('arxiv.')[-1]
    requested=[x if x.startswith('2607.') else '2607.'+x for x in sys.argv[1:] if re.fullmatch(r'(?:2607\.)?\d{5}',x)]
    if requested and identity not in requested: continue
    title=' '.join(x['title'] for x in a.get('titles',[]))
    subjects=' '.join(x.get('subject','') for x in a.get('subjects',[]))
    bounded=publication_date_envelope(r,identity)
    hit=bool(re.search(r'language model|\bLLM\b|foundation model|transformer|MoE|diffusion model|world model|vision.language|\bVLA\b|token|KV.cache|GPU|kernel|speculat|retrieval.augment|agent|reasoning|pre.?train|post.?train|reinforcement learning|scaling law|test.time|attention|quantiz|distill|latent|continual learn|optimization|optimizer',title,re.I))
    if ('--rest' in sys.argv and hit) or ('--rest' not in sys.argv and not hit): continue
    if not any(x in subjects for x in ('cs.CL','cs.LG','cs.AI','cs.DC','cs.CV','cs.RO','cs.AR','cs.PL','cs.OS','cs.PF','cs.IR','cs.MA','stat.ML')): continue
    print(identity, bounded['bounded_bjt_date'] or ','.join(bounded['reasons']), '|',title,'|',subjects)
    if '--abstracts' in sys.argv or requested:
        for d in a.get('descriptions',[]): print(d.get('description',''))
