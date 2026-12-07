# 08-30 · 机构原件、公开事件与下一处

仅 2025-08-29 北京自然日（UTC 08-28 16:00 到 08-29 16:00 前）。[本窗 arXiv 原榜](CALIBRATION.md)和首批另见；本页是作者实际采证，未签独立准入或日级。零次访问混元，不查周频、不用 Catchup。

## 具名可能贡献

**OpenAI Realtime GA：提交独立校准。** [公开产品与 API 公告](https://openai.com/index/introducing-gpt-realtime/)及[官方直播列表](https://openai.com/live/)均明示 2025-08-28；[Research Index 20250831102221 回放](https://web.archive.org/web/20250831102221id_/https://openai.com/research/index/)的原对象是无时区 `publicationDate=2025-08-28T10:00`，不能自行补时区。以[OpenAI 官方同名发布直播](https://www.youtube.com/watch?v=nfBbmtMJhX0)中原始 `startTimestamp=2025-08-28T16:52:41+00:00`、`endTimestamp=2025-08-28T17:18:28+00:00` 与 `ownerChannelName=OpenAI` 证同一公开介绍活动在 08-29 00:52:41–01:18:28 BJT；VOD 的 `publishDate=2025-08-28T10:29:51-07:00` 是不同字段。正常可读的[社区直播帖原 JSON](https://community.openai.com/t/1355020.json)先于窗开在 08-28 15:27:02Z，以预告和视频占位为主，不把预告时刻当直播或权重/API 放行时刻。[发布帖原 JSON](https://community.openai.com/t/1355039.json)首帖为 17:57:38Z，作者字段不标站点 staff，不作为官方定时依据。

仅提出 **GA 解释和公开直播披露**，不是首次 Voice API 或证明文章本身首公在某分钟；[2024 Beta 原公告](https://openai.com/index/introducing-the-realtime-api/)已经有实时 speech-to-speech 与函数调用。较窄的新增发布接口是公开说明的远程 MCP、图像输入、SIP 电话接入及 session 配置面，不说明模型内部位置或任意连接安全。如果独立通过，只核接口身份、授权边界、旧机制与新公开 capability 的差额；保留下游受限数据/行为验收，不展开连接部署。公开页中的厂商基准非在线 SLO，无权当生产质量证据。

**ERNIE 日期误判防护。** `develop` 的 UTC 范围查询显示 08-29 07:52:17Z [commit 464faac](https://github.com/PaddlePaddle/ERNIE/commit/464faac9b46bdf41ba1e2bebffa41c1a1bf9c545)。实际 diff 删除数据采样器未消费的模板参数，和仅定义未调用的局部转写 helper；另一变量删除是重复初始化中的一处，不能写成采样标志被移除。四文件静态差分不证明训练轨迹逐值等价。[官方 commit→PR 关系](https://api.github.com/repos/PaddlePaddle/ERNIE/commits/464faac9b46bdf41ba1e2bebffa41c1a1bf9c545/pulls)实得 #1203 的 `merged_at=2025-09-01T12:49:23Z`；后续配置支持的 PR 名称不能回算至单个旧 commit 著录日期。独立 PR JSON 路径返回一次 403，停止，不据缺失的 PR 开放时间声称没有更早对外。现有差分不立本窗独立技术增量；仅在有公开时间的同日具体改变原机制的内容时重开。

## 日频实际切片

| 来源 | 实际取得、范围及限制 |
| --- | --- |
| OpenAI | 上述历史 Index 实取 260,466 bytes，SHA-256 `95e2492c963e0396fda519ba2275d950647e8228f004fbc42533dba54c05722e`；Research Index 的回放不是本窗精确时间，所见近条与六月/更近活动不代历史分页。[API changelog](https://developers.openai.com/api/docs/changelog#august-2025)日期签与 GA 档为同核。 |
| Anthropic | [08-29 07:31:49Z Research](https://web.archive.org/web/20250829073149id_/https://www.anthropic.com/research) 实取 292,052 bytes、SHA-256 `bda8fcc8131fbf86dba94b2bb2e1b156b3e339d9844222858a3002002ef02aa2`；Research 首批对象所见最近是 08-27T00:09Z 教育报告，随后 08-15。路由故障虽发生 08-29，[公开事后报告](https://www.anthropic.com/research/a-postmortem-of-three-recent-issues)标 09-17，不倒填。仍需日期报告和档案后窗可见性，不能以单快照推无条目。 |
| Google/DeepMind | [Google Research 月档](https://research.google/blog/2025/08/)本月最近 08-27；[Publications 08-29 04:40:59Z](https://web.archive.org/web/20250829044059id_/https://research.google/pubs/) 实取 267,605 bytes（`c681bf31690c8e405bc74b5097593e3bf5de2e98e6baf9f200312ceae91dcb86`），只见无逐日排序的首屏。[DeepMind 09-01 01:55:51Z](https://web.archive.org/web/20250901015551id_/https://deepmind.google/discover/blog/) 实取 244,961 bytes（`f21844e5760b559ebef72975a43eca3df2b2e0d04578ca60f9363680f8cd04ae`），该页近条 08-26；Blog 不替论文流。 |
| Meta | [Engineering 窗口公开 API](https://engineering.fb.com/wp-json/wp/v2/posts?after=2025-08-28T16%3A00%3A00Z&before=2025-08-29T15%3A59%3A59Z&per_page=20&_fields=id%2Cdate_gmt%2Ctitle%2Clink)实际响应 `[]`，只证该站此查询；本日 FAIR 目录切片仍待。 |
| Qwen／DeepSeek／Kimi | [官方旧 Qwen Blog](https://qwenlm.github.io/blog/) 08-19 图像编辑与后段 09-23；[DeepSeek API](https://api-docs.deepseek.com/updates/)与正式研究新闻所见 08-21 V3.1 / 09-22 更新；[Kimi 平台 Blog](https://platform.kimi.com/blog)当窗前后具名 08-22 与 09-05。对 Qwen-Image、DeepSeek-V3、Kimi-K2 的默认分支 [GitHub commits API](https://docs.github.com/en/rest/commits/commits#list-commits)使用上述 UTC 过滤、首面 30 条，各实取空。只证具名日期切片及默认分支，不代其它公开产品与技术流。 |
| Z.ai／MiMo | 同 UTC 窗口查 GLM-4.5、MiMo-VL 默认分支，各首面为空；不是各自研究目录或其它制品的发布否定。还需读取两机构 Research 的当窗可用部分。 |
| Seed | 正式“年＝2025”[Papers](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=0)及[Blog](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=2&count=20&order_desc=true&page_token=0)，请求含 `x-tt-locale: US`，第一面各实取 18 条。Papers 边界 09-01／08-13 BJT，Blog 09-09／08-21；两面按已见降序夹窗即停。Seed-OSS 官方仓具名默认分支窗口为空，不扩至领域或其它仓。 |
| ERNIE | [官方研究目录](https://ernie.baidu.com/research/)08-14／09-12 为邻接；上节的单 commit 和真实合并分开。 |
| MiniMax | [English News page 5](https://www.minimax.io/api/news?page=5&locale=en)及[page 6](https://www.minimax.io/api/news?page=6&locale=en)实取各六条，各条日期均是接口字段。第 5 页的 09-17 16:00Z／08-21 16:00Z 两条夹住目标窗，第 6 页最新亦为 08-21 16:00Z，因此停在这两个分页，不外推新闻端以外的历史研究。MiniMax-M1 具名默认分支当窗为空，不代中文 Blog 或 Agent 目录。 |
| 腾讯混元 | 用户停查，0 次访问及替代，不授覆盖。 |

## 续核：机构的窗后原件与实际可见范围

- **Anthropic。** [8 月 30 日 20:15:12Z 的 Research 官方原页回放](https://web.archive.org/web/20250830201512id_/https://www.anthropic.com/research)实取解压后 292,052 bytes，SHA-256 `e4b4e010ba10ffaaeff820e622b4426f376e49d3764a28f91b504dac94044e77`；并非同一快照。实见对象的 `publishedOn` 仍为 08-27 00:09Z 教育报告、08-15 16:52Z 和 08-01 12:38Z，未见本窗新的题名，窗前与窗后快照夹核公开 Research 首屏。另已独立排除 09-17 事后报告，不从事件发生日倒填。
- **OpenAI。** 历史 [Index 回放](https://web.archive.org/web/20250831102221id_/https://openai.com/research/index/)复取解压后 SHA-256 与上次相同，已配对最近的 Aug 27 与 Aug 28 GA 事件。当前 [Publication](https://openai.com/research/index/publication/)和 [Release](https://openai.com/research/index/release/)实际首屏已在 2026 年 9–11 月，不能代 2025 过滤入口；当前历史页面仍有普通可定点余项，不预签完整分页。
- **Meta / DeepSeek。** FAIR [Publications 第 7 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=7)的日期组 08-22 Deep Think with Confidence 到 09-02 Jointly Reinforcing Diversity and Quality，和 [Engineering 窗口](https://engineering.fb.com/wp-json/wp/v2/posts?after=2025-08-28T16%3A00%3A00Z&before=2025-08-29T15%3A59%3A59Z&per_page=20&_fields=id%2Cdate_gmt%2Ctitle%2Clink)的空命中分开。DeepSeek [Research Index](https://www.deepseek.com/en/news/)研究序列 05-14 V3 硬件反思／10-21 OCR 夹窗，产品新闻 08-21／09-22 另核，不以这几个入口替代所有代码仓。
- **Google。** Web Archive 可得的 [Publications](https://web.archive.org/web/20250829044059id_/https://research.google/pubs/)仍是窗中早段所见原页，当前 [年筛选 URL](https://research.google/pubs/?year=2025)虽返回 200，HTML 仍报告 `data-max-pages=797` 和通用分页，没有目标日期题名集合。补检原域精确日期未恢复正式题目；不能把 Google Blog 净结果或当前过滤器可见性代正式 Pubs。需要官方作者制品的可证日期或者可逐日题名列表，只定点重开 Pubs，不跑 797 页。
- **智谱。** [官方 Research](https://www.zhipuai.cn/zh/research)现在可见 15 卡，首屏最早 12-09，仍有「查看更多」；[官方发布说明](https://docs.z.ai/release-notes/new-released)读到 09-30，仓查询仍空。截至窗口的网页档案可得最近是 [2026-06-28 回放](https://web.archive.org/web/20260628180638id_/https://www.zhipuai.cn/zh/research)，实际解压 SHA-256 `dc3eaaecf136fcd5312a2144994aa51575e3b84b6e2479699f019cf372f83e68`，没有当窗条目和日列表。须继续核「查看更多」是否有实际 2025 年分页，不能把网页迁移当零。
- **MiMo / MiniMax。** [MiMo 官方 Paper](https://mimo.xiaomi.com/#paper)实得八卡，06-04 与 09-19 是所见相邻；[12-17 官网回放](https://web.archive.org/web/20251217122112id_/https://mimo.xiaomi.com/)实得仅 V2-Flash 落地内容，今 [Blog 根](https://mimo.xiaomi.com/blog)同样只给 12-16 项目，需再核 Blog 归档。MiniMax [中文技术 Blog](https://www.minimaxi.com/blog)重定向到 minimax.cn，当前具日期卡片中只见 01-15／10-27／12-23 三个 2025 日期；[Agent Tech](https://agent.minimax.io/docs/techblog)重定向到当前 Code Research，未见 2025 日期，最近可得回放是 2026-07，不能当历史净结果。英文 News 仍为早先已读的原件；官方中英 Blog 与 Agent 旧路径的明确缺片分别保留，不将目录未恢复解释成没有工作。

## 日频目录停止点

- **OpenAI：** 另实取 [Publication 08-15](https://web.archive.org/web/20250815020139id_/https://openai.com/research/index/publication/)（39,002 bytes）和 [Release 09-10](https://web.archive.org/web/20250910181618id_/https://openai.com/research/index/release/)（46,854 bytes）的官方原页。Publication 是窗前，最近当天可见卡为 08-07；Release 同页 08-28 Realtime 和 08-07 夹住旧发布，正文日期不补时区。窗后的 08-31 合并 Index 已取值、另验实际直播。可检查范围以这些正式入口及具名事件为止；须有 08-29 附近的正式 Publication 分页或新的具名原件才扩大查漏。
- **智谱：** 顺「查看更多」口径实取 [第 2 页](https://www.zhipuai.cn/zh/research?page=2) 和 [第 3 页](https://www.zhipuai.cn/zh/research?page=3)，均 HTTP 200，服务端初始对象均 `hasMore=false`，最早均到 12-07；第 3 页不再推进历史下界。此前查询与官方公告的可见部分保留；仍需 08-29 具名论文、目录或精确旧制品才重开，不用页面现有分页代 08 月覆盖。
- **MiMo：** [Blog index](https://mimo.xiaomi.com/blog/index)只回根路径，最早存档入口和现可读旧 Blog 指向 12 月 V2-Flash；Paper 八卡和具名仓可检查，未恢复更早 Blog 技术流。接受必要的目标日技术帖原件或历史 Blog 目录，而非当前页面的未带日标卡。
- **MiniMax：** 英文 [海螺首尾帧产品公布](https://www.minimax.io/news/minimax-hailuo-02-start-end-frames-feature-is-now-live)页面为 08-28，同一产品的中文技术/新闻卡另为 08-29；[可得历史英文原件](https://web.archive.org/web/20250905234135id_/https://www.minimax.io/news/minimax-hailuo-02-start-end-frames-feature-is-now-live)已到 09-05，页面 JSON-LD 时间同回放抓取秒，不能用作 08 月真实上线时标。只宣告首尾/单末帧产品选择，未公布新条件单元的机制、训练或受控评估；按贡献不入选，不为已排除的产品功能追精确归属。Agent Tech 旧档与中文技术切片各自缺，须目标日的正式旧目录或可读具名技术正文重开。

已校准头尾项而未签句子级验收；不能凭本附页标日报完成。
