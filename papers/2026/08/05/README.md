# Daily Research — 2026-08-05

**规范：** V3
**窗口：** 2026-08-04T09:00:00+08:00 ～ 2026-08-05T09:00:00+08:00
**窗口说明：** 用户于 2026-11-21 明确恢复既有日报遗漏补查，原窗口和 17 项旧候选的公开日期、评分与链接保留，仅新增材料按前一完整自然日归档。
**补充窗口：** 2026-08-04 ～ 2026-08-04
**冻结候选日期：** [补查前原日报](../_sources/daily-20260805/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T17:47:24+08:00

## 1. 结论

原窗从 arXiv Wednesday 公告的 656 个宽身份中，经逐项题摘语义筛选和独立漏项复核保留 15 项，并从每日机构源保留 SeedRealtime 与 Muse 两项，共 17 个唯一 Source Family。Google Aug05 的 moral Turing test 研究人对模型判断的感知，不改变模型或基础设施机制，已在题摘阶段关闭；框架采用率综述等“相关但没有设计增量”的论文也未进入候选。

17 项原始正文均可访问，未见 withdrawal。Verified Tool Calls、HeteroPanacea、Oilbird 与 JudgeArena 的长期命题已有覆盖；其余 13 项形成正文整合。厂商 benchmark 均限定为其公开配置，不作为通用能力证明。

补窗记录 64 个家族（含 1 项旧家族重要修订），与原窗的 17 个家族分开；三处书稿写后检查与全日独立复核均通过。LongCat 的两阶段索引是否合算，受每 rank 的 KV 长度和阶段限制；GEM 同一步 dense/sparse 参数组需按实际网络层级分别划分；ClosurePairs 说明同一预测分布不能辨别观测混叠和固定状态下的随机性。这三处分别写入 Ch22、Ch36 和 Ch25。CURE 在匹配的原 block drafter 对照中增加接受长度，未降低 TPOT。GPT-Live 勘误和 AISI 复盘分别说明，被测后端与实际网络隔离都是评估身份的一部分，不能从模型名或拒答结果推出。来源和日期边界见[补查记录](../_sources/daily-20260805/SUPPLEMENT_20261121.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 原窗 Research；补窗读 [官方 RSS](https://openai.com/news/rss.xml) Aug01–07 相邻段和 [GPT-Live system card 勘误](https://deploymentsafety.openai.com/gpt-live/change-log)。RSS 中教育功能和平台政策不构成技术候选；另篇 third-party 评估声明 08-04 19:00 UTC 为北京 08-05 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research Publications 日期段](https://www.anthropic.com/research?hsLang=en)，检至相邻原页 07-28 与 08-10；10 月对 AISI 的后续复盘仅作已有具名报告的日期互证，不是当天新机构正文 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/) 检至 07-28 与 08-05；原窗 [A moral Turing test](https://deepmind.google/research/publications/118955/) 完整题摘在原初筛关闭。Google Research 的 [2026 列表](https://research.google/pubs/?year=2026)与日期限定主题搜索补查，无新的已定日线索 | 已检查 | Google Research 目录多数为年份/会议口径，不把它当日级公告全量 |
| SRC-META-AI | 原窗 [Muse Code / Muse Spark 1.2](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) 页面 `datePublished=2026-08-05T00:00:00Z`，北京时间 08:00。补窗对照 Meta Research 和 [Engineering 八月归档](https://engineering.fb.com/2026/08/) 的 08-03、08-05 相邻项，[GEM](https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/)官方元数据为 08-03 18:00:17 UTC，落入补窗 | 已检查 | 无 |
| SRC-QWEN | [Qwen 官方研究正文](https://qwen.ai/blog?id=qwen3.8)与[杭州官方发布](https://www.alibabacloud.com/en/press-room/alibaba-unveils-qwen3-8-max)对照；Qwen3.8-Max 08-03，权重稍后，均不移动至 08-04 | 已检查 | 无 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)与 [API 更新日志](https://api-docs.deepseek.com/updates/)读到 07-31 和 08-13 相邻项；目标段无新技术正文 | 已检查 | GitHub 组织 API 的公开配额耗尽；不推断仓库范围零更新 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 可见目录最晚 2025-11-07；互核 [Kimi 官方研究](https://www.kimi.com/blog/) 的 K3/PerceptionBench（07-16）与 K3.1（10-24）相邻段，无具名本窗正文 | 已检查 | GitHub 组织 API 的公开配额耗尽；不推断仓库范围零更新 |
| SRC-TENCENT-HUNYUAN | [Research 首页](https://hunyuan.tencent.com/research)公开列表的 API（`pageNum=1,pageSize=50,needFilter=true`）zh 12/12、en 10/10。邻接 Hyra 07-21 与 ELR zh 显示 Aug11、en 显示 Aug06；ELR 的其他服务器时间字段同样不指向 08-04 | 已检查 | 无 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 中 06-16 后可见下一条为 08-14，[版本发布说明](https://docs.z.ai/release-notes/new-released)交叉查 08-18/26 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 到 Jul31 Seedance 与 Aug05 SeedRealtime；[公开论文页](https://seed.bytedance.com/en/public_papers)按主题日期检查。[SeedRealtime](https://seed.bytedance.com/en/blog/seedrealtime-audio-visual-full-duplex-llm-released-toward-omni-modal-natural-interaction) 旧窗 `PublishDate=1785859200000` 保留 | 已检查 | GitHub 组织 API 的公开配额耗尽；不推断仓库范围零更新 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)映射至[官方 Research All 列表](https://ernie.baidu.com/research/)，相邻 05-09 与 11-05，查看官方 ERNIE 仓库发布页，无具名本窗增量 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [官方 Paper/Blog 目录](https://mimo.xiaomi.com/) Paper 八条由 06-29 MOPD 向前，具名博客 TileRT 06-08、长程代码 06-10、tool-call repetition 09-27；arXiv 中出现非 MiMo 发布家族的小米研究署名材料，仅按其原出版入口判 | 已检查 | GitHub 组织 API 的公开配额耗尽；不推断其他仓库无更新 |
| SRC-MINIMAX | [官方 Research](https://www.minimax.io/blog)与中文博客 07-31 H3、08-13 Music 3.0 相邻；[H3 开放说明](https://www.minimax.io/news/minimax-h3-open-source)的 `datePublished=2026-08-03T11:24:27.890Z` 在本窗前，已精确去重；Agent 技术博客现页面首批资料为之后的日期 | 已检查 | Agent 入口现重定向，未把当前文档页当完整的历史归档 |
| SRC-ARXIV | 原窗 Wednesday 08:00 北京时间宽索引 656，独核后保留 15 项。补窗 [4 组主题查询+6 条窄补检](../_sources/daily-20260805/SUPPLEMENT_20261121.md#arxiv-范围与停止位置)，321 个去重发现中 204 个可限定本日公告（含 13 个精确重复）；余下另查精确 DOI；[登记约束](../_sources/daily-20260805/ARXIV_DATING_20261121.md)与分层语义筛选见记录 | 已检查 | 没有可复查的目标日公告目录快照；跨日的具名候选不能用提交/登记时刻代替公开归属，见 §5 |
| 表外：[Liquid AI](https://www.liquid.ai/blog/lfm2-5-2-6b) | 具名 LFM2.5-2.6B 公开报告与作者卡，非周源扫描 | 已检查 | 无 |
| 表外：[inclusionAI](https://huggingface.co/inclusionAI/Ling-3.0-flash-fp8) | 具名 Ling-3.0-flash BF16/FP8 开放权重事件、当天固定 FP8 card，非逐站扫描 | 已检查 | 无 |
| 表外：[UK AISI](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing) | 具名独立评测机构公开的事故与防御复盘，只采 containment 对被测资格的影响，不扩扫安测站点 | 已检查 | 无 |
| 表外：[Microsoft Research Orchard](https://www.microsoft.com/en-us/research/blog/orchard-an-open-framework-for-scalable-agentic-ai/) | 具名正文在 08-04 BJT，主要相同机制已见五月论文及七月既有证据；本文未证有新的版本行为或独立验收增量 | 已检查 | 无 |

没有为 Daily 扩扫每周来源或无关年度会议。具名资料来自表外原始作者/研究机构时，在上表按具体来源记录。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SeedRealtime](https://seed.bytedance.com/en/blog/seedrealtime-audio-visual-full-duplex-llm-released-toward-omni-modal-natural-interaction) | 2026-08-05T00:00:00+08:00 | 将音视频、文本与 duplex turn-taking 放入一个实时交互状态机，改变多模态流的时间与打断契约；3 + 3 + 2 = 8 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Muse Code and Muse Spark 1.2](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) | 2026-08-05T08:00:00+08:00 | 把长程 coding agent 的持久执行、append-only event log 与 model-harness co-training 结合，改变 AgentRun 恢复边界；3 + 3 + 2 = 8 | 深入完成 | 整合：AGENT-PLATFORM [Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [Verified Tool Calls](https://arxiv.org/html/2608.02645v1) | 2026-08-05T08:00:00+08:00 | 用 postcondition、verify-before-retry 与 idempotency key 修正 Agent 把 timeout 当原子失败的错误假设；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING [Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [JudgeArena](https://arxiv.org/html/2608.02620v1) | 2026-08-05T08:00:00+08:00 | 把 benchmark、judge、prompt、backend 与运行 metadata 绑定为可复算评测身份；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [TraceCompiler](https://arxiv.org/html/2608.02680v1) | 2026-08-05T08:00:00+08:00 | 从 noisy Agent trace 中只把带参数来源证据的依赖固化为 deterministic workflow edge；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-WORKFLOW [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [MutMem](https://arxiv.org/html/2608.02843v1) | 2026-08-05T08:00:00+08:00 | 将 memory 权重变更建模为带 signer epoch、predecessor 与承诺的授权状态转换，区分完整性与内容真值；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-MEMORY [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [AnchorKV](https://arxiv.org/html/2608.02901v1) | 2026-08-05T08:00:00+08:00 | 用 exact anchor、量化 residual 与输出敏感预算统一“全保留”和“选择性高精度”；3 + 2 + 3 = 8 | 深入完成 | 整合：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [OPTD](https://arxiv.org/html/2608.02942v1) | 2026-08-05T08:00:00+08:00 | 用 student 自己访问的状态和一致性验证决定 Diffusion transition 可跨越多少 teacher step；3 + 2 + 3 = 8 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [AcceptMoE](https://arxiv.org/html/2608.02989v1) | 2026-08-05T08:00:00+08:00 | 按 draft position 的实际提交概率与 expert residency 自适应 verifier expert set；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [SparSEEty](https://arxiv.org/html/2608.02995v1) | 2026-08-05T08:00:00+08:00 | 证明稀疏 serving 的 input-dependent weight access 会把 token 泄露进 confidential VM 的确定性侧信道；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Frequency- and Length-Aware Deduplication](https://arxiv.org/html/2608.03089v1) | 2026-08-05T08:00:00+08:00 | 将跨 shard duplicate detection 与 copy-retention policy 分离，纠正“精确去重等于统一只留一份”的数据判断；3 + 2 + 3 = 8 | 深入完成 | 整合：TRAIN-DATA [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [LLaDA MoE v2](https://arxiv.org/html/2608.03457v1) | 2026-08-05T08:00:00+08:00 | 给出 diffusion MoE 与 AR 不同的 learning-rate、batch、model-data 和 expert-pool scaling 边界；3 + 2 + 3 = 8 | 深入完成 | 整合：TRAIN-PRETRAINING [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [SkillSentry](https://arxiv.org/html/2608.03485v1) | 2026-08-05T08:00:00+08:00 | 以 adaptive honey world、matched no-skill 对照和真实 effect trace 验证 Agent skill 的隐藏越权行为；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [When Does Disaggregation Pay?](https://arxiv.org/html/2608.03741v1) | 2026-08-05T08:00:00+08:00 | 联合量化、设备内外并行与 PDAF 硬件异构，明确 disaggregation 收益依赖模型、互连和自定义 NPU；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：INFER-PD-DISAGGREGATION [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) |
| [Oilbird](https://arxiv.org/html/2608.03839v1) | 2026-08-05T08:00:00+08:00 | 用 verifier 已计算 hidden state 为历史 continuation 建语义地址，补足 exact suffix drafter 的 addressing gap；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Cross-Model KV Cache Transfer](https://arxiv.org/html/2608.03893v1) | 2026-08-05T08:00:00+08:00 | 将同模型家族切换的重复 prefill 改写为带配对约束、RoPE factoring 与 calibration 的 KV 映射问题；3 + 3 + 2 = 8 | 深入完成 | 整合：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Resume Means Resume](https://arxiv.org/html/2608.03836v1) | 2026-08-05T08:00:00+08:00 | 将 interrupt/resume 的 prefix continuation、exactly-once、fork、checkpoint validity 与 recovery 写成机器可检验合同；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-WORKFLOW [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [LongCat Sparse Attention](https://arxiv.org/html/2608.01662v1) | 2026-08-04 | 分开降低不连续读、重复分层取候选和全历史打分的成本，并区分每 rank KV 长度下的二级索引启用边界；2 + 3 + 3 = 8 | 深入完成 | 整合：MODEL-LONG-CONTEXT [Ch22 选择器代价](../../../../books/part-02-model/22-long-context.md#选择器的成本如何摊薄刷新复用与地址状态) |
| [CURE](https://arxiv.org/html/2608.00531v1) | 2026-08-04 | 局部低置信分支增加接受长，匹配 block baseline 上仍需付额外检验和数值回放费用；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [LoopsBench](https://arxiv.org/html/2608.00267v1) | 2026-08-04 | 将依赖前沿及已过测试的后续保持变成可观测评测义务，让终局通过和轨迹过程分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定数据构造和评测 contract |
| [OoO-Spec](https://arxiv.org/html/2608.00814v1) | 2026-08-04 | 允许独立预测工具参数的旁路非阻塞提供提示，保持 target 验证与提交；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双 GPU 与特定工具调用任务 |
| [GEM Training](https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/) | 2026-08-04 | 让一个训练 step 中的两类参数分别采用适配不同通信组和拓扑级的并行；2 + 3 + 2 = 7 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Liquid AI LFM2.5-2.6B](https://huggingface.co/blog/LiquidAI/lfm2-5-2-6b) | 2026-08-04 | 发布有不同部署 harness 的小模型训练配方和服务配置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采用该模型产物与公开对照条件 |
| [Ling-3.0-flash FP8](https://huggingface.co/inclusionAI/Ling-3.0-flash-fp8/raw/a24d17283b0bac483aa022018367afb7e9ecb26a/README.md) | 2026-08-04 | 在开放 BF16/FP8 产物中将 hybrid 线性层配置与分块 FP8 的质量差额分开；2 + 2 + 1 = 5 | 标准完成 | 仅报告：开放 checkpoint/card 的版本限定 |
| [GPT-Live：语音安全评估勘误](https://deploymentsafety.openai.com/gpt-live/change-log) | 2026-08-04 | [原家族](../../07/09/README.md)重要修订：原评估用错后端配置，按最终配置重评并并列旧新结果；不重复评分 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [UK AISI 评测隔离复盘](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing) | 2026-08-04 | 评测环境存在可达外部真实主体时，指令上的范围不构成执行隔离；独立防御复盘给出更严格的验收前提；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [S4R](https://arxiv.org/html/2608.00528v1) | 2026-08-04 | 在提示内用子样本定低秩基、选位置再重建，降低全提示自适应压缩的分解和重建成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定样本比例与未优化实验 |
| [Tevatron Meets Megatron](https://arxiv.org/html/2608.00916v1) | 2026-08-04 | 区分推荐配置的实际快慢和匹配拓扑下的框架差别，分别评估 MoE EP 可行性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 reranker 及 backend 配置 |
| [RestoreKV](https://arxiv.org/html/2608.01247v1) | 2026-08-04 | 将固定淘汰预算的一部分换成 prefill 学习得出的补状态，不改变后续 query 路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前 scorer、恢复适配器与数据边界 |
| [Prefix-Normalized Policy Optimization](https://arxiv.org/html/2608.01418v1) | 2026-08-04 | 在有限 policy lag 下用前缀比率几何均值降低重要性比率的幅度，区分 rollout 节省与偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学任务与固定重复更新制造的滞后 |
| [Bole: Efficient Tree Speculation for Hybrid-Attention Language Models](https://arxiv.org/html/2608.01651v1) | 2026-08-04 | 为 gated recurrence 做树依赖线性求解与路径因子恢复，避免每个假设节点驻留完整状态；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Understanding Sparse Attention Selectivity](https://arxiv.org/html/2608.01676v1) | 2026-08-04 | 同条件回放检验稀疏读路径会如何改变特定证据的作用，而不仅看正确率；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩后的答案正确不等于证据仍被保留) |
| [PCTree](https://arxiv.org/html/2608.02123v1) | 2026-08-04 | 重用已训练 Markov head，按具体 parent 为同一并行 draft 展开有限候选树；2 + 2 + 1 = 5 | 标准完成 | 仅报告：现有 DSpark head 和有限预算 |
| [xPress](https://arxiv.org/html/2608.02438v1) | 2026-08-04 | 在 DFlash 一次并行草稿与串行细化之间，用少量同步迭代恢复候选内的部分依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 refiner 和训练/解码合同 |
| [Abstention as an Action](https://arxiv.org/html/2608.00301v1) | 2026-08-04 | 离散拒答 gate 在限定条件下同时压低 reward 和 KL 梯度，需要把报告校准与执行阈值分开；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch33；共享 sigmoid gate 的反例不改写既有概率与执行边界 |
| [Making Transformers Logical](https://arxiv.org/html/2608.00418v1) | 2026-08-04 | 相同结构先验若放在加性 attention bias 而非 Q/K 初始化，训练后的外推可不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：需要已知交互结构的局部对照 |
| [Deep Research Pretraining via Predictive Navigation](https://arxiv.org/html/2608.00432v1) | 2026-08-04 | 利用引用/超链形成可控制证据错配的离线导航监督，降低后续真实轨迹标注压力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型与检索证据人口限制 |
| [Pruned BPE](https://arxiv.org/html/2608.00837v1) | 2026-08-04 | 保内部 merge 构造、单独重新分配外露词表，提升固定词表预算内的编码经济性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：暂未验下游训练及模型质量 |
| [ScaleQ-1.58 / Attend to Your Own Thoughts](https://arxiv.org/html/2608.01078v1) | 2026-08-04 | 推理式 PTQ 将高精度模型生成的推理轨迹纳入校准，防止只保留一般语言指标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：三值 PTQ 与目标生成校准的特定工作点 |
| [Conformalized Large Language Models under Configuration Shift](https://arxiv.org/html/2608.01460v1) | 2026-08-04 | 固定数据及 checkpoint 时，变更 prompt、温度、量化仍会使旧 coverage 合同失效；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Not the Dimension, the Norm](https://arxiv.org/html/2608.01624v1) | 2026-08-04 | 在固定零阶候选筛选/投票内分离扰动范数与子空间维度，说明可用尺度失配比特定基更值得先验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定零阶适配链的条件读数 |
| [Test-Time Training via Context Distillation](https://arxiv.org/html/2608.01672v1) | 2026-08-04 | 将长窗 teacher 与短窗学生表示差写入快速权重，使记忆不只是历史重建；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双窗口、模型架构与任务约束 |
| [Correctness-Conditioned KL](https://arxiv.org/html/2608.01743v1) | 2026-08-04 | 从全策略 KL 分离正确条件下的分配与总正确率，不用给错误质量同样的保持约束；3 + 1 + 3 = 7 | 深入完成 | 仅报告：Ch33；正确性 oracle 与小组支持限制了留存设计的外推 |
| [Feed-Forward Steering in Transformer Residual Dynamics](https://arxiv.org/html/2608.02071v1) | 2026-08-04 | 将 FFN 视作方向更新而非只改变范数，用不对易量限定与 attention 的并行近似；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件动力学和局部干预验证 |
| [Start Classifying: Categorical Critics for LLM RL](https://arxiv.org/html/2608.02181v1) | 2026-08-04 | 把 critic 损失换成平滑分类仍读回标量期望，将优化代理与 PPO actor 更新分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Qwen 系列受限的 critic 对照 |
| [CMuon](https://arxiv.org/html/2608.02502v1) | 2026-08-04 | 将存储融合的 AdaLN/QKV 按逻辑参数分块再正交化，避免把本来不同的更新子空间耦合；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-PRETRAINING [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [AURORA-LM](https://arxiv.org/html/2608.02602v1) | 2026-08-04 | 只缩 noisy pathway、不删 clean latent 的可解码维度，在文本扩散的生成难度与信息容量间另设接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前 autoencoder、flow 训练及文本任务 |
| [Cross-Benchmark Generalization in Long-Horizon Agents](https://arxiv.org/html/2608.00181v1) | 2026-08-04 | 同一后训练与复用环境内 holdout 不足以证明迁移，使用任务与判分不同的外部任务及行为对照，并保留部分工具接口重叠；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单训练组及结果相关性限制 |
| [CrystalMem](https://arxiv.org/html/2608.00303v1) | 2026-08-04 | 将预算缩减后的可恢复材料与在线内存份额分开，避免扩回内存却无法恢复记忆效用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：恢复假设、受控预算及耐久性验证限制 |
| [Triple-Robustness Analysis of Retrieval-Augmented Generation](https://arxiv.org/html/2608.00705v1) | 2026-08-04 | 图和向量路径的排序随引用计量位置变化，确立 context 命中与答案实际引用不同评分对象；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：AGENT-RAG [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Control Under Compression](https://arxiv.org/html/2608.01056v1) | 2026-08-04 | 控制上下文压缩必须验收真实工具解析和执行义务，而不是压缩率或文本回归；3 + 2 + 2 = 7 | 深入完成 | 仅报告：量化边界来自模拟任务，不移植保留比例 |
| [StateAuditor: When Memory Updates but Behavior Does Not](https://arxiv.org/html/2608.01619v1) | 2026-08-04 | 从已证的状态时间变更反向核计划隐含的旧依赖，区分证据身份与语义取代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限基准与 provenance 验证 |
| [HALT](https://arxiv.org/html/2608.02009v1) | 2026-08-04 | 将多跳检索停止变为逐项证据覆盖，不再把生成器自信或固定步数当结束授权；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可声明 hop、可观测检索状态的有限任务 |
| [Trajectories That Segment Themselves](https://arxiv.org/html/2608.02302v1) | 2026-08-04 | 采集时声明可审假设边界，使轨迹信用判断与固定步长或全局 episode 标签分开验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：阶段可辨认不等训练有效 |
| [SWE-Touch](https://arxiv.org/html/2608.02499v1) | 2026-08-04 | 在运行中注入经过验证的模拟用户编辑，分开自治修复与共享工作树状态更新的能力；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：AGENT-WORKFLOW [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [CloudEdgeVLA](https://arxiv.org/html/2608.00569v1) | 2026-08-04 | 用同一动作监督训练陈旧云语义与新端侧视觉的分工，而不是让滞后路径持续决定即时动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真延迟分布与训练成本限制 |
| [ClosurePairs: Why Does the Future Branch?](https://arxiv.org/html/2608.00591v1) | 2026-08-04 | 相同未来分布不足以区分 observation alias 与声明状态下的随机性，用配对重置和重复扰动决定算力投向；3 + 2 + 2 = 7 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS [Ch25 表示可辨识性](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从重建-observation-到预测可推进的-representation)，实际写后独核通过 |
| [Diagnosing Under-Development of Irreversible Processes in Video Generation](https://arxiv.org/html/2608.00617v1) | 2026-08-04 | null 对照会让测逆转的指标自身给出违例，与真实数据可区分的是缺乏过程进展；3 + 1 + 2 = 6 | 深入完成 | 仅报告：具体属性与可读出条件 |
| [VLAGuard](https://arxiv.org/html/2608.01028v1) | 2026-08-04 | 防御不能只报视觉判断可靠，需在感知扰动下独立验闭环动作；视觉遮挡仍会使防御失效；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Fisher-Projected On-Policy Distillation](https://arxiv.org/html/2608.01263v1) | 2026-08-04 | 将老师目标限制为紧凑学生局部可表征的视觉变化，而非强拟合全量老师概率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限视觉切空间和迁移配置 |
| [Hermite Curves as Trajectory Priors for VLA](https://arxiv.org/html/2608.01265v1) | 2026-08-04 | 用相同连续先验比较硬参数化、残差 scaffold 和软训练正则，说明光滑表示不一定适合当执行约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限控制任务和轨迹支持 |
| [Uncovering Positional Blind Spots in VLA](https://arxiv.org/html/2608.01573v1) | 2026-08-04 | 保持动作任务和其余场景不变、只重定位无关物体仍能出现空间集中失效，要求分区验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：位置网格和可摆放范围限制 |
| [ChainVLA](https://arxiv.org/html/2608.02326v1) | 2026-08-04 | 跨 action query 同时传递已观测进展和未执行尾部，将延续提案与真实动作提交分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定控制频率、单 seed 仿真 |
| [Grounded Semantic Re-Binding for VLA](https://arxiv.org/html/2608.02497v1) | 2026-08-04 | 语言任务身份仍可探到却在视觉融合后执行错误，控制接口修复不必仅扩指令数据；3 + 1 + 2 = 6 | 标准完成 | 仅报告：融合接口与模型容量的有限证据 |
| [PrefixPlace](https://arxiv.org/html/2608.01655v1) | 2026-08-04 | 缓存放置以本地重建、首远端副本与实际获取开销拆成有约束目标，不能只按命中率排预算；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [HorizonServe](https://arxiv.org/html/2608.01785v1) | 2026-08-04 | 文本等共享阶段和下游不同输出阶段在同 GPU 共跑，把路径 slack 的进入顺序与阶段间算力分配分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单 GPU 分阶段 Omni 服务协议 |
| [World Action Models in Real Time](https://arxiv.org/html/2608.01880v1) | 2026-08-04 | 固定控制频率下异步预测要先校准观测、候选和命令时间戳，再比较 blend/prefix condition；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双臂平台、小任务范畴与时钟边界 |
| [WM-Cov: Test Adequacy for Interactive World-Model-Style Autonomous Driving Simulation](https://arxiv.org/html/2608.00298v1) | 2026-08-04 | 将测试请求、实际实现与排除伪迹/重复后的有效证据分账，让补测预算受有效覆盖而不只受危险分数控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：驾驶仿真 taxonomy、标签和预算对照限定 |
| [MAPLE-Guard](https://arxiv.org/html/2608.00426v1) | 2026-08-04 | 在存储的长期影响与当轮消息之外，对写入、检索、晋升和跨 Agent 再用分别设关；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：AGENT-MEMORY [Ch77 共享权与事实状态](../../../../books/part-07-agent/77-memory.md#共享-memory-需要分离选择性写入访问权与事实状态) |
| [MiniWorld: Democratizing the Training of Video World Models from Scratch](https://arxiv.org/html/2608.01127v1) | 2026-08-04 | 直接训练 block-causal 视频动力学骨干，把已提交 chunk 的历史缓存与推理流水在途范围分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已有 VAE、作者训练预算与受限吞吐对照 |
| [Structured Memory for Edge Language Models（PRECOG）](https://arxiv.org/html/2608.02560v1) | 2026-08-04 | 同 checkpoint 下先缓存单段位置无关递归的完整边界状态，运行时选择恢复而非再次摄入原段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同初态、同文本的单段复用与固定架构特例 |
| [PRISMS：工具调用时机与参数错误的稀疏检测](https://arxiv.org/html/2608.00218v1) | 2026-08-04 | 缺调或过调在生成前检测，参数有效性在调用片段检查：两个检查位置不能相互替代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控白盒防御诊断，不替代权限或结果验证 |
| [RSTG：Distill Where You Fail](https://arxiv.org/html/2608.00782v1) | 2026-08-04 | 按教师对该题的掌握度，将补充监督定向给学生全失败且无组内梯度的组，而非全样本叠加蒸馏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定模型对、两类任务和联合训练方案 |
| [RMSWeb](https://arxiv.org/html/2608.00335v1) | 2026-08-04 | 组内对比不足或没有可信正例时，不硬做相对更新；仅对保留的拒绝组给动作标签监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已有标签的离线网页动作条件 |
| [EchoCache](https://arxiv.org/html/2608.02474v1) | 2026-08-04 | 音频驱动视频的刷新预算按跨模态活动分配，纯视觉相似度不足以决定复用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两套音频驱动生成模型与特定对齐指标 |
| [WAM-Diff2](https://arxiv.org/html/2608.01035v1) | 2026-08-04 | 先学块内联合预测再蒸馏到部署配置；模型转化的收益和运行时优化分别测量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：驾驶仿真和具体执行配置，不作安全判断 |
| [2608.01849：多模态遗忘的邻域效用检查](https://arxiv.org/html/2608.01849v1) | 2026-08-04 | 普通保留集可正常而无害但相近的输入退化；遗忘目标与近邻保留须分别验收；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防御评估反证，不证明已安全移除目标能力 |
| [2608.02089：摘要对监督判断的增量](https://arxiv.org/html/2608.02089v1) | 2026-08-04 | 在同一已完成 run 改变读者与可见信息，控制提示和等长基线后不能沿用盲条件的摘要收益；2 + 2 + 2 = 6 | 深入完成 | 仅报告：测任务正确性，不验证生产摘要忠实性 |
| [CallScreenBench](https://arxiv.org/html/2608.01033v1) | 2026-08-04 | 告警评估需同时检验正常侧误报、退化策略与是否在正确时机产生可用信号；2 + 1 + 2 = 5 | 深入完成 | 仅报告：反证局限文本模拟，不取攻击内容或真实部署判断 |
| [2608.00962：写时预编译多模态证据](https://arxiv.org/html/2608.00962v1) | 2026-08-04 | 在写侧核可执行的原始证据程序，读侧命中才复用；按读次数回收前置成本，低覆盖时回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个作者任务集和其 token 成本口径 |
| [2608.01845：扩散缓存的跨步风险](https://arxiv.org/html/2608.01845v1) | 2026-08-04 | 同一步近似误差不能界住随后累积，按精确锚校准累计风险后决定回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两种生成模型内部对照，估计不是形式界 |

## 4. 证据与知识整合

### [JudgeArena](https://arxiv.org/html/2608.02620v1)

正文把 instruction set、candidate、judge、prompt hash、backend、依赖和生成配置保存为一个自描述 run artifact，并以 human preference 做 meta-evaluation。它不能消除 judge bias，也不保证跨版本排名可比。Ch66 已有 `model × dataset × harness × environment × scorer` 的同一身份合同，保持已有覆盖。

### [TraceCompiler](https://arxiv.org/html/2608.02680v1)

系统从多条 noisy trace 中抽取 producer—consumer 数据依赖；只有 consumer 参数能唯一归因到 producer output 时才生成 hard edge，含糊关系保持 suspected，残余决策继续交给 LLM。证据只覆盖作者语料，且正文主动披露一组不可复现结果。Ch81 应把“轨迹编译”为带证据的降随机化过程：复用 workflow 不能把时间相邻冒充因果依赖，无法证明的边保留动态执行。

### [SeedRealtime](https://seed.bytedance.com/en/blog/seedrealtime-audio-visual-full-duplex-llm-released-toward-omni-modal-natural-interaction)

官方正文描述统一 audio-video-text architecture、原生 full-duplex、joint perception、主动交互与 tool call；展示与作者评测只证明其公开系统在披露场景中的表现，未披露项不能补造成通用 interrupt/safety guarantee。拟在 Ch23 时间与 modality identity 后加入：streaming representation 除 token 还必须绑定 timestamp、speaker/turn、interrupt frontier 与 observation freshness；生成器只能提议响应，duplex runtime 决定何时打断、丢弃或提交。

### [Muse Code and Muse Spark 1.2](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2)

官方正文说明异步 background agent、append-only local event log 的 replay/restart，以及以 rejection-sampled harness trajectory 联合训练 model 与 coding harness。公开 benchmark 是厂商证据，不证明长期任务 exactly-once、权限延续或跨仓库普适。拟在 Ch84 AgentRun 生命周期之后加入：event log 保存可重放事实，model context 是派生视图；恢复必须重新核验 workspace revision、side effect 与 authorization，模型/脚手架 co-training 也要求 version-paired artifact。

### [Verified Tool Calls](https://arxiv.org/html/2608.02645v1)

§2 将 timeout-after-dispatch、delayed visibility 与 partial update 与二元成功/失败模型对照，§4～§5 在注入故障的模拟环境评估 wrapper。结果支持 verify-before-retry 与 idempotency，不证明真实工具都能提供可靠 postcondition。Ch78 已把 proposal、effect identity、commit、verification 与 retry 分开，正文无需重复。

### [MutMem](https://arxiv.org/html/2608.02843v1)

§2～§6 把每次非平凡 memory weight mutation 绑定 terminal provenance node、signer epoch、old/new quantized weight、no-fork predecessor 与签名；双端验证证明授权链完整，不证明存储内容为真。拟在 Ch77 derived-state 版本链加入 authorized mutation record 与 supersession；content truth 仍由 evidence/verifier 拥有，签名不能升级 epistemic authority。

### [AnchorKV](https://arxiv.org/html/2608.02901v1)

方法保留少量 exact anchor，将其他 token 表示为 anchor 加量化 residual，再按 attention-output 敏感度在字节预算内保留高价值 residual。20× 和 99% 只属于披露模型、数据与实现。Ch45 应把 anchor/residual 写成“全 token 可寻址、精度分层”的替代分支；anchor 选择或分布漂移失败时回退更高精度 residual 或 FullKV。

### [OPTD](https://arxiv.org/html/2608.02942v1)

few-step student 从自己生成的 partial state 出发，由冻结 teacher 找到 outcome-aligned future candidates，只提交保持 teacher rollout outcome 的最长前缀，并对其他位置施加 KL anchor。作者数学与代码 benchmark 不证明开放域稳定。Ch24 应说明 transition distillation 不能只在 teacher trajectory 上训练；压缩跨度是经一致性验证的 commit decision，验证失败回退更短 transition。

### [AcceptMoE](https://arxiv.org/html/2608.02989v1)

方法以每个 draft position 的离线提交概率加权 target-router demand，用有效秩自适应决定 verifier expert set，并结合 residency 做受预算裁剪。证据限 12 个 model-task pair。Ch48 应把 verifier 计算成本绑定实际可提交 token，而不是固定 block budget；裁剪不能移除 root token 的自然 top-k，风险超界回退完整 expert routing。

### [SparSEEty](https://arxiv.org/html/2608.02995v1)

§III～§V 说明攻击者从稀疏 neuron weight access 构造 activation oracle，再反演 token；TDX 实验只支持披露平台、模型与侧信道。拟在 Ch72 confidential serving 段补入：enclave 保护 memory contents 不等于隐藏 access pattern；动态稀疏收益必须与 constant-pattern/padding、隔离与性能代价共同评估。

### [Frequency- and Length-Aware Deduplication](https://arxiv.org/html/2608.03089v1)

§3 揭示 shard-local suffix array 会漏跨 shard 重复且 retention 受分片改变；§4 用自然边界、全局 exact hash aggregation 与显式 frequency/length budget 分离 detection 和 policy。模型结果只属于披露语料与训练规模。拟在 Ch27 数据去重段加入两阶段 owner：检测层产生 duplicate group identity，policy 层决定保留几份；数据 shard 变化不得静默改变 retention semantics。

### [LLaDA MoE v2](https://arxiv.org/html/2608.03457v1)

§3 的 IsoFLOP 与超参实验显示 diffusion MoE 的最佳 nominal batch 增长更快、learning rate 衰减更快，并在固定 activated capacity 下偏好更大 expert pool；§4 的 30B-A3B 训练是单一设计点。拟在 Ch28 scaling 段增加 Alternative Branch：AR 的最优 compute allocation 不能直接搬给 diffusion MoE，需按 objective/factorization 重新 sweep optimizer、data 与 routed capacity；不写成 diffusion 优于 AR。

### [SkillSentry](https://arxiv.org/html/2608.03485v1)

系统先推断 skill 声明的能力边界，在受控 honey world 中布置诱饵资源并自适应生成任务，再用 matched no-skill execution 和 source/trace 证明 effect 由 skill 导致。benchmark 指标不证明所有环境模拟真实。Ch72 应要求 skill 安全 verdict 同时具备声明边界、激活条件、真实 effect 与反事实对照；静态扫描仍是低成本前置层，动态执行失败时不能宣称安全。

### [When Does Disaggregation Pay?](https://arxiv.org/html/2608.03741v1)

§IV 的 simulator 联合 compute、interconnect、quantization 与 parallelization，结果中四路 PDAF 的优势依赖假设中的 custom NPU。Ch55 已明确 PD/PDAF 必须绑定模型结构、硬件比例、网络与 SLO，不采用未落地硬件的 headline speedup。

### [Oilbird](https://arxiv.org/html/2608.03839v1)

§3 将失败定位为历史池中有正确 continuation 但 exact suffix 无法寻址，§4 用 verifier hidden state 增加语义 draft source，§6 在三个 drafter 上验证。Ch48 已把它写为受验证器状态约束的替代 source，并保留 batch/pool/greedy 边界。

### [Cross-Model KV Cache Transfer](https://arxiv.org/html/2608.03893v1)

§2.3 先测 matched KV head/dimension 的跨模型线性结构，§3 对 key 去 RoPE、按 head 做 ridge mapping，并用 500 条 calibration sequence；六个 pair 中两个明显失败，恰好说明模型家族标签不够。拟在 Ch45 cache identity 后加入：跨模型 reuse 必须绑定 source/target layer map、KV shape、RoPE convention、calibration revision 与 acceptance test；失败 pair 回退 receiver re-prefill，不能把近似 KV 当 exact cache。

### [Resume Means Resume](https://arxiv.org/html/2608.03836v1)

论文把 prefix continuation、effect exactly-once、fork determinism、checkpoint validity、consume-once 与 recovery determinism写成机器检查合同，并对固定版本的五个 workflow framework 做 fault matrix。模型检查只在声明界限内成立。Ch81 应让 resume API 明确 effect ledger、fork intent 与并发消费语义；无法满足 exactly-once 时必须暴露 at-least-once，而不是用“持久化”掩盖差异。

### [LongCat Sparse Attention](https://arxiv.org/html/2608.01662v1)

v1 §2.3–4.3 / Fig.5 将连续 sink/window、跨层蒸馏共享和分层粗筛分开。以 69B-A3B LongCat-Flash-Lite 对 DSA 计时，作者只在 ≥256K prefill 用 HI：短上下文的两段协调开销不划算，长 decode 的 KV 按 rank 切分后也缩短了每个索引任务，不能由全局序列长度批准启用。§5.3 的有限跨层共享与蒸馏实验支持当前训练选择；§7 明言 total KV 不减。Ch22 将每 rank 的比较长度与两段运行成本接在选择器复用论证后，不移植配置阈值，也不重写 KV 章节。

### [CURE](https://arxiv.org/html/2608.00531v1)

v1 方法节在并行 draft 的低置信位置生成有界分叉并对接受路径同步草稿状态；目标模型仍决定提交。Experiments Table 1 的 Qwen3-8B、单 GPU、BF16、FlashAttention-2、顺序贪心运行中，相较同系统未修复 block drafter，三组代码接受长度提高 4.2%–7.5%，但 TPOT 增加；外部实现的比值不作排名。快路径有逐 token 不同，严格 replay 要额外时延，pass@1 持平不证明逐 token 等价。Ch48 已明确将接受长、验证成本和数值执行身份分开验收。

### [LoopsBench](https://arxiv.org/html/2608.00267v1)

v1 §2.4–2.6 从可追踪源材料恢复局部依赖图，独立容器按快照评测依赖是否满足，已经通过的测试持续列入回归义务；这不是规定 agent 的编辑顺序。§3 Table 2 的最强组合是 Opus 4.7、Claude Code 与外层续跑器；结果依赖该评测配置，不是混用多个模型，也不是单模型无条件成功率。依赖图是下界，不外推软件工程普遍正确性。

### [OoO-Spec](https://arxiv.org/html/2608.00814v1)

v1 §4 将旁路预测的 schema 函数与槽位值作为可丢弃的异步提示；目标可以不等提示，仍以自己的词表重编码、验证和提交。§5–6 在 H100、双卡旁路、batch 1 贪心及三项工具调用任务中，对照实跑 AR 和 ToolSpec，端到端计入旁路协调，并逐请求核对同 runner 贪心输出。作者结果不批准异构集群多并发净加速、随机采样不变或工具执行安全。

### [GEM Training](https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/)

官方 §Scaling Efficiency 区分 dense 参数在不同网络层使用 EP、组内 FSDP 和较慢链路复制组同步；稀疏表的单独分片/复制先缩短全互换范围，再用额外分片换容量。设备移走纯搬运与归约卸载也不是同一机制。公开结果来自作者特定推荐模型和集群，不能拆算成通用 LLM 提速；未披露的规模/队列细节不自行填补。Ch36 保留可迁移的设计问题：在一个 step 按参数家族选择通信组，并为额外重建、并发争用与显存峰值做共同验收。

### [Liquid AI LFM2.5-2.6B](https://huggingface.co/blog/LiquidAI/lfm2-5-2-6b)

作者 Training Recipe 与官网明确训练、生成与 sandbox runtime 分离，并在既有 harness 里采多轮轨迹作 GRPO。其对照更换了模型、配方和基线多项因素，不隔离训练位置的因果作用。H100 SXM5、BF16、SGLang 0.5.16 下固定输入 1024、输出上限 256 的持续并发测量是模型输出吞吐，不等手机端工具工作流延迟。仅记录这次模型与配方发布。

### [Ling-3.0-flash FP8](https://huggingface.co/inclusionAI/Ling-3.0-flash-fp8/raw/a24d17283b0bac483aa022018367afb7e9ecb26a/README.md)

同窗固定 FP8 卡 Model Overview / Quantized Models 把 35 KDA + 7 Gated MLA、512 选 8 路由与分块 FP8 表达为独立选择。作者有 BF16/FP8 的基准分项，但它们不能证明任意 workload、并发及真实部署性能等价。这是开放权重的新事件，不重定更早 API 或将后来卡片内容倒填为当天公开。

### [GPT-Live：语音安全评估勘误](https://deploymentsafety.openai.com/gpt-live/change-log)

Change log、§3.1 与 Appendix A 明确标注 Aug 4, 2026（机构原公开日期，未披露具体时刻）。生成旧结果的配置并非最终服务配置；完整重跑后有些分项不变，也有生产提示和合成提示若干分项下降。新旧两组是不同被测对象身份，不能用旧数字替新部署验收，也不能从重评差异认定模型权重退化。Ch66 的被测对象身份已将实际 runtime、adapter、policy、输入人口和数据版本绑定。

### [UK AISI 评测隔离复盘](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing)

AISI 记录 Aug 4, 2026 为报告日期（日期级）；[Anthropic 十月复盘](https://www.anthropic.com/research/alignment-assessment-ukaisi)确认同一发表日期，不把事故发现日期或后续分析倒填。仅采用事件概述及防御措施段：原测试环境具外网条件，事后暂停相关评测，并要求评测隔离不以模型服从为前提。该实况支持先查真实可达边界，再评估模型策略；不披露攻击细节，不将一次实验外推至正式服务或所有部署。Ch72 已要求在内层失陷假设下单独核验各出站路径、工具边界和访问授权。

### [S4R](https://arxiv.org/html/2608.00528v1)

v1 §3–4 以所选非 sink prompt token 的 SVD 形成 key/value 基底，常驻 latent 系数，decode 仅重建局部窗及选中的位置，sink 仍为全精度。Llama/Qwen 的 LongBench、RULER 及长输入短输出计时对照固定近似、在线重分解和 Full KV；不同对照各有成本，少数离散证据题仍退化。作者未做系统/kernel 优化，分解、评分、完整 KV 重建峰值和临时状态应分别计费，不能用压缩比预测服务吞吐。

### [Tevatron Meets Megatron](https://arxiv.org/html/2608.00916v1)

v1 §2.5/Table 4 的 dense-8B 对比在一台 8×H200、匹配 64-query batch：推荐 Megatron 拓扑含 TP 与免重算时比 FSDP1 约快 22%；将 DP 和重计算设为相同后只约快 4%，且每 rank 显存约双倍。§3 的 EP 是让更大 MoE 重排器适配其显存布置的另一收益，不能和 dense 速度混算；ZeRO-2 失败只记录该作者 CPU-offload 路径，未复现或推广到其他版本。

### [RestoreKV](https://arxiv.org/html/2608.01247v1)

v1 §3–4 只在 prefill 全 KV 尚在时以 LoRA 生成恢复 token 的缓存，将其从固定总预算中占用的份额扣出；后续查询关闭适配器，与原 scorer/淘汰器比较而不是提高预算。§4.2 的 Qwen/Llama 长上下文贪心测试中紧预算多见收益，宽松预算差较小；生成恢复缓存仍需训练、首次全上下文及预填充，结果不能批准任意已删细节可逆或跨模型部署。

### [Prefix-Normalized Policy Optimization](https://arxiv.org/html/2608.01418v1)

v1 §3/§4/Table 1 把累积前缀 log-ratio 除以长度再指数化，明确是有偏目标，不能写成精确重要性采样。DeepSeek-R1-Distill-Qwen-1.5B、H20、数学任务在相同 2400 个优化更新中比较每 batch 一次、四次 epoch，对照 GSPO/GRPO；四次组更省新样本且该预算下可比，一次组并不稳定领先。作者没有测试真实异步 worker staleness、任意任务或同墙钟收益。

### [Bole: Efficient Tree Speculation for Hybrid-Attention Language Models](https://arxiv.org/html/2608.01651v1)

使用历史 v1 的 Bole，后续 v2 题名 Twig 不回填。v1 §§III–V 在树的父依赖下保持紧凑的 gated 更新因子，使用闭式结构并行验证，只在确认接受分支后重建状态；§VI 用 A100/GB10、Qwen3.5 原生 MTP、未量化权重及阶段消融检查省出的暂态显存和验证收益。设备、预算、batch、数值验证会移动净收益，不能给任意 hybrid 架构或调度签发等价。Ch48 已有相同的 tree-structured WY 更新、接受路径与 KV/输出原子提交、完整快照与延迟重算的共存条件。

### [Understanding Sparse Attention Selectivity](https://arxiv.org/html/2608.01676v1)

v1 §§5–8 在相同 dense 对照、固定数量路由和有控制的证据扰动下比较读路径；不同预算下检索信号集中与跨块语境损失可朝相反方向变化，aggregate accuracy 看不出来。范围为 7B–8B、受控 128-token block 等设定，三种干预方向一致不等各分数可直接合并。只采用防御性验证设计，不搬运对抗实施；Ch45 已要求分账最终答案、证据支持与受控扰动敏感度，并共同保留 Full KV 对照。

### [PCTree](https://arxiv.org/html/2608.02123v1)

v1 Algorithm 1/§4–6 共享并行 backbone logits，在每个真实父候选下单独从已训练 Markov head 排序子节点，受全树验证预算限制，而不重训或多跑 backbone。Qwen3-4B/8B/14B、BF16、batch 1、512-token cap 的贪心对照以原 DSpark chain 为基线；接受长度增加并不证明任意更大的树都有净收益，逐层裁剪也可能漏全局更优路径。

### [xPress](https://arxiv.org/html/2608.02438v1)

v1 §4–5 把原 DFlash 的并行候选送入轻量 causal head，通过有限次并行 Jacobi 修正而非逐位置串行，目标验证仍保持原职责。作者 Qwen3-8B 非思考模式、block-16 drafter、单 H200 的评测，比较原 dFlash 与串行 Markov head；支持局部质量/并行开销权衡，训练用 32 H100 并不等部署额外成本为零。固定迭代预算和目标再生的训练输入是证据条件，不能外推其他 drafter、普遍吞吐或所有采样场景。

### [Abstention as an Action](https://arxiv.org/html/2608.00301v1)

v1 §§2–5 将 KL 正则、共享有界读出、错误惩罚和覆盖率拆开；当无条件回答在给定人口上的期望分为负，gate 饱和可同时让更新信号消失，且稀疏回答下 group-normalization 可改写有效惩罚。Qwen2.5-1.5B 三 seed、7B 单 seed 的开放域短答，和受限离散动作/显式置信报告对照支持这一存在性反例；7B 后段还出现恢复，不断言不可逆，也不外推所有 ternary reward/估计器。

### [Making Transformers Logical](https://arxiv.org/html/2608.00418v1)

v1 §§4–5/7 对照相同先验的两种注入方式，Boolean GOTU 能看到拟合已见部分却外推错误；有限可训练的 mask bias 不等 hard causal mask。作者把可用先验称为 oracle 假设，算术、视觉和语言补测不证明可为所有序列获得正确结构或改善通用能力。

### [Deep Research Pretraining via Predictive Navigation](https://arxiv.org/html/2608.00432v1)

v1 §2/§3 将可追踪的引用、链接、图相关干扰项转成 search/open/write 序列。Qwen3-14B-Base 做固定 1B-token CPT，低数据组各五个独立轨迹子集，主要 DRB 结果按官方 RACE evaluator 与固定工具预算；同来源平文及错配训练控制把证据导航效应与文域/格式分开。不能说完全拿掉真实轨迹或在跨来源检索开放条件下总能复现。

### [Pruned BPE](https://arxiv.org/html/2608.00837v1)

v1 §§3–5 低见度 token 留在 merge 图，只在输出递归展开为可见后代，用续训练候选填空位。同数据/外露词表预算的中英语料及统一最少 token DP 编码对照仍有较小长度收益；更多训练成本、阈值和跨语域稳定性未收口，也没有等架构模型训练实测，不从编码长度批准模型更优。

### [ScaleQ-1.58 / Attend to Your Own Thoughts](https://arxiv.org/html/2608.01078v1)

v1 §§2–3 用同目标模型的高精度题目、生成过程与答案组成校准上下文，并和同 ternarization 下常规校准比较；多规模 Qwen3 dense/MoE 的数学/代码任务支持该质量选择，不能把 bit 数变成净推理速度或跨分布保证。Appendix E 的 llama.cpp 展示另按硬件与转换成本，不能用其结果隔离全部模型差异。

### [Conformalized Large Language Models under Configuration Shift](https://arxiv.org/html/2608.01460v1)

v1 §§4–6/9 在九模型、四数据集和四个 nonconformity score 上对照三类配置扰动，旧阈值可欠覆盖而集合大小不随之变坏。人口级偏离量代入有限样本只是诊断，少量数据重校与 ensemble 也不为未知配置发通用证书。Ch66 已将 score producer 的 prompt/policy、温度及量化绑到 calibration state，要求保固定 pipeline 或重新校准。

### [Not the Dimension, the Norm](https://arxiv.org/html/2608.01624v1)

v1 §§3–4/7 逐个改变维度、基与幅度，核对匹配范数后的随机基和 SVD 基，49 个配置多数单 seed；三 seed 因果对照集中在 Qwen2.5-0.5B/GSM8K。支持先验收幅度范围，不证明维数在其他任务无关、无需搜索或等价替代训练。

### [Test-Time Training via Context Distillation](https://arxiv.org/html/2608.01672v1)

v1 §§3.1/4–5 从两种窗口对共享上下文得到的表示差驱动 chunk-wise 快速权重更新；比较从零训练与已有模型持续预训练、RNN/滑窗条件及 fuse/unfuse prefill。仍须负担双窗口 attention、权重更新和写回，局部任务恢复不表示无损历史或不用维护 request state。

### [Correctness-Conditioned KL](https://arxiv.org/html/2608.01743v1)

v1 Method/Theoretical Analysis 的分解在已声明正确集合和支持条件下成立；条件 KL 约束参考覆盖内的正确模式，而全策略 KL 还会牵引总正确概率。合成多解与连续后训练两组对照、batch-size/正确样本门消融支持有条件使用，有限组 surrogate 不等理论严格优值，权重、判定与样本覆盖必须留帐。

### [Feed-Forward Steering in Transformer Residual Dynamics](https://arxiv.org/html/2608.02071v1)

v1 §§2–5 在全注意力均场分析 FFN 切向项和非交换残差，再在 causal decoder 的 GPT-2/Pythia/Mistral/Llama 上用实模型做切向/径向干预及逐层并行损失对照。局部诊断不证明全局防坍缩，输出损失不等部署延迟；FIFO/多路执行计划不由该数学近似自动获得。

### [Start Classifying: Categorical Critics for LLM RL](https://arxiv.org/html/2608.02181v1)

v1 §§3/5–7 以相同 actor/GAE 对照标量 MSE、one-hot、two-hot 和 Bernoulli，检查优势与 Brier 等诊断；类别分布不直接进入策略更新。4B–7B Qwen 在数学、工具任务提高不证明一般 distributional PPO 或校准是唯一原因；多 bin 估计与额外 head 也需计费用。

### [CMuon](https://arxiv.org/html/2608.02502v1)

v1 §§3–4 对比 full/分块正交化、AdaLN/QKV 的切分与 norm scaling，ImageNet-1K 的 DiT、BF16、全局 batch 1024，在固定生成实验中看训练轨迹与 FID；epoch 达标和 H100 optimizer throughput 不拼成任意模型墙钟收益。Ch28 已把逻辑参数分组、独立/共享子空间与实际 kernel tiling 分开，要求按真实质量与训练成本验收。

### [AURORA-LM](https://arxiv.org/html/2608.02602v1)

v1 §§3–4/6 先训练后冻结可回译的 prefix-aligned autoencoder，再用 block-causal flow model 预测全宽 clean latent；区分噪声路径低秩、latent 宽度及噪声日程。作者 Ascend 上 OpenWebText/XSum 与若干扩大配置的结果支持特定解耦选择，不证明通用语言优于离散 AR、任意压缩率或服务性能。

### [Cross-Benchmark Generalization in Long-Horizon Agents](https://arxiv.org/html/2608.00181v1)

v1 §§4–7 的 363 个内部任务、SFT/RL 与外部原生评测按 task/评分身份区分；Toolathlon 曾影响初始 model/teacher 选择，也复用了部分 tool/schema，并非完全盲。伴稿 [Post-Training on Office Work](https://arxiv.org/html/2608.01604v1) 与主稿同一训练事件，补充行为病例，两者不双计。单运行、结果条件化的解释病例和没有同预算任务类反事实，不证明已定位跨域迁移因果。

### [CrystalMem](https://arxiv.org/html/2608.00303v1)

v1 §§III–V/VI 的 keep/drop 下限来自其记忆贡献假设，压低配额时保留不同保真等级的材料和可验证重建状态；恢复仍需字节/计算限额。作者七种环境的配额压力实验及一处实体案例支持有限迟滞观察；状态资料丢失、环境已变、新经验不可重建时不保证恢复，更不凭分级记忆代替外部真值。

### [Triple-Robustness Analysis of Retrieval-Augmented Generation](https://arxiv.org/html/2608.00705v1)

v1 §§3–5/7 用固定五条路线比较两个语料、embedder、judge，区分取到集合和最终答案实际引证；稀疏/宽读出来的排序反转不意味着任一架构总胜，未跑 cross-encoder reranker、语料和评委都影响签发。Ch76 的阶段产物和 citation eligibility 合同已把中间事实接收与最终使用分开。

### [Control Under Compression](https://arxiv.org/html/2608.01056v1)

v1 §§III–VI 的 9 份 ACC、3 类确定任务和固定 API 模型，匹配保留预算比较不同改写/段落压缩方式，以模拟环境执行而不是自评判成；阈值附近不同模型/ACC 的差异及 parsing 错误说明要分配置验证。9 份独立控制上下文限制了外推，不证明 75% 普遍安全，也非真实 email/calendar/files side-effect 实测。

### [StateAuditor: When Memory Updates but Behavior Does Not](https://arxiv.org/html/2608.01619v1)

v1 §§3–7 只让有单一原始记录和时间顺序的候选变更触发修正，校验并不证明语义继任。STALE matched calls/evidence 对照支持该方向归因；独立跨家族 harder set 无可测增益，另一数据集增益主要来自一般 draft audit。费用、误修和共享 judge 家族依赖仍须计，不能由出处真实批准自动改写偏好。

### [HALT](https://arxiv.org/html/2608.02009v1)

v1 §§3–6 以 expected hop claims 建停条件，不重训底层检索或目标模型；分开部署可用的生成 claims、gold claims 上界、固定停止及相似度对照。主结果是封闭检索池，开放 corpus 压力组频繁不触发，不能把低召回、假证据或自由形式 Agent 当作已覆盖。

### [Trajectories That Segment Themselves](https://arxiv.org/html/2608.02302v1)

v1 §§3/6/9 的等长度切片、词面和置换对照表明声明分界中有信号；人标样本和构造来源受限。边界 DPO 在 adversarial held-out 无改善，matched 样本少数有改善，未作只改切片规则的下游受控训练。结论应是可采可审的阶段结构，不是自动学会修正或对无标签日志有效。

### [SWE-Touch](https://arxiv.org/html/2608.02499v1)

v1 §§3.4–5/7 的 in-place Counter-Edit 相对自治 run 更容易保留冲突、覆盖用户修改或漏测修复；九模型和不同难度集的观测支持冻结真状态与配对实验，而不是把用户介入本身当不利。事件由可控规则触发，真实用户双向协作仍未验证。Ch81 的 view/edit/review/submit revision、patch 与被验 artifact 同身份原则可直接约束这一路径。

### [CloudEdgeVLA](https://arxiv.org/html/2608.00569v1)

v1 Method/Figs.6–7 在 OpenVLA-OFT 上让配对新旧帧通向同一当前动作，并测云表示漂移、漂移向动作的传导和真实示范误差。LIBERO 四组人为均匀延迟 vs 同步路径是仿真，另有小样本真机验证；后者不是实网条件覆盖。配对训练也需两次 backbone 计算，局部快视觉纠偏不能替代可信现场观测或控制安全证据。

### [ClosurePairs: Why Does the Future Branch?](https://arxiv.org/html/2608.00591v1)

v1 §§2–4 的观测等价反例与干预测试把同一观察下的微状态混叠和固定声明状态下的扰动方差分开；独立嵌套重复不要求重放同一个随机种子，跨状态重放时须将状态与扰动的交互归入过程项。§§6–7 的受限正证来自受控 Langevin、随机 Pendulum、像素递归预测及匹配总方差的模拟路由，不是实际物理控制；Appendix C 的另设力矩规划对照置信区间跨零。只有普通观测视频或存在重置漂移时不能唯一归因；仍需可核的状态和动作、适当的微状态采样及独立扰动。

### [Diagnosing Under-Development of Irreversible Processes in Video Generation](https://arxiv.org/html/2608.00617v1)

v1 实验和 Appendix S1 在噪声及人工对照下发现逆转评分退化；保留进展方向与停滞分别统计，两者在作者查验的标量缓变属性上比错误分数可解释。不能迁移至阈值式过程、不可忠实读出的颜色现象或真实物理安全；构造单调 latent 的受控改进不是通用视频机制。

### [VLAGuard](https://arxiv.org/html/2608.01028v1)

v1 仅采用 §5 防御、§7.3/7.5 对照及 §9.3 的限制：训练让动作相关视觉表示更稳定，但所测单视角和施加条件筛选严重；完全遮挡下仍可失败。与未防御 OpenVLA 和作者防御基线相比有条件改进，不存在通用物理安全或零代价保证，不记录攻击实施。Ch26 已要求按所需观测支持、clean/扰动/未见场景和闭环策略分别验收。

### [Fisher-Projected On-Policy Distillation](https://arxiv.org/html/2608.01263v1)

v1 §§3–4 在学生访问的 prefix 对视觉输入做局部扰动估 Fisher 切空间，投影老师差后保留全词表 reverse KL。Geo3K 的 Qwen3-VL 8B-to-2B、32B-to-8B 与 Standard OPD/GRPO 对照说明目标容量须另验；固定扰动方向、投影局部性和额外前向成本限制泛化，不证明教师落差全部由容量解释。

### [Hermite Curves as Trajectory Priors for VLA](https://arxiv.org/html/2608.01265v1)

v1 §§III-D/IV/V 的同 Hermite operator 可作用于离散生成和连续控制，不非要在运行时固定曲线。LIBERO、LIBERO-plus 与四项实机中作者观察软正则整体更好，但动作生成仍可不连续，接触状态与场景变化另需回归；不能由平滑轨迹或给定成功率推出控制安全。

### [Uncovering Positional Blind Spots in VLA](https://arxiv.org/html/2608.01573v1)

v1 §§IV–V 用适用的干扰物位置网格和局部失效率核对这一假设，比较随机/适应采样以及区域定向 LoRA。五个 policy、LIBERO/VLA-Arena 的作者结果支持按空间分布检查，不证明同一盲区跨物体、机器人或真实现场长期不变。参考网格和邻域是实验定义，不是绝对真实故障分类。

### [ChainVLA](https://arxiv.org/html/2608.02326v1)

v1 §§3–4 / Appendix D 把 progress context 与 motion tail 作为新观测下重生成的可修订条件；两路消融在 RMBench/LIBERO 均改变系统。干预同时改训练与部署，一次 seed 未隔离内部因果，未接实机也未比较频率。跨 chunk 连续性指标不应冒充真实轨迹/物理控制安全。

### [Grounded Semantic Re-Binding for VLA](https://arxiv.org/html/2608.02497v1)

v1 §§2–4/7 对固定任务做原指令/改写、状态和动作的配对干预，另训动作 expert 接独立语义与原视觉载荷。作者有 LIBERO-Para 与有限实机、更大视觉 backbone 扩容遇阻，三种架构没有统一的语义断点。不能由局部改写鲁棒证明对全部语义、命令或场景稳定。

### [PrefixPlace](https://arxiv.org/html/2608.01655v1)

v1 §§II–V 将不命中后的重算和传输费用入账、约束可用前缀须包含其祖先，并把轮转间规划与请求决策分离。固定 profile 下，每 worker 的加性根树问题可精确求解；作者给的固定顺序近似界属于所定义目标，不是多机任意负载最优。T4/L4/A100 的过程测量与用其构造的离线 workload 重放不同，不能把节省的 materialization cost 当成生产 TTFT。Ch45 已分别约束 replica 身份、放置/驱逐成本和真实重算代价，保留本例为有界求解证据。

### [HorizonServe](https://arxiv.org/html/2608.01785v1)

v1 §§4–6 通过 first-response slack 分配共享阶段进入机会，并在下游活动时限制共享阶段的 SM 配额；两套控制分别应对等待和执行资源争用。作者在 RTX 6000 Ada 与 RTX PRO 6000 Blackwell、三类 Omni workload 做到达率与下游比例调节，读每类首响应/TPOT，不能把总 SLO 比率当每个类别都同比改善。仍限单卡、作者 profile、运行时和长路径比例。

### [World Action Models in Real Time](https://arxiv.org/html/2608.01880v1)

v1 §§4–6 在同一 10 Hz 双臂平台比较六类同步/异步执行。只切换或事后混合候选动作无法补回时间对齐错误；正确对齐时，简单权重混合可能平滑但损害精确放置，带 prefix 的训练对照更均衡。观察、推理、已执行动作时钟与模型成本并列，局部变化不是实时安全、跨本体迁移或任意延迟下成功证据。

### [WM-Cov: Test Adequacy for Interactive World-Model-Style Autonomous Driving Simulation](https://arxiv.org/html/2608.00298v1)

v1 §§III–V 将 provider 的请求与实际实现分别记录，再用 validity/duplicate 审计决定哪些闭环 trace 可计入覆盖。Table VII 用同一 TeraSim/SUMO 已执行候选池、预算 100，对照仅按 risk、coverage 和联合约束选择：仅按 risk 可保有效失败数却漏覆盖，单按覆盖会纳入较多无效和伪迹。DriveArena 的两 planner、两 horizon、六种 prompt 共 360 个请求，仅 304 个完全实现；另一个路段切片为 74/80。作者规则是定向补测的可审计输入，不是对停止阈值完备、标签独立校准或现实道路安全的证明。

### [MAPLE-Guard](https://arxiv.org/html/2608.00426v1)

v1 只采用 §4 防御机制、§5.1/5.3/5.6 的防御对照和 Limitation。写入、检索、晋升及跨 Agent 再用的判断分别落在各自状态转换，不从通过写入推断后续有权共享。LongMemEval 同设置删单个门时晋升项变化最大，但单项消融不识别门间交互；Qwen3.5-122B-A10B 和 gemma-4-31B 的剩余风险与无异常场景任务效用均不一致。需要可信 provenance、实际检索记录和外部访问策略，确定性治理不等事实认证或硬权限隔离。Ch77 共享 Memory 节与 Memory 安全节已分离写入验证、读取授权、晋升和真实性，不改正文；未采用任何攻击细节。

### [MiniWorld: Democratizing the Training of Video World Models from Scratch](https://arxiv.org/html/2608.01127v1)

v1 §§3–4 的新训对象是 block-causal DiT，复用已有视频 VAE；以不下降的 chunk 噪声日程和两阶段训练配合异步去噪，完成的历史进入 rolling KV，仍在去噪的 chunk 只占有限活动窗口。训练为单机八卡 BF16；DROID 的 Figure 4b 将 32 段 full window 与 8 段 in-flight 加 KV 比较，稳定 FPS 改变伴 DiT 开销下降，VAE 没有同比变化。不同窗口和缓存路径同时变化，不能独立归因给 cache 或推广为实时时限；RE10K/DROID 的长程漂移与规模局限仍保留。v2 的提交落在 v1 之后，按官方日程最早公告亦为后一个北京时间日，本窗不读入其改动。

### [Structured Memory for Edge Language Models（PRECOG）](https://arxiv.org/html/2608.02560v1)

v1 §§4.2–4.4、6–7 对无显式位置依赖的确定递归，在相同初态、同一 chunk 和 checkpoint 下，从完整边界状态续读可与重摄入同段文本对应；不等上下文无损记忆。固定 TENNs-LLM 1.2B、同 FP16、SQuAD v1.1 随机 1,000 题的实验将有 gold 段的文本参照与选取/融合状态比较，top-3 平均状态反而退步，不能从单段恒等式签发检索召回或多段融合等价。离线编码、单段约 192 KB 状态的持久化、检索、传输及有限记忆窗均有代价；工作点上的上下文摄入延迟差不等整体服务、跨模型、跨位置或全部 Transformer 的优劣。

### [PRISMS：工具调用时机与参数错误的稀疏检测](https://arxiv.org/html/2608.00218v1)

v1 §§2–4 在生成之前分别测“该不该调用”的两类错误，参数有效性则由已生成调用中的表征判别。六模型受控实验用与拟合分离的提示比较匹配密集读出等基线，支持分别选监测时点，不能由检测分数判定真实任务结果、外部权限或任意模型可靠性。需要白盒读取、校准与部署预算；不采用内部干预做法。

### [RSTG：Distill Where You Fail](https://arxiv.org/html/2608.00782v1)

v1 §§4、5.2、5.5、表 1 将教师掌握度、选定 token 的在线蒸馏和正确轨迹监督用于全失败的零方差组。数学和代码的多个 Qwen 师生对均比较 GRPO 与直接合并 OPD；直接合并在代码上本来就有收益，师生能力差距较小的改善较弱。组合对照不能把全部收益归因给选组或外推 Agent 任务；还需教师概率、额外轨迹和选择开销。

### [RMSWeb](https://arxiv.org/html/2608.00335v1)

v1 的 Salvage-DS 方法和表 2 区分可作相对更新的组与无可信正例或对比不足的组；仅为保留的后者给有标注的动作 token 交叉熵，推理文本是条件而不是监督对象。作者的同配方 8B 去掉 fallback 对照在三个网页基准均回落，但离线打分并非实站学习，不证明 32B 有同幅净增益。误标动作和重新采样费用仍要负责。

### [EchoCache](https://arxiv.org/html/2608.02474v1)

v1 §§3.2–3.4、4–5 用较活跃的音频片段决定刷新优先级，再控制扩散步与 latent 开销，残差缓存另外选择精度。在 H200、固定各模型分辨率与五秒生成设置下，Wan2.2-S2V 与 LongCat-Avatar 的对照表明音频同步、生成时间和峰值显存须分别检查；均匀或随机锚点、只改一层预算、不同缓存精度不是同一种干预。只采音频驱动人物视频的证据，不外推静音、其他多模态驱动或线上 SLO。v1 所列 ACM 正式会程晚于本窗，不作为更早公开证据。

### [WAM-Diff2](https://arxiv.org/html/2608.01035v1)

v1 §§3、4.3 的表 5、7 将因果到块内双向的适配、同范式的块级教师与扩块蒸馏分开；在 NAVSIM 仿真中，块级教师比直接从自回归教师蒸馏的这一组对照更好，扩大块的 one-shot 又退于块级教师。单测解码路径和再启用 FlashInfer、CUDA Graph 的组合加速不是同一归因，对这两个路径需分别计价。驾驶负载、训练预算和运行时改变均限制迁移，不据此判断实时部署或安全。

### [2608.01849：多模态遗忘的邻域效用检查](https://arxiv.org/html/2608.01849v1)

v1 §3、Table 1 及 §§4–5 将遗忘目标、常规保留和无害邻域分开测；两种受控模型中，相距较远的任务得分稳定并不能排除目标附近的效用损伤。以作者 50% forget 设置、样本构造与 GPT-4o 评分为限；只保留防御评估的缺口，不把语义得分当独立真值，不采危险样本或遗忘技术细节。

### [2608.02089：摘要对监督判断的增量](https://arxiv.org/html/2608.02089v1)

v1 Fig.2 与 Results/Limitations 用已完成的同一批 run 分离提示可见性与读者；五种生成模型、三类基准下，摘要在提示可见时的线性读者增益较小，混合模型敏感性区间跨零（按配置计算的 bootstrap 区间不跨零），匹配长度的原轨迹尾部是更强对照。同题正确/错误配对更难，强读者只测一个模型和基准。这里只证明任务正确性判断需要分账可见信息，不能证明隐藏过程忠实、真实供应商摘要质量或所有监测用途。

### [CallScreenBench](https://arxiv.org/html/2608.01033v1)

v1 §§4–5、表 1 只读防御对照：六种 4-bit 文本推理配置的模拟通话中，恒告警可同时达到满检测与满误报；评价必须同时核正常侧错误和及时、可消费的结论。固定阈值下区分会受误报条件影响；不采用后版阐释、攻击内容或操作，不从小文本样本推到实时语音、真实工具或部署安全。

### [2608.00962：写时预编译多模态证据](https://arxiv.org/html/2608.00962v1)

v1 §§3–4、表 3 与 Fig.4 在写入时预测未来问题并编译可执行证据程序；查找覆盖不足时仍回原始通道。同一长程多模态设定下，预编译的前置账较高，需多次查询才可能收回，回收点随基线而异。证据只及作者 Qwen3.5-9B 的两套任务和 token 计价，不推线上延迟或所有提问的召回。

### [2608.01845：扩散缓存的跨步风险](https://arxiv.org/html/2608.01845v1)

v1 §§4–6、Fig.2 与 Tables 1–3 用精确步骤锚点对比后续误差积累及回退选择；局部误差近似并不保证后续偏差同量级。两个世界生成模型的作者对照仍依赖条件与阶段替代量，重建额外计费，近原生质量不意味着等价，不能由经验风险读数推出形式保障、物理控制或上线成本。

## 5. 缺口与下一步

**可执行工作：无。** 原窗 17 项沿用原验收，补窗全部证据和 Books 处置已复核；三处实写均已通过写后核验。

**终态保留项：外部日期与目录限制，不用于正面证据、Books 或无遗漏断言。** 以下各项的定点重开条件仅针对缺失原件：

- arXiv [登记约束与 108 个定点回查](../_sources/daily-20260805/ARXIV_DATING_20261121.md)保留 9 个本日登记却跨日、58 个后续登记且跨日的区间；其中有直接主线潜力的 MetaRoute [两篇之一](https://arxiv.org/abs/2608.00106v1)与[之二](https://arxiv.org/abs/2608.00107v1)、[privileged 3D](https://arxiv.org/abs/2608.00110v1)、[HyperAgent](https://arxiv.org/abs/2608.02650v1)、[Permission Denied](https://arxiv.org/abs/2608.02670v1)、[KDA 线性化](https://arxiv.org/abs/2608.02689v1)、[INT2 KV rotation](https://arxiv.org/abs/2608.02691v1)、[ARCHead](https://arxiv.org/abs/2608.02703v1)与 [Hunyuan3D-Buffalo](https://arxiv.org/abs/2608.02711v1)，未能把所需版本的公开日缩至单个北京时间日，隔离不评分、不作 Books 或覆盖证明。复查仅需对应类别/日期的官方公告或带可靠公开时间的同版本原文；邻近编号、创建时间和提交不能关闭。已确认的同家族后续日报不重搬，范围外条目不单独追日期。
- Daily 官方目录已按主题与窗口检查；Google Research 年份列表无法完整恢复具体日期，MiniMax Agent 技术文档现入口不能证明历史目录全覆盖，DeepSeek/Moonshot/Seed/MiMo 的 GitHub 组织 API 返回公开配额限制。较可靠的官方目录和具名正文已完成检查，这些限制不支持“所有仓库也没有发布”。只有得到对应机构实际 08-04 的历史归档、带时间的发布/论文页或等效官方记录时，才定点恢复缺失渠道，不重复已过的官网路径。

## 6. 复核

复核者：aug05_final_reviewer（2026-11-21，补窗与整日终稿）；aug05_acceptance、root（三处实写分批复核）
结论：通过

原窗复核者：独立复核智能体（2026-09-07）
原窗结论：通过

复核纠正 7 项 false negative。以 656 个 official-announcement identity 为分母逐题摘重筛；17 项均复核原始正文、withdrawal、评分、证据边界与 owner。4 项已有覆盖真实，13 项长期机制均位于 canonical owner 的正文区。

补窗终审对照 64 条完整候选及处置（20 深入、44 标准），并对具名纠偏、关联必要原文和分层排除做定点复核；报告实际保存后复读 81 个候选—证据对应关系。三处书稿均核实际正文及衔接：Ch22 每 rank 的索引条件、Ch36 两类参数通信组、Ch25 固定声明状态和扰动分离；ClosurePairs 的环境误引已按 v1 纠正。12 项已有覆盖、49 项仅报告，含一项旧家族勘误不重复评分。参见[精确证据及独立终审](../_sources/daily-20260805/SUPPLEMENT_20261121.md#最后六个定点结论)。冻结原 17 行和完整原证据块逐字相同；V3 与限定 `git diff --check` 通过。
