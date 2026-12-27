# 05-06 BranchNorm 实际写后交接

作者：Russell。按主协调[窄 PRE](BRANCHNORM_PRE_INDEPENDENT.md)及 05-06 单日移交，仅新增 [Ch17 可控 Post-Norm](../../../../../books/part-02-model/17-transformer-layer.md#从-pre-norm-到可控-post-norm问题不只在-norm-的位置)一段。写前无 BranchNorm，同文件现仅一枚 `SF-2023-ARXIV-2305-02790`。相邻是 Keel 及固定 carry 比较的收尾、ResiDual 的第二累积状态；未替换两侧，不改方差正则及其他章节。

确版 [v1 §3.2/Eqs. 7–9](https://arxiv.org/pdf/2305.02790v1#page=4) 和 [§4.2/Table 1](https://arxiv.org/pdf/2305.02790v1#page=5)读回：`LN(x + α_t F(x))` 仅缩变换支路，`α_t = min(1, t/T)` 达预设步数后接回普通 Post-Norm；与学习率及输入门控区分。50L–50L 的 WMT17 En–De BLEU 为 29.7（作者重实现 DeepNorm）和 30.7（BranchNorm）。段落只支持这个配方条件，保留续训进度、真实总成本与回退；没有把近零支路或理想化 Jacobian 写成无条件稳定保证。

这是实际磁盘写入和作者读回，请主协调独立核 §3.2、Table 1、实际段落和邻段并签 POST。作者未签实际 POST 或整日 §6。
