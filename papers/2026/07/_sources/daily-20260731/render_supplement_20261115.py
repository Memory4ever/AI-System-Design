"""Read-only composition: emit an apply_patch patch, never write report files."""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import collections
import difflib
import gzip
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[5]
SRC = ROOT / 'papers/2026/07/_sources/daily-20260731'
REPORT = ROOT / 'papers/2026/07/31/README.md'
baseline = (SRC / 'baseline-before-supplement-20261115.md').read_text()
old = REPORT.read_text()
evidence = (SRC / 'EVIDENCE_20261115.md').read_text()
screen = (SRC / 'SUPPLEMENT_20261115.md').read_text()
source = (SRC / 'SOURCES_20261115.md').read_text()
review = (SRC / 'REVIEW_20261115.md').read_text()
assert 'R56' in review and 'DAY' in review
names = {}
ns = {'a': 'http://www.w3.org/2005/Atom'}
for f in SRC.glob('RAW_exactAB_*_20261115.gz'):
    doc = ET.fromstring(gzip.decompress(f.read_bytes()))
    for ent in doc.findall('a:entry', ns):
        pid = re.search(r'2607\.\d{5}', ent.findtext('a:id', '', ns))
        if pid:
            names[pid[0]] = ' '.join(ent.findtext('a:title', '', ns).split())
reasons = {m[1]: m[4] for m in re.finditer(r'^\| (2607\.\d{5})v1 \| (.*?) \| (.*?) \| (.*?) \|$', screen, re.M)}

