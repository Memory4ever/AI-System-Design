"""Render this day's in-progress report to stdout; caller saves with apply_patch."""
import re, html
from pathlib import Path

P=Path(__file__).resolve().parent
base=(P/'baseline-before-supplement-20261113.md').read_text()
oldrows=[s for s in base.splitlines() if s.startswith('| [')]
assert len(oldrows)==14
items={}
for name in ('SUPPLEMENT_20261113.md','SCREEN_BATCH3_20261113.md','SCREEN_BATCH4_20261113.md'):
    for line in (P/name).read_text().splitlines():
        cells=[s.strip() for s in line.strip('|').split('|')]
        if len(cells)<3 or not re.fullmatch(r'\d{5}',cells[0]): continue
        ident,why,score=cells[:3]
        if not re.fullmatch(r'(?:[0-3]\+[0-3]\+[0-3]=)?[5-7]',score): continue
        if len(score)==1: score={'5':'2+1+2=5','6':'2+2+2=6','7':'2+2+3=7'}[score]
        items[ident]=(why,score)
items['11193']=('按variance-neuron×双向suspicion定位FFN repair，核count-controlled替代与质量损伤','2+1+2=5')
items['10582']=('相同年龄不代表相同区域寿命→编排器region prior/last-use clock与attention EWMA联合保留→核页粒度/量纲校准、oldfact损失及读取attention全费用','2+2+2=6')
assert len(items)==236,len(items)
items.pop('11008')  # R116: exact CVF June main+supp already carry this event; retain original admission in raw notes.
assert len(items)==235,len(items)
items['12042']=('逐次raw经验重做→CB将操作抽为可复用SWI并分成功memory/失败replay→核跨任务组合与全部费用；本日为项目公开，后paper仅解释同核心','2+2+2=6')
assert len(items)==236,len(items)
items.pop('09885')  # R188: official fixed-2024-blob Chinese report already carries the same adopted controls and Table 8.
assert len(items)==235,len(items)
items.pop('10617')  # R207: fixed Zenodo version published Jul12 carries byte-identical full report.
assert len(items)==234,len(items)
items.pop('10562')  # R248: official LREC May body already carries the adopted core.
items['10187']=('旧单mode/小模型编译失败→同30B Editor/Runtime×IR改变compiler-reach选择→重审失败人口/benchmark归因；本窗实质扩展非全球first','2+1+2=5')
items['10625']=('slow discrete skills与fast skill-conditioned Decision Transformer固定多时钟接口；diffusion仅训练期prefix regularizer，核联合更新/代价与边界','2+2+2=6')
items['11493']=('typed workflow edit顺序互扰→给定read/write/anchor的noncommutation proxy预筛→再付昂贵验证','2+2+2=6')
items['11159']=('RAG检索只语义不看结构→text/GNN加权graph matching→验对应query的结构消费，不授逐query动态调权','2+1+2=5')
items['10846']=('preprocessing条件改变测量读数/稳定性→比较前绑定处理协议与人口，不授受控factorial或模型排名因果','2+1+2=5')
items['10511']=('文体质量可伪装epistemic function→length/venue分层与匹配诊断→judging不只奖分析外形，保venue共线限制','2+1+2=5')
items['11862']=('QA答对不证视觉依据→answer/time/masklet分项读出核验；Gen代理与MCQ三独题不授joint输出或因果faithfulness','2+2+2=6')
items['10365']=('uniform-head/identity-skip relevance局限→gradient/Gini与skip-aware规则→核head/skip传播及实际路径资格，不授causal或FullGrad','2+1+2=5')
items['10116']=('shortcut-consistency比例r×capacity改变shortcut依赖与时间行为→核正交/对齐条件，不把r当类别均衡或普遍独立定律','2+2+2=6')
items['11859']=('单篇架构研究review维度遗漏→多persona分工/综合与同模型single-call对照→核局部辅助，不授总calls/tokens匹配或synthesis独立归因','2+1+2=5')
owners={
 '10187':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '11146':('33','TRAIN-GRPO','part-04-training-system/33-grpo.md'),
 '11884':('26','MULTIMODAL-EMBODIED-VLA','part-03-multimodal-world-models/26-multimodal-embodied-vla.md'),
 '10206':('26','MULTIMODAL-EMBODIED-VLA','part-03-multimodal-world-models/26-multimodal-embodied-vla.md'),
 '11347':('5','WORLDVIEW-REPRESENTATION','part-01-worldview/05-what-neural-networks-learn.md'),
 '11541':('5','WORLDVIEW-REPRESENTATION','part-01-worldview/05-what-neural-networks-learn.md'),
 '11442':('24','MULTIMODAL-GENERATIVE-PARADIGMS','part-03-multimodal-world-models/24-multimodal-generative-paradigms.md'),
 '10380':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10151':('76','AGENT-RAG','part-07-agent/76-rag.md'),
 '11796':('22','MODEL-LONG-CONTEXT','part-02-model/22-long-context.md'),
 '10798':('76','AGENT-RAG','part-07-agent/76-rag.md'),
 '10508':('81','AGENT-WORKFLOW','part-07-agent/81-workflow.md'),
 '10240':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '11523':('77','AGENT-MEMORY','part-07-agent/77-memory.md'),
 '10744':('26','MULTIMODAL-EMBODIED-VLA','part-03-multimodal-world-models/26-multimodal-embodied-vla.md'),
 '10535':('20','MODEL-SAMPLING','part-02-model/20-sampling.md'),
 '10853':('24','MULTIMODAL-GENERATIVE-PARADIGMS','part-03-multimodal-world-models/24-multimodal-generative-paradigms.md'),
 '10993':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10879':('25','MULTIMODAL-WORLD-MODELS','part-03-multimodal-world-models/25-multimodal-world-models.md'),
 '11136':('54','INFER-GPU-MEMORY','part-05-inference-system/54-gpu-memory.md'),
 '10244':('22','MODEL-LONG-CONTEXT','part-02-model/22-long-context.md'),
 '10951':('24','MULTIMODAL-GENERATIVE-PARADIGMS','part-03-multimodal-world-models/24-multimodal-generative-paradigms.md'),
 '10116':('5','WORLDVIEW-REPRESENTATION','part-01-worldview/05-what-neural-networks-learn.md'),
 '11883':('5','WORLDVIEW-REPRESENTATION','part-01-worldview/05-what-neural-networks-learn.md'),
 '10391':('23','MULTIMODAL-REPRESENTATION','part-03-multimodal-world-models/23-multimodal-representation.md'),
 '10301':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10428':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10400':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10517':('31','TRAIN-RLHF','part-04-training-system/31-rlhf.md'),
 '10803':('49','INFER-TENSORRT-LLM','part-05-inference-system/49-tensorrt-llm.md'),
 '10706':('26','MULTIMODAL-EMBODIED-VLA','part-03-multimodal-world-models/26-multimodal-embodied-vla.md'),
 '11063':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '10959':('28','TRAIN-PRETRAINING','part-04-training-system/28-pretraining.md'),
 '11117':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '11078':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '11126':('78','AGENT-TOOL-CALLING','part-07-agent/78-tool-calling.md'),
 '11228':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '11151':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '11167':('26','MULTIMODAL-EMBODIED-VLA','part-03-multimodal-world-models/26-multimodal-embodied-vla.md'),
 '11358':('77','AGENT-MEMORY','part-07-agent/77-memory.md'),
 '11348':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '11327':('16','MODEL-FFN','part-02-model/16-feed-forward-mlp.md'),
 '11666':('5','WORLDVIEW-REPRESENTATION','part-01-worldview/05-what-neural-networks-learn.md'),
 '11862':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '09902':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '09889':('22','MODEL-LONG-CONTEXT','part-02-model/22-long-context.md'),
 '10034':('16','MODEL-FFN','part-02-model/16-feed-forward-mlp.md'),
 '10004':('24','MULTIMODAL-GENERATIVE-PARADIGMS','part-03-multimodal-world-models/24-multimodal-generative-paradigms.md'),
 '10067':('24','MULTIMODAL-GENERATIVE-PARADIGMS','part-03-multimodal-world-models/24-multimodal-generative-paradigms.md'),
 '10059':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10044':('51','INFER-SGLANG','part-05-inference-system/51-sglang.md'),
 '10080':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '10120':('23','MULTIMODAL-REPRESENTATION','part-03-multimodal-world-models/23-multimodal-representation.md'),
 '10112':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '10369':('26','MULTIMODAL-EMBODIED-VLA','part-03-multimodal-world-models/26-multimodal-embodied-vla.md'),
 '10291':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10134':('13','MODEL-POSITION-ENCODING','part-02-model/13-position-encoding.md'),
 '10172':('30','TRAIN-LORA','part-04-training-system/30-lora.md'),
 '10252':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10191':('34','TRAIN-DPO','part-04-training-system/34-dpo.md'),
 '10362':('25','MULTIMODAL-WORLD-MODELS','part-03-multimodal-world-models/25-multimodal-world-models.md'),
 '10329':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '10371':('27','TRAIN-DATA','part-04-training-system/27-data.md'),
 '10389':('52','INFER-DYNAMO','part-05-inference-system/52-dynamo.md'),
 '10387':('23','MULTIMODAL-REPRESENTATION','part-03-multimodal-world-models/23-multimodal-representation.md'),
 '10386':('22','MODEL-LONG-CONTEXT','part-02-model/22-long-context.md'),
 '10463':('76','AGENT-RAG','part-07-agent/76-rag.md'),
 '10411':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10455':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10491':('76','AGENT-RAG','part-07-agent/76-rag.md'),
 '10534':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '10569':('78','AGENT-TOOL-CALLING','part-07-agent/78-tool-calling.md'),
 '10562':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10626':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10608':('77','AGENT-MEMORY','part-07-agent/77-memory.md'),
 '10601':('34','TRAIN-DPO','part-04-training-system/34-dpo.md'),
 '10582':('45','INFER-KV-CACHE','part-05-inference-system/45-why-kv-cache-speeds-up.md'),
 '10677':('15','MODEL-MULTI-HEAD-ATTENTION','part-02-model/15-multi-head-attention.md'),
 '10661':('48','INFER-SPECULATIVE-DECODING','part-05-inference-system/48-speculative-decoding.md'),
 '10750':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '10738':('31','TRAIN-RLHF','part-04-training-system/31-rlhf.md'),
 '10709':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '10781':('25','MULTIMODAL-WORLD-MODELS','part-03-multimodal-world-models/25-multimodal-world-models.md'),
 '10762':('23','MULTIMODAL-REPRESENTATION','part-03-multimodal-world-models/23-multimodal-representation.md'),
 '10814':('82','AGENT-MULTI-AGENT','part-07-agent/82-multi-agent.md'),
 '10805':('29','TRAIN-SFT','part-04-training-system/29-sft.md'),
 '12042':('77','AGENT-MEMORY','part-07-agent/77-memory.md'),
 '10848':('32','TRAIN-PPO','part-04-training-system/32-ppo.md'),
 '10966':('80','AGENT-REFLECTION','part-07-agent/80-reflection.md'),
 '10909':('30','TRAIN-LORA','part-04-training-system/30-lora.md'),
 '10855':('49','INFER-TENSORRT-LLM','part-05-inference-system/49-tensorrt-llm.md'),
 '10846':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10991':('26','MULTIMODAL-EMBODIED-VLA','part-03-multimodal-world-models/26-multimodal-embodied-vla.md'),
 '10987':('52','INFER-DYNAMO','part-05-inference-system/52-dynamo.md'),
 '11052':('7','WORLDVIEW-SCALING-LAW','part-01-worldview/07-scaling-law.md'),
 '11042':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '11089':('20','MODEL-SAMPLING','part-02-model/20-sampling.md'),
 '11081':('24','MULTIMODAL-GENERATIVE-PARADIGMS','part-03-multimodal-world-models/24-multimodal-generative-paradigms.md'),
 '11106':('78','AGENT-TOOL-CALLING','part-07-agent/78-tool-calling.md'),
 '11131':('48','INFER-SPECULATIVE-DECODING','part-05-inference-system/48-speculative-decoding.md'),
 '11116':('17','MODEL-TRANSFORMER-LAYER','part-02-model/17-transformer-layer.md'),
 '11172':('33','TRAIN-GRPO','part-04-training-system/33-grpo.md'),
 '11163':('29','TRAIN-SFT','part-04-training-system/29-sft.md'),
 '11159':('76','AGENT-RAG','part-07-agent/76-rag.md'),
 '11185':('33','TRAIN-GRPO','part-04-training-system/33-grpo.md'),
 '11173':('23','MULTIMODAL-REPRESENTATION','part-03-multimodal-world-models/23-multimodal-representation.md'),
 '11266':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '11262':('49','INFER-TENSORRT-LLM','part-05-inference-system/49-tensorrt-llm.md'),
 '11317':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '11288':('78','AGENT-TOOL-CALLING','part-07-agent/78-tool-calling.md'),
 '11307':('79','AGENT-PLANNING','part-07-agent/79-planning.md'),
 '11388':('81','AGENT-WORKFLOW','part-07-agent/81-workflow.md'),
 '11357':('77','AGENT-MEMORY','part-07-agent/77-memory.md'),
 '11475':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '11444':('21','MODEL-MOE','part-02-model/21-moe.md'),
 '11399':('84','AGENT-PLATFORM','part-07-agent/84-agent-platform.md'),
 '11594':('25','MULTIMODAL-WORLD-MODELS','part-03-multimodal-world-models/25-multimodal-world-models.md'),
 '11614':('22','MODEL-LONG-CONTEXT','part-02-model/22-long-context.md'),
 '11598':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '11586':('21','MODEL-MOE','part-02-model/21-moe.md'),
 '11562':('23','MULTIMODAL-REPRESENTATION','part-03-multimodal-world-models/23-multimodal-representation.md'),
 '11751':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '11706':('23','MULTIMODAL-REPRESENTATION','part-03-multimodal-world-models/23-multimodal-representation.md'),
 '11696':('80','AGENT-REFLECTION','part-07-agent/80-reflection.md'),
 '11683':('76','AGENT-RAG','part-07-agent/76-rag.md'),
 '11758':('24','MULTIMODAL-GENERATIVE-PARADIGMS','part-03-multimodal-world-models/24-multimodal-generative-paradigms.md'),
 '11193':('16','MODEL-FFN','part-02-model/16-feed-forward-mlp.md'),
 '11098':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10611':('28','TRAIN-PRETRAINING','part-04-training-system/28-pretraining.md'),
 '10183':('54','INFER-GPU-MEMORY','part-05-inference-system/54-gpu-memory.md'),
 '11836':('24','MULTIMODAL-GENERATIVE-PARADIGMS','part-03-multimodal-world-models/24-multimodal-generative-paradigms.md'),
 '11871':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '11638':('26','MULTIMODAL-EMBODIED-VLA','part-03-multimodal-world-models/26-multimodal-embodied-vla.md'),
 '11506':('31','TRAIN-RLHF','part-04-training-system/31-rlhf.md'),
 '11673':('25','MULTIMODAL-WORLD-MODELS','part-03-multimodal-world-models/25-multimodal-world-models.md'),
 '11607':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10630':('25','MULTIMODAL-WORLD-MODELS','part-03-multimodal-world-models/25-multimodal-world-models.md'),
 '10681':('17','MODEL-TRANSFORMER-LAYER','part-02-model/17-transformer-layer.md'),
 '11611':('78','AGENT-TOOL-CALLING','part-07-agent/78-tool-calling.md'),
 '11432':('31','TRAIN-RLHF','part-04-training-system/31-rlhf.md'),
 '10203':('25','MULTIMODAL-WORLD-MODELS','part-03-multimodal-world-models/25-multimodal-world-models.md'),
 '10169':('32','TRAIN-PPO','part-04-training-system/32-ppo.md'),
 '11020':('29','TRAIN-SFT','part-04-training-system/29-sft.md'),
 '11698':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '11397':('25','MULTIMODAL-WORLD-MODELS','part-03-multimodal-world-models/25-multimodal-world-models.md'),
 '10490':('72','PLATFORM-SECURITY','part-06-ai-infrastructure/72-security.md'),
 '11433':('81','AGENT-WORKFLOW','part-07-agent/81-workflow.md'),
 '11505':('31','TRAIN-RLHF','part-04-training-system/31-rlhf.md'),
 '11149':('77','AGENT-MEMORY','part-07-agent/77-memory.md'),
 '10481':('33','TRAIN-GRPO','part-04-training-system/33-grpo.md'),
 '10248':('5','WORLDVIEW-REPRESENTATION','part-01-worldview/05-what-neural-networks-learn.md'),
 '11359':('49','INFER-TENSORRT-LLM','part-05-inference-system/49-tensorrt-llm.md'),
 '10383':('26','MULTIMODAL-EMBODIED-VLA','part-03-multimodal-world-models/26-multimodal-embodied-vla.md'),
 '10350':('77','AGENT-MEMORY','part-07-agent/77-memory.md'),
 '11498':('26','MULTIMODAL-EMBODIED-VLA','part-03-multimodal-world-models/26-multimodal-embodied-vla.md'),
 '10186':('54','INFER-GPU-MEMORY','part-05-inference-system/54-gpu-memory.md'),
 '10139':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10110':('17','MODEL-TRANSFORMER-LAYER','part-02-model/17-transformer-layer.md'),
 '10202':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '11346':('81','AGENT-WORKFLOW','part-07-agent/81-workflow.md'),
 '11886':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '11070':('33','TRAIN-GRPO','part-04-training-system/33-grpo.md'),
 '11414':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10655':('26','MULTIMODAL-EMBODIED-VLA','part-03-multimodal-world-models/26-multimodal-embodied-vla.md'),
 '10487':('81','AGENT-WORKFLOW','part-07-agent/81-workflow.md'),
 '11197':('66','PLATFORM-EVALUATION-SYSTEM','part-06-ai-infrastructure/66-evaluation-system.md'),
 '10526':('77','AGENT-MEMORY','part-07-agent/77-memory.md')}
