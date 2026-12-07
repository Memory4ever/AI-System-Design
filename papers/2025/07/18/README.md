# Daily Research — 2025-07-18

**规范：** V3
**窗口：** 2025-07-17 ～ 2025-07-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T12:24:23+08:00

## 1. 结论

官方 CS 当日公告三栏 422 New／47 Cross／275 Replacement 已复取，以上是原榜记录而非候选；Advanced Search 实跑五组补检。当前作者分母 29 家族（24 New、0 Cross、5 重要 Replacement），均已读证（16 标准、13 局部深入）。SGV 分验误放与误拒，MTP 的生成数／步不是墙钟。PoTPTQ、IAM 保留表文差异；LiDPM 重算后比较方向翻转，正文仍冲突。Books 判定为 6 已有覆盖、21 仅报告、2 实际整合，整合项均已独立写后复核，整日独立复核已通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 Research](https://openai.com/research/)及[具名直播、发布与卡入口原件](../_sources/daily-20250719/INDEPENDENT_20261123.md)定点去重：直播 07-17 16:53:51 UTC，即北京 07-18 00:53:51，另两份正文档也在 07-18 BJT | 受阻 | 可证的公开发布事件属窗外；产品文自身精确上架仍仅有日级标签和窗外存档上界，不倒推本窗有独立正文。历史 Research 切片不代全目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与 [Newsroom](https://www.anthropic.com/news)，域限 07-16～18 的模型、Agent、可靠性题名；定点原页确认 [Claude 4 评价公告](https://www.anthropic.com/research/claude-4-cyber)标 07-15。 | 已检查 | 所得窄索引无可证实的本日技术稿；不审窗外安全正文，不称完整历史目录。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Publications](https://research.google/pubs/)、[Google Research 2025-07 月档案](https://research.google/blog/2025/07/)及 [ICML 2025 议程](https://research.google/conferences-and-events/google-at-icml-2025/)。月档 17 日两则为消费雷达测心率与地震预警，处在 07-10 与 07-22 条目间。 | 受阻 | 两则不属模型机制主线；ICML 展示并非首次公开。主要深度页现可见时间切片；Google Research 学术流只给年份，缺可定日论文目录或同窗具名原件，月档不代替。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)与[第 7 页](https://ai.meta.com/global_search/?page=7)、[第 8 页](https://ai.meta.com/global_search/?page=8)；两页直开均超时；定点问 [Wayback 可用性](https://archive.org/wayback/available?url=https%3A%2F%2Fai.meta.com%2Fresearch%2F&timestamp=20250717120000)，最近是 07-14，不打开窗外快照。站域窄检定点排除 [FAIR 进展 04-17](https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)和[投机解码 08-12](https://ai.meta.com/research/publications/efficient-speculative-decoding-for-llama-at-scale-challenges-and-solutions/)。 | 受阻 | 07-17 历史目录段未恢复。用正常可读、覆盖当日的官方历史索引或同窗官方档案定点重开，不判零命中。 |
| SRC-QWEN | [Qwen Blog 第 2 页](https://qwenlm.github.io/blog/page/2/)与域限查，由 07-22 Qwen3-Coder 到 06-27 Qwen TTS 覆盖本窗。 | 已检查 | 该官方 Blog 切片无当日条目；未启动其他日期。 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)、[API 变更记录](https://api-docs.deepseek.com/updates/)和域限查；变更记录从 08-21 V3.1 直接到 05-28 R1 更新。 | 已检查 | 该跨度无本日 API 变更；不能从 changelog 推出论文无遗漏。 |
| SRC-MOONSHOT | [官方博客](https://platform.kimi.com/blog)同时看到 07-11 K2 初始公开与 07-17 [Kimi Playground](https://platform.kimi.com/blog/posts/kimi-playground)；读发布全文并对 [Kimi K2 官方项目](https://github.com/MoonshotAI/Kimi-K2)区分产品和模型事件。 | 已检查 | 本日发布提供在调试界面选择预置工具、第三方 MCP 和调试可视化，未公开新的执行授权、sandbox/一致性协议或 K2 训练机制；同模型权重不重收。仅作发布事实，不以示例当性能、安全或工具契约证据。 |
| SRC-TENCENT-HUNYUAN | 用户要求完全停查；本轮没有任何该源请求。 | 受阻 | 不计覆盖，无待恢复入口。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)仅得当前站壳/泛入口，浏览结果未给 07-17 历史研究目录；[官方发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-4.5 项目](https://github.com/zai-org/GLM-4.5)和官方域限点查未定本日事件；[Wayback 可用性](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.zhipuai.cn%2Fzh%2Fresearch&timestamp=20250717120000)最近快照是 2026-06-28，不打开窗外快照。 | 受阻 | 缺带日期的 07-17 官方研究目录或同窗档案，不写零命中；当前仓库状态不能倒推出该日公开。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[官方英文论文页](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=0)和[Blog 页](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=2&count=20&order_desc=true&page_token=0)均为实际查询，`x-tt-locale: US`，各 18 个可见条目；论文日夹点 07-21/07-10，Blog 07-22/07-15 | 已检查 | 所查两流未见 07-17 条目。ICML 纪要 07-14，活动在 07-17 BJT，未见随活动新增正文；不以活动时间搬移旧稿，不外推整个作者论文池 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)、[Research](https://ernie.baidu.com/research/)、[历史 Blog 第 2 页](https://ernie.baidu.com/blog/page/2/)和 07-17 域限；定点 [ERNIE 4.5 官方发布](https://ernie.baidu.com/blog/posts/ernie4.5/)。 | 已检查 | 4.5 发布 06-30，域限切片无当日技术说明；当前研究总页不等完整历史。 |
| SRC-XIAOMI-MIMO | [MiMo 官方页](https://mimo.xiaomi.com/)及[论文目录](https://mimo.xiaomi.com/papers/)；官方页 Papers 从 09-19 跨到 06-04 MiMo-VL、05-12 MiMo。 | 已检查 | 可见论文目录不见本窗；仓库建档不作公开日。 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog)、[中文 Research](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)，中英原域限 07-17；核[研讨会](https://www.minimax.io/news/minimax-m1-technical-seminar-2)与[Together 上线](https://www.minimax.io/news/minimax-m1-now-available-on-together-ai)。 | 受阻 | 分别 07-14 与 07-23，不能将相邻发布的模型归本日。现行 Agent 页转向 Code，缺当窗正式技术历史序列；只能由可定日的技术材料补证。 |
| SRC-ARXIV | [当日官方三栏与 Advanced Search](../_sources/daily-20250718/ARXIV_DISCOVERY.md)、[三个首批精确 New](../_sources/daily-20250718/CALIBRATION.md)。 | 已检查 | 原榜三栏与五组补检已采；按主题点核止 New #422、Cross #469、Replacement #744，具名尾批和重要修订已处置。不是 744 条逐审。不使用 Catchup。 |
| SRC-OPENREVIEW | New #36 标记触发：[ICML](https://icml.cc/Conferences/2025)、[MAS Workshop](https://mas-2025.github.io/MAS-2025/)及 [OpenReview workshop 入口](https://openreview.net/group?id=ICML.cc%2F2025%2FWorkshop)；[PMLR 267](https://proceedings.mlr.press/v267/)正式发表日 10-06。 | 受阻 | ICML 会期 07-13～19，MAS 07-18 且非档案会议。已跟至 MAS 组入口与作者页，仍未定位带早公开日期的同稿；原榜 v1 定本日公开，不能以会期或截稿日回填。 |
| SRC-LLAMA-CPP | [项目原站](https://github.com/ggml-org/llama.cpp)及 [EC-SpMV v1 §8.4](https://arxiv.org/html/2507.12205v1)。只核端侧实验 runtime 身份。 | 已检查 | 不是新的上游 release；实验精确 commit 未给，不声称代码已核或生产已验证。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Let's Think in Two Steps: Mitigating Agreement Bias in MLLMs with Self-Grounded Verification](https://arxiv.org/abs/2507.11662v1) | 2025-07-17 | 将成功条件生成移到轨迹输入前，分验错误放行与误拒；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [判据与判决各自可见范围](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-从被动-scorer-演进为有预算的-evidence-acquisition-policy)，独立写后通过 |
| [Your LLM Knows the Future: Uncovering Its Multi-Token Prediction Potential](https://arxiv.org/abs/2507.11851v1) | 2025-07-17 | 同底座共存原 AR 与多个草稿位置，以 target 验证和额外位置分配提案；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [PoTPTQ: A Two-step Power-of-Two Post-training for LLMs](https://arxiv.org/abs/2507.11959v1) | 2025-07-17 | 协同码制、校准与局部反量化代价；2 + 2 + 2 = 6 | 深入完成 | 仅报告：局部 kernel 表文冲突与受限质量对照，不采端到端倍率 |
| [EC-Diff: Fast and High-Quality Edge-Cloud Collaborative Inference for Diffusion Models](https://arxiv.org/abs/2507.11980v1) | 2025-07-17 | 误差校正与端云交接时间独立调节；2 + 2 + 2 = 6 | 标准完成 | 仅报告：传输为估算，局部质量反退 |
| [PRISM: Distributed Inference for Foundation Models at Edge](https://arxiv.org/abs/2507.12145v1) | 2025-07-17 | 以片段均值减少分区交互，同时保因果边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型、近似和网络范围有限 |
| [Toward Efficient SpMV in Sparse LLMs via Block Extraction and Compressed Storage](https://arxiv.org/abs/2507.12205v1) | 2025-07-17 | 在稀疏率之外核块提取、索引宽度和 padding 的联动；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Characterizing State Space Model (SSM) and SSM-Transformer Hybrid Language Model Performance with Long Context Length](https://arxiv.org/abs/2507.12442v1) | 2025-07-17 | 消费级和嵌入式设备的权重、KV、算子切片，显示长度下方向交叉；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Symbiosis: Multi-Adapter Inference and Fine-Tuning（v2）](https://arxiv.org/abs/2507.03220v2) | 2025-07-17 | 新增 CPU／GPU client 的容量反例和同批长短干扰；重要修订，不重复评分 | 深入完成 | 仅报告：已有 split execution 的新资源对照，不采安全保证 |
| [TRIM: Token Reduction and Inference Modeling for Cost-Effective Language Generation（v4）](https://arxiv.org/abs/2412.07682v4) | 2025-07-17 | 新增 NaDA 叙述任务，沿用恢复指标分验所测人群和任务的反侧；重要修订，不重复评分 | 深入完成 | 仅报告：版本内恢复评估，非透明无损加速 |
| [MapIQ: Benchmarking Multimodal Large Language Models for Map Question Answering](https://arxiv.org/abs/2507.11625v1) | 2025-07-17 | 地图表达与任务人口分层，检查视觉主题不变时的扰动响应；2 + 1 + 2 = 5 | 标准完成 | 仅报告：地图扰动和模型视觉评分的局部诊断 |
| [General Modular Harness for LLM Agents in Multi-Turn Gaming Environments](https://arxiv.org/abs/2507.11633v1) | 2025-07-17 | 同游戏分别比较感知与记忆，保留完整脚手架反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：四类游戏的模块消融 |
| [IAM: Efficient Inference through Attention Mapping between Different-scale LLMs](https://arxiv.org/abs/2507.11953v1) | 2025-07-17 | 小模型注意力近似替换指定层，测额外状态与节省的权衡；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [跨模型近似注意力不等价复用 KV](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#任意-chunk-复用必须先修复-position-与-conditioning-seam)，独立写后通过 |
| [EgoVLA: Learning Vision-Language-Action Models from Egocentric Human Videos](https://arxiv.org/abs/2507.12440v1) | 2025-07-17 | 统一视频动作监督后仍需目标机器人示教，靠消融区分迁移与部署；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Inversion-DPO: Precise and Efficient Post-Training for Diffusion Models](https://arxiv.org/abs/2507.11554v1) | 2025-07-17 | 用可反转的样本轨迹替换训练中的噪声近似，测试步骤与制备权衡；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限扩散偏好训练对照 |
| [CRABS: A syntactic-semantic pincer strategy for bounding LLM interpretation of Python notebooks](https://arxiv.org/abs/2507.11742v1) | 2025-07-17 | 静态语法限定候选，让模型只判数据流未决项；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态依赖推断及整图限制 |
| [Tracing Facts or just Copies? A critical investigation of the Competitions of Mechanisms in Large Language Models](https://arxiv.org/abs/2507.11809v1) | 2025-07-17 | 加入正确上下文对照，区分压制复制和识别错误；2 + 2 + 2 = 6 | 深入完成 | 仅报告：局部机制反证，非真实性保护 |
| [LiDPM: Rethinking Point Diffusion for Lidar Scene Completion（v2）](https://arxiv.org/abs/2504.17791v2) | 2025-07-17 | 重新计算 Voxel IoU 后关键比较方向翻转；重要修订，不重复评分 | 深入完成 | 仅报告：评价版本修订与正文冲突 |
| [Can We Predict Alignment Before Models Finish Thinking? Towards Monitoring Misaligned Reasoning Models（仅防御）](https://arxiv.org/abs/2507.12428v1) | 2025-07-17 | 将行为预测限在所测防御信号，并与文本监测作对照；2 + 2 + 2 = 6 | 深入完成 | 仅报告：风险传感观察，不是防护或因果保证 |
| [Hallucination Detox: Sensitivity Dropout (SenD) for Large Language Model Training（v4）](https://arxiv.org/abs/2410.15460v4) | 2025-07-17 | 新增下游分项揭示代理改善仍可伴能力退化；重要修订，不重复评分 | 深入完成 | 仅报告：局部训练与持出回归的反证 |
| [Vamba: Understanding Hour-Long Videos with Hybrid Mamba-Transformers（v2）](https://arxiv.org/abs/2503.11579v2) | 2025-07-17 | 新增删除半数视频 token 的显存及多任务反侧；重要修订，不重复评分 | 深入完成 | 仅报告：现有混合 decoder 的固定预算实例 |
| [Marco-Bench-MIF: On Multilingual Instruction-Following Capability of Large Language Models](https://arxiv.org/abs/2507.11882v1) | 2025-07-17 | 用平行本地化对照拆开整题成功与单约束；2 + 2 + 2 = 6 | 深入完成 | 仅报告：同语平行切片，非通用语言排名 |
| [Hyperphantasia: A Benchmark for Evaluating the Mental Visualization Capabilities of Multimodal LLMs](https://arxiv.org/abs/2507.11932v1) | 2025-07-17 | 四类可判视图任务拆分任务难度及外部视觉依赖；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同规则任务及人评口径 |
| [PolyChartQA: Benchmarking Large Vision-Language Models with Multilingual Chart Question Answering](https://arxiv.org/abs/2507.11939v1) | 2025-07-17 | 同步本地化图中文字和问答，分验数值与文字输出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定图表体裁与语言组 |
| [RODS: Robust Optimization Inspired Diffusion Sampling for Detecting and Reducing Hallucination in Generative Models](https://arxiv.org/abs/2507.12201v1) | 2025-07-17 | 把局部生成异常的发现与复算纠正分开核算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定图像缺陷与求解器对照 |
| [Compositional Discrete Latent Code for High Fidelity, Productive Diffusion Models](https://arxiv.org/abs/2507.12318v1) | 2025-07-17 | 给定真实条件重建与从零生成条件的难度可反向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同表的生成／重建反侧 |
| [Beyond Single Models: Enhancing LLM Detection of Ambiguity in Requests through Debate](https://arxiv.org/abs/2507.12370v1) | 2025-07-17 | 分验共识后与全部请求的成功，并给强单模型反侧；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`AGENT-MULTI-AGENT`，[Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Assessing the Value of Visual Input: A Benchmark of Multimodal Large Language Models for Robotic Path Planning](https://arxiv.org/abs/2507.12391v1) | 2025-07-17 | 同任务规则比较文字与图像接口，并区分有效与最优；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成网格，不外推实机 |
| [AutoVDC: Automated Vision Data Cleaning Using Vision-Language Models](https://arxiv.org/abs/2507.12414v1) | 2025-07-17 | 分解疑错标签发现和复核，显示前段召回限制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人工合成标签错误，不替代真实持出 |
| [LLM-Based Config Synthesis requires Disambiguation（仅防御）](https://arxiv.org/abs/2507.12443v1) | 2025-07-17 | 配置语义冲突要经独立审查与澄清，不以语法正确替代；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING`，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |

## 4. 证据与知识整合

以下是各候选的精确版本证据与处置，不是实验复现；其中 SGV、IAM 的实际 Books 正文及邻接已通过独立复核。

### [Let's Think in Two Steps: Mitigating Agreement Bias in MLLMs with Self-Grounded Verification](https://arxiv.org/abs/2507.11662v1)

“独立”是成功条件先于被评轨迹，不是独立模型或自动真值。Tab. 2 的两类误判反向变化，Tab. 3 的模拟闭环还付出额外调用。[原证与 Ch66 差额](../_sources/daily-20250718/REVIEWS.md#11662-sgv)。

### [Your LLM Knows the Future: Uncovering Its Multi-Token Prediction Potential](https://arxiv.org/abs/2507.11851v1)

mask forward 的草稿与基座 next-token 信号共存；每一步依 target 证实才提交。二次分支增加计算位置，Tab. 1 的生成数／步数不是墙钟、通用无损或服务吞吐。[原证与 Ch48 对照](../_sources/daily-20250718/REVIEWS.md#11851-apple-mtp)。

### [PoTPTQ: A Two-step Power-of-Two Post-training for LLMs](https://arxiv.org/abs/2507.11959v1)

表 6 给的是 warp cycles；正文另一处的 4090 倍率不同，保留冲突，只采用表的受限计量，不能据此批准完整 GEMM 或服务收益。[原证与 Ch49 对照](../_sources/daily-20250718/REVIEWS.md#11959-potptq)。

### [EC-Diff: Fast and High-Quality Edge-Cloud Collaborative Inference for Diffusion Models](https://arxiv.org/abs/2507.11980v1)

单 A800 模拟两段，少做强模型去噪并按残差校正；两段的画质误差与模型传输不等同端云部署实测。 [精确版本证据及 owner 比较](../_sources/daily-20250718/REVIEWS.md#11980-ec-diff)。

### [PRISM: Distributed Inference for Foundation Models at Edge](https://arxiv.org/abs/2507.12145v1)

应分别报传输字节、每卡计算与给定网络的时延；最强压缩也有质量回退。 [精确版本证据及 owner 比较](../_sources/daily-20250718/REVIEWS.md#12145-prism)。

### [Toward Efficient SpMV in Sparse LLMs via Block Extraction and Compressed Storage](https://arxiv.org/abs/2507.12205v1)

较窄 delta 需要 padding，未必省存储；模型内核的收益也不能抵扣 70% 剪枝的 perplexity 退化。 [精确版本证据及 owner 比较](../_sources/daily-20250718/REVIEWS.md#12205-ec-spmv)。

### [Characterizing State Space Model (SSM) and SSM-Transformer Hybrid Language Model Performance with Long Context Length](https://arxiv.org/abs/2507.12442v1)

所测存得下的长度与 TTFT 不等同任务质量或普遍的架构差距。 [精确版本证据及 owner 比较](../_sources/daily-20250718/REVIEWS.md#12442-ssm-长上下文)。

### [Symbiosis: Multi-Adapter Inference and Fine-Tuning（v2）](https://arxiv.org/abs/2507.03220v2)

已有共享冻结主干和分置执行，本日只收新对照。CPU 卸载支撑更多请求但逐请求更慢；租户资源独立不等同机密性。 [精确版本证据及 owner 比较](../_sources/daily-20250718/REVIEWS.md#250703220v2-symbiosis)。

### [TRIM: Token Reduction and Inference Modeling for Cost-Effective Language Generation（v4）](https://arxiv.org/abs/2412.07682v4)

新增 NaDA 叙述评价，词级对齐 F1 由 v3 沿用，不把 19.41% token 差等同净费用或实际墙钟。 [精确版本证据及 owner 比较](../_sources/daily-20250718/REVIEWS.md#241207682v4-trim)。

### [MapIQ: Benchmarking Multimodal Large Language Models for Map Question Answering](https://arxiv.org/abs/2507.11625v1)

改变图例、方向和配色可暴露失败，但部分切片同时改题目，不能凭聚合分数识别唯一视觉原因。 [精确版本证据及 owner 比较](../_sources/daily-20250718/REVIEWS.md#11625-mapiq)。

### [General Modular Harness for LLM Agents in Multi-Turn Gaming Environments](https://arxiv.org/abs/2507.11633v1)

模型、游戏和支持模块交互，完整脚手架并非逐切片更好。Workshop 日期不代 arXiv 日期。 [精确版本证据及 owner 比较](../_sources/daily-20250718/REVIEWS.md#11633-modular-harness)。

### [IAM: Efficient Inference through Attention Mapping between Different-scale LLMs](https://arxiv.org/abs/2507.11953v1)

映射注意力不是复用另一模型的 KV；长上下文内存栏的原值和百分比不一致，未采百分比总保证。 [精确版本证据及 owner 比较](../_sources/daily-20250718/REVIEWS.md#11953-iam)。

### [EgoVLA: Learning Vision-Language-Action Models from Egocentric Human Videos](https://arxiv.org/abs/2507.12440v1)

未做机器人后训练时仿真零成功，换未见背景不等换真实本体。 [精确版本证据及 owner 比较](../_sources/daily-20250718/REVIEWS.md#12440-egovla)。

### [Inversion-DPO: Precise and Efficient Post-Training for Diffusion Models](https://arxiv.org/abs/2507.11554v1)

反转制备、偏好评分与训练都付费，不把接近同分所需步数当总墙钟。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#11554-inversion-dpo)。

### [CRABS: A syntactic-semantic pincer strategy for bounding LLM interpretation of Python notebooks](https://arxiv.org/abs/2507.11742v1)

模型未决项、整图正确率与真实运行是不同分母。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#11742-crabs)。

### [Tracing Facts or just Copies? A critical investigation of the Competitions of Mechanisms in Large Language Models](https://arxiv.org/abs/2507.11809v1)

事实是上下文内容时也可能被压掉，头干预方向不自动证实事实识别。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#11809-tracing-facts)。

### [LiDPM: Rethinking Point Diffusion for Lidar Scene Completion（v2）](https://arxiv.org/abs/2504.17791v2)

同一 0.2 m 切片更正后胜负翻转，但 v2 叙述未都更新。不重计机制，不采真实道路保障。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#250417791v2-lidpm)。

### [Can We Predict Alignment Before Models Finish Thinking? Towards Monitoring Misaligned Reasoning Models（仅防御）](https://arxiv.org/abs/2507.12428v1)

有限白盒读数能比文本更早联系到评审标签，不证明可泛化告警或真实风险确定。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#12428-提前监测仅防御)。

### [Hallucination Detox: Sensitivity Dropout (SenD) for Large Language Model Training（v4）](https://arxiv.org/abs/2410.15460v4)

新版反侧限制了“代理改善等于整体质量提升”：作者 Tab. 3 的单切片回退不能由平均概述略去。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#241015460v4-send)。

### [Vamba: Understanding Hour-Long Videos with Hybrid Mamba-Transformers（v2）](https://arxiv.org/abs/2503.11579v2)

同表的 token 削减带来显存下降，但两项质量回退；不得据此补等质量墙钟。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#250311579v2-vamba)。

### [Marco-Bench-MIF: On Multilingual Instruction-Following Capability of Large Language Models](https://arxiv.org/abs/2507.11882v1)

同语机翻和本地化改变了难度与可判约束；原文泛称的方向不能覆盖所列样本，整题与单约束分别计数。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#11882-marco-bench-mif)。

### [Hyperphantasia: A Benchmark for Evaluating the Mental Visualization Capabilities of Multimodal LLMs](https://arxiv.org/abs/2507.11932v1)

简单几何与规则复杂的可判任务表现可完全不同，外部视觉输入和各任务的人类基线应分开；不能由行为分数证明模型有心象。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#11932-hyperphantasia)。

### [PolyChartQA: Benchmarking Large Vision-Language Models with Multilingual Chart Question Answering](https://arxiv.org/abs/2507.11939v1)

将问题、图和判分口径共同改动会改变有效样本支持；少样本示例的效果在同族不同规模方向不一。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#11939-polychartqa)。

### [RODS: Robust Optimization Inspired Diffusion Sampling for Detecting and Reducing Hallucination in Generative Models](https://arxiv.org/abs/2507.12201v1)

所测的是图像结构缺陷，检出与最终修复分母不同；额外复算用延时换残余错误，不能泛化为事实幻觉或服务结果。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#12201-rods)。

### [Compositional Discrete Latent Code for High Fidelity, Productive Diffusion Models](https://arxiv.org/abs/2507.12318v1)

同一设置中，离散条件改善生成不保证改善重建；不据多样性代理宣布对开放分布的可组合保证。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#12318-discrete-latent-code)。

### [Beyond Single Models: Enhancing LLM Detection of Ambiguity in Requests through Debate](https://arxiv.org/abs/2507.12370v1)

达成共识后的条件成功率不能作全部请求的收益，且强单模型可能反退；Ch82 已独立处理共识、未达成与兜底。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#12370-ambiguity-debate)。

### [Assessing the Value of Visual Input: A Benchmark of Multimodal Large Language Models for Robotic Path Planning](https://arxiv.org/abs/2507.12391v1)

在固定网格切片中加图不稳定增益；仅在有效路径上的最优率不能替代成功率，实验也不证明真机安全。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#12391-视觉路径评价)。

### [AutoVDC: Automated Vision Data Cleaning Using Vision-Language Models](https://arxiv.org/abs/2507.12414v1)

上游疑错候选限定可纠正范围；人工注入错误的 F1 不能代表自然标注、误改或实车表现。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#12414-autovdc)。

### [LLM-Based Config Synthesis requires Disambiguation（仅防御）](https://arxiv.org/abs/2507.12443v1)

局部有效的变更仍需独立验证意图和作用范围；仅用受限原型说明防御门槛，Ch78 已有分层授权与结果验证，不采操作。 [精确原证与处置](../_sources/daily-20250718/REVIEWS.md#12443-clarify仅防御)。

## 5. 缺口与下一步



**Books 验收。** SGV 与 IAM 的两处正文、相邻论证和精确 v1 已经[独立写后复核](../_sources/daily-20250718/REVIEW_EPICURUS.md)，不重做，也不以写后复核替代日报的来源和候选验收。

**本窗终态保留项。** Meta、Z.ai 研究目录，Google 日级学术流和 MiniMax 技术史缺片，按 §2 仅在可定当窗的原件或具名正文恢复时重开。[OpenReview #36](../_sources/daily-20250718/REVIEWS.md#11633-modular-harness)仅隔离会前首公开线索；如有带公开时间的同核心 forum 或作者稿再重开，不给早公开日作结论。混元完全停查，仅明确授权后才重开。外部保留均不用于正面证据，不进入 Books，不支撑无遗漏断言。

**窗外与未定点。** ChatGPT agent 官方直播是北京时间 07-18 00:53:51；标 07-17 的发布页没有可区分的窗内早公开证据，不迁入本报告。只以正文同核心的官方发布时间或带时区的同时代官方发布存证重开此项；无须再扫站。ICML 是事件线索，不用会期替代稿件日期。

## 6. 复核

复核者：Epicurus（非日报作者，日级综合复核）、主会话（首批准入、来源和具名排除）。
结论：通过

范围：[独立日级综合核准](../_sources/daily-20250718/REVIEW_EPICURUS_EVIDENCE.md#f--日级综合核准通过)对账 29 个精确候选、两处实际 Books 写后、公开窗口、来源与分层排除；TRIM 的版本归因与 RODS 的图文冲突已修正并回读。不可恢复项见 §5，不以普通抽样代替全量。V3 结构与一致性校验通过，不替代独立证据复核。
