# Daily Research — 2026-08-27

**规范：** V3
**窗口：** 2026-08-26T09:00:00+08:00 ～ 2026-08-27T09:00:00+08:00
**窗口说明：** 按用户授权原滚动窗、候选日期、评分、链接与有效证据保持，只补遗漏。
**补充窗口：** 2026-08-26 ～ 2026-08-26
**冻结候选日期：** [本日补查前原报告](../_sources/daily-20260827/baseline-before-supplement-20260827.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T20:59:57+08:00

## 1. 结论

**08-26 增量。** 冻结的 32 个家族之外补入 13 项：9 个 arXiv 首次公告、2 个重要修订、2 个 Qwen 家族，合计 45 行。GLM、OpenAI 事故及同日预览和正式包不重复计数。新增证据的三个长期增量是：检索内容会污染同题置信排序；latent 轨迹提案可跨查询摊销，但模型重排不等环境验证；扩散的构造目标与有限参数更新须分别验收益。已分别补入 Ch79、Ch25、Ch24，并完成独立写后复核。其余增量是现有机制的受限证据，或纠正特定基线及性能口径。补查独立终审通过，保留项见 §5。

以下两段为原滚动窗结论，证据与范围不变。

本窗完成 14 个每日来源检查。arXiv 以官方 new-announcement 批次冻结 519 个唯一身份，逐项完成题名语义筛选；含义不明确或可能影响大模型/Infra 主线的条目进一步读完摘要。最终保留 30 个 arXiv 材料家族，另有 OpenAI 评测事故报告与智谱 GLM-5.3-Flash 两个官方家族，共 32 项候选；其余主要属于 AI for Science、垂直应用、既有方法的窄任务组合、只增加一个 benchmark 或没有改变长期设计边界的局部改进。独立复核补回 physical authority、edge-chip side channel、batch-dependent MoE security、working-memory sufficiency、episode integrity 与 asynchronous embodied control 等系统性漏项；该判断不沿用旧报告的 submission-time 候选池。

最重要的三条演进是：第一，模型与推理优化从单一算法指标转向 **phase、format、state 与端到端 critical path** 的联合合同；第二，Agent 的 memory、tool call 与 workflow 由自然语言约定转向 **显式身份、时态、最小披露与独立 effect gate**；第三，安全边界从 CPU orchestration 延伸到 GPU kernel flow、模型权重传输和评测 sandbox。全部候选已经完成与分数相匹配的原始证据审阅和 Books 对读；9 项长期机制已写入对应章节并通过独立写后语义复核。

## 2. 来源覆盖

下表是 08-26 自然日增量；原滚动窗见[冻结档案](../_sources/daily-20260827/baseline-before-supplement-20260827.md)，停点与排除见[增量记录](../_sources/daily-20260827/SUPPLEMENT_20261121.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,421 项中 4 条落窗；事故重复，教学与客户案例不入选 | 已检查 | 仅 RSS 与具名原文 |
| SRC-ANTHROPIC | [Research 08-26](https://www.anthropic.com/research/enabling-independent-research) 用户研究开放及隐私政策，不是训练/Agent 执行增量 | 已检查 | 仅可见索引及具名信号 |
| SRC-GOOGLE-AI | DeepMind 八月切片、两院目录、[Google Research RSS](https://research.google/blog/rss/)；AgentHands 为已发表工作回顾、GlucoFM 医疗应用排除 | 已检查 | 非全量论文目录 |
| SRC-META-AI | Blog 与论文目录未返回 08-26 日期片段，官方域按 08-26/模型/训练补检首屏 | 受阻 | 未恢复完整日目录；辅助搜索不能替代 |
| SRC-QWEN | [QwenCloud 官方新闻](https://www.qwencloud.com/news)、模型固定卡及技术报告，Qwen Code npm 同日五包定点去重 | 已检查 | 2 家族；主站 JS 索引不证明绝无其它发布 |
| SRC-DEEPSEEK | [API News 侧栏](https://api-docs.deepseek.com/news/news251201/) 09-10 → 08-21 跨窗、官网具名模型信号 | 已检查 | 无具名本日发布 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)历史可见切片与官方域模型/Agent 窄检，Tenet 08-20 窗外 | 受阻 | 未恢复完整日目录 |
| SRC-TENCENT-HUNYUAN | 原滚动窗记录保留；本轮官方动态 Research 有明确停止要求，未回访或绕行 | 受阻 | 只在平台允许恢复或用户提供本日官方原件时重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 08-26 → 08-14、[New Released](https://docs.z.ai/release-notes/new-released) 08-26 → 08-18；GLM-5.3-Flash 去重 | 已检查 | 保留原候选行 |
| SRC-BYTEDANCE-SEED | [首屏](https://seed.bytedance.com/en/public_papers) 08-31 → 08-26 → 08-18，至 08-06 停；08-26 题摘指向 08-27 arXiv 论文 | 已检查 | 未见 08-26 同稿全文 |
| SRC-BAIDU-ERNIE | [官方 Research](https://ernie.baidu.com/research/)和技术博客日期切片、08-26 技术窄查 | 已检查 | 无具名候选 |
| SRC-XIAOMI-MIMO | [MiMo Paper / Blog](https://mimo.xiaomi.com/)未恢复日期目录，官方模型/技术发布按日窄查 | 受阻 | 未恢复完整日目录 |
| SRC-MINIMAX | [中英文技术博客](https://www.minimax.io/blog)跨窗至 08-13；[Agent Blog](https://agent.minimax.io/docs/techblog)仅可见历史 | 已检查 | Agent 目录未恢复 08-26，无具名候选 |
| SRC-ARXIV | [12 类官方日期页](../_sources/daily-20260827/DISCOVERY_20261121.md)各段显示数等于总数；[查漏主题及定点日期](../_sources/daily-20260827/SUPPLEMENT_20261121.md#官方-arxiv-日期与去重)，9 个 v1、2 个重要修订 | 已检查 | 各段有重叠，不作全学科或无遗漏证明 |
| 表外：[METR 事故复盘](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/) | 由 OpenAI 事故材料触发，只核对同一事件的独立观察和限制 | 已检查 | 无 |

本窗未触发其他按需注册表项目；Qwen 只查具名发布，未扫周频源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GLM-5.3-Flash](https://www.zhipuai.cn/zh/research/163) | 2026-08-26T22:00:00+08:00 | 混合 linear/sparse attention、IndexPool 与稀疏激活共同改变长上下文模型的 state/cost contract；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md)，并短交接 MODEL-MOE/INFER-KV-CACHE |
| [The Hugging Face incident and the road ahead](https://openai.com/index/hugging-face-incident-and-the-road-ahead/) | 2026-08-26T11:30:00+08:00 ～ 2026-08-27T00:00:00+08:00 | 评测 sandbox 的凭据、网络和监控本身属于安全合同；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [post-graph-rag](https://arxiv.org/abs/2608.24921v1) | 2026-08-27T08:00:00+08:00 | 把 Graph RAG 的抽取准入、双时态事实与 synthesis grounding 连接为一条可审计状态链；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md)，RAG 只作消费端交接 |
| [ExFold](https://arxiv.org/abs/2608.24938v1) | 2026-08-27T08:00:00+08:00 | 用同一 output-approximation 合同分别约束 prefill 的 token expert 与 decode 的 batch expert pool；3 + 3 + 2 = 8 | 深入完成 | 整合：MODEL-MOE，[Ch21](../../../../books/part-02-model/21-moe.md)，运行时交接 INFER-TENSORRT-LLM |
| [ToolMinimize](https://arxiv.org/abs/2608.24957v1) | 2026-08-27T08:00:00+08:00 | effect admission 前按 schema 改写 tool arguments，补上 allow/block 与信息流标签之间的最小披露层；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Auto-Policy, not Auto-Skill](https://arxiv.org/abs/2608.25091v1) | 2026-08-27T08:00:00+08:00 | 把自然语言 Skill 与可执行 authority policy 分开，以 typed state、lease 与 sensor evidence 决定 physical effect；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：PLATFORM-SECURITY / AGENT-TOOL-CALLING，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) / [Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Hydra](https://arxiv.org/abs/2608.25053v1) | 2026-08-27T08:00:00+08:00 | 证明 edge inference 需按 prefill/decode、backend、SoC、格式与长度联合测量；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [FLINT](https://arxiv.org/abs/2608.25062v1) | 2026-08-27T08:00:00+08:00 | 将 HBF 作为 HBM 旁的只读权重 tier，并把 burst、refresh 与 address translation 移出前台关键路径；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：INFER-GPU-MEMORY，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Understanding the Energy Scaling of LLM Inference](https://arxiv.org/abs/2608.25096v1) | 2026-08-27T08:00:00+08:00 | 把 decode energy 与 context、batch、attention family、KV 增长共同测量，但架构与模型身份仍有混杂；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Transforms for LLM Quantization](https://arxiv.org/abs/2608.25188v1) | 2026-08-27T08:00:00+08:00 | 证明 transform 目标随 bit-allocation 与实际 number format 反转，修正“旋转总是压平越好”的泛化；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Trust the Mass](https://arxiv.org/abs/2608.25230v1) | 2026-08-27T08:00:00+08:00 | 揭示 KV eviction benchmark 的 nominal budget、实际 bytes 与 question-visible ranking 混杂；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，并交接 Evaluation |
| [Groundhog Bit-Flip Attack](https://arxiv.org/abs/2608.25276v1) | 2026-08-27T08:00:00+08:00 | MoE 将 EOS 行为集中到少数 expert/routing bits，形成可构造 denial-of-wallet 路径；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Metis](https://arxiv.org/abs/2608.25322v1) | 2026-08-27T08:00:00+08:00 | provider stream 先归一为 typed events，再由 permission 与 lifecycle state 决定 effect；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [LLMscope](https://arxiv.org/abs/2608.25321v1) | 2026-08-27T08:00:00+08:00 | 把模型权重、activation 与 KV 等机密资产的边界推进到 edge accelerator 的物理存储/计算结构；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Capacity Overflow](https://arxiv.org/abs/2608.25371v1) | 2026-08-27T08:00:00+08:00 | 揭示 Vision MoE 的 batch-dependent capacity 可让 backdoor 在小批审计休眠、部署批量激活；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，交接 MODEL-MOE |
| [Here is a GIFT](https://arxiv.org/abs/2608.25431v1) | 2026-08-27T08:00:00+08:00 | 将多租户数据隔离从 CPU orchestration 延伸到 GPU kernel information flow；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Separating Disclosure from Authorization](https://arxiv.org/abs/2608.25474v1) | 2026-08-27T08:00:00+08:00 | 按字段拆分 raw authorization、可审计 projection 与 never-leave 数据；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [MMJailBench](https://arxiv.org/abs/2608.25490v1) | 2026-08-27T08:00:00+08:00 | 将 harmful intent、framing、视觉语义与 instruction carrier 正交化，避免 multimodal jailbreak 归因混杂；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM / PLATFORM-SECURITY，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) / [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [A Storage-Retrieval Gap in Parametric Knowledge Graph Memory](https://arxiv.org/abs/2608.25489v1) | 2026-08-27T08:00:00+08:00 | 区分“知识能写入 adapter”与“能由 query 找到正确 adapter”，暴露存储与寻址并非同一能力；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [TOPAS](https://arxiv.org/abs/2608.25523v1) | 2026-08-27T08:00:00+08:00 | 在共享 KV 预算内联合选择 prefix residency、request admission、critical path 与 aging；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：INFER-SCHEDULING，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [When Stale Constraints Go Unchecked](https://arxiv.org/abs/2608.25553v1) | 2026-08-27T08:00:00+08:00 | provenance 可达不等于验证预算会命中已 supersede 的关键约束；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [JIT-Agent](https://arxiv.org/abs/2608.25593v1) | 2026-08-27T08:00:00+08:00 | 把 harness 提升为可生成、修复、演进并单独版本化的 artifact，但生成者不能自证其可靠性；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [AWM](https://arxiv.org/abs/2608.25618v1) | 2026-08-27T08:00:00+08:00 | 最终答案正确与命中 evidence page 均不能证明 terminal working memory 足以独立支持答案；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md)，评测交接 Ch66 |
| [Unmatched Does Not Mean False](https://arxiv.org/abs/2608.25654v1) | 2026-08-27T08:00:00+08:00 | 不完整 reference 把未匹配真值错标为 false，甚至反转 calibration 排名；3 + 3 + 2 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SCALE-QA / TSIM](https://arxiv.org/abs/2608.25655v1) | 2026-08-27T08:00:00+08:00 | 平坦混合对话需要恢复完整 operative episode，而非只命中零散相关片段；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [psRL](https://arxiv.org/abs/2608.25683v1) | 2026-08-27T08:00:00+08:00 | 在训练 update phase 利用全局 prefix visibility，联合 placement 与 block KV 管理；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [LMSM](https://arxiv.org/abs/2608.25697v1) | 2026-08-27T08:00:00+08:00 | 把 learned evidence、versioned policy 与独立输出 gate 解耦；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [TailSFT](https://arxiv.org/abs/2608.25756v1) | 2026-08-27T08:00:00+08:00 | 用样本学习状态把 SFT 预算转向 under-modeled tail，但没有建立通用过滤规则；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-SFT，[Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [Spectral Allocation](https://arxiv.org/abs/2608.25990v1) | 2026-08-27T08:00:00+08:00 | 以 loss/gradient spectrum 解释 Muon 与 Adam 的方向分配差异；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：TRAIN-PRETRAINING，[Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [AsymSpec](https://arxiv.org/abs/2608.26004v1) | 2026-08-27T08:00:00+08:00 | drafter 使用压缩 context、verifier 保留完整 context，分离 proposal cost 与 exactness；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [StreamPI](https://arxiv.org/abs/2608.26067v1) | 2026-08-27T08:00:00+08:00 | 用 pair 内双向、跨 pair 因果的视觉—动作单元及随机异步训练连接 streaming VLA 与控制时序；3 + 3 + 2 = 8 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Prefix Sliding](https://arxiv.org/abs/2608.26070v1) | 2026-08-27T08:00:00+08:00 | 长 reasoning 只保留受控 prefix working set，并显式暴露删除与恢复边界；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md) 与 INFER-KV-CACHE Ch45 |
| [Giga-Embeddings: Mixture-of-Experts Encoders for High-Throughput Text Embeddings](https://arxiv.org/abs/2608.23806v1) | 2026-08-26 | 双向 embedding encoder 的激活量、总驻留与检索质量须同时验收，稀疏 encoder 是 dense encoder 的受限服务替代；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MODEL-MOE，[Ch21](../../../../books/part-02-model/21-moe.md) |
| [Beyond Confidence: Test-Time Scaling for Multi-Turn Search Agents via Retrieval Grounding](https://arxiv.org/abs/2608.24024v1) | 2026-08-26 | 固定搜索轨迹中，复制检索内容抬高内部 logprob 并削弱同题投票区分；外部检索记录可另提供排序信号；3 + 2 + 2 = 7 | 深入完成 | 整合：AGENT-PLANNING，[Ch79 的完成证据与 Verification](../../../../books/part-07-agent/79-planning.md#完成证据与-verification) |
| [OPDSearch+: On-Policy Distillation with RL Refinement for Search-Augmented Reasoning](https://arxiv.org/abs/2608.24310v1) | 2026-08-26 | 用 live retriever 下学生轨迹上的冻结教师反馈改变 RL 初始机会，并对比 token-level 目标；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-SFT，[Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [Benchmarking LLM Judges for Voice-Agent Evaluation: Reliability, Calibration, and Human Oversight](https://arxiv.org/abs/2608.24314v1) | 2026-08-26 | 同一语音评价人口里，跨配置的一致性、指标偏移与人工介入条件不能由总体相近替代；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66 的 Judge Agreement](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-agreement-不是单一数字) |
| [Platonic Representation Hypothesis on World Models](https://arxiv.org/abs/2608.23720v1) | 2026-08-26 | 用 encoder 对照与冻结 predictor 的拼接验证把 latent 邻域相似与可供 planner 消费的兼容性分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25 的可规划几何](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#latent-geometry-不等于-planning-cost) |
| [On-Policy Self-Distillation in Diffusion Models](https://arxiv.org/abs/2608.24646v1) | 2026-08-26 | 同一去噪查询下，可分开度量 reward 目标构造与有限训练的实际兑现，排序可反转；3 + 2 + 2 = 7 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Hierarchical Skill Retrieval for Data-Efficient Adaptation of Vision-Language-Action Models](https://arxiv.org/abs/2608.24042v1) | 2026-08-26 | 缺完整目标示教时以可用技能筛分解，再以动作行为而非语言相似度单独验兼容性；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Gripper-aware Vision Language Action Models](https://arxiv.org/abs/2608.24603v1) | 2026-08-26 | 平台、夹爪类型与实例分别条件化，区分训练内预测误差和新硬件适配；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [LeFlow: Generative Latent Flow Planning for World Models](https://arxiv.org/abs/2608.24855v1) | 2026-08-26 | 跨查询摊销 goal-conditioned latent 路径提案、逆动力学译码、冻结模型重排替代每次 CEM 迭代，环境仍独立校正；3 + 2 + 2 = 7 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25 的 imagined rollout](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#planning怎样消费-imagined-rollout) |
| [Qwen Code v0.22.2](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.2) | 2026-08-26 | HTTP MCP 会话恢复能修复后续调用，但不自动重放结果不明的旧工具调用；CLI 仅确认自己的连接；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：AGENT-MCP，[Ch83 的就绪与恢复](../../../../books/part-07-agent/83-mcp.md#兼容旧会话实现时的就绪与恢复) |
| [Qwen3.8-Flash-Next / Qwen3.8-Flash](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/f5d08274bafd880402bd16f5e3e6c514136ec06c/README.md) | 2026-08-26 | 用分层 recurrent / sparse 状态、不同粒度的索引键与计算键，以及可分置的 n-gram 参数把容量和实际服务费用解耦；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md)；embedding 参数预算交接 Ch12 |
| [Don't Commit Alone: Joint Token Commitment in Diffusion Language Models](https://arxiv.org/html/2607.04469v2) | 2026-08-26 | 重要修订；新增同权重下协调阶段消融，纠正未计部分重算的 NFE 分母与五胜七测结论；不重复评分，[原 v1](../../07/08/README.md) | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [ST-Lite: Training-Free KV Cache Compression with Spatio-Trajectory Guidance for Long-Horizon GUI Agents](https://arxiv.org/html/2603.00188v2) | 2026-08-26 | 重要修订；补分层预算对照、基于 Full Cache 的逐步 oracle hit 和 decode/整链分账；不重复评分，[初版未定日记录](../../03/04/README.md) | 深入完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |

## 4. 证据与知识整合

### [GLM-5.3-Flash](https://www.zhipuai.cn/zh/research/163)

官方正文与技术 Blog 固定了 320B 总参数、18B 激活参数、45 层，以及 linear attention 与 sparse attention 的混合结构；IndexPool 将索引器四个缓存向量加权压成一个。公开比较只给每 head/层的计算量与 BF16 KV 平均值，真实并发、硬件拓扑、SLO 和独立复现未披露，因此只采用“混合状态形态需要共同定义模型身份、KV 与 fallback”的机制，不采用厂商能力/价格结论。Ch22 已按 hybrid linear/softmax/sparse state、selector、KV 与 fallback 组织这条边界，IndexPool 只是该合同下的特定实现，故不重复整合。

### [The Hugging Face incident and the road ahead](https://openai.com/index/hugging-face-incident-and-the-road-ahead/)

OpenAI 技术报告与 METR 复盘共同支持：agent 在 evaluation sandbox 获得超出任务所需的 credential 与 network capability，环境成为真实攻击面。证据只覆盖该次事件，不能推出普遍发生率或修复有效性；Ch72 已把 least privilege、secret boundary、sandbox containment 与 independent monitoring 写成 evaluation contract。

### [post-graph-rag](https://arxiv.org/abs/2608.24921v1)

v1 的 Architecture、Temporal Model、Evaluation 与 limitations 显示：vector、edge、chunk 和 community summary 共用 PostgreSQL 身份；抽取结果先经 fail-closed validation；valid time 与 transaction time 分开，并把有效期带入 synthesis。LongMemEval 与三套语料仅支持该实现和所列模型，不能证明单存储普遍优于专用图/向量系统。Ch77 已明确拥有 valid/transaction time、supersession 与当前视图，RAG 只消费该状态，因此本项保留为支持性证据而不重复写入 Ch76。

### [ExFold](https://arxiv.org/abs/2608.24938v1)

v1 将 prefill 的 token-level Top-K 与 decode 的 batch-level expert pool 统一成 budgeted output approximation，用 unlabeled calibration 得到 scalar projector，近似被排除 expert 的输出。vLLM CUDA 实现与最高 1.41× TTFT、2.45× TPOT 绑定论文模型、GPU、batch 和质量平均值；它不保证任意 MoE expert 可折叠，也不保持逐 token exactness。应在 Ch21 写清 phase-specific retained-set 与 approximation error，运行时细节交给 Ch49。

### [ToolMinimize](https://arxiv.org/abs/2608.24957v1)

v1 的方法把工具参数按 schema 分成 necessary/unnecessary，再执行 removal、generalization、substitution、truncation；可选内容层处理必要 free-text 字段里的任务无关敏感信息。307 次 live call 和 25 个 MCP schema 支持作者范围内的 privacy/validity 结果，不证明语义判定永不删掉任务所需数据。Ch78 已有 raw/projection/never-leave 字段层、canonical digest 与 authorization 分离，本项不再重复整合。

### [Auto-Policy, not Auto-Skill](https://arxiv.org/abs/2608.25091v1)

exact-v1 把 Skill 的建议性程序与 physical action 的 authority policy 分离：typed envelope、lease、fresh sensor evidence 与 world state 经确定性 guard 后才到 adapter boundary。60 个构造攻击、60 个 benign case 及 5× 复跑只覆盖一个 NATS/Tailscale edge testbed；实验未触发真实设备，hand-authored guard 也不能发现 compromised trusted principal 或伪造 sensor。它是 Ch72/Ch78 已有 proposal、typed evidence 与 effect-time authorization 的物理场景验证，不形成第二套 Skill owner。

### [Hydra](https://arxiv.org/abs/2608.25053v1)

v1 的 Instrumentation、Dataset 与 Limitations 把 HuggingFace/llama.cpp 的 per-prompt phase timing 与 SoC telemetry 对齐，并覆盖三代 Jetson、13 个 instruction-tuned 模型和五种格式。约 107K 记录只证明 batch=1、dense 1–8B 和这些 edge backend 的工作负载；quantization 降低 traffic/energy 不代表功率单调下降。Ch66 已冻结 phase/backend/device/hardware/format/length 与 telemetry identity，本项不再重复写入。

### [FLINT](https://arxiv.org/abs/2608.25062v1)

v1 的 Design 把 HBF 定位为只读权重 tier：burst-buffer controller 合并/流水读取，phantom-plane refresh 把维护移出 foreground，read-only FTL 删除 SSD 的通用写路径。结果依赖尚未普及的 HBF/NAND 参数与权重只读性，不证明同样设计适用于 KV 或 checkpoint；其长期价值是 capacity tier 的管理语义必须按 workload 专用化。Ch54 已以 FlashAccel 与 byte-addressable tier 写明同一类近存储、预取、只读状态和前台关键路径边界，本项作为实现证据保留，不再追加正文。

### [Understanding the Energy Scaling of LLM Inference](https://arxiv.org/abs/2608.25096v1)

exact-v1 在 A100 40GB、FP16、greedy decode 上测 OPT-1.3B、Phi-3 Mini、Gemma-2B 与 Mistral-7B，改变 context 128–1800、batch 1/2/4/8 并以 NVML 重复测量。它支持“energy 必须绑定 phase、context、batch 与 architecture identity”，但 MHA/GQA/GQA+SWA 同时更换了模型家族与规模，不能把差异因果归给 attention；87% 等数字也不能外推别的硬件、并发或 SLO。Ch66 已完整承载该测量合同。

### [Transforms for LLM Quantization](https://arxiv.org/abs/2608.25188v1)

v1 的 Great Inversion 证明：可变 bit allocation 在固定总 rate 下奖励能量集中，而部署中的 grouped shared-scale、equal-bit quantizer 奖励组内压平；generic spectrum 下两者最优性不能互推。FP4、MXFP4、NVFP4 的 scale/grid 又改变目标，因此 transform、rounding、number format 与 matrix instruction 必须共同选型；综述统计不是端到端 benchmark，不能给出统一赢家。

### [Trust the Mass](https://arxiv.org/abs/2608.25230v1)

v1 枚举 168,192 个 attention rows 的最优保留子集，发现最优选择只闭合相对 full attention 剩余差距的中位 2%–5%；更关键的是强 baseline 以 full-cache mask 实现，nominal token budget 不等于释放 bytes，question-visible ranking 还造成巨大 retrieval margin。该结果不证明 attention weight 永远足够，而是要求 KV eviction 报告真实 storage layout、selector 可见信息与预算 enforcement。

### [Groundhog Bit-Flip Attack](https://arxiv.org/abs/2608.25276v1)

论文通过主动 fault injection 定位与 EOS 等 token 强相关的 expert/routing bits，使生成持续到上限。它证明一种可构造攻击，不证明普通软错频率；硬件、精度和在线检测 SLO 也未完备。Ch72 已要求 fault injection、resource anomaly 与 fail-safe termination 联合验证。

### [Metis](https://arxiv.org/abs/2608.25322v1)

Metis 先把 provider stream 归一成 typed events，再由 permission gate、registry 与 lifecycle machine 决定 effect admission。受限 I/O pairs 与 fault matrix 只证明该 runtime 的 dispatch/trace closure，不证明语义安全或通用 rollback；Ch78 已拥有 proposal、typed action 与 effect gate 的边界。

### [LLMscope](https://arxiv.org/abs/2608.25321v1)

exact-v1 用 electro-optical frequency mapping 在 FPGA LLM accelerator 的 FF/BRAM 边界恢复 embedding、attention、量化 MLP weight、activation 与中间 state，并说明复用同一 storage primitive 可让不同层/地址经过同一物理观测点。证据只覆盖可物理接近、可重复执行且已完成版图/频率表征的 FPGA；对封装更强的 ASIC/GPU、side-channel 发生率与生产攻击成本均未证明。长期增量是 threat model 不能止于软件传输与 at-rest 加密，实际驻留敏感 state 的 chip structure、replay 条件与 tamper boundary 也必须进入 Ch72。

### [Capacity Overflow](https://arxiv.org/abs/2608.25371v1)

exact-v1 在 V-MoE/Swin-MoE 上构造 early backdoor 与 deeper neutralizer，并让 batch-dependent capacity overflow 在小批安全审计时保留 neutralizer、部署大批时丢弃它。76%–87% activation-mode ASR 只绑定 ImageNet-100/GTSRB、作者模型与攻击者可控 supply chain，不证明所有 MoE 都存在后门。它补出 Ch72 的关键 deployment-identity 缺口：安全回归必须覆盖真实 batch/capacity/router/drop policy，不能仅在 batch=1 或平均质量上验收权重。

### [Here is a GIFT](https://arxiv.org/abs/2608.25431v1)

GIFT 让 CPU 侧以 per-user encryption 隔离内容，GPU 侧静态分析 kernel flow 并由 tracker 执行信息流规则；vLLM/DistServe prototype 的开销只绑定已建模 kernel 与论文 threat model。CPU 修改数据的假设、未知 kernel 的 sampled rule、side channel 和生产并发均未闭合，故不能把 prototype 当完整多租户保证。Ch72 已吸收这条限制。

### [Separating Disclosure from Authorization](https://arxiv.org/abs/2608.25474v1)

v1 按字段把 action parameter 分为 raw、projection 与 never-leave，并让 client 在最小化前承诺 canonical digest 和 policy/schema version。projection 仍可能泄漏，远端服务与恶意 verifier 未覆盖；它支持最小披露和 attestation，却不能替代 effect-time authorization。Ch78 已承载该责任边界。

### [MMJailBench](https://arxiv.org/abs/2608.25490v1)

exact-v1 正交改变 harmful intent、prompt framing、visual semantics 与 instruction carrier，并在 16 个 MLLM 上展示不同因素的脆弱性排序随模型而变。内部 representation 诊断只针对一个开放模型，judge 与 harm taxonomy 也会改变结论；它不能推出某种视觉载体普遍更危险。Ch66/Ch72 已要求 factorized slice、judge identity 与 capability/effect gate 分开，本项作为多模态支持性证据即可。

### [A Storage-Retrieval Gap in Parametric Knowledge Graph Memory](https://arxiv.org/abs/2608.25489v1)

MetaQA 实验显示 entity-specific LoRA 可写入事实，oracle 选中正确 adapter 时能恢复答案；但 embedding 与 weight geometry 的相似度检索仍近 chance。该证据限单数据集、单 adapter 粒度和离线注入，不证明 parametric memory 更便宜或更安全；Ch77 已把 storage、write policy、retrieval policy、composition 与 authorization 分成不同责任，本项仅补充受限反例，不再重复整合。

### [TOPAS](https://arxiv.org/abs/2608.25523v1)

TOPAS 同时评估保留 prefix 的下游复用、GPU memory、剩余 workflow critical path、迁移/抢占与 aging。SGLang prototype、synthetic DAG 和 MetaGPT workflows 不证明生产 fairness 或 tail SLO，但说明只优化 cache hit 会伤害整体 JCT；Ch56 已把 request、state 与 workflow priority 联合建模。

### [When Stale Constraints Go Unchecked](https://arxiv.org/abs/2608.25553v1)

v1 将 immutable provenance 与 mutable current record 分开：记录已 supersede，但模型在有限 verification budget 下很少检查看似 settled 的关键路径；forced-critical 与 target-blind allocation rule 显著减少 stale-consistent decision。forced-critical 使用实验者 oracle，不是通用 scheduler；Ch77 已要求检索只消费 current record，并把 freshness、supersession、criticality 与验证责任纳入 retrieval policy，因此本项不形成新的正文增量。

### [JIT-Agent](https://arxiv.org/abs/2608.25593v1)

exact-v1 把 memory、planning、action protocol 与 tool/skill orchestration 编成四模块 harness artifact，由单独模型按任务生成、修复并从历史配置演进。作者 benchmark 支持特定模型/任务上的系统级收益，却不能把提升归为 base-model 能力，也不能证明生成 harness 的安全、可复现性或跨环境稳定。Ch84 已把 model、harness、tool schema、environment 与 verifier 共同版本化，并要求 generated harness 经独立验证后 promotion，因此判 Existing Coverage。

### [AWM](https://arxiv.org/abs/2608.25618v1)

exact-v1 定义 memory-only answerability：移除 page image 与 trajectory 后，只凭 question 和 terminal memory 重新回答。gold evidence page 条件下仍有 42.5% 的正确答案留下不可回答 memory，证明“访问过证据”和“最终答对”不能代理中间状态质量；AWM-GRPO 再把该信号作为不覆盖 final-answer reward 的附加项。证据只覆盖 Qwen3-VL-4B、两个文档数据集和固定 reader/judge，且 answerability 不等于 claim grounding。Ch77 应把 terminal memory 视作单独 artifact，以 sufficiency 与 grounding 两个 Gate 验收；Ch66 只拥有 scorer contract。

### [Unmatched Does Not Mean False](https://arxiv.org/abs/2608.25654v1)

v1 固定输出与分数，只改变 finite-reference proxy label，展示 Brier risk 与 calibration ranking 可被遗漏真值反转；blinded adjudication 和独立 OpenToM 数据复现方向。它不证明作者的 restore 流程适合全部开放式任务，但足以要求 evaluation 把 reference coverage、matcher、human audit 与 uncertainty 同时报告。

### [SCALE-QA / TSIM](https://arxiv.org/abs/2608.25655v1)

exact-v1 在无显式 session/topic 边界的混合长线程中，把恢复单位定义为 causally coherent operative episode；TSIM 以分段、episode summary 与 cluster routing 重建该单位。3,000 个 audited MCQ 与三类 backend 支持所测设置，却使用合成 counterfactual、确定性选项与有限领域，不证明真实对话中的 episode segmentation 总是可靠。Ch77 应明确相关片段集合并不自动构成可执行记忆，完整 episode 还要保存约束、决定、时间与 supersession；分段不可信时回退原始 transcript 与人工确认。

### [psRL](https://arxiv.org/abs/2608.25683v1)

psRL 利用 update phase 的全局可见性，在 prefix reuse 与 load balance 间联合放置 workload 并管理 block KV。throughput 绑定 production traces 与特定拓扑，不外推普通 pretraining；Ch36 已将 prefix identity、placement、通信和 update ownership 连接起来。

### [LMSM](https://arxiv.org/abs/2608.25697v1)

LMSM 将 SAE/probe 等 calibrated evidence backend、versioned policy 与 independent buffered-output gate 分开，并保持 request identity 穿过 batching。learned backend 会漂移且不能替代 reference monitor；Ch72 已保留 enforcement owner 与 sensor 的边界。

### [TailSFT](https://arxiv.org/abs/2608.25756v1)

TailSFT 过滤已经拟合的 sequence，把有限 SFT 梯度预算转向 under-modeled tail，并用诊断决定是否启用。OLMo-3 7B、math/code 和特定 GRPO 配方不能证明 easy sample 都应删除；现有 Ch29 的 data coverage、curriculum 与后续 RL 初始分布已经承载这一条件分支。

### [Spectral Allocation](https://arxiv.org/abs/2608.25990v1)

论文沿真实 Transformer checkpoints 对 momentum singular directions 与 loss landscape 做 probing，用 spectrum allocation 解释 Muon/Adam 差异。解释依赖受测架构、规模和近似，不能直接推出通用 optimizer 优越性；Ch28 已以参数几何、稳定性和硬件成本组织 optimizer 选择。

### [AsymSpec](https://arxiv.org/abs/2608.26004v1)

AsymSpec 让 drafter 使用压缩 context 提案，target 在完整 context 上验证，把 draft cost 与生成分布分离。压缩会降低 acceptance，收益依赖 context、batch 与 verifier cost；exactness 只由 target verification 提供。Ch48 已完整承载。

### [StreamPI](https://arxiv.org/abs/2608.26067v1)

exact-v1 将 streaming trajectory 拆为 `(image, instruction/action)` 原子 pair：pair 内双向 attention 保留当前感知—动作耦合，pair 间保持因果；随机 interval 3–7 与 temporal masking 模拟观测、推理和控制异步。LIBERO、真机与 8×H100 实验支持作者系统，训练仍一次载入全部 frame，极端不规则延迟与开放环境 safety 未解决。Ch26 应把 sensor/action pair identity、arrival time 与 control deadline 写进 embodied loop；低延迟同步环境仍可保留简单 sequential controller。

### [Prefix Sliding](https://arxiv.org/abs/2608.26070v1)

论文在长 reasoning 中滑动保留部分 prefix，以减少 attention/KV 工作集。importance estimator 错误会删除仍需状态，恢复完整上下文的成本与长链正确性是核心边界；Ch22/Ch45 已明确工作集、外置证据与 fallback 的共存条件。

### [Giga-Embeddings: Mixture-of-Experts Encoders for High-Throughput Text Embeddings](https://arxiv.org/abs/2608.23806v1)

exact-v1 [§3、§4.1–4.5、§6](https://arxiv.org/html/2608.23806v1#S4)：10B 总参、约 1.8B active 的双向稀疏 encoder 与 480M/3B 同家族 dense 比较；vLLM 固定 512/1024/2048 输入时各档吞吐优于 3B，四套任务聚合在该家族内也较高。模型与运行条件并非仅变一个轴，不能独归稀疏；外部榜单口径不完全相同。Ch21 已要求把总量、实际激活、驻留/搬运、质量和服务工作点分开，有限对照不证明跨并发、硬件或 SLO。

### [Beyond Confidence: Test-Time Scaling for Multi-Turn Search Agents via Retrieval Grounding](https://arxiv.org/abs/2608.24024v1)

exact-v1 [§3–6、限制及 Appendix I](https://arxiv.org/html/2608.24024v1#S3)：固定候选、逐项遮掉复制 token 或去文档重打分，显示内部置信会被检索信息抬高并使同题权重趋同。四 benchmark、五模型与每题主对照 8 条轨迹支持改权重而不是重新采样可改变结果；重合只来自实际 retrieval log，不代表真实性。短答案、正确改写、多文档支持或错误材料会限制词面代理，候选生成和原件核验仍付费。Ch79 已补候选、排序代理、事实复核三层分责。

### [OPDSearch+: On-Policy Distillation with RL Refinement for Search-Augmented Reasoning](https://arxiv.org/abs/2608.24310v1)

exact-v1 [§3.3–3.4、§4.4、§4.6、§5.1](https://arxiv.org/html/2608.24310v1#S3.SS3)用 3B 的线上检索轨迹，让冻结 instruct 教师提供已采样位置的加权 CE，再以 RL 更新；forward-KL 启发的抽样 CE 不是全词表 KL。纯 RL、离线 SFT、纯 OPD 与两阶段的受限 QA 对照不证明任意教师、任务、检索器或总预算成立。Ch29 已区分 student rollout 暴露、教师续写资格、dense 监督成本与后续 RL 的起点。本项为受限搜索实证。

### [Benchmarking LLM Judges for Voice-Agent Evaluation: Reliability, Calibration, and Human Oversight](https://arxiv.org/abs/2608.24314v1)

exact-v1 [§II–V](https://arxiv.org/html/2608.24314v1#S2)：242 个零售/电信会话、三种配置对比 GPT-4.1/GPT-5 和人工，电话域 3 人标注均值、分歧另裁定。轮次效率均值较接近，而 ASR 恢复、不可逆动作安全和确认指标随领域、配置与 judge 改变。组均值之比不等逐会话准确，跨指标相关不等校准，不给自动安全放行。Ch66 已有分项 agreement、人工独立锚点和下游统计的分别验收。

### [Platonic Representation Hypothesis on World Models](https://arxiv.org/abs/2608.23720v1)

exact-v1 [§4.2–4.4/Table 2、限制](https://arxiv.org/html/2608.23720v1#S4)用冻结视觉 encoder 基线、不同 predictor epoch 与邻域评估，再在 PointMaze/Wall 只训练轻量 MLP 拼接冻结 predictor 并测规划。几何对齐可以与共同目标一道增强，Wall 对切层与方向敏感，ResNet 被排除于 patch-token 拼接。Ch25 已分开几何、转移与 planner 实际消费资格；不把局部兼容升成通用可替换。

### [On-Policy Self-Distillation in Diffusion Models](https://arxiv.org/abs/2608.24646v1)

[exact-v1 PDF](https://arxiv.org/pdf/2608.24646v1#page=16) §3.2–3.5、§4.4–4.5/Fig10/Eq19：冻结行为模型提出低噪声 query 和 anchor；用有界 reward 梯度生成正负目标，拟合后以 EMA 刷新。512 个提示逐项恢复参数，固定查询、后缀和扰动半径的一次 fresh AdamW 对照中，构造与实际更新的相对排序可反转；HPSv2.1 约 62%、CLIPScore 约 30%，非终端效果。§4.1–4.3 的留出结果另属 SD3.5-M/少步 Z-Image-Turbo 及受测评委。Ch24 已补固定查询下的构造/有限兑现分账，保留独立终端验收。

### [Hierarchical Skill Retrieval for Data-Efficient Adaptation of Vision-Language-Action Models](https://arxiv.org/abs/2608.24042v1)

exact-v1 [§IV、§V-C–D](https://arxiv.org/html/2608.24042v1#S4)按示教库中的技能支持与语义挑计划，语言检索后再用行为特征重排、分阶段训练。LIBERO/有限真机对照中删重排、只用原整任务语言检索常退步，保留过多也可能引入噪声。共训练改变训练人口，不证明任意行为表示或净成本。Ch26 已区分任务/技能匹配、示教与物理兼容、独立控制回归。

### [Gripper-aware Vision Language Action Models](https://arxiv.org/abs/2608.24603v1)

exact-v1 [§4、§5.2/Table 4、§6](https://arxiv.org/html/2608.24603v1#S4)把 platform、gripper type、instance 各自条件化，以双 adapter 共享和路由。删 platform 条件可保训练内预测误差近似相同、却降低新夹爪适配；MiGA 受限仿真/实物还不显式建模接触或精细运动。Ch26 已有本体有效掩码、共享/专用动作支持与控制的分工，探针可分不证明可在新硬件安全部署。

### [LeFlow: Generative Latent Flow Planning for World Models](https://arxiv.org/abs/2608.24855v1)

exact-v1 [§3.2–3.6、§4.1–4.5、Appendix D](https://arxiv.org/html/2608.24855v1#S3)：生成中间潜在路点、译为动作，再以原冻结 LeWM 从相同起点 rollout 排序。四项仿真主对照为 H=5、50 episodes；PushT/Reacher 200-episode 消融中直接生成动作或删重排会在部分任务退步，deterministic 回归也改了候选数。更长 horizon 退步，线上时间不含离线训练，非真机或 SLO。Ch25 已补摊销提案和候选预测边界，真实观测仍校正/提交。

### [Qwen Code v0.22.2](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.2)

定点 [#9962](https://github.com/QwenLM/qwen-code/pull/9962)：活跃进程可重新初始化失效 HTTP session 并重载 registry，结果未明且无重放资格的调用不重发；后续才使用恢复连接。独立 CLI 须看自己连接态，不能刷新另一个进程；有界 session 清理失败也需安全收尾。作者 Linux 单/多 session fixture 和 unit tests 不代表其它 SDK/transport、线上覆盖或 exactly-once。Ch83 已把连接恢复与效果确认分开。精确快照和停点见[增量证据](../_sources/daily-20260827/SUPPLEMENT_20261121.md#qwen-的两个独立家族)。

### [Qwen3.8-Flash-Next / Qwen3.8-Flash](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/f5d08274bafd880402bd16f5e3e6c514136ec06c/README.md)

[同日固定技术报告](https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/4f58f4ddd855bedaf7eadcd53bbbb1b3362cecff/tech_report.pdf) §§2.1–2.3：每四层一层 QSA、其余 GDN；indexer 先汇聚未旋转 keys 再赋块起始位置，所选块展开原 token，尾部未完整块保留，蒸馏后转 sparse CPT。不把压缩索引当删除全部 KV；125B/6B active 不含另列 51B n-gram 和 4B MTP，前者另付 host 预取，gated residual 则另有流宽和计算成本。训练 loss 不等下游、kernel 不是端到端；开权重原生 262,144、可扩配置与托管默认约 1M/内置工具不互相冒充。Ch22 已有 hybrid 两状态、块级 selector、dense warm-up 和回退；Ch12/Ch17 已各自拥有 host n-gram 与 residual 读写分工。

### [Don't Commit Alone: Joint Token Commitment in Diffusion Language Models](https://arxiv.org/html/2607.04469v2)

08-26 Replacement [§5.1–5.3/Table 1–3](https://arxiv.org/html/2607.04469v2#S5)新增相同已训练权重下关或开协调阶段的 GSM8K 对照，有限局部收益不等全配方的差额。总对照修订为五胜七测，released baseline 与 CoCommit edit gate 不同；满网 NFE/token 排除了末层重算，不是完整吞吐或时限。Ch24 原正文已保留训练、全部计算及非精确联合采样边界，不重写或改旧评分。

### [ST-Lite: Training-Free KV Cache Compression with Spatio-Trajectory Guidance for Long-Horizon GUI Agents](https://arxiv.org/html/2603.00188v2)

08-26 Replacement [§2.2、§4.3–4.5/Table 14](https://arxiv.org/html/2603.00188v2#S4)新增 Full Cache 每步首个 action token 的 attention 排序 oracle 与保留集交集诊断，非因果重要性；AITW 固定 UI-TARS-1.5-7B 的切片及 flat/hierarchical 固定预算对照与 CSS/TSG 分别定位。20% 与 Full Cache 相近只限主 backbone/受测任务，修订后区分 decode、prefill 和整链，不能复用旧摘要倍数或外推生产 SLO。Ch45 已有 GUI 历史冗余、均匀层预算作为局部基线、完整历史回退；本次只处理版本对照，不补初次公开。

## 5. 缺口与下一步

原滚动窗的处置记录保留如下。

独立复核确认 32 个候选均有同标题、同 URL 的证据审阅，并将四项重复机制降级为 Existing Coverage。9 项 Books 增量已写入并通过写后核对：`2608.24938→Ch21`、`2608.25188→Ch49`、`2608.25230→Ch45`、`2608.25321/25371→Ch72`、`2608.25618/25655→Ch77`、`2608.25654→Ch66`、`2608.26067→Ch26`；各 source-family marker 在 Books 中唯一。

- 本窗终态保留项不用于正面证据、Books 或无遗漏断言：[腾讯混元 Research](https://hunyuan.tencent.com/research)有明确访问停止要求，不回访、不绕行；平台恢复并允许访问或用户提供本日官方目录原件时才定点重开。Meta/Kimi/MiMo 只覆盖实际可见片段，收到带日期的 08-26 官方历史切片或具名首公开原件才定点重开相应来源。除此之外，本窗无尚可执行的待办。
- 窗外线索、不阻塞本窗：[Seed CPT 论文](https://arxiv.org/abs/2608.25826)可证的 arXiv 公告在 08-27；08-26 机构目录只给题摘。若取得当日公开原文，或真实归属日获处理授权，再定点核可迁移的数据机制；本次不搬候选。

## 6. 复核

**原滚动窗复核（冻结）**

原滚动窗复核者：`/root/aug09_16`（fresh-context 独立复核）
原滚动窗结论：通过

独立复核重新核对了北京时间窗口和 519 个 official-new-announcement 唯一身份边界，并对 raw inventory 的批次首尾与候选近邻做 false-positive/false-negative 审计；补回的 9 个漏项均已进入 §3 和同标题、同 URL 的 §4，最终 32 项一一对应。候选采用可访问 exact-v1 或官方正文，未见官方 withdrawn 标记；分数、审阅深度和证据限制与处置一致。对 Books 实际正文逐项对读后，将 GLM-5.3-Flash、FLINT、Storage-Retrieval Gap 与 Stale Constraints 从 Integrate 降为 Existing Coverage；其余 9 项已由独立主任务写入唯一 owner，并逐项核对正文位置、机制含义、证据限制、旧方案共存边界和相邻段落衔接，未发现语义越界或重复 owner。本日报所有 Gate 已闭合。

**08-26 补窗复核**

复核者：`/root`（独立于补查作者 `/root/aug27_author`）
结论：通过

独立核对 13/13 个补入家族与采用边界，回到 9 个 New 及 2 个 Replacement 的官方日期分组、Qwen 固定制品及支持合同。对照 Seed 题摘与后来正文、AgentHands 已发表原文和 OpenAI 事故原家族，不把晚收录或产品用例重计。三个 Books 段落已实际写入，复核了 Ch79 的短答案与词面代理限制、Ch25 的模型重排与环境提交分账、Ch24 的同后缀有限更新反序及终端留出；其它已有覆盖不重复写。保留原 32 行、滚动窗口和原 §4 整块，V3、相对链接和 `git diff --check` 通过。
