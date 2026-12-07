# Daily Research — 2025-01-17

**规范：** V3
**窗口：** 2025-01-16 ～ 2025-01-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:09:55+08:00

## 1. 结论

作者完成 28 个本窗独立家族的精确 v1 正文审阅（25 标准、3 深入）：Books 实际整合 2 项、已有覆盖 7 项、仅报告 19 项。Aegis2.0 因更早的同核心公开活动退出候选；另外 6 个证据有潜力的家族因首公开日期未定而隔离，不进入上述计数。

GAU-α 的温度与余弦分数校准改善特定掩码任务，未证明一般 LLM 的 64× 上下文；同一 decoder 可切换生成、填空和表示，但 MAGNET 续写重复率仍高于基座。Books 新增剪枝 LoRA 中精确重算与因子近似梯度的区别，以及可复算环境中探索与利用缺口的离线拆分。

## 2. 来源覆盖

详细查询、题摘与排除停点见 [发现与筛选](../_sources/daily-20250117/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [News](https://openai.com/news/) 现有索引；日期定点查模型/训练/系统；[官方产品记录](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)定位 Tasks 01-14、Canvas 01-15 与 personalization 01-17，未将 UI 发布计为模型机制 | 受阻 | 产品记录不覆盖同期研究目录；需当时的官方日期片段，非零命中 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 与 [Alignment](https://alignment.anthropic.com/) 当前索引；日期定点 Claude/Agent/模型可靠性至现有首层与搜索结果，无 01-16 可复查的历史研究档 | 受阻 | 需当时的官方日期范围或历史目录，非零命中 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Research Publications](https://research.google/pubs/) 首层与 [Google Research 2025 年 1 月博客归档](https://research.google/blog/2025/01/)；01-16 [ZeroBAS](https://research.google/blog/zero-shot-mono-to-binaural-speech-synthesis/) 已核为旧单声道 vocoder 与几何重映射的空间化应用，未形成通用音频基础模型增量 | 受阻 | `FDruZlKWUb` 按授权不查、不重试、不找替代；其他入口可做部分完成，不作该家族的零命中 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 现有首层和日期定点；[01-16 SAM 2 创意案例](https://ai.meta.com/blog/josephine-miller-designer-meta-segment-anything-2/)仅复用旧模型，无独立实现或可比评价变化 | 受阻 | 案例已关闭，但缺 1/16 同期 Research/FAIR 发布序列 |
| SRC-QWEN | [博客历史第 4 页](https://qwenlm.github.io/page/4/) 的北京时间顺序从 01-21 跨至 01-14（相关标题区间），下一相关上下文发布 [Qwen2.5-1M](https://qwenlm.github.io/blog/qwen2.5-1m/) 01-27 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方 News](https://www.deepseek.com/en/news/) 已恢复当时序列；[DeepSeek App](https://www.deepseek.com/en/news/deepseek-app/) 官方 01-15 日期，接用 V3，无模型机制变更；[R1](https://deepseek.com/en/news/deepseek-r1/) 01-20 | 已检查 | 无 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 首层日期及 [Kimi-k1.5 仓库](https://github.com/MoonshotAI/Kimi-k1.5) 定点，仓库创立字段为 01-19 15:42:57 UTC、正文后于本窗，不用当前类别页为 01-16 证明零结果 | 已检查 | 无具名在窗缺口 |
| SRC-TENCENT-HUNYUAN | 按授权本次不查腾讯混元整源、项目别名或替代入口 | 受阻 | 需明确恢复授权以及可读的同期官方目录或用户批准的原件；不是零命中 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首层、[GLM-4 Releases](https://github.com/zai-org/GLM-4/releases) 与 [官方发布说明](https://docs.z.ai/release-notes/new-released) 的 GLM/训练/系统日期定点，现有条目未给可核 01-16 材料 | 已检查 | 无具名在窗缺口；不以现有 Research 专题列举作为当时完整发布史 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 与 [论文目录](https://seed.bytedance.com/en/public_papers) 当前入口 + 语音/长上下文/多模态日期定点；[实时语音公告](https://seed.bytedance.com/en/blog/doubao-realtime-voice-model-is-available-upon-release-high-eq-and-iq) 是 01-20；1/12–14 用户评测期不是发布日期 | 已检查 | 无具名在窗缺口 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 首层及 [千帆官方变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月) 的 01-16 版本；模型名、版本、资源类型、`urlSuffix` 字段及 SFT 对 InternVL2.5-8B 支持，不披露足以判断的训练/资源机制 | 已检查 | 无具名在窗缺口；仅作为接口范围事实排除 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 的模型及论文列表与[首个 MiMo 仓库](https://github.com/XiaomiMiMo/MiMo) 定点，仓库创立字段为 2025-04-26 UTC，最早家族在 4 月而非本窗 | 不适用 | 本窗尚无此源 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimax.cn/blog) 至 [MiniMax-01 中文原帖](https://www.minimax.cn/blog/minimax-01-%E7%B3%BB%E5%88%97)、[Agent Tech Blog](https://code.minimax.io/docs/techblog) 与 [项目](https://github.com/MiniMax-AI/MiniMax-01)；MiniMax-01 原帖 01-15，v1 同 DOI 包络也仅落 01-15，排出本窗 | 已检查 | 无具名在窗缺口 |
| SRC-ARXIV | 约定 12 分类的专题标题和完整 v1 题摘、官方 Jan 分类索引 / arXiv abs 与精确 DOI；DataCite 01-15、16 UTC 两日 4 页及 4 专题 17 页延迟登记补检，均按元数据停止 | 受阻 | 可限定日期的材料全部继续处理；少数日期跨界、缺同期日期原件的材料隔离，具体见 §5 |
| SRC-OPENREVIEW | 具名触发仅 RLHS [论坛](https://openreview.net/forum?id=Io0ECcgFkh)与已知同文附件、API 的 notes/edits；[ICLR 2025 官方决定日程](https://iclr.cc/Conferences/2025/Dates)显示 01-22 AoE 不在本窗，不扫大会；指定家族不查询 | 受阻 | RLHS 的首次公开可见时间、以及授权不含的 `FDruZlKWUb`，见 §5 |
| 表外：[CVF WACV](https://openaccess.thecvf.com/WACV2025) | 仅为 SCOT 定点找[同题会议原件](https://openaccess.thecvf.com/content/WACV2025/papers/Jawade_SCOT_Self-Supervised_Contrastive_Pretraining_for_Zero-Shot_Compositional_Retrieval_WACV_2025_paper.pdf) | 已检查 | 会议原件确认身份，不能证明该 arXiv v1 日期 |

未扫描每周来源；上述两项均为具名定点检查，没有扩扫会议或出版目录。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Information Entropy Invariance: Enhancing Length Extrapolation in Attention Mechanisms](https://arxiv.org/html/2501.08570v1) | 2025-01-16 | 分开点积温度补偿与归一化余弦分数，揭示小模型的长度稀释条件；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Attention Temperature](../../../../books/part-02-model/14-self-attention.md#attention-temperature-必须随-score-gap-结构校准) |
| [MAGNET: Augmenting Generative Decoders with Representation Learning and Infilling Capabilities](https://arxiv.org/html/2501.08648v1) | 2025-01-16 | 共享 decoder 权重，但让三种读写任务使用不同可见性与监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch18 已解释条件/目标隔离；这个训练配方的比较只支持受测基座，不替换该机制或通用部署合同。 |
| [LoRS: Efficient Low-Rank Adaptation for Sparse Large Language Model](https://arxiv.org/html/2501.08582v1) | 2025-01-16 | 保留前向稀疏支集，反向重算并用替代梯度重排大中间量；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-LORA` [完整 Step 预算](../../../../books/part-04-training-system/30-lora.md#从可训练状态预算走到完整-step-预算) |
| [Complexity Control Facilitates Reasoning-Based Compositional Generalization in Transformers](https://arxiv.org/html/2501.08537v1) | 2025-01-16 | 调整初始化与权重衰减后，同样能拟合的模型在未见组合与遮蔽干预中分化；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [存储与组合区分](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#记住两个事实不等于学会组合它们) |
| [MMDocIR: Benchmarking Multi-Modal Retrieval for Long Documents](https://arxiv.org/html/2501.08828v1) | 2025-01-16 | 页与布局两个标签层次，直接视觉与两种文本表示的同任务对照；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [视觉证据定位与粒度](../../../../books/part-07-agent/76-rag.md#视觉证据也必须有可追踪的-claimevidence-生命周期) |
| [Is Stochastic Gradient Descent Effective? A PDE Perspective on Machine Learning processes](https://arxiv.org/html/2501.08425v1) | 2025-01-16 | 非凸、退化梯度噪声下分开局部聚集、离开邻域与分布稳定；2 + 1 + 2 = 5 | 标准完成 | 仅报告：连续近似的条件化数学证据，未改变训练系统的优化配置。 |
| [Quantifying the Importance of Data Alignment in Downstream Model Performance](https://arxiv.org/html/2501.08496v1) | 2025-01-16 | 用 Task2Vec 匹配训练与目标域，并控制规模及训练条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对齐相关在所选分布有效；最强配比论断的训练/测试分离还未证明。 |
| [Adaptive Sampled Softmax with Inverted Multi-Index: Methods, Theory and Applications](https://arxiv.org/html/2501.08563v1) | 2025-01-16 | 已有 MIDX sampler 的梯度偏差/收敛约束和语言模型对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限目标计算证据，未验证现代大词表训练净收益。 |
| [Monte Carlo Tree Search for Comprehensive Exploration in LLM-Based Automatic Heuristic Design](https://arxiv.org/html/2501.08603v1) | 2025-01-16 | 对可执行启发式保留搜索树并允许回访弱分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：在有可运行裁决器的域，探索策略的有条件比较。 |
| [Towards Aligned Data Forgetting via Twin Machine Unlearning](https://arxiv.org/html/2501.08615v1) | 2025-01-16 | 按只保留合法样本的重训模型验证遗忘，而非把被删除样本答错当成功；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [浅层遗忘与干净重训](../../../../books/part-06-ai-infrastructure/72-security.md#unlearnability-与-unlearning-不能共用一个浅层遗忘分数) |
| [Disjoint Processing Mechanisms of Hierarchical and Linear Grammars in Large Language Models](https://arxiv.org/html/2501.08618v1) | 2025-01-16 | 同词汇、不同规则下做有方向的反向消融，并用无义词控制语义混杂；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [可读与因果干预的证据分层](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据) |
| [The Inherent Limits of Pretrained LLMs: The Unexpected Convergence of Instruction Tuning and In-Context Learning Capabilities](https://arxiv.org/html/2501.08716v1) | 2025-01-16 | 同基座、少样本提示与 SFT 的配对相关和示例可迁移性检查；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-SFT` [样本有效性的基座边界](../../../../books/part-04-training-system/29-sft.md#为什么少量高质量数据也可能有效) |
| [Transformed Low-rank Adaptation via Tensor Decomposition and Its Applications to Text-to-image Models](https://arxiv.org/html/2501.08727v1) | 2025-01-16 | 先用紧凑张量化全秩变换逼近目标权重，再用 tensor-ring 残差补其余；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图像适配预算的局部选项，未证明通用收缩开销或迁移。 |
| [Admitting Ignorance Helps the Video Question Answering Models to Answer](https://arxiv.org/html/2501.08771v1) | 2025-01-16 | 用反事实问句显式引入 unknown 监督，检验视频依赖的副作用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测 VideoQA 显式问句干预，不支持未知场景校准。 |
| [Exploring Task-Level Optimal Prompts for Visual In-Context Learning](https://arxiv.org/html/2501.08841v1) | 2025-01-16 | 将逐输入在线找示例替换为离线任务级 Top-K/贪心搜索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务固定、验证人口可得时的摊销例证。 |
| [Increasing Batch Size Improves Convergence of Stochastic Gradient Descent with Momentum](https://arxiv.org/html/2501.08883v1) | 2025-01-16 | 固定 LR/momentum 时逐步放大 batch 可压低有界方差项；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定参数下的梯度范数界，不等样本、墙钟或任务质量。 |
| [Disentangling Exploration of Large Language Models by Optimal Exploitation](https://arxiv.org/html/2501.08925v1) | 2025-01-16 | 按实际见到的状态构造 oracle，将总回报差分为探索和利用两份；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-PLANNING` [Subtask/Trial 分工](../../../../books/part-07-agent/79-planning.md#subtask-parallelism-与-trial-parallelism-解决的不是同一个等待) |
| [Applying General Turn-taking Models to Conversational Human-Robot Interaction](https://arxiv.org/html/2501.08946v1) | 2025-01-16 | 把语音回答内部准备与获准发言分开，词级与音频预测联合控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Furhat 受控人机对话，未证明广泛实时服务与抢话安全。 |
| [Trusted Machine Learning Models Unlock Private Inference for Problems Currently Infeasible with Cryptography](https://arxiv.org/html/2501.08970v1) | 2025-01-16 | 显式信息流、窄输出和无状态是可信模型中介的必要契约；2 + 2 + 2 = 6 | 标准完成 | 仅报告：信任假设提案，不提供 MPC/零知识级的证明或部署担保。 |
| [Compositional Generative Model of Unbounded 4D Cities](https://arxiv.org/html/2501.08983v1) | 2025-01-16 | 静态城市和交通实例分开表征、生成并按可见性合成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限城市编辑与生成架构，不能写成可行动的动态世界状态。 |
| [RepVideo: Rethinking Cross-Layer Representation for Video Generation](https://arxiv.org/html/2501.08994v1) | 2025-01-16 | 相邻层中间特征聚合和门控建立时空一致性的可测替代；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CogVideoX-2B 受限表示改动，没有可普适层合并规则。 |
| [Ouroboros-Diffusion: Exploring Consistent Content Generation in Tuning-free Long Video Diffusion](https://arxiv.org/html/2501.09019v1) | 2025-01-16 | 在滚动去噪中分别修复队尾结构启动、邻帧对齐和长程身份遗忘；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在受测 FIFO-DDIM 里的有条件 video coherence，未支持无限一致或生产提速。 |
| [SEAL: Speaker Error Correction using Acoustic-conditioned Large Language Models](https://arxiv.org/html/2501.08421v1) | 2025-01-16 | 把可追溯的首遍声学置信度接到二遍分说话人，并保证字序不改；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该 ASR/diarization 栈的声学条件与约束实例，非一般语音语言模型能力。 |
| [Vchitect-2.0: Parallel Transformer for Scaling Up Video Diffusion Models](https://arxiv.org/html/2501.08453v1) | 2025-01-16 | 视频 latent 与文本之间按阶段改变切分轴，组内 sequence 并行、跨节点 DP；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定多模态扩散栈的并行/显存对照；不把一组集群配置写成通用规则。 |
| [SuperSAM: Crafting a SAM Supernetwork via Structured Pruning and Unstructured Parameter Prioritization](https://arxiv.org/html/2501.08504v1) | 2025-01-16 | SAM 视觉 encoder 同时按层剪枝、按 MLP 宽度重排截短，得到可选共享子网；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ViT/SAM 一次训练多子网的资源实例，未证通用选择与部署加速。 |
| [The Devil is in Temporal Token: High Quality Video Reasoning Segmentation](https://arxiv.org/html/2501.08549v1) | 2025-01-16 | 把视频目标分到帧与时间两个 token，先选择证据帧再把 mask 向时序传播；2 + 1 + 2 = 5 | 标准完成 | 仅报告：像素跟踪局部实证，非通用时序理解或无错选帧。 |
| [SWSC: Shared Weight for Similar Channel in LLM](https://arxiv.org/html/2501.08631v1) | 2025-01-16 | 按通道共享原型并补低秩重构误差，改存储而未直接改推理运算；2 + 2 + 1 = 5 | 标准完成 | 仅报告：Q/K 权重压缩的局部质量对照，不称节省驻留或端到端执行。 |
| [Self-supervised Transformation Learning for Equivariant Representations](https://arxiv.org/html/2501.08712v1) | 2025-01-16 | 不同图像共享同一次变换监督，使表示保留可控制的变动而非都对增强不变；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [不变与等变](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#不变与等变忽略什么保留什么) |

## 4. 证据与知识整合

### [Information Entropy Invariance: Enhancing Length Extrapolation in Attention Mechanisms](https://arxiv.org/html/2501.08570v1)

§3.1 按可见支集长度调整 softmax 分数尺度，在高维向量近似固定半径等假设下抑制注意力熵随长度增加；§3.2 的 CosScale 是先归一化 Q/K 再控制角度权重，不是同一训练免改开关。§4.1–4.2 用 Wanjuan 专利、GAU-α 6 层、长度 64 训练/B=128（4×V100-SXM2-32GB）、掩码 token 预测/B=32 评价；不是开放续写，精度未披露、在线 batch/concurrency/SLO 不适用。Table 2 带 CosScale 时长度 4096 的 InfoScale/Softmax Plus PPL 为 44.07/44.08、ACC 均 0.34，Table 3 两者不带 CosScale 都退化到 PPL >500。支持“校准分数尺度与长度可能有用”，不支持仅 InfoScale 或更一般 LLM 的 64× 可用上下文，也不删除 dense 支集省计算。Ch14 已有固定尺度失配、score gap 临界温度与长度分桶回归，无需再加一种默认公式。

### [MAGNET: Augmenting Generative Decoders with Representation Learning and Infilling Capabilities](https://arxiv.org/html/2501.08648v1)

§3/Figs. 2–4 区分三类图：表示令已知 token 双向可见；待填 span 从两侧观察 context，span 内只读此前目标；所有 token 都是 span 时退化回 causal 续写。MNTP 对已知区做人为掩码并保留 next-token 读口；SSCL 学句向量；MSG 只监督 span。§4、Appendix C 对照 LLaMA-2-7B 与 LLM2Vec；同基座在 ROC Stories/WikiText-103 的掩码 span PPL 有改善，STS/CoNLL 的表示结果有利。开放续写的重复率表在 WikiText/ROC 低于 LLM2Vec，却高于 LLaMA-2-7B；§5 的知识测量也只覆盖受测 MMLU/常识任务及设定。不是共享 KV 可跨模式复用、并行生成 span 或 encoder 普遍可删；实际比较需分别做已知条件隔离、生成行为、表示质量与部署预算。Ch18 的 [右侧已知条件](../../../../books/part-02-model/18-decoder-only.md#已知右侧条件需要独立的可见性边界) 已解释跨层泄漏及 target 历史分离；MAGNET 保留为三目标组合的具体例证。

### [LoRS: Efficient Low-Rank Adaptation for Sparse Large Language Model](https://arxiv.org/html/2501.08582v1)

§2.2–2.4/Fig. 1/Alg. 1–2：普通 LoRA 可计算 `B X` 再乘 `A`；对 `A B` 的逐元素固定稀疏 mask 通常不能穿过矩阵乘，直接 SP-LoRA 要物化并暂存权重矩阵。LoRS 对前向保留 `M ⊙ (A B)`，反向重算并用 straight-through 梯度不再给 adapter 梯度乘 `M`，于是可先收缩 rank 小维度再结合，不生成完整 `dY Xᵀ`；这不是同一精确梯度的代数变形。§2.4 初始层逐一用梯度 SVD，仍有额外计算；Appendix A 与正文存储账不混同：autograd 保存 `X`，并不消除 mask/base/adapter 的实际驻留。§3/Figs. 3–4 以 Llama-3-8B、长度 512–2048、rank 16 的相应对照与 SPP/SQFT 分看 step 时间及 GPU 内存；总体实验使用 A800-80G/A6000-48G，单图硬件绑定与精度未明确，不拆取服务数字。Tables 1–3 的 2:4/非结构化剪枝、Llama-2/3 与多评价切片不认证任意 mask 下 STE 与精确反向等价，也没有部署 sparse-kernel 吞吐/SLO 对照。已整合进 `TRAIN-LORA` 的[完整 Step 预算](../../../../books/part-04-training-system/30-lora.md#从可训练状态预算走到完整-step-预算)：冻结支集仍可阻断低秩反向的重结合；先界定能否接受替代梯度，再对前向稀疏、训练资源、产物执行分开验收。已读回实际新增（`SF-2025-ARXIV-2501-08582`）：前接精确 MeSP 重算，后接 checkpoint 下沉，未把本训练分支写成部署 sparse-kernel 收益。

### [Complexity Control Facilitates Reasoning-Based Compositional Generalization in Transformers](https://arxiv.org/html/2501.08537v1)

§III–VI 的二锚点任务固定定义与组合 hold-out，改变初始化尺度与权重衰减；有同为训练/ID 可解但未见组合不同的解。§V 的 key-token / second-anchor masking 在不同阶段选择性破坏相应路径，不能从注意力图直接读出功能。§VI 的首层 Q 稳定秩及向量凝聚是伴随证据，不是任意模型的因果指标；§VII 的概念图生成、SCAN/COGS、算术及 SlimPajama 切片只分别考察迁移行为，不复制合成模型的内部因果识别。早停、初始化及正则预算需要共同记录。现有 Ch8 已拆开原子事实存储、桥接状态的受控组合和 OOD 判据；不在 Books 追加一个通用“小初始化 ⇒ 推理”规则。

### [MMDocIR: Benchmarking Multi-Modal Retrieval for Long Documents](https://arxiv.org/html/2501.08828v1)

§2–4 为同类文档问题分别定义 page gold 与 layout/bounding-box gold，评价集 1,685 个专家标注问题、313 份长文档，训练集的约 17.4 万问题则由多个数据源自动/半自动恢复，不混为金标。§6.1 用页 Recall@k 与区域框重合判定，§6.2–6.5/Table 5–6 的视觉模型对文本模型多数更强，但 backbone/训练不同；同一 ColBERT 的 OCR→VLM 文本对照更接近表示切换，页 macro R@1 40.3→45.8，区域 19.8→31.3，仍绑定转换器、抽取裁块与对应语料。§5 的 Col-Phi3 保留约 2,500 个视觉 page tokens 后作逐 token late interaction，不等随时低成本，索引/生成端 SLO 无对照。支持双粒度诊断，不以检索 recall 直接推 grounded answer。Ch76 已明确父页召回与区域消费分账、region locator/版本和实际 claim 支持均验收。

### [Is Stochastic Gradient Descent Effective? A PDE Perspective on Machine Learning processes](https://arxiv.org/html/2501.08425v1)

§1.1、§2–4、Appendix A 把均匀 mini-batch SGD 近似为带梯度协方差的 SDE/Fokker–Planck；有效噪声随学习率/批大小而变，协方差不必满秩。小噪声和局部凸性给邻域的 drift 聚集；平均退出时间的上下界依赖不同假设，其中上界需要某个方向保持正扩散及漂移控制；达到平稳分布或指数收敛另需全局约束/更强结构。不能把连续分布的局部结论写成离散 SGD 找到全局最优、逃逸必然或 AdamW/LLM 的调参规则。它解释了同一优化轨迹至少要区分早期收缩与跨盆探索，没有足够模型或训练对照改变 Books 中的实践。

### [Quantifying the Importance of Data Alignment in Downstream Model Performance](https://arxiv.org/html/2501.08496v1)

§2.2 用批次 Task2Vec embedding 的距离定义数据 alignment；§3.1 固定 51M GPT‑2、1.31B tokens 与超参，只换 USPTO/PubMed 或混合训练语料，多个目标损失随对齐度变化（Fig. 1）。§3.2–3.4 的 autoformalization 比较任务 PPL，不等 Lean 可执行性；小高对齐子集直接从 `debug1AF` 基准抽，且同名 benchmark 用于评价，原文不足以给互不重叠独立 holdout 的保证。相关和配比实验支持在独立目标域监控训练数据分布，不证明 Alignment coefficient 是普适质量度量或取代规模。

### [Adaptive Sampled Softmax with Inverted Multi-Index: Methods, Theory and Applications](https://arxiv.org/html/2501.08563v1)

§4.2–4.4 把类别向量拆成量化码字和 residual；精确 proposal 要消费每个桶的残差权重，廉价版本用桶内均匀和桶计数，带来残差相关偏差。§5 的梯度界与收敛比较有独立样本、损失光滑及有界性条件。§6.2/Table 4 用 Penn Treebank、WikiText-2、2 层 LSTM/Transformer、每次 20 个采样类，优于其它受测 samplers 而未普遍追平 full softmax。Fig. 7 的采样计时另用 batch 256、100 个样本、10 次 GPU 重复，不含聚类与索引初始化；不能推出训练全步省时，更不是 decode top-k 替代。

### [Monte Carlo Tree Search for Comprehensive Exploration in LLM-Based Automatic Heuristic Design](https://arxiv.org/html/2501.08603v1)

§3 把节点定义为可执行启发式，使用外部任务分数与访问次数选择、渐进拓宽、max backup，候选落地前要在同一裁决器和超时下执行。§4–5 开始 4 个根分支，单候选至多 60 秒，GPT‑3.5-turbo / GPT‑4o-mini 条件大部分用 1,000 次评估（在线 BPP 特例 2,000）、3 次独立运行、i7-12700 主机；Table 1/5 和搜索曲线支持有限任务内不丢历史分支的收益。候选试跑次数一致不等生成 tokens/API 时延相等，也不证任意评估器、搜索空间或开放 Agent 泛化。

### [Towards Aligned Data Forgetting via Twin Machine Unlearning](https://arxiv.org/html/2501.08615v1)

§II–III 用已知的不含新增样本的原模型给双生问题标记“仍可泛化的样本”，把 learned 难易分类迁移到原删除集合，依赖两集合可比而非已知真正 gold。§IV/Tables I–III 在 CIFAR-10/100、VGGFaces2 分类及小 ResNet/ViT 等上以干净重训为参照，对比 retained/test accuracy 与被删子集准确率差；在部分设置更接近重训，但同 aggregate accuracy 不等相同预测分布或无残余成员信息。只保留防御性验证结论，不转录攻击手段。Ch72 已明确行为屏蔽、影响与遗忘须分验，且优先干净重训。

### [Disjoint Processing Mechanisms of Hierarchical and Linear Grammars in Large Language Models](https://arxiv.org/html/2501.08618v1)

§2、§3/Figs. 2–4 固定几种层级/线性语法，在 English/Italian/Japanese 语法判断中先用估算的 indirect effect 选择前 1% MLP/attention 输出维，再比较同类、反类和随机维度的均值消融。对部分模型有选择性受损，语法组仍有非零 overlap，Qwen2-0.5B/Llama2 或部分 Japanese 不稳定；替代为无义词后部分选择性保留但更弱。只支持这种任务内的条件化功能分离，不辨识完整有序电路，不证人脑同构。Ch8 已要求分开探针与干预/实际原生算法。

### [The Inherent Limits of Pretrained LLMs: The Unexpected Convergence of Instruction Tuning and In-Context Learning Capabilities](https://arxiv.org/html/2501.08716v1)

§3/Table 1 拆 Base Direct、Gold Pipeline、FLAN Direct、SampleGen Direct 与将生成示例交给原 Base 的 SampleGen Pipeline；自身答案可能不因果依赖自生成示例，故替换消费者有诊断价值。§4–5/Appendix C 对 LLaMA-2 7B/13B、Mistral 7B 与多个 seed、相关和任务簇做对照，指标按任务选，部分生成答案用 BERTScore；比较的是按任务排序的相关而非对齐数据预算（Base 只见少量示例）。更换提示复杂度、语义标签和入训任务会影响表现，相关趋势保留；§7 预训污染未知、簇由人定义，不证明基座对任意新能力的硬上限。Ch29 已明确 SFT 选择、组合并稳定基础能力，样本量要条件化于基座支持，不将统计相关升级为能力定理。

### [Transformed Low-rank Adaptation via Tensor Decomposition and Its Applications to Text-to-image Models](https://arxiv.org/html/2501.08727v1)

§3 把受训权重写成可学习 transform 作用于冻结 `W0` 再加残差；tensor-train 矩阵能表达高秩变换，identity 初始化与 residual 零初始化保持初始函数，范数与 identity 约束另调。§4/Table 1/Fig. 4 在 SDXL/DreamBooth 与 SD v1.5 条件任务比较 LoRA/OFT/DoRA 等，报告参数数和保真/条件/多样性指标，未等价控制实际训练和推理重构费用；主张只及参数化的表达空间与图像任务。

### [Admitting Ignorance Helps the Video Question Answering Models to Answer](https://arxiv.org/html/2501.08771v1)

§IV 将不对应视频的问句变体和自然问答配对；多选增列 unknown，开放题另给 ignorance logit 避免普通类不平衡，训练中逐渐减少替换概率。§V/Tables I–II 比较同 InternVideo/All-in-one 等主干跨多个 VideoQA 基准的原任务 accuracy，并对普通文本扰动作对照；正向变化有限，部分干预仍可能意外可答，未知真实问题和独立置信校准未验（§VII）。不把训练拒答当作开放 VLM 的可信证据 gate。

### [Exploring Task-Level Optimal Prompts for Visual In-Context Learning](https://arxiv.org/html/2501.08841v1)

Methods/Experiments 的 Top-K 先以验证样本估每个示例的任务级分数，Greedy 再看追加例的组合分数，离线有标注过的验证费用。Table 1 与 Fig. 1 在视觉 few-shot 分割/单物体检测/着色、三次种子，用 oracle 和样本级/任务级候选比较；Fig. 1 的共同 prompt 占受测样本一部分，并非所有样本稳定最优。摊销依赖稳定任务和基础模型，数据漂移或罕见类型仍可能更适合查询级选择；数字不支持所有线上 ICL 质量或实时吞吐。

### [Increasing Batch Size Improves Convergence of Stochastic Gradient Descent with Momentum](https://arxiv.org/html/2501.08883v1)

§2–3/Thms. 3.1–3.4 比较 SHB/NSHB 在光滑损失、采样无偏且方差有界、学习率与 momentum 落规定范围时的最小期望梯度范数上界；固定 batch 界有噪声地板，若按规定增长可压低，不是固定 batch 必定无法收敛的下界。§4/Figs. 1–3 以单 A100 80GB 上 ResNet-18/CIFAR-100 等图像任务的 epoch/梯度范数、train loss 与 test accuracy 对照；每更新采样量不同，不证明等训练 tokens、等时间或大模型 AdamW 收敛/吞吐更好。

### [Disentangling Exploration of Large Language Models by Optimal Exploitation](https://arxiv.org/html/2501.08925v1)

§3.1 的确定性 MDP，把已探索状态子图上的最优可得回报 `R_exploit` 放在全地图最优 `R_max` 与 Agent 回报 `R_agent` 之间：前差衡量未找到有效状态/路径，后差衡量已知范围内未有效执行。Appendix A.4 的 solver 依靠可离线获得的地图、奖励和相同 horizon；不把 oracle 信息交给真实 Agent。§4/Table 1/Fig. 2 的 Dark Treasure Rooms 和受测模型/不同网格、提示，许多模型仍难较完整探索；覆盖率与是否找到高价值状态也不同，较长轨迹和非法 action 可能同时影响执行。已整合至 Ch79 [Subtask/Trial 分工](../../../../books/part-07-agent/79-planning.md#subtask-parallelism-与-trial-parallelism-解决的不是同一个等待)，写在跨尝试搜索之后、候选未来与真实状态之前（`SF-2025-ARXIV-2501-08925`）。读回确认把可复算的事后缺口与当时策略、真实状态和执行权限分开；原文一处大小号顺序与公式/定义相反，不按错误顺序推一般非负或开放执行能力。

### [Applying General Turn-taking Models to Conversational Human-Robot Interaction](https://arxiv.org/html/2501.08946v1)

§III–V 将流式 ASR 文本交 TurnGPT、双路音频交 VAP，并把实际 TTS 输出回馈活动预测；稳定部分转写可提前请求 LLM/TTS，但 turn-yield 门才允许播出，用户 backchannel 与真实抢话分别处理。§VI–VII/Table I 的 39 名英语受试者 within-subject、每次 7 分钟对照传统阈值，平均应答间隙 1.5s 对 2.2s，打断率 6.9% 对 16.6%。基线同时换了多项信号/策略，不能单归因一模型；预生成废弃的成本、各 ASR/LLM/TTS 版本及生产 tail SLO 未形成等条件对照。此准备与提交区分不授权真实外部操作。

### [Trusted Machine Learning Models Unlock Private Inference for Problems Currently Infeasible with Cryptography](https://arxiv.org/html/2501.08970v1)

§2–3 只在预先信任运行环境与模型、输入及输出允许集合独立施加、每次会话状态清除并隔离时讨论只放行结果的私有计算；这些都是需要硬控制的前提，不是模型会遵循提示即成立。§3.2 明确模型、运行时和侧信道的开放风险；§4–5 小例子与模型正确性测量不检验端到端机密性或恶意参与者安全。文章主要界定选择，不替换成熟密码学/受控可信执行。

### [Compositional Generative Model of Unbounded 4D Cities](https://arxiv.org/html/2501.08983v1)

§III/Fig. 1 将静态 BEV 语义及高度布局与逐帧交通 BEV 分开；背景场与建筑/车辆实例场各自生成，合成以掩码组合，不让每次动态变化都重新定义静态街景。§V 在作者 GoogleEarth/CityTopia 对照、不同相机渲染下测外观/跨视点和深度，真实深度以代理产生，消融只支持所测场景。§V-F 的方块/道路与渲染特性、交通模型自身也限制对一般开放环境的推广；没有以 agent 动作更新状态且可闭环纠错的验证。

### [RepVideo: Rethinking Cross-Layer Representation for Video Generation](https://arxiv.org/html/2501.08994v1)

§III-B–D 把相邻层 hidden 的聚合结果经 gate 融入后续 attention 表示，尝试减少层切换时的语义漂移；是有训练代价的结构修改，不是任意旧 checkpoint 的无损开关。§IV/Table I/人评把 RepVideo‑2B 与 CogVideoX‑2B 比较，VBench 的运动平滑/对象类别等有提升，但不同指标不等真实时间正确；层间热图/帧余弦是相关诊断，不证明唯一因果路径。§V 明示聚合有开销，不能据少参数推实时预算；项目 1/25 代码/权重发布另计，不改变论文家族的 arXiv v1 日期。

### [Ouroboros-Diffusion: Exploring Consistent Content Generation in Tuning-free Long Video Diffusion](https://arxiv.org/html/2501.09019v1)

§4/Fig. 2 在 FIFO-DDIM 队尾把倒二 latent 的低频同随机高频结合，再用 subject-aware 跨帧 attention 管邻域身份；历史 subject feature bank 的 EMA 与 gradient guidance 另管长程一致性，已提交帧不回滚。§5 绑定 VideoCrafter2、64 步/同长队列和 VBench（单场景 93 prompts×128 帧）；Tables 1–5 分看抖动、主体/背景、一致性和队尾/guide 消融；未有可比较端到端 SLO、内存与全费用证据。Tuning-free 仍有掩码、历史状态和求反向的推理开销；可继续出帧，不保证任意序列长度都稳定。

### [SEAL: Speaker Error Correction using Acoustic-conditioned Large Language Models](https://arxiv.org/html/2501.08421v1)

§III/Fig. 1 将 EEND 帧说话人 soft score 按转写对齐为词级置信，再用 dev 阈值把数值转为离散标签；Spkturn/Spkword 解码约束区别允许输出的转写词/说话人标签，保持文本内容而不是改 ASR 准确率。§IV–V/Tables I–II 用同 ASR/diarization 与 Mistral 7B Instruct v0.2 对照 Fisher、CALLHOME、RT03；原始概率甚至弱于不带声学条件，离散标签改善说话人差额，约束解码并非每个 split 优于全部方法。训练为 QLoRA、4×A10；未给线上多轮/尾时延。只采对齐信号可消费的条件，不外推声学标签适合所有模型。

### [Vchitect-2.0: Parallel Transformer for Scaling Up Video Diffusion Models](https://arxiv.org/html/2501.08453v1)

§III/V/Fig. 7 由 SD3 初始化，把视频/文本激活分开切片：VAE/patchify 按帧批分，再 all-to-all 重分片到同节点 SP；空间 attention 内切到 head，跨节点以 DP 为主；另比较 offload 与重算、FSDP 解决剩余预算。§VI-D/Table IV/Fig. 8–9 在 A100 80GB NVLink/IB、固定全局 batch 24 视频的作者配置比较布局及跨节点 SP；部分输入下 offload 带宽无法充分覆盖，需保留重算，所得 throughput 不能单归因切分，也不证明跨模型硬件更快或视频生成质量必然提升。2024-09 的 code/checkpoint 已独立公开；本文必要证据来自训练正文，不重复认定推理 artifact。

### [SuperSAM: Crafting a SAM Supernetwork via Structured Pruning and Unstructured Parameter Prioritization](https://arxiv.org/html/2501.08504v1)

§III 在 ViT-B image encoder 做概率化层退出及 Wanda 激活幅值排序的 MLP window，保留 prompt encoder/mask decoder 的结构；每 batch 以 sandwich rule 训练最大、最小和随机 subnet，再用 OpenTuner 按尺寸/目标品质搜索。§IV/Table I/Fig. 5 比较 100 个采样子网重排与层剪枝的质量—尺寸及达到目标所需步数，同一前训练模型的任务适配也会改变基线。最小尺寸、mIoU、能耗/步数都是受测数据与训练配置；正文对 mask decoder 冻结和联合优化措辞不一致，保结构事实不补训练参数权限；不能从参数数推一般部署时延。

### [The Devil is in Temporal Token: High Quality Video Reasoning Segmentation](https://arxiv.org/html/2501.08549v1)

§3/Fig. 2 在 Chat-UniVi/LoRA 中给各帧独立 `<SEG>` 与全视频 `<TAK>`，用相似度融合条件；线上先以 CLIP 定 anchor 并抽帧，再由 token 相似度和 SAM2 遮挡等分数挑 keyframe，SAM2 起始分割并递推 masklet。§4/Table 1、4–7 对 ReVOS/RVOS 等用 J&F，遮挡评分影响显著，但输入采样、骨干和传播也变；Appendix D 仍有快速运动、遮挡和混淆物体失败。支持按帧/时间证据职责作设计，不由局部 mask 指标签通用视频推理。

### [SWSC: Shared Weight for Similar Channel in LLM](https://arxiv.org/html/2501.08631v1)

§III/Figs. 2–3 将通道向量 k-means 化，保存原型与索引再用截断 SVD 误差补偿；加载时实体化原型并加 residual 后进入模型，不能把平均 bits 当执行精度或内核稀疏。§IV/Tables I–II 只测 Llama-2-7B attention Q/K 投影与 WikiText-2 PPL，低位 RTN 失败而 3-bit K 配置 RTN 仍可能更好；平均 bits 含作者存储口径，不是全模型显存和吞吐对照。聚类、残差、加载实体化与真实设备开销均须另验。

### [Self-supervised Transformation Learning for Equivariant Representations](https://arxiv.org/html/2501.08712v1)

§3 从原图/变换图特征产生变换编码，同一实际变换应用到不同图像形成 contrastive 正例，既不读取预定义变换数值标签，也仍由数据增强程序知道哪些成对施加了同一变换。变换表示再控制另一图像特征的等变分支，与不变和变换识别损失分开。§4/Tables 2–7 的 STL10/ImageNet100 与 ResNet 迁移/检测和同 loss 消融支持受限取舍，个别 crop 指标或数据集仍无优势；多图像 mixup 未覆盖，也不证明对未遇变换的群性质。Ch5 已解释面向消费者定义忽略/保留的选择，具体配方仅在本报告举例。

## 5. 缺口与下一步

以下为**本窗终态保留项**，不用于正面证据、Books 或无遗漏断言，也不支撑性能或安全保证。仅在取得对应材料后定点重开：

- **授权限制**：`SRC-TENCENT-HUNYUAN` 整源，及 `FDruZlKWUb` 指定 Google/OpenReview 家族，未请求、未重试、未绕查。只在用户明确重授权并提供同期可读官方目录、带日期原件或精确安全入口后定点恢复；不是零命中。
- **历史源范围**：OpenAI 已见正式产品日志但没有本窗同期 Research 查阅片段；Anthropic 的当前 Research/News/Alignment 首层无法复原 1/16 的目录边界；Meta 的具名应用案例已经关闭，不能替同期 FAIR Research 发布序列。只待有日期包络的官方研究索引、当时快照或用户批准的原件，按对应源的模型/训练/系统切片恢复。
- **日期跨界**：SCOT (`2501.08347`)、IGVA (`2501.08443`)、Decompose-ToM (`2501.09056`)、iTool (`2501.09766`) 与 HyGen (`2501.14808`) 的精确 v1/同 DOI 日期包络跨日，元数据和会议/代码日期不能替代首次公开的同核心正文。每项可接受的公告和既有恢复范围列在 [日期停点](../_sources/daily-20250117/DISCOVERY.md#延迟登记补检与日期停点)，只重开取得新原件的项目。
- **更早正文日期未定**：[RLHS 2501.08617](https://arxiv.org/abs/2501.08617v1) 的 arXiv 公告可限本窗，另有具名同核心旧附件，OpenReview 无法读到可核首次公开可见历史。只接受该论坛版本可见时点或同核心早稿的可靠作者原件，重开 [RLHS 记录](../_sources/daily-20250117/DISCOVERY.md#延迟登记补检与日期停点)。

## 6. 复核

复核者：`/root`（独立于本日作者 `/root/jan17_author`）
结论：通过

三批校准覆盖全部 28 项，按同一北京时间窗口和精确 v1 核对日期及登记上界、贡献、必要机制与对照、审阅深度和 Books 决定。复核 14 个每日来源及两个具名出处，抽查 Aegis2.0 的早公开、RLHS 的公开可见缺口、MIDX 的旧 sampler、ResNet/FPGA 局部任务及机构产品更新，未把范围抽检当作全量来源证明。纠正温度校准和裁剪/编译的外推、SuperSAM 的调优器、机构缺口状态。两个 6 分深入例外各有具体书稿缺口，其余标准项没有无差别通读所有版本。

独立 Books 写后复核：`/root/jan17_author`（不是写入者）对照原件和实际前后段，确认 Ch30 保持输入梯度精确重算与因子替代梯度的边界，Ch79 的离线归因不越过 Ch78 单次调用权限与 Ch80 反馈修正的所有权。V3 机器校验通过，仅作结构检查。
