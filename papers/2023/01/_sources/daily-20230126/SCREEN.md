# 2023-01-25｜arXiv 选材

[官方 CS 公告快照](https://web.archive.org/web/20230125090243id_/https://arxiv.org/list/cs/new)，按公告标题日期，不以抓取时间、提交日归档。执行时间见[日报](../../26/README.md)。

在 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 主类和交叉分类中，按 ID 合并，以题名、所附摘要和 comments 查 language model、GPT、BERT、prompt、in-context、Transformer、attention、MoE、pretrain/fine-tune、optimizer、gradient descent、GPU、distributed training、parallel、accelerator、compiler、quantization、CLIP、vision-language、multimodal、text-to-image/video、diffusion、world model、withdraw、erratum、major revision 等表达，再浏览相关标题补新名。替稿按说明与当前原页查实质变化。宽表只查漏，下列为与判断有关的定点记录，非逐条关闭清单。

Wed, 25 Jan 23：新 220、交叉 43、替稿 132，至 395/395。机构补核 [Responsible AI](https://blog.research.google/2023/01/google-research-2022-beyond-responsible.html) 是 2022 年项目回顾；[临床缩写](https://blog.research.google/2023/01/deciphering-clinical-abbreviations-with.html) 将既有反向替换扩到公开网页，解决定向标注，不以临床应用说明通用隐私训练保证。

候选见日报。09640 关系模板、09809 语义槽位预训练仍限特定抽取或标注体系；09715 汇集问答工具，10016 改编角色提示，10095 法律标准分类未测试代理实际行为。09734 玩具拓扑分类和后版第 2 页公式排印修正不改变主线。09813 图卷积缓存、10114 联邦半监督图片分类不推基础模型；10047 伴随动作生成和 10172 提示句对未隔离通用训练取舍。09992、10165 已标 EMNLP 2022。

早稿：09770 对应 [TMLR 公告](https://groups.google.com/g/tmlr-announce-weekly/c/mqYo9Q-o1-A)已在年初列表出现，不能以本日计首发。09785、09816、09858 按 [ICLR 2023 目录](https://iclr.cc/static/virtual/data/iclr-2023-orals-posters.json)对到 11663、11019、11640；按 [CFP 第 6 条](https://iclr.cc/Conferences/2023/CallForPapers)与[决定日期](https://iclr.cc/Conferences/2023/Dates)有更早公开线索，不能确定首次日期。09749、10133 另见 §5。09696 与 2203.01110 逐处核重复，保留新估计目标。

替稿：2207.08143 [v3 表 1、8](https://arxiv.org/html/2207.08143v3)补 Codex 五例 CoT、最多 100 次采样的 MedMCQA 测试读数，验证与测试非同一人口，未改变采样设计判断。2208.08988 极线图改正和 2210.10246 文字澄清不改变模型训练机制。2211.15375 作者撤回，不采用。2208.11300 补充材料、2210.14977 审稿修订、2301.08134 测试生成比较未涉及大模型机制纠错。2201.06268、2203.13273、2301.08110 无明确实质修订说明。

## 题名与事件页

- [2301.09640](https://arxiv.org/abs/2301.09640) Weakly-Supervised Questions for Zero-Shot Relation Extraction
- [2301.09809](https://arxiv.org/abs/2301.09809) Low-Resource Compositional Semantic Parsing with Concept Pretraining
- [2301.09715](https://arxiv.org/abs/2301.09715) PRIMEQA: The Prime Repository for State-of-the-Art MultilingualQuestion Answering Research and Development
- [2301.10016](https://arxiv.org/abs/2301.10016) A Case Study in Engineering a Conversational Programming Assistant's Persona
- [2301.10095](https://arxiv.org/abs/2301.10095) Large Language Models as Fiduciaries: A Case Study Toward Robustly Communicating With Artificial Intelligence Through Legal Standards
- [2301.09734](https://arxiv.org/abs/2301.09734) Topological Structure is Predictive of Deep Neural Network Success in Learning
- [2301.09813](https://arxiv.org/abs/2301.09813) Slice-and-Forge: Making Better Use of Caches for Graph Convolutional Network Accelerators
- [2301.10114](https://arxiv.org/abs/2301.10114) When does the student surpass the teacher? Federated Semi-supervised Learning with Teacher-Student EMA
- [2301.10047](https://arxiv.org/abs/2301.10047) DiffMotion: Speech-Driven Gesture Synthesis Using Denoising Diffusion Model
- [2301.10172](https://arxiv.org/abs/2301.10172) MTTN: Multi-Pair Text to Text Narratives for Prompt Generation
- [2301.09992](https://arxiv.org/abs/2301.09992) Multitask Instruction-based Prompting for Fallacy Recognition
- [2301.10165](https://arxiv.org/abs/2301.10165) Lexi: Self-Supervised Learning of the UI Language
- [2301.09770](https://arxiv.org/abs/2301.09770) Language-guided Task Adaptation for Imitation Learning
- [2301.09785](https://arxiv.org/abs/2301.09785) Transformer-Patcher: One Mistake worth One Neuron
- [2301.09816](https://arxiv.org/abs/2301.09816) SMART: Self-supervised Multi-task pretrAining with contRol Transformers
- [2301.09858](https://arxiv.org/abs/2301.09858) PowerQuant: Automorphism Search for Non-Uniform Quantization
- [2301.09749](https://arxiv.org/abs/2301.09749) Learning Rewards and Skills to Follow Commands with A Data Efficient Visual-Audio Representation
- [2301.10133](https://arxiv.org/abs/2301.10133) Read the Signs: Towards Invariance to Gradient Descent's Hyperparameter Initialization
- [2301.09696](https://arxiv.org/abs/2301.09696) Optimizing the Noise in Self-Supervised Learning: from Importance Sampling to Noise-Contrastive Estimation
- [2207.08143](https://arxiv.org/abs/2207.08143) Can large language models reason about medical questions?
- [2208.08988](https://arxiv.org/abs/2208.08988) The 8-Point Algorithm as an Inductive Bias for Relative Pose Prediction by ViTs
- [2210.10246](https://arxiv.org/abs/2210.10246) Tempo: Accelerating Transformer-Based Model Training through Memory Footprint Reduction
- [2211.15375](https://arxiv.org/abs/2211.15375) Visual Simulation Software Demonstration for Quantum Multi-Drone Reinforcement Learning
- [2208.11300](https://arxiv.org/abs/2208.11300) E-NeRF: Neural Radiance Fields from a Moving Event Camera
- [2210.14977](https://arxiv.org/abs/2210.14977) Knowledge Transfer For On-Device Speech Emotion Recognition with Neural Structured Learning
- [2301.08134](https://arxiv.org/abs/2301.08134) A Benchmark Generator for Combinatorial Testing
- [2201.06268](https://arxiv.org/abs/2201.06268) Continual Transformers: Redundancy-Free Attention for Online Inference
- [2203.13273](https://arxiv.org/abs/2203.13273) A DNN Optimizer that Improves over AdaBelief by Suppression of the Adaptive Stepsize Range
- [2301.08110](https://arxiv.org/abs/2301.08110) AtMan: Understanding Transformer Predictions Through Memory Efficient Attention Manipulation
