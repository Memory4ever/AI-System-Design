# 2023-03-26 Daily：来源物证与首批 0 候选

作者发现记录，不代签。窗口为北京时间 2023-03-25 00:00 至 03-26 00:00（右开），UTC 03-24 16:00 至 03-25 16:00。执行时间 2026-12-26 09:39～09:48 +08:00。

## 例行 arXiv 公告

- 精确长戳 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230324160000&to=20230325155959&output=json&filter=statuscode:200&fl=timestamp,length,original&limit=8)遇 TLS 后，用 [UTC 03-25 短戳 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230325&to=20230325&output=json&filter=statuscode:200&limit=6)成功定位 6 个同 digest 的首段回放记录，停止于 01:03:08Z；该索引只用于定位，不作公告内容。
- 通过可用性原件选取[窗首附近 03-24 16:27:36Z](https://web.archive.org/web/20230324162736id_/https://arxiv.org/list/cs/new)和[窗内 03-25 03:58:38Z](https://web.archive.org/web/20230325035838id_/https://arxiv.org/list/cs/new)，均实际回放且正文 SHA-256 同为 `557036e9d1e4736eb04a896fcdf041bf9b19024cda6db46d3bd9674f13cfeb31`。正文公告头与 New/Cross-lists/Replacements 三标题均为 Fri 24 Mar 23。另实际读到[窗后 03-25 16:03:02Z](https://web.archive.org/web/20230325160302/https://arxiv.org/list/cs/new)的普通包装回放，三分段仍 Fri 24 Mar；不用它冒充窗内捕获或第三份同 SHA。没有逐条打开宽榜。
- [同期 arXiv 规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L1-L45)：本窗映为 EDT 周五 12:00 至周六 12:00，前次例行北京 03-24 08:00、后次北京 03-27 08:00，均窗外。仅筛例行事件。[精确 DOI 查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-24T16%3A00%3A00Z+TO+2023-03-25T15%3A59%3A59.999Z%5D&page%5Bsize%5D=100&page%5Bnumber%5D=1)原响应 0 条/0 页。DOI 登记不覆盖更版、其它首发或非例行公告。

## 机构切片与分层排除

- [OpenAI 同窗 Research](https://web.archive.org/web/20230325040643/https://openai.com/research)于 03-25 04:06:43Z 实际回放，专题卡非同期全部科研目录。官方 RSS 1492 项按完整 UTC 窗过滤 0；只关闭可见切片。
- Google [精确窗口 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-24T16%3A00%3A00Z&published-max=2023-03-25T16%3A00%3A00Z&max-results=50) 1 条，`published=2023-03-24T12:13:00.009-07:00`，为[用外眼照片检测临床指标](https://research.google/blog/detecting-novel-systemic-biomarkers-in-external-eye-photos/)；标题已明确是暂停的领域应用，不读方法，不将其视为 LLM 系统贡献。DeepMind Blog 近邻落 03-27；Pubs 另一路最接近 03-25 22:30:29Z，均在窗外，无当窗原日期题录。
- [Meta Newsroom 当窗返回](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-24T16:00:00&before=2023-03-25T15:59:59&per_page=100&_fields=link,date_gmt,title)空数组；FAIR Research 普通回放选到 03-25 22:19:45Z，窗外，不证明当窗论文发布零。Anthropic Research 最近捕获 03-26 17:45:30Z，不能代当窗题录。
- [ChatGLM-6B](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-03-24T16:00:00Z&until=2023-03-25T15:59:59Z&per_page=100) 和 [PaddlePaddle/ERNIE](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-24T16:00:00Z&until=2023-03-25T15:59:59Z&per_page=100) 的最初原件是 403；[非作者复核](FINAL_INDEPENDENT.md)实取 200，ERNIE 默认支为空，GLM 有 `ff260ff`、`963d564`、`023c46a`。第一条删演示链接，第二条修改拼写和模型路径，不改变长期机制；提交时间不等公开。Z.ai Research 仍无可读同期档，ERNIE 技术 Blog 近邻在 2025，不用仓切片替代。
- [ChatGLM PR #235 作者记录](https://api.github.com/repos/THUDM/ChatGLM-6B/pulls/235)和 [GH Archive 事件](https://data.gharchive.org/2023-03-25-11.json.gz)的公开 opened 事件为 UTC 03-25 11:07:22，头 `023c46a`、base `963d564`；PR 的 `created_at=2023-03-25T11:07:21Z`，`merged_at=2023-03-28T11:28:57Z`。当窗提案只是改 demo 的服务对象、请求参数和请求后回收调用；两个确版未测实际 cold start、配置匹配时延、显存高水位或请求并发。PyTorch 缓存回收不等活张量泄漏已修复，不作为新部署或状态管理；不入选、不改书，后续合并只保留去重身份。
- [Seed 2023 回填](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)检查分类 1–4，各成功 0 条且无下一页，只限现行回填，不外推语言/地区和全历史。
- Qwen 官发在 04-11、Moonshot 公司在 2023-04、MiMo 具名研究项目为 2025，只有这些来源路线不适用。DeepSeek 路线只定位到 02-01 域名近邻，不可靠建仓日否定资料；MiniMax 英/中文地址近邻 2026。腾讯混元未访问，按用户要求暂停。

没有观察到达到主线贡献和日期门槛的当窗事件；不是全部互联网零发布。若取得同期完整有日期目录或具名同版作者材料，按受影响来源事件重开。
