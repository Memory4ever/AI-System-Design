# 2025-03-16 Daily 独立复核

复核者：独立复核 Codex（本日非作者）

## 窗口与日期边界

- 北京 2025-03-15 周六自然日对应 UTC `[03-14 16:00, 03-15 16:00)`、美东 `[03-14 周五 12:00, 03-15 周六 12:00)`（EDT）。独立核 [arXiv 正式公告时程](https://info.arxiv.org/help/availability.html#announcement-schedule)：常规公开从周日至周四，含新稿、交叉与替换。前一周四和后一周日 20:00 EDT 分别为北京 03-14 08:00 与 03-17 08:00；本窗无常规公告。未用 Catchup、未扫两侧榜。以 [ClassDiffusion](https://arxiv.org/abs/2405.17532) 与 [MEDA](https://arxiv.org/abs/2502.17599) 的具体版本历史抽查日期边界：前者 v3 的 03-14 UTC 是提交且官方 Seed 卡另为北京 03-14，后者 v2 的 03-13 UTC 也是提交，均不能拿字段填成 03-15 公开事件。不据时程否定外站首发。
- [百度署名发布](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)原文以 `Mar 16, 2025, 04:36 ET` 标记此次 4.5/X1 发布，即北京 03-16 16:36。[百度千帆的中文官件](https://developer.baidu.com/article/detail.html?id=3427721)页面另标 03-16 09:51，同日称正式发布、上线千帆；03-14 的[接入指南](https://developer.baidu.com/article/detail.html?id=3427714)是另一事件，不能用它给本窗虚构正式发布。保留 03-16 的下窗归属，不把任一通稿时分当全球首发时分，也不把 06-30 公开权重回填给 3 月。
- [vLLM 团队 01-27 Alpha](https://vllm.ai/blog/2025-01-27-v1-alpha-release)仍需显式启用；[v0.7.3 官版](https://github.com/vllm-project/vllm/releases/tag/v0.7.3)是 02-20 界外。正式 [v0.8.0](https://github.com/vllm-project/vllm/releases/tag/v0.8.0)才声明支持配置默认 V1：页面原始 `datetime=2025-03-18T17:52:20Z`（美东 03-18、北京 03-19 01:52:20）。[同版 PyPI 原对象](https://pypi.org/pypi/vllm/0.8.0/json)最早 wheel 上传 `2025-03-18T22:22:25.922758Z`（北京 03-19 06:22）；[版本索引](https://pypi.org/pypi/vllm/json)按 artifact 上传时钟核 03-01 至 03-22 UTC 只见 0.8.0、0.8.1（均窗外）。界限只涉及该具名功能和正式版本，不等全部合并、分支与 nightly 的零活动。

## 来源原件与更正

| 切片 | 独立复核与限制 |
| --- | --- |
| OpenAI Research 与 News | 从 [03-16 历史 Research](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)的 241,025 bytes 实页提取 9 个可见卡链接/日期；首 03-10 CoT 监测，末 01-31，同窗无卡。以 XML 解析 [官方 News RSS](https://openai.com/news/rss.xml)两份本地原件，各 1,434 个有 `pubDate` 的条目，逐条转 `Asia/Shanghai`，同窗皆零。前邻 [诉讼声明](https://openai.com/index/court-rejects-elon)原字段 `Fri, 14 Mar 2025 09:00:00 GMT` → 北京 03-14 17:00；后邻 [Business 更新](https://openai.com/business/learn/new-in-chatgpt-for-work-march-updates-2025)原字段 `Tue, 18 Mar 2025 00:00:00 GMT` → 北京 03-18 08:00。与作者更正后的字段一致，两条分别是公司声明与产品更新，均非当窗材料。 |
| Anthropic | 实读 Research、News、Engineering 三份解包原件。Research 近窗 `publishedOn=03-13T16:00Z`；较后 News 两侧最近 `03-13T16:24Z`、`03-19T17:00Z`；Engineering 的窗内抓取可定位 2025 发布字段最晚为 01-06。只给各快照可见范围，资产、路由字段及抓取时刻不等新发布，Engineering 早档不证明余下时段。 |
| Google / Meta | 实读 [Google Research 月表](https://research.google/blog/2025/03/) 03-06/03-18 相邻，DeepMind Publications 两份历史切片逐查 `<time>`，后档主卡至 03-11、精选 03-12，预填 04 月不提前赋权。Meta 03-18 历史 Blog 实页的近边 03-12（卡片与标题区有重复日标），次近窗的 03-06/03-05 不计作本窗。未把 Blog 或精选首页叫全量机构目录。 |
| Qwen、DeepSeek、Moonshot、Seed | 实读 Qwen 官 Blog 第 3 页的 UTC+8 03-06/03-24 邻卡；DeepSeek API 的 `date-2025-01-20` 与 `date-2025-03-24` 相邻；Kimi Blog 的 03-03 Muon 与 04-07 价格通知相邻，仓建档不是 release。Seed 原件的 `1741881600000` ClassDiffusion（北京 03-14）与 `1742140800000` FlexWorld（北京 03-17）夹窗。不从这些切片外推全仓旧分支。 |
| 历史保留和暂停 | 对照存档实际落地，智谱 Research 近邻是 2026-06；百度中文技术 Blog 是 2025-06-30；MiniMax 英文 Research 是 2026-06，News 已读切片不替代技术目录。小米现行开源大事记与首代官仓是 04 月的具名事件边界，不作全机构覆盖。智谱、百度、MiniMax 缺失的历史目录只由本日协调者取得可夹窗官目录或当窗具名原件后定点重开；混元未访问，只有用户可恢复。不用于正面证据、Books 或无遗漏断言。 |

## 整日结论

结论：通过

窗内常规 arXiv 公告为零，按日源切片与具名样本未发现应补的确定候选。独立复核覆盖官件日期、历史原件与限制、具名发布和近窗排除，不是全网普查。0 候选，无 Books 改动或写后任务；百度 03-16 正式事件仅按下窗路由。限定边界和重开条件见上，保留外部缺口，不把它们计为零命中。
