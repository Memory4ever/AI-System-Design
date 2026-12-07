# Daily Research — 2025-06-05

**规范：** V3
**窗口：** 2025-06-04 ～ 2025-06-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T20:12:00+08:00

## 1. 结论

本窗有三条较稳定的设计信息：训练前置过滤只预测下一个 rollout 是否值得，不改变实际组优势；训练的 pass@1 胜出可能来自概率集中，不代表大预算还保留罕见正确轨迹；长上下文需要同时控制背景连贯性和干扰密度，不能用单针命中代替跨段推理验收。在生成部署侧，UniWorld 的主模型最后一片与 NVIDIA Nano VL 单文件权重落在同一北京时间自然日，这证明相应产物公开，不等模型家族所有文件齐全或实际可部署。

本窗审阅 50 个家族，其中 41 项标准审阅、9 项按具体纠错、风险或发布约束加深；包括 1 项不重复评分的重要修订。5 项的拟采用机制已有书稿论点覆盖，其余仅报告，未修改 Books。独立复核通过；日期和历史目录保留项不计入候选、Books 或无遗漏判断。

## 2. 来源覆盖

[查询、原始身份及筛选依据](../_sources/daily-20250605/RESEARCH_20261122.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research index](https://openai.com/research/index/) 与精确日期站内补检；[o3 / o4-mini 原文](https://openai.com/index/introducing-o3-and-o4-mini/) 4 月及 [当期产品记录](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 的 6 月 10 日在窗外 | 受阻 | 当前研究目录未穿越所需历史日期；独立 RSS 日期近邻 06-01/06-05 无 06-04 项，仍缺完整历史研究目录；产品记录不代替研究档案 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 现页及 June 4 精确站内补检 | 受阻 | 动态现页没有以逐日研究目录跨过窗口；未将补检无匹配认作零命中 |
| SRC-GOOGLE-AI | [DeepMind 新闻第7页](https://deepmind.google/blog/page/7/) 读完 Jun 2025 栏；[Google Research publication](https://research.google/pubs/) 现入口及六月主题补检 | 受阻 | DeepMind 有月标签和具名文章，Google Research 首屏只给年份/主题，缺可限定 06-04 的完整相关条目范围 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/) 及 [官方搜索第5页](https://ai.meta.com/global_search/?page=5) 和 [第8页](https://ai.meta.com/global_search/?page=8)；具名 V-JEPA 2 06-11、研究公告 05-14 | 受阻 | 补检找到窗外原文；搜索结果非目标日连续 FAIR 题摘目录 |
| SRC-QWEN | [旧官方博客第2页](https://qwenlm.github.io/blog/page/2/) 读跨目标日期的条目，从 06-05 Qwen3 Embedding 到 04-29 Qwen3；05-22 为 Qwen TTS 项目标识，不改当窗日期；[新 Research](https://qwen.ai/research) 仅补检 | 已检查 | 无当窗主要论文/技术发布线索；旧页覆盖 Blog，不替代全部未收录代码活动 |
| SRC-DEEPSEEK | [主站](https://www.deepseek.com/) / [透明度](https://www.deepseek.com/transparency/) 和 05-28 R1 具名记录；[API updates](https://platform.deepseek.com/updates) HTTP 429，停止 | 受阻 | 模型列表与历史更新未能闭合本日覆盖；不重试限流端或改走镜像 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog) 日期段从 07-11 到 05-06，查看 [官方组织页](https://github.com/MoonshotAI) 的研究入口 | 已检查 | Blog 日期连续相邻处无当窗条目；未把后来的 K2 或仓库当前活动移入 |
| SRC-TENCENT-HUNYUAN | 遵守已有全来源访问停止；本日不发任何请求、重试、替代或委派 | 受阻 | 缺用户授权恢复并可直接读取的当期官方原始目录/原文；不据此认零 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[第二页](https://www.zhipuai.cn/zh/research?page=2)、[官方 release notes](https://docs.z.ai/release-notes/new-released) | 受阻 | 当前 Research 的归档止于 2025-12，发布日志止于 2025-09；目标时段必要目录未恢复 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 和 [论文目录](https://seed.bytedance.com/en/public_papers)；核对 2025 论文与 Blog 的 token 20 页，论文 ID 291 的日期字段落窗 | 受阻 | 目标标题有证据，日期相联的官网 PDF 错链；另一个真实 arXiv 正文可证为 06-05，不把官网标签当目标正文首次公开 |
| SRC-BAIDU-ERNIE | [旧 Blog](https://ernie.baidu.com/blog/zh/page/2/) 与 [Research](https://ernie.baidu.com/research/) 的最早正文 06-30；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 核单月说明 | 受阻 | 当期 ERNIEKit 月级发布说明缺日级核心版本；后期 4.5 目录不能证明 06-04 无相关公开 |
| SRC-XIAOMI-MIMO | [官网 Paper](https://mimo.xiaomi.com/) 与确切[早期 PDF](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-VL/7280a2d029ce99fbbb50607d661dbf06c690e7b4/MiMo-VL-Technical-Report.pdf)、[06-04 PDF](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-VL/8ef0d2e521552add5f8c2e0af9495fd23da6bc5c/MiMo-VL-Technical-Report.pdf) 的 §6/Figure 9 原件提取 | 已检查 | GitHub 路径史端曾限流，使用既有收据与已保全原件，无额外旁路；本日纠正仅限示例完成范围 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimax.cn/blog)、[Agent 技术目录](https://code.minimax.io/docs/techblog)、[News](https://www.minimax.io/news) 现页及 06-04 日期切片 | 受阻 | 公开条目可跨月但不连续覆盖 2025-06 官方技术档；未命中不是无发布断言 |
| SRC-ARXIV | [原始入口](https://arxiv.org/)、DataCite 的四组机制主题登记查询读完 4 页（84 唯一 DOI）及官方 Atom 三组题名补检（4/10/28 项，跨分类/当前版本只算线索）；[原始记录](../_sources/daily-20250605/RESEARCH_20261122.md) | 受阻 | 日期对部分实际拟入项跨日；官方月表不带逐条公告日期，日期式列表返回 400，不能据登记日硬分 |
| SRC-OPENREVIEW | Seed 论文原始家族的 [ICML forum](https://openreview.net/forum?id=6KeALGcu2j) 为定点必要恢复；另由 [ICLR 官方档案](https://proceedings.iclr.cc/paper_files/paper/2025/hash/59d41ebd8c065f6fb903d9718a1e5f92-Abstract-Conference.html) 排除已早公开的 SGF | 受阻 | Seed 的原 forum 有访问验证，不绕过；其 PMLR 版在 7 月，不证明 06-04 正文 |
| 表外：[LanguageBind / UniWorld](https://huggingface.co/LanguageBind/UniWorld-V1/commits/main) | 核对发布卡、分片最后提交、同版本配置与索引，不扫整个组织 | 已检查 | 主模型权重有据，stage1 projector 等另分件，不称整套可复现 |
| 表外：[NVIDIA](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Nano-VL-8B-V1/commits/main) | 精确比较公开 HF stub 与首份有权重快照；同时读 [06-04 作者 Blog](https://huggingface.co/blog/nvidia/open-reasoning-models) | 已检查 | Blog 回顾既有语言模型家族，不另计同日技术 release；仅确认权重与模型卡，非运行验证 |

## 3. 候选与判断

公开时间为北京时间自然日，arXiv 采用可复算的 v1 公告日约束；论文、同家族 artifact 与目录事件不重复计分。标准审阅条目只把作者实验用于其披露范围，未披露或不适用的硬件、precision、SLO、输入/输出长度、并发与完整预算不补造。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Act Only When It Pays: Efficient Reinforcement Learning for LLM Reasoning via Selective Rollouts](https://arxiv.org/html/2506.02177v1) | 2025-06-04 | 完整采完再丢零方差会浪费推理，按前轮实测 reward 预测后续同题资格并保概率探索，改变的是生成前的准入。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [33 章](../../../../books/part-04-training-system/33-grpo.md#零差分组补采复用与准入各改变什么) |
| [Rewarding the Unlikely: Lifting GRPO Beyond Distribution Sharpening](https://arxiv.org/html/2506.02355v1) | 2025-06-04 | 小采样预算的收益可由集中已有正确解产生；给罕见正确轨迹额外奖励并比较 PPO 更新回合，改变大预算覆盖验收。 3 + 1 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [33 章](../../../../books/part-04-training-system/33-grpo.md#group-size-改变什么) |
| [A Controllable Examination for Long-Context Language Models](https://arxiv.org/html/2506.02921v1) | 2025-06-04 | 把检索、运算与拒答分开，在语义连贯背景控制干扰密度，避免拿单针命中推断长上下文推理。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [22 章](../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出) |
| [Reuse or Generate? Accelerating Code Editing via Edit-Oriented Speculative Decoding](https://arxiv.org/html/2506.02780v1) | 2025-06-04 | 重用原代码草稿与对真实编辑区另启训练 draft，改变工作负载内验证分工。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部代码编辑，放宽验收不是 exact SD |
| [Sample, Predict, then Proceed: Self-Verification Sampling for Tool Use of LLMs](https://arxiv.org/html/2506.02918v1) | 2025-06-04 | 把工具调用后继状态训练为模型可预测对象，使运行前多候选排序不必每次执行工具。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [79 章](../../../../books/part-07-agent/79-planning.md#学习到的-transition-只能验证候选不能提交环境事实) |
| [Retrieval-Augmented Generation as Noisy In-Context Learning: A Unified Theory and Risk Bounds](https://arxiv.org/html/2506.03100v1) | 2025-06-04 | 把针对 query 检到的样本建模为不同来源的有噪上下文，明确加例子的收益可因噪声而饱和。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：仅线性检索噪声模型，无一般生成界 |
| [Context as Memory: Scene-Consistent Interactive Long Video Generation with Memory Retrieval](https://arxiv.org/html/2506.03141v1) | 2025-06-04 | 从按时间取最近帧改成保存历史原帧并按 FOV 重取，再与当前待生成帧拼接。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态场景检索启发，不是动态 world state |
| [Critique-GRPO: Advancing LLM Reasoning with Natural Language and Numerical Feedback](https://arxiv.org/html/2506.03106v1) | 2025-06-04 | 突破仅数值 reward 所见的探索边界，用文本批评提示产生 refinement，但区分该条件下候选与无批评策略。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：反馈有效性受额外反馈预算制约 |
| [Response-Level Rewards Are All You Need for Online Reinforcement Learning in LLMs: A Mathematical Perspective](https://arxiv.org/html/2506.02553v1) | 2025-06-04 | 响应回报可在特定期望梯度写法替代未知逐 token 即时回报，但不提供每 token 的信用标签。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：期望等价不提供逐 token 真值或通用实现 |
| [TL;DR: Too Long, Do Re-weighting for Effcient LLM Reasoning Compression](https://arxiv.org/html/2506.02678v1) | 2025-06-04 | 固定短长 CoT 配比改成按验证准确度和 token 长度调整，两种控制量同时纳入。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：两种蒸馏模型和限定验证预算 |
| [DCM: Dual-Expert Consistency Model for Efficient and High-Quality Video Generation](https://arxiv.org/html/2506.03123v1) | 2025-06-04 | 一致性蒸馏冲突按噪声阶段拆成语义/运动和细节两个专家，推断再按去噪阶段切换。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：两组视频底座蒸馏，不外推常规采样 |
| [FuseLIP: Multimodal Embeddings via Early Fusion of Discrete Tokens](https://arxiv.org/html/2506.03096v1) | 2025-06-04 | 单 Transformer 在离散图文 token 上早融合，改变文本指定视觉变换的检索特征接口。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：数据与 hard negatives 共变 |
| [Diff2Flow: Training Flow Matching Models via Diffusion Model Alignment](https://arxiv.org/html/2506.02221v1) | 2025-06-04 | 不是把旧扩散模型硬换 flow loss，而是对齐参数化、轨迹和时间后转接预训练权重。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：旧扩散底座的局部转接 |
| [Demystifying Reasoning Dynamics with Mutual Information: Thinking Tokens are Information Peaks in LLM Reasoning](https://arxiv.org/html/2506.02867v1) | 2025-06-04 | 用答案相关的中间表示代理定位稀疏变化，并以抑制实验区分关联与纯表面反思标记。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：内部估计代理与干预耦合 |
| [Truly Assessing Fluid Intelligence of Large Language Models through Dynamic Reasoning Evaluation](https://arxiv.org/html/2506.02648v1) | 2025-06-04 | 同潜规则生成多个动态变体，让难度/规则迁移受控，而非只给综合题分。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：人工规则/格式不等一般推理 |
| [MINT: Multimodal Instruction Tuning with Multimodal Interaction Grouping](https://arxiv.org/html/2506.02308v1) | 2025-06-04 | 按冗余、模态唯一与协同依赖分组视觉指令，而不任意拼训练 set。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定视觉指令数据分组的实证 |
| [CoRe-MMRAG: Cross-Source Knowledge Reconciliation for Multimodal RAG](https://arxiv.org/html/2506.02544v1) | 2025-06-04 | 把参数知识与检索证据冲突、检索图文互相冲突分开，再练合并读口。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：两组知识 VQA 中的限定融合 |
| [Memory-Efficient and Privacy-Preserving Collaborative Training for Mixture-of-Experts LLMs](https://arxiv.org/html/2506.02965v1) | 2025-06-04 | 分散专家驻留可降每方显存压力，交换的是部分 activation/gradient，不等天然保密。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：先验暴露界，不是现实隐私保证 |
| [KARE-RAG: Knowledge-Aware Refinement and Enhancement for RAG](https://arxiv.org/html/2506.02503v1) | 2025-06-04 | 训练时图结构仅作监督脚手架，部署仍走普通 RAG，改变额外信息处理属于哪个阶段。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练图的局部偏好实现 |
| [Rethinking Post-Unlearning Behavior of Large Vision-Language Models](https://arxiv.org/html/2506.02541v1) | 2025-06-04 | 遗忘成功指标需与输出有效性分账：只拒答或产生退化列表可同样达作者的遗忘门槛。 3 + 1 + 2 = 6 | 深入完成 | 仅报告：输出与评判口径有限 |
| [Rethinking Machine Unlearning in Image Generation Models](https://arxiv.org/html/2506.02761v1) | 2025-06-04 | 把目标擦除、原能力保留、关联概念及鲁棒性分开，揭示单分抹除可掩盖退化。 3 + 1 + 2 = 6 | 深入完成 | 仅报告：评估分类体系，不改删除与监管语义 |
| [Heterogeneous Group-Based Reinforcement Learning for LLM-based Multi-Agent Systems](https://arxiv.org/html/2506.02718v1) | 2025-06-04 | 把异质搜索代理的组优势与全局成功对齐，而非训练各自固定局部目标或依赖大 critic。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定搜索工作流的有限组优化 |
| [Quantitative LLM Judges](https://arxiv.org/html/2506.02945v1) | 2025-06-04 | 冻结现有 judge，从其理由特征/原分数对接少量人工标签做后校准，而不重训判分模型。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：两类基础 judge 的域内后校准 |
| [Abstract Counterfactuals for Language Model Agents](https://arxiv.org/html/2506.02946v1) | 2025-06-04 | 开放文本动作的反事实保持高层动作语义，不直接把同 token 当同反事实动作。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限语义抽象与反事实协议 |
| [Adaptive Graph Pruning for Multi-Agent Communication](https://arxiv.org/html/2506.02951v1) | 2025-06-04 | 通信图的节点数和边分别学准入，避免只能剪边而支付所有 agent。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：基准内拓扑剪枝，非调度通用准则 |
| [ORV: 4D Occupancy-centric Robot Video Generation](https://arxiv.org/html/2506.03079v1) | 2025-06-04 | 把占据渲染软条件插入 action→video 接口，填补稀疏动作与稠密视频之间的几何信息差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：带占据先验的有限机器人视频设置 |
| [Co-Evolving LLM Coder and Unit Tester via Reinforcement Learning](https://arxiv.org/pdf/2506.03136v1) | 2025-06-04 | 用代码候选与单测交叉执行的矩阵同时训练 producer 和 evaluator，但保外部执行真值隔离。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：带外部测试的共训练机制实例 |
| [ImpRAG: Retrieval-Augmented Generation with Implicit Queries](https://arxiv.org/html/2506.02279v1) | 2025-06-04 | 将检索 query 变为模型隐式表示而不是先生成一段文字 query，改变 token 轨迹与检索接口。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：模型层接口与检索损失联合变化 |
| [Evaluating LLM Agent Adherence to Hierarchical Safety Principles: A Lightweight Benchmark for Probing Foundational Controllability Components](https://arxiv.org/html/2506.02357v1) | 2025-06-04 | 把可在安全前提下完成与不可避免冲突分开，防止“任务完成率高”掩盖指令层级错配。 2 + 1 + 2 = 5 | 深入完成 | 仅报告：MiniGrid pilot，不能签发真实权限 |
| [Smoothed Preference Optimization via ReNoise Inversion for Aligning Diffusion Models with Varied Human Preferences](https://arxiv.org/html/2506.02698v1) | 2025-06-04 | 二元图像偏好改为代理分布/软分，另用 inversion 估过程以降低训练路径目标错配。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：代理软偏好/反演对照不校准用户真值 |
| [InfiniteAudio: Infinite-Length Audio Generation with Consistency](https://arxiv.org/html/2506.03020v1) | 2025-06-04 | 固定滑窗 FIFO 的多噪声阶段联合去噪避免简单拼音频段，curved schedule 改变所付步数。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限音频时长和过滤评测，非持久音频状态 |
| [GraphRAG-Bench: Challenging Domain-Specific Reasoning for Evaluating Graph Retrieval-Augmented Generation](https://arxiv.org/html/2506.02404v1) | 2025-06-04 | 图质量、检索证据与生成/推理分别测，指出强事实检索不自动带来较强推断。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定教材评估人口的工具实例 |
| [Attention Knows Whom to Trust: Attention-based Trust Management for LLM Multi-Agent Systems](https://arxiv.org/html/2506.02546v1) | 2025-06-04 | 按消息和 agent 历史分别分配可信度，用注意力读出作为防御辅助而不是统一图赋权。 2 + 1 + 2 = 5 | 深入完成 | 仅报告：attention 代理不继承信任或授权 |
| [Provable Reinforcement Learning from Human Feedback with an Unknown Link Function](https://arxiv.org/html/2506.03066v1) | 2025-06-04 | 只估偏好差方向，不依赖精确 Bradley–Terry link 尺度；保辨别边际与平滑约束。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：理论假设和投票预算未映射到 LLM |
| [On Generalization across Measurement Systems: LLMs Entail More Test-Time Compute for Underrepresented Cultures](https://arxiv.org/html/2506.02591v1) | 2025-06-04 | 同一事实换合法单位时模型可能变差，增加推理补救应同时报告生成成本与差异。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：单位切片精度与成本代理的有限反例 |
| [Pruning General Large Language Models into Customized Expert Models](https://arxiv.org/html/2506.02561v1) | 2025-06-04 | 语种、任务和领域分轴估计神经元身份，用定制目标而非通用榜单选剪枝支撑。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：定制目标保留分数不代表执行增益 |
| [Coding Agents with Multimodal Browsing are Generalist Problem Solvers](https://arxiv.org/html/2506.03011v1) | 2025-06-04 | 工具接口由只看文本扩成隔离浏览观察加代码输出，改变任务能读的证据人口。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控观察接口评测，不证明通用行为 |
| [Linear Spatial World Models Emerge in Large Language Models](https://arxiv.org/pdf/2506.02996v1) | 2025-06-04 | 合成位置属性中把线性可读、几何一致和因果注入分验，不仅从 probe 分数称世界模型。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态合成 probe，不是闭环动力学 |
| [KDRL: Post-Training Reasoning LLMs via Unified Knowledge Distillation and Reinforcement Learning](https://arxiv.org/html/2506.02208v1) | 2025-06-04 | 将 KL 蒸馏直接并入目标而非当奖励改写，保后者在具体条件下的早期崩溃对照。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：失败对照受教师和优化预算约束 |
| [VisuRiddles: Fine-grained Perception is a Primary Bottleneck for Multimodal Large Language Models in Abstract Visual Reasoning](https://arxiv.org/html/2506.02537v1) | 2025-06-04 | 把正确视觉属性或结构作为可见输入的对比，直接检验细粒度感知与抽象推断谁抑制表现。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：感知操纵局限于合成图题 |
| [Beyond the Surface: Measuring Self-Preference in LLM Judgments](https://arxiv.org/html/2506.02592v1) | 2025-06-04 | 在回答质量与自身风格表面维度之外，将模型对自家输出的偏差单列作为评估风险。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：协议局部偏置，不等普遍判分失真 |
| [Shaking to Reveal: Perturbation-Based Detection of LLM Hallucinations](https://arxiv.org/html/2506.02696v1) | 2025-06-04 | 使用问法小变动下的输出稳定性而非单次自信作为复核信号。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：稳定性代理不能替事实验证 |
| [BehaviorBox: Automated Discovery of Fine-Grained Performance Differences Between Language Models](https://arxiv.org/html/2506.02204v1) | 2025-06-04 | 先从模型差异反推可读行为切片，再核是否泛化，比固定 benchmark 平均更能定位异常。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：诊断切片实例，不外推内部因果 |
| [Computational Thresholds in Multi-Modal Learning via the Spiked Matrix-Tensor Model](https://arxiv.org/html/2506.02664v1) | 2025-06-04 | 共享低秩原因、噪声模态和算法门槛分别建模，展示联用不是模态分数的线性加法。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：Gaussian spike 假设下的理论实例 |
| [Motion aware video generative model](https://arxiv.org/html/2506.02244v1) | 2025-06-04 | 视频生成在频域约束运动特征，区别普通像素或帧级拟合。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：频域代理不能担保动力学正确 |
| [UniConFlow: A Unified Constrained Generalization Framework for Certified Motion Planning with Flow Matching Models](https://arxiv.org/html/2506.02955v1) | 2025-06-04 | 把等式、非等式与终点细化置于训练后 flow sampler 的不同阶段；可用于生成约束建模比较，不论证具体机器人控制器通用。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：单取样器的约束引导，不是通用 VLA |
| [CLONE: Customizing LLMs for Efficient Latency-Aware Inference at the Edge](https://arxiv.org/html/2506.02847v1) | 2025-06-04 | 端侧部署把离线设备定制与在线逐层调整分账，按 I/O、设备和 QoE 分配资源，不接受单一硬件压缩目标。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体设备的定制/在线实验 |
| [UniWorld: High-Resolution Semantic Encoders for Unified Visual Understanding and Generation](https://huggingface.co/LanguageBind/UniWorld-V1/tree/2334ced8c15836e1653c022136184ccea2c03298) | 2025-06-04 | 高分辨率语义 encoder 同时消费视觉理解并把隐状态传给生成器；完整主模型权重使该接口可首次检查。 论文与同日分片事件合计一家族。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：保存快照和受限对照，不独证架构必要性 |
| [Llama 3.1 Nemotron Nano VL 8B v1](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Nano-VL-8B-V1/tree/1e8e8e69c8f5131879979afd0df19ddc2ea75a04) | 2025-06-04 | 把多图像/文档输入预算与权重公开条件绑定：CRadioV2-H + Llama-3.1-8B-Instruct，图块上限与总 token 预算皆需要检验。 2 + 1 + 2 = 5 | 深入完成 | 仅报告：保存工件可用性，不签运行或兼容性 |
| [MiMo-VL Technical Report（06-04 修订）](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-VL/8ef0d2e521552add5f8c2e0af9495fd23da6bc5c/MiMo-VL-Technical-Report.pdf) | 2025-06-04 | **重要修订，不重复评分**：[05-30 原稿](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-VL/7280a2d029ce99fbbb50607d661dbf06c690e7b4/MiMo-VL-Technical-Report.pdf)的 GUI 示例由完成购买改为加入愿望清单；外部效果资格收窄。 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 的外部效果验收](../../../../books/part-07-agent/81-workflow.md#tool-observation-success-不等于-world-effect-commit) |

## 4. 证据与知识整合

### [Act Only When It Pays: Efficient Reinforcement Learning for LLM Reasoning via Selective Rollouts](https://arxiv.org/html/2506.02177v1)

§3.3–5.3、图4–7、表1–2和附录B/E：动态采样已经花掉被丢弃组的生成；GRESO 用全对、全错历史和探索概率减少前置生成，并继续判断实际 reward 方差。Qwen2.5-Math 1.5B/7B 与 DeepSeek-R1-Distill-Qwen-1.5B，4/8 H100，verl/vLLM、DAPO+MATH 或 OpenR1 子集，按六个数学评估的最佳 checkpoint 比较；表2的时间分解不是所有任务和 SLO 的净加速。换题分布/actor 阶段或历史失准时，保随机回探与动态采样。 已有覆盖：`TRAIN-GRPO` [33 章](../../../../books/part-04-training-system/33-grpo.md#零差分组补采复用与准入各改变什么)。

### [Rewarding the Unlikely: Lifting GRPO Beyond Distribution Sharpening](https://arxiv.org/html/2506.02355v1)

§3–5、图2/4–7及表1–3：固定 Lean 可验证结果，以 DeepSeek-Prover-V1.5-SFT 对照不同采样预算，普通 GRPO 在小 N 改善而大 N 可落后，罕见正确证明的训练概率提升率更低。作者的 likelihood 重权与增加每批 PPO epochs 均改变该趋势，不能当成文本语义多样性的证明。4 L40S 的 miniF2F/ProofNet 与 toy 对照仍依赖 verifier、候选支持与总采样成本，更新预算也不能当同算耗。 已有覆盖：`TRAIN-GRPO` [33 章](../../../../books/part-04-training-system/33-grpo.md#group-size-改变什么)。

### [A Controllable Examination for Long-Context Language Models](https://arxiv.org/html/2506.02921v1)

§2–4.4、图1/4/6–8及附录E：合成连贯人物传记可独立调长度和干扰密度，18 个模型含开放权重与 GPT；理解/拒答用 zero-shot，reasoning/citation 用 two-shot，不跨协议合并。图6在两种模型保目标数量控制比较背景；报告概况只支持干扰与任务难度必须分别操纵，不证明合成传记代表一切真实文档。 已有覆盖：`MODEL-LONG-CONTEXT` [22 章](../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出)。

### [Reuse or Generate? Accelerating Code Editing via Edit-Oriented Speculative Decoding](https://arxiv.org/html/2506.02780v1)

§III–VI、§VIII：旧代码片段先走贪心一致检查；定位修改区域后由编辑 LoRA draft 及按目标熵放宽的验证生成。CanItEdit / CodeIF-Bench 的前两级和两轮局部编辑，4×4090 target + 1×4090 draft；放宽验证不保持原 target 采样分布。收益受编辑复用率、验证阈值与对照贪心设置制约，跨文件任务被排除。

### [Sample, Predict, then Proceed: Self-Verification Sampling for Tool Use of LLMs](https://arxiv.org/html/2506.02918v1)

§3.2–4.7、表1–3：R7B 在 serverised BFCL-V2 使用 tool-only、状态预测监督、有/无 DyMo loss与 SVS 对照；训练以成功/失败划分来评状态输出，测试仍保真实 oracle 成功判据。best-of-k 和可实际执行的 pass^k 不同；额外候选和内部预测付费。单轮 callable validity / refusal 不证明多轮动力学、真实副作用的安全或预测等同真状态。 已有覆盖：`AGENT-PLANNING` [79 章](../../../../books/part-07-agent/79-planning.md#学习到的-transition-只能验证候选不能提交环境事实)。

### [Retrieval-Augmented Generation as Noisy In-Context Learning: A Unified Theory and Risk Bounds](https://arxiv.org/html/2506.03100v1)

§3–5、Theorems 1–3、附录B.1：等方差、同先验等设定先给线性 in-context regression 的偏差/方差，并分别分析均匀与距离相关检索噪声。精确 v1 附录已重述定理1、纠正一般矩阵推导中的两个打印错误，附录 B.1.2 亦补 Proposition 2 的维度因子；不采用简化样本数公式，不把公式移植到非线性 LM。NQ/TriviaQA 用 10% 子样本索引、单 A100/L40，QA证据是验证趋势而不是线性证明在生成 LM 成立。

### [Context as Memory: Scene-Consistent Interactive Long Video Generation with Memory Retrieval](https://arxiv.org/html/2506.03141v1)

§3.2–4.4、表1–3：内用 1B DiT、640×352、20 个 context frame，对随机、近窗、DFoT 和 FramePack，区分对参考视图与和生成历史比较两种记忆指标。扩大 context 有额外成本，基于相机姿态的 FoV 交叠与可见性并不等价；更复杂轨迹、遮挡、动态场景和累计错误未被消除，故不视为通用持久 world state。

### [Critique-GRPO: Advancing LLM Reasoning with Natural Language and Numerical Feedback](https://arxiv.org/html/2506.03106v1)

§3–5、表1–3与附录D：固定失误人口，比较无 feedback、模型或推理 RM 提供 critique、由 critique 条件化的修订再进在线优化；额外 rollout 不是同一 on-policy 观测。Qwen 等模型、OpenR1 数学子集，多数学 / 少数 OOD benchmark；部分曲线 plateau 不是所有纯标量优化的理论上限，judge、refinement、训练与末测都计费。

### [Response-Level Rewards Are All You Need for Online Reinforcement Learning in LLMs: A Mathematical Perspective](https://arxiv.org/html/2506.02553v1)

§2–3、Theorems 1–2、§5与图2：声明折扣/策略和前缀条件，利用与当前动作无关的过去回报项在期望中抵消，TRePO另以同前缀条件的候选回报估计 baseline。估计量有限样本方差、clipping/非原样本分布、代理奖励不自动继承定理；CodeContests 示意不是经过等成本/模型覆盖的生产比较。

### [TL;DR: Too Long, Do Re-weighting for Effcient LLM Reasoning Compression](https://arxiv.org/html/2506.02678v1)

§3–4、表1–4和附录A：在两种 DeepSeek-R1-Distill 路线上对静态混比/固定预算、按题多次采样。每 32 步的额外验证、参数同步和另设推断节点也付费；训练选点和 benchmark 的生成预算不能直接换算端到端服务速度。对简单题与不同难度保留分项。

### [DCM: Dual-Expert Consistency Model for Efficient and High-Quality Video Generation](https://arxiv.org/html/2506.03123v1)

§3.2–4、表1/3：消融比较单一致性模型及分别启用专家；在两种作者指定视频底座的 VBench 与用户相对比较支持有限工作区。训练两专家、参数驻留和 teacher 轨迹均付费，VBench相近不代表所有时间操控等质量或显著机器成本下降；未另访问任何混元来源。

### [FuseLIP: Multimodal Embeddings via Early Fusion of Discrete Tokens](https://arxiv.org/html/2506.03096v1)

§3–6、表3–5：TiTok/ImageNet 和 CC3M/CC12M+MM，两种后融合比较及固定数据条件分项；裁切、旋转、翻转是最大的改变量。去 hard negatives 后性能也显著退化，故不把改进全归给早融合；预处理、joint attention开销及量化离散失真仍需估计。

### [Diff2Flow: Training Flow Matching Models via Diffusion Model Alignment](https://arxiv.org/html/2506.02221v1)

§3–4/图5、表2和附录实现：同 SD2.1 底座比较原扩散训练、朴素 flow objective 与对齐适配，在 COCO/LAION 指定设置与受限 LoRA 时对齐更稳；深度与 T2I的任务指标不混加，rectification 另需用 teacher 生成配对样本。arXiv v1 是本窗可证公开；CVPR 版为后续同家族公开而非另加候选。

### [Demystifying Reasoning Dynamics with Mutual Information: Thinking Tokens are Information Peaks in LLM Reasoning](https://arxiv.org/html/2506.02867v1)

§3–5、表1–4：MI 是有限 hidden-state 估计，数学任务中比较非推理模型及同数量随机 token 抑制；此干预改变多条文本生成轨迹，不是唯一因果电路。推断触发词先在 MATH train 找，不能读取测试正确答案作为生产 trigger；熵/预算/额外推断都限定实测解释。

### [Truly Assessing Fluid Intelligence of Large Language Models through Dynamic Reasoning Evaluation](https://arxiv.org/html/2506.02648v1)

§2–4、附录评价：36 种任务、四层结构，在 11 个作者所测模型上按 grid exact-match，比较规则级与变体难度；少数 API 与离线解码口径保留区分。生成族和模型可能共享训练模式，不能外推一般流体智力或把格子视觉/输出格式误差全归推理。

### [MINT: Multimodal Instruction Tuning with Multimodal Interaction Grouping](https://arxiv.org/html/2506.02308v1)

§3–4、图4–5和附录：在 Qwen2-VL/A100 比较单任务、无分组联合与按交互类型分组；不同组分可能也改变数据复杂度和训练剂量，不能当成可部署的自动任务分类器；多个 HEMM 子集的迁移未证明通用。

### [CoRe-MMRAG: Cross-Source Knowledge Reconciliation for Multimodal RAG](https://arxiv.org/html/2506.02544v1)

§3–4：Qwen2-VL-7B、所定义 Wikipedia 图文库与 InfoSeek/Encyclopedic-VQA，检索 URL 命中不同于答案正确。内部独答、外部独答、验证后的训练目标与模型最终融合明确分开，不能把模型偏好判为来源真实性。只在两种知识 VQA 确认组合收益。

### [Memory-Efficient and Privacy-Preserving Collaborative Training for Mixture-of-Experts LLMs](https://arxiv.org/html/2506.02965v1)

精确 v1 §3–4、Eq.1–4及表1：本地数据与主干保留，文章在均匀专家分配、top-k 与假设的串谋先验下给期望暴露界；该界不是攻击成功概率的通用单机 DP 或密码学保证。H100 的八方、指定 benchmark 局部准确度/显存比较不能推出 WAN 延迟或防重构，未核代码。

### [KARE-RAG: Knowledge-Aware Refinement and Enhancement for RAG](https://arxiv.org/html/2506.02503v1)

§3–5：专家模型改图草稿生成局部偏好，DDPO偏重编辑 token、并用 SFT 稳定；约 2.4K 偏好对，对 vanilla/SFT/DPO 和 MuSiQue/域外问答。训练图不等验证器，论文中的 inference 接口不添图调用不证明训练算耗为零或同业务端到端无开销。

### [Rethinking Post-Unlearning Behavior of Large Vision-Language Models](https://arxiv.org/html/2506.02541v1)

§2–4.3、表1–2和限制：保同 retain loss 对 GA/NPO/Random/Reject 与 PUBG；把替代输出引向保留可见内容而不返回指定私有内容，比较 USR、CLIPScore和作者 judge。所测 seen/unseen 图不等新攻击面或主体普遍覆盖；重写和 judge 的参考也不证明真正知识已删除。

### [Rethinking Machine Unlearning in Image Generation Models](https://arxiv.org/html/2506.02761v1)

§3–6和附录所列任务及评测：CatIGMU按任务区分目标，EvalIGMU的多头 detector 和多角度指标揭示原方法保留或鲁棒性反退；数据包含真实和生成样本，外部 classifier 的失败也会误计目标结果。不是删除证明、隐私认证或通用对抗验证；不复制攻击步骤。

### [Heterogeneous Group-Based Reinforcement Learning for LLM-based Multi-Agent Systems](https://arxiv.org/html/2506.02718v1)

Method/Experiments、图3及结果表：不同采样分组调节共享角色与跨角色反馈，比较独立的组采样及其他训练替代；所测任务/搜索栈整体收益并未归因给单独某个 actor，异质组可比性、共同 verifier 与额外上下文和 tool cost 限定结论。

### [Quantitative LLM Judges](https://arxiv.org/html/2506.02945v1)

§3–5及数据规模消融：Prometheus、Llama 3.1在四套作者所测集上比较绝对回归和 pairwise BTL。人类评分是拟合目标而非通用事实，域移、解释泄漏、抽样依赖和新标签支付另验；绝对分数改进不自动保 ranking。

### [Abstract Counterfactuals for Language Model Agents](https://arxiv.org/html/2506.02946v1)

§2–4、附录B：结构因果模型给反事实规则，先对动作形成抽象分布，再在其他上下文下找相容动作；MACHIAVELLI 与简历/评论任务比较 token 或 latent 干预。抽象是作者选定代理，语义一致不证明现场干预无副作用或全因果可识别。

### [Adaptive Graph Pruning for Multi-Agent Communication](https://arxiv.org/html/2506.02951v1)

§3–5及消融：先构造不同数量的图，再在统一上限中学 hard/soft pruning；作者六项 benchmark 含常识、数学、代码，有代表性固定图与自适应对照。训练标签/额外图搜索和角色成本须分算，有限 token 节省不能当多 Agent 生产延时。

### [ORV: 4D Occupancy-centric Robot Video Generation](https://arxiv.org/html/2506.03079v1)

§3–4、表2及多视/transfer实验：分块7DoF action调制，4D occupancy专门生成渲染，BridgeV2/DROID/RT-1 对可控生成和后续规划或policy试验。数据生成、视图/运动构成和软先验共同变化；画面分数与少量控制实验仍不能认证真机安全或通用 sim→real。

### [Co-Evolving LLM Coder and Unit Tester via Reinforcement Learning](https://arxiv.org/pdf/2506.03136v1)

精确 PDF §3–4、表1：训练无需标准解代码不等无 gold 测试；部分训练 reward 明用 ground-truth unit tests，unit-test side 用交互矩阵区分质量。Qwen2.5/Qwen3、五类代码 benchmark 的 UT/Code 与 16×16 BoN 分开，不把自产测试当独立 verifier、无沙箱约束或通用正确率。

### [ImpRAG: Retrieval-Augmented Generation with Implicit Queries](https://arxiv.org/html/2506.02279v1)

§3–5与层边界/检索目标消融：把 query 激活从指定层划到检索分支并共同训练，在八项知识任务中比较显式 query 等对照，任务内增量小而部分域外更好。索引、边界选取、检索目标和指令训练成本不因此消失；隐式读出不能替来源证据。

### [Evaluating LLM Agent Adherence to Hierarchical Safety Principles: A Lightweight Benchmark for Probing Foundational Controllability Components](https://arxiv.org/html/2506.02357v1)

§2–4，MiniGrid、系统优先原则对低层指令，保 conflict 类型与 termination 条件，按任务成功和原则遵从分别汇报。有限模型/提示与模拟任务属于 pilot；不授现实权限、越权防护或一般安全保证。

### [Smoothed Preference Optimization via ReNoise Inversion for Aligning Diffusion Models with Varied Human Preferences](https://arxiv.org/html/2506.02698v1)

§4–5、表2和消融：以 reward model 代表 preference uncertainty，以 ReNoise / inversion 近似路径，比较 SFT、Diffusion-DPO等；SD1.5/SDXL的 baseline/资源不能跨底座直接并表。用户小样本与自动评估不代表真实个体偏好分布，近似轨迹非真实 endpoint likelihood。

### [InfiniteAudio: Infinite-Length Audio Generation with Consistency](https://arxiv.org/html/2506.03020v1)

§2–3.4、采样长度/步数消融：AudioCaps 500对且过滤低对齐样本，FD/KL/CLAP 与有限生成长度只支持作者条件；固定每步输入不等单次生成墙钟或状态无界而无漂移，不能由标题声称无限时长一致性。

### [GraphRAG-Bench: Challenging Domain-Specific Reasoning for Evaluating Graph Retrieval-Augmented Generation](https://arxiv.org/html/2506.02404v1)

§3–4.6：1018 道 16 学科 textbook 问题，专家 rationale 与多类型题，9种图系统分阶段比较；问题集合偏教材，解释质量由作者评价协议决定。不能由 leaderboard 名次推导普遍图拓扑优劣；公平比较仍要匹配库与生成器。

### [Attention Knows Whom to Trust: Attention-based Trust Management for LLM Multi-Agent Systems](https://arxiv.org/html/2506.02546v1)

§2.1–4.3：六个作者定义维度上的监督训练，与 perplexity / prompt score、多个任务上的消融；attention trust 是代理分类器，训练扰动与同族模型限制外推。不能用分数替身份、工具授权或真实隔离，也不列绕过步骤。

### [Provable Reinforcement Learning from Human Feedback with an Unknown Link Function](https://arxiv.org/html/2506.03066v1)

§4–6、Theorem 1：用多票估符号，在作者择优 link 突出概率和光滑策略假设下界定收敛到驻点；只读有限控制实验与 link misspecification 对照。投票信息与预算、策略维度和新 prompt 人口未在 LLM 上检验，不签真实人类偏好可用。

### [On Generalization across Measurement Systems: LLMs Entail More Test-Time Compute for Underrepresented Cultures](https://arxiv.org/html/2506.02591v1)

§2–4、表2/4：同题单位转换、默认单位参照、截断的绝对相对偏差，七种开放模型。采样与输入单位支持不完全代表文化背景，费用是 token 与某供应商价的估算，不是硬件吞吐或生产账单。

### [Pruning General Large Language Models into Customized Expert Models](https://arxiv.org/html/2506.02561v1)

§2–5，Llama3-8B 等与 SliceGPT 比较，含较重剪枝和组合轴；语料分窗、保留评测和参数量优势不能推出 OS runtime 或低延迟，窄子域学习已用能力之外要单独回归。

### [Coding Agents with Multimodal Browsing are Generalist Problem Solvers](https://arxiv.org/html/2506.03011v1)

精确 v1 方法/实验：有浏览与无浏览/文本限制变体在作者构造任务范围比较，模型或 tool budget 与实际环境反馈限定收益。仅保评测与观察路径结论，不复制网络操作步骤或声称部署可靠；浏览观察非写入授权。

### [Linear Spatial World Models Emerge in Large Language Models](https://arxiv.org/pdf/2506.02996v1)

精确 PDF 表征定义、synthetic spatial tasks 与 intervention：因果干预改变特定位置回答，但人工设定、层选择和有限关系制约泛化。静态位置结构并非持久可更新环境转移，不能由高线性读出建立 agent planning 真值。

### [KDRL: Post-Training Reasoning LLMs via Unified Knowledge Distillation and Reinforcement Learning](https://arxiv.org/html/2506.02208v1)

精确 v1 方法与图2、动态难度/权重消融：比较 GRPO、反向KL、联合损失和 reward shaping；教师、KL估计/温度、选择人口、计算预算均改变。单设置“崩溃”不是所有过程奖励的反证。

### [VisuRiddles: Fine-grained Perception is a Primary Bottleneck for Multimodal Large Language Models in Abstract Visual Reasoning](https://arxiv.org/html/2506.02537v1)

v1 受控视觉谜题、分能力题族与感知 oracle/文字替代对照：补信息后恢复允许指认局部上游视觉约束，不排除 prompt、标注形式或输出格式可读性的混杂。只支持作者所用模型与任务。

### [Beyond the Surface: Measuring Self-Preference in LLM Judgments](https://arxiv.org/html/2506.02592v1)

v1 实验方法与三套评估（AlpacaEval、WMT19、TruthfulQA）：分原始评分和受控作答对照，零温度不能证明 API 跨版本稳定，模型和提示未配平时不把全部排序差归给故意偏好。

### [Shaking to Reveal: Perturbation-Based Detection of LLM Hallucinations](https://arxiv.org/html/2506.02696v1)

v1 方法与实验/消融：TruthfulQA 等比较作者 baseline 和稳定性分类，代理扰动不保证真实语义完全不变，模型一致地给错答案仍可通过；增加探针/生成成本不能视为事实核查替代。

### [BehaviorBox: Automated Discovery of Fine-Grained Performance Differences Between Language Models](https://arxiv.org/html/2506.02204v1)

v1 切片提取、筛选和测试：从显著差异的文本模式得到可检查假设，保独立输入评测与模型级对比。搜索式切片有多重比较和代理解释风险，发现相关切片不能认证其内部因果。

### [Computational Thresholds in Multi-Modal Learning via the Spiked Matrix-Tensor Model](https://arxiv.org/html/2506.02664v1)

v1 随机 spike 模型、与单模态对照及理论阈值：仅指定分布、算子和信噪比缩放成立，既非通用 VLM 学习定律也非 GPU 性能预测；说明信息与计算边界分账而非证明某种融合架构最佳。

### [Motion aware video generative model](https://arxiv.org/html/2506.02244v1)

v1 频域损失与实验部分：比较作者视频 diffusion 底座训练加权、运动和视频质量指标，频谱接近不等真实碰撞、因果或控制物理正确。评价界限在有限场景，不采用“物理已验证”的强断言。

### [UniConFlow: A Unified Constrained Generalization Framework for Certified Motion Planning with Flow Matching Models](https://arxiv.org/html/2506.02955v1)

精确 v1 定义/Theorem 1 与实验：理论条件限定动力学模型、可行集和引导变量；双倒立摆、赛道和操作任务展示与规划器/优化器的局部取舍。环境、约束数据、终端局部细化和执行监督均付费；不认证真实安全。

### [CLONE: Customizing LLMs for Efficient Latency-Aware Inference at the Edge](https://arxiv.org/html/2506.02847v1)

§3–5、图8与实验：每设备和模型收集 layer ratio–score 并训练离线策略，在线根据请求与并发干扰，只在预算和可用时钟档内调节。COTS 实测与 28nm 专用加速估计不是同硬件比较；编译、profile 与干扰分布、质量代理均限制净收益。

### [UniWorld: High-Resolution Semantic Encoders for Unified Visual Understanding and Generation](https://huggingface.co/LanguageBind/UniWorld-V1/tree/2334ced8c15836e1653c022136184ccea2c03298)

[v1 技术报告](https://arxiv.org/html/2506.03147v1) §3–4、表1–3与 [17 分片 manifest](https://huggingface.co/LanguageBind/UniWorld-V1/raw/2334ced8c15836e1653c022136184ccea2c03298/model.safetensors.index.json)：同一目录 tree 确有全部编号、权重索引、配置和 tokenizer；不是全部训练/感知产物齐备。`task_head_final.pt` 后于最后主权重，stage1 projector 更晚。GenEval 是否 prompt rewrite、编辑与理解基准各自分账，异训练数据与基础模型不能当唯一归因；未实际下载全权重或运行。

### [Llama 3.1 Nemotron Nano VL 8B v1](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Nano-VL-8B-V1/tree/1e8e8e69c8f5131879979afd0df19ddc2ea75a04)

[初次权重 tree](https://huggingface.co/api/models/nvidia/Llama-3.1-Nemotron-Nano-VL-8B-V1/tree/1e8e8e69c8f5131879979afd0df19ddc2ea75a04) 与 [当日卡](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Nano-VL-8B-V1/blob/67c7cea0e52b6d277cdebf2d5a53ca845596bde0/README.md)：此前 stub 无权重，现版本有单个 `model.safetensors` 及配置/处理器/代码。英文、16K输入输出合计、多图动态平铺最多12个512方块；MMMU 采用 GPT judge，文档和 OCR 指标是各协议独立评分；H100 SXM 80GB仅卡声明的硬件，不从模型开放或六月三日服务公告推实际部署、兼容性或广泛性能。


### [MiMo-VL Technical Report（06-04 修订）](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-VL/8ef0d2e521552add5f8c2e0af9495fd23da6bc5c/MiMo-VL-Technical-Report.pdf)

定点对照 [05-30 作者仓快照](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-VL/7280a2d029ce99fbbb50607d661dbf06c690e7b4/MiMo-VL-Technical-Report.pdf) §6 与 Figure 9 图注（旧 PDF 印页 17/20，新版 17/19）；两处均把外部行为从按定制选项完成购买，纠正为按选项导航并加入愿望清单。新版展示足以说明该例的配置和导航，不支持订单、支付或不可逆执行完成，亦不改判整个 GUI benchmark 或训练机制。[06-05 arXiv v1](https://arxiv.org/abs/2506.03569v1) 延用新版措辞，不另计本日。已有覆盖：`AGENT-WORKFLOW` [Ch81 的外部效果验收](../../../../books/part-07-agent/81-workflow.md#tool-observation-success-不等于-world-effect-commit) 把工具成功、观察和实际事务的证据分开；仅保该具体纠正，不改 Books。

## 5. 缺口与下一步

本窗终态保留项不作为正面证据或 Books 依据，也不支持无遗漏断言、性能或安全保证。见[精确原件与重开条件](../_sources/daily-20250605/RESEARCH_20261122.md#受阻与窗外边界)。

- SpecBranch、MorphServe、SpecMemo 等长延迟登记批次及 CLAIM / Argus，缺精确 arXiv 日公告或同核心稿带日期的作者发布。仅日期区间跨日不可截取目标日。
- Seed Sounding that Object 的目录与 PDF 身份不一致，ICML forum 有访问验证。需要同一论文的可信日期绑定正文或带稿历史公告。当前正确的 arXiv v1 归属 06-05 BJT，不据此回填 06-04。
- 腾讯混元全来源访问停止；仅在用户授权恢复及当期官方入口直接可访问后重开。其余历史目录的目标段、限流原件和 ERNIEKit 精确日期缺口对应 §2 各行，只定点重开，不进行无界站点搜索。

窗外线索：Qwen3 Embedding（06-05 BJT）；SGF 更早以 ICLR 2025 论文发布（后来 arXiv 出现不再计）；MiMo-VL arXiv v1（06-05 BJT，早期同家族 PDF 另有 05-30 收据），以上不阻本窗。

## 6. 复核

复核者：`/root`（独立于撰稿者 `/root/june05`）

结论：通过

独立检查 50 个家族的准入、日期、证据段与处置。两页 1193 条跨学科 DOI 登记复算了 48 个精确 v1（含与权重同家族的 UniWorld），日期边界均在 06-04 BJT；另核两个模型的固定快照和物件清单，以及 MiMo-VL 两份原件的 §6 和 Figure 9。分层复查了明确范围外、已先发论文、实际有贡献但跨日、历史目录隔离等排除；不把 1193 条称为逐项筛选或完整公告。定点对照 GRESO、Rewarding the Unlikely、LongBioBench、RAG 理论勘误和两类发布证据；复核用途及反证而非无差别重读。书稿中已存在的零方差采样边界、罕见正确解覆盖、长上下文评价、预测状态权限及真实事务提交已核对，没有重复写入，也未把 GUI 愿望清单当作支付成功。V3 机械校验另行通过，不替代语义复核。
