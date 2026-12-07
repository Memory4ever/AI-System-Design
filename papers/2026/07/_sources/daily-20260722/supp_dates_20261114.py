import sys,json,urllib.request,concurrent.futures
label=sys.argv[1];ids=sys.argv[2:]
def one(i):
 u='https://api.datacite.org/dois/10.48550/arxiv.'+i
 try:
  raw=json.load(urllib.request.urlopen(u,timeout=30));d=raw['data']['attributes'];return {'id':i,'url':u,'doi':d['doi'],'state':d.get('state'),'client':raw['data'].get('relationships',{}).get('client',{}).get('data',{}),'registered':d.get('registered'),'created':d.get('created'),'updated':d.get('updated'),'titles':d.get('titles'),'dates':d.get('dates'),'relatedIdentifiers':d.get('relatedIdentifiers')}
 except Exception as e:return {'id':i,'url':u,'error':repr(e)}
s=json.dumps(list(concurrent.futures.ThreadPoolExecutor(8).map(one,ids)),ensure_ascii=False,indent=2)
print('*** Begin Patch\n*** Add File: papers/2026/07/_sources/daily-20260722/SUP_DATES_'+label+'_20261114.json\n'+''.join('+'+x+'\n' for x in s.splitlines())+'*** End Patch')
