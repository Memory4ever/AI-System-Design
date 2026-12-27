# 2023-03-05 Daily：当窗查询和排除

北京时间来源窗 2023-03-04，UTC 半开 `[2023-03-03T16:00Z, 2023-03-04T16:00Z)`。仅 Daily；未运行 Catchup、Weekly 或已验收日期。

## arXiv

- [历史官方发布规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)：本窗仍是 EST，周五/周六无例行发布，上一场是美东周四 20:00（北京 03-03 09:00），下一场是美东周日 20:00（北京 03-06 09:00），均不在窗口。日历不能推定每篇首发。
- 本窗 [CS 精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&output=json&filter=statuscode%3A200&from=20230303160000&to=20230304155959)实返空；Availability API 当日三个探针均定位于 03-05 16:29:18Z 或 17:57:27Z。实际打开 [03-05 16:29:18Z 原榜](https://web.archive.org/web/20230305162918id_/https://arxiv.org/list/cs/new)是早先批次 `announced Fri, 3 Mar 23`，校验 SHA-256 `2ac0e926b68f5de672fb23ea2bc37bffceccfa61f5426a0c4020b2f077520a58`；本次重取失败，复核本任务已恢复的原字节，未继承其它日报的选择结果。New/Cross/Replace 从 #1/#310/#364，到 #598。原榜捕获晚于目标窗，不称窗内逐项扫描。全 CS 与 cs.CL 精确 CDX 实返空，继续核实近邻实际原榜和登记。
- [DataCite 单页](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-03T16%3A00%3A00Z+TO+2023-03-04T15%3A59%3A59.999Z%5D&page%5Bsize%5D=100&page%5Bnumber%5D=1)实返 `total=0`。登记是补限；只以日历和实际原榜论例行状态，非例行存在具名线索再核。

## 机构来源

- OpenAI 官方 News RSS 中 1,492 个带发戳项目全部裁本窗为零。Anthropic 指向 03-09 Research 旧索引（捕获不在本窗，回放 TLS 失败）以及署 03-14 的 Claude 具名原页；不能替出本窗的已知公开事件清单。
- Google 原始 Blogger Atom 只有 `2023-03-03T10:20:00.000-08:00` 的[作者博客](https://research.google/blog/performer-mpc-navigation-via-real-time-on-robot-transformers/)，北京时间 03-04 02:20。正文的 Performer 表示→学习控制代价→MPC 与 [2022 年 v1](https://arxiv.org/abs/2209.10780v1)同家族，有普通移动机器人局部任务证据，但没有本博文首次发布的额外实现或新对照，不作新候选。近邻定位 Pubs 为 03-06 03:37:20Z、DeepMind 旧 Blog 为 03-12 05:38:03Z，均不落本窗。Pubs 普通回放 TLS 失败；www 旧路径同窗 CDX 空，裸域重取 TLS 失败。
- Meta：[Newsroom 单条原文](https://about.fb.com/news/2023/03/using-facebook-groups-to-support-black-women-and-wellness/)标 UTC 03-03 19:00:41（北京 03-04 03:00），是社群支持与健康说明，没有本项目模型或系统增量。FAIR [03-04 08:49:25Z 捕获目录](https://web.archive.org/web/20230304084925/https://research.facebook.com/publications/)精确 CDX 显示一项 200 目录索引，但实际两种回放及 page/1 路径 TLS 不通；需要原目录正文或有窗内发布证明的具名稿，而非捕获索引。
- Qwen、Kimi、MiMo 的目标项目沿革见日报原发/披露；现 DeepSeek 仓及 MiniMax 中文/英文入口未恢复同期研究题录，不把现仓成立时间判定为最早研究。
- Seed 现可访问的英语 papers 2023 切片 11 条；最早题录标签 02-20、下一条 05-25，因此当窗未出现标签。该标签口径不作论文发布依据。Z.ai、ERNIE 当窗 GitHub 响应 403 限额，不尝试绕过。腾讯混元未启动。限制只在对应行定点重开，未当已覆盖。

## 独立复核补正

- [实际 FAIR 原回放](https://web.archive.org/web/20230304084925id_/https://research.facebook.com/publications/)后续由非作者取得，替代上面“此轮 TLS 未取到首屏”的作者停点。校验 `Memento-Datetime: Sat, 04 Mar 2023 08:49:25 GMT`，十卡标签从 03-15 到 06-17，不据出版标签改任何实际首公开。[分页回放](https://web.archive.org/web/20230304084925id_/https://research.facebook.com/publications/page/1/?s)实际 302 到 02-06，未取本窗下一页。§2/5 保留定点恢复条件。
- Performer-MPC 的[博文](https://research.google/blog/performer-mpc-navigation-via-real-time-on-robot-transformers/)还单说模型前向约 1ms，原料[论文 v1 Table 1 / App. B](https://arxiv.org/html/2209.10780v1#A2)已有同型号约 8.3ms 单次 MPC 迭代的不同测量口径。博文未提供足以验证新配置/新对照的证据，不把两个数字当同一时段，也不称原博文每句逐字早有。
