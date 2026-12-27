# 2023-05-29 作者停点与复核交接

## arXiv 日窗

- 北京 05-28 对应 UTC `[2023-05-27T16:00:00Z, 2023-05-28T16:00:00Z)`。[历史公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)的纽约周日 20:00 要到北京 05-29 08:00；不因日历标签同为周日而移入本窗。
- [精确 CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230528&to=20230528&filter=statuscode%3A200&output=json&fl=timestamp,digest)命中 104 个捕获及三种 digest；实读 [00:07:32](https://web.archive.org/web/20230528000732id_/https://arxiv.org/list/cs/new)、[00:12:28](https://web.archive.org/web/20230528001228id_/https://arxiv.org/list/cs/new)、[15:48:21](https://web.archive.org/web/20230528154821id_/http://arxiv.org/list/cs/new) UTC 的实体，均 `announced Fri, 26 May 23`。读取真实 `/abs/` ID 和分区序列，三个数组相同；New/Cross/Replace 分别 414/62/284，唯一 ID 760，1–760/760 且每页上限 2000。原响应 SHA-256 顺次 `2b7e847912e92fb115ab888015b6fa87af1d6083c1c1cee96436e81267851b51`、`0fde89e8086657f1b11f7018b00b1fde7cdf3382bb97481313250ecc5745695f`、`15fa62663385dd3bc6c9920a86e57a16477a9a0c9e4231f725730e1b2d87f7fd`。
- [DataCite 定日查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-05-27T16%3A00%3A00Z%20TO%202023-05-28T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)协调缓存 `fetched_at=2026-12-25T09:18:52.576569+08:00`，`total=0`，第 1 页 `data=[]`。旁证限登记窗；旧榜未在本窗重做，CL/LG/DC/AI、CV/RO、AR/PL、OS/PF、IR/MA 的模型、系统、生成、工具与检索主题以实际本日公告材料为发现边界。

## ChatGLM 社区项目链接定点证据

- [官方主分支提交列表](https://github.com/zai-org/ChatGLM-6B/commits/main?since=2023-05-27&until=2023-05-29)实际两个 merge 的 `committedDate` 分别是 `2023-05-28T11:57:42.000+08:00` 和 `2023-05-28T11:57:00.000+08:00`。这些是仓记录，不冒充模型发布时间。逐项查父差分：[9c71c05b3bd4](https://github.com/zai-org/ChatGLM-6B/commit/9c71c05b3bd4)只在 `README.md` 新增 InferLLM 社区项目引用；[8a8cb0aed423](https://github.com/zai-org/ChatGLM-6B/commit/8a8cb0aed423)只在 `PROJECT.md` 替换 ChatSQL 仓链接，描述未变。无 ChatGLM 模型、依赖、实现或测量变更的证据。
- InferLLM 不能只因 README 链接而直接关闭真实技术更新：实读作者[当期主分支](https://github.com/MegEngine/InferLLM/commits/main/?since=2023-05-27&until=2023-05-29)可见 `166b02ad2fd6` 的 GCC/AVX 兼容修复在北京 05-29 `15:56:52`、`e11dfdedf711` 合并在北京 05-29 `16:49:45`，均窗外；[正式发布页](https://github.com/MegEngine/InferLLM/releases)无 release。仅本窗关闭「社区链接为新技术资质」的说法。兼容修复是另一候选日可选具名线索，不把日期挪到本次，也不生成其他报告以外的归属结论。

## 补充源边界

- 当窗 Google Atom 原 `totalResults=0`、无 `entry`。OpenAI RSS 最近的 05-25 和 05-31 所列公告不在本窗；Meta Newsroom 当期官方接口 `[]` 只限新闻索引。
- Anthropic [CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&from=20230527&to=20230610&filter=statuscode%3A200&output=json&fl=timestamp,digest)上下夹档 05-27 04:38:26 与 06-09 03:15:42 UTC；各实读原页，不只信相同 CDX digest。两响应 SHA-256 `9516fc19643cab7c89b31f36f51c1e4362023763dc998d724c999d3eaec9bf53`，最近两条是 05-24。可见页面范围不跨出 Research。
- 复读 [Seed API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)共享四份实体，`article_type=1|2`、`x-tt-locale=US|CN`。论文 US/CN、博客 US/CN 分别 11/0/0/0，`has_more=false`、`next_page_token=""` 均至终页。11 条 `ArticleMeta.PublishDate` 为毫秒 epoch，窗前 `1684944000000`（北京 05-25 00:00），窗后 `1686585600000`（北京 06-13 00:00），逐项换算没有北京 05-28。没有以 `UpdateTime` 代替日期，不从 API 年份过滤外推历史完整性。
- ERNIE 作者仓两日期页经 HTML 嵌入的 `commitGroups=[]` 确认无命中；当前默认 `release/v1.5` 和 `develop` 均看过，仍不能替原机构档。其余未恢复范围见日报 §2，可证明未依据的目录不写作零命中。

作者交接：本窗候选 0，无 Books PRE；日期、两个 merge、相邻 InferLLM 和档案缺口，已在[非作者回执](FINAL_INDEPENDENT.md)核对。
