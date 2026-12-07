# 2025-07-22 来源和尾批非作者复核

复核者：主会话（非日报作者）。仅 2025-07-21 北京时间。已签候选证据见[另页](INDEPENDENT_EVIDENCE_20261123.md)。发现四条可继续的漏项，本回执不签整日完成。

## 原榜与外源独立实取

- [官方日榜回放](https://web.archive.org/web/20250721114742id_/https://arxiv.org/list/cs/new)：实际取回 1,938,869 bytes，标题 `Monday, 21 July 2025`，363 New、42 Cross、250 Replacement，共 655 个不重 ID，尾项 `2507.13310`。SHA-256 `98b6adb6eb557f914bea88690d94ac3b7f632f15f8cdf8dbacb27ba708b73855`。与作者相符；不是一个应逐篇阅读的分母。
- Seed 此次实取其官方英文 API 的[论文首页](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=0)、[第二页](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=20)和[Blog 首页](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=2&count=20&order_desc=true&page_token=0)，使用站点正常请求头 `x-tt-locale: US`。依次 18、20、18 行，均 HTTP 200；论文夹点 07-24、07-21、07-10，博客夹点 07-22／07-15。已恢复该可见目录，不把它当全部作者项目索引。
- 论文 ID 297 的 GR-3 卡 `ArticleMeta.PublishDate=1753027200000`，是 07-21 00:00 BJT 的日期字段；唯一非空文档链接为 `https://arxiv.org/pdf/2507.15493`，不是带版本的独立 Seed 正文。该字段早过 [v1 提交 07-21 10:54:13 UTC](https://arxiv.org/abs/2507.15493v1)，更早于作者正式 Blog 与实际日榜 07-22 BJT。只能记作网站索引的早期日期线索，未证当时官网已可读该稿，不因此在本窗入候选、改其他日日期或重复收。只有具名的原始定日快照含同核可读正文，才重新核首公开归属。

## 实际抽样与新增后批

- New #238（InTraVisTo）读完整题摘，加入展示而非已分离验证的机制；预测内部语义或定位因果不能由 Sankey 图或层中间读出证明。Cross #371 是特定领域图像分析，Cross #400 的资源分配对象是量子网络而非模型服务；前者明确范围外按标题关闭，后者读完整摘要，不因 scheduler 同名纳入。抽查到 Cross 的两个范围外例子不等于本栏全量研究。
- Replacement 定点核 #506 GOC v2 Table 3：FORA 50% 的 FID 6.857→3.907、墙钟 1.789→1.824 秒，实际支持作者保留“质量收益并非零时间代价”，不把新 FLOPs 列当新实验。#483 EOC v3 与 #550 FireQ v3 均有原文代码链接；代码链接添加本身不证明当日制品已可得或改变机制。作者旧版对比及访问状态按[来源收尾](SOURCE_TERMINAL.md#arxiv-后批与强信号)复用；未将本次定点复读写成重审整个版本。
- 四个此前未进入候选处置但有具体长期问题的完整题摘：New #153 [KiC](https://arxiv.org/abs/2507.13666v1) 的代表答案和升级决定受多答案一致性约束，要核重复采样账与同价格基线；#196 [THEATER](https://arxiv.org/abs/2507.13758v1) 的主观与客观评审反转是防御测量线索，仅核评价分母，不采操作细节；#274 [DiViD](https://arxiv.org/abs/2507.13934v1) 的静态全局／动态帧 token 分责需核交换及泄漏测量；#279 [Generalist Forecasting](https://arxiv.org/abs/2507.13942v1) 的冻结 backbone、潜在预测与任务读出提供同模型对照窗口，不足以认定行动因果或长程规划。四项达到后批准入；已有作业只需追本批身份、必要证据、Books 决定及非作者复核，不扩大标准审阅范围。

本次没有重开任何访问拒绝、验证或用户停查项。共同局限不阻断其余来源；但四项实际可继续的工作明确阻断本日终验，不能以历史缺片代替。
