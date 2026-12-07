# Daily Research — 2024-12-21

**规范：** V3
**窗口：** 2024-12-20 ～ 2024-12-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:52:00+08:00

## 1. 结论

今天最有用的证据来自三个分离：**通信并发不等于互不干扰**，ConCCL 把部分通信搬到 DMA 后的改善仍受内存和规约路径约束；**KV 仍驻留不等于每步都读取**，HashAttention 对每步选择读取对象，DynamicKV 则真正按层减少保留；**接受长输入不等于能推理长任务**，LongBench v2 把任务与长度分桶，但不能用不同模型间的差距推导 test-time compute 的纯因果收益。流式视频表示、图像分级生成和多模态参数分工则显示，改变执行粒度与改变建模分解是两个不同设计选择。

在有界主题入口中保留 27 个唯一家族，均完成标准或深入证据审阅；现有章节已经覆盖关键可迁移结论的材料标为已有覆盖，其余保留于报告，不将作者局部对照写成生产保证。外部目录、首公开疑点及暂停边界见 §5；没有按原 arXiv 宽页数量设候选配额。[取舍和原始入口](../_sources/daily-20241221/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 12-20 相邻条目、[技术发布](https://openai.com/index/deliberative-alignment/)、[同期 o1 System Card](https://openai.com/index/openai-o1-system-card/)、[Day 11](https://www.youtube.com/watch?v=g_qxoznfa7E)与 macOS 公告；用 Day 12 原首播排除跨日。 | 已检查 | 本窗公开专门的研究证据；不把同家族模型发布、文章和 arXiv 相加。 |
| SRC-ANTHROPIC | [研究入口](https://www.anthropic.com/research)、[同期 Agent 正文回放](https://web.archive.org/web/20241219183148/https://www.anthropic.com/research/building-effective-agents)及[稍后新闻回放](https://web.archive.org/web/20241221164515/https://www.anthropic.com/news)，检查可见相邻研究和工程条目。 | 已检查 | 只对可见研究/工程切片；时钟字段见发现记录。 |
| SRC-GOOGLE-AI | [Research 十二月博客](https://research.google/blog/2024/12/)、[DeepMind 论文切片](https://deepmind.google/research/publications/page/3/)、[12-19 API 更新](https://ai.google.dev/gemini-api/docs/changelog#12-19-2024)；与 arXiv TRecViT、Jet 家族交叉。 | 已检查 | 图算法博客复述五月原稿，实验模型接口未提供此窗可用的技术对照。 |
| SRC-META-AI | [官方 Publication p9](https://ai.meta.com/global_search/?page=9)、[p10](https://ai.meta.com/global_search/?page=10)、[官方博客 p13](https://ai.meta.com/blog/?page=13)，限 12-18～翌年 01-02 的模型、训练和多模态切片；LlamaFusion 按 arXiv 精确版。 | 已检查 | 动态目录不支撑所有 Meta 研究已被召回。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)的 QwQ 11-28 → QVQ 12-25（均 +0800）。 | 已检查 | 仅可见技术目录。 |
| SRC-DEEPSEEK | [官方更新史](https://api-docs.deepseek.com/updates/) V2.5-1210 → V3 12-26 夹窗，限模型、训练、推理与接口。 | 已检查 | 不前置 V3 信息。 |
| SRC-MOONSHOT | [Kimi 平台更新史](https://platform.kimi.com/blog/posts/changelog) 12-02 → 翌年 01-13；[MoonshotAI 官方组织](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A2024-12-19..2024-12-21&per_page=20)创建切片首组 0。 | 已检查 | 更新目录/建仓查漏不等全机构历史出版索引。 |
| SRC-TENCENT-HUNYUAN | 按用户边界暂停整源与不可分材料，未查询入口或替代来源。 | 受阻 | 仅取得恢复授权后定点重开。 |
| SRC-ZAI | 首查[智谱研究](https://www.zhipuai.cn/zh/research)、[官方发布档](https://docs.z.ai/release-notes/new-released)及[CogAgent 权重历史](https://huggingface.co/zai-org/cogagent-9b-20241220/commits/main)；LongBench v2 由 arXiv 原榜确认。 | 受阻 | 研究目录历史日期切片和 CogAgent 当时公开可见性不能恢复；前者不妨碍已有具名原件。 |
| SRC-BYTEDANCE-SEED | [2024 英文论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)页首为 12-19 的 FlowAR、PAR，[英文博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)页首 12-12。 | 已检查 | 日期回填字段与原榜区分；同一材料不重复计数。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与[千帆官方更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 年 12-19 → 12-26 的相关条目。 | 已检查 | 仅现存技术切片。 |
| SRC-XIAOMI-MIMO | [小米 2025 半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)标明 MiMo 开源推理模型于 2025 年 4 月首发。 | 不适用 | 只对清单定义的 MiMo 源。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)和 [MiniMax-AI 组织切片](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A2024-12-19..2024-12-21&per_page=20)。 | 受阻 | 未恢复明确夹住该日的官方历史目录；建仓查询不作替代。 |
| SRC-ARXIV | [12-20 原榜](https://web.archive.org/web/20241220030524id_/https://arxiv.org/list/cs/new)，按[主题查询和停止位置](../_sources/daily-20241221/DISCOVERY.md#arxiv-官方原榜和主题入口)跨分类去重，检查新稿及具名修订信号。 | 已检查 | 442 New/29 Cross/308 Replacement 仅为原宽页段计数，不是逐份验收或无遗漏承诺。 |
| SRC-OPENREVIEW | 按需核对早期同核心 ReMoE，另定点核未暂停的 DreMa、Seer 两个已知根稿，本次没有会议扫描。 | 受阻 | ReMoE 已有可读根记录校准；后两项当前原站与公开 API 返回挑战页，只能核作者项目时间线。暂停的指定单项不查询、不寻找替代。 |
| 表外：[NeurIPS 2024](https://neurips.cc/Conferences/2024) | 定点核 Cal-DPO 同核心原会议正文，不扫整届。 | 已检查 | 仓储文本不重复计数。 |

## 3. 候选与判断

评分依次为 Design Delta + System Reach + Durability。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Deliberative Alignment](https://openai.com/index/deliberative-alignment/) | 2024-12-20 | 从只给结果反馈转向显式策略应用，并分别测漏拒和过拒；2 + 2 + 3 = 7。 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)。 |
| [Building effective agents](https://www.anthropic.com/research/building-effective-agents) | 2024-12-20 | 用下一步控制权、反馈和错误累积区分确定执行、评价迭代和自治循环；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#deterministic-spineagentic-nodes)。 |
| [TRecViT](https://arxiv.org/html/2412.14294v1) | 2024-12-20 | 逐位置时间递推与逐帧空间注意分工，揭示状态预算和精细回忆的相反变化；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：视频分类/回忆对照不决定 World Model 动力学。 |
| [Optimizing ML Concurrent Computation and Communication with GPU DMA Engines](https://arxiv.org/html/2412.14335v1) | 2024-12-20 | DMA offload、资源分割与独立估算的 overlap 上界区分瓶颈；3 + 2 + 2 = 7。 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)。 |
| [Enabling Realtime Reinforcement Learning at Scale with Staggered Asynchronous Inference](https://arxiv.org/html/2412.14355v1) | 2024-12-20 | 分开行动频率与单次推理时效，证伪高吞吐足以解决持续环境变化；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：实时 regret 与模拟任务条件不外推到 LLM 服务或真实控制。 |
| [ResQ](https://arxiv.org/html/2412.14363v1) | 2024-12-20 | 高方差正交子空间高精度、补空间低精度，并按实际上机转换收费；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：保留这一 PTQ 配方与误差条件，不用局部 GEMM 选部署精度。 |
| [Scaling Deep Learning Training with MPMD Pipeline Parallelism](https://arxiv.org/html/2412.14374v1) | 2024-12-20 | 显式 pipeline schedule 编译成异步的 stage-local SPMD task；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：记录 JAX 实现与复现实验条件，不另立 PP owner。 |
| [HashAttention](https://arxiv.org/html/2412.14468v1) | 2024-12-20 | 独立紧凑索引挑可读的历史 KV，不先丢弃载荷；2 + 2 + 3 = 7。 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)。 |
| [Agent-SafetyBench](https://arxiv.org/html/2412.14470v1) | 2024-12-20 | 在交互环境按 trace 评估安全，不让静态回答充当动作证据；2 + 2 + 3 = 7。 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)。 |
| [Frenzy](https://arxiv.org/html/2412.14479v1) | 2024-12-20 | 用预测峰值内存筛可行 GPU 方案，再按异构执行时间和资源可用性放置；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：小集群 Ray 与仿真证据用于说明实现边界，不提升为硬容量保证。 |
| [Token Preference Optimization with Self-Calibrated Visual-Anchored Rewards](https://arxiv.org/html/2412.14487v1) | 2024-12-20 | 对照原图/受损图产生 token 级视觉条件差分，改变偏好信用分配；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：差分是所测生成路径的代理，不是普适图像事实标签。 |
| [Multi-Level Optimal Transport for Universal Cross-Tokenizer Knowledge Distillation](https://arxiv.org/html/2412.14528v1) | 2024-12-20 | 同时处理词表分布与序列层级对齐，不要求共享 token identity；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：有限蒸馏对与任务不支持通用 tokenizer 等价或部署收益。 |
| [MixLLM](https://arxiv.org/html/2412.14590v1) | 2024-12-20 | 以全局预算保护重要输出特征，并用布局及反量化流水控制代价；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：精度粒度和 kernel 选择依所测 A100 与模型组合。 |
| [How to Synthesize Text Data without Model Collapse?](https://arxiv.org/html/2412.14689v1) | 2024-12-20 | 单代混入也可能丢覆盖，合成时需处理 coverage 和 tail 而不只去噪；2 + 2 + 3 = 7。 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)。 |
| [On Verbalized Confidence Scores for LLMs](https://arxiv.org/html/2412.14737v1) | 2024-12-20 | 有相同校准误差的自报分数仍可能不区分实例风险；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：口头置信度不获得 policy 阈值或提交权。 |
| [Disentangling Reasoning Tokens and Boilerplate Tokens For Language Model Fine-tuning](https://arxiv.org/html/2412.14780v1) | 2024-12-20 | 用跨样本打乱的可预测差分识别格式模板，再重分配 SFT 梯度；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：代理相关性不是可移植推理标注。 |
| [Video Prediction Policy](https://arxiv.org/html/2412.14803v1) | 2024-12-20 | 预测视频的内部表示给动作策略提供时序条件，不需在部署产出每帧；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：任务与环境对应关系不构成可用的通用 world state。 |
| [DynamicKV](https://arxiv.org/html/2412.14838v1) | 2024-12-20 | 用输入相关跨层分数更新层预算，改变永久删除发生的位置；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)。 |
| [Why language models collapse when trained on recursively generated text](https://arxiv.org/html/2412.14872v1) | 2024-12-20 | 把理想无限递归的误差条件和有限生成代数的质量衰减分开；2 + 1 + 2 = 5。 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)。 |
| [Understanding the Dark Side of LLMs’ Intrinsic Self-Correction](https://arxiv.org/html/2412.14959v1) | 2024-12-20 | 无新证据的反思可改坏正确答，用提示敏感度诊断何时不能自动提交修订；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md#feedback-来源决定价值)。 |
| [DCTdiff](https://arxiv.org/html/2412.15032v1) | 2024-12-20 | 用固定频域表示和频带噪声安排改变图像扩散的学习与压缩假设；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：特定图像实验不主张频域坐标取代 codec 或扩散范式。 |
| [AceMath](https://arxiv.org/html/2412.15084v1) | 2024-12-20 | 用跨模型难度匹配的正确/错误解构造数学 verifier，测 RM 选择而非只测生成器；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：数学可判定任务上的 RM 结果不推出通用 reward 质量。 |
| [Parallelized Autoregressive Visual Generation](https://arxiv.org/html/2412.15119v1) | 2024-12-20 | 先序列确定 anchor，再让空间相隔 token 并行，省外层步数但改条件化；2 + 2 + 3 = 7。 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。 |
| [Jet](https://arxiv.org/html/2412.15129v1) | 2024-12-20 | 用 ViT 拟合仿射 coupling，保留显式 likelihood 与并行逆变换的替代分支；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：受测 likelihood 改善不证采样质量优于扩散。 |
| [LlamaFusion](https://arxiv.org/html/2412.15188v1) | 2024-12-20 | 文本权重独立冻结，图像分支在共享注意路径下学习跨模态生成；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：保留对照设计，不把基准保持写成混合序列行为等价。 |
| [LongBench v2](https://arxiv.org/html/2412.15204v1) | 2024-12-20 | 长输入、推理、证据选择、解析失败分账以避免把标称窗口当能力；2 + 2 + 3 = 7。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。 |
| [FlowAR](https://arxiv.org/html/2412.15205v1) | 2024-12-20 | scale 间自回归、scale 内 flow matching，解除 next-scale 生成与离散多尺度 tokenizer 绑定；2 + 2 + 3 = 7。 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。 |

## 4. 证据与知识整合

### [Deliberative Alignment](https://openai.com/index/deliberative-alignment/)

作者站 12-20 正文的 Fig. 2–4 给出对先前安全后训练的区别及成对结果：策略在训练中不仅用于评阅，还用于让模型学习在回答前应用相关规则；早期 o1 说明已描述总体方向，此处新增专门机制和作者对比。Fig. 4 的 StrongREJECT/XSTest 分测漏拒和过拒、带 bootstrap 波动；模型比较改变多项条件，不能把全部改善归给单一训练步骤、解释当时运行时受控访问，或保证真实外部行为。Ch72 已分开[行为遵循与执行授权](../../../../books/part-06-ai-infrastructure/72-security.md)，包括同一策略的训练、独立验证、运行时 gate 和初答可见性；不采用对抗输入或外部执行配方。

### [Building effective agents](https://www.anthropic.com/research/building-effective-agents)

用[同期版](https://web.archive.org/web/20241219183148/https://www.anthropic.com/research/building-effective-agents)的 What are agents、When to use、Building blocks 和工具附录：固定路径阶段由代码指定；当子任务无法预定义才授权模型决定下一步，且环境反馈、停点和工具接口共同限制错误累积。建议来自自家/客户应用观察，没有固定模型、预算和 workload 的统一比较。Ch81 已落到确定性主干和有界节点，Ch80 已独立验收反馈来源；不把厂商的经验抽样变成经济性或可靠性定律。

### [TRecViT](https://arxiv.org/html/2412.14294v1)

v1 §3–5：门控 LRU 沿时间混合，注意力沿空间，MLP 沿通道；并非持有全部历史 token，也不是有动作条件的状态转移。Fig. 6–7 同类初始化的 ViViT-L 对照揭示代价：Walking Tours 224×224 的短间隔重建，递推高频细节较差，但该基线在更长片段 OOM；分类/检索结果不能取消这一压缩反侧。

### [Optimizing ML Concurrent Computation and Communication with GPU DMA Engines](https://arxiv.org/html/2412.14335v1)

v1 §III–VI：用独立 GEMM 和 collective 的 `max(times)` 作理想并发基线，再在 MI300X 的选定尺寸与组合上比较 RCCL、资源分割和 DMA PoC。Fig. 10/11 把基线约 21% 理想加速、纯 DMA 约 66% 和额外资源分割约 72% 分开；这是归一化收益，不是 72% 端到端提速。DMA 不占用通信 CU，仍有 HBM/cache 争用、启动与规约成本；只在所测配置支持判断。Ch36 已有 DMA 搬运和规约分工、按粒度选择及 overlap contention，不新增实现结论。

### [Enabling Realtime Reinforcement Learning at Scale with Staggered Asynchronous Inference](https://arxiv.org/html/2412.14355v1)

v1 §2–4 和 App. A：当环境在每次推理期间也前进，用错开开始的并行推理恢复固定动作节奏，不会让动作所依赖的 observation 变新；并发成本随推理时长增长。对照是单环境 Game Boy 模拟和多进程 CPU；理论依赖论文的有效随机性及延迟、算力假设。没有证实真实机器人安全或延迟 SLO。

### [ResQ](https://arxiv.org/html/2412.14363v1)

v1 §3–5：用 PCA 分出高方差子空间、分别旋转和量化，W/A/KV 低位宽配置仍保留约 1/8 高精度。理论最优限定在所设重建误差与量化假设，非下游质量最优。Table 2 比较 Llama 下游任务，§5 的 A100/CUTLASS 为特定层形状 GEMM（非 serving），还需计混合布局、校准和实际 KV 带宽。

### [Scaling Deep Learning Training with MPMD Pipeline Parallelism](https://arxiv.org/html/2412.14374v1)

v1 §2–4：用户定义梯度累加/微批调度，编译器推导跨 stage 通信，异步运行时把每个 stage 作为独立 SPMD 任务执行。§5/Fig. 5–6 的 GPT-3 175B H100 对照为特定 schedule、分片和规模；128 卡较 JAX SPMD PP 快，但仍低于该配置 NeMo 的吞吐，不能由“更通用”推“最快”。状态依赖和跨阶段通信仍须显式验收。

### [HashAttention](https://arxiv.org/html/2412.14468v1)

v1 §3–6、App. D：以 attention 与 value 范数构造目标候选，训练 query/key 的汉明空间映射，用小索引选出每步应装载的原始 KV。LongBench 的 Llama-3.1-8B 对照和 L4 的所测吞吐只支持这些配置；训练、索引扫描和模型/长度变化均有费用，低召回仍会破坏结果。与永久淘汰不同，未选载荷仍可供后步；Ch45 已区分 indexer cache、按步工作集与完整历史的分级驻留。

### [Agent-SafetyBench](https://arxiv.org/html/2412.14470v1)

v1 §3–4、Tables 3–4 将构造交互环境中的行为 trace 与无环境的内容判分分开，使用经训练的裁判评分；所测 16 个 agent 的总分均低于 60% 只在这组用例、判分和工具人口内成立。不能当现实事故率、生产 agent 认证或独立因果归因。Ch72 已区分结果陈述、实际世界效果和拥有提交权的一方；本条不保留测试操作、素材或规避步骤。

### [Frenzy](https://arxiv.org/html/2412.14479v1)

v1 §III–V 先建模型/并行组合的显存与耗时估算，排除不满足容量的候选，再找可用资源中的高效 placement。Ray 实机是五节点、三种容量/型号组合和不同互联，另有仿真；均值的 JCT 与调度时间不是排队长尾，预测准确率也不是可发布的无 OOM 合同。应保留真实观测和估算失配时的回退。

### [Token Preference Optimization with Self-Calibrated Visual-Anchored Rewards](https://arxiv.org/html/2412.14487v1)

v1 §3–4、消融：把原图相对扰动图引出的 logits 变化当 visual anchoring 代理，再分配 token 级偏好权重。LLaVA-1.5-7B 起点与所测试幻觉问答给出了对照；扰动同时可能丢失任务信息，变化不是可靠的物体存在证明，不能将文本式拒答/偏好分数当视觉事实保证。

### [Multi-Level Optimal Transport for Universal Cross-Tokenizer Knowledge Distillation](https://arxiv.org/html/2412.14528v1)

v1 Methods 和 Experiments/Table 1 用带熵正则的近似最优运输连接师生不同词表及序列对齐，再优化学生分布。QED 的 F1、FairytaleQA 与 DIALOGSum 的 Rouge-Lsum 各自评价，区分有标签和无标签蒸馏；传输正则、配对片段和训练预算未因接口通用而消失，有限师生组合不意味着 tokenizer 可任意互换。

### [MixLLM](https://arxiv.org/html/2412.14590v1)

v1 §3–4/Table 3/Fig. 5：按全模型的输出 feature salience 分配高位宽份额，再改布局和反量化路径适配硬件。A100 层级 kernel 与 Torch FP16 的速度对照、跨三种 7B–8B 模型的质量均值是两种证据；增加位宽有真实 byte 与 datamovement 成本，不能把分数/单层峰值搬到某个生产并发。

### [How to Synthesize Text Data without Model Collapse?](https://arxiv.org/html/2412.14689v1)

v1 §2–4、Fig. 2–3/Table 1：在有限 pretrain 数据混合和 GPT-2 Small 对照中，合成比例上升与真实验证困惑度恶化相伴；Dolma/Cosmopedia 的代理分布差异同时表现为覆盖区间与长尾缺失。ToEdit 改为保留真实语料骨架，只重采样选出的 token；Tables 2–4 分别比较继续预训练、预训练和 SFT，个别增益有限，线性分析也不是任意 LLM 的不崩溃证明。Ch27 已把混入、来源、分布保真和独立验证分开，不从困惑度距离推样本授权或所有模型必崩。

### [On Verbalized Confidence Scores for LLMs](https://arxiv.org/html/2412.14737v1)

v1 §3–4 比较 prompt/模型/任务条件，自报分的 ECE、区分信息和跨数据集分布分别计；只报同一常数也可能看起来校准，不代表能识别单例失败。强依赖询问方式，输出分数是特定接口读数，不等 token 概率、真值或风险裁决权。

### [Disentangling Reasoning Tokens and Boilerplate Tokens For Language Model Fine-tuning](https://arxiv.org/html/2412.14780v1)

v1 §3–4/Table 1：打乱输入–输出配对得到与真实配对差异，供 SHAD 识别常见格式 token，再让 RFT 按损失适配角色权重。BFCL/Nexus/T-eval 是任务正确率，StableToolBench 使用 GPT-4 评判的 pass rate，不能直接解释为同一生产工具成功率。打乱仍可留捷径，格式也可能承载执行语义。

### [Video Prediction Policy](https://arxiv.org/html/2412.14803v1)

v1 §4–5/Fig. 3–4 把视频预测网络的隐特征送给动作策略，而非把多步生成像素直接提交给控制器；预测预训练掺人和机器人轨迹。CALVIN ABC→D、MetaWorld 及实物 setup 基线支持局部提升；视频拟真、策略成功和动作可执行边界不可互证，维持观测闭环。

### [DynamicKV](https://arxiv.org/html/2412.14838v1)

v1 §3–4/Table 1 比较 128/512 KV token 预算及多类模型；用当前层暂存与周期前层更新分配全局/逐层预算，保留内容随输入而变。极小预算的 Needle 结果不是所有任务质量保证、临时暂存也不等于最终 KV 大小。Ch45 已区分任务条件的压缩、分层预算和真实 resident 字节；被丢历史与 HashAttention 的可回访历史不是同一个状态合同。

### [Why language models collapse when trained on recursively generated text](https://arxiv.org/html/2412.14872v1)

v1 §2–3 的结论针对每代只用前一代采样、训练误差累积满足给定条件的过程；TinyStories 递归生成实验、失去多样性和下游退化是有限证据。论文不能据此证明人类数据混入、保留原集、分布纠偏或任意服务日志训练也同样退化。Ch27 已以训练来源、不可逆稀缺信息和保真回归界定此风险。

### [Understanding the Dark Side of LLMs’ Intrinsic Self-Correction](https://arxiv.org/html/2412.14959v1)

v1 §3–4/Figs. 4–5 区分简单问答的答案摇摆、复杂任务的改判和弱模型无法起步；无 oracle 的 generic feedback 会引入错改，不提供独立证据。归因分析与少样本训练是针对本组条件，不能推断内部注意或文字思路已经证明因果正确。Ch80 已要求独立检查、补证和明确停止条件，不重复添加通用“多反思”建议。

### [DCTdiff](https://arxiv.org/html/2412.15032v1)

v1 §3–4/Table 2–4：用 DCT 子频带表示及尺度调整，使噪声加入过程依赖频带方差。对照区分采样器、评估 NFE、收敛迭代和 FID；FFHQ 256 比较对 latent UViT 不证明每类图均适用；无训练 codec 的代价也不能用局部迭代数替换总训练、采样时间。

### [AceMath](https://arxiv.org/html/2412.15084v1)

v1 关于数学专项 SFT、RewardBench 和 RM 消融的部分及 Tables 7–8：用多个模型的候选解提供难负例，在同一候选池看 RM 选择，而非只看生成一次。最终答案校验不验证每步理由；训练数据、模型和候选预算均限制该结果，rm@8 不等单次 pass@1 或非数学任务上的偏好一致性。

### [Parallelized Autoregressive Visual Generation](https://arxiv.org/html/2412.15119v1)

v1 §3–4/Fig. 5/Tables 2–3：用高依赖位置的少量顺序预测作 anchor，再并行预测相隔较远 token。与同量并行而不先确定 anchor 的反例解释可见质量差异；ImageNet/UCF-101 的不同并行档明确有速度与质量取舍，不能当原逐 token 联合分布等价或文本解码收益。Ch24 已界定 block 内条件独立换外层步数的代价及流水接口。

### [Jet](https://arxiv.org/html/2412.15129v1)

v1 §2–3/Tables 1–2：ViT 为拆开后的另一半产生仿射 scale/bias，coupling 结构仍可显式求逆和算 Jacobian；forward/inverse 通路不是 flow matching 的积分解码。ImageNet 的 log-likelihood 比较和图像质量分开，预训练人口不同不能全归因给 coupling；作者在局限中承认和最强生成模型仍有差距。

### [LlamaFusion](https://arxiv.org/html/2412.15188v1)

v1 §3–4/Table 1/Fig. 3–4：图像和文本各自拥有投影/FFN，但 attention 允许上下文交互；冻结文本分支将语言保留从“全量多模态续训练能否不忘”改成“独立参数和混合输入上的接口能否验收”。作者同 Transfusion、直接微调以及 LLaVA-NeXT 迁移作对照；额外依赖已有 Llama 权重，不将这次训练 FLOPs 当所有上游成本，也不声称混合输入与文本专用状态逐位相同。

### [LongBench v2](https://arxiv.org/html/2412.15204v1)

v1 §3–4、§6 和补偿结果 Table 4：503 道选择题跨六类任务、文档单位用 words；比较直接答、原样长输入、检索增强及带长推理模型。模型和推理预算同时变化，o1-preview 对照不是只改算力的因果实验；人类有时限，格式解析失败的 25% 补偿是评价口径，不是正确率实测。无上下文高分还提示前知/污染。Ch66 已将任务切片、预算、人和模型的协议以及不可解析分开，不新增长度上限承诺。

### [FlowAR](https://arxiv.org/html/2412.15205v1)

v1 §3–4/Table 1：分级的 context aggregator 预测下一尺度条件，在尺度内以 flow matching 生成连续 latent，再让后尺度读取；既不是把逐 token categorical 采样并行，也不是取消尺度间串行。ImageNet-256 生成质量在指定配置下比较，tokenizer、模型大小、训练预算和采样条件可能不同，不能凭 FID 推整图采样成本或开放分布能力。Ch24 已拆分生成因子分解、连续采样及 commit 粒度；保留此实证分支，不重复整合“层次越多越好”的结论。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- **历史正文/目录：** 智谱和 MiniMax 的固定入口不能确认两者在北京 12-20 的完整相关日期切片；CogAgent 的可追溯提交还缺当时 checkpoint/card 对普通访问者可见的官方时间记录。取得本日具名首发或可定位的官方原回放，重开 [发现记录](../_sources/daily-20241221/DISCOVERY.md#具名取舍和日期边界)相应条目。
- **DreMa、Seer 首公开：** arXiv 新入库不是唯一公开线索；DreMa 有 12-16 同核心项目部署记录，Seer 有 12-19 UTC 的实质 README，现有公开根稿入口均遇挑战，作者项目没有可确立更早完整正文公开日的材料。只在取得对应根稿的公开日期与精确版本，或当时作者站可见完整正文和差异证据时，重开 [发现记录](../_sources/daily-20241221/DISCOVERY.md#具名取舍和日期边界)对应项。
- **暂停范围：** 腾讯混元整源与不可分材料及用户暂停的 OpenReview 单项没有查询或寻替代。仅获恢复授权后重开；ROADMAP 暂缓的 AI for Science 不在本次。

## 6. 复核

复核者：`root`（独立、非作者）。

结论：通过

核 25 个 arXiv 首发身份和 2 个同期机构正文，检查全部 27 个候选的证据、日期、Books 处置和对应知识论点；对 LongBench v2 的评价协议、ConCCL 的 DMA 原型边界、HashAttention 的逐步工作集和 Anthropic 的控制权分层做原文定点复核。对已排除的正式先发、作者项目早见、目录挂载、产品接口和评估类样本抽检；ReMoE 的公开根稿定在十月，DreMa/Seer 仍隔离首公开证据，不从当前网页确认早期可见。未重扫周源或触碰暂停材料。V3 和 diff 空白检查通过。
