# Nov17已准备证据与Books处分

当前资格更正：下文17338的方法/Ch77拟稿是原过程证据，后来独立核到ACL October2026同core，已撤本窗候选/评分/Books资格、未SAVE。不要续写该拟稿或将其计本日I；见REVIEW R8与RAW_acl_17338。Qwen/17811/CVD的有效证据与处分不受影响。

作者实际审阅；root独立必要证据见REVIEW R1/R2，Books处分等待其实际复核。未声称实现运行、实验复现或生产验收。

## Qwen4-Max（2+2+2=6，标准完成）

精确原件：本日RAW_qwenarticles的41条目录中UUID `6343e379-cf85-4bc9-b13c-98350d483a75`；正文Pre-training、token efficiency、Safety、Footnotes及原生架构core已读。date为extra Nov16T10+08，RAW_qwen_group官方集团标题/正文明确November16 has released。嵌套Hugo metadata含Aug3，不删除、不擅称模板bug；此处支持Nov16正式发布事件，并不证明所披露每项机制全球首公开。Preview Nov11不同事件，不挪入本窗。

公开结构：2.4T backbone/71B active-per-token，额外328B N-gram Embedding；三个GDN层对应一个QSA层，GDN固定状态压缩history、QSA lightweight indexer按micro-block选择；四parallel residual branches动态read/write gates；context lookup位于第二层。不得由这段概述补造block尺寸、TopK、具体gate公式、ngram地址函数/碰撞、cache布局或checkpoint兼容。其长期含义是参数容量、选择执行与历史状态是不同轴，不能用total parameters或1M接口上限推出有效检索与成本。

评价：base BPB只属in-house Knowledge/Code/QA/STEM及作者给定checkpoints；GLM/Kimi比较项为posttrained，不能作严格同阶段对照。Work360是26/182/721层级分类框架及proprietary任务评估，52.69 vs47.74是厂商自报。Token减少与费用减少不可等同：Work360高effort约35%少tokens，费用还包含API降价和cached-input价格。架构、训练优化、模型、预算同时变化，没有组件匹配消融，不能把无loss spikes或性能增益归因于某一个gate/embedding/QSA。hardware、precision、训练token/总算力、input/output长度分布、batch、concurrency、线上SLO：Not Disclosed；不拿该发布文本授端到端速度、成本普遍最优或安全保证。研究不采用药物/材料科学demo。

Books拟**已有覆盖**：
- `MODEL-LONG-CONTEXT` Ch22“决策地图”113–137及“Hybrid与迁移”1215–1221实际承载：固定状态与显式寻址正交，hybrid双付state/KV成本，长窗上限≠有效利用/SLO；385起“从固定访问图到可训练选择器”承载block selection的语义/硬件与selector错误成本。
- `MODEL-EMBEDDING` Ch12“Token Row到Hashed N-gram Capacity”286–323实际承载：局部lookup/上下文采用强度分责，lexical capacity与计算/带宽不同，不能替全局Attention；不称其Engram实现就是Qwen实现。
- `MODEL-TRANSFORMER-LAYER` Ch17“多流Residual”669–676实际承载：多个state stream/gated read-write带来额外显存通信和collapse风险，流数不是免费稳定性保证。

没有source-supported新通用机制超出这些具体论点；只新增一家实现配置/参数事实，不为列架构名称给Books制造段落。未修改Books，非声称所有Qwen细节已被书中完整推导。

## 2611.17811v1（2+1+2=5，标准完成）

RAW_appendix唯一v1 Nov13 06:47:34UTC；公告规则最早Nov16北京时间，RAW_appendixdoi注册方arxiv.content、findable、registered Nov16T04:16:23Z限定上界同日。另本日cs.CL recent Nov16段出现此ID，身份吻合；提交日不是公开日。RAW_appendixhtml exactv1读§3、§4、§5/T1–3与Limitations，未遍历无关代码/附件。

机制/评价：4近届会议各200篇、主实验800篇，附录至少15页，接受稿匿名化/去link/关web；同一模型先review再归属每条weakness最多两sections。只要任何support来自附录，即计appendix-related，不能将“约50%涉及附录”读成50%完全只批附录；appendix-only GPT17.33%、Claude10.16%。API PDF/提取全文/CLI/web的100篇ICLR2027子比较均超过50%，支持该有界观察不是某单一读取入口特例，不能唯一识别模型而排除所有harness差异。

人类参照另用ICLR2021–24每年200篇、至少10页附录、每篇随机一评，GPT-6.1-Sol归属；人类8.40±1.44% vs LLM62.00±7.70%不是同篇同年/同附录长度配对。模型归属误差未有完整独立验证；作者人工样本核查未量化协议。2026 review year27.60%的时间相关不能证明LLM造成；论文明确未测每条weakness正确/有用与最终分数。长附录筛样不支持“所有AI review都差”“附录问题都无关”，作者Discussion承认真实附录错误有价值。hardware/precision/API exactsnapshots、解码重复及端到端费用：Not Disclosed；论文不是latency研究，batch/concurrency/SLO不适用其主要命题。

Books拟**仅报告**：这是一项长附录样本的描述性评价证据，尚不支持将位置视为错误或新增对所有评审的优先规则。Ch66已有“推理效率、栏目覆盖与实际正确性分别取证”807–817、judge误差363起与完整subject115起解释coverage/正确性/判断器/协议不能代签；本篇未测正确性，不用分布差异给通用“批评质量”结论背书。保留实际观察与局限，不新造缺口或仅以topic相似宣“已有覆盖”。

## Anthropic CVD policy（2+2+2=6，实际合同改变局部深入完成）

