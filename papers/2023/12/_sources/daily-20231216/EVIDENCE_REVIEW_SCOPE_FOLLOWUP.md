# 2023-12-16 后到证据定点回核与治理时钟

复核者：相邻日期作者（非本日报作者）。北京时间来源日 12-15，UTC [12-14 16:00, 12-15 16:00)。只查新落 §4 与具名证据；不重读此前十二项、三项独立 Replace 和 Books 实际写后，不代日报 §6。

## 现稿六项和 demo

- 独立对照 [确版核查](REVIEW_SCOPE_FOLLOWUP.md)与当前日报 §4。LDM² 已保初始/细化/Reflexion 的试做预算不配平与 Pick2 反侧；CoT-Max 已保 15.92/15.69/12.05 和 pruner 自有训练费用；BiPFT 保同位宽但跨任务蒸馏协议的 QQP 反侧、算量非工程测时；VTG 的无验证器是模块整体消融，不是事实验证本身准确率；USM-Lite 是估算尺寸比，未配平训练或算子预算；OverPrompt 按 Replace 把相同 T1 数据的分母纠正与 T3/T4 真新增分开，不替动态批处理。
- CogVLM #187/#188 当前 §4 已保可选字段、本地两路径的相反状态顺序、#185 仅清旧默认和 #192 同家族；不把局部静态差分写成生产保证。不再重复[独立补批](CALIBRATION_INSTITUTIONS_FOLLOWUP.md)。
- 六项实际证据和 demo 局部回核通过，仅报告，Books 没有待写增量。

## N59 Cooperative Learning

[精确 v1](https://arxiv.org/pdf/2312.08532v1) 独立实取 HTTP 200、1,558,853 B、10 页。§§4–5 确为在训练时同时适配若干深度，不是每 token 置信截断。T1 同 CIFAR-100、0.2×、1.00G 的未适配 Baseline 与 COOP 为 7.65/73.80%、9.55/9.88 ms；BranchyNet 第三出口 1.04G、79.71%、8.51 ms，是比 COOP 更强的单点但不把不同网络视作同形。TinyImageNet COOP 0.6×/1.0× 为 56.56/52.19%、完整 Baseline 60.98%，保非单调。§5.1.4 的实测是 Windows、RTX 2060 单输入 100 次预热、1,000 次平均；FLOPs 独立由 THOP 计，未测多模型训练总耗时。准入/标准证据通过，6 分仅报告，不用它改 Ch26 或 SARA，不推 LLM、共享推理池、真实排队。

## OpenAI Agentic Governance 日期冲突

- 独立实取[历史作者页](https://web.archive.org/web/20231214204656id_/https://openai.com/research/practices-for-governing-agentic-ai-systems)和[历史 PDF](https://web.archive.org/web/20231214204716id_/https://cdn.openai.com/papers/practices-for-governing-agentic-ai-systems.pdf)，均 200；88,436 / 377,804 B，SHA-256 与[作者回执](INSTITUTIONS_FOLLOWUP.md#googleopenai-与历史档边界)一致。旧 HTML 只有 December 14, 2023 展示日，没有可解的时区或结构化发布时刻；23 页 PDF 的内部 Creation/Mod 都是 12-13 19:03:03Z，仅是制成时钟。12-13 00Z 至 12-14 21Z 对原作者路径、现 index 路径、CDN PDF 分别 exact CDX HTTP 200；首个真旧原页 20:46:56Z、现 index 无结果、首个真 PDF 20:47:16Z。未取得更早发布对象，不把 CDX 空作为不可见反证。
- 辅助时钟：[当期公开转帖](https://www.reddit.com/r/singularity/comments/18ihgsy/practices_for_governing_agentic_ai_systems/)绑定原作者 URL，[归档 JSON](https://arctic-shift.photon-reddit.com/api/posts/ids?ids=18ihgsy)记录 epoch 1702584702 = 12-14 20:11:42Z，BJT 12-15 04:11:42；另 HN 同 URL 先见 12-15 13:12:59Z。这两条仅证链接传播，不替作者页首公开或附 PDF。
- 独立结论：BJT 12-15 **确有实际可见的同期原件**，但独立左界未闭。迁移版 RSS 08:00Z 与两个历史锚并不构成同一计时口径，故不能强定本窗首公开，也不能确认 BJT 12-14 已公开。可记录为本窗内容恢复/限度说明，保作者已有 §4 的治理证据在过程档；不把它当确定新候选或 Books 事实。只有找到可定时的作者公告、同题可读采访/发布镜像或绑定正文的精确旧时间，才定点重开首公开归属。不是要求重复搜同一抓取或修改其他日期。
