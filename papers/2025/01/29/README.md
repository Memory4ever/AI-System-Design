# Daily Research — 2025-01-29

**规范：** V3
**窗口：** 2025-01-28 ～ 2025-01-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:41:00+08:00

## 1. 结论

跨机推理分离不只在比较通信带宽：KVDirect 的接收侧拉取改变了两端 KV 的预留次序和排队期间由哪端持有数据；HyGen 从另一方向处理资源闲置，把离线请求合批限定在在线延迟与显存的剩余预算内。前者的取舍已进入 Ch55；两篇均是作者的特定运行配置和负载证据，不是通用性能承诺。

确认 24 个本窗材料家族，其中 20 个首发、4 个重要修订；完成 15 项标准审阅、9 项深入审阅。Books 整合 Ch55 的 KV 预留与回收、Ch76 的请求级文档增量，另两项已有覆盖。标准审阅只采用局部机制和测试边界，不以流水、激活量或结果指标代替生产验证。历史目录与一条同核心早稿的日期限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [API Changelog](https://developers.openai.com/api/docs/changelog#january-2025) 2025 年 1 月段，定点 1/22 稳健性、1/23 Operator 与 1/31 o3-mini 原文；模型、训练、推理主题的 1/27–1/29 发布补检未见窗内独立增量。 | 已检查 | 当前 research 首页不是历史日榜；只断言此窄切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与临近的 [1/29 原站存档](https://web.archive.org/web/20250129024440id_/https://www.anthropic.com/research)可读；原 HTML 所见 1/21 日期及现行 [旧模型弃用通知](https://docs.anthropic.com/en/docs/about-claude/model-deprecations) 均在窗外。按官方域 2025-01-27 至 01-29 查模型/Agent/可靠性到具名相邻原文，未见本窗独立结果。 | 已检查 | 本结论限原站可读的研究及官方补检切片。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 跨窗口的 1/22 VLM 及 2/2 Decoding-based Regression 界，另查 [Google Research](https://research.google/pubs/) 语言与系统和具名 StagFormer；不查用户排除家族。 | 已检查 | DeepMind 是选录，不作为所有 Google 研究清单；具名论文早稿差分在原始记录。 |
| SRC-META-AI | [Meta FAIR Research](https://ai.meta.com/research/) 与近邻 [1/27 原站存档](https://web.archive.org/web/20250127055408id_/https://ai.meta.com/research/)，在当月模型、生成、训练与系统课题中用官方域补查；[2/7 FAIR 研究包](https://ai.meta.com/blog/machine-intelligence-research-new-models) 窗外，未见当窗技术原件。 | 已检查 | 1/27 原站为窗前切面，未用它单独断言目标日无发布。 |
| SRC-QWEN | [Blog 第 4 页](https://qwenlm.github.io/page/4/) 英文 dated 条目跨到 1/27，核 [Qwen2.5-Max 作者页](https://qwenlm.github.io/blog/qwen2.5-max/) JSON-LD `datePublished=2025-01-28T23:00:04+08:00`；评测和 API 未披露可核的新增 MoE 路由或训练系统机制。 | 已检查 | 不据公开评测推断内部 MoE 实现。 |
| SRC-DEEPSEEK | [官方研究入口](https://www.deepseek.com/)→[Janus 作者仓](https://github.com/deepseek-ai/Janus)，到精确技术报告 commit、1/27 卡片与权重。区分已发布产品与 1/28 技术披露；R1 已在此前发布。 | 已检查 | 证据只采用首发 PDF，不倒用后来更改的 arXiv。 |
| SRC-MOONSHOT | [Kimi 官方 Blog](https://platform.kimi.com/blog) 的相邻历史条目跳自 `2025-02-17` 到 `2024-09-02`；补查 [Kimi k1.5 作者仓](https://github.com/MoonshotAI/Kimi-k1.5) 和精确论文。已知家族首发在窗前，本窗未见增量。 | 已检查 | Blog 有跳段；结论限该 Blog 和官方项目主题补检。 |
| SRC-TENCENT-HUNYUAN | 用户明确排除整组来源与其关联发布，不访问、不用替代入口补。 | 不适用 | 用户限定的范围外。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[官方 release](https://docs.z.ai/release-notes/new-released) 与 [作者仓](https://github.com/THUDM)；用官方域同窗搜 GLM/Agent/训练推理，未找到窗内可核的系统技术原件。 | 受阻 | 现行目录未落目标日；Wayback 近邻仅 `20260628180638`，不能替代当日技术目录或原文。 |
| SRC-BYTEDANCE-SEED | [Seed Research](https://seed.bytedance.com/en/research) 与 [论文目录](https://seed.bytedance.com/en/public_papers)，按同窗语言/GUI Agent/语音与推理切片补查 [Doubao Realtime Voice](https://seed.bytedance.com/en/realtime_voice) 1/20、[UI-TARS v1](https://arxiv.org/abs/2501.12326v1) 与 [KVDirect v1](https://arxiv.org/abs/2501.14743v1)。UI-TARS 的 1/28 报道不算新论文；KVDirect 本日只计 arXiv 家族一次。 | 已检查 | 当前目录跨度不能证明所有历史报道已留存。 |
| SRC-BAIDU-ERNIE | [百度文心](https://ernie.baidu.com/blog/zh/) 技术栏目与 [ERNIE 维护仓](https://github.com/PaddlePaddle/ERNIE)，同窗架构/训练/推理定点；核现可见 [ERNIE 4.5 技术报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf) 2025-06-29 窗外。 | 受阻 | 当前技术栏目未显示 2025-01 日窗，Wayback 近邻为 `20250630092452`，不能据此判目标日零发布。 |
| SRC-XIAOMI-MIMO | [MiMo 作者项目](https://github.com/XiaomiMiMo/MiMo) 与 [首份技术报告](https://arxiv.org/abs/2505.07608v1) 属 2025 年后续公开项目，本窗早于 MiMo 项目公开。 | 不适用 | 仅指 MiMo 研究来源，不泛指小米其他团队。 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog)、[中文入口](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 与窗前 [MiniMax-01 发布](https://www.minimax.io/news/minimax-01-series-2)、窗后 [Image-01](https://www.minimax.io/news/image-01)；同窗模型、效率、Agent 窄查未检出新原件。 | 受阻 | 正文定点可核，但当日目录无覆盖；英文 Blog Wayback 近邻为 `20260601015052`，不代替历史日窗。 |
| SRC-ARXIV | [1 月 28 日原始 cs/new 公告](https://web.archive.org/web/20250128122607id_/https://arxiv.org/list/cs/new) 原页三段 760/94/498 至页尾；完成十二分类中窄主题的题名定位、可能正面增量的题摘和会改变结论的具名精确修订，详见 [发现记录](../_sources/daily-20250129/DISCOVERY.md)。 | 已检查 | 不把原榜 1352 条当研究队列；具名限项见 §5。 |
| SRC-OPENREVIEW | 只核 arXiv 候选触发的具名材料；论坛/API 实时 403 时取到早稿原站存档，定位 Provence、PolaFormer、CASE-Bench、ToMoE，并核 StagFormer 同核心匿名 PDF；不查用户排除的指定家族。 | 受阻 | StagFormer 缺匿名稿公开时间与版本回执，见 §5；其他具名核验已处理，不盘会议。 |
| 表外：[Hugging Face](https://huggingface.co/blog) | [Inference Providers 作者发布](https://huggingface.co/blog/inference-providers)和 [SDK v0.28.0](https://github.com/huggingface/huggingface_hub/releases/tag/v0.28.0)，以及 [Open-R1 项目介绍](https://huggingface.co/blog/open-r1)，只处理本日具名线索。 | 已检查 | Open-R1 博客的复现是计划，不把后续产物倒推到本窗。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [KVDirect: Distributed Disaggregated LLM Inference](https://arxiv.org/html/2501.14743v1) | 2025-01-28 | 张量粒度点对点搬运与接收侧拉取改变跨机 PD 的两端排队占用和同步边界；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION`，[Ch55 双端 KV 预留取舍](../../../../books/part-05-inference-system/55-pd-disaggregation.md#降低-handoff-成本布局表示与传输时序)。 |
| [HyGen: Efficient LLM Serving via Elastic Online-Offline Request Co-location](https://arxiv.org/html/2501.14808v1) | 2025-01-28 | 按在线干扰预算分配离线工作，以 batch 时延预测和剩余显存为约束；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING`，[Ch56 的时间/容量门与在线优先抢占](../../../../books/part-05-inference-system/56-inference-scheduling.md)。 |
| [AKVQ-VL: Attention-Aware KV Cache Adaptive 2-Bit Quantization for Vision-Language Models](https://arxiv.org/html/2501.15021v1) | 2025-01-28 | 多模态注意力显著性决定高低位宽预算，正交变换缓解 KV 异常值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 VLM 测量，不据此改写 KV 量化通则。 |
| [Each Rank Could be an Expert: Single-Ranked Mixture of Experts LoRA for Multi-task Learning](https://arxiv.org/html/2501.15103v1) | 2025-01-28 | 等价重排块专家到单适配器内，把 token 路由粒度细化到 rank，比较预算受控下的多任务质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：文章有限的多任务配方与实现，不把减少活动 rank 等同于普通 LoRA 低成本合并。 |
| [Welcome to Inference Providers on the Hub](https://huggingface.co/blog/inference-providers) | 2025-01-28 | 模型注册 ID 和客户端保持，提供方与凭证/计费路径可分开选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已落地的 API 案例，不证明网关内部调度、自动故障切换或更高性能。 |
| [Task-KV: Task-aware KV Cache Optimization via Semantic Differentiation of Attention Heads](https://arxiv.org/html/2501.15113v1) | 2025-01-28 | 按输入的头间语义差异选择完整 KV 的头，其余保留特定中段 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对特定模型、预算和任务成立，不把头分类当作通用性质。 |
| [SQ-DM: Accelerating Diffusion Models with Aggressive Quantization and Temporal Sparsity](https://arxiv.org/html/2501.15448v1) | 2025-01-28 | 按去噪步和通道稀疏度配置稠密/稀疏执行，与低比特质量目标共同设计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者量化与硬件仿真案例，未获实物加速承诺。 |
| [Parametric Retrieval Augmented Generation](https://arxiv.org/html/2501.15915v1) | 2025-01-28 | 用离线文档适配器和在线 FFN 注入替代部分正文拼接，查询成本换索引训练、存储和换装约束；3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-RAG`，[Ch76 的请求级增量与原文证据边界](../../../../books/part-07-agent/76-rag.md#外部知识放在哪里是-workload-dependent-branch)。 |
| [PISCO: Pretty Simple Compression for Retrieval-Augmented Generation](https://arxiv.org/html/2501.16075v1) | 2025-01-28 | 用完整正文 teacher 的答案序列蒸馏压缩 reader，不再依赖单独的压缩预训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：QA 配方和压缩率的受限证据，不替换文本证据链。 |
| [Training Dynamics of In-Context Learning in Linear Attention](https://arxiv.org/html/2501.16265v1) | 2025-01-28 | 在线性 ICL 受控模型中，合并/分离 key-query 参数化使学习轨迹从一次突降变为逐主成分收敛；3 + 2 + 2 = 7 | 深入完成 | 仅报告：梯度流、初始化与数据模型严格受限，不升级为通用的语言 ICL 形成解释。 |
| [FALCON: Resolving Visual Redundancy and Fragmentation in High-resolution Multimodal Large Language Models via Visual Registers](https://arxiv.org/html/2501.16297v1) | 2025-01-28 | 编码器内部由 visual register 压缩片内输出并负责跨片交换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：高分辨率视觉编码器工作点，不把输出 token 降幅当延迟降幅。 |
| [Janus-Pro: Unified Multimodal Understanding and Generation with Data and Model Scaling](https://github.com/deepseek-ai/Janus/blob/a42ad6dab3e4515c4cf57487498fefb399b541e8/janus_pro_tech_report.pdf) | 2025-01-28 | 首份技术报告披露在相同双编码骨干下重排生成训练的阶段、数据配比和扩规模；2 + 2 + 2 = 6 | 标准完成 | 仅报告：联合配方和边界，不把先前权重或 Janus 架构重算，也不将对比归因给单一操作。 |
| [ToMoE: Converting Dense Large Language Models to Mixture-of-Experts through Dynamic Structural Pruning](https://arxiv.org/html/2501.15316v1) | 2025-01-28 | 用动态专家替换密集 MLP 的永久删参，在活动预算相近时保留更多可用子网络；2 + 2 + 2 = 6 | 标准完成 | 仅报告：质量与活动参数是原实验结果，在线驻留、速度与部署不由其保证。 |
| [DeServe: Towards Affordable Offline LLM Inference via Decentralization](https://arxiv.org/html/2501.14784v1) | 2025-01-28 | 用可交换的微批次 KV 与流水调度吸收跨区域等待，改变高 RTT 下可行的离线推理工作点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：平台成本模型与特定跨区实测不可外推为部署可行性。 |
| [DeepFlow: Serverless Large Language Model Serving at Scale v2](https://arxiv.org/html/2501.14417v2) | 2025-01-28 | 重要修订：混合并行的 DP 调度、KV 状态及通信域披露；不重复评分 | 深入完成 | 仅报告：原 v1 冷启动结果不改变；新增运行布局没有独立性能对照。 |
| [Parameters vs FLOPs: Scaling Laws for Optimal Sparsity for Mixture-of-Experts Language Models v2](https://arxiv.org/html/2501.12370v2) | 2025-01-28 | 重要修订：撤去等输出长度的 CoT 实验及其推断，不能据当前版用更多推理 token 保证补回稀疏损失；不重复评分 | 深入完成 | 仅报告：是对证据可用性的纠正，不是反向证明或新 scaling law。 |
| [Ada-KV: Optimizing KV Cache Eviction by Adaptive Budget Allocation for Efficient LLM Inference v4](https://arxiv.org/html/2407.11550v4) | 2025-01-28 | 重要修订：以 GQA 组内聚合避免 KV 复制，并增加 RULER 及两种问句可见性对照；不重复评分 | 深入完成 | 仅报告：是具体兼容分支的验证，不把 v4 benchmark 算成 v1 机制或通用节省。 |
| [Style Outweighs Substance: Failure Modes of LLM Judges in Alignment Benchmarking v3](https://arxiv.org/html/2409.15268v3) | 2025-01-28 | 重要修订：新增四评委面板定量检验风格与总分的相关性，缩小单个 judge 的替代解释；不重复评分 | 深入完成 | 仅报告：特定题集和评价器的稳定性证据，不把近相关写成跨模型的因果或安全保证。 |
| [Large Language Models to Diffusion Finetuning](https://arxiv.org/html/2501.15781v1) | 2025-01-28 | 冻结 AR 主路，按 token 多次求值轻分支并复用主路 KV，给独立测试计算旋钮；2 + 2 + 2 = 6 | 标准完成 | 仅报告：没有把文本整体变成非 AR 并行生成。 |
| [Memorization and Regularization in Generative Diffusion Models](https://arxiv.org/html/2501.15785v1) | 2025-01-28 | 精确经验 score 的低噪声奇异性把内部 Voronoi 轨迹吸回训练原子，说明经验损失最优不足以判泛化；3 + 1 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 反向轨迹接近有限支集并非泛化](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。 |
| [TOPLOC: A Locality Sensitive Hashing Scheme for Trustless Verifiable Inference](https://arxiv.org/html/2501.16007v1) | 2025-01-28 | 用可容忍小数值差异的激活证据测配置匹配，而非只比较返回文本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：防御侧实验检测，不当作密码学证明或复现攻击。 |
| [ARFlow: Autogressive Flow with Hybrid Linear Attention](https://arxiv.org/html/2501.16085v1) | 2025-01-28 | 让生成去噪步读取先前步骤并用混合注意力约束额外状态开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限图像生成架构，不把质量/训练步数比当生成吞吐。 |
| [Data-adaptive Safety Rules for Training Reward Models](https://arxiv.org/html/2501.15453v1) | 2025-01-28 | 固定规则预算下从每对回答的区别选择评分规则，检验监督标签的判别信息；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者规则池和奖励评测限定，不给部署安全排名或保证。 |
| [Do Existing Testing Tools Really Uncover Gender Bias in Text-to-Image Models?](https://arxiv.org/html/2501.15775v1) | 2025-01-28 | 固定图像样本把人工不可判、人类可判却被过滤与 detector 错分分别计数，暴露总体偏差代理的分母问题；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评估设计反证，不用图片的二元表观分类宣称真实身份或总体偏见排序。 |

## 4. 证据与知识整合

### [KVDirect: Distributed Disaggregated LLM Inference](https://arxiv.org/html/2501.14743v1)

精确 v1，官方 01-28 New #13。摘要页的 2024-12-13 是**提交**；作者后来维护的出版目录虽标 01-01，却仅链接同一 arXiv，没有更早的同核心正文。§4.1/图 5、7 以远端张量布局元数据把块编号映射到传输区间，允许合并相邻区间并避开示例中的显式 gather/scatter；不能把任意异构布局的传输都叫零拷贝。§4.3/图 10–11：push 先由 Decode 留槽，源边算边按层搬运；pull 由 Prefill 先算完并给出块索引，Decode 可晚到实际分配后再一次读取全部层。后者缩短目的端的预留期，却让源 KV 跨越 Decode 容量排队继续驻留，不减少等量 payload。§4.1 以所有块传输完成后 `Complete()` 分开源释放与目的端可计算的状态；索引就绪不等于完成。

§5.1–5.2 作者用随机权重的 Mistral-Large-Instruct-2407（123B、8 KV heads）、最多 4 台各 8 张 H100-80 GB、每 GPU 400 Gbps RDMA、vLLM 0.5.3，在 arXiv 长文摘要与 ShareGPT 长对话重放下比较总延迟、TTFT、TBT。图 13 的对照是 monolithic vLLM，并不是同样支持跨机 PD 的最优系统；低请求率下原 vLLM 可以有更低 TTFT。§5.3/图 16 才是作者系统内 push/pull 对照。此处不把随机权重运行解释为质量评估，也未复现。Ch55 写入的是预留/回收/排队的取舍与对照方法，不写通用倍率或保证。

### [HyGen: Efficient LLM Serving via Elastic Online-Offline Request Co-location](https://arxiv.org/html/2501.14808v1)

精确 v1，官方 01-28 New #58；较早日报只保留日期未定的恢复线索，本日按原榜归属。§4.1–4.3/算法 1：优先形成 online batch，按当前调度轮的预测时延和显存的剩余空间选离线工作；离线候选还用 prefix reuse 和 aging，分别降低重复计算和缓和某些请求反复被挤出。预估 batch 用时不自动等于用户所见 TTFT/TBT；离线干扰先经 SLO-aware profiler 标定，超出预算就少放或不放。aging 不保证在线压力长期饱和时离线总能前进。

§5.1–5.4 的主设置是 A100 40 GB / Llama2-7B、A40 48 GB / Qwen-14B，在线用采样后的 Azure 2023 对话 trace、离线用长文摘要；Sarathi++ 为 online-first 对照，HyGen* 为以固定离线到达率控制干扰的对照，纯在线另有 Sarathi。图 3–4 和图 6–7、14 分开展示 SLO、吞吐、profile 与预测误差敏感性；不是任意流量/工作量的控制保证。Ch56「两个门」已拆输入批时延和可接纳容量，「在线优先的抢占必须同时移交 Compute 与 KV」已解释如何在保在线时让出资源；本条报告具体早期案例和 aging 限制，未为了多一例改书。

### [AKVQ-VL: Attention-Aware KV Cache Adaptive 2-Bit Quantization for Vision-Language Models](https://arxiv.org/html/2501.15021v1)

精确 v1 §III、图 3–7、§IV 表 II–IV。作者观察早期层对文本 token 的注意力更显著，后层可由少量 pivot token 主导；据层和显著 token 区别保留精度，并用 Walsh–Hadamard 变换平摊极值后再做低位量化。这里的「2-bit」指大量低精度位置，不是整份 KV 都只占 2 位/元素；要另计高精度保留和量化元数据，WHT 也不是不存在异常值的数学保证。MileBench 上 12 个多图/长上下文任务对比 FP16、RTN 和作者选取的 KV 压缩基线，支持任务及模型限定的质量/资源取舍。显著性是实测策略信号，不等于任意模型、分布与在线并发下都有效。仅报告。

### [Each Rank Could be an Expert: Single-Ranked Mixture of Experts LoRA for Multi-task Learning](https://arxiv.org/html/2501.15103v1)

精确 v1 §2.2、图 2–3、§3–4、表 1–2。LoRA 专家输出之和可用两矩阵内的 rank block 选择表达；SMoRA 进一步让各 token 选择单 rank 专家。图 3 控制总量和活动量比较分块粒度；主试验在 Llama2-7B/13B 下取总 rank 64，SMoRA 激活 8 并带额外路由器，比较 Vanilla LoRA 与 rank-8 专家的 LoRA-MoE 等，在 FLAN-v2 子集等任务观察多任务质量，不能把质量差贡献全部归给 router 或推断每个任务都提升。§3.3/图 8 的定制 indexed CUDA/TVM 核与首 token 测量才给局部执行依据；未证明活动 rank 比例自动映射到吞吐、HBM、可合并性或无额外成本。仅报告。

### [Welcome to Inference Providers on the Hub](https://huggingface.co/blog/inference-providers)

作者发布的 `How it works`/`Billing` 与 [v0.28.0 发布说明](https://github.com/huggingface/huggingface_hub/releases/tag/v0.28.0)一致：调用者使用 Hub 模型 ID，并指定兼容提供方；BYOK 直达提供方、由其认证/计费，也可走 Hub 提供的认证与计费路径。首发的兼容任务、参数和提供方并非一致。GitHub 发布时刻为 `11:26:51Z`，[PyPI 精确版本](https://pypi.org/pypi/huggingface-hub/0.28.0/)的 wheel 上传为 `13:58:43.626018Z`，都落在本窗。该证据验证产品接口和责任转移，不是底层执行等价、自动故障转移、SLO 或安全保证；未调用生产端点评测。仅报告。

### [Task-KV: Task-aware KV Cache Optimization via Semantic Differentiation of Attention Heads](https://arxiv.org/html/2501.15113v1)

精确 v1 §III–IV 的语义分离器从输入 V 表示估计头距语义中心的差异；较异质头保完整 KV，另一组保留最近、sink 和注意力得分靠前的中段位置。这些 middle activations 是选择性缓存，而非免费补回全上下文。§V 表 II 用 Llama-2-7B-Chat（MHA）和 Mistral-7B-v0.2-Instruct（GQA），在 LongBench/LooGLE 下以 40% 和 60% KV 预算与 StreamingLLM、SnapKV、PyramidKV、HeadKV 对比；§VI-B/图 11 的中段对照支持作者固定预算的推断。图 8 口径包含 prefill，不可视为纯 decode 提速，也不能把固定两种基座上推导的阈值视为任意输入适用的头角色。仅报告。

### [SQ-DM: Accelerating Diffusion Models with Aggressive Quantization and Temporal Sparsity](https://arxiv.org/html/2501.15448v1)

精确 v1 的量化设计与硬件评价分开：权重/激活低位化与按通道、时间步变化的激活稀疏同时存在，专用执行单元才能按模式选择稠密或稀疏数据路径，而不是把静态平均稀疏率直接折算为速度。作者以 EDM 在 CIFAR-10、AFHQv2、FFHQ、ImageNet 对比不同位宽的 FID，再以 Stonne、28 nm 估算执行单元耗时和能耗。选择路径需要识别稀疏和配套地址布局；与 FP16 稠密及低位等对照的估计不是 GPU 通用吞吐、实物板卡能耗或端到端商业部署结果。仅报告。

### [Parametric Retrieval Augmented Generation](https://arxiv.org/html/2501.15915v1)

精确 v1 §3.2/图 2：每个文档用原文与合成问题答案对离线训练独立的低秩 FFN 增量，冻结基座。§3.3：检索仍存在，线上选择 top-k 文档并合并其增量，不一定将原文加入提示。这样改变的是**证据表示在何处被消费**，不是消灭外部语料、检索、模型版本或命中率成本。每文档独立的增量按基础模型、层布局和训练数据版本绑定；文档更新/删除、冲突和可追溯引用仍须独立处理。正文仍是可引用事实，参数不是。

§3.4 就 Llama-3-8B 时给出 r=2、16 位约 4.72 MB/文档的存储估算。§4/表 1 显示 Qwen2.5-1.5B、Llama-3.2-1B、Llama-3-8B 上部分 QA 收益，混合原文与参数分支的结果不能当纯参数结论；表 4 是同一服务器两个 QA 的单题在线时间，未度量高并发换装、全索引重建、内容撤销或引用可审计性。已在 Ch76 区分「把各文档的完整低秩更新矩阵求和后临时加给基座」和合并因子/永久训入权重，保留原文、绑定、撤销和成本要求；不把工程设计要求伪装成论文已验证的能力。

### [PISCO: Pretty Simple Compression for Retrieval-Augmented Generation](https://arxiv.org/html/2501.16075v1)

精确 v1 §3：正文加可学记忆 token，通过带 LoRA 的压缩器读出这些 token 的连续表示。增量是用看完整文档的 teacher 生成整段答案给压缩 reader 做 sequence-level distillation，避免把单独重建预训练当先决条件，不是没有训练、问句或语料成本。§4 的表 2 用同 Mistral/Llama/SOLAR 骨干的无压缩版本和压缩器比较 QA；图 1 显示进一步压缩会明显劣化。表 3 性能是 A100、128-token query、五个 128-token 文档及强制 32-token 输出的受控测量，不可直接代表重新编码、索引更新或长尾在线延迟。压缩表示也不能替代可追溯原文。仅报告。

### [Training Dynamics of In-Context Learning in Linear Attention](https://arxiv.org/html/2501.16265v1)

精确 v1 §2：合成线性回归，每个输入序列从分布抽参数向量和上下文样本，训练单层多头线性 self-attention 预测 query 标签。不是语言软最大值注意力或多层模型的规律。§3/图 1：合并 K/Q 的参数化等价于以特定三次特征为输入的两层线性网络，在论文的梯度流假设下两类定点、初期平台之后一次突降；封闭时间过程另有数据/初始化假设。§4.2–4.4/图 3：分离的 rank-one K/Q 可出现多个定点，从小初始化随训练在输入协方差谱的方向上逐次离开鞍点；在平台新增可用主成分，形成阶段性的 principal-component regression，而不是说实际 LLM 每个头都实现独立、顺序固定的能力模块。§5 的低秩实验表明 rank 会改变平台持续时间，仅是有限设置的佐证。仅报告，不把该受控现象写成 Ch4/8 的通用能力归因。

### [FALCON: Resolving Visual Redundancy and Fragmentation in High-resolution Multimodal Large Language Models via Visual Registers](https://arxiv.org/html/2501.16297v1)

精确 v1 §3/图 2–3。ReCompact 把少量学习到的 visual registers 和每片 patch 放在同一视觉编码器内，只把聚合后的 registers 交给 LLM；ReAtten 让不同片的 registers 交换信息，缓解各自编码的断裂。§4.2 图 4、表 4、图 6 分别比较压缩、跨片方法和 register 数量的成本/质量边界；高分辨率评测表 1 的 7B/3B 结果分别采用 64/36 个 token 每片，不能把总体 token 数与不同裁片数量、训练数据和骨干混为一项对照。方法仍先编码 patch 并训练额外的跨片路径；少传给 LLM 的 token 不等于编码端耗时或端到端延迟同比减少。仅报告。

### [Janus-Pro: Unified Multimodal Understanding and Generation with Data and Model Scaling](https://github.com/deepseek-ai/Janus/blob/a42ad6dab3e4515c4cf57487498fefb399b541e8/janus_pro_tech_report.pdf)

采用作者 GitHub 首加报告的 [精确 commit](https://github.com/deepseek-ai/Janus/commit/a42ad6dab3e4515c4cf57487498fefb399b541e8)，其 `authoredDate` 与 `committedDate` 都为北京时间 `2025-01-28T00:43:10.000+08:00`。本日不把前一天卡片/权重或前代 Janus 的双视觉编码、共享自回归 Transformer 重复算作新机制。报告 §2.2–2.4 具体披露：前代将 Stage II 文生图大量步骤给类名引导的 ImageNet；新配方延长弱条件像素依赖的 Stage I（冻结底座；阶段内仍训练适配器/图像头），Stage II 去掉该 ImageNet 分段而集中密集描述，Stage III 的理解/纯文本/文生图配比由 `7:3:10` 调为 `5:1:4`。并在统一预训练中补充多模态理解和合成图像数据，同时有更大的底座。

§3 表 2 给出训练超参，理解评估与 GenEval/DPG-Bench（表 3–5）是联合方案与前代等模型的对照，不是逐因子等参消融；因此只能报告作者观察到的联合质量变化与训练预算安排，不能保证配比跨数据/底座通用，也不能把所有改善归到 synthetic data 或架构。原始 PDF 有 13 页，首发 SHA-256 见[发现记录](../_sources/daily-20250129/DISCOVERY.md)，后来的 arXiv 版本新增的提前停止信息不倒填。仅报告。

### [ToMoE: Converting Dense Large Language Models to Mixture-of-Experts through Dynamic Structural Pruning](https://arxiv.org/html/2501.15316v1)

精确 v1 §3–4，图 2 使用 MLP top-1 专家及注意力 head 维度剪枝。原权重冻结，训练新超网络、路由与投影生成掩码，以原模型提供蒸馏目标；文中 `without fine-tuning` 并非零训练，转换部分 10K 步，使用 1–4 张 A100。表 1–3 比较 WikiText-2 困惑度和若干零样本任务的剪枝质量；所谓固定活动参数是预算条件，专家并集仍可接近全模型容量（图 5），不能用活动数替代持久权重内存、路由开销、通信或墙钟。引用的是本窗 v1，不套用后来的 TMLR 和 repo 中继续预训练路线。仅报告。

### [DeServe: Towards Affordable Offline LLM Inference via Decentralization](https://arxiv.org/html/2501.14784v1)

精确 v1 §4、图 2–4：高 RTT 流水线需要多于单槽的 microbatch 交错来填网络等待；本地 GPU 仅保留活跃 KV 页面，主机存储其余部分，交换与计算重叠，以使用主机带宽与显存周转换更多在途微批。§5 表 4 分真实跨区 RTT 58.4 ms 的 Google Cloud 试验和同区域注入网络延迟的对照，支持特定离线负载的 throughput 而不是低时延交互体验。闲置 GPU 的失联、实际租赁条件、主机内存、链路回压和实时 SLO 不由表 4 保证；§3 成本模型不是生产结算凭据。仅报告。

### [DeepFlow: Serverless Large Language Model Serving at Scale v2](https://arxiv.org/html/2501.14417v2)

原榜 Replacement #1278。只核 [v1](https://arxiv.org/html/2501.14417v1) 与 v2 的 FlowServe `Data Parallelism (DP)` 段及图 2：v1 描述单 TE 内 centralized scheduler、每 DP group 的 RTC replica；v2 对 DeepSeek-V3 披露 tokenizer 后先做 DP 分流，每个 DP master 有自身 scheduler/RTC，DistFlow 跨组共享但可独立扩缩；Attention 按 DP/TP 划域，专家则按 EP/TP 与跨专家 All-to-All 划域。这是论文对不同并行组通信及调度所有权的实质修订，不是原 v1 冷启动机制的新发现，也不是已审计代码的实现变更。没有专门隔离 v2 架构的新实验，不沿用旧端到端测量作其贡献归因；仅报告，不搬候选日期。

### [Parameters vs FLOPs: Scaling Laws for Optimal Sparsity for Mixture-of-Experts Language Models v2](https://arxiv.org/html/2501.12370v2)

原榜 Replacement #1252。相对 [v1](https://arxiv.org/html/2501.12370v1) 的 Appendix E 与结论，v2 删除按等生成 token 预算的 few-shot CoT 实证以及「稀疏模型能从追加计算受益更多」的总结，仍注明可测试 time-compute 作为可能方向；没有给出删除原因或相反实验。保留的是 v2 §3 图 5 的受限关联：多数评测随上游损失走，阅读理解的一部分在相似 PPL 下更稀仍有损失；既不能把撤去的实验拿来支持 v2，也不能断言普遍加长生成一定无效。只记录证据版本边界，不改早前候选或将证据收回写成新定律。

### [Ada-KV: Optimizing KV Cache Eviction by Adaptive Budget Allocation for Efficient LLM Inference v4](https://arxiv.org/html/2407.11550v4)

原榜 Replacement #1027。将 [v3](https://arxiv.org/html/2407.11550v3) 与 v4 的兼容性和评测段对照：旧有机制已用注意权重分配 cache 的占用；v4 给 GQA 相同 KV 组内的 Q-head 注意权重取均值来选择 token，避免为每个 query head 重复实体 KV。§4 以 Llama-3.1-8B-Instruct、Mistral-7B-Instruct-v0.2，增加 16K RULER 的 13 个合成任务与既有 LongBench，并区别问句已知和压缩时未知；两种模式不能直接当一类 workload。论文的 4× 是指定模型中组共享相对复制的 cache 结构账，不是再乘在任意压缩比上或端到端性能。仅报告本次扩充边界。

### [Style Outweighs Substance: Failure Modes of LLM Judges in Alignment Benchmarking v3](https://arxiv.org/html/2409.15268v3)

原榜 Replacement #1075。[v2](https://arxiv.org/html/2409.15268v2) 已提出风格偏置，v3 新表 2 在固定 Arena-Hard-Auto 设置再用四个具体 judge 比较分项与总分，结果是这组评委中风格与聚合总分相关性稳定，而非对所有模型、题集、评估维度都成立。图 2 的分项关联不等因果，著重读评估误差而非能操纵打分的构造。相应设计含义是保持任务质量和安全各自独立的指标及人工校准，不能直接用风格一致的总分替代。无新训练机制需要写入。

### [Large Language Models to Diffusion Finetuning](https://arxiv.org/html/2501.15781v1)

精确 v1 §2.2–2.4、§3：冻结主路，额外 diffusion 分支在连续 token 表示上演化；读取当前 AR 历史的 KV，在输出头前把结果加回主路表示。每 token 的主路只算一次，再按预算多次运行分支；起始权重为零可退回原 logits。提交一个 token 后才进入下一位置，不是整段非 AR 去噪。§4 表 1–2 在 Llama 3 和 Qwen2.5 的测试里，数学/代码是重点，固定/自适应 ODE 调用次数另计，不能用「准确率随步数改善」消除训练分支、额外推理和延迟成本。仅报告。

### [Memorization and Regularization in Generative Diffusion Models](https://arxiv.org/html/2501.15785v1)

精确 v1 Theorem 3.2/4.3：distinct 的有限 iid 数据点加线性高斯噪声时，经验最优 score 来自时变混合分布；噪声趋零会使权重高度集中。对论文的 VE/VP 设定、可逆条件方差及确定性反向 ODE，极限点若在 Voronoi 单元内部，整条轨迹收敛到该训练原子（条件速率由噪声尺度给出）；落到边界是另一分支。§4.2 仅**猜想** Gaussian 初态几乎必然选训练点，不改写为定理。§5 正则、有限函数类和 early stopping 的对照含低维/图像数值实验，不推出通用最佳正则或隐私保证。Ch24 已以 exact score 和有限训练支集的收敛/边界讨论说明靠近训练样本可能是记忆而非泛化；已有覆盖，保本稿的历史动理学切面。

### [TOPLOC: A Locality Sensitive Hashing Scheme for Trustless Verifiable Inference](https://arxiv.org/html/2501.16007v1)

精确 v1 仅审 §5–6 的防御侧证据。对于同一声明的模型/输入/精度，即使计算设备、并行布局、prefill/decode 路径有浮点差异，也不能拿逐 bit 相同作唯一验证条件。作者用鲁棒激活摘要做有限配置匹配检测，§5 的测试包含相同模型跨若干设备/实现的误报检查，以及有意配置不符的阳性对照；§6 的低精 KV/部分 sampling/workload 尚有限。报告不采用作者经验检测率为普适保证；哈希是误差容忍检测，不是形式安全证明、输出事实核验或替代可信隔离。仅保防御结论，不复现攻击或绕过过程。

### [ARFlow: Autogressive Flow with Hybrid Linear Attention](https://arxiv.org/html/2501.16085v1)

精确 v1 §4 训练用来自同类图像的不同噪声等级组织因果上下文；推理用实际先前去噪步生成的状态，混合注意力在跨步读取与片内注意力之间分层，避免对所有历史图块直接做全量 softmax。训练分布中的同类图像不等推理同一样本轨迹，新增状态、缓存与去噪步执行预算要另计。§5–6 在 ImageNet 128×128 与 SiT 比较并做序列长度及缓存消融；CFG 实测有精确率/召回取舍，不能用不同 guidance 的 FID 数字作纯机制归因、更不能证明端到端加速。仅报告。

### [Data-adaptive Safety Rules for Training Reward Models](https://arxiv.org/html/2501.15453v1)

精确 v1 §3.3–3.4、§4–5。对每个回答对，有限规则预算下注重两回答在规则评分上的差异，而非给所有对分配同一套规则；潜在偏好不可观测，互信息论证依赖文中平衡标签和对规则方向/评分模型的假设，实际标注器不等于真实偏好。作者用合成标签训练规则选择器，再让选出的规则评分产生偏好/非偏好标签；在同基座的固定、随机、全部规则等设定和无调整基座对照下，以 RewardBench-Safety 验证局部差异（表 1、表 2）。结果不是把 top-5 证明为普适配置，不替代人工复核、域外运行或生成模型的安全评价。仅报告防御性训练选择。

### [Do Existing Testing Tools Really Uncover Gender Bias in Text-to-Image Models?](https://arxiv.org/html/2501.15775v1)

精确 v1 §3.3–3.5、§4.1–4.3。作者固定三个模型生成的 6,000 张图像，两个标注者独立判断可判图像，并单列不可判断样本，再用七种 detector 比较同一图像集上的覆盖和错分。表 2 中人工不可判约占 12.48%；§4.3 的一项阈值方法在人工可判图像上召回约 19.06%，显示高精度仍可能漏掉大半有效样本，形成不同分母。不能由工具自动分类的汇总值直接推断生成总体，更不可把图像的观察标签当人的身份。可复用的是把人工不可判、工具漏检和分类错误各自报量，而不是把偏差评价外推为人口描述或模型排名。

## 5. 缺口与下一步

当前无剩余可执行工作。以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；有指定原件才定点重开：

- 日期：[StagFormer v1](https://arxiv.org/html/2501.15665v1) 是 1/28 New #482；[同核心 ICLR 匿名稿](https://openreview.net/pdf/60ecfc1e9a442a4b3208ef478624fffea1214859.pdf)另有预发表线索，却不能由匿名 PDF 页眉推出首次公开日。缺公开 forum/修订回执，或带日期且可证发布的作者原稿；仅补这些材料后重开 [原始日期停点](../_sources/daily-20250129/DISCOVERY.md#首公开同家族与边界)。
- 历史入口：`SRC-ZAI`、`SRC-BAIDU-ERNIE`、`SRC-MINIMAX` 现行栏目、相邻原文和站点窄查仍不能完全恢复当日正式目录。需要能界定指定日的官方日历、同期归档或能证明窗内公开的作者技术原件；不把当前最早可见日期当作所有历史内容的下界。按 [目录停止位置](../_sources/daily-20250129/DISCOVERY.md#官方入口停止位置)定点恢复，不重抓完整年度。
- 窗外线索（不阻塞本窗）：HeteroLLM、Data-Juicer 2.0、Eagle2、CASE-Bench、PolaFormer、Provence 为更早的同核心作者正文或直接原件线索；身份、日期界和版本差异分别留在[发现记录](../_sources/daily-20250129/DISCOVERY.md#首公开同家族与边界)。本次不搬动其他日报或为同一贡献重计。

## 6. 复核

复核者：`/root`（独立于报告作者 `/root/jan29_author`）。
结论：通过

分批复核 24 个拟入家族的原榜/首公开、准入、必要版本、证据和 Books 处置。抽核代码解释、电商、气象与词法宽命中，Wormhole Memory 的试验边界，以及 EchoLM、Bradley–Terry 和安全改版信号；未逐读原榜无变更线索的旧版本。直接对照 Janus-Pro 首加 PDF、多个早稿和当前 arXiv；StagFormer 匿名稿的可见日期仍不足以作为本窗候选。最后两个标准条目核对 New #385、#528、合成偏好标签的限定和 detector 覆盖分母，不按领域或安全标签决定纳入。Ch55、Ch76 由 `/root` 写入，日报作者独立对读精确原件、实际正文及相邻段落，确认源端释放以目的读取完成为界、整矩阵求和不等于因子融合。保留历史入口的缺口，不称全源无遗漏。

机器校验：V3 报告结构、日期/评分、相对链接与变更空白。结构通过不替代上述独立语义复核。
