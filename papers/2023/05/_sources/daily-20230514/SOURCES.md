# 2023-05-14 Daily 来源复查记录

北京窗口 2023-05-13（UTC `[2023-05-12T16:00:00Z, 2023-05-13T16:00:00Z)`）。这是来源归并证据，不是当日全部 Internet 发布清单。

## Google Research：官方原始 Atom，排除两项

[目标日期 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-12T16:00:00Z&published-max=2023-05-13T16:00:00Z&max-results=50) 解析到两项，无 `next`，两项都落窗。正文的美国发布日期与 Atom 字段同日，但时间换算后属于北京次日。

- [Enabling conversational interaction on mobile with LLMs](https://research.google/blog/enabling-conversational-interaction-on-mobile-with-llms/) 原 `published=2023-05-12T10:03:00.004-07:00`。正文展示 Android view hierarchy 串行化与少样例下的屏幕摘要、问答及语言到 UI 任务；[2209.08655 v1](https://arxiv.org/abs/2209.08655v1) 同家族早稿和 [ACM CHI 2023 原论文](https://doi.org/10.1145/3544548.3580895) 在此博文之前，核心技术及四类评价已公开。未见此博文宣布新的 UI 执行器、训练产物或正式 API，不当成首次公开或重要修订。
- [F-VLM](https://research.google/blog/f-vlm-open-vocabulary-object-detection-upon-frozen-vision-and-language-models/) 原 `published=2023-05-12T13:56:00.000-07:00`。正文所述冻结预训练 VLM、只学检测头再从类别 embedding 评分，是 [2209.15639 v1](https://arxiv.org/abs/2209.15639v1) 同家族；博文同时指向演示代码，定点核 [官方历史提交](https://github.com/google-research/google-research/commit/d7883f790ffe8f9ce52a0707f83917baeda5cb26)（`fvlm` 路径，committer `2023-04-28T11:48:59Z`，说明为 ICLR demo open-sourcing）。[路径 API](https://api.github.com/repos/google-research/google-research/commits?path=fvlm&until=2023-05-13T16:00:00Z&per_page=12) 所见是这一条提交史；committer 时间不等公众首次可访问，也不证明模型 checkpoint 发布日。05-13 博文未给出独立 tag、新接口或新机制；具体代码首发日保留为外部不确定，不因博文指向同一目录自动新收。取得可核公开日志/同期会议快照或可识别的同窗新确版时，只重开 artifact 事件。

上面两个条目只承载博客子入口。同期 Google Publications 与 DeepMind 独立研究目录未恢复日级原件，列本窗终态保留。

## OpenAI：候选事件去重但不是 RSS 零检索

保留的 News RSS 按 `pubDate` 转北京时间无匹配。另定点找到 [OpenAI 公开发布公告](https://x.com/OpenAI/status/1657128759659745280)，[平台 oEmbed](https://publish.twitter.com/oembed?url=https%3A%2F%2Ftwitter.com%2FOpenAI%2Fstatus%2F1657128759659745280) 回读账号 OpenAI、原 URL 与 alpha→beta、下一周向 Plus 扩大 rollout 的正文。展示原日为 May 12；用[平台公开标识时间编码](https://github.com/twitter-archive/snowflake/blob/snowflake-2010/src/main/scala/com/twitter/service/snowflake/IdWorker.scala#L25) 核帖 ID 为 `2023-05-12T21:00:58.923Z`（北京时间 05-13），只证明公告公开，不给每个账户补上线时刻。与 [3 月首篇 ChatGPT Plugins](https://openai.com/index/chatgpt-plugins/) 对照，报道的是已公开的 browsing+plugins 功能由 alpha 扩大 beta 范围与预计可用性；未披露新工具调用协议、安全机制、路由或可靠性对照。故保留产品事件但不入候选，不把已有机会改写成这个窗口首次公开。

## arXiv：周末日程、同期页面与元数据交叉核查

- [官方可用性日程](https://info.arxiv.org/help/availability.html) 对应北京周一至周五早间常规公告。目标为北京周六；没有正常对应的 EDT Fri 20:00 批次。共同核验的 2023 年历史假日表无 5 月调整。
- [精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230513010000&to=20230513155959&filter=statuscode:200&fl=timestamp,original&limit=6) 返回实际时刻，第一项 [20230513010902 原回放](https://web.archive.org/web/20230513010902id_/https://arxiv.org/list/cs/new) HTTP 200，New、Cross-lists、Replacements 三段实际仍标 `Fri, 12 May 23`，是上一批滞留页；不读作 05-13 清单，也不重读前一窗各篇。
- [DataCite 目标登记窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-05-12T16%3A00%3A00Z+TO+2023-05-13T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 缓存 `20230513.datacite.json.gz` 于 `2026-12-25T09:18:28.996216+08:00` 取得，1 页、0 条；只作辅证。正常公告为零不是从零登记推出来。若有具名版本与同期特殊通知，回到日程或发行原件核实，不把此处扩大成“周末不可能有任何外部首发”。

## Seed 与通义来源边界

- [Seed 官方 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)：复读四组共享原响应（`article_type=1|2`、请求头 `x-tt-locale: US|CN`）；论文/博客分别 US 11/0、CN 0/0，均 `has_more=false`、`next_page_token=""`。只按 11 项的 `ArticleMeta.PublishDate` 数值解成北京时间；本窗跨在最近两条 02-20（ID 22）与 05-25（ID 18）之间，未用 `UpdateTime`，不从现行年档推出没有未归档的同期事件。
- [通义 04-11 官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 给出当时已知产品，不能用 [Qwen 仓 `created_at`](https://api.github.com/repos/QwenLM/Qwen) 代替技术首发日期。本窗未恢复可裁 Qwen 技术文章；只凭现有可见入口不裁无遗漏。
