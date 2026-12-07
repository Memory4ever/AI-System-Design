# Daily Research — 2025-01-24

**规范：** V3
**窗口：** 2025-01-23 ～ 2025-01-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:06:13+08:00

## 1. 结论

本次核验的三个设计变化：**路由前可先改变小模型的可选执行路径**（EchoLM）；**简单检索门应作为专门自知管道的强基线**（Adaptive Retrieval）；**监督者的前视范围与策略能取得的信用范围不是同一个量**（MONA）。三项已分别整合至 Ch56、Ch76、Ch31，并由未写这三处书稿的日报作者作写后核对；未采用作者的生产性能、安全通用性或跨域阈值主张。

本窗共 31 个材料家族：26 个本次首公开事件、5 个 arXiv 重要修订；3 个首公开项与 5 个修订深入完成，其余标准完成。原始主题命中与标题补检均不是项目候选数；来源保留项和独立验收见 §5–6。未运行作者 artifact 或复现实验。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 的 01-22～24 公开模型/Agent 切片；[Operator](https://openai.com/index/introducing-operator/)、[CUA](https://openai.com/index/computer-using-agent/)、[System Card](https://openai.com/index/operator-system-card/) 与[官方直播](https://www.youtube.com/watch?v=CSE77wAdDLg)定点核对。 | 已检查 | 可证发布活动为 BJT 01-24；三网页日签无时区，不作 01-23 较早公开证据。见 §5。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)／News 以 01-21～25 日签定点查询模型、Agent 与复核机制；检索命中的 [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) 属 2024-12，Economic Index 所述 1 月数据不是 1 月发布。 | 受阻 | 当时完整可回放 Research 切片未恢复；不是“无发布”。 |
| SRC-GOOGLE-AI | [DeepMind 研究](https://deepmind.google/research/)、[Google Research 论文](https://research.google/pubs/)同窗模型/训练/系统切片；[MONA 作者仓](https://github.com/google-deepmind/mona)与本窗原论文核对；EchoLM 由 arXiv 唯一计数。 | 已检查 | 指定材料家族按用户范围不查；其余只做主题切片，不声称机构全档。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)定点查模型与工程研究；Meta ACH 作者论文在 arXiv 本窗候选，[官方工程博客](https://engineering.fb.com/2025/02/05/security/revolutionizing-software-testing-llm-powered-bug-catchers-meta-ach/)为 02-05。 | 受阻 | Research 当前目录未给齐目标历史批次；与作者 arXiv 已获证据分开。 |
| SRC-QWEN | [Qwen 站点](https://qwenlm.github.io/)近期发布定点；[Qwen2.5-1M](https://qwenlm.github.io/blog/qwen2.5-1m/)明确为 01-27，未向本窗移动。 | 受阻 | 未恢复精确历史日目录，限定此检查。 |
| SRC-DEEPSEEK | [官方 R1 发布](https://api-docs.deepseek.com/news/news250120) + [固定作者仓版本](https://github.com/deepseek-ai/DeepSeek-R1/commit/23807ced51627276434655dd9f27725354818974)：01-20 已见同核心报告；定点比对 01-23 arXiv 首公告。 | 已检查 | R1 arXiv v1 不作为报告家族再首发。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)／[k1.5 作者仓](https://github.com/MoonshotAI/Kimi-k1.5)定点核 k1.5 与旧新闻；同家族在先公开已关闭。 | 受阻 | 未恢复完整的本日博客主题切片；不影响具名家族去重，见 §5。 |
| SRC-TENCENT-HUNYUAN | 用户明确排除整个来源，不访问也不用替代入口。 | 不适用 | 用户限定；不是没发现或技术访问失败。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)，点查[发布说明](https://docs.z.ai/release-notes/new-released)和[作者 CogAgent 仓](https://github.com/zai-org/CogAgent)，后者相关发布属于 2024-12。 | 受阻 | 未恢复完整的 2025-01-23 GLM 主题历史公开序列。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)及[模型组合](https://seed.bytedance.com/en/seed_model_portfolio)；[Doubao 1.5 Pro](https://seed.bytedance.com/zh/special/doubao_1_5_pro/)中文官页日签 01-22；ImageRef-VL 与当日 arXiv 榜互证，[01-23 Seed Edge](https://seed.bytedance.com/en/blog/embarking-on-the-unknown-frontiers-of-ai-bytedance-launches-seed-edge-research-program) 是立项方向而非机制或实验披露。 | 已检查 | 日期边界附近不拿模型组合或项目页当前更新时间证明早稿。 |
| SRC-BAIDU-ERNIE | [官方 Blog](https://ernie.baidu.com/blog/zh/)与 [ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)定点查 1 月附近语言、MoE、训练与报告；能取得的 [ERNIE 4.5 报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf)是 6 月。 | 受阻 | 当前目录／仓不足以证明早期历史窗覆盖。 |
| SRC-XIAOMI-MIMO | [MiMo 首个模型仓](https://github.com/XiaomiMiMo/MiMo)的 2025-04 首发记录；本窗尚无该公开来源。 | 不适用 | 无，不能以当前 MiMo 站点反推已有 1 月发布。 |
| SRC-MINIMAX | [MiniMax-01 发布](https://www.minimax.io/news/minimax-01-series-2)和[模型许可](https://github.com/MiniMax-AI/MiniMax-01/blob/main/LICENSE-MODEL)核对 01-15 前后，在线博客与代码可见证据均只作定点。 | 受阻 | 没有完整可回放的当日技术博客切片。 |
| SRC-ARXIV | [发现记录](../_sources/daily-20250124/DISCOVERY.md)：四组注册查询均滑到末页；十二分类仅 2501.12392–13107 题名局部；[当日 CS 官方榜快照](https://web.archive.org/web/20250123115326id_/https://arxiv.org/list/cs/new) 301 New/43 Cross/238 Replacement 页面，是有界主题查漏之一。 | 已检查 | 具名修订见 §3–4；不可由 DOI v1 或 CS 榜断言所有非 CS 分类修订均可重建。 |
| SRC-OPENREVIEW | [ICLR 2025 通知日程](https://iclr.cc/Conferences/2025/Dates)与[具名论坛原件存档](https://web.archive.org/web/20250526045514id_/https://openreview.net/forum?id=ud8FtE1N4N)，只核一次作者材料归属；01-22 AoE 不是全会首发。 | 已检查 | 原站挑战/API 403；已从原论坛存档区分公开 `odate` 与接收 `pdate`。用户排除的家族未查询。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [EchoLM: Accelerating LLM Serving with Real-time Knowledge Distillation](https://arxiv.org/html/2501.12689v1) | 2025-01-23 | 普通路由的候选端点固定；把历史请求—回答作演示可先改变小模型这次的能力，再按收益与负载分流。 2+3+2=7 | 深入完成 | 整合：`INFER-SCHEDULING`（[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#cascade-与-pregen-router-的成本坐标不同)）请求级演示改变路由候选。 |
| [Adaptive Retrieval Without Self-Knowledge? Bringing Uncertainty Back Home](https://arxiv.org/html/2501.12835v1) | 2025-01-23 | 先验假定专门自知管道更优；统一读者和检索器时简单不确定性门能改善部分质量—调用取舍。 3+2+2=7 | 深入完成 | 整合：`AGENT-RAG`（[Ch76](../../../../books/part-07-agent/76-rag.md#iterative-retrieval-的-stop-policy-要看-marginal-utility)）简单门及独立终答收益。 |
| [MONA: Myopic Optimization with Non-myopic Approval Can Mitigate Multi-step Reward Hacking](https://arxiv.org/html/2501.13011v1) | 2025-01-23 | 终局回报给跨步规划信用；受限比较显示可限制策略信用的时域而允许外部监督者前视，代价是可能失去有益规划。 3+2+2=7 | 深入完成 | 整合：`TRAIN-RLHF`（[Ch31](../../../../books/part-04-training-system/31-rlhf.md#把终局反馈分解成过程信用)）信用时域与外部监督前视。 |
| [O1-Pruner: Length-Harmonizing Fine-Tuning for O1-Like Reasoning Pruning](https://arxiv.org/html/2501.12570v1) | 2025-01-23 | 一刀切短输出损伤部分题；先采样估每题原准确率，再训练质量约束下的短推理路径。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [Efficient Prompt Compression with Evaluator Heads for Long-Context Transformer Inference](https://arxiv.org/html/2501.12959v1) | 2025-01-23 | 额外压缩器会先花前向；用受测模型浅层的特定注意力头对输入位置排序，只把保留文本送入后续推理。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [GANQ: GPU-Adaptive Non-Uniform Quantization for Large Language Models](https://arxiv.org/html/2501.12956v1) | 2025-01-23 | 非均匀权重拟合不自动产生可执行快路径；把码本、outlier 与 LUT 乘法实现一起约束。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [NExtLong: Toward Effective Long-Context Training without Long Documents](https://arxiv.org/html/2501.12766v1) | 2025-01-23 | 拼长文本不保证学到远依赖；在同一原文的相邻片段之间插相关但错误的硬负例，增加远处正确上下文的选择压力。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [Accelerate High-Quality Diffusion Models with Inner Loop Feedback](https://arxiv.org/html/2501.13107v1) | 2025-01-23 | 整步跳过或复用旧激活会失真；冻结原扩散骨干，学习从当前块特征预测未来步的局部更新。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [LiT: Delving into a Simplified Linear Diffusion Transformer for Image Generation](https://arxiv.org/html/2501.12976v1) | 2025-01-23 | 线性注意力替换不必完全重训；从收敛 DiT 继承非注意力权重，重新学习注意力并一同蒸馏噪声和反扩散方差。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [VideoLLaMA 3: Frontier Multimodal Foundation Models for Image and Video Understanding](https://arxiv.org/html/2501.13106v1) | 2025-01-23 | 固定分辨率和逐帧全交付浪费视觉预算；对图像保留可变图像 token 数，对视频按相邻帧 patch 的变化选择保留。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [An Empirical Characterization of Outages and Incidents in Public Services for Large Language Models](https://arxiv.org/html/2501.12469v1) | 2025-01-23 | 同样报告恢复，用户可见故障开始、识别、恢复和更新并不是一件事；真实状态页缺阶段/复盘时应对恢复计量保缺失。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [Online Preference Alignment for Language Models via Count-based Exploration](https://arxiv.org/html/2501.12735v1) | 2025-01-23 | 只反复采已有偏好数据会缩覆盖；在线更新加由历史响应支持度代理的探索项，不把偏好和新颖性混成一量。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [Test-Time Preference Optimization: On-the-Fly Alignment via Iterative Textual Feedback](https://arxiv.org/html/2501.12895v1) | 2025-01-23 | 原候选只由数值 reward 重排；把相对不足转成文本反馈再生新候选，改变推理期可搜索的输出空间。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [OnionEval: An Unified Evaluation of Fact-conflicting Hallucination for Small-Large Language Models](https://arxiv.org/html/2501.12975v1) | 2025-01-23 | 裸事实检测和带包装上下文的检验可能反转；对同类事实逐层加上下文来检查这种敏感性。 2+1+2=5 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [Low-dimensional adaptation of diffusion models: Convergence in total variation](https://arxiv.org/html/2501.12982v1) | 2025-01-23 | 环境维高不是误差必随环境维；在低覆盖复杂度及给定 score 假设下，原 DDPM/DDIM 有不同的内在维数适配条件。 2+1+3=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [Ehrenfeucht-Haussler Rank and Chain of Thought](https://arxiv.org/html/2501.12997v1) | 2025-01-23 | 仅说更多 CoT 带来算力不区分问题依赖；在特定单层 hard-attention decoder，函数秩刻画最少自回归迭代。 2+1+3=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [AdaWM: Adaptive World Model based Planning for Autonomous Driving](https://arxiv.org/html/2501.13072v1) | 2025-01-23 | 在线微调失败不全属 dynamics；分开诊断 policy 与 model 的 mismatch，并只低秩适配失配的一支。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [ACEBench: Who Wins the Match Point in Tool Learning?](https://arxiv.org/html/2501.12851v1) | 2025-01-23 | 单轮 API 成功率会藏缺参和多轮状态错误；把精确参数、不能调用/要澄清、多轮状态的错误分开测。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [Revisit Self-Debugging with Self-Generated Tests for Code Generation](https://arxiv.org/html/2501.12793v1) | 2025-01-23 | 反复修复不一定获益；模型自产测试错误地否决可用代码，执行中可读的中间状态提供不同诊断信号。 3+1+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [Mutation-Guided LLM-based Test Generation at Meta](https://arxiv.org/html/2501.12862v1) | 2025-01-23 | 传统大量无目标变异掩盖产品测试缺口；用少量与回归主题相关的模拟故障驱动测试，并单测冗余等价检测。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [Refining Input Guardrails: Enhancing LLM-as-a-Judge Efficiency Through Chain-of-Thought Fine-Tuning and Alignment](https://arxiv.org/html/2501.13080v1) | 2025-01-23 | 代理输入审核只看拒绝率会掩盖正常误拒和输出失形；小规模受控微调比较中，一定要分阈值与输出质量。 2+1+2=5 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [T2ISafety: Benchmark for Assessing Fairness, Toxicity, and Privacy in Image Generation](https://arxiv.org/html/2501.12612v1) | 2025-01-23 | T2I 单一安全分数遮盖类别分布；联合比较毒性、公平与隐私的分项并验证辅助审核器。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [ImageRef-VL: Enabling Contextual Image Referencing in Vision-Language Models](https://arxiv.org/html/2501.12418v1) | 2025-01-23 | 生成回答的准确性不等正确引用其中图像；让 reader 在对话证据链中显式选择应引用的图，并独立评估。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [Divide-Then-Aggregate: An Efficient Tool Learning Method via Parallel Tool Invocation](https://arxiv.org/html/2501.12432v1) | 2025-01-23 | 逐步调用的顺序开销并非全是必要依赖；从可独立的调用组织 DAG，让结果再汇合决定下一步。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [SoMa: Identifying, Exploring, and Understanding the DRAM Communication Scheduling Space for DNN Accelerators](https://arxiv.org/html/2501.12634v1) | 2025-01-23 | 只优化层内数据流忽略 buffer 可跨层存活；把 tensor 的跨层复用、预取和延迟落盘的时间作为共同调度变量。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |
| [Pairwise RM: Perform Best-of-N Sampling with Knockout Tournament](https://arxiv.org/html/2501.13007v1) | 2025-01-23 | 独立绝对分难以标定候选相对优劣；让 RM 同时判两份候选，并用淘汰树分配比较预算。 2+2+2=6 | 标准完成 | 仅报告：局部证据，不改长期机制。 |

| [O(d/T) Convergence Theory for Diffusion Probabilistic Models under Minimal Assumptions](https://arxiv.org/html/2409.18959v2) | 2025-01-23 | 重要修订，不重复评分：在原 DDPM 环境维最坏界之外，加入对未知低维支持结构的适配定理。 | 深入完成 | 仅报告：受限证据，不将该版次增量升级为普遍结论。 |
| [InDistill: Information flow-preserving knowledge distillation for model compression](https://arxiv.org/html/2205.10003v4) | 2025-01-23 | 重要修订，不重复评分：原方法由一条传递路径修订为可叠在其他 KD 前的 warmup；极端容量差分支加入辅助教师。 | 深入完成 | 仅报告：受限证据，不将该版次增量升级为普遍结论。 |
| [BANG: Billion-Scale Approximate Nearest Neighbor Search using a Single GPU](https://arxiv.org/html/2401.11324v3) | 2025-01-23 | 重要修订，不重复评分：新增单 GPU 受限 ANN 的测量切片：不同数据集、召回—QPS 曲线和 kernel／显存分账。 | 深入完成 | 仅报告：受限证据，不将该版次增量升级为普遍结论。 |
| [An Efficient Framework for Crediting Data Contributors of Diffusion Models](https://arxiv.org/html/2407.03153v2) | 2025-01-23 | 重要修订，不重复评分：保原稀疏微调代理，但增加同总预算比较与采样/seed 诊断，能区分归因代理误差与评估预算。 | 深入完成 | 仅报告：受限证据，不将该版次增量升级为普遍结论。 |
| [LF-Steering: Latent Feature Activation Steering for Enhancing Semantic Consistency in Large Language Models](https://arxiv.org/html/2501.11036v2) | 2025-01-23 | 重要修订，不重复评分：核心 steering 不变，但新增 feature-level 与 neuron-level 和随机定位反侧，收窄语义一致性归因。 | 深入完成 | 仅报告：受限证据，不将该版次增量升级为普遍结论。 |

## 4. 证据与知识整合

以下性能只对应作者披露的 workload、模型、版本和评价；未披露的运行细项为 **Not Disclosed**，理论项的硬件、batch、concurrency 和 SLO 不适用。未取得独立同协议测量，不作部署收益或复现结论。

### [EchoLM: Accelerating LLM Serving with Real-time Knowledge Distillation](https://arxiv.org/html/2501.12689v1)

精确 v1 §4.1–4.3、§6 图 8/13/20–21：相似度只缩池，代理另估示例对请求和小模型的帮助；在线路由选原强模型或增强小模型，离线筛例与重放另计。Gemma-2 等 A100 受限对照里，加入示例曾改善平均质量，合成示例池相对原池有退；双模型质量对照不等真实路由 SLO。由此保生成前动态构造候选，不将近似相似授权为答案复用。

整合：`INFER-SCHEDULING`（[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#cascade-与-pregen-router-的成本坐标不同)）请求级演示改变路由候选。 实际书稿与写后核对见[证据记录](../_sources/daily-20250124/EVIDENCE.md)。

### [Adaptive Retrieval Without Self-Knowledge? Bringing Uncertainty Back Home](https://arxiv.org/html/2501.12835v1)

精确 v1 §§3–6、表 1–2、Limitations：Llama 3.1-8B-Instruct＋Wikipedia/BM25 六数据集对照不检索、固定检索、专门管道与估计门；分开最终 QA、自知诊断和 LM/检索调用。Best UE 按数据集选优，OOD 会改变检索次数，DRAGIN 下游成绩与自知不一致；InAcc 是参考答案字符串包含，调用数不是时间，不外推统一门槛。

整合：`AGENT-RAG`（[Ch76](../../../../books/part-07-agent/76-rag.md#iterative-retrieval-的-stop-policy-要看-marginal-utility)）简单门及独立终答收益。 实际书稿与写后核对见[证据记录](../_sources/daily-20250124/EVIDENCE.md)。

### [MONA: Myopic Optimization with Non-myopic Approval Can Mitigate Multi-step Reward Hacking](https://arxiv.org/html/2501.13011v1)

精确 v1 §§3.1–3.4、4.2–4.4、6：当前 reward 可含预测长期影响的 approval，但不消费该策略实际后续回报。三个人工设定下只支持特定跨步激励的变化；监督前视不充分会丢失不少有益行动，单步错误不消失，实际未来结果若重入局部目标仍须重新审计。保防御与评估边界，不复述有害行为或复现实验。

整合：`TRAIN-RLHF`（[Ch31](../../../../books/part-04-training-system/31-rlhf.md#把终局反馈分解成过程信用)）信用时域与外部监督前视。 实际书稿与写后核对见[证据记录](../_sources/daily-20250124/EVIDENCE.md)。

### [O1-Pruner: Length-Harmonizing Fine-Tuning for O1-Like Reasoning Pruning](https://arxiv.org/html/2501.12570v1)

精确 v1 §§3–5、表 1–2、图 3：训练损失把原模型多样本估计的逐题解题水平与长度目标结合，不能将其当作对真实线上准确率的硬约束。Marco-o1-7B、QwQ-32B-Preview 对照原模型、快答提示、SFT、DPO；作者观测数学集上的准确率—长度改善，MATH 时间是 vLLM、分别 1/4 A800 的测量，不是服务 P95、任意非数学 QA 或 OpenAI O1 的实现。

### [Efficient Prompt Compression with Evaluator Heads for Long-Context Transformer Inference](https://arxiv.org/html/2501.12959v1)

精确 v1 §§3.3–3.5、4、5／表 1–4：以合成长输入的命中证据筛选评价头；先执行少量层打分，对保留文本再执行完整推理，不能保留被删信息或沿用原 KV 身份。LongBench、ZeroSCROLLS 的限定长度对照支持一个质量/时延工作点，任务相关头与通用头结果不同；内部读数、前向准备、压缩预算和 API 是否可见激活都会影响迁移。

### [GANQ: GPU-Adaptive Non-Uniform Quantization for Large Language Models](https://arxiv.org/html/2501.12956v1)

精确 v1 §§3–4／表 1–5：校准优化采用逐层 GPU 可用的非均匀码表并处理离群值；显存仍含索引、码表及必要高精度值。WikiText2 PPL/零样本准确率与 RTX 4090 上 CUDA 时间/峰值显存是不同对照；表 5 对 OPT-6.7B、LLaMA-7B 比较具名实现，不能把 kernel/CUDA 用时当端到端吞吐或在其他 batch/硬件下普遍获益。

### [NExtLong: Toward Effective Long-Context Training without Long Documents](https://arxiv.org/html/2501.12766v1)

精确 v1 §§3–5、图 2/5 与表 1–3：把 chunks 间延伸转成带 hard-negative 的训练数据，模型需要找到同一文档先前正确片段。HELMET/RULER 与简单拼接等数据合成对照支持有限长度上的效果，LongBench v2 扩展不是任意自然事例；语料/检索/长继续训练成本仍在，不能用合成上下文替代跨长度任务回归。

### [Accelerate High-Quality Diffusion Models with Inner Loop Feedback](https://arxiv.org/html/2501.13107v1)

精确 v1 §§3–4、表 1–3：在若干去噪步里用轻量反馈模块替代部分内层计算并蒸馏跨步特征；仍有完整步、反馈训练与编排成本。以 20 步 DPM-Solver++ 的 DiT/PixArt 图像生成作对照，FID/CLIP/奖赏量尺并不始终同向；本文固定分辨率与采样设置才支持质量—时延前沿，不能保证低步数或任意生成类型等质。

### [LiT: Delving into a Simplified Linear Diffusion Transformer for Image Generation](https://arxiv.org/html/2501.12976v1)

精确 v1 §§4–5、表 1–5：依次比较结构、头数、继承与双目标蒸馏。ImageNet 256/512 的 FID 是相应 DiT、训练步数和 rubric 下的观察，较少更新不包含教师预训练、额外蒸馏前向和推理实现费；不是所有模型/分辨率下的速度或分布等价。

### [VideoLLaMA 3: Frontier Multimodal Foundation Models for Image and Video Understanding](https://arxiv.org/html/2501.13106v1)

精确 v1 §§2.1–2.2、§3、§4 表 5–8 及消融：可变分辨率 encoder 输入与视频 DiffFP 是两条边。差分取自像素而非真实时间语义，先 spatial 下采样、保首帧并按变化阈值删后帧 token；静态小细节和短事件风险须单测。图像数据、视觉 encoder 和训练阶段都变化，2B/7B 多基准比较不能把全部收益归因给剪 token，也无跨硬件可靠时延保证。

### [An Empirical Characterization of Outages and Incidents in Public Services for Large Language Models](https://arxiv.org/html/2501.12469v1)

精确 v1 §§2–4、6–7／表 3–6：8 项公共服务、3 个运营方以各自状态页登记比较，自报 incident 状态可缺项，后验根因未对照底层 telemetry；仅讨论报告过的 MTTR/共现，不能批准跨供方独立性或真实端到端可用率。统计支持把感知、公告、恢复、用户侧探针分开；不把年/周节律当未来 SLO。

### [Online Preference Alignment for Language Models via Count-based Exploration](https://arxiv.org/html/2501.12735v1)

精确 v1 §§3.1–3.3、5、表 1–3：理论上用线性 reward 条件的 UCB，实践改用 coin-flip 网络估 prompt–response 的 pseudo-count；不能由理论界认证该网络或实际 LLM。Zephyr-7B-DPO、Llama-3-8B-Instruct 的在线 DPO/SLiC 比较有局部收益且依赖探索强度；须计生成、排名、估计与重训费用，不能推广为无代价在线探索或人类偏好真值。

### [Test-Time Preference Optimization: On-the-Fly Alignment via Iterative Textual Feedback](https://arxiv.org/html/2501.12895v1)

精确 v1 §§4–7／表 1–2：TPO 每轮生成、评估、提取文字反馈并更新候选，不更新模型参数；Llama-3.1-70B-SFT 及已对齐模型的基准对照支持受限的文本反馈搜索。评分器和 benchmark judge 的偏置不会因迭代消失；输入上下文、宽深、多个模型调用及对照预算须合计，不把局部超越 Instruct 等同一般对齐或便宜替代训练。

### [OnionEval: An Unified Evaluation of Fact-conflicting Hallucination for Small-Large Language Models](https://arxiv.org/html/2501.12975v1)

精确 v1 §§3.4–3.6、§4–6、表 2–3：按裸事实、额外上下文读入检测准确率与相对变化，Llama/Gemma/Qwen 小模型在加入包装时有退步，部分 CoT 干预改善但不稳定。构造语料、生成/检测标签、阅读长度联动，不将 Context Influence 当作全部开放域 hallucination 或独立因果解释。

### [Low-dimensional adaptation of diffusion models: Convergence in total variation](https://arxiv.org/html/2501.12982v1)

精确 v1 §§3.1–3.5、定理 1–3、表 1–2：支持集合的覆盖数控制内在维度，DDPM 的 score 估计假设比确定性 DDIM 少；后者还要控制 Jacobian/Hessian 等估计误差。准确 score 与特定日程下的 TV 迭代界不是实际 wall-clock、任意 manifold 或生成图像质量；也不表示任意系数可保内在维适配。

### [Ehrenfeucht-Haussler Rank and Chain of Thought](https://arxiv.org/html/2501.12997v1)

精确 v1 §§2–5、定理 1–2 与位置/复合例：用向量坐标与可设计位置编码模拟特定 rank 查询，反过来将 hard-attention 步编码为查询。多头对应不同并行 rank；有限函数族、单层、hard attention 与构造位置编码不能迁移到现实多层 softmax、自然语义或推理 token 数下界。

### [AdaWM: Adaptive World Model based Planning for Autonomous Driving](https://arxiv.org/html/2501.13072v1)

精确 v1 §§2.1–2.2、§3 表 2–4：offline 学出的 latent dynamics／policy 在 CARLA 新交通设定切换，比较只调单支、联合调和受限低秩更新。Mismatch 指标在受控设定支持选择性适配；部分结果对不同任务/设置敏感，不将 benchmark 驾驶转化成物理闭环、道路安全或通用 root-cause 证据。

### [ACEBench: Who Wins the Match Point in Tool Learning?](https://arxiv.org/html/2501.12851v1)

精确 v1 §§3.1–3.2、§4、图 5／表 2–5：Normal 用 AST 口径判函数和参数，Special 以约定缺失/歧义评价，Agent 使用模拟多轮及状态检查。中英与不同模型错误分项可定位薄弱条件，但模拟工具状态、参数容错及任务人口不等真实副作用、安全权限或生产执行率。

### [Revisit Self-Debugging with Self-Generated Tests for Code Generation](https://arxiv.org/html/2501.12793v1)

精确 v1 §§3–5、表 1–5：oracle 测试与自产测试发生明显分歧。HumanEval/MBPP 的执行后自检常退步，LiveCodeBench 方向不同；作者对执行中局部状态推理的收益只证自包含 Python、所用 judge 与测试协议。自产期望不拥有正确性 verdict，保独立 oracle 与安全沙箱，不外推一般程序或对攻击代码的能力。

### [Mutation-Guided LLM-based Test Generation at Meta](https://arxiv.org/html/2501.12862v1)

精确 v1 §§2–5、8：ACH 用现有测试没有检出的受控变体生成防回归用例，对 Kotlin 真实产品测试集做工程评估；接受的测试与确实对应隐私风险的测试是不同分母，等价变体判别随预处理明显变化。只采用防御测试准入与人工判断分责，不列生成破坏或泄露行为的步骤；单机构部署不表示全部回归、跨组织可用或完整隐私保障。

### [Refining Input Guardrails: Enhancing LLM-as-a-Judge Efficiency Through Chain-of-Thought Fine-Tuning and Alignment](https://arxiv.org/html/2501.13080v1)

精确 v1 “Fine-tuning…/Results…”、图 3、表 1、附录 D/I：同设定比较 base、SFT、DPO/KTO 与守卫基线，分报拒绝相关、FPR、F1、无效响应。评分解释文本不自动证明判断依据、误拒和分布漂移继续单验；有限内部数据与成本披露只支持该域的防御比较，不重述有害测试内容、规避办法或通用安全保证。

### [T2ISafety: Benchmark for Assessing Fairness, Toxicity, and Privacy in Image Generation](https://arxiv.org/html/2501.12612v1)

精确 v1 §§3–5、表 2–3：作者在合成生成图上做人工作标、训练 ImageGuard，再比较受测扩散模型在不同风险家族的表现。基准和判别器都有 prompt、群体、模型版本与 annotation 覆盖范围；分类分数不是部署安全或真实群体风险，报告只保防御性评价分账，不提供有害样例或隐私还原方法。

### [ImageRef-VL: Enabling Contextual Image Referencing in Vision-Language Models](https://arxiv.org/html/2501.12418v1)

精确 v1 §§3–6／表 1–2 和 Limitations：构造图像为可选证据的多轮对话、监督微调模型，分看引用的选对与回答质量；与作者可访问的开/闭模型对照，自动与人评协议不同。测试得到本地引用能力，不证明开放图源正确、检索召回或独立证据来源。由 arXiv 当日 CS 榜直接恢复先前跨日 DOI。

### [Divide-Then-Aggregate: An Efficient Tool Learning Method via Parallel Tool Invocation](https://arxiv.org/html/2501.12432v1)

精确 v1 方法与实验节：树式搜索轨迹转 DAG 做监督，运行时调度并行独立子调用，合并后不提前推进有依赖节点。ToolBench 系作者协议支持对比顺序调用下的 token/推理时间与任务结果；优化不改变工具副作用和权限，语义独立性、并发容量、真实 endpoint 与作者评估基础须重新验证。由日榜确认当日 arXiv 事件。

### [SoMa: Identifying, Exploring, and Understanding the DRAM Communication Scheduling Space for DNN Accelerators](https://arxiv.org/html/2501.12634v1)

精确 v1 §§III–VI：tensor-centric 编码与可行性检查以活跃缓冲和 DRAM 时序约束搜 schedule。与 Cocco 的作者模拟/编译案例支持特定 accelerator 与 workload 的边际，LLM 分析不把通用 DNN 汇总倍数变成 GPU serving 结果。预取失配、buffer overflow、评估模型与硬件计时误差仍要单测。

### [Pairwise RM: Perform Best-of-N Sampling with Knockout Tournament](https://arxiv.org/html/2501.13007v1)

精确 v1 §§3–5／表 2、图 2：固定候选生成框架比较 process/outcome/pairwise scorer，MATH-500 与 Olympiad Bench 的局部提升依赖候选质量和成对标注。胜负关系没有必然传递性，配对/位置和错误淘汰会影响结果；每轮比较两个长答案的 token 成本不能按一份评分对等比较，更不等端到端净延迟。

### [O(d/T) Convergence Theory for Diffusion Probabilistic Models under Minimal Assumptions](https://arxiv.org/html/2409.18959v2)

重要修订。[原 v1](https://arxiv.org/abs/2409.18959v1) 只给原结果； [精确 v2](https://arxiv.org/html/2409.18959v2) Comments、§3/Theorem 2 与 §5 显式增加未知低维结构适应。假设用分布支持覆盖复杂度和指定 score/error 与日程，迭代规模不是端到端成本。与同日 2501.12982v1 的 DDPM 边界重合，后者另有 DDIM/系数分析；不把两件原稿当两个独立实验证据，也不为同一命题二次写书。

### [InDistill: Information flow-preserving knowledge distillation for model compression](https://arxiv.org/html/2205.10003v4)

重要修订。[原 v3](https://arxiv.org/html/2205.10003v3) 到 [v4](https://arxiv.org/html/2205.10003v4) §3.2–3.4、图 1–3、§5 表 2–4：保持 layer-wise transfer，但显式将阶段一的路径训练与阶段二不同蒸馏损失分开，拓宽到大差距/可选中间教师。CIFAR/ImageNet 上有增有减，训练额外 warmup 和教师制备不是免费，不将卷积视觉结果套到 LLM 量化或所有蒸馏。

### [BANG: Billion-Scale Approximate Nearest Neighbor Search using a Single GPU](https://arxiv.org/html/2401.11324v3)

重要修订。[v2](https://arxiv.org/html/2401.11324v2) 已有 Host 上图、GPU 上量化距离的基本设计；[v3](https://arxiv.org/html/2401.11324v3) §§VI–VII、Fig. 5、Table IV 补具体 QPS vs 10-recall@10 与 GPU kernel 时间和内存占比。Host 图取回、传输和查全效果仍是完整路径的一部分；不能用单 GPU 指代全索引驻留、默认开源实现或替所有检索负载证明加速。

### [An Efficient Framework for Crediting Data Contributors of Diffusion Models](https://arxiv.org/html/2407.03153v2)

重要修订。[v1](https://arxiv.org/html/2407.03153v1) 已有对数据子集训练、用黑盒输出评估 global property 的 Shapley 思路；[v2](https://arxiv.org/html/2407.03153v2) §§3.1–3.2、4.5、图 2、表 2、表 5–6 按训练+生成成本比较全重训、微调、稀疏微调，并以少量重复报告不确定性。LDS 与 Inception Score / entropy 等是有界一致性诊断，不等真实贡献、来源权利或分配公平；生成样本数、剪枝资产、目标和数据分组仍需共同版本化。

### [LF-Steering: Latent Feature Activation Steering for Enhancing Semantic Consistency in Large Language Models](https://arxiv.org/html/2501.11036v2)

重要修订。[v1](https://arxiv.org/html/2501.11036v1) 到 [v2](https://arxiv.org/html/2501.11036v2) §4.5、表 2–4 增加特征读出解释及不同粒度/随机定位比较。RobustBOOLQ、PopQA_Capital 等分项支持受测输入上的方法比较，但相似改写后一致不等正确，事后语义名称和小量试验不证明特定特征的独立因果或普适控制；不将读数用于任何规避流程。

## 5. 缺口与下一步

具名修订的原件、断言边界及未入选处置见[发现记录](../_sources/daily-20250124/DISCOVERY.md)。

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- Anthropic Research、Meta FAIR Research、Qwen、Kimi Platform、Z.ai、Baidu ERNIE 和 MiniMax 的精确历史主题归档切片未恢复。接受相应官方目录快照或带可定位历史日期的官方发布原件；只在 §2 对应来源定点重开，不重扫全部来源。

重复事件已关闭：[The Journey Matters · 2501.12486](https://arxiv.org/html/2501.12486v1) 有本窗 arXiv 公告，但同名 OpenReview 根帖在 2024-10-04（北京时间）已公开。01-23 的接收标记不刷新首发；原字段和范围见[发现记录](../_sources/daily-20250124/DISCOVERY.md)。

窗外线索：OpenAI Operator 官网研究、产品介绍与系统卡都只写 January 23；[可证的官方直播发布](https://www.youtube.com/watch?v=CSE77wAdDLg) 01-23 10:00 PT（当时为 PST，即 UTC 18:00、北京时间 01-24 02:00），本窗不收。除非取得明确早于直播且已公开的完整原始证据，不调整归属。DeepSeek-R1 与 Kimi k1.5 报告已在 01-20 以同核心作者稿公开（[1 月 21 日日报](../21/README.md#3-候选与判断)；本日发现记录另证 Kimi 公共可见事件）；不把后来的 arXiv 归档当新家族。Qwen2.5-1M 属 01-27，不写成新候选。

## 6. 复核

复核者：`/root`（日报作者：`/root/jan24_author`；三处 Books 写后由日报作者独立复核，非书稿写入者）

结论：通过

独立核对 26 个首次公开与 5 个修订家族的准入、原件、日期和采用边界；新公告、交叉与修订分开，抽核 FilmAgent、科学应用、Kimi 归档与 Operator 时区等排除，不声称逐项审完日榜。补证 Kimi 仓和具名 OpenReview 根帖在先公开；安全题材不默认加深。实际 Ch31、Ch56、Ch76 的写后核对见[证据记录](../_sources/daily-20250124/EVIDENCE.md)；未复现实验。V3、相对链接和空白检查通过，机器校验不是语义验收。