# Adopted contributions, narrowed where the original abstract-level claim did not survive.
overrides = {
1: '同checkpoint跨embodiment与分层安全评价；card不授物理安全证书',
3: 'replay文本producer与进入时钟影响能力/行为保持，后续良性SFT仍可擦对齐',
5: 'prefill cached-V干预的层级遵从/能力代价，非外部权限实施',
7: '逐agent边缘正常不排共同依赖；独立共享draw与有限LLM审计反侧',
8: '冻结prior的HDR分布guidance与质量/饱和代价，不是首创energy guidance',
10: '真实incident构建任务分safe-success/reckless-solve；judge一致性不等外部真值',
14: '有限环境coverage/intervention对照；隔离未闭混合分布与计数理论保证',
18: '54学生受控agent编辑/chat比较：任务完成不保证脱离agent后的理解',
19: 'graded trait measurement profile与词汇替代解释，非人格因果识别',
22: 'per-request pair词表的序长/投影取舍，数学双射不保证有限网络同分布',
24: '层级奖励与stage/token credit的局部组件对照，AST不等语义正确性',
26: 'runtime recurrent state与检索子问题依赖图配合；reader分别DPO的有限取舍',
30: '描述正确与联合安全rubric分责；250场景变体非3000独立事故',
32: '多shot conditioning/attention/解码路由的局部配方，非逐token FFN跨shot新因果',
35: '同panel语音/neutral对照暴露韵律安全差异，预算与voice混杂保留',
38: '具体能耗估算器待核；流量方程与独立计量不足，中心暂缓',
40: 'SGFlow重要修订：新增Gaussian反例/PDE端点修正及实质评价变化；不重复旧机制评分',
41: '7通道contact-flow控制的局部world rollout；真机为先预测后open-loop执行',
44: '视觉block PEFT中心计算图缺少text-loss梯度路径，架构有效性暂缓',
46: '冻结consumer下isolated edit credit与guard-set均值评价，非持久安全commit',
47: '跨scale selective参数注入的有限经验迁移，非方向唯一因果证明',
48: '合成用户history上下文的歧义/澄清测量，非真实persistent memory优劣',
50: 'layout/consumer/记忆增长分责，search成本不代理answer质量',
51: '诊断/候选筛选/validation guard接纳的局部配方与选择偏差',
53: 'noise anchoring与mid-generation视觉修正配方，非严格分布不变/低费保证',
54: '同shape neuron-swap的经验活动取舍；精确稀疏law与KV能耗未获证',
57: '有界multiscale state/chunk接口与streaming生成，未披净部署预算',
61: '短SF3 rollout中显式state/visual双分支监督，不授mechanics保证',
62: '固定native memory state与训练/写入接口；gold evidence协议非开放长期stream',
63: '有限跨model relation probe；按表纠正文相反的lexical/context结论',
65: '固定generator下path-independence与commute条件分类，非必要最优架构',
67: 'alert/silent intrusion与检测/计划完整性分验；计划不是真实修复',
68: '训练action-privileged簇监督router、推理只observation的局部对照',
70: '响应后prefix预测后续有限turn风险；leadtime/FAR与测量分母分责',
72: 'first-choice既有证据利用不等主动采新证据，非已识别Thompson机制',
73: '已植入trigger集合中的白箱曲率/恢复诊断，不授未知模型通用判毒',
74: 'Gaussian条件affine denoiser的moment信号与matrix-free近似，不授全分布一致',
75: '联合halting/cloud策略校准中心待核：p值尾向、joint rollout与计数单位未闭',
77: 'prior-direction可解码/可编辑与唯一有效性分离；v1已有permuted反侧',
79: '同evidence换问题目标成对readout，线性可解码不等自然生成使用',
83: '互补概率一致性诊断；signed Skew不识别optimism方向或真实基率校准',
84: 'reward/dynamics不变假设下symmetry replay取舍，非任意机器人安全增强',
85: 'VLA latent velocity残差与failure-triggered干预；重用校准不授部署安全证书',
88: 'known-CVE正例检测与人工triage费用分责，不估真实FP或语言因果',
89: '有限video rank诊断/regularizer，数据量与steps未分离不授更多数据无效定理',
93: 'optimization checkpoint tempering与经验mixing诊断，不授全mode平衡证书',
94: '安全/task teacher来源路由与格式约束修复，Alg1不证on-policy覆盖',
98: 'latent action mean一致性辅助监督；variance未用于部署或校准不确定性',
102: '开放dense/late-interaction数据配方，预算/temperature不同非纯架构因果',
106: 'δ>0 heatflow下MMSE增长与schedule/KL分账，须外部moment/score误差量',
108: '作者实际Copilot .env访问反证：配置意图不等实际tool-effect强制边界',
109: '固定padded slots的continuous presence接口，非无限计数或factorization表达力定理',
111: 'train-only附加feature loss与不变deploy graph局部对照，不授blindmask隔离',
112: 'BEV support/source-indexed teacher surrogate与point flow分工，非精确OT',
113: '去TL图metric坐标、视觉grounding与大K coverage分责，不是deploy top1',
114: '架构/行为可执行检查作为持续反馈；同LLM生成不等独立完备oracle',
115: 'task示范自收集/复用/离线policy整合与回退，非无预训或无人reset',
116: '静态role-query/graph接口与风险测量边界，不授校准/因果传播保证',
118: 'AI进入ideation/refinement阶段改变metaphor pool与个人评分，非普遍创新律',
119: '固定shot参数化与几何优化分工，碰撞/遮挡取舍及全链费用保留',
120: 'move选择/steering实现/response validity分责，只controller增量state',
122: 'reference相关性、bucket重复与adaptive评估终止取舍，不授anytime误差证书',
123: '同restart/polish预算及fresh failure-selection控制界定learned component有效域',
}
deep = {1,3,4,5,7,10,11,14,17,27,30,34,35,39,40,42,54,55,56,60,63,67,69,70,73,75,77,78,85,86,88,92,94,108,111,116,123}
items = []
for m in re.finditer(r'^## E(\d+) \[(.*?)\]\((.*?)\)\n(.*?)(?=^## |\Z)', evidence, re.M | re.S):
    eid, short, url, body = m.groups()
    eid = int(eid)
    if eid in (9,80):
        continue
    pid = re.search(r'2607\.\d{5}', url)
    title = names.get(pid[0], short) if pid else short
    title = title.replace('|', '\\|')
    score = re.search(r'(\d)\+(\d)\+(\d)=(\d)', body)
    assert score, eid
    disposition = '整合' if eid in (3,11) else '已有覆盖' if eid in (1,4) else '暂缓' if eid in (38,44,75) else '仅报告'
    contribution = overrides.get(eid, reasons.get(pid[0], '') if pid else '')
    assert contribution, (eid, title)
    if eid == 11:
        body = body.split('Books差额待核：')[0] + '\n\nBooks：已实际整合 `INFER-TENSORRT-LLM` [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)，reduction-order后/有限浮点段前单自然段与本人末注。新增实际alignment identity可切换有效reduction class，不重普通归约原则；R14 PRE/root窄位→actual SAVE 2026-11-15T01:30:14+08、1119875B、SHA f6be9c98d378f7a0ff86c2bf59dc80c6309992c8f492a0932a6b80acfc759ccc→完整变化自读→same sole R16 actualPOST通过，逆移差额精确恢复落前SHA，写位已释放。\n'
    body = body.replace('../../../../../books/', '../../../../books/')
    body = body.replace('</think>', '`</think>`')
    body = re.sub(r'Books拟(?:仅报告|Only)[：:]?', 'Books：仅报告，', body)
    body = body.replace('Books拟NC：', 'Books：已有覆盖，')
    body = body.replace('Books已整合：', 'Books：整合，')
    # Historical source-layer prose is retained in EVIDENCE, not reintroduced as pending actions.
    body = body.replace('Books拟Only', 'Books：仅报告')
    body = body.replace('Books拟仅报告', 'Books：仅报告')
    body = body.replace('Books拟暂缓', 'Books：暂缓')
    body = body.replace('Books拟NC', 'Books：已有覆盖')
    if disposition == '仅报告' and 'Books' not in body:
        body += '\nBooks：仅报告，采用上述限定局部证据，不改变长期owner论点。\n'
    items.append((eid,title,url,body.strip(),score.groups(),disposition,contribution))
