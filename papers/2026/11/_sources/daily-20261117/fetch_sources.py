"""Normal public captures for Nov16 only; no Hunyuan access."""
import runpy
from pathlib import Path
import concurrent.futures

if __name__ == '__main__':
    module = runpy.run_path(str(Path(__file__).parent.parent / 'daily-20261116/fetch_sources.py'))
    fetch = module['fetch']
    fetch.__globals__['ROOT'] = Path(__file__).parent
    urls = dict(module['URLS'])
    urls.update({
      'qwenmax':'https://qwen.ai/blog?id=qwen4-max',
      'anthropic_cvd':'https://www.anthropic.com/research/coordinated-vulnerability-disclosure-timelines',
      'arxiv_cl':'https://arxiv.org/list/cs.CL/2611?skip=0&show=2000',
      'arxiv_lg':'https://arxiv.org/list/cs.LG/2611?skip=0&show=2000',
      'arxiv_ai':'https://arxiv.org/list/cs.AI/2611?skip=0&show=2000',
      'arxiv_dc':'https://arxiv.org/list/cs.DC/2611?skip=0&show=2000',
      'arxiv_cv':'https://arxiv.org/list/cs.CV/2611?skip=0&show=2000',
      'arxiv_ro':'https://arxiv.org/list/cs.RO/2611?skip=0&show=2000',
      'arxiv_ar':'https://arxiv.org/list/cs.AR/2611?skip=0&show=2000',
      'arxiv_pl':'https://arxiv.org/list/cs.PL/2611?skip=0&show=2000',
      'arxiv_os':'https://arxiv.org/list/cs.OS/2611?skip=0&show=2000',
      'arxiv_pf':'https://arxiv.org/list/cs.PF/2611?skip=0&show=2000',
      'arxiv_ir':'https://arxiv.org/list/cs.IR/2611?skip=0&show=2000',
      'arxiv_ma':'https://arxiv.org/list/cs.MA/2611?skip=0&show=2000',
    })
    import sys
    if len(sys.argv)>1 and sys.argv[1]=='recent':
        urls={f'arxiv_recent_{cat.lower().replace(".", "_")}':f'https://arxiv.org/list/{cat}/recent?skip=0&show=2000' for cat in ['cs.CL','cs.LG','cs.DC','cs.AI','cs.CV','cs.RO','cs.AR','cs.PL','cs.OS','cs.PF','cs.IR','cs.MA']}
        urls['appendixhtml']='https://arxiv.org/html/2611.17811v1'
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for result in pool.map(fetch, urls.items()):
            print(result, flush=True)
