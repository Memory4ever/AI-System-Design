# 2023-03-05 Daily：日级独立复核

复核者：Sartre，未撰写 [03-05 日报](../../05/README.md) 或 [发现记录](DISCOVERY.md)。

结论：来源描述待修，暂未通过；零候选、无 Books 写入的实质判断成立。仅重查以下两处回填，不重扫全窗。

- **必须更新 FAIR §2/§5 与来源停点。** 作者初次探测仅得 CDX，独立重取 [FAIR 首页回放](https://web.archive.org/web/20230304084925id_/https://research.facebook.com/publications/) 已 HTTP 200，实际响应 `Memento-Datetime: Sat, 04 Mar 2023 08:49:25 GMT`。正文是 Meta Research / All Publications，原输出来自 `/tmp/asd-march-audit.k8XyquGa/fair-id`，SHA-256 `76a12e7c2aa40de64b61a00be7088e02c6e861516aafd71ce476c4a290d9eaae`。复算首页 10 张卡片，卷会日期从 03-15 至 06-17，没有窗内日期；这些是目录日期，并不证明各稿首公开。其 [Load More](https://web.archive.org/web/20230304084925id_/https://research.facebook.com/publications/page/1/?s) 实际 302 至另一个 02-06 11:52:15Z Memento，不属于本窗。保留 FAIR 受阻，精确改成缺同窗后续分页或带当窗公开日期的具名原稿，不再写首页没有正文。没为该核查打开不相关卡片的题摘或全文。
- **限缩 Performer-MPC 排除依据。** 本地 Atom 只有作者博客，发戳 03-03 10:20 PST = 北京 03-04 02:20，无下一页。[Google 博文](https://research.google/blog/performer-mpc-navigation-via-real-time-on-robot-transformers/) 的配置、局部结果和约 8ms 叙述与 [2022 v1 Table 1 / Appendix B Table 3](https://arxiv.org/html/2209.10780v1#A2) 的机制和独立 MPC 迭代口径对应；v1 已给同型号 8.3ms 单迭代，非整次控制回路。博文还拆说一次 Performer 前向约 1ms，但没有新增可比配置、对照或测量协议支持新的设计取舍；不必说所有措辞和数字都已在旧稿逐字出现。博客受检、主意和实验家族不重复入选。
- **原榜、其他来源与分层。** 独立按时区复算窗口为 UTC 03-03 16:00 至 03-04 16:00，确为无例行公告的周六北京窗。精确 CS/CL CDX 实物为空；`/tmp/asd-20230303-nearest.html` 的 SHA-256 与作者一致，页头实际为 Fri 3 Mar，收件 03-01→03-02，New/Cross/Replace 开点 #1/#310/#364，终点 #598。03-05 的捕获不把旧榜搬入本窗；DataCite total=0 仅补限，不证明非例行事件不存在。News RSS 另取 1,492 条裁窗零条，Meta Newsroom 一条为既有社群产品说明，范围外；Seed 标签空窗、具名后发项目及限额/不可得目录分别处理，保 Anthropic、Google Pubs/DeepMind 等缺口和 Hunyuan 暂停。无其它拟入选或有影响更版线索；未逐项复读旧榜。

机器校验 V3 通过，不代替上面的实际来源回填。仅写本回执，未改日报、发现记录、Books 或游标。

**补正复验，结论：通过。** 已在 [03-05 §2](../../05/README.md#2-来源覆盖) 回读 FAIR 同窗首页实取、十张目录卡及窗外分页，在 [发现记录](DISCOVERY.md) 回读取代初次失败的实际 Memento、分页停点及 Performer 前向与 MPC 单迭代的口径区分。两项均已补正，无需重开候选。请作者清除 §5 已完成的独立复核待办、保留外部条件，写 §6 和关闭状态。
