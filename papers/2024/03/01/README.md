# Daily Research — 2024-03-01

**规范：** V3
**窗口：** 2024-02-29 ～ 2024-02-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:57:00+08:00

## 1. 结论

几个结果都在区分一个常用代理与真正要优化的对象。PathPiece 在固定词表下最小化切分长度，但下游质量不随 token 数单调上升；RNN 分离结果约束有限位状态下的精确回读，增加 CoT 步数不等增加原文读取；Prediction-Powered Ranking 用小规模配对人工标签修正大规模模型评价，仍需单独验证抽样和名次区间。训练中 DropBP 保持单步前向而近似反向；推理中 FlattenQuant 展宽部分通道换可执行的低比特 GEMM。两者都要算新增成本和实测质量。

可读 arXiv 原榜覆盖 667 个唯一入口身份（含 Cross 和 Replacement，非候选数）。本文完成作者证据审阅 29 个家族：24 个新稿和 5 个重要修订，17 个深入、12 个标准。书稿整合 2 项、已有覆盖 7 项，其余留报告。两处 Books 实写及整日报独立验收见 §6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [当窗 Research 回放](https://web.archive.org/web/20240229042639id_/https://openai.com/research)和[官方 RSS](https://openai.com/news/rss.xml)，实际 1437 个 item，尾项 2015-12-11；按 GMT 换算本窗和前后出版日期。 | 已检查 | 回放可读为精选研究目录，RSS 未发现当窗技术事件，不外推其他类型发布。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、官方域限日补检和本窗 CDX，仅两条同 digest 的 RSC 路由回放；[Claude 3 公告](https://www.anthropic.com/news/claude-3-family)明记 03-04。 | 受阻 | 回放仅得 124 bytes 响应，不能恢复当日研究目录。 |
| SRC-GOOGLE-AI | [DeepMind p5](https://deepmind.google/research/publications/page/5/) 和 [p6](https://deepmind.google/research/publications/page/6/)的当日及前后卡片、[Google Research 2024 目录](https://research.google/pubs/?category=2024)、[2 月 Blog](https://research.google/blog/2024/02/)；限模型、训练、推理与多模态。 | 受阻 | DeepMind 02-29 两张卡指向更早正文／正式发表，见发现记录。Google Research 年筛不能代替逐日发布目录。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)、[当窗 CV 分类回放](https://web.archive.org/web/20240228160919id_/https://ai.meta.com/research/computer-vision/)、[工程二月档](https://engineering.fb.com/2024/02/)（主档 02-20、02-12、02-07、02-06）和 Blog 限日。 | 受阻 | CV 回放可读但为精选分类，不等 FAIR 当日日级出版目录。 |
| SRC-QWEN | [官方 Blog p8](https://qwenlm.github.io/page/8/)五条从 04-16 读至 01-25，前后为 02-04 与 03-28；[Qwen1.5 具名仓历史](https://github.com/QwenLM/Qwen1.5/commits/?since=2024-02-28&until=2024-03-02)读取 5 条邻近。 | 已检查 | 无本窗目标条目或 BJT 主支提交，结论限博客与具名历史。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[DeepSeek-Coder 历史](https://github.com/deepseek-ai/DeepSeek-Coder/commits/?since=2024-02-28&until=2024-03-02)，HTML 滤出 1 条 02-28 BJT 邻项，窗内无主支项。 | 已检查 | 有界的当时项目和官方域检索未见新增技术，不覆盖未公开分支。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[官方组织](https://github.com/MoonshotAI)及[当窗官网回放](https://web.archive.org/web/20240229125732id_/https://www.moonshot.cn/)。 | 受阻 | 当窗原入口仅壳页（2381 bytes），当前博客亦无历史日档，不能证明本日无研究发布。 |
| SRC-TENCENT-HUNYUAN | 整源及不可分同族按用户暂停；未访问。 | 受阻 | 仅用户解除暂停后定点重开。 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research)、[发布目录](https://docs.z.ai/release-notes/new-released)、[ChatGLM3 主支](https://github.com/zai-org/ChatGLM3/commits/?since=2024-02-28&until=2024-03-02)与具名 PR 差分。 | 已检查 | 02-29 有示例换接口的 [PR #896](https://github.com/zai-org/ChatGLM3/pull/896)，无模型机制或服务协议改动，不入选。 |
| SRC-BYTEDANCE-SEED | [研究](https://seed.bytedance.com/en/research)、[2024 一方论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)页标 0/20/40/60 取 19/18/10/0，最接近两端为 MegaScale 02-23、SDXL-Lightning 03-02 的目录日期；Blog 2024 接口首取 2。 | 受阻 | 论文列出 47 对 total=52；目录字段也不等首公开，近邻条目均不计入。 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)、[早期主支](https://github.com/PaddlePaddle/ERNIE/commits/?since=2024-02-28&until=2024-03-02) HTML 组为空、[发布包](https://pypi.org/pypi/erniebot/json) 0.5.3 最后窗前可见包 02-28 06:32:51Z。 | 已检查 | 当日无具名主支、包或官方域补检技术线索，不能从中恢复文心博客 2024 日级历史。 |
| SRC-XIAOMI-MIMO | [首个 MiMo 工件](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL)、[原仓](https://github.com/XiaomiMiMo/MiMo)和[报告 v1](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | MiMo 公开项目始于 2025 年，晚于本日。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)和 [Agent 技术 Blog](https://agent.minimax.io/docs/techblog)现有入口与官方域限日补检。 | 受阻 | 目前可读目录只到晚期文章，不能复原 02-29 当日研究记录。 |
| SRC-ARXIV | [CS 当窗原公告](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new)单页 1–667，New/Cross/Replacement 356/49/262。主／交叉类主题入口 283/36/203；[历史排程](https://github.com/arXiv/arxiv-docs/blob/13add154e884df8501b38a929340c452660dac29/source/help/availability.md)及 DataCite 804 记录作交叉验证；限当日作者稿和必要修订，结果见发现记录。 | 已检查 | 只描述合同约定的本日主题切片，未把目录规模当成逐项核验或全学科召回。 |
| SRC-USENIX | [FAST ’24 正式技术目录](https://www.usenix.org/conference/fast24/technical-sessions)由 02-27 至 02-29，实际触发是会议跨窗。正式正文下载公开从 02-27 开始；目录检查 LLM 时代存储和与训练／推理相关的条目。 | 已检查 | 公开论文批次早于北京时间 02-29。题为 Storage Systems in the LLM Era 的活动为 panel，非当日新增机制论文。 |
| SRC-OPENREVIEW | 仅定点核 [MiniLLM 公开 PDF](https://openreview.net/pdf?id=5h0qf7IBZZ)、[具名论坛](https://openreview.net/forum?id=5h0qf7IBZZ)和[正式发表入口](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8ac015d409635f196f9e3e9dcfb9a94e-Abstract-Conference.html)，未触碰暂停身份。 | 受阻 | 论坛与公开 API 未取到该稿的修订公开字段；只用于同族归并，不把发表排入当窗。 |

[原件、分段、时区和筛选记录](../_sources/daily-20240301/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [A Surprising Failure? Multimodal LLMs and the NLVR Challenge (2402.17793v1)](https://arxiv.org/html/2402.17793v1) | 2024-02-29 | 把对象数量、属性和空间关系组合进受控合成图评价，检验通用 VLM 强项能否迁移到组合真值判断。 2+1+2=5 | 标准完成 | 仅报告 · NLVR 的组合视觉反证 |
| [TruthX: Alleviating Hallucinations by Editing Large Language Models in Truthful Space (2402.17811v1)](https://arxiv.org/html/2402.17811v1) | 2024-02-29 | 用真假对的对比目标从语义 autoencoder 分出可编辑 latent，并以推理期表示干预测验而不是只报告 probe。 2+2+2=6 | 标准完成 | 仅报告 · 依赖目标 checkpoint 与真假对 |
| [DropBP: Accelerating Fine-Tuning of Large Language Models by Dropping Backward Propagation (2402.17812v1)](https://arxiv.org/html/2402.17812v1) | 2024-02-29 | 把训练中的参数冻结与随机略过残差子支路反传分开，选择有限敏感度预算来换反向计算和激活。 2+2+3=7 | 深入完成 | 整合 · TRAIN-PRETRAINING · [保持前向、随机截断整支路反传](../../../../books/part-04-training-system/28-pretraining.md#前向精确不要求每次反向都稠密) |
| [Prediction-Powered Ranking of Large Language Models (2402.17826v1)](https://arxiv.org/html/2402.17826v1) | 2024-02-29 | 将大规模 AI pairwise 偏好与同总体人工配对残差组合，对胜率联合构造名次区间而非直接排序代理分数。 2+2+3=7 | 深入完成 | 已有覆盖 · PLATFORM-EVALUATION-SYSTEM · [区间而非榜单](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L3723) |
| [BlendSQL: A Scalable Dialect for Unifying Hybrid Question Answering in Relational Algebra (2402.17882v1)](https://arxiv.org/html/2402.17882v1) | 2024-02-29 | 把 relation/filter/join 留给数据库，把不能由关系代数表达的语义子算子封为有边界的模型调用。 2+2+2=6 | 标准完成 | 仅报告 · 有界 SQL＋模型调用 |
| [SequentialAttention++ for Block Sparsification: Differentiable Pruning Meets Combinatorial Optimization (2402.17902v1)](https://arxiv.org/html/2402.17902v1) | 2024-02-29 | 把可微分块打分作为组合支持集搜索的信号，并分开局部可微参数化与组稀疏近似最优的假设。 2+2+2=6 | 标准完成 | 仅报告 · 模型稀疏化证据不等于运行时 |
| [Multitask Multilingual Model Adaptation with Featurized Low-Rank Mixtures (2402.17934v1)](https://arxiv.org/pdf/2402.17934v1) | 2024-02-29 | 将低秩增量的共享拆到离散的语言和任务特征，让未见组合也可由训练过的分量生成。 2+2+2=6 | 标准完成 | 仅报告 · 固定语言/任务元数据适配 |
| [FlattenQuant: Breaking Through the Inference Compute-bound for Large Language Models with Per-tensor Quantization (2402.17985v1)](https://arxiv.org/html/2402.17985v1) | 2024-02-29 | 把一个重尾激活通道拆宽并复制配对的权重行，用增加收缩维工作量换量化范围较小的 per-tensor 整数 GEMM。 3+2+2=7 | 深入完成 | 整合 · INFER-TENSORRT-LLM · [用收缩维换定标](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) |
| [Constrained Decoding for Code Language Models via Efficient Left and Right Quotienting of Context-Sensitive Grammars (2402.17988v1)](https://arxiv.org/html/2402.17988v1) | 2024-02-29 | 让 prefix 与固定 suffix 共同限定中间可接受语言，用左右 quotient 和增量 parser 在生成时拦截失去完成可能性的分支。 3+2+2=7 | 深入完成 | 已有覆盖 · MODEL-SAMPLING · [固定片段约束](../../../../books/part-02-model/20-sampling.md#L790) |
| [DecisionNCE: Embodied Multimodal Representations via Implicit Preference Learning (2402.18137v1)](https://arxiv.org/html/2402.18137v1) | 2024-02-29 | 比较起终帧对语言的绝对匹配变化与直接对齐相对转移方向，为语言条件策略和奖励区分两个表征目标。 2+2+3=7 | 深入完成 | 仅报告 · 时序分段的人类视频预训练与有限机器人迁移 |
| [Unsupervised Information Refinement Training of Large Language Models for Retrieval-Augmented Generation (2402.18150v1)](https://arxiv.org/html/2402.18150v1) | 2024-02-29 | 显式用有答案、错误和删减等检索内容场景训练 refinement，而不是让模型只在干净上下文里复述答案。 2+2+2=6 | 标准完成 | 仅报告 · 受控检索质量的训练迁移 |
| [Cutting Off the Head Ends the Conflict: A Mechanism for Interpreting and Mitigating Knowledge Conflicts in Language Models (2402.18154v1)](https://arxiv.org/html/2402.18154v1) | 2024-02-29 | 将内部参数记忆与外部上下文竞争拆成可干预路径，用阻断特定 head 和不同模型／数据对照识别边界。 2+2+2=6 | 标准完成 | 仅报告 · 局部知识冲突时的头干预 |
| [Evaluating Quantized Large Language Models (2402.18158v1)](https://arxiv.org/html/2402.18158v1) | 2024-02-29 | 把权重、激活和 KV 的量化敏感性与模型尺度、任务长度及评价目标交叉检查，避免一张平均分发资格。 2+2+3=7 | 深入完成 | 已有覆盖 · INFER-TENSORRT-LLM · [量化验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移) |
| [Clustering and Ranking: Diversity-preserved Instruction Selection through Expert-aligned Quality Estimation (2402.18191v1)](https://arxiv.org/html/2402.18191v1) | 2024-02-29 | 将每簇内质量与各簇分配分开，检验相同训练集大小的多样性与人工一致性，而不是按单全局分数丢样本。 2+2+2=6 | 标准完成 | 仅报告 · Alpaca 指令筛选证据 |
| [Improving Open-Ended Text Generation via Adaptive Decoding (2402.18223v1)](https://arxiv.org/html/2402.18223v1) | 2024-02-29 | 按当前分布候选集合的增量置信度切尾，区分固定 top-k/p 与每步依概率形状变化的 cut。 2+2+2=6 | 标准完成 | 仅报告 · 两类开放文本生成 |
| [Learning or Self-aligning? Rethinking Instruction Fine-tuning (2402.18243v1)](https://arxiv.org/html/2402.18243v1) | 2024-02-29 | 对 IFT 数据与基座既有知识做相容、不相容、自生成和外部上下文干预，将‘学新事实’与‘表达原能力’分账。 2+2+3=7 | 深入完成 | 仅报告 · 受控的指令微调数据／基座一致性 |
| [Rethinking the Bounds of LLM Reasoning: Are Multi-Agent Discussions the Key? (2402.18272v1)](https://arxiv.org/html/2402.18272v1) | 2024-02-29 | 将单 Agent 强提示与多 Agent 聚合放到同一任务、演示条件中分账，识别‘多 Agent’收益可能只是弱基线。 2+2+3=7 | 深入完成 | 仅报告 · 有监督示例与讨论收益的反证 |
| [How to think step-by-step: A mechanistic understanding of chain-of-thought reasoning (2402.18312v1)](https://arxiv.org/html/2402.18312v1) | 2024-02-29 | 拆分推理中的候选生成、基于上下文的决策与复制，以头部干预检验 CoT 是否只是文本展示。 2+2+2=6 | 标准完成 | 仅报告 · 合成 ontology 上的条件电路 |
| [Tokenization Is More Than Compression (2402.18376v1)](https://arxiv.org/html/2402.18376v1) | 2024-02-29 | 用固定词表的最短无损切分构造反例，把压缩成本与模型下游语言效用分开。 3+2+3=8 | 深入完成 | 已有覆盖 · MODEL-TOKENIZER · [区分目标与搜索方向](../../../../books/part-02-model/11-tokenizer.md#搜索目标与搜索方向必须分别比较) |
| [IBD: Alleviating Hallucinations in Large Vision-Language Models via Image-Biased Decoding (2402.18476v1)](https://arxiv.org/html/2402.18476v1) | 2024-02-29 | 把图像偏置辅助分布与共享模型主分布对照，缓解仅由语言先验造成的对象描述错觉。 2+2+2=6 | 标准完成 | 仅报告 · 视觉条件对照解码 |
| [Dynamical Regimes of Diffusion Models (2402.18491v1)](https://arxiv.org/html/2402.18491v1) | 2024-02-29 | 将扩散逆过程的整体模式分化、类内移动与对经验样本的收缩分阶段，分开‘更准的经验 score’与‘更好泛化’。 3+1+3=7 | 深入完成 | 仅报告 · 理想 score 的经验分布和记忆边界 |
| [RNNs are not Transformers (Yet): The Key Bottleneck on In-context Retrieval (2402.18510v1)](https://arxiv.org/html/2402.18510v1) | 2024-02-29 | 把 CoT 带来的额外步数与独立访问原历史的接口分开，在有限位状态的算法任务上构造分离与补救。 3+2+3=8 | 深入完成 | 已有覆盖 · MODEL-LONG-CONTEXT · [容量、计算与读取合同](../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同) |
| [Implicit Bias of Next-Token Prediction (2402.18551v1)](https://arxiv.org/html/2402.18551v1) | 2024-02-29 | 将同一上下文可接多个 token 的经验支持上拟合，与把不在支持中的 logit 推向低位分解为不同的优化问题。 3+1+3=7 | 深入完成 | 仅报告 · 线性下一 token 优化分析 |
| [Arithmetic Control of LLMs for Diverse User Preferences: Directional Preference Alignment with Multi-Objective Rewards (2402.18571v1)](https://arxiv.org/html/2402.18571v1) | 2024-02-29 | 将用户偏好写成有方向的多目标 reward，使同一个后训练模型按声明的控制输入改变输出偏好。 2+2+2=6 | 标准完成 | 仅报告 · 两维 reward 的可控后训练 |
| [MiniLLM: Knowledge Distillation of Large Language Models (2306.08543v2)](https://arxiv.org/html/2306.08543v2) | 2024-02-29 | 在既有反向 KL 蒸馏上新增盲人评和教师规模对照，并把监测曲线改为反向 KL；重要修订，不重复评分。 | 深入完成 | 仅报告 · 人评与规模证据修订 |
| [CoCA: Collinear Constrained Attention for Context Window Extending (2309.08646v3)](https://arxiv.org/html/2309.08646v3) | 2024-02-29 | 在既有 Q/K 共线设计上补严格与放松约束检验，新增对照表反驳用 PPL 代替长距离读取；重要修订，不重复评分。 | 深入完成 | 已有覆盖 · MODEL-LONG-CONTEXT · [历史容量、读取竞争与任务利用](../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用) |
| [CLEAN-EVAL: Clean Evaluation on Contaminated Large Language Models (2311.09154v2)](https://arxiv.org/html/2311.09154v2) | 2024-02-29 | 将重写版与明知泄漏／无泄漏对照的可复核性收窄到具体模板、BLEURT 配置和已知污染；重要修订，不重复评分。 | 深入完成 | 仅报告 · 重写压力测试的再现材料 |
| [OLMo: Accelerating the Science of Language Models (2402.00838v3)](https://arxiv.org/html/2402.00838v3) | 2024-02-29 | 将 7B 基座与 SFT 和 DPO 产物上的行为分开，并修订核心基准组成、披露测试重叠；重要修订，不重复评分。 | 深入完成 | 仅报告 · 具名 checkpoint 与结果口径 |
| [LLM Inference Unveiled: Survey and Roofline Model Insights (2402.16363v2)](https://arxiv.org/html/2402.16363v2) | 2024-02-29 | 新增 batch=1 策略形状切片并单列临时激活，使已有 roofline 判据与内存及工作负载条件可分账；重要修订，不重复评分。 | 深入完成 | 已有覆盖 · INFER-GPU-MEMORY · [GPU Memory](../../../../books/part-05-inference-system/54-gpu-memory.md) |

## 4. 证据与知识整合

以下是原公告对应精确 v1 的作者证据，不是本地实现或复现。除正文所列实验条件，未披露的真实生产硬件、batch、concurrency、SLO 不补推；理论不以硬件数据作证明，软件与论文也不互替。

### [A Surprising Failure? Multimodal LLMs and the NLVR Challenge (2402.17793v1)](https://arxiv.org/html/2402.17793v1)

[原榜 New #4](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item4)。§§2–4 / Table 1、Fig. 2。只给 synthetic 图及句子，比较 GPT-4V、Gemini Pro、IDEFICS 的零／五样例判真；相同 Test-P 上仍低于面向 NLVR 的既有系统。按 Tower/Scatter 切片后，五样例不等稳定修复，模型和提示均有限。不能把这套构造任务的准确率当作自然场景推理能力。

### [TruthX: Alleviating Hallucinations by Editing Large Language Models in Truthful Space (2402.17811v1)](https://arxiv.org/html/2402.17811v1)

[原榜 New #9](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item9)。§§3–5 / Tables 1–4。配对抽取表示、分别优化语义和真假方向，再经 decoder 把 latent 干预送回隐藏层；TruthfulQA、NQ、TriviaQA 和 FACTOR 与解码及编辑基线分开对照，truthful space 方向优于语义方向的反侧。训练对及层/强度有成本，局部分数不鉴定一般事实或注入此前不存在的知识，也未复现。

### [DropBP: Accelerating Fine-Tuning of Large Language Models by Dropping Backward Propagation (2402.17812v1)](https://arxiv.org/html/2402.17812v1)

[原榜 New #10](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item10)。§§3.1–3.2（Eqs. 4–6、Alg. 1）、4.1–4.4 / Tables 1–4 / App. B、D。掩码对子支路前向为恒等，反向断开被抽中支路；旁路梯度仍能通过 residual，整个模型的梯度不再等价于普通微调。对比略过特定子层与完整梯度的偏差，用贪心方法在预设反向预算下分配丢弃率。等估算 FLOP 的 PLD 对照改变前向，LoRA、QLoRA 和 FFT 基准需各自读。Table 2 的单卡 QLoRA 70B 定长单样本时间和 max 非 OOM 长度是两项不同测试；高学习率下均匀 drop 曾不稳。构建敏感度、全部前向与质量回归均付费，不能把有限切片移作任意优化器、分布式训练或训练质量保证。[Ch28](../../../../books/part-04-training-system/28-pretraining.md#前向精确不要求每次反向都稠密)已有 attention 的无偏 tile 采样；此处丢的是整条 residual 子支路的 Jacobian，局部学习率校正不等梯度无偏，也不移用 Ch28 对 tile 的证明。只把这一受限机制差异整合到 Ch28 的该小节，独立写后复核已通过；Ch30 不重复新增。

### [Prediction-Powered Ranking of Large Language Models (2402.17826v1)](https://arxiv.org/html/2402.17826v1)

[原榜 New #11](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item11)。§§2–4 / Eqs. 1–3、4–8、11–13。目标是对其余模型均匀比较时的人工偏好概率，而非单题真值或 latent Elo；分别计算外部 proxy 胜率与人工－proxy 配对差。利用联合协方差构造置信区域，与每对坐标相等的超平面相交时不发布必然次序。覆盖继承联合区域及其渐近分布、同总体抽样、比较对和每个模型有覆盖等前提；v1 未给实测节省且小样本协方差可不稳。Ch66 对同一人口、随机人工锚、相关性和排名统计量已有实际论述，不补第二份推导。

### [BlendSQL: A Scalable Dialect for Unifying Hybrid Question Answering in Relational Algebra (2402.17882v1)](https://arxiv.org/html/2402.17882v1)

[原榜 New #29](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item29)。§§2.1–2.3、4–6 / Tables 2–4。SQLite/FTS5 加语义 Map、QA、Join；先执行普通查询可缩小 LLM 消费的上下文，而不是每项都进 prompt。HybridQA 对照中的 BlendSQL 用 12 例而直接 GPT-4 prompting 零样例，且解析／执行错或子问答不答时存在回退；不能把 token 降低直接移作价格、延迟或真实 DB 信任保证。

### [SequentialAttention++ for Block Sparsification: Differentiable Pruning Meets Combinatorial Optimization (2402.17902v1)](https://arxiv.org/html/2402.17902v1)

[原榜 New #38](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item38)。§§2–4 / Tables 1–2 / Appendix D。先训练稠密或可微掩码，再把权重块的支持集给组合搜索和后续微调，比较 ACDC、powerpropagation 等与不同块/密度。理论只在给定正则／组结构等条件成立；实验为 ResNet50/ImageNet 和 Criteo，不含 LLM kernel、真实部署训练账或端到端服务。

### [Multitask Multilingual Model Adaptation with Featurized Low-Rank Mixtures (2402.17934v1)](https://arxiv.org/pdf/2402.17934v1)

[原榜 New #54](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item54)。§§3–6 / Tables 1–5。给已知 task/language 组合显式叠加低秩因子，而不是学通用 token router；在 instruction-tuned PaLM-2 small 的 FLAN 子集比较 single/shared LoRA 等，复核 feature dropout、rank、shared factor 的消融。语言与任务标注要留，稀疏后端和适当 rank 才可能保计算账；未知 feature、新组合的偏差或负迁移不自动解决。

### [FlattenQuant: Breaking Through the Inference Compute-bound for Large Language Models with Per-tensor Quantization (2402.17985v1)](https://arxiv.org/html/2402.17985v1)

[原榜 New #77](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item77)。§§3–5 / Fig. 2–3、Tables 2–4、性能图。先离线测每个 channel 的激活上界，裁剪并将剩余值按阈值拆至新增通道，同时沿对应收缩维复制权重；未量化的线性输出在正确拆分时等价，W/A 的舍入后另验。比较朴素 W8A8、SmoothQuant 和不同 O1/O2/O3 级别，越激进可能展开越多或损质量，剩余层仍为 INT8，报告峰值不能外推低 batch 带宽主导、未知长度或真实服务 SLO。本日报不把论文当 TensorRT-LLM 已有功能。Ch49 已讲 outlier 和 scale，现于量化分布诊断小节写入这一利用收缩维扩大换过量化门槛的可选分支，独立写后复核通过。

### [Constrained Decoding for Code Language Models via Efficient Left and Right Quotienting of Context-Sensitive Grammars (2402.17988v1)](https://arxiv.org/html/2402.17988v1)

[原榜 New #79](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item79)。§§3–8 / Table 1。FItM 的目标不是让当前 prefix 本身为完整程序，而是存在一个中段能与后缀拼成合法串；作者扩展到 lexer、缩进和有限 Python 约束，token 到字符／词素的边界仍要在解析状态中消费。SantaCoder、greedy、模拟 Python3 补全对照；仍有误接收、解析代价和未建模语义，不能授功能正确，更不是安全隔离。Ch20 已将左侧 prefix 可达性和多个固定片段与文法的非空交集分开；此处把一次 FItM 的具体 Earley 实现保留在报告，不扩写同一长期约束。

### [DecisionNCE: Embodied Multimodal Representations via Implicit Preference Learning (2402.18137v1)](https://arxiv.org/html/2402.18137v1)

[原榜 New #157](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item157)。§§3–5 / Figs. 3–5、Tables 2–4。DecisionNCE-P 用单帧与文本的绝对相似度衡量起终帧之间的进展；DecisionNCE-T 直接把相对转移（起终帧表征差）与语言方向对齐；同一视频不同位置与跨视频／语言的正负语义不能只用时间近邻决定。EPIC-KITCHENS 预训练分别验证语言条件 BC 和 reward，在模拟和实物台架有消融。首尾 embedding 差不能表示所有中间动作或视觉遮挡，人类视频与机器人动作分布有域差，不能替实体控制及 safety envelope。

### [Unsupervised Information Refinement Training of Large Language Models for Retrieval-Augmented Generation (2402.18150v1)](https://arxiv.org/html/2402.18150v1)

[原榜 New #165](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item165)。§§3–4 / Fig. 2、Tables 1–4。构造不同 retrieval 供给条件并把 refiner 放在生成模型本身，区分正确证据的抽取/保持和错误证据的抑制；作者在 7B/13B 的多种 RAG 任务分场景对照。人为腐化与真实检索分布、偏向／来源冲突不等价，自动命中率不是出处完整性，额外任务训练也不消掉检索和线上校验。

### [Cutting Off the Head Ends the Conflict: A Mechanism for Interpreting and Mitigating Knowledge Conflicts in Language Models (2402.18154v1)](https://arxiv.org/html/2402.18154v1)

[原榜 New #167](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item167)。§§3–5 / Figs. 2–4、Tables 1–2。作者识别方向相反的上下文头与记忆头后，观测遮蔽路径对指定目标 token 的影响；实验是构造属性冲突及 GPT-2 XL、GPT-J、LLaMA2 等比较。头的重要性和数据干预都依赖当前模型与提示，是定点解释而非可泛化的事实选择器；可信来源标记、外部验证仍是必要接口。

### [Evaluating Quantized Large Language Models (2402.18158v1)](https://arxiv.org/html/2402.18158v1)

[原榜 New #169](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item169)。§§2–6 / Fig. 1–3、Tables 2–4、App. F。分开 per-token 激活和 group-wise 权重/KV，先看基础 NLP，再测推理、自校准、多轮以及 16K key/value、6K 多文档。部分小模型 W3 和较长上下文掉点明显；旧基准或短文本耐受不能移作长上下文推理。评测涉及模拟精度，GPT-4 评分也不是 GPU SLA、绝对质量或换后端真实速度。Ch49 现有按 tensor 角色、数值、逐例任务和配置切片验收覆盖长期结论。

### [Clustering and Ranking: Diversity-preserved Instruction Selection through Expert-aligned Quality Estimation (2402.18191v1)](https://arxiv.org/html/2402.18191v1)

[原榜 New #187](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item187)。§§2–4 / Tables 1–2、Figs. 4–5、§6。作者的人工修订偏好训练 IQS，按语义聚类后才按簇排名，分别比较评分器和筛选后的微调。主要筛选人口 Alpaca_52k，标签及簇方法记录必需；操作源变换后，多样性度量和 few-task benchmark 不能代表原样本价值或任意模型迁移。

### [Improving Open-Ended Text Generation via Adaptive Decoding (2402.18223v1)](https://arxiv.org/html/2402.18223v1)

[原榜 New #204](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item204)。§§3–6 / Tables 3–6。对候选概率排序，用熵导出的置信变化决定边界再采样；在 WikiText-103、WritingPrompts 对照多个 decoder 并重复采样，另有较小人工评价。阈值升高会改变保留候选量和质量变化，多样性／连贯性不是正确性，不把额外统计或长序列生产延时忽略。

### [Learning or Self-aligning? Rethinking Instruction Fine-tuning (2402.18243v1)](https://arxiv.org/html/2402.18243v1)

[原榜 New #213](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item213)。§§3–7 / Tables 1–4、Figs. 2–3。以当前基座回答作一致性 proxy、比较不同干预和上下文提供参考，使用多种基座与域内/外 MC 评价；在部分设置，不相容样本损伤既有能力，补上下文改善，但一致率、难度及模型质量仍可能混杂。有限题型／模型下不能推出 SFT 原理上不能学习新事实或所有自蒸馏更好。

### [Rethinking the Bounds of LLM Reasoning: Are Multi-Agent Discussions the Key? (2402.18272v1)](https://arxiv.org/html/2402.18272v1)

[原榜 New #227](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item227)。§§3–6 / Tables 1–3、Fig. 4。CMD 分组和合并辩论，分别测单个模型与同／异构多模型、示例有无；FOLIO-wiki、GSM8K、ECQA 上提供 demonstrations 后，多 Agent 的优势可缩小，judge 判断错误与错误答案传播构成反例。不同采样／多轮预算仍是混杂，局部不支持任一单模型统治，更不证明可消减所有协作。

### [How to think step-by-step: A mechanistic understanding of chain-of-thought reasoning (2402.18312v1)](https://arxiv.org/html/2402.18312v1)

[原榜 New #248](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item248)。§§4–6 / Figs. 2–5、Table 1。用 LLaMA2-7B 对虚构 ontology 生成多步轨迹，并阻断或变动相应注意力头观察子任务，比较所称流向和结果；构造数据减弱真实先验干扰但限制迁移。识别到并行路径不等所有 CoT 具有忠实可读轨迹，也不是 LLM 所有层的统一机制。

### [Tokenization Is More Than Compression (2402.18376v1)](https://arxiv.org/html/2402.18376v1)

[原榜 New #276](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item276)。§§3–6 / Table 1、Figs. 2–5、Limitations。PathPiece 用动态规划在给定词表图上取最少 pieces，等长分支另有 tie 规则；作者在 The Pile 英文数据、MiniPile 构词及 MPT 系列上分别控制预切分、词表构造、切分；最短 token 的配置在下游并非总占优，BPE 初始化与预切分的变化会改变效率与质量。固定 token budget 与同一原文曝光不是一回事，各指标也不是普适最优词表或所有语种的结论。Ch11 已写固定词表／最短 Token DP 与下游无单调绑定，并从搜索、词表和预算分别验收。

### [IBD: Alleviating Hallucinations in Large Vision-Language Models via Image-Biased Decoding (2402.18476v1)](https://arxiv.org/html/2402.18476v1)

[原榜 New #319](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item319)。§§3–4 / Tables 1–2、Fig. 5。作者基于增强图像条件的第二条 logit 路径，兼顾普通视觉证据和过强辅助偏置，在 COCO/CHAIR 等对照报告对象幻觉变化，含阈值、层及额外模型选择消融。视觉置信不足或看错的辅助分布也会放大错误，附加计算和 evaluator 限定证据；不等通用事实收敛。

### [Dynamical Regimes of Diffusion Models (2402.18491v1)](https://arxiv.org/html/2402.18491v1)

[原榜 New #325](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item325)。Main Results、Gaussian-mixture Analysis、Numerical experiments、Discussion / Figs. 1–5。在维度、训练点数大且学到精确经验 score 的条件下，分析用同噪声起点的 clone 依序进入数据模式，并在末段集中到训练点；对二高斯及有限分辨率数据检验 crossover。有限模型、regularization、去重和真实 score 误差都可能改变结论；不能从理论推知普通图像模型必逐样本复制，也不能把图示跃迁换成部署阶段的必然时间点。

### [RNNs are not Transformers (Yet): The Key Bottleneck on In-context Retrieval (2402.18510v1)](https://arxiv.org/html/2402.18510v1)

[原榜 New #335](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item335)。§§3–6 / Theorems 4.7 等、Figs. 2–5。先限定可用 recurrence 状态、精度和读写；CoT 允许多步但不能自动提供任意原输入读取。关联回忆/IsTree 例子区分无检索的有限状态与允许输入索引的 RAG／单层 attention 混合；这些构造有专门的访问能力和计算模型。Mamba/LLaMA2 冻结入口与出口、合成训练和测试不等真实 LLM 全域能力；后来 [v3 修订](../../05/14/README.md#rnntransformer-检索边界的定理与实验收窄)收窄特殊保证，不在 v1 日报推广更强定理。Ch22 已有 finite-bit exact recall 的假设及显式读历史的替代分支。

### [Implicit Bias of Next-Token Prediction (2402.18551v1)](https://arxiv.org/html/2402.18551v1)

[原榜 New #347](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item347)。§§2–5 / Figs. 1–4。固定 context features 和条件经验分布的 linear head，先问可实现性／可分性再讨论有限拟合分量与 max-margin 方向，分别看 regularization path 和 GD 的渐近行为。作者用 toy/synthetic 含过参数条件互证；训练 embedding、Adam 的有限数值点或通用 Transformer 的实际收敛不受线性假设保证。不能由支持内损失推出所有生成分布或长程记忆结论。

### [Arithmetic Control of LLMs for Diverse User Preferences: Directional Preference Alignment with Multi-Objective Rewards (2402.18571v1)](https://arxiv.org/html/2402.18571v1)

[原榜 New #355](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item355)。§§2–3 / Figs. 3–5、§5。用独立 helpfulness / verbosity reward 方向对条件训练并用 arithmetic prompting 生成，比较 SFT、DPO、SteerLM 和 AlpacaEval-2.0。结果以 Mistral-7B 两维 evaluator 为主，低端 reward 方向/分布漂移不能靠简单标量保证，reward bias 与真实用户评价仍需核。

### [MiniLLM: Knowledge Distillation of Large Language Models (2306.08543v2)](https://arxiv.org/html/2306.08543v2)

[原榜 Replacement #478](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item478)。对读 [v1](https://arxiv.org/html/2306.08543v1) 的 §3/App. 与 [v2](https://arxiv.org/html/2306.08543v2) §3.1–3.4 / Figs. 4–5、8 / App. B.3。反向 KL、on-policy 学生采样及稳定措施早已提出；新增 SelfInst 50 个随机提示、LLaMA-7B 对 13B 教师等人工成对选择（未知模型名），并在 GPT-2 家族固定学生看教师规模，补 OPT 对照。Fig. 8 明确监测反向 KL，较低 KL 仍可伴随过短或重复输出。因数据、标注人口、配方和预算有限，不能据此宣称学生普遍胜教师、可免费换更大教师或 reverse KL 充分保证质量。

### [CoCA: Collinear Constrained Attention for Context Window Extending (2309.08646v3)](https://arxiv.org/html/2309.08646v3)

[原榜 Replacement #506](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item506)。对读 [v2](https://arxiv.org/html/2309.08646v2) 与 [v3](https://arxiv.org/html/2309.08646v3) §§2–4 / Tables 1–5、Fig. 4–5。保留 RoPE 前 Q/K 共线设定，新增 strict/slack 比较、passkey 远近切片和 LLaMA/PI/NTK 边界。严格版在类似 PPL 下仍可能掉检索正确率，配合 Dynamic-NTK 与单设 CoCA 不可混归。取 100 PG-19 文档滑窗及合成 passkey 的有限证据；长文信息用途、模型/后端外推和真实服务资源不由这两表认证。Ch22 已实际区分能够回读、在任务中利用与位置相对性，保本案为增量证据实例。

### [CLEAN-EVAL: Clean Evaluation on Contaminated Large Language Models (2311.09154v2)](https://arxiv.org/html/2311.09154v2)

[原榜 Replacement #544](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item544)。[v1](https://arxiv.org/html/2311.09154v1) 已有改写、回译、语义过滤以及人为泄漏和未泄漏的对比；[v2](https://arxiv.org/html/2311.09154v2) §§3–6、Fig. 3–4、Tables 4–8 与 Fig. 6 增补精确提示及分布，扩展对 calibration 的可核验性，同时保留重写强度与等义检测。v2 将人评表变为文字讨论，不把可复查范围误写成新实验。人为演示泄漏和罚去表面复述不能证明未知模型未见原题，改写也可能改难度；这里不归纳为干净基准的认证机制。

### [OLMo: Accelerating the Science of Language Models (2402.00838v3)](https://arxiv.org/html/2402.00838v3)

[原榜 Replacement #588](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item588)。对读 [v2](https://arxiv.org/html/2402.00838v2) §4（9 个 core tasks）与 [v3](https://arxiv.org/html/2402.00838v3) §§2.4、3.2、4 / Table 6–7、App. C Table 10。v3 把核心集重列为 8 项，并补 OLMo+SFT 与 +DPO 以及其他 instruct checkpoints 的评价；明确 Tülu 2 TruthfulQA 项未报，故旧新版聚合分不可直接做同任务差。ToxiGen 属作者的分类器评估，不能把这个结果作安全保证；MMLU 差异可能涉及基准重叠和数据 mix 适配，非独立因果。只定点引用该公开研究稿，不扫描每周 Ai2。

### [LLM Inference Unveiled: Survey and Roofline Model Insights (2402.16363v2)](https://arxiv.org/html/2402.16363v2)

[原榜 Replacement #634](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new#item634)。[v1](https://arxiv.org/html/2402.16363v1) 已有 A6000 的 roofline 图和 prefill/decode 比较；[v2](https://arxiv.org/html/2402.16363v2) §§2–3、Fig. 6–8、10 另列临时激活及 LLaMA2-13B batch=1 Decode 的条件。临时激活的容量趋势、由 shape 改变的 prefill/Decode 算术强度、低精度 kernel 限制不能熔成单一‘瓶颈’。这是 roofline 估算及其具名演示，未实现复现，不授真实并发或 SLO；Ch54 的阶段和 traffic 分账已覆盖。

## 5. 缺口与下一步

DropBP、FlattenQuant 已在各自 owner 实写并通过独立写后检查；不是实现或复现结论。本窗无尚可继续的普通审阅待办。

本窗终态保留项不用于正面证据、Books 或无遗漏断言。Anthropic 仅可读 124 bytes 的 RSC 回放，需当窗 Research/News 正文；Google Research 需当窗出版页或能界定日期的原稿；FAIR 仅有 CV 精选，需具名项目公告或当日目录；Moonshot 官网和平台 Blog 是壳／现代页，需同期正文；Seed 年筛返回 47/52，需当窗可读目录或带日期 Seed 作者稿；MiniMax 中英文技术入口缺当日历史，需当期技术日志、首发原稿或发布目录。以上都只重开对应来源；具名 GitHub 主支已用 HTML 查到，REST 403 不再作为恢复条件。MiniLLM OpenReview 同族的外部缺件只接受具名修订公开字段与对应早稿，用于重开同族跨源日期；不影响已确定的 arXiv Replacement 身份。暂停的混元、OpenReview 具名身份和 AI for Science 不用替代入口重开，须等用户明确解禁。

## 6. 复核

复核者：`root`（未撰写本报告的独立复核角色）
结论：通过

核对 14 个每日来源、实际触发和停止范围：公告 29/29 个入选 ID 落在同日原榜，不能用较早回放时间或提交日代替；逐项复查 24 篇新稿、5 项实质修订的入表理由、证据段和 Books 处置，旧版只用于验证具体修订差额。抽查范围包括领域图模型、音乐应用和任务/模型局部改进，不复读明确范围外条目；审阅后改判的八项及理由留在[发现记录](../_sources/daily-20240301/DISCOVERY.md)。复核使 DecisionNCE 的单帧相似度与相对转移、FLix 的精确 PDF、DropBP 的未完整披露速度数字，以及具名仓库的实际分页恢复得到修正。Ch28、Ch49 写后对照原文和相邻正文通过；无未落实 Books 动作。V3 结构校验通过，外部目录和暂停范围不计作正面证据或无遗漏结论。
