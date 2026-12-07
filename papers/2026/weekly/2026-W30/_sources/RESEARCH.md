# W30 可复查记录

## 冻结旧档

旧全文 `20407589620098ebaf209b5737a0510084907a63:papers/2026/weekly/2026-W30/README.md`，原声明窗口 `2026-07-20～2026-07-26`。Git blob `d983ac05d94fe198cd5b6f9d90445c2f8990aed9`；803 行、59,899 字节；`git cat-file -p` 的 SHA-256 `05ac17193ccf4bfc54027a903e2636f111900851d7e894b191915f83bb1e68d8`。对象可从本地 `main` 与 `origin/main` 回读，原样保留当时身份、两个日期口径、证据、排除与修订队列。以第九列 `/30` 核出实际 25 行，逐条不同家族；额外 `2608.20401` 是旧挂项不是第 26 条评分。旧评分与旧 Gate 只读，不换算成 V3，不删除原 Daily。

| 旧身份 | 当前对账，不改原日期或评分 |
| --- | --- |
| Gemini 3.5 Flash Cyber / SymptomAI | [07-22 日报](../../../07/22/README.md#3-候选与判断)已对 Gemini 同发布家族给接口变化 4 分关闭；本周不研究攻击能力或复现。[07-23 日报](../../../07/23/README.md#2-来源覆盖)已作 SymptomAI 临床场景范围排除。旧评分完整保留在 blob。 |
| HiKV `2607.22389` / Ground Truth First `2607.21962` / Native Multimodal `2607.22043` | 旧 07-24 列提交；[07-27 已验日报](../../../07/27/README.md#3-候选与判断)保 BJT 07-27 原记录和 Books，旧归周不倒填 V3。这一对账不重作证据或评分。 |
| Self-State `17986` / SWE-Pruner Pro `18213` / Stale but Stable `18722` / AgentDebugX `18754` / Tiered State `19058` | [07-22 已验日报](../../../07/22/README.md#3-候选与判断)原处置和 exact v1。Self-State 只复用保护、诊断及恢复边界；不抄攻击操作或旧 /30 的通用防护断言。Tiered State 的有效 owner 按日报识别，不沿用旧不存在的节点名。 |
| AutoIndex `18603` / SLAI T-Rex `20145` | [07-23 已验日报](../../../07/23/README.md#3-候选与判断)，相关性、Ascend/hardware 及作者配置边界，不把旧建议重充整合。 |
| Rubric-Oriented `19747` / DocOps `19865` / RECAP `20379` / Sample-Efficient `21051` | [07-24 已验日报](../../../07/24/README.md#3-候选与判断)：前 3 exact v1；后一项是 07-23 Seed 官稿已记录事件，后续 arXiv 最早公开资格隔离于 [07-25](../../../07/25/README.md#5-缺口与下一步)。多个正文/索引不叠成两个首次事件或移日。 |
| Evolving User Intent `20734` / ICAE-Bench `21217` / AREX `21461` / OpenForgeRL `21557` | [07-25 已验日报](../../../07/25/README.md#3-候选与判断)；OpenForgeRL 也有 [07-24 原行](../../../07/24/README.md#3-候选与判断)，两行同 v1、同北京时间公开日，本周只按一家族使用既有处理。 |
| LLM-as-a-Coach `18110` / FlashRT `18171` | 保留旧 `Full Source Review` 的精确 v1 与原分数；[18110 原件](../../../07/_sources/datacite-arxiv-recovery-20260701-26/arxiv-html/2607.18110v1.html)、[18171 原件](../../../07/_sources/datacite-arxiv-recovery-20260701-26/arxiv-html/2607.18171v1.html)未改。只核精确身份和公开日期组合，见下文；七日成稿候选里未定位，保旧报告已完成的方法和采用边界，不重打开原 Methods 或改写原决定。 |
| Dynamo v1.3.0 / SGLang v0.5.16 / Nunchaku Lite | 前两项按 V3 窗口补已具名证据，不重评分，见周报 §4；后者维持旧“仅版本/工程”处置，详见下方。旧符号名称、旧件日期完整保留 blob。 |
| `SF-2026-WORLD-MODEL-CHANNEL-IDENTITY` (`2608.20401`) | 旧挂 07-23，exact v1 由[07-25 独核](../../../07/_sources/daily-20260725/REVIEW_20261114.md)认定约束跨日、不能截日，[08-25 日报](../../../08/25/README.md#3-候选与判断)已处理可确定的 08-24 事件和 Ch25。只保更早公开日资格，不重复认领 Books。 |

旧件 `18110`／`18171` 的补核：各自[官方 v1](https://arxiv.org/abs/2607.18110v1)、[官方 v1](https://arxiv.org/abs/2607.18171v1) 的原始提交字段为 `2026-07-20T16:08:49Z`、`2026-07-20T17:12:28Z`，皆早于当日纽约夏令时 14:00 截止；[官方日程](https://info.arxiv.org/help/availability.html)给同一 `07-21T00:00:00Z` 最早界。[18110 精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2607.18110) 与 [18171 精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2607.18171)均是 `state=findable`、client `arxiv.content`，最晚界 `registered=2026-07-21T03:33:41.000Z`／`2026-07-21T03:35:01.000Z`。两段均完全落在 BJT 07-21，已核 arXiv 公告自然日；不冒称登记秒就是公开秒或全球首公开。保旧档的 07-20 提交、旧分数与证据；FlashRT 08-10 提交修订不倒填 W30。

## 七个日窗

七份 V3 日报均为完成、独立通过。下列左列是由各日补充窗口字段实读覆盖的北京时间自然日；原小时窗、原日期和旧证据原块不迁移。各份 §2 有真实入口、停止点和原始材料指针，§5 有具体旧限制，§6 记录非作者接受；不把周级复用扩大为重扫每日 14 源。

| 北京自然日 | 已验日报复用与实际限项 |
| --- | --- |
| 07-19 | [07-20 §2](../../../07/20/README.md#2-来源覆盖)、[§5](../../../07/20/README.md#5-缺口与下一步)、[§6](../../../07/20/README.md#6-复核)：Google Publications、Meta/FAIR、混元和 MiniMax Agent 历史日片重开条件原样保留。 |
| 07-20 | [07-21 §2](../../../07/21/README.md#2-来源覆盖)、[§5](../../../07/21/README.md#5-缺口与下一步)、[§6](../../../07/21/README.md#6-复核)：Google/Meta 旧目录、MiniMax Agent、混元停止及具名日期资格，保原有效官源与技术结果。 |
| 07-21 | [07-22 §2](../../../07/22/README.md#2-来源覆盖)、[§5](../../../07/22/README.md#5-缺口与下一步)、[§6](../../../07/22/README.md#6-复核)：OpenAI Research/News、Anthropic Research、Google/Meta 旧目录、MiniMax Agent、混元、精确 OpenReview 停止及 arXiv 首公开跨日。既有 SpecLA 实写不接管或重作。 |
| 07-22 | [07-23 §2](../../../07/23/README.md#2-来源覆盖)、[§5](../../../07/23/README.md#5-缺口与下一步)、[§6](../../../07/23/README.md#6-复核)：混元停止；19438/19449/19450/22711/22716/24826 具名跨日报，不拿最早可能日期当实发。18966 对 07-21 官方早正文的去重复用，不再作一家新事件。 |
| 07-23 | [07-24 §2](../../../07/24/README.md#2-来源覆盖)、[§5](../../../07/24/README.md#5-缺口与下一步)、[§6](../../../07/24/README.md#6-复核)：Google/Meta/旧 MiniMax 目录、混元停止及历史 arXiv/正文日期片；Seed 明确不同事件不迁日，日报候选与充分性限制不变。 |
| 07-24 | [07-25 §2](../../../07/25/README.md#2-来源覆盖)、[§5](../../../07/25/README.md#5-缺口与下一步)、[§6](../../../07/25/README.md#6-复核)：17 件精确日期联合界、Seed 早正文、已停 OpenReview／会议原件缺公开日、Google/MiniMax 日片、混元、arXiv 公告日片及 21427/21271 中心争议，全部按原件恢复条件隔离。 |
| 07-25 | [07-26 §2](../../../07/26/README.md#2-来源覆盖)、[§5](../../../07/26/README.md#5-缺口与下一步)、[§6](../../../07/26/README.md#6-复核)：Google 日级 Pubs、Anthropic 混合字段的历史局限、历史 arXiv 日期正控、混元停止；Qwen/Kimi 已有有效恢复不再保假缺口。 |

## 周频入口与精确事件

2026-11-22 北京执行。UTC 对比区间是 `07-18T16:00:00Z`（含）至 `07-25T16:00:00Z`（不含）。GitHub 读取每份发行标题下 `released this` → `relative-time datetime`，非 tag commit 或 wheel 上传；日期卡的明确自然日与可用服务器时间分开保留。

| 关键发行／原作者窗口切片 | 日期字段与停止点 |
| --- | --- |
| [Megatron Core p1/p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) | 0.18.2 `2026-07-21T10:57:10Z`；两界 0.19.0 `2026-08-19T19:02:15Z`，0.18.0 `2026-06-23T00:16:28Z`，p1 最末／p2 首跨窗。实际审阅 0.18.2 changelog 及 [#5185 两提交](https://github.com/NVIDIA/Megatron-LM/pull/5185.patch)，不按分支号开其它 PR。 |
| [DeepSpeed p1](https://github.com/deepspeedai/DeepSpeed/releases) | 0.19.3 `2026-07-23T01:08:19Z`，相邻 0.19.2 `2026-06-16T20:52:17Z`、0.19.4 `2026-08-06T02:10:42Z`；对照实现、测试及 #8035/#8154，独立于 wheel。 |
| [EverOS p2/p3](https://github.com/EverMind-AI/EverOS/releases?page=3) | v1.1.2 `2026-07-20T22:27:18Z`、v1.1.3 `2026-07-20T22:27:19Z` 均为 BJT 07-21，前 v1.1.1 `2026-07-07T10:33:58Z`。按发布说明和上下游职责，仅核该版查询语义及迁移条件，不以受限 tree API 授实现覆盖。 |
| [vLLM p1/p2](https://github.com/vllm-project/vllm/releases) · [Transformers p2](https://github.com/huggingface/transformers/releases?page=2) | vLLM p1 最后 0.26.0 `2026-07-27T01:06:58Z`、p2 首 0.25.1 `2026-07-14T08:51:20Z`；HF 5.15.0 `2026-08-10T10:28:13Z`、5.14.1 `2026-07-16T09:41:36Z`；两份目标片未出现其它中间发行卡。 |
| [SGLang p1](https://github.com/sgl-project/sglang/releases) · [FlashInfer 0.6.15.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.15.post1) | 0.5.16 `2026-07-25T00:13:18Z`，相邻 0.5.15.post1 `2026-07-14T08:43:33Z`、0.5.17 `2026-08-08T00:19:16Z`。FlashInfer post1 `2026-07-21T01:47:14Z`；前 [0.6.15](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.15) `2026-07-17T01:13:11Z`，后 [0.6.16](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.16) 07-31；[PyPI 总项目 JSON](https://pypi.org/pypi/flashinfer-python/json)的 post1 wheel 首上传为 `2026-07-21T02:04:35.380955Z`，不与 release 相混。 |
| [TensorRT-LLM p2](https://github.com/NVIDIA/TensorRT-LLM/releases?page=2) · [Edge-LLM p1](https://github.com/NVIDIA/TensorRT-Edge-LLM/releases) | rc21 `2026-07-15T22:46:20Z`、rc22 `2026-07-22T22:41:15Z`(BJT 07-23)、rc23 `2026-07-31T18:55:20Z`；Edge 0.9.0 `2026-07-03T07:28:06Z`、0.9.1 `2026-07-23T17:29:43Z`(BJT 07-24；页正文 07/23 是原名义口径)、0.10.0 `2026-08-12T18:46:06Z`。各是不同制品，跨日不混。 |
| [Dynamo 1.3.0](https://github.com/ai-dynamo/dynamo/releases/tag/v1.3.0) | `2026-07-22T08:46:26Z`。版本原件 [Selection L88–204/247–263](https://github.com/ai-dynamo/dynamo/blob/v1.3.0/docs/components/router/standalone-selection.md#L88-L263)、[Slot tracker L57–74](https://github.com/ai-dynamo/dynamo/blob/v1.3.0/docs/components/router/standalone-slot-tracker.md#L57-L74)、[Indexer L448–455](https://github.com/ai-dynamo/dynamo/blob/v1.3.0/docs/components/router/standalone-indexer.md#L448-L455) 支持职责与一致性边界；release 所说 future remote 不是同版已验部署。 |
| [Black Forest Labs Blog](https://bfl.ai/blog) | 两张日卡 [FLUX3](https://bfl.ai/blog/flux-3)、[FLUX-mimic](https://bfl.ai/blog/flux-3-mimic) 均 `2026-07-23T15:00:00.000Z`，北京仍 07-23。观察的反侧是动作引入后视频评分暂降，而不靠“此架构能生成视频”归因闭环控制。两稿互引，同一家族。 |
| [METR Research](https://metr.org/) / [Notes](https://metr.org/notes/) | 主文显示 07-21，札记分别 07-24/22；04-21/07-08 是 Notes 下界，07-28 Blog 为上界。日期级不补造时分；07-24 持续得分指标是 07-21 支出定义的佐证，不单列重复家族。 |
| [Prime Intellect Blog](https://www.primeintellect.ai/blog) | 07-22 正文头 `JUL 22ND, 2026`；当前 Blog 同卡 Jul 22、独立 Verifiers v1 卡 Jul 12。项目 preview/早先介绍与这一批任务接入不是一个首发事实。 |

其余周频各源的实际起止和源内子入口在[周报 §2](../README.md#2-来源覆盖)保留，非从无标题的 HTML、当前首页空搜索或 404 反推零结果。Roadmap 暂缓 AI for Science；题目虽是机构自研，只做本项目主线，未扩扫各机构无关论文或材料。已停用请求按根任务冻结范围保持闭合：腾讯混元全源、Physical Intelligence、Reflection Newsroom、此前已停精确 OpenReview/HF、MCP 精确 APIs、MLSys `/virtual/2026`、TensorRT #13815、Megatron #4556、EverOS/NCCL 递归树和 Recursive 精确 API；不重试、替代或交接。

## 代表性排除与按需分流

- [SceniX](https://worldlabs.ai/blog/scenix) 07-21 页的正文是并购、既往团队能力和未来方向，不是模拟学习成果／闭环技术稿发布。07-28 real-to-sim-to-real 属邻窗。[SSI Updates](https://ssi.inc/updates) 可见下一次是 07-26 合作，不能由资金／计算承诺推导架构。
- [Fugu v1.1 与 Claude Code 连接](https://sakana.ai/fugu-1-1-claude-code-interface/)的模型编排升级和多配置含不同前沿模型，只有绝对分数/入口，缺可归因调度变更；07-21 的 Fugu-Cyber 卡保身份，不采用能力宣传或扫描、攻击复现。Ai2 07-28 的地理基础设施与 07-13 agent 工程不属本窗；见 [offset 12](https://allenai.org/research?o=12)，没有据此关闭 Papers 历史片。
- [UnMaskFork](https://sakana.ai/umf/) 的作者日卡 07-23 链到同团队[技术稿](https://pub.sakana.ai/umf/)并公开 v2 特有第三模型臂。原 arXiv [v1](https://arxiv.org/abs/2602.04344v1)严格早于 W30；same [DOI](https://api.datacite.org/dois/10.48550/arXiv.2602.04344) `arxiv.content/findable` 的 `registered=2026-02-05T02:56:45.000Z` 只是首版上界。[修订记录](https://arxiv.org/abs/2602.04344v2)写的是 07-20 14:58:37 UTC 提交；不作为 v2 公开时刻。只用作者带日事件记录同一技术变化，保 [v1 Table 5](https://arxiv.org/html/2602.04344v1#S6.T5) 与 [v2 Table 5](https://arxiv.org/html/2602.04344v2#S6.T5) 的实际差额，正文不重复评分，也不抹除 HumanEval+ 反侧。
- [Macaron-V1](https://macaron.im/mindlab) 目录卡同时有 exact title、`dateTime=2026-07-21` 和 `/updates/introducing-macaron-v1`。正常文章链接与正常语言路由回相同 404 页面；不能读到必要的训练/消融，当前目录模型宣传与 08-10 serving 条款不足以立刷新的长期贡献。只保“网页目录存在”，不声称无核心技术。FlashInfer [post1 比较](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.15...v0.6.15.post1) 可见 [#4045](https://github.com/flashinfer-ai/flashinfer/pull/4045.patch)复用 host 侧 fused-MoE runner、避免重复构造；不把 host 局部路径成本包装成新的数值、内核执行资格或跨 workload 的可比系统前沿，不再为局部增量单立候选。
- [Nunchaku Lite](https://huggingface.co/blog/nunchaku-diffusers) 是旧档同件，不是 Transformers 或模型预训练；降低集成/构建门槛的本地 Diffusers 路径没有同模型量化质量、硬件、多个 batch/分辨率与完整流水线的可比合同，保为版本事实，不重评分。Gemini/SymptomAI 不取厂商的横评或医疗场景为平台通用机制。METR 07-22 [观点札记](https://metr.org/notes/2026-07-22-economics-of-recursive-self-improvement/)讨论 R&D 加速和瓶颈假设，未给可采的本周实测或新运行语义。
- TRT-LLM 由本窗 rc22 的已具名兼容／正确性变化触发；Edge-LLM 是旧 W27 后续独立项目发行，不是 core 代查。OpenReview 只复用已验日内具名停点，UMF 用作者公布且可读的同一原始资料；不全站找会议/评审，不触发其它无具名增量的按需入口。

## Books 写后读回

周报作者 `/root/w30_recover` 不是下列两处书稿的写入者（写入者 `/root`）。确认的是盘上的落点、精确证据和实际肩部衔接，不代签周报 §6。

- `SF-2026-DEEPSPEED-0-19-3-PP-GAS-SCALING` / `TRAIN-PIPELINE-PARALLEL`：[Ch38 L63–69](../../../../../books/part-04-training-system/38-pipeline-parallel.md#micro-batch-怎样填充-pipeline)在同一有效 loss 分母与 Bubble 之间。核 tag 下 `engine.py` L537–541 和 `test_pipe.py` L53–85：只有末级经父实现归一，上游不重复；回归限两级、等样本及一次 SGD。实际新句没有把静态代码阅读说成已运行，也未为 DP、变长或混精签一致。
- `SF-2026-METR-EXPENDITURE-HORIZON` / `PLATFORM-EVALUATION-SYSTEM`：[Ch66 L3913–3919](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不确定性必须绑定覆盖假设而不是装饰性置信区间)放在已有 METR 单曲线拟合敏感性之后、span audit 之前。实际新段分开共同支出曲线、人力估价、返验结果和条件未识别，不引金额或就业/替代结论；与 07-21 主文及 07-24 统计定义一致。两章的 `git diff --check` 无问题。
