# 2025-03-11 Daily：独立交接

作者交接，不是独立收据。北京时间窗口 2025-03-10。请由非本日作者复核，不把首批签收当整日结论。

入口及分批已有[独立签收](./INDEPENDENT.md)：目标榜与首批准入、16 个候选证据、相关 Books 判断、具名排除与部分来源切片。以下旧批次保留当时任务边界；**当前只接[实稿复核边界](#实稿复核边界)**，不重读已签内容，不把榜位当队列。

## 实稿复核边界

- **POST 书稿：** [Ch45 实际两段及上下肩](./BOOKS_HANDOFF.md#实稿复核边界)。核用户已批准的落点、固定任务的 ZS/FS 对比在线 FS+Q、Fig. 12 TTFT 与离线成本/生产 SLO、Full Context 截断、失配/原文回退和与摘要小节的衔接。只验本次 hunk；不签其他人的 Ch45 改动。
- **定点证据回读：** [Multi-Sample 日报实稿](../../11/README.md#speculative-decoding-for-multi-sample-inference)已按 Table 1 改为草稿长度 `L`，受测切片 `L=3/4/6` 均高于 EAGLE-2，`L=1/2` 保反侧；Fig. 1 只为草稿构造。Dilu 只澄清已经签过的实机范围与 TPOT 口径，不重新审整篇。
- **新增来源与残余具名判定：** [作者补查后的来源边界](./DISCOVERY.md#作者补查后的来源边界)有 Anthropic 原载荷、Google Pubs 首屏右界、Seed 真实分页及五处实际外部停点。原独立已签 Engineering、Meta Blog、TIPS/Seedream 和 DeFT arXiv 差分，不重复；只看新的界差与 [#762/#773/#804 具名修订排除](./DISCOVERY.md#已读的修订差分)，判断外部保留是否足够而非要求补齐整个机构。最后由非作者据实际终态签整日；本页不代签。

## 历史交接：第二批证据和 Books 判断

- [作者证据](./CORE_EVIDENCE.md)只核这批事实：Beyond RAG v1 §4.2 / §5 Table 1 / §8 Fig. 12；Capacity-Aware §4–5 的层/整模型及 reroute；SpecServe §5.2/§7.3 Table 2；LING §2.2–2.3/Table 2；Multi-Sample §3–4/Table 1、Fig. 1；OpenAI 两组监测输入不等价。
- [日期及机构边界](./DISCOVERY.md#已补查的机构边界)：OpenAI 按 03-10 官方日级额外纳入，后出 2503.11926v1 同家族不倒填；Seedream 按稿卡/项目页/技术博客分件，03-10 稿卡未达线。请对实际原件挑战边界而不是复用作者摘要。
- [Books 对比及完整拟文](./BOOKS_HANDOFF.md#唯一-pre-请求ch45-的任务条件化离线状态)只有 Ch45 一处窄 PRE；原文上下肩已定。其余核「已有覆盖」和「仅报告」理由。未写 Books，无 POST 要签；实际写入待协调。
- [DeFT v3→v4](./DISCOVERY.md#已读的修订差分)单看计时纠错与新增对照，当前会议正文不是早版证明。来源尚有历史目录缺口，以上不请求签收整日。

## 主题补检交接

同一原榜的 [主题补检](./DISCOVERY.md#主题补检)已定点完成作者证据：#244 Dilu、#68 HoH、#421 Proximity、#58 Ext2Gen、#448 RAG Spurious Features；#284 Path Pooling 为局部低分关闭，独立核「已生成子图内」的限制。请核 Dilu 实测/模拟及独占反侧、HoH score 的模型反向、Proximity 复用对象和合成重复、Ext2Gen precision/recall、SURE 的 RR 双错计数。

另有 [COMET](./DISCOVERY.md#具名去重触发与下一批) 官文与仓库 News 同标开放 03-10，原论文已在原日，不重审原论文；DeFT v4 只签已证 arXiv 差分与计时收窄，不签早期会议稿的先后。全部后续点均无独立签收；当日仍为进行中。

## 本轮新增的定点核验

- 榜位 #61、#126、#275、#302：分别核句边界奖励 vs 整答消融、扩散解码 Table 3 的单位与行名冲突、Rewarding Curse 榜/abs 摘要与同版 PDF/HTML 正文冲突及困难度反侧、UnifiedReward Table 3 分项退步。精确原件和采用边界在 [CORE_EVIDENCE](./CORE_EVIDENCE.md#sentence-level-reward-model--250304793v1)，不审晚版。
- [TIPS artifact / 机构原件停点](./DISCOVERY.md#本轮恢复到的原件与停止点)：旧论文判断已签不重开，唯核官方摘要可用性、早 Git/GCS 时间与 03-11 公开快照的资格不同；另核 Meta Blog 第 5 页及 Anthropic 两个 Engineering 快照的覆盖，不扩大成机构全量。Seedream、DeFT 早稿与其它不可用历史页没有正面使用。
