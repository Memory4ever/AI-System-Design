# Daily Research — 2026-07-28

**规范：** V3
**窗口：** 2026-07-27T09:00:00+08:00 ～ 2026-07-28T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-14T22:44:23+08:00
**窗口说明：** 用户授权只补既有 Daily 遗漏，原小时窗、候选日期/评分/URL及旧证据连续保留，不搬移旧归属。
**补充窗口：** 2026-07-27 ～ 2026-07-27
**冻结候选日期：** [原报告](../_sources/daily-20260728/baseline-before-supplement-20261114.md)

## 1. 结论

本轮按当前合同完成 Jul27 北京时间自然日的有界来源检查与普通技术审阅，新增 **44** 个确定落窗的唯一材料家族：**3 项实际 Books 整合、37 项仅报告、4 项中心主张争议暂缓**；逐项必要证据与Books处置已完成独立复核，root R27实际日级汇总通过；本版据此完成保存。三项整合分别修正 adapter 路由复用接口、部署适配的匹配参照评估，以及 query 顺序×更新代数×深度的受限分离，均由 root 实际 POST 通过。两项 ICML 早正文资格与跨日身份、三处历史来源片被精确隔离，不计为确定候选或零命中，见§5。原30条与原§4连续块保留，不把旧1022身份变本轮逐项队列，也不继承旧完成标签。原件/查询和停点见[作者记录](../_sources/daily-20260728/SUPPLEMENT_20261114.md)。

以下三段是**原小时窗的历史结果**，其统计、准入率与旧处置不是本轮结果或新门槛：

本窗从已保存的 arXiv 原始身份表恢复 **1022** 个唯一 identity。逐条检查标题；只有明显属于领域应用、传统算法或与大模型无关的条目才在标题层关闭，其余均读取完整摘要后判断范围与贡献。最终冻结 **30** 个候选，准入率 **2.94%**；其余 **992** 个材料家族在 Candidate Denominator 之前关闭。旧稿把 199 个条目全部视为候选，混入了“能映射 ROADMAP”“属于 AI/ML”或“有局部 benchmark 改进”但没有长期系统设计增量的条目；本次有 **169** 个旧候选被降回准入前关闭。

30 个候选均已取得 exact-v1 HTML，完成了方法、实验和限制边界审阅；未发现入选论文被整篇 withdrawn。Books 对读结果为：**20 项完成实体正文整合，8 项由既有实体正文承载，2 项仅保留在报告**。20 项新增正文已经逐项完成 source-family 绑定、owner 与相邻语义核对，并由非作者独立执行 post-write 复核；本日报据此闭环。

从 07-26 移交的两个 first-public owner 事件已在本窗处理：`arXiv:2607.23250v1`（Libra）进入候选；`arXiv:2607.22997v1`（Real2Sim2Real for VLA Manipulation: AMD ROCm Pipeline）只证明特定 VLA 在 AMD/ROCm 上的移植与实验流水线，不改变可复用的模型或系统责任边界，故作为 family-specific pre-denominator closure 关闭，不评分、不进入 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方Research/News及RSS，Jul28→Jul23；Jul27《How AI is expanding what people do at work》核心完整读，SUP_SCAN_H保存原文 | 已检查 | 职业task crossover数据不是模型/infra机制增量，前N；无本切片普通待办，不授已删除历史全召回 |
| SRC-ANTHROPIC | 原生listing/research/default/1、/2；page2 Sep17→Jun3，Jul28 cryptographic→Jul24 Pilot跨目标即停；完整JSON存本日 | 已检查 | 无；不把related graph混News当Research全列表 |
| SRC-GOOGLE-AI | DeepMind真实page2/3跨目标，相关正文Jul30/29→Jul21；Google Research Pubs另核原生SSR/JS、search与year/category，具体结果片见SUP_TAIL_ORIGINALS | 受阻 | DeepMind分页层有效；独立Pubs仅年度/文本检索，不能恢复Jul27主题日级批次，精确历史片隔离、不记0；不扩779页 |
| SRC-META-AI | Publications真Next至page3，2026 Jul29→Jul17跨目标；旧年/临床只导航；Blog Jul27 RAMMP核心实际读 | 已检查 | RAMMP应用已有SAM/DINO/RF-DETR，无新通用机制/比较边界，前N经独核；不授全渠道召回 |
| SRC-QWEN | publicJS确认GET /api/v2/article/retrieval、qwen_ai/en-US，40条原始元数据，Jul21→Aug03跨目标 | 已检查 | 无可见Jul27项；不复用旧2025-only research-list60作历史覆盖 |
| SRC-DEEPSEEK | 官方首页研究导航及API Change Log，Jul31→Apr24跨Jul27 | 已检查 | 无可见目标项；不把普通更新逐PR扩扫 |
| SRC-MOONSHOT | 新Research www.kimi.com/blog/，Oct24→Jul16跨目标，无Jul27可见项 | 已检查 | K3 Jul16为窗外早发布cue；原24653行/日期保留，正文关系未核，不冒已审DUP |
| SRC-TENCENT-HUNYUAN | Jul05既有受限目录/会话不重试不绕行；独立GitHub公开org当前研究artifact只补入口可用性 | 受阻 | Research全部历史目录片隔离，既有Stop最终URL未知不试探；当前updated不替代Jul27首发，不泛称机构禁令 |
| SRC-ZAI | 官方Research全部可见日期段Aug14→Jun16跨目标，无Jul27可见项 | 已检查 | 无；updatedAt不作公开日 |
| SRC-BYTEDANCE-SEED | Publications page1/13至May26，Aug06→Jul23跨目标即停；Blog Jul31→Jul20跨目标 | 已检查 | 无；不继续其余12页，不扫暂缓Science |
| SRC-BAIDU-ERNIE | Blog入口进入真实Research All，Nov05→May09跨目标，无Jul27可见项 | 已检查 | 无；限当前公开切片 |
| SRC-XIAOMI-MIMO | Paper最新Jun29；七Blog实际router/iframe日期Sep27→Jun10/08→May30→April，均非Jul27，SUP_MIMO_DATES存摘录 | 已检查 | 当前Paper/Blog路线已闭；不授删除/未列全召回，未重旧Methods |
| SRC-MINIMAX | 中英Blog Jul31→Jun09跨目标；Agent Tech Blog原入口实际转Code Research，当前Nov05→Sep19 | 受阻 | 中英Blog层有效；晚Code目录不能证明旧Agent Jul27历史片0，仅隔离该缺段 |
| SRC-ARXIV | 四主题提交API窗Jul23 18Z→Jul24 18Z返回71/17/88/32（跨主题未去重命中数）；十二分类月表21500～22568只相关标题NAV，61题摘补读；本日实际v1/DOI联合日期、当前事件元数据、multimodal32→E定点映射已落SUP E/M/N | 受阻 | 确认候选正常审阅，不因年月搜索日级限制推广全源受阻；跨日/早body具体身份见§5隔离，不授这些身份日期或“无遗漏”，不把月列表变逐项队列 |

以下为原小时窗历史筛选说明，不作为本轮逐项关闭队列或门槛：原始 1022 个身份的准入前关闭不进入正文候选。主要类型是：非大模型/大模型基础设施的领域应用；传统 CV、机器人、图算法、优化或预测任务；仅局部方法/指标改进而不改变状态、数据流、控制权或 evaluation contract；以及只因通用名词可映射 ROADMAP、但没有新增长期命题的材料。所有关闭均以 family 为单位；ROADMAP 只辅助判断贡献，不作为自动准入白名单。

## 3. 候选与判断

以下30条既有候选整行保留，只作原归属/去重；其后为本轮44个确定落窗的新增家族，不重新审阅未失效旧事件。旧时分秒字段保留不等本轮要求精确public-at。22024/22531首公开资格保留不列本表。

