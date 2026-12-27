# 2023-06-13 Daily：三项证据和两处已有覆盖回执

复核者：Codex 本会话。此前只提出首批题摘方向和来源发现；未撰写、改写下列三项的实证段或主稿，也不复核自己的来源覆盖。

结论：三项作者侧证据和两处已有覆盖通过，采用边界如下。不签整日或后续来源状态，不改 Books。

北京时间 06-12 的 UTC 窗为 `[06-11 16:00, 06-12 16:00)`。从[同期新榜](https://web.archive.org/web/20230612010436id_/https://arxiv.org/list/cs/new)定位 #38 / #94 / #226，另复取[窗末样本](https://web.archive.org/web/20230612153730id_/https://arxiv.org/list/cs/new)，两份三段有序 ID 一致；并读 exact v1，不以投稿日或未来书目作本窗公开证明。

- **#38 BOOT，仅报告通过。** [v1 §3.2、算法 1、§4.1–4.3、附录 C](https://arxiv.org/html/2306.05544v1#S3)确有教师局部增量、学生的相邻时间目标和辅助边界损失；不制备离线教师合成图像集不等于无指导数据（文本条件仍用 prompt）、免教师在线调用或端到端训练省钱。COCO2017 随机 5,000 captions 是评估人口，batch 1 单 A100 属推理测量，CLIP 0.254 对 50 步 DDIM 0.262。图 8 反侧只属所画样例。附录 C.4 的 8×A100 与表 2 的 SD-Base 500K 可采用；C.4 的 “all ... 500K” 不宜普遍化，同表 ImageNet、IF-II-M 分别列 300K、100K。该差异不影响主稿的 SD 工作点和不写 Books 决定。[Apple 论文卡](https://machinelearning.apple.com/research/boot)为后来的 7 月书目。
- **#94 MT-Bench / Chatbot Arena，证据与 Ch66 已有覆盖通过。** [v1 表 5(a)](https://arxiv.org/html/2306.05685v1#S4.T5)是 first turn，G4-Pair 对人 S1 66%/1301、S2 85%/828；human 对 human 63%/677、81%/441。分母是配对比较记录而非独立的 80 道题；S1 包含平局且把顺序翻转后的不一致计为平局，S2 限非平，不是同人口精度提升。§3.3–3.4、附录 D.1/D.3 分开同答调序、相容性和独立参照。对照 [03-30 Vicuna](https://www.lmsys.org/blog/2023-03-30-vicuna/)和 [05-03 Arena](https://www.lmsys.org/blog/2023-05-03-arena/)保留此前已有的裁判概念/匿名对战，不当 v1 新首发。[Ch66 Judge Ranking](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-ranking-要同时校准局部比较与全局区间)实际 TrustJudge 段已写双序概率对齐、tie 阈值与独立标签正确性；Sage 段又将反向一致与完整比较图、平局/缺边、独立正确性分开，足够支撑“不改书”。
- **#226 S³，证据与 Ch56 已有覆盖通过。** [v1 §3.1–3.4、§4 表 2](https://arxiv.org/html/2306.06000v1#S3)的状态回退是触及原预留且未完成时，把 KV 和已生成 token 异步移回 request pool；连续矩阵移动下方行后，驱逐请求的预留加倍再参与调度。这不是截断、无代价恢复或可立即重用的预测页。单 A100 80GB、PCIe 4.0×8、FasterTransformer 共同实现的对照中，GPT-J ORCA / S³ 平均批 69.94 / 530；是运行结果而非固定 batch 实验，不向分页后端或生产 SLO 外推。[Ch56 当前能放下，不等于未来可完成](../../../../../books/part-05-inference-system/56-inference-scheduling.md#当前能放下不等于未来可完成)的实际正文已有未来预估、恢复余量、实际页对账、拒绝/回收/重算与保守 reservation；下邻在线长度段又把 proposal 与 runtime 的扩容、回收、硬 cap 和抢占分开。S³ 的连续行压实与加倍是适用域受限的历史执行点，不必写成通用新增策略。

所核仅是这三项实证和两个现有章段，不覆盖 #35 日期、其他候选或本日来源与全日验收。