精确本日RAW_anthropic_cvd；官方Nov16文完整说明及Responding核心已读，未扩扫旧漏洞或攻击实现。具体变化：2027Jan1及以后reported-to-vendor/maintainer的finding，高/critical 90→30天，其余45天；无响应external coordinator升级30→15天；patch可用后full technical details等待45→30天；该日仍in-progress报告保原deadline。既有>90day未披露high/critical再通知给30天后按新政策dashboard处理，不混同所有新报告。

边界：active exploitation的七日不变；critical infrastructure/必须改spec或RFC等可与vendor协商remediation timeline；未human-reviewed AI findings（明确如OSS Scanner）不适用这次policy。报告仍给actionable guidance/可用patch并与维护者协商可持续批量节奏。作者将AI修复加快/独立重发现更频繁作为理由，但不披露重发现率、修复分布或受控对照；不能由政策文件证明30天普遍最优或AI安全增益。模型hardware/precision/benchmark/SLO对政策条款不适用，未披露的实证不补造。

Books拟**仅报告**：这是具名机构、适用日期、人审状态与例外的operational contract，非通用漏洞披露最优时长定理；不把30/45/15日写成长期教材规范。Ch72既有“行为规范的适用条件由可信会话状态承载”74–76将规则版本/人口/执行证据分开，能容纳理解但不等本文所有条款已覆盖；本次无需Books改动，也不宣称仅文档改变即实现已验证。

## 2611.17338v1（2+1+2=5，标准证据已准备，独立待核）

精确RAW_abs_17338、RAW_html_17338。题摘准入root R3通过；日期当前官方cs.AI recent的Mon16段包含此ID，current abs唯一v1及轻量修订信号尚待最终资格汇总，不把提交日归公开日。

已读§3–12：固定upstream candidate memories，仅变resolver/assembly；groundtruth validity五态与query意图区分。flat不读validity标签；soft-retain全保留但标记/重排；hard-drop按query保current/uncertain、历史问题保historical，删predicted expired/superseded。不同于用户明确删除的治理义务。530 synthetic queries/1936 unique objects、5462 query-memory occurrences，corruption sweep取各scenario文件前34（共204），不是随机代表人口。三模型GPT4o-mini/Haiku4.5/较大Sonnet，前两T0、Sonnet关adaptive thinking，60输出tokencap，hosted版本可能漂移；硬件precision、batch/concurrency/SLO与费用未披露，不补线上净省。

关键控制：独立逐label替换到其他状态p0–.5、缓存flat答案；harddrop gain由perfect resolution正向转为负。global ResolutionAcc用gold不可线上当gate；对false-drop/false-keep方向的Haiku paired150干预，p.2/.4差+.133/.140且paired CI不跨0，支持query-critical误删风险不对称。格式only收益CI含0，不把headers当因果；softretain在最差匹配条件也可因错误标签误导低于label-free flat，说明“原文保住”仍不认证consumer正确。

gate仅同一个OpenAI matched corruption sweep按固定hash102/102 scenario stratified calibration/test、每corruption环境在calibration比较harddrop和flat后冻结，612 test environment-query outcomes .655 vs alwayshard .641、test-informed oracle .662；这不是无标签confidence gate或独立真实用户部署，groundtruth behavioral calibration仍必要。2000 paired query bootstrap是样本不确定性，不是训练/API独立多run。MemoryAgentBench 6K prompt在同评测样本上调过，不能作heldout验证；32K question-disjoint frozen100测试gain+.03[-.01,.08]不确定、extraction recall低，上游漏检与下游误删要分开，不能把tuned signflip当通用external验证。

Books比较：已读`AGENT-MEMORY` Ch77“Consolidation与Forgetting”891起、1001–1036“遗忘既是容量选择也是生命周期义务”、1065“Memory Object与Reader Artifact”、1072“Epistemic Stance”及76/78交接。已有可逆active/dormant/retired与raw/source支持，但尚未明确**已知原文仍在，错误validity标签即使不删也会误导，以及harddrop采用应按query-critical false-drop的下游成本而非全局resolver准确率验收**。拟局部整合一段，需root Source/PRE与写锁；不为填表扩大全文。

拟插入Ch77“遗忘既是容量选择，也是生命周期义务”中可逆生命周期段之后、`压缩会损失细节`之前，完整拟稿：

> 读取时还要把“记录确已失效”与“解析器预测它失效”分开：在有效性判断可信、查询只需要当前事实时，移出过期或被替代项能减少矛盾；若误把当前查询必需的事实标成过期，hard-drop却把可回读的歧义变成当前工作集里的证据缺失。采用前应在匹配部署的有标签任务上分验query-critical误删、误保与下游回答损失，不能把全局validity准确率当通用删除阈值。仅保留原文也未必够：错误的有效性标签与排序仍会诱导reader；缺可信校准时，可回退不带这些标签的证据保留与独立当前事实核验，而不是自动相信soft-retain。这里讨论的是有权保留内容的读取/呈现策略，不豁免用户删除、保留期与已确认污染的清除义务。
>
> [受限resolver干预](https://arxiv.org/html/2611.17338v1)在固定候选集和合成corruption下支持这一不对称风险；自然MemoryAgentBench的独立32K测试仍不确定，不能给所有memory系统签同一gate。解析/标签、保存与回读、下游标注和质量回归都要计费；上游本已漏取的事实、模型拒读及真实删除传播另验，不由更短context或较高resolver分批准遗忘正确。

拟本人Review note（未写）：`SF-2026-ARXIV-2611-17338`，Nov17/5分，exactv1§3–12，标准充分/仅query-critical删除与标签consumer差额局部深入；保合成corruption、file-order subset、tuned6K/独立32K不确定与全费，不采全局阈值/通用gate；未核完整附录/代码或复现，Source/PRE/SAVE/POST以本日实际后到层为准。
