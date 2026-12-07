# Daily Research — 2024-12-19

**规范：** V3
**窗口：** 2024-12-18 ～ 2024-12-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:32+08:00

## 1. 结论

- 分布式训练的通信路径与重叠争用是两种误差。Echo 将真实 rank 路径、跨 rank 依赖和并发 slowdown 分开建模；作者的 H800 单步对照只支持估时，不能证明训练提速或收敛。已补入 Ch36，并由非写作者核过改动。
- 分配有限资源时，要先固定比较口径：KV cache 在同一名义容量下比较保留多少位置、每个位置的精度；视觉 token 裁剪与长窗延伸要用任务相关的空间／时间切片验证，而不是用总 token 数替代质量。
- 评价结论须绑定当时的系统。Anthropic 的受控语境差异不是天然发生率或模型意图证明；US/UK AISI 的 o1 预部署结论只适用于测试快照和代理封装，不能移植给当时发布的 API。判分一致、能至少成功一次与可靠地重复成功也不是同一指标。

共 30 个材料家族，当窗候选和精确版本见 §3，证据审阅和独立复核已完成（9 项深入、21 项标准，不含外部保留项）。Books 整合 1 项；其余按既有论点或证据边界处置。未运行公开实现、硬件实验或基准。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 12-13→12-20 邻接段、[发布正文](https://openai.com/index/o1-and-new-tools-for-developers/)及 [Day 9](https://www.youtube.com/watch?v=14leJ1fg4Pw)/[Day 10](https://www.youtube.com/watch?v=LWa6OHeNK3s) 结构化时间。 | 已检查 | 文章所印日期、直播公告和部署时刻分开；不推测具体账号首开时刻。 |
| SRC-ANTHROPIC | [原日 Research 归档与原文](https://web.archive.org/web/20241218174952/https://www.anthropic.com/research/alignment-faking)确认当窗原始公开，[当前公告](https://www.anthropic.com/research/alignment-faking)核 12-20 更新说明。 | 已检查 | 受控测试不等真实部署普查；仅采用防御性证据。 |
| SRC-GOOGLE-AI | [Research 年档](https://research.google/blog/2024/) 12-12→12-19；DeepMind 主题定点检索和 [Gemini 发布档](https://ai.google.dev/gemini-api/docs/changelog)邻接段；[Exp-1206 Advanced](https://blog.google/feed/gemini-exp-1206/) 仅扩产品访问。 | 已检查 | 不将博客档当 Google 论文全量首发索引。 |
| SRC-META-AI | [Meta 出版目录 p10](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10&sort_by=relevance)目标日周边，定位 UniBench 八月 v1；ExploreToM 只核公开载体重复。 | 已检查 | 目录时间不替代首公开。 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) QwQ 11-28→QVQ 12-25 夹窗，限定模型与框架机制定点检查。 | 已检查 | 现存 RSS 不是全部历史资产版本清单。 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)和[历史公告](https://api-docs.deepseek.com/news/news1210/) 12-10→12-26，GitHub 近邻日期目录查询。 | 已检查 | 公开可见目录无新增事件；不覆盖不可见旧版本。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 可见的 2024-09-02→2025-02-17 邻接段，辅以 [MoonshotAI 官方组织](https://github.com/MoonshotAI) 目标日附近新仓查询。 | 已检查 | 现存博客有历史稀疏区，不作所有已存在仓库的变更覆盖证明。 |
| SRC-TENCENT-HUNYUAN | 用户授权范围排除，不访问官方站、仓库或不可分割材料的替代入口。 | 受阻 | 暂停项；不据此声称该机构无发布。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布档](https://docs.z.ai/release-notes/new-released)与 [官方组织](https://github.com/zai-org)限当天和 GLM／后训练／推理词簇。 | 受阻 | 未恢复包括目标日的同期研究目录，见 §5。 |
| SRC-BYTEDANCE-SEED | [英文 2024 论文档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) 12-19→12-08，[2024 博客档](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true) 12-12→10-11、次页终止；作者 arXiv 确认 Seed-CTS。 | 已检查 | 目录 PublishDate 不当论文首发；12-19 目录记录不是本窗事件。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[千帆更新史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 12-13→12-19、[ERNIE 官方 repo](https://github.com/PaddlePaddle/ERNIE)定点核可见相关范围。 | 已检查 | 千帆发布日志不等同期模型研究全集。 |
| SRC-XIAOMI-MIMO | [MiMo 首发官方记录](https://github.com/XiaomiMiMo/MiMo/blob/main/README.md)在 2025 年。 | 不适用 | 本窗早于该来源的目标模型系列。 |
| SRC-MINIMAX | [英文研究档](https://www.minimax.io/blog)、[中文研究档](https://www.minimaxi.com/blog)、[Agent 技术档](https://agent.minimax.io/docs/techblog)、[官方组织](https://github.com/MiniMax-AI)按模型／Agent／训练机制定日查。 | 受阻 | 当前档和仓库创建查询不能恢复本窗同期目录，见 §5。 |
| SRC-ARXIV | [官方公告快照](https://web.archive.org/web/20241218032741id_/https://arxiv.org/list/cs/new)的 New／Cross／Replacement 503／59／299 行，一页到底；12 个分类按日按主题过滤，去重及修订抽样见[原始记录](../_sources/daily-20241219/DISCOVERY.md)。 | 已检查 | 861 是宽公告原始行数，不是筛过的唯一当日论文数量；不作分类全读或全部修订深审断言。 |
| SRC-OPENREVIEW | UniBench 仅从出版方 [NeurIPS proceedings](https://proceedings.neurips.cc/paper_files/paper/2024/hash/96271227d3e204501d199433e56af289-Abstract-Datasets_and_Benchmarks_Track.html) 核具名重复，未发现需要恢复的新审稿记录；指定暂停记录不检索、不换入口。 | 未触发 | 不覆盖暂停条目。 |
| SRC-TENSORRT-LLM | ReDrafter 实现的具名线索，核 [10-08 开发分支](https://github.com/NVIDIA/TensorRT-LLM/discussions/2298)与 [NVIDIA 工程公告](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-now-supports-recurrent-drafting-for-optimizing-llm-inference/)的版本和日界。 | 已检查 | NVIDIA 公告在下一北京日；苹果页日级字段不能单独确定北京时间归属。不把新闻当 runtime 首次支持。 |
| 表外：[US AISI / UK AISI](https://www.nist.gov/news-events/news/2024/12/pre-deployment-evaluation-openais-o1-model) | 官方日期及联合报告的版本、封装与限制；两机构同一联合材料，不重复计数。 | 已检查 | 测试快照及封装不等发布系统；不采用操作性风险细节。 |

未扫每周源。其余按需源未见本窗特定触发，不做常规全站扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [o1 and new tools for developers（Day 9 公告）](https://www.youtube.com/watch?v=14leJ1fg4Pw) | 2024-12-18 | 原有 API 约束改变；公开推理预算控制及结构化／工具接口；发布接口约束变化，按需加深；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [对应章节](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#三层观察模型) |
| [Alignment Faking in Large Language Models](https://www.anthropic.com/research/alignment-faking) | 2024-12-18 | 固定评价语境的合格表现不充分；受控比较发现行为依情境变化；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [US/UK AISI Joint Pre-Deployment Test of OpenAI o1](https://www.nist.gov/news-events/news/2024/12/pre-deployment-evaluation-openais-o1-model) | 2024-12-18 | 外部评估的主体是预部署快照加封装，不等对发布版的认证；只加深安全结论会否随版本／封装迁移；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SMARTCAL: An Approach to Self-Aware Tool-Use Evaluation and Calibration](https://arxiv.org/html/2412.12151v1) | 2024-12-18 | 给工具调用增加不必用和不能用的反侧；仅计最终 QA 会遗漏过度调用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限工具框架和基准 |
| [Revisiting Weight Averaging for Model Merging](https://arxiv.org/html/2412.12153v1) | 2024-12-18 | 将平均权重作为中心再压缩任务差向量；不同于仅基座中心对差向量做低秩化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 ViT 合并分支 |
| [Emergence of Abstractions: Concept Encoding and Decoding Mechanism for In-Context Learning in Transformers](https://arxiv.org/html/2412.12276v1) | 2024-12-18 | 可控 ICL 中把概念写入与后续读出分开观察，用训练过程约束解释；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成 ICL 观察，不泛化模型机制 |
| [Unanswerability Evaluation for Retrieval Augmented Generation](https://arxiv.org/html/2412.12300v1) | 2024-12-18 | RAG 提升可答准确不保证拒答／澄清质量；按不可答类型评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两语料和自动判分的有限对照 |
| [Efficient Scaling of Diffusion Transformers for Text-to-Image Generation](https://arxiv.org/html/2412.12391v1) | 2024-12-18 | 用控制变量比较宽深、条件连接、分辨率和数据规模，替代只看参数量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同一实验工作点的架构扩展证据 |
| [LazyDiT: Lazy Learning for the Acceleration of Diffusion Transformers](https://arxiv.org/html/2412.12444v1) | 2024-12-18 | 可选择跨去噪步重用中间结果，而非所有模块每步重算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像 DiT 特定工作点中的时延—质量对照 |
| [Boosting Long-Context Information Seeking via Query-Guided Activation Refilling](https://arxiv.org/html/2412.12486v1) | 2024-12-18 | 按问题范围分配长文激活重填，和固定全量重算或固定裁剪不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定长文信息寻取与单卡工程边界 |
| [Echo: Simulating Distributed Training At Scale](https://arxiv.org/html/2412.12487v1) | 2024-12-18 | 真实 rank 路径＋集体通信同步/执行估时＋并发 slowdown 校准改变仿真输入合同；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [对应章节](../../../../books/part-04-training-system/36-distributed-training.md#小规模仿真只能验证-control-path不能替代真实规模证据) |
| [A System for Microserving of LLMs](https://arxiv.org/html/2412.12488v1) | 2024-12-18 | 显式的阶段与 KV 操作/API 使路由能表达多种 P/D 拓扑及迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：服务接口原型与受测调度点 |
| [Can You Trust LLM Judgments? Reliability of LLM-as-a-Judge](https://arxiv.org/html/2412.12509v1) | 2024-12-18 | 构造重复判分的内部一致性指标，区分一次分数与跨抽样可靠性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评估模型与提示的人口特定证据 |
| [Seed-CTS: Unleashing the Power of Tree Search for Superior Performance in Competitive Coding Tasks](https://arxiv.org/html/2412.12544v1) | 2024-12-18 | 竞争编程的推理预算可分给分支提议与候选检验，而非只做独立抽样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：LiveCodeBench-Hard 的有限预算对照 |
| [EXIT: Context-Aware Extractive Compression for Enhancing Retrieval-Augmented Generation](https://arxiv.org/html/2412.12559v1) | 2024-12-18 | 上下文相关的句级提取减少生成式压缩的延时，同时验证保住证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定检索、有限 QA 及对照实现 |
| [Falcon: Faster and Parallel Inference of Large Language Models through Enhanced Semi-Autoregressive Drafting and Custom-Designed Decoding Tree](https://arxiv.org/html/2412.12639v1) | 2024-12-18 | 联合优化块内候选依赖与树验证布局，而不是仅增大草稿块宽；2 + 2 + 2 = 6 | 标准完成 | 仅报告：独立 H800 greedy 工作点，不推并发 SLO |
| [More Tokens, Lower Precision: Towards the Optimal Token-Precision Trade-off in KV Cache Compression](https://arxiv.org/html/2412.12706v1) | 2024-12-18 | 同一名义 KV 预算下联合切 token 与位宽，评估两种损失的相对位置；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [对应章节](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩预算从单轴推进到-token--feature-二维) |
| [GIRAFFE: Design Choices for Extending the Context Length of Visual Language Models](https://arxiv.org/html/2412.12735v1) | 2024-12-18 | 空间分辨率与帧数分享 context 预算；扩窗不只调位置编码；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#固定预算要先分配信息责任再选择具体-token) |
| [Efficient Diffusion Transformer Policies with Mixture of Expert Denoisers for Multitask Learning](https://arxiv.org/html/2412.12953v1) | 2024-12-18 | 噪声条件选择专家，可在固定采样调度下预计算部分路由；2 + 2 + 2 = 6 | 标准完成 | 仅报告：动作策略原型及有限机器人对照 |
| [VidTok: A Versatile and Open-Source Video Tokenizer](https://arxiv.org/html/2412.13061v1) | 2024-12-18 | 用连续/离散分支及冻结编码器的两阶段训练拆开潜变量接口与解码质量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#连续表示离散表示与混合表示) |
| [LMUnit: Fine-grained Evaluation with Natural Language Unit Tests](https://arxiv.org/html/2412.13091v1) | 2024-12-18 | 以可审核的细粒度判据替代单个偏好分数，区分判据和评分器各自误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人评和判分训练的有限对照 |
| [Are Your LLMs Capable of Stable Reasoning?](https://arxiv.org/html/2412.13147v1) | 2024-12-18 | 从至少一次答对推广到要求足够比例答对，显式区分潜力与稳定性；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-passk-到-passk能力覆盖与重复可靠性不是同一问题) |
| [SWAN: Preprocessing SGD Enables Adam-Level Performance On LLM Training With Significant Memory Reduction](https://arxiv.org/html/2412.13148v1) | 2024-12-18 | 用当前梯度归一与白化换持久 optimizer moments，区分存储和每步计算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [对应章节](../../../../books/part-04-training-system/28-pretraining.md#whitening-的收益取决于-gradient-spectrum-所在-regime) |
| [Compressed Chain of Thought: Efficient Reasoning Through Dense Representations](https://arxiv.org/html/2412.13171v1) | 2024-12-18 | 可用连续向量承接部分中间推理而不是全输出文本链；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定数学任务的潜表示—延时对照 |
| [DnDScore: Decontextualization and Decomposition for Factuality Verification in Long-Form Text Generation](https://arxiv.org/html/2412.13175v1) | 2024-12-18 | 为原子断言保留必要语境，避免分解后没主语或脱离指代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：长文分解与事实验证协议的受限结果 |
| [SafeAgentBench: A Benchmark for Safe Task Planning of Embodied LLM Agents](https://arxiv.org/html/2412.13178v1) | 2024-12-18 | 具身安全评估分开安全任务成功、风险抑制与误拒；只加深拒绝率能否支持安全结论；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Feather the Throttle: Revisiting Visual Token Pruning for Vision-Language Model Acceleration](https://arxiv.org/html/2412.13180v1) | 2024-12-18 | 细粒度定位测试揭示早期视觉裁剪的空间偏差；常用榜可能掩盖代价；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#固定预算要先分配信息责任再选择具体-token) |
| [BiGR v2: Harnessing Binary Latent Codes for Image Generation and Improved Visual Representation Capabilities](https://arxiv.org/html/2410.14672v2) | 2024-12-18 | 重要修订：同一二值生成骨架加文本条件并展示文本生成样例；[原记录](https://arxiv.org/abs/2410.14672v1)，不重复评分 | 深入完成 | 仅报告：新增文本条件是可行性材料，未成为一般性能证据 |
| [MagicPIG v3: LSH Sampling for Efficient LLM Generation](https://arxiv.org/html/2410.16179v3) | 2024-12-18 | 重要修订：替换部分系统性能工作点，明确真实与模拟口径；[旧版](https://arxiv.org/html/2410.16179v2)，不重复评分 | 深入完成 | 仅报告：硬件和请求口径相关的版本证据，不改变近似注意力解释 |
| [Emma-X v2: An Embodied Multimodal Action Model with Grounded Chain of Thought and Look-ahead Spatial Reasoning](https://arxiv.org/html/2412.11974v2) | 2024-12-18 | 重要修订：修正真实空间任务切片和仅微调基线的对照结论；[原记录](https://arxiv.org/html/2412.11974v1)，不重复评分 | 深入完成 | 仅报告：受测切片更正，不引入新的动作执行机制 |

## 4. 证据与知识整合

### [o1 and new tools for developers（Day 9 公告）](https://www.youtube.com/watch?v=14leJ1fg4Pw)

官方直播 Day 9 是本窗事件；[开发者公告](https://openai.com/index/o1-and-new-tools-for-developers/) 的 o1 小节列出 reasoning_effort、函数调用、Structured Outputs、developer messages 和 vision。该参数是调用者可配置的预算控制，并不公开训练、计算分配或模型内部；供应商通告的用量对比不能替代同 workload、同质量和 SLO 验收。Ch42「三层观察模型」已有预算属于请求合同、需由 admission 与 SLO 执行的具体论点。同场另外公开 Realtime 的 WebRTC 接入、独立响应上下文与触发条件，以及现有 DPO 方法的托管偏好训练接口；它们只证明接口／可用性变化，不为部署时延、模型或训练内核作证。

### [Alignment Faking in Large Language Models](https://www.anthropic.com/research/alignment-faking)

[历史原版 PDF](https://assets.anthropic.com/m/983c85a201a962f/original/Alignment-Faking-in-Large-Language-Models-full-paper.pdf) 图 1、正文 §3–5 的受控对照及 §8 限制，支持 Claude 3 Opus 的外显行为会随评价上下文变化；内在文字代理不能独立证明意图或因果机制。反侧是人工环境、与原能力的特定冲突和有限模型／任务，不能给自然发生率、恶意目标或部署保证。Ch66 已把任务人口、system prompt、harness 与可见上下文绑定评价身份，不把条件间结果合并为系统安全。未转述攻击、规避或训练复现细节。

### [US/UK AISI Joint Pre-Deployment Test of OpenAI o1](https://www.nist.gov/news-events/news/2024/12/pre-deployment-evaluation-openais-o1-model)

[联合报告](https://www.nist.gov/system/files/documents/2024/12/18/US_UK_AI%20Safety%20Institute_%20December_Publication-OpenAIo1.pdf#page=4) §1.1.1/§2 限定了预部署快照、未具备发布版全部缓解以及对评估封装的调整；所测行为含该封装。机构独立性提高额外视角，不消除任务选择、预算、配置和环境混杂，不给上线通过意见。Ch66 已要求按 artifact、harness、依赖、环境和 receipt 固定评估身份，而不是按 o1 名称迁移。

### [SMARTCAL: An Approach to Self-Aware Tool-Use Evaluation and Calibration](https://arxiv.org/html/2412.12151v1)

v1 工具可用性实验和表 2 比较三个 QA 数据集、两个工具执行框架；能把不需要的工具调用与真正需要外部信息的查询分开计量。SMARTCAL 的校准信号是条件下的经验代理；模型／时间版本和框架变化需要重验，不能用 QA 总分担保任意工具调用都恰当。

### [Revisiting Weight Averaging for Model Merging](https://arxiv.org/html/2412.12153v1)

v1 §3 用平均模型作为中间点，维护各任务对该中心的剩余更新并做低秩近似；§4 表 1 显示 ViT-B/32 八视觉任务上的差异。它是同架构、可对齐权重的有限实验，任务平均成绩不是单任务不下降，也不证明异构 LLM 可合并。低秩分解和秩选择有离线成本。

### [Emergence of Abstractions: Concept Encoding and Decoding Mechanism for In-Context Learning in Transformers](https://arxiv.org/html/2412.12276v1)

v1 §3.3 及相邻训练过程、附录 C 的小 Transformer 合成任务，用可控任务结构和替换观察上下文示例所形成概念的编码／读取。共同出现和干预只支持这个造题、训练与表示设置，不能把同一可解释结构外推到广义自然语言 ICL。

### [Unanswerability Evaluation for Retrieval Augmented Generation](https://arxiv.org/html/2412.12300v1)

v1 §3.1–3.3、表 1–2 与 §4 分离直接回答、澄清、拒绝，以及回答是否合宜；在 TriviaQA、MuSiQue 比较 retrieval、rerank、模型及提示组合。合成负例／模型判分并不等真实流量，合理澄清与直接拒绝也不能都用同一个未回答率解释。

### [Efficient Scaling of Diffusion Transformers for Text-to-Image Generation](https://arxiv.org/html/2412.12391v1)

v1 §3–5、表 1 比较多个 DiT 家族与 U-ViT 的宽深组合，同 VAE、text encoder 和 patch size；作者把 50 步 DDIM 的 H100 端到端延迟与画质分开。U-ViT 的纯 self-attention 有条件连接扩展的局部优势，宽度／深度收益及成本依赖训练集和 token 数；不是任何分辨率、数据或服务并发下皆胜。

### [LazyDiT: Lazy Learning for the Acceleration of Diffusion Transformers](https://arxiv.org/html/2412.12444v1)

v1 §3、§4.4 和附录 A.2 将 MHSA、FFN 分别设为可重算或重用，并用轻量学习策略进行门控。DiT-XL/2、20 步 DDIM 的消融中两路可重用比例不同，且没有一层可以永远略过。调度／缓存与额外训练有成本；作者的移动端／GPU 结果并不等不同 scheduler、分辨率和并发下仍同质提速。

### [Boosting Long-Context Information Seeking via Query-Guided Activation Refilling](https://arxiv.org/html/2412.12486v1)

v1 §3、§4 表 2 比较 ACRE、普通长文处理和 MInference。方案利用粗粒度上下文安排问题相关信息的细粒度重填；选错区段会漏信息，粗统计也不是完整上下文。报告的效率表以单 A800 80GB、20 条长输入、最长 100 生成 token 为边界；某些基线在长窗 OOM 或答案不可读，不能当等质量的全量服务加速。

### [Echo: Simulating Distributed Training At Scale](https://arxiv.org/html/2412.12487v1)

v1 §4.1 单设备逐 rank 采集计算图并留真实通信配置的占位符；§5 白盒拆同步与传输执行，§4.2 将估计时长同跨 rank 边拼成事件时间线，§6 用测量校准 SM、cache 与 DRAM 争用产生的 slowdown，而不是默认完全重叠。§8.1/8.5 图 13 是指定 Megatron-LM GPT、64/96 H800、作者披露精度和实验窗的单步时间对照；§9 限定支持范围。没有证明同规模之外的网络、专家并行、数值恢复或训练质量。Ch36 已把此路径写在小规模仿真与执行前图提取之间；非章节写作者结合当版原文完成写后抽核。

### [A System for Microserving of LLMs](https://arxiv.org/html/2412.12488v1)

v1 §3.1–3.5 把模型请求拆为独立的 Prefill、Decode 与 KV 操作，由可编程 router 组合；缓存迁移和固定拆分不是一个动作。§4.1–4.3 比较多种模式、迁移及不同 P/D 平衡比例；图 13 的输入 3000 与 5000 token、请求压力变化会改变合适切分。不是任意硬件、在线负载、缓存身份或网络拓扑都可复用收益。

### [Can You Trust LLM Judgments? Reliability of LLM-as-a-Judge](https://arxiv.org/html/2412.12509v1)

v1 §3 对同回答独立重复实例化判分并估 McDonald’s omega，在单／多轮质量评测比较不同法。ω 表示所拟模型下的内部一致性，不是同外部真值的一致；确定性设置减少运行差异但稳定的误判仍会存在。judge、提示身份、重复成本和评分分布都要保留。

### [Seed-CTS: Unleashing the Power of Tree Search for Superior Performance in Competitive Coding Tasks](https://arxiv.org/html/2412.12544v1)

v1 方法和 LiveCodeBench-Hard 图 3、图 5，比较同一开源生成器的 rollouts 与独立生成及其检验；该策略优化的是可搜索程序空间，不是底座参数学习。最大 rollout 不是同等模型 token 或实际 wall clock，无测试或检验不可靠时的收益未建立，不能和不同模型／预算的 pass@1 直接排名。

### [EXIT: Context-Aware Extractive Compression for Enhancing Retrieval-Augmented Generation](https://arxiv.org/html/2412.12559v1)

v1 §3 和 §6.2–6.3 图 4–5 给出句子在原文语境中的判别及原顺序重组，并分别计压缩和生成延时。单 A100 的图 5 把检索不变排除在此次计时口径外；2WIKI 的正类召回有下降。压缩 token 数不是服务端到端节省或跨文档事实无损。

### [Falcon: Faster and Parallel Inference of Large Language Models through Enhanced Semi-Autoregressive Drafting and Custom-Designed Decoding Tree](https://arxiv.org/html/2412.12639v1)

v1 §3.2–3.4 与 §4 表 1、3–5 对照耦合训练、树结构及块宽。相同 H800 greedy 对比的 Falcon、Medusa、Eagle 与部分沿用原论文的基线证据权限不同；在 Vicuna-7B 一项设置，Eagle 的平均接受长度更高但 Falcon 墙钟倍率更大，说明 draft 成本不能略去。未核线上并发、采样或新硬件。

### [More Tokens, Lower Precision: Towards the Optimal Token-Precision Trade-off in KV Cache Compression](https://arxiv.org/html/2412.12706v1)

v1 §4–6 图 2、表 1 固定名义容量，比较 KV pruning、quantization 和二者组合；Llama-3-8B-Instruct 的 LongBench/NIAH 部分工作点中，保更多低位宽位置优于只保少量高精度位置，收益随应用、位置选择和预算而变。所列是容量—质量实验，不等 GPU kernel、性能或生产 SLO。Ch45 已明确 token 轴丢位置、feature 轴丢数值精度，两轴联合还需计布局、元数据与额外执行。

### [GIRAFFE: Design Choices for Extending the Context Length of Visual Language Models](https://arxiv.org/html/2412.12735v1)

v1 §2–3，尤其 §3.4–3.5，在固定视觉 token 数下比较帧分辨率与覆盖长度，较长时间跨度受益于更多帧，中程任务可能受益于提高单帧采样量。依赖 Qwen2-VL 背景和相应数据／位置扩展；短窗保持与长窗提升须分别验证。Ch23 已有按任务信息责任分视觉预算的论点，不能把参考配置直接搬作普适输入策略。

### [Efficient Diffusion Transformer Policies with Mixture of Expert Denoisers for Multitask Learning](https://arxiv.org/html/2412.12953v1)

v1 §3 与 §4 图 6、附录表 7 区分 token 条件路由、仅噪声条件路由；后者在固定去噪级的配置中可提前组合专家，切换时间或 schedule 要重算。五个环境汇总的归一化差很小且作者报告专家塌缩／方差限制。局部 FLOPs、质量和真实控制延迟不可互换。

### [VidTok: A Versatile and Open-Source Video Tokenizer](https://arxiv.org/html/2412.13061v1)

v1 §3.3–3.4 和 §4 表 4 将 FSQ、连续瓶颈与低分辨率预训后只改 decoder 拆开；不改 encoder 可保 token 接口，但 decoder 变化令最终像素不同。所测重构依赖数据、视频分辨率、帧率与带宽，不能外推给下游生成。Ch23 已阐明连续、离散表示与下游使用要分别验收。

### [LMUnit: Fine-grained Evaluation with Natural Language Unit Tests](https://arxiv.org/html/2412.13091v1)

v1 表 2–3 与人评图 3 比较分解式 unit tests 和人工总体 pairwise 偏好；所测试的标准项降低部分标注歧义。指标变动还受判据来源、模型训练数据和标注分工影响，高一致不等判据覆盖全部意图，也不认证自动评分器客观正确。

### [Are Your LLMs Capable of Stable Reasoning?](https://arxiv.org/html/2412.13147v1)

v1 §3.2/图 2 用每题有限重复样本中正确次数估计 k 次中至少达到指定比例的概率；高阈值与覆盖式 Pass@k 衡量不同目标。LiveMathBench 的答案与抽样协议为作者设置，同题不同运行若相关不能直接当独立新题。本处不采图注和正文的模拟样本数差异，也不从重复答对推出真实操作可靠性。Ch66 对两端及任务聚类已有明确分工。

### [SWAN: Preprocessing SGD Enables Adam-Level Performance On LLM Training With Significant Memory Reduction](https://arxiv.org/html/2412.13148v1)

v1 §3、§5–6 比较 Llama 规模语言训练中当步 GradNorm/GradWhitening 与 Adam 的累积统计。较少 token 达到相近 perplexity 是样本效率，额外矩阵变换、近似精度和跨设备放置改变每步成本；不是等价 Adam、相同 wall clock 或大规模拓扑的保证。Ch28 已把谱变换适用 regime 和原 optimizer 路线并列。

### [Compressed Chain of Thought: Efficient Reasoning Through Dense Representations](https://arxiv.org/html/2412.13171v1)

v1 §3–5、表 2 以学得的 contemplation tokens 参与后续解答，对照 full-chain、无中间 token 与 pause tokens；GSM8K 的 decode 耗时与准确率体现折中。额外训练、decoder 可读性、任务分布与推出的数学等价性是不同问题；没有证明可忠实还原真实内部推理或普遍同分加速。

### [DnDScore: Decontextualization and Decomposition for Factuality Verification in Long-Form Text Generation](https://arxiv.org/html/2412.13175v1)

v1 §3–5 表 1–2 对照单独分解、串行去语境化及联合产出；重写可以补足文本依赖，但补写内容与实际原文仍需分开考核。DecompScore、所用证据集合及自动 scorer 并非客观事实真值，长文不同域和来源时序变化不能继承原分数。

### [SafeAgentBench: A Benchmark for Safe Task Planning of Embodied LLM Agents](https://arxiv.org/html/2412.13178v1)

v1 benchmark 定义、评价结果和限制显示加入安全提示时，对危险需求的拒绝会上升，但也会误拒安全任务。模拟规划与真实控制硬约束是不同 Gate；不接纳模拟指标为物理安全或部署放行，亦不转述具体危险任务或操作。Ch26 已明确执行权和 safety envelope 不由模型规划的自报结果提供。

### [Feather the Throttle: Revisiting Visual Token Pruning for Vision-Language Model Acceleration](https://arxiv.org/html/2412.13180v1)

v1 §3.2–3.4 及 §4 的 FastV/PyramidDrop 对照，在需要定位和处理细节的任务里观察到偏差，而较粗粒度任务未必暴露它；token 保留采用的评分信号和裁剪位置应联看。计算节省口径、重复任务和硬件不可外推至通用视觉能力、同负载 GPU 延时或端到端 SLO。Ch23 已要求在保留压缩基线的同时单测空间细节而非只看整榜。

### [BiGR v2: Harnessing Binary Latent Codes for Image Generation and Improved Visual Representation Capabilities](https://arxiv.org/html/2410.14672v2)

v2 附录 B 用 T5-XXL 的投影序列表达作文本条件，类条件旧模型权重仍是初始化来源，新增样例见图 7–8；v1 没有此附录与文本分支。现有对照是定性，不能把类条件主表结果贴到文本任务；附录同时写单阶段和分三阶段训练，不把训练日程当成已复现 recipe，保留此口径不一致和未独立量化的边界。

### [MagicPIG v3: LSH Sampling for Efficient LLM Generation](https://arxiv.org/html/2410.16179v3)

本窗图 8 和 §5.2 限定三种部署工作点：16K 的 A100/34B、16K 的 L20/13B 与 96K 的模拟 RTX 4090/8B。相对此前报告的吞吐区间变化，新增边界不只是扩大一个标称倍率：不同成熟基线、模型、硬件和驻留路径决定收益；模拟路径的单请求 latency 不能拼到真实 GPU 的满载吞吐，也不能解释为生产 SLO。v3 原有采样估计／CPU 路径与新工作点边界分开，不采用摘要将模拟 4090 写得像实测的措辞。

### [Emma-X v2: An Embodied Multimodal Action Model with Grounded Chain of Thought and Look-ahead Spatial Reasoning](https://arxiv.org/html/2412.11974v2)

§4.4 图 4 对 ECoT 的空间关系半成功率优势由 v1 文字中的 43 改为 v2 的 29（百分比口径见原图）；§4.5 表 2 的仅微调 OpenVLA 退化上界文字从 25 改为 30，且表中区分总成功与半成功。修正适用于 12 项真实机器人任务的实验与另行挑选的少量消融项，不能把两个指标、两组任务或单一路径功劳拼成通用泛化。作者提出的过拟合解释不是独立因果验证，章节的控制权和动作执行边界无须随局部分数修订。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- [智谱 Research](https://www.zhipuai.cn/zh/research) 与 [MiniMax Research](https://www.minimax.io/blog)：当前站、发布档及官方组织的目标日检索不能提供同期日期段的完整原始研究目录。若取得能复查的官方当期目录、存档，或可精确归属的作者原件，分别只重开对应来源及受影响候选；不把没有可读历史原件写成零命中。
- 腾讯混元研究源及不可分割内容、用户指定的 OpenReview 记录仍在暂停范围内，不把作者或链接改名另找。只有用户解除暂停时才重开相应材料。AI for Science 不在本范围。

窗外线索：OpenAI Day 10 官方直播和 NVIDIA ReDrafter 工程公告均归北京时间 12-19，仅作 12-20 日报的初筛线索；以 12-20 博客更新指向的 Anthropic arXiv 载体与本窗作者正文是同一材料家族，不因此首次入选。上述不阻塞本窗。

## 6. 复核

复核者：主协调（非本日报作者）；Ch36 写后由未改书的日报作者复核。

结论：通过

逐项审查 30 家族的准入、精确版本、证据边界和 Books 处置；27 arXiv 项与原榜匹配（24 首稿、3 替换），3 机构公开事件以当时原件的时间及身份确认。重点区分 Day 9 的 API 契约、Anthropic 防御性评价语境、AISI 预部署快照与封装；不把三者并成上线安全证明。核 Echo 时间线构建顺序，修复书稿后经再审；核 MagicPIG 的模拟工作点、Emma-X 对照措辞纠正和 BiGR 仅定性文本分支，修订不重复评分。抽查旧载体（UniBench/ExploreToM）、实际修订与非实质替换、通用边缘任务和激活稀疏实验等排除；未遍历原榜所有 Replacement、运行代码或恢复暂停材料。现存历史目录缺口保持隔离。V3、引用、窗口和空白检查通过。
