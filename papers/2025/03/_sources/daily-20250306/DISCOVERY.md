# 2025-03-06 Daily：发现记录

- 仅覆盖北京时间 2025-03-05；启动取证时间为 2026-12-02 10:58 +0800。未读取其他日报候选；不运行 Weekly、Catchup 或当前日报。混元沿用用户停查，本次不请求该入口。
- arXiv 入口：官方 `cs.CL/2025-03` 页面是月榜，非当日原榜；提交日期接口本次返回 403，停止使用。采用 [2025-01-06 官方公告/发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) + 精确 v1 + [DataCite 登记字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api) 的合同组合。
- 登记发现查询：[DataCite 原入口](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-03-05T01%3A00%3A00Z%20TO%202025-03-05T15%3A59%3A59.999Z%5D%20AND%20prefix%3A10.48550%20AND%20subjects.subject%3A%28%22cs.CL%22%20OR%20%22cs.LG%22%20OR%20%22cs.DC%22%20OR%20%22cs.AI%22%20OR%20%22cs.CV%22%20OR%20%22cs.RO%22%20OR%20%22cs.AR%22%20OR%20%22cs.PL%22%20OR%20%22cs.OS%22%20OR%20%22cs.PF%22%20OR%20%22cs.IR%22%20OR%20%22cs.MA%22%29&page%5Bsize%5D=500)，时间范围为当日常规公告下界至北京时间日末；`meta.total=485, totalPages=1, page=1`，485 条响应，无下一页。服务端主题标签为召回线索，本地再匹配 arXiv 分类后按机制主题收窄；这个数量是宽入口登记记录，不是本日新稿、候选、排除数或完整历史公告。它也捕捉不到已登记稿件的替换事件。

## 首批准入校准

以下 DataCite 精确 DOI 的登记者均为 `arxiv.content`，状态 `findable`。官方 v1 履历与原始 `Submitted v1` 一致。三条拟入选的 v1 提交均在纽约时间周一 14:00 后、周二 14:00 前；目标时段为 EST，最早界是 2025-03-05 01:00:00Z（北京时间 09:00）。下表原始 `registered` 是最晚界；首尾均为北京时间 03-05，从而可限定 arXiv 公告自然日，不声称具体公告时刻或全球首公开。此前公开正文信号另列。

