# 2023-02-20 Daily：实际来源与排除

窗口：北京时间 2023-02-19 全天，等价 UTC `[2023-02-18T16:00Z, 2023-02-19T16:00Z)`。按当前规范检查每日来源；不运行 Weekly，不用 Catchup，不借外日候选充数。

## arXiv

- [同期规则的历史版本](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)支持 EST 周末无例行公告；本窗不包含纽约当地日—四 20:00 的任何一场。精确窗 [CS 原榜 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&output=json&filter=statuscode%3A200&from=20230218160000&to=20230219155959) 无捕获；这不单独证明零。
- 已读 [后邻实际原榜](https://web.archive.org/web/20230220213801/https://arxiv.org/list/cs/new)：页头写 Thu 16→Fri 17 收件、Mon 20 Feb 批次，New/Cross/Replace 从 #1/#212/#261，止于 #445。只检查页头、事件分段和与本窗机构索引交叉的 MultiAct Replace #381。按同期名义日程该批次在北京 02-20；回放抓取时间已属北京 02-21，不能用抓取时间替公告日。
- [DataCite 单页](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-18T16%3A00%3A00Z+TO+2023-02-19T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)实际 total=0；不据这个字段推断所有公开事件，尤其不把收录和版本更新当公告。

## 机构来源

- OpenAI [官方 News RSS](https://openai.com/news/rss.xml)实际 1,492 项，逐发布时间裁当窗 0。Anthropic Research 旧路径同窗 CDX 无件，原研究文章 [Moral Self-Correction](https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models) 02-15 排出，不以具名样本当覆盖。
- Google Atom 原返 0。Google Pubs 精确 CDX 空、邻近检索超时。 [DeepMind 旧 Blog](https://web.archive.org/web/20230216145333/https://www.deepmind.com/blog)可读但早于本窗，实际看到 XLand 式交互 Agent 等旧文章，缺能覆盖本窗的索引。公开旧路径 CDX 本窗无命中。
- Meta Newsroom 的次日截点请求实返 `[]`。[同窗 FAIR Publications 首页](https://web.archive.org/web/20230219073807/https://research.facebook.com/publications/)则有内容；按真实页面标题/摘要筛选后定点核日期，未完整覆盖分页。其 Load More 回放实际重定向 [02-06](https://web.archive.org/web/20230206115215/https://research.facebook.com/publications/page/1/?s)，不能当同期下一页。Avatars Grow Legs 的 [01-25 机构原件](https://web.archive.org/web/20230125064738/https://research.facebook.com/publications/avatars-grow-legs-generating-smooth-human-motion-from-sparse-tracking-inputs-with-diffusion-model/)、Carbon Explorer 的 [01-30 在线出版](https://api.crossref.org/works/10.1145/3575693.3575754)、Rearrangement 的 [01-25 登记上界](https://api.datacite.org/dois/10.48550/arxiv.2301.09854)、MultiAct 的 [2022 v1](https://arxiv.org/abs/2212.05897v1)及后邻榜 Replace #381 均不支持当窗新事件。Action Dynamics Task Graphs [同一 v1](https://arxiv.org/abs/2302.05330v1) [登记上界](https://api.datacite.org/dois/10.48550/arxiv.2302.05330)早至 02-13 01:53:04Z，FAQ/目录收录不视作新原发。XAIR [后出的原稿](https://arxiv.org/abs/2303.16292v1)及 [ACM 登记](https://api.crossref.org/works/10.1145/3544548.3581500)均不裁本窗，机构此稿页面仅回放到 03-02 及之后；留存精确缺口，不判断机制可采用。
- 具名通义千问及 MiMo 分别见日报发布与披露链接，均远晚于本窗；Kimi 公开项目组织 03-28 建立，不由此推断集团/前身。DeepSeek 现仓组织时间只作定位，缺同期来源。
- Seed [英语论文列表](https://seed.bytedance.com/en/public_papers)所用英语 2023 papers 返回 11 条，下一页止，最早 `PublishDate=1676822400000` 为北京时间 02-20 00:00，窗外；所指 [ByteTransformer](https://arxiv.org/abs/2210.03052v1)原稿在 2022 年，列表日期只表示目录口径。默认公开切片不证明其它未存历史材料。
- Z.ai、ERNIE 当前项目/博客可定位来源；按本窗查精确历史分支均事实 403，未继续突破平台限制。MiniMax 当前中文/英文 Blog 与项目入口非同期。腾讯混元按暂停未查询。缺项只在可获取具名同版原发、定窗可读题录/分页后定点重开；不作正面证据。
