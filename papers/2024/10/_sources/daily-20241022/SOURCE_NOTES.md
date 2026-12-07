# 2024-10-22 来源和停止依据

观察窗为北京时间 2024-10-21 自然日，UTC `[2024-10-20T16:00Z, 2024-10-21T16:00Z)`。在两日交界附近只核命中的具名身份；官方可读目录的相邻日期用于夹取范围。检索不覆盖其他日的所有来源。

## arXiv 原榜

- [CDX 原索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20241020&to=20241022&output=json&filter=statuscode:200&filter=mimetype:text/html)中当窗 68 条，按两档正文指纹分。最早 8 条 UTC 00:02:23 至 01:47:26仍显示 Friday 18 October（571 New、67 Cross、321 Replacement），不是周一内容；后 60 条索引 UTC 02:02:40 至 15:47:25 属另一指纹。上界这份 [15:47:25Z 原公告](https://web.archive.org/web/20241021154725id_/https://arxiv.org/list/cs/new) 解压实测 2,380,299 Bytes，SHA-256 `16a9bb40d6a91e375e9e03c3898869f33f17a800dd6b7106328c3e72d1733979`，标题 Monday, 21 October 2024，414 New + 62 Cross + 331 Replacement，807 唯一 ID，三段全表。CDX 摘要只支持分组，正文实际标题和编号来自回放，不为首小时更新时间填造时点。
- [00:02:23Z 相邻回放](https://web.archive.org/web/20241021000223id_/https://arxiv.org/list/cs/new)实得 2,831,943 Bytes，SHA-256 `5dba8f802d03f7ac39ae0258e52a7249dc8a54adf7d54c213007d8983093c377`。独立并行 08:17:43 回放 429 当即停止，不替代两个已成功原件。八个分榜历史 `cs.AI/CL/LG/CV/DC/AR/RO/stat.ML` CDX 定点未命中，使用聚合原榜中的主／交叉类别和标题题摘作有界主题检查。未查纯领域列表；不从 807 推出互联网上所有论文。
- 主题按训练和偏好、模型结构／状态、推理内核和调度、多模态和生成、可验证良性工具/记忆、基础模型评估和误差归因展开；邻近 IR/RO/OS 按主题，会议或 Weekly 源没有扩圈。抽取并人工比对相同 ID 的角色和关键题摘；查有信号的精确 v1、修订与实际撤回。原榜中的 submitted 字段和 UTC 周一实际观察不是同一口径。
- 辅助 [官方 OAI](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-10-21&until=2024-10-21&set=cs)返回 440 当前记录、无续页，只用于定点核身份和版本；DataCite 三个注册时间页超时，日期型部分页可读。既已取原榜，不用补充集合改写 New/Cross/Replacement 或作加总。本地检索文件只为运行暂存，判断、入口和可复查位置在本页和版本侧记。

## 具名及机构的停点

- Google 官方 Vertex 10-18 405B GA 已当日报告，当前日期夹于 10-18/10-22；Meta 作者新的研究机制同在 10-18，媒体和社区一般应用按范围排除。MovieGenBench 同一回执沿上窗实际精确 tag/树，当前列表日期不能再计。
- Seed [2024 type 1 首段](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)提供 total 52，[type 2](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)提供 43；两组都读了 page_token=0/20/40，末段明确无 next，保当窗可见主题范围，不将稿件后台整数日期自动视为公开版本。
- [智谱 CogVideo #434](https://github.com/zai-org/CogVideo/pull/434)的 main 合入仅 README/链接措辞同族搬运，和现有 CogVideo 数值机制分开；GLM-4 定点 main 日期没有独立的实质工件。Moonshot、MiniMax、Baidu 主站索引仅覆盖可读历史，不证所有早期渠道完备。
- IBM 当日公告回放、当时 GitHub PDF 提交和模型配置的职责分别为公开日期、实际机制、公开工件技术约束。固定 PDF `0d71b1b386c9ec6d4cebe012b5b8d64e777ebe9d`（1,295,386 Bytes，SHA-256 `4ef0bd41eba1687e2f2104e4128356cfe2365bf6c49912cfa1d82e407683e6a1`），[官方变更历史](https://github.com/ibm-granite/granite-3.0-language-models/commits/main/paper.pdf)有 11 月后续改稿。从 [当前 IBM Article 页面](https://www.ibm.com/new/announcements/ibm-granite-3-0-open-state-of-the-art-enterprise-models)看到的现存较晚日期字段不挪用作当日证据。枚举 API 返回 403 后停止；上述普通原件已分别并行取得，未重试拒绝的 API。
- 官网和博客可读范围内无条件地把所有日期词视为可用会混淆原发与目录；每家实际 URL/终止位置在[日报 §2](../../22/README.md#2-来源覆盖)。本日没有发起 OpenReview 访问，并保腾讯混元全源已暂停。
