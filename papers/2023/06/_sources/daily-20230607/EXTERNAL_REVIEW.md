# 2023-06-07 Daily：外部原件独立补查

复核者：Dalton（非作者）。只处理[当前 §5「外部材料」](../../07/README.md#5-缺口与下一步)，目标北京 2023-06-06，UTC `[2023-06-05T16:00:00Z, 2023-06-06T16:00:00Z)`。不签候选、Books 或整日；不重开 VC1.5K、已查过的 Meta 宽档或暂停腾讯。

## AutoScratch：确版相同，首公开日仍不能归窗

- 实取 [06-06 09:21:38Z 的旧会议 PDF](https://web.archive.org/web/20230606092138id_/https://proceedings.mlsys.org/paper_files/paper/2023/file/627b5f83ffa130fb33cb03dafb47a630-Paper-mlsys2023.pdf)及[现行正式会议 PDF](https://proceedings.mlsys.org/paper_files/paper/2023/file/9d32b9324a89001520ae456b9e5ec73b-Paper-mlsys2023.pdf)。两份均为 18 页、571,192 字节，SHA-256 同为 `b897c68d18b3c192357709fd7a33418cdd25c490d548ecd657ea3eff96ed8cf0`；两条哈希 URL 不是两篇论文或两个制品版本。独立 CDX 从 2022-10-01 查到本窗末，旧 PDF 精确键唯一 200 是上述捕获，**只给正式版本公开的最晚界**。
- 旧 HTML 的 `citation_publication_date=2023-03-18`、PDF 自带 `creationDate=2023-05-04T00:30:28Z`、议程的 06-06 20:40Z 分别是引文元数据、制稿时钟与展示安排，互不补成发布日。新增定位到 [OpenReview 具名记录 nzGs6A3s4d](https://openreview.net/forum?id=nzGs6A3s4d)：网页实返验证页，公开 notes API 的 v1/v2 具名或 forum 查询均 HTTP 403；它和精确 PDF 的当窗及此前 CDX 均无可用 200。不能用聚合器的年份或搜索结果的发布时间。
- **保留条件：** 只在取得 OpenReview 能证明同件 PDF 当时确已公开的记录及字段（公开时间与可见权限，非单独的提交时间）、会议方论文级发布记录，或能界定该确版公开时段的前后原件时，重开 AutoScratch 的日期；不拿已知 PDF 的最晚界或 Tutel 的事件填补，不收候选或 Books。

## Talkie：补到平台日期，不是技术公开

[Google Play 原始发行页](https://play.google.com/store/apps/details?id=com.weaver.app.prod&hl=en_US)绑定包 `com.weaver.app.prod` 与发行方 SUBSUP。直接解析页面内的 `ds:5[1][2][10]`，日期字段为 `Jun 16, 2023`，同行历元为 `1686920142.275`（06-16 12:55:42.275Z／北京 20:55:42.275），与页面当前版另一更新时钟分开。这是 **Android 商店记录，窗外**，不证明所有平台首发或当天的模型机制。Apple 原 App ID `6450140383` 的公开 lookup 在 US/CA/SG/JP/AU/GB 均未返回 app 实体；不把空结果当历史未发布，也不混入另一 app。发行人披露仅给 2023-06 的产品/商业化节点。可把 Android 产品日期从未知项中移除；若有本窗可定日的 MiniMax 作者技术稿、模型卡或对应制品，再核其实际贡献。

## 其余历史目录：没有恢复覆盖，不再重扫

| 位置 | 新的原件或验证与恢复边界 |
| --- | --- |
| Seed 第 12 个实体 | 重解析[作者账本的历史响应](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)的保存原件：`total=12`，11 个同序 ID，`has_more=false`，空 token。现行同参数官方 US 目录 11 个同序 ID、`total=11`，CN 返回 0；两者都已到尾。没有可请求的下一页，也不以语言切片证明历史无第十二条。只在出现含该实体的旧分页或可定位它的官方记录时定点恢复，再判断首公开日。 |
| Google / DeepMind | 另查旧 `www.research.google.com/pubs/`、已知 Publications JSON 精确资源键、两代 DeepMind Publications 目录的本窗 CDX，均为有效空但不证明逐日无论文。复用已定界 VC1.5K 的排除；本窗可裁日的历史索引或有实际差额的作者原件才重开，不重翻 NLP/perception。 |
| Meta / FAIR | 只补查迁移后 Publications 根、旧 FAIR Publications 次页精确键，均无本窗 200；不重复已完成的 75 条打开/定日。继续保留同期可分页目录或具日新作者原件的恢复点，不把宽档样本当覆盖。 |
| 智谱 / 百度 | 对原来已查路线之外的 `www.zhipuai.cn/research` 与旧文心入口 `wenxin.baidu.com/wenxin/` 做同窗精确 CDX，均有效空；不把主站迁移和后续家族日期反推当日无事件。要具日官方技术目录、公告或确版原件。 |
| DeepSeek / Moonshot | DeepSeek 官方根、Moonshot 旧公司主页与 Kimi 旧域根同窗精确 CDX 均有效空。精确日期/项目定点搜索未找到当窗作者技术公告；公司成立、融资或更晚的产品节点不是本日研究事件。只在有具日期的旧目录或具体作者制品时重开。 |

以上是外部补查回执，不授正面候选、Books 或无遗漏结论。建议主稿维护者只同步 AutoScratch 的确版同一性暨可见上界、Talkie 的 Android 产品日期与仍缺的技术原件；本轮未改主稿、Books、共享状态，也未关闭原报告的其它独核待办。
