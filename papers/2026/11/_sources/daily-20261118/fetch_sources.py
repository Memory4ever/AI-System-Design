"""Nov18 bounded daily capture. Hunyuan is deliberately excluded."""
import concurrent.futures, datetime, gzip, json, runpy, urllib.request, urllib.error
from pathlib import Path
ROOT = Path(__file__).parent
BASE = runpy.run_path(str(ROOT.parent/'daily-20261116'/'fetch_sources.py'))
URLS = {k:v for k,v in BASE['URLS'].items() if k not in ('appendix','appendixdoi','mimorepeat')}
URLS.update({
 'moongithub':'https://api.github.com/orgs/MoonshotAI/repos?per_page=100&page=1',
 'kimireleases':'https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=100&page=1',
 'arxivcl':'https://arxiv.org/list/cs.CL/2611?skip=0&show=2000',
 'arxivquery':'https://export.arxiv.org/api/query?search_query=all:transformer+AND+submittedDate:[202611130000+TO+202611172359]&start=0&max_results=100',
})
def fetch(item):
 name,url=item
 meta={'url':url,'started':datetime.datetime.now().astimezone().isoformat()}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=35) as response:
   raw=response.read();meta.update(status=response.status,final_url=response.url)
 except urllib.error.HTTPError as e:
  raw=e.read();meta.update(status=e.code,error=str(e))
 except Exception as e:
  raw=b'';meta.update(status=None,error=str(e))
 meta.update(bytes=len(raw),finished=datetime.datetime.now().astimezone().isoformat())
 (ROOT/('RAW_'+name+'.gz')).write_bytes(gzip.compress(raw))
 (ROOT/('REQUEST_'+name+'.json')).write_text(json.dumps(meta,indent=2)+'\n')
 return name,meta
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
  for result in pool.map(fetch,URLS.items()):print(result,flush=True)
