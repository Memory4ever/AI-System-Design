# 2023-06-25 Daily：原件、实际停止及交接

北京时间 2023-06-24，自 UTC 06-23 16:00:00 至 06-24 16:00:00（右端不含）。不使用 Catchup，不访问暂停源，未用相邻日报的判断代收集。

## arXiv 原榜

[当窗 CS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230623160000&to=20230624155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest)返回 56 个有效捕获索引，3 个摘要组 6/46/4。各组独立取 [02:01:54Z](https://web.archive.org/web/20230624020154id_/https://arxiv.org/list/cs/new)、[02:06:31Z](https://web.archive.org/web/20230624020631id_/https://arxiv.org/list/cs/new)、[02:12:00Z](https://web.archive.org/web/20230624021200id_/https://arxiv.org/list/cs/new)，另实取 [11:36:02Z](https://web.archive.org/web/20230624113602id_/https://arxiv.org/list/cs/new)；末索引 15:38:45Z 的直接回放超时，不造页内容。所有读到的实际列表都标 Fri, 23 Jun 23。每个 `<dt>` 只取主 `Abstract` ID，分段是 230/57/152，顺序用 LF 连接而无尾 LF 的 SHA-256 为 `e4b369ca9a9c4783c591df59b56e831184da687f6dd4b593d88b1e8cde1f50a8`。窗后的 [06-26 04:51:47Z](https://web.archive.org/web/20230626045147id_/https://arxiv.org/list/cs/new)已是 Mon 26，新顺序及分段 180/45/135；不把它的捕获钟当公告时刻。窗前 06-23 UTC 12～16 点精确 CDX 空，仅是 archive 缺失。[历史安排](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)与窗内即 EDT 周五正午至周六正午一致；原始榜中的训练/架构、Attention/生成、多模态、并行/Serving/检索不是本窗新清单。

独核已新取 [09:34:47Z](https://web.archive.org/web/20230624093447id_/https://arxiv.org/list/cs/new)与此前超时的 [15:38:45Z](https://web.archive.org/web/20230624153845/https://arxiv.org/list/cs/new)真实回放，连同 11:36:02Z 覆盖三摘要组的末份；其主题录均为同一 439 个旧榜 ID，非新批。见[实取回执](INDEPENDENT_REVIEW.md#公告与来源)。

[DataCite 同窗 `registered` 版](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-23T16%3A00%3A00.000Z+TO+2023-06-24T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)实际 `data=[]`/`total=0`/`totalPages=0`，不代替原始公告或排除不创建 DOI 的修订；没有逐条处理 439 个旧榜身份。

## 机构与发布原件

- 同一 UTC CDX 窗以状态 200 和 160 上限查询：OpenAI Research、Anthropic Research、Google `/pubs/`、`www.deepmind.com/research/publications` 和 Seed `/en/public_papers` 精确键返回实际空；FAIR 根 4 次。其余 §2 指明的精确键初次未成功、重试仍 TLS/超时，不当作空。在不同端点再核官方提交、News/博客及点名项目，不以 HTTP 错误关闭已能执行的原件检查。
- OpenAI 使用[原 RSS](https://openai.com/news/rss.xml)获取的 1,481 个带时区 `pubDate` 本窗重滤为 0；相邻 06-13/28 预览分别为 API 更新、London。Anthropic [旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)取到 gzip，内部六月 06-13/29 日期；不把后建旧目录当同期 Research。Google [p1](https://research.google/blog/2023/06/)与[p2](https://research.google/blog/2023/06/?page=2) 12+4，06-24 名义日期无条；[HALP](https://research.google/blog/preference-learning-with-automated-feedback-for-cache-eviction/)标 06-23，核心是对视频 CDN 既有 NSDI 论文的工程介绍，不等模型 KV Cache 的运行证据。网页日期夹界不能证明无未保存资料。DeepMind 新闻页第 11 页见 06-20 RoboCat 与 07-11 AI governance 的具日相邻原件，全年论文全集不在本次覆盖。
- [FAIR 的 06-23 23:41:40Z](https://web.archive.org/web/20230623234140id_/https://research.facebook.com/)和[06-24 03:25:40Z](https://web.archive.org/web/20230624032540id_/https://research.facebook.com/)六张卡相同。主线相关的识别回绑 [2303.12741](https://arxiv.org/abs/2303.12741)、[2305.20041](https://arxiv.org/abs/2305.20041)、[2203.11027](https://arxiv.org/abs/2203.11027)、[2212.01747](https://arxiv.org/abs/2212.01747)、[2304.12301](https://arxiv.org/abs/2304.12301) 是早期作者稿；HDD 只是领域预测。原晚档连接超时而非零出版。
- GitHub 明定分支同窗过滤 `since=2023-06-23T16:00:00Z&until=2023-06-24T15:59:59Z`，实际 `.payload.commitsRefRoute.commitGroups=[]` 的九个来源为 Qwen、Qwen-VL、DeepSeek-Coder、MoonshotAI/.github、ChatGLM-6B、ChatGLM2-6B、PaddlePaddle/ERNIE、MiniMax-01 的 main 及 MoonshotAI 旧项目站 master。不能以默认分支空取代网站史档。Seed 年档用 [英语 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=10&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)的已取两页原 JSON 按本窗独立筛，10+1 项、末页空 token、博客类型无条，目录非首发证据。MiMo 正式财报只约束特定模型线；腾讯未访问。
- WebGLM [作者发布](https://github.com/THUDM/WebGLM#news)把 06-24 的 Bing 与 06-14 的论文/代码明确分开。精确 API diff 8 个文件，parent `3383eebbf8822ca94dde2e4f1354a6b9808244f1`。只复核适配器构造、接口字段、被导入的旧凭据检查与下游 dispatch 接口；未运行浏览或后台服务。原研究是否值得入书仍归原窗，影响本窗判断的是接口与依赖边界，非重新收录论文。

复核应分开检查唯一候选及其限制、14 源实际范围、挑选相邻榜和机构分层排除，取得必要结论后不继续遍历旧榜。
