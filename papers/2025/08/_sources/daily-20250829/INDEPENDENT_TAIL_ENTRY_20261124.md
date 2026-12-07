# 08-29 · 尾批独立准入

归档说明：此前 CLI 的过程记录，不是正式尾批 Evidence、Books 或日级验收。Linnaeus 的实际检查和复用边界见[直接读回](INDEPENDENT_READBACK_20261124.md)。

复核者：独立只读 Codex CLI，session `01a20b19-13c8-7e70-b9a6-702d58fa2d07`。以下为作者转录其 2026-11-24 BJT 返回的结论，不是作者自签，也不签 Evidence、Books 或整日。独立进程退出码 0。

复核者重读合同、本日报与当日回执，从[原榜](arxiv-cs-20250828.html)独立提取 [CALIBRATION 第二表](CALIBRATION.md#标题路由与最小补查)的 10 项完整题摘，核版本记录及两个标题层处置；远端历史榜未重新打开，本地原榜 SHA-256 与首批回执一致。8 项拟入为 08-28 BJT 的 v1 New；#605 v3 与 #632 v4 是 Replacement，不把提交日换成公告日。

| 榜位 | 返回判断 |
| --- | --- |
| #155 [Blockwise SFT](https://arxiv.org/abs/2508.19529v1) | 通过 2 + 2 + 2 = 6。固定前缀、遮住未来，只监督当前块，使监督条件与半 AR 解码对齐；等算量及错块收益待证据核。 |
| #376 [Prophet](https://arxiv.org/abs/2508.19982v1) | 通过 2 + 1 + 2 = 5。早期可读出不是可退出证明；top-2 分差触发一次提交剩余位置是新决策。 |
| #25 [CORE](https://arxiv.org/html/2508.19282v1) | 通过 2 + 2 + 2 = 6。固定 Reader 的答题反馈训练压缩器；不预签信息保留与系统成本。 |
| #67 [LongReasonArena](https://arxiv.org/abs/2508.19363v1) | 通过 2 + 1 + 2 = 5。控制构造任务的理想解深度，为输入长度之外增加评价轴；不等同真实生成步数。 |
| #208 [LFD](https://arxiv.org/html/2508.19614v1) | 通过 2 + 1 + 2 = 5。固定检索结果下可用 IKS 选中间层并与最终层融合；不预签层功能因果与成本。 |
| #314 [Youtu-GraphRAG](https://arxiv.org/abs/2508.19855v1) | 通过 2 + 2 + 2 = 6，限建检 schema 接口与良性匿名化评价；不验自动执行。 |
| #339 [Outcome Reward Models](https://arxiv.org/abs/2508.19903v1) | 通过 2 + 2 + 2 = 6，限良性演绎逻辑的训练错误分布与测试时重排。已核[同题 EMNLP](https://aclanthology.org/2025.emnlp-main.1326/)为 2025-11，不能反推窗前首发。 |
| #64 [CASC](https://arxiv.org/html/2508.19357v1#S4) | **从拟排除改窄入** 1 + 2 + 2 = 5。§IV-C/Table II 固定 Llama-3-70B，比较仅抽取与抽取加一致性检查，已足以提出可审阅的设计增量；每行 EM 高于按常用逐题方式应不低于 EM 的 F1，增幅不可预采，仍须核指标、压缩长度与冲突分层。 |

- #605 [v2](https://arxiv.org/html/2506.01622v2)→[v3](https://arxiv.org/html/2506.01622v3)：题名 need 改 contain，作者标 typos corrected；Assumption 1、Theorems 1–2 的有限、不可约、平稳环境、带界提取结论及单步反例在 v2 已有。按具体信号定点维持排除，不宣称全稿相同。
- #632 [v3](https://arxiv.org/html/2507.14811v3)→[v4](https://arxiv.org/html/2507.14811v4)：SegLinear、DualScale、极性统计及 Tables 1–2 的同骨干对照已在 v3；所核位置未见实质准入差额，维持排除。
- #10 为 MIDI 演奏的节拍量化，范围外；#419（`2508.20083`）只核原榜身份和标题层风险，未取摘要、正文、工件或复现入口，不采用。

此前 Gibbs 的首批只读回执复用；本次未重新核来源全量、8 项标准证据或整日。