owners.pop('10562')  # Earlier core retained in Books; no longer a new Jul14 family.
integrated=set('11607 10630 10681 11611 11432 10203 10169 11020 11698 11498 10186 10139 11505 11149 10481 10248 11098 10611 10183 11836 11758 11751 11594 11475 11444 11307 11262 11185 11173 11172 11116 11089 11081 11042 10909 10848 10814 10805 10762 10738 10709'.split())
integrated.add('10677')
integrated.update(('10608','10601','10582'))
integrated.update(('10569','10562'))
integrated.add('10534')
integrated.add('10491')
integrated.add('10463')
integrated.update(('10389','10387'))
integrated.update(('10369','10291','10134'))
integrated.add('10120')
integrated.update(('10067','10059'))
integrated.update(('10034','10004'))
integrated.add('11666')
integrated.add('11167')
integrated.add('11126')
integrated.add('10959')
integrated.add('10706')
integrated.add('10517')
integrated.add('10301')
integrated.add('11883')
integrated.update(('10244','10951'))
integrated.add('10879')
integrated.add('10853')
integrated.add('11796')
integrated.update(('11146','11884','10206','11347'))
integrated.discard('10562')
only=set('11465 10796 10645 11183 11250 09996 11119 10826 10162 10198 10625 11258 09967 11818 10476 10923 09999 10640 11436 10079 11885 11801 11736 11643 11493 11368 11226 11211 11138 11012 10942 10836 10768 10694'.split())
only.update(('10593','10590'))
only.add('10578')
only.update(('10557','10555'))
only.update(('10511','10480'))
only.add('10365')
only.add('10316')
only.update(('10296','10275'))
only.add('10251')
only.add('10190')
only.add('10114')
only.update(('10109','10092'))
only.add('10021')
only.update(('11849','11798'))
only.update(('11437','11363'))
only.add('10972')
only.add('10268')
only.add('10128')
only.add('11196')
only.update(('10504','10308','10299'))
only.add('11859')
only.add('10531')
only.add('10430')
done=set(owners)|only
closed_count=len(done)+2
ordinary_count=len(items)-closed_count-1
owner_count=len({owners[i][1] for i in integrated})
nc_count=len(owners)-len(integrated)
author_needed=233
def title(i):
    if i=='12042': return 'SymbOmni: Evolving Agentic Omni Models via Symbolic Concept Learning（Jul14项目公开）'
    s=(P/f'SUP_ABS_{i}v1_20261113.html').read_text()
    t=re.search(r'<h1[^>]+class="title[^>]*>(.*?)</h1>',s,re.S).group(1)
    return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t))).strip().removeprefix('Title:').strip().replace('|','\\|').replace('[','&#91;').replace(']','&#93;')
