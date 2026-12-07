import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';

const root = dirname(fileURLToPath(import.meta.url));
const hash = b => createHash('sha256').update(b).digest('hex');
function capture(name, url, options = {}) {
  const raw = join(root, `repair-${name}.raw`);
  if (existsSync(raw) && !process.argv.includes('--refresh')) return readFileSync(raw);
  const args = ['-L', '-sS', '--max-time', '45', '-o', raw, '-w', '%{http_code}', url];
  for (const [key, value] of Object.entries(options.headers || {})) args.push('-H', `${key}: ${value}`);
  if (options.body) args.push('-H', 'Content-Type: application/json', '--data-raw', JSON.stringify(options.body));
  const receipt = { url, checked: new Date().toISOString(), ...options };
  try { receipt.status = Number(execFileSync('curl', args, { encoding: 'utf8', timeout: 50000 })); }
  catch (e) { receipt.error = String(e); }
  const bytes = existsSync(raw) ? readFileSync(raw) : Buffer.alloc(0);
  Object.assign(receipt, { bytes: bytes.length, sha256: hash(bytes) });
  writeFileSync(join(root, `repair-${name}.request.json`), JSON.stringify(receipt, null, 2) + '\n');
  console.log(JSON.stringify({ name, status: receipt.status, bytes: bytes.length, error: receipt.error }));
  return bytes;
}

const groups = {
  language: ['language model', 'language models', 'LLM', 'LLMs', 'foundation model', 'foundation models', 'transformer', 'transformers', 'MoE', 'mixture of experts'],
  agent: ['agent', 'agents', 'agentic', 'tool use', 'tool calling', 'retrieval augmented', 'RAG', 'long context', 'memory'],
  multimodal: ['multimodal', 'multi modal', 'vision language', 'vision-language', 'world model', 'world models', 'VLA', 'diffusion', 'flow matching', 'generative model', 'generative models'],
  system: ['inference', 'serving', 'GPU', 'kernel', 'kernels', 'quantization', 'low precision', 'distributed training', 'parallel training', 'communication', 'scheduling', 'accelerator', 'accelerators'],
  learning: ['reinforcement learning', 'pretraining', 'pre-training', 'post-training', 'fine tuning', 'fine-tuning', 'reasoning', 'alignment', 'representation learning', 'optimization', 'optimisation'],
};
const mode = process.argv[2];
if (mode === 'discover') {
  for (const [group, terms] of Object.entries(groups)) {
    const clauses = terms.map(t => `titles.title:"${t}"`).join(' OR ');
    for (const field of ['registered', 'created']) {
      const q = `${field}:[2025-11-02T16:00:00Z TO 2025-11-03T15:59:59Z] AND (${clauses})`;
      let page = 1;
      while (true) {
        const u = new URL('https://api.datacite.org/dois');
        u.searchParams.set('client-id', 'arxiv.content');
        u.searchParams.set('query', q);
        u.searchParams.set('page[size]', '100');
        u.searchParams.set('page[number]', String(page));
        const body = capture(`dc-${group}-${field}-p${page}`, u.href);
        let j;
        try { j = JSON.parse(body); } catch { break; }
        console.log(JSON.stringify({ group, field, page, meta: j.meta, next: j.links?.next || null }));
        if (!j.links?.next) break;
        page++;
      }
    }
  }
} else if (mode === 'controls') {
  for (const term of ['language model', 'language models', 'world model', 'world models', 'transformer', 'transformers', 'agent', 'agents']) {
    const u = new URL('https://api.datacite.org/dois');
    u.searchParams.set('client-id', 'arxiv.content');
    u.searchParams.set('query', `registered:[2025-11-02T16:00:00Z TO 2025-11-03T15:59:59Z] AND titles.title:"${term}"`);
    u.searchParams.set('page[size]', '100');
    const j = JSON.parse(capture(`control-${term.replaceAll(' ', '-')}`, u.href));
    console.log(JSON.stringify({ term, total: j.meta?.total, ids: j.data?.map(d => d.id), next: j.links?.next || null }));
  }
} else if (mode === 'titles') {
  for (const cat of ['cs.CL', 'cs.LG', 'cs.DC', 'cs.AI', 'cs.CV', 'cs.RO', 'cs.AR', 'cs.PL', 'cs.OS', 'cs.PF', 'cs.IR', 'cs.MA']) {
    const first = capture(`titles-${cat}-oct-first`, `https://arxiv.org/list/${cat}/2025-10?skip=0&show=25`).toString();
    const total = Number(first.match(/Total of ([\d,]+) entries/i)?.[1].replaceAll(',', '') || 0);
    if (total > 25) {
      const skip = Math.max(0, total - 25);
      capture(`titles-${cat}-oct-last25`, `https://arxiv.org/list/${cat}/2025-10?skip=${skip}&show=25`);
      console.log(JSON.stringify({ cat, total, lastSkip: skip, stop: 'last 25 titles only; not whole-month abstract queue' }));
    }
  }
} else if (mode === 'dc-batch') {
  for (const id of process.argv.slice(3)) {
    capture(`dc-exact-${id}`, `https://api.datacite.org/dois/10.48550/arxiv.${id}`);
  }
} else if (mode === 'core-batch') {
  for (const id of process.argv.slice(3)) {
    capture(`html-${id}-v1`, `https://arxiv.org/html/${id}v1`);
  }
} else if (mode === 'batch') {
  for (const id of process.argv.slice(3)) {
    capture(`abs-${id}-v1`, `https://arxiv.org/abs/${id}v1`);
  }
} else if (mode === 'fetch') {
  capture(process.argv[3], process.argv[4], process.argv[5] ? JSON.parse(process.argv[5]) : {});
}
