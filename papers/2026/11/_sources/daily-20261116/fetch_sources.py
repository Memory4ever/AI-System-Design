"""Bounded normal public entry capture; excludes restricted Hunyuan."""
import concurrent.futures, datetime, gzip, json, urllib.request, urllib.error
from pathlib import Path
ROOT = Path(__file__).parent
URLS = {
 'openai':'https://openai.com/news/research/',
 'anthropic':'https://www.anthropic.com/research',
 'deepmind':'https://deepmind.google/blog/',
 'googlepubs':'https://research.google/pubs/',
 'googleblog':'https://research.google/blog/',
 'meta':'https://ai.meta.com/research/',
 'qwen':'https://qwen.ai/api/page_config?code=research.research-list',
 'qwenarticles':'https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US',
 'deepseek':'https://www.deepseek.com/',
 'deepseeknews':'https://api-docs.deepseek.com/updates',
 'kimi':'https://www.kimi.com/blog',
 'zai':'https://www.zhipuai.cn/zh/research',
 'seed':'https://seed.bytedance.com/en/research',
 'seedpapers':'https://seed.bytedance.com/en/public_papers',
 'ernie':'https://ernie.baidu.com/research/',
 'mimo':'https://mimo.xiaomi.com/',
 'mimorepeat':'https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition',
 'minimax':'https://www.minimax.io/blog',
 'minimaxcn':'https://www.minimaxi.com/blog',
 'minimaxagent':'https://agent.minimax.io/docs/techblog',
 'arxivschedule':'https://info.arxiv.org/help/availability.html',
 'appendix':'https://arxiv.org/abs/2611.17811',
 'appendixdoi':'https://api.datacite.org/dois/10.48550/arxiv.2611.17811',
}
def fetch(item):
 name,url=item
 meta={'url':url,'started':datetime.datetime.now().astimezone().isoformat()}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=25) as response:
   raw=response.read(); meta.update(status=response.status,final_url=response.url)
 except urllib.error.HTTPError as e:
  raw=e.read(); meta.update(status=e.code,error=str(e))
 except Exception as e:
  raw=b'';meta.update(status=None,error=str(e))
 meta.update(bytes=len(raw),finished=datetime.datetime.now().astimezone().isoformat())
 (ROOT/('RAW_'+name+'.gz')).write_bytes(gzip.compress(raw))
 (ROOT/('REQUEST_'+name+'.json')).write_text(json.dumps(meta,indent=2)+'\n')
 return name,meta
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
  for result in pool.map(fetch,URLS.items()): print(result,flush=True)