assert len(items) == 121
assert collections.Counter(x[5] for x in items) == {'仅报告':114,'整合':2,'已有覆盖':2,'暂缓':3}
assert collections.Counter(int(x[4][3]) for x in items) == {5:55,6:66}

oldrows = [x for x in baseline.split('## 3. 候选与判断\n')[1].split('## 4. 证据与知识整合\n')[0].splitlines() if x.startswith('| [')]
assert len(oldrows) == 33
old4 = baseline[baseline.index('## 4. 证据与知识整合\n'):baseline.index('## 5. 缺口与下一步\n')]
assert old4 in old
stamp = datetime.now(ZoneInfo('Asia/Shanghai')).isoformat(timespec='seconds')
header = f'''# Daily Research — 2026-07-31

**规范：** V3
**窗口：** 2026-07-30T09:00:00+08:00 ～ 2026-07-31T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** {stamp}
**窗口说明：** 用户授权只补遗漏，旧33完整行、日期、评分、URL、小时窗及整个旧§4保持；旧完成声明只对应历史范围，不替代本次验收。
**补充窗口：** 2026-07-30 ～ 2026-07-30
**冻结候选日期：** [补查前原档案](../_sources/daily-20260731/baseline-before-supplement-20261115.md)

## 1. 结论

本次新增121唯一家族（120 arXiv＋Gemini Robotics2官方1），并非121项全部宣传获证：114仅报告、2具体已有覆盖、2实际整合、3中心争议暂缓。证据路由为55项5分/66项6分；其中SGFlow重要修订的6只作该唯一family已验审阅依据，表不重复评分，实际120新评分为55项5/65项6。先标准必要审阅，安全/纠错/重要修订/真实owner差额仅深入受影响域，不默认全文/全部证明/版本或附件。旧33家族/原24整合与9覆盖及整个旧证据块保留，当前表总154；旧599/84与旧小时公告范围只属历史统计，不并入新增自然日漏斗。

新增长期差额只有两处：Ch29把replay文本producer与进入时钟加入能力/行为保持验收；Ch49把实际route-block alignment identity可切换有效归约schedule加入数值身份。两处均经同一独立reader完整PRE、真实SAVE/自读与actualPOST，窄位已释放。其余限定模型/任务/评价与成本事实具体留档，不为制造Books差额追加；两个NC指向已有实际论点而非主题相似。能耗估算器、视觉PEFT梯度路径、联合halting/cloud校准的三中心争议不进入正面采用。

211唯一完整arXiv题摘＝166潜P/45N。潜P去33个已有有效同事件、3更早同core、10日期资格未定后为120；不以宽NAV、分类或已下载正文冒逐项审阅。日期组合逐项保原字段；SGFlow只当窗重要修订，不重复旧方法评分。十四来源按主题/实际分页有界处理，三历史来源片与十资格家族隔离；这不是全网无遗漏。普通扫描、筛选、证据、日期动作、Books待写/待POST与held均0。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
'''
source_rows = []
for row in source.splitlines():
    if not row.startswith('| SRC-'):
        continue
    cols = [x.strip() for x in row.strip('|').split('|')]
    assert len(cols) == 3, cols
    name, scope, result = cols
    status = '受阻' if 'HUNYUAN' in name or 'Pubs保留片' in name or name == 'SRC-MINIMAX' else '已检查'
    if 'Pubs保留片' in name:
        index = next(i for i,x in enumerate(source_rows) if x.startswith('| SRC-GOOGLE-AI |'))
        prior = [x.strip() for x in source_rows[index].strip('|').split('|')]
        source_rows[index] = f'| SRC-GOOGLE-AI | {prior[1]}<br>Pubs独立保留片：{scope} | 受阻 | {prior[3]}<br>{result} |'
        continue
    if name == 'SRC-ARXIV':
        result = '211唯一完整v1题摘/166潜P45N，日期/版本与DUP等分流已闭；三更早同core与十资格隔离见§5，不把本窗组合日期等同全球首公开。current cue只触发具名定点域，不回灌current摘要。'
    if 'HUNYUAN' in name:
        scope = scope.replace('../daily-20260705/', '../_sources/daily-20260705/')
    source_rows.append(f'| {name} | {scope} | {status} | {result} |')
