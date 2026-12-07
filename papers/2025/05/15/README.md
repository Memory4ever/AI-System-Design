# Daily Research — 2025-05-15

**规范：** V3
**窗口：** 2025-05-14 ～ 2025-05-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T11:03:37+08:00

## 1. 结论

AlphaEvolve 的关键不是让模型评判自己的代码，而是由人固定可改动范围和外部可执行评价器，让经实际评价的程序谱系成为之后搜索的状态。Ch81 已承载这个机制及独立验收边界。另一项当日明确变化是 Anthropic RSP v2.2 对 ASL-3 安全标准适用威胁范围的修订；这是历史政策的范围声明，不是控制措施已验证有效。

目前列入 27 个材料家族（4 项深入、23 项标准），含独立抽核后补回的三个具体设计对照。Ch18 补清分解不变性的前提，Ch22 补上长窗内单点读取、全局组合和迭代生成的不同压力。源记录另列日期保留项；共用 DOI 快照按条件定位的 969 个 ID 不是本窗首次公开量，也不是候选分母。

## 2. 来源覆盖

逐条查询、原始日期、书稿比较和筛选样本见[本日来源记录](../_sources/daily-20250515/SOURCES.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 站域窄查询及[模型说明 05-14](https://help.openai.com/en/articles/9624314-model-release-notes)，以 05-12 及后续发布为相邻边界。 | 已检查 | 05-14 仅沿用既有模型到 ChatGPT；HealthBench 是 05-12 同家族。 |
| SRC-ANTHROPIC | Research/官网历史记录；[RSP 05-14](https://www.anthropic.com/responsible-scaling-policy?8cf10c94_page=1)追到精确 v2.2 与官方 redline。 | 已检查 | 无；不以历史政策推断现行标准。 |
| SRC-GOOGLE-AI | DeepMind/Google Research 主题站域查 05-12～15、05-14 模型/工具/训练/Agent 事件，核 [DeepMind 原发布](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)和同页的白皮书。 | 受阻 | AlphaEvolve 已审；Google/OpenReview `FDruZlKWUb` 按用户要求隔离，未访问或替代获取。 |
| SRC-META-AI | [Research 索引 05-13～14](https://ai.meta.com/global_search/?page=8)、[FAIR 05-14 公告](https://ai.meta.com/blog/meta-fair-science-new-open-source-releases/)三支。 | 已检查 | UMA/OMol25 与神经比较不收；Adjoint Sampling 当日 [artifact](https://github.com/facebookresearch/adjoint_sampling/commit/889682e210d8207ef27aa1540c8186550ad4e44c)为已公开方法的化学构象实现/基准，不重开四月论文。 |
| SRC-QWEN | [Qwen 旧官网](https://qwenlm.github.io/)当前跳转；站域按模型、训练、长上下文及多模态窄查 05-12～15；[Qwen3 04-29](https://qwenlm.github.io/blog/qwen3/)至 [Embedding 06-05](https://qwenlm.github.io/blog/qwen3-embedding/)为定点的原发布日期。 | 已检查 | 有界官网和站域检索无 05-14 新机制，未以当前官网全站完整作保证。 |
| SRC-DEEPSEEK | [Transparency Center](https://www.deepseek.com/en/transparency/)与官方 API 公告索引的相邻 [03-25 V3-0324](https://api-docs.deepseek.com/news/news250325/)、[05-28 R1-0528](https://api-docs.deepseek.com/news/news250528/)；补检机构 GitHub 同窗模型与系统主题。 | 已检查 | 所核入口无本日事件。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)相邻 05-06/07-11；[变更记录](https://platform.kimi.com/blog/posts/changelog)相邻 05-06/05-20；官方 GitHub 只查当时 Kimi-VL、Kimi-Audio、Moonlight 的窗口提交。 | 已检查 | 这些入口无本窗事件，不作全机构保证。 |
| SRC-TENCENT-HUNYUAN | 用户明确停止该入口与替代路线；本轮未访问、未搜索、未委派。 | 受阻 | 恢复授权或用户提供可审查原件后才重开对应窄段。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)当前可取止于 2025-12-09；[现行发布页](https://docs.z.ai/release-notes/new-released)、GLM-4/CogVideo 官方 GitHub 按窗补检。 | 受阻 | 历史 Research 未复原；CogVideo 分支发现文档/日志小修，不等当天研究覆盖已全部恢复。 |
| SRC-BYTEDANCE-SEED | [源目录](https://seed.bytedance.com/en/public_papers)、[模型目录](https://seed.bytedance.com/en/seed_model_portfolio) 05-13 Seed1.5-VL 与 [Frontier Research](https://seed.bytedance.com/en/blog_list/frontier-research) 04-17/05-28 为相邻原文；检查 [UI-TARS 默认分支本窗提交](https://api.github.com/repos/bytedance/UI-TARS/commits?since=2025-05-13T16%3A00%3A00Z&until=2025-05-14T15%3A59%3A59Z&per_page=100)。 | 已检查 | 默认分支本窗为空；具名相邻提交为北京时间 05-15、只改说明文字，不是本窗运行契约。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)转到近况页；[官方 ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)时间窗无提交，下段 4.5/ERNIEKit 官方历史为 06 月。 | 受阻 | 旧五月博客目录无可访问回放；定点官方 GitHub/站域无窗内机制，不等原大全覆盖。 |
| SRC-XIAOMI-MIMO | [官网 Paper 07–08](https://mimo.xiaomi.com/)界于语言报告 05-12、MiMo-VL 06-04；[MiMo README](https://github.com/XiaomiMiMo/MiMo)语言模型下个版本为 05-30。 | 已检查 | 停于这几个相邻原始机制事件，无本窗同系列入选。 |
| SRC-MINIMAX | [国际](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)、[Agent Tech Blog](https://code.minimax.io/docs/techblog)与官方 GitHub 相关目录；核同窗 MiniMax-01、MCP 两 repo，无目标日提交。 | 受阻 | 可取博客历史不完备，未发现需要正文的 05-14 事件，不代表历史索引完整。 |
| SRC-ARXIV | 官方 12 类相关月目录全页 cursor 已留、DOI 日期导航、精确题摘与 [日期证据](../_sources/daily-20250515/SOURCES.md#arxiv-定位与日期门)；官方 catchup 旧日 HTTP 400。 | 受阻 | 9 个具名跨日案件隔离；恢复官方日公告/作者原稿前不能确认这部分归属。 |
| 表外：[VACE / Wan2.1](https://github.com/ali-vilab/VACE) | 05-14 正式权重 + upstream [实现提交](https://github.com/Wan-Video/Wan2.1/commit/18d53feb7ae946a4661e582a24551090dfd123fd)与同日 size 修正；3 月论文和 1.3B preview 不重算。 | 已检查 | 只采用上游实际实现分支，不证明通用或实机。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) | 2025-05-14 | 从单次/单函数建议转为执行评价驱动、持久候选池选择的多组件程序搜索；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：AGENT-WORKFLOW [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Anthropic RSP v2.2](https://www-cdn.anthropic.com/872c653b2d0501d6ab44cf87f43e1dc4853e4d37.pdf) | 2025-05-14 | 重要修订：调整 ASL-3 内部人威胁范围；不重复评分 | 深入完成 | 仅报告：版本政策范围，不新增通用防护机制 |
| [Wan2.1 VACE upstream artifact](https://github.com/Wan-Video/Wan2.1/commit/18d53feb7ae946a4661e582a24551090dfd123fd) | 2025-05-14 | 发布在 upstream 将 VACE 控制条件与同 rank 主序列配对切分的独立分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：新实现路径，不重复评分已公开原论文机制 |
| [Making Small Language Models Efficient Reasoners](https://arxiv.org/html/2505.07961v1) | 2025-05-14 | 把长度压力变成条件化训练偏好而不只在推理强制截断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：多档 reward 是有限数学设置的实现选择，不改现有训练预算与验证职责 |
| [FalseReject](https://arxiv.org/html/2505.08054v1#S4) | 2025-05-14 | 把 benign 过度拒绝和已定义的安全边界分开测，保留安全的部分回应作为中间状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测数据、模型及 judge 的度量证据，不授普遍安全 |
| [Fused3S](https://arxiv.org/html/2505.08098v1) | 2025-05-14 | 稀疏执行改为同时保 Tensor Core tile 利用与三阶段融合；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Putting It All into Context](https://arxiv.org/html/2505.08120v1) | 2025-05-14 | 用完整 repo context 与分步检索/Agent scaffold 比较，暴露输入覆盖可替代的执行复杂度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-CONTEXT [Ch75](../../../../books/part-07-agent/75-context.md) |
| [Lost in Transmission](https://arxiv.org/html/2505.08140v1) | 2025-05-14 | 将窗口内全局推理困难分解成前缀摘要、点取 token 与迭代步之间的形式通信取舍；3 + 2 + 2 = 7 | 深入完成 | 整合：MODEL-LONG-CONTEXT [Ch22](../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同) |
| [Fast Text-to-Audio Generation with Adversarial Post-Training](https://arxiv.org/html/2505.08175v1) | 2025-05-14 | 以非教师蒸馏的对抗式 flow 后训练减少采样步，并保 prompt 对齐控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成质量折中与具体音频后训练设置相关，未给出通用采样边界修正 |
| [CLTP](https://arxiv.org/html/2505.08194v1) | 2025-05-14 | 接触三维几何和接触语义用冻结视语共享空间对齐，不只描述表面材质；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限表征分类证据，不推真实闭环或通用新对齐规则 |
| [A Head to Predict and a Head to Question](https://arxiv.org/html/2505.08200v1) | 2025-05-14 | 用受监督的 claim级 attention/probability 模块与无监督代理作分辨对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模型标签下的排序证据，不是校准或真值 |
| [Training Strategies for Efficient Embodied Reasoning](https://arxiv.org/html/2505.08243v1) | 2025-05-14 | 对照区分显式中间监督、动作端实际读取和推理生成的收益；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的受限直接 policy/慢推理折中；具体训练对照仅报告 |
| [Identifying Memorization of Diffusion Models through p-Laplace Analysis](https://arxiv.org/pdf/2505.08246v1) | 2025-05-14 | 以生成模型 score 的局部几何提供独立于生成质量的记忆倾向诊断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限防御诊断，不判单项训练集成员、不作抽取或保证隐私 |
| [On the Geometry of Semantics in Next-token Prediction](https://arxiv.org/html/2505.08348v1) | 2025-05-14 | 用可检验的上下文/后继词结构解释何时出现低秩语义几何；2 + 2 + 2 = 6 | 标准完成 | 仅报告：宽秩、长训练及部分平方损失的假设不支撑通用 Transformer 知识改写 |
| [VCRBench](https://arxiv.org/html/2505.08455v1) | 2025-05-14 | 将视频问答改为打乱后复原程序步骤，隔离一类预写选项线索；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Judging the Judges for Charts](https://arxiv.org/html/2505.08468v1) | 2025-05-14 | 对多模态图表 judge 量化位置与长度偏向，分开格式、同意率与偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部协议与选择过滤，不能给图表评价签质量保证 |
| [Learning Advanced Self-Attention for Linear Transformers](https://arxiv.org/html/2505.08516v1) | 2025-05-14 | 用定阶奇异域图滤波替换仅一阶的低秩线性 attention 混合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 LRA/时序分类上的算子设计替代，不更换通用 causal attention |
| [Trajectory-Guided Adaptive Token Selection](https://arxiv.org/html/2505.08561v1) | 2025-05-14 | 从固定管状 mask 转为联合学习、关注运动的可见 token 选取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部视频 MAE 的计算/表示取舍，不替代一般重建和抽样判断 |
| [Automatic Task Detection and Heterogeneous LLM Speculative Decoding](https://arxiv.org/html/2505.08600v1) | 2025-05-14 | 从共享 draft 转为按提示路由到任务 draft，换取受测分布上的接受收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测效果不能确定多模型驻留/分类收益的通用边界，也未改变 verifier 权限 |
| [OpenThinkIMG](https://arxiv.org/html/2505.08617v1) | 2025-05-14 | 从静态示范转向真实视觉工具返回进入状态的交互式后训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限图表与给定工具集的训练对照，不推工具最优策略 |
| [TRAIL](https://arxiv.org/html/2505.08638v1) | 2025-05-14 | 从终任务分数转向人工标注轨迹位置/故障类型的定位评价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-TRACE [Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md) |
| [NavDP](https://arxiv.org/html/2505.08712v1) | 2025-05-14 | 以模拟全局状态训练路线与风险评估，但部署端两支只读局部观测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部导航的特权监督与学习排序，不能代替独立 controller/safety envelope |
| [Probability Consistency in Large Language Models](https://arxiv.org/html/2505.08739v1) | 2025-05-14 | 固定联合分布的分解等价不等于按各顺序训练后学到同一分布；2 + 2 + 2 = 6 | 深入完成 | 整合：MODEL-DECODER-ONLY [Ch18](../../../../books/part-02-model/18-decoder-only.md#causal-language-modeling) |
| [Aya Vision 机制报告](https://arxiv.org/html/2505.08751v1) | 2025-05-14 | 在既有合并方法上新增权重比例扫描和与纯文本混训的对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：新增有限对照，三月已公开的机制和模型不重计 |
| [Decoupled Multimodal Prototypes for Visual Recognition with Missing Modalities](https://arxiv.org/html/2505.08283v1) | 2025-05-14 | 同基座下分离缺模态条件的分类原型与共享原型，验证输出头而不只输入 prompt；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已知缺失模式的闭集分类对照 |
| [From Seeing to Doing: Bridging Reasoning and Decision for Robotic Manipulation](https://arxiv.org/html/2505.08548v1) | 2025-05-14 | 以视觉动作轨迹反推指令作为额外对齐监督，区分坐标生成与可执行规划；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部点预测消融未隔离实机收益 |
| [Scaling Context, Not Parameters](https://arxiv.org/html/2505.08651v1) | 2025-05-14 | 记录长窗训练后的端点回读反退、短序列补训及 RoPE 数值路径故障；2 + 2 + 2 = 6 | 标准完成 | 仅报告：既有模型的新增可核书面边界，非 512K 新发版 |

## 4. 证据与知识整合

### [AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)

5 月 14 日博客与同页链接的[原始白皮书](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/AlphaEvolve.pdf) §2.1–2.5、Fig. 2：人给约束、可编辑块、初始实现与自动评价函数；生成 diff 由实际评价后产生谱系、分数及未来采样依据。便宜的评价阶段可淘汰明显不合格的候选，但评价器的覆盖决定搜索优化的真实目标；复用参与搜索的指标不等于持出验收，也不让模型获得部署权限。博客的 Borg 和 Gemini kernel 是作者局部部署/测试报告，不采用跨硬件和全工作负载速度，未复现实现或评估。Ch81「Evaluator-driven Search」已有同一案例、候选谱系和晋升、评价级联、独立 holdout 及部署权限，故不重复写入。

### [Anthropic RSP v2.2](https://www-cdn.anthropic.com/872c653b2d0501d6ab44cf87f43e1dc4853e4d37.pdf)

精确 v2.2 §4.2 fn11 与 changelog 第 19 页、[正式对照](https://www-cdn.anthropic.com/files/4zrzovbb/website/ee775bdcf76b2e2af32d658c934f460383d07c46.pdf) p13/p23：旧版明确排除的是「高度复杂且受国家操纵的内部人员」，新文本明确排除具复杂能力或受国家操纵的内部人员；基本内部风险仍是控制范围。版本更新影响组织可以宣称何种覆盖，而不是控制生效的实证。Ch72 已要求把观察/访问权限与威胁等级绑定到安全主张；仅留本版历史的防御治理差额，不采用为一般设计证明。

### [Wan2.1 VACE upstream artifact](https://github.com/Wan-Video/Wan2.1/commit/18d53feb7ae946a4661e582a24551090dfd123fd)

精确 commit `18d53feb` 的 `wan/distributed/xdit_context_parallel.py`：VACE 在独立控制分支嵌入和 padding 条件序列，按共享 sequence-parallel world size/rank 取对应本地片，执行 VACE block 生出逐层 hints；主 block 将 hints 与 `context_scale` 作为本分支输入。此处采用新增 upstream 实现责任：原论文/preview 已公开概念，05-14 不是生成范式首公开。同日 [尺寸修正](https://github.com/Wan-Video/Wan2.1/commit/c709fcf0e7771e0b7f5e7a72d486b5358dc6e722)同一 artifact。未验证运行、通信实现正确性、端到端速度或控制质量，不能替换 Ch24 的通用条件生成和发布边界。

### [Making Small Language Models Efficient Reasoners](https://arxiv.org/html/2505.07961v1)

exact v1 §5 Eq. (1)、§6.1 Table 2、§6.2 Figs. 8–9。先作正确性/格式奖励的 warmup 再训练，每档 prompt 触发独立长度软惩罚；一般较宽预算允许更高准确率，不能把更短的输出都当无损改写。Table 2 同一 Qwen2.5-Math-7B（4k），MATH500 的 plain RL/加惩罚为 70%/71.2% 和均长约 672/405 tokens；作者 §6.1 叙述称 DeepSeek-7B，同系列表行标为 1.5B，不混算。多档设置在 1.5B/7B 数学蒸馏模型、2048/4096 上限与四个数学集；不同训练阶段及总成本不等价。测试 SLO、实际推理精度和生产批量并发未披露；不据词数外推出端到端节省。Ch33 已分开探测训练预算、正确性 verifier 和短答质量，实验中的三档权重/提示是报告级的局部分支。

### [FalseReject](https://arxiv.org/html/2505.08054v1#S4)

exact v1 §4–5 Fig. 3/Table 2：安全的部分回应与完全拒绝、完全回应不等价；以 independently labeled benign 请求检查过拒，再用另外的固定安全评估检查防护。Figure 3 的 29 模型 benign 表现不等价于有害输入控制。表 2 的同尺寸 Qwen2.5 一些 benign 指标改善，但通用能力指标也存在局部下降（例如某 reasoning SFT 对照从 76.10 到 75.10）；只保配对报告思路和受测设置，不采用样本生成办法、绕过说明或训练安全结论。Ch66 的评价统计责任不由一组新数据代替。

### [Fused3S](https://arxiv.org/html/2505.08098v1)

exact v1 §3、§4.1–4.4/Figs. 5–8：输入稀疏边分为适配 Tensor Core 的 row window/tiles，按 row window 在单 kernel 完成 SDDMM、softmax 和 SpMM，减少全局中间写回；重排的负载收益依赖分块数分布，少数极大 window 时常不能解决尾部负载。§4.4 只证实 10 层 Graph Transformer、5 个单图和 5 个批图数据集、维度 64/128/256，在 H100 对 DF-GNN-hyper 几何均值 1.05×，对 DGL 5.36×，不能混成通用推理服务值。精度混合运行不是全对照统一；语言模型输入输出长度、并发和 SLO 不适用该实验。Ch49「融合范围与调度粒度都受真实资源约束」已有稀疏数据流 layout/遍历与少中间量的约束，以及局部收益不能代签全模型；这里保留该具体稀疏 attention kernel 原证，不重写通用原则。

### [Putting It All into Context](https://arxiv.org/html/2505.08120v1)

exact v1 §3.2、Fig. 3、§4/Table 1：仓库能放下时直接构建上下文，否则粗排并删减测试/注释/文档/非目标语言后按预算装入；因此是可用代码视图，不是完整真实环境。SWE-Bench-Verified 与 2M 窗口下作者称输入覆盖由 21.2% 至 85.0%；同 Gemini-1.5-Pro 的单调用 DirectSolve 38.0% pass@1，对适配后 Agentless 32.0%，未适配版本 11.0% 不是公平的主要对照。换 Claude 的交互路径存在较强结果，不比较为单一干预；预处理可能遗漏测试与环境条件、长前缀有成本，批量并发/SLO/硬件不由结果给出。Ch75「Coding Agent 的工作集目标是 Action 前事实充分」已有完整工作集时直接拼接、依赖缺失时定点检索及独立测试验收；不从有限任务作品批准自主修改或任意仓库可用。

### [Lost in Transmission](https://arxiv.org/html/2505.08140v1)

exact v1 §2 Def.1、§3 Thms. 1–3/7 与 §4 Figs. 3–4：任意前后缀切分，后缀可得有限位的前缀摘要和至多 `b` 个前缀 token。选择器只能依据后缀、切分及各候选自身的值和位置独立标记；超过 `b` 时，任取 `b` 个都必须能解。Index 可定点读取，Reachability 的跨边组合需要更大的最坏情形单步通信。定长二进制输入上的 BAPO‑CoT 构造使用扩展的暂存符号和追加的计算状态，常量单步通信不限制总生成步数，也不保证净延迟较低。受限定任务上，作者比较 GPT/Claude/Gemini 三家族，每个长度/设置 100 i.i.d. 实例；给 250 词的软 CoT 预算，一些 hard 任务小规模改善、较大 n 仍退化。任务的 n 不必等于 tokenizer 后的长度；实验不是实际模型/硬件带宽测量，也不证明根因。Ch22 将单点定位与全局组合的验收分开，并要求随实际生成预算复测。

### [Fast Text-to-Audio Generation with Adversarial Post-Training](https://arxiv.org/html/2505.08175v1)

exact v1 §2.2–2.5、§3.1–3.7/Table 1：对 rectified-flow 生成器加相对真实度的对抗学习，判别器还区分匹配/不匹配文本，少步推理不依赖教师生成的蒸馏目标。相同 8 步的作者 RF 对照，ARC 将 CLAP 0.23→0.27，移除 contrastive 项降到 0.20；听测中 ARC 多样性好但对提示遵循略弱，不能将各质量轴都称为改善。其绝对耗时还受 0.34B（原 1.06B）DiT、编译、VAE 与精度/设备约束影响；音频是最长 11.89s 的 44.1 kHz 立体声效果/循环，训练为 Freesound、8 H100、每方案 100k steps、batch 256。移动端单列动态 INT8、Arm/runtime；发布的数值不自动推出其他媒体及生产延迟。Ch24 的普遍生成路径并未因这组局部质量可达性被推翻。

### [CLTP](https://arxiv.org/html/2505.08194v1)

exact v1 §§3–5、Tables 1–2：把 3D 触觉点云与冻结 CLIP 图像和语言表征对齐，标签来自接触高度、位置、形状等离散化元数据，不是只有纹理。在零样本分类的形状一列，无图像分支 52.6%、三模态 70.1%；深度已在 96.5%/98.3%，收益不统一。真实 GelStereo/GelSight Mini 的结果用冻结 encoder 外训练 MLP，不能混作零样本，也不是动作成功率或力控界。Ch23 的共同表征原则不上升为触觉表示任意迁移。

### [A Head to Predict and a Head to Question](https://arxiv.org/html/2505.08200v1)

exact v1 §§3–5、Tables 1/3/4：在给定生成 checkpoint 上用 attention 和词元概率，得到经 supervision 的 claim风险排序；GPT‑4o 自动分解/判标不是人工真值。Mistral-7B 的英文传记 in-domain PR-AUC 0.66、Factoscope 0.61、CCP 0.50；landmark 的 SAPLMA 0.53 仍高于该 head 0.34，不继承正文“最强接近”的笼统说法。跨语言对照是 Gemma 2 9B 的传记，另一个 checkpoint/标签域；不能解释为跨领域的概率校准、可靠事实审计或线上延迟改善。Ch66 只保留归一评价、标签和代理指标分责；附加 head 本身是有限替代。

### [Training Strategies for Efficient Embodied Reasoning](https://arxiv.org/html/2505.08243v1)

exact v1 §4–6、§9、Appendix A Tables 1–2：在训练中以 reasoning dropout 让 action head 见到有/无标注中间态，测试可不生成可读中间串；另以 reasoning pretrain 和只增匿名 thinking token 区分表示与计算量。LIBERO-90 三种变体平均标准 VLA 67.4%、dropout 76.4%、full ECoT 76.6%；Bridge 真实机器人相应 50.5%、60.4%、77.5%，不要用模拟几乎等价推出真机也等价。同示教与相近资源的对照显示中间 supervision/消费可有收益，却未证明文本忠实或通用表达性瓶颈；专门推理标注仍付费。Ch26「通用语言推理不是每次低层动作调用的必经接口」已承载直接 policy 换时限与开放泛化、保真实闭环/回退的取舍；dropout 训练是局部补充证据，不把模拟结果当部署安全。

### [Identifying Memorization of Diffusion Models through p-Laplace Analysis](https://arxiv.org/pdf/2505.08246v1)

exact v1 PDF §§3–4，Fig. 1 与 Fig. 3：模型估计的 score 可作为防御性的局部概率几何信号；二维 GMM 中有 oracle，方向对比幅值更稳、不同估计族方差不同。Stable Diffusion 1.4 只作已知正/负条件各 100 次的受控诊断分布比较，并非 200 个独立 prompt、未知数据的成员验证或已定阈值。只留 aggregate 数据治理证据，不保留输入样例、估计步骤、敏感数据恢复途径或通用检出率；不足取代 TRAIN-DATA 的 provenance 与隐私审计。

### [On the Geometry of Semantics in Next-token Prediction](https://arxiv.org/html/2505.08348v1)

exact v1 §3–5、§6：上下文与允许的后继词形成支持矩阵，中心化后的主要奇异方向可在无约束双线性 feature 框架中解释词和上下文分类几何。学习速度排序的分析使用局部平方损失；不能补成真实交叉熵动力学证明。以 1,000 词、10,000 个筛选上下文的 TinyStories/WikiText-2 检验，GPT-2 的 50,000 个 11-token OpenWebText 片段属于相关性观测，理论 `d≥V` 与普遍 Transformer 维数不匹配，作者也标明表达能力、训练持续时间和架构桥接限制。留报告作为 WORLDVIEW-REPRESENTATION 受限解释，不用它宣称模型显式算 SVD 或词义可辨认。

### [VCRBench](https://arxiv.org/html/2505.08455v1)

exact v1 §3.1–3.2、§4 Table 1、§5 Tables 2–4。365 个日常程序，3–7 步、12 类；将程序片段按打乱顺序剪辑，恢复原顺序，分别计算整题准确与单位置准确，移除现成的自然语言选择答案，但数字序列、常识顺序与局部线索仍可能有用。v1 按模型各自推荐输入协议；同一 Qwen2.5-VL-Instruct 72B、1 fps，Table 2 的原协议整题 29.0，先识别并对片段文字描述排序 49.9；再给推理阶段视频为 46.6（Table 3）。改变分解和额外识别所用调用预算，不把差额唯一归因去掉视觉信息；没有严格语言先验清除，亦不是通用因果识别，服务配置未披露。Ch66 视频 QA 限制已把问题/转写/静帧与时序打乱作为不同消融，且不让任务表现代签因果或时间能力；这里只保留特定排序协议证据。

### [Judging the Judges for Charts](https://arxiv.org/html/2505.08468v1)

exact v1 §3、§4.3–4.6 Tables 2–3：13 个小型开源 LVLM 当图表 judge，偏差对比分别重排答案位置或检查长度倾向。达到基础格式门槛才进入 Table 3；LLaVA-Critic-7B 格式 99.7% 仍有 76.4 的长度偏向指标（低较好）。人评只抽两数据集、两答题模型的 100 个响应和 2 位标注人；与参考 judge 更一致不等于跨图型总体正确。Ch66 不由局部偏差排名或格式授权模型 judge 的可靠性。

### [Learning Advanced Self-Attention for Linear Transformers](https://arxiv.org/html/2505.08516v1)

exact v1 §3.2–3.5、§4.2–4.4 Tables 2/5：用可学习奇异向量与定阶多项式图滤波调节可通过的分量，目标是在固定特征维和阶数下维持对序列长度的线性复杂度，不只是增加 token。LRA 的 2 层模型、128 hidden、2 heads、单 RTX3090 24 GB，长度 1–4k，Table 5 的 Text 训练计时比 dense 较低，但 Retrieval 比一些同类线性替代反而更慢/占显存更多。滤波、正交正则与任务超参增益不能泛化为 causal Decode，未核 LLM serving、并发、硬件迁移或实现；相对 Ch14 不改原 attention 语义，只报告参数化分支。

### [Trajectory-Guided Adaptive Token Selection](https://arxiv.org/html/2505.08561v1)

exact v1 §§3–4.2 Tables 1–3：用 trajectory-aware token sampler 和 PPO 学习留输入视频的哪些 token，MAE 原重建目标不变；用可训练 sampler 的额外工作换可见 token 信息密度。作者小规模训练 8 A100、400 epochs、batch 32，K400/SSv2 约 15% train 子集加各自原 validation；0.95 mask 的 SSv2 fine-tune top-1 40.25，对两 baseline 37.24/38.38。HMDB51 在 0.85 的一项 top-5 反退，固定预算下不推广到所有动作或视频生成；较少视觉 token 不等 PPO、采样和全训练资源都降低。TRAIN-PRETRAINING 保留该范围的局部替代。

### [Automatic Task Detection and Heterogeneous LLM Speculative Decoding](https://arxiv.org/html/2505.08600v1)

exact v1 §2、§3.3 Tables 1–2。线上提示分类把提示路由到按任务数据训练的 68M draft，仍由同一 target 验证；降本来自更多可提交候选，不是跳过合法的 target 检查。Table 1 在 `γ=9` 问答同测试集合比较 unary/TaskSpec：接受率 0.33/0.45、相对该文 baseline 的 speedup 2.05/2.53；不是线上 p95 或同总驻留的对照。所有 specialist 权重、训练数据标签、路由回退和分类开销应按实际任务混合负担计费；文中分类器独立平均时间不可证实生产总延迟下降。服务 batch/并发尾延迟与公平显存预算未披露。Ch48 已要求请求分布扰动、接受进度与真实 E2E 分验；本次不从有限任务实验新增通用路由规则。

### [OpenThinkIMG](https://arxiv.org/html/2505.08617v1)

exact v1 §2.3、§4.2–4.5 Figs. 2–3：工具执行后返回的视觉观察进入下一步状态，不是仅监督一条固定工具轨迹；对照使用 Qwen2-VL-2B，ChartGemma 1,000 条作者测试，§4.3 正文 SFT 45.67%、text-only RL 51.63%、完整 59.39%。该差额不是摘要所称 SFT +28.83；只采正文同基底值。工具调用在训练后期较少、生成变长，两部分应分开计费，不是已证生产净省或策略最优；受任务、工具与 reward/训练预算支持。Ch78 的执行、真实观察与授权仍独立，论文不授行动安全或多任务工具收益。

### [TRAIL](https://arxiv.org/html/2505.08638v1)

exact v1 §3–4、§5/Table 1：148 条 GAIA/SWE-Bench-Lite Agent 轨迹，定义 span ID、错误类别、证据与影响，专家逐 span 标注，另 63 条复核；841 个标注错误受这批任务及 harness 影响。Gemini 2.5 Pro joint accuracy 在 GAIA 18%、SWE split 5%；要求同时命中类别和位置，不是 Agent 任务完成率，也不识别干预后是否会避免故障。长 trace 大于模型上下文、类别少样本及两 split 的架构/运行设置不同限制横比。Ch69「Trace 需要行为 Taxonomy」及后续把 occurrence、type、engineering issue 和原 evidence 分开，不让分类分数证实根因；已承载拟采用命题。

### [NavDP](https://arxiv.org/html/2505.08712v1)

exact v1 §§3–5、Fig. 4 与附录推理/benchmark：模拟的全局地图帮助制备规划/负轨迹，部署时扩散头按局部 RGB-D 与目标提议轨迹；critic 用局部观察与候选轨迹挑选，不拥有模拟全局真值或实车安全权。用特定室内、室外、机器人和传感器结果验局部迁移；实机每种机器人 20 episodes，不等全新形态及任意极端场景。Fig. 4 的场景混入试验是真实 50%→80% 与 real-to-sim 45%→65%，不是一项总体 zero-shot 或普遍 30% 提升；更高混入比例还有稍降。保留独立感知回路及控制/急停，不把 learned risk ranking 当约束证明。

### [Probability Consistency in Large Language Models](https://arxiv.org/html/2505.08739v1)

exact v1 §2、§3.1 Table 2、附录 D：对同一 joint，排列后乘各条件概率仍是同一 joint，固定 token identity/规范化长度时 perplexity 等价；比较分别拟合的模型不满足同一 joint 的前提。实证是 GPT-2 124M/355M/774M、三初始化、固定 1024-token 窗和 BOS 的神经科学文献训练，9,413 条 validation sequences，正反 order 高相关仍有系统差；固定置换模型偏差更大。该语料内容不进入 AI for Science 研究，论文贡献是评价协议和建模边界。不能从 attention 熵与偏差共现作单一因果归因，也不能据一次语料比较得出普遍最优训练顺序。该项因纠正「条件分解的数学性质」与「重新拟合的模型行为」混用而定点深入；Ch18「Causal language modeling」将差异接到概率分解、shifted target 和因果可见性的论证中，已独立写后核对。

### [Aya Vision 机制报告](https://arxiv.org/html/2505.08751v1)

[3 月 4 日作者技术文章](https://huggingface.co/blog/aya-vision#multimodal-model-merging)已公开基础文本与调优视觉语言模型的合并及一组设置下的效果。5 月 v1 §7.1–7.2 Figs. 9–10 的增量是 8B、7 语种中扫权重比例，并把 0/10/30% 纯文本 SFT 与纯多模态 SFT 后再合并对照；视觉 encoder/连接层不参与文本 backbone 权重插值。结果支持某些既定 checkpoint 的后配比替代，未证明 32B 有同级消融、任意 checkpoint 能混合、或整个模型不需训练；只保留新公开对照，不重计既有发布。

### [Decoupled Multimodal Prototypes for Visual Recognition with Missing Modalities](https://arxiv.org/html/2505.08283v1)

exact v1 §§2.3–3.4 Table 3、Figs. 6–7：固定 DCP 路径，比较共享与按可用模态解耦的类别原型；MM‑IMDb 的消融及模拟缺失率、多个缺失掩码种子说明不仅能改输入提示，也能显式改变分类打分接口。证据限所测的已知缺失模式和闭集标签，不支持未见传感器故障、开放生成或置信校准，不改 Ch23。

### [From Seeing to Doing: Bridging Reasoning and Decision for Robotic Manipulation](https://arxiv.org/html/2505.08548v1)

exact v1 §3、Table 3/Fig. 7：从带点/轨迹的视觉结果反向构造指令作为对齐监督，再将视觉提案交给已有深度或轨迹执行模块。无对齐消融与完整方法的 VABench Point 测的是受限定位；真实 xArm 6 的比较没有同样隔离反向训练，定位或轨迹也不能给控制器授权。只保留监督接口及验证分工，不把局部实机试验写成通用具身能力。

### [Scaling Context, Not Parameters](https://arxiv.org/html/2505.08651v1)

exact v1 §§3、4.2、5：作者记录先拉长训练序列但有效读出没有随目标增长，加大 RoPE 参数后又损失序列端点召回；短序列继续训练恢复部分端点，另在检测到远位置的 BF16 RoPE 精度问题后仅将相关位置计算调整为 FP32。阶段和超参不全配对，不能单独归因每项收益，也不证明 512K 等效于短信号内的准确率。模型和部署早已公开；早期作者卡/仓库和可见讲座摘要未给这组细节，只评价本窗可核的书面故障证据，不声称没有更早口头披露。Ch13 的数值和位置回归原则不变。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- `SRC-TENCENT-HUNYUAN` 和 `FDruZlKWUb` 按用户指示不查；须重新授权或提供可查原件后定点重开，不据此写零命中。
- 9 个 DOI 日期夹界跨日，见[日期表](../_sources/daily-20250515/SOURCES.md#arxiv-定位与日期门)。旧日 catchup 不提供原记录；逐篇取得旧公告片段或可靠定日的作者原稿才重开归属。OAI datestamp/SciRate 只导航，不评分。
- Z.ai、ERNIE、MiniMax 官方历史目录未完整恢复；当前网页截断、旧站迁移不等于未发布。取得相应机构目标日的官方索引、公告原文或可核原版快照才定点重开。

## 6. 复核

复核者：`/root/audit_may15`（独立日级、改判回读及 Books 写后复核）；`/root`（分批准入与证据核验）
结论：通过

复核了 27 个候选的日期、原证与处置，按主题和理由抽查范围外材料、局部基准、重复发表及原仓库变更，并定点核对具名安全、修订及反证信号。纠正 InfoPO 首公开、UI-TARS 相邻日和 Aya 增量口径；按证据补回 DPL、FSD、MegaBeam，明确 BAPO 的选择约束。回读 Ch18、Ch22 两处写入及上下文；V3 和限定文件空白检查通过。未将 969 个原始导航 ID 或不可访问原件计入复核量。
