# Daily Research — 2023-08-02

**规范：** V3
**窗口：** 2023-08-01 ～ 2023-08-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-12T11:28:51+08:00

## 1. 结论

Curie 已独立检查原稿证据并提出定点修订。DiffProsody、Lookbehind 和 Text-CRS 受限准入，CALM v2 不作重要修订。现列 41 个去重家族：37 个本窗 v1 论文事件与 4 个重要修订，作者侧完成 34 项标准审阅、7 项深入审阅。849 是同期全 CS 榜位，不是主题命中、首发或候选数。无共享 Books 写入；独立复核通过，外部保留项见 §5。

本日最值得区分的三个比较：消融总效应不等原前向贡献；同样的工具调用数、上下文配额不等端到端成本；换干扰难度或换评估尺度都可以改变分数，却不能据此消除位置问题或宣称模型变强。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,459 项，08-01 当窗具名 [Workshop proceedings](https://openai.com/index/confidence-building-measures-for-artificial-intelligence/)是治理建议，未作为技术机制证据 | 受阻 | Research 旧目录 exact CDX 无捕获，缺当窗旧目录或等价官方原件 |
| SRC-ANTHROPIC | News 近窗 07-25/26 与 08-09；Alignment Science 8 月两条原发均 08-08 | 受阻 | Research 同期目录未恢复，两条切片非历史全站 |
| SRC-GOOGLE-AI | Google Research [8 月博客 p1](https://research.google/blog/2023/08/) 与 [p2](https://research.google/blog/2023/08/?page=2)读至 08-03，无 08-01；DeepMind 核 RT-2、Dramatron、Line Search 原件 | 受阻 | 须恢复当窗论文切片，DeepMind 目录后页 404 不代缺口 |
| SRC-META-AI | AudioCraft 博文为 08-02；可核 v0.0.2 的 Git 与 PyPI 时钟都为 08-02 BJT | 受阻 | 两个同期 FAIR 目录 exact CDX 无捕获，须同日原件 |
| SRC-QWEN | 官方历史表将相邻 Qwen-7B 权重列 08-03；旧 Blog 迁移 | 受阻 | 缺当窗旧技术发布目录；不以已知权重日期证明无其他事件 |
| SRC-DEEPSEEK | 现主页与后续 DeepSeek-Coder 作者仓，不覆盖本窗 | 受阻 | 缺同期官方目录/具名发布，不将现代网站缺页当不适用 |
| SRC-MOONSHOT | 创立在 2023 春；官方 Kimi Blog 至 2024-05-29 | 受阻 | 旧站本窗技术发布未恢复 |
| SRC-TENCENT-HUNYUAN | 本次按授权继续暂停，未访问 | 受阻 | 用户授权停项，非外部缺件；只凭另行授权重开，不计覆盖或零命中 |
| SRC-ZAI | 官方仓列 32K 权重 07-31、CodeGeeX2 07-25；HF 确版历史也未见本窗提交 | 受阻 | Research 入口未恢复，缺同期目录或当窗具名技术原件 |
| SRC-BYTEDANCE-SEED | 2023 年论文接口实查 11 条，最邻是 06-13/08-28，无 08-01；逐页定位到 1 个无返回实体的临界计数槽 | 受阻 | 降序 token 0 / 升序 token 11 缺实体，需解析该记录或取得同期目录 |
| SRC-BAIDU-ERNIE | 当代 Blog 为新目录；2023 Form 20-F 支持 3.5 在 7 月已参与测评 | 受阻 | 同期技术目录或具名原件未恢复 |
| SRC-XIAOMI-MIMO | 官方 MiMo 模型系列制品与报告始于 2025，区别早期小米其他模型 | 不适用 | 无；此处只指来源清单定义的 MiMo |
| SRC-MINIMAX | 2021 已成立，现中英文研究档和 Agent 技术档不覆盖 2023 | 受阻 | 需同期技术目录或带日期原件 |
| SRC-ARXIV | [同期 cs/new](../_sources/daily-20230802/DISCOVERY.md#arxiv-同期公告) New #1–457、Cross #458–529、Replace #530–849；查预定 12 类主题与确版增量，去重纳入 41 家族；#95 窗外、#824 官方撤回、#683 非重要修订，均不计 | 已检查 | [四项定点补检](../_sources/daily-20230802/DISCOVERY.md#四项定点补检结论)已完成作者判断；宽榜不逐项，跨主类与修订不靠榜位单独推断 |

逐源实际入口、时间和边界见[历史原件记录](../_sources/daily-20230802/DISCOVERY.md#同期机构与制品)。

## 3. 候选与判断

按北京时间同一材料家族去重。首批四篇已获独立准入回执；后续修订的定点复核见 §6。表中审阅状态表示作者证据阅读深度，独立签署见 §6。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [The Hydra Effect: Emergent Self-repair in Language Model Computations v1](https://arxiv.org/pdf/2307.15771v1) | 2023-08-01 | 消融后下游 attention 会补偿，直接读出与总效应不可混用；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION`，[Ch5 机制证据](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强) |
| [A Theory for Emergence of Complex Skills in Language Models v1](https://arxiv.org/pdf/2307.15936v1) | 2023-08-01 | 统计技能图给出组合技能与预测损失的条件联系；3 + 1 + 3 = 7 | 深入完成 | 仅报告：不把模型假设当工程能力预测 |
| [MovieChat: From Dense Token to Sparse Memory for Long Video Understanding v1](https://arxiv.org/pdf/2307.16449v1) | 2023-08-01 | 固定近窗加相邻合并，区分全局及定位读法；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 压缩取舍](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#ratedistortion-与下游容量必须联合选择) |
| [ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs v1](https://arxiv.org/pdf/2307.16789v1) | 2023-08-01 | 搜索替代单轨迹标注，分验真值工具与实际检索；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING`，[Ch78 候选选择与执行](../../../../books/part-07-agent/78-tool-calling.md#tool-discovery-与选择) |
| [Lost in the Middle: How Language Models Use Long Contexts v2](https://arxiv.org/pdf/2307.03172v2) | 2023-08-01 | 重要修订：随机文档替换困难干扰项，位置敏感仍存在；不重复评分 | 深入完成 | 仅报告：新增反证支持现有 Ch75 位置验收，不要求书稿调整 |
| [Understanding Diffusion Model Objectives as the ELBO with Simple Data Augmentation v4](https://arxiv.org/pdf/2303.00848v4) | 2023-08-01 | 重要修订：ImageNet 高分辨率表新增 FID 和 IS 反向变化；不重复评分 | 深入完成 | 仅报告：强化质量分项，不改变 Ch24 的目标/采样设计 |
| [UniAP: Unifying Inter- and Intra-Layer Automatic Parallelism by Mixed Integer Quadratic Programming v1](https://arxiv.org/pdf/2307.16375v1) | 2023-08-01 | MIQP 联合层间与层内计划，-only 消融验证可行域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：既有并行组合与计划验收不变 |
| [Scaling Sentence Embeddings with Large Language Models v1](https://arxiv.org/pdf/2307.16645v1) | 2023-08-01 | 同族大小在句向量相似度与迁移任务上不同序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限任务，不能当检索选型通则 |
| [Okapi: Instruction-tuned Large Language Models in Multiple Languages with Reinforcement Learning from Human Feedback v1](https://arxiv.org/pdf/2307.16039v1) | 2023-08-01 | 分语种 SFT 与合成偏好后训提供受控比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：翻译评价与原生语言偏好不能互换 |
| [AntGPT: Can Large Language Models Help Long-term Action Anticipation from Videos? v1](https://arxiv.org/pdf/2307.16368v1) | 2023-08-01 | 分开近程标签时序预测和长程目标条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不拓展为物理行动闭环 |
| [Comprehensive Algorithm Portfolio Evaluation using Item Response Theory v1](https://arxiv.org/pdf/2307.15850v1) | 2023-08-01 | 以潜变量刻画数据集难度和算法组合收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：难度依赖参与算法池 |
| [Guaranteed Optimal Generative Modeling with Maximum Deviation from the Empirical Distribution v1](https://arxiv.org/pdf/2307.16422v1) | 2023-08-01 | 同时约束生成分布逼近与偏离经验分布；2 + 1 + 3 = 6 | 标准完成 | 仅报告：受限 IPM 理论，不作隐私担保 |
| [A theory of data variability in Neural Network Bayesian inference v1](https://arxiv.org/pdf/2307.16695v1) | 2023-08-01 | 给 NNGP 核均值近似纳入数据异质性修正；2 + 1 + 3 = 6 | 标准完成 | 仅报告：无限宽假设，不改实际训练机制 |
| [Classification with Deep Neural Networks and Logistic Loss v1](https://arxiv.org/pdf/2307.16792v1) | 2023-08-01 | 无界 logistic 目标的收敛率条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不从二分类理论更改生成训练 |
| [Unified Model for Image, Video, Audio and Language Tasks v1](https://arxiv.org/pdf/2307.16184v1) | 2023-08-01 | 共享多模态训练的新任务均衡、两阶段对照，不重计早发制品；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 既有容量/采样取舍不变 |
| [VITS2: Improving Quality and Efficiency of Single-Stage Text-to-Speech with Adversarial Learning and Architecture Design v1](https://arxiv.org/pdf/2307.16430v1) | 2023-08-01 | VITS 的时长、对齐和前端对照检验端到端语音接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：英语局部接口，不替换音素前端 |
| [UniVTG: Towards Unified Video-Language Temporal Grounding v1](https://arxiv.org/pdf/2307.16715v1) | 2023-08-01 | 把异构时间标注转成可共享的监督接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同标注的度量边界仍保留 |
| [VPP: Efficient Conditional 3D Generation via Voxel-Point Progressive Representation v1](https://arxiv.org/pdf/2307.16605v1) | 2023-08-01 | 规则粗体素与稀疏细点云分阶段生产；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件 3D 生成实例 |
| [Efficient Semi-Supervised Federated Learning for Heterogeneous Participants v1](https://arxiv.org/pdf/2307.15870v1) | 2023-08-01 | 服务器有标与客户端无标的交替更新频率可调；2 + 2 + 1 = 5 | 标准完成 | 仅报告：不泛化至集中式大模型训练 |
| [Subspace Distillation for Continual Learning v1](https://arxiv.org/pdf/2307.16419v1) | 2023-08-01 | 保留特征子空间而不要求逐样本 logit 相等；2 + 1 + 2 = 5 | 标准完成 | 仅报告：稀薄 replay 和分类/分割约束 |
| [Sampling to Distill: Knowledge Transfer from Open-World Data v1](https://arxiv.org/pdf/2307.16601v1) | 2023-08-01 | 开放候选池筛选并传递跨样本关系以替代引入生成器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：外部池和师模型成本未消失 |
| [HAGRID: A Human-LLM Collaborative Dataset for Generative Information-Seeking with Attribution v1](https://arxiv.org/pdf/2307.16883v1) | 2023-08-01 | 人工把答案有用与引文是否支持分标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定英文证据与生成模型的评价实例 |
| [Primitive Skill-based Robot Learning from Human Evaluative Feedback v1](https://arxiv.org/pdf/2307.15801v1) | 2023-08-01 | 可读技能提案接受执行前反馈，改变真实交互成本；2 + 2 + 1 = 5 | 标准完成 | 仅报告：预设技能与人审限制 |
| [Defense of Adversarial Ranking Attack in Text Retrieval v1](https://arxiv.org/html/2307.16816v1#S3.SS2) | 2023-08-01 | 逐文档检测变好可伴整榜相关文档误删，防御必须另验排序效用；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`AGENT-RAG`，[Ch76 误拒与效用回归](../../../../books/part-07-agent/76-rag.md#rag-安全必须覆盖完整状态生命周期) |
| [Revisiting the Parameter Efficiency of Adapters from the Perspective of Precision Redundancy v1](https://arxiv.org/html/2307.16867v1) | 2023-08-01 | 固定目标存储预算下，低位宽可换更大 adapter 维数；按 Table 2 的视觉任务检验取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch30](../../../../books/part-04-training-system/30-lora.md#训练-rank部署-rank-与分配预算)的受限视觉对照，不推低位运行收益 |
| [Towards Codable Text Watermarking for Large Language Models v1](https://arxiv.org/pdf/2307.15992v1) | 2023-08-01 | 可编码水印将载荷、质量与诊断成本分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：统计标记不是身份认证 |
| [A Private Watermark for Large Language Models v1](https://arxiv.org/pdf/2307.16230v1) | 2023-08-01 | 将标记生成和只返回判定的接口分责；2 + 2 + 1 = 5 | 标准完成 | 仅报告：有限威胁模型下的识别证据 |
| [Virtual Prompt Injection for Instruction-Tuned Large Language Models v1](https://arxiv.org/html/2307.16888v1#S6) | 2023-08-01 | 防御实证显示运行时输入检查不足以覆盖训练数据形成的风险；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72 数据到工件的边界](../../../../books/part-06-ai-infrastructure/72-security.md#从数据批准到产物发布安全资格不能沿转换自动继承) |
| [L-Eval: Instituting Standardized Evaluation for Long Context Language Models v2](https://arxiv.org/pdf/2307.11088v2) | 2023-08-01 | 重要修订：开放题补齐同 4K 输入额度的截断/检索对照；不重复评分 | 深入完成 | 仅报告：对照更可比，仍不等同端到端费用 |
| [What Matters in Training a GPT4-Style Language Model with Multimodal Inputs? v2](https://arxiv.org/pdf/2307.02469v2) | 2023-08-01 | 重要修订：同一 MME 结果发生口径呈现更正，不能当增益；不重复评分 | 深入完成 | 仅报告：不把换尺度误作书稿性能改善 |
| [Improving Realistic Worst-Case Performance of NVCiM DNN Accelerators through Training with Right-Censored Gaussian Noise v1](https://arxiv.org/pdf/2307.15853v1) | 2023-08-01 | 以设备分布的低百分位替代平均精度作为优化信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：器件模型和小模型限制 |
| [An Efficient Approach to Mitigate Numerical Instability in Backpropagation for 16-bit Neural Network Training v1](https://arxiv.org/pdf/2307.16189v1) | 2023-08-01 | 低精度优化器分母保护改变稳定区间；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不搬用小模型的 epsilon |
| [Part-level Scene Reconstruction Affords Robot Interaction v1](https://arxiv.org/pdf/2307.16420v1) | 2023-08-01 | 部件重建把几何和关节关系作为可操作代理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不改物理环境验证门槛 |
| [Comparing normalizing flows and diffusion models for prosody and acoustic modelling in text-to-speech v1](https://arxiv.org/pdf/2307.16679v1) | 2023-08-01 | TTS 里韵律与声学目标的 flow/diffusion 取舍不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 oracle 与听评协议 |
| [LP-MusicCaps: LLM-Based Pseudo Music Captioning v1](https://arxiv.org/pdf/2307.16372v1) | 2023-08-01 | 同架构/同音频量对照标签与伪说明监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：伪标的描述丰富度不等听觉真实性 |
| [SelfSeg: A Self-supervised Sub-word Segmentation Method for Neural Machine Translation v1](https://arxiv.org/pdf/2307.16400v1) | 2023-08-01 | 从平行语料切出独立的自监督分词学习；2 + 1 + 2 = 5 | 标准完成 | 仅报告：NMT 比较不授权更换 LLM tokenizer |
| [Learning Generalizable Tool Use with Non-rigid Grasp-pose Registration v1](https://arxiv.org/pdf/2307.16499v1) | 2023-08-01 | 由同类物体的示范构造几何引导而非回放动作；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不替换闭环实机验收 |
| [Learning whom to trust in navigation: dynamically switching between classical and neural planning v1](https://arxiv.org/pdf/2307.16710v1) | 2023-08-01 | 在经典和神经规划器间学习状态相关的选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小样本路径效率不作安全保证 |
| [DiffProsody: Diffusion-based Latent Prosody Generation for Expressive Speech Synthesis with Prosody Conditional Adversarial Training v1](https://arxiv.org/pdf/2307.16549v1) | 2023-08-01 | 分开改变潜韵律采样器与训练侧韵律条件判别器，分验阶段时延、听感与识别误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已有少步与全链分账，VCTK 局部对照不改变选型 |
| [Lookbehind Optimizer: k steps back, 1 step forward v1](https://arxiv.org/pdf/2307.16704v1) | 2023-08-01 | 固定 batch 内累进扰动并累计多点下降方向，再提交慢权重，区别于只用末点或多次普通 SAM；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch28 保留为视觉历史对照，未证同梯度预算收益 |
| [Text-CRS: A Generalized Certified Robustness Framework against Textual Adversarial Attacks v1](https://arxiv.org/html/2307.16630v1#S6) | 2023-08-01 | 在受限词级变化域分开认证分类标签、覆盖和干净效用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch72 的分类防御案例，不转成任意文本或生成安全门槛 |

## 4. 证据与知识整合

支持和反证、确版位置、比较条件与 Books 理由见[原文对照](../_sources/daily-20230802/EVIDENCE.md)。没有可以由本对话直接执行的必要共享改动。

### [The Hydra Effect: Emergent Self-repair in Language Model Computations v1](https://arxiv.org/pdf/2307.15771v1)

CounterFact 干预后的部分补偿不证明自然前向冗余或可安全删层。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#the-hydra-effect-v1)。

### [A Theory for Emergence of Complex Skills in Language Models v1](https://arxiv.org/pdf/2307.15936v1)

同形的技能曲线需要更低损失和随机组合假设，不是相同参数量下的通用涌现。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#a-theory-for-emergence-of-complex-skills-v1)。

### [MovieChat: From Dense Token to Sparse Memory for Long Video Understanding v1](https://arxiv.org/pdf/2307.16449v1)

短视频定量不等长视频定量，v1 万帧案例不支持统一硬预算或无损定位。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#moviechat-v1)。

### [ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs v1](https://arxiv.org/pdf/2307.16789v1)

近似等调用数仅用于教师搜索；学生主表给真值工具，不是端到端发现。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#toolllm-v1)。

### [Lost in the Middle: How Language Models Use Long Contexts v2](https://arxiv.org/pdf/2307.03172v2)

不是 v1 的打乱排序或 GPT-4 子集；不能用弱干扰下的平均改善取消位置回归。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#lost-in-the-middle-v2)。

### [Understanding Diffusion Model Objectives as the ELBO with Simple Data Augmentation v4](https://arxiv.org/pdf/2303.00848v4)

Table 3 有反侧，但日程和权重同改，不能单因素归因。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#diffusion-objectives-as-the-elbo-v4)。

### [UniAP: Unifying Inter- and Intra-Layer Automatic Parallelism by Mixed Integer Quadratic Programming v1](https://arxiv.org/pdf/2307.16375v1)

同吞吐少搜索时间与跨节点高吞吐是两类结果，不承诺全空间最优。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#uniap-v1)。

### [Scaling Sentence Embeddings with Large Language Models v1](https://arxiv.org/pdf/2307.16645v1)

OPT 的 ICL 条件下，66B 并非 STS 最优；按目标分验，不拿参数量做代理。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#scaling-sentence-embeddings-v1)。

### [Okapi: Instruction-tuned Large Language Models in Multiple Languages with Reinforcement Learning from Human Feedback v1](https://arxiv.org/pdf/2307.16039v1)

区分翻译奖励与原生人类偏好；基座和语言资源不一致处不外推。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#okapi-v1)。

### [AntGPT: Can Large Language Models Help Long-term Action Anticipation from Videos? v1](https://arxiv.org/pdf/2307.16368v1)

视频动作序列和可推断目标产生局部预测增量，oracle 和真实可用输入分开。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#antgpt-v1)。

### [Comprehensive Algorithm Portfolio Evaluation using Item Response Theory v1](https://arxiv.org/pdf/2307.15850v1)

同池拟合和十折比较有诊断价值，不能将难度当外生真值或 LLM 通用量尺。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#algorithm-portfolio-irt-v1)。

### [Guaranteed Optimal Generative Modeling with Maximum Deviation from the Empirical Distribution v1](https://arxiv.org/pdf/2307.16422v1)

两方面的界有不同假设；距离经验分布不等样本不记忆。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#generative-modeling-and-empirical-deviation-v1)。

### [A theory of data variability in Neural Network Bayesian inference v1](https://arxiv.org/pdf/2307.16695v1)

合成与 MNIST 只检查特定 kernel 近似，不替代有限宽网络的证据。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#data-variability-in-neural-network-bayesian-inference-v1)。

### [Classification with Deep Neural Networks and Logistic Loss v1](https://arxiv.org/pdf/2307.16792v1)

组合低元结构才有不依环境维数的速率，非普遍高维保证。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#dnn-classification-with-logistic-loss-v1)。

### [Unified Model for Image, Video, Audio and Language Tasks v1](https://arxiv.org/pdf/2307.16184v1)

7 月 25 日已公开的代码权重不作今日首发；只保留 v1 新报告的训练证据。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#unival-v1)。

### [VITS2: Improving Quality and Efficiency of Single-Stage Text-to-Speech with Adversarial Learning and Architecture Design v1](https://arxiv.org/pdf/2307.16430v1)

听评、CER、同步单卡吞吐是三个读数，不能推多语言流式结果。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#vits2-v1)。

### [UniVTG: Towards Unified Video-Language Temporal Grounding v1](https://arxiv.org/pdf/2307.16715v1)

统一的是训练读出，不是伪标注真值，跨域收益需分别核。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#univtg-v1)。

### [VPP: Efficient Conditional 3D Generation via Voxel-Point Progressive Representation v1](https://arxiv.org/pdf/2307.16605v1)

ShapeNet 质量对照与不同训练人口的跨模型比较不能证明等成本普遍领先。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#voxel-point-progressive-representation-v1)。

### [Efficient Semi-Supervised Federated Learning for Heterogeneous Participants v1](https://arxiv.org/pdf/2307.15870v1)

小模型传切分激活可能抵消局部节省；同目标准确率和不可达基线分开。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#semi-supervised-split-federated-learning-v1)。

### [Subspace Distillation for Continual Learning v1](https://arxiv.org/pdf/2307.16419v1)

子空间计算、基线缓存与 task ID 按各自协议计账，不能推通用持续学习。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#subspace-distillation-v1)。

### [Sampling to Distill: Knowledge Transfer from Open-World Data v1](https://arxiv.org/pdf/2307.16601v1)

CIFAR-10/CIFAR-100 的 Table 2 分 150K、600K 两档与同档 DFND 对照；这不是 ImageNet 的双档实验。同采样量不等总成本。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#sampling-to-distill-v1)。

### [HAGRID: A Human-LLM Collaborative Dataset for Generative Information-Seeking with Attribution v1](https://arxiv.org/pdf/2307.16883v1)

更多引用不是更充分证据；相关性不证明引文数量造成错误。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#hagrid-v1)。

### [Primitive Skill-based Robot Learning from Human Evaluative Feedback v1](https://arxiv.org/pdf/2307.15801v1)

两项仿真、三项实机；Fig. 6 只比较一个实机子目标，Fig. 7 比较三项实机的人工反馈次数。均不认证无人安全或 VLA 通用性。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#primitive-skill-based-robot-learning-seed-v1)。

### [Defense of Adversarial Ranking Attack in Text Retrieval v1](https://arxiv.org/html/2307.16816v1#S3.SS2)

[§3.2.1 Table 2](https://arxiv.org/html/2307.16816v1#S3.SS1) 区分训练与测试同类和未见类别；前者的高检测正确率不能外推给后者。Table 3 再把逐文档检测与整榜 MRR、误删相关文档分开；单项改善不能替代排序效用验收。因是安全边界，定点深入核两表，只取防御证据。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#text-retrieval-defense-v1)。

### [Revisiting the Parameter Efficiency of Adapters from the Perspective of Precision Redundancy v1](https://arxiv.org/html/2307.16867v1)

Table 2 的固定目标存储对照同时改变位宽与维数；存储编码尺寸不等训练显存或推理速度。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#low-precision-adapters-v1)。

### [Towards Codable Text Watermarking for Large Language Models v1](https://arxiv.org/pdf/2307.15992v1)

只记防御性评价边界，不转述规避操作。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#codable-text-watermarking-v1)。

### [A Private Watermark for Large Language Models v1](https://arxiv.org/pdf/2307.16230v1)

错误率与共享层消融不能认证广义保密、真实权属或抗自适应。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#private-watermark-v1)。

### [Virtual Prompt Injection for Instruction-Tuned Large Language Models v1](https://arxiv.org/html/2307.16888v1#S6)

训练筛选在所测设定也非全防；只写防御与残余风险。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#virtual-prompt-injection-v1)。

### [L-Eval: Instituting Standardized Evaluation for Long Context Language Models v2](https://arxiv.org/pdf/2307.11088v2)

父版已有 judge 长度偏置和检索，本次只取 v2 Table 3 的同 4K 输入预算：GPT-4 judge 下截断 39.83%、BM25 42.36%、Ada 46.84%。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#l-eval-v2)。

### [What Matters in Training a GPT4-Style Language Model with Multimodal Inputs? v2](https://arxiv.org/pdf/2307.02469v2)

父子版 Table 7 数值尺度不同，Table 8 对应名次不变。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#what-matters-in-training-a-gpt4-style-language-model-v2)。

### [Improving Realistic Worst-Case Performance of NVCiM DNN Accelerators through Training with Right-Censored Gaussian Noise v1](https://arxiv.org/pdf/2307.15853v1)

蒙特卡罗尾部依赖所假定设备分布，不是安全-certified worst case。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#nvcim-tail-performance-v1)。

### [An Efficient Approach to Mitigate Numerical Instability in Backpropagation for 16-bit Neural Network Training v1](https://arxiv.org/pdf/2307.16189v1)

MNIST 和单 RTX 3080 的比较不决定大模型混合精度策略。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#numerical-instability-in-16-bit-training-v1)。

### [Part-level Scene Reconstruction Affords Robot Interaction v1](https://arxiv.org/pdf/2307.16420v1)

形状与关节分别评价，不证明真实动作可执行。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#part-level-scene-reconstruction-v1)。

### [Comparing normalizing flows and diffusion models for prosody and acoustic modelling in text-to-speech v1](https://arxiv.org/pdf/2307.16679v1)

比较阶段内效果，真实韵律与 oracle 不可混用。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#tts-flow--diffusion-v1)。

### [LP-MusicCaps: LLM-Based Pseudo Music Captioning v1](https://arxiv.org/pdf/2307.16372v1)

迁移收益不等零样本通用领先，保留标签监督和听觉真实性边界。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#lp-musiccaps-v1)。

### [SelfSeg: A Self-supervised Sub-word Segmentation Method for Neural Machine Translation v1](https://arxiv.org/pdf/2307.16400v1)

分词减少对平行语料的依赖，后续翻译训练仍需平行语料。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#selfseg-v1)。

### [Learning Generalizable Tool Use with Non-rigid Grasp-pose Registration v1](https://arxiv.org/pdf/2307.16499v1)

配准误差不等动作成功；同类仿真和部分点云限制可迁移性。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#non-rigid-grasp-pose-registration-v1)。

### [Learning whom to trust in navigation: dynamically switching between classical and neural planning v1](https://arxiv.org/pdf/2307.16710v1)

对照需分地图噪声、成功率与全样本/成功子集路径效率。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#learning-whom-to-trust-in-navigation-v1)。

### [DiffProsody: Diffusion-based Latent Prosody Generation for Expressive Speech Synthesis with Prosody Conditional Adversarial Training v1](https://arxiv.org/pdf/2307.16549v1)

Tables III–IV 将短步潜韵律生成与训练侧判别器的质量作用分开；同表 RTF 不代表端到端 TTS 服务时延。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#diffprosody-v1)。

### [Lookbehind Optimizer: k steps back, 1 step forward v1](https://arxiv.org/pdf/2307.16704v1)

固定内步数也不等同反传或墙钟预算；受限视觉对照支持比较更新规则，不支持等成本优越。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#lookbehind-v1)。

### [Text-CRS: A Generalized Certified Robustness Framework against Textual Adversarial Attacks v1](https://arxiv.org/html/2307.16630v1#S6)

只取防御结果：指定范围内的分类证书、覆盖、干净准确率和重复求值费用分开验。见[确版证据](../_sources/daily-20230802/EVIDENCE.md#text-crs-v1)。

## 5. 缺口与下一步

- **普通待办已清**：#422 的两条防御边界已落盘并通过定点复核，详见 §6。
- **外部源终态保留项**：OpenAI/Anthropic/Google Research/DeepMind/FAIR/Qwen/DeepSeek/Kimi/Z.ai/ERNIE/MiniMax 有已读官方切片，但缺同期全目录相应范围；只在取得同期官方归档或具名带日期原件时定点重开。Seed 降序 token 0 / 升序 token 11 缺实体；只用该条的可解析记录或同期等价目录重开。缺失材料不用于正面证据或 Books，也不支撑“无遗漏”。
- **授权停项**：混元依原授权暂停，不查 Catchup。若将来恢复，限当前报日的具体授权和窗口；本稿未作任何无命中声明。

## 6. 复核

复核者：Curie（独立，非作者）

结论：通过

- 合并前两轮：复用已核的到期来源切片、同期公告方法、五个 Cross 的 v1 日期、四个重要修订，以及未变候选的证据和 Books 判断。分层抽查了 20 个普通排除（范围、贡献、证据强度）与 5 个早公开排除，另查安全、撤回与修订信号；未逐项审阅其余宽榜。#95 窗外、#824 撤回、#442 窄准入及 Ch30 仅报告均已复核；L-Eval、Sampling to Distill、机器人 SEED 三项勘误均通过。机构历史目录和 Seed 单槽缺口按 §5 保留，不用来证明零新增。
- 本轮从原榜复核 #316/#378/#346 为 New、#683 为 Replacement；§3、§4 与证据底稿 41 个确版家族逐项一致（32 New、5 Cross、4 Replace），候选日期均为 2023-08-01。#316 的采样器与训练判别器对照、#378 的同内步数但非等反传预算、#346 的分类证书/干净效用/统计费用均成立，Ch24/28/72 的「仅报告」可保留。#683 父子版均有非目标损伤对照及相同方向的 HyperLex/IsA 结果；v2 澄清解释和读数，不构成重要修订。两版主文和附录本身均有 4 次与 10 次的口径不一致，不据此推断重跑或把结果当精确重复次数证据。
- 最后定点复核 #422：§4 与[证据底稿](../_sources/daily-20230802/EVIDENCE.md#text-retrieval-defense-v1)均已分别写明 Table 2 的未见类别边界和 Table 3 的整榜误删边界，与确版相符。§3 为「深入完成」，逐行复算 34 项标准、7 项深入；日期、评分和 Ch76「已有覆盖」不变。仅取防御性证据，无共享 Books 写入和未处理的普通待办。

作者机器检查：V3 结构和一致性校验、42 项日期窗口测试通过；41 个候选在 §3、§4 与证据底稿逐家族对应，已有候选日期保持不变，本地链接、锚点及三份 Markdown 空白检查通过。机器检查不代替最终语义验收。