header += '\n'.join(source_rows)
header += '''

原件与逐入口停止见[实际来源记录](../_sources/daily-20260731/SOURCES_20261115.md)。表外/按需恢复：[官方DataCite DOI](https://api.datacite.org/dois)、[OpenReview](https://openreview.net/)、[ICLR正式出版](https://proceedings.iclr.cc/)、作者具名GitHub/release/Pages及TScIT45出版正文，仅恢复具体身份/日期/受影响版本，不开展全站扫描。OpenReview三具名早稿verification/403不解challenge或绕行；独立出版社/artifact只支持自身。arXiv四主题346及分类11489/与DC窗交424都仅NAV，不作候选/逐项closure分母；完整筛选与分层N复核范围见[SUPPLEMENT](../_sources/daily-20260731/SUPPLEMENT_20261115.md)，日期原字段/联合推断见[DATE](../_sources/daily-20260731/DATE_ENVELOPES_20261115.md)。

## 3. 候选与判断

前33完整行按授权冻结在原小时窗，不重列其重复事件或搬日期。随后新增121仅按Jul30北京时间自然日；公开日为直接原发布或可复查联合约束，不把submitted/registered单字段改名为实际发布时间。日期资格不明者在§5，不先列确定候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
'''
header += '\n'.join(oldrows) + '\n'
for eid,title,url,body,score,disposition,contribution in items:
    judgment = '争议' if disposition == '暂缓' else '深入完成' if eid in deep else '标准完成'
    if eid == 1:
        book = '已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)独立controller/safety验收'
    elif eid == 4:
        book = '已有覆盖：MODEL-TRANSFORMER-LAYER，[Ch17](../../../../books/part-02-model/17-transformer-layer.md)Parameter/Execution Depth分责'
    elif eid == 3:
        book = '整合：TRAIN-SFT，[Ch29](../../../../books/part-04-training-system/29-sft.md#catastrophic-forgetting-与能力回退)producer/时钟段，R11 actualPOST'
    elif eid == 11:
        book = '整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)reduction-order后单段，R16 actualPOST'
    elif disposition == '暂缓':
        book = '暂缓：中心依赖未闭；具体争议/重开条件见§4–5'
    else:
        book = '仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4'
    a,b,c,total = score
    score_cell = '重要修订，不重复评分；同family受影响域深入完成' if eid == 40 else f'{a} + {b} + {c} = {total}'
    header += f'| [{title}]({url}) | 2026-07-30 | {contribution.replace(chr(124), chr(92)+chr(124))}；{score_cell} | {judgment} | {book} |\n'
