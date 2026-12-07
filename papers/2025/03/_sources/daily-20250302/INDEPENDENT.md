# 2025-03-02 Daily：独立复核

复核者：Codex（非日报、作者来源材料或 Books 作者）。检查日期：2026-12-02（UTC+08:00）。只处理北京时间 2025-03-01；未读前一日报、Catchup 或 Weekly。

结论：通过（整日独立复核，2026-12-02 北京时间）。仅限本窗与合同约定主题；外部保留项不授覆盖通过，不用于正面证据或 Books。执行范围和签收边界见末节。

## arXiv：公告边界与停止

- [同期官方规则固定稿](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)与[现行说明](https://info.arxiv.org/help/availability.html#announcement-schedule)一致：美东周日到周四 20:00 公告，周五、周六无例行公告，New、Cross、Replacement 和撤回通知均走公告流程。目标 BJT 窗为 `[02-28 16:00Z, 03-01 16:00Z)`；当时 EST 为 UTC−5。两侧计划批次：美东 02-27（周四）20:00 → BJT 02-28 09:00；美东 03-02（周日）20:00 → BJT 03-03 09:00。这是计划时刻，不冒充实际发榜时刻。
- [CDX 精确路径索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250228&to=20250303&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cstatuscode)只定位 arXiv 原榜快照。复核 [02-28 20:00Z](https://web.archive.org/web/20250228200054id_/https://arxiv.org/list/cs/new)、[03-01 00:10Z](https://web.archive.org/web/20250301001056id_/https://arxiv.org/list/cs/new)、[03-01 15:41:28Z](https://web.archive.org/web/20250301154128id_/https://arxiv.org/list/cs/new) 和 [03-02 23:42Z](https://web.archive.org/web/20250302234242id_/https://arxiv.org/list/cs/new)，均为 02-28 日榜（New/Cross/Replacement 为 476/55/339）；[03-03 03:50Z](https://web.archive.org/web/20250303035013id_/https://arxiv.org/list/cs/new) 已换成 03-03 日榜（434/42/361），在此停止。作者记录的 `20250301154500` 请求实落 `20250301154128`；应记请求和实际快照，不能把抓取时刻当成发榜时刻。
- 上述均为整页分区核验，不对窗外目录做逐条题摘筛选。另探测了 [cs.CL 2 月页](https://arxiv.org/list/cs.CL/2025-02?skip=0&show=25) 与 [3 月页](https://arxiv.org/list/cs.CL/2025-03?skip=0&show=25) 的 `skip=0&show=25`；识别为月表后止于首页，未用月表或提交 API 断言零条目。同期节假表及 [3 月 arXiv Blog](https://blog.arxiv.org/2025/03/) 未见推翻日程的信号；2 月 Blog 月归档返回 404，现行状态页不证明历史无异常。原榜与同期日程均可查，结论是此窗口、此公告流程无候选，不是外部受阻；只有具名异常公告或作者其他平台带日期的公开正文线索才定点重开，不承诺全网无遗漏。

## DeepSeek：日期、停止与准入

- [仓库路径历史，第 1 页](https://api.github.com/repos/deepseek-ai/open-infra-index/commits?path=202502OpenSourceWeek%2Fday_6_one_more_thing_deepseekV3R1_inference_system_overview.md&since=2025-02-27T00:00:00Z&until=2025-03-04T00:00:00Z&per_page=100) HTTP 200，1 条、无 `Link` 续页；[提交 diff](https://github.com/deepseek-ai/open-infra-index/commit/3122a25220273cb0806f591e52c4171bd869d8ad) 新增唯一正文，author/committer 同为 `2025-03-01T04:03:12Z`。提交不单证公开。[作者 X 公告](https://x.com/deepseek_ai/status/1895688300574462431) 直开 403，但[平台官方 oEmbed](https://publish.twitter.com/oembed?url=https%3A%2F%2Fx.com%2Fdeepseek_ai%2Fstatus%2F1895688300574462431) 及[平台发布数据](https://cdn.syndication.twimg.com/tweet-result?id=1895688300574462431&lang=en&token=4lfhancbsbv) 均为 200；后者返回作者 `deepseek_ai`、`created_at=2025-03-01T04:11:25.000Z`。[作者 Telegram #51](https://t.me/s/deepseek_ai/51) 原始 `datetime=2025-03-01T04:30:48+00:00`，同题、同机制，短链跳向同一 GitHub 文件。该次跳转末端 503，但固定版本正文另行可读，日期或正文不受阻。公开归属为 BJT 03-01，不以统计日或提交时刻替代。
- [官方索引](https://github.com/deepseek-ai/open-infra-index#day-6---one-more-thing-deepseek-v3r1-inference-system-overview)及 Telegram #51 所在页只核相邻 Day 4 #49（`02-27T03:51:37Z`）、Day 5 #50（`02-28T01:43:15Z`）、Day 6 #51 与下一条 #52 V3-0324（`03-25T16:26:45Z`）；上下边界已越出窗口，不翻频道续页。索引 README 的同样日期查询第 1 页有 6 条且无续页；#51、同名正文与中文译文链接是一个发布事件，不拆家族。官方链接的[知乎中文原件](https://zhuanlan.zhihu.com/p/27181462601)直开 403，英文固定稿与两条作者公开记录已满足本命题。未以此旁路作全站零命中证据，也未扩扫按需 DeepEP / DeepGEMM 版本。
- **拟入选 1/1：** [DeepSeek-V3/R1 Inference System Overview，精确正文](https://github.com/deepseek-ai/open-infra-index/blob/3122a25220273cb0806f591e52c4171bd869d8ad/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md)。当请求侧均衡不能表征稀疏路由后的专家端负载时，原文给出跨 P/D、DP Attention 与发送、EP 最热接收的不同目标，因此不能只凭发端指标决定请求重分配或专家副本调整。评分 `2+3+2=7`：具体的负载拆分；贯穿 P/D 服务阶段、DP 工作与 EP 通信/执行边界；可复用的诊断约束。仅凭 EP32/EP144 或厂商数据本身不值该分。不是新模型、引擎开源或第二次 Day 4 发布。

## 分层代表排除

| 层 | 样本与判断 |
| --- | --- |
| arXiv，已有家族修订日期 | [s1 v3](https://arxiv.org/abs/2501.19393v3) 的版本史为 `Sat, 1 Mar 2025 06:07:39 UTC`，是修订提交；按当时周五 14:00 ET 后的批次，最早计划为 03-03 20:00 ET（BJT 03-04 09:00），不是公开实绩。只作日期排除，不进一步审 v3 贡献，也不外推作者渠道。 |
| arXiv，近截止 v1 对照 | [2502.21321](https://arxiv.org/abs/2502.21321) v1 为 `02-28 18:59:54Z`；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2502.21321) 的 `arxiv.content`、`findable`、`registered=03-03T03:15:39.000Z` 与最早计划 `03-03 01:00Z` 组合均落 BJT 03-03。即使 ID 前缀为 2502，也不落本窗。只校验日期口径。 |
| DeepSeek，旧 artifact / 相邻发布 | [Day 4 profile 固定初版](https://github.com/deepseek-ai/profile-data/blob/de0b460f9d5abee8ea5c88666e4b0a4f72ce0201/README.md)已由 #49 引出，仅作佐证；[decode.json 路径查询](https://api.github.com/repos/deepseek-ai/profile-data/commits?path=decode.json&since=2025-02-27T00:00:00Z&until=2025-03-04T00:00:00Z&per_page=100) 第 1 页为空且无续页，不能把现行存在的 trace 回填。Day 5 的 3FS/Smallpond 由 #50 明确在窗前，只核发布边界，没有读其性能证据。 |

本轮覆盖一个拟入家族；抽查 arXiv 日期样本 2 项、DeepSeek 窗外单项 artifact 及相邻发布 2 组。没有遍历窗外论文或机构目录，不代表 A/B 或全日已完成抽检。

## Day 6：证据边界与 Ch56 PRE

- **历史差额：** [V3 技术报告 v1 §3.4](https://arxiv.org/html/2412.19437v1#S3.SS4) 已有 P/D、跨节点 EP、热专家冗余和 Prefill 双 microbatch 重叠，Decode 也已描述探索中的双 microbatch。旧配置为 P attention TP4/SP+DP8、EP32；D attention TP4/SP+DP80、EP320。Day 6 原件第 18～54 行的 P EP32/MLA+shared DP32 与 D EP144/MLA+shared DP144、阶段发端及收端目标、生产统计是后续披露。两份配置不是只变一个参数的对照，旧方案与基础机制不重算增量。
- **可采用的最窄命题：** P 分列 core Attention 计算负担和输入 token 数（发端代理）；D 分列 KV 使用（Attention 负担代理）和每卡请求数（发端代理）；EP 另看最重 receive rank。固定版 §Load Balancing 支持的是目标，不披露调度公式、调参阈值、观测 epoch 或上线重配协议。已缓存前缀与新算 query 对 P Attention 负载的影响、实际字节/完成时间和一致口径是本章的工程解释，不归因 DeepSeek。Day 4 trace 假设均衡路由、D 示例 EP128 且初版未发布原始 JSON，不验证热点对照、生产 EP144 或效果。
- **原文统计不作因果证据：** 固定版第 60～88 行限 BJT 02-27 12:00 至 02-28 12:00 的 V3/R1 混合 Web/App/API 流量，8×H800/节点，MatMul/dispatch FP8、core MLA/combine BF16。输入速率含缓存命中，与 D 输出速率分属不同阶段；56.3% 是输入 token 的命中占比。全长度分布、并发、SLO/尾部和 matched baseline 未披露。545% 是按 R1 标价与假定 GPU 租费的推算，不是实际利润或总 TCO。无独立复现、策略消融或生产 SLO 保证。
- **PRE 条件通过：** [Ch56 稀疏模型开头](../../../../../books/part-05-inference-system/56-inference-scheduling.md#稀疏模型请求队列背后的-expert-working-set)（`INFER-SCHEDULING`）已分请求去向、物理副本、权重驻留，强调保持模型 top-k；后续已有副本选择、distinct-expert working set 与 KV/通信分账。本稿补的是三个职责之后的反例与可比观测，不再解释一次副本机制，不转写 Ch55 的 P/D 拓扑或交接机制。
- **拟稿不可省的界限：** `8/8 → 16/0` 是同一 MoE 层的合成派发条目矩阵（每个条目为 token→逻辑 expert，包含同卡交付），不是发出相同网卡字节或 DeepSeek 实测。DP 可改变分配或成批组成；固定 token 集合和映射时仅搬发送者不改变收端合计。EP 需有可用物理副本并实际给它分流才可能降低热点，也可能改变链路负载；保逻辑 top-k，不声称两侧效果互不影响。保留驻留、通信/重放置与观测成本及静态退路。
- **拟稿两处必改：** 源文口径写清 P 的输入 token 数是发送代理、D 的 KV 使用量与当轮活跃请求数分别近似 Attention 与发送，不把它们等同于实际字节或算时。诊断要对齐同一模型、阶段、MoE 层、迭代和路由/放置版本；TTFT、TPOT、goodput 则在可比服务窗口检验，不从一次迭代推出服务收益。原文只作受限历史案例，不能把上述诊断条件写成已披露的公式或协议。

## Ch56 写后复核

**POST 通过，仅限 Day 6。** 读了实际工作树 [Ch56 稀疏模型开头](../../../../../books/part-05-inference-system/56-inference-scheduling.md#稀疏模型请求队列背后的-expert-working-set) 中的两段新增（当前约 1065 行）、前面的三层职责、后面的过渡及既有副本选择段。实际 diff 在此仅新增两段与空行，不改相邻既有论点；约 752 行的独立 Dynasor hunk 不属于本次，未纳入验收。

实际段落保留 8/8 对 16/0 为含同卡交付的合成派发条目；区分固定集合下换发端与重新分批，也限定只有可用副本和实际派发才能分摊，不改 top-k。P/D 代理未当成实测；阶段、层、迭代与路由和放置版本对齐后诊断，再在可比服务窗口验证 TTFT、TPOT 和 goodput。权重/通信/重放置成本、静态退路以及无隔离因果实验均在正文。已核 [日报 §3/4](../../02/README.md#3-候选与判断) 与该 owner、具体写入和证据范围一致；此通过不代替来源覆盖或整日验收。

## 整日验收：Coverage

- 对照 [正式报告 §2](../../02/README.md#2-来源覆盖)、[A 原件](./SOURCES_A.md)、[B 原件](./SOURCES_B.md)与[作者 arXiv/DeepSeek 原件](./ARXIV_DEEPSEEK.md)：14 个每日来源均有行，OpenReview 只由 TC-MoE 触发，未扩到 ICLR 清单；没有其他有证据的按需触发。作者佐证宽列表未当成逐件筛选队列。arXiv 与 DeepSeek 的实际停止见上。
- **A 停止：** 重取 OpenAI Research Index `limit=9&skip=135`，见 03-10 与 02-27；重取 Anthropic Research 第 7 批与 News 第 9 批，分别见 03-13/02-25 和 03-03/02-28，Engineering/Alignment 批次及独立月档采用 A 记录的实际界限。DeepMind Publications 第 3 页看到 03-05/02-27；Meta 官方替代搜索第 9 页有 03-13/02-28，不用推荐区末项断日期；Qwen 第 3 页末 03-06/02-25。未将旧跳转、检索首页或空响应作负证。
- **Google Research 补页：** 独立复取 [language model 第 3 页](https://research.google/pubs/?category=2025&search=language+model&page=3)（31–38/38）、[agent 第 2 页](https://research.google/pubs/?category=2025&search=agent&page=2)（16–30/40）与[第 3 页](https://research.google/pubs/?category=2025&search=agent&page=3)（31–40/40），均为 200；自然停止点是各主题末页，不是日级边界。抽开 11 个具名题名的 Google Research 原条目，`citation_publication_date` 一律只给 2025；追原稿如 PlanGEN 的精确 DOI 最晚界已在窗前，未新得具名潜在当窗候选。Blog 已定界；论文目录仍单列受限，不扩大到 699 条逐篇恢复队列。
- **B 停止：** Moonshot 单页 03-03/02-19，模型仓 12 条，最近 02-26/03-03；Seed 论文 API `x-tt-locale: US` 的偏移 60/80 分别 15/13 可见条，后者 `has_more=false`，目录窗口内 TC-MoE 并未归零。B 的双语博客末页、相关仓库记录保留具体范围。智谱 Research 第 2 页尾 12-07 且 `hasMore=false`，未及窗；百度当前最旧可见 06-30，复查 Releases API 遇限流，发布本身由[官方公告](https://ernie.baidu.com/zh/research/posts/ernie4.5/)及[具名 GitHub release](https://github.com/PaddlePaddle/ERNIE/releases/tag/ernie-4.5)确认，不能补齐旧博客；MiniMax 02-28 与 03-03 的两篇官方点查不代替缺失的旧 News。小米 MiMo 据[季度披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)与作者模型历史，首次开放研究线在 4 月，目标日不适用。混元按用户停查，未访问也未找旁路。
- **Coverage 边界：** 通过的是实际查询、停止、受限项的分类和重开规则；Google Research Publications、智谱、百度、MiniMax 的旧日档仍未恢复。它们不是确认零命中；只在可复取的官方日档或同期官方具名原件出现时重开。混元要先由用户解停。采样入口不可替代未见档案。

## 整日验收：分层抽样

| 来源与理由 | 独立核过的代表 |
| --- | --- |
| A / 模型发布、目录时间、已公开研究 | OpenAI GPT-4.5 原公告 02-27；DeepMind KiVA 03-05、HCI for AGI 02-27；Google [PlanGEN](https://arxiv.org/abs/2502.16111) 的 [DOI 最晚界](https://api.datacite.org/dois/10.48550/arXiv.2502.16111) 为 02-25，且 Inference-Aware Fine-Tuning 已有 [2024 arXiv 稿](https://arxiv.org/abs/2412.15287)；Meta Reliability 的 [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2410.21680)最晚界在 2024-10，2025 机构目录非首次公开；QwQ-32B 与 QwQ-Max-Preview 为 03-06/02-25。共 8 个日期或重复事件样本。 |
| A / 安全与评估线索 | Anthropic Research 03-13 审计、02-25 行为评估边界，以及独立月档的两篇作者原发布（02-27、02-12）均窗外；后者仅核安全的日期、证据种类与非操作性结论，不把 anecdote 当机制或模型意图证据。共 4 项。 |
| B / 窗内有事件但无机制变化 | CogVideo 两条（[DDIM merge](https://github.com/zai-org/CogVideo/commit/887a4c736525516ed29dde85f98aae416b6bd0f5)、[RIFLEx link](https://github.com/zai-org/CogVideo/commit/6454293a1dba898506109c6ada855eab65e2421f.patch)）只改三个 README；DDIM 在[第一父提交的原脚本](https://raw.githubusercontent.com/zai-org/CogVideo/eb66c9c/inference/ddim_inversion.py)已存在，后者仅外链，不是实现或重要修订。仅核可见 diff 与前态。 |
| B / 窗外划界、纠错或产品发布 | Moonlight/MoBA 两篇博客与 Moonlight 的 03-03 cache hotfix 分开；Seed 第 4 页 Babel Tower/TC-MoE/FlexPrefill 的日期层不混；MiniMax 两篇窗外产品公告不当技术贡献；百度 06-30 发布与历史博客缺口分开。共 8 个排除/边界事件，另核 MiMo 不适用与下节 TC-MoE。 |

合计：A 代表 12 项，B 代表 10 项（另核 TC-MoE 的日期、重要修订和代码纠错），arXiv/DeepSeek 首批抽样见前文。核到上述具名日期、版本和关键排除理由即止；未复扫全年历史或逐库逐论文。未发现需要扩查的共同筛选错误；保留报告 §5 中明确隔离的未知。

## 整日验收：Evidence 与 Books

- **唯一确认候选 1/1：** Day 6 `2+3+2=7`、深入完成、`INFER-SCHEDULING` 实际整合，限定证据及 POST 见前文。清稿 §§3/4 同样只采阶段/收发分账，没把旧 P/D、专家冗余与 overlap 作为新发明；未借旧 trace 或单窗作者统计宣称因果、SLO 或实际盈利。未复现实验，也未把无关的 Books hunk 纳入验收。
- **TC-MoE 不入当窗，不能判无贡献。** [Seed 原条目](https://seed.bytedance.com/en/public_papers/tc-moe-augmenting-mixture-of-experts-with-ternary-expert-choice)的 03-01 是目录日期；[正式稿](https://proceedings.iclr.cc/paper_files/paper/2025/file/bda8f7ac4c3ccc494b5206ee3fd92771-Paper-Conference.pdf)和[可读匿名附件](https://openreview.net/notes/edits/attachment?id=JbVfh12Z48&name=pdf)同题，独立重核 §3.2/Eq.4 与 Table 3 同核心机制和关键实验判断，未见足以单列的实质修订。两份 PDF 的生成元数据与 ICLR 公共讨论日程均不证明该篇的首公开日期或读者权限。OpenReview 403 challenge 按授权停止，不绕过；作者 [模型平台元数据](https://huggingface.co/api/models/stiger1000/TC-MoE)的 `createdAt=2025-03-13T09:05:11Z` 也只是后续 artifact 记录。只有能绑定同核心正文的带公开读者权限履历、官方快照或作者发布才重开，不将该项计入正面证据、评分或 Books。
- **实现纠错边界：** 独立读 [07-25 patch](https://github.com/stiger1000/TC-MoE/commit/479861e6fe3a55091359960b4723c93d6efc8878.patch) 原 diff：`2025-07-25 10:49:17 +0800`，删除分支后的无条件赋值，后者原会覆盖负 expert 的有符号结果。它只约束公开推理 artifact 的采用，不能倒推训练实验或证明修补后已复现；不回填 03-01。当前报告没有用该 artifact 背书。

## 签收范围

已核正式清稿，无剩余可执行研究缺项。按合同允许将上述外部缺口隔离到本窗安全终态；不等于所有来源都可访问，也不宣称无遗漏。单日日报验证器 `python3 scripts/validate_research.py --report papers/2025/03/02/README.md` 通过（1 份 V3），本地 Markdown 链接/锚点与限定 diff 的空白检查无问题。日报目前的“进行中”、§5 独立复核占位及 §6 未签收由主作者在引用本签收时同步。本轮只写此文件，不改 Books、State、日报或作者材料，不 stage / commit / push。
