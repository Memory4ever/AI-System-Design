"""Bounded primary-source capture for Nov13 BJT; Hunyuan Stop respected."""
import concurrent.futures
import datetime
import gzip
import json
import sys
from pathlib import Path
import urllib.request
import urllib.error

ROOT = Path(__file__).parent
SOURCES = {
 'mimoarticle':'https://mimo.xiaomi.com/mimo-v2-6/article.html',
 'walle_releases':'https://api.github.com/repos/MoonshotAI/walle/releases?per_page=100&page=1',
 'kimi4907':'https://api.github.com/repos/MoonshotAI/kimi-code/pulls/4907',
 'kimi4883':'https://api.github.com/repos/MoonshotAI/kimi-code/pulls/4883',
 'kimi4868':'https://api.github.com/repos/MoonshotAI/kimi-code/pulls/4868',
 'kimi4844':'https://api.github.com/repos/MoonshotAI/kimi-code/pulls/4844',
 'qwenapi':'https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US',
 'qwenapi_zh':'https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN',
 'mimorepeat':'https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition',
 'mimoseries':'https://mimo.xiaomi.com/mimo-v2-6',
 'mimocode':'https://mimo.xiaomi.com/blog/mimo-code-long-horizon',
 'kimicode_releases':'https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=100&page=1',
 'kha_releases':'https://api.github.com/repos/MoonshotAI/kha/releases?per_page=100&page=1',
 'flashkda_releases':'https://api.github.com/repos/MoonshotAI/FlashKDA/releases?per_page=100&page=1',
 'tcsexam':'https://api.github.com/repos/MoonshotAI/TCSExam',
 'qwenjs':'https://g.alicdn.com/qwenweb/qwen-ai-fe/0.0.91/js/p_home-index.js',
 'mimojs':'https://cdn.cnbj1.fds.api.mi-img.com/aife/mimo-blog-fe/doc_build/static/js/index.9b3a41f5.js',
 'deepseeknews':'https://www.deepseek.com/news/',
 'ernieresearch':'https://ernie.baidu.com/research/',
 'minimaxmd':'https://code.minimax.io/docs/techblog.md',
 'moongithub':'https://api.github.com/orgs/MoonshotAI/repos?sort=updated&per_page=100&page=1',
 'hydrogencard':'https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Hydrogen-Model-Card.pdf',
 'hydrogensafety':'https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_safety_report.pdf',
 'gdmneon':'https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/',
 'gdmhydrogen':'https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/',
 'gdmcarbon':'https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/',
 'gdmomni':'https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/',
 'gdmgenie':'https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/',
 'gdmrobotics':'https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/',
 'gdmproof':'https://deepmind.google/blog/introducing-alphaproof-code/',
 'wallet':'https://openai.com/index/introducing-chatgpt-wallet',
 'safetyevals':'https://www.anthropic.com/research/building-strong-safety-evaluations',
 'googleteamwork':'https://research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/',
 'openai':'https://openai.com/news/rss.xml',
 'anthropic':'https://www.anthropic.com/research',
 'deepmind':'https://deepmind.google/blog/',
 'googlepubs':'https://research.google/pubs/',
 'googleblog':'https://research.google/blog/',
 'meta':'https://ai.meta.com/research/',
 'qwen':'https://qwen.ai/research',
 'qwenold':'https://qwenlm.github.io/',
 'deepseek':'https://www.deepseek.com/',
 'kimi':'https://www.kimi.com/research',
 'kimiblog':'https://platform.kimi.com/blog',
 'zai':'https://www.zhipuai.cn/zh/research',
 'zairelease':'https://docs.z.ai/release-notes/new-released',
 'seed':'https://seed.bytedance.com/en/research',
 'seedpapers':'https://seed.bytedance.com/en/public_papers',
 'ernie':'https://ernie.baidu.com/blog/zh/',
 'mimo':'https://mimo.xiaomi.com/',
 'minimax':'https://www.minimax.io/blog',
 'minimaxcn':'https://www.minimaxi.com/blog',
 'minimaxagent':'https://agent.minimax.io/docs/techblog',
 **{f'arxiv_{cat}':f'https://arxiv.org/list/{cat}/pastweek?skip=0&show=2000' for cat in ['cs.CL','cs.LG','cs.DC','cs.AI','cs.CV','cs.RO','cs.AR','cs.PL','cs.OS','cs.PF','cs.IR','cs.MA']},
}

def fetch(item):
 name,url=item
 meta={'url':url,'started':datetime.datetime.now().astimezone().isoformat()}
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 DailyResearch/1.0'})
  with urllib.request.urlopen(req,timeout=35) as r:
   raw=r.read(); meta.update(status=r.status,final_url=r.url)
 except urllib.error.HTTPError as e:
  raw=e.read();meta.update(status=e.code,error=str(e))
 except Exception as e:
  raw=b'';meta.update(status=None,error=repr(e))
 meta.update(bytes=len(raw),finished=datetime.datetime.now().astimezone().isoformat())
 (ROOT/f'RAW_{name}.gz').write_bytes(gzip.compress(raw))
 (ROOT/f'REQUEST_{name}.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
 return {'name':name,**meta}

def re_is_id(s): return s.startswith('2611.')

if __name__=='__main__':
 selected = SOURCES if len(sys.argv)==1 else {i: ('https://arxiv.org/html/'+i[2:]+'v1' if i.startswith('H_') else 'https://arxiv.org/abs/'+i if re_is_id(i) else SOURCES[i]) for i in sys.argv[1:]}
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as p:
  for r in p.map(fetch,selected.items()): print(json.dumps(r,ensure_ascii=False),flush=True)
