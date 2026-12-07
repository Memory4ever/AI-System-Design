"""Read only current official notices/comments for specified existing families."""
import sys,json,re,urllib.request,concurrent.futures,html,datetime
def text(s):return ' '.join(html.unescape(re.sub('<[^>]*>',' ',s)).split())
def extract(s,p):
 m=re.search(p,s,re.S);return text(m.group(1)) if m else ''
def one(aid):
 u='https://arxiv.org/abs/'+aid
 try:
  r=urllib.request.urlopen(u,timeout=30);s=r.read().decode('utf-8',errors='replace');ab=extract(s,r'<blockquote class="abstract[^\"]*"[^>]*>(.*?)</blockquote>')
  return {'id':aid,'url':u,'status':r.status,'title':extract(s,r'<h1 class="title[^\"]*"[^>]*>(.*?)</h1>'),'history':extract(s,r'<div class="submission-history"[^>]*>(.*?)</div>'),'metadata':extract(s,r'<table[^>]*summary="Additional metadata"[^>]*>(.*?)</table>'),'comments':extract(s,r'<td class="tablecell comments[^\"]*"[^>]*>(.*?)</td>'),'withdrawal_notice':extract(s,r'<div class="withdrawal[^\"]*"[^>]*>(.*?)</div>'),'abstract_status_signal':ab if re.search(r'(?i)withdrawn|retracted|erratum|corrigendum|correction|corrected',ab) else '', 'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 except Exception as e:return {'id':aid,'url':u,'error':repr(e)}
label=sys.argv[1];ids=list(dict.fromkeys(sys.argv[2:]));out=json.dumps(list(concurrent.futures.ThreadPoolExecutor(8).map(one,ids)),ensure_ascii=False,indent=2)
print('*** Begin Patch\n*** Add File: papers/2026/07/_sources/daily-20260722/SUP_CURRENT_NOTICE_'+label+'_20261114.json\n'+''.join('+'+x+'\n' for x in out.splitlines())+'*** End Patch')
