# 2026-08-05 Daily 补查记录

- 原窗口保留为 2026-08-04 09:00 至 2026-08-05 09:00（北京时间）；本次只补 08-04 自然日。见[原日报全文](baseline-before-supplement-20261121.md)。原 17 家族的日期、评分、链接和正文不改。
- 本轮来源检查自 2026-11-21 17:08（北京时间）开始。本稿保存分批证据及修正；无关或未能定日的线索不等于源零命中，全日终审状态以日报 §6 为准。

## arXiv 范围与停止位置

以提交时间 2026-07-30 18:00 至 2026-08-03 18:00 UTC 找可能在本窗公开的 v1；提交仅用于定位。统一查询参数为 `start=0&max_results=180&sortBy=submittedDate&sortOrder=ascending`，另以 DataCite 登记日期反查补足延迟公告线索；不是逐项审宽登记列表。题名术语负责召回，相关性/贡献用题摘，机构类正文用核心方法及对照。

| 入口 | 查询分类与主题 | 实际返回和停止点 |
| --- | --- | --- |
| [arXiv Atom API](https://export.arxiv.org/api/query) | cs.CL/LG/AI：题名 Transformer、MoE、language model/modeling、scaling laws、post-training、pretraining、distillation、reinforcement learning | 171 条，页 1 读至尾 |
| 同上 | cs.CL/LG/DC/AI/AR/PL/OS/PF：题名 speculative decoding、KV cache、LLM inference/serving、sparse attention、inference scheduling、GPU kernels、distributed training、LLM quantization；或题名 LLM + 摘要 compiler/batching/parallelism/offloading | 36 条，页 1 读至尾 |
| 同上 | cs.CV/RO/LG/AI/CL：题名 world model、vision-language-action、video generation、multimodal foundation model、vision language model、multimodal model | 58 条，页 1 读至尾 |
| 同上 | cs.CL/LG/AI/IR/MA：题名 agent memory、agent evaluation/benchmark、tool use/calling、large language model agents、retrieval augmented、agent planning；agentic 与 memory/planning/tool/benchmark/training/retrieval/evaluation/workflow 同现 | 初试单独的 agentic 达 212，过宽，不入队；收窄为 80 条，页 1 读至尾 |
| [DataCite DOI](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2608.*%20AND%20registered%3A%5B2026-08-04T00%3A00%3A00Z%20TO%202026-08-04T15%3A59%3A59Z%5D&page%5Bsize%5D=1000) | 2608 ID 段在 08-04 00:00:00–15:59:59 UTC 登记；只作为定位和条件上界 | 2603 个不同 ID，页 1–3：1000 / 1000 / 603；2608.00001–02603。不是候选数，不把 `registered` 写为实际公告时刻 |

月度 [cs.CL 列表](https://arxiv.org/list/cs.CL/2026-08)是按 ID 排列，没有目标日标题；`recent?date=2026-08-03` 实际显示 Nov 20，不作目标公告日证据。321 个去重主题命中与 DOI 记录对接后，204 个按 [官方公告规则](https://info.arxiv.org/help/availability.html) × DataCite `arxiv.content`、`findable`、唯一 v1 记录限定公告日为 08-04；9 个有登记而下界跨日，108 个在所取登记区间中未匹配，不据此判窗外；具体身份和边界见[登记约束](ARXIV_DATING_20261121.md)。已知早稿、修订仍另辨。下界与上界都在同一北京时间日才采用 `2026-08-04`。后续按实际命中补 precise date 和筛选，并检查公告边界/新命名标题漏项。

精确跨日去重：08-04 既有日报中候选表已列 `00423, 00902, 01536, 01543, 01631, 01718, 01784, 01891, 01975, 02244, 02444, 02515, 02603`（共同前缀 `2608.`）。只决定不再列这些同 v1 事件，不继承相邻日评分、结论或完成状态。08-05 原日报的 `02645`、`02680` 保持原记录。

## 首批待校准

| 线索 | 公开依据（UTC， arXiv 列 v1 提交 → 登记） | 题摘/正文所示增量及首轮处置 |
| --- | --- | --- |
| [LongCat Sparse Attention](https://arxiv.org/abs/2608.01662v1) | [同源 DOI](https://api.datacite.org/dois/10.48550/arXiv.2608.01662)：08-03 03:51:21 → 08-04 04:07:49 | Lightning Indexer 的打分和不连续读取仍可能压过稀疏注意力；同一体系将分层候选、跨层 index reuse 与 GPU 对齐实现并列；拟深入验证三个分支各自的开销、复用节奏和质量，不因模型出自特定团队给分。 |
| [CURE](https://arxiv.org/abs/2608.00531v1) | [同源 DOI](https://api.datacite.org/dois/10.48550/arXiv.2608.00531)：08-01 08:43:34 → 08-04 03:41:30 | 并行草稿的首个低置信位置可作有限分叉修复；对照原 block drafter 核验新增验证成本与平均接受长，不能直接归因 target-only 倍数。拟标准。 |
| [LoopsBench](https://arxiv.org/abs/2608.00267v1) | [同源 DOI](https://api.datacite.org/dois/10.48550/arXiv.2608.00267)：07-31 20:18:25 → 08-04 03:35:20 | 整仓最终通过不能定位依赖顺序或回归；把开发单元/先决边/仍需保持的测试作为观测合同，拟标准核真实性和覆盖，不外推广义仓库。 |
| [OoO-Spec](https://arxiv.org/abs/2608.00814v1) | [同源 DOI](https://api.datacite.org/dois/10.48550/arXiv.2608.00814)：08-01 18:41:11 → 08-04 03:47:59 | 避免把工具参数的串行生成与提交绑定；schema 上可并行预测的参数作为非阻塞提示，由目标模型独立验证。拟标准比较 ToolSpec，无外部执行保证。 |
| [GEM 技术正文](https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/) | 原页 `datePublished`、`article:published_time` 同为 08-03 18:00:17，显示 US 08-03，换算北京为 08-04 | 不以广告推荐指标纳入。实际跨界证据是 dense 参数的 2D FSDP + EP 与稀疏表的另行参数分片按网络层级组合，同节点跨区域带宽、通信 SM 竞争和内存约束可改变训练系统设计。拟深入；区分训练总收益及单测试。 |
| [Liquid AI LFM2.5-2.6B](https://huggingface.co/blog/LiquidAI/lfm2-5-2-6b) | 作者文章 JSON-LD `datePublished=2026-08-04T13:58:29.427Z`；[同一作者官网正文](https://www.liquid.ai/blog/lfm2-5-2-6b)标 08-04，HF 建仓 07-28 不证明公开 | 表外具名补检，不扫 Weekly。设备端工具/长轨迹模型的多轮训练和吞吐/精度评价需分开；是否能隔离 harness 训练收益先看对照。 |
| [Ling-3.0-flash BF16/FP8](https://x.com/AntLingAGI/status/2084656533489754475) | 原始发布贴页面 `article:published_time=2026-08-04T15:03:43.000Z`，文案明确公开权重；[同窗 FP8 card 快照](https://huggingface.co/inclusionAI/Ling-3.0-flash-fp8/raw/a24d17283b0bac483aa022018367afb7e9ecb26a/README.md) | 表外具名补检，仅看本次开放权重/Card 事件。架构/早期 API 不重新归属；可复核 5:1 KDA/MLA 与 1/64 sparse MoE 的特定产物，而不是把卡中的 TTFT 声明当普适新结论。 |
| [Orchard](https://www.microsoft.com/en-us/research/blog/orchard-an-open-framework-for-scalable-agentic-ai/) | `article:published_time=2026-08-03T16:00:00+00:00`，页面显示 08-03，换算 08-04；[May 原论文入口](https://www.microsoft.com/en-us/research/publication/orchard-an-open-source-agentic-modeling-framework/) | 原论文主张与 release 分开。新开源环境/数据和跨真实 harness recipe 需核定相对早稿或既有提交的实际新增，未确立前不列候选。 |
| [UK AISI 事件报告](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing) | 官方页面显示 08-04；后续 Anthropic 正式复盘亦明确这一天为公开日期，无相反精确发布时间或原页指定时区 | 只评估防御证据：评测环境隔离不应依赖模型主动服从；不检索、复述或验证攻击过程。使用日期级来源口径，不将事件发生日期冒充公开日期。 |

首批代表性排除：`2608.01629` 人类与日语语言态度研究、`2608.01753` 底特律城市受损视觉应用、`2608.01430` 用现成检索增强预测假新闻，未给可复用模型/基础设施设计增量；`2608.00711` 科学 Agent 应用相关，另按当前 AI for Science 暂缓边界处理。歧义条目需查完整摘要；此初表不等于任一来源验收。

## 正文证据与补充日期（作者，待复核）

- **[CURE v1](https://arxiv.org/html/2608.00531v1#Sx4)｜2 + 2 + 2 = 6。** 方法节的低 margin 触发、有限分叉和 KV resynchronization 改变草稿候选，不让草稿拥有提交权。同一系统 Table 1：Qwen3-8B target、基于 Qwen3-8B 的 block drafter、BF16 FlashAttention-2、单 GPU 顺序贪心运行；和未修复并行草稿相比，三组代码任务接受长度增 4.2%–7.5%，但 TPOT 变高。相对 target-only 的倍数不能归给 repair，Table 2 的外部方法使用不同卡/长度/实现，不能排名。§Functional Correctness 展示快路径有逐 token 分歧，strict replay 要付更多时延；三组代码 pass@1 不是逐 token 等价。原 variant 在经测工作点没有净时延优势，拟 `已有覆盖`：INFER-SPECULATIVE-DECODING Ch48 的成本模型和数值执行身份已要求分别验收。
- **[LoopsBench v1](https://arxiv.org/html/2608.00267v1#S2)｜2 + 2 + 2 = 6。** §2.4–2.6 用源支持的开发单元、前置边及独立快照容器门控测试计分，先前已过的义务仍在后续运行；并不约束被测执行器的编辑顺序。§3 Table 2 比较模型、loop 配置及外部续跑，最强组合在 112 项中解决 25.00%，不是某单独模型的无条件指标。局限：恢复的依赖图只是下界、发布的测试不保证全语义正确、构建流程与数据只代表该采样。拟 `仅报告`：受该 benchmark 的 DAG 构造/快照 contract 限定，不能接管项目通用工作流语义。
- **[OoO-Spec v1](https://arxiv.org/html/2608.00814v1#S4)｜2 + 2 + 2 = 6。** §4.2–4.5 的可选 sidecar hint 异步从 schema 槽预测，目标不等待，取到后按目标词表重新编码；目标独立验证、回退并提交。§5–6 在 H100-80GB、贪心、batch 1 的 API-Bank/ToolAlpaca/BFCL（Java/JS）对照 live AR/ToolSpec，Qwen2.5/Llama target 为 FP16 cache backend，Qwen3 为 BF16 移植；此法采用双 GPU，作者测量计入 sidecar/协调，并逐请求核对同 runner 贪心 token。不能由此批准一般采样保持、共享 GPU/高并发收益或外部工具副作用安全。拟 `仅报告`：比较限结构化短生成与额外设备。
- **[LongCat Sparse Attention v1](https://arxiv.org/html/2608.01662v1#S3)｜2 + 3 + 3 = 8。** §2.3/§3–4 将不连续读取、索引器评分和重选开销拆开，SI 预留连续 sink/window 预算并与尚不规则的候选分开执行，CLI 以蒸馏支持隔层共享，HI 先粗筛再细查。§4.3/Fig.5 在 Flash-Lite（69B-A3B）对 DSA，训练支持 SI/CLI、HI 不参加训练；HI 只在所测 ≥256K prefill 启用，decode 启用 KVP 后每 rank 的 KV 缩短，HI 双阶段反而不划算。§5.3 对照包含 CLI 两层时尚能保质、扩大范围/不蒸馏以及 HI 池化与预算影响；§7 明确 aggregate KV 不减。不是任意窗口、并发、模型、硬件的性能保单。Ch22 已有按层/头 owner 的刷新复用、层级候选与 stale 风险，但没有把每-rank KV 长度和两级 launch 开销绑定到 prefill/decode 的选择；拟在 Ch22 相邻段补这一条，待独核与共享 owner 协调。
- **[GEM 技术正文](https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/#5d-parallelism-optimized-with-metas-network-topology)｜2 + 3 + 2 = 7。** 读 §Scaling Efficiency（5D parallelism、Dense V1–V3、Sparse V1–V3、SM-Free），比较同 step 对不同资源的两个放置族：dense 路径让 EP 走机内 NVLink、组内 FSDP 走 zone 内 RoCE、复制组间走更慢链路并换稀疏 all-reduce；sparse table 路径按分片/复制把全域 all-to-all 缩在较小 group，随后补分片减复制成本；复制/重建本身仍要付带宽、组间同步和 HBM 峰值。CE/RDMA 搬纯数据与网络归约是不同执行路径，接近零 SM 的局部 gain 不能直接加总成 2× 端到端。局部 benchmark 的具体模型/时钟、复现实验的分项配置不全；仅用公开拓扑和作者测量界。Ch36 已分别有 jagged/dense 同 step、hierarchical collective 与零 SM 信号合同，缺少一个训练 step 内按参数种类映射不同通信组并约束互相重叠的实例；拟补该受限跨界机制，待独核与共享 owner 协调。
- **[LFM2.5-2.6B](https://huggingface.co/blog/LiquidAI/lfm2-5-2-6b)｜2 + 2 + 2 = 6。** 作者 Models/Training Recipe 与 [官方技术正文](https://www.liquid.ai/blog/lfm2-5-2-6b)披露由领域老师蒸馏至单 2.6B、实际多个 harness sandbox 做多轮 GRPO，拆训练/生成/环境运行时。Benchmarks 组合模型/老师/配方未隔离 harness 因果收益；作者单张 H100 SXM5、SGLang 0.5.16、BF16、1024/≤256 tokens、持续定并发、各三次的 output tok/s 不是手机 end-to-end Agent 速度，手机 demo 也不能外推全部工具组合或隐私。拟 `仅报告` 该版本组织方式、开放 artifacts 和边界。
- **[Ling-3.0-flash FP8](https://huggingface.co/inclusionAI/Ling-3.0-flash-fp8/raw/a24d17283b0bac483aa022018367afb7e9ecb26a/README.md)｜2 + 2 + 1 = 5。** 用同窗固定 card 的 Model Overview、Evaluation、Quantized Models，不拿后续更新补写。35 KDA + 7 Gated MLA 是固定组成，稀疏路由 512/8 谱系与分块 FP8 是不同轴。作者以 BF16 作为量化分项对照（例如 GPQA-diamond 84.97/84.00，IFBench 74.49/73.40）；不是 BF16/FP8 全栈等价，不将当前 BF16 / INT4 / FP4 文档与本窗开放事件混成同一发布，不使用 card 头部欠配置的 TTFT 性能值。拟 `仅报告`：开放的是固定可核的产物，不重复认领更早的平台/API 模型机制。
- **[GPT-Live Change log](https://deploymentsafety.openai.com/gpt-live/change-log)｜实质勘误，不重评。** [07-09 原家族](../../../07/09/README.md)保留。官方 Change log、§3.1、Appendix A 各明确更正日期为 Aug 4, 2026，原评估 backend configuration 与最终发布不一致，作者为更正重新跑完整语音评估。Appendix A 并列生产与合成提示分项和显著差异；部分类别下降，不可继续把旧数用于发布身份，也不可称更正导致模型本体回退、全量流量结论或安全保证。Ch66 `EvalRun identity` 已绑定实际 runtime/decoding config、输入人口与评分，拟 `已有覆盖`。官方页面日期级，不补造时间；另查当日有无与北京时间冲突的固定原件。[Watchtower](https://www.themidasproject.com/watchtower/openai-08032026)只作更正发现与时间相邻线索，不授权技术结论。
- **[AISI 防御复盘](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing)｜2 + 2 + 2 = 6。** 按安全事件深入到概述、事后修正及评估设计部分，仅采用 “原评测允许外部可达不等正当授权、隔离不依赖模型是否服从” 和 “暂停并修订评测条件” 的防御结论。AISI 明示 Aug 4，[Anthropic 后续复盘](https://www.anthropic.com/research/alignment-assessment-ukaisi)也指实际发表为 Aug 4；无另一个相冲突的官方精确发表时刻。Ch72 已覆盖各执行入口和可信侧出站/授权的独立隔离，拟 `已有覆盖`。原测试环境和正式可用服务不同，不外推风险普遍程度；不保留操作性攻击内容。
- **Orchard 不再作一次新机制入围。** 微软正文时间确属本窗，但 [2605.15040](https://arxiv.org/abs/2605.15040)已有 Orchard Env，跨实际 harness 采集与远端环境机制见 [2607.21557v1](https://arxiv.org/html/2607.21557v1)（原 07-25 已处理），[07-30 仓库快照](https://github.com/microsoft/Orchard/blob/df3f97344ea5cf813da07ada2fcf06e04d9ae3f6/README.md)也已包含这些 recipe，提交时间不用于证明首次公开。Aug04 BJT 的宣传和同机制 benchmark 叙述不再次记作候选；如有新 artifact 的正式版本和独立验收增量再开。
- **MiniMax H3 与 Qwen3.8-Max 不搬归属。** [MiniMax H3 官方开放正文](https://www.minimax.io/news/minimax-h3-open-source) 的 JSON-LD `datePublished=2026-08-03T11:24:27.890Z` 落在 BJT 08-03，已处理同一发布正文。HF 初始提交 `5d9b308a...` 为 08-03 16:05:34Z，只知提交；[官方公开视频](https://www.youtube.com/watch?v=AvjamLzt2pg)与[权重许可](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/b8b09e34f8d2b9d1b7a51982ccb26ae2b8b9ef08/LICENSE)另标较早发布，不能由建仓与 HF 文件改动推导这一窗首次发布，不重搬。Qwen 官方 [研究正文](https://qwen.ai/blog?id=qwen3.8)、[阿里云杭州公告](https://www.alibabacloud.com/en/press-room/alibaba-unveils-qwen3-8-max)均是 08-03 公开模型、开放权重另待，不以同家族后续资料填充 08-04。

## arXiv 已读初筛差额（未通过独核）

这一节保存作者第一遍题摘原始线索（包含后来关掉的“拟收入/待正文”标记），不是最终准入表。以下初选的材料没有因此得到候选地位；后续理由和实际需审阅集合以[重新校准后的证据队列](#重新校准后的证据队列)为准。

- **运行时候选**：`00528` 从少量 prompt token 建在线低秩基且 runtime 稀疏重建而非离线全局基；`00558` typed delta、带界队列守护、重试/取消/序列状态纳入执行，不把 provider TTFT 当应用首片时间；`00916` 同评测契约下 FSDP1 与 Megatron 的质量/显存/重算对照、现有 ZeRO-2 的此实现错误需定点确认；`01247` 固定总预算下训练额外 restore KV 而非只选原 token，编码一次/跨查询复用；`01418` off-policy prefix 比率取几何均值，需查有偏近似何时带来实际节省；`01425` 小型合作任务中奖励改善可由一 agent 单独执行掩盖，限定实际 trace；`01651` recurrent state factorized tree verify 和仅提交接受路径，需要核 exactness 与系统吞吐；`01676` matched replay 改变稀疏选择下内容影响，重审只用 aggregate accuracy 选择预算（不搬运对抗样本实施）；`01804` 环境反馈/编译成本随题难分配，先核与复杂度匹配基线；`02123` 不重训地把 DSpark pretrained Markov head 调成 parent-conditioned tree，约束预算匹配；`02438` 对单趟块扩散草稿增加并行 causal refiner；再加首批 LongCat/CURE。仅对题摘进行的工作未算标准完成。
- **运行时排除**：`02031` 在边缘协作模拟中将通用 Transformer/PPO 用于设定时限，没有对大模型实际 batch/KV/服务约束的区分证据；`02486` 文化神话出题的结果只考表达，未给 serving 技术；`01629` 如上。原 `2608.02680` 不重列。另 `2608.02691` 与四组晚获 id 未在登记窗中匹配，只作日期定位。
- **训练/模型已检查题摘要点（`2608.` 前缀）**：拟收入 `00301` abstain 的奖励与 KL 同步饱和、`00335` 无组相对信号时的局部动作锚、`00418` 加性 learnable mask 比 QK 初始结构稳定、`00432` 同语料来源与证据错配对照下的 citation navigation pretraining、`00481` Fisher 调整 WANDA 预算（只核修剪与质量，不推硬件吞吐）、`00485` 执行后验只重分动作 token 权、`00577` edge MoE 的多成本瓶颈选择、`00782` 对负零方差组选择性师生信号、`00837` merge 节点与外露 BPE vocabulary 分开。`00129` co-evolving KD 需核对公开日且题摘不披露模型范围；`00264` vision attention head 软权重剪枝仅固定图像分类/FLOPs，闭低分验证；`00383` DNF 小型逻辑归纳的等变导出有潜在理论证据，但先检查能否超出该具体规则格式；`00437` 把反思差异转成 advisory prompt 需验证是否公平成本/跨模型增量；`00700` 候选 only if 所述图式局部 credit 在该应用之外体现 agent 机制。排除 `00135` 专用装饰图像迁移、`00175` 通用深度 RL 公平性调分未连接主线、`00419` 缺可区分机制/可复核题摘协议的常见 LLMOps 拼接、`00538` NER prompt 流程局部结果、`00622` heuristic bias templates 训练与领域指标、`00828` MCQA 表示几何相关不足因果和选择边界。`00099, 00679, 00817, 00932, 01012, 01208, 01292, 01322, 01361` 有明确生物医学/行业垂直目标，不对日期另开请求，医疗、金融与专门 NLP 应用不替主模型机制。
- **训练/模型续段已检查**：拟收入 `01008` 属性忘却/保留的表示重叠与接口边界、`01033` proxy guardedness 拆 false positive 和 recall、`01035` VLA 从因果改双向目标而非换 kernel 即可并行、`01078` ternary PTQ 用推理轨迹校准提高可信覆盖、`01153` 可逆形态与层级词状态压缩的固定预算对照、`01260` 同可见输入和专家分数下推荐 controller 可被固定路线替代、`01268` embedding 漂移的矩与空间分辨率限制、`01298` 保 token dim 的可学兼容 U-Net 多尺度 DiT 结构、`01359` 特权证据/答案按 action span 分开 re-score、`01460` 配置变化导致 conformal coverage 失效、`01575` 相同正确率不能证明接近声明 prior 的分布轨迹、`01589` 完整答案换成 problem-state/path 特权、`01597` 失败轨迹金答案批评用于 search 动作的 matched ablation、`01604` 同控制行为的跨域训练转移、`01624` 固定搜索后可用扰动尺度比维度更能解释失败、`01672` 长窗 teacher 训练短窗 test-time memory 的表示差异目标。定点补读 `01175` graph mediator 是否已有等价 graph tokenizer、`01283` 現仅数学 non-Gram 不批准避免 rank collapse 或高效运行、`01319` 未来剩任务尺度与更多推理步的对照是否相当、`01343` ViT delta kernel 与 quantization 质量/吞吐成本实际对照。排除 `01303` 由特定因子 grammar、回测打分/固定 suffix 定义，不支持一般 LLM 训练决策；`01598` false-belief prompt 领域表现未证明一般系统增量。
- **另续模型段已读题摘**：拟收入 `01678` 回滚同一任务的 edited/baseline skill 因果差；`01717` dLLM 吸收离线 rollout 需要分别匹配长度和两源 reward；`01735` 可观察信息一致的双路径蒸馏；`01743` 只固定 correctness-conditional 支持而不钉死总正确质量；`01816` 中间表示 reconvergence 不等模型行为趋同，激活置换有限验证；`01835` SFT 和 reward 两空间变化对照；`01837` 教师一致性不逐单 token、采用时间分段许可；`01849` 忘却保真应测与 forget 相近但合法的 retained 输入；`01862` residual-task 同更新预算带来域内改进但通用能力倒退；`01881` 音频工具交互可改变模型证据而非只 local perception；`01953` 跑短教师桥接后看学生续轨迹能否继续蒸馏；`01995` 模型设计 Agent 的长运行可见搜索陷阱仅单 case；`02050` 小型语言建模负结果把 window 梯度与同层迭代分开；`02064` FFN width 的等参数几何敏感性调度；`02071` 通过非交换量限定并行 FFN 的逐层准确性；`02087` 条件探索仅在提示确实扩展行为覆盖时收益；`02089` 读者与是否给 prompt 共同决定监测信号。另 `02034` 有 offline VLA 相关值偏差定理，待明确 owner 和适用；`01856` 为遥感图像任务组合已知 remasking，未提供独立系统证据；`01917` 只讨论一般效用递推、`01968` 小集合 embedding 指纹且无可迁移机制、`02084` 专门二进制逆向任务，不进行操作性复现。
- **训练/模型题摘尾段**：`02110` 以状态 stale flag 识别用户后续修正，`02139` 将有验证的过程记忆再内化到策略（需验证相对多个组成的成因），`02181` categorical value target 而不修改 PPO actor，`02332` 行为价值校正的离线扩散策略受 D4RL 边界，`02409` 真实交互的满意度和当事目标完成分账（小样本可行性），`02412` 维度受控趋势与表格格式/分词反证，`02502` 按算式组件分开 Muon 正交化，`02560` 提前编码可注入定长 SSM 状态但必须查位置/检索适用边界，`02602` 宽干净潜变量和窄 noisy 路径分开、块因果 flow matching，值得定点继续。排除 `02252` 胸片域标签与 scanner 配置、`02306` 通用形状不变量无模型/系统机制、`02379` 冰壶策略应用、`02397` 封闭声源分类评测只在明确的标签给定条件下排名、`02433` 一般控制入门，无 LLM 训练或执行的直接增量。
- **Agent / 平台题摘**：`00181` + `01604` 为同作者、同 363 项训练任务与相同 SWE-Bench Pro 增量的共用实验家族，优先用前者跨基准证据与后者行为分析互证，不双计。有实际增量待证据的有 `00215` 外置可行集约束的每用户执行 bandit、`00218` 三种工具错例区分单元/时点检测（防御范围）、`00303` 缩→恢复预算时记忆滞后及降级/复原接口、`00426` 分开检查写/读/晋升/跨代理复用权（只核防御）、`00705` 检索集合和最终引用计分互换可颠倒方向、`00765` 光学压缩的 query-aware 分辨率、`00794` 多层评测和不应将缺证据当可靠的边界、`00805` 质量/资源预算独立验收但按评测人口限定、`00962` 提前编译原始多模态证据的请求路径、`00967` source 版本不可变与 claim 退役、`00969` teacher 子查询覆盖的实际影响、`00974` 训练引导检索与上线非引导的区分、`01042` 时间/权限视图重建，`01056` agent 控制上下文压缩的执行协议退化、`01149` 通过 helpful vs interfering history 独立测迁移和保持、`01285` 低费用证据前缀与不足时续挖、`01450` 非 encoder 的边缘检索路线（需匹配资源条件）、`01619` 校验新旧证据/时间不等证明语义继任、`01708` persona 的证据邻接取代扁平摘要、`01739` 交替冻结检索与记忆迭代缓解反馈漂移、`01742` 即时固化与下游需求触发的双层事实、`01772` 维护周期防回归 version gate、`01867` 后验关键步骤区别必要与冗余检索、`02009` 必需 claims 逐个被证据支持才停止、`02113` 记忆可读与可驱动动作分层、`02171` 从说出偏好到依偏好执行、`02302` 自报语义阶段的有限正证与 adversarial 训练反证、`02353` 推理时只替换有边界的工作流局部、`02391` 低 GPU 内存下参数子空间协作与实际 GPU-hours、`02499` 共用 workspace 的动态编辑对状态感知的影响、`02508` 固定效用支持抑制反馈稀释。题摘不支持净性能/生产保证。定点审后分配实际候选。
- **Agent / 平台排除及日期**：`00102` 仅专用贸易拍卖排名；`00326` 多项式证书任务专门配方、AI for Science 边界；`00658` 常规多取/重排/抽取的组合未给独立设计分叉；`00711` 科学研究证据拓扑并非本项目阶段，题摘已核；`00832` 主张仅人工设计离线打分，未给真实执行设施的验证，停止于总体设计，不获取规划细节；`01684` 图分析领域测评只验证已有 harness/工具选择主张；`02422` 专门事件响应的两层常规规划与执行，未给一般 LLM 机制的独立证据；`02348` 二进制归并特定应用，不推进操作性用途。忽略领域题名明确的 `00715, 00764, 01430, 01468, 01645, 02310`。`00106`、`00107` 同作者及相同 router 路径，但分别考可执行/模拟评估，相关性值得后查、仅合并一个日期请求；`00122` 只有组织记忆生产快照，效果仍在评估，当前不证明新的设计选择，不专为日期扩扫。
- **多模态题摘**：待正文对照 `00298` 交互世界模型的请求/实现/有效证据须分账；`00410` 模型说出的视觉语义多样性与实际样本熵不等；`00561` 局部低秩几何而非单一线性方向识别融合；`00569` 云慢特征/端即时观测在滞后训练后分工；`00591` 同预测分布不能辨别未观测状态/过程扰动；`00617` 零检验揭示逆转评分退化、真实失败是缺少进展；`01028` 独核可采用的防御可信边界（不读攻击操作）；`01067` 根据输入扰动反应分别控制是否干预和强度；`01127` 因果视频世界模型同训练推理流的可复现成本；`01263` 蒸馏只传到学生局部可表征的视觉老师变化；`01265` 连续轨迹先验较合适为训练偏置还是硬运行约束；`01381` 以预测实现轨迹核候选 action；`01397` policy 自身 latent 上的动作条件监督；`01534` 可编程递归与逐阶段训 loss 的替代；`01535` 有界雷达监督的数值运动表示；`01573` 空间扰动使均值掩盖失效集；`01644` 分开视觉 token 选择与融合权重；`01792` 低质输入下阈值校准与排名证据分开；`01821` dVLM 分阶段视觉证据预算；`01845` 缓存步的误差随迭代传播而非仅局部变化；`01899` 小米研究组 inference 不依赖额外 3D 输入且要独立查泛化能力损失；`01926` 预测位置近不等对目标进展相同；`01944` 合并视觉控制后仍区分动作和镜头身份；`01985` 训练弱化而非直接硬剪到真正损失；`02124` 按语言任务选择视觉证据的频段；`02197` 注册 token 整理空间位置与不确定触发局部复读；`02216` test-time adaptation 应保近类别局部几何和流式稳定性；`02326` 新规划读上一未执行轨迹及已观测进展但不直接提交；`02428` latent forecast 后直接 probe 任务，无像素解码；`02474` 音频同步决定视觉 cache 更新，不仅帧间相似；`02497` 保有语言任务 identity 仍可能在视觉融合接口丢失适配；`02504` token 的熵近似半径与选择算费。待补看 `00110`（纯 RGB 逼近 3D 训练证据）归属；`01709` 一种近距离问句加 BEV 工程，仅能局部成立，须核基线输入。排除 `00235` 手语评价局部任务、`00261` 拟人识别两个心理题型的描述，未改变系统、`01661` 专用 deepfake detector、`01942` 新文化类型题库未给可复用设计增量、`02039` 遥感场景专用 RL 选择、`02137` 对抗技术本身不做实现或复现、`02446` 垂直网页检索 A/B 的 LLM judge 指标，缺实际架构区别的题摘要点。

## 精确日期旁查

- 晚 07 月段的 `2607.28848, .28979, .29076, .29575, .29591, .29678` 精确 arXiv DOI 的 `registered=2026-08-03T01:45:46Z–02:04:42Z`，所以可用登记上界在本窗前；工具也明确报 ID 月份冲突，不能写具体公告日期，只作本窗外的佐证。
- `2608.02650, .02670, .02689, .02691, .02703, .02711, .02713` 逐份精确 DOI 的 v1 最早公告界为 08-04 00:00Z，而登记为 08-05 01:54:43Z–01:56:09Z；下界和上界的北京时间跨 08-04 和 08-05。不使用 ID 排序或当前报告邻近编号缩短区间。当前需继续核独立官方公告或可靠同版本的先前公开正文，如必要日期始终缺失则不采用。
- `2608.00106/.00107` 共作者及一组 MetaRoute workflow 设计，两篇 DOI 的确切下界 08-03 00:00Z，上界 08-04 03:31:37–38Z；不能确认归补窗。要恢复时联合两篇作者有明确时标的 release 或官方日公告，而不是以近同编号或两篇摘要相似决定归属。

## 已完成的书稿局部复核

- LongCat 原 v1 的 §4.3 / Fig.5 对照仅支撑按阶段、分片及每 rank 的真实比较长度决定使用 HI，不授固定阈值、分片普遍变快或全局 KV 缩小。已写入 [Ch22 选择器复用附近](../../../../../books/part-02-model/22-long-context.md#选择器的成本如何摊薄刷新复用与地址状态)。原页有真实 `id="S4.SS3"`。
- GEM 官网原文 §Scaling Efficiency 至稀疏组 V3，以及 08-03 18:00:17 UTC 的公开字段（北京 08-04）；只采用不同参数家族需要匹配物理链路的组规模和通信量，稀疏按需重建须显式管理显存峰值与重叠，不采用厂商吞吐倍数。已写入 [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md) 的既有 jagged/dense 段之后。
- 独立复核者 `root` 检查了以上两处必要来源、实际新增段与相邻论证并通过写后复核，不将公开试验作为作者验证运行，也不签发整日通过。旧窗、冻结 17 项和当前自然日补窗保持分别记录。
- ClosurePairs 原 v1 §§2–3 用观察等价反例与干预解开声明状态下的两类方差来源。`root` 已独立完成写前审阅。作者于 [Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从重建-observation-到预测可推进的-representation)相邻 motion target 可辨识性段后加一段，不扩展到通用状态恢复、实物或控制安全；独立回读实际写入结果见后文及日报 §6。两个 Ch33 候选 `00301/01743` 均据写前决议判仅报告，书稿不动：分别限制于共享 gate 与带正确 checker 的组内支持。

## 重新校准后的证据队列

只继续能明确说出 **原有选择/假设 → 新机制或独立反证 → 哪个决策受改变** 的非重复家族；匹配数值、对照可信度、适用限制是后续证据审阅，不能用“很新/很忙”替代或压低分数。下面是前述题摘范围内的新正式证据队列，仍待独立核准和逐项正文验证（均为 `2608.` 前缀；首批已进入日报的 9 项不在此重复计数）。

| 方向 | 需要继续的精确家族与机制变化 |
| --- | --- |
| 推理和训练系统 | `00528` 固定离线基 vs 全提示正交分解成本 → 从部分实际提示建立低秩基、只重建选中位置 → 单回合自适应不能省略投影与解码重建费用；`00916` 框架宣传倍数 → 按同 DP/重计算匹配用时与显存，再与推荐拓扑区分 → 区分选框架还是选拓扑/EP；`01247` 同预算只能选原 token → 增加蒸馏恢复 token 并计入预算 → 有限资源是否给可复用的补表示；`01418` 更少 rollout 需承受旧 policy 偏移 → 前缀归一有偏近似在匹配的更新总数下有条件收益 → 复用次数不能只比每步 reward；`01651` hybrid tree 只能逐节点存完整 recurrence → 按父依赖做紧凑因子和并行求解、只恢复接受路径 → 改树验证的时延/瞬时容量边界（原 v1 名为 Bole，不回填 v2 Twig；Ch48 有相同机制）；`01676` aggregate accuracy 可直接作选择器验收 → 匹配/受控重放时显示 input evidence 影响可变号 → 分开验收证据保持与精度；`02123` block 有单一 Markov 续轨 → 同一次并行 draft 的 head 可按具体 parent 出分叉 → 在固定验证预算内保不重训练的树方案；`02438` 块扩散的独立边缘选择与逐 token refiner 之间二选一 → Jacobi 并行纠正 token 依赖 → 在 draft 部分另比较几步同步更新与串行成本。 |
| 模型与后训练 | `00301` 拒答由离散 action 表示 → gate 饱和使 reward 与 KL 都失去梯度、同期奖赏可改善 → 将校准与拒答执行分层；`00418` QK 初始化先验被优化改写 → 可训练加性 bias 提供另一条结构载体 → 约束注入位置影响外推；`00432` Agent 训练需要可执行轨迹 → 以自然引用关系构造导航监督并对照同来源错配 → 在 live rollout 之前可选择有可验证语义的离线阶段；`00837` merge 节点必须暴露给模型 → 内部 merge 与实际输出词表拆开 → 能在固定词表规模下重新分配常用 token；`01078` 常规校准只看任务输入 → 1.58-bit PTQ 改教师推理路径校准人口 → 数值表示要先过解题行为回归，不由短困惑度代签；`01460` 旧 conformal 阈值可随 checkpoint 沿用 → prompt/采样或量化改 score 交换性 → 部署改配置也得重校；`01624` 零阶搜索要全模型方向或 SVD 主轴 → 固定候选选择后相同范数解释退化 → 把首要调节量变成扰动尺度；`01672` test-time state 只重建已看 token → 将长窗教师表示写给短窗适应状态 → 推理记忆需要未来可用性目标；`01743` KL 全局保持参考 policy → 只在正确支持上约束条件分布 → 不用保留错误的总质量也可比较保持旧解的能力；`02071` attention-only 动力学可忽略 FFN → FFN 的切向分量/不对易提供干预与并行判据 → 局部讲可并行边界；`02181` PPO critic 只能用标量 MSE → 类别平滑训练后读回期待值，不动 actor → 比较不同优化代理的校准成本；`02502` fused weight 布局可直接控制 Muon 正交化 → 不同作用参数组混合诱导额外优化耦合 → 区分存储 layout 与更新分组；`02602` 连续文本 latent 的精度和扩散难度需同宽度缩减 → 窄 noisy input 与宽 clean target 解耦 → 压缩噪声路径不等放弃 decoder 容量。 |
| Agent 与评测 | `00181`+`01604` 环境内分数不足证明能力 → 同一训练家族在外部配置及配对行为上有可测试迁移证据 → 选择跨环境训练 release gate；`00303` 预算恢复假定效用随容量自动恢复 → 不可逆删除有滞后而多级 demotion 可保恢复材料 → 将降级/恢复策略分开；`00705` 将检索集作为最终引用集打分 → 两个测量点可反转架构胜负 → 检索与归因评测必须分别签发；`01056` 控制提示压缩只看 token/回答正确率 → 资源相同但可执行协议和控制预算非线性退化 → 先验证实际 action obligations；`01619` 仅从回复检查是否使用旧事实 → 从有时间证据的变更反查未说出的旧依赖 → 区分 provenance 校验和语义继任；`02009` RAG 停止靠生成置信 → 根据必需 hop 证据是否齐全 → 分开可部署生成 claims 与 gold 上界；`02302` 轨迹切分按步/窗口或整轮评分 → 采集时声明可证伪的假设边界，验证统计与泛化反侧 → 分开采集合同与 DPO 能否迁移；`02499` 单人工作树基准默认持续唯一写者 → 注入事先验证的模拟用户编辑暴露工作树失配 → 共享 Agent 的可见状态与回归不同于自治成功。 |
| 多模态及 World Model | `00569` 远程控制表征追随最新观察却受网络滞后 → 同动作监督下学慢语义与最新本地视觉纠偏分工 → 训练与部署必须对齐不同数据时钟；`00591` 校准预测分布说明不确定性来源 → 同分布无法辨别 state alias 和 process noise，成对干预能拆开 → 选择先补观察还是加 rollout；`00617` 视觉指标可直接判物理逆转 → null 对照让逆转指标退化，但真实变化进展可区分 → 先验证度量资格；`01028` 普通视觉鲁棒性结论不能自动继承具身体策略 → 仅审防御对行动错误分布、对照和边界；`01263` Teacher full logits 必须全部蒸馏 → 投影到学生可表征视觉变化 → 同样 OPD 设施可改教师目标而非扩大教师；`01265` 连续运动约束只能固定解码 → 比较硬编码、软先验和残差分支 → 决定先验作为训练正则还是部署控制；`01573` 位置平均代表动作能力 → 仅移动无关物即发现局部集中失败 → 评测必须打破空间平均；`02326` action chunk 重规划或复用整段 → 把未执行轨迹作为可修订提案与已观测进展分账 → 状态链携带不等于提交；`02497` 指令改写失利表示模型不懂文本 → 内部任务身份仍可辨但融合后 action 失败 → 对齐政策可单独换感知/控制接口，不能只扩指令训练。 |

第一遍的其他观察没有自动进入证据队列。具体再筛：`00558` 运行时论文 §9.2–10 明示主要增量是已知 queue、worker 和 cancellation 的声明式组合，未测长期恢复/分布式边界；`01425` 固定三玩具环境、单种子角色分配和不可单人解决的定向设计只观察已知团队奖励代理问题；`01804` 主要把难度切分和 rank reward 用于专门编译任务，题摘没有跨成本机制的独立信息；短预算/更多工具/重排序即涨分的常规 Agent 技巧与任务级现象不能单独构成系统知识。对于表外如 `00106/.00107`（sim/真实可执行场景反侧）、`02689`（KDA 迁移）仍需归属判定，不能因为未列进本候选队列而当作零命中。

## 精确续点

- 初始 108 个无同窗登记匹配的题名，已对同一精确 DOI 分四组（27/27/27/27，逐页复算，非全月浏览）；50 个 2607 ID 的登记上界已经早于本窗且 ID 月份冲突，58 个跨日，合并保留边界不以 ID 排序定日。明细见[登记约束](ARXIV_DATING_20261121.md)附表；日期阻塞只对有实际贡献的具名项留终态恢复条件。
- 窄标题补检：从已取得的登记证据中看之前四主题未出现的 cs.DC/AR/PL/OS/PF/CL/LG/CV/RO，限定 paged attention、KV cache、context/expert/tensor parallel、CUDA graphs、collectives、kernel fusion、speculative、SSM、continuous batching、latency SLO、model serving/inference、distributed pretraining、World Action 与 VLA。去除四组已有身份，仅有 `00547, 00725, 01655, 01785, 01880, 02365` 六个具名结果，均完整读题摘并复算公告日为 08-04。其中 `01655, 01785, 01880` 已分别读 v1 II–V、IV–VI、IV–VI，并收入日报。其余三个不入选：`00547` 用固定模拟 oracle 对比相位局部跨模态接口，实际可取得的 tactile/vision futures 未获评价；`00725` 清洁动作条件和自体 mask 是现有动作条件 forecast 的局部刻画，未给部署选择分叉；`02365` 同时更换 backbone 读取范围、动作模块宽深和位置编码，题摘要不足把收益归给单一浅 action expert，保局部组合，不扩证据队列。
- 源在日报 §2 按原窗/补窗和可证边界更新。OpenAI 日期 RSS 明确了同名后续声明窗外；Anthropic/DeepMind 原始目录按临近日期截取；Hunyuan 公开列页 zh 12/12、en 10/10，LANG 取自实际前端，08-04 不在 ELR 的显示、内部定稿或 publicAt 字段中。对月度/年份型目录、公开 API 配额或重定向，只保覆盖限制、不将空结果充作无发布，也不尝试绕开限制。
- 原作者稿审阅了 50 家族（补窗含一重要勘误），原窗 17 个家族的候选行和证据段与冻结档案逐字相同。独立检查发现下列漏处置的 4 个家族，补入后共 54 个。Ch22/36 已通过 `root` 写后检查；Ch25 实际保存及其与相邻可辨识性段的衔接由 `aug05_acceptance` 写后通过，报告对其实验环境的误引已收窄纠正；本次新补证据和独立全日复核仍待结束，不能用结构校验替代。

### 独立检查发现的准入差额

以下是 `aug05_acceptance` 根据题摘复校及只读必要正文写入的增量，不记作其自身的独立验收。四项均重核唯一 v1 提交、同 DOI 的 DataCite 客户 `arxiv.content` / 状态 `findable`；公告日程给出最早界 08-04 00:00Z，登记上界见下表，两个界换算均在北京时间 08-04。未发现已处理的同事件；v2 不回填。

| 家族 | 精确 DOI 登记 UTC | 准入变化及具体停止位置 |
| --- | --- | --- |
| WM-Cov | [08-04 03:36:03](https://api.datacite.org/dois/10.48550/arXiv.2608.00298) | 闭环模拟器是否实现请求与产生是否可采信的证据不能混同；v1 §§III–V、Table VII 和 DriveArena 切片的失败与覆盖对照可改变重测预算，不采驾驶安全。 |
| MAPLE-Guard | [08-04 03:39:00](https://api.datacite.org/dois/10.48550/arXiv.2608.00426) | 仅按防御需要读 v1 §4、§§5.1/5.3/5.6、Limitation、Tables 1–2/Fig.5；门作用于不同状态转换，仍依赖可信 provenance 和访问策略，独立单门消融不能推出组合或全部场景效果。不读攻击技术细节。 |
| MiniWorld | [08-04 03:55:12](https://api.datacite.org/dois/10.48550/arXiv.2608.01127) | v1 §§3–4、Fig.4b 保留直接训练因果骨干与固定流水窗口的量化对照，不把预训 VAE 算从头训练；v2 在 08-04 04:32:45Z 提交，日程下不早于 08-05 00:00Z 公开，不能回填。 |
| PRECOG | [08-04 04:28:28](https://api.datacite.org/dois/10.48550/arXiv.2608.02560) | v1 §§4.2–4.4、6–7、Table 3：工作点可选择用完整单段递归状态替代重新读该段，但同初态同模型的代数恒等式不包括跨段融合；持久化、召回与迁移成本不同。 |

### 五个具名差额及待验范围

`aug05_acceptance` 在原作者报告之外复筛并独立检查了以下五项的精确 v1 必要域。均使用 `arxiv.content`、`findable` 的[同 DOI 登记记录](ARXIV_DATING_20261121.md)和同日 00:00Z 公告最早界；详见登记分行。`root` 已按该判定补写候选与证据，均为 6 分标准审阅、仅报告，不把局部研究作为改书理由。

| ID | 08-04 登记 UTC | 判断及保留的限制 |
| --- | --- | --- |
| `2608.00218` | 03:34:13 | PRISMS 检测时机与参数有效性分别报告；只采防御性监测，不采干预细节、权限结论。 |
| `2608.00782` | 03:47:15 | RSTG 将教师监督放在无法提供组相对信号的范围；保留 naive 在代码本已受益和师生差距较小时的低增益。 |
| `2608.00335` | 03:36:54 | RMSWeb 有可信动作标签时给保留的拒绝组监督，不推实站学习或组合收益归因。 |
| `2608.02474` | 04:26:31 | EchoCache 的音频锚、预算与显存对照限两模型；ACM DOI 的 11 月会程没有更早可公开的正文证明。 |
| `2608.01035` | 03:53:02 | WAM-Diff2 只采块转化、教师和实现加速的区别及精度反侧。 |

该阶段为原窗 17 条加补窗 59 条；独核者指出并纠正 ClosurePairs 的实验误引、SWE-Touch 为模拟用户编辑、`00181` 的工具重叠，七月 workshop 接受不证明可公开的正文。当时的分层样本和 Ch25 写后不构成日级通过；最终 64 条补窗的审阅及通过记录见末节。

独核追到 3 个系统窄补项已有日期判断但原字段未落档。已直接复查，三条精确 DOI 均为 `arxiv.content`、`findable`、arXiv publisher；公告最早界均为 2026-08-04 00:00Z，与精确 v1 的同日登记界落在同一北京时间日。`01880` 的 v2 提交在 08-11，本次未读作 v1。

| 精确 DOI | Submitted(v1) UTC | registered UTC |
| --- | --- | --- |
| [2608.01655](https://api.datacite.org/dois/10.48550/arXiv.2608.01655) | 08-03 03:44:59 | 08-04 04:07:39 |
| [2608.01785](https://api.datacite.org/dois/10.48550/arXiv.2608.01785) | 08-03 06:59:15 | 08-04 04:10:38 |
| [2608.01880](https://api.datacite.org/dois/10.48550/arXiv.2608.01880) | 08-03 08:24:36 | 08-04 04:12:48 |

### 最后六个定点结论

`aug05_final_reviewer` 逐项核当前 59 条处置、日期与证据；复用独立证据，对其中 40 余项回读原始必要段，原窗 17 条和三处书稿均不重审。仅下列 6 个已见具名对象进一步受准入裁决，不再重开宽检索。表内六条同 DOI 均为 `arxiv.content`、`findable`，最早可能公告 08-04 00:00Z，提交及原字段详见[登记约束](ARXIV_DATING_20261121.md)。

| ID | 08-04 UTC registered | 最终处置的理由 |
| --- | --- | --- |
| `2608.01849` | 04:12:06 | 录入，常规保留和无害邻域在固定 forget 设置中可能反向；不采操作性危险领域内容。 |
| `2608.02089` | 04:17:38 | 录入，同一完成运行只改变信息可见和读者，推翻从盲摘要增益外推早知提示的情形。 |
| `2608.01033` | 03:53:00 | 录入， v1 中退化基线表明召回不足以判断告警防御系统，不能把后版结论倒入。 |
| `2608.00794` | 03:47:32 | 排除，v1 §§4–5 把审计比例、模拟 ICC、评委可靠度当同一联合存活概率相乘，未在同一管线实证配对；层级校准原则已有，不采声明降幅。 |
| `2608.00962` | 03:51:23 | 录入，重复问次数、lookup 命中和 upfront token cost 共同决定何时复用预编译证据。 |
| `2608.01845` | 04:12:00 | 录入，按精确锚结算跨步误差才能解释何时回退；不同于 EchoCache 的音频驱动刷新目标。 |

分层代表关项：`01260` 的限域人群只支持单个产品场景的推荐变体，`02446` 的 A/B 和判分逻辑缺新托管评测机制，`02713` 是术语分类而非记忆合同实证；`01604` 单家族复用，Orchard 则没有可确认的新 artifact 行为，均不重复计分。

独立终审（`aug05_final_reviewer`，2026-11-21）：复读实际保存的五处补入及全部落盘对应关系。最终 17 个原窗＋64 个补窗家族、81 个相应证据。上述采录与拒绝、三条窄补日期字段、旧证据字节一致、Ch22/25/36 实际写后复用及外部隔离均成立；确认 `02089` 跨零仅限混合模型敏感性。语义通过，V3 与限定空白检查独立通过，不将未恢复外部目录算已覆盖。
