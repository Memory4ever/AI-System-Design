# 2023-03-06 Daily：当窗查询和排除

北京时间来源窗 2023-03-05，UTC 半开 `[2023-03-04T16:00Z, 2023-03-05T16:00Z)`。仅 Daily；未运行 Catchup、Weekly 或已验收日期。

## arXiv

- [历史官方发布规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)：本窗仍是 EST，周五/周六无例行发布，上一场是美东周四 20:00（北京 03-03 09:00），下一场是美东周日 20:00（北京 03-06 09:00），均不在窗口。日历不能推定每篇首发。
- 本窗 [CS 精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&output=json&filter=statuscode%3A200&from=20230304160000&to=20230305155959)实返空；Availability API 当日三个探针均定位于 03-05 16:29:18Z 或 17:57:27Z。实际打开 [03-05 16:29:18Z 原榜](https://web.archive.org/web/20230305162918id_/https://arxiv.org/list/cs/new)是早先批次 `announced Fri, 3 Mar 23`，校验 SHA-256 `2ac0e926b68f5de672fb23ea2bc37bffceccfa61f5426a0c4020b2f077520a58`；本次重取失败，复核本任务已恢复的原字节，未继承其它日报的选择结果。New/Cross/Replace 从 #1/#310/#364，到 #598。原榜捕获晚于目标窗，不称窗内逐项扫描。全 CS 同窗 CDX 实返空；cs.AI 补检 TLS 失败，另由实际近邻原榜与历史日历验证例行状态。
- [DataCite 单页](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-04T16%3A00%3A00Z+TO+2023-03-05T15%3A59%3A59.999Z%5D&page%5Bsize%5D=100&page%5Bnumber%5D=1)实返 `total=0`。登记是补限；只以日历和实际原榜论例行状态，非例行存在具名线索再核。

## 机构来源

- OpenAI 官方 News RSS 中 1,492 个带发戳项目全部裁本窗为零。Anthropic 指向 03-09 Research 旧索引（捕获不在本窗，回放 TLS 失败）以及署 03-14 的 Claude 具名原页；不能替出本窗的已知公开事件清单。
- Google 原始 Atom 单页当窗 0；没有把外窗博文重列为本日结果。Pubs 与 DeepMind 公共档的精确 CDX TLS 失败，近邻 Availability 实际 JSON 超时。没有用邻窗页面补齐本文目录。
- Meta：Newsroom 原件 `[]`；FAIR 精确 CDX TLS 错误，近邻 API 200 外包 JSON 内是明确 5 秒超时，非成功目录。
- Qwen、Kimi、MiMo 的目标项目沿革见日报原发/披露；现 DeepSeek 仓及 MiniMax 中文/英文入口未恢复同期研究题录，不把现仓成立时间判定为最早研究。
- Seed 现可访问的英语 papers 2023 切片 11 条；最早题录标签 02-20、下一条 05-25，因此当窗未出现标签。该标签口径不作论文发布依据。Z.ai、ERNIE 当窗 GitHub 响应 403 限额，不尝试绕过。腾讯混元未启动。限制只在对应行定点重开，未当已覆盖。

非作者重取：cs.AI 和 FAIR 精确窗口 CDX 均实返空，替代上面的作者 TLS 停点；FAIR 随后的近邻定位为 UTC 03-05 17:08:45（北京 03-06），Google Pubs 为 UTC 03-06 03:37:20，均在窗外，DeepMind 近邻仍超时。来源缺口和候选结论未变，见[日级独立回执](FINAL_INDEPENDENT.md)。
