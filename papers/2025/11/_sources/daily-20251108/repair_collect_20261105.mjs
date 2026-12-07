import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';

const root = process.cwd();
const dir = path.join(root, 'papers/2025/11/_sources/daily-20251108');
const mode = process.argv[2];
function retrieve(name, url, options = {}) {
  const target = path.join(dir, name);
  if (fs.existsSync(target)) return fs.readFileSync(target, 'utf8');
  const args = ['-L', '-sS', '--max-time', '45', '-w', '\n%{http_code}\n%{url_effective}'];
  for (const h of options.headers || []) args.push('-H', h);
  if (options.body) args.push('-X', 'POST', '--data-raw', options.body);
  args.push(url);
  const started = new Date().toISOString();
  const run = spawnSync('curl', args, { encoding: 'utf8', maxBuffer: 30e6 });
  const chunks = (run.stdout || '').split('\n');
  const effective = chunks.pop();
  const http = Number(chunks.pop());
  const raw = chunks.join('\n');
  fs.writeFileSync(target, raw, { flag: 'wx' });
  fs.writeFileSync(target + '.request.json', JSON.stringify({ started, finished: new Date().toISOString(), url, ...options, exit: run.status, http, effective, bytes: Buffer.byteLength(raw), error: run.stderr }, null, 2) + '\n', { flag: 'wx' });
  console.log(name, http, Buffer.byteLength(raw));
  return raw;
}
const dc = (query, page = 1) => 'https://api.datacite.org/dois?' + new URLSearchParams({ 'client-id': 'arxiv.content', query, 'page[size]': '100', 'page[number]': String(page) });
if (mode === 'rules') {
  retrieve('REPAIR_ARXIV_RULE_2025_20261105.md', 'https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md');
  retrieve('REPAIR_DATACITE_RULE_20261105.html', 'https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api');
}
if (mode === 'old-dates') {
  const files = ['FIRST_CALIBRATION.md', 'ORDINARY_SCREENING.md', 'TAIL_SCREENING.md', 'SUP_FIRST_20261013.md'];
  const ids = [...new Set(files.flatMap(f => [...fs.readFileSync(path.join(dir, f), 'utf8').matchAll(/2511\.\d{5}/g)].map(m => m[0])))].sort();
  for (let i = 0; i < ids.length; i += 25) {
    const query = 'doi:(' + ids.slice(i, i + 25).map(id => '"10.48550/arxiv.' + id + '"').join(' OR ') + ')';
    const raw = retrieve('REPAIR_OLD_DC_' + String(i).padStart(3, '0') + '_20261105.json', dc(query));
    try { const j = JSON.parse(raw); console.log('records', j.data?.length, 'total', j.meta?.total); } catch {}
  }
}
if (mode === 'discovery') {
  const range = 'registered:[2025-11-07T00:00:00Z TO 2025-11-07T15:59:59Z]';
  const topics = {
    model: '"language model" OR "language models" OR "foundation model" OR "foundation models" OR "transformer" OR "transformers" OR "attention" OR "tokenization" OR "representation learning" OR "neural network" OR "neural networks"',
    multimodal: '"diffusion model" OR "diffusion models" OR "vision-language" OR "vision language" OR "world model" OR "world models" OR "VLA" OR "multimodal" OR "multi-modal" OR "video generation"',
    system: '"LLM" OR "LLMs" OR "GPU" OR "GPUs" OR "distributed training" OR "inference" OR "quantization" OR "retrieval augmented" OR "retrieval-augmented" OR "agent" OR "agents" OR "kernel" OR "compiler"'
  };
  for (const [name, topic] of Object.entries(topics)) {
    const query = range + ' AND (' + topic + ')';
    for (let page = 1; page <= 3; page++) {
      const raw = retrieve('REPAIR_DISC_' + name + '_p' + page + '_20261105.json', dc(query, page));
      let j;
      try { j = JSON.parse(raw); } catch { break; }
      console.log(name, page, j.data?.length, j.meta?.total, Boolean(j.links?.next));
      if (!j.links?.next || !j.data?.length) break;
    }
  }
  for (const term of ['language model', 'language models', 'agent', 'agents']) {
    const query = range + ' AND titles.title:"' + term + '"';
    retrieve('REPAIR_POS_' + term.replaceAll(' ', '_') + '_20261105.json', dc(query));
  }
  retrieve('REPAIR_CL_TITLES_20261105.html', 'https://arxiv.org/list/cs.CL/2025-11?skip=175&show=50');
}
if (mode === 'sources') {
  retrieve('REPAIR_GOOGLE_PUBS_p0_20261105.html', 'https://research.google/pubs/?category=2025&search=language%20model');
  retrieve('REPAIR_HUNYUAN_ZH_20261105.json', 'https://api.hunyuan.tencent.com/api/blog/publicList', { headers: ['accept-language:zh', 'content-type:application/json'], body: '{"pageNum":1,"pageSize":100,"renderType":0}' });
}
if (mode === 'url') retrieve(process.argv[3], process.argv[4]);
if (mode === 'pdf') {
  const id = process.argv[3];
  const target = path.join(dir, 'REPAIR_CORE_' + id + 'v1_20261105.pdf');
  if (!fs.existsSync(target)) {
    const url = 'https://arxiv.org/pdf/' + id + 'v1';
    const started = new Date().toISOString();
    const run = spawnSync('curl', ['-L', '-sS', '--max-time', '60', url], { maxBuffer: 50e6 });
    fs.writeFileSync(target, run.stdout || Buffer.alloc(0), { flag: 'wx' });
    fs.writeFileSync(target + '.request.json', JSON.stringify({ started, finished: new Date().toISOString(), url, exit: run.status, bytes: run.stdout?.length, pdf: run.stdout?.subarray(0, 5).toString() === '%PDF-', error: run.stderr?.toString() }, null, 2) + '\n', { flag: 'wx' });
    console.log(path.basename(target), run.status, run.stdout?.length);
  }
}
if (mode === 'abs-batch') {
  const ids = process.argv[4].split(',').map(id => id + 'v1');
  retrieve(process.argv[3], 'https://export.arxiv.org/api/query?' + new URLSearchParams({ id_list: ids.join(','), max_results: String(ids.length) }));
}
if (mode === 'current-signals') {
  const inputs = JSON.parse(fs.readFileSync(path.join(dir, 'REPAIR_PARSED_INPUTS_20261105.json')));
  const ids = [...new Set([...inputs.oldDates, ...inputs.newDates].map(x => x.arxiv_id).concat(['2511.04103', '2511.04406', '2511.04527']))].sort();
  for (let i = 0; i < ids.length; i += 100) {
    const batch = ids.slice(i, i + 100);
    retrieve('REPAIR_CURRENT_SIGNALS_' + i + '_20261105.atom', 'https://export.arxiv.org/api/query?' + new URLSearchParams({ id_list: batch.join(','), max_results: String(batch.length) }));
  }
}
if (mode === 'cores') {
  for (const id of process.argv[3].split(',')) {
    const name = 'REPAIR_CORE_' + id + 'v1_20261105.html';
    retrieve(name, 'https://arxiv.org/html/' + id + 'v1');
    const raw = fs.readFileSync(path.join(dir, name), 'utf8');
    if (raw.includes('ltx_document') && !fs.existsSync(path.join(dir, name + '.txt'))) {
      const run = spawnSync('/opt/homebrew/bin/python3', [path.join(dir, 'repair_inspect_20261105.py'), path.join(dir, name), '--save'], { encoding: 'utf8' });
      console.log(run.stdout, run.stderr);
    }
  }
}
if (mode === 'google-details') {
  const parsed = JSON.parse(fs.readFileSync(path.join(dir, 'REPAIR_PARSED_INPUTS_20261105.json')));
  for (let i = 0; i < parsed.googleEntries.length; i++) {
    const [url] = parsed.googleEntries[i];
    retrieve('REPAIR_GOOGLE_ITEM_' + String(i + 1).padStart(2, '0') + '_20261105.html', url);
  }
}
