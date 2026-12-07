# 2026-08-22：08-21 自然日补查依据

只补 2026-08-21（Asia/Shanghai）。原 09:00 滚动窗、结论、证据均保留作历史。原 08-21 日报候选表前 20 个 exact-v1 仅作去重，不复用其余窗口，也不重读其证据。此文件记录补查发现、停点和原字段，不代替独立复核。

## arXiv：主题、原字段与处置

[发现记录](DISCOVERY_20261121.md)保留七组官方 API 首屏 HTTP 429、六组 DataCite 日期限定标题主题查询及原日期字段。没有重试受限接口；DataCite 六组均重新检查首屏 100 上限，返回 21/18/36/16/39/19 条且没有下一页，共 149 主题行，DOI 去重 137，仅为标题导航。1,142 登记总数只确认批次线索，不作为筛选分母。标题已明确领域外的跳过；项目范围内或可能相关的读完整题摘，入选再读精确 v1 的必要正文。Cross-list 去重按 arXiv family，DataCite 标题/摘要可能来自修订，不用于替代精确 v1。

12 个 [arXiv 官方月度分类列表](https://arxiv.org/list/cs.CL/2026-08?skip=0&show=2000)额外做有限标题补检：cs.CL、cs.LG、cs.AI、cs.CV 首 2,000；cs.DC、cs.RO、cs.AR、cs.PL、cs.IR、cs.MA 首 1,000；cs.OS、cs.PF 默认首屏。只从与 08-21 登记线索取到的近邻 ID 段 2608.19202～2608.20320 中看标题所示模型推理、训练、Agent、检索、世界模型与 VLA，不能由 ID 段或月表反推公开日。检中 18 个去重标题，包括原稿重复项 19395/19412/19662/19758/20316，已有主题命中 19574/19652/19701/19920/20061/20114，范围外 19206/19778/19804/20284，以及补读 19437/19891/20065。未滚动补读其他月份或扫整分类摘要。

日期联合界：[官方日程及发号](https://info.arxiv.org/help/availability.html)与 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。精确 v1 提交在 08-19 18:00Z 至 08-20 18:00Z 截点内，最早可于 08-21 00:00Z 公告；相同 ID 的 `10.48550/arxiv.2608.<ID>` 为 `arxiv.content` 可发现登记时，其 `registered` 才能作为最新界。两界均在 08-21 北京时间内。注册不是公告；不是全球首发表的独立证明。前 4 个六月提交例（19202/19204/19207/19208）不能用该短区间推断日期；19203 及 19269 同理，须恢复能限定北京时间的直接日期证据。精确 abs 入口为 `https://arxiv.org/abs/2608.<ID>v1`，DOI 入口为 `https://api.datacite.org/dois/10.48550/arxiv.2608.<ID>`。

代表排除：20099 给既有自回归通信图生成器加正确率/紧凑度奖励，只报告单点 token 差，没有条件对照足以改变拓扑选择；19509 将已有 RAG 和 claim/evidence 组织应用于单产品合规；19957 是 1C 特化检索与既有 MRL 维度权衡的场景证据；20111 给驾驶规划已有取舍做整理，未提供自身机制实验；19557 的执行器调度对象是车辆边缘卸载任务，结果只局限于该仿真控制层，不能直接支持大模型服务资源或端点设计。19206 属科学假设应用，依 ROADMAP 暂缓；攻击方法不继续读取、保存或复述。原稿已审同事件不作为排除贡献，更不计新候选。

## 机构入口：日期锚点

- OpenAI：News RSS 1,421 条按 pubDate 检索为零，与 [官方 API changelog](https://developers.openai.com/api/docs/changelog#august-2026)标 08-21 的端点契约并不矛盾。价格推广是当期经营变化，不进入长期技术候选。开发者博客的 Daybreak 产品更新仅作发布线索，不检查攻击方法或可操作材料。
- Anthropic：[官方 Research 旧版可见入口](https://www.anthropic.com/research?hsLang=en) Publications 日期段 08-28、08-26、08-18、08-13 经过目标窗口，可见日期项无 08-21；本次 shell 根页 403，不将访问失败当零，使用公开可见同机构列表，不展开窗外正文。
- Google：DeepMind [News RSS](https://deepmind.google/blog/rss.xml) 100 项，最早可见 2025-12-16、最新 2026-11-18；08-21 11:59:48Z 有 [EVE / Fenris 合作](https://deepmind.google/blog/from-atari-to-eve-online-building-on-15-years-of-ai-research-in-games/)，正文只新公布合作/探索范围，回顾旧 SIMA/Genie，不是新机制。官方 sitemap 的 08-21 lastmod 另有 [手语产品](https://deepmind.google/blog/putting-sign-language-ai-into-users-hands/)；原件正文日期为 08-12。Google Research [Blog RSS](https://research.google/blog/rss/) 100 项，首尾 2025-12-12～2026-11-20；[mobility POI](https://research.google/blog/how-mobility-gives-language-models-a-deeper-understanding-of-place/) 08-21 10:54Z 是领域应用博客，链接的论文 `2601.21149` 早已公开；可穿戴生物标记文 RSS 08-21 17:02:24Z 是 08-22 BJT，且 AI for Science 暂缓。Google Research Publications 读当前 p1～p4，仅年份过滤不能证明首发，日期可见性限制保留。
- DeepSeek：[官方 08-21 公告](https://api-docs.deepseek.com/news/news260821/)加 [变更记录](https://api-docs.deepseek.com/updates/#date-2026-08-21)核对 08-21 Vision-Exp/Files。官方 `@deepseek-ai/dsh` npm 的同日 `0.1.1-rc.1` 06:49:18.639Z、`0.1.1-rc.2` 12:42:19.422Z；支持事件同家族，不按制品数重复算。只评影像输入/文件引用互通，不追安全补丁可操作细节。
- Moonshot：Kimi Platform Blog HTML 可见 24 个日期，最新 2025-11-07，使用其 [当前研究/发布目录](https://www.kimi.com/blog/)补充；[Kimi-K3 Releases](https://github.com/MoonshotAI/Kimi-K3/releases)没有 release 条目；[CLI Release](https://github.com/MoonshotAI/kimi-cli/releases)首页时间越过 2026-08，p2 回到 2026-05。只核技术发版线索，不扩全组织仓库。
- 混元：动态 Research 已有明确访问停止；不复访、不改道。本次无 08-21 原始可复核目录，原滚动窗的观察不能替代欠缺。
- Z.ai：官方 [Research](https://www.zhipuai.cn/zh/research) 当前目录出现 08-14/17、08-26/27；[API 发版列表](https://docs.z.ai/release-notes/new-released) 08-18 到 08-26；只检查日期跨过 08-21 的段与官方组织可见日期，不扫全部仓库。
- Seed：[论文目录](https://seed.bytedance.com/en/public_papers)当次 p1 的 08-26、08-18、08-12 越过目标日；Research 首页同时核公开技术博客可见列表，组织只作具名制品佐证。
- ERNIE：[Research](https://ernie.baidu.com/research/)技术目录的日期从 11-05 跳到 05-09，[公开 ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)比赛范围内未见本日技术 release，中文 Blog 与 Research 路由看可见内容。
- MiniMax：[英博客](https://www.minimax.io/blog)及[中文博客](https://www.minimax.cn/blog)，英文技术日期从 10-19 到 08-13、07-31；Agent 入口重定向至 [Code 技术目录](https://code.minimax.io/docs/techblog)，单列其可见案例限制。不是所有商业新闻或组织仓库的回溯。

本文件的过程记录不表示整日验收。

## 精确记录：唯一 v1 提交与可见登记

下面逐条验的是 abs 的 v1 submission history 和 DataCite exact DOI 的 `relationships.client.data.id`、`state`、`registered`。BJT 08-21 候选按上文联合推断；前六行只隔离，不认可公告日。同一 DOI 的现行题名、题摘与元数据最近更新不代替 v1，尤其 19269、19492、20054、20317。08-21 官方 [cs.CL 历史 catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-21)定点读取返回 HTTP 400：“Catchup only allowed for past 90 days”；再次请求不会使资料更完整。

```tsv
arxiv_suffix	v1_submitted_original	doi_registered	registrant	state
19202	Mon, 8 Jun 2026 02:47:35 UTC	2026-08-21T01:45:18.000Z	arxiv.content	findable
19203	Wed, 10 Jun 2026 16:36:01 UTC	2026-08-21T01:45:20.000Z	arxiv.content	findable
19204	Wed, 10 Jun 2026 17:41:30 UTC	2026-08-21T01:45:21.000Z	arxiv.content	findable
19207	Fri, 12 Jun 2026 01:20:40 UTC	2026-08-21T01:45:26.000Z	arxiv.content	findable
19208	Fri, 12 Jun 2026 02:49:01 UTC	2026-08-21T01:45:28.000Z	arxiv.content	findable
19269	Tue, 18 Aug 2026 14:32:50 UTC	2026-08-21T01:47:08.000Z	arxiv.content	findable
19388	Wed, 19 Aug 2026 19:06:43 UTC	2026-08-21T01:50:23.000Z	arxiv.content	findable
19475	Wed, 19 Aug 2026 22:17:31 UTC	2026-08-21T01:52:45.000Z	arxiv.content	findable
19492	Wed, 19 Aug 2026 23:04:53 UTC	2026-08-21T01:53:13.000Z	arxiv.content	findable
19553	Thu, 20 Aug 2026 01:40:32 UTC	2026-08-21T01:54:55.000Z	arxiv.content	findable
19574	Thu, 20 Aug 2026 02:28:25 UTC	2026-08-21T01:55:29.000Z	arxiv.content	findable
19598	Thu, 20 Aug 2026 03:35:07 UTC	2026-08-21T01:56:09.000Z	arxiv.content	findable
19652	Thu, 20 Aug 2026 05:41:23 UTC	2026-08-21T01:57:36.000Z	arxiv.content	findable
19669	Thu, 20 Aug 2026 06:04:28 UTC	2026-08-21T01:58:04.000Z	arxiv.content	findable
19701	Thu, 20 Aug 2026 06:50:23 UTC	2026-08-21T01:58:58.000Z	arxiv.content	findable
19739	Thu, 20 Aug 2026 07:37:45 UTC	2026-08-21T02:00:03.000Z	arxiv.content	findable
19748	Thu, 20 Aug 2026 07:49:21 UTC	2026-08-21T02:00:18.000Z	arxiv.content	findable
19800	Thu, 20 Aug 2026 08:55:05 UTC	2026-08-21T02:01:48.000Z	arxiv.content	findable
19803	Thu, 20 Aug 2026 08:58:27 UTC	2026-08-21T02:01:53.000Z	arxiv.content	findable
19842	Thu, 20 Aug 2026 09:43:47 UTC	2026-08-21T02:03:03.000Z	arxiv.content	findable
19891	Thu, 20 Aug 2026 10:58:45 UTC	2026-08-21T02:04:26.000Z	arxiv.content	findable
19920	Thu, 20 Aug 2026 11:37:04 UTC	2026-08-21T02:05:17.000Z	arxiv.content	findable
19936	Thu, 20 Aug 2026 11:54:39 UTC	2026-08-21T02:05:45.000Z	arxiv.content	findable
20009	Thu, 20 Aug 2026 13:24:13 UTC	2026-08-21T02:07:52.000Z	arxiv.content	findable
20047	Thu, 20 Aug 2026 13:48:12 UTC	2026-08-21T02:09:01.000Z	arxiv.content	findable
20054	Thu, 20 Aug 2026 13:51:45 UTC	2026-08-21T02:09:14.000Z	arxiv.content	findable
20061	Thu, 20 Aug 2026 13:57:43 UTC	2026-08-21T02:09:25.000Z	arxiv.content	findable
20065	Thu, 20 Aug 2026 13:59:57 UTC	2026-08-21T02:09:33.000Z	arxiv.content	findable
20114	Thu, 20 Aug 2026 14:44:11 UTC	2026-08-21T02:10:59.000Z	arxiv.content	findable
20123	Thu, 20 Aug 2026 14:52:17 UTC	2026-08-21T02:11:15.000Z	arxiv.content	findable
20208	Thu, 20 Aug 2026 16:07:56 UTC	2026-08-21T02:13:46.000Z	arxiv.content	findable
20210	Thu, 20 Aug 2026 16:09:43 UTC	2026-08-21T02:13:50.000Z	arxiv.content	findable
20281	Thu, 20 Aug 2026 17:14:24 UTC	2026-08-21T02:16:01.000Z	arxiv.content	findable
20317	Thu, 20 Aug 2026 17:54:48 UTC	2026-08-21T02:17:07.000Z	arxiv.content	findable
```

日期受阻的六个原件，按拟核的最小主张保留：19202 是澄清/检索决策的信息增益与成本；19203 是 head-wise 可选上下文尺度而非实测 kernel 加速；19204 是 late-interaction winner 的 ranking-aware 低位宽；19207 是视觉场景系统约束与原任务答对的联合评分；19208 是无关文本对视觉决策 margin 的 affine 偏移；19269 v1 是评价结论只在声明过的语义合同集合中稳定。只保留作为潜在日期恢复项；当前不计候选，不进入 Books，不用于论证补窗无漏。可接受替代是含这些精确 v1 身份及公告日期的官方缓存/邮件，或能消掉跨自然日区间的权威原字段。

## 源入口补到的停点

- Qwen：按站点 [公开英文](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)与[中文](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)目录参数各读首屏 41，无分页字段；按 `extra.date` 两语种的八月日期都是 08-03 和 08-26。另用稳定 [v0.21.14](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.14)核基线（发布字段 2026-08-19T02:46:42Z，未列 #9153/#9331），v0.21.15 GitHub `datetime=2026-08-20T17:38:51Z`，即 08-21 BJT。固定代码 [historyMapping](https://raw.githubusercontent.com/QwenLM/qwen-code/v0.21.15/packages/cli/src/ui/utils/historyMapping.ts) 将 fast marker 从压缩截断边界排除，与 CI fresh-only 共同区分 README 文案与实际制品。
- Meta：Research 主页面能读，[Publications](https://ai.meta.com/research/publications/)响应仅有 “Sorry, this content isn't available right now”；[Blog p1](https://ai.meta.com/blog/)、[p2](https://ai.meta.com/blog/?page=2)、[p3](https://ai.meta.com/blog/?page=3)可浏览。具名 Muse Spark 1.1 是 07-09，Muse Image / Video 文章呈现 07-07；未把 p1–p3 没读到 08-21 标成 Publications 无遗漏。
- Kimi CLI Releases p1 的精确时间跨过 2026-09-01T16:53:29Z 到 2026-07-16T10:23:29Z，无目标日公开 release；p2 继续到 05 月。可见目录结论不是任何仓库代码变动都不存在。
- MiMo：官方 [Paper/Blog](https://mimo.xiaomi.com/)首屏和页面加载的路线索引；在主页尚未显示日期的异步内容中，核具名技术正文 MiMo Code 06-10、TileRT 06-08（文内补记 06-23）、v2.5 Inference 05-30、v2.6 Tool Call Repetition 09-27；v2.6 材料博客属于 AI for Science。Paper 索引能列标题，但部分独立路由不返回可核对的文章日期，不能据此关闭无遗漏；专查原正文日期或目标时段官方索引可恢复。
- MiniMax：Code [公开技术目录原文](https://code.minimax.io/docs/techblog.md)日期最早 09-19，晚于目标日；旧 Agent 动态目录若有未迁移历史，不从新目录倒推覆盖。公开英中 Research/Blog 仍有日期段跨过本窗。
- 本日只定点查触发相关的论文制品：AWS [keys_values](https://github.com/awslabs/keys_values)和 Castorini [cmass](https://github.com/castorini/cmass) / [数据制品元数据](https://huggingface.co/api/datasets/castorini/cmass)。[数据制品历史](https://huggingface.co/api/datasets/castorini/cmass/commits/main)已有 `2026-08-18T15:41:10.000Z` 的提交，此记录不能证明当时对外可见，更不能挪作技术正文首公开；现行扩展制品不替代 v1 评估。未重扫所属组织或周源。本窗未定位到其他所列按需来源的独立会议批次、标准/RFC 或改系统机制的新发行；不将未知写成已对全站核零。

作者逐项写入 31 家族，28 个 arXiv 及 3 个版本/接口事件。资格核查与证据深度见日报各项。首、二、三批拟入及代表排除已经过 /root 准入校准；终审尚未签，未写 Books。
