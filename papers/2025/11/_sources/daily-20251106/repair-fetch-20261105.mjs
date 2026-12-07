import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const root = path.dirname(fileURLToPath(import.meta.url));
async function get(name, url, options = {}) {
  const target = path.join(root, name + '.raw');
  if (fs.existsSync(target)) return fs.readFileSync(target, 'utf8');
  const receipt = { url, method: options.method || 'GET', headers: options.headers || {}, body: options.body, checked: new Date().toISOString() };
  let body = '';
  try {
    const r = await fetch(url, { ...options, signal: AbortSignal.timeout(25000) });
    body = await r.text();
    Object.assign(receipt, { status: r.status, finalUrl: r.url, bytes: Buffer.byteLength(body) });
    fs.writeFileSync(target, body, { flag: 'wx' });
  } catch (e) { receipt.error = String(e); }
  fs.writeFileSync(path.join(root, name + '.request.json'), JSON.stringify(receipt, null, 2), { flag: 'wx' });
  console.log(name, receipt.status || receipt.error, receipt.bytes || 0);
  return body;
}
await get('repair-arxiv-rules-2025', 'https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md');
await get('repair-datacite-definitions', 'https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api.md');
const themes = '("language model" OR "language models" OR "foundation model" OR "foundation models" OR "vision-language" OR "world model" OR "world models" OR "diffusion" OR "transformer" OR "VLA" OR "GPU" OR "distributed training" OR "inference" OR "RAG" OR "tool calling" OR "agent" OR "agents" OR "mixture of experts" OR "state space")';
const query = 'registered:[2025-11-04T16:00:00Z TO 2025-11-05T15:59:59Z] AND ' + themes;
const whole = new URL('https://api.datacite.org/dois');
whole.search = new URLSearchParams({ 'client-id': 'arxiv.content', query, 'page[size]': '1000', 'page[number]': '1' });
await get('repair-discovery-stable', whole.href);
await get('repair-hunyuan-zh-all', 'https://api.hunyuan.tencent.com/api/blog/publicList', { method: 'POST', headers: { 'content-type': 'application/json', 'accept-language': 'zh' }, body: JSON.stringify({ pageNum: 1, pageSize: 100, renderType: 0 }) });
await get('repair-google-pubs-p1', 'https://research.google/pubs/?category=2025&search=language%20model');
for (const [name, term, id] of [['singular', 'language model', '2511.02197'], ['plural', 'language models', '2511.02197'], ['agent-singular', 'agent', '2511.02230'], ['agent-plural', 'agents', '2511.02208'], ['synonym', 'KV cache', '2511.02230']]) {
  const u = new URL('https://api.datacite.org/dois');
  u.search = new URLSearchParams({ 'client-id': 'arxiv.content', query: 'doi:10.48550/arxiv.' + id + ' AND "' + term + '"', 'page[size]': '10' });
  await get('repair-control-' + name, u.href);
}
for (let page = 1; page <= 5; page++) {
  const u = new URL('https://api.datacite.org/dois');
  u.search = new URLSearchParams({ 'client-id': 'arxiv.content', query, 'page[size]': '100', 'page[number]': String(page), sort: 'registered' });
  const raw = await get('repair-discovery-p' + page, u.href);
  let j; try { j = JSON.parse(raw); } catch { break; }
  console.log('discovery', page, 'total', j.meta?.total, 'rows', j.data?.length, 'next', j.links?.next);
  if (!j.links?.next || !j.data?.length) break;
}
const ids = new Set();
for (const name of ['SUP_ARXIV_MODEL_20261013.atom', 'SUP_ARXIV_SYSTEM_20261013.atom', 'SUP_ARXIV_MONTH_RELATED_20261013.atom']) {
  const xml = fs.readFileSync(path.join(root, name), 'utf8');
  for (const m of xml.matchAll(/<id>https?:\/\/arxiv.org\/abs\/(\d{4}\.\d{4,5})v\d+<\/id>/g)) ids.add(m[1]);
}
for (const id of ['2511.01884', '2511.02833', '2511.03675', '2511.02778', '2511.01937', '2510.25616']) ids.add(id);
for (const id of ids) {
  const old = path.join(root, 'datacite-' + id.split('.')[1] + '.json');
  if (fs.existsSync(old)) continue;
  await get('repair-doi-' + id, 'https://api.datacite.org/dois/10.48550/arXiv.' + id);
}
console.log('exact identities', ids.size);
await get('repair-google-js', 'https://research.google/gr/static/js/googleresearch.js?id=2c4aafebc784bd73ac97d684da739c10');
for (const page of [2, 3]) await get('repair-google-pubs-p' + page, 'https://research.google/pubs/?category=2025&search=language%20model&page=' + page);
for (const id of ['2511.02168', '2511.02778', '2511.02833', '2511.02230', '2511.02302', '2511.02371', ...'02162 02182 02197 02200 02213 02215 02219 02234 02239 02243 02280 02285 02303 02309 02347 02356 02358 02360 02364 02367 02376 02208 02241 02246 02248 02269 02304 02043 02132 02237 02225 02091 02077 02083 02424'.split(' ').map(x => '2511.' + x)]) {
  await get('repair-html-' + id + 'v1', 'https://arxiv.org/html/' + id + 'v1');
}
await get('repair-arxiv-advanced', 'https://arxiv.org/search/advanced');
for (const id of ['m276fke38H', 'E0cjqfM55C', 'N5M6tMtthm', 'gf29u4yLcK']) {
  await get('repair-forum-' + id, 'https://api2.openreview.net/notes?id=' + id);
}
await get('repair-grace-readme', 'https://raw.githubusercontent.com/abhishekpanigrahi1996/GRACE/main/README.md');
for (const id of ['2511.02062', '2511.01912', '2511.02748', '2511.02427']) {
  await get('repair-html-' + id + 'v1', 'https://arxiv.org/html/' + id + 'v1');
}
await get('repair-abs-2511.02795', 'https://arxiv.org/abs/2511.02795v1');
for (const id of ['2511.02108', '2511.02352', '2511.01918']) {
  await get('repair-html-' + id + 'v1', 'https://arxiv.org/html/' + id + 'v1');
}
await get('repair-date-list-cl-p1', 'https://arxiv.org/list/cs.CL/2025-11?skip=0&show=2000');
await get('repair-date-list-lg-p2', 'https://arxiv.org/list/cs.LG/2025-11?skip=2000&show=2000');
await get('repair-date-list-lg-p1', 'https://arxiv.org/list/cs.LG/2025-11?skip=0&show=2000');
await get('repair-forum-f4GtuI2blh', 'https://api2.openreview.net/notes?id=f4GtuI2blh');
for (const id of ['bzxlOyjWbU', 'pNuj4yTsRb', 'a3ESrzK5S6', 'SVI1ZnmFmx']) {
  await get('repair-forum-' + id, 'https://api2.openreview.net/notes?id=' + id);
}
await get('repair-mva-crossref', 'https://api.crossref.org/works/10.1109/ICIP51287.2024.10648200');
await get('repair-edge-crossref', 'https://api.crossref.org/works/10.1109/IISWC66894.2025.00018');
await get('repair-mva-conference', 'https://cmsworkshops.com/ICIP2024/view_paper.php?PaperNum=1796&bare=1');
await get('repair-frugal-project', 'https://mbzuai-paris.github.io/Frugal-Thinking/');
const evidenceIds = '02754 02530 02415 02283 02183 02463 02620 02749 02805 02757 02626 02776 02687 02734 02627 02015 02192 02605 02399 02580 02044 02607 02623 02767 02650 02589 02832 02823 02793 02791 02779 02762 02755 02712 02711 02681 02651 02647 02534 02504 02454 02331 02094 02419 02576 02830 02785 02797 02685 02113 02478 02462';
for (const id of evidenceIds.split(' ')) {
  await get('repair-html-2511.' + id + 'v1', 'https://arxiv.org/html/2511.' + id + 'v1');
}
await get('repair-margin-acl', 'https://aclanthology.org/2025.findings-acl.1246/');
await get('repair-subtraction-cispa', 'https://cispa.de/en/research/publications/105015-can-llms-subtract-numbers-');
await get('repair-sd-crossref', 'https://api.crossref.org/works/10.1109/MCSoC67473.2025.00120');
await get('repair-forum-2S7VgHrx20', 'https://api2.openreview.net/notes?id=2S7VgHrx20');
await get('repair-kcmp-readme', 'https://raw.githubusercontent.com/spmede/KCMP/main/README.md');
await get('repair-ig-readme', 'https://raw.githubusercontent.com/ictnlp/IG-Pruning/main/README.md');
for (const [name, title] of [
  ['curriculum', 'Curriculum Design for Trajectory-Constrained Agent: Compressing Chain-of-Thought Tokens in LLMs'],
  ['kcmp', 'Black-Box Membership Inference Attack for LVLMs via Prior Knowledge-Calibrated Memory Probing'],
]) {
  const u = new URL('https://api2.openreview.net/notes');
  u.search = new URLSearchParams({ 'content.title': title, limit: '5' });
  await get('repair-forum-title-' + name, u.href);
}
for (const [name, repo] of [['kcmp', 'spmede/KCMP'], ['ig', 'ictnlp/IG-Pruning']]) {
  const raw = await get('repair-' + name + '-repo', 'https://api.github.com/repos/' + repo);
  let info; try { info = JSON.parse(raw); } catch { continue; }
  if (info.default_branch) await get('repair-' + name + '-readme-' + info.default_branch,
    'https://raw.githubusercontent.com/' + repo + '/' + info.default_branch + '/README.md');
  await get('repair-' + name + '-readme-api', 'https://api.github.com/repos/' + repo + '/readme');
}
for (const id of ['2025.findings-emnlp.485', '2025.emnlp-main.537', '2025.findings-emnlp.701', '2025.babylm-main.14', '2025.rocling-main.6']) {
  await get('repair-acl-crossref-' + id, 'https://api.crossref.org/works/10.18653/v1/' + id);
}
for (const id of '02530 02183 02463 02749 01937 02872 07445 11612 01950 01914 01894 01915 01918 02795 01934'.split(' ')) {
  await get('repair-current-2511.' + id, 'https://arxiv.org/abs/2511.' + id);
}
await get('repair-qai-crossref', 'https://api.crossref.org/works/10.1109/QAI63978.2025.00036');
await get('repair-fate-news', 'https://frenzymath.com/news/news-fate/');
await get('repair-fate-report', 'https://frenzymath.com/blog/fate/');
await get('repair-echo-author-post', 'https://www.linkedin.com/posts/abi-prasanth-53818121b_airesearch-machinelearning-deeplearning-activity-7391747483422547968--xTY');
for (const id of '01950 01914 01894 01915 02872'.split(' ')) {
  await get('repair-date-html-2511.' + id + 'v1', 'https://arxiv.org/html/2511.' + id + 'v1');
}
await get('repair-ifly-project', 'https://xuwenjie401.github.io/iFlyBot-VLA.github.io/');
await get('repair-echo-readme', 'https://api.github.com/repos/Abitsfhuusrtyt/ECHO-LSTM/readme');
await get('repair-echo-author-article', 'https://www.linkedin.com/pulse/beyond-transformers-meet-echolstm-ai-learns-from-its-own-abi-prasanth-uxyuc');
await get('repair-chart-aliyun-release', 'https://ue.aliyun.com/news/20250904');
await get('repair-chart-forum-BLJVkYu1rT', 'https://api2.openreview.net/notes?id=BLJVkYu1rT');
await get('repair-chart-forum-page', 'https://openreview.net/forum?id=BLJVkYu1rT');
await get('repair-toolzero-author', 'https://zeng-yirong.github.io/en/');
await get('repair-frugal-readme-api', 'https://api.github.com/repos/MBZUAI-Paris/Frugal-AI/readme');
await get('repair-current-2511.02757', 'https://arxiv.org/abs/2511.02757');
for (const id of ['02091', '02083']) await get('repair-current-2511.' + id, 'https://arxiv.org/abs/2511.' + id);
await get('repair-frugal-thinking-readme-api', 'https://api.github.com/repos/MBZUAI-Paris/Frugal-Thinking/readme');
await get('repair-frugal-thinking-releases', 'https://api.github.com/repos/MBZUAI-Paris/Frugal-Thinking/releases?per_page=10');
await get('repair-current-2511.02424', 'https://arxiv.org/abs/2511.02424');
await get('repair-frugal-model-card', 'https://huggingface.co/MBZUAI-Paris/Frugal-Thinking-4B/raw/main/README.md');
await get('repair-fate-eval-readme-api', 'https://api.github.com/repos/frenzymath/FATE-Eval/readme');
await get('repair-fate-eval-releases', 'https://api.github.com/repos/frenzymath/FATE-Eval/releases?per_page=10');
await get('repair-current-2511.02734', 'https://arxiv.org/abs/2511.02734');
for (const id of ['02776', '02620', '02805', '02626', '02791', '02779', '02650', '02651', '02681', '02830']) {
  await get('repair-current-2511.' + id, 'https://arxiv.org/abs/2511.' + id);
}
await get('repair-current-2511.02687', 'https://arxiv.org/abs/2511.02687');
await get('repair-current-2511.02711', 'https://arxiv.org/abs/2511.02711');
await get('repair-current-2511.02712', 'https://arxiv.org/abs/2511.02712');
await get('repair-videmo-project', 'https://zzcheng.top/VidEmo/');
await get('repair-videmo-author-news', 'https://zzcheng.top/news/');
await get('repair-videmo-title-notes', 'https://api2.openreview.net/notes?content.title=VidEmo%3A%20Affective-Tree%20Reasoning%20for%20Emotion-Centric%20Video%20Foundation%20Models&limit=10');
await get('repair-videmo-proceedings', 'https://proceedings.nips.cc/paper_files/paper/2025/hash/74512f3c5831ea3fbd04984cb1a2d29d-Abstract-Conference.html');
await get('repair-videmo-forum-notes', 'https://api2.openreview.net/notes?id=x8lg9aihwl');
await get('repair-videmo-forum-page', 'https://openreview.net/forum?id=x8lg9aihwl');
await get('repair-videmo-readme-api', 'https://api.github.com/repos/KlingTeam/VidEmo/readme');
await get('repair-videmo-event', 'https://neurips.cc/virtual/2025/loc/san-diego/poster/115267');
await get('repair-current-2511.02685', 'https://arxiv.org/abs/2511.02685');
await get('repair-current-2511.02113', 'https://arxiv.org/abs/2511.02113');
await get('repair-current-2511.02576', 'https://arxiv.org/abs/2511.02576');
for (const id of ['02462', '02478', '02454']) await get('repair-current-2511.' + id, 'https://arxiv.org/abs/2511.' + id);
await get('repair-kao-crossref', 'https://api.crossref.org/works/10.1109/TGRS.2025.3621738');
await get('repair-kao-project', 'https://kaopanboonyuen.github.io/KAO/');
await get('repair-kao-readme-api', 'https://api.github.com/repos/kaopanboonyuen/KAO/readme');
await get('repair-kao-publisher-page', 'https://ieeexplore.ieee.org/document/11204656');
await get('repair-kao-main-commit', 'https://api.github.com/repos/kaopanboonyuen/KAO/commits/main');
await get('repair-kao-model-api', 'https://api.github.com/repos/kaopanboonyuen/KAO/contents/kao/model.py');
await get('repair-kao-diffusion-api', 'https://api.github.com/repos/kaopanboonyuen/KAO/contents/kao/diffusion.py');
await get('repair-kao-model-history', 'https://api.github.com/repos/kaopanboonyuen/KAO/commits?path=kao/model.py&per_page=5');
for (const id of ['02580', '02607']) await get('repair-current-2511.' + id, 'https://arxiv.org/abs/2511.' + id);
for (const id of ['02162', '02215', '02219']) await get('repair-current-2511.' + id, 'https://arxiv.org/abs/2511.' + id);
await get('repair-assembly-proceedings', 'https://proceedings.neurips.cc/paper_files/paper/2025/hash/e7d712cef7adb2c0d3917b3b9c09cfcd-Abstract-Creative_AI_Track.html');
await get('repair-assembly-forum-notes', 'https://api2.openreview.net/notes?id=ccZIywkwrn');
await get('repair-assembly-forum-page', 'https://openreview.net/forum?id=ccZIywkwrn');
await get('repair-assembly-author', 'https://alexanderhtetkyaw.com/');
await get('repair-tabdsr-acl', 'https://aclanthology.org/2025.findings-emnlp.169/');
await get('repair-tabdsr-crossref', 'https://api.crossref.org/works/10.18653/v1/2025.findings-emnlp.169');
await get('repair-tabdsr-readme-api', 'https://api.github.com/repos/arnodjiang/TabDSR/readme');
await get('repair-assembly-old-abs', 'https://arxiv.org/abs/2504.19131');
await get('repair-assembly-april-author-story', 'https://news.mit.edu/2025/alexander-htet-kyaw-merging-design-computer-science-in-creative-ways-0428');
await get('repair-assembly-old-html-v1', 'https://arxiv.org/html/2504.19131v1');
for (const id of ['02627', '02589']) await get('repair-current-2511.' + id, 'https://arxiv.org/abs/2511.' + id);
for (const id of ['02248', '02269', '02347']) await get('repair-current-2511.' + id, 'https://arxiv.org/abs/2511.' + id);
await get('repair-ltd-proceedings', 'https://papers.neurips.cc/paper_files/paper/2025/hash/36d4b4c04d07974fe7d455d62783ac22-Abstract-Datasets_and_Benchmarks_Track.html');
await get('repair-ltd-forum-notes', 'https://api2.openreview.net/notes?id=TG5rvKyEbu');
await get('repair-ltd-forum-page', 'https://openreview.net/forum?id=TG5rvKyEbu');
await get('repair-ltd-readme-api', 'https://api.github.com/repos/walktaster/LTD-Bench/readme');
await get('repair-whisper-cgla-crossref', 'https://api.crossref.org/works/10.1109/CANDAR68384.2025.00018');
await get('repair-whisper-cgla-award', 'https://lenzo.com/blog/candar2025');
await get('repair-whisper-cgla-conference', 'https://is-candar.org/candar25/awards');
await get('repair-current-2511.02243', 'https://arxiv.org/abs/2511.02243');
for (const id of ['02358', '02360']) await get('repair-current-2511.' + id, 'https://arxiv.org/abs/2511.' + id);
await get('repair-msolomon-workshop', 'https://mmgensr-cikm25.github.io/');
await get('repair-cocova-current-html', 'https://arxiv.org/html/2511.02360v4');
await get('repair-current-2511.02364', 'https://arxiv.org/abs/2511.02364');
await get('repair-current-2511.02367', 'https://arxiv.org/abs/2511.02367');
for (const id of ['02356', '02304']) await get('repair-current-2511.' + id, 'https://arxiv.org/abs/2511.' + id);
for (const id of ['02192', '02605', '02832', '02823']) await get('repair-current-2511.' + id, 'https://arxiv.org/abs/2511.' + id);
await get('repair-twist2-project', 'https://twist-data.github.io/');
await get('repair-shield-repo', 'https://api.github.com/repos/sacktock/Adaptive_GR-1-_Shielding');
await get('repair-shield-tree', 'https://api.github.com/repos/sacktock/Adaptive_GR-1-_Shielding/git/trees/HEAD?recursive=1');
for (const [name, file] of [['readme','README.md'],['controller','shield/controller_shield.py'],['adaptive','shield/adaptive_controller_shield.py'],['repair','shield/repair_specification.py'],['seaquest','wrappers/seaquest_shields.py'],['minepump','wrappers/minepump_shields.py']]) await get('repair-shield-' + name, 'https://raw.githubusercontent.com/sacktock/Adaptive_GR-1-_Shielding/c74f3c4127f6fbad7610372dc48ff467873f2a06/' + file);
await get('repair-current-2511.02022', 'https://arxiv.org/abs/2511.02022');
await get('repair-html-2511.02022v1', 'https://arxiv.org/html/2511.02022v1');
