# 2023-12-14：终核新增四项的独立窄准入

复核者：Goodall（非当日日报作者）。北京时间来源日 12-13；对照[原榜位置与作者实际原件](TERMINAL_HANDOFF.md#独立终筛反馈的四项-new)，不把提交、登记或会期当首公开。只做新增局部校准，不重做原有 15 项、六组 Replace 或三处 Books POST。

- **N257 USF/S³：可进入确版审阅，只按已证 arXiv 事件。** [v1 §§3–5 和 Appendix G.3/T16](https://arxiv.org/html/2312.07243v1#A7.SS3)改变的是固定噪声模型下每步数值策略与离线求解器搜索，不是 OMS-DPM 换 denoiser、FreeInit 重整起点或低 NFE 即同墙钟。T16 在同 NFE 对比搜索预算：保 2,000 个 schedule、每个 1,000／250 张时 CIFAR-10 5 NFE 的 FID 6.86／7.84，4 NFE 14.94／12.55 的反向结果也不能删。只作有限诊断，完整生成搜索集、预测器训练、评估和部署生成分账。[ICLR 同族](https://openreview.net/forum?id=W2d3LZbhhI)当前是验证页，记录的窗前 CDX 为空，不足以证明论坛发布钟；后版 USF++ 不纳本窗，若确得更早同核心正文定点解释差额。
- **N328 ICL Markup：同族保留，不把 v1 当新增评估。** [R0-FoMo 主办方 #47](https://sites.google.com/view/r0-fomo/accepted-papers)与 [OpenReview workshop 原 PDF 的可索引页 p.3](https://openreview.net/pdf?id=lfIXPclVHj#page=3)同核心；其 [p.5](https://openreview.net/pdf?id=lfIXPclVHj#page=5)已见 MMR 选示例和超窗删减，[p.7](https://openreview.net/pdf?id=lfIXPclVHj#page=7)已见只用意图任务学习标签后迁移到 LEDGAR、以及对应准确率表。v1 §4.3/T2 的 LEDGAR 因此不能作为此次首次出现的比较；表号不同不证新增。两者未闭合 workshop 附件的早期公开时钟与整份确版差分，既不宣布绝对较早首发，也不先入候选或 Books。只有拿到可定日的早档与正文，或确认一个可独立采用的真实评价差额时重开。
- **N329 Turbo：可进入确版审阅。** [v1 §4 的 T4/T5/T7](https://arxiv.org/html/2312.07408v1#S4)是同类渐进 token 合并增语义影响评分，不笼统说仅剪枝；须与 ToMe 的冗余分数、实际合并对象分别对照。T4 BLIP/Flickr30k 的同 37.0 GFLOPs 下，Turbo 如 I2T R@1 96.8 对 ToMe 93.7，同时无合并 97.2；作者表中吞吐 375.0 对 375.6，不能从质量优势说同设置速度也更快。T5 另有生成 FID 反侧，不拼组成同一性能对照。现有 ECCV 不是另一个当期事件。
- **N383 diff History：可进入确版审阅。** [v1 §4.1/T2](https://arxiv.org/html/2312.07540v1#S4.SS1)同 4096 token 下 Raw/Diff 平均视野 8.07/32.5 步、最短 3/4。两支是同 124M GPT-2 扩窗后分别训练，128 个留出的 NetHack 实例；区分表示、相邻帧差分、平均可读历史和任务成绩。必须核最老保留观测是否可由上下文重建、跨截断的状态与原轨迹回读；不宣称任意观察都无损或模型解析 diff 必正确。后题名的样本效率和真实动作不纳本窗。

三项可进入作者标准或深入审阅，N328 按上述限制暂不采。任何 Books 采用仍按独立 PRE、实际写入、独立 POST，不由本回执放行。
