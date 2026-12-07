import sys,json,urllib.request,concurrent.futures,re,html
def plain(x):return ' '.join(html.unescape(re.sub('<[^>]+>',' ',x)).split())
def extract(raw,pattern):
 m=re.search(pattern,raw,re.S);return plain(m.group(1)) if m else ''
label=sys.argv[1];ids=sys.argv[2:]
def one(a):
 u='https://arxiv.org/abs/'+a+'v1'
 try:
  r=urllib.request.urlopen(u,timeout=30);raw=r.read().decode('utf-8',errors='replace')
  return {'id':a,'url':u,'title':extract(raw,r'<h1 class="title[^\"]*"[^>]*>(.*?)</h1>'), 'abstract':extract(raw,r'<blockquote class="abstract[^\"]*"[^>]*>(.*?)</blockquote>'), 'history':extract(raw,r'<div class="submission-history"[^>]*>(.*?)</div>'), 'metadata':extract(raw,r'<table[^>]*summary="Additional metadata"[^>]*>(.*?)</table>'), 'withdrawal_notice':extract(raw,r'<div class="withdrawal[^\"]*"[^>]*>(.*?)</div>'), 'notice_cues': [plain(raw[max(0,m.start()-150):m.end()+250]) for m in re.finditer(r'(?i)withdrawn|retracted|erratum|corrigendum|correction',raw)][:12]}
 except Exception as e:return {'id':a,'url':u,'error':repr(e)}
out=json.dumps(list(concurrent.futures.ThreadPoolExecutor(8).map(one,ids)),ensure_ascii=False,indent=2)
print('*** Begin Patch\n*** Add File: papers/2026/07/_sources/daily-20260722/SUP_AB_'+label+'_20261114.json\n'+''.join('+'+x+'\n' for x in out.splitlines())+'*** End Patch')
