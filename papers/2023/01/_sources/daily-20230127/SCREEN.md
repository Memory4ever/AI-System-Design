# 2023-01-26｜arXiv 选材

[官方 CS 公告快照](https://web.archive.org/web/20230126091948id_/https://arxiv.org/list/cs/new)，按公告标题日期，不以抓取时间、提交日归档。执行时间见[日报](../../27/README.md)。

在 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 主类和交叉分类中，按 ID 合并，以题名、所附摘要和 comments 查 language model、GPT、BERT、prompt、in-context、Transformer、attention、MoE、pretrain/fine-tune、optimizer、gradient descent、GPU、distributed training、parallel、accelerator、compiler、quantization、CLIP、vision-language、multimodal、text-to-image/video、diffusion、world model、withdraw、erratum、major revision 等表达，再浏览相关标题补新名。替稿按说明与当前原页查实质变化。宽表只查漏，下列为与判断有关的定点记录，非逐条关闭清单。

Thu, 26 Jan 23：新 181、交叉 22、替稿 118，读至 321/321。Google [Learning with queried hints](https://blog.research.google/2023/01/learning-with-queried-hints.html) 讲 ITCS 的双选提示、专家与多臂问题，以导航作例，既非语言提示机制，也未引出大模型系统的调度约束。

排除：10295 音视频分割、10297 叙事分界估计、10319 数据采集案例、10410 NER 跨域前缀、10439 越语单语模型仍是专用应用或迁移收益，未隔离改变基础模型选择的增量。10606 将多种韵律串联，未从组合收益识别普遍语音接口条件；10622 实向量稀疏索引、10638 小型 MLP 连续流求解无直接大模型负载。10343 气候模型按路线图暂缓。10283、10368、10517 标 EMNLP 2022。10418、10540、10677 见 [ICLR 目录](https://iclr.cc/static/virtual/data/iclr-2023-orals-posters.json) 12153、11851、11165，按[公开规则](https://iclr.cc/Conferences/2023/CallForPapers)与[通知日](https://iclr.cc/Conferences/2023/Dates)视为早稿线索，非首日证明。

纠错与替换：10750 [v1 状态](https://arxiv.org/abs/2301.10750v1) 明指较新版本，[撤回 v2](https://arxiv.org/abs/2301.10750v2) 标为未完成，排除且不评分；[v3](https://arxiv.org/abs/2301.10750v3) 另有提交，不替初稿补结论。10743 详见日报。10499 非负矩阵分解扩展、[1304.2357](https://arxiv.org/abs/1304.2357) 排版改正、2106.02684 约束 MDP 算法与证明、[2112.14877 v3 §9](https://arxiv.org/html/2112.14877v3) 有界域均匀抽样的函数逼近率均未改变序列模型训练判断。2209.10063 [v3 附录 A.2](https://arxiv.org/html/2209.10063v3) 补 FiD 训练参数和检索器网址，未见更改生成与检索的比较结论。2206.14674 图、2212.06283 引文、2301.03441 单位更新非实质修订；2210.01240、2212.03551 未发现实质变更说明。

## 题名与事件页

- [2301.10295](https://arxiv.org/abs/2301.10295) Object Segmentation with Audio Context
- [2301.10297](https://arxiv.org/abs/2301.10297) Large language models can segment narrative events similarly to humans
- [2301.10319](https://arxiv.org/abs/2301.10319) Designing Data: Proactive Data Collection and Iteration for Machine Learning
- [2301.10410](https://arxiv.org/abs/2301.10410) One Model for All Domains: Collaborative Domain-Prefix Tuning for Cross-Domain NER
- [2301.10439](https://arxiv.org/abs/2301.10439) ViDeBERTa: A powerful pre-trained language model for Vietnamese
- [2301.10606](https://arxiv.org/abs/2301.10606) A Holistic Cascade System, benchmark, and Human Evaluation Protocol for Expressive Speech-to-Speech Translation
- [2301.10622](https://arxiv.org/abs/2301.10622) An Approximate Algorithm for Maximum Inner Product Search over Streaming Sparse Vectors
- [2301.10638](https://arxiv.org/abs/2301.10638) MLPGradientFlow: going with the flow of multilayer perceptrons (and finding minima fast and accurately)
- [2301.10343](https://arxiv.org/abs/2301.10343) ClimaX: A foundation model for weather and climate
- [2301.10283](https://arxiv.org/abs/2301.10283) Audience-Centric Natural Language Generation via Style Infusion
- [2301.10368](https://arxiv.org/abs/2301.10368) Language Model Detoxification in Dialogue with Contextualized Stance Control
- [2301.10517](https://arxiv.org/abs/2301.10517) Multi-Tenant Optimization For Few-Shot Task-Oriented FAQ Retrieval
- [2301.10418](https://arxiv.org/abs/2301.10418) DEJA VU: Continual Model Generalization For Unseen Domains
- [2301.10540](https://arxiv.org/abs/2301.10540) Modelling Long Range Dependencies in N-D: From Task-Specific to a General Purpose CNN
- [2301.10677](https://arxiv.org/abs/2301.10677) Imitating Human Behaviour with Diffusion Models
- [2301.10750](https://arxiv.org/abs/2301.10750) Out of Distribution Performance of State of Art Vision Model
- [2301.10743](https://arxiv.org/abs/2301.10743) Tighter Bounds on the Expressivity of Transformer Encoders
- [2301.10499](https://arxiv.org/abs/2301.10499) A Provable Splitting Approach for Symmetric Nonnegative Matrix Factorization
- [2106.02684](https://arxiv.org/abs/2106.02684) Learning Policies with Zero or Bounded Constraint Violation for Constrained MDPs
- [2112.14877](https://arxiv.org/abs/2112.14877) A Unified and Constructive Framework for the Universality of Neural Networks
- [2209.10063](https://arxiv.org/abs/2209.10063) Generate rather than Retrieve: Large Language Models are Strong Context Generators
- [2206.14674](https://arxiv.org/abs/2206.14674) Signature Methods in Machine Learning
- [2212.06283](https://arxiv.org/abs/2212.06283) Variance-Reduced Conservative Policy Iteration
- [2301.03441](https://arxiv.org/abs/2301.03441) L-SeqSleepNet: Whole-cycle Long Sequence Modelling for Automatic Sleep Staging
- [2210.01240](https://arxiv.org/abs/2210.01240) Language Models Are Greedy Reasoners: A Systematic Formal Analysis of Chain-of-Thought
- [2212.03551](https://arxiv.org/abs/2212.03551) Talking About Large Language Models
