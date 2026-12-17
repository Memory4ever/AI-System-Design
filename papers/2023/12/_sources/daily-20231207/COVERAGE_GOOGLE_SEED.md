# 2023-12-07 Daily：Google 与 Seed 独立覆盖复核

复核者：Codex `01a25b22-1b90-7ee0-b169-d41976d98a09`，非日报作者。只核 BJT 2023-12-06（UTC `[12-05 16:00, 12-06 16:00)`）。不代 §6，不写 Books，不恢复任何暂停来源。

## Google：窗内存档读到目录壳，未取得原始列表载荷

- [Google Research 原入口精确 CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs&matchType=exact&from=20231204&to=20231208&output=json&filter=statuscode:200) HTTP 200，列 12-04 16:24:08Z、12-05 21:40:17Z 两个捕获；[窗内回放](https://web.archive.org/web/20231205214017id_/https://research.google/pubs/)以 curl 实取 HTTP 200，gzip 解包 75,032 字节，原题为 *Publications – Google Research*。原 HTML 是 Angular 目录壳，不含实际论文记录，由 `publicationsJsonPath` 指向[这个确切的原列表 JSON](https://research.google/static/data/publications-2d23be3b24bb0195f0960e95a99ba52bcf1d2b7e3e1301aaa95088b02e3c2976.json)。原 URL 直连 404；对同哈希路径的 exact CDX（11-15～12-31）HTTP 200，只列 [12-01 05:02:50Z](https://web.archive.org/web/20231201050250id_/https://research.google/static/data/publications-2d23be3b24bb0195f0960e95a99ba52bcf1d2b7e3e1301aaa95088b02e3c2976.json) 与 [12-08 18:30:26Z](https://web.archive.org/web/20231208183026id_/https://research.google/static/data/publications-2d23be3b24bb0195f0960e95a99ba52bcf1d2b7e3e1301aaa95088b02e3c2976.json)，两份直接重放和按目录壳时刻请求均实返 429。旧 `ai.google/research/pubs`、`www.deepmind.com/research` 的近窗 exact CDX 200 空只限两个路径；现行目录提供年级标签，不回填到日。
- **Concordia 不进入本窗。** [DeepMind 具名记录](https://deepmind.google/research/publications/64717/)的目录日标不是确版公开时刻；[当前链接的 arXiv v1](https://arxiv.org/abs/2312.03664v1)到 12-06 18:33:50Z 才提交，晚于窗界，[DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2312.03664)为 12-07 02:29:23Z；两份本窗实际 CS 榜均无该 ID。当前仓库或提交时钟不证明当时可取。从 [作者定点账](FOLLOWUP.md#机构恢复尝试) 保留 Gemini 同期 PDF 和 AlphaCode 2，TPU v5p 只保名字级公告，规格在下一窗；不拿这些已知项替整日 Research 目录。
- **§2/§5 建议：受阻但可作为本窗终态保留。** 已读的具名原件权限不变。仅在取得可读的确切日期目录载荷（前后邻项还需核公开时钟）、同等同期目录，或能独立定时的 Concordia 等官方稿/制品时重开对应项；目录壳和 CDX 索引不支撑新增候选、Books 或全覆盖。

## Seed：现行目录仅部分可读，PixelLM 已有独立早发反证

- [官方 2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)固定 `article_type=1,count=20,page_token=0,order_desc=true`，带 `x-tt-locale: US` 实返 HTTP 200，`total=12,has_more=false`，但只有 **11 个**实体；按北京时间读日期，ID 52 / Vista-LLaMA 为 12-12，ID 51 / PixelLM 为 12-04，中间无返回的 12-06 实体。CN 同请求为 200，`total=12`，没有 `sub_article_list`。US/CN 的 `article_type=2` 均 200、`total=0` 且无记录数组，只是现 API 的输出，不证明 2023 博客无发布。[现行 Research 页面](https://seed.bytedance.com/en/research)可读近年 Blog/Publication，不是同期目录；`/en/research/` 的近窗 exact CDX 实返 200 空（无尾斜线试得 503），`/en/public_papers` exact 503。
- **PixelLM 去重与确版证据各自保留。** 复用 [非作者精确回执](CALIBRATION_PIXEL_DIVERSIFY_VAQUITA.md)的两笔 12-05 公网 PushEvent 和固定 README：窗前同核心机制已可见；当前 Seed 的 12-04 日期附在后更新条目，不能推出那天已公开同版正文。12-06 的实榜和 v1 新增定量对照另有原件，限已支持的评价差额，不能把窗前机制或机构覆盖重算。
- **§2/§5 建议：受阻但可作为本窗终态保留。** 不据 API 缺实体/Blog 空值推零，不据后更新目录、未恢复项外推 Books 或覆盖。取得可信的缺失实体与 2023 同期可读 Research/Blog、原始可定日发布，或带可靠时钟的 PixelLM 更早完整同核心稿/可比评价时，只重开对应来源或差额。

## 旁证：OpenAI 已能定位目录，但未读正文

[Research 近窗 exact CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2F&matchType=exact&from=20231204&to=20231208&output=json&filter=statuscode:200)这次返回 200；窗内捕获 UTC 12-05 20:29:04、20:57:04、21:01:47。直达原 URL 的定点回放是 429 或 TLS 失败，未读记录，所以可补充原「CDX 超时」的恢复入口，不能把官方 RSS 与 CDX 索引合并成全 Research 已检查。
