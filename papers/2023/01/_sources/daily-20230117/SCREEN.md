# 2023-01-16｜arXiv 选材

[官方 CS 公告快照](https://web.archive.org/web/20230116103220id_/https://arxiv.org/list/cs/new)，按公告标题日期，不以抓取时间、提交日归档。执行时间见[日报](../../17/README.md)。

在 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 主类和交叉分类中，按 ID 合并，以题名、所附摘要和 comments 查 language model、GPT、BERT、prompt、in-context、Transformer、attention、MoE、pretrain/fine-tune、optimizer、gradient descent、GPU、distributed training、parallel、accelerator、compiler、quantization、CLIP、vision-language、multimodal、text-to-image/video、diffusion、world model、withdraw、erratum、major revision 等表达，再浏览相关标题补新名。替稿按说明与当前原页查实质变化。宽表只查漏，下列为与判断有关的定点记录，非逐条关闭清单。

新稿 142、交叉 25、替换 124，三段均为 Mon, 16 Jan 23，1–291。五项保留：05318、05345、05380、05402、05487，完整题摘及 v1 正文判断见日报。05318 的[作者机构记录](https://www.amazon.science/publications/language-informed-transfer-learning-for-embodied-household-activities)为 AAAI 2023 Workshop。05487 后来题名加 FUN with Fisher；[匿名 ACL 稿](https://openreview.net/pdf?id=3dtGcUeSOA)未见更早公开信号，不倒用 2024 年 v2。05489 从拟入选改列早稿，依据见日报。

题摘排除：05272 讨论资源壁垒对语言学流派的影响；05327 用九个模型模拟法官立场，没有新协作机制；05334 处理 MARL 图上单调 Q 混合，不是语言 Agent；05372 显式实例关系和提示匹配专为点云定位，未给出基础模型的融合取舍；05421 金字塔帧预测的混叠修复未进入动作条件转移；05494 与 05499 分别是查证分类适配器融合、检测器域增强，不改变基础模型训练或融合判断；05508 反例是长对话查询扩展不可照搬，和 [2204.10558](https://arxiv.org/abs/2204.10558) 同组任务有显著文字重叠，结论只涉及现成回复排序，未连接 RAG 证据注入或模型记忆；05522 以 REST 包装 Optuna 服务，未给出新并行或故障契约；05578 人机共创原则未验证安全控制；05603 数据集蒸馏分类综述未修正训练设计。题名排除如 05296 疾病分类、05427 火灾建模、05453 抑郁症识别、05475 科学应用、05571 医学抽取、05586 YOLO 检测版本、05663 航空报告分析。

替稿：2202.05262 v4→5、2208.09632 v4→5、2301.05217 v1→2、2205.06253 v1→2、2202.07371 v1→2 的题摘核心不变，公告及现页未标编辑、收敛、训练阶段、评价偏差或提示策略的实质修订。2203.04640 v2 较 v1 增加图像实验，但跨图文分类、恒定参数和推理对照已在 [NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/4522de4178bddb36b49aa26efad537cf-Abstract.html) 披露。2205.14258 v4 注明小勘字；2301.01181 议案筛选和游说生成有文本重叠提示，无安全机制更新；2301.04584 是递归任务 CNN 权重的少样本学习，2210.10341 为医学领域预训练，无公告显示相关新修正。

## 题名与事件页

- [2301.05318](https://arxiv.org/abs/2301.05318) Language-Informed Transfer Learning for Embodied Household Activities
- [2301.05345](https://arxiv.org/abs/2301.05345) GOHSP: A Unified Framework of Graph and Optimization-based Heterogeneous Structured Pruning for Vision Transformer
- [2301.05380](https://arxiv.org/abs/2301.05380) Prompting Neural Machine Translation with Translation Memories
- [2301.05402](https://arxiv.org/abs/2301.05402) In BLOOM: Creativity and Affinity in Artificial Lyrics and Art
- [2301.05487](https://arxiv.org/abs/2301.05487) Improving Generalization of Adapter-Based Cross-lingual Transfer with Scheduled Unfreezing
- [2301.05489](https://arxiv.org/abs/2301.05489) Neural Image Compression with a Diffusion-Based Decoder
- [2301.05272](https://arxiv.org/abs/2301.05272) Inaccessible Neural Language Models Could Reinvigorate Linguistic Nativism
- [2301.05327](https://arxiv.org/abs/2301.05327) Blind Judgement: Agent-Based Supreme Court Modelling With GPT
- [2301.05334](https://arxiv.org/abs/2301.05334) TransfQMix: Transformers for Leveraging the Graph Structure of Multi-Agent Reinforcement Learning Problems
- [2301.05372](https://arxiv.org/abs/2301.05372) Text to Point Cloud Localization with Relation-Enhanced Transformer
- [2301.05421](https://arxiv.org/abs/2301.05421) Analyzing and Improving the Pyramidal Predictive Network for Future Video Frame Prediction
- [2301.05494](https://arxiv.org/abs/2301.05494) Multilingual Detection of Check-Worthy Claims using World Languages and Adapter Fusion
- [2301.05499](https://arxiv.org/abs/2301.05499) CLIP the Gap: A Single Domain Generalization Approach for Object Detection
- [2301.05508](https://arxiv.org/abs/2301.05508) Do the Findings of Document and Passage Retrieval Generalize to the Retrieval of Responses for Dialogues?
- [2301.05522](https://arxiv.org/abs/2301.05522) Hyperparameter Optimization as a Service on INFN Cloud
- [2301.05578](https://arxiv.org/abs/2301.05578) Toward General Design Principles for Generative AI Applications
- [2301.05603](https://arxiv.org/abs/2301.05603) A Comprehensive Survey to Dataset Distillation
- [2301.05296](https://arxiv.org/abs/2301.05296) An efficient hybrid classification approach for COVID-19 based on Harris Hawks Optimization and Salp Swarm Optimization
- [2301.05427](https://arxiv.org/abs/2301.05427) Building a Fuel Moisture Model for the Coupled Fire-Atmosphere Model WRF-SFIRE from Data: From Kalman Filters to Recurrent Neural Networks
- [2301.05453](https://arxiv.org/abs/2301.05453) It's Just a Matter of Time: Detecting Depression with Time-Enriched Multimodal Transformers
- [2301.05475](https://arxiv.org/abs/2301.05475) Designing losses for data-free training of normalizing flows on Boltzmann distributions
- [2301.05571](https://arxiv.org/abs/2301.05571) The 2022 n2c2/UW Shared Task on Extracting Social Determinants of Health
- [2301.05586](https://arxiv.org/abs/2301.05586) YOLOv6 v3.0: A Full-Scale Reloading
- [2301.05663](https://arxiv.org/abs/2301.05663) Natural Language Processing of Aviation Occurrence Reports for Safety Management
- [2202.05262](https://arxiv.org/abs/2202.05262) Locating and Editing Factual Associations in GPT
- [2208.09632](https://arxiv.org/abs/2208.09632) Adam Can Converge Without Any Modification On Update Rules
- [2301.05217](https://arxiv.org/abs/2301.05217) Progress measures for grokking via mechanistic interpretability
- [2205.06253](https://arxiv.org/abs/2205.06253) What's in a Caption? Dataset-Specific Linguistic Diversity and Its Effect on Visual Description Models and Metrics
- [2202.07371](https://arxiv.org/abs/2202.07371) Personalized Prompt Learning for Explainable Recommendation
- [2203.04640](https://arxiv.org/abs/2203.04640) Memory Efficient Continual Learning with Transformers
- [2205.14258](https://arxiv.org/abs/2205.14258) On the Symmetries of Deep Learning Models and their Internal Representations
- [2301.01181](https://arxiv.org/abs/2301.01181) Large Language Models as Corporate Lobbyists
- [2301.04584](https://arxiv.org/abs/2301.04584) Continual Few-Shot Learning Using HyperTransformers
- [2210.10341](https://arxiv.org/abs/2210.10341) BioGPT: Generative Pre-trained Transformer for Biomedical Text Generation and Mining
