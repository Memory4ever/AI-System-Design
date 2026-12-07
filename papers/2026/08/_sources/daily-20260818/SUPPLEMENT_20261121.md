# 2026-08-18 Daily：增量检查证据

作者检查开始：2026-11-21 19:38:04 +08:00。目标仅为北京时间 2026-08-17 自然日（UTC 半开 `[2026-08-16T16:00:00Z, 2026-08-17T16:00:00Z)`）。[原稿逐字副本](./baseline-before-supplement-20261121.md)建立时与正文 SHA-256 同为 `c8cf2178ffd624dc6c7289f8839144087c59ec8bd4527937679e1e5211dc8a6e`；旧滚动窗、日期、24 行候选及有效证据不得用补窗结果替换。

## arXiv：登记发现、分类查漏和去重

- [arXiv 公告及 ID 分配](https://info.arxiv.org/help/availability.html#announcement-schedule)：美东周日 20:00 EDT 是北京时间周一 08:00；08-16 不在 2026 假期清单。周四 14:00 EDT（18:00Z）后至周五截止前提交的该批材料，最早常规公告界为 `2026-08-17T00:00:00Z`。结合 arXiv-ID/DOI 公告时才分配及 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)，只在唯一 v1 与 `registered` 上下界闭合时作公告日期推断。`created` 不替代注册；`registered` 不是实际公告时刻。不是全球首次公开判断。
- [DataCite 第 1 页](https://api.datacite.org/dois?client-id=arxiv.content&page%5Bsize%5D=100&page%5Bnumber%5D=1&query=registered%3A%5B2026-08-16T16%3A00%3A00Z+TO+2026-08-17T15%3A59%3A59.999Z%5D&sort=doi)限定 `client-id=arxiv.content` 及 UTC 注册区间 `registered:[2026-08-16T16:00:00Z TO 2026-08-17T15:59:59.999Z]`。`meta.total=988,totalPages=10`；`page[size]=100`，第 1–10 页均成功，末页 88 条，去重后仍 988，ID `2608.13562` 至 `2608.14549`。这是宽登记索引，不是同日全部 v1 或待审队列；有些条目的 v1 起始界早于本窗。
- 在官方分类月表 `/list/<category>/2026-08?skip=0&show=2000` 对旧公告批次 ID 区间 `2608.13562–2608.14546` 作标题与明显变更线索查漏；这不是用编号决定日期，也没有遍历整月标题。实际同批月表切片：`cs.CL 32`、`cs.LG 70`、`cs.DC 10`、`cs.AI 89`、`cs.CV 67`、`cs.RO 32`、`cs.AR 8`、`cs.PL 3`、`cs.OS 2`、`cs.PF 1`、`cs.IR 13`、`cs.MA 9`，去重 316 身份，均在本次登记底盘。DataCite 同分类主/交叉标签联合后共 384 身份，只作导航。按训练 recipe/监督/蒸馏、MoE/低比特/attention/cache、LLM serving/同步、模态/生成/世界状态/VLA、Agent 检索/记忆/恢复、评估反证与防御性监控等主题及同义词定位，先核相关标题，再读决定贡献的完整摘要；不以关键词数量当召回率。月表可见主要学科，主题补检吸收交叉分类和系统类摘要中新命名的机制。
- 目标批次同 [08-17 原日报](../../17/README.md#3-候选与判断)已有精确版本 16 项：`13573 13668 13756 13925 13962 14022 14191 14205 14333 14376 14380 14385 14420 14498 14528 14530`（均 `2608.*v1`）。复用审阅并去重，不重新评估原 Books，不将邻日的旧结论转抄来扩大本日候选。补查候选与 08-18 原窗 24 项无相同身份。
- 日期恢复试验：官方 `/list/cs.AI/2026-08-17` 与 `/list/cs.CL/2026-08-17` 没有可用日快照；Wayback 对 `cs.CL/new` 最近 08-16 07:52:53Z，在目标公告之前，对 `cs.AI/new` 最近 08-21 05:21:22Z，已是另一批，`cs.CL` RSS 最近 08-09、`pastweek` 最近 2025-07，不当本日公告证据。[13568 的官方 OAI arXivRaw](https://export.arxiv.org/oai2?verb=GetRecord&identifier=oai%3AarXiv.org%3A2608.13568&metadataPrefix=arXivRaw)有 `header/datestamp=2026-08-17`，但这是元数据日期而非逐篇 v1 公告证明；独立索引 08-17 仅作线索。作者[全文仓库历史](https://github.com/agentconnect-md/lsp-vs-grep-token-study/commits/main/paper/lsp-token-efficiency-paper.pdf)保存 06-29 12:00:11+08:00 提交 `19f27594a4b7796e02ec18b055a30c18d6a8346c`（此前另有 06-15、06-21），提交时间不等可验证公开时点；实际同一机制有早稿线索，不能判为本窗首次公开。SELR `13570` [正式 ICML 2026 原文](https://proceedings.mlr.press/v306/zhao26a.html)早于本窗，不以本次登记重复计；`13567` [作者单位原目录](https://sqi.mit.edu/research/publications)列 06-27，但该日期与 v1 提交一致，不能单以列表声称精确公开日期。

## 每日来源实查

正文覆盖表判断针对补窗。GitHub REST 十一个具名 release 列表请求 `?per_page=100` 返回 HTTP 403 rate limit，没有把错误算成空 release；关键版本仍用公开项目页/精确 tag 与公开制品记录。作者模型发现入口为 `https://huggingface.co/api/models?author=<作者>&sort=createdAt&direction=-1&limit=100&full=true`；每页跨目标日，只查作者与近邻创建线索，不把 `createdAt` 当作正文首发或证明无既有仓更新。

| 来源 | 实际入口、结果与停止处 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)和[作者 News RSS](https://openai.com/news/rss.xml)，解析末项 1,421 条；BJT 08-17 精确三条。[New policy ideas](https://openai.com/index/new-policy-ideas-for-the-intelligence-age/) `03:15Z` 为社会政策；[PORTS-Pike](https://openai.com/index/openai-joins-ports-pike-project/) `05:00Z` 为基础设施投资计划、设计未定及无实测工作负载；[The Defender’s Window](https://openai.com/index/the-defenders-window/) `05:30Z` 只核防御部分，概括受限告警处置、人工负责高后果动作与传统隔离，不披露可独立验证的新执行契约、适用阈值或对照。排除，未审攻击过程与操作。次窗 `Pacing model development` 可见 RSS 为 08-18 11:00Z，不本日入选。 |
| SRC-ANTHROPIC | [Research 传统目录](https://www.anthropic.com/research?hsLang=en)沿可见 Research 切片从 08-18 应用报告跨至 08-13 多 Agent、08-12 就业，再到 08-10 数学；[历史 Transparency Hub 可见快照](https://www.anthropic.com/transparency?src_trk=em67a012e99cb1c9.936723401888218655)首屏明确写 08-17 Model Report；各摘要回已存在的模型 system card（如 Opus 5 发布月写 July 2026），因此不新计卡片或重新读风险材料。 |
| SRC-GOOGLE-AI | DeepMind [News 第 2 页](https://deepmind.google/blog/page/2/)跨 08-21 游戏研究与 08-14 BJT [Gemini 3.7 Flash](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/)；[Google Research RSS](https://research.google/blog/rss/)100 个项目到末，目标日唯一 08-17 10:34Z [图像健康评价](https://research.google/blog/seeing-beyond-bmi-estimating-cardiometabolic-risk-with-smartphone-imagery/)是领域风险估计，排除；[Publications 年页](https://research.google/pubs/?year=2026)只限模型、训练、推理和多模态主题找线索，无具名日期与机制事件。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)和[正式 Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication)当前第 2–3 页夹界 09-06/08-04，非严格日期序列。[Newsroom August](https://about.fb.com/news/2026/08/)第 1 页发表日期由 08-28 至 08-06、第 2 页 08-04；区分 `entry-date published` 与更新字段，靠近 08-18 条目和 08-12 后改条目均不落当日。 |
| SRC-QWEN | [英语](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)与[中文](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)作者 API 各 41 篇；8 月 `extra.date` 从 08-03 Max 至 08-26 Flash-Next 中跳过目标日。[Qwen3.8 官方 News](https://github.com/QwenLM/Qwen3.8#news)有 08-14 27B，模型索引 100 项无 08-17 新建线索。CLI [npm package time](https://registry.npmjs.org/@qwen-code/qwen-code)中 `0.21.12`=`2026-08-14T16:38:10.799Z`，`0.21.11-nightly.20260817.195128a17a`=`2026-08-17T00:47:12.564Z`，`0.21.13`=`2026-08-17T02:10:18.724Z`；上一稳定与当前稳定 tag 实际比较见下。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)与[官方发布记录](https://api-docs.deepseek.com/updates/)八月夹界 08-13/08-21；[V4-Pro GA 原文](https://api-docs.deepseek.com/news/news260813/)的 `08-16T16:00Z` 是已先公布的价格生效（08-17 BJT），不是当天另发模型/机制；作者模型索引 100 项无近窗同日创建。 |
| SRC-MOONSHOT | [开放平台 Blog](https://platform.kimi.com/blog)及[作者研究导航](https://www.kimi.com/blog/)未见当日正文；后者可见夹界 07-16 与 10-24。[Kimi CLI changelog](https://github.com/MoonshotAI/kimi-cli/blob/main/CHANGELOG.md)相邻版本 1.49.0（07-16）和 1.50.0（09-02）之间无同日稳定版；`v` 前缀具名 tag 响应 404，不作缺发证据。作者模型列表全 20 项无本日创建线索。 |
| SRC-TENCENT-HUNYUAN | 动态 Research “全部”主表面已有明确停止，本轮没有发送新请求或改道；不可据旧滚动窗目录描述替代补窗独立验证。保留缺口。 |
| SRC-ZAI | [作者 Research](https://www.zhipuai.cn/zh/research)列表 [GLM-5.3](https://www.zhipuai.cn/zh/research/162) `createAt=2026-08-14T06:00:00.000Z`；08-17 附件创建字段不等正文发布；[API 发布](https://docs.z.ai/release-notes/new-released)显示 08-18 服务是另一事件，08-26 下一条相关版本。作者模型索引 100 项无同日创建线索；只核目录与版本，不审危险内容。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Blog](https://seed.bytedance.com/en/blog)、[Publications](https://seed.bytedance.com/en/public_papers)目标近邻：论文页夹在 08-12 与 08-18，Blog 当前壳层不能证明历史全量；作者模型列表 63 项无本日创建。[VeOmni 0.1.11](https://github.com/ByteDance-Seed/VeOmni/releases/tag/v0.1.11) 与 [0.1.12](https://github.com/ByteDance-Seed/VeOmni/releases/tag/v0.1.12) 定点夹界 05-26 与 09-09。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与[研究目录](https://ernie.baidu.com/research/)可见日期从 11 月初跨至 5 月，未见八月中旬相关技术报道；作者模型列表全 39 项未见同日创建。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)的 Paper 目录从 06-29 向前，Blog 卡片多数无日；[推理优化原文](https://mimo.xiaomi.com/blog/mimo-v2-5-inference) `datePublished=2026-05`，不补造日期。作者模型列表全 30 项无本日创建线索。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)及[中文](https://www.minimaxi.com/blog)日期卡显示 Music 3.0 `2026-08-13T13:33:59.000Z`，不上移；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)可见列表止于 09-19 并非完整历史；作者模型列表全 24 项未见本日创建线索。 |

定点补检 [oMLX 0.6.0](https://github.com/jundot/omlx/releases/tag/v0.6.0)页面 `datetime=2026-08-16T14:09:39Z`，为 BJT 08-16；[#2775](https://github.com/jundot/omlx/issues/2775)页面初始 `createdAt=2026-08-17T19:27:20Z`，为 BJT 08-18。后者是独立纠错线索，变化对象是 warm/cold cache 与 cold/cache-off 的输出可复现性；维护者的后续分因不是同一事件；均不是本日报补窗，不用第三方日期替换原时间。未见按需清单中的具名会议批次/接口变更被触发，不例扫周组。

## Qwen Code：仅计稳定升级与新工作树租约

只读核 GitHub 官方 refs 的精确祖先；`git merge-base --is-ancestor` 结果 `0` 为包含，`1` 为不包含。#9156 合并记录 `2026-08-14T17:28:16Z`，其代码早于本窗；早期 nightly 的依赖关系已在[前一份日报补窗](../daily-20260817/SUPPLEMENT_20261121.md)核过，不作新机制再计。新增明确边界为 #9211 的 PR 同仓工作树占用/释放规则进入稳定制品，且不混称同日 nightly 已含。

| 可公开核对的 tag | ref（commit 前缀） | #9156 `e7a7ac1` | #9211 `7091b8c` |
| --- | --- | --- | --- |
| [v0.21.12 稳定版](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.12) | `b965d5f8` | 1 | 1 |
| [08-17 nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.11-nightly.20260817.195128a17a) | `756dc030` | 0 | 1 |
| [v0.21.13 稳定版](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.13) | `d9590159` | 0 | 0 |

核 [#9211 合并提交 `7091b8c76157501fab5761f96dafbc1612723456`](https://github.com/QwenLM/qwen-code/commit/7091b8c76157501fab5761f96dafbc1612723456) 的生命周期差额；目前 `committer 2026-08-17T00:48:00Z` 是合并记录，npm/Release 才是制品公开依据。比对的最小路径：`packages/cli/src/services/review-worktree-lease.ts`、`packages/cli/src/commands/review/{cleanup,fetch-pr,repo-context}.ts` 和同版测试；[稳定版用户文档](https://github.com/QwenLM/qwen-code/blob/v0.21.13/docs/users/features/code-review.md)限制同仓 PR 并说明中断后的 lease 处理。仅静态检查，没有运行测试或认证跨主机安全。

## 新入选 arXiv：日期原字段与版本边界

每行 DOI 由 arXiv 登记，`relationships.client.data.id=arxiv.content`、`publisher=arXiv`、`state=findable`，`dates` 中恰有一条 `Submitted`/`v1`；标题和独立 arXiv `/abs/2608.<suffix>` 历史对应。字段原精度是 UTC 秒（下表保留 `Z`）。最早常规公告界均为 `2026-08-17T00:00:00Z`（08-17 08:00 BJT）；各登记最晚界换算仍在 BJT 08-17。未发现这些具体 v1 被撤回。`13966、14047、14089、14430、14465` 当前版本历史可见后续修订；本次只消费精确 v1，不以现版摘要或新版结果替换 v1，亦不暗示窗外修订已审。正文链接与具体证据位置见日报 §4。

| 唯一 arXiv ID / DataCite 原件 | `Submitted/v1` | `registered` |
| --- | --- | --- |
| [2608.13662](https://api.datacite.org/dois/10.48550/arxiv.2608.13662) | `2026-08-13T18:03:00Z` | `2026-08-17T01:41:40Z` |
| [2608.13667](https://api.datacite.org/dois/10.48550/arxiv.2608.13667) | `2026-08-13T18:04:53Z` | `2026-08-17T01:41:47Z` |
| [2608.13719](https://api.datacite.org/dois/10.48550/arxiv.2608.13719) | `2026-08-13T19:26:25Z` | `2026-08-17T01:42:57Z` |
| [2608.13721](https://api.datacite.org/dois/10.48550/arxiv.2608.13721) | `2026-08-13T19:31:46Z` | `2026-08-17T01:43:00Z` |
| [2608.13757](https://api.datacite.org/dois/10.48550/arxiv.2608.13757) | `2026-08-13T20:35:02Z` | `2026-08-17T01:43:49Z` |
| [2608.13760](https://api.datacite.org/dois/10.48550/arxiv.2608.13760) | `2026-08-13T20:37:59Z` | `2026-08-17T01:43:53Z` |
| [2608.13831](https://api.datacite.org/dois/10.48550/arxiv.2608.13831) | `2026-08-13T23:37:07Z` | `2026-08-17T01:45:30Z` |
| [2608.13868](https://api.datacite.org/dois/10.48550/arxiv.2608.13868) | `2026-08-14T01:36:12Z` | `2026-08-17T01:46:20Z` |
| [2608.13883](https://api.datacite.org/dois/10.48550/arxiv.2608.13883) | `2026-08-14T02:19:26Z` | `2026-08-17T01:46:45Z` |
| [2608.13900](https://api.datacite.org/dois/10.48550/arxiv.2608.13900) | `2026-08-14T03:13:54Z` | `2026-08-17T01:47:09Z` |
| [2608.13921](https://api.datacite.org/dois/10.48550/arxiv.2608.13921) | `2026-08-14T03:48:08Z` | `2026-08-17T01:47:39Z` |
| [2608.13924](https://api.datacite.org/dois/10.48550/arxiv.2608.13924) | `2026-08-14T03:51:27Z` | `2026-08-17T01:47:43Z` |
| [2608.13932](https://api.datacite.org/dois/10.48550/arxiv.2608.13932) | `2026-08-14T04:07:14Z` | `2026-08-17T01:47:54Z` |
| [2608.13951](https://api.datacite.org/dois/10.48550/arxiv.2608.13951) | `2026-08-14T04:44:53Z` | `2026-08-17T01:48:20Z` |
| [2608.13956](https://api.datacite.org/dois/10.48550/arxiv.2608.13956) | `2026-08-14T04:55:31Z` | `2026-08-17T01:48:27Z` |
| [2608.13966](https://api.datacite.org/dois/10.48550/arxiv.2608.13966) | `2026-08-14T05:29:58Z` | `2026-08-17T01:48:40Z` |
| [2608.13987](https://api.datacite.org/dois/10.48550/arxiv.2608.13987) | `2026-08-14T06:05:26Z` | `2026-08-17T01:49:08Z` |
| [2608.14043](https://api.datacite.org/dois/10.48550/arxiv.2608.14043) | `2026-08-14T07:40:41Z` | `2026-08-17T01:50:25Z` |
| [2608.14047](https://api.datacite.org/dois/10.48550/arxiv.2608.14047) | `2026-08-14T07:53:18Z` | `2026-08-17T01:50:30Z` |
| [2608.14071](https://api.datacite.org/dois/10.48550/arxiv.2608.14071) | `2026-08-14T08:27:15Z` | `2026-08-17T01:51:03Z` |
| [2608.14089](https://api.datacite.org/dois/10.48550/arxiv.2608.14089) | `2026-08-14T08:50:51Z` | `2026-08-17T01:51:28Z` |
| [2608.14138](https://api.datacite.org/dois/10.48550/arxiv.2608.14138) | `2026-08-14T09:44:37Z` | `2026-08-17T01:52:40Z` |
| [2608.14144](https://api.datacite.org/dois/10.48550/arxiv.2608.14144) | `2026-08-14T09:52:01Z` | `2026-08-17T01:52:48Z` |
| [2608.14149](https://api.datacite.org/dois/10.48550/arxiv.2608.14149) | `2026-08-14T10:00:36Z` | `2026-08-17T01:52:55Z` |
| [2608.14277](https://api.datacite.org/dois/10.48550/arxiv.2608.14277) | `2026-08-14T12:57:02Z` | `2026-08-17T01:55:48Z` |
| [2608.14290](https://api.datacite.org/dois/10.48550/arxiv.2608.14290) | `2026-08-14T13:21:49Z` | `2026-08-17T01:56:06Z` |
| [2608.14361](https://api.datacite.org/dois/10.48550/arxiv.2608.14361) | `2026-08-14T15:01:24Z` | `2026-08-17T01:57:41Z` |
| [2608.14379](https://api.datacite.org/dois/10.48550/arxiv.2608.14379) | `2026-08-14T15:19:04Z` | `2026-08-17T01:58:05Z` |
| [2608.14425](https://api.datacite.org/dois/10.48550/arxiv.2608.14425) | `2026-08-14T16:06:41Z` | `2026-08-17T01:59:07Z` |
| [2608.14430](https://api.datacite.org/dois/10.48550/arxiv.2608.14430) | `2026-08-14T16:11:55Z` | `2026-08-17T01:59:13Z` |
| [2608.14465](https://api.datacite.org/dois/10.48550/arxiv.2608.14465) | `2026-08-14T16:44:35Z` | `2026-08-17T01:59:59Z` |

## 代表性不入选与日期保留

明确排除不因题目中有关键词而重新取全文；安全相关只在可安全审计的层面做分流。[2608.13681](https://arxiv.org/abs/2608.13681)现有 Qwen pipeline 面向 C-to-Rust 单点翻译，题摘未分离更可迁移的目标/数据约束。[2608.14246](https://arxiv.org/abs/2608.14246)把现有多 Agent 分工落入企业数据分析，增量集中于应用。[2608.14527](https://arxiv.org/abs/2608.14527)差分注错核的是改写后的 GAMESS 物理计算软件，不是模型/训练/推理/Agent runtime 的独立机制；不能从科学应用工作流扩展主线。[2608.13867](https://arxiv.org/abs/2608.13867)整理代码助手运维实践，题摘没有给出可独立归因的新增控制面或具体反转设计的对照；不是因为综述形式排除。[2608.14152](https://arxiv.org/abs/2608.14152)既有 QLoRA 做专门的数据抽取，不改优化或执行合同。[2608.14075](https://arxiv.org/abs/2608.14075)聚焦科学图像理解的领域应用；[2608.14391](https://arxiv.org/abs/2608.14391)不展开可促成现实伤害的内容。其他常见分流为一般优化/传统控制、健康/材料应用、扩容跑分无可比边界、语言与视觉数据集没有主线贡献；宽索引其余不是逐项关闭的工作。

早提交段仍可能涉及实际技术增量。以下精确论文 `10.48550/arxiv.<ID>` 的登记 `registered` 均在 08-17，但由唯一 v1 推得最早界在更早自然日。未恢复符合合同的同日官方公告或等价可复核联合约束，故终态隔离，不评分、不写 Books、不当作“无遗漏”。原字段 UTC 秒，注册值均为 `2026-08-17`。

| 论文 | `Submitted/v1` → `registered`（UTC） | 尚待核实的针对性判断 |
| --- | --- | --- |
| [2608.13564](https://arxiv.org/abs/2608.13564v1) | `06-25T03:58:31Z` → `01:39:28Z` | 误放率与总体一致率评价的分账 |
| [2608.13565](https://arxiv.org/abs/2608.13565v1) | `06-25T05:00:34Z` → `01:39:29Z` | MoE 层深的条件性屏蔽代价，不把 mask 等同物理裁剪 |
| [2608.13566](https://arxiv.org/abs/2608.13566v1) | `06-26T10:14:14Z` → `01:39:30Z` | 单 benchmark 后训练对正交任务的迁移反例 |
| [2608.13567](https://arxiv.org/abs/2608.13567v1) | `06-27T01:56:22Z` → `01:39:31Z` | 表征机制与任务谱、作者单位目录日期待区分 |
| [2608.13568](https://arxiv.org/abs/2608.13568v1) | `06-29T04:09:18Z` → `01:39:33Z` | 等成功 token 对照、edit tests；另有早稿线索 |
| [2608.13571](https://arxiv.org/abs/2608.13571v1) | `07-02T19:59:43Z` → `01:39:37Z` | 路由成本需含重试而非只算单次单价 |
| [2608.13578](https://arxiv.org/abs/2608.13578v1) | `07-06T22:20:55Z` → `01:39:46Z` | block summary 的可并行因果状态传播与有限 context |
| [2608.13580](https://arxiv.org/abs/2608.13580v1) | `07-07T13:54:49Z` → `01:39:49Z` | 旧权重家族；只在精确技术报告日期和此前制品差异可核时重开 report 事件 |
| [2608.13591](https://arxiv.org/abs/2608.13591v1) | `07-15T06:27:17Z` → `01:40:04Z` | 稳定性不等置信校准的反例 |
| [2608.13596](https://arxiv.org/abs/2608.13596v1) | `07-31T03:51:09Z` → `01:40:11Z` | 异构 donor 裁剪与稀量融合的迁移边界 |
| [2608.13598](https://arxiv.org/abs/2608.13598v1) | `07-31T18:37:11Z` → `01:40:14Z` | 跨任务与同题重复的一致性分离；后版日期另算 |
| [2608.13607](https://arxiv.org/abs/2608.13607v1) | `08-11T15:13:12Z` → `01:40:26Z` | 版本回归选择性 fallback，信号不通用 |

共同恢复条件：官方同日公告或保存其原字段的历史 XML/名单、对应作者的带日期原文，或有明确生效规则并能限定 08-17 BJT 的额外日期原件。不同于 `13570` 明确已有 [正式 proceedings](https://proceedings.mlr.press/v306/zhao26a.html)，其余保留项不凭提交年/月归属。独立首批校准指出 LSP 须按同成功比较，Trainium 必须落实际 LLM 依赖合同，optstop 要对照固定重复并保近零边界；正式记录已反映这些限制。

## 独立终审

- `/root`：对照冻结稿确认原 24 行与有效证据逐字保留，补窗 32 项的证据均能回到对应版本。重取 31 个 DataCite 精确 DOI，逐一确认唯一 v1 提交、原登记方/状态、最早公告和登记两界仍在目标日；未给 12 个早投稿裁切跨日区间。官方主题查漏和宽目录发现分开，邻日报已审精确身份只作去重。
- 检查具名版本对照。Qwen 早先 nightly 的 footprint gate 不作首次；稳定版另含 [#9211](https://github.com/QwenLM/qwen-code/pull/9211)，实际释放/清理前的租约保护改变了工作树并发正确性，Ch81 已承载。纠正 RCV 的 6 分审阅深度为标准，保策略标签、稀有反侧和未认证边界，不由安全主题自动升级。复核 Trainium 表 2 与 §9（固定调度、手提依赖、局部形式验证），optstop Appendix B.9 等预算固定采样反侧，及早投稿、领域应用和通用组件等排除依据；抽检不代表全队列。
- 独立读取 Ch28 实盘「数据受限的 Scaling」及两侧、Review notes 和 v1 Fig. 1/3/5、§§3–5：新增固定总 tokens／固定 tokens-per-parameter 两种比较、分开同域份额的替代实验；旧机制、域依赖、规模与混合回归边界不改。外部缺口不用于正面结论、Books 或覆盖保证。
