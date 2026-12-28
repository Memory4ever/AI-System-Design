# 2023-01-18｜arXiv 选材

[官方 CS 公告快照](https://web.archive.org/web/20230118103359id_/https://arxiv.org/list/cs/new)，按公告标题日期，不以抓取时间、提交日归档。执行时间见[日报](../../19/README.md)。

在 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 主类和交叉分类中，按 ID 合并，以题名、所附摘要和 comments 查 language model、GPT、BERT、prompt、in-context、Transformer、attention、MoE、pretrain/fine-tune、optimizer、gradient descent、GPU、distributed training、parallel、accelerator、compiler、quantization、CLIP、vision-language、multimodal、text-to-image/video、diffusion、world model、withdraw、erratum、major revision 等表达，再浏览相关标题补新名。替稿按说明与当前原页查实质变化。宽表只查漏，下列为与判断有关的定点记录，非逐条关闭清单。

Wed, 18 Jan 23 三栏共 908（新 453、交 79、替 376），读至末项。本批 arXiv 入选的 19 项均读完整题摘，再核当前状态和 v1 正文；05843 格式与人格交互、06294 真实与模拟转移、07006 固定质量下的负载反转、06468 单卡长谱可行性均限定在正文实验。06527 初看是数据翻新，表 I–II 同一训练行换测试译本导致分数变化，改收。07067 后版加强稳定性结论，不追认。

另补 [IEEE 10017364](https://web.archive.org/web/20250322032001id_/https://ieeexplore.ieee.org/abstract/document/10017364/)。该文不在上面 908 条之内。原刊在线日为 01-18，作者稿 2301.07236v1 后于原刊公告。按相同 DOI、题摘核为一个家族，三种视觉监督和特征预算的对照见[当日报告](../../19/README.md) §4。

日期及撤回：06626 原页注明已撤回，不采用，所指另稿不在本窗。2210.03205 代码错误，本窗 v4 标 withdrawn，现页后续 v5 不回填。06758 中间值干预已见 [2022 MathNLP](https://aclanthology.org/2022.mathnlp-1.1/)，06672 无符号 8 位查表减少冲突见 [SC22 海报稿](https://sc22.supercomputing.org/proceedings/tech_poster/poster_files/rpost155s3-file3.pdf)，未见本次改变原判断的说明。

题摘排除：05832、06627 分别梳理预测编码、语言与认知区别，没有补入新控制实验或纠正既有评测；05880 视频评论集增量是素材与基线；06133 花卉小样本 CNN 逐层挑块未指明基础模型迁移边界；06193 RedBit 给 CNN 准确率位宽网格，未联系 Transformer 校准或执行；06309、06844 分别为视频检索的随机原型和图文双队列，未建立基础模型训练或 RAG 设计新约束；06421 是行为支持对话焦点组调研；06859 §2–3 复述已知摘要长度混杂，提出评分项和量表但未检验能否修正奖励偏差。题名排除如 05852 材料、05931 药物、06568 蛋白质、06892 医学、06777 服装推荐。

替换信号：2112.11407 回归解释重构符号更正，2209.15001 视觉骨干换 Large 检查点，2205.14812 模仿学习附录小误，2210.08006 云故障分析图号，2205.00605 市场预测密度，2209.09024 自监督数据推断实验说明更新，均未指向本次采用命题变化。2208.01066、2201.11113、2301.01820、2301.02240、2301.02828 的公告及当前页未见 ICL、量化、合成检索数据、跳过注意力或近邻 LM 机制的实质更正说明。

## 题名与事件页

- [2301.05843](https://arxiv.org/abs/2301.05843) Leveraging Large Language Models to Power Chatbots for Collecting User Self-Reported Data
- [2301.06294](https://arxiv.org/abs/2301.06294) Neuro-Symbolic World Models for Adapting to Open World Novelty
- [2301.07006](https://arxiv.org/abs/2301.07006) Which Model Shall I Choose? Cost/Quality Trade-offs for Text Classification Tasks
- [2301.06468](https://arxiv.org/abs/2301.06468) Msanii: High Fidelity Music Synthesis on a Shoestring Budget
- [2301.06527](https://arxiv.org/abs/2301.06527) XNLI 2.0: Improving XNLI dataset and performance on Cross Lingual Understanding (XLU)
- [2301.07067](https://arxiv.org/abs/2301.07067) Transformers as Algorithms: Generalization and Implicit Model Selection in In-context Learning
- [2301.06626](https://arxiv.org/abs/2301.06626) Masked Vector Quantization
- [2210.03205](https://arxiv.org/abs/2210.03205) Synthetic Dataset Generation for Privacy-Preserving Machine Learning
- [2301.06758](https://arxiv.org/abs/2301.06758) Tracing and Manipulating Intermediate Values in Neural Math Problem Solvers
- [2301.06672](https://arxiv.org/abs/2301.06672) Custom 8-bit floating point value format for reducing shared memory bank conflict in approximate nearest neighbor search
- [2301.05832](https://arxiv.org/abs/2301.05832) World Models and Predictive Coding for Cognitive and Developmental Robotics: Frontiers and Challenges
- [2301.06627](https://arxiv.org/abs/2301.06627) Dissociating language and thought in large language models: a cognitive perspective
- [2301.05880](https://arxiv.org/abs/2301.05880) TikTalk: A Multi-Modal Dialogue Dataset for Real-World Chitchat
- [2301.06133](https://arxiv.org/abs/2301.06133) Improving Reliability of Fine-tuning with Block-wise Optimisation
- [2301.06193](https://arxiv.org/abs/2301.06193) RedBit: An End-to-End Flexible Framework for Evaluating the Accuracy of Quantized CNNs
- [2301.06309](https://arxiv.org/abs/2301.06309) UATVR: Uncertainty-Adaptive Text-Video Retrieval
- [2301.06844](https://arxiv.org/abs/2301.06844) USER: Unified Semantic Enhancement with Momentum Contrast for Image-Text Retrieval
- [2301.06421](https://arxiv.org/abs/2301.06421) AI Alignment Dialogues: An Interactive Approach to AI Alignment in Support Agents
- [2301.06859](https://arxiv.org/abs/2301.06859) Methodological reflections for AI alignment research using human feedback
- [2301.05852](https://arxiv.org/abs/2301.05852) CrysGNN : Distilling pre-trained knowledge to enhance property prediction for crystalline materials
- [2301.05931](https://arxiv.org/abs/2301.05931) Drug Synergistic Combinations Predictions via Large-Scale Pre-Training and Graph Structure Learning
- [2301.06568](https://arxiv.org/abs/2301.06568) Ankh: Optimized Protein Language Model Unlocks General-Purpose Modelling
- [2301.06892](https://arxiv.org/abs/2301.06892) Cooperation Learning Enhanced Colonic Polyp Segmentation Based on Transformer-CNN Fusion
- [2301.06777](https://arxiv.org/abs/2301.06777) Reusable Self-Attention Recommender Systems in Fashion Industry Applications
- [2112.11407](https://arxiv.org/abs/2112.11407) Toward Explainable AI for Regression Models
- [2209.15001](https://arxiv.org/abs/2209.15001) Dilated Neighborhood Attention Transformer
- [2205.14812](https://arxiv.org/abs/2205.14812) TaSIL: Taylor Series Imitation Learning
- [2210.08006](https://arxiv.org/abs/2210.08006) Failure Analysis of Big Cloud Service Providers Prior to and During Covid-19 Period
- [2205.00605](https://arxiv.org/abs/2205.00605) Forecasting Market Changes using Variational Inference
- [2209.09024](https://arxiv.org/abs/2209.09024) Dataset Inference for Self-Supervised Models
- [2208.01066](https://arxiv.org/abs/2208.01066) What Can Transformers Learn In-Context? A Case Study of Simple Function Classes
- [2201.11113](https://arxiv.org/abs/2201.11113) Post-training Quantization for Neural Networks with Provable Guarantees
- [2301.01820](https://arxiv.org/abs/2301.01820) InPars-v2: Large Language Models as Efficient Dataset Generators for Information Retrieval
- [2301.02240](https://arxiv.org/abs/2301.02240) Skip-Attention: Improving Vision Transformers by Paying Less Attention
- [2301.02828](https://arxiv.org/abs/2301.02828) Why do Nearest Neighbor Language Models Work?