titles={i:title(i) for i in items}
def source_url(i):
    return 'http://spherelab.ai/symbomni/' if i=='12042' else f'https://arxiv.org/html/2607.{i}v1'
prefix=base[:base.index('## 1. 结论')]
prefix=prefix.replace('**状态：** 完成','**状态：** 进行中')
from datetime import datetime
from zoneinfo import ZoneInfo
prefix=re.sub(r'\*\*检查时间：\*\*[^\n]+','**检查时间：** '+datetime.now(ZoneInfo('Asia/Shanghai')).isoformat(timespec='seconds'),prefix)
prefix+='**补充窗口：** 2026-07-14 ～ 2026-07-14\n**冻结候选日期：** [原候选日期快照](../_sources/daily-20260715/baseline-before-supplement-20261113.md)\n**窗口说明：** 用户仅授权补遗漏；原14候选整行及日期/分数/URL、原小时窗和整个启动§4连续原块保留，新增只查Jul14自然日；原完成标签不替代本轮验收。\n\n'
out=prefix+f'''## 1. 结论

补查研究层已收束，整日报日级复核待执行。保留旧14家族；新增233个arXiv家族与SymbOmni项目公开1，共234：{len(integrated)}个本窗真实整合/{owner_count}个owner、{nc_count}个具体已有覆盖、{len(only)}个仅报告、11875/11760中心争议2，以及10891早稿事件资格隔离1。前233项已完成本次必要证据与安全Books处置；隔离不代表中心主张通过。普通扫描/筛选/必要/Books及活动共享写位均0，不把等待日级复核冒作完成。原14属于旧小时窗有效层，原日期、分数、URL及整个旧§4连续保护，不搬归属或重复审阅。

11008/R116、09885/R188、10617/R207、10562/R248均因精确更早同核心正文撤后来first，原6分与既读证据/有效Books链保留；不是因工作量缩池。10187是旧07101之后的真实mode×IR/可见失败人口扩展，5分标准必要及Ch66具体NC通过。SymbOmni由Jul14成功部署绑定固定SHA页核公开核心，后paper只解释该核心，不倒灌后来benchmark。现本窗I76；历史77实际写入中的10562有效机制保留，R253本人note已纠归属。

本次增量集中于有限样本风险/条件人口、world-model职责、loop/depth边界、偏好与更新接口、缓存/复制/验证资源分责。只在具体Books差额采用域深化；5～6保持标准必要，支持与直接反侧足即停，未核代码或复现实验，不授生产或普遍安全保证。2224登记/178早段全学科及117分类均仅NAV；早段64完整题摘分48潜日期隔离与16具体前N，不能写整体保留率或已证贡献。后到五潜日期同样隔离；原件及精确重开点见§5。same sole R255/256已闭有限尾段，未重已验技术层。

[真实磁盘baseline](../_sources/daily-20260715/baseline-before-supplement-20261113.md)编辑前cmp/SHA核同；[原件/逐项必要与Books](../_sources/daily-20260715/SUPPLEMENT_20261113.md)、[B3准入](../_sources/daily-20260715/SCREEN_BATCH3_20261113.md)、[B4准入](../_sources/daily-20260715/SCREEN_BATCH4_20261113.md)、[同一唯一非作者分层复核](../_sources/daily-20260715/REVIEW_SUPPLEMENT_20261113.md)持续保存。新增I重点是有限样本风险审计、self-play world-model职责、loop递推与depth-composition边界、可达坏路径witness、偏好不可比较和old-probability自适应clip；未核代码或复现实验，不授生产保证。

## 2. 来源覆盖

以下为本轮实际检查，取代旧“历史生效边界不适用”的错误说明；[完整入口/查询/分页/停止点与原件](../_sources/daily-20260715/SOURCE_COVERAGE_20261113.md)机构范围/停止已由sole R29核，具名尾段由R246–256核。目录无列示不等全渠道无遗漏。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方news/rss全feed；Jul14 investment/Sales/DS workflow题名范围前N，Jul15 GPT-Red窗外 | 已检查 | investment403 challenge入口已Stop，不据其授研究零 |
| SRC-ANTHROPIC | Research及listing/default/2，24posts跨Jul24/14/13/09；Jul14 Canada经济使用正文前N，到Jul13停止 | 已检查 | 无；hasNext不要求越过已夹窗继续更老页 |
| SRC-GOOGLE-AI | DM blog页2/3临窗七正文均晚于Jul14、最早Jul16；DM publications日目录Jul15→Jul10；GRblog页4Jul15→Jul09 | 受阻 | Google Research独立2026 publications465目录无恢复日级片，不授该片Coverage |
| SRC-META-AI | Research首查及真实blog/Next页2；Jul27/21→Jul09/07→Jun29，页2Mar27/11/Feb09，置顶重复不当分页 | 受阻 | 独立Research publication历史日级清单非blog替代，未恢复 |
| SRC-QWEN | retrieval type=qwen_ai/language=en-US全部40metadata，临窗AgentWorld/Image3等body datePublished区分，不审全40body | 已检查 | 当前迁站目录不保证所有已删除旧发布 |
| SRC-DEEPSEEK | 官方updates/sidebar Jul31→Apr24；当前news与有限临窗条目，非猜slug重定向 | 已检查 | 未授全渠道历史完整性 |
| SRC-MOONSHOT | 当前www.kimi.com/blog Research：K3/PerceptionBench Jul16→K2.6 Apr20 | 已检查 | 非旧platform首页零 |
| SRC-TENCENT-HUNYUAN | Jul05已有CUA显式Stop继续有效；未恢复/重试或换browser/API绕行 | 受阻 | 仅目标历史日片未得，不是页面/论文内容禁读 |
| SRC-ZAI | 官方Research15项Aug26/Aug14→Jun16/May20再更老，到夹窗停止 | 已检查 | 无列示Jul14新项，不授其他渠道零 |
| SRC-BYTEDANCE-SEED | Research/publicpapers Jul23→Jul06，另五真实topic分别foundation Jun23/19、visual Jul31/08、audio Jul20、frontier Jul07、infra2025 | 已检查 | 无列示Jul14新项 |
| SRC-BAIDU-ERNIE | 技术Research SSR Nov09/05→May09/Apr30/15/Feb06 | 已检查 | 当前目录有限，不冒未取得正文日期 |
| SRC-XIAOMI-MIMO | 首页实际runtime async/14篇原文，Sep27/22→Jun10/08→May/Apr/Mar；T3D论文Jun29 | 已检查 | month-only旧May/Apr不补造day，不影响Jul14夹窗 |
| SRC-MINIMAX | EN/CN blog Jul31→Jun09；Agent真实techblog及/docs/llms.txt均当前CodeResearch Sep19→Nov05 | 受阻 | 旧Agent Jul14历史清单未恢复，当前迁站不证明旧零 |
| SRC-ARXIV | 四主题API257/52/80/70首500已读完NAV、官方cs.LG/2026-07相关标题有界补检；DataCite client-id/registered三页1000/1000/224与exact-v1/官方公告规则联合；早段178/分类117只语义选64题摘 | 受阻 | 确定233个arxiv事件及必要/Books已安全处置；后到5与早段48潜贡献的实际联合界跨日，官方年月粒度无法补日，逐项身份/边界见§5与SUP CC；不授其正面Coverage、零命中或全学科无遗漏 |
| SRC-OPENREVIEW | 具名M+Adam原PDF及10455/YqTodSrPPB、10781/6qiUY5OxnQ早正文关系：精确入口challenge实际Stop，原件保；不扩整会议 | 受阻 | 仅这些精确OR正文/历史元数据片缺失，不绕API/browser；已得arxiv采用域可独立支持有限结论，不以OR失败否定全部论文或补全球first |
| 表外：[Surge](https://www.surgehq.ai/) | GDP launch实际visible Apr14；KnowledgeMR PDFParse同核早稿信号，新稿§5.1明确April14 frozen pilot，R247未识别Jul14新实验增量，有限停止 | 已检查 | 老benchmark核心不作Jul14新贡献；只保首次manuscript日期未知及明确delta到达重开，不用current回链回溯旧body |
| 表外：[SymbOmni固定项目原页](https://raw.githubusercontent.com/Sphere-AI-Lab/symbomni/4f83fa19c1302768b4f30e5dbe88f5eb3db3189f/index.html) | 本日独立取public deployments实际2条及early success/固定SHA4f83fa19 index，Jul13T18:07:38Z成功公开→Jul14BJT；R123日期/准入与R124必要/R126 NC77 | 已检查 | 只此具名项目事件；后paper解释已公开core，不把后benchmark/精细tuple倒灌本日发布或全站覆盖 |

## 3. 候选与判断

旧14完整行按授权逐字保留；新增233arXiv事件按联合公告日、SymbOmni按实际成功公开部署落Jul14，不冒全球首公开。10187在家族内标明实质扩展而非首次；评分只本次新增命题。原候选分数不因Books覆盖或工作量改变。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
'''
out+='\n'.join(oldrows)+'\n'
for i,(why,score) in items.items():
    result=('深入完成' if i in integrated or i=='10681' or int(score.rsplit('=',1)[-1])>=7 else '标准完成') if i in done else '待审阅'
    decision='待判断：普通必要证据后逐项决定'
    if i=='10891': result='受阻'; decision='暂缓：January早稿与Jul14差额资格隔离，见§5及sole R43'
    if i=='11875': result='争议'; decision='暂缓：Assumption4正交且居中非退化资格冲突，见§5及sole R65'
    if i=='11760': result='争议'; decision='暂缓：宽teacher嵌入的softmax温度与finiteQ补偿未闭，见§5及sole R75'
    if i in owners:
        ch,node,path=owners[i]; decision=('整合' if i in integrated else '已有覆盖')+f'：{node}，[Ch{ch}](../../../../books/{path})；具体边界见§4'
    elif i in only: decision='仅报告：有限协议/实现上下文不改变稳定知识，具体理由见§4'
    out+=f'| [{titles[i]}]({source_url(i)}) | 2026-07-14 | {why}；{score} | {result} | {decision} |\n'
