# W09 Daily 复用与归属

目标：2025-03-02（周日）汇编，七个完整北京时间自然日 `2025-02-23 ～ 2025-03-01`，等价于 `[2025-02-22T16:00:00Z, 2025-03-01T16:00:00Z)`。下表已实读标题、窗口、状态、§2、具名 §3–5 和 §6；七份均在 §6 有独立通过记录。复用各自原候选、证据及 Books 决定，不重新扫描日源，未改任一日报。

| 北京来源日 | 已验收 Daily | 可复查来源记录 | 本周复用或补查边界 |
| --- | --- | --- | --- |
| 02-23 | [02-24 §6](../../../02/24/README.md#6-复核) | [DISCOVERY](../../../02/_sources/daily-20250224/DISCOVERY.md) | 无常规周日榜单；Moonlight 已在该日确认；Ch28 实写和独立读回照原记录。 |
| 02-24 | [02-25 §6](../../../02/25/README.md#6-复核) | [DISCOVERY](../../../02/_sources/daily-20250225/DISCOVERY.md) | DeepSeek FlashMLA Day 1；Probe Pruning 早稿入口受阻不补造归属；保留日报实写。 |
| 02-25 | [02-26 §6](../../../02/26/README.md#6-复核) | [DISCOVERY](../../../02/_sources/daily-20250226/DISCOVERY.md) | DeepEP Day 2、olmOCR 作者发布、Gemma 具名材料；只复用 Ch45 实写及已有覆盖，不重列。 |
| 02-26 | [02-27 §6](../../../02/27/README.md#6-复核) | [DISCOVERY](../../../02/_sources/daily-20250227/DISCOVERY.md) | DeepGEMM Day 3、olmOCR v1 的扩展证据、CLIP 频率和 SeTok 具名限制；复用 Ch31 实写。 |
| 02-27 | [02-28 §6](../../../02/28/README.md#6-复核) | [DISCOVERY](../../../02/_sources/daily-20250228/DISCOVERY.md) | DualPipe/EPLB/profile Day 4，Hi Robot；COMET 的 Seed 著录不能代替可读正文；复用 Ch21/33/48 的写后记录。 |
| 02-28 | [03-01 §6](../../../03/01/README.md#6-复核) | [A](../../../03/_sources/daily-20250301/SOURCES_A.md)、[B](../../../03/_sources/daily-20250301/SOURCES_B.md)、[复核](../../../03/_sources/daily-20250301/INDEPENDENT_DAY.md) | 3FS/smallpond Day 5、GPT-4.5、COMET v1 已审；Ch57 与 COMET Ch36 已写，不重新处理；Anthropic 具名月档补查见下。 |
| 03-01 | [03-02 §6](../../../03/02/README.md#6-复核) | [A](../../../03/_sources/daily-20250302/SOURCES_A.md)、[B](../../../03/_sources/daily-20250302/SOURCES_B.md)、[arXiv/DeepSeek](../../../03/_sources/daily-20250302/ARXIV_DEEPSEEK.md)、[复核](../../../03/_sources/daily-20250302/INDEPENDENT.md) | DeepSeek Day 6 和 Ch56 写后读回、无常规周六榜单；Anthropic 作者日戳在该日报作窗前排除，不代表整周已审。 |

## 旧稿隔离与逐日 DeepSeek

`2040758:papers/2025/weekly/2025-W09/README.md`（blob `4d24554b86dd4cf70b4e98123b8fd39119947e25`）写 02-24～03-02 的旧窗口。它只提供 Day 1–6、Ray/JAX 等查漏线索：日期、审阅状态和 Books 处置不继承。补入 02-23 的已验收 Daily，屏蔽 03-02 来源日；03-02 报告日对应 03-01 来源日，并不排除该份日报。

| 当窗事件 | 可见日期与固定材料 | 已审 Daily 和边界 |
| --- | --- | --- |
| Day 0 预告 | [官方预告](https://www.linkedin.com/posts/deepseek-ai_opensourceweek-activity-7298555208266043393-bYNT) 只说下周逐日公布；非工件或机制披露。 | 不用预告为任一天的具体制品提前发证，不作候选。 |
| Day 1 FlashMLA | 02-24；[首公开证据](https://github.com/deepseek-ai/FlashMLA/issues/1) `02-24T01:36:14Z`、[固定实现](https://github.com/deepseek-ai/FlashMLA/tree/414a2f3eedeb5ad3c4a6e89d8641e059519cacc9)。 | [02-25 §4](../../../02/25/README.md#4-证据与知识整合)，不是 FlashInfer 同一工件；作者提交日早于公开 issue，不能互换。 |
| Day 2 DeepEP | 02-25；[固定实现](https://github.com/deepseek-ai/DeepEP/tree/ebfe47e46fa86a5b41be96c326a92f62ed6721da)。 | [02-26 §4](../../../02/26/README.md#4-证据与知识整合)；常规 NVLink/RDMA 与低时延 decode 路径不能互换读数，Ch55 已覆盖。 |
| Day 3 DeepGEMM | 02-26；[固定实现](https://github.com/deepseek-ai/DeepGEMM/tree/a6d97a1c1b48a7a9d7994d0e155ee6f11d0a3f07)。 | [02-27 §4](../../../02/27/README.md#4-证据与知识整合)；固定形状、精度及 kernel 测量不是服务 SLO，Ch49 已覆盖。 |
| Day 4 DualPipe、EPLB、profile | 02-27；[官方发布索引](https://github.com/deepseek-ai/open-infra-index#202502-open-source-week)、[DualPipe 固定提交](https://github.com/deepseek-ai/DualPipe/tree/ebe10fcefea58f8ca3efd0e549a6c1524ed8063c)。 | [02-28 §4](../../../02/28/README.md#4-证据与知识整合)；已公开的 V3 机制不重复算首次，新实现、平衡脚本和 trace 是当窗工件。 |
| Day 5 3FS、smallpond | 02-28；[公开 issue](https://github.com/deepseek-ai/3FS/issues/1)、[固定设计](https://github.com/deepseek-ai/3FS/blob/c450ee0cf7b422c53337d585a314c7a6b66405ff/docs/design_notes.md)。 | [03-01 §4](../../../03/01/README.md#4-证据与知识整合)；smallpond 的 GraySort 为同组证据，不另立事件；Ch57 已写，聚合读、排序、单客户端指标不相互授权。 |
| Day 6 推理系统披露 | 03-01；[固定报告](https://github.com/deepseek-ai/open-infra-index/blob/3122a25220273cb0806f591e52c4171bd869d8ad/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md)。 | [03-02 §4](../../../03/02/README.md#4-证据与知识整合)；收发侧负载与生产保障有不同证据，Ch56 已写；链接日报的分母和适用条件。 |

## 具名缺口的周级定点对读

- **COMET。** [Seed 著录](https://seed.bytedance.com/en/public_papers/comet-fine-grained-computation-communication-overlapping-for-mixture-of-experts)标 02-27，但入口是摘要加 arXiv 链接；[02-28 Daily 保留项](../../../02/28/README.md#5-缺口与下一步)与[03-01 Daily 已审正文](../../../03/01/README.md#4-证据与知识整合)不矛盾。后者 v1 自 `02-28T01:00Z` 到 [DataCite `registered`](https://api.datacite.org/dois/10.48550/arXiv.2502.19811) `02-28T03:01:28Z` 的公告区间都在 BJT 02-28，已完成 Ch36 整合。当前 JSON 的登记方简标 `mds`、`findable`，亦见 v2 `Submitted 03-01T14:21:52Z` 及 `Updated 03-04T01:43:46Z`，不能以 v2 提交日改归属；准备正式稿的公开不证明 02-27 已有可读同核心原件。周内原首发归属保留，v1 不列候选。
- **Anthropic 两个具名条目。** [03-02 A 的作者字段](../../../03/_sources/daily-20250302/SOURCES_A.md#补查anthropic-alignment-science-blog)解决了 [03-01 的月档日戳缺口](../../../03/01/README.md#5-缺口与下一步)所涉及的同一原件，但不能直接改写 Daily 的日级判定。`Won't vs. Can't` 是 02-12，窗外且现有非操作性证据不足；[层次摘要监控](https://alignment.anthropic.com/2025/summarization-for-monitoring/)标 02-27（作者日期，无时区，不补造时刻），可能映射的北京时间日均在周窗，故周级可单独初筛，只研究摘要压缩与防御监控读数，不采用操作、对抗或规避内容。
- **日级未恢复目录。** Google Research 年/主题切片、Meta/FAIR、Kimi、Z.ai、ERNIE、MiniMax 的确切停止点以各 Daily §2/5 和独立记录为准；同一目录只保留一个恢复条件：有日期范围、标题、分页终点和可访问正文的同期官方目录/等价发布档，或同一具名的绑定原件。继承权限隔离，不把访问失败计成无结果。
- **日级具名早稿或重要修订。** 复用 [02-25 §5](../../../02/25/README.md#5-缺口与下一步) Probe Pruning 早期可读根稿、[02-26 §5](../../../02/26/README.md#5-缺口与下一步) X-NeMo 公开原件与时间、[02-27 §5](../../../02/27/README.md#5-缺口与下一步) CLIP 频率 workshop 的完整方法/附录和对照、SeTok 的可读正文及版本日期；[03-01 §5](../../../03/01/README.md#5-缺口与下一步) Moonlight 需同 SHA/PDF 的公开事件（不重开 02-23 已审首发）、DiffuSearch #185 需公开的早期会议同核稿、FlexPrefill 需同修订正文及明确新增；[03-02 §5](../../../03/02/README.md#5-缺口与下一步) TC-MoE 需有公开可见日期的根稿及能与早稿区分的实质变化。均不得用提交日、同名后稿、无内容目录代替。OpenAI RSS 卡片仅同期 RSS 原始 XML 或独立带时发布可恢复，不重开已确认直播；不要求重扫全学科/全站。
- **暂停与安全。** 继承 [02-28 §5](../../../02/28/README.md#5-缺口与下一步) 的混元全源、不可隔离相关材料及已指定的 Google/OpenReview 具名家族暂停。未访问、未绕行。不用 arXiv Catchup。其他安全材料只允许可隔离的防御性评价判断；不采用不能隔开的高风险内容。
