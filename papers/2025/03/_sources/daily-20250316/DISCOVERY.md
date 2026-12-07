# Discovery — Daily 2025-03-16

只检查北京时间 2025-03-15 自然日（UTC `[03-14 16:00, 03-15 16:00)`）。没用 Catchup、相邻日报的候选或历史 Weekly。

## 公告时钟与具名停止

- [arXiv 正式公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)：当周美东已经是 EDT。窗口为美东周五 12:00 至周六 12:00，前一常规公告周四 20:00 即北京 03-14 08:00，后一周日 20:00 即北京 03-17 08:00。目标日并无 New、Cross 或 Replacement 常规公告档，提交日不当公开日。不扫两侧档，不否定论文可能经别处首发。
- [百度署名正式通稿](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)原标 03-16 04:36 ET，折算北京 03-16 16:36。只定时此次 ERNIE 4.5/X1 发布事件，不宣称原稿首发；交 03-17 日报的 03-16 窗，未进入本日。
- 具名 vLLM V1 技术回顾线索：原团队的 [V1 Alpha](https://vllm.ai/blog/2025-01-27-v1-alpha-release)是 01-27；[正式 v0.8.0](https://github.com/vllm-project/vllm/releases/tag/v0.8.0)为 03-18 美东；[PyPI 同版元数据](https://pypi.org/pypi/vllm/0.8.0/json) 的可公开下载包上传不早于 03-18 22:22 UTC。没有把转述、合并目标日期或另一侧版本当 03-15 正式发布。仅核 V1 和 0.8.0，不扫周频工程仓。

## 机构入口与实际停止位置

| 来源 | 已读范围与反例 |
| --- | --- |
| OpenAI | [03-16 13:02:41 UTC 的 Research 历史原件](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)解包实页约 241 KB，有 9 张日期卡，首日标 03-10、末 01-31。另解析[官方 News RSS](https://openai.com/news/rss.xml) 1,434 个有日期条目，最近两侧 `pubDate` 是 03-14 09:00 GMT 的组织声明、03-18 00:00 GMT 的 Business（北京分别 17:00 和 08:00）；没有目标窗条目。抓取日期、资源更新都不是研究发布。 |
| Anthropic | [03-14 Research](https://web.archive.org/web/20250314092355id_/https://www.anthropic.com/research)实页 343,893 bytes，近窗记录发布字段为 03-13 16:00 UTC；[04-04 News](https://web.archive.org/web/20250404231652id_/https://www.anthropic.com/news)实页 578,080 bytes，邻近发布字段 03-13 16:24 UTC 与 03-19 17:00 UTC；[03-15 Engineering](https://web.archive.org/web/20250315011023id_/https://www.anthropic.com/engineering)实页 230,412 bytes，其可定位发布字段无 03-15。抓取在窗内的 Engineering 不负责随后时段。News 的 03-17 路由资源时间不当研究证据。 |
| Google AI | [Google Research 3 月 Blog](https://research.google/blog/2025/03/) 03-06 与 03-18 是完整月份列表中的相邻日期；DeepMind Publications [前档](https://web.archive.org/web/20250311202506id_/https://deepmind.google/research/publications/)与[后档](https://web.archive.org/web/20250321002611id_/https://deepmind.google/research/publications/)原件约 121 KB，检查两张首页近窗实际 `time`，后档近边只有 03-11 主列表卡、03-12 精选，预填 04 月的卡没有提前挪日；不把首页切片当索引全量。 |
| Meta | [03-18 08:38:54 UTC 的官方 Blog 历史页](https://web.archive.org/web/20250318083854id_/https://ai.meta.com/blog/)实际 188,210 bytes，首个近窗日标 03-12（同卡两处），下见 03-06、03-05；限可恢复当期 Blog。 |
| Qwen | [官 Blog 第 3 页](https://qwenlm.github.io/blog/page/3/)走至分页页脚，03-06 QwQ 与 03-24 Qwen2.5-VL 卡在窗两侧，未发现 03-15 卡；检索见非官方微调版本，不按 Qwen 发布准入。 |
| DeepSeek | [官方 API 更新](https://api-docs.deepseek.com/updates/#date-2025-03-24)从 03-24 反读到 01-20，同区没有 03-15 变动。只对服务可见发布负责，不据此证明所有论文/仓库分支皆无。 |
| Moonshot | [官 Blog](https://platform.kimi.com/blog)可读列表 03-03 Muon 与 04-07 价格通知相邻；[组织仓元数据](https://api.github.com/orgs/MoonshotAI/repos?per_page=100&sort=created&direction=asc)一页实际 44 条，02-22 Moonlight 与 04-09 Kimi-VL 之间无建档。不把仓建档等同发布，不外推旧仓的每次修改。 |
| 腾讯混元 | 用户暂停，未访问。只有用户恢复才重开。 |
| Z.ai | [近邻 Research 恢复](https://web.archive.org/web/20260628180638id_/https://www.zhipuai.cn/zh/research)只到 2026；[机构 About](https://www.zhipuai.cn/en/about)为月级；[官仓 API](https://api.github.com/orgs/zai-org/repos?per_page=100&sort=created&direction=asc)53 条，2025 旧档 01-16 ComplexFuncBench 到 06-28 GLM-V 未见中间新建仓，仍非历史论文索引。仅由带时间的官件或可夹窗目录定点重开。 |
| Seed | [04-27 历史 Research](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research)解包 160,890 bytes，原字段 `1741881600000`（北京 03-14，ClassDiffusion）、`1742140800000`（北京 03-17）夹窗，不外推未列条目。 |
| 百度 ERNIE | [中文技术博客就近原档](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)仅有 06-30 后界（实际 10,727 bytes），[正式同仓 release 列表](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100)只有 06-30 01:15:24 UTC 的 ernie-4.5。上述 03-16 厂商通稿是另一已定时事件，不将后来的权重 release、仓活动代 03-15 技术目录。 |
| 小米 MiMo | [官方开源大事记](https://tech.mi.com/opensource)将首代记于 04 月；[首代公开仓](https://api.github.com/repos/XiaomiMiMo/MiMo)对象 04-26 创建。仅限代表入口和具名对象，不将这些字段外推为全机构研究或精确模型首发。 |
| MiniMax | [2025 年 News 历史页](https://web.archive.org/web/20250514214446id_/https://www.minimax.io/news)所见六卡中最接近是 01 月 MiniMax-01、04-02 Speech-02；[中文目前可读目录](https://www.minimax.cn/blog)非历史该日全记录；[历史 Research 近档](https://web.archive.org/web/20260601015052id_/https://www.minimax.io/blog)跨年份且不可替代窗内列表。待窗内具名技术正文或带日期夹窗目录到达才补。 |

按本窗各入口的实际边界收束，筛不出可正式准入的确定候选。机构目录未恢复处不作零命中或全部覆盖断言。下一步：非作者复核来源、日期转换和空候选判定，再关闭整日。
