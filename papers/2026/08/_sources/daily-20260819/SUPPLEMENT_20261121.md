# 2026-08-19 Daily 增量补查：来源与筛选记录

补查执行日：2026-11-21（Asia/Shanghai）；事件窗口：北京时间 2026-08-18 全天，即 UTC 2026-08-17 16:00 ～ 2026-08-18 16:00（右端不含）。既有窗口、18 个旧候选及有效证据按原报告保留。这里是可复查证据，不是独立验收。

## arXiv：入口、停点和日期

先复用[七组 API 查询及 28 个 DOI 字段](DISCOVERY_20261121.md)：API 按提交时段检索，仅用于发现，7 组实际末页分组总数 92/68/2/36/7/13/63，未称去重。这不是只查 cs.CL，也不对 2,340 DOI 登记逐项审阅。再从[官方八月分类列表](https://arxiv.org/list/cs.AI/2026-08)以 `show=100` 定点补检模型训练、运行时、评估、Agent、VLA/世界模型：`cs.CL` skip 700/800；`cs.LG` 1000/1100/1200；`cs.AI` 1100/1200；`cs.CV` 1300/1400/1500；`cs.RO` 400/500；`cs.DC` 100；`cs.AR` 0；`cs.OS/PF/PL/MA` 各 0；`cs.IR` 100。各页已取到结果，停于各页真实末项；其中 `cs.OS` 33、`cs.PF` 94，其余各 100。只在已知目标批次范围内筛主线标题，收窄后读可能相关的完整 v1 题摘，未逐项处理其它领域/月份。月列表可含跨列表和迟登记旧提交，不作日期证明。

08-18 原稿的 24 个已审 exact-v1 [原始证据](../daily-20260818/baseline-before-supplement-20261121.md)只用来去重，不搬归属。AgentSysBench 曾有 Ch66 的章尾旧日期标记，但精确核该日原报告与当日可用 sidecar 没有有效同事件审阅记录；正文已有覆盖，本日报保核验日期、不同来源证据角色及 Ch66 实际判断。

以下仅为分类补检补取的 DataCite 原始字段，可按每行 ID 访问 `https://api.datacite.org/dois/10.48550/arXiv.<ID>`；共同 `client=arxiv.content`、`state=findable`、`publisher=arXiv`。按 arXiv 纽约公告/发号规则，v1 提交在 08-14 18:00Z 至 08-17 18:00Z 前者，周一 20:00 EDT（08-18 00:00Z）是最早可能界；本表相应登记为最晚界。二者均落北京时间当日，但不等于精确发布时间或全球首次。早于截点提交者联合区间可跨日，另列限制；有较早正式正文和实质修订线索不能靠登记日期覆盖。

```tsv
arxiv_id	Submitted v1 (UTC)	registered (UTC)	Subsequent version submissions visible (UTC; not publication)
2608.14604	2026-07-03T14:02:11Z	2026-08-18T02:56:10.000Z	-
2608.14632	2026-07-24T06:45:43Z	2026-08-18T02:56:48.000Z	-
2608.14644	2026-07-29T07:17:43Z	2026-08-18T02:57:04.000Z	-
2608.14647	2026-07-30T08:40:30Z	2026-08-18T02:57:08.000Z	-
2608.14712	2026-08-11T16:44:01Z	2026-08-18T02:58:35.000Z	-
2608.14783	2026-08-14T18:00:02Z	2026-08-18T03:00:11.000Z	-
2608.14855	2026-08-14T19:51:53Z	2026-08-18T03:02:01.000Z	-
2608.14929	2026-08-14T22:36:58Z	2026-08-18T03:04:03.000Z	v2:2026-09-22T19:03:38Z
2608.15008	2026-08-15T03:29:48Z	2026-08-18T03:06:16.000Z	v2:2026-11-04T09:48:33Z
2608.15061	2026-08-15T06:21:16Z	2026-08-18T03:07:46.000Z	-
2608.15428	2026-08-15T22:11:00Z	2026-08-18T03:16:28.000Z	v2:2026-11-01T22:43:39Z
2608.15454	2026-08-16T00:11:11Z	2026-08-18T03:17:05.000Z	v2:2026-08-21T23:00:48Z
2608.15502	2026-08-16T03:08:40Z	2026-08-18T03:18:11.000Z	-
2608.15703	2026-08-16T12:15:01Z	2026-08-18T03:22:44.000Z	-
2608.15763	2026-08-16T14:32:56Z	2026-08-18T03:24:06.000Z	v2:2026-08-22T04:28:03Z, v3:2026-08-26T17:25:18Z, v4:2026-09-11T17:18:41Z, v5:2026-10-04T15:29:49Z
2608.16002	2026-08-17T01:40:14Z	2026-08-18T03:29:33.000Z	v2:2026-08-19T01:59:37Z
2608.16114	2026-08-17T05:10:27Z	2026-08-18T03:32:14.000Z	-
2608.16156	2026-08-17T06:19:12Z	2026-08-18T03:33:10.000Z	v2:2026-10-22T14:55:59Z
2608.16207	2026-08-17T07:40:06Z	2026-08-18T03:34:19.000Z	v2:2026-09-08T05:50:27Z
2608.16295	2026-08-17T09:07:45Z	2026-08-18T03:36:26.000Z	-
2608.16347	2026-08-17T09:53:27Z	2026-08-18T03:37:36.000Z	v2:2026-11-09T16:38:35Z
2608.16354	2026-08-17T10:04:49Z	2026-08-18T03:37:46.000Z	-
2608.16381	2026-08-17T10:33:28Z	2026-08-18T03:38:23.000Z	-
2608.16620	2026-08-17T14:21:03Z	2026-08-18T03:43:51.000Z	v2:2026-08-18T15:12:20Z, v3:2026-09-08T19:47:17Z
2608.16647	2026-08-17T14:46:53Z	2026-08-18T03:44:30.000Z	v2:2026-08-23T15:08:29Z, v3:2026-10-23T14:14:20Z
2608.16697	2026-08-17T15:14:53Z	2026-08-18T03:45:38.000Z	v2:2026-09-30T14:52:08Z
2608.16829	2026-08-17T17:14:50Z	2026-08-18T03:48:38.000Z	v2:2026-09-05T11:52:39Z
```

## 机构与按需原件

- OpenAI：[先行 RSS 对时](DISCOVERY_20261121.md#机构先行检查)有五条，其中训练停止/按 workload 恢复是防护政策；Teens 属已由[2025-12-18 规范](https://model-spec.openai.com/2025-12-18.html)披露的 U18 保护人口生效，08-18 版未提供独立可审的权限机制；合作、客户案例也不收。未记录进攻方法、能力评估或未发模型结论。
- Anthropic：[Research](https://www.anthropic.com/research) Publications 在 08-13／26 附近检索，自然日见到的领域科学方向按 ROADMAP 暂缓，不读应用方法。
- Google：[Research RSS](https://research.google/blog/rss/) 与 [DeepMind RSS](https://deepmind.google/blog/rss.xml) 各读资源的正式 100 条。前者夹 08-17 smartphone health 和 08-21 健康传感/地理理解，后者有 08-21 游戏研究；[DeepMind Research](https://deepmind.google/research/)、[Google Publications](https://research.google/pubs/) 2026 出版卡及限定官方域 + model/serving/agent + 08-18 补检不支持逐日全目录。Meta：[FAIR publication filter](https://ai.meta.com/results/?content_types%5B0%5D=publication) 可读但与旧年份交错；限定 AI 主题补检只见相邻日/早年；[Newsroom 八月](https://about.fb.com/news/2026/08/) 的目标日技能教育及旧稿更新都不计机制发布。二者只隔离缺失的历史科研日目录。
- Qwen：[npm 源](https://registry.npmjs.org/@qwen-code/qwen-code) 目标日唯一制品 08-18 `01:11:22.575Z`；上一 nightly 08-17 `00:47:12.564Z`，发布的稳定 `0.21.13` 08-17 `02:10:18.724Z`。只筛[相邻 nightly](https://github.com/QwenLM/qwen-code/compare/v0.21.11-nightly.20260817.195128a17a...v0.21.11-nightly.20260818.259951c53e) 25 个、[前一稳定版](https://github.com/QwenLM/qwen-code/compare/v0.21.13...v0.21.11-nightly.20260818.259951c53e) 22 个 commit 标题；两边都出现的 [f16975e](https://github.com/QwenLM/qwen-code/commit/f16975ee561fb99351983ecab401944d75a7d614) 才定点读正式协议、类型、route 与对应 fixture。tag 头 `264f827` 是打包元数据，不单计。
- DeepSeek：[Research & News](https://deepseek.com/en/news/) 与 [API 更新目录](https://api-docs.deepseek.com/updates/) 核到 08-13 GA 与 08-21 Vision-Exp。13 日同时公布的定价生效是 08-16 16:00 UTC，即北京时间 08-17，非 08-18 新事件。
- Kimi：[官方 npm](https://registry.npmjs.org/@moonshot-ai/kimi-code) 08-18 UTC：0.37.0 `11:23:08.390Z`、0.37.1 `14:32:10.773Z`、0.37.2 `17:40:35.134Z`（末项落北京时间 08-19）。[0.37.0 convert.ts 原件](https://raw.githubusercontent.com/MoonshotAI/kimi-code/@moonshot-ai/kimi-code@0.37.0/packages/acp-server/src/convert.ts) L178–180、[workspaceMcpService.ts 原件](https://raw.githubusercontent.com/MoonshotAI/kimi-code/@moonshot-ai/kimi-code@0.37.0/packages/agent-core-v2/src/workspace/workspaceMcp/workspaceMcpService.ts) L127–129；[Gemini patch](https://github.com/MoonshotAI/kimi-code/pull/2914.patch) 只读协议字段、消息顺序和 fixture。后来的 [#3167](https://github.com/MoonshotAI/kimi-code/issues/3167) 是兼容性反侧，不计成当天修复；0.37.1 只确认媒体兼容修正发布，机制未归因。
- 混元：[动态 Research](https://hunyuan.tencent.com/research)“全部”目标日恢复已明确停止；没有用组织站、镜像或其它通道绕过，也无零命中结论。Z.ai：[Research](https://www.zhipuai.cn/zh/research) 08-14／26 夹窗，[08-18 API change note](https://docs.z.ai/release-notes/new-released#2026-08-18) 仅重述 [08-14 GLM-5.3](https://z.ai/blog/glm-5.3)，没有独立新接口，不重计模型，未采攻击相关材料。
- Seed：[论文目录](https://seed.bytedance.com/en/public_papers) 首屏 1–20/278，夹 08-12 和 08-26，08-18 只有 CoE；arXiv v1 的 08-18 `17:22:54Z` 是提交，已晚于窗右界。SRC-OPENREVIEW 只查[同题根](https://openreview.net/forum?id=X2WCbYA1ah)、[PDF 线索](https://openreview.net/pdf/ff4c691e654c31697e534cd406c060b088c1de87.pdf) 与 [API2 日期](https://api2.openreview.net/notes?id=X2WCbYA1ah)，获 challenge/403 或 ChallengeRequiredError；缺更早公开时间和可比原件。机构目录日期不是首发。
- ERNIE：[技术研究目录](https://ernie.baidu.com/research/) 可恢复 2026-01-08/01-15/01-29/02-06/04-15/04-30/05-09/11-05/11-09/11-11；[正式发布 feed](https://github.com/PaddlePaddle/ERNIE/releases.atom) 可见 4.5 开源，查窗内模型和系统术语无具名原件。MiMo：[Paper/Blog](https://mimo.xiaomi.com/) Paper 可见 06-29 往前；[MiMo-Code release feed](https://github.com/XiaomiMiMo/MiMo-Code/releases.atom) 的 08-13、08-19 条夹窗，后者 tag `2026-08-19T11:00:09Z` 明显越窗，未用 repo 最近更新时间补空。
- MiniMax：[英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[News](https://www.minimax.io/news) 目标切片可见 08-13 Music 3.0、08-26 业绩、08-03 H3；再核 [Agent Tech Blog](https://agent.minimax.io/docs/techblog) 与 [code release feed](https://github.com/MiniMax-AI/MiniMax-Code/releases.atom)，未发现具名当日机制事件。oMLX 只定点核 [#2775](https://github.com/jundot/omlx/issues/2775) 原贴北京时间当日（`2026-08-17T19:27:20Z`）及当日维护回复，不展开库扫描。

## 筛选留痕

- 08-18 原稿的 24 个已验 ID 见[原始 §3](../daily-20260818/baseline-before-supplement-20261121.md#3-候选与判断)，只去重；08-19 旧窗 18 项不改日期、分数及链接。Palmyra x6 已有 08-13 [产品首发](https://writer.com/blog/palmyra-x6-major-harness-release/)，仅本日报告新增锚定数据和配方对照是新技术事件；v2 提交在 UTC 08-18 15:12，不倒推当天已公开。CaliBench 的后续 TMLR/ECCV 信息不替代 v1，[作者项目说明](https://odyssey.systems/introducing-calibench)不作先前公开时间证据。
- 代表排除：`2608.15975` 的 work stealing＋CAS＋显存限并行没有新分布式故障语义；`2608.16336` 的 tier sweet spot 依赖模拟负载，与跨架构比较混杂多个因素，未证新增通用边界；`2608.16402` §5 的权限收窄与审批继承和相邻已审 Bounded Agents 处于同机制，不按重新命名入选；`2608.16760` 综合已公开 Adam 收敛、Hessian 与 Adam-mini，不把综合体再算一个新机制。`2608.14783` 是部件 3D 生成应用与容量规模，未证新系统契约；`2608.15428` 的法律考题选项可答没有经可采的跨任务反证支撑本项目新增命题；`2608.16207` 的主要新比较落细分 AI for Science，按范围排除。明确领域使用或旧机制归纳的标题不遍历全文，安全内容不记录攻击流程。
- 日期隔离：`2608.14604`（小 LM gated spiral attention）、`2608.14632`（diffusion LM uncertainty trajectory）、`2608.14644`（防御性 refusal 条件）、`2608.14647`（多轮 OPD mask）和 `2608.14712`（注意力 sink 度量反证）只得到较早 v1 与当日 DOI 登记；受合同的跨日限制，官方月名单只支持标题、月份，`/list/cs.AI/2026-08-18` 不支持逐日历史参数。仅在目标日精确公告或同版本可验证公开证据出现后定点重开。以上不是已审当日候选，也不计零。

## 独立终审

- `/root`：逐字核对冻结 18 条与原 §4；独立重取 43 个 DataCite 原件并复算各自 v1、`findable` 与同日上下界，24 个邻日已审项目不重复。宽列表发现与审阅严格分开；相关扩展页及题摘排除按正文限制，不重扫全学科。
- 复核四个非论文事件：OpenAI 官方 RSS 1,421 项中 08-18 BJT 有 5 项，仅政策增量入选，试点和工程有效性分开；Kimi/Qwen 检查实际上线制品、旧路径及只新增的 capability；oMLX 原报及维护者 08-18T02:26:22Z 确认均同日，仅限一个复现子例与所披露条件，不作为发行修复或全平台因果。
- 抽核反例及边界：15046 的配对等效界必须先声明，作者 Amendment 2 已废止用观测差值代替声明界的审计口径，未采用被撤销的样本短缺倍数；校准无显著差异不意味着等效。Ch68 实际读回正文与 Ch67/69 责任界，唯一新写是查询覆盖到已接受记录的负证据。早期稿、停用目录和年月级来源不增加正面覆盖。
