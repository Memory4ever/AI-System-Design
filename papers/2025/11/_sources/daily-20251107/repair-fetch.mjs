import fs from 'node:fs';
import {spawnSync} from 'node:child_process';
const base = new URL('./', import.meta.url);
function get(name, url, body, headers=[]) {
  const out = new URL(name + '.raw', base).pathname;
  const args=['-L','--max-time','60','-sS',url,'-o',out,'-w','%{json}'];
  for(const h of headers) args.push('-H',h);
  if(body) args.push('-H','content-type: application/json','--data',JSON.stringify(body));
  const started=new Date().toISOString();
  const r=spawnSync('curl',args,{encoding:'utf8'});
  let response; try { response=JSON.parse(r.stdout); delete response.certs; } catch {response={stdout:r.stdout};}
  fs.writeFileSync(new URL(name+'.request.json',base),JSON.stringify({started,url,body,headers,status:r.status,stderr:r.stderr,...response},null,2));
  console.log(name,r.status,response.http_code,response.size_download);
  try{return JSON.parse(fs.readFileSync(out,'utf8'));}catch{return null;}
}
export function run(mode, ids=[]) {
if(mode==='discover') {
  const topics={
    model:'("language model" OR "language models" OR LLM OR LLMs OR transformer OR transformers OR "foundation model" OR "foundation models" OR "mixture of experts" OR "mixture-of-experts")',
    system:'(inference OR serving OR decoding OR "KV cache" OR "KV-cache" OR GPU OR kernel OR kernels OR compiler OR "distributed training" OR parallelism OR quantization)',
    agent:'(agent OR agents OR "tool calling" OR "tool use" OR "retrieval augmented" OR RAG OR "reinforcement learning" OR "preference optimization")',
    multimodal:'(multimodal OR "vision language" OR "vision-language" OR diffusion OR "world model" OR "world models" OR "vision-language-action" OR tokenizer OR tokenization)'
  };
  for(const [name,q] of Object.entries(topics)) {
    const query='registered:[2025-11-05T16:00:00Z TO 2025-11-06T15:59:59Z] AND '+q;
    const u=new URL('https://api.datacite.org/dois');
    u.search=new URLSearchParams({'client-id':'arxiv.content',query,'page[size]':'100','page[number]':'1'});
    const j=get('repair-discover-'+name,u.href);
    if(j) console.log(name,'total',j.meta?.total,'next',j.links?.next);
  }
  get('repair-hunyuan-zh','https://api.hunyuan.tencent.com/api/blog/publicList',{pageNum:1,pageSize:100,renderType:0},['accept-language: zh']);
  get('repair-google-pubs','https://research.google/pubs/?category=2025&search=language%20model');
  get('repair-rules-2025','https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md');
}
if(mode==='dois') {
  for(const id of ids) get('repair-doi-'+id,'https://api.datacite.org/dois/10.48550/arXiv.'+id);
}
}
