# Daily Research — 2026-07-14

**规范：** V3
**窗口：** 2026-07-13T09:00:00+08:00 ～ 2026-07-14T09:00:00+08:00
**窗口说明：** 用户明确要求保留既有候选日期、评分与URL及旧小时窗，仅补遗漏；旧14项与旧§4连续证据保留，不搬移归属。
**补充窗口：** 2026-07-13 ～ 2026-07-13
**冻结候选日期：** [原报告](../_sources/daily-20260714/baseline-before-supplement-20261113.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-13T19:46:00+08:00

## 1. 结论

本次仅补2026-07-13北京时间自然日：新增37个唯一家族（Anthropic 1、arXiv 36），37项相称必要审阅及同一非作者R17 DAY通过，旧14行原样保留，当前共51家族。完成表示本次可执行研究与书稿工作已到安全终态，不表示下述外部日片/日期保留得到正面覆盖；最终保存读回记录见§6所链reader。三主题查询185身份及官方月列表补18题摘是发现线索，不是203项贡献或逐篇证据队列；13个同事件旧身份仅定点去重。筛选与改判见[本日canonical](../_sources/daily-20260714/SUPPLEMENT_20261113.md)。

新增中3项已进入Books并actualPOST：Ch5区分信息floor约束总方差而非identity；Ch16修正端点正则/方差floor的联合条件；Ch22加入低阶cumulant block mass估计与rank/误选成本。其余为有限协议、recipe、负结果或纠错，不把借用机制、局部收益或未经证明的理论写成长期定律。09306 v1中心比较因现行实质修订仍争议，隔离暂缓；8项日期/更早正文信号与3个机构历史日片限制不参与正面覆盖/Books。

以下是原小时窗历史结论，不作为本次验收：本窗旧报告从 965 个 arXiv 去重身份保留 103 项；重新按长期大模型/Infra 贡献逐项题摘复筛并经独立 false-negative 回看后，候选收紧为 14 项。被移出的 89 项主要是 Agent/VLA 产品变体、垂直应用、AI for Science、仅局部 benchmark 或把系统名词当作贡献的工作；它们改为分母前关闭。入选 exact v1 均可访问且未见 withdrawn。

14 项共同揭示一条系统演进：优化器或 learned policy 只能提出计划，SLO guard、parser、monitor 和 security boundary 必须拥有最终 commit；内存受限 MoE、KV eviction、speculative tree、diffusion tensor lifetime、可迁移世界状态与 selective SSM 则把物理 residency、逻辑状态和可验证输出放进同一 execution contract。MemDecay 与 AAFLOW+ 沿用既有正文，其余 12 项已经写入对应 owner，并完成非作者逐项语义复核。

## 2. 来源覆盖

本表是本次Jul13自然日的实际执行范围，替代旧“不适用”解释；不改变原小时窗/候选。所有`SUP_RAW_*_20261113.json`保留URL、执行时间与原响应hash，显式投影不冒充全文；详见[本日canonical](../_sources/daily-20260714/SUPPLEMENT_20261113.md)。未恢复的历史日片隔离，不授全渠道无遗漏。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方news RSS实际1385条，Jul10→Jul14邻界；无Jul13研究条目，九月文章叙述Jul13事故不改公开日期 | 已检查 | 无；只授该公开目录切片 |
| SRC-ANTHROPIC | Research首页及真实/listing/research/default/2 JSON，P2跨Sep9→May27，hasNextPage可读；Jul13 values全文+附录 | 已检查 | 1家族入选；后页更老不扩窗 |
| SRC-GOOGLE-AI | Research Blog page4 Jul15→Jul9→Jun10；DeepMind真实/blog/page/2/跨Sep→Jun，July八条中七篇非Science正文datePublished分别Jul30/30/29/21/21/16/14，另一篇Science排除 | 受阻 | Blog切片无Jul13；pubs year目录缺历史日级first-public元数据，不授论文全覆盖，见§5 |
| SRC-META-AI | Research为动态壳；Blog首页及公开?page=2，Jul27/21→Jul9/7→Jun29，P2普通posts更老 | 受阻 | Blog未见Jul13，不等Research论文目录已恢复，见§5 |
| SRC-QWEN | 当前公开retrieval API type=qwen_ai/language=en-US，40篇metadata+正文datePublished投影；临窗Image3.0正文Jul16，extra Jul21分开 | 已检查 | 无Jul13；不以extra.date/旧page_config或内部git_url授首公开 |
| SRC-DEEPSEEK | 首页+官方updates，实际Jul31→Apr24邻界 | 已检查 | 无Jul13 |
| SRC-MOONSHOT | www.kimi.com/blog/真实Research分组，Jul16 K3/PerceptionBench→Apr20 K2.6 | 已检查 | 无Jul13；非Platform产品blog替代 |
| SRC-TENCENT-HUNYUAN | 用户已知CUA Stop会话平台限制，本轮不重试、不换browser/API绕行 | 受阻 | 已隔离，不据此认定混元URL违规或无命中；见§5 |
| SRC-ZAI | 首查官方Research SSR blogsItems，Aug14→Jun16跨窗；hasMore=true但后页更老 | 已检查 | 当前公开目录无Jul13；不遍历历年 |
| SRC-BYTEDANCE-SEED | Research Blog Jul20→Jul7；public_papers第1/13页Jul23→Jul6，均跨窗 | 已检查 | 无Jul13，不扩后页 |
| SRC-BAIDU-ERNIE | 原blog重定向不足覆盖；真实/research列表Nov5→May9跨窗 | 已检查 | 当前目录无Jul13 |
| SRC-XIAOMI-MIMO | 首页论文Jun29→Mar13；实际index/home chunks恢复15博客链接，临窗原文日期Sep27/Sep22→Jun10/8→May30→Apr，剩余更老；V2.6 iframe实际article已核 | 已检查 | 本页研究目录无Jul13；无日期主页本身不作零证明 |
| SRC-MINIMAX | 中英research目录Jul31→Jun9，当前Agent techblog最早列Sep19 | 已检查 | 当前目录无Jul13，不推“当时来源不存在” |
| SRC-ARXIV | registered Jul12 16Z～Jul13 15:59:59Z，client-id=arxiv.content；foundation/transformer/MoE、GPU/kernel/serving/training/KV、multimodal/world/VLA/agent/diffusion三主题查询54/98/88（各1页）union185，仅NAV；真实cs.LG/2026-07月列表按本窗ID邻界浏览相关标题，再定点18完整AB线索（含窗外）；同事件13旧ID去重 | 受阻 | 36新确定arXiv家族；8具名日期/早稿保留，旧2607 shorthand InvalidYear不算0；月列表无日标题，不授全类/全球first，见§5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MawForge](https://arxiv.org/html/2607.09686v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 按需 materialize 本地 MoE expert，在容量与载入抖动之间建立 residency contract；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-SCHEDULING，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Remembering Distinct Items, Not Tokens](https://arxiv.org/html/2607.09889v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 在 recurrent state 与 Attention 间增加按 distinct item 分配的稀疏 cache；2 + 2 + 2 = 6 | 深入完成 | 整合：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Trusted Floors Under Untrusted Learners](https://arxiv.org/html/2607.09992v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 用 verified guard 为 learned serving policy 提供最小 SLO floor；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-SCHEDULING，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [FlashTrie](https://arxiv.org/html/2607.10044v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 把 trie-constrained beam search 的 parser state 和候选扩展搬到 GPU；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-DECODE，[Ch44](../../../../books/part-05-inference-system/44-decode.md) |
| [Stateful Worlds, Stateless Elasticity](https://arxiv.org/html/2607.10389v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 将不可在交互时限内重建的 world-model state 变成带 exactness、deadline、bandwidth 与 atomic commit 的可迁移对象；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-DYNAMO，[Ch52](../../../../books/part-05-inference-system/52-dynamo.md) |
| [MemDecay](https://arxiv.org/html/2607.10582v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 按 Agent 语义 region 的生命周期执行 KV eviction；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Progressive Tree Drafting](https://arxiv.org/html/2607.10661v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 用渐进树展开平衡 speculative coverage 与 verification waste；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [WSqD](https://arxiv.org/html/2607.10959v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 用 horizon-free schedule 减少训练终点先验对 LR 的耦合；3 + 2 + 3 = 8 | 深入完成 | 整合：TRAIN-PRETRAINING，[Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [AAFLOW+](https://arxiv.org/html/2607.10987v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 将 workflow data edge 与 KV-state edge 分离，并显式定义兼容、fork、transfer、resume 与 eviction；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-DYNAMO，[Ch52](../../../../books/part-05-inference-system/52-dynamo.md) |
| [Rethinking MCP Security](https://arxiv.org/html/2607.11086v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 以运行中 MCP server corpus 检查 scanner coverage 与误报，而非只审 spec；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-MCP，[Ch83](../../../../books/part-07-agent/83-mcp.md) |
| [Xema](https://arxiv.org/html/2607.11136v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 由 template-static tensor lifetime 联合规划 diffusion serving 的 memory mitigation、layout、parallelism、concurrency 与 SLO；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Calibrated e-CUSUM Decoding](https://arxiv.org/html/2607.11317v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 指出 token log-prob 不是量化 reasoning degeneration 的可靠 monitor observable；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-DECODE，[Ch44](../../../../books/part-05-inference-system/44-decode.md) |
| [HCRMap](https://arxiv.org/html/2607.11586v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 用访问压力与 3.5D 拓扑共同决定 hot expert residency；3 + 3 + 3 = 9 | 深入完成 | 整合：MODEL-MOE，[Ch21](../../../../books/part-02-model/21-moe.md) |
| [An Exact Instrument for State Usage in Selective State-Space Models](https://arxiv.org/html/2607.11796v1) | 2026-07-14T08:00:00+08:00 ～ 2026-07-14T09:00:00+08:00 | 用 exact per-mode output decomposition 区分静态 state pruning 与输入驱动的 mode migration；3 + 2 + 3 = 8 | 深入完成 | 整合：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Claude’s values across models and languages](https://www.anthropic.com/research/claude-values-models-languages) | 2026-07-13 | 流量差异混淆价值比较 → 控制任务/话题/用户表达后追踪条件化共现 → 重考虑模型行为漂移监测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：观察性测量，不立规范或因果定律 |
| [Prompt Driven Exploration: Language as an Exploration Space for VLA Reinforcement Learning](https://arxiv.org/html/2607.08837v1) | 2026-07-13 | 动作噪声难产生一致探索 → 用轨迹诊断改写整episode语言prompt并混合原prompt → 重考虑VLA零奖励启动渠道；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测探索recipe，不授全任务收益 |
| [Correlation-Aware Contextual Bandits with Surrogate Rewards for LLM Routing](https://arxiv.org/html/2607.09015v1) | 2026-07-13 | 未选模型反馈不可见 → 将true-only与true+surrogate-aware两套策略解耦再混合 → 重考虑有偏代理反馈的在线routing；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限pool与oracle校准条件 |
| [Learning More from Less: Reinforcement Learning from Hindsight](https://arxiv.org/html/2607.09042v1) | 2026-07-13 | 失败组奖励全零 → 对有意义failed anchor重写共同hindsight指令并同组重评分 → 重考虑GRPO有效信号来源；2 + 1 + 2 = 5 | 标准完成 | 仅报告：语义重标条件下的训练分支 |
| [Agora: Enhancing LLM Agent Reasoning Via Auction-Based Task Allocation](https://arxiv.org/html/2607.09600v1) | 2026-07-13 | 单一router难分配异构子任务 → 以group校准置信度和成本bid分配unit → 重考虑反馈可得时的Agent分工；1 + 2 + 2 = 5 | 标准完成 | 仅报告：校准依赖与粒度混杂 |
| [Creativity, honesty and designed forgetting emerge in small hyperbolic language models](https://arxiv.org/html/2607.09306v1) | 2026-07-13 | 小模型行为审计被解释为几何能力 → v1几何/行为比较与当前实质修订冲突 → 重新审视采用边界；2 + 2 + 2 = 6 | 争议 | 暂缓：v1中心命题不作正面采用，重开见§5 |
| [Scalable Visual Pretraining for Language Intelligence](https://arxiv.org/html/2607.09657v1) | 2026-07-13 | PDF文本丢失版面 → 将页面图像纳入预训练并以同起点/底层PDF/SFT比较 → 重考虑语言表征训练载体；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限representation对照，非替代text定律 |
| [Neural Collapse Is Forbidden: Information Floors in Language Models](https://arxiv.org/html/2607.09487v1) | 2026-07-13 | 类内方差小易被当成表示已坍缩 → 有界binary读出保留信息要求非零总方差 → 改正信息与几何的解释；3 + 1 + 3 = 7 | 深入完成 | 整合：WORLDVIEW-REPRESENTATION，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [STEEL: Sparsity-Aware Fused Attention for Energy-Efficient Long-Sequence Inference on AMD's XDNA NPU](https://arxiv.org/html/2607.09385v1) | 2026-07-13 | NPU Attention受DMA端口与causal负载失衡 → fused流水/broadcast与稀疏感知placement → 重考虑布局而非只算FLOPs；2 + 2 + 2 = 6 | 标准完成 | 仅报告：XDNA kernel局部硬件事实 |
| [Mach-Mind-4-Flash Technical Report](https://arxiv.org/html/2607.09375v1) | 2026-07-13 | 专家模型融合易被称无损 → specialist/fused对照显示能力保留与干扰并存 → 重考虑融合验收分母；1 + 2 + 2 = 5 | 标准完成 | 仅报告：单一模型线的有限融合测量 |
| [Complexity-Guided Component-wise Initialization for Language Model Pretraining](https://arxiv.org/html/2607.09204v1) | 2026-07-13 | 预训练谱统计被猜作好初始化 → realistic-scale对照未普胜基线 → 关闭将描述统计当收益机制；1 + 1 + 2 = 4 | 已关闭 | 仅报告：具体负结果，未采用初始化 |
| [When is Routing Meaningful? Diversity and Robustness in Language Model Societies](https://arxiv.org/html/2607.09197v1) | 2026-07-13 | 模型数多不等于routing有用 → 将binary成功向量diversity与指派稳定性分开测 → 重考虑pool选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限pool诊断，不替代任务质量 |
| [Training, Reading, and Editing Legible Transformers](https://arxiv.org/html/2607.08946v1) | 2026-07-13 | Boolean端点正则易退化常数 → 联合方差floor才排除常数捷径 → 修正可读状态的训练条件；2 + 1 + 2 = 5 | 深入完成 | 整合：MODEL-FFN，[Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md) |
| [Mixture of Probes: Learning from Privileged Modalities in Multimodal LLMs Through Probing](https://arxiv.org/html/2607.08839v1) | 2026-07-13 | 训练有privileged模态但部署只有一个 → 共享encoder的specific/general probes交错更新 → 重考虑训练期知识转移；2 + 1 + 2 = 5 | 深入完成 | 仅报告：两域有限recipe，原文表述冲突已限定 |
| [IB-Flow: Information Bottleneck-Guided CFG Distillation for Few-Step Text-to-Image Generation](https://arxiv.org/html/2607.09133v1) | 2026-07-13 | few-step CFG蒸馏固定跨步难适配 → 动态teacher时间与SNR guidance消融 → 重考虑有限经验调度而非理论最优；2 + 1 + 2 = 5 | 深入完成 | 仅报告：理论桥未成立，不采用KL安全/最优主张 |
| [Seeing is Free, Speaking is Not: Uncovering the True Energy Bottleneck in Edge VLM Inference](https://arxiv.org/html/2607.09520v1) | 2026-07-13 | 端侧视觉token常被当能耗主体 → 固定协议分阶段计量 → 重考虑输出长度与视觉裁剪优先级；2 + 2 + 2 = 6 | 深入完成 | 仅报告：测量协议事实，不采错误上界 |
| [Attention to Detail: Evaluating Energy, Performance, and Accuracy Trade-offs Across vLLM Configurations](https://arxiv.org/html/2607.09172v1) | 2026-07-13 | 推理开关常分别测量 → backend/prefix/chunk组合全因子审计 → 重考虑质量/能耗与速度共同验收；1 + 2 + 2 = 5 | 标准完成 | 仅报告：版本与离线协议事实 |
| [COBS: Cumulant Order Block Sparse Attention](https://arxiv.org/html/2607.09052v1) | 2026-07-13 | block均值难识别异质key → 缓存低阶cumulants估计query相关mass → 重考虑元数据精度/带宽/误选折中；2 + 2 + 3 = 7 | 深入完成 | 整合：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [MOSAIC: Adaptive Inter-layer Composition for Efficient Heterogeneous Vision-Language Models](https://arxiv.org/html/2607.09029v1) | 2026-07-13 | 逐块拟合不保组合student兼容 → local架构搜索后另付global恢复 → 重考虑搜索目标与净成本；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有限异构恢复分支，不授评分公式完备 |
| [Sensitivity-Aware Thresholding and Token Routing for Activation Sparsification in Large Language Models](https://arxiv.org/html/2607.08991v1) | 2026-07-13 | 统一activation阈值损伤不同层 → 层误差预算与token-ID风险表调度 → 关闭具体小幅recipe；1 + 1 + 2 = 4 | 已关闭 | 仅报告：未采用通用加速结论 |
| [CLAP: Direct VLM-to-VLA Adaptation via Language-Action Grounding](https://arxiv.org/html/2607.08974v1) | 2026-07-13 | 直接数值动作缺少VLM语言接口 → 训练模板语言前缀再输出动作 → 重考虑无新head的动作grounding；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单族VLA适配事实 |
| [Multimodal Reward Hacking in Reinforcement Learning](https://arxiv.org/html/2607.09492v1) | 2026-07-13 | proxy提升常被当真实能力收益 → paired oracle显示multimodal RL分离 → 重考虑奖励与hacking归因；2 + 2 + 2 = 6 | 深入完成 | 仅报告：保paired退化，拒绝错误新失败率因果 |
| [Video Generation Models are General-Purpose Vision Learners](https://arxiv.org/html/2607.09024v1) | 2026-07-13 | 生成video骨干是否可承担感知 → clean latent/t0/negvelocity单次读出多任务 → 重考虑生成预训的可迁移接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限感知迁移，不写成world dynamics |
| [FlowDAgger: Human-in-the-Loop Adaptation of Generative Robot Policies in Latent Space](https://arxiv.org/html/2607.08877v1) | 2026-07-13 | 人类修正生成策略需改大模型 → 反演动作到noise仅训noise policy → 重考虑冻结base适配渠道；2 + 1 + 2 = 5 | 标准完成 | 仅报告：base支持内与有限干预条件 |
| [The Count Is There, but Misaligned: Understanding and Correcting Counting Failures in VLMs](https://arxiv.org/html/2607.09544v1) | 2026-07-13 | 答错不能区分信息缺失与读出失配 → 多probe加GT steering与detector门控 → 重考虑内部可读性和自纠正分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：计数局部验证，不采用模型知道定律 |
| [Subtoken Vision Transformer for Fine-grained Recognition](https://arxiv.org/html/2607.09086v1) | 2026-07-13 | 固定patch粒度与额外attention前传冲突 → 保原token加局部subtokens并蒸馏router → 重考虑表示容量的空间分配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型视觉骨干recipe，未改通用编码路径 |
| [How are linear representations learned? Exact solutions to the dynamics of abstraction](https://arxiv.org/html/2607.08843v1) | 2026-07-13 | 线性概念方向通常只看训练终点 → 可解动力学区分终点/overshoot/非线性衰减 → 重考虑probe提取层位；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限理论与有限probe干预，不改通用表示定律 |
| [SafeExplorer: An Unbiased Mixed-Policy Gradient for Reinforcement Learning with Recovery Interventions](https://arxiv.org/html/2607.08925v1) | 2026-07-13 | recovery接管使普通on-policy更新错配 → 固定controller区域mask得mixed-return梯度 → 重考虑恢复段的学习责任；2 + 2 + 2 = 6 | 深入完成 | 仅报告：混合目标理论/模拟，不授零风险与主策略无偏 |
| [Present but rescaled: Chat-to-agent transfer of additive activation steering](https://arxiv.org/html/2607.09156v1) | 2026-07-13 | chat steering系数被直接搬进Agent → v1比较显示scaffold/模型依赖但后续errata推翻部分归因 → 重审transfer指标；2 + 2 + 2 = 6 | 深入完成 | 仅报告：更正v1结论，不采用被撤回的机制归因 |
| [Understanding Schedule-Free Methods in Nonconvex Optimization: Rate Guarantees and Escaping Saddles](https://arxiv.org/html/2607.09167v1) | 2026-07-13 | schedule-free实践输出与理论序列混同 → 非凸界区分gradient-location y和averaged x → 重考虑收敛承诺；2 + 1 + 2 = 5 | 标准完成 | 仅报告：形式条件下分析，非LLM训练推荐 |
| [Interference and Retention in Continual Learning](https://arxiv.org/html/2607.09202v1) | 2026-07-13 | 遗忘被统称可加正则修复 → quadratic interference与sharing/protection分离 → 重考虑容量/冲突代价；2 + 2 + 2 = 6 | 深入完成 | 仅报告：fixed-head理论与有限门控，不授所有PEFT exact |
| [Forget Narrowly, Retain Broadly: Unlearning as an Asymmetric Generalization Problem](https://arxiv.org/html/2607.09236v1) | 2026-07-13 | 只测原问法/狭窄retain低估副伤 → fact边界下间接查询与semantic tiers → 重考虑unlearning验收范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限事实与refusal训练，不作为删除/隐私保证 |
| [LionVote: Per-Layer Learning Rate Adaptation for Lion](https://arxiv.org/html/2607.09266v1) | 2026-07-13 | Lion全局尺度可能掩盖层异质性 → 每tensor compound level与双诊断/validation vote → 重考虑局部LR与WD；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型视觉训练测量，不推荐通用替换 |
| [Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning](https://arxiv.org/html/2607.09287v1) | 2026-07-13 | pruning saliency只被用来删权重 → 固定稀疏支持与LoRA同预算拆分 → 重考虑可调参数分配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限PEFT支持选择，不授普遍速度/最优性 |
| [Fully Trainable Deep Differentiable Logic Gate Networks and Lookup Table Networks](https://arxiv.org/html/2607.09399v1) | 2026-07-13 | logic/LUT网络固定连接限制表达 → 每pin连接分布与gate并学再离散化 → 重考虑计算结构训练分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离散网络小规模可行性，非LLM/FPGA性能证明 |
| [Similarity search generalisation in contrastive learning with InfoNCE loss](https://arxiv.org/html/2607.09405v1) | 2026-07-13 | InfoNCE常只用无限负样本互信息解释 → 有限k搜索cross-entropy与保留均值的连续性界 → 重考虑负样本/温度解释；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件理论，不改实际检索性能承诺 |
| [All you need is SAMPAT](https://arxiv.org/html/2607.09235v1) | 2026-07-13 | 固定函数族手选 → log/exp/linear组合训练广义乘积幂族 → 重考虑可读参数化网络分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限构造/示例，不采用全域解释性与逆保证 |

## 4. 证据与知识整合

### [MawForge](https://arxiv.org/html/2607.09686v1)
**拟采用命题。** 内存受限设备不必让全部 MoE expert 常驻；runtime 可保留公共 tensor，只按路由预测把 expert materialize 到有容量水位的 cache。**定位：** Method §4/§4.1；Evaluation §5～§6；Limitations §11、§7。作者测试支持其设备与 trace 下的可运行性，不证明任意本地硬件、路由漂移或并发下仍平稳。代价是载入 latency、预测 miss、cache thrash 与统一内存压力；miss 或水位越界时回退预热/静态 placement 或较小模型。Ch56 的增量是把 prediction error、watermark 与 eviction fallback 写进 residency controller。

### [Remembering Distinct Items, Not Tokens](https://arxiv.org/html/2607.09889v1)
**拟采用命题。** 固定 recurrent state 与逐 token KV 之间可增加按“新颖 item”分配 slot 的稀疏 cache，使容量随 distinct identity 而非序列长度增长。**定位：** Method §2、§3.1；Evaluation §3；Limitations §4。受控 associative recall 与四类序列支持该中间分支，不证明真实大模型语料、跨请求身份或开放域长期记忆。代价是 novelty threshold、identity collision 与 slot 增长；识别不稳时回退固定 recurrent state、静态 eviction 或完整 attention。Ch22 应保留为 alternative branch。

### [Trusted Floors Under Untrusted Learners](https://arxiv.org/html/2607.09992v1)
**拟采用命题。** learned serving policy 只能 propose，verified guard 必须在已声明 operating envelope 内决定 admissible action，并在越界时把控制权交给基线 scheduler。**定位：** Method §2～§3；Evaluation/operating-envelope anchors in §2；Limitations §5～§6。论文支持静态 screen 能维持被形式化的 floor，不证明未建模状态、统计尾部或 guard 外的 SLO。代价是保守拒绝、效用损失与规则维护；状态不在证明域时 fail closed 到已验证 scheduler。Ch56 应明确 commit owner 与 fallback。

### [FlashTrie](https://arxiv.org/html/2607.10044v1)
**拟采用命题。** constrained decoding 的 parser/trie state 是 runtime state；把 traversal、candidate expansion 与 beam compaction 搬到 GPU 可减少 CPU 往返，但 acceptance correctness 仍由约束状态拥有。**定位：** Method Appendix B；Evaluation Appendix J～K（NQ/GENRE 与大 trie）；Limitations §5/Discussion。结果不证明任意 grammar、动态约束或不同 GPU。代价是 device-resident parser state、显存和不规则 traversal；不支持的 grammar 或状态溢出时回退 CPU trie/reference decoder。Ch44 应补齐该边界。

### [Stateful Worlds, Stateless Elasticity](https://arxiv.org/html/2607.10389v1)
WorldMove 把 session-owned world state 作为不可分、带 fingerprint 的迁移对象：只有 transfer、verification 与 commit 都落在 readout horizon 内，且 fabric bandwidth 覆盖完整 state 与 dirty rate 时才允许迁移。**定位：** Method Appendix G、§5；Evaluation §6、§3；Limitations §8。作者分别验证 serving loop 与 mover，48 次两家 provider 内迁移 bit-identical；未构建二者同 fabric 的完整组合，跨 GPU architecture 也不保证 bit-exact。代价是带宽、停顿、校验与 dirty-state 追赶；准入失败即拒绝迁移并回退 prewarm/static placement，可重算状态仍优先 replay。Ch52 应承载 verification plane 与 fail-closed commit。

### [MemDecay](https://arxiv.org/html/2607.10582v1)
**拟采用命题。** Agent turn/region 的语义生命周期可作为 KV retention hint，但不能取得 logical context truth 的所有权。**定位：** Method §3；Evaluation §4；Limitations §5。作者 agent trace 支持受测任务中的容量收益，不证明跨 runtime、错误 region label 或对抗性重激活下的可靠性。代价是标签 metadata、误分类与关键历史被逐出；不确定或 miss 时回退完整/高优先 KV、通用 recency 或从源上下文重算。Ch45 已完整承载。

### [Progressive Tree Drafting](https://arxiv.org/html/2607.10661v1)
**拟采用命题。** speculative tree 应按观察到的 acceptance 分布逐层扩张，而不是一次生成固定树；target verification 仍拥有 commit authority。**定位：** Method §3、Appendix D；Evaluation Appendix C、G；Limitations §5。作者 overhead/quality 对照支持受测分布的 breakeven，不证明跨模型、负载或 batch 仍优。代价是树构建、分支浪费与 verifier pressure；预测收益不足时回退线性 draft、固定深度或自回归。Ch48 应补入 expansion/verification budget。

### [WSqD](https://arxiv.org/html/2607.10959v1)
**拟采用命题。** 训练终点未知时，LR schedule 不应依赖精确 horizon；shifted inverse-square-root 的稳定段与显式 cooldown 可把继续训练和停机决策解耦。**定位：** Method §1.1 与 Appendix C.3；Evaluation Appendix A、C；Limitations §5。理论与较小 LLaMA 实验支持该受限分支，不证明大规模最优性或普适超参。代价是 schedule sensitivity、cooldown 时机和继续训练状态；已知 horizon 时仍可用 cosine/WSD，异常时由 checkpoint 回退。Ch28 应加入该共存路线。

### [AAFLOW+](https://arxiv.org/html/2607.10987v1)
exact v1 以 `model/config + KV blocks + position + lineage + placement/owner` 定义 KV-state object，并将普通 data dependency 与 state edge 分开。**定位：** Method Appendix A/A.1；Evaluation Appendix F/F.1；Limitations §8～§9。fork、transfer、resume、restricted merge 与 eviction 只有 compatibility predicate 成立才提交，否则回退文本 replay/recompute；prototype 不证明任意 backend 的 zero-copy 或 safe merge。代价是 metadata、兼容检查与网络转移。Ch52 已有实体正文承载这些 policy，故只作为 exact-v1 证据。

### [Rethinking MCP Security](https://arxiv.org/html/2607.11086v1)
**拟采用命题。** MCP 安全不能只审 spec 或静态 scanner 输出；server artifact/version、capability surface、runtime behavior 与 scanner identity 必须进入同一 corpus contract。**定位：** Method §4、§2.1；Evaluation §5.2、Appendix B；Limitations §6/§6.2。实际 server 快照揭示 scanner coverage/false-positive 差异，不证明未来生态或 runtime exploitability。代价是动态执行成本与攻击面；无法沙箱运行时回退静态扫描、版本 pin 与人工复核。Ch83 应补齐证据层级。

### [Xema](https://arxiv.org/html/2607.11136v1)
Xema 先按模型、分辨率、帧数与 denoising steps 离线推导 tensor lifetime trace，只在显存压力区间启用 activation offload、chunking/fusion，并用 static layout 复用不重叠地址；planner 再联合选 memory control、parallelism 与 concurrency。**定位：** Method §4、§8；Evaluation §7.2、§9；Limitations §11。收益绑定 template-static diffusion 与作者 image/video stack，不证明动态 graph 或其他 GPU 最优。代价是离线 tracing、plan identity 与 shape drift；不匹配时回退通用 allocator 与保守配置。Ch49 应写成 `trace → pressure interval → bounded mitigation → layout → runtime check`。

### [Calibrated e-CUSUM Decoding](https://arxiv.org/html/2607.11317v1)
**拟采用命题。** 量化后 token log-prob 可能与 reasoning degeneration 脱钩，monitor 必须使用经校准的 drift observable，并把 alarm 与恢复动作分权。**定位：** Method §3；Evaluation §5～§6；Limitations §6.2、§7。数学分析否定旧中心化统计的可用性，pilot 只支持 e-CUSUM 作为候选 sensor，不证明质量恢复，且限单模型/数据/seed。代价是误报、延迟与重算；报警后回退高精度/完整 decode，由独立 owner 决定。Ch44 应明确此界线。

### [HCRMap](https://arxiv.org/html/2607.11586v1)
**拟采用命题。** MoE expert residency 必须同时考虑访问压力和 chiplet/interposer topology，而不只按 router 热度排序。**定位：** Method §6、§4；Evaluation §7/§7.1；Limitations §8。作者比较支持其 3.5D topology 下的映射收益，不证明其他 accelerator、模型或迁移成本。代价是副本容量、拓扑绑定与动态迁移；profile 漂移时回退静态 mapping 或通用 runtime scheduler。Ch21 负责原则，Ch56 负责实际 placement/迁移。

### [An Exact Instrument for State Usage in Selective State-Space Models](https://arxiv.org/html/2607.11796v1)
论文利用 diagonal selective SSM 构造 exact per-mode output decomposition 和任意 subset 的离线 pruning error，并用 frozen-signal counterfactual 定位 input-dependent write map。**定位：** Method §3；Evaluation §4；Limitations §5。两遍 oracle 读取完整首遍能量，只证明 headroom，不是 deployed saving；Mamba-2 仅 pre-norm 分解成立，低成本 estimator 只恢复少量收益。代价是首遍观测、mask identity 与额外执行；无法可靠预测时回退完整 state 或静态保守 mask。Ch22 应把静态 pruning 与 input-conditioned selection 分成两支。

### Jul13自然日补充（原§4以上连续原块原样保留）

本批arXiv均采用精确v1题摘/必要原文；后续当前版本仅处理明确纠错/修订信号。日期采用唯一v1 Submitted、官方EDT公告/最终ID发号规则、同DOI的arxiv.content/findable/registered联合界：36篇v1均落Jul09 18:00:24Z～Jul10 17:57:03Z，最早可能公告Jul13 00Z；各registered落Jul13 01:28:54Z～01:44:28Z（逐条字段见原件），整个可能区间均属Jul13 BJT。registered不是被改名的实际发布时间，created不单独授日；具名正控08837及邻日09686已检验该方法，5个早提交无法定日者未偷截窗口。原件身份复用只取同ID原文，未沿用07-13研究结论。

本批主要原件为[当前包装](../_sources/daily-20260714/)；部分same-version HTML仅复用[原始exact-v1文件](../_sources/daily-20260713/exact-v1-html/)，不加载其他日研究。下列数字均为作者报告、未复现；未披露项写明，不把未核代码当实现证明。

### [Claude’s values across models and languages](https://www.anthropic.com/research/claude-values-models-languages)

官方Jul13正文与真实P2目录一致；已读Methods及19页方法附录pp3–10。2026年5月两周Free/Pro/Max会话按3模型×20语种分层，主观任务占53.2%，309815样本不能当自然流量代表。3307标签经聚类/人工整理为339，Sonnet4.6 presence阈值≥3，剔18个>80%通用标签；presence非强度。Hellinger变换、控制task/topic/user-expressed values（解释31.7%变化）后，PCA4+varimax仅解释15%。800固定会话×8语言与11/339标签偏差校正、50bootstrap支持有限测量稳定性，不保证四轴都是实质二极或跨条件不变。部分cells不足额、LLM标签/emoji与控制潜在post-treatment偏差保留；不证明训练因果、普遍伦理轴或用户受益。仅报告为当前测量协议和有限观察，不强造Books。

### [Prompt Driven Exploration: Language as an Exploration Space for VLA Reinforcement Learning](https://arxiv.org/html/2607.08837v1)

exact v1 §4–5：VLM产生implicit prompt sampler，不是显式Bayesian posterior；Pi05/GR00T等同起点、rollout预算下与PPO/RND/Robometer比较，LIBERO-PRO未覆盖语言扰动。prompt单独不足，仍需RL；额外VLM诊断/搜索GPU与token成本未等同端到端预算，混合logprob是作者recipe而非无条件off-policy保证。 **处置：** 仅报告：受测探索recipe，不授全任务收益。

### [Correlation-Aware Contextual Bandits with Surrogate Rewards for LLM Routing](https://arxiv.org/html/2607.09015v1)

v1 §3–6：CABS-D混合true-only bandit和coupled策略，非纯真/纯代理二分；RO/AO离线学习，未执行arm分数仍是推断。RouterBench/SPROUT/OpenLLMv2固定pool与成本权重对照支持有限分支；full feedback仅upper bound。额外encoder、graph与随K增长的求解成本仍在，未核完整regret证明或线上SLO，不采无条件best-of-both-worlds。 **处置：** 仅报告：有限pool与oracle校准条件。

### [Learning More from Less: Reinforcement Learning from Hindsight](https://arxiv.org/html/2607.09042v1)

exact v1题为Learning More from Less: Reinforcement Learning from Hindsight；§4–6/B1。一个共享hindsight instruction约束整组，结合原目标组；rephrase-only/reward-only/random对照表明并非任意造方差。匹配rollout/gradientstep不含等额巨大VLM重标成本；VLM误标和无意义行为过滤依赖仍在。per-step ratio不单独证明完整trajectory无偏。 **处置：** 仅报告：语义重标条件下的训练分支。

### [Agora: Enhancing LLM Agent Reasoning Via Auction-Based Task Allocation](https://arxiv.org/html/2607.09600v1)

v1 §3–5/Limitations，采用非Science任务。bid为p^gamma减成本，online calibrator依赖ground-truth反馈；MMLU static70.7与online71.9分开，后者是可靠反馈下upper bound。MuSiQue已有decomposition而cascade用原query，不能把全部收益归因auction。额外planning/composition/evaluation费用、pool互补与分布漂移未消失，不证明truthful auction或部署时verified competence。 **处置：** 仅报告：校准依赖与粒度混杂。

### [Creativity, honesty and designed forgetting emerge in small hyperbolic language models](https://arxiv.org/html/2607.09306v1)

exact v1《Creativity, honesty and designed forgetting emerge in small hyperbolic language models》核心比较已读；当前v3《Exposure is not manifestation…》明确实质收窄，定点读§3.2/3.4/5/Methods。相同720条回复（360对）的exposure/manifestation与输出接口会改变差距/排序；同表示Euclidean readout优于hyperbolic，故不采v1几何优势或小模型普遍行为优越。现行结果也受single automatic manifestation judge、三generator限制，不倒灌为Jul13新贡献；必要反侧已恢复，不是待取全文。 **处置：** 暂缓：v1中心命题不作正面采用，重开见§5。

### [Scalable Visual Pretraining for Language Intelligence](https://arxiv.org/html/2607.09657v1)

v1方法/主实验：TP总180B、VP120B（PDF分别80B文本与20B视觉）不是同token/等FLOPs/同objective；128 accelerators具体型号Not Disclosed。固定SFT下有限任务支持图像页面的补充表示路径，不证明visual全面替代text。视觉编码/token化与额外图像计算成本、文档领域和迁移边界保留。 **处置：** 仅报告：受限representation对照，非替代text定律。

### [Neural Collapse Is Forbidden: Information Floors in Language Models](https://arxiv.org/html/2607.09487v1)

v1 §3.4 Proposition4三步证明、§4反侧/§7–8：q(h)=sigmoid(uᵀh+c)、||u||≤R，以nats计I，D≥16qbar(1−qbar)I/R²；KL≤chi-square、sigmoid Lipschitz与Cauchy只约束指定分布总方差，不定位identity分量。14个至6.9B模型/WikiText2及Gaussian null、GPT2XL例外否定把79–91%当常量或把ETF等同理解；K类推广仅conjecture。Ch5 h_l定义后新段明确这一差异，已actualPOST。 **处置：** 整合：WORLDVIEW-REPRESENTATION，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)。

### [STEEL: Sparsity-Aware Fused Attention for Energy-Efficient Long-Sequence Inference on AMD's XDNA NPU](https://arxiv.org/html/2607.09385v1)

v1 IV–V：三stage/42-of-48端口、消费者就绪barrier与causal行负载配对；RyzenAI9HX370/XDNA2 turbo，PyTorch2.1/ROCm6.4，25warmup/50计时与AGT50ms功率窗。只attention kernel，不是整LLM能耗；正文XDNA1/2部分标签不一致，不合并代际比值。收益绑定作者shape/bf16输入fp32累加、放置与DMA实现，不外推所有NPU。 **处置：** 仅报告：XDNA kernel局部硬件事实。

### [Mach-Mind-4-Flash Technical Report](https://arxiv.org/html/2607.09375v1)

v1 §4.8–4.9/表3/§6。MOPD及HMPO均承接前作（HMPO引用2606.01934），不重计发明。SWE专家73.8→fused71.1、Pinch77.1→75.9是具体反侧，其他任务收益不抹掉回退。HMPO正确样本median预算/cos代价也不保证reward无hacking，空正确集须处理；有限35B pipeline不能证明任意专家融合Pareto无损。 **处置：** 仅报告：单一模型线的有限融合测量。

### [Complexity-Guided Component-wise Initialization for Language Model Pretraining](https://arxiv.org/html/2607.09204v1)

v1 §3–5：11 GPT2 checkpoint的谱/rank是描述；24层1024宽、ctx1024、SlimPajama6B/90k steps/8H20、main seed1，对照显示谱形recipe较差。只反驳该形状/尺度/预算的普遍收益，不否定精确预训练权重复用或所有谱初始化；不因负结果排除，也不授统计显著定律。 **处置：** 仅报告：具体负结果，未采用初始化。

### [When is Routing Meaningful? Diversity and Robustness in Language Model Societies](https://arxiv.org/html/2607.09197v1)

v1 §4–7/9：HSE由cos距离层次树积分，rho只是同actor指派稳定，constant router可恒1而质量差。Embed112模型与RouterBench11模型、36k查询各自比较；synthetic specialist oracle1是构造。max-HSE在RouterBench可救KNN，但Embed KNN1反退，不能把相关性升为多Agent专精或端到端robustness因果。 **处置：** 仅报告：有限pool诊断，不替代任务质量。

### [Training, Reading, and Editing Legible Transformers](https://arxiv.org/html/2607.08946v1)

v1 §3–4/7：E[v(1−v)]=mu(1−mu)−Var，固定mu时是促方差而非原文§4.2所谓variance-minimizer；单独端点目标允许常0/1，也允许随输入0/1。τ=.003 hinge从开始联合施加才排除常数，但不证明语义唯一。125M单seed、hardcut接近阈值易坏，过强floor/全Boolean晚期不稳；Ch16 activation数值边界后新段写清joint条件与代价，已actualPOST。 **处置：** 整合：MODEL-FFN，[Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md)。

### [Mixture of Probes: Learning from Privileged Modalities in Multimodal LLMs Through Probing](https://arxiv.org/html/2607.08839v1)

v1 §3–5/6：每sample仍一种模态，非同时跨模态attention；SigLIP frozen+Qwen2.5 LoRA16、8+8 probes、4H200/1epoch，naive/unimodal和probe消融支持有限路径。§5.2音频prose数35.01/39.28与Table2的46.75/53.44冲突，Table3行解释亦不一致，故不取宣传百分比或严格解缠保证。额外probe tokens与训练成本仍在，不重建缺失sensor真实信息。 **处置：** 仅报告：两域有限recipe，原文表述冲突已限定。

### [IB-Flow: Information Bottleneck-Guided CFG Distillation for Few-Step Text-to-Image Generation](https://arxiv.org/html/2607.09133v1)

v1 式3、AppA1–A4、§4表3–5/C：temporal Fisher期望未证明等于单样本spatial CFG residual；I-MMSE不推出所写entropy∝inverse-SNR；ω=1按式3精确为conditional vc而非unconditional。只采三teacher、2.3M prompts、32A100/bf16/2NFE的有限经验recipe，κ3有反退，各轴未全胜；不补造假设把推导当closed-form最优或普遍消artifact。 **处置：** 仅报告：理论桥未成立，不采用KL安全/最优主张。

### [Seeing is Free, Speaking is Not: Uncovering the True Energy Bottleneck in Edge VLM Inference](https://arxiv.org/html/2607.09520v1)

v1方法/表4/式11。五VLM1–8B、三族、RTX3070/OrinNX、四分辨率、batch1固定freq/llama.cpp量化；Qwen2.5VL3B Orin896² prefill54%/decode46%直接反驳通用86–97%。式11裁视觉上界漏掉短KV对decode的影响，不能用它证明裁视觉最多省10%；输出长度相关是在长描述协议，非相同质量净省97%。 **处置：** 仅报告：测量协议事实，不采错误上界。

### [Attention to Detail: Evaluating Energy, Performance, and Accuracy Trade-offs Across vLLM Configurations](https://arxiv.org/html/2607.09172v1)

v1方法/设置/结果：vLLM0.10.2、FlashInfer0.4.1、CUDA12.2.128，五模型五任务、9k配置运行/93600测量，4节点×4A10040G是资源库存，不补为每run GPU数；dtype Not Disclosed。离线batch不是HTTP并发SLO；temperature.4/top-p.95且无固定seed，accuracy差异也可能随机噪声，不能宣确定backend数值错误或通用最佳配置。 **处置：** 仅报告：版本与离线协议事实。

### [COBS: Cumulant Order Block Sparse Attention](https://arxiv.org/html/2607.09052v1)

v1 §3–5/7.6–7.7/9。q吸收scale，logmass=logL+q均值+.5q协方差q；GQA先每query head归一mass再聚合。value-agnostic bound及τ/(1−τ)是放松，不是精确output最优。r8优于r16/31，unsigned方差/third-order可放大distractor；校准投影/FP4元数据与在线打分有代价。~1.2B/20B token实验、MLP1.7B/28B等非全配对、NoPE/RoPE差异保留；Ch22 NSA/ASA交界新段已actualPOST，不把byte账当runtime证明。 **处置：** 整合：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md)。

### [MOSAIC: Adaptive Inter-layer Composition for Efficient Heterogeneous Vision-Language Models](https://arxiv.org/html/2607.09029v1)

v1 §3/4/B1/B2/B4：teacher activation局部MSE与off-policy/dual-teacher on-policy恢复分责。~64H800×172h及235B targets不免费；文本平均仍低2.3pp。主文batch1与B1 batch16 profile不能统一成普遍latency最优；Eq2最小KL分母在含原teacher分支时可能0，未披露epsilon，不擅补。只采组合失配/恢复的实际测量，不授无损或部署SLO。 **处置：** 仅报告：有限异构恢复分支，不授评分公式完备。

### [Sensitivity-Aware Thresholding and Token Routing for Activation Sparsification in Large Language Models](https://arxiv.org/html/2607.08991v1)

v1 §3–4：沿用CATS gate，按相对MLP输出distortion校阈值，以actual sparsity配预算；token-ID表是校准上下文中expected loss增量，不是词固有语义。8B Llama3.1/Qwen3、A10040G推理/RTXPro6000训练，最后MLP保CATS是经验护栏。速度FP32、主要质量BF16分开，不把两者拼成同精度优势；不证明local proxy保端到端。 **处置：** 仅报告：未采用通用加速结论。

### [CLAP: Direct VLM-to-VLA Adaptation via Language-Action Grounding](https://arxiv.org/html/2607.08974v1)

v1 §4–5/7：训练GT动作经模板造前缀，推理语言与numeric tokens都自己AR生成，非GT泄漏；同Qwen3.5族0.8/2/4B、同数据/gradientsteps的VLA0对照，非等FLOPs。action mask是额外可选项，不能合并贡献。有限LIBERO/UR5与更多prefix latency，不证明通用推理、安全或所有机器人预训练模型最佳。 **处置：** 仅报告：单族VLA适配事实。

### [Multimodal Reward Hacking in Reinforcement Learning](https://arxiv.org/html/2607.09492v1)

v1 §3/结果/限制。NRFR条件为RL proxy>SFT proxy，不要求SFT原本nonhacking；NRFR>RHR只显示子集富集，不证明这些都是RL新造失败。R2同时加答案keyword并改行为权重，§3.5 verifier比较又同时换SafetyVQA/ChartVQA任务；训练/评估Qwen235B judge非独立。只采2–32B、固定GRPO/RLOO/DAPO下paired质量/ROG结果，不授单变量因果或新metric自动安全保证。 **处置：** 仅报告：保paired退化，拒绝错误新失败率因果。

### [Video Generation Models are General-Purpose Vision Learners](https://arxiv.org/html/2607.09024v1)

v1 §3–4/Table1/2/§4.5：Wan2.1适配dense RGB输出、稀疏learned tokens/MLP；256v6e TPU、batch64/15k steps，单v6e 81帧480×832报告1.3B5.92s/14B10.03s含encoder。对照V-JEPA/VideoMAE虽同下游数据但预训/参数不同，不能证明生成objective因果。joint训练3Dkeypoint会严重损及dense，其他任务亦反退；不宣allSOTA/统一无干扰或action-conditioned world model。 **处置：** 仅报告：有限感知迁移，不写成world dynamics。

### [FlowDAgger: Human-in-the-Loop Adaptation of Generative Robot Policies in Latent Space](https://arxiv.org/html/2607.08877v1)

v1 §4–6：逐Euler fixed-point仅dtL<1有contraction论证，K10×M5约50次velocity调用/修正；不是免费闭式逆。correction与成功autonomous两个buffer1:1；MetaWorld同stream、N50、3seed×25rollouts及真实八任务支持有限分支。held-out均值.96→.88、部分任务SFT更优，保prior非无损；joint WAM target只换action不等世界状态已验证。 **处置：** 仅报告：base支持内与有限干预条件。

### [The Count Is There, but Misaligned: Understanding and Correcting Counting Failures in VLMs](https://arxiv.org/html/2607.09544v1)

v1 §3–5：四VLM、四合成+CountBench(count≤9)、三seed；probe选heldout最佳层，SVCCA是probe权重子空间，非机制唯一识别。Figure4 steering只InternVL2-1B并直接用GT y构方向，不能称oracle-free部署。真实推理门控只用error detector，对比Always/同K Random；并非总胜Always，另有activation access/probe训练/第二遍成本。 **处置：** 仅报告：计数局部验证，不采用模型知道定律。

### [Subtoken Vision Transformer for Fine-grained Recognition](https://arxiv.org/html/2607.09086v1)

v1 §3–4：selected patches插值放大再分割，stage1随机attention heads，stage2以max feature-degradation head监督单图router，推理单ViT forward。DINOv1/v2+同SelEx loss、random/average/two-pass对照；A6000 batch128摊销时间非batch1延迟。K依任务选，K1%3.57ms与K10%5.21ms不能混；多训练forward/新增tokens与内存仍有成本。 **处置：** 仅报告：小型视觉骨干recipe，未改通用编码路径。

### [How are linear representations learned? Exact solutions to the dynamics of abstraction](https://arxiv.org/html/2607.08843v1)

v1 §2–5：MSE/ridge readout始终最优、2FS对称/两binary latents使核可同时对角化；非任意Transformer训练。深度改善要求target比input更abstract；erf/leakyReLU衰减律还需无限宽iid Gaussian，不能直接证明实际GELU。DINOv3与Gemma4 E2B局部GELU替identity、18双语概念17个probe不退约1pp仅有限外部验证，未验整体任务/steering安全。 **处置：** 仅报告：受限理论与有限probe干预，不改通用表示定律。

### [SafeExplorer: An Unbiased Mixed-Policy Gradient for Reinforcement Learning with Recovery Interventions](https://arxiv.org/html/2607.08925v1)

exact v1 §3–4/7–9：θ独立recovery、固定区域与regularity下，score只对main步骤，完整return仍含recovery；理论目标Jmix不是部署Jmain。PPO clipping/GAE/随机safe-step normalizer不因此精确无偏；gap由不可观测β控制，α只是诊断。v1 body5seed、三locomotion模拟、233/48/26总falls比与currentAB10seed数字分开；recovery预训成本未计、Go1仍接管且有falls，analytic value仅deterministic exact。 **处置：** 仅报告：混合目标理论/模拟，不授零风险与主策略无偏。

### [Present but rescaled: Chat-to-agent transfer of additive activation steering](https://arxiv.org/html/2607.09156v1)

exact v1《Present but rescaled: Chat-to-agent transfer of additive activation steering》§4–6与当前v3末尾Errata。0.43仍正不能说no-universal-sign；1.45−.78为.67而非.57；0.88 share分母是full agent effect非coupling gain；additive/ablation的chat effects未匹配，不能作机制识别。有限roster/固定scaffold/剂量的effect差异仍可报告，currentEC50重新拟合不是Jul13贡献；本项不支撑v1中心机制的正面采用或Books，未核代码、不授安全系数常量。 **处置：** 仅报告：更正v1结论，不采用被撤回的机制归因。

### [Understanding Schedule-Free Methods in Nonconvex Optimization: Rate Guarantees and Escaping Saddles](https://arxiv.org/html/2607.09167v1)

v1 §1.2/3–6：L-smooth下界、无偏boundedvariance、指定warmup/averaging rates/β<1/γ≤1/L，Lyapunov给y的min gradient-squared GD O(1/T)、SGD O(1/√T)（base γ随总T选，非完全无预算参数）。strict-saddle avoidance另需C2与绝对连续初始化/one-time perturbation，不推出全局最优；PEP至T100反侧显示实践x可更差。不宣sfAdamW/真实LLM效果，未核全附录证明。 **处置：** 仅报告：形式条件下分析，非LLM训练推荐。

### [Interference and Retention in Continual Learning](https://arxiv.org/html/2607.09202v1)

v1 §3–6：fixed feature/linear head、realizable quadratic最优处ΔL=.5ΔᵀΣΔ，零loss更新在kerΣ；disjoint是特征子空间而非label类不交。任意全网络的Taylor积分需path curvature和stationary/linear项，非frozenΣ；LoRA多层并不自动满足A1。IGFA维护basis/rank与micro-cache，gate按相似度选择分享/投影；frozenViT5seed常退化为OGD，replay仍可能更优，feature drift/rankcap/小样本估计限制，不采全域lossless。 **处置：** 仅报告：fixed-head理论与有限门控，不授所有PEFT exact。

### [Forget Narrowly, Retain Broadly: Unlearning as an Asymmetric Generalization Problem](https://arxiv.org/html/2607.09236v1)

v1 §3–5/6：四topic各25facts，不同LLM生成train/test变体、indirect test与16级retain/lex/syntax，事实worst-query由LLM judge并用3retain ICL。JensUn++首token加权、refusal prefix mixing、loss balancing；三模型sequential/joint和多方法比较支持协议与有限recipe，最近s0 retain仍损2.7–9.4pp。refusal不证明权重抹除、不可再学习或全查询隐私安全。 **处置：** 仅报告：有限事实与refusal训练，不作为删除/隐私保证。

### [LionVote: Per-Layer Learning Rate Adaptation for Lion](https://arxiv.org/html/2607.09266v1)

v1 §3–4/6：层倍率同时缩放LR+decoupledWD；validation tiebreak触发约59%，非两local诊断独立解释。四WRN/ViTTiny×CIFAR、8seed，C100约+0.76pp但C10−.88pp，SGD在WRN更好；cadence与variant选择成本/多状态梯度累计保留。阈值几何推导不是最优超参证明，结果不外推LLM。 **处置：** 仅报告：小型视觉训练测量，不推荐通用替换。

### [Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning](https://arxiv.org/html/2607.09287v1)

v1 §2–4/6：Wanda-style层内BottomK/TopK只作支持heuristic，单权重删除恒等式不证明fine-tuning最优。Llama1B/8B、Math17K、单seed、相同scalar budget/LR grid，但主表按test-average挑1/3epoch与variant有选择乐观，8B magnitude-only近乎同强。H20020step profile形成dense有效权重和dense梯度再gather，不是稀疏kernel净加速；校准/索引/LoRA混合成本分开。 **处置：** 仅报告：有限PEFT支持选择，不授普遍速度/最优性。

### [Fully Trainable Deep Differentiable Logic Gate Networks and Lookup Table Networks](https://arxiv.org/html/2607.09399v1)

v1 §2.2–3/4–6：softmax连接pool→argmax，STE在forward硬选/backward软梯度，去常量门与高LR稳10层LGN，LUT sigmoid annealing/GEMM稳6层。YinYang/MNIST/Fashion有限同gatecount对照，部分trainable240epochs vsfixed200非等成本；CI是test binomial非多seed。FPGA可映射不等已测端到端PPA，训练内存/候选连接成本与LLM深度迁移均未解决。 **处置：** 仅报告：离散网络小规模可行性，非LLM/FPGA性能证明。

### [Similarity search generalisation in contrastive learning with InfoNCE loss](https://arxiv.org/html/2607.09405v1)

v1 §2–5/Prop1/Theorem1：iid tuples/独立负样本、unitnorm、M绝对连续、参数Lipschitz ball等条件；finite-k O(1/k)含e^(2/τ)常数，小τ或大参数维可vacuous。complexity随k均值稳定并不必趋0，sample term仍n^-1/2；非任意训练算法/相关in-batch negatives/硬top1或RAG recall保证。只读必要条件/主论证，未逐项核全证明，不虚构benchmark。 **处置：** 仅报告：条件理论，不改实际检索性能承诺。

### [All you need is SAMPAT](https://arxiv.org/html/2607.09235v1)

v1 §I–II/AppA：log(affine)→exp(weightedlogs)→线性和，skip/complex weights扩族；整数幂可表达多项式不证明GD必找到最优。log0不定义，实数任意幂/complex principal branch不保证全域光滑；闭式表达也不等语义completeinterpretability。合成/UCI原文示例与SAMPAT+图像数据，外部baselines预训/预算不匹配，硬件/precision/seed Not Disclosed；不采神经基础模型替代或任意逆公式。 **处置：** 仅报告：有限构造/示例，不采用全域解释性与逆保证。

## 5. 缺口与下一步

本次来源有界处理、37项必要证据/Books处置和日级语义复核已完成，无剩余可执行研究或书稿待办；实际完成保存的SHA由同一reader读回记录，不以前置收据代替落盘。下列外部项已精确隔离，不把尚未读完的普通材料改名外部限制。

以下为有界恢复后的本窗终态保留项，均不用于正面证据、Books或无遗漏断言；不进入确定当窗候选、不评分，也不支撑安全保证。各项列明定点重开条件：

- **公告日跨日的5个身份：** [HALO 2607.08775](https://arxiv.org/abs/2607.08775v1)（May03）、[Signed symmetric quantization 08779](https://arxiv.org/abs/2607.08779v1)（Jun12）、[GPU sparse matrices 08786](https://arxiv.org/abs/2607.08786v1)（Jun13）、[KD interactions 08776](https://arxiv.org/abs/2607.08776v1)（May05）、[Adaptive Bayes 08789](https://arxiv.org/abs/2607.08789v1)（Jun26）的v1最早日程界与Jul13 registered上界跨日。完整AB有潜在增量；具名abs/元数据、失败shorthand与有效月列表已恢复，但月标题只到July，不能选取Jul13。只在同ID直接日公告/有日期原始正文或可收紧联合界到单日的官方材料出现时重开各身份，不无限查全球first。
- **更早正文/家族关系的3个身份：** [SigLIP-HD 09488](https://arxiv.org/abs/2607.09488v1)明确ICLR2026；作者项目note写mid2025完成/early2026接收，不等公开日；OpenReview同题XeLrfKEOZS的note/forum返回Challenge，已停止不绕过。[Activation-guided GCG 08883](https://arxiv.org/abs/2607.08883v1)声明曾在ICLR Re-Align以“Accelerating Adversarial Suffix Optimization via Continuous Relaxation and Activation-Guided Objectives”发表，定点旧题搜索未取得可核first body/增量日期。[Statistically Undetectable Backdoors 09532](https://arxiv.org/abs/2607.09532v1)的[官方PMLR论文页](https://proceedings.mlr.press/v306/bogdanov26a.html)对应Jul06–11会议，[卷页](https://proceedings.mlr.press/v306/)实际Sep29出版；会议日期本身不证明同正文公开日。三者不是“无贡献”或普通待阅读全文；有贡献信号而必要首公开未解。重开仅需对应官方早稿首次公开日/正文版本关系及Jul13是否有实质新事件，不先把arXiv补传当全球first。
- **机构覆盖限制：** Google pubs只有year/当前目录而无本窗first-public日片；Meta Research动态壳，已查Blog不能替代论文目录；混元为已知CUA Stop平台限制，本轮不重试或换browser/API。需可公开核验的本窗历史Research日片或平台明确恢复授权后，仅重开该来源该窗。三项不授正面Coverage；混元URL自身未被判定违规。
- **09306中心争议：** v1和当前v3必要反侧已读，非待取普通全文。只有在相同估计目标/输出接口/相同表示对照，并有独立人标参考或其他足以化解中心争议的原始证据后，才重开v1正面采用。当前不采用、不入Books。
- **撤回：** GeoTrace 2607.09080的官方Withdrawn v2字段Jul22、internal approval说明已核，依合同不入选/不评分/不进Books；不是访问缺口。

原小时窗12新增/2已有覆盖的具体位置仍由原§4与原历史复核承载；本次不重做、不移日、不重记产出。新37中仅三项改书，其他仅报告或暂缓的理由逐项在§3/§4。没有扩Live/Weekly/2025/其他日报，未更改State/index或stage/commit/push。

## 6. 复核

复核者：`/root/jul14_supp_author_nov13/jul14_sole_reader`（本日唯一非作者，fork none；连续准入→必要Evidence→Books PRE/实际POST→DAY→实际保存后FINAL）。

结论：通过（R17 DAY，2026-11-13；actualFINAL只在完成稿实际保存后记录于同一reader原件，本文不预签该后续收据）。

[唯一reader原始记录](../_sources/daily-20260714/REVIEW_SUPPLEMENT_20261113.md)已记录首批准入、来源实际停止点、全部拟入选必要分批复核；普通N按来源/主题/理由分层抽检10个后发现09086/09544/09488理由过宽，仅重开受影响3个，前二补入、后一因真实早稿日期隔离；另18个NAV完整AB校准与新增十一项必要已由同一人R16完成。GeoTrace撤回、09306实质修订、09156 errata及具名理论/归因反侧均定点处理，未抽检项不称全审。三个Books literal PRE和实际写后前后衔接/本人note已R9通过，未另开第三Gate。

机器校验已实跑通过；旧14候选行逐字保留、旧§4连续9168bytes/SHA256 `73325aa954ad3e0050c23bd0aa52861f010a5e54d304e471c183019c907f5551`读回相同，baseline文件SHA恰等启动原件。合并本日报/canonical/PRE的29个相对链接存在检查零缺失，限定diffcheck通过；既有index/他chat修改保留，未stage/commit/push。R17实际核稿SHA为`f8e32258cc72408e3f2208a2d1ee39bd3b9920921186ca7851367e3431345149`，之后仅将本次完成/复核与保存时间同步；最终完成稿SHA/mtime及actualFINAL见同一reader记录，机器不替代语义复核。

原小时窗历史复核（以下“通过/闭环”仅对原14项）：

复核者：`/root/aug01_10`（Books 写后非作者独立复核；准入复核沿用 `/root/aug21_31`）

结论：通过

14 项的日期、withdrawn 状态、owner 与 exact-v1 边界沿用已通过的准入复核。本轮逐项检查了 12 个新增 family 的机制正文，而不是只找 source marker：Ch56 保留 Router 与 residency/SLO authority 分离，Ch22 把 recurrent state、item cache 与 input-conditioned mode 组织为共存分支，Ch44 保存 CPU reference 和高精度回退，Ch52 将迁移建模为有 identity、lease 与原子接管的 state transaction，Ch48 保留 target commit authority，Ch28 说明 horizon-free 的适用条件，Ch83 分离静态 scanner 与 runtime corpus audit，Ch49 绑定 tensor lifetime、误差 guard 和 full recompute，Ch21 保留 topology-aware placement 的 runtime owner。所有段落均说明代价、未证明边界或旧路径，且与前后文衔接；MemDecay 与 AAFLOW+ 也确有实体正文承载。机器校验另行通过，因此本日报闭环。
