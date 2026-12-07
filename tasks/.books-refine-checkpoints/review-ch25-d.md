# Ch25 独立语义复核 D

2026-11-17 16:32 +0800。Owner：`MULTIMODAL-WORLD-MODELS`。

连续逐段实读「Foundation Evidence 只有通过 Class-calibrated Gate 才能修改 Persistent Map」至正文最后的 `Reflection`（1538–2454）；覆盖多主体通信、4D/query closure、流式/可编辑状态、memory 编码与检索、蒸馏、runtime、evaluation、不变量及取舍/工程收尾。直接前文实读至该入口；Ch24 正文收尾与 Ch26 开头闭环/权限接口已读。不读旧审读收据或任务结论；不是扫描标题授予通过。

最小修正六项：

1. root 定点发现：1522 把“后续损失回传到此前写入”写成一般必需。读双侧后分开 transition 表达能力与这条特定 credit 路径，保留显式监督、局部训练/手写状态更新的共存边界；不重授此前正文。
2. Query closure 缺定义且 rank-one 容易被读成一般维度定律。补给定查询的预测坐标含义，把结论限于重建/历史携带未补足方向的受测构造。[primary v1 §9、Appendix C.2](https://arxiv.org/html/2607.06640v1#S9)已窄核；保留原 reconstruction-sufficiency、probe/干预/规划限制。
3. RynnUnify 的“组合系统也更高”缺少比较量。核 [v1 Table 4、§7.2.2](https://arxiv.org/pdf/2610.32965v1) 后补为另一个组合系统的总体规划分数，不误添“成本更高”。必要原件：`papers/2026/10/_sources/daily-20261027/32965v1-primary.pdf`，与本次取回 PDF SHA 相同：`3ea54d3b38bef4a6e88dc9eb32e94034863f28314034951acfa6848f8e8dcc96`。
4. Checkpoint 把 memory/KV 一概说成不可重算。改为输入不足不自动恢复，区分确定性等价重放、未记录随机/外部写入与恢复预算；原 RNG/版本/原子快照与等价验收要求保留。
5. Belief Planning 标题不再把视频编译写成所有测试的必要条件，仅限从视频构造可执行基准；正文 symbolic-transition 分支不删。
6. Probe steering 免的是主干重训练，并非连 probe 也免训练；补清该前提，保留原干预与环境验证边界。

写前全章快照：`/private/tmp/ch25-d-semantic-20261117-lTrRrp/25-before.md`，SHA `0391ca4edfccc2a851788dca7eafb3188f21a6ced76ae1358ddd2550f0a257ea`。本轮总基线仍为 `/private/tmp/books-semantic-review-20261117-rNcFM5/books` 与持久归档 `tasks/.books-refine-checkpoints/baseline-before-independent-20261117.tar.gz`；首轮完整原稿缺失，不授首轮全无损。

QA：所有改点与双侧已从保存后的磁盘实际读回；no-index diff 仅七个预期行块（1522、1652–1654、1736、1941、1943、2063、2249），其余字节未改。560 个注释、全部显示公式与围栏、566 个链接序列一致，整个 `Review notes` 后缀字节一致；改名标题在 books/docs/ROADMAP 无旧文字/锚点引用。限定 `git diff --check` 通过；既有 index 不动，不宣全库或 cached clean。

终存 Ch25 SHA：`df5b81c0aa031e1529d3fdf788d649e6b135ea227dd01dd85729c8be5e231c52`。本次后半正文无下一未读自然单元；下一真实标题是 `Review notes`（2455），属于来源/证据尾部，本收据不把它视作已连续正文审读，也不由此独自授予全章前缀通过。未改其他章/共享文件，未恢复研究，未 stage/commit/push。
