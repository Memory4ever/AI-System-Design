# 2025-01-23 Daily：发现、日期与筛选依据

- 执行：2026-12-02T11:50:58+08:00 起；唯一窗口为北京时间 2025-01-22，`[2025-01-21T16:00:00Z, 2025-01-22T16:00:00Z)`。
- 不用其他日报或周报反推。仅合并同一材料家族的论文、公告与 artifact；版本、历史公开时间和证据权限分别处理。仅检查每日源及有具体触发的按需入口。

## 首批准入校准（PRE）

| 项 | 原始入口与日期 | 读到哪里、准入依据 | 初判 |
| --- | --- | --- | --- |
| Doubao-1.5-pro 技术说明 | [Seed 中文发布原件](https://seed.bytedance.com/zh/special/doubao_1_5_pro/) 页首 `2025.01.22`；[官方组合目录](https://seed.bytedance.com/en/seed_model_portfolio) 交叉确认同一版 | 读语言模型部分的完整技术说明：单看激活参数不能解释线上成本 → 作者按 prefill/decode × attention/FFN 的瓶颈安排硬件、流水与数值路径 → 候选命题是分阶段选择执行策略，不是模型榜单、普适降本或后来 Seed1.5-VL 的方法。原件未披露生产配置，证据限为作者报告的设计案例。 | 拟入；`INFER-PD-DISAGGREGATION`，2+2+2=6 |
| T1: Advancing Language Model Reasoning through Reinforcement Learning and Inference Scaling | [THUDM 作者 README](https://github.com/THUDM/T1/blob/main/README.md) 公告 `[2025/01/22]` 发布论文和 SFT 数据，权重与 RL 数据仍待发布；[arXiv v1 原件](https://arxiv.org/html/2501.11651v1) | 读 README 引言和 v1 摘要：用单一 rollout 答案与单一预算评价时无法分清学到的探索、推理预算及筛选作用 → 作者在预热轨迹里示范试错和自验证，随后用 RL，并比较不同推理生成与聚合策略 → 同一模型需把训练阶段与推理聚合预算拆开检验。评分不把成熟的 RL/CoT 原理算作本作新增。 | 拟入；`TRAIN-RLHF`，2+2+2=6 |
| Doubao Realtime Voice | [Seed 作者技术页](https://seed.bytedance.com/en/realtime_voice)，页首 `January 20, 2025` | 端到端语音理解与生成已有专门作者正文。1/22 发布页再次概述同一 Speech2Speech 路线并不提供新的独立语音事件；本日不重列，不把语音效果计入稀疏服务证据。 | 代表性排除：同核心旧事件 |
| Seed Edge 计划 | [Seed 作者博客](https://seed.bytedance.com/en/blog/embarking-on-the-unknown-frontiers-of-ai-bytedance-launches-seed-edge-research-program)，页首 `2025-01-23` | 研究计划列探索方向，不是本窗具体机制结果。 | 代表性排除：窗外且无当日技术增量 |

T1 的归属取作者公告中的论文发布，公告也链接 SFT 数据。[SFT 提交历史](https://huggingface.co/api/datasets/zai-org/T1/commits/main) 精确 `9024aef74c3194a767abc263e98998288ec3fc9d` 上传 `sft.jsonl` 为 `2025-01-20T18:13:28.000Z`，北京 1/21，提交历史并非公开可见性日志；不以公告当该数据首次可见证据。RL 数据为 3/02 后续提交。也不把 [精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2501.11651) 的登记时刻改叫 arXiv 发布时刻。原字段为 v1 `Submitted 2025-01-20T18:33:33Z`、v1 `Updated 2025-01-22T02:32:07Z`、`registered 2025-01-22T05:04:10.000Z`、`arxiv.content/findable`。按 [2025 年适用的 arXiv 说明](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，普通排程的最早界横跨北京时间 1/21 与登记所在 1/22；作者公告证明实际纳入的发布事件，不补造该预印本公告日。

## 后续准入与同家族检查（批次 B）

| 项 | 精确原件与首发证据 | 原约束 → 可核新增 → 设计选择 | 初判 |
| --- | --- | --- | --- |
| Trading Inference-Time Compute for Adversarial Robustness | [OpenAI 1/22 研究发布](https://openai.com/index/trading-inference-time-compute-for-adversarial-robustness/)，[发布期作者 PDF](https://cdn.openai.com/papers/trading-inference-time-compute-for-adversarial-robustness-20250121_1.pdf)；[后置 arXiv 记录](https://arxiv.org/abs/2501.18841v1) v1 Submitted `2025-01-31T01:20:44Z`，不取代官网发布 | 一般模型质量对推理预算的变化不能当作安全证据 → 作者对固定模型在多个预算下观察到某些防御指标改善，但也有无改善的反例 → 可将推理预算作为一项实验防御手段，不当权限判断或鲁棒保证。只取防御评价，不采用复现或进攻细节。 | 拟入；`PLATFORM-SECURITY`，2+2+2=6，安全约束反证加读必要限制 |
| Glinthawk: A Two-Tiered Architecture for High-Throughput LLM Inference | [2501.11779v1](https://arxiv.org/abs/2501.11779v1)；原始日期字段见下表 | 常规共置把批量收益绑在每请求 KV 的 HBM 驻留 → 保持权重密集算子在加速卡，把计算 attention 的 tier 和 KV 居留一并切分 → 离线负载可以用逐层激活通信费用交换更大的 batch，不把这种切分叫 P/D。 | 拟入；`INFER-PD-DISAGGREGATION`，2+2+3=7 |
| AdaServe: SLO-Customized LLM Serving with Fine-Grained Speculative Decoding | [2501.12162v1](https://arxiv.org/abs/2501.12162v1)；原始日期字段见下表 | 统一 token 预算不能分配多种延迟目标 → 从候选树动态选进入验证的 token，使每个请求的目标与共享验证预算共同参与 → speculative work 是调度资源，不仅由全局 draft length 决定。 | 拟入；`INFER-SCHEDULING`，2+2+3=7 |
| Parameters vs FLOPs: Scaling Laws for Optimal Sparsity for Mixture-of-Experts Language Models | [2501.12370v1](https://arxiv.org/abs/2501.12370v1)；原始日期字段见下表 | 单用活跃参数或总参数解释 MoE 能力都不充分 → isoFLOP 实验把规模和 sparsity 同时变化、定量检验约束不同最优点不同 → 训练设计需要联合选择容量与稀疏比例，不把该 fit 当线上的固定比率。 | 拟入；`MODEL-MOE`，2+2+2=6 |
| Optimizing Pretraining Data Mixtures with LLM-Estimated Utility | [2501.11747v1](https://arxiv.org/abs/2501.11747v1)；原始日期字段见下表 | 人工按域分配比例很难迁移到不同数据和计算预算 → 作者用 token 数启发式作强基线，再比较小规模消融效用和 LLM 预估效用 → 可以把代价不同的估计方法视为混合配方实验提案，不取代重训检验。 | 拟入；`TRAIN-DATA`，2+2+2=6 |
| UI-TARS | [Seed 1/21 作者正文目录及完整摘要](https://seed.bytedance.com/en/public_papers/ui-tars-pioneering-automated-gui-interaction-with-native-agents)；[同一核心 arXiv v1](https://arxiv.org/abs/2501.12326v1) | 已含端到端感知、统一动作、迭代轨迹；arXiv 这一版不是首次发布不同核心，不能把 arXiv 的 1/22 公告重新计入。 | 已排除：窗外同家族 |
| Demons in the Detail | [Qwen 1/21 原文](https://qwenlm.github.io/blog/global-load-balance/) 的 `datePublished=2025-01-21T00:00:03+08:00`；[2501.11873v1](https://arxiv.org/abs/2501.11873v1) | 作者先公开把 LBL 的均衡人口从 micro 扩到全批、合并选择计数且不交换所有 logits。1/22 arXiv 是该机制归档，并非新的修订/设计变更；§3 对梯度累积的近似是这一家族证据，非新家族。 | 已排除：窗外同家族 |

### arXiv：明确日期与不足

北京时间 1/22 对应通常的 Tuesday 20:00 America/New_York 公告，即 `2025-01-22T01:00:00Z`。对应 1/20 14:00 ET 至 1/21 14:00 ET 的提交。从 [当年版公告和发号规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 取最早界；同精确 DOI 由 `arxiv.content` 登记且 `findable` 的 `registered` 是最晚界。两侧都是 `2025-01-22` 北京自然日才可采用；下面均为同家族各自实际字段，不用登记当精确公告时刻。

| 精确 v1 | v1 Submitted (UTC) | 同 DOI registered (UTC) | 范围 |
| --- | --- | --- | --- |
| [Glinthawk](https://arxiv.org/abs/2501.11779v1) / [DOI 记录](https://api.datacite.org/dois/10.48550/arxiv.2501.11779) | `2025-01-20T23:10:13Z` | `2025-01-22T05:07:20.000Z` | 北京 1/22 |
| [AdaServe](https://arxiv.org/abs/2501.12162v1) / [DOI 记录](https://api.datacite.org/dois/10.48550/arxiv.2501.12162) | `2025-01-21T14:15:01Z` | `2025-01-22T05:16:50.000Z` | 北京 1/22 |
| [Parameters vs FLOPs](https://arxiv.org/abs/2501.12370v1) / [DOI 记录](https://api.datacite.org/dois/10.48550/arxiv.2501.12370) | `2025-01-21T18:51:15Z` | `2025-01-22T05:22:01.000Z` | 北京 1/22 |
| [Optimizing Pretraining Data Mixtures](https://arxiv.org/abs/2501.11747v1) / [DOI 记录](https://api.datacite.org/dois/10.48550/arxiv.2501.11747) | `2025-01-20T21:10:22Z` | `2025-01-22T05:06:32.000Z` | 北京 1/22 |
| [Demons in the Detail](https://arxiv.org/abs/2501.11873v1) / [DOI 记录](https://api.datacite.org/dois/10.48550/arxiv.2501.11873) | `2025-01-21T04:04:39Z` | `2025-01-22T05:09:38.000Z` | 北京 1/22 arXiv；作者事件已在先 |
| [UI-TARS](https://arxiv.org/abs/2501.12326v1) / [DOI 记录](https://api.datacite.org/dois/10.48550/arxiv.2501.12326) | `2025-01-21T17:48:10Z` | `2025-01-22T05:20:56.000Z` | 北京 1/22 arXiv；作者事件已在先 |
| [MONA](https://arxiv.org/abs/2501.13011v1) / [DOI 记录](https://api.datacite.org/dois/10.48550/arxiv.2501.13011) | `2025-01-22T16:53:08Z` | `2025-01-23T02:45:25.000Z` | 北京 1/23；[DeepMind 1/22 目录](https://deepmind.google/research/publications/148850/) 只提供摘要并指回 arXiv，未证明同窗已有公开正文 |

`2501.12162` 当前 arXiv 有 v2（2025-05-17），而 v1 仍由原 ID 正式提供、没有撤回标记；不把 v2 数字带回 1 月。Glinthawk 当前正文改标题为 Offline LLM Inference，此处同样只采用 v1 的 High-Throughput 文本。

## arXiv 批次 C：主线主题的补检

以下题摘读完整，落窗包络上限均来自同精确 DOI 的 `arxiv.content/findable`，下限按上面的 当年公告规则与 exact v1 Submitted 都是 `2025-01-22T01:00:00Z`，没有把后版替换成本窗原文。

| 项 | v1 Submitted / registered (UTC) | 题摘后的准入命题 |
| --- | --- | --- |
| [Characterization of GPU TEE Overheads in Distributed Data Parallel ML Training](https://arxiv.org/abs/2501.11771v1) | `2025-01-20T22:23:50Z` / [`2025-01-22T05:07:08.000Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.11771) | 机密计算验收不能只测算子 → 在实际 GPU TEE DDP 训练分解 ring collective 与非训练通信基线，试图定位端到端开销 → 要在 confidential 路径下重新测整步通信，不把可信执行做零开销开关。6，`PLATFORM-SECURITY`，只防御测量。 |
| [From Drafts to Answers: Unlocking LLM Potential via Aggregation Fine-Tuning](https://arxiv.org/abs/2501.11877v1) | `2025-01-21T04:11:59Z` / [`2025-01-22T05:09:44.000Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.11877) | 选现成候选不能综合多个解 → 把已有草稿集到替代答案的映射做成 SFT，推理时用训练过的聚合器而非仅 rerank → 比较宽生成或重复聚合时需结算草稿与聚合各自成本。6，`TRAIN-SFT`。 |
| [Improving Influence-based Instruction Tuning Data Selection for Balanced Learning of Diverse Capabilities](https://arxiv.org/abs/2501.12147v1) | `2025-01-21T14:00:43Z` / [`2025-01-22T05:16:27.000Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.12147) | 直接比较各任务 influence score 隐含同标尺 → 识别跨能力的分值偏差并做数据筛选分配 → 改用能力内比较/配额与独立多任务验收，不由单 influence 排序决定混合训练。6，`TRAIN-DATA`。 |
| [EmbodiedEval](https://arxiv.org/abs/2501.11858v1) | `2025-01-21T03:22:10Z` / [`2025-01-22T05:09:16.000Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.11858) | 静态图文答对不表明与环境交互成功 → 在 3D 仿真由动作结果重定观察和评价，比较任务类别和故障 → 按闭环执行而非只按感知问答评估具身模型，不用模拟指标取代实物安全。6，`MULTIMODAL-EMBODIED-VLA`。 |
| [InternVideo2.5](https://arxiv.org/abs/2501.12386v1) | `2025-01-21T18:59:00Z` / [`2025-01-22T05:22:26.000Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.12386) | 将所有视频帧同权进语言上下文会漏长程或压坏局部细节 → 长度相关采样、层级视觉 token 压缩及分开的精细感知偏好训练 → 长视频设计可分别测 token 预算与空间感知精度的代价。6，`MULTIMODAL-REPRESENTATION`；[作者项目](https://github.com/OpenGVLab/InternVideo/blob/main/InternVideo2.5/README.md) 的 1/23 权重上线是不同事件，不回填。 |
| [VARGPT](https://arxiv.org/abs/2501.12327v1) | `2025-01-21T17:50:43Z` / [`2025-01-22T05:20:58.000Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.12327) | 同一个控制模型不要求视觉与语言用同一生成粒度 → 在同一语言主干下区分理解用 next-token 与图像生成用 next-scale，探索两种路径的训练隔离 → 有理由按模态做因子分解与分别评估，不以统一接口证明同一解码机制。5，`MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| [DiffDoctor](https://arxiv.org/abs/2501.12382v1) | `2025-01-21T18:56:41Z` / [`2025-01-22T05:22:20.000Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.12382) | 对合成图像的全图分数无法定位伪影责任 → 用标注局部伪影的检测器形成细粒度反馈，约束扩散模型优化 → 比较局部质量信号和全局质量不能用同一检测器的自评分取代独立评价。5，`MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| [Mobile-Agent-E](https://arxiv.org/abs/2501.11733v1) | `2025-01-20T20:35:46Z` / [`2025-01-22T05:06:12.000Z`](https://api.datacite.org/dois/10.48550/arxiv.2501.11733) | 每遇任务从原子 UI 动作重做会增加繁琐步骤 → 由经验派生跨任务 Tips 和可复用 action shortcuts，再按现场状态使用 → 经验复用须验证动作先决条件、保留失败回退，不能只比较 agent 角色分法。6，`AGENT-MEMORY`。 |

### 代表性排除与关闭

- [ArxEval `2501.10483`](https://arxiv.org/abs/2501.10483v1)：标题明确是科学文献领域基准，不改变通用检索、生成或评估机制；AI for Science 暂缓范围。未为排除硬补精确公告日。
- [InsQABench `2501.10943`](https://arxiv.org/abs/2501.10943v1)：区分事实类和专业知识的中文保险问答基准，行业用途明确；不据数据条目扩张到通用检索/基础设施设计。
- [A Survey of World Models for Autonomous Driving `2501.11260`](https://arxiv.org/abs/2501.11260v1)：读完整摘要，为结构化场景综述，汇编已有效果/挑战，未给新的 action-conditioned 转移机制、可比较实验或纠错。其范围不是通用 world model 的全面排除。
- [Episodic memory in AI agents poses risks that should be studied and mitigated `2501.11739`](https://arxiv.org/abs/2501.11739v1)：现实风险主张值得追踪，v1 为风险分类与研究议程，缺对照、实际执行内生机制或带证安全边界。按防御架构边界读，不采用进攻与复现；抽检本项不代表给安全保证。当前 v2 第二天提交，不把版本号当本窗修订成果。
- [GLAM `2501.11949`](https://arxiv.org/abs/2501.11949v1)：该小模型论文在 world model 主线内，完整摘要具体是全局/局部变化 Mamba 双路径；对“更好理解变化”主张，题摘之外查方法线索和对照，需证非只是并联结构/容量差。暂无足够具名控制支持改变 world-model 机制边界，不依据 Atari 平均分自动纳入。
- VARGPT 已在 [证据 C](./EVIDENCE.md#vargpt-改判没有隔离-next-scale-粒度的增量) 根据 v1 §5.2/§7.1 改判：没有隔离视觉解码粒度的对照，组件组合有工程实例但不足以支持拟采用的机制增量；不是因为分数或审阅成本减池。
- [Parfait 作者公告](https://research.google/blog/parfait-enabling-private-ai-with-research-tools/) 确属 1/22。读「journey」「repositories」「in action」：新 GitHub 组织汇聚 typed federated language、执行框架、secure aggregation、DP、机密计算等已有分层；原文的案例链接回既有 TFF/机密联邦白皮书等，不把开新组织、既有部署和公开已有可组合工具当新的可比较隐私保证或训练架构。没有核出本窗独立技术增量，不扩展该组织全仓库历史。
- [DeepMind 视觉形状/纹理论文](https://deepmind.google/research/publications/83299/) 是 1/22 ICLR 目录项，目录指向 `iVMcYxTiVM`；作者组的 [2024 版本](https://www.keuper-labs.org/research/2024-are-vision-language-models-texture-or-shape-biased-and-can-we-steer-them/) 已公开论文与对照、同核心问题及使用语言调整线索。不是 1/22 首次发现；没有从通知日期推定实质修订。只点名核该允许的家族。
- [MONA 作者组技术发布](https://gdmalignment.substack.com/p/mona-a-method-for-addressing-multi-step-reward-hacking) 页面 `datePublished=2025-01-23T14:06:07+00:00`，同原 v1 公告皆为北京时间 1/23。Google 1/22 目录只摘要/同预印本链接，不当更早全文发布。

## 来源查询与停止位置

执行顺序沿每日注册表；批次题摘/证据与发布原件可并行。下表是实际日期跳转与停止依据，不把站点或搜索结果首页当全历史存档。检索型使用官方域限定、技术主线语义和 1/22 邻近日期/版本作为定点去重，停止后未继续追整站。

| 来源 | 实际入口、词项和停止点 |
| --- | --- |
| `SRC-OPENAI` | [Research o1](https://openai.com/research/index/?tags=o1) 的 1/22 记录及官方域 `January 22 2025 research model`，定点前后 [1/21 Stargate](https://openai.com/index/announcing-the-stargate-project/)（投资计划，非实验或新训练部署机制）、[1/23 Operator](https://openai.com/index/introducing-operator/)；用当日发布与作者 PDF，不以晚 arXiv 移日。 |
| `SRC-ANTHROPIC` | [Research](https://www.anthropic.com/research)、[Newsroom](https://www.anthropic.com/news?subjects=alignment) 的 historical 命中以及官方域 `January 22 2025 research model citations`；在 1/13 certification 与 1/23 Citations 日期边界停，不全站扫产品新闻。 |
| `SRC-GOOGLE-AI` | [DeepMind Publications p.3](https://deepmind.google/research/publications/page/3/) 的 1/17–2/02 段及 [Google Research 一月档](https://research.google/blog/2025/01/) 的模型/推理/隐私主线；停止于这两切片和具名原件（MONA、形状/纹理、Parfait、1/23 Chain of Agents）。指定例外家族不做访问或补搜。 |
| `SRC-META-AI` | [Research](https://ai.meta.com/research/) 当前只返回现有模型入口，定点查官方站 `Jan 22 2025 FAIR research training` 和当年主题关键词，不扫新代模型页；Meta AI [合著 v1](https://arxiv.org/html/2501.11747v1) 回到 arXiv 同家族去重。 |
| `SRC-QWEN` | [Qwen Blog](https://qwenlm.github.io/blog/) 加官方域 `January 22 2025 Qwen`, `global load balance`, `Qwen2.5-1M`, `Qwen2.5 VL`；核 1/21 load balance `datePublished`，[1/26 VL](https://qwenlm.github.io/blog/qwen2.5-vl/)、[1/27 1M](https://qwenlm.github.io/blog/qwen2.5-1m/) 截止。 |
| `SRC-DEEPSEEK` | [官方新闻](https://deepseek.com/en/news/deepseek-r1/) 与 [API 更新](https://api-docs.deepseek.com/zh-cn/updates/) 1/20 R1 到后续版本的近窗空档；[arXiv 2501.12948v1](https://arxiv.org/abs/2501.12948v1) exact `Submitted 2025-01-22T15:19:35Z` 至 [DOI](https://api.datacite.org/dois/10.48550/arXiv.2501.12948) `registered 2025-01-23T02:43:51.000Z` 最早界为 1/23，官宣与 arXiv 不重列。 |
| `SRC-MOONSHOT` | [API Blog](https://platform.kimi.com/blog) 可见 2025-02-17 与 2024-09-02 跨越本窗；[官方研究组合](https://www.kimi.com/en/blog/) Kimi K1.5 technical report 卡为 `2025-01-20`、直链[作者公开仓库](https://github.com/MoonshotAI/Kimi-k1.5)，同核心长上下文 RL/partial rollout 早已公开。[v1 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.12599) `Submitted 2025-01-22T02:48:14Z`、`registered 2025-01-23T02:35:04.000Z`，不回填。 |
| `SRC-TENCENT-HUNYUAN` | 明确排除访问、查找和替代，不是零命中。 |
| `SRC-ZAI` | [官方 Research](https://www.zhipuai.cn/zh/research) 和 [发布说明](https://docs.z.ai/release-notes/new-released) 当前露出的近源列表并不含 2025-01-22，用具体 `2025/01/22 T1` 作者项目、精确 v1 与 HF commits，停在本事件。 |
| `SRC-BYTEDANCE-SEED` | [论文目录](https://seed.bytedance.com/en/public_papers)、[产品目录](https://seed.bytedance.com/en/seed_model_portfolio) 及官方域 `Doubao 1.5 Pro January 22`, `UI-TARS January 21`, `Seed Thinking technical report` 定点；1/20 语音、1/21 UI-TARS、1/22 科技原件、1/23 Seed Edge，后续 4 月技术报告/5 月 VL 是窗外版本边界。 |
| `SRC-BAIDU-ERNIE` | [中文技术博客](https://ernie.baidu.com/blog/zh/) 可见内容偏近期；同官网仓库与官方域 `January 22 2025 ERNIE technical model release`，精确可核材料为 [6 月 ERNIE 4.5](https://ernie.baidu.com/blog/posts/ernie4.5/)；不能用站点现有页替代 1 月原件。 |
| `SRC-XIAOMI-MIMO` | [官方站](https://mimo.xiaomi.com/)、[MiMo-7B 首代工程](https://github.com/XiaomiMiMo/MiMo) 与 Xiaomi [首代文字](https://ir.mi.com/static-files/5aeb45ab-13ba-49aa-b57d-850b73472b58#page=5) 同指向发布轨迹在本窗以后，停止在首代身份，不查别的 Xiaomi 项目。 |
| `SRC-MINIMAX` | [官方 Blog](https://www.minimax.io/blog) 与 1 月官方域 `MiniMax-01 January 2025 release`，核 [MiniMax-01 许可](https://github.com/MiniMax-AI/MiniMax-01/blob/main/LICENSE-MODEL) 的 `15 January 2025`；后代系列不回填。 |
| `SRC-OPENREVIEW` | [ICLR AoE 日历](https://iclr.cc/Conferences/2025/Dates) 与 [作者通知规则](https://iclr.cc/Conferences/2025/CallForPapers) 只核 2025 批次日期，1/22 AoE 末为 1/23 UTC 11:59，通知也不等首次公开；只对已出现的允许具名旧 VLM 条目查重，不按 ICLR 分类全站扫。 |

### arXiv 查询、补检和停止

1. [DataCite 登记切片](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2501.%2A+AND+registered%3A%5B2025-01-21T16%3A00%3A00Z+TO+2025-01-22T16%3A00%3A00Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)，页大小 1000、page 1/2/3 响应 `total=2033,totalPages=3`，返回 1000/1000/33，停止于页 3。抽取 subject 里的十二分类、标题和 v1 Submitted，逐候选另开 `/dois/10.48550/arxiv.<精确ID>`核登记方/状态/版本。**2033 是跨学科登记行，不是当日公开论文或候选数**。
2. Topic slice 使用大模型/transformer、post-training/reflection/SFT、MoE、inference/SLO/GPU/communication、kernel/accelerator、VLM/diffusion/world model/VLA、Agent/memory/RAG 等同义词或题意。术语只用于找标题，阅读完整相关题摘后判断。并行对 arXiv [cs.CL 月榜](https://arxiv.org/list/cs.CL/2025-01?skip=0&show=2000) 等同一 `https://arxiv.org/list/cs.<cat>/2025-01?skip=0&show=2000` 的 12 类作批次 `2501.10300`–`2501.12388` 近邻标题补检。以 `/abs/` ID 跨类去重，剔除只含领域应用、通用控制、普通推荐、通用编译和科学用途线索，不生成逐项待审的大队列。
3. 真实分页：`LG/AI/CV` 首批各 2,000，续页 `skip=2000&show=2000` 分别 1,097/534/116（AI/CV 第二页未见批次近邻标题，LG 第二页仍有，已补）；其余 `CL/DC/RO/AR/PL/OS/PF/IR/MA` 一页全部 1361/272/506/119/75/22/48/276/140 个**月份标题条目**。停止在上述窄主题与 ID 段，未读出窗口的标题/正文；月份列表不是日公告。确切日期路由 `/list/cs.CL/2025-01-22` 未给可用日目录。
4. 初筛读 exact v1 摘要，定点看当前正式记录的版本/撤回/修订说明，必要时读同家族作者发布。范围外标题不逐点恢复日期。普通修订日期不是公开修订内容的证据。取证仅限项目机制或防御评价；不研究攻击实现、复现或自动化利用。其中 Mobile-Agent-E 的 [作者工程总表](https://github.com/X-PLUG/MobileAgent) 指向同一预印本，未给 1/22 前可独立核验的该版技术正文发布日期；第三方将提交日标为论文日期不改变归属。InternVideo2.5 的 1/23 权重与 v1 公告分别处理，不读后来全文回写。

### 假日跨界的定点恢复（批次 D）

初始排程跨日：已核当年版 arXiv 规则及日路由，查 arXiv Status、Cornell arXiv Blog/公告的 `Jan 20 2025 / MLK / mailing / deferral`，只找到别年说明。下表 v1 提交在普通星期二 cutoff 区段前，官方规则 + DOI 本身日期区间跨日，不曾把同簇登记当公告。

随后恢复 [arXiv 原始 `cs/new` 当日页面快照](https://web.archive.org/web/20250122115131id_/https://arxiv.org/list/cs/new)，快照时刻 `2025-01-22T11:51:31Z`，页首 `Showing new listings for Wednesday, 22 January 2025`；三段 `New submissions (showing 903 of 903 entries)`、`Cross submissions (showing 107 of 107 entries)`、`Replacement submissions (showing 556 of 556 entries)`。仅对下表 7 个既有 ID 及 T1/UI-TARS 作 anchor exact match；每个均在 `New submissions` 而非 Cross/Replacement。快照中公开日和实际快照时间均与北京 1/22 一致，解除这些具名项的日期缺口，并给 T1 的当日同家族 arXiv 公开独立佐证；不从未逐篇审阅的榜单数量导出覆盖全学科。

| 精确 v1 | v1 Submitted (UTC) | registered (UTC)，`arxiv.content/findable` | 日期恢复后的 PRE 准入命题 |
| --- | --- | --- | --- |
| [JSONSchemaBench](https://arxiv.org/abs/2501.10868v1) | `2025-01-18T20:26:00Z` | [2025-01-22T04:44:18.000Z](https://api.datacite.org/dois/10.48550/arxiv.2501.10868) | 单条 JSON 成功不代表引擎支持 schema → 逐特性测试 suite 校验接受和真实约束、分离解码效率及质量 → runtime 的 schema 覆盖要单验；拟 6，`INFER-SGLANG`。 |
| [FSMoE](https://arxiv.org/abs/2501.10714v1) | `2025-01-18T10:14:37Z` | [2025-01-22T04:40:27.000Z](https://api.datacite.org/dois/10.48550/arxiv.2501.10714) | 单一并行分块不能匹配 MoE 路由/密度与节点拓扑 → 节点内/节点间与 expert compute 共调度并对反向另定分片 → 分条件 profile/排程；拟 6，`TRAIN-DISTRIBUTED-TRAINING`。 |
| [Ditto](https://arxiv.org/abs/2501.11211v1) | `2025-01-20T01:03:50Z` | [2025-01-22T04:52:41.000Z](https://api.datacite.org/dois/10.48550/arxiv.2501.11211) | 量化扩散每步执行全精度激活的路径 → 邻步变化可较窄，专用执行器用差分和残余存储 → 重新评价精度和存储条件；拟 6，`MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| [Learn-by-interact](https://arxiv.org/abs/2501.10893v1) | `2025-01-18T22:34:41Z` | [2025-01-22T04:44:54.000Z](https://api.datacite.org/dois/10.48550/arxiv.2501.10893) | 先写指令可能无能完成的交互轨迹 → 先采实际轨迹再反构任务，用于训练/ICL → 分离环境可实现与覆盖；拟 6，`TRAIN-DATA`。 |
| [Alternative Annotator Test](https://arxiv.org/abs/2501.10970v1) | `2025-01-19T07:09:11Z` | [2025-01-22T04:46:47.000Z](https://api.datacite.org/dois/10.48550/arxiv.2501.10970) | 人际本有分歧，不能用模型对单标签一致性批准替人 → 用人与模拟替换的可比统计试验 → 仅对同标注协议验证；拟 6，`PLATFORM-EVALUATION-SYSTEM`。 |
| [Agent-R](https://arxiv.org/abs/2501.11425v1) | `2025-01-20T11:46:04Z` | [2025-01-22T04:58:17.000Z](https://api.datacite.org/dois/10.48550/arxiv.2501.11425) | 专家成功轨迹不教会失败后恢复 → MCTS 产生错误路径与纠正的结构化训练轨迹 → 用可纠正路径而非提示反思衡量；拟 6，`AGENT-REFLECTION`。 |
表内六项日期已经恢复，不再因 MLK 休刊原件缺失而留终态保留项。另有由 arXiv 通用题目检索偶然带出的 `2501.10967`，发现作者机构为本次受限源后立即停止，不采候选、内容或归属结论，不进一步核查。精确早公开证据如到达，只重开受影响且可检查的家族。

## 具名差分：Zep 的 1/22 作者原件

从 1/27 arXiv New 中 `2501.13956v1` 提供的同家族信号，只定点补 [1/22 作者原发布](https://web.archive.org/web/20250122135332id_/https://blog.getzep.com/zep-a-temporal-knowledge-graph-architecture-for-agent-memory/)；实际取得原 HTML，内有 `datePublished=2025-01-22T04:28:40.000Z` 和同条发布的旧 Ghost PDF 路径。实际取得 [PDF 在 1/22 的官方原件存档](https://web.archive.org/web/20250122135116id_/https://blog.getzep.com/content/files/2025/01/ZEP__USING_KNOWLEDGE_GRAPHS_TO_POWER_LLM_AGENT_MEMORY_2025011700.pdf)，PDF 头 `1.5`，SHA-256 `5bba9263e9c521313cd3894130da5981d78ed77ff02674eb7f0b082d75b18a84`，时区落 1/22 北京窗。原稿正文 §2.1、§2.2.3、§3 保留 episode、实体/关系、两条时间线和相交有效区间冲突；§4.2–4.3 有 DMR 和 LongMemEval 的实测设置。作者原稿和稍后 arXiv 同核心，现迁移页后改的 arXiv 链接不是在先 PDF 的证据。只加这个当日已证的新候选，不重扫原始来源，不移动或重评原 20 项。
