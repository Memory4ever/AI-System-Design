# Daily Research — 2023-01-19

**规范：** V3
**窗口：** 2023-01-18 ～ 2023-01-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:49:29+08:00

## 1. 结论

自动并行要看生产者和消费者之间实际需要哪次搬运。评测也有类似的归因问题：重译测试集能改变同一模型的分数，误导提示下把原任务答对甚至可能意味着忽略了新指令。

arXiv 公告 908 项经主题筛选后保留 19 个家族，另按 IEEE 在线日期补回 1 个家族。20 项已审阅（19 标准、1 深入）。Ch36 已有覆盖 1 项，其余仅报告，未改书。视觉预训练的消融还表明，改变监督目标时也可能改变推理所用的特征数。以下均为作者离线实验、理论或成本估计；无线上并发或 SLO 对比，不以未披露的推理配置作性能断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；无匹配条目 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，无同日博文；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
| SRC-META-AI | Research、Blog 与 [同期出版目录](https://web.archive.org/web/20230114115637id_/https://research.facebook.com/publications/)、[月底快照](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/) 首屏按日核对；未定位当日主线发布 | 受阻 | 出版日非首次公开，目录不全 |
| SRC-QWEN | 官方站与 [Qwen 仓库](https://github.com/QwenLM/Qwen)；该模型公开仓始于 2023-08 | 不适用 | 不覆盖阿里其他研究 |
| SRC-DEEPSEEK | 官网及 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 公开仓始于 2023-11 | 不适用 | 限该系列 |
| SRC-MOONSHOT | 平台 Blog 与 MoonshotAI 公开项目页按长上下文与推理核日，博客可见日期始于 2024 年，未取到同期快照 | 受阻 | 无本窗原目录 |
| SRC-TENCENT-HUNYUAN | 依用户暂停设置未访问，不以镜像绕过 | 受阻 | 暂停 |
| SRC-ZAI | 智谱 Research 首查，交叉 zai-org、发行说明与 [GLM-130B 时间线](https://github.com/zai-org/GLM-130B)；未定位同日模型事件 | 受阻 | 研究页未回溯至完整日表 |
| SRC-BYTEDANCE-SEED | Research、论文目录与项目页查模型与训练；[团队介绍](https://seed.bytedance.com/en/)仅给成立年份，未取得同期目录 | 受阻 | 无法仅据年份判断当日 |
| SRC-BAIDU-ERNIE | 博客及 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 公开时间线核文心模型训练；历史提交区间 API 返回 403 | 受阻 | 无逐日变更索引 |
| SRC-XIAOMI-MIMO | 官网及 [MiMo 公开仓](https://github.com/XiaomiMiMo/MiMo) 始于 2025-04 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | 中英文博客、MiniMax-AI 与 Agent Tech Blog 当前可见条目按日期查语言、多模态、Agent；未能追至同期，存档无日表 | 受阻 | 历史索引缺失 |
| SRC-ARXIV | [官方 CS 公告](https://web.archive.org/web/20230118103359id_/https://arxiv.org/list/cs/new)；Wed, 18 Jan，新 453、交叉 79、替换 376，十二分类按主题与标题补检至 908/908，见[筛选](../_sources/daily-20230119/SCREEN.md) | 已检查 | 限清单主题 |
| 表外：[ACL](https://aclanthology.org/2022.mathnlp-1.1/) | 核 06758 | 已检查 | 不作本窗首次公开 |
| 表外：[SC22](https://sc22.supercomputing.org/proceedings/tech_poster/poster_files/rpost155s3-file3.pdf) | 核 06672 | 已检查 | 不作本窗首次公开 |
| 表外：[IEEE TMM](https://web.archive.org/web/20250322032001id_/https://ieeexplore.ieee.org/abstract/document/10017364/) | 定点核 10017364。原刊 `displayPublicationDate` 和 `dateOfInsertion` 均为 18 January 2023，题名、摘要及 DOI 10.1109/TMM.2023.3237166 与[作者稿记录](https://arxiv.org/abs/2301.07236v1)相符 | 已检查 | 仅核本次在线发表，未以次日 arXiv 公告重复计数 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Infusing Commonsense World Models with Graph Knowledge](https://arxiv.org/pdf/2301.05746v1) | 2023-01-18 | 训练时加图状态监督，检验移除图后的一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单轮游戏，非持久世界状态 |
| [Leveraging Large Language Models to Power Chatbots for Collecting User Self-Reported Data](https://arxiv.org/pdf/2301.05843v1) | 2023-01-18 | 人格修饰与信息格式交互影响槽位遗漏；2 + 1 + 2 = 5 | 标准完成 | 仅报告：四类自报话题，非通用推荐人格 |
| [$\texttt{tasksource}$: Structured Dataset Preprocessing Annotations for Frictionless Extreme Multi-Task Learning and Evaluation](https://arxiv.org/pdf/2301.05948v1) | 2023-01-18 | 把跨库字段抽取变成可检查的任务定义；2 + 1 + 2 = 5 | 标准完成 | 仅报告：英语判别任务接口，未验证跨库语义等价 |
| [Diffusion-based Generation, Optimization, and Planning in 3D Scenes](https://arxiv.org/pdf/2301.06015v1) | 2023-01-18 | 去噪迭代中引入场景、物理和目标约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仿真规划没有实机闭环保证 |
| [T2M-GPT: Generating Human Motion from Textual Descriptions with discrete Representations](https://arxiv.org/pdf/2301.06052v1) | 2023-01-18 | 动作离散化后用损坏前缀减轻自回归训练失配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只支持给定码本和动作语料 |
| [Multimodality Helps Unimodality: Cross-Modal Few-Shot Learning with Multimodal Models](https://arxiv.org/pdf/2301.06267v1) | 2023-01-18 | 共享表示允许把类名作为额外带标签样本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模板和已对齐空间是前提 |
| [Neuro-Symbolic World Models for Adapting to Open World Novelty](https://arxiv.org/pdf/2301.06294v1) | 2023-01-18 | 转移失配触发规则修正，再混入想象轨迹；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖符号观测和探索 |
| [Msanii: High Fidelity Music Synthesis on a Shoestring Budget](https://arxiv.org/pdf/2301.06468v1) | 2023-01-18 | 长音频频谱与短窗声码器分开训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只验证长度可行性，不保证听感 |
| [XNLI 2.0: Improving XNLI dataset and performance on Cross Lingual Understanding (XLU)](https://arxiv.org/pdf/2301.06527v1) | 2023-01-18 | 重译测试集会改变固定模型分数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未独立裁定译本等价性 |
| [AutoDDL: Automatic Distributed Deep Learning with Asymptotically Optimal Communication](https://arxiv.org/pdf/2301.06813v1) | 2023-01-18 | 将部分和作为候选布局，联合评估相邻算子转换与显存可行性；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 的布局重分布与模拟校准 |
| [HanoiT: Enhancing Context-aware Translation via Selective Context](https://arxiv.org/pdf/2301.06825v1) | 2023-01-18 | 逐层基于当前句过滤文档上下文；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分语料收益不一致 |
| [Masked Visual Reconstruction in Language Semantic Space](https://arxiv.org/pdf/2301.06958v1) | 2023-01-18 | 用句向量原型给遮挡图块生成语义目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖图文质量及训练配方 |
| [Which Model Shall I Choose? Cost/Quality Trade-offs for Text Classification Tasks](https://arxiv.org/pdf/2301.07006v1) | 2023-01-18 | 准确率门槛固定后，预测量会反转外部调用和本地微调的成本排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：按当时报价的估计，不是在线容量规划 |
| [Transformers as Algorithms: Generalization and Implicit Model Selection in In-context Learning](https://arxiv.org/pdf/2301.07067v1) | 2023-01-18 | 示例扰动的稳定性取决于输出头和层范数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定架构理论界 |
| [Prompting Large Language Model for Machine Translation: A Case Study](https://arxiv.org/pdf/2301.07069v1) | 2023-01-18 | 相似示例并非可靠的翻译提示选择器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单模型相关性不能给出通用排序 |
| [Are Language Models Worse than Humans at Following Prompts? It's Complicated](https://arxiv.org/pdf/2301.07085v1) | 2023-01-18 | 要区分忽略无关指令与违反明确改题；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅限构造的二分类样本 |
| [Vision Learners Meet Web Image-Text Pairs](https://arxiv.org/pdf/2301.07088v1) | 2023-01-18 | 图文预训练的收益随目标和读出方式变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定网络图文和视觉迁移 |
| [GLIGEN: Open-Set Grounded Text-to-Image Generation](https://arxiv.org/pdf/2301.07093v1) | 2023-01-18 | 冻结生成骨干，把布局条件接到可关断的门控层；2 + 1 + 2 = 5 | 标准完成 | 仅报告：检测分数不是用户意图或精确位置保证 |
| [Learning Customized Visual Models with Retrieval-Augmented Knowledge](https://arxiv.org/pdf/2301.07094v1) | 2023-01-18 | 把目标概念检索用于训练时定制，而非逐请求取图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已知类别名，非未知类别泛化 |
| [Effective End-to-End Vision Language Pretraining With Semantic Visual Loss](https://ieeexplore.ieee.org/document/10017364) | 2023-01-18 | 去掉推理时的区域检测器后，可在预训练时补入视觉监督，但须分开比较监督来源与推理特征数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：标注、教师和特征预算不同，无法归因于单一损失 |

## 4. 证据与知识整合

### [Infusing Commonsense World Models with Graph Knowledge](https://arxiv.org/pdf/2301.05746v1)

v1 §3.3、表 3–4。BART 联训叙述、图更新和环境任务，并随机去掉图输入；无图 LIGHT 人评每模型 100 次交互。全任务 I 的无问题比例 0.72，纯叙述 A 为 0.57，但场景冲突同为 0.23，另一个联合方案 F 仅 0.44。收益主要在动作一致性，代价是图标注及多任务权重选择，不能单归因于图。

### [Leveraging Large Language Models to Power Chatbots for Collecting User Self-Reported Data](https://arxiv.org/pdf/2301.05843v1)

v1 图 2–4、表 4。48 人使用 GPT-3，对结构式和描述式分别加减人格。描述式加人格覆盖 72%，不加 83%；结构式对应 83%、77%。原文报告交互作用 p<0.001；主题也有影响，后排字段常漏但饮食有例外。应另核缺失字段，不能以对话自然替代完整性或真实性。

### [$\texttt{tasksource}$: Structured Dataset Preprocessing Annotations for Frictionless Extreme Multi-Task Learning and Evaluation](https://arxiv.org/pdf/2301.05948v1)

v1 §4–7。相比隐含在预处理脚本里的列映射，显式声明文本路径、选项与正确索引或逐 token 标签，支持 400 多个任务。DeBERTa-v3-base 联训仍需任务头、标签规范化和四选项上限，作者引外部 36 任务五种子评价。没有同配方仅切换 schema 的对照，能说明接口可用，不能把排名归给标注格式。

### [Diffusion-based Generation, Optimization, and Planning in 3D Scenes](https://arxiv.org/pdf/2301.06015v1)

v1 图 6、表 4–5。以目标与可行性梯度调整场景条件轨迹采样，对比确定性 L2；机械臂成功率 72.87%→78.59%，规划步数也从 141.28 到 147.60。另在人姿优化中把 λ 从 1 推到 100，合理率反由 52.5% 降至 0。引导有迭代代价，不可把规划成功归给单个引导项。

### [T2M-GPT: Generating Human Motion from Textual Descriptions with discrete Representations](https://arxiv.org/pdf/2301.06052v1)

v1 表 3、6 和附录 C。CNN VQ-VAE 用 EMA 和码重置，GPT 训练随机替换输入码。HumanML3D 上 τ=0/0.5/0.7 的动作 FID 为 0.140/0.116/0.155，中档 Top-1 也由 0.417 到 0.491；需另训量化器，过强破坏上下文，不据此比较所有扩散与自回归方法。

### [Multimodality Helps Unimodality: Cross-Modal Few-Shot Learning with Multimodal Models](https://arxiv.org/pdf/2301.06267v1)

v1 表 1、图 5。CLIP 的类名提示与视觉示例联合训练线性头，沿用 CoOp 的 11 个测试集及三组划分。单样本平均 Top-1 64.1%，用少样本验证集早停的 Tip-Adapter 为 63.3%，原报告用测试集搜索则 64.5%。需模板和额外类语义，评估协议足以改变排名，不是无条件优胜。

### [Neuro-Symbolic World Models for Adapting to Open World Novelty](https://arxiv.org/pdf/2301.06294v1)

v1 算法 2、图 6。NovGrid 实际后继与规则预测冲突时更新规则并重训策略，实测与模拟 rollout 为 6:4；对照 PPO 和 DreamerV2，三次运行。规则更新可减少部分变化后的交互，但旧路仍通时，发现捷径仍需超过 25,000 步；增加想象占比反会妨碍恢复。未观察到的变化不会自动触发纠错。

### [Msanii: High Fidelity Music Synthesis on a Shoestring Budget](https://arxiv.org/pdf/2301.06468v1)

v1 §4–5。对立体声 mel 频谱做扩散，再经神经声码器和相位重建。单张 16 GB GPU，U-Net 用 190 秒音频片段、batch 4，声码器用 11 秒音频片段、batch 8，采样率 44.1 kHz。作者报告长样本可生成，也承认自然度下降、局部填补节奏突变。无匹配质量和预算的级联基线，不能推出更省算力。

### [XNLI 2.0: Improving XNLI dataset and performance on Cross Lingual Understanding (XLU)](https://arxiv.org/pdf/2301.06527v1)

v1 表 I–II 与实验分析。英语训练的 XLM-R base 在原 XNLI 和重译集上十五语平均准确率 73.11% 与 76.63%，其中英语均为 83.7%。同一训练行切换测试译本，差异不能算成模型进步。重译和标签复验都有成本；示例无法排除难度或翻译风格变化，也不能证明新版更准确。

### [AutoDDL: Automatic Distributed Deep Learning with Asymptotically Optimal Communication](https://arxiv.org/pdf/2301.06813v1)

v1 图 3、5–8 和 §4.5–4.6。沿设备网格的某一维，收缩轴被切开的矩阵乘可先产生局部和；它并非完整副本。下游要复制结果或只需分片，会改变归约与重分布成本。搜索 OneFlow Split/Broadcast/Partial Sum 组合时过滤显存不可行方案，把计算、通信和布局转换一起建模。重复层共用策略，坐标下降逐层试改、重启；候选空间能表达低通信方案，不等于启发式一定命中全局最优。

§5.2.3 图 9 是 Piz Daint 每节点一张 P100 16 GB、全精度 NCCL，batch 1,024×1,024 token，宽 8,192；64/128/256 节点对应 8/20/44 层。相对次优基线作者列训练耗时降幅 12%/36.1%/31.1%，正文中间值和摘要的“最高 31.1%”不一致，不采最大值。§5.3.3 图 10 的两节点 A100 混合精度，作者记每节点 16 卡，batch 2,048×1,024；0.35B 仍选数据并行，5.8B 数据并行 OOM 后相对 Megatron 通信少 21.6%，耗时只少 10%。不合并平台或推断同质量训练周期；搜参、拓扑校准及梯度验证仍需付费。

TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)「从布局边界到 Expert 执行计划」已按合法 placement 和边界重分布限定自动规划，「小规模仿真」已区分 replica/partition/partialsum、真实 profile 与峰值校准。新增是该框架的受限搜索对照，不改变两处结论。

### [HanoiT: Enhancing Context-aware Translation via Selective Context](https://arxiv.org/pdf/2301.06825v1)

v1 式 7、表 3、图 4。根据上下文和当前句的相关分数逐层选词，q 由验证集选择。单语上下文、总深度六层，IWSLT-2017 从全保留的 24.48 到一层统一注意力加五层选择的 24.94 BLEU；WMT-2019 同配置 38.22 到 38.40，却低于两层加四层的 38.62。选择也要算分，不能据删词比例推断端到端加速。

### [Masked Visual Reconstruction in Language Semantic Space](https://arxiv.org/pdf/2301.06958v1)

v1 图 2、表 1。用图块对句原型的概率分布替代像素目标，同时做图文对比。L-20M 训练 25 轮，ViT-B/16、32 张 V100、总 batch 4,096；ImageNet-1K 线性探测 RILS 71.5%，MAE+CLIP 64.5%，全量微调差距缩至 83.3% 对 82.9%。需额外目标与解码器，同轮数并非等算力。

### [Which Model Shall I Choose? Cost/Quality Trade-offs for Text Classification Tasks](https://arxiv.org/pdf/2301.07006v1)

v1 表 2–4。计入标注、微调和逐例推理，IMDb 目标准确率 90%，200 条时 GPT-3 与 T5 估算 3.89 和 6.53 美元，500 条时为 9.70 和 6.53。依据 RTX A6000 48GB 租价和 text-davinci-002 历史价格，排除预训练；任务、提示长度与报价都会移位，不假定同延迟或线上利用率。

### [Transformers as Algorithms: Generalization and Implicit Model Selection in In-context Learning](https://arxiv.org/pdf/2301.07067v1)

v1 定理 1、图 7。替换 m 个示例中的一个，在输入和标签单位球、值投影及 ReLU 映射范数至多 1、注意力权重范数受限且读出每行范数不超过 1/m 时，输出差界随 m 反比缩小，深度因子却指数增长。GPT-2 实验趋势不把证明扩展至多头因果掩码；[后版说明](https://arxiv.org/abs/2301.07067)明确加强稳定性保证，不倒算入本版。

### [Prompting Large Language Model for Machine Translation: A Case Study](https://arxiv.org/pdf/2301.07069v1)

v1 图 1、3 和表 2。GLM-130B 在 Wiki 消融集做单示例翻译，每池抽 600 个示例；高质量池 SemScore 与 COMET 的 Spearman ρ 为 0.16，混低质量后 0.30。扩展候选分布能放大相关，不能据此推断池内可靠排序。更多示例还增加提示处理开销，不能替代质量校验。

### [Are Language Models Worse than Humans at Following Prompts? It's Complicated](https://arxiv.org/pdf/2301.07085v1)

v1 §2、图 1–3。将 RTE/MNLI 构造成底层 NLI 与表面任务答案冲突的题，比较人、T0++ 和 Flan-T5（均 11B）。人也能忽略无关提示；误导条件下人更常服从明确改题，此时较高 NLI 分反而可能指向未遵循指令。每个误导提示模型仅测五例，需另付人工基准和题目设计成本，不推一般人机理解差距。

### [Vision Learners Meet Web Image-Text Pairs](https://arxiv.org/pdf/2301.07088v1)

v1 §4、表 2–4。MUG 从遮挡视觉输入同时重建像素和生成配文。CC3M 同训 400 轮，ViT-B 全调 ImageNet-1K Top-1：CLIP 79.7%、MAE 83.0%、MUG 83.5%；冻结后线性探测 MUG 61.3% 却低于 SimCLR 63.3%。多加文本解码器不等算力匹配，不能用一项排名证明多模态总占优。

### [GLIGEN: Open-Set Grounded Text-to-Image Generation](https://arxiv.org/pdf/2301.07093v1)

v1 式 8、10、表 1、3。把框坐标与词表示注入门控自注意力，推理可前段开门、后段退回语言条件。COCO2014 验证上 LDM* 与 GLIGEN-CD 的 YOLO AP 为 0.6 和 21.7，FID 5.91 和 5.82；需新标注和训练层，未单独隔离开关时刻。LVIS 的 COCO-CD 版本 GLIP AP 6.4，真实图 25.2，未消除跨域差距。

### [Learning Customized Visual Models with Retrieval-Augmented Knowledge](https://arxiv.org/pdf/2301.07094v1)

v1 表 1、7。用目标概念取回 LAION 图文对，锁定文本侧并加图像门控块；CLIP B/32 用 10M 对后，ImageNet Top-1 从 63.2% 到 68.6%，同表消融直接全量调为 64.3%，两侧门控 68.7%。只是不见目标评测图，仍需类别、外部索引及 42.5M 可训参数；不能把全部增益归给检索。

### [Effective End-to-End Vision Language Pretraining With Semantic Visual Loss](https://ieeexplore.ieee.org/document/10017364)

[IEEE 原刊](https://web.archive.org/web/20250322032001id_/https://ieeexplore.ieee.org/abstract/document/10017364/)确认三类辅助视觉损失。按[作者稿 2301.07236v1](https://arxiv.org/html/2301.07236v1) §III-B–D、§IV-A，原先的检测器给区域特征带来物体语义，改用原始像素后，可以让视觉分支预测掩码区域的平均颜色（SSUL），用部分图像的 COCO Stuff 标注做语义分割（SEGL），或用 Faster R-CNN 的伪标签做集合预测（SPL）。三者分别依赖像素、人工标注和教师预测。SPL 还会改变送入跨模态交互层的特征数。

§IV-C [表 II](https://arxiv.org/html/2301.07236v1#S3.T2) 的 ViT 消融采用 600 × 600 微调输入，推理计时用 NVIDIA P40。VQAv2 基线为 68.95%，SEGL 为 70.92%，两者均为 40 ms。SPL 保留 36 或 100 个特征时分别为 69.41% 和 70.20%，对应 34 和 37 ms。36 个特征时与 SEGL 相差 1.51 个百分点，正文所说的差距不到 1 个百分点不适用于这一行。不能把时间差单独归给损失，也不能将表 IV 采用不同预训练预算与 VQA 分辨率的结果合并为通用加速比。该消融的推理精度格式、批量、文本长度和并发均为 Not Disclosed，生成长度与服务 SLO 不适用。仅保留这组离线取舍。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外：MathNLP 和 SC22 两项早稿若需核初次发布，回各自 2022 年正式材料，不在本日评分。

## 6. 复核

复核者：主协调者（非作者）

结论：通过

首批校准后复核三栏范围、19 项证据与处置，定点查 XNLI 译本、人格与格式交互、图监督、成本及部分和；AutoDDL 摘要与正文的极值冲突未用于推断，核 Ch36 布局转换与 partial sum，未改书。核 SCREEN 撤回、修订及旧稿信号，抽查 05832、06193 等应用与方法排除；未将 908 项全部重审或复现实验。 V3 单份校验通过。

补核（2026-12-27T22:40:25+08:00）：mid_recovery 独立校准并复核新增的 IEEE 10017364，核对原刊在线日、作者稿表 II 的四组数值、36 个特征时 1.51 个百分点的差距及表 IV 的对照边界。该项标准审阅后仅报告，原 19 项沿用既有复核。独立复核和 V3 校验通过。
