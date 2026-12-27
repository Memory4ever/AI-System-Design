# Daily Research — 2023-07-12

**规范：** V3
**窗口：** 2023-07-11 ～ 2023-07-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T13:00:28+08:00

## 1. 结论

有界发现后登记 27 个候选家族，其中 1 个是旧家族的重要修订，不重复评分；另有一个日期保留项不计入。作者完成 18 项标准、9 项深入证据审阅（Miriam、AnimateDiff 的拟采用机制按 Books 写前范围加深核验，原评分不变）；首批 5 项准入已独立校准。受控 RL 实验拆开历史记忆与远期奖励归因；输入、训练测量与下游能力不可互换；一份在线幻觉验证稿的正文否定了摘要的零错改措辞。四处各新增一段，均经[独立实际 POST](../_sources/daily-20230712/BOOKS_POST_INDEPENDENT.md)通过并记作整合；其余 11 项已有覆盖、12 项仅报告。TRAC 已有覆盖，Ch66 无改动。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,487 条无窗内记录；[旧 Research 夹界](../_sources/daily-20230712/INSTITUTIONS.md)差异只见 07-06 治理条目；Code Interpreter 也在 07-06 开始滚动发布。 | 已检查 | 限 RSS、实际回放与具名更新。 |
| SRC-ANTHROPIC | [Claude 2 原发](https://www.anthropic.com/news/claude-2)、旧 News 与原发模型卡实读；邻窗 [旧 Research](https://web.archive.org/web/20230711191335id_/https://www.anthropic.com/research)最新显式研究日期是 06-29。 | 已检查 | 限回放与可见文章；不称全站穷尽。 |
| SRC-GOOGLE-AI | [7 月 Blog](https://research.google/blog/2023/07/)的 ArchGym 已回到旧论文；[DeepMind 07-11](https://deepmind.google/blog/exploring-institutions-for-global-ai-governance/)是治理设计。Google Publications 邻窗回放为未填充动态卡片，DeepMind 当窗 Research CDX 空。 | 受阻 | 待可裁窗的正式论文索引或具名技术原件；博客不抵论文目录。 |
| SRC-META-AI | [Newsroom 日期查询](../_sources/daily-20230712/SOURCES.md#机构来源)一页、两条均窗外；[旧 Blog 与 FAIR 精选](../_sources/daily-20230712/INSTITUTIONS.md)回放不含具日的本窗新机制。 | 受阻 | FAIR 缺可裁窗出版列表；精选与 Newsroom 不代覆盖。 |
| SRC-QWEN | [官方回填矩阵](https://qwenlm.github.io/zh/blog/qwen/)首批 Qwen-7B/Chat 指向 08-03；同窗 CDX 空。 | 已检查 | 限公开具名模型线，不以此断言通义历史服务为零变动。 |
| SRC-DEEPSEEK | [作者仓回执](../_sources/daily-20230712/INSTITUTIONS.md)可见最早三项均在 10 月，官站同窗 CDX 空。 | 受阻 | 需同期机构档或有公开日期而非创建时刻的作者原件。 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog)可见最早 2024-05-29，官方 GitHub 不含同期列表，同窗 CDX 空。 | 受阻 | 需同期平台档或具日的作者原发；不以现代目录报零。 |
| SRC-TENCENT-HUNYUAN | 用户暂停；未访问，未启用备用入口。 | 受阻 | 用户明确解除暂停才恢复。 |
| SRC-ZAI | [旧作者仓](https://github.com/zai-org/ChatGLM-6B/blob/main/README.md#更新信息)归 ChatGLM2-6B 到 06-25，Research 同窗 CDX 空。 | 受阻 | 待历史研究档或确有机制变化的同期原件。 |
| SRC-BYTEDANCE-SEED | [官方英文索引 API](../_sources/daily-20230712/SOURCES.md#机构来源)：2023 论文分页 10+1，博客 0，均到实际末页；目录无本窗条目。 | 已检查 | 限当前回填目录；目录日期不是首次公开。 |
| SRC-BAIDU-ERNIE | [发行人/作者切片](../_sources/daily-20230712/INSTITUTIONS.md)：ERNIE 3.5 在 05 月，07-11 Paddle 文章为组织标准化，技术博客同窗 CDX 空。 | 受阻 | 缺可裁窗的历史技术目录，不以月份和组织文代技术发布。 |
| SRC-XIAOMI-MIMO | [发行人一季度报告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)称首个 MiMo 开放推理模型于 2025-04 推出。 | 不适用 | 仅对具名 MiMo 公开模型线，不推断小米其他历史研究。 |
| SRC-MINIMAX | [发行人里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)列 abab5.5 05 月、Talkie 06 月，官方博客同窗 CDX 空。 | 受阻 | 需能裁到 07-11 的具日发布；月份不能代日级覆盖。 |
| SRC-ARXIV | [同期公告](../_sources/daily-20230712/SOURCES.md#arxiv-同期公告)420 New / 57 Cross / 317 Replace；794 个不同 ID。12 类主题投影后定点筛 New、eess 主榜、具名 Replacement 确版差异及一个撤回。[后批处置](../_sources/daily-20230712/FOLLOW_ON.md) | 已检查 | 限合同主题与具名补检；AmbigPrompt 的正式稿首发日期另见 §5。 |
| 表外：[Baichuan](https://github.com/baichuan-inc/Baichuan-13B) | 07-11 Base/Chat 发布的[定点原件](../_sources/daily-20230712/INSTITUTIONS.md)核对完成；保留发布脉络，未识别可隔离的新机制或量化对照。 | 已检查 | 只查具名 13B 发布，不扩扫全站。 |

会议、代码发布等按需来源未做全站扫描。目前采用原公告、发布页和论文本身作为首批依据；如出现真实触发，只定点核相应正式批次或版本。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [When Do Transformers Shine in RL? v1](https://arxiv.org/html/2307.03864v1) | 2023-07-11 | 把回看必要观察与远期奖励归因分成独立实验轴；不能从前者的架构收益推后者。2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#L168) 双轴对照，实际 POST 通过 |
| [Miriam v1](https://arxiv.org/html/2307.04339v1) | 2023-07-11 | 把多模型并发选择从 stream 优先级扩展为可变 kernel 资源占用及分片粒度的运行时取舍。2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#L522) 区分 block 驻留与 grid 分片，实际 POST 通过 |
| [Read, Look or Listen? v1](https://arxiv.org/html/2307.04532v1) | 2023-07-11 | 将题目单模态可解性与模型模态使用分测，给“全输入答对即融合”一个可操作的反证。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要)；本例仅保留证据 |
| [AnimateDiff v1](https://arxiv.org/html/2307.04725v1) | 2023-07-11 | 在同基座派生模型间复用训好的时间运动模块，不为每个派生权重重训视频模型。2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L349) 所测同基座派生复用，实际 POST 通过 |
| [Claude 2](https://www.anthropic.com/news/claude-2) | 2023-07-11 | 同一发布同时给出服务上限、训练长度的 loss 测量与相对前代不一致的下游成绩，可防止把三类证据并成一个长上下文能力指标。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#先拆开四种能力)；无可采用的未披露机制 |
| [Rosko v1](https://arxiv.org/html/2307.03930v1) | 2023-07-11 | 让稀疏 outer-product 直接消费行跳过的 packing，而不把稀疏率当成可跳过执行的充分条件。2 + 1 + 2 = 5 | 标准完成 | 仅报告：CPU 高稀疏执行的早期有界对照，不外推 Ch49 的 GPU 执行默认条件 |
| [A Stitch in Time Saves Nine v1](https://arxiv.org/html/2307.03987v1) | 2023-07-11 | 生成中分开低置信路由、核验和改写；正文误报组反例说明不能把触发核验当成安全改写许可。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#选中高风险请求以后还要验证接管确实有益)；保留正文反例 |
| [SVIT v1](https://arxiv.org/html/2307.04087v1) | 2023-07-11 | 以富视觉标注而非图像本身作文字教师输入，改变视觉 instruction 数据生成的权限与偏差。2 + 2 + 2 = 6 | 标准完成 | 仅报告：首版未给足可将规模与标注质量分离的定量反证 |
| [Can Generative Large Language Models Perform ASR Error Correction? v1](https://arxiv.org/html/2307.04172v1) | 2023-07-11 | 用同一 N-best 比较自由重写与候选内选择，并把错误从 WER 拆到删、插、换。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4161) 的多候选消费及重写边界 |
| [One-Shot Pruning v1](https://arxiv.org/html/2307.04365v1) | 2023-07-11 | 复用相似任务的剪枝掩码，在新任务上线前缩小待训练的子网络搜索空间。2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前主要支持小规模视觉多任务池，未验证大模型剪枝恢复和部署执行 |
| [TIM v1](https://arxiv.org/html/2307.04408v1) | 2023-07-11 | 将坏译文与正确译文配对供偏好损失，而不把 fluent completion 当成任务正确。2 + 2 + 2 = 6 | 标准完成 | 仅报告：错误对制备的受限实证，不改变通用偏好目标或 LoRA 选择 |
| [InPars Toolkit v1](https://arxiv.org/html/2307.04601v1) | 2023-07-11 | 将同数据跨训练栈复现与更换提示/生成器的近似复现分开，明确后者不能复用原结果。2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 reranker 的跨栈复现边界，不新增长期检索机制 |
| [TRAC v1](https://arxiv.org/html/2307.04642v1) | 2023-07-11 | 在两阶段检索问答中校准联合答案集合，不把召回或局部概率当成端到端覆盖。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#miscoverage-要拆成-sampling-failure-与-selection-failure) 已分候选遗漏、条件选择和总体覆盖 |
| [Large Language Models as General Pattern Machines v1](https://arxiv.org/html/2307.04721v1) | 2023-07-11 | 部分重标 token 后仍能续写结构，限定“纯熟词依赖”的解释；不能由序列续写直接批准部署控制。2 + 2 + 2 = 6 | 标准完成 | 仅报告：重标控制不能认证内部算法，玩具控制仍不足以迁移到真实低层动作 |
| [Diffusion Policies for Out-of-Distribution Generalization v1](https://arxiv.org/html/2307.04726v1) | 2023-07-11 | 在动作扩散之外让条件表示重建状态，以区分表达多峰动作和处理域外状态。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限观察，不把状态重建代理写为任意域移修复或改动 Ch26 |
| [RoCo v1](https://arxiv.org/html/2307.04738v1) | 2023-07-11 | 将多 Agent 语言协商、计划验证和实际执行解算分开，增加可拒绝并修订的交接。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#hierarchical-generative-planner-要把-subgoal-与低层轨迹分权) 的目标、轨迹和 action commit 分工 |
| [Speech-LLaMA v1](https://arxiv.org/html/2307.03917v1) | 2023-07-11 | 对比文本假设重排与压缩声学向量直达语言 decoder，保留从头训练 decoder-only 的负结果。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L140) 的连续/离散语音接口、CTC 边界与冻结 reader |
| [SeqBoat v2](https://arxiv.org/html/2306.11197v2) | 2023-07-11 | 重要修订，不重复评分：新增同 batch 的 LRA 离线推理吞吐/训练资源分项，并改变 Retrieval 特征融合。 | 深入完成 | 仅报告：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) 既有机制不变，新增表仅是该离线配置 |
| [URL v1](https://arxiv.org/html/2307.03810v1) | 2023-07-11 | 分离表示迁移与风险排序迁移；上游 uncertainty 分不认证目标域。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) 的分布与信号分工 |
| [LLMs for Embedded System Development v1](https://arxiv.org/html/2307.03817v1) | 2023-07-11 | 普通传感器程序从编译到实物读数分开验收，保留编译成功、读数错误的反例。2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通嵌入式硬件在环实例，非通用代码或安全机制证明 |
| [OptiGuide v1](https://arxiv.org/html/2307.03875v1) | 2023-07-11 | 将生成的反事实查询、求解器执行结果与文字解释分开，不把语言模型当作计算事实的 owner。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#安全执行需要-preventive-gate-与-evidential-gate) 的事前约束与事后事实边界 |
| [On Regularization and Inference with Label Constraints v1](https://arxiv.org/html/2307.03886v1) | 2023-07-11 | 分开训练规则引起的偏差与推理规则修正的风险变化，给组合两者的受限条件。2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#L163) 噪声规则的联合验收，实际 POST 通过 |
| [Bidirectional Attention as a Mixture of Continuous Word Experts v1](https://arxiv.org/html/2307.04057v1) | 2023-07-11 | 以受限重参数化解释双向注意力的统计条件化，而不是推定稀疏专家的系统执行。2 + 2 + 3 = 7 | 深入完成 | 仅报告：受限 MLM 解释，不改变 Ch14 内容读取或 Ch21 稀疏专家的运行合同 |
| [CT-BERT v1](https://arxiv.org/html/2307.04308v1) | 2023-07-11 | 将异构表的列名/值与行内子集构造成可共享的跨 schema 预训练接口。2 + 2 + 2 = 6 | 标准完成 | 仅报告：专门的表格类别输入与比较不足以扩写通用预训练数据规则 |
| [BeaverTails v1](https://arxiv.org/html/2307.04657v1#S3.SS1) | 2023-07-11 | 分开帮助性、无害性偏好与 QA 元标签，避免把单一偏好排序当成多维真值。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#安全与效用冲突先进入标签再进入奖励) 的安全规则与有用性分项；限防御性量尺 |
| [Divide, Evaluate, and Refine v1](https://arxiv.org/html/2307.04749v1) | 2023-07-11 | 在 T2I 先拆断言、逐项定位欠表达，再把局部反馈传回修正，而不只优化统一图文相似度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期局部诊断反馈与人评、耗时并列；不新增通用评分或部署主张 |
| [RPDiff v1](https://arxiv.org/html/2307.04751v1) | 2023-07-11 | 用局部关系条件表示同一家庭物件摆放任务的多种合理位姿，避免回归到平均但无效的姿态。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从外观状态到关系动作状态) 的关系动作表示与低层提交分权 |

## 4. 证据与知识整合

### [When Do Transformers Shine in RL? v1](https://arxiv.org/html/2307.03864v1)

New #45。§§2.1–2.2 分开定义历史足够性和何时可由期望累计奖励区分较优动作；§3.2 的 Passive T-Maze 在起点交付线索，Active 版本要先行动获取。§5 Figs. 3–7 中纯长记忆有 Transformer 反复获益，但 Active T-Maze 在 250 步时两类受测 agent 都未解决，增层/头只在较短 credit 范围有效。Passive 的 LSTM 未运行超过 1,000 步；不能把 1,500 当成对照胜利。Appendix C.1 为从头端到端训练、同任务共享算法（T-Maze DDQN、像素 SAC-Discrete、PyBullet TD3），大多用整 episode 作上下文，PyBullet 为 64；§5.3/Fig. 8 的 10 seed、1.5M 步比较中短记忆 PyBullet 多数任务 LSTM 样本效率较高。任务的奖励结构和归因跨度不是参数/算力等价证明，不外推至所有 RL 或 LLM 后训练。Ch31「Sequence reward 与 token updates 的错位」及「把终局反馈分解成过程信用」承载奖励传播；Ch22 的运行可见窗口 vs 训练图梯度跨度是另一件事。[Ch31 实际段](../../../../books/part-04-training-system/31-rlhf.md#L168)只补行为任务的历史必要性与奖励时延两轴及成对反证，明确未排除所有探索因素，不归因于 RLHF 优化器。[独立实际 POST](../_sources/daily-20230712/BOOKS_POST_INDEPENDENT.md)已通过此段及直接邻接。

### [Miriam v1](https://arxiv.org/html/2307.04339v1)

New #253。§§5–7 将普通 kernel 转为可改变 block/grid 映射的候选：前者控制同一 SM 的线程槽争用，后者限制普通 kernel 分片每次向 GPU 提交的工作、缓和跨 SM 共享 DRAM/L2 争用；运行时选择分片而非抢占任意已执行块。§8.1–8.3/Fig. 8 的 MDTB A 为闭环关键 AlexNet 与普通 CifarNet；相对 Sequential，RTX 2060 / Jetson Xavier 关键任务端到端延迟仍多 21% / 28%，总吞吐多 64% / 83%（作者报告），另对照 Multi-stream / IB。§8.6 报告分片选择平均小于 0.35 ms，关键 kernel 额外启动开销多数小于 15 μs；这些不是 p99 或硬实时。§§6.4/9 还约束可变换的 kernel、局部资源与跨块依赖；不外推现代 LLM serving。Ch56「抢占先定义状态恢复」及「SLO 约束的 Co-serving」已有请求状态与干扰预留，不承担 CTA grid 形状；[Ch56 实际段](../../../../books/part-05-inference-system/56-inference-scheduling.md#L522)已把 block 驻留与 grid 分片分开，并保留两台设备、闭环工作负载及顺序基线下的关键延迟代价。[独立实际 POST](../_sources/daily-20230712/BOOKS_POST_INDEPENDENT.md)已通过此段及直接邻接。

### [Read, Look or Listen? v1](https://arxiv.org/html/2307.04532v1)

New #332。§2 用彼此隔离的单模态人工种子标注，再以分类器扩展；Appendix A.2 的 150 个 Friends 种子按 MERLOT Reserve 对遮蔽的敏感度选取，非随机逐题审阅；Appendix A.4 在人工标注切片对照趋势。§3.2 Fig. 3 的约 99% 是 TVQA 验证集的分类扩展估计。§3.3 Table 2 是模型输入遮蔽，与题目的人类可解性分账；§4 / Appendix A.5 另构造经筛查的 150 道多模态题，同模型报告 41% vs 原验证集 83%，题目与干扰项均可能变化，不是等题配对的单因素因果效应。Ch66「视频评估先确认模态与时间信息是否必要」已有原题受限输入、可答性、候选子集原分母、人审与代理限制；种子分类器是这份受限实现，不重复加书，也不丢掉这个评估反例。

### [AnimateDiff v1](https://arxiv.org/html/2307.04725v1)

New #406。§3、Figs. 2–3 保留图像层，时间 attention 插在既有图像层之间，输出投影零初始化；仅用视频训练运动模块，再插入同基座派生权重。§4.1 为 SD v1、WebVid-10M、256×256、16 帧训练；不为每个派生重训不等没有首次视频训练或额外时间层执行费。§4.3 同一派生模型/提示下与 T2V-Zero 的 Fig. 5 是定性一致性对照，§4.4 Table 2/Fig. 6 为训练噪声日程的定性比较，§5 Fig. 7 保留非写实时运动失败。不能推出任意基座、时长、纯运动解耦或物理稳定。Ch24 ShowMe 已区分空间与时序阶段的可训权重，却是同一视频模型内的空间 LoRA/时序再适配；[Ch24 实际段](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L349)只加入一次视频训练所得模块在所测同基座派生权重间复用，保留首次训练和每步执行开销。[独立实际 POST](../_sources/daily-20230712/BOOKS_POST_INDEPENDENT.md)已通过此段及直接邻接。

### [Claude 2](https://www.anthropic.com/news/claude-2)

只复读发布页与所链 [14 页 Anthropic 模型卡 §§4.2–4.3](https://assets.claude.com/bd2a28d2535bfb0494cc8e2a3bf135d2e7523226.pdf#page=9)。§4.2 Fig. 8 的 200K 是训练支持的范围，1,000 个长文档逐位置自回归 loss 是语言建模代理；公开首发输入上限是 100K，且 [05-11 的官方说明](https://www.anthropic.com/news/100k-context-windows)已公布 Claude 的 100K，不是 Claude 2 首次把 9K 扩至 100K。§4.3 同表 Claude 1.3→2 的 HumanEval 0-shot pass@1 由 56.0% 至 71.2%（T=1），QuALITY 5-shot 由 84.1% 至 83.2%（故事至约 10K token），未报告足以把小差值解释为确证退步的不确定性；这不是 100K/200K 的端到端利用测量，也无受控训练归因。Ch22「先拆开四种能力」和「Effective utilization 为什么不能由长度推出」已承载接口、有效使用、位置与服务容量的分工，保留历史同卡证据，不从公开规格倒推出架构。

### [Rosko v1](https://arxiv.org/html/2307.03930v1)

New #78。[确版正文](https://arxiv.org/html/2307.03930v1) §§3–5 将零元素对应的 outer-product 行工作跳过，紧排非零列及索引；静态权重可预打包，动态剪枝需计入 packing。Fig. 8 随机稀疏对照在 i9-10900K 与 Cortex-A53 用不同矩阵尺寸；§5.3 Fig. 10 在 DLMC Transformer 稀疏权重矩阵上的 CPU 微核约 75% 以上才胜 dense，不能把它当生产阈值或 GPU 结果。Ch49 已解释结构/布局/消费者和成本一起考虑；此作主要是 CPU 比较条件，留日报。

### [A Stitch in Time Saves Nine v1](https://arxiv.org/html/2307.03987v1)

New #104。§§2–3 的最低概念 token 置信用于选谁核验，网页检索核验与生成端改写是两条不同错误路径。Table 2：正确检出组仅 57.6% 改好，误报组有 3.06% 恶化，故拒绝摘要中“误报也不引入新幻觉”的绝对表述。Figs. 5–8 与 Appendix A3 限作者 GPT-3 文章生成任务、概率读出与网页证据；有误报或网页缺少可信支持时应保留已验文本或标记不确定。Ch66 已要求分验告警排序与接管真实收益，并保留接管反退；本日报增加的是具体任务反例而非新决策规则。

### [SVIT v1](https://arxiv.org/html/2307.04087v1)

New #153。§3.1 Fig. 1 的 GPT-4 教师输入是富文字标注而非原图，不能生成标注没提供的独立视觉真值；§3.4 Fig. 3 有错误例，§4 Figs. 4–7 的视觉指令收益主要为定性示例。保留历史数据构造替代方案，不把 3.2M、少数样例或更细描述当成定量规模因果。

### [Can Generative Large Language Models Perform ASR Error Correction? v1](https://arxiv.org/html/2307.04172v1)

New #195。§3 与 §4 Tables 2–7 在 Conformer-Transducer / Whisper 的 N-best 上比较候选内选择和自由纠错；前者无法补齐候选全缺的文字，后者在 Table 3 的零样本设置减少替换/插入却增加删除，Whisper 在 TED-LIUM3 存在反退。Ch23 已把多个假设作为语言消费者输入并区分生成新词与候选选择，且指出补不回首遍未给出的声学证据；保留这次分项与反退，不另写。

### [One-Shot Pruning v1](https://arxiv.org/html/2307.04365v1)

New #266。§3 将相似任务掩码加总后剪枝并短适配；§4 Table 6 比同剪枝率的随机 mask，Table 4 表明来源和目标剪枝率相同时更好，Fig. 4 指向相似组的差异。旧掩码库构建和短适配均计费；实验为 ResNet-18/ViT 等视觉分类，不批准大模型部署。Ch28「结构化剪枝后的恢复」已有真实执行/质量门，这里改变的是小任务的掩码来源，不写成通用恢复策略。

### [TIM v1](https://arxiv.org/html/2307.04408v1)

New #282。§3 分字典、错误引导比较和偏好损失；§5.3 Fig. 7 在 BLOOMZ-7b-mt TIM-FixEmb 上分别删项，作者报告移去错误引导数据退步比移去字典引导更明显，output comparison 相对 preference comparison 不能互换。§4.4 同用 beam 4，BLOOMZ 只报 WMT22 因 FLORES 数据泄漏；LoRA/全参方向还随基座和语言对子变化。不推广为普遍胜出的偏好损失。

### [InPars Toolkit v1](https://arxiv.org/html/2307.04601v1)

New #360。§4 Table 2 用同份合成数据对比 monoT5-3B 的 PyTorch/GPU 和 Mesh-TensorFlow/TPU，nDCG@10 仍有任务级变动。Table 1 是另一个问题：更换 Promptagator 的原闭源生成器时只复用提示模板，结果不能作为完全复现；作者说 18 个 BEIR 数据的生成耗逾 2,000 GPU 小时，不能用训练栈可访问替代端到端成本。Ch76 已分生成监督与检索事实，此处只留下复现证据。

### [TRAC v1](https://arxiv.org/html/2307.04642v1)

New #376。§§3–4、Appendices A–E：Bonferroni 在预设两路误差预算及有效校准假设下给集合覆盖；HMP 是渐近口径，不能互换成有限样本同一保证。DPR＋gpt-3.5-turbo 实验先排除**最相关检索项不在 DPR top-20** 的 NQ 问题，并不是要求每个参考段都在；516 校准、811 优化、812 测试和 10 seeds 是筛后实验口径，不推原始流量覆盖。答案等价使用 ROUGE，每题只查询最多 20 个检索上下文。Table 1 的确切字符串去重、ROUGE 去重与调用数分开；集合命中不等单个回答真实。独立 PRE 确认 Ch66「Miscoverage 要拆成 Sampling Failure 与 Selection Failure」已覆盖，实例仅留日报，Ch66 未写。

### [Large Language Models as General Pattern Machines v1](https://arxiv.org/html/2307.04721v1)

New #404。§§3–5 与 Appendix A.2/A.3 在可调序列长度/规则数的 PCFG 上分别用现有词表重标和新采样 embedding，对应的成功率并非同一分支，不能从部分保持推出“token 完全无关”。Appendix C 的 Grid/CartPole 是受限模拟；§7 明确逐维度、逐步调用的成本，不能将它批准为实物控制路径或识别内部通用程序。

### [Diffusion Policies for Out-of-Distribution Generalization v1](https://arxiv.org/html/2307.04726v1)

New #407。§4.2 的 state reconstruction 改变条件表示而非只换动作分布；§5 Fig. 2 有加宽 MLP 和其他生成器对照，Table 1 5 seeds 中 AntMaze medium-play 78.4±8.1 vs Diffusion-QL 79.8，保留反侧而不解释显著性。D4RL 评估允许周期性少量在线交互，不称纯零在线选参。重建是辅助目标，不是可观测动力学或开放状态泛化保证。

### [RoCo v1](https://arxiv.org/html/2307.04738v1)

New #410。§3 / Fig. 2 给语言提出、环境拒绝与运动解算三个边界；§5.1 同 GPT-4 的中央计划对照获完整观测及相同反馈，另删历史/反馈；Table 2 六个任务每项 20 次并限回合、重提预算。Fig. 4 与线性/固定模板比较的是路点提议；Table 3 小规模实机不是同一验收层。Ch26 已要求高层提议、低层轨迹、实际提交分权，不支持安全部署或任意优越的多 Agent。

### [Speech-LLaMA v1](https://arxiv.org/html/2307.03917v1)

cs Cross #432 = 当期 eess New #8，实取当期 [eess 公告](https://web.archive.org/web/20230711012937id_/https://arxiv.org/list/eess/new) 和 [abs 回放](https://web.archive.org/web/20230711150749id_/https://arxiv.org/abs/2307.03917)。§§2、4–5 把压缩声学向量喂给冻结的语言模型作为基础分支，另做非因果 mask / LoRA 与从头 decoder-only 比较。Table 1 D1 低于 seq2seq 基线 0.4 BLEU；不是预训练 LLaMA 路线的受控反退。Ch23 既有 CTC 压缩与保留连续声学/显式转录的代价，还说明冻结 reader 不让入口无损，不重复写。

### [SeqBoat v2](https://arxiv.org/html/2306.11197v2)

Replace #739，原 [v1 日报](../../06/22/README.md)不动。v2 Appendix A.4 的 Retrieval NLI 式融合以及 Appendix C.1 Table 5 的按任务资源/推理比较是新增，§3 的压紧与回填机制未变。Table 5 是同 batch、8×V100-32GB 主机、最佳模型 LRA 验证集平均推理吞吐；对 MEGA-chunk，SeqBoat Text 3.60 vs 2.33，但 Path-X 1.93 vs 2.52（均相对 MEGA）。不称全面超过 chunk、不推出交互式服务净速，不改 Ch22。

### [URL v1](https://arxiv.org/html/2307.03810v1)

New #21。§§3–4 的 R-AUROC 以表示的检索错/对作为风险排序量尺，而不是校准后的正确概率。ImageNet 到八个下游数据集，Fig. 1 为 3 seeds 的 tuned 模型且用目标域多样本训练作参照（不是同权限基线），Fig. 4 在作者超参群中上/下游 R-AUROC 排名相关仅 0.09。不能把 best-per-measure 的展示当独立生产阈值；Ch66 已分开排序、校准、放行与人口，此处仅保存域移证据。

### [LLMs for Embedded System Development v1](https://arxiv.org/html/2307.03817v1)

New #24。§§2–3 Fig. 3 按普通传感器程序的编译、运行、实验读数验收；每模型/任务 50 次是多次生成而非 50 种硬件。Fig. 3(c) 的一组模型程序能编译但全部实际读数任务失败；§7 小用户研究不是总体通过概率。只取硬件在环评估分层，不采用具体设备驱动、通信或攻击流程；Ch66 的接口成功与端到端质量仍是上位合同。

### [OptiGuide v1](https://arxiv.org/html/2307.03875v1)

New #51。§3 用受约束的业务反事实查询连接内部求解器，文字解释消费求解输出，实际约束处理另需可信执行。§4/Figs. 7–8 分域内外口径，Table 1 比模型和示例选择/数量并每配置重复 10 次；不是同一求解条件下证明所有异常都正确拒绝。Ch78 的 Preventive/Evidential 双门已分执行权限和可复核回执；这里保留将数值计算与说明分开的业务例，不把案例当数据隔离保证。

### [On Regularization and Inference with Label Constraints v1](https://arxiv.org/html/2307.03886v1)

New #55。§3 Proposition 3.2/Thm. 3.6 分人口最优的近似偏差和有标签/无标签估计误差，违反规则的惩罚可缩小候选空间，但不保证最优分类风险更小。§4.1–4.2 的 CCM 对规则外标签作有限 logit 惩罚；交叉熵风险改变取决于未约束模型的违反程度与真实规则噪声相比较，当真标签在规则外时，硬约束使该标签零概率。§5.1 的补偿需要 CCM 先确有改善且训练正则足够小；§5.2/Appendix E.2 的反侧是在噪声规则和过强正则下，后处理可能不能降低风险。这是一套 label-set/scoring class 下的结果，非任意序列和语法 masking。Ch20 已区分 logit penalty、结构合法与语义正确；剩余窄反侧是**有噪声的同一规则在训练中惩罚过强时，推断阶段再次施加该规则已可能无益**。[Ch20 实际段](../../../../books/part-02-model/20-sampling.md#L163)仅采局部分类的训练/推断联合验收，独立保留真标签被硬屏蔽后的零概率与可证语法/接口边界。[独立实际 POST](../_sources/daily-20230712/BOOKS_POST_INDEPENDENT.md)已通过此段及直接邻接。

### [Bidirectional Attention as a Mixture of Continuous Word Experts v1](https://arxiv.org/html/2307.04057v1)

New #143。§2.1–2.2 Lemma 1 / Theorem 2 在单遮蔽位置、单层单头、加性位置编码的模型中，重参数化 QK 和 value/readout 组合，让每个上下文位置的连续读出成为加权的 CBOW 贡献；权重依赖其余 token 与位置，不依赖未见的真实中心词。等价作用于送入 softmax 的 logits/MLM 目标，不是先取每个专家输出分布再做概率混合，也不是多卡路由；多头聚合/多层扩展按论文受限结构，不提升为任意 BERT block 或因果 LLM 等价。§§3–4 的合成表格 shift 和词类比是不同问题，Table 3 的 GloVe 语义类比优势及 Appendix G 的近似对称/秩条件都阻止“attention 表示必优”的外推。Ch14 已分 QK 读取权重、Value 与训练目标，Ch21 负责实际稀疏调度；只留统计解释这份独立证据。

### [CT-BERT v1](https://arxiv.org/html/2307.04308v1)

New #238。§5 将列名/值输入与行内子集目标组织给共享编码器；Table 1 同时比无预训练、监督对比、自监督掩码表建模。§6.1 表示该模型的类别特征用原始文本，而外部 baselines 用 ordinal codes；这一差异和预训练同时存在，不能全归目标函数。Table 2 是每类有限标注的下游 AUC，不是任意陌生 schema 或未经清洗表的可迁移证明。保留这个更窄的跨表对照。

### [BeaverTails v1](https://arxiv.org/html/2307.04657v1#S3.SS1)

New #382。只读作者 §3.1/3.2.2 的良性标注协议：30,207 是有元标签的 QA 对，30,144 是按帮助性和无害性分别标注的偏好对；单位不同，不相加且不代表线上风险人口。分开的排序允许观察冲突，而不保证不存在共同标注偏差。Ch31「安全与效用冲突先进入标签，再进入奖励」已将规则与 helpful-only 信号分开；保留此历史例证，不采用风险样本与防护保证。

### [Divide, Evaluate, and Refine v1](https://arxiv.org/html/2307.04749v1)

New #411。§3/Fig. 4 用断言局部 VQA 信号指导下一轮；§4.1 Fig. 6 的人评相关与 §4.2 Table 1 的最终图质量、成对偏好和每图时间是不同测量。Table 1 中完整修正路径需多次迭代、作者报告平均略慢；Fig. 9 难度加大所有方法下降。文字断言可拆不意味相互独立，VQA 目标和 judge 偏差仍需独立人评；不采用作通用评价替代。

### [RPDiff v1](https://arxiv.org/html/2307.04751v1)

New #412。§§2–4/Figs. 1–2 在书架/杯子等一般实验用三维局部条件提出多种目标姿态；[§4/Table 1](https://arxiv.org/html/2307.04751v1#S4.T1) 的简单单峰 Mug/EasyRack 上，部分基线也在该设置获得较高成功率（R-NDF-base 0.75、NSM-base 0.83），但不是所有方法都好：C2F Q-attn 为 0.31，RPDiff 为 0.92。§5.2 coverage、§5.3 局部裁剪以及真实摆放分别测 proposal 分布、对局部条件敏感性和执行，不互代；更多样本/裁剪/执行须分账。Ch26 已有关系瓶颈、局部几何误差和提交职责，保留有限基线反侧。

## 5. 缺口与下一步

本窗无待执行项。27 家族的证据和 Books 处置均已复核，四段实际写后检查通过；TRAC 已有覆盖，Ch66 不写。

正常发现已在[有界主题补检](../_sources/daily-20230712/FOLLOW_ON.md#有界主题补检)所记范围停止；不留未读完的宽榜队列。后续仅按独立复核指出的具体事实、日期恢复或授权书稿处置重开。

本窗终态保留项：[AmbigPrompt](https://aclanthology.org/2023.acl-long.424/) 与 arXiv New #60 同家族。北京时间 07-09 公开合并的 ACL [导入提交 `991c2599e65354457b94100d3de63b2a02703191`，XML L5183–5195](https://github.com/acl-org/acl-anthology/blob/991c2599e65354457b94100d3de63b2a02703191/data/xml/2023.acl.xml#L5183-L5195) 已公开核心主张、正式标识及 PDF 校验值 `0983ee5c`，但不能证明完整正文当时可下载。已核[同期链接及 PDF 归档](../_sources/daily-20230712/FOLLOW_ON.md#ambigprompt-正式正文日期保留)：07-11 作者仓回放只链落地页，实取同文件的 PDF 回放是 10-17，过晚。此项不计入 27 家族，不用于正面证据、Books 或无遗漏断言；仅在取到同期成功的完整 PDF 回放或同期公开精确 PDF 链接且能证实当时可取的原始发布记录后重开此项。

撤回纠错：[AdAM v2](https://arxiv.org/abs/2307.01465v2) 作者撤回且无正文，不采用为正面证据，不以 v3 倒填；只有同期作者说明或明确更正原件才能重开技术主张。

来源受阻：Google Publications/DeepMind Research、Meta FAIR、DeepSeek、Kimi、Z.ai、ERNIE、MiniMax 已实取邻窗/具名替代入口，但不支持日级目录完整性；各自恢复条件见[机构补检](../_sources/daily-20230712/INSTITUTIONS.md)。Tencent/Hunyuan 按用户指示暂停，只在明确解除暂停后重开。这些均不作无相关发布断言。

## 6. 复核

复核者：本轮主协调对话（非报告和 Books 主稿作者）
结论：通过

- **来源与日期：** 复算同期 CS 公告的 794 个唯一锚和 eess 交叉条目，按来源、贡献与版差抽检排除；确核 AdAM 撤回。机构终止范围按实际入口，不扩大为无遗漏。AmbigPrompt 保留具体证据缺口，不调整既有候选日期。
- **证据与 Books：** [首批 5 项准入](../_sources/daily-20230712/FIRST_BATCH_INDEPENDENT.md)、[27 个候选的必要证据与处置回读](../_sources/daily-20230712/FOLLOW_ON_INDEPENDENT.md)、[Books 写前](../_sources/daily-20230712/BOOKS_PRE_INDEPENDENT.md)和[四处实际写后](../_sources/daily-20230712/BOOKS_POST_INDEPENDENT.md)分别留据。RPDiff Table 1 已按有限基线修正，Ch66 不动。
- **检查：** V3 结构与一致性校验及 `git diff --check` 通过；机器检查不替代上述语义复核。
