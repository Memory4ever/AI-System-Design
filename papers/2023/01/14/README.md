# Daily Research — 2023-01-14

**规范：** V3
**窗口：** 2023-01-13 ～ 2023-01-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:08:28+08:00

## 1. 结论

只把掩码位置计入损失，不会自动省掉其他位置的前向；图文联合训练也不必允许全部损失写入语言编码器。CS 公告 321 个不同 ID，12 类并集 219 条，主题及机构筛选后 20 个候选家族（19 项首发、1 项重要修订）均完成审阅。深入 4、标准 16，Ch23 和 Ch28 各整合一处，18 项仅报告。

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
| SRC-ARXIV | [当日 CS 三段公告及筛选](../_sources/daily-20230114/DISCOVERY.md)；按清单 12 类查模型、训练、推理、平台与 Agent，查完当日列表 | 已检查 | 仅限主题切片 |
| SRC-OPENREVIEW | 以[ICLR 2023 公开讨论安排](https://iclr.cc/Conferences/2023/CallForPapers)（2022 年 11 月已公开讨论）和 [SemPPL](https://openreview.net/references/pdf?id=WpduAgqVwv)、[grokking](https://openreview.net/references/pdf?id=en-0cllV_) 匿名在审正文核早稿，另查[CLeaR 投稿条件](https://www.cclear.cc/2023/CallforPapers) | 已检查 | 论坛和 API 访问受限，未以投稿时间代替公开日 |
| 表外：[HiLL](https://neurips.cc/virtual/2022/64400) | 定点核 MoP-RL 海报与摘要 | 已检查 | 不代表会议全量 |
| 表外：[ACL](https://aclanthology.org/2022.findings-emnlp.338/) | 定点核 SensePOLAR 的 2022 发表记录 | 已检查 | 不代表会议全量 |
| 表外：[ECML](https://ecmlpkdd-storage.s3.eu-central-1.amazonaws.com/preprints/2022/lncs13715/lncs13715069.pdf) | 定点核难度加权的早稿 | 已检查 | 不代表会议全量 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Causal Abstraction for Faithful Model Interpretation · 2301.04709v1](https://arxiv.org/pdf/2301.04709v1) | 2023-01-13 | 用跨样本交换中间状态检验解释，而非只看原输入拟合；2 + 2 + 3 = 7 | 深入完成 | 仅报告：匹配率与距离上界的对应关系未成立。 |
| [Efficient Preference-Based Reinforcement Learning Using Learned Dynamics Models · 2301.04741v1](https://arxiv.org/html/2301.04741v1) | 2023-01-13 | 让学习的动力学生成偏好提问，区分真实交互与模型内采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真偏好不保证真实安全。 |
| [HADA: A Graph-based Amalgamation Framework in Image-text Retrieval · 2301.04742v1](https://arxiv.org/html/2301.04742v1) | 2023-01-13 | 用图连接多套预训练特征，缩小需训练的融合层；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小融合层不等于整套计算小。 |
| [NarrowBERT: Accelerating Masked Language Model Pretraining and Inference · 2301.04761v1](https://arxiv.org/html/2301.04761v1) | 2023-01-13 | 只对掩码位置算损失不会自动省掉前向，收窄后续查询和前馈位置可减计算；2 + 2 + 3 = 7 | 深入完成 | 整合：TRAIN-PRETRAINING [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，监督位置段后。 |
| [Predictive World Models from Real-World Partial Observations · 2301.04783v1](https://arxiv.org/html/2301.04783v1) | 2023-01-13 | 部分观测下用未来片段构造补全监督，必须区分均值与事后最优；2 + 2 + 2 = 6 | 标准完成 | 仅报告：空间补全不是受动作控制的转移。 |
| [Learning to Memorize Entailment and Discourse Relations for Persona-Consistent Dialogues · 2301.04871v1](https://arxiv.org/html/2301.04871v1) | 2023-01-13 | 人格蕴含与对话连贯性可分配给不同的记忆分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：正交约束不证明语义独立。 |
| [SlideVQA: A Dataset for Document Visual Question Answering on Multiple Images · 2301.04883v1](https://arxiv.org/html/2301.04883v1) | 2023-01-13 | 跨页找证据、生成答案和生成算式需分开评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局限于带证据页和算式标注的任务。 |
| [CLIP2Scene: Towards Label-efficient 3D Scene Understanding by CLIP · 2301.04926v1](https://arxiv.org/html/2301.04926v1) | 2023-01-13 | 用二维语义选择点云对比样本，另加跨帧一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖图像与点云配准及提示词。 |
| [Everyone's Voice Matters: Quantifying Annotation Disagreement Using Demographic Information · 2301.05036v1](https://arxiv.org/html/2301.05036v1) | 2023-01-13 | 二值化投票可能消掉分歧预测信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：预测群体分歧不代表取得个人偏好。 |
| [Tracr: Compiled Transformers as a Laboratory for Interpretability · 2301.05062v1](https://arxiv.org/html/2301.05062v1) | 2023-01-13 | 用已知程序构造权重，为解释工具提供可核对的内部参照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：编译器设定的特征不等于训练自然产生的特征。 |
| [Toward Building General Foundation Models for Language, Vision, and Vision-Language Understanding Tasks · 2301.05065v1](https://arxiv.org/html/2301.05065v1) | 2023-01-13 | 融合编码器能读语言特征，不必把所有梯度回传给语言侧；2 + 2 + 3 = 7 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，多模态联合训练。 |
| [Improving Inference Performance of Machine Learning with the Divide-and-Conquer Principle · 2301.05099v1](https://arxiv.org/html/2301.05099v1) | 2023-01-13 | 变长批量可按子任务成本分核，但过度分割会拖慢长序列；2 + 2 + 2 = 6 | 标准完成 | 仅报告：线程分配拐点依赖算子与硬件。 |
| [A Cognitive Evaluation of Instruction Generation Agents tl;dr They Need Better Theory-of-Mind Capabilities · 2301.05149v1](https://arxiv.org/html/2301.05149v1) | 2023-01-13 | 区分指令候选缺失和误判听者如何执行；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限导航环境和听者模型集合。 |
| [Causal Triplet: An Open Challenge for Intervention-centric Causal Representation Learning · 2301.05169v1](https://arxiv.org/html/2301.05169v1) | 2023-01-13 | 对象与动作共现会掩盖干预表征的组合泛化失败；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限干预集不足以识别开放环境因果关系。 |
| [Scene-centric vs. Object-centric Image-Text Cross-modal Retrieval: A Reproducibility Study · 2301.05174v1](https://arxiv.org/html/2301.05174v1) | 2023-01-13 | 相同模型在检索方向和数据集改变后，连相对排名都可能无法重现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未定位唯一实现原因。 |
| [Why is the State of Neural Network Pruning so Confusing? On the Fairness, Comparison Setup, and Trainability in Network Pruning · 2301.05219v1](https://arxiv.org/html/2301.05219v1) | 2023-01-13 | 微调时长会改变剪枝后学习率的优劣；2 + 2 + 2 = 6 | 标准完成 | 仅报告：延长训练不是等预算改进。 |
| [Guiding Text-to-Image Diffusion Model Towards Grounded Generation · 2301.05221v1](https://arxiv.org/html/2301.05221v1) | 2023-01-13 | 从扩散模型中间表示同步读出开放类别掩码；2 + 1 + 2 = 5 | 标准完成 | 仅报告：自动标签不能充作独立真值。 |
| [Domain Expansion of Image Generators · 2301.05225v1](https://arxiv.org/html/2301.05225v1) | 2023-01-13 | 把新域更新集中在原生成器低敏感方向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：少量域的可组合性不能保证任意扩展无损。 |
| [See, Think, Confirm: Interactive Prompting Between Vision and Language Models for Knowledge-based Visual Reasoning · 2301.05226v1](https://arxiv.org/html/2301.05226v1) | 2023-01-13 | 视觉候选选择与理由核验可能各自限制回答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：自生成理由的一致性不等于忠实推理。 |
| [Masked Feature Prediction for Self-Supervised Visual Pre-Training · 2112.09133v2](https://arxiv.org/html/2112.09133v2) | 2023-01-13 | 重要修订：同模型换 AVA 评分代码，更新时空定位结果；不重复评分 | 深入完成 | 仅报告：纠正特定表格数字，不改变模型机制。 |

## 4. 证据与知识整合

以下为作者实验或推导，未作复现。质量对照不据以比较部署速度；未列硬件、精度、批量等不作跨配置推断，非在线负载不适用服务并发、生成长度与 SLO。

### [Causal Abstraction for Faithful Model Interpretation · 2301.04709v1](https://arxiv.org/pdf/2301.04709v1)

PDF §5、§8 页 18–19：先指定变量分组及输入输出映射，再将其他样本在指定节点的取值移入基样本，对比高层算法和网络的干预输出。定义 27 在指定干预域均匀计匹配，若仅让来源等于基样本就退化为行为准确率。定义 28 却以全状态平均距离为上界；定理 31 直接沿用匹配率 α。即便只比较同一输出，0/1 不匹配距离均值也应是 1−α，全状态还要检验内部变量。故只留测试设计，不采定理换算；要付多次前向与对齐选择成本，无固定映射时不能宣布解释忠实。

### [Efficient Preference-Based Reinforcement Learning Using Learned Dynamics Models · 2301.04741v1](https://arxiv.org/html/2301.04741v1)

图 1–2、表 3：先采集无监督轨迹学习动力学，用模型展开候选轨迹并比较偏好。Maze-Image 同为 1000 次提问，均有 2000 次无监督 rollout 时，无示范 MoP-RL 另用 800 次训练 rollout，在 16 次测试成功 25%；PEBBLE 用 3300 次仍为零。评价量小，模型训练与候选搜索未折算为环境交互等价成本，不推演现实机器人。

### [HADA: A Graph-based Amalgamation Framework in Image-text Retrieval · 2301.04742v1](https://arxiv.org/html/2301.04742v1)

图 2、§4.5 表 2 将两个模型的表示组成图，经消息传递得到可按余弦比较的图文向量。Flickr30k 换用 BLIP、CLIP 后，融合 RSum 仍高于 BLIP；CLIP 是零样本对照，不能把差额完全归给图结构。两套预训练特征的提取和存储仍要计费。

### [NarrowBERT: Accelerating Masked Language Model Pretraining and Inference · 2301.04761v1](https://arxiv.org/html/2301.04761v1)

§2 图 2、§3 表 1–2 和图 3：不同于先集中完成注意力再裁前馈位置，SparseQueries 在若干全句层后收窄 Q 和前馈更新，保留全句表示供 K/V 读取。Wikipedia 与 Books、15% 掩码、70k 步，每步 1728 条长度 512，8 张 A100 主机，精度 Not Disclosed，微批按可用显存设置。晚收窄通常改善下游结果但提速变小，验证 MLM loss 略高，部分高波动 GLUE 任务未纳入。原章只区分计损失位置，现补充何时改变计算图；不把 CLS 场景的速度套到逐词预测。

### [Predictive World Models from Real-World Partial Observations · 2301.04783v1](https://arxiv.org/html/2301.04783v1)

图 5–6、表 III：合并前后观测，再用辅助模型为从未看到的区域产生伪完整状态，让分层 VAE 从过去观测学习补全。在 KITTI-360 以之后看到的区域核 IoU，多次采样的最佳值变好，平均并不随之同步改善。辅助网络与多样本生成均付费，真实在线决策不能预知哪个样本最接近未来。

### [Learning to Memorize Entailment and Discourse Relations for Persona-Consistent Dialogues · 2301.04871v1](https://arxiv.org/html/2301.04871v1)

图 2–3 用推理数据的前提到假设生成学习外部蕴含关系，另在对话中学习话语关系。表 6–7 在 PersonaChat、DSTC7-AVSD 分别移除模块或正交约束；去掉蕴含记忆影响一致性，去掉对话模块使部分生成指标下降。需额外监督和两个分支，词面分数不能验证人格事实。

### [SlideVQA: A Dataset for Document Visual Question Answering on Multiple Images · 2301.04883v1](https://arxiv.org/html/2301.04883v1)

图 5、表 3–4：在 SlideVQA 开发集，证据与答案均表示为序列，但分别生成的 MultiGen 优于串接生成及分类路径。去掉算式预测影响回答和联合指标。额外标注、页面编码和多次解码有成本，不能把答对直接当成找对全部页面。

### [CLIP2Scene: Towards Label-efficient 3D Scene Understanding by CLIP · 2301.04926v1](https://arxiv.org/html/2301.04926v1)

§3.2.3 表 1：冻结 CLIP 分支，在不同线性映射上约束语义与时空一致性。nuScenes 无标注分割验证集，3 帧 mIoU 20.8、1 帧 18.7、5 帧 20.6；换类别提示集也会下降。说明多帧对应可用但不是越多越好，还要付投影与配准开销。

### [Everyone's Voice Matters: Quantifying Annotation Disagreement Using Demographic Information · 2301.05036v1](https://arxiv.org/html/2301.05036v1)

§4.3–4.4、表 2–3 在五个主观数据集比较二元与连续分歧标签，部分二元模型只输出零。个人级背景输入比汇总输入更有帮助，但会增加资料收集和隐私负担；人为替换背景得到的是模型敏感性，不是社会因果或真实投票。

### [Tracr: Compiled Transformers as a Laboratory for Interpretability · 2301.05062v1](https://arxiv.org/html/2301.05062v1)

§3–5 图 3、7–8：限制选择器输入，推断程序各节点有限取值并分配残差坐标，再编译为注意力与前馈组件。统计 x 占比的例子可把残差从 14 维压到 6 维，再缩会损性能；已知原坐标才能直接看投影混叠。编译、有限域枚举和学习压缩都要付费，不证明自然语言模型执行同一程序。

### [Toward Building General Foundation Models for Language, Vision, and Vision-Language Understanding Tasks · 2301.05065v1](https://arxiv.org/html/2301.05065v1)

§3.1 在融合到语言的路径停止 ITM、IMLM 与框预测梯度，文本 MLM 和图文 ITC 仍可更新语言编码器。视觉编码器接收跨模态梯度，并为自身的遮蔽分支提供不反传的完整图目标。表 6 同配置 160k 步，对照移除梯度隔离或图像掩码任务，组合在三类任务平均值较优；不是主表全程预算，也不保证各任务都改善。原章讨论联合或冻结，新增按损失划分更新权限与额外目标前向费用。

### [Improving Inference Performance of Machine Learning with the Divide-and-Conquer Principle · 2301.05099v1](https://arxiv.org/html/2301.05099v1)

§4 图 6–8 用 16 核 AMD 虚机、绑核、ONNX Runtime 与 BERT，比对填充批处理和分开执行。随机长度实验重复千次仍有波动；固定 1 条 256 token 加若干 16 token 短句时，长句用 13 到 16 线程耗时接近，空出的线程可处理短句；短句再多，长句资源不足，吞吐回落。分池和调度有成本，精度 Not Disclosed，不外推 GPU 连续批处理。

### [A Cognitive Evaluation of Instruction Generation Agents tl;dr They Need Better Theory-of-Mind Capabilities · 2301.05149v1](https://arxiv.org/html/2301.05149v1)

图 4 分别理想化候选搜索与听者建模，后者的潜在增益更大。表 1 用指令跟随器给不同说法排序，10 个 EnvDrop-CLIP 听者的组合比单个更好，但与人类仍有差距。额外训练与逐候选模拟须计费，代理排序非真实执行保证。

### [Causal Triplet: An Open Challenge for Intervention-centric Causal Representation Learning · 2301.05169v1](https://arxiv.org/html/2301.05169v1)

图 4、6、表 2 把可操作对象和动作的组合留出。单对象模拟图像中，ResNet-18 图对分类器同分布准确率约 96%，未见组合约 36%；限制动作表示泄露对象类别能缩小落差。需要成对图像与动作监督，牺牲对象信息也不能当成所有任务的目标。

### [Scene-centric vs. Object-centric Image-Text Cross-modal Retrieval: A Reproducibility Study · 2301.05174v1](https://arxiv.org/html/2301.05174v1)

表 1–2 与 RQ1：CLIP 与 X-VLM 在 COCO 的相对结论能保留，但 Flickr30k 文搜图在作者重评中顺序逆转。换到以单个对象为主的数据集，绝对分数也降低。需要按数据、检索方向与召回截点分别重跑；差异不能只归因于对象数量。

### [Why is the State of Neural Network Pruning so Confusing? On the Fairness, Comparison Setup, and Trainability in Network Pruning · 2301.05219v1](https://arxiv.org/html/2301.05219v1)

表 4–5、图 2 用 ImageNet100 的 ResNet34 比较 L1 剪枝与从头训练。95% 剪枝的 P60F60 中，小学习率首段尚未饱和；延长该段后，初始 0.001 的 top-1 达 77.33%，接近 0.01 的 77.81%。修正的是对固定日程的归因，不证明额外轮次免费或所有权重都值得继承；后版标注只改参考文献。

### [Guiding Text-to-Image Diffusion Model Towards Grounded Generation · 2301.05221v1](https://arxiv.org/html/2301.05221v1)

图 2–3、§4.1–4.2：用已见类构造图像、文本和掩码训练三元组，在去噪过程中对齐词与视觉特征。未见类也可输出掩码，但第一套评价以检测器输出为参照，漏检会带来假阴性。表 2 另训分割器验证迁移，混合单物体与双物体合成数据较优；合成和再训练开销不能省略。

### [Domain Expansion of Image Generators · 2301.05225v1](https://arxiv.org/html/2301.05225v1)

图 3、7、表 1：不是整块潜空间重新适配，而是为新域指定方向和子空间。一个扩展 105 域的生成器，在抽取的 10 和 5 个域上分别对比专用适配方案；同时增加更多域会推迟 sketch 效果形成。仍需联合优化和保真测试，局部 CLIP 误差不证明旧空间处处不变。

### [See, Think, Confirm: Interactive Prompting Between Vision and Language Models for Knowledge-based Visual Reasoning · 2301.05226v1](https://arxiv.org/html/2301.05226v1)

图 2、5–6：提取视觉候选，按问题挑选并补描述，再让语言模型提出答案和理由，用图文相似度核理由。A-OKVQA 验证集去掉核验会退步，移除关注与描述组件影响更大；漏掉关键物体或描述正确而答案错仍会失败。检测、描述、反复调用和匹配都要计费。

### [Masked Feature Prediction for Self-Supervised Visual Pre-Training · 2112.09133v2](https://arxiv.org/html/2112.09133v2)

[原稿](https://arxiv.org/abs/2112.09133v1)与本次 v2 表 5 的变化由附录 E 表 19 并列给出。AVA v2.2、60 类 mAP，MViT-L ↑312、40×3，K400 预训练的中心裁剪/全分辨率从 36.3/37.5 变为 37.3/38.5；K600 从 37.8/38.8 变为 38.8/39.8。作者明确模型未变，变化来自官方评价代码，不能算作预训练收益；跨方法比较要按同一评估器复评，不推断其他工作也有同样偏移。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外：筛选表所列 SensePOLAR、GPU 负载均衡、难度加权、SemPPL 与 grokking 进度度量按各自早稿窗口核原事件，不在本窗重复审阅。

## 6. 复核

复核者：主协调者（非作者）

结论：通过

核对机构日切、CS 三栏与全部 20 项准入、证据边界和处置；复查 N13 匹配与距离口径、N23 海报边界、N46 撤回、R238 评估器变动，抽核 N3、38、160、178 及 R265、289、320。核 Ch23 梯度路径与 Ch28 掩码位置段落写后衔接，收窄后者的必要条件表述。未逐项复读宽表、未复现实验。 V3 单份校验通过。
