# Daily Research — 2025-06-06

**规范：** V3
**窗口：** 2025-06-05 ～ 2025-06-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T20:24+08:00

## 1. 结论

本窗最清楚的设计边界不是排行榜结果，而是如何拆开控制与验证。Qwen 在同一 top-100 上换重排器，小模型仍可能拖累代码检索；这不是初检召回的变化。已写入并独立核过三处：Ch23 分开学得软定位与点选掩码，Ch76 固定选中的段落后单验阅读次序，Ch56 把升级阈值与实例数/并行度联动，并分开模拟代理和真实请求 SLO。

表中 31 个唯一材料家族已独立验收：27 项标准审阅，4 项因实际知识缺口或控制边界深入审阅，3 处书稿改动通过写后复核。日期不确定的线索不计入候选；Qwen 的六款权重、技术报告和次日 arXiv 副本合为一个家族。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)按北京时间回算本窗；唯一文项为治理与已检测案例披露，按防御测量边界筛掉；其余邻近条目未入窗。 | 已检查 | 不访问对抗或复现资料；不以案例估计总体风险或防御收益。 |
| SRC-ANTHROPIC | Research 官网与 06-03～06-08 主线题名定向发现，未获本窗原始命中。 | 受阻 | 当前首页展示精选并非完整历史日目录；只证明本次定向未见。 |
| SRC-GOOGLE-AI | DeepMind Research、Google Research [六月归档](https://research.google/blog/2025/06/)、[Gemini API 更新](https://ai.google.dev/gemini-api/docs/changelog#06-05-2025)与 Vertex 说明；气候条目范围外，Pro preview 本日扩展 adaptive thinking，但 05-20 Flash 已有该接口能力。 | 已检查 | 无；缺当日新机制/对照，不用后来 GA 反推。 |
| SRC-META-AI | FAIR Research 官网及本窗附近按架构、训练、推理、多模态发布查询，未获得本窗原始命中。 | 受阻 | 研究入口为精选，日期搜索不是完整目录。 |
| SRC-QWEN | [06-05 官方发布](https://qwenlm.github.io/blog/qwen3-embedding/)、当日 GitHub 锁定报告、六款官方 HF 权重历史、arXiv DOI 事件分开核。 | 已检查 | 无；更早平台上传时点不证明外部用户可下载。 |
| SRC-DEEPSEEK | [作者官网](https://www.deepseek.com/)、R1 作者仓库 Release 与本窗模型/训练/工程主题定向查询。 | 受阻 | R1-0528 和 06-27 Release 不是本窗；门户未暴露本窗完整目录，未见其他本窗原件。 |
| SRC-MOONSHOT | [官方 Kimi Blog](https://platform.kimi.com/blog) 全部可见 2025 条目扫日期，公开列表在 05-06 与 07-11 跨过窗口；另点查官方 Kimi GitHub。 | 已检查 | 无本窗独立 Blog 或相关已列仓库 release，不代表覆盖未公开稿。 |
| SRC-TENCENT-HUNYUAN | 按本次明确停止范围未访问、未替代、未重试；发现层若识别来源归属即停止。 | 受阻 | 授权边界，不视为零命中；不使用相关新材料作为证据。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、`zai-org/GLM-4` 的 Release 与定向日期线索。 | 受阻 | 当前展示为精选与混合类型，未恢复 06-05 可逐日归档。 |
| SRC-BYTEDANCE-SEED | [Seed Publications](https://seed.bytedance.com/en/public_papers)、同日官方项目及 DOI：Sounding that Object 依 v1 纳入，SeedEdit 与 Seed-Coder 分别为晚、早的家族正文。 | 已检查 | Sounding 作者目录的 06-04 PDF 错配；论坛被拒，无重试。 |
| SRC-BAIDU-ERNIE | 官方文心博客/ERNIE 06-30 release 与本窗模型训练、多模态主题；从 arXiv 作者身份确认 [EMPO](https://arxiv.org/html/2506.04039v1) 合作论文，非由 ERNIE release 倒推。 | 已检查 | 官方博客首页无当日目录；保留该已证合作论文，不宣称企业历史全部覆盖。 |
| SRC-XIAOMI-MIMO | [官方 Papers](https://mimo.xiaomi.com/) 时间相邻的是 06-04 MiMo-VL 与 05-12 MiMo；据作者仓库定点对比两个历史 PDF 与精确 arXiv v1。 | 已检查 | 更早权重与正文不混同；06-05 只是已有正文进入 arXiv，不证明新增纠错。 |
| SRC-MINIMAX | 国际/中文官方博客、Agent Tech Blog、MiniMax-AI 的窄日期与训练/长文本/生成主题发现。 | 受阻 | 页面可访问但首页不提供完整历史日档；未证窗内命中。 |
| SRC-ARXIV | [本日查询与日期依据](../_sources/daily-20250606/RESEARCH_20261122.md#arxiv-定向候选发现)：六组主题元数据再回到精确 v1；官方月列表 12 类按当期 ID 邻域定向查漏，末批定点处理结束。 | 受阻 | 仅少数有潜在机制价值的 v1 公告包络跨日；具体保留项见 §5，已确认项不被阻。 |
| SRC-OPENREVIEW | 仅对 Sounding that Object 的具体早正文线索触发，论坛及 API 均拒绝；正式 ICML PMLR 卷页是后续发布。 | 受阻 | 已隔离；不以 URL 或撤回/未撤回推断早期论坛公开时间。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models](https://qwenlm.github.io/blog/qwen3-embedding/) | 2025-06-05 | 固定第一阶段候选后核重排器的条件收益；0.6B 在一项代码检索反退，不能由多加 scorer 承诺普增。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 §参数化知识的边界及检索表示](../../../../books/part-07-agent/76-rag.md#参数化知识的边界)。 |
| [Sounding that Object: Interactive Object-Aware Image to Audio Generation](https://arxiv.org/html/2506.04214v1) | 2025-06-05 | 整帧声音条件掩没对象；训练软定位、推理显式分割只在共享读口条件下可换，双端硬掩码反退。2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 §表示演进](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示演进从专用特征到统一协议)，已独立写后核验。 |
| [Parallel CPU-GPU Execution for LLM Inference on Constrained GPUs](https://arxiv.org/html/2506.03296v1) | 2025-06-05 | 内存受限时让 CPU/GPU decode Attention 在同轮重叠，并比较异步重叠和非对称流水的条件。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 §Heterogeneous Offload](../../../../books/part-05-inference-system/56-inference-scheduling.md#heterogeneous-offload-必须同时预算-preemption-与-state-transfer) 及分层重叠与 slack。 |
| [POSS: Position Specialist Generates Better Draft for Speculative Decoding](https://arxiv.org/html/2506.03566v1) | 2025-06-05 | 单一 draft 对不同预测距离的误差不均，按位置专门化换接受率，也增加部分每轮费用。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 的位置专用提案和目标验证、分摊每轮费用。 |
| [SwitchVLA: Execution-Aware Task Switching for Vision-Language-Action Models](https://arxiv.org/html/2506.03574v1) | 2025-06-05 | 新指令落在原动作接触中途时，显式接触相位和行为条件让 policy 学维持、回退或切换，而非把命令替换等同从头规划。2 + 2 + 2 = 6 | 标准完成 | 仅报告：确认受测桌面任务的局部条件，未证明接触代理可作为普适操作提交界。 |
| [AhaKV: Adaptive Holistic Attention-Driven KV Cache Eviction for Efficient Inference of Large Language Models](https://arxiv.org/html/2506.03762v1) | 2025-06-05 | 当前单用累加 Attention 驱逐会偏向早位；把样本累积、步增益与 value prior 分开以修正排序。2 + 1 + 2 = 5 | 标准完成 | 仅报告：论证在特定统计假设，保原保留边界，不把更均匀等价于真实支持。 |
| [Stronger Baselines for Retrieval-Augmented Generation with Long-Context Language Models](https://arxiv.org/html/2506.03989v1) | 2025-06-05 | 同检索预算下恢复原文段落次序可挑战复杂摘要/Agent 流程；比较显示全读仍可在短文赢。3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76 §Packing](../../../../books/part-07-agent/76-rag.md#packing-提交的是有预算的实际证据而非完整排名)，已独立写后核验。 |
| [MMR-V: What's Left Unsaid? A Benchmark for Multimodal Deep Reasoning in Videos](https://arxiv.org/html/2506.04141v1) | 2025-06-05 | 把问及帧与远处证据帧分开、按干扰项测捷径，更多帧或文本式 CoT 的增益不能替代找证据。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受作者筛选视频与抽帧设置约束，补一个诊断对照，不作普遍能力重估。 |
| [Cascadia: A Cascade Serving System for Large Language Models](https://arxiv.org/html/2506.04203v1) | 2025-06-05 | 级联阈值改变各层流量，因此并行策略与 placement 要共同求解，不能先把部署视为常量。3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 §Cascade](../../../../books/part-05-inference-system/56-inference-scheduling.md#cascade-与-pregen-router-的成本坐标不同)，已独立写后核验。 |
| [Hopscotch: Discovering and Skipping Redundancies in Language Models](https://arxiv.org/html/2506.03303v1) | 2025-06-05 | 跳过 attention 支路不仅减算，还改变后继层输入；共同选跳层位置和剩余支路缩放。2 + 1 + 2 = 5 | 标准完成 | 仅报告：缩放补偿是受测恢复手段，未改写剪枝收益的一般约束。 |
| [Time Course MechInterp: Analyzing the Evolution of Components and Knowledge in Large Language Models](https://arxiv.org/html/2506.03434v1) | 2025-06-05 | 预训练检查点逐段比较同一事实读出路径，区分最终能答、同一子组件一直在承担作用。2 + 1 + 2 = 5 | 标准完成 | 仅报告：单轨迹单模型和固定阈值的有限角色演变证据。 |
| [Accurate Sublayer Pruning for Large Language Models by Exploiting Latency and Tunability Information](https://arxiv.org/html/2506.03510v1) | 2025-06-05 | attention 与 MLP 并不等时延也不等可恢复，把实测获益及可调性与候选移除一起评估。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保局部设计条件，具体代理与倍率不跨 hardware/workload 泛化。 |
| [Unifying Uniform and Binary-coding Quantization for Accurate Compression of Large Language Models](https://arxiv.org/html/2506.03781v1) | 2025-06-05 | 量化优化允许灵活重映射，导出折叠回现有 binary-coding 记录；不把训练灵活性当运行时任意格式。2 + 2 + 2 = 6 | 标准完成 | 仅报告：代数消除额外参数不等同生产加速，无需改 Ch49 的运行时合同。 |
| [Knockout LLM Assessment: Using Large Language Models for Evaluations through Iterative Pairwise Comparisons](https://arxiv.org/html/2506.03785v1) | 2025-06-05 | 同一判断模型在首轮淘汰和后续多评的人口不同；淘汰式配对不能沿用原全量总体解释。2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部比较与反例保留，不能将其当跨任务评测偏差修复。 |
| [Mitigating Hallucinations in Large Vision-Language Models via Entity-Centric Multimodal Preference Optimization](https://arxiv.org/html/2506.04039v1) | 2025-06-05 | 对齐不只换答案，固定其余关系后可分别比较错误图像、指令及回复，提高实体对齐的监督覆盖。2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 LVLM 下的负例策略，普通感知有退步，不能替代真实实体证据。 |
| [Advancing Multimodal Reasoning: From Optimized Cold Start to Staged Reinforcement Learning](https://arxiv.org/html/2506.04207v1) | 2025-06-05 | 区分冷启动、视觉 RL 零优势与末段文本 RL，使问题定位不再全归“加多模态 RL”。2 + 2 + 3 = 7 | 深入完成 | 仅报告：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)已有零优势筛组；其视觉/文本顺序只验证一套配方，不固化成普适训练日程。 |
| [LayerFlow: A Unified Model for Layer-aware Video Generation](https://arxiv.org/html/2506.04228v1) | 2025-06-05 | 以有类型的 sub-clip 序列和统一注意力同时承载前景、alpha、背景和合成，可分层输出而非逐层独立拼合。2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定层数且与数据一起变化，不据此批准任意层或端到端编辑优势。 |
| [Seeing the Arrow of Time in Large Multimodal Models](https://arxiv.org/html/2506.03340v1) | 2025-06-05 | 正放与倒放构成同源干预；仅在时向敏感任务使用反向奖励，而非看到任何视频一律惩罚倒放。2 + 2 + 2 = 6 | 标准完成 | 仅报告：同训练集 SFT 说明数据也贡献，保有限方向诊断。 |
| [Adaptive Task Vectors for Large Language Models](https://arxiv.org/html/2506.03426v1) | 2025-06-05 | 固定示例向量不能随新请求变；以小模型生成查询条件下的层注入向量，亦不是共享 LoRA 更新。2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定注入条件下的局部选择，不写成替代 ICL 或在线免费。 |
| [Debate, Reflect, and Distill: Multi-Agent Feedback with Tree-Structured Preference Optimization for Efficient Language Model Enhancement](https://arxiv.org/html/2506.03541v1) | 2025-06-05 | 把辩论日志变成分叉节点的训练对照，而非让预测端多跑一轮辩论。2 + 1 + 2 = 5 | 标准完成 | 仅报告：同提案数据上的训练结构局部证据，不采多 Agent 总因果。 |
| [Resolving Task Objective Conflicts in Unified Multimodal Understanding and Generation via Task-Aware Mixture-of-Experts](https://arxiv.org/html/2506.03591v1) | 2025-06-05 | 区分只分视觉 encoder 与在同一 AR 主干按理解/生成分配专家优化路径。2 + 2 + 2 = 6 | 标准完成 | 仅报告：单个 JanusPro 系统中缓和冲突，未证明统一模型的普适训练律。 |
| [From Understanding to Generation: An Efficient Shortcut for Evaluating Language Models](https://arxiv.org/html/2506.03592v1) | 2025-06-05 | 生成评估太慢时，可把同题改成选择作为阶段监控代理，但要先验与最终生成分数/排名的稳定关系。2 + 2 + 2 = 6 | 标准完成 | 仅报告：闭卷生成验收不可让给判别代理；保少量模型检查点的资源证据。 |
| [Multimodal Tabular Reasoning with Privileged Structured Information](https://arxiv.org/html/2506.04088v1) | 2025-06-05 | 让 teacher 训练期看表结构生成推理标注，部署 reader 只看图像，区分两者真正可见的输入。2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅在指定表格 QA/验证、同类标注配方范围保留。 |
| [Go-Browse: Training Web Agents with Structured Exploration](https://arxiv.org/html/2506.03533v1) | 2025-06-05 | 在授权离线 WebArena 重用已经观察的页面与 frontier，而不是每条合成轨迹都从首页无状态探索。2 + 2 + 2 = 6 | 标准完成 | 仅报告：观察图影响训练数据，不能据此扩展真实网站权限或保障泛化。 |
| [AdaDecode: Accelerating LLM Decoding with Adaptive Layer Parallelism](https://arxiv.org/html/2506.03700v1) | 2025-06-05 | 浅层先提出下一个 token 供后续计算，旧 token 的剩余深层在后继阶段补齐，最终 verifier 才提交。2 + 2 + 2 = 6 | 标准完成 | 仅报告：作为 Ch48 未提交状态与目标验证的有限实现对照。 |
| [Verbalized Confidence Triggers Self-Verification: Emergent Behavior Without Explicit Reasoning Supervision](https://arxiv.org/html/2506.03723v1) | 2025-06-05 | 同题生成用 gold 比对得到可校准监督，置信输出不必和显式自检 trace 一起标注。2 + 1 + 2 = 5 | 标准完成 | 仅报告：置信代理不是个人答案正确概率，局部验证可用。 |
| [STAR: Learning Diverse Robot Skill Abstractions through Rotation-Augmented Vector Quantization](https://arxiv.org/html/2506.03863v1) | 2025-06-05 | 动作码本的 collapse 与动作组合选择分别处理，不把编码器重构更好当作序列控制便稳定。2 + 2 + 2 = 6 | 标准完成 | 仅报告：依靠示教、固定 codebook 容量的受测桌面分支。 |
| [More or Less Wrong: A Benchmark for Directional Bias in LLM Comparative Reasoning](https://arxiv.org/html/2506.03923v1) | 2025-06-05 | 同一数量关系用逻辑等价的词序/方向变体问，错误是否顺着措辞漂移而不只看正确率。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控等价题评测反例，不概括所有推理偏见。 |
| [CETBench: A Novel Dataset constructed via Transformations over Programs for Benchmarking LLMs for Code-Equivalence Checking](https://arxiv.org/html/2506.04019v1) | 2025-06-05 | 等价程序只经受控改写，若答案变化就暴露模型把表面结构当作功能等价证据。2 + 1 + 2 = 5 | 标准完成 | 仅报告：程序等价评测的受控反例，模型或测试都不获普适验证权。 |
| [Guided Speculative Inference for Efficient Test-Time Alignment of LLMs](https://arxiv.org/html/2506.04118v1) | 2025-06-05 | 小模型建议与目标 reward-tilted 采样分开；不是保持未改 base model 分布的普通 exact speculative decoding。2 + 2 + 2 = 6 | 标准完成 | 仅报告：在受测数学推理报告；有限预算和 reward 偏置不能省略。 |
| [SLAC: Simulation-Pretrained Latent Action Space for Whole-Body Real-World RL](https://arxiv.org/html/2506.04147v1) | 2025-06-05 | 仿真先学动作空间与 decoder，真实任务 policy 用它探索；不把仿真的 task policy 直接迁移成现实安全能力。2 + 2 + 2 = 6 | 标准完成 | 仅报告：双臂移动操作的受测分支，未改写 Ch26 的上线与执行安全边界。 |

## 4. 证据与知识整合

### [Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models](https://qwenlm.github.io/blog/qwen3-embedding/)

以发布页和[同日固定报告](https://github.com/QwenLM/Qwen3-Embedding/blob/78f711a5544f9861b271cf7c5bd46fd646ca4d4a/qwen3_embedding_technical_report.pdf)为准。§2：Embedding 双塔各编码后单独取末 token 表示；重排 cross-encoder 联合读 query/document，不能改变首段未取回的文档。§4.2 Table 4 固定 Qwen3-Embedding-0.6B 初检 top-100：这一配置下 0.6B reranker 的 MTEB-Code 由 75.41 到 73.42，直接限制作者全提升的总括；4B/8B 不能视作只换架构，端到端硬件/延迟 Not Disclosed。§3、Table 5 在 0.6B 模型上对比仅合成、去合成与去合并设置，支持训练配方在受测配置作用，不是等训练算力的独立、普遍因果结论。Ch76 已分开初检候选、重排和 reader evidence；用该实现作为受限对照，不重复改书。

### [Sounding that Object: Interactive Object-Aware Image to Audio Generation](https://arxiv.org/html/2506.04214v1)

v1 §3.2/Fig2 把用户点选区域与图像 patch value 的聚合条件分开；训练由文本到视觉的单头点积学权重，推理才用归一 SAM 掩码替换权重而不是把现成硬掩码两端通用。§3.3 Eq6 依赖 Lipschitz/有界 value，并结算 SAM 误差、定位目标和生成器误差；统计近似不能写成无条件等价。§4.3 Table 3 AudioCaps 上文图 attention 推理 ACC/AVC `.856/.890`，部署 mask `.859/.891`，训练和部署均 mask `.763/.797`，additive attention `.103/.137`；§4.2 用户任务小样本不推广，不证明时序同步和独立真实音轨。完整成本 Not Disclosed，训练定位、SAM、视觉编码和扩散仍耗费。已在 Ch23 的 HearYourClick 后补入条件差异，`/root` 检查实际正文和前后衔接后通过。

### [Parallel CPU-GPU Execution for LLM Inference on Constrained GPUs](https://arxiv.org/html/2506.03296v1)

精确 v1 §3.2–3.4 用离线分项 profile 估每轮时间，从 GPU-only、需分子批的非对称流水与异步重叠中选择；后者让 CPU Attention 与 GPU 同轮任务并发，推导中的计算比较有一步不计传输。§4 同时换用 Llamafile CPU kernel、Pybind11 释放 GIL 与后台计算；大批例子无法把系统增益唯一归给调度。§5/Fig5 仅在指定 Xeon/T4 + LLaMA-2-7B 和 Xeon/A10 + LLaMA-3.1-8B 及各自 OSC、LiveBench、Azure Conversation、Dolphin-r1 流量上给吞吐/每 token 延迟，所用模型硬件不交叉横比；§6 明确承认 profile 偏差和调度开销。没有统计全尾、跨卡或训练精度收益。Ch56 已以 CPU attention、模块级重叠、资产传输和净 slack 解释该设计空间，记录此 workload 对照即可。

### [POSS: Position Specialist Generates Better Draft for Speculative Decoding](https://arxiv.org/html/2506.03566v1)

v1 §3.1–3.3 区分 `P(A_i | A_(i-1))` 和接受整段的乘积，给预测距分配相同权重的单 draft 不必对每一位同样好；专门层改变 proposal，目标验证仍拥有提交。§4 六任务、Llama-3-8B-Instruct 和 Llama-2-13B-chat、树宽 10/候选 60，深度选优；§5 Tables 1/2 和 §6 Figures 5/6 表明更长可接受前缀未必更快，13B 下每轮增加计算更容易抵消收益，不能推广为高并发 serving goodput。Ch48 已涵盖位置参数化的另一提案分支，以及逐轮草稿与验证成本，本文留作位置后移的局部对照。

### [SwitchVLA: Execution-Aware Task Switching for Vision-Language-Action Models](https://arxiv.org/html/2506.03574v1)

v1 §3.2–3.4/Fig2 同时消费旧/新指令和接触状态，给动作生成施加 forward、rollback、advance 行为条件。§4 Tables 1–3 用 LIBERO-Goal 与两座双臂 Franka 工作站，将 no-switch 与触前/触中/触后切换分列：从头重启或只换指令不是等价控制；同步额外依赖接触标签和示教。评估成功需要先到预设阶段，再完成新任务，不能由整体成功率推导物理回滚、安全许可或开放域意图一致。§Limitations 的非接触、抽象/漂移意图不落在三行为模型的证据内；实际部署延迟未完整披露。

### [AhaKV: Adaptive Holistic Attention-Driven KV Cache Eviction for Efficient Inference of Large Language Models](https://arxiv.org/html/2506.03762v1)

v1 §3、§4.1 Eq4 的原因是 causal 下早位置有机会进入更多次累加，作者的单调期望证明还假设同一行注意力同预期等条件。§4.2–4.3 把取样累积、基于熵的步增益以及 value prior 用于 eviction score，不宣称提升真实全 attention 的精确度。§5 Table 2 在 LLaMA2-7B-Chat 有三项关闭对照；Llama/Qwen/Gemma 的固定预算结果支持局部选择，极端小预算仍有别法更好，不能许诺无损。仅报 cache 预算和质量、不把理论打分或早位偏置推成 HBM/延迟净提升；作者未覆盖更长输入的极限。

### [Stronger Baselines for Retrieval-Augmented Generation with Long-Context Language Models](https://arxiv.org/html/2506.03989v1)

v1 §2.3、§3–4 与附录 C Tables 1–5：Snowflake Arctic-embed-m 1.5、100-token 分片、余量内按相似度选同一候选，DOS RAG 只在交给 GPT-4o/mini 前恢复原文先后。∞Bench 极小预算里 DOS 75.6 低于 Vanilla 76.2，QuALITY 短文允许全交付时全读更强；NarrativeQA 的部分省 token 结果不能代替完整成本。RAPTOR 摘要和 ReadAgent 额外调用不与静态最终 context 等费，研究也只测单篇长文等条件，不能归纳所有多步 RAG 无效。已在 Ch76 原 Packing 节记录“选集固定、次序单验”和最小反侧，写后复核通过。

### [MMR-V: What's Left Unsaid? A Benchmark for Multimodal Deep Reasoning in Videos](https://arxiv.org/html/2506.04141v1)

v1 §§2–3、Table 1 用跨帧目标与三种干扰项策略区分“能答”和“找到哪帧支持”；317 视频/1,257 任务来自精选内容，不是随机全视频流。§4.2 Table 3 本地抽帧协议下包括闭源与开源模型，其最好 o4-mini 52.5%；CoT 与 thinking 配对增益总体有限；§4.3 增加帧的收益放缓与抽样能否盖住证据共变。人为抽选的 GPT-4o 正错样本不可当未筛总体，基于论文对 CoT 的分析仅说明该评价下暴露的失效，不证明所有跨帧推理或更多有用算力失效。

### [Cascadia: A Cascade Serving System for Large Language Models](https://arxiv.org/html/2506.04203v1)

精确 v1 §3.1–3.3 内层 MILP 用各模型类型的最大模拟延迟择实例与并行，外层阈值改变流量和质量估计，并非以各段之和或逐请求 P95 直接优化；§4 质量由 GPT-4o 评分、用平均分约束。四台各 8×H100-80GB 及 NVLink/InfiniBand、MT-Bench 衍生流量、DeepSeek-7B/70B/671B AWQ INT4 与附录 Llama 是不同设置；§4.2 Figs7/8 的 95% attainment 使用归一化 SLO，单模型与 CascadeServe 倍率不能合并。Tables 1–2 给出阈值和实例/并行联动，§4.4 的 offline solver 时间不等升级与模型重装在真实线上无损。已在 Ch56 cascade 小节补此差额，写后复核通过。

### [Hopscotch: Discovering and Skipping Redundancies in Language Models](https://arxiv.org/html/2506.03303v1)

v1 §3 冻结原模型，在各 block 学 attention、MLP 和两个 residual 的缩放系数，和跳过哪些 attention block 一起选；Table 3 与无 rescale 的表征距离比较支持补偿，但距离小不证明答案不变。Llama-3.1-8B / Qwen2.5-7B、Tables 1–2/4 的严格匹配和宽松提取指标反向（例如 GPTQ 后跳四块 GSM8K strict 提升但 flexible 反退），不能把总平均读作无损；Table 5 是所测设置，跳层、搜索与校准不自动兑换为混合生产吞吐。MLA/SSM 不在该验证内。

### [Time Course MechInterp: Analyzing the Evolution of Components and Knowledge in Large Language Models](https://arxiv.org/html/2506.03434v1)

v1 §§2–4/Figs1、4–5 用 OLMo-7B 的多份预训快照、固定事实任务和 IFR 路径判定组件作用，配合组件作用类别与阈值邻域检查。同一任务能答时，末段答案专用 head 相邻 checkpoint 的身份重合仍低；FFN 类别较稳定而不是结论“所有 head 不可靠”。位置/名称关系的学习时间不同，数据频率和探针设计是替代解释；单模型、单轨迹与固定门限不能签跨训练一般规律。区分功能“在哪一时可读”和永恒神经位置，只作为该设定反例。

### [Accurate Sublayer Pruning for Large Language Models by Exploiting Latency and Tunability Information](https://arxiv.org/html/2506.03510v1)

v1 §3 把子层去除后的 latency 相对价值和对剩余层短程修复后的质量一起用于逐轮选择；等层数移除不是等时延或等修复机会。§4.4 Table 1 在 Llama-3 8B、目标 1.4× 的一组消融下，完整 69.82%，分别去掉 latency 或 tunability 下降，运行时间又可更低；§4.1/Table4 规模与 GPU 数不同，不合并成任意底座时延。剪枝搜索、校准/恢复和结构导出都付费；没有高并发/SLO 保证，不用一次离线 proxy 代实际延迟。

### [Unifying Uniform and Binary-coding Quantization for Accurate Compression of Large Language Models](https://arxiv.org/html/2506.03781v1)

v1 §3/Unification Theorem 和 Table 1 把 flex-round dequant 与 binary levels 合用来搜索可表示近似，最终把拟合的 scale 折叠进 BCQ，部署只留编码与合并后的系数，优化时的映射搜索不等同在线查找。Table 2 累计索引与单步索引不同，不能认为固定映射足够；Table 3–5 的 A100、C4/GSM8K 各 128 个 2048-token 校准序列、3/4-bit 权重量化显示减损幅度依模型/任务，GSM8K 仍低于全精度。没有验证所有引擎的解包、kernel 支持或端到端 P95，等价格式只说明相对 BCQ 不必保留额外参数。

### [Knockout LLM Assessment: Using Large Language Models for Evaluations through Iterative Pairwise Comparisons](https://arxiv.org/html/2506.03785v1)

以 v1 §§3–4 和 Tables 1–5 为准。每轮对同题两份答案比较并淘汰，后轮成绩的可用人数由此前评分决定；反转位置再平均需两份 judge 调用。SciEx/WMT、三档 Llama、V100 的 Table 1 整体相关提升，但 70B 的 WMT 切片相较个体判分下降；Table 2 的后轮子集由晋级选择且被判更多次，不能将所见差异唯一归给“有全球视角”。保留普通等预算判分对照，并报告评估人口和顺位；judge 相对分数不认证绝对真值。

### [Mitigating Hallucinations in Large Vision-Language Models via Entity-Centric Multimodal Preference Optimization](https://arxiv.org/html/2506.04039v1)

v1 §3/Fig2 在图像、指令、回答三侧构造局部实体负例，联合偏好并强化实体 token；不把回答改写当作跨模态对齐的全部。作者 LLaVA-v1.5-7B、POVID/RLAIF-V、8×A100、4 epochs；Tables 3–4 的拒绝样本和关闭分支说明三种信号在该环境互补，来源本身和训练数据也会改变效果。Table 2 MME 感知低于原底座，不能把 Object-HalBench/MMHal-Bench 的局部改善读成整体无损。合成/筛查、图像编辑及模型重新验收要计入；非真实世界安全保证。

### [Advancing Multimodal Reasoning: From Optimized Cold Start to Staged Reinforcement Learning](https://arxiv.org/html/2506.04207v1)

v1 §§3–5：Qwen2.5-VL-7B-Instruct 做高难文本冷启，视觉 RL 中二元 reward 同组无差时，对该组不产生普通 GRPO 奖励优势；PAD 在已有 rollout 中筛选非零信号并优先抽取，另设长度奖励，不能把无方差解释为所有参数梯度消失。Table 3 在六个视觉推理任务里 MRL→TRL 平均 49.6、仅 MRL 47.7、反序 45.5；这是训练顺序与数据/时长配方层面的比较，不是平衡 token budget 后的普遍因果。Table 4 的 Stage2 完整 PAD 与 filter-only、random-sampling 分开，有部分单项反向；视觉塔在最后文本 RL 冻结，不证明跨模态能力一定保持。Ch33 已承载过滤全对/全错与有效样本人口，本文文本及视觉时序的配方结论留报告。

### [LayerFlow: A Unified Model for Layer-aware Video Generation](https://arxiv.org/html/2506.04228v1)

v1 §3/Fig2 对前景 RGB、alpha、背景与合成 clip 分配层身份及提示，用共享时空 attention 建立对应，再从不同可用输入完成生成、补层或分解。§4 Tables 1–3 的 CogVideoX 2B、每层 16 帧/480×720 比较训练图像+视频与替代通道拼接；联合数据不是等训练量，Table 1 的逐帧一致性不全领先，Table 3 的前景一致性还出现异常低值且不自行修复。固定四路表示不证明动态任意层，生成/合成与下游编辑的费用和质量都要分别检查。

### [Seeing the Arrow of Time in Large Multimodal Models](https://arxiv.org/html/2506.03340v1)

v1 §3、Fig4 先用原/逆/洗牌帧的题目对照辨别方向敏感度，再加可关闭的 reverse reward；训练帧上限 16，三个 7B 底座。§4 Table 2、附表对照同训练数据 SFT、去 reverse、去动态权重，后者不保证任意视频；SFT 本身也改善结果。MCQ、筛题和所测采样条件限制外推，不代表真实时间动力学或全部视频理解。

### [Adaptive Task Vectors for Large Language Models](https://arxiv.org/html/2506.03426v1)

v1 §§3–4、Tables 1–6：用小 GPT-2 生成 query-conditioned 向量，再投射给冻结的 Llama3-8B/Mistral-7B；等 rank 的表达比较有定义域，不是部署成本/所有任务等价。固定 16-shot ICL/BM25/ELICIT 与注入层和小生成器消融，部分数学不及直接示例检索。额外前向、训练/向量投影和回归都要算成本，省 prompt tokens 不等端到端省费。

### [Debate, Reflect, and Distill: Multi-Agent Feedback with Tree-Structured Preference Optimization for Efficient Language Model Enhancement](https://arxiv.org/html/2506.03541v1)

v1 §3 以 teacher/student 多轮产物构造局部偏好树，比较的是从共同语境分出的候选而非都拿最终答案作监督。§4/Table 4 同 D&R 的 T-DPO、RPO 与 SFT 对照支持有限偏好编码差别；Table 2 自反思与教师反馈同时有作用，故与单/多 teacher 整体比较不能只归树。Mistral-7B 主试验、MMLU-Pro 部分领域/MATH，教师成本与标注转换不免费。

### [Resolving Task Objective Conflicts in Unified Multimodal Understanding and Generation via Task-Aware Mixture-of-Experts](https://arxiv.org/html/2506.03591v1)

v1 §§3–5/Tables 4–6：冻结视觉塔，任务路由先定理解/生成专家域，再由动态分配和共享 expert 读入，另做两阶段训练。逐组件对照支持共享路径/任务路由在该条件贡献；分组及第二阶段混合的数据同时在变，不能把整体领先全部归单一 expert。训练目的是保语义和局部细节，路由、训练额外容量及推理负载另验。

### [From Understanding to Generation: An Efficient Shortcut for Evaluating Language Models](https://arxiv.org/html/2506.03592v1)

v1 §§3–4、Tables 3–6 对 8 个最高 7B base model 与预训检查点的选择/似然/生成格式，按任务分别量 Pearson/Spearman 与 RTX 6000 上时间；只评分最终算数答案的 likelihood 相关下滑，随机和定向 distractor 的相对表现随模型规模改变。代码/数学可作便宜监控，生成/未测安全任务仍跑原协议，不能把加速或高相关当无偏绝对分。

### [Multimodal Tabular Reasoning with Privileged Structured Information](https://arxiv.org/html/2506.04088v1)

v1 §§3–5 先比较图像与结构化表作为输入，再用 DeepSeek-R1 从结构表给轨迹，Ovis2 消费图像加监督和筛选式 GRPO。表格任务 Table 1 与文本对照 Table 4 支持结构信息可用，不能证明训练之后模型恢复真实表结构或全部提升只由结构信号产生；SFT/RL 训练分别 4/8×A100，teacher 推理、表对齐和线上视觉读错需另验。

### [Go-Browse: Training Web Agents with Structured Exploration](https://arxiv.org/html/2506.03533v1)

v1 §§3–6、Tables 1–2：受测环境维护已观察页面、待探索前沿，并用可行性筛查收集成功轨迹；仅用其中可访问性树与成功轨迹训练 Qwen2.5-7B。WebArena/BrowserGym 812 任务比 NNetNav-7B 总体较好，但 GitLab 子域仍可输，领域覆盖和模型标签/可见状态也变了。采集、判断、失败轨迹及重置费用不应隐藏；可见页面和合成数据不获得外部权限。

### [AdaDecode: Accelerating LLM Decoding with Adaptive Layer Parallelism](https://arxiv.org/html/2506.03700v1)

v1 §2/Fig2 和 §4 Tables 2–3，早计算保中间状态但补齐深层 KV 并验证；轻量 LM head 需要训练而不是零开销。Llama-3.1-8B/CodeLlama13B/34B 的 XSum、HumanEval、GSM8K 实际实验温度 0，作者目标一致承诺需同一因果状态和验证算子，不由此保证任意随机 sampler、有限精度、批并发生产 P95 或所有模型。

### [Verbalized Confidence Triggers Self-Verification: Emergent Behavior Without Explicit Reasoning Supervision](https://arxiv.org/html/2506.03723v1)

v1 §§3–4、Tables 1–3，以 GSM8K 每题 10 份采样的 gold exact match 比例制标，训练 Llama3.2-3B、Qwen2.5-1.5B；MATH-500/ARC-Challenge 检验迁移，换置信标签和提示的消融约束主张。低置信 bin 的人为再思考另消耗采样，不能把更长推理当每次真实自检或置信在 OOD 仍准。

### [STAR: Learning Diverse Robot Skill Abstractions through Rotation-Augmented Vector Quantization](https://arxiv.org/html/2506.03863v1)

v1 §§3–4，残差技能量化用旋转辅助近似梯度，CST 再自回归选技能；Table 2 分开去 rotation、去 AR，不能把两者合称同一模块。LIBERO/MetaWorld 仿真与两真实任务、后者每项 10 次，表 3 抽屉开出到完整成功下降，码本表达和物理任务完成分验。采集示教、两个训练阶段及闭环回归计费，未授权更广真实安全。

### [More or Less Wrong: A Benchmark for Directional Bias in LLM Comparative Reasoning](https://arxiv.org/html/2506.03923v1)

v1 §§3–7 固定 300 个比较场景的数量关系，14 种题形、GPT/Claude/Qwen 六模型、temperature 0；测偏离方向而非只加新榜。自由 CoT 与结构化 CoT 修正不等同，特定人口中身份词也可影响方向；一套语法及已定义答案不能外推开放任务，提示和评分协议须保同。

### [CETBench: A Novel Dataset constructed via Transformations over Programs for Benchmarking LLMs for Code-Equivalence Checking](https://arxiv.org/html/2506.04019v1)

v1 §§3–4/Tables 2–4 以同类题解及受约束保/不保语义变换制配对，比较改写前后判定、重权与 CoT/LoRA 的有限修补。greedy 评测，同一生成算法也用于训练与测试但题目拆分；模板分布不能证未知程序泛化，模型判断不替代真实执行测试或形式证明。

### [Guided Speculative Inference for Efficient Test-Time Alignment of LLMs](https://arxiv.org/html/2506.04118v1)

v1 §3/Alg1 用 proposal 与大模型似然、过程奖励作加权，小模型建议不合阈值再用大模型；KL 论证是条件近似，不是任意有限 n 精确目标。§4/Tables 1–2 三模型各驻一张 H100、温度 0.7、MATH500/OlympiadBench/Minerva；OlympiadBench 有反侧，GSI 较 RSD 慢但可比大模型 S-BoN 便宜。多候选、reward、fallback 和每段步数均计费。

### [SLAC: Simulation-Pretrained Latent Action Space for Whole-Body Real-World RL](https://arxiv.org/html/2506.04147v1)

v1 §§3–4 / Fig2、Table 1：在低保真模拟中预训不绑定任务的 latent action decoder，再以真实 RGB-D 和本体状态训练 FLA-SAC 最终 task policy；latent 不同于真实控制信号的授权。与原动作空间/SAC 等比较是少量真实任务和每项 10 个测试，训练安全违规计数不是部署安全保证；预训练模拟、真实探索/重置、感知误差和物理防护另付费。

## 5. 缺口与下一步

没有待做的窗口内普通实质工作。下列保留项不计作已核验覆盖；满足所列条件时只重开对应材料或来源，不重跑全窗。

外部缺口为本窗终态保留项：不作为正面证据或 Books 依据，不支持无遗漏断言。仅按下列条件定点重开：

- [RDK 03206](https://arxiv.org/abs/2506.03206v1)、[权重合并 03189](https://arxiv.org/abs/2506.03189v1)、[FOLIAGE 03173](https://arxiv.org/abs/2506.03173v1) 与 [LayoutRL 03197](https://arxiv.org/abs/2506.03197v1) 的条件公告包络跨日；[原字段](../_sources/daily-20250606/RESEARCH_20261122.md#其余具名筛选日期缺口与停点) 不足以确认 06-05 首公开。只在取得含准确 ID 的当期公告或带可验证公开日期的同核心正文时重开该项；不列本窗候选、正面证据或 Books。
- [Seed 的 OpenReview](https://openreview.net/forum?id=6KeALGcu2j) 被拒，早稿线索未证，不以拒绝判定不存在。该具体论坛不再重试，不旁路；如以后获得带身份和可核公开日的同核心原稿，只重做日期归属，不重复现有精确 v1 读证。
- Anthropic、Meta/FAIR、DeepSeek、智谱、MiniMax 的现行精选入口与窄日期查询不足以复原完整历史日档；[入口、查询与停点](../_sources/daily-20250606/RESEARCH_20261122.md#机构补判与官方标题补检) 已记录。仅在取得当日官方归档、带身份/date 的同版报告或 release 时重开对应来源；不记零命中、无遗漏或该时期无机制变化。
- 腾讯混元全部入口已停止，不访问、不替代、不复试，不用相关新材料给覆盖、能力或 Books 签字。仅按以后明确的授权范围重开。

窗外交接：SeedEdit 3.0 的作者正文首公开属北京时间 06-06，交 06-07 Daily；MiMo-VL 的 06-04 GUI 案例更正归前一窗，非本窗新增。

## 6. 复核

复核者：`/root`（独立于撰稿者 `/root/june06`）
结论：通过

复算全部 30 个 arXiv v1 候选的北京时间公告归属，并以作者锁定版核对 Qwen 家族首发、后续 arXiv 副本及固定 top-100 的评估边界。逐项核对候选准入、标准与深入审阅边界、版本事实和 Books 处置；定点复核范围外、窗外与日期无法落定的线索，不把登记时点当成公开日。Ch23 的软定位与点选掩码、Ch76 固定入选片段后的次序对照、Ch56 阈值与容量联动分别核对原件、实际章稿与上下文；模拟代理不写成真实端到端 SLO。§5 的历史目录缺失和访问限制仍保留，不把机械校验通过当作来源无遗漏的证明。