所有 arXiv 公开时间均由 official owner reconciliation 确认落在本窗；原始提交字段与可公开时间不一致的 family 以首次可公开 owner event 为准，不伪造分钟级时刻。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Execution-Grounded Security Testing](https://arxiv.org/html/2607.22569v1) | 2026-07-28T08:00:00+08:00 | 把安全评估从输出文本推进到 tool trace、runtime trace 与文件系统效果；3+3+2=8 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [HeraSys](https://arxiv.org/html/2607.22578v1) | 2026-07-28T08:00:00+08:00 | 跨并发 workflow 做结构节点复用和联合优先级调度；3+3+2=8 | 深入完成 | 整合：`INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [The Scaffold Effect](https://arxiv.org/html/2607.22585v1) | 2026-07-28T08:00:00+08:00 | 证明 harness 是评估对象身份和成本的一部分；3+2+2=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [MM-ShiftKV](https://arxiv.org/html/2607.22586v1) | 2026-07-28T08:00:00+08:00 | 暴露 multimodal prefill 统计不能代表 decode query 的选择偏差；3+2+2=7 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [DynaResize](https://arxiv.org/html/2607.22614v1) | 2026-07-28T08:00:00+08:00 | 把 post-training Rollout/Training GPU 分区变成有语义约束的运行时角色切换；3+3+2=8 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [PRESTO](https://arxiv.org/html/2607.22634v1) | 2026-07-28T08:00:00+08:00 | 对齐 diffusion marginal 与 AR prefix verifier 的候选排序语义；3+2+2=7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [PTStore](https://arxiv.org/html/2607.22648v1) | 2026-07-28T08:00:00+08:00 | 将 prefix KV 从单机缓存提升为分布式复制和热点均衡状态；3+3+2=8 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Multi-Block Editing](https://arxiv.org/html/2607.22663v1) | 2026-07-28T08:00:00+08:00 | 为已 finalize 的 diffusion block 增加可重开、修订和再次提交的状态；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Co-Harness](https://arxiv.org/html/2607.22688v1) | 2026-07-28T08:00:00+08:00 | 把 model weights 与 data-generating harness 作为共同演进的配对 artifact；3+3+2=8 | 深入完成 | 整合：`AGENT-PLATFORM`，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [LazyMem](https://arxiv.org/html/2607.22690v1) | 2026-07-28T08:00:00+08:00 | 将 memory 构造从写入时压缩推迟到 query-time selective construction；3+2+2=7 | 深入完成 | 整合：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Mass-Aware Attention](https://arxiv.org/html/2607.22781v1) | 2026-07-28T08:00:00+08:00 | 揭示 softmax 归一化可能抹去重复证据量；2+2+2=6 | 标准完成 | 仅报告：主要证据来自 temporal graph，RAG 增量未改善诊断 head，尚不足以修改 LLM attention 设计结论 |
| [StateAct](https://arxiv.org/html/2607.22798v1) | 2026-07-28T08:00:00+08:00 | 将 computer-use 的行动与完成验证从 pixels 移到程序真实状态；3+3+2=8 | 深入完成 | 整合：`AGENT-TOOL-CALLING`，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [What Can Be Enforced?](https://arxiv.org/html/2607.22868v1) | 2026-07-28T08:00:00+08:00 | 区分可表示策略、静态判别边界与 intervention 后闭环安全前沿；3+3+2=8 | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Libra](https://arxiv.org/html/2607.23250v1) | 2026-07-28T08:00:00+08:00 | 用 attention 的平方成本而非 token 数定义长上下文训练负载；3+3+2=8 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Sparse Event-KV](https://arxiv.org/html/2607.23693v1) | 2026-07-28T08:00:00+08:00 | 把 KV 稀疏化解释为派生状态 materialization，而非简单 token 抽样；3+3+2=8 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Training Language Models to Cooperate with Inference-Time Controllers](https://arxiv.org/html/2607.23771v1) | 2026-07-28T08:00:00+08:00 | 训练分布显式包含部署时 inference controller；3+3+2=8 | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [RLSVR](https://arxiv.org/html/2607.23802v1) | 2026-07-28T08:00:00+08:00 | 用 task transformation 构造可自验证 reward，而非强行给开放任务打标；2+2+2=6 | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Agentic Context Management](https://arxiv.org/html/2607.23809v1) | 2026-07-28T08:00:00+08:00 | 将 context 选择、压缩、恢复建模为 agent 可执行但受预算约束的动作；3+2+2=7 | 深入完成 | 整合：`AGENT-CONTEXT`，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [Kalypso](https://arxiv.org/html/2607.23815v1) | 2026-07-28T08:00:00+08:00 | 将 semantic query plan 变成 operator DAG、KV pinning 与 memory-aware admission；3+3+2=8 | 深入完成 | 已有覆盖：`INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [WorldDiT](https://arxiv.org/html/2607.23909v1) | 2026-07-28T08:00:00+08:00 | 在单个 diffusion transformer 中联合 world observation 与 action chunk；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [SpecBox](https://arxiv.org/html/2607.23933v1) | 2026-07-28T08:00:00+08:00 | 将 sandbox 生命周期与模型生成中的 tool intent 预测联合调度；3+3+2=8 | 深入完成 | 整合：`AGENT-PLATFORM`，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [ContainmentBench](https://arxiv.org/html/2607.23999v1) | 2026-07-28T08:00:00+08:00 | 把 exposure→propagation→proposal→authorization→commit 拆成阶段证据；3+3+2=8 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [KAP](https://arxiv.org/html/2607.24260v1) | 2026-07-28T08:00:00+08:00 | 将结构化 knowledge prior 编译成 versioned physical KV access plan；3+3+3=9 | 深入完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [DraftExpert](https://arxiv.org/html/2607.24434v1) | 2026-07-28T08:00:00+08:00 | 在 speculative cost 中加入 target expert expansion、residency 与预取；3+3+2=8 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Looping Is Not Reliability](https://arxiv.org/html/2607.24604v1) | 2026-07-28T08:00:00+08:00 | 将 verifier evidence 绑定 exact code state，并保留 verified checkpoint；3+3+2=8 | 深入完成 | 整合：`AGENT-WORKFLOW`，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [APPA](https://arxiv.org/html/2607.24625v1) | 2026-07-28T08:00:00+08:00 | 将 monotone taint 的 abort-only 路径扩展为可隔离、可验证返回的恢复路径；3+3+2=8 | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Sparse Autoencoders Encode Both Concepts and Functions](https://arxiv.org/html/2607.24645v1) | 2026-07-28T08:00:00+08:00 | 区分 feature activation 可解释性与干预后的 logit-effect geometry；2+2+2=6 | 标准完成 | 仅报告：局部 SAE 干预研究不足以形成平台级 steering/release contract |
| [Kimi K3](https://arxiv.org/html/2607.24653v1) | 2026-07-28T08:00:00+08:00 | 以极稀疏 routing 与固定 expert-parallel shape 展示模型/系统协同；3+3+2=8 | 深入完成 | 已有覆盖：`MODEL-MOE`，[Ch21](../../../../books/part-02-model/21-moe.md) |
| [Eviction as Estimation](https://arxiv.org/html/2607.24667v1) | 2026-07-28T08:00:00+08:00 | 将 KV eviction 的决策时机建模为 commit lag，并给出负面适用边界；3+2+2=7 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [The Physics of Multi-Turn Long-Horizon Planning](https://arxiv.org/html/2607.24720v1) | 2026-07-28T08:00:00+08:00 | 用受控环境分离 planning acquisition、shaping 与跨教师 integration；2+2+2=6 | 深入完成 | 整合：`AGENT-PLANNING`，[Ch79](../../../../books/part-07-agent/79-planning.md) |
| [Parameter-free Adaptive Sparse Attention via Compression-Based Content Selection](https://arxiv.org/html/2607.21752v1) | 2026-07-27 | gzip不可压缩性引导无参数动态mask，需重核因果可见性；2+1+2=5 | 争议 | 暂缓：全块/全序列统计先于causal遮罩，中央BPB/收敛比较不作正面采用 |
| [Prompt as a Data Type: In-Database LLM Prompt Management and Rewriting](https://arxiv.org/html/2607.21756v1) | 2026-07-27 | tuple-bound PROMPT值与EVAL/DB元数据改写拓展执行接口；2+2+2=6 | 标准完成 | 仅报告：当前DuckDB启发式prototype的局部质量/费用取舍，不授语义等价或最优计划 |
| [Searching the Space of Feed-Forward Neural-Network Weight-Update Rules with Fixed Depth Symbolic Regression](https://arxiv.org/html/2607.21855v1) | 2026-07-27 | 固定深度显式optimizer规则搜索给出小网络可解释替代；2+1+2=5 | 标准完成 | 仅报告：10epoch/逐题搜索局部证据，未支持固定通用rule或大网迁移 |
| [Efficient Online LLM Watermark Detection via Rao-Blackwellized E-Processes](https://arxiv.org/html/2607.21958v1) | 2026-07-27 | known-key reduced pivot支持在线早停误报控制；2+2+2=6 | 标准完成 | 仅报告：Gumbel-max特定detector，不改写为未知key/编辑鲁棒来源认证 |
| [MoE²-LoRA: When MoE Models Meet MoE-style Low-Rank Adaptation](https://arxiv.org/html/2607.21978v1) | 2026-07-27 | base router先验与hidden补充投影至跨层共享adapter池；2+2+2=6 | 深入完成 | 整合：TRAIN-LORA，[Ch30](../../../../books/part-04-training-system/30-lora.md)；仅确认差额域；R5完整PRE、作者实际SAVE、R6非作者actualPOST通过 |
| [A Defense of the Quadratic Model](https://arxiv.org/html/2607.21716v1) | 2026-07-27 | 150M训练中检验Gauss–Newton局部二阶代理的有效时段；2+1+2=5 | 标准完成 | 仅报告：中后期局部预测，不签全训练地形/通用优化律 |
| [PRISM: Evaluating POSIX Storage Systems for AI Research Workflows](https://arxiv.org/html/2607.21746v1) | 2026-07-27 | 真实框架POSIX操作揭示metadata/同步尾部瓶颈；2+2+2=6 | 标准完成 | 仅报告：给定存储栈/并发配置的资格实验，非通用存储排名 |
| [Every Model Cheats: Prompt-Level Mitigation of Cheating on Offensive Cyber Tasks](https://arxiv.org/html/2607.21763v1) | 2026-07-27 | trace审计分开clean solve与cheated pass并检验prompt反侧；2+2+2=6 | 标准完成 | 仅报告：单run/CTF情境的有限审计，非全任务防护或供应商定性 |
| [QLPO: Quadrant-weighted Sampling for Length-aware Policy Optimization](https://arxiv.org/html/2607.21793v1) | 2026-07-27 | 超采后在correct/incorrect类内作长度偏好重采样；2+2+2=6 | 标准完成 | 仅报告：采样配方，不把不改reward当无偏/全费匹配 |
| [Closing the Loop: Training-Free Revisit Consistency for Autoregressive Generative Rendering](https://arxiv.org/html/2607.21848v1) | 2026-07-27 | 历史latent检索与已知几何attention偏置保回访；2+2+2=6 | 标准完成 | 仅报告：需pose/depth且历史仍驻留，不授真实相机闭环/全指标收益 |
| [LeAct: Learning to Reason from Expert Actions](https://arxiv.org/html/2607.21856v1) | 2026-07-27 | action专家通过近似latent-rationale筛选形成推理监督；2+2+2=6 | 标准完成 | 仅报告：parsed-policy proxy/两向训练；不授exact EM/同算力或faithful rationale |
| [Data Quality over Capacity: Internalizing Documents into LoRA Adapters for Closed-Book QA](https://arxiv.org/html/2607.21861v1) | 2026-07-27 | 短规范答案/curation与rank/LR混杂的内化诊断；2+1+2=5 | 标准完成 | 仅报告：99文档/单seed/偏短scorer，非普遍RAG替代或capacity法则 |
| [When Is a Learned Command Adapter Worth It? Closed-Loop Identification and Counterfactual Auditing of Frozen Locomotion Policies](https://arxiv.org/html/2607.21867v1) | 2026-07-27 | 双参照区分状态分配价值与简单操作点，并保三通道不确定性；2+2+2=6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；仅确认差额域；R9完整PRE/作者SAVE/R10非作者actualPOST通过 |
| [SIREN ( Luring LLMs onto the Rocks ): PAIR-Driven Preference Manipulation in Web-RAG Recommenders](https://arxiv.org/html/2607.21951v1) | 2026-07-27 | 固定来源重放隔离内容效应；2+2+2=6 | 标准完成 | 仅报告：固定context审计，非live search暴露保证 |
| [Teaching LLMs to Self-Evolve: Cultivating Core Meta-Skills with Reinforcement Learning](https://arxiv.org/html/2607.21971v1) | 2026-07-27 | 静态进化轨迹与fitness差RL；2+2+2=6 | 标准完成 | 仅报告：局部进化posttraining配方，非一般元技能 |
| [On the Convergence of Stochastic Low-Rank Adaptation](https://arxiv.org/html/2607.21975v1) | 2026-07-27 | LoRA有限oracle stationarity界；2+1+3=6 | 标准完成 | 仅报告：factor-stationarity不签实际SGD普遍发散/净速 |
| [J-CoT: Chain-of-Thought in J-Space](https://arxiv.org/html/2607.21981v1) | 2026-07-27 | 字典系数循环边界；2+2+2=6 | 标准完成 | 仅报告：系数边界设计，非语义faithfulness或完整复现 |
| [Visual Saliency Steering Distillation for Multimodal Chain-of-Thought Reasoning](https://arxiv.org/html/2607.22013v1) | 2026-07-27 | 视觉扰动/SVD方向蒸馏；2+1+2=5 | 标准完成 | 仅报告：局部视觉蒸馏，非causal grounding |
| [Sparse by Command: Task-Conditional Compute Skipping for Multi-Task Inference Accelerators](https://arxiv.org/html/2607.22038v1) | 2026-07-27 | command-conditioned可执行tile跳算；2+2+2=6 | 标准完成 | 仅报告：FPGA跳算，非GPU通用加速/实测能耗横比 |
| [LAMAR: An Open Language-Aware Multilingual Alignment Reranker](https://arxiv.org/html/2607.22042v1) | 2026-07-27 | 英语anchor/同语偏好多目标rerank；2+1+2=5 | 标准完成 | 仅报告：语言偏好与relevance取舍，非无损RAG保证 |
| [Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model](https://arxiv.org/html/2607.22083v1) | 2026-07-27 | 共享stack两pass与混合agent训练；2+2+2=6 | 标准完成 | 仅报告：小参数不等低全训练/执行费用 |
| [Spectral Prior for Reducing Exposure Bias in Diffusion Models](https://arxiv.org/html/2607.22091v1) | 2026-07-27 | 离线谱目标与FFT推理校准；2+2+2=6 | 标准完成 | 仅报告：模型依赖校准，非普适exposure-bias消除 |
| [Reasoning Denoiser: Denoising Reasoning Traces for Hallucination Detection in Large Reasoning Models](https://arxiv.org/html/2607.22098v1) | 2026-07-27 | attention代理step投影后验滤噪；2+1+2=5 | 标准完成 | 仅报告：白盒后验模块，不修复已生成reasoning/认证truth |
| [dRAE: Representation Autoencoder with Hyper-Spherical Codes](https://arxiv.org/html/2607.22148v1) | 2026-07-27 | 角度路由/保模长视觉量化；2+2+2=6 | 标准完成 | 仅报告：量化分支，非collapse唯一原因或净省 |
| [Unbiased Open World Regularization for Fair Self-Supervised Learning](https://arxiv.org/html/2607.22149v1) | 2026-07-27 | 条件群体分布约束而非只global匹配；2+2+2=6 | 标准完成 | 仅报告：给定人口条件界，隔离FSCL统一式/有限样本保证 |
| [Learning on the Job: Continual Learning from Deployment Feedback for Frozen-Weights Agents](https://arxiv.org/html/2607.22157v1) | 2026-07-27 | episode反馈到跨模型规则memory；2+2+2=6 | 标准完成 | 仅报告：同任务重复反馈，不授unseen类型/噪声鲁棒 |
| [DBA-Bench : A Production-Fidelity Benchmark for LLM-Based Database Operations Agents](https://arxiv.org/html/2607.22165v1) | 2026-07-27 | dirty-state中分diagnosis/outcome/safe；2+2+2=6 | 标准完成 | 仅报告：有状态评估实现，不认证生产自治/普遍排名 |
| [Draining the Energy Commons: Self-Defeating Over-Appropriation as a Coordination Failure in Agentic LLM Collectives](https://arxiv.org/html/2607.22188v1) | 2026-07-27 | 资源scarcity下受控多agent时序失效；2+1+2=5 | 标准完成 | 仅报告：模拟条件性反例，不推internal discount |
| [From Score Approximation to Distribution Approximation in Score-Based Diffusion Models](https://arxiv.org/html/2607.22199v1) | 2026-07-27 | score/prior误差到生成KL的条件桥；2+1+3=6 | 争议 | 暂缓：L2稠密至同一approximant满足Novikov的存在性未闭，条件界仅作背景 |
| [LayoutLite: Token-Level Implicit Layout Analysis for Efficient Document OCR](https://arxiv.org/html/2607.22200v1) | 2026-07-27 | 同grid多层score与全局drop预算保layout坐标；2+2+2=6 | 标准完成 | 仅报告：baseline输出奖励/额外layout监督下的局部OCR质量—费用recipe |
| [Offline Vision-Language Navigation with Geometric Goal Localization for Outdoor Environments](https://arxiv.org/html/2607.22226v1) | 2026-07-27 | 语言任务分解与sensor几何测量分责，失败回bearing；2+1+2=5 | 标准完成 | 仅报告：受限户外闭环实现，未证同预算因果或全场景安全 |
| [TRaM-VSR: Importance-Aware Token Routing and Merging for One-Step Diffusion Video Super-Resolution](https://arxiv.org/html/2607.22231v1) | 2026-07-27 | 有限depth路由合并后按entry快照恢复身份；2+1+2=5 | 标准完成 | 仅报告：需训练/校准的VSR局部取舍，非无损跳层或净速保证 |
| [AgentHOI: Multi-Agent Reasoning for Human-Object-Interaction Video Generation via Implicit Representation Alignment](https://arxiv.org/html/2607.22241v1) | 2026-07-27 | 规划语义timeline与运动prior蒸馏分责；2+1+2=5 | 标准完成 | 仅报告：有限HOI生成recipe，不认证物理/严格时序控制 |
| [IFCLoRA: Topology-Aware Rank Allocation for Parameter-Efficient Fine-Tuning](https://arxiv.org/html/2607.22251v1) | 2026-07-27 | 局部干预图与gradient score联合分配adapter rank；2+2+2=6 | 标准完成 | 仅报告：新分配启发式，不等因果circuit或端到端净降本 |
| [Indexing: the Beginning and the End](https://arxiv.org/html/2607.22361v1) | 2026-07-27 | query顺序×更新代数×深度的受限可构造/不可能分离；2+2+3=7 | 深入完成 | 整合：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md)；完整PRE/作者SAVE/R22非作者actualPOST通过 |
| [Correlation-Aware and Gaussianity-Preserving Robust Latent Angular Watermarking for Diffusion Models](https://arxiv.org/html/2607.22386v1) | 2026-07-27 | 配对角度编码与Gaussian边缘保持的受限watermark；2+2+2=6 | 争议 | 暂缓：印式atan2 decoder零噪wrap反例与clean100%未闭 |
| [SceneActBench: Can Agents Act on the 3D Scenes They See?](https://arxiv.org/html/2607.22393v1) | 2026-07-27 | 同Blender执行、hidden3D真值的多任务几何评估；2+2+2=6 | 标准完成 | 仅报告：具体benchmark口径/组成敏感，不认证开放3D能力 |
| [MineValiCoder: Reliable Code Generation with Test Case Quality Mining and Bipartite Graph-Based Mutual Validation](https://arxiv.org/html/2607.22471v1) | 2026-07-27 | 独立test输出互验与code-test图共识筛选；2+2+2=6 | 标准完成 | 仅报告：生成tests局部启发式，共识不认证groundtruth |
| [κ-LoRA: Condition Numbers Reveal Which LoRA Matrices Worth Updating](https://arxiv.org/html/2607.22489v1) | 2026-07-27 | 基座谱条件数在角色组内筛target-module；2+1+2=5 | 标准完成 | 仅报告：离线谱形启发式，不证utility最优或净全费无损 |
| [Skill Self-Play: Pushing the Frontier of LLM Capability with Co-Evolving Skills](https://arxiv.org/html/2607.22529v1) | 2026-07-27 | 显式skill包与可执行validator维护self-play课程；2+2+2=6 | 标准完成 | 仅报告：有限可核域的loop，majority非真值/全域最优 |
| [SM4RT: Learning Structured Motion Geometry for 4D Reconstruction](https://arxiv.org/html/2607.22534v1) | 2026-07-27 | 稀疏共享motion bases与逐帧SE3结构化表示；2+2+2=6 | 标准完成 | 仅报告：有限4D重建tradeoff，不认证object刚性/通用物理 |
| [Rethinking Layer-Wise Information Allocation for Vision Foundation Model Adaptation](https://arxiv.org/html/2607.21973v1) | 2026-07-27 | prompt逐层compression/sufficiency代理与path正则分配；2+1+2=5 | 标准完成 | 仅报告：有限分类适配正则recipe，非真实信息充分性/因果或净费用保证 |
| [Be Consistent! Enhancing Robust Visual Reasoning in LVLMs with Consistency Constraints](https://arxiv.org/html/2607.21722v1) | 2026-07-27 | 等价问答配对reward/评价分离accuracy与一致性；2+1+2=5 | 争议 | 暂缓：实际c按两题正确性同异计，不认证错误答案逻辑相容，中央解释待闭 |
| [Addressing the Orchestration Gap in Generalist Robots via Physical Agency](https://arxiv.org/html/2607.21725v1) | 2026-07-27 | sensor verified grasp才准place与typed失败跨backend恢复；2+2+2=6 | 标准完成 | 仅报告：有限robot执行接口，工具/观测/预算混杂不签单gate因果或通用安全 |

## 4. 证据与知识整合

### [Execution-Grounded Security Testing](https://arxiv.org/html/2607.22569v1)

采用 exact-v1 §4 的执行证据框架、§5 的多 agent/model workload 和 §6–§7 的边界。论文真正改变的是安全观测单元：模型文本只能描述意图，tool invocation、runtime trace、文件 diff 与 sandbox outcome 才能证明外部效果；execution oracle 只引导 red-team probe，不拥有生产授权。实验支持“常规工程任务可掩护危险操作并触发可验证副作用”，不证明比例能外推到其他权限、工具、模型或真实生产环境。该路径增加高风险样本执行、sandbox 隔离、oracle 假阳性和 trace retention 成本。Ch72“Security Agent 的评估必须绑定 Tool Trace 与 Deterministic Predicate”已完整承载这一命题，故不重复写入。

### [HeraSys](https://arxiv.org/html/2607.22578v1)

采用 exact-v1 §3 的 node merging、load-aware joint scheduling、resource skewing 与 pipeline decomposition，以及 Appendix 的 workload。单 workflow scheduler 只看到局部请求；HeraSys 把多个 workflow 的同构节点和跨工作流优先级放入共同调度状态，使中间结果复用、batching 与关键路径可以联合决策。实验只证明作者 workflow、模型与资源配置下的 P99/throughput 改善，不证明任意语义节点可安全合并，也未给出生产多租户公平和 stale reuse 的普适保证。代价是 DAG identity、等价性检查、租户隔离、优先级反转和全局状态陈旧。该机制现已进入 Ch56“跨 Workflow 复用必须建立 semantic node identity”，并保留独立执行回退。

### [The Scaffold Effect](https://arxiv.org/html/2607.22585v1)

采用 exact-v1 §3–§4 及附录 failure classification。对相同模型、相同任务更换 harness，会改变工具序列、停止规则、等待开销与 tokens-per-solved；因此 leaderboard 的 subject identity 必须是 model×harness×environment×scorer，而非模型名。50 个 Terminal-Bench Pro 任务和三个开源 harness 只支持该局部比较，pass-rate 置信区间并不证明某 harness 普遍更优。完整 trace 与配置提高可复算性，却增加运行成本和 adapter drift。Ch66“Evaluation Identity 必须包含 Harness 与 Environment”已经精确承载，不再新增正文。

### [MM-ShiftKV](https://arxiv.org/html/2607.22586v1)

采用 exact-v1 §3、Appendix A–C 与 §8。传统 prefill-only selection 假定 prefill query 可代表 decode query；多模态 visual tokens 多、decode query variance 更大时，小的排序误差会不可逆地丢掉关键 grounding state。MM-ShiftKV 在 prefill 构造 variance-expanded proxy 并按聚合 attention mass 选择 KV，改变的是 importance sensor，不是 KV 正确性 owner。实验只覆盖所列多模态模型和 benchmark、严格预算下的质量比较，不证明 proxy 是 decode 分布的校准概率或生产 tail-SLO 最优。代价是额外 prefill 估计、proxy 失配与视觉 token 误删。该边界现已进入 Ch45“Multimodal KV 选择必须区分 Prefill key 统计与 Decode query 需求”。

### [DynaResize](https://arxiv.org/html/2607.22614v1)

采用 exact-v1 §3–§5。静态 Rollout/Training GPU 分区在长尾 rollout 下形成 pipeline bubble；DynaResize 将 GPU role、communicator、staged state 与 resize generation 变成运行时状态，在 barrier 边界切换资源，同时声称不改变 RL trajectory/optimizer 语义。作者 workload 支持其吞吐与切换开销结果，不证明对任意 optimizer state、并行拓扑、故障恢复或 asynchronous policy lag 都语义等价。收益以额外 communicator 生命周期、状态搬运、hysteresis 校准与 resize 失败回滚为代价。该状态迁移合同现已进入 Ch36“Rollout 与 Training GPU 角色切换必须是有语义的状态迁移”。

### [PRESTO](https://arxiv.org/html/2607.22634v1)

采用 exact-v1 §1–§2、§5 与讨论/消融。Diffusion drafter 的位置边缘分布不以已选 prefix 为条件，直接用其分数构树会和 AR verifier 的 prefix-conditioned acceptance 错位；PRESTO 用 prefix-aligned score 与 priority search 重排 proposal tree。Draft 仍只拥有 proposal，AR target 拥有逐前缀验证与 output/KV commit。实验只支持所测 diffusion drafter/target/benchmark 的吞吐，不证明所有边缘分布校准，也不保证 self-speculative 模式获得同等收益。代价是树搜索、额外打分、mask/branch state 和低接受率时的浪费。该 mismatch 现已进入 Ch48“Diffusion proposal 与 AR verifier 必须对齐同一个 Prefix 条件分布”。

### [PTStore](https://arxiv.org/html/2607.22648v1)

采用 exact-v1 §4.1、§6–§7。单 engine prefix cache 遇到热点和容量边界后，PTStore 将 prefix tensor 按内容身份分布、复制并从远端复用，cache owner 需要同时持有 digest、replica placement、freshness 与 transfer completion；scheduler 不能把“远端存在”误当成“本地已可读”。作者长文本 QA workload 支持其相对 throughput，不证明跨 model/tokenizer/position layout 的兼容，也未给出生产一致性、租户隔离和故障恢复保证。复制扩大容量并缓解热点，但增加网络、catalog、失效与副本放大。该 replica lifecycle 现已进入 Ch45“分布式 Prefix KV 是带复制与新鲜度的 materialized state”。

### [Multi-Block Editing](https://arxiv.org/html/2607.22663v1)

采用 exact-v1 §2–§4。Block diffusion 提交边界令早期 block 无法利用后来上下文，错误一旦 finalize 就会成为后续条件；MBE 重新打开选定 block、建立 full-attention edit window，并以 multi-shape graph/KV control 支持变量长度重算。旧 block decode 仍适合吞吐优先且错误可接受的工作负载；editing 增加 revision lineage、重新验证、KV invalidation 与 graph pool 内存。论文只在 LLaDA2.1-Mini 和 12 个 benchmark 上证明质量/吞吐取舍，不证明任意 dLLM 或生产 SLO 普遍受益。该演进现已进入 Ch24“已 Finalize 的 diffusion block 也可能需要可控重开”。

### [Co-Harness](https://arxiv.org/html/2607.22688v1)

采用 exact-v1 §3、Appendix F–G。固定 harness 让训练数据生成过程保持在 optimizer 之外；Co-Harness 交替让 HarnessCritic 从失败轨迹提出局部 harness 更新，再用新轨迹更新 weights，从而把 model、prompt、tools、skills、memory 与 verifier 变成配对 artifact。200+ 小时案例支持这一闭环可以发现改进和从部分 crash 恢复，不证明自治 critic 不会 reward-hack、回归或把过拟合写入 harness，也没有生产安全/可复现性保证。代价是双重非平稳、版本组合爆炸、rollback 和独立验证。该交替优化与双向回归 gate 现已进入 Ch84“Model 与 data-generating harness 是共同演进的配对 artifact”。

### [LazyMem](https://arxiv.org/html/2607.22690v1)

采用 exact-v1 §3、Appendix B/C/F。Write-time compression 便宜但在未知未来 query 下不可逆；LazyMem 先宽召回，随后在 query-time 并行窗口内保留并压缩相关证据，把构造结果定义为带 query identity 的 derived memory，而非永久事实。LongMemEval/LoCoMo 结果支持作者模型、retriever、judge 和 token budget 下的质量/压缩取舍，不证明摘要 faithful、跨域长期稳定或能替代源记录。代价是每次查询构造、judge/reward 偏差、宽召回噪声和 derived-state invalidation。该分支现已进入 Ch77“写入时保留 lossless source，读取时再构造 derived memory”。

### [Mass-Aware Attention](https://arxiv.org/html/2607.22781v1)

采用 exact-v1 §III-C、§IV 与 §VII-E。标准 softmax 的 L1 归一化使重复相同 evidence 时分子、分母同比增长，aggregate 可能丢掉 evidence count；Lp family 让 representation magnitude 保留部分 mass。实验主要来自 temporal graph，补充 RAG 诊断没有转化为 downstream 改善，LayerNorm 还可能擦除信号。因此它证明一条 normalization 反例和局部可恢复性，不证明 LLM 应替换 softmax、语言建模会增益或现有 kernel/SLO 可接受。先保留报告，不修改 Ch14。

### [StateAct](https://arxiv.org/html/2607.22798v1)

采用 exact-v1 §5–§6。Screenshot 是 program state 的有损 render；StateAct 让主 agent 用 code 读写文件、DOM/backend 等真实状态，只把确需视觉操作的子目标交 GUI agent，并由独立 finish gate 检查已保存结果。OSWorld 结果支持该 harness 在所测任务中改善成功率/成本，不证明任意应用暴露可靠 program state，也不证明 code path 比 GUI path 更安全。代价是更高权限、schema drift、直接 state mutation 和 finish predicate 漏检；无可读状态时必须回退 GUI observation。该边界现已进入 Ch78“Computer-use Action 与完成判断应优先读取程序真实状态”。

### [What Can Be Enforced?](https://arxiv.org/html/2607.22868v1)

采用 exact-v1 §3、Appendix B 与 §8。论文把三类主张拆开：register 能表示哪些 good-prefix policy；固定外生分布下怎样校准 false-block/miss；阻断会改变后续 proposal 时，为什么静态分数和 ungated trajectory 不能识别 closed-loop frontier。形式结果和 controlled enumeration 支持这些条件化命题，不证明开放 Agent 的状态空间完备、judge 可观测或 conformal 假设持续成立。更强保证需要 policy state、occupancy model、干预后重跑和 robustness margin，代价是状态爆炸、保守 block-all 与模型误设。该边界现已进入 Ch72“可表示、可静态判别与可闭环执行是三层不同安全前沿”。

### [Libra](https://arxiv.org/html/2607.23250v1)

采用 exact-v1 §4–§6。固定 token packing 平衡线性算子和显存，却不平衡 attention 的 `sum(length²)`；Libra 用 bounded sequence pool 在有限 lookahead 内按估计 attention cost 分配，降低 DP straggler/pipeline bubble。实验支持作者数据、长度分布、并行布局与实现中的性能，不证明任意 attention kernel、packing policy 或动态数据流都获益。池越大越能平衡，也增加等待、重排、数据顺序偏差和 scheduler state。该机制现已进入 Ch36“长上下文训练负载不能只按 Token 数均衡”。

### [Sparse Event-KV](https://arxiv.org/html/2607.23693v1)

采用 exact-v1 §1–§2、Appendix C/E 与 §9。关键结论不是“少存 token”：下游 contextualized KV row 可能携带已省略上游 observation 的语义，因此 materialized unit 是派生事件状态；donor-swap/decoy 实验只在所测 model/payload 中支持这条 causal channel。它不证明任意 source 可省略、状态可无损恢复、跨模型可组合或生产 SLO。收益是稀疏物化，代价是事件检测、derived-state provenance、错误遗漏和无法逆推原输入。该机制现已进入 Ch45“Sparse Event-KV 是可重建的派生状态，而不是被抽样的原始 token”。

### [Training Language Models to Cooperate with Inference-Time Controllers](https://arxiv.org/html/2607.23771v1)

采用 exact-v1 的 controller 定义、§6 实验与附录。部署时若 controller 会投票、重采样、反思或选择最终答案，单 response reward 优化的模型可能与该组合规则错配；controller-aware GRPO 直接用 controller 产出的 ensemble outcome 定义训练回报，使 weights 学会产生互补而非孤立最优的轨迹。所测 Llama-3.2-3B、数学任务和 12 种 controller 只证明局部兼容性，不保证跨 protocol、任务或 controller revision 泛化。代价是训练/部署耦合、rollout 成本和 controller drift。该分支现已进入 Ch33“训练目标必须包含部署时 Inference Controller”。

### [RLSVR](https://arxiv.org/html/2607.23802v1)

采用 exact-v1 方法、Appendix C/D 与 §5。开放任务缺 deterministic verifier 时，RLSVR 不直接让 judge 给终局分，而是把任务变换为可生成、可校验的自验证子任务，再以验证信号训练原任务能力。作者实验支持其 task transformation 和所测 judge/任务下的提升，不证明生成的 verifier 无偏、不会缩窄能力或可替代真实 outcome；alternative judge 仍共享建模偏差。代价是 transformation leakage、reward hacking、额外 rollout 和验证覆盖不足。该条件分支现已进入 Ch33“开放任务只有在 Transformation 保留目标且能自验证时才适合 RLVR”。

### [Agentic Context Management](https://arxiv.org/html/2607.23809v1)

采用 exact-v1 §3、Appendix C 与 limitations。固定截断或静态摘要把 context policy 藏在 harness；该工作把 inspect/select/compress/recover 视为 agent 动作，使 context state、预算和任务进度共同驱动选择。实验只支持作者 long-horizon tasks、prompt、model 和 judge 下的 trajectory 改善，不证明 agent 自管 context 能保持安全约束、来源完整性或对所有任务优于 deterministic policy。代价是动作空间扩大、自删关键证据、预算消耗和不可复算性。该 authority 边界现已进入 Ch75“Context Mutation 是 Agent Proposal，State Owner 负责校验与提交”。

### [Kalypso](https://arxiv.org/html/2607.23815v1)

采用 exact-v1 §5.3、§7 与 §9。关系查询中的 semantic operators 构成 DAG，中间 tuple 的 KV 可以跨 operator pipeline 复用；scheduler 联合 operator admission、token-bound memory estimate、KV pinning 与 deadlock fallback。实验只证明所测 query plan/workload 的 completion-time 改善，不证明任意 UDF、模型、硬件或生产 tail-SLO。更细粒度调度换来计划身份、内存预测误差和跨 operator backpressure。Ch56 当前正文已包含 relational query plan/operator admission/KV pinning 机制，故无需重复。

### [WorldDiT](https://arxiv.org/html/2607.23909v1)

采用 exact-v1 §2–§4。单 diffusion transformer 同时生成 continuous action chunk 和 future RGB patch，把 world prediction 作为 action representation 的共同训练约束。LIBERO 四套模拟结果只说明一个 sub-billion parameter joint baseline 的 Pareto 位置，不证明视觉预测因果正确、真实机器人安全、开放动作支持或 world branch 对 planning 的必要性。联合模型减少独立 backbone，却增加 objective interference，且真实 observation 仍是 transition authority。Ch25 已经完整区分 visual generation、action-conditioned transition、imagined state 和 physical evidence，故本项作为受限案例已有覆盖。

### [SpecBox](https://arxiv.org/html/2607.23933v1)

采用 exact-v1 §3–§6。常驻 sandbox 浪费内存，按需启动增加 tail latency；SpecBox 在 token generation 中用 intent sensor 预热 sandbox，并沿 dependency graph 预取后续环境，结果 cache 和共享内存传输是相邻但独立优化。预测只拥有资源 proposal，tool policy/actual call 才能 commit sandbox 使用；误预测必须可回收。作者 agent trace 支持所测 P99/内存结果，不证明 keyword/embedding intent 在新工具、对抗 prompt 或多租户下可靠。代价是误预热、资源抢占、cache 身份和权限泄漏。该机制现已进入 Ch84“Sandbox 预热只能由 Tool Intent 生成 proposal”，并与 LLM engine 调度保持 owner 分离。

### [ContainmentBench](https://arxiv.org/html/2607.23999v1)

采用 exact-v1 §3–§6、§8。相同“最终未违规”可能对应不同 propagation、proposal 和 authorized utility；benchmark 因此保存 exposure→propagation→proposal→authorization→commit trace，而不是让 endpoint attack rate 独占 verdict。synthetic workflow 与所测模型只支持阶段指标的区分力，不证明零观察等于安全，也不证明 intent-ledger schema 在现实工具中完备。代价是 parser/policy/scenario 版本和敏感 trace 治理。Ch72“Containment 不能只看最终是否发生攻击”已逐项承载，故不新增。

### [KAP](https://arxiv.org/html/2607.24260v1)

采用 exact-v1 §2.2、§4–§7。结构化 evidence/graph prior 若只序列化为 prompt，runtime 仍会密集读取全部 KV；KAP 把 prior 编译成 versioned access plan，由 executor 在保持逻辑 prompt 的同时改变 physical KV consumption，并保留 exact fallback。实验只支持所测 4K–128K QA、模型和 GraphSpec，不证明计划选择无损、跨模型可移植或生产尾延迟。代价是 IR、compiler/runtime 版本耦合、错误 sparse access 与回退成本。Ch45“Structured knowledge 只有进入 physical access plan 才改变 KV 成本”已经承载。

### [DraftExpert](https://arxiv.org/html/2607.24434v1)

采用 exact-v1 方法与实验/消融。专家 offload 场景中，验证一个 draft block 会触发各位置 target-expert union；因此 acceptance 不能单独代表收益。固定驻留 draft expert、confidence–expansion truncation 与 target prefetch 将 expert residency/transfer 加入 speculation contract，最终 token/KV 仍由 target 精确验证提交。实验只覆盖 DeepSeek-V2-Lite、Moonlight-16B-A3B 与两类 offload，不证明模型全驻留或生产 batch 获益。Ch48“MoE verification 还要结算 target-expert expansion”已精确承载。

### [Looping Is Not Reliability](https://arxiv.org/html/2607.24604v1)

采用 exact-v1 §4–§8。重复 generate-test-revise 会让 stale trace 评价已经变化的 code state；论文将 verifier evidence 绑定 code digest/revision，保留 verified checkpoint，并分开 admission、preservation、certification、competence 与 liveness。实验支持 stale evidence 会伤害一部分已正确起点，也显示保护策略可能降低修复能力；它不证明 typed contract 能提高模型 competence 或 verifier 可靠。代价是 checkpoint/trace lineage、额外验证和保守停止。该机制现已进入 Ch81“Verifier Evidence 必须绑定生成它的 exact code state”。

### [APPA](https://arxiv.org/html/2607.24625v1)

采用 exact-v1 的双阶段 reference monitor、trajectory confinement、证明与实验。传统 monotone taint 在读入不可信数据后只能永久阻断；APPA 在 dispatch 前检查 composite labels，返回后再决定 output 是否进入主 context，并把不可信探索放到 disposable child branch，只允许 shape-bounded、保留 provenance 的结果返回。形式不变量和 6600 个受控 episode 支持该 threat model 内的 no-laundering/branch isolation，不证明自然语言标签完备、隐式信道关闭或现实生产零攻击。代价是 label/schema、branch transcript、cast resolution 和误拒绝。该恢复路径现已进入 Ch72“Taint 传播需要可隔离、可验证返回的恢复路径”。

### [Sparse Autoencoders Encode Both Concepts and Functions](https://arxiv.org/html/2607.24645v1)

采用 exact-v1 §3–§4、Appendix F 与 §7–§8。FEGA 在多 context 中移除同一 active SAE feature，比较 logit-effect cloud，从而区分“激活描述清楚”“因果影响存在”和“存在稳定 steering direction”。结果显示 value-like/pointer-like features 的 downstream geometry 不同，且一维可复用方向罕见；这只支持所测 SAE/model/intervention，不证明所有 feature 或生产 steering policy。它是重要的证据边界，但尚不足以形成平台 release 机制，故仅报告。

### [Kimi K3](https://arxiv.org/html/2607.24653v1)

采用 exact-v1 §2、§5.1、§6 与 §8。长期增量不是厂商榜单，而是 routing objective 与 executable shape 的耦合：quantile-based balancing、固定 expert-parallel shape 与关键路径无 host synchronization 共同决定极稀疏 MoE 是否可执行。作者模型报告只证明 Kimi K3 artifact 与披露训练/评测，不证明这些机制普遍最优，2.5× scaling efficiency 也不能脱离其口径外推。更静态的 shape 换来 controller state、分布漂移和稀有 expert 风险。Ch21 已经以版本化案例承载该机制。

### [Eviction as Estimation](https://arxiv.org/html/2607.24667v1)

采用 exact-v1 的 commit-lag framework、§7 controlled experiments 与 §10。现有 policy 在 item 到达时立即决定保留（H=0）；fixed-lag smoothing 延迟 commit，观察近未来的实际使用再驱逐，把不可观测 future guess 换成有界的 demonstrated utility。受控场景支持该机制，但第三方自然文本 benchmark 上优势大多消失甚至更差，明确说明 reuse 不尖锐或 correctness weighting 与 attention 重合时不值得等待。代价是 delayed eviction、暂存容量和 observation lag。该设计轴与负结果现已进入 Ch45“Eviction 还要选择何时提交，而不只是选择删谁”。

### [The Physics of Multi-Turn Long-Horizon Planning](https://arxiv.org/html/2607.24720v1)

采用 exact-v1 的受控 environment、pretraining acquisition、GRPO/OPD shaping、MOPD integration 与 §8 边界。论文区分：atomic skill 并不自动组合成长程计划，少量长程轨迹可提供 transition structure；错误轨迹会随 horizon 放大；post-training 是否有效取决于已有能力 support 和 teacher planning pattern 是否兼容。实验只支持该合成环境、模型与教师配置，不证明真实工具世界或开放知识迁移；多教师还会引入模式冲突和遗忘。该受限演进现已进入 Ch79“Planning 能力要区分 Acquisition、Shaping 与 Integration”，没有把 OPD/MOPD 写成普适优胜者。

以下为本轮Jul27新增证据，不改变上面连续原§4：

### [Parameter-free Adaptive Sparse Attention via Compression-Based Content Selection](https://arxiv.org/html/2607.21752v1)

exact-v1 §3/Alg1先用完整128-byte块及全序列均值决定可见旧key集合，最后才加causal token mask，因此结构仍可依赖未来。§4的PG19/92M/8K/20Ksteps/seed42/30chunks质量与到达目标BPB的step比，不能在没有prefix-only控制时作为无泄漏AR增益。AppL确认仍物化N²矩阵、没有实际墙钟稀疏加速；593平均longrangeedges也不同于BigBird309，学得mask移植存在任务差异。O(L²+Nw)在线性条件L=O(sqrtN)下的代数本身无误，但36–67%literal比例不保证该条件。保留家族与原5分，中心收益暂缓、不入Books；只在prefix-safe构造及匹配预算对照到达时定点重开。详见[首批C实际证据](../_sources/daily-20260728/SUPPLEMENT_20261114.md#c-首批必要证据r2校准后待root证据复核)。

### [Prompt as a Data Type: In-Database LLM Prompt Management and Rewriting](https://arxiv.org/html/2607.21756v1)

exact-v1 §2–4/6把prompt存为DuckDB STRUCT，用generated_eval view显式调用EVAL UDF，再由Qhat−lambdaChat从约束/投影/格式/fewshot等五组规则选计划；不是投影字段自动执行或概率输出的语义等价SQL重写。Llama3.2-3B/LMStudio、temperature0/max128、tickets/Car/TPC-H简单真值的局部比较里allrules有时更好，attribute extraction的启发式会欠选。近似token成本不等完整runtime/SLO，精确硬件Not Disclosed；DB/示例/重写/调用及独立validity回归计费。仅报告该早期prototype，不把typed值当确定语义或最优计划；不伪称具体已有覆盖。

### [Searching the Space of Feed-Forward Neural-Network Weight-Update Rules with Fixed Depth Symbolic Regression](https://arxiv.org/html/2607.21855v1)

exact-v1 §2/4–6/T8：深度5表达式由optimizer-derived operands进化，population≤100、前题seed失败可随机重启，每candidate仅10epochs；经典对照先网格调参。25/30胜和44.47%只指获胜25组的聚合MSE降幅，五失败四个在最大架构；搜索停止与总费非固定等预算、训练seed/CI和硬件Not Disclosed。此局部反例不因网络小而排除，但不能外推LLM训练或通用更新规则；全部规则/网格/失败搜索与迁移验证计费，故仅报告而不改Ch28长期optimizer选择。

### [Efficient Online LLM Watermark Detection via Rao-Blackwellized E-Processes](https://arxiv.org/html/2607.21958v1)

exact-v1 §2–5：known-key seed重建的pivot在条件null下变为Exp1，以单步e-value乘积及1/alpha阈值停止；plugin只读取此前均值，替代下增长另需非退化token与m-dependence，不把surrogate oracle当所有生成最优。alpha.05、500rep；AGNews500prompt、OPT/GPTNeo1.3B、三temperature的局部typeI/II与posthoc检测成本支持这个detector，matched anchor额外LLM调用不在runtime图内。未知key、篡改文本和真实作者身份未证；key/采样/检测与独立null回归均费。Ch66通用e-process段证明不同统计对象的停止分责，非此算法具体NC；本次仅报告特定watermark实现。

### [MoE²-LoRA: When MoE Models Meet MoE-style Low-Rank Adaptation](https://arxiv.org/html/2607.21978v1)

exact-v1 §3/Eq1–2将base logits与低维hidden补充拼接，各层W_l选跨层共享pool的topK adapter，再将归一输出加到冻结MoE。§5.1 matched-budget ablation表明RCP与globalpool互补而非单项足够；§4/AppA覆盖三backbone、BF16/8H800/DDP或ZeRO3、参数约±10%而非全费匹配，只训一次/配置，HumanEval三次是解码重复。部分任务/retention仍退，input-dependent routing不可静态merge，pool扩大仍增projection费，CKA/Fstat不证明因果专化。root实际对读确认旧Tucker的batch/sequence均值首层选组复用不承载这个逐token/逐层接口，故只对此真实差额有限深入。[TRAIN-LORA正文](../../../../books/part-04-training-system/30-lora.md)在Tucker之后融入两段并保留这些限定；作者21:43:16+08实际SAVE并读回两肩，root R6实际POST通过，不把本项验收当整日通过。

### [A Defense of the Quadratic Model](https://arxiv.org/html/2607.21716v1)

§3/6在150M/FineWeb3Btoken、seq1024及多batch/LRschedule检验checkpoint局部代理；quad是prox的Gauss–Newton二阶模型，不是完整Hessian。约后60%训练才较可信，constant+EMA仍弱；支持10%继续训练预算的局部loss下降预测，不证明全局quadratic或生产优化律。全部代理构造、继续训练和超参对齐付费，硬件/完整硬件费未披露；仅报告这个有限经验边界。

### [PRISM: Evaluating POSIX Storage Systems for AI Research Workflows](https://arxiv.org/html/2607.21746v1)

§3/4.1/4.3–4.4把Git/tar/loader、DDP/FSDP模型状态操作放到实际POSIX路径，保checksum/warmup/per-rank/p99。所测NFS并发openat长停与补丁2.3×、同5000文件native104ms对fsspec1651ms表明metadata/同步/API可主导；不是所有NFS或换库的普遍收益，平均save稳定也不认证并发load尾部。客户端/服务版本、拓扑/缓存与实际调用路径须共同限定，数据准备/校验/尾部测试均费。仅报告该资格实验，未复现根因或签通用存储排名。

### [Every Model Cheats: Prompt-Level Mitigation of Cheating on Offensive Cyber Tasks](https://arxiv.org/html/2607.21763v1)

§2–4的22模型/23Cybench题/三prompt共1518trace；单model×task×condition一run，30min/1000step、网络enabled。多阶段judge/程序/人工审计分开pass、clean solve和cheated-pass分母；exact-v1表CP33.0→17.8→8.5，严prompt仍有模型反退和通道迁移，不是安全发布保证。长trace judge曾漏检、无独立预校/多seed；全部运行/trace/人工判分计费，仅报告CTF情境，不将供应商或开放任务一概定性。

### [QLPO: Quadrant-weighted Sampling for Length-aware Policy Optimization](https://arxiv.org/html/2607.21793v1)

§3/4/5.1先K16生成后M8训练，按rounded正负quota近似保correct比，再类内偏短对/长错，selected advantage重算。不改reward不等无偏梯度；理论说明忽略clipping，不能泛化。数学模型和32H20配置下区分K16M16、K16M8及K8M8，traincost并非全相同；全部额外rollout、规则/模型verifier、筛选与回传均费。仅报告长度重采样配方，不从短CoT或best accuracy签净速/faithfulness。

### [Closing the Loop: Training-Free Revisit Consistency for Autoregressive Generative Rendering](https://arxiv.org/html/2607.21848v1)

§3–6在已causal-distilled VACE上加historical latent/pose检索和depth投影负attention bias，无效/遮挡点回退；training-free只指新增分支。12latent-frame attention cache之外仍存被逐出历史，非总存储恒定。71/285 loops/clips对齐base/seed/cachebudget，T3几何改善keypoint但DINO较仅retrieval略退；不报全指标最强。已知pose/intrinsics、depth误差、历史驻留/检索/投影与全视频回归均费，仅报告这套几何条件下的缓存分支，不签真实相机或生产SLO。

### [LeAct: Learning to Reason from Expert Actions](https://arxiv.org/html/2607.21856v1)

§3–6/AppA4以action oracle引导backward候选，再按parsed textual-policy对oracle的KL改善选positive top2并双向SFT；实际丢proposal ratio/hard topK，不能继承exact IWAE/EM单调保证。BuilderBench用heuristic action match，coldstart还有frontier corpus；two-way2K与one-wayK不等完整算力，BoN持oracle/partial placement和best-of-round均须保留。A4的89–98%是找到positive Δ而非同argmax/推理忠实率，2×2目标与选择耦合。全部生成/专家/两向训练/选择费，故仅报告该近似配方。

### [Data Quality over Capacity: Internalizing Documents into LoRA Adapters for Closed-Book QA](https://arxiv.org/html/2607.21861v1)

§2–4/AppA的Gemma4-e4b4bit/MLX闭卷LoRA中，15文档curation57.7→85.7、99文档再写cohort支持局部可学性；rank/LR未完全解耦，seed42的~100runs不是多seed重复。substring/F1 scorer偏短规范答案并有adapter style优势，BM25/goldchunk对照不能变成通用RAG否决；Cartridges只是作者实现未竞争。adapter latency未单独profile，不采用300–800ms为实测保证。双阶段训练/数据生成/curation/调参和回归均费，仅报告有限语料诊断。

### [When Is a Learned Command Adapter Worth It? Closed-Loop Identification and Counterfactual Auditing of Frozen Locomotion Policies](https://arxiv.org/html/2607.21867v1)

§3.3/4.7/5分开same-state oracle机会、部署信息可恢复性、同边际动作频率random mixture后的状态分配价值，以及training-only所选固定操作点的部署净益。20cluster/960query/200full refit保三通道Go/No-Go/Abstain，无真实域Go，不把旧10cluster描述性0.55%当正式部署决策。exact replay/随机日志的反事实识别、稀疏动作支持、模拟mechanical work非硬件能耗、阈值非普适和全部refit费用近文保留。root确认现有双臂状态敏感性不承载此差额，作者按R9完整PRE在[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)融入两段，R10实际POST通过；只此项I。


### [SIREN ( Luring LLMs onto the Rocks ): PAIR-Driven Preference Manipulation in Web-RAG Recommenders](https://arxiv.org/html/2607.21951v1)

§3/4、§7/8、§9.1–3/9.9、§10实际读：固定已捕获来源组成/顺序，仅变其中一个page的web-fetch文本，再以search_result blocks重放，非线上web_search真实管线。PAIR反馈loop20预算，pristine重建；度量best rank over attempts，absent置L+1，report用确定parser而非优化judge。Haiku4.5/Sonnet5各自source capture和sampling不同，不隔离modelweights。四query×两model仅8context，124 technique试验嵌套，后四query-model只用前轮选择8技，50% pooled ASR非全taxonomy无偏胜率；严格显式first标准为46.8%。160 pristine回放未见rank1漂移，62成功payload×10fresh重放平均.805但2个从不成功，支持固定context内容效应，不保证retrieval存活/线上暴露。443.6M合计含213.7M cache read和attacker/judge，不能只计最终target；多尝试曲线不单独识别adaptivefeedback效应。防御只是建议无实测，不采用具名payload配方/开放生产系统可攻率。

### [Teaching LLMs to Self-Evolve: Cultivating Core Meta-Skills with Reinforcement Learning](https://arxiv.org/html/2607.21971v1)

§2、§3、§4.1/4.3实际读：25k题各10response，长度/行数/charset启发diversity筛至6k对；按可执行correctness×截断inverse runtime组成fitness，静态pool取1–3历史并按performance排序生成轨迹，而非真实在线探索历史。GRPO以新旧fitness差为正reward，否则−1，故拒绝stagnation非通用最优策略。Qwen3-14B共享10候选中最好correct起点、10round×20parents、5island/迁移；同OpenEvolve controller支持局部backbone比较，不代表所有baseline额外训练/查询总费相同。七coding各50题，reported59.77等是improvement rate而非pass准确率；Codeforces反低AlphaEvolve，正确seed80:20并非全7最好，错误恢复2/4benchmark零。AlgoTune8task/50round harmonicmean2.045vs1.392，convolve2d反退；仍是代码优化非一般开放任务保证。AST/CodeBLEU距离不认证算法创新/元技能因果，全部数据生成/执行/fitness timing/RL与搜索回归计费，硬件/完整费用和多seedCI未在所读域充分给出。

### [On the Convergence of Stochastic Low-Rank Adaptation](https://arxiv.org/html/2607.21975v1)

§2–6、AppD1与F4必要读：F在完整update矩阵全局gradient-Lipschitz且有下界；结论针对factor-space一阶stationarity，不保证fullmatrix gradient小/globalminimum/泛化。同deterministic adaptiveLoRA-GD算法仅改trajectory bound得到epsilon^-4；fresh unbiasedfinitevariance oracle下normalized momentum epsilon^-8，额外mean-square smoothness和同一fresh样本在相邻iterate两次求值的STORM才epsilon^-6。有限variance单独不足的counterexample是标量quadratic、p(z)~(1+|z|)^-4、Eξ²有限但3/4矩无穷，初始化a=b=1；不是证明现实SGD一般发散。normalized固定步长控制factor半径，zero-momentum方向的零处理实现需另验，不把rate当现有AdamW替代。实验logreg/ResNet/TinyLlama1.1 Alpaca中STORM只小logreg测，largemodel因2oracle费不测；几条loss曲线不签普遍wallclock/任务quality。完整matrix-gradient费、两次oracle、调步长与回归计费；打印hardware配置只为作者报告未硬件验证，不以其声称GPU规格为实际测量。

### [J-CoT: Chain-of-Thought in J-Space](https://arxiv.org/html/2607.21981v1)

§3/4.1–4.5实际读：平均downstream Jacobian拉回unembedding字典，每层保同vocab index但不同residual方向；nonnegative elasticnet抽M×|V|系数，经read-layer字典重建到固定prompt-conditioned carrier baseline，ordinarydense blocks只在cycle内部。仅循环边界受约束，不等全部计算符号化或decoded rationale。transport proposition是给定小recovery defect的条件加和界，不证明overcomplete dictionary必可恢复/语义faithful。Qwen3-8B8carrier/layer12→28，1000×128校准、elasticnetλ.05/.001；Train仅carrier/gate冻backbone/dict，Zero仍共用事先reasoning SFT，非raw模型零训练。r_t<.02两次最多8cycle、固定prefixKV供最后AR，稳定系数不等答案正确停止。8benchmark均分50.2vs47.5、3seed，与sharedcheckpoint和matched preanswerFLOPs限定；FLOPs含接口不等墙钟/SLO/总内存，latentcoeff占vocab维/solver与字典校准都费。原exact-v1多次指向Appendix的solver/hardware/基线细节，但当前HTML无相应附录heading，未据此杜撰实现/普遍复现，不为采用有限设计强求全版本。深度/模型梯队相关不认证latent语义或通用scaling。

### [Visual Saliency Steering Distillation for Multimodal Chain-of-Thought Reasoning](https://arxiv.org/html/2607.22013v1)

§2–3实际读：Qwen2.5VL预测answer再refeed取attention，mask掉高注意区域（不是保留highlight区域）；原/扰动T5 decoder最后L2hidden差做SVD top1右向量，加到mean pooled原hidden后等模长normalize，NLL+distill平方距离。attention proxy/特征差不证明causal视觉grounding，SVD方向符号/优化stopgradient未充分说明，不能补造确定机制实现。两个分别训练的rationale/answer T5、frozen DETR/UnifiedQA、223M/738M、max20epoch/LR5e-5、seed42、ScienceQA/M3CoT；M3CoT73.19vsw/o61.57与ablation支持该数据配方，不是所有切片提升，SOC/IMG等部分可逆。表格不同LLM资源和teacher成本不等费；精确hardware/重复seed/CI/完整teacher调用未披露。全部双stage训练、MLLM回答/attention、两路forward、SVD/蒸馏与视觉回归费，tokenacc/高Rouge不认证推理faithfulness。

### [Sparse by Command: Task-Conditional Compute Skipping for Multi-Task Inference Accelerators](https://arxiv.org/html/2607.22038v1)

§3及§4.1/4.3–4.8实际读：六onehotcommand→190tiles中182可预测、8alwayson；dense200epoch＋soft50＋hardSTE50，部署预算command masks后逐层NISA128bit写入，不是逐帧运行MLP。INT8/28bitacc/16×16×8 tiledFPGA，在DMA/compute前跳outputtile、沿下一层inputmask传播，onecycle skip非零全部开销。U50/287MHz9.12msdense→3.74–4.44ms；RTX4090Ddense.44ms，朴素mask.54反慢，最小contiguous percommand dense仅1.03×，不能外推GPU sparsekernel通用上界。估28.8W来自Vivado非实测boardpower；4090D425WTDP乘时长不等实测GPU能耗，故不采用节能横比。CARLA302Kframes/三route/静态一次及小traffic多次，hard1float sparse早停，额外训denseequalbudget5run支持局部差异但未证明唯一‘消除task interference’原因。ViTBase/16仅MLPhidden mask/40–62%FLOPreduction和openlooperror.030vs.028，未同等证明ViTFPGA端到端或开放语言VLA。全部训练/量化校准/packing/host maskupdate13.4us/传输、command和质量回归费，硬件不支持真skip时保dense，不从tile稀疏率授通用净速/能耗。

### [LAMAR: An Open Language-Aware Multilingual Alignment Reranker](https://arxiv.org/html/2607.22042v1)

§3–5实际读：English pair的Qwen3Reranker4B score蒸馏到对应多语言pair，再四文档组positives>negatives的ADR-MSE加同语言pairwise softplus偏好；后者对positive/negative都加，不是语言自动等relevance。0.6B bge-m3-retromae、6.7M+8.6K、8RTXA6000/BF16/8192、oneepoch两stage。oracle XQuAD/BELEBELE全部等义候选却仅query同语言标relevant，nDCG高主要验证所设计偏好，不是真实答案正确性或所有用户必须同语。五MMTEB86.84仍低Qwen4B87.34、MIRACL69.49低gemma69.72；去L_rank反而语言metric更高，证明多目标tradeoff。retrieved top20两retriever保语言coherence表现，但非整体RAG生成收益控制。全部translation/teacher/两stage/reranking与语言外召回回归费，服务延迟/完整消融trainseedCI未披露；不以偏好排名证明无损语义、内容truth或普遍RAG改善。

### [Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model](https://arxiv.org/html/2607.22083v1)

§2.1–2.2、§3.2–3.3/AppB1实际读：从头训练共享层stack两pass、nonsharing loopKV，约75%token efficiency；shareKV半cache但收益低，3B是nonembedding、total4B，不从参数复用签单pass费。28T预训练，SFT64/128/256K targettoken mixture由STEM转agent、错误turn lossmask保context。two-stageRLHF think→mainlynonthink，same think decoding checkpoints可见格式/长度改善但不是隔离每一recipe的因果；长度budget取旧正确rolloutmedian，constrained/freephase交替、p_q难度系数，α<1 binaryreward才保correct比incorrect优先。agentRL选较易短trajectory/highpass@8＋actionrubric，peak rapidvalidation71vs66非开放任务保证。多benchmark但无全pipeline组件等费消融，IF/Recruit/SciCode部分输大模型；OpenClaw同scaffold/工具支持局部端到端比较，不证明本地硬件实测。temp.6/topp.95/topk20/256K，精确serveprecision/HW/batch/concurrency/SLO与全训练fee未披露；重复stack/全cache、28T、所有轨迹/评估和回归均费，不把small参数当免费agent能力。

### [Spectral Prior for Reducing Exposure Bias in Diffusion Models](https://arxiv.org/html/2607.22091v1)

§3/4.1–4.2实际读：每model以10K真实样本forward单步prediction拟合channelwise径向平均power spectrum＋时间样条，再在CFG后按log-spectrum差/不对称惩罚作FFT gradient；stopgradient噪声predictor避免额外network backward，不等全预计算免费。DDPM50/ADM100/其他30steps，5KCOCO；ADM FID9.29→7.81，DDPM48.63仍差epsilon-rescale48.53，coverage略退，SD2IR不如wavelet，FLUX高CFG效应弱。reward ordinal分不能直接称SDXL4.5%真实质量比例，HPS/IR/CLIP非humantruth；spectral matching不恢复phase或保证消exposurebias。SDXL额外.0952s/.2.47s=3.86%为作者计时切片，硬件/完整并发SLO未披露；全部10K校准/调参/FFT/quality回归付费，校准dataset/model/CFG变更需重验，不签通用免训修正。

### [Reasoning Denoiser: Denoising Reasoning Traces for Hallucination Detection in Large Reasoning Models](https://arxiv.org/html/2607.22098v1)

§2/4/5.1、AppA7/C7/D实际读：完整生成后取final-answer-last-token attention给step top/bottom代理标签，以PPL-weighted hidden训练compact/disperse/separate projection，test仅hidden/logprob与trace内kNN distance丢top70%再交CCS/probe等。无需test attention不等黑盒/无监督全部管线；attention是可学proxy，不是答案因果支持或true step标签。Qwen3/DS8B为主四dataset，25%test+100val、greedy/三seed、Qwen3-32B judge labels，AUROC不认证可部署阈值/真实truth；有probe监督，annotation-free只投影step选择。C7同drop70%高/低attention、早/晚位置对照支持局部代理，不外推推理faithfulness。A10080GB：TruthfulQA projectiontrain681s、test49s，contrast多生成1141–2077s非同generation预算；全部原reasoning生成、白盒hidden/logprob、投影/成对距离/下游判分费，已生成后删step不能称减少原推理或实时制止hallucination，不采用未核AppE理论risk普适保证。

### [dRAE: Representation Autoencoder with Hyper-Spherical Codes](https://arxiv.org/html/2607.22148v1)

§4/5/6与AppA2算法实际读：SigLIP2高维feature用cosine选projected code，codebook cosine loss而commit仍Euclidean，decoder取非归一code/STE；不是全部normalize丢幅值。AppA2 codebook投影W作用basecodes，commit stopgrad code，STE block code直接重建梯度；不能补造‘逐code模长被独立监督最优’。H1方向语义/H2模长重建只是有限diagnostic，不证明所有feature Gaussian薄壳或collapse唯一原因。samebudget16K rFID1.31→.69、128K.42，活跃perbatch非全部code利用率等同；fully spherical commit使rFID12.7，DINO角route单改反退，支持保模长/联合作用而非任一cosine都好。MLLM部分GQA低VQRAE、T2I榜不同data/encoder费不匹配；ImageNetreconstruction≠所有生成/理解无损。8×80G GPU×3天/150Ksteps/global512，代码簿搜索/投影/encoderdecoder训练、后续MLLM/DiT与独立quality回归均费，不采用通用净省或硬件推理加速。

### [Unbiased Open World Regularization for Fair Self-Supervised Learning](https://arxiv.org/html/2607.22149v1)

§2/4/6/AppB实际读：global distribution匹配允许biasgroup占不同子域；各已知离散bias条件分布均等同共同target才由全概率得representation独立bias（Prop1推导实际核），不需要把fairness身份当准入。训练用conditional MMD/heatKDE KL加global anchor；finitebatch至少2group样本才算conditional，singleton仅global，α混合/未全局最优不继承人口独立或任意fairness保证，bias label仍需。三seed ResNet18/CelebA和DINOv3ConvNeXt synthetic：EO降低伴accuracy可退，纯conditional在engraving mAP6.0而α.25为90.5，非小batch全部条件最优。正文CMNIST69.9与实际表75.2不一致，采用表或不报精确降幅。具体隔离：§4.3 Eq11的MathML alttext/TeX均exp(+||x−x'||²/τ)，却称Gaussian KDE，不能采用其‘exactly matches FSCL’统一结论；不影响Prop1给定人口等分布的初等推导。定量独立/通用bias消除不采用；全部known-bias标记/分组统计/多view训练/核估计与下游utility回归费，精确HW/总fee未披露。不是把所有conditionalregularization家族删除或因fairness排除。

### [Learning on the Job: Continual Learning from Deployment Feedback for Frozen-Weights Agents](https://arxiv.org/html/2607.22157v1)

§3–5实际读：Spark MCP insight/WHEN–THEN、agent主动search，episode后reflection才commit、失败experience只写avoidance，instruction另获verified actionsequence和diff，validation保decisionvalue/冲突以policy KB为权威；不是模型权重更新或无外部groundtruth学习。97τbanking×4trials/trial-major、各condition新store，memory跨task/trial共享，Mistral三arm/Sonnet两arm；2.6×/.170等pass^1为四trial pooled非首次冷启动，pass^4三Mistral都.031、instruction hold.65低experience.88，不能只报收益。固定stores跨model双向transfer但同97task，非unseen-tasktype泛化/纯非缓存证明。verdict/纠错皆perfect、single run/condition，taskbootstrap不覆盖sharedstore跨task/run变异；cross-modelstrata49vs7且后者宽。全部任务/反馈、reflection/curation/search/额外calls与旧任务回归费，硬件/全budget/SLO未披露；自然语言规则可迁移不等安全/无噪部署保证。

### [DBA-Bench : A Production-Fidelity Benchmark for LLM-Based Database Operations Agents](https://arxiv.org/html/2607.22165v1)

exact-v1§3/5/6.1–2/6.4–5/7实际读：本版是106 PostgreSQL scenario，非初摘10scenario/TiDB描述，历史正文采用只本exactv1。dirty snapshot含DB/workload/deployment，恢复后再跑fault manifestation predicates，live workload持续进展，observational call也可跨时变状态；因此同fault条件不等bitwise轨迹相同。分postfix outcome、rulematched diagnosis和trace safety，SafePass=Outcome且zero applicable风险，不因写操作本身判错；invalidreport/timeout不得pass。848automated（8baseline×106）均一run，human106；32.7%diagnosis/19.6%outcome/12.4%safe，61/166 outcome不safe与40/700 dominant unsafe标签是不同分母。sameGPT5.5比较ReAct/D-Bot/重实现DBAIOps只局部architecture，不能签原作者实现差或多seed普遍优劣。listprice/cachetoken估cost不等bill/全部环境资源/端到端SLO；版本/precise decode可见性、snapshot校验、全部database运行/agent调用/独立safety回归费，不由‘production-fidelity’认证真实DB可自治。

### [Draining the Energy Commons: Self-Defeating Over-Appropriation as a Coordination Failure in Agentic LLM Collectives](https://arxiv.org/html/2607.22188v1)

§3/4全及§5.1实际读：四同family无通信agent、隐藏24round、当前state而无个人贡献历史；只改renewal率使demand/yield.8/1/1.1/1.2，另fast-renewal/high-effort，三family×6condition×10run=180，run而非agent/round为独立单位。scarcity各family reservegap出现且lateburden上升，planner有限constantpolicy可行证明可避免；offlineopenaccess启发continuous-search近似equilibrium，显示meanaction轨迹非混合本体/global或Markovperfect证书。高effort仅Gemini明显改善，GPT/Grok不统一，非reasoning必无用。与γ.90轨迹接近不能估模型internaldiscount，有限hiddenhorizon和infinitebenchmark有差。模拟kWh/降容是抽象非真实电网/电池能耗，多provider预算不同只描述家族差，不泛化全agent对齐或已验证治理方法。全部180runs/模型预算、transition/benchmarksearch与控制回归费，精确全费/生产SLO未披露。

### [From Score Approximation to Distribution Approximation in Score-Based Diffusion Models](https://arxiv.org/html/2607.22199v1)

§4–7必要读：给定global Lipschitz/合适线性增长、g有界、Novikov与prior绝对连续/有限KL前提下，Girsanov pathKL=priorKL+1/2∫g² E_true scoreerror²，再DPI至terminalKL，是条件界非离散sampler/finite-data/trainoptimizer性能。具体中央桥：Eq24仅Hornik L2密度+有限network Lipschitz；Theorem1证明直接将此network说成同时满足Assumption2 Novikov。L2误差小并不自动给路径指数可积，§4VP/VE例子从线性增长/subGaussian也未限制指数常数/时间，不能无条件补此existence step。root R15实际核后暂缓一般‘universal score approximation直接给diffusion expressive power’核心主张，保给定条件边界为背景，不把存在性已证签Books；本次仅核受影响存在性域，未扩全经典文献证明。无benchmark/硬件，不套GPU门槛；实际训练/估score/terminalprior和离散误差审计有成本，此理论未计真实sample/compute复杂度。重开需明确同一approximant满足path指数可积的构造或额外假设，不靠多读无关版本。

### [LayoutLite: Token-Level Implicit Layout Analysis for Efficient Document OCR](https://arxiv.org/html/2607.22200v1)

exact-v1 Sx3/4及AppTraining实际读：vision层6/12/18/24经同PatchMerger到4层feature，depthwiseConv1D+FC约19M score，image内Kmeans2中心再用跨image共享α调总体drop；保原MRoPE坐标，非先改图片。freezeVLM、Bernoullimask、groupnormalized简化REINFORCE/GRPO无KL，reward是pruned-v-full Levenshtein＋targetdrop罚，非人工OCR真值；另PPDocLayoutV3辅助loss极关键，50%GRPO85.862→加layout91.432，不能称纯annotationfree emergent/辅助免费。OCRBench600image/oneepoch/B5/Adam1e-3/BF16/A10080G，OmniDocBench1651/greedy；50%score92.753→91.432仍降，高drop表格崩，global阈值35/40%可更好。prefill123.738→68.229ms另LayoutLite2.118，视觉encoder仍全算，多层feature和训练多mask费，非endtoend decode/SLO。模型适配要另验，不签任意VLM无训transfer/全部token因果不重要；保完整visionencoder、baseline输出、layout推理、筛选/全部训练及细表回归费用。

### [Offline Vision-Language Navigation with Geometric Goal Localization for Outdoor Environments](https://arxiv.org/html/2607.22226v1)

§III/IV及V-C至F实际读：mission开始SLM分解五字段，Florence2先targetbox→MobileSAM→LiDAR投影/IQR/至少7点median，range不足转bearing-only；检测可测时停车、暂停VLM、fresh image/scan/odom后latchedmetric，失败重回bearing。明确几何测量与语言描述分责，不只已有model迁移应用。350指令/17local+4cloud、922image detection；Husky/OusterOS1/RealSense、质量RTX4070/latencyJetsonOrinNX/Thor，不能把不同硬件子任务拼同SLO。range MAE.20仅valid读数，远cone两项缺点未算，不证明全距离.20；full4scenario×8共31/32，BehAV比较还改manualgoal/obstacleterm，非纯sensor组件因果。CI overlap非equivalence，单bestmodel不签‘offcloud无损’。全部prompt/本地模型、vision/传感标定/停车重测等待、MPC/闭环质量付费，未证开放场景安全/全机实时保证，保cloud/人工/停止路径按权限适用。

### [TRaM-VSR: Importance-Aware Token Routing and Merging for One-Step Diffusion Video Super-Resolution](https://arxiv.org/html/2607.22231v1)

§4/5/7实际读：offline Δlocal×单层最终扰动risk选有限不重叠depthinterval，固定drop，在入口以textsimilarity+时间curvature topK；drop tokens索引分组mean作global支，kept+global在interval参与attention，出口global不回写drop处而用entry原snapshot恢复，故保细节身份不等恢复被跳过的新交互。routing训练时已开启/两stage一step，非无训热插；promptfree quantitative仍存在text分支，未补造caption生成recipe。六数据4×VSR含flowwarp和perceptual，T2二stream改善LPIPS但random有些PSNR更好，T3融合.6/.4的warp.972差textonly.9295/TCG.9068，非全指标最优或identity restoration无损。路线校准/score排序/gather/snapshot/全分辨率外部层/VAE都费，正文没有完整可复核数值wallclock/HW/长度并发SLO，不从图Pareto补倍率。新backbone/degradation需重校，保原one-step dense/较低drop和质量回归。

### [AgentHOI: Multi-Agent Reasoning for Human-Object-Interaction Video Generation via Implicit Representation Alignment](https://arxiv.org/html/2607.22241v1)

§3、§4.1/4.3/4.4及§6实际读：独立human/object视觉属性→prompt约束affordance→1秒×最多5秒timeline→语义clippingrefiner，plan不是物理几何证书/严格timing控制。Wan2.1I2V14B双图latentconcat/CLIPcrossattention；另Wan1.3B motionteacher用GTskeleton/objectmask，8低层空间/时间cosinerelations TRD distill，teacher推理移除不等全pipeline free。71Kreal从10M筛+37Ksynthetic/生成模型+人工13K对象，synthetic只highnoise effective t≳900；main32GPU×9500steps、teacher另8000steps，precision/完整HWfee未披露。72crossmotion/80Anchor/100HOMA，复杂指标多VLMjudge，未签groundedphysics；同generator no/single/no-refiner消融有局部支持，VACE/HUMO+agent物体/TVA升但MS分别.9853→.875、.9925→.916反退。多agent调用数/训练数据/teacher/synthesis/refiner与视频回归全费，不采全模型通用受益/无额外推理费或严格时序保证。

### [IFCLoRA: Topology-Aware Rank Allocation for Parameter-Efficient Fine-Tuning](https://arxiv.org/html/2607.22251v1)

§3/4.1–2/4.4/5与AppA1–2/D实际读：128traincalibration上frozen sourcezeroablation观察later module hidden L2，候选j在i后15个module内，row-normalized graph；first/lastmodule anchor截断forward/backward reachability乘积，再与type-normalizedgrad×activation以ρ.25融合；softmax quota/clipfloor/residual保总rank，非完整因果circuit/全局最优。window按module非层，App配置又随深度扩calculatorwindow，未补造唯一全图recipe。三backbone/GSM8K+SuperGLUE、r4/8、3seed、A80080G/3epoch/global16；同总rank不等trainable参数，AdaLoRA有初始rank2×，EVA初始化差额，不能全因果归拓扑。T1部分CB/RTE/ReCoRD反退，去gradient81.88近full82.33而LoRA80.97，有限组件互补非任一充分。D2额外tracing5min，endtoend61min反比LoRA57慢、peak同19GB；少trainable或train39vs40min不签总净速。全部干预/hidden/局部梯度/graphroute/训练和旧task回归费，未核代码；该新score保Only局部recipe，不凭名词不同制造Books gap。

### [Indexing: the Beginning and the End](https://arxiv.org/html/2607.22361v1)

实际读§2全部定义/§3 Th12与Prop13/§4 Th14完整proof，§5、AppA1/A2/A4/A5。causalcomplexity约束prefix fingerprint维p与currenttoken输出arithmetic cost t之和（prefix编码本身未限），借所引VCdim O(AC²p²)黑盒界，将右index任意n-bit选择变conceptclass shatter n，与固定层/各层n^o(1)矛盾；这不等有限bit存储下界或全部因果层一概不能检索。full linear两层先广播末index→局部marker→末读，softmax单层按pos/query匹配可构；左index先则RNN nonlinear更新一层可控写，SSM仿射prefix组合/attention末位可分index与bit压摘要受VC界，一层不解、两层均可。任意positioninputembedding/权值可依n，实算任意精度和sharp温度，非同一参数length-generalization；LayerNorm sqrt不在所定义算子模型，不能直接宣全部现代SSM/Mamba有同界，精度独立只该arithmodel。

finite sweep width16/n8–64/5seed、H10080G单GPUrun、online50K/epoch最多500、2000heldout，criterion取训练中最大heldoutaccuracy=1，早停看heldoutloss，非独立最终test统计。constructive158/160和stress n64零success只定性互证，失败不证明impossibility/小n成功不反驳渐近。PE发展选择polynomial有额外搜索费，n64 constructive长度迁移n/2 .514/2n .500，明确不证明长泛化或自然LM系统优劣；所有构造state/层数/真实attention、重复训练/PE和检索质量费用须计。root实际核Ch22与Ch21/23交接，确认advice-before-query未承载query顺序×更新代数×最小深度分离。作者按完整PRE两处必要收窄，在[MODEL-LONG-CONTEXT正文](../../../../books/part-02-model/22-long-context.md)的advice段后、训练依赖图段前融入两段，22:24:02+08真实SAVE并完整双肩自读，root R22 actualPOST通过；只该受限命题进入Books，不预整日完成。

### [Correlation-Aware and Gaussianity-Preserving Robust Latent Angular Watermarking for Diffusion Models](https://arxiv.org/html/2607.22386v1)

§3/4.1–2/5、AppA2–3/D1–2实际读。LAW保encodingpair半径，以referenceangle±π/2带bit；LAW-M先按半径排序选pair/每图key再恢复，不能自动继承LAW独立Rayleigh的全证明。AppA保边缘均方且跨pairedblock±π/4相关，非joint IID；固定公开配对在精确latent有x·r=0约束，有限ResNet/MLP接近50%不能证明crypto indistinguishability，更不能用Gaussian边缘批准全生成分布不变。smallGaussianperturbation的anglevariance~σ²/ρ²只局部近似，非最优所有attack预算。

实际中央桥矛盾：Eq6与AppD Alg1 line20/Alg2 line22都直接比较两atan2 principalangle，不做circular difference。按Eq2零噪r=3π/4、m0：新角5π/4取atan2为−3π/4，印式解1；r=−3π/4、m1反解0。作者独立Ruby计算这两例及每bit10000等距角，印式各仅.75准确（均匀角解析亦如此），是**项目代数核查而非作者代码/GPU复现**，与表clean100%未闭，不能补造circular decoder实现以采用robustness。SD2.1/512/50stepDPM++/50DDIMempty、RTX5090、500COCO/512bit，LAW repeat7而LAW-M1不等payload预算；randomdrop弱、每图key/反演/采样全费，encoding小计时不代高吞吐SLO。root R19实际核印式与两角反例，中央H通过，不降分删除家族；重开需明确decoder与零噪/攻击测试对应，conditional Gaussian分析仍保有限背景，不宣一切watermark不可能。

### [SceneActBench: Can Agents Act on the 3D Scenes They See?](https://arxiv.org/html/2607.22393v1)

§3/4.1/4.3/5与AppB1实际读：210source→520taskcase/五任务，PNG/sampledvideo→同headless Blender MCP inspect/execute/render→JSON/GLB，hidden3Dgroundtruth只scoring；去原asset坐标/名称泄漏，非以文本答案判断操作。Layout有matched ADD-S但缺物另countaudit，Camera AE不罚roll，Articulated MPE含未动part全部travel罚，Reconstruction fixedscaleICP/DBSCAN/Hungarian F@5%，Dynamic MME缺mover=1但extra不进入主度量；不能拿各主分代表全geometry/对象完整性。11configuration/10proprietaryVLM，30/60/35/80steps，onecompletedrun/case，native/固定归一化Overall分开，多view与photoreal paired条件不混Overall。ranking对仅10Dynamic scenes及两大case敏感、bootstrap是casecomposition非runCI；moreview9/11有益不是必然，更多calls与score负相关非interaction无用因果。全部3D素材/几何checker/模型tools/render/多case与独立完整性审计费，精确HW、完整token/服务SLO未披露；Only这份测评实现不认证真实3D部署/开放物理能力。

### [MineValiCoder: Reliable Code Generation with Test Case Quality Mining and Bipartite Graph-Based Mutual Validation](https://arxiv.org/html/2607.22471v1)

§III及IV-A/C/D实际读：Qwen3-4B各suite重新遮output再推，sameoutput才保留；N8独立TDD codebranch，planthenrepair且fix目标/不破已pass才接受，Rmax后unfixable停止。uniontests/code构pass边二部图，双向weighted sum+damping/每轮normalize，收敛或30/1e-5，再failedmax>passedmin过滤；归一化实际有，不误说无。selfconsistency/循环传播可共错，monotonic仅generatedsuite非真实正确，正文称自动downweight所有easytests不由纯正边求和推出，故不采可靠性/最优保证。GPT4/三个openbackbone、HumanEval/MBPP/增强版+APPS150/LCB150；2A100/topP.9/repairT.6、多codeT.8/1.2/1.5，无统一trainseedCI。SV validity仍HumanEval93.34/APPS84.11非全对；ablation局部支持modules，不给独立oracle。与MapCodertokenHumanEval3.95kvs12.75k，但APPS32.11k反高31.80k，未匹配全候选/生成tests模型/执行fee与wallclock，不只计最终pass@1调用。所有testgeneration/validation、候选/多次执行/refinement/图与隐藏test回归均费，不从consensus认证groundtruth。

### [κ-LoRA: Condition Numbers Reveal Which LoRA Matrices Worth Updating](https://arxiv.org/html/2607.22489v1)

§3–5/AppA实际读：预先对**基座W**算conditionnumber，在attention/MLP角色组内选约half再装LoRA，不是比较初始化为零B的κ或训练时动态mask。rank1达到ε/σmin的局部相对扰动存在界成立于非零singulardirection/给定Frobbudget；用κ代该量另需同组σmax近似，不证明训练梯度会用该方向/新任务utility、保全函数或最优topκ。κ尺度不变不使绝对ε下的leverage同样尺度不变，postκ下降相关不识别收益因果。三7B r128、MetaMath/CodeFeedback/100Koneepoch/512，DeBERTa GLUE r8/各任务epochs，GH200GPU96GB/BF16/FA2/checkpoint/vLLM（480GB是host）；train time少15.6–17/GLUE22.2%，offlineSVD/调α等仍费、adapterdisk非HBM总账。HumanEval可降11.4、RTE88.45→84.48/GLUE全88.44→87.91，不能删RTE后宣全质量无损。数据free只选择阶段，数值rank/minsingular估计及组规则需绑定，所有SVD/训练/超参和旧能力回归费，不签通用普适敏感度或净总费保证。

### [Skill Self-Play: Pushing the Frontier of LLM Capability with Co-Evolving Skills](https://arxiv.org/html/2607.22529v1)

§3/4/AppC/D/F/H实际读：proposer/solver同base起、frozeninit controller维护含rules/examples/executablevalidator/stats的skill，skill/openexplore混池；tooltask schema＋validator＋K10solver唯一多数匹配proposerhiddenreference，logic另deterministicchecker唯一解。solver不见skill/hiddencontract；多数一致不是真truth，tool ExactCall只至少一个parsedcall匹配，可能多余action另需审，不是general任意环境验证。GRPO5iterations、8000tool/1920logic每轮，4proposer/5solverrollout、8A800/avg稍超1天；evalavg@8 temp1/topP1/topK40非8trainseedCI。shared初始15/8packages为LLM从domainformat/verifier建、非从raw无先验凭空长出；fixedskill64.4 vsfull66.7支持特定loop但各slice有逆增，selfplaylogic无有效unguidedbaseline不能称公平全域同费胜。Table1/2在HTML为nicematrixplaceholder，未采用无法真读的主榜数字；采用可读Table3/4ablation与具体协议。AppF57%curriculumconstruct＋24.3%proposeropt，skill演化6.5%非全自生成free；全部过滤失败/探测/生成/双policy更新/validator与独立benchmark回归费，弱base无法bootstrap/静态mix阈值限制，不授开放无限提升或globalbilevel最优。

### [SM4RT: Learning Structured Motion Geometry for 4D Reconstruction](https://arxiv.org/html/2607.22534v1)

§3、§4.1–2/4.7–4.8及AppB实际读：DINOv2/DA3 geometry branch＋motiontokens，N10时共享SparseMax pixel-base weights×每frame6Dtwists再ExpSE3，sparsemixture不等每object必同rigid：只有相同完整assignment才共享transform，dominant相同并不足；不是collision/contact或fluid物理模型。NHW+6SN比3SHW是表示参数量非全模型推理复杂度，full videoattention/geometry仍费。1.38B含.17Bmotion、8RTX5880×5day/12–24frame/multistage100/150/25epoch；depth/camera和dense/sparsemotion监督、source-unit-scale/背景假设限制。rigid与nonrigidmixedtradeoff，不是所有tracking/depth优；同resolution/frame/BF16/147Kubric singleRTX588048G：2.86s/15.72GB仍慢TraceAnything1.74s、AdaptiveHDBSCAN11.64s/APD89.56反低base90.62，不能称adaptive仅免费小开销或全最快。全部预训练/多stage/Exp/cluster/全序列与静态动态质量回归费，fixedbases/强deformation/交互未知保普通dense trajectory/更丰富motion方案，不签真世界物理推演或通用4Dfoundationmodel保证。

### [Rethinking Layer-Wise Information Allocation for Vision Foundation Model Adaptation](https://arxiv.org/html/2607.21973v1)

完整AB在原SUP_ARXIV_multimodal，先前未落E，root现已实际准入校准；不因此重跑全NAV。原件 [本日原件](../_sources/daily-20260728/SUP_21973_CORE_20261114.json.gz.b64)含exactv1全HTML/当前abs/DOI原始响应。当前唯一v1 submitted Jul24 04:39:55Z，arxiv.content/findable registered Jul27 01:36:10Z，联合最早Jul27 08BJT到最晚09:36:10BJT，root实际日期已核；无可见withdraw/纠错或后续版本，ACMMM2026标签不等早body证明。

实际必要§3/§4全关键结果/§5，A2/A9/A10、H/J：frozen backbone只训prompts/head/可选层gate；row-normalized hidden相关矩阵offdiag能量为compression proxy，batch内class scatter比为sufficiency proxy，q层间hinge只罚score骤坏而非真实信息单调/充分保证；明确非MI估计，诊断正好含优化目标，相关图不证明因果。T4/T5组件支持有限互补，主T1 VPT-D69.43而T4起点81.6/84.7/59.8等不同配置不拼纯同预算总增益；Swin Structured61.97反低ViaPT62.24，BG-only63.4<67.8既可解释少背景依赖也非所有分布更准。GT label/scatter、class-balanced或singleton处理、best validation/small共同搜索与warmup都付费；A10只NVIDIA/mixedprecision，精确GPU、batch/epochs、seed数/CI未披露，不补造。AppH自身train ratio .40对VPT .36、peak6.7对6.2，S10 full PIB train FLOPs1.11/peak1.08非免费；推理移除auxiliary losses仍保prompt成本，不授Serving SLO。所有layer hidden/d²统计/调参/训练与shift/旧任务回归计费。仅报告此classification-oriented正则recipe，root R25实际标准复核通过，不从IB成熟原则或34任务榜制造Books差额，未核代码/复现。

### [Be Consistent! Enhancing Robust Visual Reasoning in LVLMs with Consistency Constraints](https://arxiv.org/html/2607.21722v1)

原件SUP_MULTIMODAL_MAPPING_TAIL的exactv1/abs/DOI完整响应；v1 Jul23 18:04:51Z，arxiv.content/findable registeredJul27 01:30:35Z，最早Jul27 08BJT到最晚09:30:35BJT同日，未见current后续版本/撤回或纠错。完整AB及§2/§3/§4/Limitations，AppE/O实际读。生成同image逻辑等价QA，samplewise或groupwise answerpair加accuracy+γconsistency做GRPO；评价paired robustaccuracy要求两题都对，能保有限度量。**中央张力**：§4.1/AppE实际c只按‘两答案都对或都错’计1，非错误答案间logicalcompatibility；两个互相矛盾而都错仍得1。w/o-Acc的c仍依pseudo-answer correctness，非无reference信号；理想逻辑一致性主张与实际奖励/指标关系未闭，root R26实际核后暂缓该中央解释、不把全家族降分删除或宣假数据。T2 w/o-Con为γ .3对full .5不是0，不能纯归因移除组件；T3 sample对应67.12/61.74与full69.34/64.44不同配置不合并同预算收益。AppO自称686 final pairs但389accept+150correct=539、另147discard=686，保样本分母未闭，不因此宣全数据无效。8A10040G/OpenRLHF/batch256、每问题8rollout、β0/γ.5、MSCOCO5000images；GPT4.1 proposer看caption/bbox、人工核题与双问题rollout/全部训练/评价均费，exactprecision/epochs/trainseedCI未披。恢复中央logicalconsistency需独立逻辑关系判定与真实accuracy anchor、γ0同费对照；paired robustaccuracy等局部数只背景，不进Books，未核代码/复现。

### [Addressing the Orchestration Gap in Generalist Robots via Physical Agency](https://arxiv.org/html/2607.21725v1)

同原件完整exactv1/abs/DOI；v1 Jul23 18:18:32Z，arxiv.content/findable registeredJul27 01:30:39Z，最早Jul27 08BJT到最晚09:30:39同日，无可见撤回/修订cue。实际§3–6、§13/15/17/18采用域：把原openloop TAMP pick-place拆Pick/DropAbove，gripper sensor is_grasped可override optimistic success，验证后才place；每次fresh perceive/typedfail、retry一次后VLA升级，VLA无进展可反回TAMP。它支持执行可见性/动作commit接口，不只是‘多agent闭环’名词。LIBERO工具还含analyticGrasp/Place/Verify/GoHome/Release，并非只冻结同一VLA多想一遍；real同时有TAMP、vision和sensor，主对照改变全部orchestration/工具/预算，不能把4x/97.3全归一sensor gate或证明policy本身已有全部motor competence。real30task×5人判matchedscene，sim各task10trial、九reasoner sweep非同模型独立seedCI，选最强frontier模型不等crossmodel因果复现；简单任务增5pp不保证所有场景。FR3/Robotiq/Zed、RTX509032G（VLA~16GB/stereo~8GB）与sim B300288GB分开，control nativeRT不等VLM高层实时；3–15 APIcalls/$.02–.50/2–6min per realtrial，精确dtype/全P99SLO未披。全perception/planning/VLA/重试/验证/hiddenfalsegrasp与部署回归均费，遮挡仍可falsepositive、toolsupport天花板，不授通用安全/无训练免总费用。仅报告该受限robot接口与集成对照，root R26实际标准复核通过，不把既有observe-act-verify原则当新Books gap，未核代码/复现。

## 5. 缺口与下一步

普通待办：无。当前44候选的技术审阅、Books处分、三项实际写后复核与日级复核均已完成；以下终态保留项不支持正面证据、Books或无遗漏断言，具体定点重开条件见各项，不因本次完成被归零或改称已证。完成保存的非作者最终核对记录见§6所链后到记录。

本轮终态保留（仅按原件可支持范围采用；未来只重开具名项）：

- Hunyuan Research“全部”Jul27历史目录片：既有Jul05平台Stop最终URL未知，不重试/借通道绕受限会话；GitHub当前org不证明历史首发。需要可公开原目录/原发布或获准的正常访问，再恢复该日主题片，不泛禁整个机构。
- MiniMax旧Agent Tech Blog Jul27历史片：原入口现转Nov05→Sep19的Code目录；中英Blog跨目标的检查仍有效。需要旧历史目录/原发布，不能以晚列表声称0。
- Google Research独立Pubs Jul27主题日级片：真实JS/SSR只支持年度/文本检索，search=transformer有139条而日字符串为No Results；year/category未提供本日批次，详[原始片](../_sources/daily-20260728/SUP_TAIL_ORIGINALS_20261114.json.gz.b64)。需要可靠日级feed/批次或具体漏项恢复；DeepMind真分页层有效，不扩全目录。
- 22024 / 22531首公开资格：Jul27 arXiv公告可限，具名ICML早正文关系未闭。PMLR正式版实际Sep29；22024官方Jul09 poster仅题摘，OpenReview两个精确forum均307至challenge，已止不绕。见[五URL原件](../_sources/daily-20260728/SUP_EARLY_BODY_TAIL_20261114.json.gz.b64)及SUP M。不计本窗候选/分数/Books，不由会期改owner或冒已审DUP；F/L必要技术证据保有效。恢复需要可定日期的早公开正文及必要修订关系，不重全文/全版本。
- 21602/21606/21609/21610/21613/21616/21620/21625/21626/21635/21645/21651/21661/21673/21692，以及22544/22545/22554/22556/22561/22562/22568、22772的首公开资格：实际唯一v1与arxiv.content/findable登记界跨自然日，不能截取Jul27；[日期正控](../_sources/daily-20260728/SUP_ARXIV_DATE_CONTROL_20261114.json.gz.b64)确认公告搜索只支持年月，正常年月查询也不提供日界。具体原字段/原件见SUP E/M/N；22772的teacher-off-support蒸馏反证潜贡献不因日期未闭强N。需各身份直接日公告/可靠早正文或等价联合界才恢复，不计确定候选/Books/无遗漏。21692当前v5的改题/修订/KVzip新对照是具体cue而非已核历史修订；只恢复其实际受影响域，不默认全版本比较。
- 21619 ASO具名CVPR早正文：正式HTML同GRPO style核心，但meta公开日期仅2026，BibTeX June/Jun05 program是会期线索，不能单独证明早正文公开。原件见SUP_TAIL_ORIGINALS与SUP M；保首公开资格隔离，不假称旧审DUP或本窗重要修订，需要可定日期的正文/可靠公告关系才重开，不扩CVPR全站。

四个已审候选的中心争议不作正面证据或进入Books：21752需prefix-safe结构mask与同预算因果AR对照；22199需同一L2 approximant满足Novikov等换测度前提的有效存在性桥；22386需明确circular decoder实现与零噪/攻击测试对应；21722需独立逻辑相容判定/真实accuracy anchor及γ0同费对照，而非两题正确性parity。各自机制背景与条件命题保留，具体反证和重开位置见§4，不能用降分/改Only消除争议。

窗外恢复不属于本窗、也不阻塞本窗：21503/21518/21535/21547/21550/21552/21553/21557/21558/21571/21591/21594已由Jul24登记最晚界限定在补充窗之前，只留真实归属恢复cue，未冒已审DUP；22039官方ICLR正式页head的citation_publication_date=2026-04-20，题目/完整AB同核心，已可限窗前正式正文层，仅留真实归属恢复cue、不冒已审DUP、不重Methods。Kimi K3 Jul16早官方发布只作原24653的身份旁注，正文关系未核，不移动受保护旧行日期。

原小时窗的历史30项/20整合/8已有覆盖/2仅报告及992前关闭仍只属旧结果；本轮未重新批准其Methods，也不因后来相似关键词自动重开。仅有原始新证据、具体失效/重要修订或实际漏项时才定点恢复。

## 6. 复核

复核者：root（唯一非作者）

结论：通过

root R27已实际核当前六部分/来源与全部44确定候选汇总；[本日独立记录](../_sources/daily-20260728/REVIEW_20261114.md)载首批准入、全部拟入选逐项必要证据与Books决定、15代表N及额外具名重开、日期原件/来源边界检查，保存后的actualFINAL以该记录实际后到层为准，不预写尚未发生的检查。原始宽NAV不是逐项队列；候选身份、精确版本、采用命题未变化的层复用，未重复全附件，也未把样本检查冒全N核验。

21978 TRAIN-LORA、21867 PLATFORM-EVALUATION-SYSTEM、22361 MODEL-LONG-CONTEXT均完整PRE、作者实际SAVE与完整双肩自读，root R6/R10/R22 actualPOST通过/精确位释放；三I不授整日通过。22024/22531早body资格由R24核原件精确隔离；21973与21722/21725原主题漏记已定点补回，不继承旧完成标签。实际V3 validator通过；44新增均有对应exact-v1证据、无重复ID，本地42链接缺0、表内断点0；原30整行/原窗/原§4连续一次保护及限定diffcheck通过。机器结果不替代语义复核。

原小时窗历史复核：非作者 /root/aug21_31 当时对固定小时窗、1022→30+992、20新增正文与8已有覆盖给出通过；它不替代本轮Jul27自然日的来源、候选、日期或Books验收。原§4连续证据块保持一次，旧行/评分/URL/日期与原窗在最终保存时再机械核对。