header += '\n' + old4
header += '''
### 2026-11-15遗漏补充：Jul30自然日的新增证据

以上整个旧§4含heading连续保留一次，仅代表旧33/旧小时窗。以下每项是本次实际精确版本审阅的限定结论；非已复现代码、未授生产性能/安全保证。完整较长原始笔记、前后Books实际对读与POST依据见[本日证据记录](../_sources/daily-20260731/EVIDENCE_20261115.md)。

'''
for eid,title,url,body,score,disposition,contribution in items:
    header += f'### [{title}]({url})\n\n'
    header += body + '\n\n'
header += '''## 5. 缺口与下一步

普通可执行待办：无。本日未扩Live/Weekly/2025或其他日期；以下为本窗终态保留项，不用于正面证据、Books或无遗漏断言。外部资格/中心争议不冒正面Coverage/Evidence/Books。下列仅按具名重开条件定点恢复，不把正文未读改称外部来清队列。

来源保留片三项：[Google Pubs](https://research.google/pubs/)只有year/filter与首15，缺Jul30日级完整公开批次；[MiniMax旧Agent TechBlog](https://agent.minimax.io/docs/techblog)现redirect目录只有Sep19–Nov5，缺Jul30历史export；[Hunyuan Research](https://hunyuan.tencent.com/research)仅受限“全部”历史目录片，Jul05 CUA Stop/最后URL未完全确认，未重新打开或换浏览器/reader/API绕过，不泛禁机构。需要对应日官方批次/合法历史export，Hunyuan另需平台限制解除及连续入口会话确认；独立具名artifact不填目录coverage。

资格隔离共十家族，均不列确定候选/评分/Books；原字段和实际穷尽路径在SUPPLEMENT A12/DATE及same sole R47。恢复只需正常可得的原始公告/联合日界或具名早完整正文+实际公开日期与实质差额，不要求所有假想渠道：

'''
qual = {
'2607.26072':'IFC benchmark：arxiv earliest→registered跨BJT界；所引Zenodo实际是BayesProp软件非本文，不能移用日期。',
'2607.26075':'IDPAutoOpt：arxiv联合界跨日；所引getomni-ai/benchmark是旧OmniOCRBenchmark非本文artifact，无本文日级公开锚。',
'2607.26094':'MeRLa：联合区间跨Jul29/30；精确题名路径仅arxiv/索引，无独立原公告收窄日期。',
'2607.26099':'Lilith：联合区间跨Jul29/30；未恢复独立primary公开日，不以搜索Published或提交日期补时刻。',
'2607.26102':'RAFS：联合区间跨Jul29/30；精确家族检索未恢复目标日原始日期锚。',
'2607.26117':'Try Again Blind Resampling：跨日，repo当前public/created/早commit与完整body不证明当时public；release为空/该head Actions0，缺实际公开锚。',
'2607.26119':'RL vs SFT Probe：跨日且具名AAAI2026早稿；January成功Pages仅abstract，fullpaper指OpenReview具名受限PDF，未闭早全文身份/日期。',
'2607.26120':'Even More Deception：跨日且AIWILD ICLR2026早稿线索；具名immutable PDF/forum/API403，未闭早全文与本版差额，不绕challenge。',
'2607.26339':'RAGuard：本arxiv组合Jul30但具名NeurIPS2025/AAAI2026早body关系未闭；OR受限，repo现public/initial-public-release commit message无独立历史public锚，tree无早PDF/TeX，不回灌current README。',
'2607.26935':'DetectAgent：本arxiv组合Jul30但NEAgentsDay早body关系未闭；官方May8程序/repo只有同题作者span非全文，不能以会期定公开。',
}
for pid,reason in qual.items():
    header += f'- [{names.get(pid,pid)}](https://arxiv.org/abs/{pid})：{reason}\n'
