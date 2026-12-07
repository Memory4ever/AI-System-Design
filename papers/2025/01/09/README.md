# Daily Research — 2025-01-09

**规范：** V3
**窗口：** 2025-01-08 ～ 2025-01-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T10:18:20+08:00

## 1. 结论

按北京时间 1 月 8 日重建，不引用既有 Weekly 或其他日期的候选判断。有界主题队列的 27 个家族（20 标准、7 深入）已独立验收，包括智谱的可定位实现差分和独立抽检找回的合成问答评价。Ch34 已写入偏好目标曲率与更新尺度的区别；Ch36 已写入区域光路分流机制，生产流量测量、32 卡原型和大规模模拟不能合并为同一速度结论。两处书稿独立读回通过；外部日期和目录缺口仍隔离，见[同日发现记录](../_sources/daily-20250109/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[官方 RSS](https://openai.com/news/rss.xml)；按 pubDate UTC 换算北京日，邻接 2024-12-27 和 2025-01-14，窗内无条目 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)和[Models](https://www.anthropic.com/news/models)检查版本/Agent；[Alignment Science Blog](https://alignment.anthropic.com/) 2025-01 只有 1/10、1/21 两条，作者原页的 `data-published` 与目录身份匹配；未见本窗相关发布 | 已检查 | 结论限官方目录，不把 Research 首页推荐条目当完整日期序列 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)覆盖窗前后，1/8 算法热力学不在主线；[Google Research Blog 1 月](https://research.google/blog/2025/01/)仅 16、22、23 日，论文目录按 2025+主题有界检索 | 受阻 | Google Research 独立论文目录未给可穷尽的历史逐日索引；用户指定不查的家族未访问、不改道 |
| SRC-META-AI | 从 [Research](https://ai.meta.com/research/) 到[官方 Publications 按新到旧第 10 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10&sort_by=most_recent)，目标窗夹在 2 月 6 日与 1 月 4 日之间无目录条目。核页 9/11 与 [FAIR 冬季发布](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/)及[2 月发布](https://ai.meta.com/blog/machine-intelligence-research-new-models) | 已检查 | 不代表目录之外无研究 |
| SRC-QWEN | [官方 Blog 第 4 页](https://qwenlm.github.io/blog/page/4/)底部 2025-01-14，紧接[第 5 页](https://qwenlm.github.io/blog/page/5/)顶部 2024-12-25 | 已检查 | 无 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)与[官方更新目录侧栏](https://api-docs.deepseek.com/news/news250120/)；V3 2024-12-26，APP 2025-01-15，R1 2025-01-20，窗内无技术新发布 | 已检查 | 无 |
| SRC-MOONSHOT | 在 [Kimi 原始技术报告页](https://www.kimi.com/blog/kimi-k1-5.html)的官方研究索引中，比对 Mooncake 2024-06-26 和其下一项 Kimi k1.5 2025-01-20；[早期 Git 项目](https://github.com/MoonshotAI/Kimi-k1.5)与后者匹配，平台更新博客起于 2/17 | 已检查 | 结论仅限可查官方项目/目录 |
| SRC-TENCENT-HUNYUAN | 用户明确停止该来源核查，未访问、未重试、未改道 | 受阻 | 用户停查，不作否定性覆盖 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)与[官方发布档案](https://docs.z.ai/release-notes/new-released)及发布年表定点；在 [zai-org](https://github.com/zai-org) 历史模型中发现 CogVideoX 1/8 LoRA 实现，核当日提交与 README | 受阻 | 已确认一个原始技术发布；不能恢复更早论文目录的目标日全条目；不以线上现代目录中的空代实际无发布 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)及 [Research](https://seed.bytedance.com/en/research)同站目录 API 按 2025 年升序：论文最早 1 月 14 日；博客相邻 1 月 6 日 workshop 征稿与 1 月 20 日豆包实时语音，停在首条越过窗口，不延伸主题 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与 [ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)原入口；旧档由[千帆官方更新日志 2025 年 1 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月)定界，1/9 精调/评估更新与 1/7 SDK 记忆更新相邻，无 1/8 行 | 已检查 | 不把 API 支持第三方模型写为智谱或百度模型首发 |
| SRC-XIAOMI-MIMO | [MiMo 官方项目](https://github.com/XiaomiMiMo/MiMo)创建于 2025-04-26，README 同日首发；[小米披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a)确认 4 月推出开源推理模型 | 不适用 | 无 |
| SRC-MINIMAX | [英](https://www.minimax.io/blog)/[中](https://www.minimaxi.com/blog)技术博客、[GitHub](https://github.com/MiniMax-AI)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)；定点恢复官方 [S2V-01](https://www.minimax.io/news/s2v-01-release) 1/10、[I2V-01-Live](https://www.minimax.io/news/i2v-01-live-release) 1/12、[Speech-01-HD](https://www.minimax.io/news/speech-01-hd-release) 与 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 1/15，均窗外 | 已检查 | 限官方主题切片，未把 1 月中旬产品倒算至窗内 |
| SRC-ARXIV | 12 类按主题检索；官方月列表 ID 边带补检、OAI 1 月 7–8 日 UTC 作旧版信号，DataCite 登记范围 8 页读完；[公告规则及停止点](../_sources/daily-20250109/DISCOVERY.md#arxiv) | 受阻 | 已隔离 6 个跨日 v1 与 1 个新证据修订的日期缺口，不宣称 12 类完全召回 |
| 表外：[NVIDIA](https://nvidianews.nvidia.com/news/nvidia-launches-cosmos-world-foundation-model-platform-to-accelerate-physical-ai-development) | 因 Cosmos 家族定点核：CES 公告/模型卡在窗前；arXiv 精确技术报告另有同日日期约束；官方 Blog 的现链接非历史快照 | 已检查 | 不声称技术报告的全球首次公开；早期附件首次可取日期未核实 |
| 表外：[NeurIPS 2024 论文集](https://proceedings.neurips.cc/paper_files/paper/2024/hash/3f9bf45ea04c98ad7cb857f951f499e2-Abstract-Conference.html) | 因 2405.13226v2 的加速数字变化，定点核 Dataset Decomposition 在当期正式原件已写相同的 6×，不作为本日新发现 | 已检查 | 无；未展开会议目录 |
| 表外：[ICML 2024 正式论文集](https://proceedings.mlr.press/v235/fei24a.html) | 因 2501.03230 显示原始提交于 2024 年，定点核 Video-of-Thought 同一机制已有去年正文 | 已检查 | 无；仅定点归属，不扩扫描会议 |
| 表外：[AAAI Digital Library](https://ojs.aaai.org/index.php/AAAI/article/view/34605) | 因 Backdoor Token Unlearning v1 的日期区间跨日，找该家族必要时间证据；正式出版在窗后 | 已检查 | 不反推 arXiv 首公开；不延伸攻击方法或复现 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AlphaPO -- Reward shape matters for LLM alignment](https://arxiv.org/abs/2501.03884v1) | 2025-01-08 | 调整 policy-based reward 形状以重新分配 preference 更新，不把似然位移当作固定代价；3 + 1 + 2 = 6 | 深入完成 | 整合：`TRAIN-DPO` [Ch34 preference scale](../../../../books/part-04-training-system/34-dpo.md#preference-scale-与-optimization-scale-不应共用一个旋钮)，固定 β/γ 时的曲率和全局更新尺度分开；独立写后复核通过 |
| [MTRAG: A Multi-Turn Conversational Benchmark for Evaluating Retrieval-Augmented Generation Systems](https://arxiv.org/abs/2501.03468v1) | 2025-01-08 | 回合依赖、不可答问题和分阶段评价让单轮检索指标不再足以验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) 的检索/生成与拒答归因；保留三档对照与回合切片的具体证据在日报 |
| [mFabric: An Efficient and Scalable Fabric for Mixture-of-Experts Training](https://arxiv.org/abs/2501.03905v1) | 2025-01-08 | 利用线上 MoE 通信局部性只重配置区域内光路，以改变静态网络过配与全局重配的成本取舍；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 拓扑映射](../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理)，Opus 与 Flux 两段之间；独立写后复核通过 |
| [Localizing AI: Evaluating Open-Weight Language Models for Languages of Baltic States](https://arxiv.org/abs/2501.03952v1) | 2025-01-08 | 翻译接近强基线的模型仍有开放生成语言错误，部署准入需按实际输出协议测；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的任务/协议分责和逐语言开放生成复核；小区域试点不改长期规则 |
| [Entropy-Guided Attention for Private LLMs](https://arxiv.org/abs/2501.03489v1) | 2025-01-08 | 密文推理去非线性时把浅层过高与深层塌缩分开，静态归一化和熵正则各处理一个压力；3 + 2 + 2 = 7 | 深入完成 | 仅报告：特定 GPT-2/协议工作点，现有私有推理联合验收规则已覆盖部署边界 |
| [Effective and Efficient Mixed Precision Quantization of Speech Foundation Models](https://arxiv.org/abs/2501.03643v1) | 2025-01-08 | 在同阶段搜索 bit 分配与量化权重，而不是训练各统一精度作为先验再从头压缩；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者语音 CTC 压缩证据，非新推理执行计划或通用 bit 处方 |
| [Realistic Test-Time Adaptation of Vision-Language Models](https://arxiv.org/abs/2501.03729v1) | 2025-01-08 | 打破所有可选类都在批内、在线 batch 独立同分布的评价假定，按伪计数将类统计收缩到文本锚；3 + 2 + 2 = 7 | 深入完成 | 仅报告：少有效类与合成相关流下的 CLIP 局部证据，不能作为通用适配配方 |
| [RAG-Check: Evaluating Multimodal Retrieval Augmented Generation Performance](https://arxiv.org/abs/2501.03995v1) | 2025-01-08 | 可核视觉支持与检索相关性分开，并排除无可检验的主观断言而不把它们算错；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) 的分阶段归因和逐事实证据评价 |
| [Can LLMs Design Good Questions Based on Context?](https://arxiv.org/abs/2501.03491v1) | 2025-01-08 | 合成问题时，答案有无上下文的对照与证据位置覆盖不能用同一质量分代理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两个模型和固定 Wiki 语料的诊断对照，未验证真实 RAG 或同任务 QA 对照 |
| [Sa2VA: Marrying SAM2 with LLaVA for Dense Grounded Understanding of Images and Videos](https://arxiv.org/abs/2501.04001v1) | 2025-01-08 | 用语言主干的专用 SEG hidden state 驱动独立 SAM2 读出，同一文字接口消费不同图像/视频输出；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的语言主干与空间读出分责；本报告保留 SEG 特例 |
| [Are VLMs Ready for Autonomous Driving? An Empirical Study from the Reliability, Data, and Metric Perspectives](https://arxiv.org/abs/2501.04003v1) | 2025-01-08 | 加全黑图对照与题型/人评切片，反驳腐蚀仍高分就等视觉可靠的评价捷径；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 按输入模态分配验证权限；此处保留汽车协议反证 |
| [OmniManip: Towards General Robotic Manipulation via Object-Centric Interaction Primitives as Spatial Constraints](https://arxiv.org/abs/2501.03841v1) | 2025-01-08 | 把 VLM 语义提议变成物体坐标中的交互点/方向和可重查的几何约束，再由实时状态执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限机械臂与对象族上的双环实例，未证明 Ch26 既有角色边界需重写 |
| [CogVideoX Diffusers LoRA 预计算显存更新](https://github.com/zai-org/CogVideo#news) | 2025-01-08 | 把冻结编码器的目标 dtype 移到缓存生成前而非只控制训练主循环，降低该阶段存放权重的精度成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前提交的实作差分，未证完整 LoRA 显存普降和数值等价 |
| [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575v1) | 2025-01-08 | 同一视频预训练平台可用显式动作、指令或相机位姿作不同后训练输入，分别验证观测真实性与控制输入；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 的 action-conditioned transition](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-transition) 已分清视频预训、指定动作接口与控制验收 |
| [PromptGuard: Soft Prompt-Guided Unsafe Content Moderation for Text-to-Image Models](https://arxiv.org/abs/2501.03544v1) | 2025-01-08 | 在冻结文生图网络的输入条件上学习安全 soft prompt，可使安全控制不经另一个在线模型，但仍是模型/评分器相关策略；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防护信号须按实际模型版本与残余误差校准，不写入通用安全保证 |
| [Information-Maximized Soft Variable Discretization for Self-Supervised Image Representation Learning](https://arxiv.org/abs/2501.03469v1) | 2025-01-08 | 先对视觉表示变量作软离散再估跨增强的联合分布，约束非线性依赖而非只去线性相关；2 + 1 + 2 = 5 | 标准完成 | 仅报告：双视图统计上的有界 ResNet 证据 |
| [Reading with Intent -- Neutralizing Intent](https://arxiv.org/abs/2501.03475v1) | 2025-01-08 | 把检索文本语气变成可控扰动，比较原引文和中性化派生文本对 QA 的影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成对照不能给改写事实和证据权限签字 |
| [Align-Pro: A Principled Approach to Prompt Optimization for LLM Alignment](https://arxiv.org/abs/2501.03486v1) | 2025-01-08 | 训练小 prompter 改写冻结 consumer 的输入，并给冻结 policy 相对 RLHF 优化的条件差界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论比较依赖不可观测最优策略、局部实验身份有歧义 |
| [A Sequential Optimal Learning Approach to Automated Prompt Engineering in Large Language Models](https://arxiv.org/abs/2501.03508v1) | 2025-01-08 | 用特征共享的后验跨 prompt 候选转移观测，以 value-of-information 决定下次该评哪组特征；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定特征空间和指令诱导任务的搜索策略实例 |
| [SMIR: Efficient Synthetic Data Pipeline To Improve Multi-Image Reasoning](https://arxiv.org/abs/2501.03675v1) | 2025-01-08 | 先按图像与描述的联合邻域组织相关多图，再做合成指令，改变多图比较题的样本制作瓶颈；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未充分排除合成训练与同类自动评价的共享偏误 |
| [SLAM: Towards Efficient Multilingual Reasoning via Selective Language Alignment](https://arxiv.org/abs/2501.03681v1) | 2025-01-08 | 先量不同语言在各层的共享激活，再只更新被定位的部分 FFN，检验多语理解是否必经全参两阶段；2 + 1 + 2 = 5 | 标准完成 | 仅报告：语言集合、模型和数学问答工作点不足以普适定位层 |
| [Investigating the Impact of Data Selection Strategies on Language Model Performance](https://arxiv.org/abs/2501.03826v1) | 2025-01-08 | 给出局部反例：把句向量语义匹配加进 n-gram 数据重采样，并未在多数下游任务超过 n-gram 单用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模 MLM 负面对照、替换率与采样目标尚不能重写数据选择规则 |
| [CL3DOR: Contrastive Learning for 3D Large Multimodal Models via Odds Ratio on High-Resolution Point Clouds](https://arxiv.org/abs/2501.03879v1) | 2025-01-08 | 把高分辨率物体点云与精读难负例分开，并比较几何 grounded instruction 中 OR 与概率比损失；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三维输入质量、数据和损失的受限对照 |
| [Magic Mirror: ID-Preserved Video Generation in Video Diffusion Transformers](https://arxiv.org/abs/2501.03931v1) | 2025-01-08 | 把参考主体特征与空间结构条件分开，再以条件归一化适配视频 DiT，检验身份与运动之间取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单主体身份适配案例，不改变生成范式 |
| [VLM-driven Behavior Tree for Context-aware Task Planning](https://arxiv.org/abs/2501.03968v1) | 2025-01-08 | 用执行时读取最新视觉的条件节点，将设计时语义描述与运行时分支判定分开；2 + 2 + 1 = 5 | 标准完成 | 仅报告：固定动作语法与人参与的实机小样，不作为安全执行模式 |
| [Influences on LLM Calibration: A Study of Response Agreement, Loss Functions, and Prompt Styles](https://arxiv.org/abs/2501.03991v1) | 2025-01-08 | 用多模型回应作置信传感特征并控制 prompt 协议，检验样本间分歧如何影响而非替代校准；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) 已区分多模型信号与放行 |
| [CM3T: Framework for Efficient Multimodal Learning for Inhomogeneous Interaction Datasets](https://arxiv.org/abs/2501.03332v1) | 2025-01-08 | 向已冻结时序视觉主干分阶段加可训练 cross-modal adapter，对比普通并行 adapter 不足的负例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定视频分类 adapter 的插入位置与代价对照，未证缺模态生产可靠性 |

## 4. 证据与知识整合

### [AlphaPO -- Reward shape matters for LLM alignment](https://arxiv.org/abs/2501.03884v1)

[v1 正文](https://arxiv.org/html/2501.03884v1) §3.1–3.3 Eq. 8–9/12–17：偏好差拉大，不保证 chosen 概率上升；rejected 降得更多，两者同降也会扩大差。设 `s=log π(y|x)/|y|`，AlphaPO 用 `rα(s)=β(1−exp(−αs))/α`，极限 α→0 还原 SimPO；即使固定 β/γ，曲率同时调整每个 pair 的 sigmoid 权重和各响应的链式导数 `β exp(−αs)`，不是统一调学习率。单样本梯度分析及 Mistral/Gemma 的扫参表明非单调，不能保证每个 chosen 上升，也不把所有位移视为有害。

§4.1–4.3/4.5–4.6 与表 1/2：UltraFeedback 每题按同一模型重新采样五个回答（温度 0.8），PairRM 配对的 Llama-3-8B-Instruct、Mistral-7B-Instruct 上，AlpacaEval 2 LC WR 分别 42.05→45.37、29.71→33.03（百分点）；ArmoRM 的 Gemma-2-9B-Instruct LC WR 73.72→74.13，但原始 WR 67.36→65.89、Arena-Hard 59.0→57.7。跨模型/RM/任务不是一个总体效果，配对生成、judge、sweep 均非免费；未做实现或复现。以 Ch34 曲率差额为限额外核了 §3.3 的逐响应导数、pair margin 权重及 Fig.3/4 的非单调现象；当前正文保留 β/optimizer scale、raw chosen/rejected 与 KL 判据，并新增曲率这条不同旋钮，不是默认替换 DPO/SimPO。

### [MTRAG: A Multi-Turn Conversational Benchmark for Evaluating Retrieval-Augmented Generation Systems](https://arxiv.org/abs/2501.03468v1)

[v1 正文](https://arxiv.org/html/2501.03468v1) §3.1、§4.3–4.4：四个固定语料域，标注者用现有 retriever+generator 互动修正，110 段对话形成 842 个含既有历史的回合任务；同一轨迹的回合不独立。§5 Table 3–4：在 ELSER + rewrite 的实验下，首回合 R@5 为 0.89（102），后续 0.47（675）；后续非独立问句 0.42（120），独立问句 0.48（555）。这是不同难度/任务群的观察对比，不是增加回合必然导致下降。§6 Table 5 的 426 项（至多两个 reference passage）比较金证据/金证据+噪声/实际 top-5；金证据也不能替 generator 处理部分可答/不可答，个别模型/指标不单调，不能把三档差额当严格可加的因果分解。§7 人评 159 项，主要表列 152 可答/部分可答；人评、judge 与阶段指标的证据权限不同。Ch76 已明确“retrieval miss 与 reader 未使用证据”及拒答分账，本材料给出一组回合条件下的受限诊断实例，不需要重写该规则。

### [mFabric: An Efficient and Scalable Fabric for Mixture-of-Experts Training](https://arxiv.org/abs/2501.03905v1)

[v1 正文](https://arxiv.org/html/2501.03905v1) §3–5：128 Hopper、400Gbps NIC、Mixtral 8×7B 生产配置（TP4/PP4/EP8，4096 长度、microbatch 8）用作流量与计算间隙证据，不是 mFabric 部署。MoE 的 gate 后才有本轮 token 流量计数，不能用这组计数事前预测首个前向分发；若首分发等待按当轮数据重配，开销未必有计算间隙遮盖。区域内随后可用同层同轮 token count 推导回收及对应反向 All-to-All 需求，为重流量端点暂配 OCS 电路，其余仍走包交换电网络。关联不外推到其他轮；若另用历史流量预测，仍须单独验误差和退路。

§6 Fig.10–13：四台×8 A100、每台四个 100G ConnectX-6，三光一电，基线四个电 NIC；重配控制平均约 41.44–46.75 ms，但公共硬件的 OCS 完成后 NIC 激活平均 5.67 s、p99 6.33 s。作者的训练迭代比较扣除了这项激活开销，且只跑 Mixtral/LLaMA-MoE/Qwen-MoE 的选定层。§7 用 task DAG + 包级模拟，默认光网络中断 25 ms；100G/400G 的性能每美元变化不是生产实测。LLaMA-MoE 更多专家带来 fanout 不足、与理想 fat-tree 差距变大，是区域设计反侧。Ch36 保留实际就绪而非 switch ACK、动态区域可用条件与包交换退路；未核独立实现或复现。后版改题 MixNet 不回填 v1。

### [Localizing AI: Evaluating Open-Weight Language Models for Languages of Baltic States](https://arxiv.org/abs/2501.03952v1)

[v1 正文](https://arxiv.org/html/2501.03952v1) §2–3 Table 1/4：默认本地 Ollama 4-bit，Gemma 2 27B 翻译平均 COMET 0.89，接近 GPT-4o 0.90 与 DeepL 0.91；FLORES-200 是按句翻译。另用立陶宛语/拉脱维亚语开放 QA 各 10 题与母语评价，Gemma 2 27B 的语言错误占词比例为 4.08%/5.98%，包含语法、词形、语序和造词，不等于每 20 词一次造词，更不是事实正确率。分制和人群都不同，不能比较绝对数、归因为量化或外推全语言。Ch66 已要求不同输出模式拆评（已有多语候选评分不能代替自由生成的具体论点），故把这个试点作为定域反证保留。

### [Entropy-Guided Attention for Private LLMs](https://arxiv.org/abs/2501.03489v1)

[v1 正文](https://arxiv.org/html/2501.03489v1) §3–5/Fig.2、4/Table 2–3：MPC 的比较、开方等非线性会占通信/时延，移除 LayerNorm 与 FFN 非线性不是无损简化。受测 GPT-2 浅层容易出现接近均匀的高熵头，深层出现近零熵；静态权重/谱归一化或 FFN scaling 主要修训练塌缩，熵正则另处理浅层过载。12 层 GPT-2、CodeParrot 2.1B tokens、T=128 的作者 SecretFlow 双 AMD EPYC 7502 仿真式 WAN 设置，简化变体报告通信约 3.94× 降低、PI 延迟 1.72× 加速；与语言模型困惑度、层数/上下文/数据及不同变体分账，不是明文加速，也不验证密码协议安全。可比较 [Ch14](../../../../books/part-02-model/14-self-attention.md) 的注意力作读口与 [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 对隐私计算的部署边界；未核实现/复现。

### [Effective and Efficient Mixed Precision Quantization of Speech Foundation Models](https://arxiv.org/abs/2501.03643v1)

[v1 正文](https://arxiv.org/html/2501.03643v1) §III–VI、Table I–III：用可微 bit 选择与尺寸惩罚共同训练量化权重，可加全精度教师 KL；第二 pass 冻结 bit 分配再微调是可选步骤，不把两种实验混作一次训练。单 A40 48GB，LibriSpeech 100h clean、wav2vec2.0-base/HuBERT-large；在作者同初始化训练对照下联合路线降低相对两阶段方案的 WER/压缩成本，最高 8.6× 相对 32-bit 的例子还对 CNN 用 8-bit；表的平均 bit 指 Transformer encoder，不等 GPU 并发或端到端 ASR 加速。该材料是语音 QAT 的工作点，不把它改写成 [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的通用低比特执行配方。

### [Realistic Test-Time Adaptation of Vision-Language Models](https://arxiv.org/abs/2501.03729v1)

[v1 正文](https://arxiv.org/html/2501.03729v1) §3–5/Table 1–4：给定大 label vocabulary 不等于每批都包含所有类；随机构造少有效类的批（如 64 样本、1–4 个真实类）和用 Dirichlet 控制相关性的数据流，分别提压。StatA 在样本均值/协方差和文本 encoder 的 anchor 间按类别有效支持插值，训练不改 encoder；小样本时抑制被伪标签噪声拖偏，固定锚也可能损失真实 shift 下的可适应性。按独立批测试每配置 1,000 tasks；流测试每配置 100 条构造流，依赖官方 CLIP 和有界基准。其它方法在全类配置强、换类覆盖变弱，不能从这些模拟流推断生产漂移鲁棒、未知类检测或任何数据安全。核 [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的语义表示消费者与 Ch66 的评估协议边界，不把分类协议当通用 VLM 能力。

### [RAG-Check: Evaluating Multimodal Retrieval Augmented Generation Performance](https://arxiv.org/abs/2501.03995v1)

[v1 正文](https://arxiv.org/html/2501.03995v1) §III–IV：RS 给 query–image 配对打相关性；将回答拆成原子陈述、判断可核性，再让 CS 在所选图像条件下判支持。图像经 VLM 变描述时可产生中间错误，最后评分不能自动追责到索引或解码。作者模型用 ChatGPT 衍生与人评混合数据（121K，101K/10K/10K），另用固定 COCO-QA 的 1,000 问/1,281 图作有限人评对照；候选池由 CLIP 制备，规则判据也会漏/错判 subjective，不能把评分器准确、支持判定与世界事实混同。额外图文模型、分段、人评与校准都计费；Ch76 的检索 miss、非支持生成和引文资格已分责。

### [Sa2VA: Marrying SAM2 with LLaVA for Dense Grounded Understanding of Images and Videos](https://arxiv.org/abs/2501.04001v1)

[v1 正文](https://arxiv.org/html/2501.04001v1) §3.1–3.4、§4.2 Table 7–8：不是让 LLM 直接输出掩码序列，而让其 SEG hidden state 成为 SAM2 decoder 的 prompt；独立图像/视频输入进 SAM2，video 用关键帧 mask 与 SAM2 memory 追踪，文字生成不会消费 SAM2 输出。共同 SFT 以文字与像素损失训练；去图像 QA 数据会降 MME/MMBench，说明联合数据有分工，但数据消融未把选择 SAM2、主干与所有数据因素完全正交。Ref-SAV 自动标注与后续人工校验分账；像素/文字正确率不能互代，未检真实部署延迟或外推所有可替换 backbone。Ch23 已有“语言主干后的表示重新交给独立空间 head，不由问答代替稠密预测”。

### [Are VLMs Ready for Autonomous Driving? An Empirical Study from the Reliability, Data, and Metric Perspectives](https://arxiv.org/abs/2501.04003v1)

[v1 正文](https://arxiv.org/html/2501.04003v1) §3.3–3.5、§4.1–4.2 Tab.2/3/5、Fig.10：DriveBench 的 15 扰动+原图+全黑共 17 设置下，同题还测准确率，而不只看 GPT 评分对解释的偏好。多个 VLM 全黑仍近似原图，常见答案和问题所带相机/位置线索可维持高分；人子集只答选择题，不能拿 GPT 对详解加分的量表做人机对照。12 模型、有限两数据源、温度/top-p 0.2、512 输出上限，非闭环驾驶或安全认证；全黑测试揭出可能未读视觉，不反向证明识别器的唯一内部原因，腐蚀显式提示也可能使分数下降。Ch66 已明确单/联合模态评估权限与证据因子；此处不做操作建议或安全放行。

### [OmniManip: Towards General Robotic Manipulation via Object-Centric Interaction Primitives as Spatial Constraints](https://arxiv.org/abs/2501.03841v1)

[v1 正文](https://arxiv.org/html/2501.03841v1) §3.1–3.3 Fig.1/Algorithm 1、§4.1–4.3 Table 1：不用直接让语言模型回归机器人绝对动作，在主动/被动物体 canonical space 里提出点、方向与距离/方向约束；规划通过采样、渲染和重新检查缩小候选，执行以 6D pose 跟踪闭合，失败可退出，VLM 通过不等实际动作有效。作者用 Franka Panda、两台 RealSense D415 与 12 项刚体/关节操纵，部分基线不支持所测任务形成的缺项不能按 0 统一比较。单视角 3D/姿态估计错误可能共同传递，非通用 zero-shot 保证、真实控制安全或物理精度证明。对应 [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的提议–执行分责和状态反馈，不写成新的动作授权。

### [CogVideoX Diffusers LoRA 预计算显存更新](https://github.com/zai-org/CogVideo#news)

同日官方公告和[历史提交记录](https://github.com/zai-org/CogVideo/commits/main/finetune/?since=2025-01-07&until=2025-01-10)匹配。[实际 patch](https://github.com/zai-org/CogVideo/commit/10de04fc083f8f05ec5c2241a526f598d65c3827)在 `prepare_dataset()` 中把冻结的 VAE 与 text encoder 统一 `to(device, dtype=state.weight_dtype)`，在生成 video-latent/prompt-embedding 缓存前执行，不是降低 adapter rank 或动态改 KV。若上游权重从 FP32 到 FP16/BF16，仅该组权重字节理论减半；workspace/输入/缓存输出、cast 峰值与实际训练峰值须分测，重新制备缓存时还要核 encoder 版本、dtype 与数值误差。[同日文档](https://raw.githubusercontent.com/zai-org/CogVideo/249fadfb768eb4c49f4f42dcad0b91d9beeadce7/finetune/README.md)给 2B FP16/4080 与 5B BF16/4090 等不同分辨率的硬件路线，不是同配置 A/B 峰值测量；同家庭另有短视频复制末帧的[输入形状修复](https://github.com/zai-org/CogVideo/commit/07766001f666ab3dead32a71f2d1e4c7d8b13e06)，不把它归因显存减省。未运行复现。

### [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575v1)

[v1 正文](https://arxiv.org/html/2501.03575v1) §2.2/§5.3/§6.2–6.3/§9：预训练用视频/tokenizer 学观测先验，后训练才接具体 action schema。例如 Bridge 手臂给连续 action vectors，AR 5B 插入动作嵌入，diffusion 7B 用独立条件分支；Cosmos-1X 的指令预测与有动作条件的下一帧走不同任务/数据。Bridge Table 23 与 IRASim-Action 比 PSNR/SSIM/latent L2/FVD，只能反映有限预测协议；静态 RealEstate10K 的 500 视频三维一致性切片不证明接触动力学、长时物体持久性或任意策略反事实。作者明确仍有物体持久与交互错误，非可靠模拟器。Ch25 已在视频预训练／动作监督分责与观测≠因果中覆盖对应原则；CES 模型发布在窗前，不与 v1 报告并计。

### [PromptGuard: Soft Prompt-Guided Unsafe Content Moderation for Text-to-Image Models](https://arxiv.org/abs/2501.03544v1)

[v1 正文](https://arxiv.org/html/2501.03544v1) §4.1/4.3、§5.1–5.5 Table 1–2、§6/§8.5：利用原内容与安全编辑后的训练对拟合附加条件 embedding，并以无害样本约束语义保留；它改变 T2I 生成条件而非外挂审核模型。作者用 Stable Diffusion 本地实验、选择数据与自动 NSFW 分类器量剩余比例，并用 COCO-2017 衡量良性保真；有限分类器阈值、主体和种子代表性、非独立数据生成与缺用户实验都限制外推。单图测时包含扩散与额外语言模型；与无额外模型的 baseline 相近，不证明所有 serving 配置零开销或跨模型可移植。只保存防护机制与检测/采用限制，不保存危险提示实例或红队复现。

### [Information-Maximized Soft Variable Discretization for Self-Supervised Image Representation Learning](https://arxiv.org/abs/2501.03469v1)

[v1 正文](https://arxiv.org/html/2501.03469v1) §III.B–E、§IV–V/Table V/VII–IX：每变量变成类别分布，跨增强估联合频数；用 pairwise cross-joint entropy 同时约束不变、非塌缩和冗余，作者因多元估计成本限 r=2。ResNet50/ImageNet 线性 probe 与相近双塔 VICReg/Barlow Twins 作对照，并分别消融 loss 和类别维数；单项调优与更大联合表不可免费外推，也不证明任意高阶独立、可解释性或生成模型通用收益。关联 [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) 表征学习；暂不改书。

### [Reading with Intent -- Neutralizing Intent](https://arxiv.org/abs/2501.03475v1)

[v1 正文](https://arxiv.org/html/2501.03475v1) §3/5/6.1–6.2 Table 1/2：固定问题，用合成平行文本改变上下文语气，Llama-3.1-8B-Instruct LoRA 学中性化再给问答模型；NQ 的全讽刺事实文本条件报告平均约 2.8% 改善，跨模型/各数据对照并非一律。语气识别、BLEU 重建和任务准确不同，数据改写可能改事实或篇幅，合成讽刺非自然检索分布，另有改写前向成本。Ch76 的原文证据优先可解释为何保留原 passage；这不是取代引文。

### [Align-Pro: A Principled Approach to Prompt Optimization for LLM Alignment](https://arxiv.org/abs/2501.03486v1)

[v1 正文](https://arxiv.org/html/2501.03486v1) §4–6 Eq.6/10/11、Thm.6.1、§7–8：训练 prompter、冻结下游模型；有界 reward 下的差界分别依赖最优 RLHF 与冻结模型的 TV 和原 prompter 引入的输入敏感性，减去理想 prompter 相对初始 prompter 的 KL 项；上界不是可直接测的线上保证。H100 上比较不改写、PPO prompter、更新 consumer；UltraFeedback/HelpSteer/Orca 的作者评价并未统一线上调用和调参预算；§7.1 两路 F1/F2 写同名 Llama-3.1-8B-Instruct，不能自补两个 frozen 身份。多一次调用、文本漂移和冻结模型支集瓶颈保留。关联 [Ch74](../../../../books/part-07-agent/74-prompt.md)，不是 RLHF 普遍替代。

### [A Sequential Optimal Learning Approach to Automated Prompt Engineering in Large Language Models](https://arxiv.org/abs/2501.03508v1)

[v1 正文](https://arxiv.org/html/2501.03508v1) §3.1/3.3/4/5.1/6.1 Table 3–4：把可组合的 prompt 特征和可行约束表示为变量，贝叶斯回归把已测反馈共享给相似候选；以一步 Knowledge Gradient 估额外评价的信息价值，用带约束优化求下一次试验，而非只选预测最高候选。13 个 instruction induction 任务比较 EvoPrompt 与 TRIPLE 等，展示 10/20 轮和早停工作点；相同轮数不保证候选生成、模型 token 和求解耗时相同。先验、特征可表达性与验证集过拟合限制外推。Ch74 已将 prompt search 作为独立预算的反馈控制，局部策略留日报。

### [SMIR: Efficient Synthetic Data Pipeline To Improve Multi-Image Reasoning](https://arxiv.org/abs/2501.03675v1)

[v1 正文](https://arxiv.org/html/2501.03675v1) §3.1–3.2/4.2/4.4 Table 3–5：用图像和 caption embedding 的合成相似度组织一组可比较但不相同的样本，然后由模型合成多图指令；相关/多样性旋钮比直接随机拼图有可测含义。用 Mantis 与 IDEFICS 系 8B checkpoint、160K / 100K 制备数据微调，SMiR-Bench 走模型 pairwise judge；同系列制备的题可能受风格偏差，任务/数据量匹配并不统一，不把题内胜率等作泛视觉或净成本证据。不同图的邻域错配、标注幻觉和额外编码均仍需验收，归 [Ch27](../../../../books/part-04-training-system/27-data.md) 的样本制备。

### [SLAM: Towards Efficient Multilingual Reasoning via Selective Language Alignment](https://arxiv.org/abs/2501.03681v1)

[v1 正文](https://arxiv.org/html/2501.03681v1) §3.1–3.2/§5.1–5.2 Table 2/4、Limitations：用相同问题的十语种激活重叠确定浅层候选，并只对这些 FFN 子层做监督微调；层位置消融的前提是同模型、数据与任务。7B/13B 约 8%/6.5% 参数，mGSM 7B 与 QAlign 相当，13B 的平均提高是本地工作点；跨一段与两段的时间差混有训练步骤、数据与参数范围。不能从 activation 相关性推出“语言只在低层”、跨模型固定六层或线上多语鲁棒。归 [Ch29](../../../../books/part-04-training-system/29-sft.md) 的选择性 SFT。

### [Investigating the Impact of Data Selection Strategies on Language Model Performance](https://arxiv.org/abs/2501.03826v1)

[v1 正文](https://arxiv.org/html/2501.03826v1) §3.2/4/6–7 Table 2：对 n-gram 与 Minilm 嵌入的高斯混合密度比加权，比较随机与 DSIR；在作者 MLM→GLUE 流程里 DSIR 领先 5/6 任务。因计算限制，HIR 的 47K 数据从 1.4M 子池选出后只替换 1.7M 中的 47K；不能把混合结果与完整 HIR 全池选择等同，报告的三 seed 下游结果也不意味着三次完整预训练。证据只说明更宽语义表征不自动改善 token 训练消费。Ch27 的采样分布与目标 holdout 已承载相关原则。

### [CL3DOR: Contrastive Learning for 3D Large Multimodal Models via Odds Ratio on High-Resolution Point Clouds](https://arxiv.org/abs/2501.03879v1)

[v1 正文](https://arxiv.org/html/2501.03879v1) §3.2–3.3/§5.2–5.3 Table 4/Fig.5：PointBERT 物体输入 8192 vs 1024 点影响下游可见细节；第三阶段在 NLL 外用同几何场景的困难负答做 OR 辅助训练，作者对照直接概率比/不同系数。更细点样、训练样本制备、推理输入上限和负例置信费用须计，局部 ScanQA/Scan2Cap/3D-POPE 的改善不是目标拆分的全因果证明，λ 消融也要保失败配置。归 Ch23 的跨模态表示/内容支持，不泛化为所有 preference objective 的结论。

### [Magic Mirror: ID-Preserved Video Generation in Video Diffusion Transformers](https://arxiv.org/abs/2501.03931v1)

[v1 正文](https://arxiv.org/html/2501.03931v1) §3.2–3.3/§4 Fig.4,7,8：分支抽不同参考信号，轻量 adapter 以条件归一化调制视频/文本特征；图像预训练与视频后训练消融观察到身份与时序质量分别受影响。附带 49 帧 480P 的资源对照仅适用作者配置；主体/服饰与多身份仍失败，评价不能从识别分证明真实同一人或广泛保留，无默认工具化或复现。归 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的条件与生成 tradeoff。

### [VLM-driven Behavior Tree for Context-aware Task Planning](https://arxiv.org/abs/2501.03968v1)

[v1 正文](https://arxiv.org/html/2501.03968v1) §III–VI/Fig.8：编排阶段让 VLM 给行为树视觉检查节点生成文字条件；执行到达节点时另一次绑定当前第一视角图像调用，返回判据才选分支。固定动作集、资产参数和人工编辑仍承担可执行性，不能由生成条件认证动作。咖啡场景仅检验少量杯子的状态与分支，传感错误、条件歧义和调用时延仍需保护，未验证任意动作粒度、多任务或部署安全；与 Ch26 的 planner 提议/控制器状态分权一致。

### [Influences on LLM Calibration: A Study of Response Agreement, Loss Functions, and Prompt Styles](https://arxiv.org/abs/2501.03991v1)

[v1 正文](https://arxiv.org/html/2501.03991v1) §3.1–3.4/§4–5/§7：在 12 目标模型、四种 prompt 和四套开放 QA 中，Calib-n 给同一辅助监督读多模型响应，和 Calib-1、BCE/FL/AUC 及验证集 Platt 分别比较；正确标签是 Prometheus-8x7b-v2.0 对照参考答案的二值判定。Brier/ECE、置信排序、在线错误和业务放行不同；一致的模型可能共同错，较低 ECE 既付多个生成与校准费用又不认证新模型/新任务。现有 Ch66 明有“模型分歧是 sensor，不是独立证明”；无需新增机制。

### [CM3T: Framework for Efficient Multimodal Learning for Inhomogeneous Interaction Datasets](https://arxiv.org/abs/2501.03332v1)

[v1 正文](https://arxiv.org/html/2501.03332v1) §3.2–3.3/§4 Table 1：先在冻结时序视觉主干中用视频适配器与 prefix 重新选择可用特征，再为额外模态新开各自的 cross-attention adapter，最后汇合；作者在自身预训骨干上发现普通 scaled-parallel adapter 很弱，位置/结构而非“只训练更少参数”决定有效性。EK-100、MPIIGroupInteraction、UDIVA 的任务和照明/视角不同，部分对照从既有公开实现重跑；12.8%/22.3% 是相对骨干的可训练参数，不是显存或延迟，新增模态还增加 adapter 数。不把训练时已知形态的接入外推成生产随意缺失、删除或增补模态的可靠性；通用边界保留在 Ch23/Ch30。

### [Can LLMs Design Good Questions Based on Context?](https://arxiv.org/abs/2501.03491v1)

[v1 正文](https://arxiv.org/html/2501.03491v1) §2.2–2.3、§3 Tables 1/3、Figs. 2–3：GPT-4o 与 LLaMA-3.1-70B-Instruct 各在同一组 256 个 Wiki 上下文生成 1,024 问。证据位置分桶与给/不给上下文的问答评分是不同的检查：由模型生成的问题相对 HotpotQA 的证据位置更均衡，但覆盖词/句比例较低；撤掉上下文会改变可答性评分。问题是先生成再评价，GPT-4o 还承担基于提示的评分，仅以有限人评分样本对照。人写问题的数据采集路径不同；QA 位置偏差是引用前人结果，不是同一文段、同一生成预算下的受控对照。这是定域的合成评测诊断，不能推出位置分布更均衡就使真实 RAG 更有效，也不改书稿验收机制。日期由[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.03491)登记与当期最早公告下界限定为 1 月 8 日北京日。

## 5. 缺口与下一步

以下为本窗终态保留项，无可执行的当窗待办。这些缺口不支持正面证据、Books 或无遗漏断言；仅满足各项原件或授权条件后，定点重开对应家族或来源。

- 用户停查：腾讯混元不恢复、绕行或索取替代材料；Google/OpenReview 用户指定不查的单一家族不恢复、不改道、不索取。两者不支持本窗候选、Books 或负面覆盖判断；仅在用户明确改变停查指令后重开对应项。
- 外部日期保留：下列 6 个 [arXiv 家族](../_sources/daily-20250109/DISCOVERY.md#跨日日期记录)有相关贡献信号，但联合约束只得到北京 1/7—1/8。未找到官方旧公告；日期/归档聚合页的标题不能补齐下界。未列当窗候选、未用于 Books。可接受恢复原件为官方历史公告/邮件或保存原始条目与日期的完整快照，或作者当期可日期化并含同一正文的公开发布；只重开相应家族。
- 外部修订保留：[2309.04195v2](https://arxiv.org/html/2309.04195v2#S4.SS2) 新增固定丢弃/数据增强的局部对照及 Hessian 谱说明，补强旧方案的范围；但旧 DOI `registered` 属 v1，v2 提交/OAI 只能定位潜在事件。无精确 v2 日公告或可日期化作者版，目前不用课题机制或数字作窗口证据、不入 Books；原件到达只重开该版本。
- 外部目录保留：[Google Research Publications](https://research.google/pubs/)与[智谱 Research](https://www.zhipuai.cn/zh/research)的可用目录不足以完整重建目标日；前者已核 DeepMind 官方日历与 Google Research 1 月博客、后者已独立核恢复的 CogVideoX 发布。未确认的目录缺段不支持“没有其它材料”的断言。只接受这两个来源目标日/目标主题的可日期化官方索引或原发布，届时仅恢复对应源；不扩大到用户停查家族。

窗外旁证：BoostStep (`2501.03226v1`) 与 Automated Generation of Challenging Multiple-Choice Questions for Vision Language Model Evaluation (`2501.03225v1`) 的 arXiv 公告区间均在北京时间 1/7；不进入本日，见[发现边界](../_sources/daily-20250109/DISCOVERY.md#arxiv)。

## 6. 复核

复核者：`jan09_pre`（独立首批准入）、`/root/jan09_independent`（独立终验与书稿读回）

结论：通过

首批核 6 个精确 v1 的题摘、4 个 DOI 登记、同期发号日程及当日主题范围；校准后纳入 Localizing AI 的有限多语诊断。终验逐项核 27 个候选及证据、各自日期和 Books 决定，并抽检分类排除、跨日界与重要修订：找回 03491 的两种合成题诊断、保留 03271 跨日及 2309.04195v2 的独立日期缺口，确认 2405.13226 的相同数字已有正式原件。实际读回 Ch34 曲率及 Ch36 gate 后首分发与三层证据的修改，不把仅报告的 Entropy-Guided Attention／StatA 写成新通用保证。未重跑宽目录、未访问用户停查材料；V3 格式与 Git 空白检查通过，不代替语义核验。