| 官方 v1 / 登记原件 | Submitted v1 (UTC) | registered (UTC) | 首批处置及具体理由 |
| --- | --- | --- | --- |
| [Q-Filters](https://arxiv.org/abs/2503.02812v1) / [DOI JSON](https://api.datacite.org/dois/10.48550/arxiv.2503.02812) | 2025-03-04T17:37:49Z | 2025-03-05T03:25:01Z | 拟入选 2+2+3=7。KV 驱逐若依赖注意力权重会限制 fused attention 接口；用与上下文无关的 QK 几何投影给 key 打分，使评分可与不暴露 attention map 的路径共存；需复核压缩质量、实际开销和校准迁移边界。 |
| [ChunkFlow](https://arxiv.org/abs/2503.02356v1) / [DOI JSON](https://api.datacite.org/dois/10.48550/arxiv.2503.02356) | 2025-03-04T07:27:41Z | 2025-03-05T03:13:54Z | 拟入选 2+3+2=7。长尾序列让序列级 DP/PP 工作量和在途状态失衡；统一 chunk 并按状态约束调度，将调度粒度与最长样本拆开；需区分 chunk 级中间激活和跨 chunk 状态。PMLR 七月 proceedings 不改 arXiv 归属。 |
| [SpecInF](https://arxiv.org/abs/2503.02550v1) / [DOI JSON](https://api.datacite.org/dois/10.48550/arxiv.2503.02550) | 2025-03-04T12:21:28Z | 2025-03-05T03:18:39Z | 拟入选 2+2+2=6。训练通信等空泡不等于专用推理可用 GPU；以空泡估计和推理填充调度共置工作，改变固定静态 GPU 分配的取舍。核对训练扰动、线上尾延迟及基线条件；不是 speculative decoding。 |
| [CQ CNN](https://arxiv.org/abs/2503.02345v1) / [DOI JSON](https://api.datacite.org/dois/10.48550/arxiv.2503.02345) | 2025-03-04T07:08:47Z | 2025-03-05T03:13:38Z | 排除；临床 MRI 分类中组合生成、分割与量子分类器。贡献指向特定诊断任务，不支持基础模型表示、生成或系统机制的取舍。 |
| [BdSLW401](https://arxiv.org/abs/2503.02360v1) / [DOI JSON](https://api.datacite.org/dois/10.48550/arxiv.2503.02360) | 2025-03-04T07:34:06Z | 2025-03-05T03:13:59Z | 排除；有真实的多视角数据与相对关节点编码增量，但证据落在词级手语识别和视角/个体差异，未展示可改变基础模型跨模态表示或系统设计的条件。不是因数据集身份排除。 |

需先核早稿：FoX [arXiv v1](https://arxiv.org/abs/2503.02130v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.02130) 原始提交 `2025-03-03T23:35:23Z`、登记 `2025-03-05T03:08:24Z`，同窗公告，但 [ICLR 原件](https://proceedings.iclr.cc/paper_files/paper/2025/hash/add3d389197ad2267f660ad060ef61f4-Abstract-Conference.html) 触发早稿核对。VQ-LLM [arXiv v1](https://arxiv.org/abs/2503.02236v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.02236) 原始提交 `2025-03-04T03:18:56Z`、登记 `2025-03-05T03:11:01Z`，同窗公告，但已见 [HPCA 同稿 DOI](https://doi.org/10.1109/HPCA61900.2025.00112) 及会议日期重叠，须核正文出现的日期。安全评价反证 [2503.02574v1](https://arxiv.org/abs/2503.02574v1) 已读题摘，进入具名实质信号队列；时间与 OpenReview 版本关系待定点核。

协调消息：首批写入后尝试发送至本轮协调聊天，平台因 native ancestor 拒绝。随后主协调在作者聊天回传实际独立校准：直接打开首批精确 v1 完整题摘和 DOI，Q-Filters 7、ChunkFlow 7、SpecInF 6 通过；CQ CNN 和 BdSLW401 维持范围排除。该回执仅覆盖首批准入，不是证据或日级验收。

## 官方原榜恢复

这些是对 arXiv 官方 `recent` 页面历史快照的读取，只抽取页面的 `Wed, 5 Mar 2025` 块和定位该块所需分页索引。对应本周纽约 EST 的周二晚原公告，即北京时间 03-05；用同时出现在 `cs.DC` 块和独立日期组合中的 ChunkFlow、SpecInF、CoServe 作交叉核对。历史快照采集日不是论文公开日；页内 HTML 跳转的版本可能已被后续替换（ChunkFlow 指向 v2），报告只绑定本次的 v1。

主协调提供 [2025-03-05 04:20:02Z 冻结的官方 CS /new](https://web.archive.org/web/20250305042002id_/https://arxiv.org/list/cs/new)，作者实际取得 HTTP 200 并解析到页尾。原页分别显示 536/536 New、64/64 Cross、385/385 Replacement，本地解析对数一致；三批是事件条目，不是唯一候选。后续优先用这份原榜，分类旧分页缺口不再当作必须重抓的 v1 阻塞。先限制约定分类，再按 attention/KV 代理、训练并行/异构、GPU/Kernels、推理/对齐、Agent、视觉推理/VLA/世界模型等标题术语定位，第一轮分别匹配 67、4、58 条（含范围外及假阳性），继续用完整题摘和具名查漏补不在该词表的材料（如 ChunkFlow、CoServe、状态追踪与多语言评测）。替换中仅在标题、原榜版本链接、撤回/纠错/改实验说明或机构具名线索触发时比较必要版本内容；未逐项关闭 985 条，未把窄筛计数充当覆盖或候选数。

| 分类 | 读到的目标段 / 停点 | 处置 |
| --- | --- | --- |
| [cs.DC](https://web.archive.org/web/20250308230457/https://arxiv.org/list/cs.DC/recent) | `skip=26`，页面内 12/12 | DP/PP、GPU 共置、权重/模型驻留、Agent 生命周期；CUGA 补到延期 v1。普通队列、分布式图算法及 CFD 不是 LLM 系统机制。 |
| [cs.PF](https://web.archive.org/web/20250308020851/http://arxiv.org/list/cs.PF/recent) | `skip=7`，3/3 | 找到 PASA 延期公告，CoServe 跨分类去重；Zipf 对象缓存仅标题类比，不是模型状态证据。 |
| [cs.IR](https://web.archive.org/web/20250306104629/https://arxiv.org/list/cs.IR/recent) | `skip=10`，11/11 | 按召回粒度、rerank 与 LLM 上下文交接收窄至 HRR；普通推荐与专家/医生检索不扩审。 |
| [cs.MA](https://web.archive.org/web/20250307202132/https://arxiv.org/list/cs.MA/recent) | `skip=13`，13/13 | 识别 MultiAgentBench、AGDebugger、CUGA（重复）、ReSo、LTL Verification；交通调度、博弈、投票和公平分配不扩审。 |
| [cs.AR](https://web.archive.org/web/20250305235640/https://arxiv.org/list/cs.AR/recent) / [cs.PL](https://web.archive.org/web/20250306004342/https://arxiv.org/list/cs.PL/recent) | 各从 0 开始，1/1、3/3 | 近似电路、嵌入式程序语言与形式语义未触发大模型专用 kernel、编译或执行计划复读。 |
| [cs.RO](https://web.archive.org/web/20250306103358/https://arxiv.org/list/cs.RO/recent) | `skip=46`，本页只有目标 4/67 | 找到 RDP；其余 VLA/World Model 依登记入口补检。 |
| [cs.CL](https://web.archive.org/web/20250307191405/https://arxiv.org/list/cs.CL/recent)、[cs.LG](https://web.archive.org/web/20250306104424/https://arxiv.org/list/cs.LG/recent)、[cs.AI](https://web.archive.org/web/20250306105618/http://arxiv.org/list/cs.AI/recent)、[cs.CV](https://web.archive.org/web/20250308145043/https://arxiv.org/list/cs.CV/recent) | 目标分页分别为 `skip=152/138/98/202`；可用性查询无该参数存档；cs.CL 目标页和 2000 条回放 TLS 失败；其它日期块不作证据 | 用同日期登记组合恢复 v1；没有全榜或替换完整覆盖。cs.OS 的近邻 `recent` 存档在 03-14，不覆盖本窗，使用登记入口。 |

登记宽入口 485 条的括号后缀均命中约定分类之一，仍仅为宽元数据。主题切片按 Attention/KV/低精度、GPU/并行/编译、长上下文/训练数据、对齐/推理、视觉-语言/动作-力反馈、检索与协作/调试等抽取范围，读具名命中的完整官方 v1 题摘；未把其余记录全部判成排除。

## 当日新增拟入选

以下是作者提请复核的新增家族，尚未通过准入或进入正式证据结论。日期组合行原始时分秒为 UTC，`Submitted v1` 在 03-03 19:00 后至 03-04 19:00 前，登记均为 03-05；登记者 `arxiv.content`、状态 `findable`，下界同首批。精确登记对象可由表首 paper ID 在前述 DOI 查询中恢复（直接路径 `https://api.datacite.org/dois/10.48550/arxiv.<ID>`）。日期组合不替代具名早稿核查。

| v1 原件 | Submitted / registered (UTC) 或官方原榜 | 准入增量与拟审阅 |
| --- | --- | --- |
| [PASA](https://arxiv.org/abs/2503.01873v1) | cs.PF 目标块；原始提交 02-26 01:00:46，登记 03-05 03:02:05，组合单独跨日 | 低精度 softmax 临时量容易溢出；在线移位和全局恢复允许减少中间精度转换；须查等价假设、FP16 数值稳定反例与 NPU 假设。2+2+3=7，`MODEL-SELF-ATTENTION`。 |
| [MultiAgentBench](https://arxiv.org/abs/2503.01935v1) | cs.MA 目标块；03-03 05:18:50 / 03-05 03:03:41，组合单独跨日 | 只看完成率会把协作进展与最终表现混合；引入里程碑并比较拓扑，需分离图的连通性、预算与场景。2+2+2=6，`AGENT-MULTI-AGENT`。 |
| [ONE RULER](https://arxiv.org/abs/2503.01996v1) | 03-03 19:12:48 / 03-05 03:05:10 | 用不同语言、长度及无答案对照测试仅英文长上下文分数会错估什么；不是仅新增翻译集。2+2+2=6，`PLATFORM-EVALUATION-SYSTEM`。 |
| [AGDebugger](https://arxiv.org/abs/2503.02068v1) | cs.MA；03-03 21:42:54 / 03-05 03:06:55 | 长对话事后 log 只能定位，消息重置可在人类互动中重试具体失败点；检验是否同时恢复工具副作用及研究观察边界。2+2+2=6，`AGENT-WORKFLOW`。 |
| [DivPrune](https://arxiv.org/abs/2503.02175v1) | 03-04 01:33:14 / 03-05 03:09:30 | visual token 单点重要性会留重复项；显式最大化子集最小距离，检验多样性选择在固定 token 预算下的质量和选点计算代价。2+2+2=6，`MULTIMODAL-REPRESENTATION`。 |
| [PD-VLA](https://arxiv.org/abs/2503.02310v1) | 03-04 06:12:08 / 03-05 03:12:47 | action chunk 拉长后自回归时延进入控制回路；将解码改写为并行固定点迭代，区分理论收敛与有限迭代下行动成功率。2+2+3=7，`MULTIMODAL-EMBODIED-VLA`。 |
| [PromptCoT](https://arxiv.org/abs/2503.02324v1) | 03-04 06:32:30 / 03-05 03:13:08 | 稀缺的是有难度且合格的问题；把概念与出题 rationale 分开条件化，后续须看匹配预算和有效难度对照。2+2+2=6，`TRAIN-DATA`。 |
| [CoServe](https://arxiv.org/abs/2503.02354v1) | cs.DC/cs.PF；03-04 07:25:05 / 03-05 03:13:51 | 多个独立专家模型有服务请求依赖，按依赖调度与驻留减少换入；并非单模型内 MoE token routing。2+2+2=6，`INFER-SCHEDULING`。 |
| [Union of Experts](https://arxiv.org/abs/2503.02495v1) | 03-04 11:01:25 / 03-05 03:17:18 | 把 attention 与 MLP 的等价张量分块也纳入分层路由，检验条件计算扩展到 attention 的代价和基线。2+2+2=6，`MODEL-MOE`。 |
| [LADM](https://arxiv.org/abs/2503.02502v1) | 03-04 11:10:13 / 03-05 03:17:28 | 长样本不保证有远距依赖，用 attention 度量依赖进行数据选择，再比较同训练 token 下收益。2+2+2=6，`TRAIN-DATA`。 |
| [LLM-Safety Evaluations Lack Robustness](https://arxiv.org/abs/2503.02574v1) | 03-04 12:55:07 / 03-05 03:19:13 | 安全评估是多阶段测量，不同数据/裁判协议可能改变对比解释；具名安全与评价反证，定点审计样本、测量稳定性和评估对照，不转述可操作攻击流程。2+2+3=7，`PLATFORM-EVALUATION-SYSTEM`。 |
| [AKI](https://arxiv.org/abs/2503.02597v1) | 03-04 13:18:33 / 03-05 03:19:45 | image-first 严格因果 mask 不能让图像 tokens 读后来文本；模态互看改变 prefix 复用假设，核对哪些 token 可以回看并检查泄漏/缓存约束。2+2+2=6，`MULTIMODAL-REPRESENTATION`。 |
| [Rewarding Doubt](https://arxiv.org/abs/2503.02623v1) | 03-04 13:48:50 / 03-05 03:20:22 | 直接训练作答伴随的置信度，区分最优奖励下的校准推导与真实迁移校准。2+2+2=6，`TRAIN-RLHF`。 |
| [Multidimensional Reasoning Consistency](https://arxiv.org/abs/2503.02670v1) | 03-04 14:41:05 / 03-05 03:21:28 | 自一致性的偏差与生成相关性有关；将提示顺序、改写和语言作为不同扰动维度，必要对照是等生成预算而非单样本。2+1+2=5，`MODEL-SAMPLING`。 |
| [Feynman-Kac Correctors](https://arxiv.org/abs/2503.02819v1) | 03-04 17:46:51 / 03-05 03:25:10 | 混合 score/CFG 不必自动满足每个中间边缘分布；以加权传播/重采样做修正，仅查数学成立条件与图像证据。2+2+3=7，`MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| [AlignDistil](https://arxiv.org/abs/2503.02832v1) | 03-04 17:57:09 / 03-05 03:25:29 | 把 response 级标签的奖励目标改写成 token 教师分布，区分等价假设与额外自适应和反向教师。2+2+2=6，`TRAIN-RLHF`。 |
| [Mask-DPO](https://arxiv.org/abs/2503.02846v1) | 03-04 18:20:24 / 03-05 03:25:49 | rejected response 也可包含真实句；按句级事实 mask 排除错误梯度目标，检验标注代价与跨主题泛化。2+2+2=6，`TRAIN-DPO`。 |
| [(How) Do Language Models Track State?](https://arxiv.org/abs/2503.02854v1) | 03-04 18:31:02 / 03-05 03:25:59 | 相同训练任务可学到 scan 或 parity 先剪枝再 scan，对 OOD 鲁棒性不同；以窄置换组合为边界。2+2+3=7，`WORLDVIEW-REPRESENTATION`。 |
| [UPFT](https://arxiv.org/abs/2503.02875v1) | 03-04 18:56:03 / 03-05 03:26:30 | 将训练监督约束在同题轨迹常共享的早期 token，待查推理长度、采样预算和 baseline 是否匹配。2+2+2=6，`TRAIN-SFT`。 |
| [Self-taught lookahead](https://arxiv.org/abs/2503.02878v1) | 03-04 18:58:11 / 03-05 03:26:34 | 没有终局标注时用状态转移训练值估计而非每次找昂贵 oracle；检验环境/state 的可用条件和成本对照。2+2+2=6，`AGENT-PLANNING`。 |
| [Reactive Diffusion Policy](https://arxiv.org/abs/2503.02881v1) | cs.RO 目标首段；03-04 18:58:21 / 03-05 03:26:38 | slow chunk 建议计划、fast 感知闭环负责执行中响应；区别控制频率与策略输出率，查时延/消融与三个接触任务限制。2+2+3=7，`MULTIMODAL-EMBODIED-VLA`。 |

### 另行处理

- [CUGA v1](https://arxiv.org/abs/2503.01861v1)：cs.DC 与 cs.MA 同一延期 v1，最早提交 02-24 不决定公开日。摘要增量主要是围绕既有 agent 模块进行逐轮分析与重组，当前尚不能归因是工作流的哪项机制让可维护性或失败恢复改变；边界案例，保留 §框架与实证定点读取后裁决，不按 enterprise-ready 名称入选。
- [HRR](https://arxiv.org/abs/2503.02401v1)：cs.IR 目标块，完整题摘所见是句/段检索、段级 rerank、父块输入组合；可映射 RAG，但未建立新的 chunk/parent 共存条件或对照，暂列代表性排除。若核心实验有等预算设计反证则局部重开。
- [Audio-Reasoner](https://arxiv.org/abs/2503.02318v1)：完整题摘区分原始音频标注与闭源教师补标签/CoT；暂不把专有数据量和 benchmark 上升当作机制。需定点核预算一致的 CoT 对照后定，非仅因局部结果排除。
- [LTL Verification](https://arxiv.org/abs/2503.02512v1)：cs.MA 目标块；具名正确性信号，定点读 §2/§3.2/App.A 后确认环境变量可有实值，不将有界核验写成有限状态。最终范围裁决见下方代表排除。
- [MPO](https://arxiv.org/abs/2503.02682v1)：完整题摘所示为 meta-plan 从执行反思迭代；先核反馈变更与可泛化机制是否超越既有模板/记忆更新。暂不因 agent 范畴直接入选或排除。
- [2503.02129v1](https://arxiv.org/abs/2503.02129v1)：登记查询返回的是后来标题；本窗 v1 是非渐近泛化上界、逼近项和 ReLU 回归近 minimax。需核精确假设与是否真正改变双降机制解释，不能拿后续改题后的结论替代 v1。
- [VQ-LLM](https://arxiv.org/abs/2503.02236v1)：cs.DC 官方目标块直接确认公告日。IEEE 方 [Crossref 字段](https://api.crossref.org/works/10.1109/HPCA61900.2025.00112) 声明 `published-print=2025-03-01`、`created=2025-04-08T13:05:40Z`、`published-online=null`；[大会日程](https://hpca-conf.org/2025/main-program/) 将口头报告排在当地 03-05，不能以 04-08 DOI 登记否定此前正文分发。待复核 03-01 是实际公开正文还是会期口径；保留，不把较晚的会议演讲单独算候选。
- [KiVA](https://arxiv.org/abs/2407.17773v2)：[DeepMind 目录](https://deepmind.google/research/publications/166018/) 标 03-05，v1 早在 2024-07；官方 v2、v3 提交分别为 03-04 05:20:59Z、03-05 03:07:12Z，v3 按日程最早是北京时间 03-06。[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2407.17773) 的 `Updated v2=2025-03-05T01:32:34Z` 提供定点线索，但 v1 注册上界不可套 v2，仍缺 v2 当日替换原榜或作者发布；三版精确 PDF 已取到，待比较正文、核心评测与限制。

后续裁决：全 CS 原榜的 [Replacement #694](https://web.archive.org/web/20250305042002id_/https://arxiv.org/list/cs/new#item694) 直接指向 KiVA v2，关闭该版本的当窗公告缺口。已有 [精确证据](EVIDENCE.md#kiva-v2具名实质修订)，不把目录更新另计。FoX 已从 [ICLR poster](https://iclr.cc/virtual/2025/poster/28268) 恢复官方 OpenReview `q2Lnyegkr8` 关系，但[论坛](https://openreview.net/forum?id=q2Lnyegkr8)触发浏览器验证；未绕过，仍需有公开读权限和日期的精确早稿记录。仅 ICLR 2025 字样不能证明公开早于 arXiv。

## 每日机构与触发记录

机构补检限本窗北京日期及美西/美东当地 03-04/05 的日期边界，只按已命中实体定点核相邻版本、不是另扫相邻日报。搜索式采用 `site:<官域> after:2025-03-03 before:2025-03-07 <机构+model/training/inference/agent>`，再以 `"March 5, 2025"`、`"2025-03-05"` 补查；只读工具实际返回页、原始目录命中及相邻日期锚，不视为全部机构历史分页。

| 来源 | 实际检查及停点 |
| --- | --- |
| OpenAI | 实取 [03-16 存档的官方 Research Index](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)，HTTP 200，渲染列表从 03-10 [推理监测](https://openai.com/index/chain-of-thought-monitoring/)直接到 02-27 [GPT-4.5 系统卡](https://openai.com/index/gpt-4-5-system-card/)及发布，接 02-25 Deep Research 系统卡；列表中间无其它项。当前 `?skip=135&limit=9` 静态响应未呈现该段，不用作证据。具名 Agents 新工具公告为 03-11，Forum 经济活动不属约定技术类型。按目录与类型停止。 |
| Anthropic | [Research](https://www.anthropic.com/research)＋[官方公开历史 Newsroom](https://www.anthropic.com/news?subjects=alignment) 的相邻日期段，从 [Claude 3.7](https://www.anthropic.com/news/claude-3-7-sonnet) 02-24 至 03-06 Console/政策条目；未见当窗研究正文。 |
| Google AI | [Research March archive](https://research.google/blog/2025/03/) 读到列表尾，相关公告在相邻日而非本窗；[DeepMind 出版目录第 3 页](https://deepmind.google/research/publications/page/3/)中 03-10 与 02-27 之间唯一条目为 03-05 KiVA，归并到 arXiv v2；[Google Research pubs](https://research.google/pubs/) 用同主题及日期定界补检。停止于所列技术类型和上述日期边界，不要求理论全量日快照。 |
| Meta | [FAIR Research](https://ai.meta.com/research/)＋Meta 研究/工程官域日期查询；[Sofya](https://ai.meta.com/blog/sofya-clinical-reasoning-with-llama/) 03-05 是既有 Llama 的临床应用报道，未给要采的模型或系统机制。实际取回 [03-05 02:01 UTC 的历史首页](https://web.archive.org/web/20250305020129/https://ai.meta.com/research/)，正文是选编（含既有 Code Llama、Toolformer 等出版链接），无覆盖整日的时间序目录。 |
| Qwen | [团队分页](https://qwenlm.github.io/page/3/) 到目标月；[QwQ-32B 正式博客](https://qwenlm.github.io/blog/qwq-32b/) 明示 March 6。模型页和 demo 是不同 artifact，无窗内已公开的精确版本证据；仓库创建不是 release。 |
| DeepSeek | [官网](https://www.deepseek.com/)、[模型记录](https://deepseek.com/en/transparency/)、[API 更新](https://api-docs.deepseek.com/updates/) 与 [Open Infra Index](https://github.com/deepseek-ai/open-infra-index) 的已知开源周条目；API 条目跨过本日，未见本日非普通变更。开源周项目不是看到 README 当前内容就计为本日 release。 |
| Moonshot | [Kimi Platform Blog](https://platform.kimi.com/blog) 跨窗日期段由 04-07 跳到 03-03 Muon；[变更目录](https://platform.kimi.com/blog/posts/changelog)由 04-07 跳到 02-17。定点核 [Moonlight](https://github.com/MoonshotAI/Moonlight)／[Muon 原文](https://arxiv.org/abs/2502.16982) 同实体及组织，未见当日实质重发信号；不扫其它日期的候选。 |
| 腾讯混元 | 受阻：用户明确停查；未访问入口或 T1，不重试，不判零命中；只有用户恢复授权才重开。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research) 首屏止于 2025-12，补 [New Released](https://docs.z.ai/release-notes/new-released)、[官方沿革](https://www.zhipuai.cn/en/about) 和 zai-org/THUDM 定点。沿革 2025-03 具名是 AutoGLM 沉思，[北京市科委、中关村管委会](https://kw.beijing.gov.cn/xwdt/kcyx/xwdtyqqy/202504/t20250407_4056955.html)确认该实体 03-31 发布，只用于日期定界，不当候选。按适用公开技术类型停止，不声称读到全部历史分页。 |
| Seed | [公开论文升序 offset=80](https://seed.bytedance.com/en/public_papers?order_desc=false&offset=80) HTTP 200，实读 03-04 LLaVA-Critic 与 03-10 Seedream 2.0 相邻；[Seedream 项目页](https://seed.bytedance.com/en/seedream2_0)另标 03-11，已有集成无精确上线日，不回填。并核 [Foundation Blog](https://seed.bytedance.com/en/blog_list/foundation)、[Frontier Blog](https://seed.bytedance.com/en/blog_list/frontier-research) 与 [团队组织](https://github.com/ByteDance-Seed)适用类别，ChunkFlow 由原榜归并，不用机构目录当首发全集。 |
| ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)、[研究目录](https://ernie.baidu.com/zh/research/) 与 [ERNIE repo](https://github.com/PaddlePaddle/ERNIE)；[百度原发布](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)标北京时间 03-16，[官方技术报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf)为 06-29。按可核技术类别与具名发布停止，不以当前 repo 推历史全无发布。 |
| MiMo | [MiMo 团队](https://mimo.xiaomi.com/)、[首代官方 repo](https://github.com/XiaomiMiMo/MiMo) 与 [首代技术稿](https://arxiv.org/abs/2505.07608) 均指向本窗之后的首代，2025-03-05 尚无该发布线，不适用。 |
| MiniMax | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimax.cn/blog) 旧日期段从 10-27 跳到 01-15 MiniMax-01；辅 [Agent Tech Blog](https://code.minimax.io/docs/techblog)、[MiniMax-01 官方 repo](https://github.com/MiniMax-AI/MiniMax-01) 与 [1 月预印本](https://arxiv.org/abs/2501.08313) 定界。所列技术范畴未见具名窗内实质修订。 |

GitHub 只辅助发现：对 `MoonshotAI, zai-org, THUDM, ByteDance-Seed, XiaomiMiMo, MiniMax-AI, deepseek-ai` 分别查询 `GET /search/repositories?q=org:<org> created:2025-03-04..2025-03-06&per_page=50`，各 200 / total 0；该结果不覆盖既有 repo 发布或资料可见时间。按需实际触发 OpenReview：FoX 和安全评价具名早稿关系（论坛有验证，保留必要日期缺口）；表外 HPCA：仅 VQ-LLM 同实体身份和可能早稿，不全扫会程。DeepEP/DeepGEMM 仅从 DeepSeek 官方开源周索引查有无本日信号，未见窗内重要 release 触发；其它按需源未有具体触发，不扫描 Weekly 源。

Seed 旧档复核：[作者亲取的 04-27 Research 快照](https://web.archive.org/web/20250427163813id_/https://seed.bytedance.com/en/research) HTTP 200，内嵌 `PublishDate` 分别为 Seedream 2.0 `1741536000000`（北京时间 03-10 00:00）和 Babel Tower `1740931200000`（北京时间 03-03 00:00），Seedream 可见卡片为 03-11。[独立复核](INDEPENDENT.md#第八批与整日终验意见)也读到同日的另一历史捕获。保留字段与卡片的差异，只作目录日期边界，不替代精确宣布或移动候选。

旧档补查只用于验证本窗口的官方列表日期边界，不把可用性接口当正文。实际采信 OpenAI 历史 Research Index、Seed 官方目录及历史页、Meta 目标日 FAIR 选编、Google/DeepMind 出版日期段以及各机构官方相关类别。Z.ai、ERNIE、Meta/FAIR 的独立历史研究详情索引未恢复；闭合限实际官方入口和适用类型，缺失入口不判通过或零命中。混元未查询。

## 原榜补入与受影响排除

以下 identity 的当窗证据来自同一 [官方 CS 原榜](https://web.archive.org/web/20250305042002id_/https://arxiv.org/list/cs/new) 的具名条目；New 即当期 v1 公告，Replacement 不挪动原稿首发。版本差分在精确 HTML 的正文、表格与直接需要的附录上做，不以摘要相同默认无变化，也不把 HTML 字数变化当成实质。

| 原榜位置 / 精确来源 | 裁决与触发点 |
| --- | --- |
| #10 [Reward Margins v1](https://arxiv.org/html/2503.01864v1) | 正式纳入，既有单用 explicit/implicit margin 的方向相反，作者把信号强度与当前模型不确定性做差；2+2+2=6。 |
| #35 [AutoHete v1](https://arxiv.org/html/2503.01890v1) | 正式纳入，软硬件轮廓内共同选重算/参数/optimizer offload，并重排就绪梯度/CPU optimizer 以缩短下一步 forward；2+2+2=6。不从 02-27 提交误归早日。 |
| #54 [Attend or Perish v1](https://arxiv.org/html/2503.01909v1) | 正式纳入，算法任务生成器可随输出给 reference-token 集，把准确率与诊断 attention 联系但保留 FFML 反例；2+2+2=6。 |
| #222 [WMNav v1](https://arxiv.org/html/2503.02247v1) | 正式纳入，已采集六方向 RGB-D，全景指向的目标区域仍为推测；持久坐标地图让后续导航消费状态；2+2+2=6。不是新的视频预测架构。 |
| #439 [MPO v1](https://arxiv.org/html/2503.02682v1) | 经 §3/表 3 边界核查后纳入，离线优化跨任务指导的 meta plan，而非仅把当步执行反思入记忆；2+2+2=6。 |
| #698 [MuCR v3](https://arxiv.org/html/2408.08105v3) | 重要修订：对照 [v2](https://arxiv.org/html/2408.08105v2) 后只计新文字提示/跨模态设置、dense captions 及微调反侧。拼图/分图 v2 Table 3 已有；不另评分。 |
| #764 [On Memorization v2](https://arxiv.org/html/2410.23123v2) | 重要修订：[v1](https://arxiv.org/html/2410.23123v1) 的受控逻辑扰动扩充至 17 个 off-the-shelf 模型及多采样/难度比较；本次不重新宣称提出整个 LiMem。 |
| #810 [Randomly Sampled Language Reasoning v4](https://arxiv.org/html/2501.02825v4) | 重要修订：相对 [v3](https://arxiv.org/html/2501.02825v3) 新加按 n-gram 可解难度分桶，支持本次不是仅重写摘要。 |
| #905 [VOILA v2](https://arxiv.org/html/2503.00043v2) | 重要修订的窄纠错：[v1](https://arxiv.org/html/2503.00043v1) Conclusion 51%/35% 改为正文原有约 58%/40%，不当成重做实验或新基准。 |
| #708 [SelF-Rocket v2](https://arxiv.org/html/2409.01115v2) | 具名 incorrect evaluation。核 v2 §4–5：重新讨论随机卷积特征、输入表示和池化配对，实证是 UCR 时间序列分类及多重重采样。这不是 LLM/通用生成 kernel 或模型训练机制，排除；旧结果不采用，独立需复核该理由。 |
| #800 [2412.15267](https://arxiv.org/abs/2412.15267)；#809 [2501.01187](https://arxiv.org/abs/2501.01187) | 原榜明确作者撤下，保留精确身份和撤回事实，不评分、不读取已撤回版本作为证据，不把正文缺失记为访问失败。 |
| [A-MEM v2→v3](https://arxiv.org/html/2502.12110v3)、[HaLoRA v1→v2](https://arxiv.org/html/2502.19747v2)、[NM-SpMM v1→v2](https://arxiv.org/html/2503.01253v2)、[GUI Pivot Tasks v1→v2](https://arxiv.org/html/2503.00401v2) | 定点读精确 HTML 并对比正文结构和文本：A-MEM 改署名机构与统一代码链接文字（所列公开代码角色已有）；HaLoRA 改作者联系字段；NM-SpMM、GUI Pivot Tasks 可读正文无语义差分。没有影响原命题的具名变化，不以版本号收到本窗。 |
| [CUGA v1](https://arxiv.org/html/2503.01861v1)、[Audio-Reasoner v1](https://arxiv.org/html/2503.02318v1)、[LTL Verification v1](https://arxiv.org/html/2503.02512v1) | CUGA §3–4 将多个 planner/knowledge 注入变更与迭代样本扩大混合，原件支持开发过程案例，不建立独立的新可回放机制或可比条件。Audio-Reasoner §3–4 的 1.2M 多层数据和模型／前端比较未隔离 CoT 本身；不将更多任务覆盖当推理机制增量。LTL §2/§3.2/App.A 的环境变量可取实数；有界检查与无界性质证明的条件不同，BPT 是过近似，通用情形不可判定。形式化环境、行为约束和控制策略接口未证明可迁移到开放 LLM Agent 或工具状态；维持范围排除，不否定其形式验证贡献。 |
| #155 [Nonasymptotic Generalization Theory v1](https://arxiv.org/html/2503.02129v1) | 已核精确 v1 而非后来标题；固定函数类的误差界在宽窄网络可换支，上界不是实测风险曲线。2+1+3=6，仅报告。 |
| #378 [World Models for Anomaly Detection v1](https://arxiv.org/html/2503.02552v1) | 具名风险信号已核 §III–V；受控部署残差及整体聚合漏检的反例影响监测字段设计，不支持安全判定。2+2+2=6，仅报告。 |
| #105 [DSearch v1](https://arxiv.org/html/2503.02039v1) | 已核图像块，对齐去噪调用的实证补搜索选择机制，不等同 FKC 分布修正。2+2+2=6，仅报告图像，不采非图像领域设计用例。 |
| #303 [ReSo v1](https://arxiv.org/html/2503.02390v1)、#296 [Epic50k v1](https://arxiv.org/html/2503.02382v1)、#278 [DeLTa v1](https://arxiv.org/pdf/2503.02343v1) | 原榜 New 确认三项精确 v1 是本窗公告。依次是训练裁判与部署角色选择分责、按无前缀基准与动态预算标注过程、同 filter 内的多层分数外推；均 2+2+2=6，见作者对照及反侧。DeLTa 的 HTML 在 §3 截断，实际使用精确 v1 PDF。 |
| #164 [Four Principles for Physically Interpretable World Models v1](https://arxiv.org/html/2503.02143v1) | §3.1–3.4 给模块化 latent、物理监督与输出分区验证的设计方向，但未给可核的组合验证定理或实验来支持分区保证可组合到真实部署。按提案性质排除，不以架构愿景替新增实证。 |

具名停止：#14 [StripedHyena 2 系统 v1](https://arxiv.org/abs/2503.01868v1) 原榜公告已确认；[02-19 机构公告](https://arcinstitute.org/news/evo2)及[当时配套稿 §4.1](https://arcinstitute.org/manuscripts/Evo2.pdf#page=19)已有同架构，不重复算入本日。[Savanna 仓库](https://github.com/Zymrael/savanna)当前已有论文与通用算子说明，但[发布页](https://github.com/Zymrael/savanna/releases)无具日期的正式发布，当前正文或 commit 不能锁定首次公开。仅隔离可能的独立通用系统差额，重开须有可确定公开日与版本的非领域原件和可比证据；不以领域训练或设计实证补缺口。FoX 和 VQ-LLM 的外部停止点见上文及日报 §5。
