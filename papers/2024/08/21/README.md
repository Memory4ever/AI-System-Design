# Daily Research — 2024-08-21

**规范：** V3
**窗口：** 2024-08-20 ～ 2024-08-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:05:54+08:00

## 1. 结论

今天最值得保留的是三条有明确边界的设计选择。TBA 不是把 activation 尽量搬出显存，而是在反向使用前能完成写读的窗口内做卸载；LongVILA 的视频帧和展开后的语言输入要分别平衡，不能按占位符做一次等分；MOHAWK 在替换 Attention 时先对齐 token 混合，再对齐整块输出，最后用 teacher 分布修复串联后的模型。这三条融入各自 Books owner。原论文的显存、吞吐及 benchmark 结果均限具体实验，并非本仓复现。

按原始来源确认 35 个材料家族：29 个 arXiv 首公开、5 个有具体证据变化的修订、1 个 API 发布；26 个标准审阅，9 个深入审阅（其中 6 个为版本或发布例外）。原榜的 627/81/405 是位置数，不是 1,113 篇经初筛的材料。除上述三处，不修改 Books；未恢复的机构目录不作为无命中证明。

## 2. 来源覆盖

查询切片、版本配对、代表性排除及边界见[本日发现记录](../_sources/daily-20240821/DISCOVERY.md)。未检查周源。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)核 08-16～08-26 记录、08-20 的三项单独判别；[微调发布](https://openai.com/index/gpt-4o-fine-tuning/)实读原产品窗口和事后说明。 | 已检查 | 付费层是否可用只指历史发布；未披露 trainer。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)限 08-20 Claude、模型、Agent、解释性；[发布日志](https://platform.claude.com/docs/en/release-notes/overview)跨 08-14 与 08-19 附近可见边界。 | 受阻 | 现有目录未恢复当日研究截面；邻界日志不代原研究目录。 |
| SRC-GOOGLE-AI | [Google 2024-08 Blog](https://research.google/blog/2024/08/)可见 08-09、16、21 两项及 22；[DeepMind Blog 旧页](https://deepmind.google/blog/page/9/)和作者域按 08-20 训练、推理、多模态定点。 | 受阻 | 可见 Blog 切片未见目标日具名主线稿，旧日的出版截面未恢复。 |
| SRC-META-AI | [FAIR p13](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)核 08-16 至 08-23 时段，[Lumos](https://ai.meta.com/research/publications/lumos-empowering-multimodal-llms-with-scene-text-recognition/) 08-20 编目与 [arXiv v1](https://arxiv.org/abs/2402.08017v1)、[ACM 正式稿](https://doi.org/10.1145/3637528.3671633)按同题、同作者主体和 STR 机制去重。 | 已检查 | 论文首公开早于本窗；作者发布未声明新 artifact 或具体机制变化。 |
| SRC-QWEN | [原 RSS](https://qwenlm.github.io/blog/index.xml)明确带 +08:00，读 Qwen2-Audio（08-09）至 Qwen2-VL（08-29），按模型、训练、多模态限时。 | 已检查 | 两锚点之间未见当日入口条目。 |
| SRC-DEEPSEEK | [API 更新](https://api-docs.deepseek.com/updates/)读 08-02 缓存与 09-05 V2.5 之间；[作者仓](https://github.com/deepseek-ai)定点核 08-20、新模型与训练推理。 | 已检查 | 缓存发布和已知旧 Prover 家族不归当天。 |
| SRC-MOONSHOT | [Kimi 更新](https://platform.kimi.com/blog/posts/changelog)夹 07-31～08-28，[作者仓](https://github.com/MoonshotAI)定点长窗与 Agent。 | 已检查 | 可见日志未命中当日；不代整站研究档。 |
| SRC-TENCENT-HUNYUAN | 用户暂停官方入口及不可分割材料。 | 受阻 | 只有授权明确恢复才重查。 |
| SRC-ZAI | 首查 [Research](https://www.zhipuai.cn/zh/research)（切片止于 2025-12-09），[发布说明](https://docs.z.ai/release-notes/new-released)最早可见 2025-09-30，定点 [GLM‑4](https://github.com/zai-org/GLM-4)和 [CogVideo](https://github.com/zai-org/CogVideo) 08-06/27 模型间隔。 | 受阻 | 当日的官方研究切片缺失，不能用邻界仓库替代。 |
| SRC-BYTEDANCE-SEED | [2024 原论文目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)英文 0/20/40，中文对应页；中英 Blog 主题/日期查询。 | 受阻 | 英文实收 47/声明 52，中文旧数据未全显；作者原始 arXiv 正文可被独立发现，但不填机构保存差额。 |
| SRC-BAIDU-ERNIE | [研究列表](https://ernie.baidu.com/zh/research/)至 2025-06-30 的「查看更多」；[技术博客](https://ernie.baidu.com/blog/zh/)和[千帆记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)仅核当窗模型、训练、推理。 | 受阻 | 目标日的官方研究目录未重建。 |
| SRC-XIAOMI-MIMO | [MiMo 首个模型仓](https://github.com/XiaomiMiMo/MiMo)属于 2025 年的来源。 | 不适用 | 源晚于该历史窗口。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)入口可见段最早 2025-10-27；[中文](https://www.minimaxi.com/blog)跳转新版；[原作者项目](https://github.com/MiniMax-AI)定点查 08-20。 | 受阻 | 不以较晚文档或月级命中说明当天无稿。 |
| SRC-ARXIV | [2024-08-20 官方 CS 全日榜回放](https://web.archive.org/web/20240820024942id_/https://arxiv.org/list/cs/new)，627/81/405。按 12 类中的项目主线核主题、相关标题、关键题摘和精确版本；Replacement 核有意义的前后差额。 | 已检查 | 宽榜没有被当作逐篇审阅队列。覆盖限约定主题。 |
| 表外：[Microsoft Phi-3.5 作者卡](https://huggingface.co/microsoft/Phi-3.5-MoE-instruct) | 具名核三模型的原仓 commit 与 [Microsoft 官方发布](https://azure.microsoft.com/en-us/blog/boost-your-ai-with-azures-new-phi-model-streamlined-rag-and-custom-generative-ai-models/)相互日期。 | 受阻 | 早期 weights 提交不证明当时公开；可见卡提交已在 08-21 BJT，正式公告 08-22。缺目标日历史公开证据。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Fine-tuning now available for GPT‑4o](https://openai.com/index/gpt-4o-fine-tuning/) | 2024-08-20 | 扩展付费 API 的可微调 base checkpoint，改变自管与托管的交付条件；1+2+1=4，发布例外 | 深入完成 | 仅报告：历史交付合同，未公开微调机制 |
| [AdaRank: Disagreement Based Module Rank Prediction for Low-rank Adaptation](https://arxiv.org/html/2408.09015v1) | 2024-08-20 | 同一参数预算内以扰动后的模型分歧分配不同层的 LoRA rank；2+1+2=5 | 标准完成 | 仅报告：特定校准与模型的 rank 启发式 |
| [Efficient Autoregressive Audio Modeling via Next-Scale Prediction](https://arxiv.org/html/2408.09027v1) | 2024-08-20 | 用时间尺度上的残差音频码替换逐 token 串行生成；2+2+2=6 | 标准完成 | 仅报告：codec 与预测因子同时变化 |
| [Learning to Route for Dynamic Adapter Composition in Continual Learning with Language Models](https://arxiv.org/html/2408.09053v1) | 2024-08-20 | 先隔离训练 adapter，后用回放学习路由，比较输出混合与参数合并；2+1+2=5 | 标准完成 | 仅报告：小型 PLM 与历史样本可用前提 |
| [Measuring Visual Sycophancy in Multimodal Models](https://arxiv.org/html/2408.09111v1) | 2024-08-20 | 在内容不变的配对选择题中以视觉标注改变选项偏置；2+1+2=5 | 标准完成 | 仅报告：配对诊断，不推导普遍意图 |
| [Enhancing Audio-Language Models through Self-Supervised Post-Training with Text-Audio Pairs](https://arxiv.org/html/2408.09269v1) | 2024-08-20 | 分开监督多个声音与时间顺序，检验检索表示是否保有顺序信息；2+1+2=5 | 标准完成 | 仅报告：合成时间片与 contrastive encoder |
| [Threshold Filtering Packing for Supervised Fine-Tuning](https://arxiv.org/html/2408.09327v1) | 2024-08-20 | SFT pack 从执行合并变为有意跨样本可见，用相关性阈值控制训练视图；2+2+2=6 | 标准完成 | 仅报告：不取消默认样本隔离 |
| [Reefknot: Relation Hallucination Evaluation, Analysis and Mitigation](https://arxiv.org/html/2408.09429v1) | 2024-08-20 | 物体绘制正确不代表关系正确，显式拆分两种关系误判及三个任务视图；2+1+2=5 | 标准完成 | 仅报告：源图和判分局限 |
| [FASST: Fast LLM-based Simultaneous Speech Translation](https://arxiv.org/html/2408.09430v1) | 2024-08-20 | 用 block causal encoder 和一致性 mask 让交错语音/文本的旧状态仍可复用；2+2+2=6 | 标准完成 | 仅报告：翻译模型与 wait policy 的受限对照 |
| [CLIP-CID: Efficient CLIP Distillation via Cluster-Instance Discrimination](https://arxiv.org/html/2408.09441v1) | 2024-08-20 | 先平衡 teacher 表示空间的冗余，再蒸馏簇与实例；分开核去量与迁移；2+2+2=6 | 标准完成 | 仅报告：不授跨数据分布的最优去量比例 |
| [Parallel Sampling via Counting](https://arxiv.org/html/2408.09442v1) | 2024-08-20 | 用可查询任意已知子集的条件边缘分布换次线性并行深度；2+2+2=6 | 标准完成 | 仅报告：oracle 不是现有 causal LM |
| [Out-of-distribution generalization via composition](https://arxiv.org/html/2408.09503v1) | 2024-08-20 | 用投影和去头对照分辨 induction head 的跨层共享子空间；2+1+2=5 | 标准完成 | 仅报告：局部符号任务而非通用推理 |
| [HiAgent: Hierarchical Working Memory Management](https://arxiv.org/html/2408.09559v1) | 2024-08-20 | 按子目标把已完成轨迹压缩，保留正在执行近史与原轨迹回读；2+2+2=6 | 标准完成 | 仅报告：受测文本环境，不认证外部操作 |
| [Refining Packing and Shuffling Strategies for Enhanced Performance in Generative Language Models](https://arxiv.org/html/2408.09621v1) | 2024-08-20 | GPT-2 对照把文档混串、shuffle 粒度和训练步成本显式分开；2+1+2=5 | 标准完成 | 仅报告：短窗与有限语料 |
| [MoDeGPT: Modular Decomposition for Large Language Model Compression](https://arxiv.org/html/2408.09632v1) | 2024-08-20 | 以矩阵对的可校准输出为单位做低秩分解，区分压缩代价与解码吞吐；2+2+2=6 | 标准完成 | 仅报告：无恢复微调不等无质量损失 |
| [Are Large Language Models More Honest in Their Probabilistic or Verbalized Confidence?](https://arxiv.org/html/2408.09773v1) | 2024-08-20 | 比较概率分与语言置信，显示域内阈值与无 logits 接口的取舍；2+2+2=6 | 标准完成 | 仅报告：不把分数当真实知识边界 |
| [World Models Increase Autonomy in Reinforcement Learning](https://arxiv.org/html/2408.09807v1) | 2024-08-20 | 无训练中 reset 时，用同一 world model 支持目标与重置目标的探索和想象训练；2+2+2=6 | 标准完成 | 仅报告：受测目标条件模拟与数据预算 |
| [Minor DPO reject penalty to increase training robustness](https://arxiv.org/html/2408.09834v1) | 2024-08-20 | 截止 rejected 相对参考模型已降低后的继续惩罚，重设偏好梯度分支；2+1+2=5 | 标准完成 | 仅报告：有限模型/评价，非 RLHF 目标等价 |
| [Importance Weighting Can Help Large Language Models Self-Improve](https://arxiv.org/html/2408.09849v1) | 2024-08-20 | 正确性之外，用小验证集估计自生成样本分布偏离后再选训练样本；2+2+2=6 | 标准完成 | 仅报告：有监督验证集与题目分布是条件 |
| [TeamLoRA: Boosting Low-Rank Adaptation with Expert Collaboration and Competition](https://arxiv.org/html/2408.09856v1) | 2024-08-20 | LoRA 专家共享一侧投影，并改变选权与计算布局；2+1+2=5 | 标准完成 | 仅报告：多任务 PEFT 局部成本 |
| [Attribution Analysis Meets Model Editing: Advancing Knowledge Correction in Vision Language Models with VisEdit](https://arxiv.org/html/2408.09916v1) | 2024-08-20 | 按提问相关的中后层视觉表示定位编辑，并以保持约束限制干预外溢；2+2+2=6 | 标准完成 | 仅报告：受测编辑设置，不授权通用替换 |
| [TBA: Faster Large Language Model Training Using SSD-Based Activation Offloading](https://arxiv.org/html/2408.10013v1) | 2024-08-20 | 用 activation 读写截止、引用转交和可取消写决定 NVMe 卸载边界；3+2+2=7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#training-memory-contract-必须覆盖组合峰值) |
| [Factorized-Dreamer: Training A High-Quality Video Generator with Limited and Low-Quality Data](https://arxiv.org/html/2408.10119v1) | 2024-08-20 | 分离外观条件和动作描述，用已有图像模型承担首帧，使低质量视频数据主要教动态；2+2+2=6 | 标准完成 | 仅报告：外部首帧质量和窄数据分布 |
| [Learning Precise Affordances from Egocentric Videos for Robotic Manipulation](https://arxiv.org/html/2408.10123v1) | 2024-08-20 | 用第一视角交互片段构造功能/可抓区域，再与实体抓取分开验收；2+2+2=6 | 标准完成 | 仅报告：非通用 VLA，结果限台架 |
| [In-Context Learning with Representations: Contextual Generalization of Trained Transformers](https://arxiv.org/html/2408.10147v1) | 2024-08-20 | 在有限共享基下证明一层多头模型从带噪声示例近似 ridge 通路；2+1+2=5 | 标准完成 | 仅报告：理论约束不覆盖通用 LLM |
| [Multilingual Needle in a Haystack](https://arxiv.org/html/2408.10151v1) | 2024-08-20 | 同一语义题按 needle 语言、位置和长度切片暴露跨语种长窗失效；2+2+2=6 | 标准完成 | 仅报告：合成单针与答案协议 |
| [SMILE: Zero-Shot Sparse Mixture of Low-Rank Experts Construction From Pre-Trained Foundation Models](https://arxiv.org/html/2408.10174v1) | 2024-08-20 | 保持共用 base，把专家差量分解成可路由分支，避免强行静态覆盖；2+2+2=6 | 标准完成 | 仅报告：零额外训练不等零服务代价 |
| [LongVILA: Scaling Long-Context Visual Language Models for Long Videos](https://arxiv.org/html/2408.10188v1) | 2024-08-20 | 分开平衡图像编码与扩展 token，按节点拓扑混合 head A2A 与 KV ring；3+2+2=7 | 深入完成 | 整合：`TRAIN-TENSOR-PARALLEL` [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界) |
| [Transformers to SSMs: Distilling Quadratic Knowledge to Subquadratic Models](https://arxiv.org/html/2408.10189v1) | 2024-08-20 | 分阶段拟合混合矩阵、整块和输出分布，改变替换 mixer 的初始化路径；3+2+2=7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#从-dense-checkpoint-迁移到-hybrid-state-model) |
| [Demystifying the Communication Characteristics for Distributed Transformer Models](https://arxiv.org/html/2408.10197v1) | 2024-08-20 | 在同一实机 trace 区分各并行维度的消息大小、发送次数和长度弹性；2+2+2=6 | 标准完成 | 仅报告：Frontier / Megatron-DeepSpeed 实测画像 |
| [The Geometry of Truth v3](https://arxiv.org/html/2310.06824v3) | 2024-08-20 | 重要修订：补 70B 和题域相关的标点位置 patching 反侧；不重复评分 | 深入完成 | 仅报告：局部干预不能定位普遍真实性 |
| [UniMem v2](https://arxiv.org/html/2402.03009v2) | 2024-08-20 | 重要修订：新增 LongBench 局部对照，不允许以 PPL 名次代所有任务排序；不重复评分 | 深入完成 | 仅报告：受测模型与协议 |
| [CodeHalu v3](https://arxiv.org/html/2405.00253v3) | 2024-08-20 | 重要修订：对既有跨模型共识选题增加阈值与样本量依据，明确 benchmark 分母边界；不重复评分 | 深入完成 | 仅报告：不能估计未筛总体错误率 |
| [Adaptive Draft-Verification v2](https://arxiv.org/html/2407.12021v2) | 2024-08-20 | 重要修订：baseline 表和草稿库预算对照变化，重新限定性能比较；不重复评分 | 深入完成 | 仅报告：未建立同质量/同资源的部署优势 |
| [KnowPO v2](https://arxiv.org/html/2408.03297v2) | 2024-08-20 | 重要修订：上下文遵从与误纳偏好配方比例的对照，以及无上下文错误保留探测；不重复评分 | 深入完成 | 仅报告：有限训练与按上下文来源的指标 |

## 4. 证据与知识整合

### [Fine-tuning now available for GPT‑4o](https://openai.com/index/gpt-4o-fine-tuning/)

RSS 原记录是 08-20 10:00Z。发布正文的 Available now 与 Safety 段，把 GPT‑4o 的托管训练绑定到 `gpt-4o-2024-08-06`，当时开放给各付费用量层，训练与推理单独计费；GPT‑4o mini 列的是不同的 base checkpoint。厂商说明会持续自动评测微调模型并监测使用；这是服务方描述的控制，不是任意客户数据的安全保证。合作案例同时改变模型、任务数据和应用流程，不是微调自身的受控效应，不能由公布分数反推优化目标、全量或低秩更新、训练预算等未披露内容。页面的 2026-05-08 winding-down 是后加的运营说明，不是 2024 发版事实；历史价格和可用性不用于当前选型。故只保历史交付合同，不新增 SFT 理论。

### [AdaRank: Disagreement Based Module Rank Prediction for Low-rank Adaptation](https://arxiv.org/html/2408.09015v1)

§2 / Algorithms 1–3 反复小扰动模块，以预测分歧作重要性，再把总 rank 分配给各层，不改 LoRA 后续优化。§3–4 同总参数、统一 rank 和各层配置对照显示某些分配更好，但分歧测量额外消耗校准推理，且取决于模块、扰动与校准输入；受测模型和数据不证明不变的层重要性。仅保局部选择证据。

### [Efficient Autoregressive Audio Modeling via Next-Scale Prediction](https://arxiv.org/html/2408.09027v1)

Method 的 SAT/AAR 小节把不同时间分辨率的残差码列成从粗到细的多个尺度，同一尺度并行预测；串行深度改由尺度数决定，不等于省掉所有 token 工作。Experiment 的 AudioSet 以重建 FAD/MEL/STFT 和生成 FAD 等分别评；Fig.3、scale/sampling 消融与 next-token/Encodec 对比共同改变了编码器和采样因子，不能把全部差额归于并行，更不泛化到文字自回归。只保报告。

### [Learning to Route for Dynamic Adapter Composition in Continual Learning with Language Models](https://arxiv.org/html/2408.09053v1)

§3–5 把 task-specific adapter 的更新与 router 训练分离；后者需要旧任务小样本，并可在推理时混合输出或先合并参数。Table 1 的 class-/task-incremental 结果及限制显示权重合并非输出加权等价，WOS 的小 memory 下仍落后部分 baseline；额外 replay 存储、隐私、路由计算和评估时是否知道任务身份都重要。实验是小型 PLM，不声称大模型路由性能，仅保对照。

### [Measuring Visual Sycophancy in Multimodal Models](https://arxiv.org/html/2408.09111v1)

§2–4/Tab.1、Fig.6 将同一视觉选择题的无标记、颜色/填圈或字体强调变体配对，量化选项分布和概率变化。多模型出现变化，但 LLaVA 的选项位置偏差和 GPT‑4o-mini 的偏向形态不同，视觉可见性、位置和格式可混杂。支持对视觉界面提示做配对评估，不证明模型理解了人类意图或任意图像/开放生成都同样受影响。只保诊断证据。

### [Enhancing Audio-Language Models through Self-Supervised Post-Training with Text-Audio Pairs](https://arxiv.org/html/2408.09269v1)

§III 的 A/B 阶段先辨组合事件，再区分同一事件集合的次序（交换片段而非将波形倒放），使音文对比编码不是只学集合语义。§IV–V 用 ESC-50 合成次序任务和 AudioCaps/Clotho 原分类/检索能力分别验证；相同 clip 池里的新顺序受益，不是在任意长复杂音频上学到通用时序推理。额外配对构造和保留能力回归均须计费，支持窄的评价分离。

### [Threshold Filtering Packing for Supervised Fine-Tuning](https://arxiv.org/html/2408.09327v1)

§3、§5.1 用 instruction embedding 的邻近与阈值控制 pack，避免普通 kNN 为多个 pack 复制相同样本；目标允许当前样本看到同 pack 的相关历史，与保持独立样本的 block mask 是不同训练选择。§4/Tables 的 GSM8K、HumanEval 等对照每次只训一个数据集，亦未证明相关性指标和收益可跨任务迁移；额外嵌入/装箱和跨边界污染应验证。不能作为取消 SFT 隔离的默认理由。

### [Reefknot: Relation Hallucination Evaluation, Analysis and Mitigation](https://arxiv.org/html/2408.09429v1)

§2–3/Tables 2–3 从 Visual Genome 关系三元组区分感知错误和常识关系误判，分开二值、多选、生成任务；开放式答案采用蕴含匹配，结果不和两种判别题直接互换。§5 的置信度策略除错也受模型置信校准、负例分布、源标注和裁判约束。支持显式验关系，而不是从单物体正确推关系正确；不采用通用幻觉降幅。

### [FASST: Fast LLM-based Simultaneous Speech Translation](https://arxiv.org/html/2408.09430v1)

§3.2/3.4 使语音卷积和 encoder 固定过去块；交错输入时 consistency mask 令语音块不看之前插入的译文，只在相同依赖下复用语音及 LLM 历史 KV。§4/图 5–7 在 MuST-C 英西/英德、拼接长段及指定 wait-k 策略，用 BLEU 与计时感知 LAAL 核质量/等待并区分两种增量状态；英西高等待工作点也有较高质量的对照。不是所有 streaming policy、模型或分片的更低端到端时延，且不能排除预训练测试语料重合。仅报告。

### [CLIP-CID: Efficient CLIP Distillation via Cluster-Instance Discrimination](https://arxiv.org/html/2408.09441v1)

§3/Figs.2–3 先按 teacher 语义空间减冗余，再用簇级与实例级区分来教 student；§4 Tabs.1/4–5 用 OPENCLIP bigG/14、ViT-B student、LAION 筛选及同 LAION225M 的 OPENCLIP 对照，另将过滤阈值逐档改变。过滤再增时效果会退，teacher 数据、簇构造和训练目标有成本；线性探针/零样本分类不是跨模态生成或全部检索任务的结论。仅报告。

### [Parallel Sampling via Counting](https://arxiv.org/html/2408.09442v1)

主定理、Algorithm 3 与下界构造采用可问任意已知坐标子集条件边缘的 counting/conditional-marginal oracle；并行先猜一批，再揭露不一致处并继续，保证目标分布的前提不同于从左往右只给 prefix 的 decoder。论文界量的是 oracle 并行时间，查询规模、每问成本和 any-order 训练都须单独结算；没有实机生成吞吐或现有 causal LM 的加速证明。只保这个反例边界。

### [Out-of-distribution generalization via composition](https://arxiv.org/html/2408.09503v1)

§2–3、Fig.5 对照玩具规则的学习过程与预训练模型内的去头、投影保留/删除；较靠前的 previous-token head 与较后 induction head 能共享一部分子空间，部分符号 OOD 任务依赖这个桥。输出降幅受 token/prompt 构造、子空间和具体剪除方式影响，不能把干预命中当作唯一因果路径或通用 OOD 保证。保机制线索。

### [HiAgent: Hierarchical Working Memory Management](https://arxiv.org/html/2408.09559v1)

§3.2–3.4 按当前 subgoal 记 action–observation，切换后以摘要替换视图里的旧原文，并允许按需回读原轨迹。§4–5/Table 1–2 在五个受控交互任务对照扁平历史，并在 Tyreworld 拆分摘要、回读及任务拆解；少量回读可能增加本步开销，摘要错误或回读失败也会漏失关键状态。支持工作视图不等同历史存档；不把作者任务成功率改写为生产外部工具可靠性，故仅报告。

### [Refining Packing and Shuffling Strategies for Enhanced Performance in Generative Language Models](https://arxiv.org/html/2408.09621v1)

§2–3/图 1–3 用 GPT‑2 124M、WikiText 和相同的 Alibi 配置比较文档先拼串再 shuffle、按文档 padding 及不同 shuffle atom。所测短窗里 atom 接近 MSL 较好，按文档 padding 有最终 PPL 优势却消耗更多 step/更低计算效率，不能按相同更新数称更便宜。它与 SFT 用有意义跨样本历史是两条不同证据，不替代常规 packed masking。

### [MoDeGPT: Modular Decomposition for Large Language Model Compression](https://arxiv.org/html/2408.09632v1)

§3 把 MLP 两侧、Q/K、V/O 的压缩分别写为矩阵对局部输出重建，再配 Nyström、CR 和 SVD；不额外反传恢复，但需要校准及各模块压缩预算，不能推导无损。§4/Table 5 把原工作压缩阶段的成本比较与 Llama‑2‑7B 单 A100、长度 256、受测 batch 的吞吐分开；§4.1 固定 WikiText‑2/Alpaca 小校准，任务评分来自指定 LM Evaluation Harness 协议。不同硬件成本、压缩率、GQA 和负载仍需单独比较，本文不重复外扫 evaluator release 或把局部结果签为部署 SLO。

### [Are Large Language Models More Honest in Their Probabilistic or Verbalized Confidence?](https://arxiv.org/html/2408.09773v1)

§3–6/Tables 1–3 用 NQ 短答案和 Parent/Child 方向对照，在留出部分校准阈值后比较分数。模型输出的语言置信与概率相关性不稳定，域内概率阈值偏强但会付出保守度和访问 logits 的代价；部分模型较常拒绝姓名问题而未进入频率对照，不能把所有模型/题型归一。只有语言信号时需要验证，不把两者互相代用。

### [World Models Increase Autonomy in Reinforcement Learning](https://arxiv.org/html/2408.09807v1)

§3–4 把训练时不能外部 reset 变成数据采集和想象更新的共同限制：访问已知起点/评价目标分布，在实际轨迹里交替尝试返回和达成，再对相应目标在 world model 里练 policy。§5/Fig.7 的 EARL 等受控 goal-conditioned 任务分别关闭 explorer/imagined-goal 变化；只追任务的极端方案并不普遍更好。内部动态距离、已给目标分布和模拟器数据预算仍存在，不能从没有外部 reward 演示推到真实机器人无须安全 reset；把它保作环境状态依赖的生命周期案例。

### [Minor DPO reject penalty to increase training robustness](https://arxiv.org/html/2408.09834v1)

§3.4 Eq.6 对 rejected 相对参考的 log ratio 取与零的较大值：低于参考后不再由这部分继续下降，chosen 项仍参与。§4 用 LLaMA‑Factory 单 epoch 等有限条件对比 DPO/DPOP 和偏好评价；重新定义梯度不是原 DPO/显式 KL 的等价，也没有跨 `beta`、任务、打分器或长度的总体稳定性结论。只保目标选择的案例。

### [Importance Weighting Can Help Large Language Models Self-Improve](https://arxiv.org/html/2408.09849v1)

§3–4 分开多数一致性选伪标签与验证集上的 DS weight 代理，调节正确但分布偏离的样本是否参加训练，说明只过滤错误答案未覆盖分布问题。和只自一致、及额外监督的变体对比只在有限推理题与少量有标签验证上支持；权重非真实密度比，错误/偏置验证集会筛掉有用覆盖。质量与采样、打分和验证的成本需要算在一起。

### [TeamLoRA: Boosting Low-Rank Adaptation with Expert Collaboration and Competition](https://arxiv.org/html/2408.09856v1)

§3.3 和 Fig.2 用一个 `A` 计算拼接的 rank 维，再切片接各自 `B_i`，把亲和/竞争并入专家权重；共享的是一次投影执行，不是每个专家都读到完全相同的低维分量。§4 多任务 benchmark 同若干 rank 的 LoRA/MoELoRA 对比并非各任务全胜；矩阵形状、batch 与路由算力决定能否摊平。只保这一局部多任务结构。

### [Attribution Analysis Meets Model Editing: Advancing Knowledge Correction in Vision Language Models with VisEdit](https://arxiv.org/html/2408.09916v1)

§3–5/Table 1/3–4 先用贡献分解和扰动估计视觉 token 的预测作用，再在提问相关的中后层视觉表示施加编辑；把编辑有效、相近问题迁移和原有无关模态行为分开验收，消融不同保持损失有不同外溢。BLIP2/OPT、LLaVA 和 MiniGPT 的 E-VQA/E-IC 对照支持任务内编辑，不把局部归因当作普遍事实存储位置或不变性证明；只保报告。

### [TBA: Faster Large Language Model Training Using SSD-Based Activation Offloading](https://arxiv.org/html/2408.10013v1)

§3.1–3.4/Figs.6–8 用 autograd hooks 存 tensor ID 而非让图始终持有强引用；对每项 microbatch 记作用域和逆序预取，实际读者未退出不能释放。仍能取活动对象时直接转交；未发出的重复写可撤销；读未完成仍可能阻塞。只让前向画像预计在反向读取前完成的前缀卸载；这是基于当前带宽和反向/前向估计的启发式，不是保证。§4/ROK 比较双 A100 PCIe 40GB、各自 SSD RAID、纯 FP16/SGD、FA2、长度 1024、microbatch 数 1，ROK 子实验用两个三层 BERT 配置且改变 batch。支持受测 activation 峰值与同 batch 的代价取舍，不认证共享盘、长时间写入寿命、Adam 稳定性或模型等价。将截止与取消决策放入 [Ch36 组合峰值](../../../../books/part-04-training-system/36-distributed-training.md#training-memory-contract-必须覆盖组合峰值)，原驻留和重算均保留。

### [Factorized-Dreamer: Training A High-Quality Video Generator with Limited and Low-Quality Data](https://arxiv.org/html/2408.10119v1)

§3/Fig.2 拆开外观丰富的首帧条件和更短运动描述；从现有 T2I 获取首帧，视频阶段让像素 cross-attention、flow 辅助约束和噪声规划承担动态生成。§4/Table 1 的 WebVid 管线和 EvalCrafter 对照同时改变供应首帧、条件与目标，不能把低质视频足够解释为不需要高质视觉先验，首帧错误也可被延续。仅报告作为条件分工案例。

### [Learning Precise Affordances from Egocentric Videos for Robotic Manipulation](https://arxiv.org/html/2408.10123v1)

§3–4 把第一视角交互学习出的可抓/功能区域作为视觉模块的输出，经深度条件交给抓取模块，不用画面上的对齐成功代替物理搬取。固定台架的视角变化和遮挡干扰下，区域预测与真实物体抓取的成功率明显分离；§5 的深度误差、遮挡和碰撞说明物理执行还需各自验收。这里只采用非武器场景的感知到执行差距；不是通用 VLA 或自主动作保障。

### [In-Context Learning with Representations: Contextual Generalization of Trained Transformers](https://arxiv.org/html/2408.10147v1)

§2–3 的 Theorems 1–2 把非线性任务限制成共享有限基的不同函数，prompt 样本少于完全确定模板所需且有高斯噪声；在特定一层多头、数据分布和梯度下降条件下得到训练收敛，以及与基上 ridge 预测的关系。§4 的合成比较用于核理论构造，不解释任意深层网络、自然语言或新任务分布。仅报告假设化的 ICL 机制。

### [Multilingual Needle in a Haystack](https://arxiv.org/html/2408.10151v1)

§2–4 用 MLQA 对齐问答做同题跨语种对照，独立改变 needle/haystack 语言、位置与 4K～32K 的受测长度，并用 exact/existence 评分和解码消融降低任务格式混杂。仍存在 tokenizer 长度口径、模型预训练语言和合成 distractor 分布差异；不应将宣称窗口翻译成有效跨语种回读，也不是自然多针/multihop 的质量或生产门。仅报告。

### [SMILE: Zero-Shot Sparse Mixture of Low-Rank Experts Construction From Pre-Trained Foundation Models](https://arxiv.org/html/2408.10174v1)

§3–4/Fig.3 把同一 base 的多个 fine-tune 差量拆成低秩专家，输入投到不同方向的强度供 router 选择，不需要另训一个共享平均增量。在 §5 的 CLIP/Flan‑T5 及 Mistral 扩展中与 averaging/merging 对比，但额外分解、多个专家驻留、路由和重叠任务质量都要付费；零训练并非冻结模型免费融合，未知共同 base 不支持此解释。仅报告区别于静态 merge 的权衡。

### [LongVILA: Scaling Long-Context Visual Language Models for Long Videos](https://arxiv.org/html/2408.10188v1)

§3.1–3.2/Figs.3–5 先均衡视觉编码的帧，再在展开、汇聚后把真实视觉+文本 token 平衡分片；用于保证分片的 padding 不参与 loss，causal 负载另均衡。拓扑把节点内 head 交换交给 A2A，跨节点只传各 ring 的 KV 分片，仍要承受重排、通信和 mask/顺序的验证。§5.1.1/Table 2 是 8B、32 H100、batch 1、纯文本 backbone 的壁钟，不混同 §5.1.3/Table 4 视频两阶段消融；§5.1.2 对照 HF 层分配的首 token 与限制长度，不是任意推理吞吐。已在 [Ch37 的 CP 边界](../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界)落实，分开模型质量、形状可运行与真实任务回读。

### [Transformers to SSMs: Distilling Quadratic Knowledge to Subquadratic Models](https://arxiv.org/html/2408.10189v1)

§4/Eqs.3–5 先在 teacher 层输入上匹配结构化 mixing matrix，再匹配整个 mixer block 输出；迁移兼容的 embedding、norm、MLP、head，最后做 teacher 分布的端到端蒸馏。§5.3–5.4/Figs.3–4 显示早拟合帮助后续块对齐，后续阶段不必维持最小的矩阵误差；§5.1/5.5–5.6 使用 Phi‑1.5 teacher、纯 Phi-Mamba 3B token、混合版本 5B token，保留四全 Attention 仍有二次项。既有异架构基准训练数据不同，近似不是任意长度或全任务的函数保真，teacher 内部量和 logits 必须可得。把这个矩阵至模型的初始化分工单独融入 [Ch22 的迁移段](../../../../books/part-02-model/22-long-context.md#从-dense-checkpoint-迁移到-hybrid-state-model)，继续保留原 Attention 或 hybrid。

### [Demystifying the Communication Characteristics for Distributed Transformer Models](https://arxiv.org/html/2408.10197v1)

§III–V 对照公式和带时间、频率、大小的真实日志，在 Frontier 的 AMD MI250X/Slingshot、Megatron‑DeepSpeed GPT 配置中分开 DDP/ZeRO、TP/PP。改变序列长度时部分 DP AllGather 字节不变，TP/PP 的主要 activation 流量随 token 变；还有小消息频率、额外 metadata 和 attention head 除不尽造成不可跑的配置。它是分析画像，不保证其他网络或并行组合复现同等待时间。仅报告。

### [The Geometry of Truth v3](https://arxiv.org/html/2310.06824v3)

v2 §5 已在 LLaMA‑2‑13B 做 residual patching，v3 §3、§6 与 Appendix B Fig.6 明确给了 7B/13B 与 70B、cities 与 sp_en_trans 的位置对照；70B 的句末标点表现依数据源而变。Probe 的可分方向和 patch 的行为变化是不同证据；有限模板与单层/位置干预没有认证通用“真假变量”或跨模型定位。只采用修订的边界，不据后续正式发表重排日期。

### [UniMem v2](https://arxiv.org/html/2402.03009v2)

与 v1 的 PPL/窗口分解对比，v2 §4.5/Table 5 加 LongBench 下游任务。UniMix 对若干任务好，但例如 2WikiMQA（Vanilla 高于 UniMix）与不同列的排名不符合“PPL 名次自动推广”，也不从 LongBench 一列反推所有缓存机制。仅报告这一表内反侧；不将训练/PPL 权重改称部署能力。

### [CodeHalu v3](https://arxiv.org/html/2405.00253v3)

v2 §4 已根据 APPS 上跨模型的高频共同错误选题，并使用频数百分位阈值。v3 §7、§8、附录的 power analysis/Fig.7 增加了样本量依据，并展示改变最少同错模型数如何影响留下的题量。该比较定义的是筛过的题群，不是全 APPS 随机抽样；样本量不能校正模型参与筛题造成的选择偏差，更不能据此推新模型或生产错误率。只保一般代码正确性诊断，不包含安全漏洞、利用或复现。

### [Adaptive Draft-Verification v2](https://arxiv.org/html/2407.12021v2)

v1 已有动态草稿与 MCTS 搜索。v2 的 Experiments/Table 1–2 更新 MT‑Bench baseline 数值和较小 draft corpus 的对照；不把 v1/v2 分母互换，也不从接受长度推输出质量。v2 仍需以目标模型、具体草稿库、受测任务与时间口径作解释，部分作者文本的内存比例并不能从同时列出的四舍五入值直接确认，未核服务并发或 P99；仅报告修订后的受限负载。

### [KnowPO v2](https://arxiv.org/html/2408.03297v2)

v1 §III/IV 已把「不听有效上下文」与「过度听无关上下文」配成不同偏好对。v2 §IV-C/D 的 Fig.2 比较两种偏好错误比例，观察到遵从/抗噪不是同一轴；§IV 的 no-context probe/Table 4 另测参数回答能否命中冲突答案，不是全模型完全未记忆证明。模型先验的相关性非因果，风险、比例和效果限定当前训练与语料，不复写为「总相信检索」。仅报告这两条修订后的评价边界，不纳入领域应用实验。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言：

- Anthropic Research 和 DeepMind/Google 出版档缺 2024-08-20 官方日截面。若取得带该日日期的完整作者正文或原日目录，仅重开对应入口。相邻日志不能代替。
- Z.ai/ERNIE 缺各自「查看更多」后的 2024-08-20 官方档；Seed 缺官方年目录能解释 47/52 差额的分页或原博客当日归档；MiniMax 缺带日期的中英文历史页或候选作者原稿。定点重开受影响来源，不为填记录把现站最新资料当历史新稿。
- Phi-3.5 的早期权重提交与当时公开权限不是同一事件；三份首张卡片提交均在北京时间 08-21，Microsoft 正式公告为 08-22。仅当恢复 08-20 BJT 的作者明确发布或带日期的独立官方公开快照才重开目标窗，不能用较晚卡片或公关时间补成首公开。
- 用户暂停混元及不可分割材料、指定 OpenReview `FDruZlKWUb` 及其替代路径，未访问；仅明确恢复授权才重开。AI for Science 不在本项目阶段。

## 6. 复核

复核者：Codex 主审（非本日报作者，独立于当日作者上下文）
结论：通过

核对 14 个日源及 1 个具名边界，按 08-20 CS 原榜配对全部拟采用身份，并定点重读对应精确原件的机制、实验、重要修订及 Books 采用段。复核发现 Lory v1 Fig.5/Table 8 已含 v2 Fig.5/Table 2 的同一对照，移至不计入的修订；CodeHalu 收窄为既有跨模型筛选的样本量与阈值依据。另复查三处书稿实际增量及边界、修订高风险排除与撤回栏，并从 RAG、评价、架构、GPU、Agent、机构复发和版本归属分层抽样。未重扫宽榜、无关附件或暂停源；原档缺口与 Phi 首公开不确定性按 §5 隔离。V3、链接和空白检查通过。
