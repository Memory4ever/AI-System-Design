# Daily Research — 2025-12-31

**规范：** V3
**窗口：** 2025-12-30T09:00:00+08:00 ～ 2025-12-31T09:00:00+08:00
**窗口说明：** 用户授权只补遗漏，保留原小时窗、原候选日期/评分/链接及有效证据。
**补充窗口：** 2025-12-30 ～ 2025-12-30
**冻结候选日期：** [原报告](../_sources/daily-20251231/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T19:35:09+08:00

## 1. 结论

补查确认 **35 个候选家族**，含同日作者发布的 HY-MT1.5，不把其次年 arXiv v1 重计。35 项按对应深度核取证据，4 项整合、2 项已有覆盖、其余仅报告；「审阅完成」不授原文主张全部成立。原小时窗当时没有已确认的候选行；下面补充的是自然日窗口与恢复的来源差额。

- **运行时的边界比吞吐更重要。** Nightjar 把重开投机所需的最大 KV 补齐量计回本轮预算；RollArt 区分生产积压与单轨迹版本，RobustRL 则分开训练同批恢复和采样交接。分别写入 Ch48、Ch36、Ch35；并发、拒样、恢复和回放不从平均速度推正确性。
- **评价必须对准命题。** 解析后验的受控实验有价值，但等熵不识别逐类分布，反例已写入 Ch8。VACP 的尾质量表和 Taming the Tail 的原全局界各有可复核反例，不据它们签覆盖或无偏。HY-MT1.5 的 FP8/Int4 表只支持其受测翻译切片，2-bit 当时是提案，不是低位执行结果。

旧池 86 个精确 v1 中 13 个公告落补窗、73 个落 2026-01-01；另 13 个跨年保留中 10 个最早公告已在次年，3 个仍跨日（其中 1 个已明确关闭贡献）。专题查询数字是发现线索，仅可查明的家族进入候选。历史目录及不可确认的具名日期只作为外部保留，不支持无遗漏结论。

## 2. 来源覆盖

[原始范围与停止点](../_sources/daily-20251231/SCAN.md)与[同日补查发现](../_sources/daily-20251231/REPAIR_DISCOVERY_20261121.md)分别记录已复用和新恢复的证据；[作者判定](../_sources/daily-20251231/REPAIR_20261121.md)记录精确停点，不从旧标签继承补窗通过。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)当前9项/2026，历史HTTP/RSS403与Dec30官方限定替代 | 受阻 | 必要本窗历史分页外部保留；搜索空不作零 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)10项/See More同页与SSL EOF；[Alignment](https://alignment.anthropic.com/)Dec19/16/12/8至Nov独立比较 | 受阻 | Alignment已恢复；主Research历史分页单独隔离 |
| SRC-GOOGLE-AI | [DeepMind正确Blog4](https://deepmind.google/blog/page/4/)24项Feb26至Nov25，最新December年度回顾Dec23；GemmaScope2 Dec19等；[Research2025Blog](https://research.google/blog/2025/)Dec18/15至Nov12 | 受阻 | 两Blog本窗邻接已检查；publications年级676不授论文首公开，仅此历史部分保留 |
| SRC-META-AI | [publications3](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=3)Jan2/Dec26AdvGame/Dec18/16，另page4/Blog2，独立比Dec30至31 | 已检查 | 混入旧置顶非全局排序；AdvGame首次公开未得，不因目录日移成本窗 |
| SRC-QWEN | [迁移Blog](https://qwen.ai/blog)动态空/有限公开组件与Dec30官方搜索；[2512官方HF](https://huggingface.co/Qwen/Qwen-Image-2512)全部核心 | 受阻 | 2512具体贡献前关闭，无必要日期请求；其他本窗历史目录仍隔离 |
| SRC-DEEPSEEK | [updates](https://api-docs.deepseek.com/updates)Dec1V3.2至Apr24V4，独立比较本窗 | 已检查 | 只可见更新目录，不证明全研究零遗漏 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)26项Nov7/6至2024、持续changelog Nov6→Oct27；[CLI0.69](https://github.com/MoonshotAI/kimi-cli/blob/0.69/CHANGELOG.md)同身份必要tag差额定点复用 | 已检查 | 0.69下移factory既有CLI校验等具体关闭，不借0.68机制/评分；目录不是全部研究 |
| SRC-TENCENT-HUNYUAN | 官方 Research 历史切片未完整恢复；定点核 [HY-Motion 作者发布](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/master/README_zh_cn.md)、[HY-MT1.5 固定模型卡](https://huggingface.co/tencent/HY-MT1.5-1.8B/raw/d820a7cef16866ec4ce03265415dd1ff2e1f7752/README.md)与固定 12-30 报告 | 受阻 | 两家族的同日作者材料已恢复；仅广目录仍保留，HY-MT 的 arXiv v1 不入本窗 |
| SRC-ZAI | [Research2](https://www.zhipuai.cn/zh/research?page=2)累计18/无更多Dec21/10/9/8/7；[release](https://docs.z.ai/release-notes/new-released)Dec22→Jan14独立比 | 已检查 | release不替Research首公开 |
| SRC-BYTEDANCE-SEED | [论文/Blog](https://seed.bytedance.com/en/public_papers)两类型独立比：type1 18/94/next20，两置顶Dec15/2再Oct21至Jun25；type2 root最新18/45/next20，五置顶Dec24/18/16/2/Nov27至Jun25 | 已检查 | 混合置顶非严格排序；日编码/UpdateTime不授准确上线/历史正文；Prover25保留不挪本日 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)两页Jan8→Dec23/Dec9，独立比本窗 | 已检查 | 不将排名旧事件当本窗研究增量 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)Paper8 Jan8→Oct21、Blog15日期空与有限路由恢复/Dec30限定替代 | 受阻 | Paper邻接已比较；Blog必要历史单独隔离 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimax.cn/blog)12/13项Jan27或28→Dec23→Oct27；[Agent](https://agent.minimax.io/docs/techblog.md)只有May13/2026 | 已检查 | 两Blog与当前Agent段已比，不等于2025全研究保证 |
| SRC-ARXIV | 复用原 3 组提交身份页与 cs.CL 标题，补四组登记标题同义词（160/5/24/32，各一页无 next，跨组去重 194），并按系统标题与具名原件恢复；使用 2025 官方日程、精确 v1 和 DOI 登记限定单日 | 受阻 | 不将 128 初步日期线索当候选或全量审阅；历史日列表不可得及具名跨日见 §5，已定日差额已处理 |
| SRC-OPENREVIEW | 定点查 [DICE / ResponsibleFM 早稿](https://openreview.net/pdf/1dbc9a66c49440bb860cf29f46b8c0d759763ac2.pdf)及会议早稿；NestBrowse 同名入口需要验证，未继续 | 受阻 | DICE 早正文可核；NestBrowse 只采用已核的 arXiv 事件，不用不可读入口断定全球首发 |
| 表外：[ICCA](https://www.aou.org.bh/centers/training/Documents/IEEE-ICCA25%20Conference%20Program-V2.pdf#page=47) | 定点核 23480 同题同作者的 12-23 会议议程，不扩会议扫描 | 已检查 | 议程不提供当时可回读技术正文；只采用 12-30 可核 v1 防御评价，不重计会议报告 |
| 表外：[PI](https://www.pi.website/research/human_to_robot) | 只追 22414 的具名早稿与论文差额 | 已检查 | 不扩扫每周来源 |
| 表外：[HKU-NLP](https://hkunlp.github.io/blog/2025/dream-vlx/) | 只追 22615 的具名早稿与论文差额 | 已检查 | 不扩扫实验室全历史 |
| 表外：[MindSpore](https://www.mindspore.cn/news/zh/2025-12.9) | 只追 23424 的具名早稿和新动态形状评价 | 已检查 | 不扩扫项目全历史 |

## 3. 候选与判断

下表仅列已确认补充窗且通过贡献筛选的材料；论文公告与独立制品按事件区分，不重复计算家族。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Nightjar: Dynamic Adaptive Speculative Decoding for Large Language Models Serving](https://arxiv.org/html/2512.22420v1) | 2025-12-30 | 关闭后重新启用投机把同批最大 KV 落后量带回成本模型；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-SPECULATIVE-DECODING / [Ch48 · Verify Length](../../../../books/part-05-inference-system/48-speculative-decoding.md#verify-length-不是孤立的固定超参数) |
| [HiFi-RAG: Hierarchical Content Filtering and Two-Pass Generation for Open-Domain RAG](https://arxiv.org/html/2512.22442v1) | 2025-12-30 | 分开提示、网页检索、两层过滤与改写阶段，观察时效集的反退；1 + 2 + 2 = 5 | 标准完成 | 仅报告：赛题内的增量对照 |
| [The Bayesian Geometry of Transformer Attention](https://arxiv.org/html/2512.22471v1) | 2025-12-30 | 解析后验可用于受控评估，但等熵不识别逐标签后验；3 + 1 + 3 = 7 | 深入完成 | 整合：WORLDVIEW-LLM-INTELLIGENCE / [Ch8 · 识别一次 forward 的算法](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#怎样识别一次forward内执行的算法) |
| [Role-Based Fault Tolerance System for LLM RL Post-Training](https://arxiv.org/html/2512.22492v1) | 2025-12-30 | 把训练同批恢复与 rollout 端点和环境交接分开；2 + 3 + 2 = 7 | 深入完成 | 整合：TRAIN-CHECKPOINT / [Ch35 · 多模型 Checkpoint](../../../../books/part-04-training-system/35-checkpoint.md#rlhf-的多模型-checkpoint) |
| [OBEYED-VLA: Clutter-Resistant Vision–Language–Action Models through Object-Centric and Geometry Grounding](https://arxiv.org/html/2512.22519v1) | 2025-12-30 | 跨视角目标身份和几何分开供给动作策略，用干扰和缺目标评估；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部实机控制证据 |
| [RollArt: Scaling Agentic RL Training via Disaggregated Infrastructure](https://arxiv.org/html/2512.22560v1) | 2025-12-30 | 在分离阶段中区分单轨迹版本门、生产积压及切换代价；2 + 3 + 2 = 7 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING / [Ch36 · 可恢复 Rollout](../../../../books/part-04-training-system/36-distributed-training.md#agentic-rl-的弹性单位是可恢复-rollout) |
| [Evaluating GRPO and DPO for Faithful Chain-of-Thought Reasoning in LLMs](https://arxiv.org/html/2512.22631v1) | 2025-12-30 | 把文本轨迹对参考的匹配与最后答案正确率分开报告；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指标和训练配方边界 |
| [Conformal Prediction Sets for Next-Token Prediction in Large Language Models: Balancing Coverage Guarantees with Set Efficiency](https://arxiv.org/pdf/2512.22682v1) | 2025-12-30 | 词表筛选可缩小预测集，但真标签缺失与温度会改变覆盖；2 + 1 + 2 = 5 | 深入完成 | 仅报告：不采用中心尾质量和保证 |
| [Modality Inflation: Energy Characterization and Optimization Opportunities for MLLM Inference](https://arxiv.org/html/2512.22695v1) | 2025-12-30 | 等长 token 仍掩盖编码代价，频率预算须对编码和 prefill 分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线能耗与频率曲线 |
| [Parallel Diffusion Solver via Residual Dirichlet Policy Optimization](https://arxiv.org/html/2512.22796v1) | 2025-12-30 | 用并行去噪方向换串行步数，但应分别验 NFE、显存与延迟；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 solver/硬件对照 |
| [M-ErasureBench: A Comprehensive Multimodal Evaluation Benchmark for Concept Erasure in Diffusion Models](https://arxiv.org/html/2512.22877v1) | 2025-12-30 | 同一生成模型不同开放输入接口需要分别验抑制与质量；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防御性评价范围 |
| [Argus: Token Aware Distributed LLM Inference Optimization](https://arxiv.org/html/2512.22925v1) | 2025-12-30 | 将预测输出长度用于边云卸载，分开前填充和生成负载；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟中的调度差额 |
| [Improving Generalization in LLM Structured Pruning via Function-Aware Neuron Grouping](https://arxiv.org/html/2512.23014v1) | 2025-12-30 | 用校准上下文分组与共享神经元保留，减少单一全局重要性误判；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部校准/精度对照 |
| [FLEX-MoE: Federated Mixture-of-Experts with Load-balanced Expert Assignment](https://arxiv.org/html/2512.23070v1) | 2025-12-30 | 按每个客户端容量限制每轮可加载专家，并把全局偏斜单独计价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：联邦式小模型分支 |
| [Rethinking Fine-Tuning: Unlocking Hidden Capabilities in Vision-Language Models](https://arxiv.org/html/2512.23073v1) | 2025-12-30 | 把冻结权重上的可训练 mask 当独立视觉语言适配方式；2 + 1 + 2 = 5 | 标准完成 | 仅报告：能力/执行对照未闭合 |
| [Taming the Tail: Stable LLM Reinforcement Learning via Dynamic Vocabulary Pruning](https://arxiv.org/html/2512.23087v1) | 2025-12-30 | 采样和训练分别截断词表是在换目标，两侧支持不一致不能由比率修回；3 + 2 + 2 = 7 | 深入完成 | 仅报告：原全局界与无偏主张不成立 |
| [GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://arxiv.org/html/2512.23180v1) | 2025-12-30 | 以可查询 3D Gaussian 共享生成与理解的空间表征而分开验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限场景表示数据点 |
| [Scoring, Reasoning, and Selecting the Best! Ensembling Large Language Models via a Peer-Review Process](https://arxiv.org/html/2512.23213v1) | 2025-12-30 | 互评中的候选排列与聚合方式共同决定排序和预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部评判器对照 |
| [KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta](https://arxiv.org/html/2512.23236v1) | 2025-12-30 | 为目标设备直接组织可复用的规格、数值门和反馈，而不只更换生成模型；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM / [Ch49 · 反馈与验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#反馈改变候选不改变验收责任) |
| [Agentic AI-Enhanced Semantic Communications: Foundations, Architecture, and Applications](https://arxiv.org/html/2512.23294v1) | 2025-12-30 | 将源表示的先验与信道率控制拆开评估；2 + 1 + 2 = 5 | 标准完成 | 仅报告：AWGN 局部 codec 取舍 |
| [MESA-MIG: Multi Agents Semantic Emotion Aligned Music to Image Generation](https://arxiv.org/html/2512.23320v1) | 2025-12-30 | 分开度量音画语义、风格、情绪及生成控制的消融影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：代理指标与有限配对 |
| [AGRO-SQL: Agentic Group-Relative Optimization with High-Fidelity Data Synthesis](https://arxiv.org/html/2512.23366v1) | 2025-12-30 | 数据库变体与生成—校验分歧减少偶然执行正确的可能；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可执行验证的局部设计 |
| [Entropy-Guided Token Dropout: Training Autoregressive Language Models with Limited Domain Data](https://arxiv.org/html/2512.23422v1) | 2025-12-30 | 重复数据训练中低熵输入 mask 的对象和日程可与目标监督分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：稀缺域数据的局部正则证据 |
| [AKG Kernel Agent: A Multi-Agent Framework for Cross-Platform Kernel Synthesis](https://arxiv.org/html/2512.23424v1) | 2025-12-30 | 已公开系统以外，新评价明确分出动态形状与后端覆盖；2 + 1 + 2 = 5 | 标准完成 | 仅报告：当前新增评价非旧框架首发 |
| [HY-Motion 1.0: Scaling Flow Matching Models for Text-To-Motion Generation](https://arxiv.org/html/2512.23464v1) | 2025-12-30 | 分开看不同数据量、来源和训练阶段下的指令跟随与动作质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：生成质量的局部规模对照 |
| [Agentic AI for Autonomous Defense in Software Supply Chain Security: Beyond Provenance to Vulnerability Mitigation](https://arxiv.org/html/2512.23480v1) | 2025-12-30 | 在受限 CI 评估中分开检测、决策与审计留痕；2 + 1 + 2 = 5 | 深入完成 | 仅报告：防御性分责，非自治授权 |
| [TV-RAG: A Temporal-aware and Semantic Entropy-Weighted Framework for Long Video Retrieval and Understanding](https://arxiv.org/html/2512.23483v1) | 2025-12-30 | 把时间窗口、帧采样和 OCR/ASR 恢复分开测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：长视频的取证开销与切片 |
| [Act2Goal: From World Model To General Goal-conditioned Policy](https://arxiv.org/html/2512.23541v1) | 2025-12-30 | 近端稠密与远端稀疏预测可分别给动作和目标保持消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定实机/仿真结果 |
| [Instruction-Following Evaluation of Large Vision-Language Models](https://arxiv.org/html/2512.23572v1) | 2025-12-30 | 把视觉内容理解和明确格式遵从分开测，并用同批图像构造格式对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数据/评估局部反例 |
| [Close the Loop: Synthesizing Infinite Tool-Use Data via Multi-Agent Role-Playing](https://arxiv.org/html/2512.23611v1) | 2025-12-30 | 用当前执行一致性定位再生成样本的薄弱切片，门控推理奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成训练分支 |
| [BOAD: Discovering Hierarchical Software Engineering Agents via Bandit Optimization](https://arxiv.org/html/2512.23631v1) | 2025-12-30 | 按子代理对成功轨迹的帮助分配设计搜索预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务集内团队选择 |
| [OmniAgent: Audio-Guided Active Perception Agent for Omnimodal Audio-Video Understanding](https://arxiv.org/html/2512.23646v1) | 2025-12-30 | 以音频先定位事件，再为时段调度按需视听工具；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视听读出与取证预算 |
| [Nested Browser-Use Learning for Agentic Information Seeking](https://arxiv.org/html/2512.23647v1) | 2025-12-30 | 主 agent 保持任务和浏览动作，局部 reader 仅转交与子目标相关的信息；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-CONTEXT / [Ch75](../../../../books/part-07-agent/75-context.md#长上下文从被动堆积演进为-active-information-foraging) |
| [Fine-Tuning LLMs with Fine-Grained Human Feedback on Text Spans](https://arxiv.org/html/2512.23693v1) | 2025-12-30 | 用人标 span 指导相邻修订产生完整答案偏好对；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部偏好对制备 |
| [HY-MT1.5 Technical Report](https://raw.githubusercontent.com/Tencent-Hunyuan/Hy-MT/7fc6b2881ff7555035acdda199d21aa8923957c4/HY_MT1_5_Technical_Report.pdf) | 2025-12-30 | 为小模型端侧约束分别披露 PTQ 评价和更低位 QAT 提案；2 + 1 + 2 = 5 | 深入完成 | 仅报告：2-bit 制品和实测当时未发布 |

## 4. 证据与知识整合

以下先保留原版 §4 的历史证据块。它记录当时未闭合的日期和未收候选状态；当前的处置以本节后续差额及 §5 为准。

[ADMISSION](../_sources/daily-20251231/ADMISSION.md)逐项写86个精确v1题摘判断及9项必要正文准入差额。[RepetitionCurse](https://arxiv.org/abs/2512.23995v1)MoE inference router集中/EP DoS、[完整filter反证](https://arxiv.org/abs/2512.24044v1)、[GARDO](https://arxiv.org/abs/2512.24138v1)reward hacking/可变reference等潜力不因日期未知降分删除。题摘或局部准入读不是Evidence完成，不采用数值、安全或理论普遍保证。

[机构原文](../_sources/daily-20251231/OFFICIAL_CORE.md)：Qwen-Image-2512人物/自然细节/文字更新及盲评、示例未公开可归因新机制或旧方案新边界，具体贡献前关闭，不泛化排除所有产品更新。HY-MT1.5 §2.4小模型2-bit QAT offset/bias/per-channel是具体待核差额，成熟reverse-KL/GRPO本身不是新增贡献；Dec30官方news与v1提交均不能确定首次公开落窗。[datehold题摘](../_sources/daily-20251231/DATEHOLD.md)也未跳过安全/设计反证。

无本窗可采用Books命题，不声称已有覆盖/仅报告或整合完成。若HY-MT恢复确日及必要证据，owner优先INFER-TENSORRT-LLM/Ch49量化表示/校准，届时实际对读owner与相邻、提交具体局部草案由root协调；不是给所有潜力一律仅报告。其他项亦只在真实归日与证据后作实际owner判断。

### 补充窗证据

### [Nightjar: Dynamic Adaptive Speculative Decoding for Large Language Models Serving](https://arxiv.org/html/2512.22420v1)

v1 §2、§3/Table 1–3。Gamma 可取零；零转正的 drafter 补齐由 batch 大小和同批最大缺失长度估价。单卡 4090 24GB/A100 40GB（分别 7B/13B，vLLM 0.8.2），ShareGPT/SpecBench，比较动态 DSD、固定 SD 与不投机。7B ShareGPT 吞吐改善却比 DSD 与不投机平均延迟更高，13B SpecBench 平均延迟亦落后固定 SD；不授 TTFT/TPOT 尾部保障，计探索与补齐。Ch48 把这笔启用成本接回容量式，不把 max 当跨实现定律。

### [HiFi-RAG: Hierarchical Content Filtering and Two-Pass Generation for Open-Domain RAG](https://arxiv.org/html/2512.22442v1)

v1 §2、§3/T2–3。Gemini Flash 做 URL/段过滤，Pro 执行末端生成。标准消融只取前 100/300，提示单独已涨分；作者合成的时效集加 rephrase 后反退，最终两轮与 few-shot 变化不能分别归因。ROUGE-L 和 DeBERTaScore 不验证引用真值，不用冠军、API 标价或超时叙述代等预算比较。比赛公开结果未恢复同份早报告，所记是 v1 可核对照，不把赛事名次视为本窗新事件。

### [The Bayesian Geometry of Transformer Attention](https://arxiv.org/html/2512.22471v1)

v1 §2.2–2.5、§3.1–3.3、§4.1–4.2。交叉熵的条件最优预测命题与熵代理分开；双射和 HMM 有解析参照，HMM 直接监督隐态后验，容量相近 MLP 和训外长度对照有局部信息，但不能从熵曲线、有限消融或约 2.68M 的模型推出自然文本中的唯一机制。p=(0.9,0.1)、q=(0.1,0.9) 同熵而最大概率标签相反，直接反驳 §2.5 的 iff。Ch8 采用同上下文逐类比较或 KL，并分开内部机制检验。

### [Role-Based Fault Tolerance System for LLM RL Post-Training](https://arxiv.org/html/2512.22492v1)

v1 §5.1–5.2、§7.1–7.2/Fig. 11。Trainer 从每步 checkpoint 恢复，RequestManager 送回同批；rollout 恢复由留存的已完成工具轮、独立的 AgentWorker/环境、重绑端点和版本校验支持。非同步热备要求同数据中心同构，首步及反复故障回退整任务。§7.2 的数学/SWE 注入对照写 128 GPU、每十步故障，摘要的 256 不当作同试验分母；无故障基线仍快。ETTR 可计回放，须另核端到端与轨迹一致性。Ch35 仅补故障域分工，不宣称跨域无损。

### [OBEYED-VLA: Clutter-Resistant Vision–Language–Action Models through Object-Centric and Geometry Grounding](https://arxiv.org/html/2512.22519v1)

v1 §IV、§V-A/B/E/F/T1–2、§VI。冻结感知先在基座视角找任务对象，再条件化手腕视角；同 Pi-0 下对比各视角独立及 RGB-only，比较净成功与感知额外延迟。固定台面、遮挡和分割黏连仍可误导，测试成功及缺目标反侧不授安全或新本体部署。

### [RollArt: Scaling Agentic RL Training via Disaggregated Infrastructure](https://arxiv.org/html/2512.22560v1)

v1 §5.2–5.3、§7.2、§7.4；对照 [AReaL §5.1](https://arxiv.org/html/2505.24298v1#S5.SS1)的累计样本与训练版本约束，不称批平均陈旧度。跨集群发布与在途轨迹重叠，rollout 仍暂停、加载新权重和重算 KV，历史动作不会换版本；缓冲淘汰、冗余结束会改变样本组成。环境延时按注入分布试验、32×H800 单测冗余、年龄界试验三份分账；放宽界步时下降不保证 time-to-score。Ch36 保同步与严边界回退。

### [Evaluating GRPO and DPO for Faithful Chain-of-Thought Reasoning in LLMs](https://arxiv.org/html/2512.22631v1)

v1 §2.1–2.3、§3/Table 1；在同家族四种基础尺寸上比较 DPO 和 GRPO 的数学题答案与 NLI/Gemma 判分。DPO 偏好来源与 GRPO 采样和复合奖励不同，§2.2 训练轮次表述不一致。它支持“换代理可改排序”的局部提醒，不证明真实内部因果，不能将差额独立归给算法。

### [Conformal Prediction Sets for Next-Token Prediction in Large Language Models: Balancing Coverage Guarantees with Set Efficiency](https://arxiv.org/pdf/2512.22682v1)

v1 PDF §3.2/T1、§4、§5/T2–4、§6。固定词表时边际覆盖还要乘真 token 落入支持的概率；有限验证无漏不等概率 1，温度若用校准数据选须另验。T1 若同人口平均 3247 项各大于 1e-5，则 rank>1000 的期望尾质量至少 2.247%，与所报 0.031% 冲突，不采用。Gemma-2B 的 mask+温度实测与跨集迁移低于 90%，也不是单请求或整序列保证。

### [Modality Inflation: Energy Characterization and Optimization Opportunities for MLLM Inference](https://arxiv.org/html/2512.22695v1)

v1 §3/4/Fig. 3–8；单 A100 80GB、四个 7–8B 视觉语言模型、固定文本，等 input tokens 对照固定输出 1，阶段账另固定输出 32，功率轨迹另用 batch 32。编码与 prefill 瓶颈随前端不同；两模型静态频率热图有节能–延迟取舍。NVML 是 GPU 能耗，不是整机；在线动态/SLO 控制器未实现。

### [Parallel Diffusion Solver via Residual Dirichlet Policy Optimization](https://arxiv.org/html/2512.22796v1)

v1 §III、§IV/Table I/V/VI 与 A-D 的反侧。先从教师轨迹学习低维方向，再可用复合偏好优化参数；图像 FID 对照及单 4090 的分阶段延迟支持局部折中，parallel NFE 不能等同总评估次数。分辨率、batch 并行余量、显存及蒸馏/优化都付费；允许学习缩放时的 reward hacking 反例不消失，代理分不代人工偏好。 存在性结论以真实轨迹和输出维度为条件，不为两方向的有限近似给精确保证。

### [M-ErasureBench: A Comprehensive Multimodal Evaluation Benchmark for Concept Erasure in Diffusion Models](https://arxiv.org/html/2512.22877v1)

v1 §1、评价汇总及结论的非操作性部分。以不同输入面和访问权限分层，区分概念复现和视觉质量，所测抑制方案文本侧结果不能迁移到其他输入面。接受接口分测的防御性结论，不引用可操作构造，不授通用擦除或任意部署安全。

### [Argus: Token Aware Distributed LLM Inference Optimization](https://arxiv.org/html/2512.22925v1)

v1 §III–IV、§V-A/B。真实百炼请求作输入，长度预测与卸载各自比较，后者在 100 个时槽中用设定的设备资源、计算单位、延迟和质量等级，与 greedy 等比。输出长度不可预知，预测/求解有开销；Slater 等条件下的长期平均约束不等逐请求 deadline，未实测部署收益。

### [Improving Generalization in LLM Structured Pruning via Function-Aware Neuron Grouping](https://arxiv.org/html/2512.23014v1)

v1 Method、Experiments T2/5/6/8。对 LLaMA2 等先聚类上下文、重加权再组内裁剪，与 OBC/FLAP 组合和随机分组对照；BoolQ 等有反侧，上下文聚类本身付费。组是当前校准人口下的测量，不证明真实功能定位、生产 kernel 净速或全领域保真。

### [FLEX-MoE: Federated Mixture-of-Experts with Load-balanced Expert Assignment](https://arxiv.org/html/2512.23070v1)

v1 Method、Experiments T2–4。在 A100 上模拟非 IID 客户端，用 ResNet 专家在三分类数据集对比随机和贪心；降低全局负载偏斜也增加计算，GTSRB 部分 IID 切片贪心准确率更高。贡献是离线每轮分配与本地优先相冲突，不是在线 EP 或真实边缘设备证明。

### [Rethinking Fine-Tuning: Unlocking Hidden Capabilities in Vision-Language Models](https://arxiv.org/html/2512.23073v1)

v1 §3、§4/T1–4、§5；用 TinyLLaVA 等，在语言层及 projector 训练 mask，与全参和 LoRA 做 VQA、不同视觉塔及扩规模比较。门控参数、训练显存及导出成本仍在；非二值/非结构化得分不等稀疏 kernel 资格。任务分数不证明定位到预存能力或任意规模可替换 LoRA。

### [Taming the Tail: Stable LLM Reinforcement Learning via Dynamic Vocabulary Pruning](https://arxiv.org/html/2512.23087v1)

v1 §3.2–3.3、§4.2–4.4、§5、App.A.2。Prop.3.2 用训练态 p，证明实际用路径中点概率；若 p(a)=0.9、logit 扰动(-0.1,+0.1)，则该标签 logprob 改变量绝对值 log(0.9+0.1 exp(0.2))≈0.0219，超过所声称 0.02。训练保留而采样不支持的项不能由 IS 恢复。Qwen3-14B-Base、DAPO→AIME25、RLOO 与 token TIS/MIS 仅支持局部稳定性；不把换目标写成无偏或普遍优越。Ch32 已区分共同支持、精确换测度和 surrogate；本次不将有缺陷的选择规则写成设计规范。 稿名页的 9-08 是 First version 字段；[9-17 作者早博](https://yingru.notion.site/When-Speed-Kills-Stability-Demystifying-RL-Collapse-from-the-Training-Inference-Mismatch-271211a558b7808d8b12d403fd15edda)公开了失配与 MIS，但链接的是不同家族 23075，不能据此提前归此份 DVP 正文。

### [GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://arxiv.org/html/2512.23180v1)

v1 §3/4.3–4.5/T2–4。对 Gaussian 表征、top-k/均匀/注意力采样和双条件生成各有比较；部分采样只适于 grounding，重建筛选会改变难例人口。nuScenes/NuInteract 上的定位、视图及深度指标分别看，不证明可控因果状态、实车运行或长时闭环。 远视点一项 FVD 仍输给去条件对照，不称各指标均赢。

### [Scoring, Reasoning, and Selecting the Best! Ensembling Large Language Models via a Peer-Review Process](https://arxiv.org/html/2512.23213v1)

v1 §2.1–2.3、§3.1–3.4/T1–2。多模型互评在 TriviaQA、数学及偏好任务上对比单 judge、均值和加权，改变顺序的重复打分有局部作用并增加调用。图上推断依赖模型与误差结构，模型共享偏差、自评和候选生成都计入；输出选择提高不认证真值或更省总费用。 AlpacaEval 上加权可不及简单平均，T2 打分费不含制备候选。

### [KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta](https://arxiv.org/html/2512.23236v1)

v1 §3.4–3.5、§5；参考、输入族、编译/容差/实测分别有约束，较早 [KernelBench v1](https://arxiv.org/html/2502.10517v1)已有执行及数值检查。推荐生产与 Llama 局部 kernel 的对照不同，搜索/编译和输入 shape 覆盖有代价，不能外推 LLM serving。Ch49 已有该命题的「反馈改变候选，不改变验收责任」和硬件相关的独立验证/重新 profiling，不另写。

### [Agentic AI-Enhanced Semantic Communications: Foundations, Architecture, and Applications](https://arxiv.org/html/2512.23294v1)

v1 §IV/Fig.4，LVM source prior 和读 entropy/SNR/上轮动作的信道 controller 分责。移去 CKB 是控制一侧，w/o CKB 对另一体系 NTSCC 仍夹带别的因素；不证两侧独立归因。训练 SNR 10 dB，测试扫不同 SNR，JPEG+LDPC 一侧固定 CBR 不同；PSNR 不替语义任务质量或真实网络。

### [MESA-MIG: Multi Agents Semantic Emotion Aligned Music to Image Generation](https://arxiv.org/html/2512.23320v1)

v1 §3.3–3.4/§4.1–4.4/T1。按职责移去 agent 得到不同指标反应，音频与图像的情绪由不同监督集/模型测，SBERT 文本相似也并非真实音画语义。沿用[原必要反侧](../_sources/daily-20251231/INDEPENDENT_LOCAL_REVIEW.md#251223320mesa-mig)：§3.4 的归一化欧氏与 §4.2 的余弦未统一，T3 不支持各相关量均提高。受限配对和额外调用不授通用情绪控制。

### [AGRO-SQL: Agentic Group-Relative Optimization with High-Fidelity Data Synthesis](https://arxiv.org/html/2512.23366v1)

v1 §3.1–3.3、§4/T1、§6。变化后的数据库提供另一批执行见证，分歧交给额外 LLM 审计；Qwen3-8B 上对 BIRD/Spider 的执行匹配结果不隔离全部造数、RL 与推理预算。多数据库执行、合成和筛选都计费；执行结果相同仍不保证忠于自然语言意图。

### [Entropy-Guided Token Dropout: Training Autoregressive Language Models with Limited Domain Data](https://arxiv.org/html/2512.23422v1)

v1 §2–4.4/T1/3/4。0.6B–8B 范围用低熵选择 mask 输入 embeddings 而不删 CE 目标，数学/代码与通用能力分别比较；高强度从首步固定会伤早期，方向性与随机 T3 不明实际完全等 mask 量，best-domain checkpoint 也不等稳定全程。需另计熵制备、更多训练和样本空间，不能说低熵 token 普遍无用。

### [AKG Kernel Agent: A Multi-Agent Framework for Cross-Platform Kernel Synthesis](https://arxiv.org/html/2512.23424v1)

v1 §3.6、§4.1–4.3/T1–3 与 [12-09 作者说明](https://www.mindspore.cn/news/zh/2025-12.9)对读。早稿已有 Sketch、文档接入与多轮验证；只采文中固定和动态分别入测，T2 动静算子集合不同，不能以 pass@4 高低推动态更易。A100、Ascend 910B 等是原实验；PyTorch Eager 非最佳库，性能章节与结论的完成表述不一致，不采用宽泛优化倍率或承诺。

### [HY-Motion 1.0: Scaling Flow Matching Models for Text-To-Motion Generation](https://arxiv.org/html/2512.23464v1)

v1 §3/§5.2/T3–4、§6 和作者发布。同 0.46B 比不同数据、另比 DiT 参数规模；语义遵从和动作质量在所测人评上不是同一趋势，部分规模切片饱和或不单调。数据质量、训练预算不完全受控，身体运动和外部接触分开，不从动画结果外推出机器人控制或物理真实。

### [Agentic AI for Autonomous Defense in Software Supply Chain Security: Beyond Provenance to Vulnerability Mitigation](https://arxiv.org/html/2512.23480v1)

v1 §IV-A/IV-I、§VI-B–F 非操作证据。作者比较规则/仅 provenance 等和组件移除，移审计账本对所报检测没有直接变化；检测、处置时延、人工确认与额外 build 成本并非一项指标。模拟与 GitHub Actions/Jenkins 的有限观测不确立日志完整性、外部权限或回滚语义；不采用更强信任承诺或操作细节。[主办议程 p.47](https://www.aou.org.bh/centers/training/Documents/IEEE-ICCA25%20Conference%20Program-V2.pdf#page=47)已记 12-23 同题安排，不提供当时可回读评价正文；本项是 v1 公开技术证据，不把会议当本窗事件。

### [TV-RAG: A Temporal-aware and Semantic Entropy-Weighted Framework for Long Video Retrieval and Understanding](https://arxiv.org/html/2512.23483v1)

v1 §3.1–3.3、§4.2–4.5/T4。按时间范围筛文本证据、按语义读帧；Long-LLaVA-7B 在 Video-MME 的不同帧预算和逐项移除支持有限改善，ASR/OCR 是不同证据源。不能用文中顺序描述作严格加法归因，时间戳失准和弱转录会使收益回退；编码、转录、查询改写都计费。

### [Act2Goal: From World Model To General Goal-conditioned Policy](https://arxiv.org/html/2512.23541v1)

v1 §III–IV、T1–3。与 DP-GC 等比较，T3 在白板书写中对照固定 action chunk、不同长度和留出词；仿真以固定 seed 的成功图像为目标，实机主表是离线模仿，在线改善另算。预测画面不认证可达性，需真实反馈/重规划；生成、适配与控制闭环额外成本不由成功率表抵消。

### [Instruction-Following Evaluation of Large Vision-Language Models](https://arxiv.org/html/2512.23572v1)

v1 §3.1、§4、§5/T2 与限制。来自同批 5000 张图的版本比较指令格式、文本和视觉输入；抽检的视觉一致 95% 与格式正确 83% 显示构造噪声。特定模型和数据下，格式遵从可与一般视觉指标分离，不把局部 drop 当所有 VLM 多模态能力的退化。

### [Close the Loop: Synthesizing Infinite Tool-Use Data via Multi-Agent Role-Playing](https://arxiv.org/html/2512.23611v1)

v1 §2.2–2.3/§5，按当前能力重采、先工具核验再发推理奖励；BFCL 环次趋势、去 MCP Tree 对照及更多 SFT 样本达到相近分数的反侧分别保留。执行一致性基于模拟器和当前验证器，不授真实端点安全；生成、验证、更新成本没被统一控制。

### [BOAD: Discovering Hierarchical Software Engineering Agents via Bandit Optimization](https://arxiv.org/html/2512.23631v1)

v1 §4/§5.1–5.4/T1–3。将候选 subagent 当臂，在有限 12 项设计集用事后帮助估计调整探索，与只调主 agent、无 archive 扩展等比较。SWE-bench Live 的改进不消去跨模型失配、更多子代理反退和无独立中间核验；Verified 总 token 可上升，不能只按主 context 计费。

### [OmniAgent: Audio-Guided Active Perception Agent for Omnimodal Audio-Video Understanding](https://arxiv.org/html/2512.23646v1)

v1 §3.2–3.3/§4.1–4.4/T1–4。工具返回时间定位和模态证据，Daily-Omni 等评估与 DVD 单独用匹配 caption 模型对照。实际仍付音频处理、定位失败的再取证与额外工具调用；不将表内平均 token/延迟或工具选择等同任意视频、任务或端到端成本。 [作者项目](https://github.com/KD-TAO/OmniAgent)分别记 12-28 repo、12-30 论文、2026-03-11 代码，不反填早仓或把论文当代码开放。

### [Nested Browser-Use Learning for Agentic Information Seeking](https://arxiv.org/html/2512.23647v1)

v1 §3.1–3.2/§4.3–4.5；GPT-OSS-120B 下分开精简工具、抽取和联用，30B-A3B 的驻留曲线只看外层。需保动作句柄和可回读原文、计入子调用，弱抽取器会拖累主路径，文本 DOM 不能代任意界面。Ch75 的短返回/外置原文与条件式子调用、可回读和完整成本，已承载这项职责差。

### [Fine-Tuning LLMs with Fine-Grained Human Feedback on Text Spans](https://arxiv.org/html/2512.23693v1)

v1 §3–4/T2 与限制；人标正负 span 和原因，只围绕负侧 span 生成逐次修订，再拿相邻完整响应作偏好，不把 span 当独立奖励。与 A/B、整答重写及下采样比较，等配额 full-rewrite 的置信区间包含 0，起点并非所有都匹配。人工标注、改写和偏好评估仍计费，未验证所有长答案或更省人力。

### [HY-MT1.5 Technical Report](https://raw.githubusercontent.com/Tencent-Hunyuan/Hy-MT/7fc6b2881ff7555035acdda199d21aa8923957c4/HY_MT1_5_Technical_Report.pdf)

12-30 作者固定 PDF §2.4/§3.5/Table 4 与该日模型卡；FP8/Int4 与原 checkpoint 的翻译质量才有表证。2-bit 声明采用 offset、带偏置的对称量化和 per-channel，并无隔离消融、目标内核和当日权重；训练、打包、运行端开销不从位宽推测。Ch49 已明确 QAT 模拟、实际格式和 kernel 消费者的分界；本日记录制品边界，不将此提案写入书稿。

## 5. 缺口与下一步

无普通可执行待办。以下是隔离的外部终态保留项、定点重开条件与窗外材料。

- **历史目录外部保留。** OpenAI 主 Research、Anthropic 主 Research、Google publications、Qwen、Hunyuan 与 MiMo Blog 未得到本窗完整历史切片；旧已恢复邻接、同日可核作者发布与定点检索没有覆盖其余不可见范围。接受带日期的历史列表、RSS 或直接官方正文；仅重开相应来源。
- **arXiv 具名日期外部保留。** [日期记录](../_sources/daily-20251231/REPAIR_20261121.md)列出仍跨窗的精确身份和所需证据；没有官方日公告/合格原始档案，不将区间截进本日。VLA-Arena 已确认早期框架/制品，作者又记 12-27 paper available，但不能校验当时完整正文中是否已有 v1 的独立诊断对照，只在可回读当时正文或新增差额后重开，不按 v1 登记替早稿下结论。
- **定点早稿核验限制。** NestBrowse 的 OpenReview 同名入口需验证，未继续；只有可公开回读且可定日的同正文早稿才重开归属，不影响当前精确 arXiv v1 的局部评价。ICCA 议程的 23480 同题同作者条目不等于早正文，收到可回读的当期正文才对比防御性证据差额。
- **非本窗。** WeDLM 固定 12-29 作者稿与后到 v1 文本比对不见技术修订；PI 22414、Dream-VLX 和 DICE 的核心已早披露，不重计。73 个旧池公告落次年，HY-MT arXiv v1 与该次年批次同界；跨年 10 条下界也已窗外。不改其他日期或冻结归属。

这些保留不支持正面证据、Books、性能或安全保证，也不支持无遗漏断言。23422 的旧 503 已由精确作者 HTML/PDF 恢复，不再列访问保留。

## 6. 复核

复核者：`01a1fddd-6c6f-7852-a527-62ce98294b1f`（本日非作者）

结论：通过

[本日独立复核](../_sources/daily-20251231/REPAIR_REVIEW_20261121.md)核 14 个到期日源和具名触发、四组主题与分页停止、原件组合日期和旧池 13/73 分组；逐项核 35 个候选及证据/Books 处置，其中 4 处查实际书稿与相邻段，2 项核具体已有覆盖，29 项仅报告。负侧按范围/贡献关抽核 5 项（23212、23445、23029、23707、Qwen-Image-2512，复用三项有效旧独核），另核 4 项早公开/同证不重计（WeDLM、22414、22615、22629）、22539 日期隔离及其他具名早稿/反例。保原小时窗、原零候选快照和原 §4；安全只核防御分责，不把日期或评价缺口变成正面证据。

未全扫宽目录、重抓有效旧证据、逐像素比 PDF 或运行复现。当前 V3、引用、限定 `git diff --check` 为结构检查，不代本轮语义复核；旧 [根复核](../_sources/daily-20251231/ROOT_ADMISSION_REVIEW.md)及[局部复核](../_sources/daily-20251231/INDEPENDENT_LOCAL_REVIEW.md)只保留原证据。