old4=base[base.index('## 4. 证据与知识整合'):base.index('## 5. 缺口与下一步')]
out+='\n'+old4
out+='本轮新增：原旧§4连续原块以上完整保护。\n\n'
for i in items:
    out+=f'### [{titles[i]}]({source_url(i)})\n\n'
    if i=='12042':
        out+='Jul14成功部署绑定固定SHA页的公开事件已same sole R123独核，原6分标准必要/R124与具体NC77/R126通过；后发v1只解释该页已公开CB/SWI/双feedback核心，不把后细节或实验表倒灌为Jul14新差额。完整原始部署、状态与固定页及证据角色/已有覆盖具体正文见[本日逐项笔记](../_sources/daily-20260715/SUPPLEMENT_20261113.md)。未核代码或复现，不授genuine持续学习、净省费与安全。\n\n'
    elif i in done:
        disposition=('真实整合并同sole实际POST' if i in integrated else '具体已有覆盖') if i in owners else '仅报告'
        out+=f'exact-v1必要证据与关键反侧已完成，{disposition}。完整机制、对照/评价身份、收益、费用与边界及Books理由见[本日逐项笔记（ID {i}）](../_sources/daily-20260715/SUPPLEMENT_20261113.md)，有效分层复核见[sole记录](../_sources/daily-20260715/REVIEW_SUPPLEMENT_20261113.md)。不授未核代码/复现或生产保证。\n\n'
    elif i=='10891':
        out+='exact-v1明确延伸January原blog；本日只恢复原URL的TOC/summary，正文生成pipeline差额尚未可核，同sole R43已精确隔离事件资格。保初评分历史而不授Evidence/Books，不以缺片改N；具体重开条件见§5。\n\n'
    elif i=='11875':
        out+='exact-v1 §3/A1.1/4.2–3/D1/E1具名必要深入已完成；Assumption4要求common embeddings pairwise orthogonal且sum为零，只容零退化构造，不能静默改为centred simplex后沿用证明。same sole R65同核，仅隔离中心定理适用/依赖采用链，不否定受限toy竞争。保原7分，精确重开条件与完整推导见[本日笔记](../_sources/daily-20260715/SUPPLEMENT_20261113.md)。\n\n'
    elif i=='11760':
        out+='exact-v1 §2/A1.3/B2具名必要域完成；复制teacher Q/K原内积不处理更宽single-head的1/sqrt(dk)温度差，任意finiteQ亦未保证相应重缩闭合，现proof不授TE及所依赖samplebound。same sole R75定点核，仅隔离中心采用资格而非声称整个定理反例；须精确温度/Q修正及对应TE计数或独立同前提构造才重开，详[本日笔记](../_sources/daily-20260715/SUPPLEMENT_20261113.md)。\n\n'
    else:
        out+='已通过具体潜在增量准入与原分，必要证据/Books为普通待办；不将完整题摘、已下载正文或有限导航冒充证据完成，后续按原分最低投入及具体问题深化。\n\n'
