# Daily Research — 2025-05-28

**规范：** V3
**窗口：** 2025-05-27 ～ 2025-05-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T15:11:18+08:00

## 1. 结论

三条长期判断已有证据和实际写入：MoE 推测解码的成本并不只由接受率决定，普通 decode 在相同 batch 里已读过的专家会改变验证的额外开销（Ch48）；固定状态容量不能说明视频世界模型保存了什么，要同时看空间分块和训练时是否使用较远观测（Ch25）；完整无噪的逐题偏好排名，在多个输入共享有限路由的模型里仍可能选错整体效用最高的策略（Ch31）。作者报告的局部结果和条件性下界不等于线上保证。

下表已记录 31 个窗内材料家族：6 个深入（含 3 个重要修订）、25 个标准审阅，未复现实验。独立复核发现的漏筛线索已做局部补审，三处 Books 写入已独立核对；日期或原件缺口隔离在 §5。原始公告中的全部学科条目不等于候选数。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [05-25 研究索引快照](https://web.archive.org/web/20250525045457id_/https://openai.com/research/index/) 最新条目 05-23；[官方 RSS](https://openai.com/news/rss.xml) 的相邻第 852、853 项落在 05-29、05-23（已转换为北京时间） | 已检查 | 无本窗研究/模型发布条目；状态页的故障通知不是研究事件。 |
| SRC-ANTHROPIC | [06-01 研究目录快照](https://web.archive.org/web/20250601045734id_/https://www.anthropic.com/research) 的 `publishedOn` 字段，近窗相邻 04-28、05-29；[Claude 4 公告](https://www.anthropic.com/news/claude-4) 05-22 | 已检查 | 05-27 的 sitemap 项是合作条款；修改日不是研究发布日期。 |
| SRC-GOOGLE-AI | [DeepMind Blog 05-28 捕获](https://web.archive.org/web/20250528191233id_/https://deepmind.google/discover/blog) 最晚 05-20、[Google Research Blog 05-28 捕获](https://web.archive.org/web/20250528125510id_/https://research.google/blog/) 最晚 05-23、[Pubs 06-03 捕获](https://web.archive.org/web/20250603014342id_/https://research.google/pubs/) 第一页限定模型与基础系统切片 | 受阻 | 已处理可达的官方博客；Pubs 论文目录未提供自然日流，已明确停查的原件和同身份入口仍停止，不以博客空窗代表所有论文无新增。 |
| SRC-META-AI | [05-28 官方 Blog 快照](https://web.archive.org/web/20250528130416id_/https://ai.meta.com/blog/) 可见窗口近侧 05-21、05-14、05-13；[站内搜索第 5 页](https://ai.meta.com/global_search/?page=5) 的 05-27 PLM Data 线索回原页校正 | 已检查 | [PLM Data 原页](https://ai.meta.com/datasets/plm-data/) 明示 04-17，不把站内搜索展示日期当新 artifact。 |
| SRC-QWEN | [官方 Blog 第 2 页](https://qwenlm.github.io/blog/page/2/) 的 04-29 Qwen3 与 06-05 Embedding 之间无日期行；TTS 的 `2025-05-22` 是模型名，帖子日期为 06-27 | 已检查 | 覆盖该技术博客切片，不把博客日期扩大为所有论文/权重首次公开。 |
| SRC-DEEPSEEK | [API 发布目录与 R1-0528 公告](https://api-docs.deepseek.com/news/news250528/) 中 03-25 V3-0324 与 05-28 R1-0528 相邻；后者窗外 | 已检查 | 发布目录不是作者论文全集；未发现当窗更新，R1-0528 归 05-29 Daily 待核首次公开。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 与 [API changelog](https://platform.kimi.com/blog/posts/changelog)：技术贴跨越 05-06～07-11，更新条目跨越 05-20～07-11；[GitHub 组织新 repo 检索](https://api.github.com/search/repositories?q=org%3AMoonshotAI%20created%3A2025-05-24..2025-05-31) 为 0 | 已检查 | repo 创建不覆盖已有仓库的变更，不从无新仓库推出没有权重更新。 |
| SRC-TENCENT-HUNYUAN | 项目明确停止该来源及同身份替代，本轮未访问 | 受阻 | 保留暂停，不据此作无命中或完整覆盖判断，不作为候选或 Books 证据。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)；[GLM-4 官方 repo News](https://github.com/zai-org/GLM-4#readme) 的窗口两侧为 04-14、07-02；同组织 GitHub 05-24～31 无新 repo | 已检查 | 早期其他论文不是新版 release notes 的覆盖对象；本行仅为主题切片。 |
| SRC-BYTEDANCE-SEED | [官方历史论文目录](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers) 第 1 页最早 05-31；中文官方定点查询核到 [PaSa 05-27 条目](https://seed.bytedance.com/zh/public_papers/pasa-an-llm-agent-for-comprehensive-academic-paper-search) | 受阻 | PaSa 有 1 月原始正文，05-27 条目未明确指向精确 v2，直接公告日期待证；历史目录 05-27 页未恢复。 |
| SRC-BAIDU-ERNIE | [06-30 归档技术目录](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/) 仅 ERNIE 4.5 06-30 新稿；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE#-recent-updates) 与 05-21 官方季报的近月模型线索 | 已检查 | 博客快照覆盖其当时已发布的技术页，不将季报当架构证据。 |
| SRC-XIAOMI-MIMO | [MiMo 官方 Paper](https://mimo.xiaomi.com/) 05-12 初代技术报告与 06-04 MiMo-VL 报告相邻；[GitHub 近窗唯一新 repo](https://api.github.com/search/repositories?q=org%3AXiaomiMiMo%20created%3A2025-05-24..2025-05-31) MiMo-VL `created_at` 05-29 UTC，非公开时刻 | 已检查 | 报告列表不代表所有 repo 操作。 |
| SRC-MINIMAX | [官方 News](https://www.minimax.io/news) 的模型定点发布 [Speech 02](https://www.minimax.io/news/minimax-speech-02) 05-16、[M1](https://www.minimax.io/news/minimaxm1) 06-16；[官方 GitHub](https://api.github.com/search/repositories?q=org%3AMiniMax-AI%20created%3A2025-05-24..2025-05-31) 近窗无新仓库 | 已检查 | 此为近窗模型和系统切片，不由 GitHub 创建记录推所有实现变更。 |
| SRC-ARXIV | [北京时间 05-27 当日捕获的官方 `/list/cs/new`](https://web.archive.org/web/20250527100226id_/https://arxiv.org/list/cs/new)，New/Cross 完整、Replacement 首 533/910；[实际主题、停止点及筛选记录](../_sources/daily-20250528/RESEARCH.md#arxiv-公告与查找边界) | 受阻 | 同日 Replacement 尾页未恢复，未把广表变成逐项队列；已查主题中的具名线索与必要实质修订判断见 §5。 |
| SRC-OPENREVIEW | 仅为 EMLoC 首公开辨重定点查 [ICML 论坛](https://openreview.net/forum?id=6Rvs8jluQP)、[公开会议 PDF](https://openreview.net/pdf?id=6Rvs8jluQP) 与 [PMLR](https://proceedings.mlr.press/v267/ma25v.html) | 受阻 | 正文可读，论坛日期字段不可读；较早公开有作者明示但确切日期未确认，详 §5。不扩扫会议来源。 |

按需：除上述 EMLoC 身份/日期定点查询外，没有须检查的具名框架或协议发布；论文所列实现并未执行。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [NSNQuant: A Double Normalization Approach for Calibration-Free Low-Bit Vector Quantization of KV Cache](https://arxiv.org/html/2505.18231v1) | 2025-05-27 | 先规整 KV 分布再复用固定向量码本，以缓解码本依赖校准域；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [PM-KVQ: Progressive Mixed-precision KV Cache Quantization for Long-CoT LLMs](https://arxiv.org/html/2505.18610v1) | 2025-05-27 | 长 CoT 低位误差需同时考虑 KV 降位时机及校准位置范围；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [WorldEval: World Model as Real-World Robot Policies Evaluator](https://arxiv.org/html/2505.19017v1) | 2025-05-27 | 用策略的 action latent 条件预测视频，将虚拟评估目标收窄为与实机的排序一致；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DREAM: Drafting with Refined Target Features and Entropy-Adaptive Cross-Attention Fusion for Multimodal Speculative Decoding](https://arxiv.org/html/2505.19201v1) | 2025-05-27 | 只压 draft 视觉输入、另以目标中间层特征保留视觉信号，并对 OCR 等细粒度消费验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [100-LongBench: Are de facto Long-Context Benchmarks Literally Evaluating Long-Context Ability?](https://arxiv.org/html/2505.19293v1) | 2025-05-27 | 固定长窗分数混入基础能力；受控长度的退化曲线与短窗基线分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Accelerating Prefilling for Long-Context LLMs via Sparse Pattern Sharing](https://arxiv.org/html/2505.19578v1) | 2025-05-27 | 让相似 head 分摊输入相关稀疏模式的生成成本，而不是强用全局固定 mask；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TailorKV: A Hybrid Framework for Long-Context Inference via Tailored KV Cache Optimization](https://arxiv.org/html/2505.19586v1) | 2025-05-27 | 按层在保留广覆盖的低比特 KV 与按需回读的高精度 KV 之间分治；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MoESD: Unveil Speculative Decoding's Potential for Accelerating Sparse MoE](https://arxiv.org/html/2505.19645v1) | 2025-05-27 | 目标验证的多 token/单 token 成本比拆出 batch 触达专家与计算饱和的窗口，修正“高接受率即有效”的判断；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING`，[Ch48 · MoE verification](../../../../books/part-05-inference-system/48-speculative-decoding.md#moe-verification-还要结算-target-expert-expansion) |
| [Long-Context State-Space Video World Models](https://arxiv.org/html/2505.20171v1) | 2025-05-27 | 空间分块决定跨帧 scan 距离与帧内关系；干净过去前缀改变训练时使用远期痕迹的条件；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25 · 空间、时间与历史](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#空间时间与历史怎样共同构成可推进状态) |
| [FLAME-MoE: A Transparent End-to-End Research Platform for Mixture-of-Experts Language Models](https://arxiv.org/html/2505.20225v1) | 2025-05-27 | 开放的多 checkpoint 控制条件下，可分别测专家 token specialization、共激活和早期路由稳定性；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Think Before You Accept: Semantic Reflective Verification for Faster Speculative Decoding](https://arxiv.org/html/2505.18629v1) | 2025-05-27 | 在同一目标前向中取得原始与反思分布，改变验证所用分布而非证明原采样更快；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ProphetDWM: A Driving World Model for Rolling Out Future Actions and Videos](https://arxiv.org/html/2505.18650v1) | 2025-05-27 | 未来控制未逐步给定时，预测动作并联合约束预测画面，补足动作来源而非扩大干预权限；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Continuous Self-Improvement of Large Language Models by Test-time Training with Verifier-Driven Sample Selection](https://arxiv.org/html/2505.19475v1) | 2025-05-27 | 对照单纯 verifier 重排与写入 test-time LoRA，区分即时挑答案和用伪标签改策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Memory-Efficient Visual Autoregressive Modeling with Scale-Aware KV Cache Compression](https://arxiv.org/html/2505.19602v1) | 2025-05-27 | next-scale 生成中同一层跨尺度读取历史的方式不同，KV 预算可按 scale×layer 而非固定层划分；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Skrull: Towards Efficient Long Context Fine-tuning through Dynamic Data Scheduling](https://arxiv.org/html/2505.19609v1) | 2025-05-27 | 同一 CP group 让长样本分片、短样本本地计算并与通信重叠；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36 · 序列切分](../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束) |
| [Diagnosing and Mitigating Modality Interference in Multimodal Large Language Models](https://arxiv.org/html/2505.19616v1) | 2025-05-27 | 单独改变不应影响答案的模态，区别模态专属能力与联合输入中的干扰；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Interleaved Reasoning for Large Language Models via Reinforcement Learning](https://arxiv.org/html/2505.19640v1) | 2025-05-27 | 用整条轨迹反馈激励提早露出有效中间答案，改变输出序而非运行时排队；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Leveraging Importance Sampling to Detach Alignment Modules from Large Language Models](https://arxiv.org/html/2505.19700v1) | 2025-05-27 | 固定 proposal 模型、另学 residual 权重，重用底座的代价移到支持域和推理再采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ESLM: Risk-Averse Selective Language Modeling for Efficient Pretraining](https://arxiv.org/html/2505.19893v1) | 2025-05-27 | 在线按 token 风险选择反传位置，但同预算下实际墙钟反向变差，分开计算量与可执行时间；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Iterative Self-Incentivization Empowers Large Language Models as Agentic Searchers](https://arxiv.org/html/2505.20128v1) | 2025-05-27 | 把搜索轨迹视作隐变量重新加权训练，而非仅叠加检索步骤；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SliM-LLM: Salience-Driven Mixed-Precision Quantization for Large Language Models](https://arxiv.org/html/2405.14917v2) | 2025-05-27 | v2 重要修订：新增固定平均位宽的 ILP 及量化打分目标对照；不重复评分 | 深入完成 | 仅报告 |
| [NanoFlow: Towards Optimal Large Language Model Serving Throughput](https://arxiv.org/html/2408.12757v2) | 2025-05-27 | v2 重要修订：细化 nano-operations 并发干涉识别和计算吞吐上界口径；不重复评分 | 深入完成 | 仅报告 |
| [CMoE: Converting Mixture-of-Experts from Dense to Accelerate LLM Inference](https://arxiv.org/html/2502.04416v2) | 2025-05-27 | v2 重要修订：在相同名义专家占比固定/变化配置下，拆出 FFN 与全模型成本并增补轻量恢复对照；不重复评分 | 深入完成 | 仅报告 |
| [PacTrain: Pruning and Adaptive Sparse Gradient Compression for Efficient Collective Communication in Distributed Deep Learning](https://arxiv.org/html/2505.18563v1) | 2025-05-27 | 各 worker 共享固定梯度索引，以同一顺序打包后仍可 all-reduce；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Skip-Thinking: Chunk-wise Chain-of-Thought Distillation Enable Smaller Language Models to Reason Better and Faster](https://arxiv.org/html/2505.18642v1) | 2025-05-27 | 将分块训练粒度与推理时是否显式生成中间块拆开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Scaling Laws for Gradient Descent and Sign Descent for Linear Bigram Models under Zipf's Law](https://arxiv.org/html/2505.19227v1) | 2025-05-27 | 长尾频率下词表大小改变确定性 GD 与 sign descent 达到相对误差的步数；2 + 1 + 3 = 6 | 标准完成 | 仅报告 |
| [Communication-Efficient Multi-Device Inference Acceleration for Transformer Models](https://arxiv.org/html/2505.19342v1) | 2025-05-27 | 本地 token 保持原精度、只压传出的表示，训练吸收跨设备精度差；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MiniLongBench: The Low-cost Long Context Understanding Benchmark for Large Language Models](https://arxiv.org/html/2505.19959v1) | 2025-05-27 | 区别小样本直接排名、基于已测模型的全量分估计及极端压缩偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [The Limits of Preference Data for Post-Training](https://arxiv.org/html/2505.19964v1) | 2025-05-27 | 即使名次无噪，共享有限路由仍可能需要跨题效用差距才能选对整体策略；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-RLHF`，[Ch31 · 输入证据与评分资产](../../../../books/part-04-training-system/31-rlhf.md#输入证据长背景与可更换的评分资产) |
| [GPUMC: A Stateless Model Checker for GPU Weak Memory Concurrency](https://arxiv.org/html/2505.20207v1) | 2025-05-27 | 防御性 GPU 并发验证须以所支持的 scoped-RC11 语义及可探索执行为保证边界；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 · Kernel Verification](../../../../books/part-05-inference-system/49-tensorrt-llm.md#kernel-verification-需要从孤立输入扩展到-modelkernel-interface) |
| [Does quantization affect models' performance on long-context tasks?](https://arxiv.org/html/2505.20276v1) | 2025-05-27 | 权重量化的平均分无法替代按语言、上下文长度和任务的回归，长输入检索与长输出行为分别验；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 · 量化发布必须按语言与任务切片](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化发布必须按语言与任务切片) |

## 4. 证据与知识整合

表内首次材料均为 05-27 New 的 v1；重要修订为同日 Replacement 的精确 v2。精确公告序号、原件位置及未采纳范围见[证据索引](../_sources/daily-20250528/RESEARCH.md#初筛首批独立准入及证据索引)。

### [NSNQuant: A Double Normalization Approach for Calibration-Free Low-Bit Vector Quantization of KV Cache](https://arxiv.org/html/2505.18231v1)

§3 先以 token 归一、channel 居中、再归一和 Hadamard 变换规整统计，再用合成标准正态向量构造共享码本；免的是针对模型数据的码本校准，不是免离线训练或运行时的缩放元数据。§4 的困惑度、LongBench 与效率对照要分开读；T5 第一归一化比第二步影响大，早层并不都符合标准化假设。选量化方案时值得比较校准敏感度，但证据不足以把这个具体码本与量化档位写成稳定部署规则。

### [PM-KVQ: Progressive Mixed-precision KV Cache Quantization for Long-CoT LLMs](https://arxiv.org/html/2505.18610v1)

§3 区分动态把旧 KV 降到更低位、按 Transformer 块敏感度分配精度，以及短校准样本向较远 RoPE 位置插值。T2 中 AIME-2024 的 70B 蒸馏模型 pass@1，16-bit/KIVI 2-bit/PM-KVQ 2-bit 分别为 69.14/51.88/64.79%；设置使用 8×A100 80GB 上的 fake quantization（§4.1.3），不能证明真实 HBM 占用、带宽、延迟或 MLA。保留这项质量对照，不采用为新的运行时机制。

### [WorldEval: World Model as Real-World Robot Policies Evaluator](https://arxiv.org/html/2505.19017v1)

§3 将策略头输出动作前的 latent 加入 WAN 2.1 的视频条件，再用生成画面评估任务成功。§4 的配对实验和 Fig.4 支持给定操作任务里的相对排序信号，目的并不是逐轨迹复现真实执行。Appendix A 的物体形变、出现和消失会改变评分，少数异常案例不提供安全检出率。只报一种有限代理评估，不拿来替换实机试验或控制权限。

### [DREAM: Drafting with Refined Target Features and Entropy-Adaptive Cross-Attention Fusion for Multimodal Speculative Decoding](https://arxiv.org/html/2505.19201v1)

§§3–4 以 cross-attention 给 draft 读 target 特征，用注意力熵选择蒸馏层，另在 draft 路径减视觉 token；目标侧仍负验证责任。T1 及消融显示收益随模型、OCR 类任务、温度与压缩比例变化。受测 NVIDIA 环境的 decode 加速不代替视觉编码成本、并发和 SLO；不把配置写成通用多模态 spec recipe。

### [100-LongBench: Are de facto Long-Context Benchmarks Literally Evaluating Long-Context Ability?](https://arxiv.org/html/2505.19293v1)

§3 用同类干扰文档拉开输入长度，QA 做无上下文对照，再用模型短窗分数作基线；T4–5 显示高基础分和长窗保持能力不是同一排序。短窗基线本就低时，归一化后的变化不稳；干扰文档的设计改变了实际任务，不能把这个单一分数推广到真实负载。保留评价反例，暂不把 LongScore 引入 Books 作为基准标准。

### [Accelerating Prefilling for Long-Context LLMs via Sparse Pattern Sharing](https://arxiv.org/html/2505.19578v1)

§§4–5 观察到部分 head 的模式相似关系在作者任务间较稳定；运行时动态构造少数代表 head 的稀疏模式，让相似 head 共享 mask，不共享计算输出。§6 的单 A100、Llama/Qwen 长输入对照和 T2 消融支持指定分组的速度/质量取舍，不证明任意 head 可互换，也没验证多卡 pattern 通信或 decode。仅保留这组局部选择证据。

### [TailorKV: A Hybrid Framework for Long-Context Inference via Tailored KV Cache Optimization](https://arxiv.org/html/2505.19586v1)

§§3–4 给依赖全局信息的层保留全 token 低位 KV，给只依赖少量关键 token 的层保留高精度 host KV，靠 query 选择并回读。§5 的 A100 80GB/3090 24GB 双配置和 Table 4 是 decode 路径的比较；原文给出的 CPU–GPU 链路差异、prefill 传输无法完全重叠及超长场景下部分基线 OOM 都限制直接横比。保留方法级实例，不由单卡放得下推出长期通用分层或净收益。

### [MoESD: Unveil Speculative Decoding's Potential for Accelerating Sparse MoE](https://arxiv.org/html/2505.19645v1)

§3.1 把每轮实际提交量与 target multi-token/single-token 前向时间分开；§3.2–3.3 给出条件模型：小 batch 下 verify 可能引入大量新专家，中等 batch 普通 decode 已覆盖大部分 experts、FFN 仍受内存限制，更大 batch 计算占比上升。§4 的两种未具名 80GB GPU、Qwen2-57B-A14B/0.5B、FP16、MT-Bench/HumanEval 短输入支持这种趋势；人工改小 top-k 会把比重推给 attention，不能当作新训练稀疏模型的同质量实测。Ch48 在通用 expert-union 成本与 kernel 有效带宽反例之间写入这条条件关系，保留普通 decode/缩短 draft 退路；不采用固定 batch 转折点或倍率。

### [Long-Context State-Space Video World Models](https://arxiv.org/html/2505.20171v1)

§4 用空间块缩短时间上相邻帧 token 的扫描间距，分块状态保留远期痕迹、局部帧窗补足视觉相互作用；训练随机保持过去一段干净，只用 noised frames 计算去噪损失。T2–5 分开检验 Memory Maze 检索、续走与 Minecraft 续走；完整历史的 causal baseline 在 Maze 质量仍强，且不分块、极小块和取消特殊训练各有退步。Fig.8 测单次 local attention 与 SSM 更新，§6 不支持实时或训练长度之外的记忆。Ch25 已在空间/时间如何共同构成状态处加入这条有界替代分支，未把合成视频质量当作真实环境状态。

### [FLAME-MoE: A Transparent End-to-End Research Platform for Mixture-of-Experts Language Models](https://arxiv.org/html/2505.20225v1)

§§4–6 在作者固定路由结构及训练设置下对比预算，借可追溯 checkpoints 分开统计专家功能、方向性的共激活和路由重合。早期路由趋于稳定与后续专家分工持续增长并不矛盾；其与最终 checkpoint 的重合是回顾性度量，不表示训练过程中已知该冻结哪个 router。仅报有开源依据的观察，不把单套配置当通用 scaling 或部署策略。

### [Think Before You Accept: Semantic Reflective Verification for Faster Speculative Decoding](https://arxiv.org/html/2505.18629v1)

§3.1–3.3 在一次前向里计算原始和反思路径，再用融合后的概率进入后续采样；即使复用原 accept/reject 算法，分布也是融合后的目标，不保证原分布等价。§4 T1 的 Llama3 大小配对及对话/数学/代码任务给出部分质量退化，§7 还指出接受长度方差增加；多一份验证路径不是等成本。保留为有损质量/吞吐实验，不纳入 exact speculation 合同。

### [ProphetDWM: A Driving World Model for Rolling Out Future Actions and Videos](https://arxiv.org/html/2505.18650v1)

§3 从短于视频预测窗的实际控制条件生成后续 action latent，再用联合训练的扩散 transition 预测画面；§4/T2–4 在 nuScenes 检查单视角生成、速度/转角误差及拆除 joint training。续写依赖日志策略分布，不等固定新 action 段的因果干预；原文也未给闭环驾驶或安全验证。仅报联合预测分支，不作为世界模型状态权威。

### [Continuous Self-Improvement of Large Language Models by Test-time Training with Verifier-Driven Sample Selection](https://arxiv.org/html/2505.19475v1)

§3 把同题采样后的高分伪标签累进写入 LoRA，而非只返回重排第一项；§4 T1–2 把原基座、只重排、改 adapter 分开，限 1–3B 模型、数学任务和数学 verifier。复制多个答案、评分与梯度更新都付费；低基础绝对准确率上的相对涨幅不能外推，固定基座不等更新后的 adapter 无遗忘或跨会话可共享。只报告局部在线适配，未验证适配安全、隔离或延迟。

### [Memory-Efficient Visual Autoregressive Modeling with Scale-Aware KV Cache Compression](https://arxiv.org/html/2505.19602v1)

§3.2–3.3 分当前 token map 与已生成尺度残留，按每个尺度的层内注意力选择性分配 K/V，并非把所有图像前缀等比例丢弃。§4 Infinity 2B/8B 上的全 cache、滑窗、StreamingLLM、SnapKV、PyramidKV 对照支持特定生成族的质量/驻留取舍；SSIM、FID 或名义 KV 预算不证明逐像素无损、视觉细节任务的最差保真或全服务显存。只记录 VAR 场景，不把角色命名扩张成独立通用机制。

### [Skrull: Towards Efficient Long Context Fine-tuning through Dynamic Data Scheduling](https://arxiv.org/html/2505.19609v1)

§§3–4 以 DP 全局分配协调每组 microbatch，再在已有 CP group 内并排执行 local 短样本与 distributed 长样本，使独立工作覆叠；§5 的 Qwen2.5 0.5B/7B、4×8 H100、DeepSpeed ZeRO-2 平均迭代时间包含同一设置下开启两步优化，比值随长度人口和 CP/batch 配置变化，不是收敛或跨硬件结论。Ch36 已解释按样本长度选择是否值得支付 CP 通信、在固定布局与规划成本下保守回退；本论文的组内计算重叠作为报告实例保留，不新增一份分布式调度机制 owner。

### [Diagnosing and Mitigating Modality Interference in Multimodal Large Language Models](https://arxiv.org/html/2505.19616v1)

§3 固定任务信号、改动无关模态，测已能单独回答的问题在联输入下是否退步；§§4–5 训练加入模态专属样本及一致性条件，T1–3 同时看正常 VQA 和受干扰的一模态任务。无关模态的定义和样例构造限制测到的条件依赖；不由受测 LLaVA/InstructBLIP/Qwen2.5-VL 断言所有跨模态交互都成为因果真值。仅报可复用的诊断对照，未采用具体扰动生成实现。

### [Interleaved Reasoning for Large Language Models via Reinforcement Learning](https://arxiv.org/html/2505.19640v1)

§3/T5 区分格式、最终答案与条件中间奖励，先有轨迹再在可识别的中间答案上发信用。§4/T2 联合测任务准确率和提早给出答案的程度：Appendix E.2 的 **TTFT 是首答案 token 在总序列中的归一化位置，并非毫秒**。因此只支持输出序和局部质量改变，不采用摘要的下降比作为服务 TTFT；这不是 serving 调度实现。

### [Leveraging Importance Sampling to Detach Alignment Modules from Large Language Models](https://arxiv.org/html/2505.19700v1)

§2.2 的重要性加权需要被调目标由 proposal 支持，独立训练的 residual 不能恢复 proposal 漏掉的路径。§2.3–2.4 为输出延迟将整序列候选再采样替换为 token-level 迭代近似。§4/T3–4 的 Llama/Qwen 监督或偏好任务与判分器只支持有限设置，§5 的训练费估算也不能抵两个模型的实测生成费用。仅报底座与对齐可分离的条件分支，不当任意底座复用或输出概率等价保证。

### [ESLM: Risk-Averse Selective Language Modeling for Efficient Pretraining](https://arxiv.org/html/2505.19893v1)

§3 计算同一批次的 token entropy/loss，阈值选取反传位置，不需要外部 scorer；§5 在 124M–774M GPT-2、OpenWebText/SlimPajama 上对照普通 CLM 和在线选择。关键反例是 App D.3 T7：124M、A100 80GB、标称约 3e17 FLOPs 的同预算组，ESLM 两个变体约 13.5 小时、CLM 9.32 小时；训练 FLOPs 与实际稀疏 kernel/选择费用不相等。只记录受测权衡，不推广为大模型净节省或通用鲁棒优化。

### [Iterative Self-Incentivization Empowers Large Language Models as Agentic Searchers](https://arxiv.org/html/2505.20128v1)

§§2–3 将 think/search/record 路径作为隐变量，由输出奖励重权，再在同一策略下恢复采样；论文的有界目标收敛论证不保证有限 rollout 与近似更新单调改进任务质量。§§4–5 受限于文本 Wikipedia＋ColBERT 检索、冷启动监督和匹配检索数量的 QA 对照；App A 指出每步检索可能多余。保留作为训练轨迹的局部方法，不把重权收敛扩张成更少调用或真实工具泛化。

### [SliM-LLM: Salience-Driven Mixed-Precision Quantization for Large Language Models](https://arxiv.org/html/2405.14917v2)

Replacement #1562；[v1](https://arxiv.org/html/2405.14917v1) 已有按组敏感量分位、组内校准、梯度变体和部署表，不把这些重列为今日首发。新增 §4.2 T4 用近似相同的 2-bit 平均预算对比 ILP 与 SBA，LLaMA-7B WikiText2 困惑度为 17.55 对 14.58；但 ILP 允许的 bit 组合与启发式搜索不同，并不证明后者是全局更优解。附 D T6 对比 KL 与 MSE 打分；§4.3 T5 的 A800 部署仍有轻微速度退化，1-bit 需额外存储和计算。本次只报在已有机制上的新对照，不采用为普遍位宽分配规则。

### [NanoFlow: Towards Optimal Large Language Model Serving Throughput](https://arxiv.org/html/2408.12757v2)

Replacement #1628；[v1](https://arxiv.org/html/2408.12757v1) 已有 nano-batch 调度、成本模型、大 batch 及自动搜索。v2 §4.1.1/T3 将单核性能曲线与并发访问共享资源的干涉分别处理，摘要相对于理论最优的覆盖区间下限由 59% 变为 50%，1.91× 主数不变，不能把改写当改进。§3.4 T2 验证的是 LLaMA-2 70B/8×A100、dense batch 2048；§6.2 同时计入输入和输出 token 的离线吞吐，§6.3 是每请求端到端时间除以该请求输出长度、再取平均，低请求率可更慢。只保留修订后的费用和分母说明，不外推到小批量、每 token 第一次响应延迟或任意 GPU。

### [CMoE: Converting Mixture-of-Experts from Dense to Accelerate LLM Inference](https://arxiv.org/html/2502.04416v2)

Replacement #1859；[v1](https://arxiv.org/html/2502.04416v1) 已有基于激活的专家划分、免训练 router 构建和轻量回调。v2 T3 将 S1A1E8 的 25% 激活分解为内存受限下 FFN 3.6×、全模型 1.5×；同为 25% 的 S1A3E16 更慢，T5 中同占比不同划分也有困惑度与任务退化差异。§4 在单 GPU 测速（具体型号及完整服务并发未披露），配套部署效果不能与评估 LoRA 数据费用混为一谈。该修订收紧稀疏比例作为费用代理的用法；只记录配置依赖，不把“75% 激活近 dense 困惑度”扩大为普遍无损转换。

### [PacTrain: Pruning and Adaptive Sparse Gradient Compression for Efficient Collective Communication in Distributed Deep Learning](https://arxiv.org/html/2505.18563v1)

§III 的共同 pruning mask 让各 worker 对应坐标一致，把稀疏梯度压成同索引顺序的稠密小张量再求和；与独立选 TopK 后交换索引不同。代价是固定掩码限制优化空间，附加的随机 ternary 量化增加方差。§IV 的八 A40/虚拟网络限带宽试验实读是 CIFAR-10/100 的 VGG/ResNet/ViT；时间口径为到目标准确率，不是 LLM convergence。保留这个通信兼容设计实例，不据摘要对语言模型的描述修改通用分布式训练结论。

### [Skip-Thinking: Chunk-wise Chain-of-Thought Distillation Enable Smaller Language Models to Reason Better and Faster](https://arxiv.org/html/2505.18642v1)

§4 先按 chunk 训练，再用去块后能否答正确构造 skip 数据；后续训练仍看完整 rationale，不能将省略解释等同证明模型内部完成了同一推理。§5 T1/T4 的 GPT2-base 等小模型上，复杂数学能省的块较少，部分简单切分会降准确率；贪心分块和反复造数据都有成本。作为特定蒸馏策略报告，不外推精确推理因果、真实 serving TTFT 或公开解释忠实度。

### [Scaling Laws for Gradient Descent and Sign Descent for Linear Bigram Models under Zipf's Law](https://arxiv.org/html/2505.19227v1)

§2 的 one-hot 线性 bigram 最小二乘与边缘、条件频率幂律假设，使 §§3–4 可比较确定性 GD 和适选步长的 sign descent。Zipf 指数 1 时，低相对误差下前者的词表维数依赖近线性，后者约平方根；Fig.2 为有限维、OpenWebText bigram 的有限对照。不是交叉熵 Transformer、随机梯度、真实 Adam 或 GPU 墙钟的定律；只报该优化子问题，不用它改变预训练配方。

### [Communication-Efficient Multi-Device Inference Acceleration for Transformer Models](https://arxiv.org/html/2505.19342v1)

§3 每台设备持完整模型，注意力读全精度本地 token 与低位 VQ 重建的远端 token；噪声只加在适配训练，推理关闭。生成任务分布式处理输入，后续自回归 decode 回到单设备。§4 用 ViT/GPT2 的任务质量对照；时延以 12 层编码/输入处理路径及受限带宽的四设备模拟为主，不是全请求 GPU 部署或跨节点自回归加速。报告精度分工和通信条件，不把特例写成通用并行执行策略。

### [MiniLongBench: The Low-cost Long Context Understanding Benchmark for Large Language Models](https://arxiv.org/html/2505.19959v1)

§§3–4 从 LongBench 的已测模型表现学习条目分组；237 个保留样本的直接排名与再估计全榜分数分开，文中的相关系数约 0.95 与最高约 0.97 对应不同读法。20 个模型参与构造，另在未参与模型上做排名对照；§5 极端压缩破坏相关性，Limitations 还指出预先获得全榜表现要负担 API/GPU 成本。作为回归筛查而非绝对得分、低频退化或新模型族的覆盖替代，故仅报告。

### [The Limits of Preference Data for Post-Training](https://arxiv.org/html/2505.19964v1)

§2 固定有限的预训练能力集合，只改变经受限表示的路由；§3.1 Example 3.2 的折中能力即使每题均非第一，也可能合计得分最高。§3.2 Theorem 3.3 / App A.1 支持存在保持各题排序、却改变整体最优路由的效用，哪怕反馈完整无噪；Theorem 3.4 属另一噪声假设，不把其下界直接并入第一命题。§4 的实验例不证明真实模型中直接可观测这些能力，不用作 RLHF 普遍无效的断言。Ch31 在比较强度段之前实际写入共享决策的适用边界，独立写后复核通过。

### [GPUMC: A Stateless Model Checker for GPU Weak Memory Concurrency](https://arxiv.org/html/2505.20207v1)

§§3–4 将作用域包含纳入所支持的弱内存模型，§4.3 关于探索与覆盖的结论受该形式系统约束。§5 在 CPU 上对 LLVM IR 做有界防御性检查，循环按给定次数展开；检出受测 race 或 barrier divergence 并不是任意真实 GPU/驱动/未展开路径的正确性承诺。Ch49 已把 barrier scope 与参数化 happens-before 纳入 verifier 资格，并明确模型缺项和搜索规模边界；此处保留一个独立实例，不增第二个 owner 或操作性复现。

### [Does quantization affect models' performance on long-context tasks?](https://arxiv.org/html/2505.20276v1)

§§2–3 将五个 Llama/Qwen 模型，与 BF16 相对的 FP8、GPTQ-int8、AWQ/GPTQ-int4 和 BNB-nf4 结果按输入长短、语言与任务分开。Ruler、OneRuler 等长检索与 CS4/FActScore/故事生成并非同一口径；例如某些 4-bit 检索切片明显下跌，AWQ/GPTQ-int4 在 CS4 并未同幅退化，低基线与无可验证答复也影响落差。作者未隔离长位置数值误差为唯一原因；论文质量对照不证明已验证推理 SLO。Ch49 已要求量化 artifact 按语言和任务分片放行、样本不足标未知，本次补证不改规则。

## 5. 缺口与下一步

- TailorKV v2 仅邻近提交端有修订信号，已[定点比较](../_sources/daily-20250528/RESEARCH.md#当前明确续跑位置)，未发现改变已采命题的证据，仍保留该窗 v1。
- **终态保留项**：arXiv 官方 New/Cross 已恢复，同一捕获的替换尾页未在归档 API 找到；如出现具名修订信号，按其 arXiv ID 定点重开。机构目录缺口只在获得带日期的历史源片或具名原件时补查。腾讯混元和指定 Google 单件及同身份替代入口仍停查，仅在用户解除后重开。这里及下列日期缺口均不用于正面证据或 Books，不支持无遗漏断言。
- [PaSa](https://seed.bytedance.com/zh/public_papers/pasa-an-llm-agent-for-comprehensive-academic-paper-search) 原始正文在 1 月已公开，Seed 05-27 项连到不带版本的 PDF；[arXiv v2](https://arxiv.org/abs/2501.10120v2) 的 05-27 日期是提交（11:01:29 UTC），晚于当日 10:02:26 UTC 公告快照。v2 有重列对照抽样口径，但无证据把 v2 正文公开归本窗。只在找到精确 v2 对应的带日期公开公告时重开其修订资格，不回填首公开。
- EMLoC 的 [05-23 作者 repo 版本](https://github.com/Zehong-Ma/EMLoC/blob/0aefa60e92b24328825c48a1c87f515821e8c70c/README.md) 明示 05-04 已发布论文和代码，但 repo 创建时间为 05-23，两者不应混作精确公开日。本日 arXiv 列表只证明本渠道上架，与可读会议稿未见本日实质增量；不计作本窗首发。确切较早归属待有带版本、带日期的公开正文或官方公告后再定，不支撑当前候选与 Books。
- 窗外线索：DeepSeek R1-0528 官方 2025-05-28 发布，供对应日期独立判定。本报告不采用。

## 6. 复核

复核者：`/root`（非日报作者，独立首批、日级和三处 Books 写后复核）

结论：通过

已对上全部 31 个候选在官方 New 或 Replacement 的行、精确版本与日期，并核准入、必要方法、实验口径、取舍和 Books 处置。抽检图学习综述、OmniGenBench、仅教师文字相似的 Causal Distillation 与具名版本差额；发现的十条同日线索补审后八项纳入，EMLoC 按可核前稿线索隔离，未重扫整类。Ch48、Ch25、Ch31 的实际正文、来源及相邻论证均独立读回。机构目录缺口与停查不算覆盖；V3 校验另验。
