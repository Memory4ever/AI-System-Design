# W07 周频来源与定点恢复证据

执行日期 2026-11-22（北京时间）；判定窗口 2026-02-08～14。只检查与模型、训练、推理、平台和 Agent 有关的日期切片；机构索引中的其他学科论文不变成筛选队列。Release 页只取项目实际发行的 `relative-time` 原 `YYYY-MM-DDTHH:MM:SSZ`，不把 tag commit time、构建日志或普通 PR 更新作为发布，跨 UTC 日单独算北京日。部分页面复用同次任务共享的原始 HTML（`/tmp/w02-research.V2qqht` 下 `.body`；下表同时保留可重开官方入口与实际停止点），未复用其他周的候选或结论。

## 机构切片

| 入口 | 原始定位、停止与处置 |
| --- | --- |
| [Mistral News](https://mistral.ai/news/) | 研究日期切片 03-23 Voxtral TTS、03-16 Small 4→02-04 Voxtral→01-27 Vibe。原 [Voxtral 发布](https://mistral.ai/news/voxtral-transcribe-2/)为 02-04；W07 旧档的 Voxtral Realtime 论文记录与该次产品首发同家族不同事件。没有用旧时点或 03-23 TTS 倒灌本窗。 |
| [Ai2 Latest](https://allenai.org/research?o=36) / [Papers](https://allenai.org/papers?o=10) | `o=36` 直接 HTTP 200，显示九项 02-25、02-13 Olmix、02-12 AutoDiscovery、02-12 impact、02-11 MolmoSpaces、02-10 How2Everything、02-04、01-28、01-27；`Previous o=27 / Next o=45`，已越界不再翻。Papers 已有 `o=10` 精选片段；后段未取得。Latest 的日期可确认这些事件，但不是完整 Papers 历史目录。 |
| [Black Forest Labs Research](https://bfl.ai/research) / [Blog](https://bfl.ai/blog) | `BFLR`：03-03 flow→2025-11-25 latent comparison；`BFLB`：02-24T20:30Z→01-15T15:00Z。停相邻项；后期内容不算本窗。 |
| Physical Intelligence | 按本轮访问停止指令不发请求，不用缓存、替代路径或委派查该源；覆盖保留。 |
| [World Labs Research & Insights](https://www.worldlabs.ai/blog) | `WORLD` 研究 03-03 3D as code→01-21 World API；News 02-18 资金→2025-10-28。分栏越界停止。 |
| [SSI Updates](https://ssi.inc/updates) | `SSI` 三项公开更新（2026-07、2025-07、2024-09），无目标段技术条目；不推未披露机制。 |
| [Reflection Blog](https://reflection.ai/blog) | `REFLB` 注册 Blog 的官方相邻技术/新闻卡片 10-05→2025-08-09；仅这条独立入口。Newsroom 已停止，不访问、不借 Blog 代宗。 |
| [AMI Labs Updates](https://amilabs.xyz/updates) | `AMI` 03-10 官方 launch 晚于本窗，机构研究源不适用；不把创始人个人历史稿算入。 |
| [Thinking Machines Connectionism](https://thinkingmachines.ai/blog/) | `TMLB` 八项，05-11 Interaction Models 与 2025-10-27 On-Policy Distillation 相邻；不含产品全史。 |
| [Prime Intellect Blog](https://www.primeintellect.ai/blog) | `PRIME` 历史切片 02-10 Lab→01-01 RLM→2025-11-26，定点读取 [Lab](https://www.primeintellect.ai/blog/lab) Product、Configuring a Run、Infrastructure/Hosted Training；05-07 GA 不倒灌。 |
| [Sakana AI Blog](https://sakana.ai/blog/) | `SAK` 02-16→01-23、01-20、01-19；在目标相邻处停止，不遍历仓库活动。 |
| [Recursive Updates](https://recursive.com/updates) | 注册站 Latest updates 中机构技术发布 06-11，05-13/14 为第三方出潜报道；不将空缺写成对幕后工作的否定。 |
| [Mind Lab Updates](https://www.mindlab.im/updates) | `MIND` 02-28 Context Learning→01-28 Router Replay→01-24 Memory；[Publications](https://www.mindlab.im/publications)精选，非全部作者作品。 |
| [Sand.ai / MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases) | `MAGI` release 1 页十项，02-28T06:55:52Z v1.1.0→2025-11-19T09:17:39Z v1.0.5；[MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 只保留原始有限空 release 页记录，不宣称完整历史修订已恢复。 |
| [EverMind Research](https://evermind.ai/) | `EVER` 与作者 [Blog](https://evermind.ai/blogs)日期段 03-18→01-05；[EverOS release 第3页](https://github.com/EverMind-AI/EverOS/releases?page=3) 六项，末项 06-06 v1.0.0。研究公开与软件发布分别限定。 |
| [METR Research](https://metr.org/research/) / [Notes 第3页](https://metr.org/notes/?page=3) / [Updates](https://metr.org/blog/) | `METRR` 02-24→01-29 Time Horizon 1.1；`METRN` 第3页明确 `02-17`→`02-13` scaffold 对照→`02-10` timeline 模型→`01-29`，日期越界停；`METRB` 02-17→01-29。定点读取两项 Notes 的正文，02-10 预测非受控实测。 |

## 软件发行切片

| 入口 | 相邻原发布时间、停止与处置 |
| --- | --- |
| [PyTorch 第1页](https://github.com/pytorch/pytorch/releases) `PT1` | 10 项，v2.11.0 `03-23T18:38:28Z`→v2.10.0 `01-21T17:05:16Z`。 |
| [Megatron-LM 第2页](https://github.com/NVIDIA/Megatron-LM/releases?page=2) `MG2` | 10 项，core_v0.16.0 `02-26T04:17:50Z`→core_v0.15.3 `02-06T16:30:51Z`（02-07 北京日）。 |
| [DeepSpeed 第2页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) `DS2` | 10 项，v0.18.7 `03-05T20:43:52Z`→v0.18.6 `02-12T23:21:28Z`（02-13 北京日）→v0.18.5 `01-30T18:21:49Z`；查 exact release 关联正确性变更及语义，不把合并日期等同 release。 |
| [verl 第1页](https://github.com/verl-project/verl/releases) `VR1` | 10 项，v0.7.1 `03-16T03:18:38Z`→v0.7.0 `01-05T10:17:48Z`。 |
| [vLLM 第3页](https://github.com/vllm-project/vllm/releases?page=3) `VL3` | 10 项，v0.16.0 `02-25T19:58:49Z`→v0.15.1 `02-04T20:48:08Z`（02-05 北京日）。 |
| [SGLang 第2页](https://github.com/sgl-project/sglang/releases?page=2) `SG2` | 10 项，v0.5.9 `02-24T01:14:21Z`→v0.5.8 `01-23T22:09:28Z`；server 和 gateway 在同目录自然交错，没把仓库日常活动算新版本。 |
| [Triton 第1页](https://github.com/triton-lang/triton/releases) `TR1` | 8 项，v3.7.0 `05-07T22:19:06Z`→v3.6.0 `01-21T23:27:22Z`；是 kernel language 而非推理服务同名产品。 |
| [FlashInfer 包历史](https://pypi.org/project/flashinfer-python/#history) `FIPY` | 发布包 02-19 v0.6.4→02-06 v0.6.3；GitHub 第4页当前仍在 08-07/11 nightly 一带，不拿它证明二月全部 tag/RFC。 |
| [NCCL 第2页](https://github.com/NVIDIA/nccl/releases?page=2) `NC2` | 8 项，v2.29.7-1 `02-27T20:38:14Z`→v2.29.3-1 `02-03T02:19:27Z`。 |
| [Transformers 第5页](https://github.com/huggingface/transformers/releases?page=5) `TF5` | 10 项，v5.2.0 `02-16T18:55:53Z`→v5.1.0 `02-05T15:44:54Z`。 |
| [KServe 第2页](https://github.com/kserve/kserve/releases?page=2) `KS2` | 10 项，v0.17.0-rc0 `03-06T18:55:36Z`→v0.16.0 `2025-11-03T02:40:28Z`。 |
| [Ray 第2页](https://github.com/ray-project/ray/releases?page=2) `RY2` | 10 项，v2.54.0 `02-18T23:44:44Z`→v2.53.0 `2025-12-20T15:16:24Z`；2.54.0 的 tag commit `02-14 09:23:58 UTC` 不等版本当窗公开。 |
| [MCP Specification 第1页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) `MCP1` | 9 项，2026-07-28-RC `05-29T12:51:22Z`→2025-11-25 tag `2025-11-25T21:17:42Z`。不是各语言 SDK 或任意草案时间。 |

## 首批排除、去重与版本界线

- Ai2 02-12 的 [AutoDiscovery 发布](https://allenai.org/blog/autodiscovery)与[案例](https://allenai.org/blog/autodiscovery-impact)是面向数据集上的科研假设生成/验证和结果案例。只做范围判定，当前主线暂缓领域 AI for Science；不把科学产出或应用贴成通用 Agent 系统机制。主发布后添的 09-15 更新不属本窗。
- METR [简化 timeline 模型](https://metr.org/notes/2026-02-10-simpler-ai-timelines-model/)是外推，不是实际测得了 2032 自动化能力；模型参数选择和预测对象不足以改变本窗 harness 的可靠性判断，不候选、不外推。同期 [02-13 scaffold 对照](https://metr.org/notes/2026-02-13-measuring-time-horizon-using-claude-code-and-codex/)是另一正式可指认的作者 Note，单列。
- Ray v2.54.0 与 Mistral 特别作日期负对照；前者 commit 进窗但 release 不进，后者早产品发布不改后续 paper 记录。未扩公网索引为候选池。

## 精确字段与局部日级缺口

下表从 [arXiv 公告规则](https://info.arxiv.org/help/availability.html)与 DataCite 原始 API 取交集；`attributes.state=findable`、`relationships.client.data.id=arxiv.content` 及精确 DOI 已核。公告下界用美国东部标准时；未改变原字段名称。内容日期或供应商日期标签是其他事件，不强行一致。

| 身份与 DataCite API | v1 Submitted UTC | 最早官方公告 UTC | DataCite registered UTC | 判断 |
| --- | --- | --- | --- | --- |
| [How2Everything 2602.08808](https://api.datacite.org/dois/10.48550/arxiv.2602.08808) | `02-09T15:47:14Z` | `02-10T01:00:00Z` | `02-10T05:00:19.000Z` | 北京 02-10；作者 Blog 亦标 02-10。 |
| [MolmoSpaces 2602.11337](https://api.datacite.org/dois/10.48550/arxiv.2602.11337) | `02-11T20:16:31Z` | `02-13T01:00:00Z` | `02-13T02:51:28.000Z` | 北京 02-13 为 arXiv 公告日；作者明确 02-11 先公开 ecosystem、code/data/benchmark。按 02-11 作者发布入表，同家族不重计。 |
| [Olmix 2602.12237](https://api.datacite.org/dois/10.48550/arxiv.2602.12237) | `02-12T18:16:05Z` | `02-13T01:00:00Z` | `02-13T03:13:08.000Z` | 北京 02-13，作者 Blog 同日。 |
| [TSR-Adam 2602.08007](https://api.datacite.org/dois/10.48550/arxiv.2602.08007) | `02-08T15:23:09Z` | `02-09T01:00:00Z` | `02-10T04:41:03.000Z` | 北京 02-09～10，不猜具体日；02-08 Submitted 并非公开。保留日期缺口。 |
| [SAGE 2602.08354](https://api.datacite.org/dois/10.48550/arxiv.2602.08354) | `02-09T07:38:22Z` | `02-10T01:00:00Z` | `02-10T04:49:37.000Z` | 北京 02-10 arXiv v1；官方 Seed 目录的 02-09 显示不单独证明当时同核心正文。 |
| [paired McNemar 2602.10144](https://api.datacite.org/dois/10.48550/arxiv.2602.10144) | `02-09T10:45:13Z` | `02-10T01:00:00Z` | `02-12T02:47:34.000Z` | 跨北京 02-10～12，不填具体日；既有 OpenReview 身份与早稿信号保留，停止指令有效。 |
| [BagelVLA 2602.09849](https://api.datacite.org/dois/10.48550/arxiv.2602.09849) | `02-10T14:54:01Z` | `02-11T01:00:00Z` | `02-11T03:14:13.000Z` | 北京 02-11，已有 [Daily 02-12 同稿标准审阅](../../../02/12/README.md#4-证据与知识整合)与 Ch26 覆盖，不重复评分。 |
| [Hydra-Nav 2602.09972](https://api.datacite.org/dois/10.48550/arxiv.2602.09972) | `02-10T17:00:16Z` | `02-11T01:00:00Z` | `02-11T03:17:09.000Z` | 北京 02-11 arXiv v1。Seed 02-10 显示未恢复当时正文；不把这个日期矛盾扩成目录全表。 |
| [FLAC 2602.12829](https://api.datacite.org/dois/10.48550/arxiv.2602.12829) | `02-13T11:32:10Z` | `02-16T01:00:00Z` | `02-16T02:44:50.000Z` | 北京 02-16 arXiv v1，窗外。与 Seed 出现的 02-13 日期显示不是一个已证事件；仍需要当时正文/公开记录。 |

声明：这里的下界/上界是公告可行区间，并非实际公告秒；原有日级归档与原候选一律不搬动。科研范围内的词项都只讨论安全和基础研究，不采用攻击、规避或危险业务流程。

Hydra-Nav 的[官方 PDF v1](https://arxiv.org/pdf/2602.09972v1)于 2026-11-22 16:37:30 BJT 取得 HTTP 200，40019263 字节，`Last-Modified: Wed, 11 Feb 2026 02:27:55 GMT`，本机 SHA-256 `0a270192ae4b3ad8fc8893aac7bf2661bd090c0dfadf83cc7a5d72ca94bdddca`。PDF 元数据 DOI 与 `arXivID` 均为该版本，p1 视觉与文本都显示作者 `Date: February 11, 2026`，边栏 `10 Feb 2026` 是 arXiv 提交日期戳。HTML 内页 `July 28, 2026` 原样保留为表示差异、来源未解；本次读与采用的当时版本是 PDF，正文 pp. 6、8–11（门控修复、评价和示例）及 p.17（SOT 估计）。没有据此授早于该 PDF 的同稿公开。