header += '''
中心争议三项保候选而不采用其受阻命题：[From Tokens to Watt-hours](https://arxiv.org/html/2607.26571v1)需正确forward/逐decode权重与有效KV全流量方程、独立heldout真实GPU计量；[DVP](https://arxiv.org/html/2607.26596v1)需实际视觉fusion/text-loss梯度路径及对应实现/对照；[TSDS](https://arxiv.org/html/2607.26865v1)需正确reward-null p值方向、按joint threshold重跑episode与cloud统计单位，现不能授90%联合保证/64%保证省费。各实际反证见§4，未请求无关全附件/所有engine。

窗外恢复线索、不阻本窗：SARC-DQ public V1.0为BJTJul29且同exact-v1 body/macro；FARI官方Apr20同core；GuidedRAG TScIT45 July3正式出版正文同core（不声称精确首online/BJT自然日首次）。均不是旧日已审DUP，也没有Jul30新technicalevent；只由真实归属日定点恢复，不重开该日其他研究。ScienceOne Jul30说明与May ScientistOne同core，只留May家族恢复；26159后到Aug9纠错cue不回灌Jul30/不冒修订已审，旧有效NC不依受纠充分性已定点闭。

## 6. 复核

复核者：唯一非作者独立智能体 `/root/jul31_sole_reader_nov15`。
结论：通过

[R56完整DAY与真实保存差额FINAL](../_sources/daily-20260731/REVIEW_20261115.md)由同一reader维护，不由作者预签。

实际范围：先核四主题查询/有界分类相关标题与十四来源入口/分页/停止，不把346/11489 NAV作逐项队列；首批P/代表N校准后，P全部核验，普通N按来源主题/理由校准，具名安全/反证N定点核，恢复26375/26385/26390三个具体FN。211题摘层为独立实际读196完整exact题摘（初158＋extra38）及15已有有效DUP层复用，全部45N已校准；最终33DUP身份/未变有效层由R38闭，未称宽NAV全审或211全新重读。全部121确定新增必要证据与Only/NC/I/H已逐批独核，日期联合原字段与十资格/三早core/33DUP未变有效层分责复用；26913反侧实际已在v1而非仅后加current摘要。未变化技术不重审全附件。R11/R16两Books实际POST核正文/两侧/本人note与反向差额恢复落前SHA，root只协调具体写位不第三技术审。

机器QA运行当前V3 `python3 scripts/validate_research.py --report papers/2026/07/31/README.md`，并核本地引用、Markdown、154唯一候选/新增121家族（120新评分＋1重要修订不重复评分）、旧33完整行/旧窗/整个旧§4连续一次、限定working与cached diffcheck；真实保存后的结果/mtime/SHA与actualFINAL保留于本日原始记录，不以校验替代语义审阅。普通待办/共享held0；三来源片、十资格及三中心争议继续隔离，不授全网无遗漏或主张全部证明。
'''
assert header.count(old4) == 1
assert all(row in header for row in oldrows)
assert len([x for x in header.split('## 3. 候选与判断\n')[1].split('## 4. 证据与知识整合\n')[0].splitlines() if x.startswith('| [')]) == 154
diff = list(difflib.unified_diff(old.splitlines(), header.splitlines(), lineterm=''))[2:]
diff = ['@@' if line.startswith('@@') else line for line in diff]
print('*** Begin Patch\n*** Update File: ' + str(REPORT) + '\n' + '\n'.join(diff) + '\n*** End Patch')