out+=f'''## 5. 缺口与下一步

普通研究与Books待办0，活动共享写位0；日级复核/完成态保存后的actualFINAL尚待本次执行。以下均为精确终态保留，不能用于正面Evidence、Books、该缺片Coverage或“全渠道无遗漏”。后到材料只重开受影响项，不扩本窗/新日/Weekly。

- 中心采用资格：[11875](https://arxiv.org/abs/2607.11875v1) 的Assumption4要求common embeddings两两正交且sum为零，只容零退化；R65不补成simplex。须精确修订条件及对应证明，或同前提可核非退化构造才重开。[11760](https://arxiv.org/abs/2607.11760v1)宽teacher嵌入未闭softmax温度与finiteQ补偿；R75只隔离TE/依赖计数，不声称全定理反例，须精确温度/Q修正与对应TE构造才重开。
- 早稿事件资格：[10891 SETA](https://arxiv.org/abs/2607.10891v1) 明确延伸January blog，原URL只恢复TOC/summary，不能区分Jul14 Synth/Evol增量；R43保原准入分数历史但不采用。需January完整生成pipeline或作者明确delta到达再核，不以缺片改N。
- 后到潜贡献日期：[11990](https://arxiv.org/abs/2607.11990v1)、[11964](https://arxiv.org/abs/2607.11964v1)、[20543](https://arxiv.org/abs/2607.20543v1)、[22683](https://arxiv.org/abs/2607.22683v1)、[13068](https://arxiv.org/abs/2607.13068v1)最早Jul14到registered Jul15/24/28/16跨BJT日。R246实际官方advanced表单只年月；现月list/abs submission不能补日。不评分/不Methods，不因未在Jul14登记NAV而判窗外。
- 早段潜贡献日期（均arXiv:2607.v1，精确身份/原Submitted/组合上下界逐行见[SUP CC](../_sources/daily-20260715/SUPPLEMENT_20261113.md)）：09665、09678、09683、09686、09691、09692、09693、09694、09697、09698、09701、09706、09709、09711、09739、09743、09744、09748、09753、09757、09759、09764、09765、09766、09767、09770、09773、09775、09776、09777、09780、09784、09786、09791、09792、09794、09796、09800、09802、09803、09804、09816、09818、09822、09825、09832、09833、09842。R255逐项核unique-v1/精确DOI/findable/arxiv.content/registered，实际最早均早于Jul14、最晚Jul14，不能截窗；R254/R246公告年月粒度有限恢复有效。与前五同一重开条件：同身份官方日公告/可核公告邮件，或足够早findable上界等使整个组合落单BJT日的原件。48不是Methods待办，也不授所有早段无贡献。
- 纠错信号限制：09842 current-v3明确撤regime及direction→magnitude中心claim，Forman/edge permutation/last-prompt/character匹配原误差不补；不是整篇arxiv撤稿。09800 current-v4明确forecast方向性失败/共享time与canonical身份未闭。R256仅核official current ABS决定域并限制采用，不把后版结论倒灌v1或当Jul14新事件，不扩全版本/proof；两者日期仍隔离。
- 机构历史片：Google Research独立2026 Pubs的Jul14日清单（当前465/year-only不替代）；Meta独立Research publication历史清单（blog分页不替代）；MiniMax旧Agent Jul14 inventory（当前CodeResearch迁站不替代）；Hunyuan Jul05 CUA既有显式Stop（未恢复/重试/换browser或API绕行）。须对应官方历史列表/独立公告或用户提供合法原件，Hunyuan平台限制需用户解除；不是页面/论文内容全禁。
- OpenReview精确缺片：M+Adam/10611原PDF，以及10455/YqTodSrPPB、10781/6qiUY5OxnQ更早正文关系的精确notes遇challenge已Stop。需合法可读原件/发布元数据才重开该片，不以会期/当前author PDF产生日期证明早公开；已得arxiv主稿的有限采用域不被该缺片抹去。

已有限结束而非普通待办：11192 pilot明确April14 frozen snapshot，R247未识别Jul14新实验，不凭后来ResearchPaper链接证明四月同一manuscript；明确新protocol/实验delta到达才核。11081/10694/10781/10455/10389具名venue/Extended cue经R251有限停止，不授globalfirst；特定更早可核body/日期到达才重开。11736/11706 venue R82、11327/10744窗外v2 R192有效复用，不比较全部版本。11008/CVF June、09885/固定2024中文报告、10617/Jul12固定Zenodo逐字同PDF、10562/ACL May正式同核心正文分别R116/188/207/248撤后来first，既读证据与有效Books保，10562本人note R253 actualPOST已校归属，不补早日。SymbOmni R123成功部署/固定页与R124后paper解释角色、R126具体NC有效。

本次早段48潜日期隔离、16具体AB前N与53明确题名范围止由R255按全潜在/信号及6个AB-N、9个题名N分层核；未抽余项不宣独立全验证，无共同误排理由，不把NAV转队列或据工作量缩池。

## 6. 复核

复核者：jul15_sole_reader（本日唯一非作者，独立加载当前合同）

结论：未通过（分层研究已安全闭合；本次真实报告整体验收尚待）

R1/R82及后续核真实baseline、旧14完整行/日期分数URL、旧小时窗和整个旧§4连续原块；R29机构范围/停止与R246–256具名尾段；全部拟入选的准入、原分最低必要/关键反侧、具体Books判断和76个本窗I实际POST均复用同sole连续有效层，另10562历史写入及本人注纠归属保。当前234新家族的处置为76I/30owner、90具体NC、65Only、H2与SETA事件H1；原14不重审或移动。

来源/主题/理由分层抽检与未检查范围见[唯一sole连续记录](../_sources/daily-20260715/REVIEW_SUPPLEMENT_20261113.md)，未把抽样说成全量验证。root只协调ownership/路由，不第三Source/Methods。普通研究/Books与held位0；本次真实normalSAVE、自读和机械校验后交same sole做DAY，再完成态真实SAVE后actualFINAL；这些后续结果未在此预签。
'''
assert old4 in out
assert all(row in out for row in oldrows)
print(out,end='')
