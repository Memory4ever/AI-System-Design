# W10 准入补记与作者定点复审

**首稿非验收事实。** 首批 Mistral OCR、lm-eval 及 ToolRet 去重是作者送审意见；在作者展开标准/深入审阅前，未收到非作者独立校准。KServe RC 的时钟补证与 Ch76 的独立 PRE 是不同工序，都不补作当时的准入。

**本轮实际独立准入。** 2026-12-08 10:54 北京时间，收到主协调（本报告非作者）在当前会话 W10 终验过程中的后补校准：15 项按原狭义命题通过，轮子与 PR 集成、早发与确版、风险停点和分层排除保持分开。此反馈发生在首版审阅和交稿之后，早期时间及原收据不改；只确认准入范围，不签周级终验。

## 收到后作者回查

2026-12-08 10:54:47+08:00。只重读下列影响点、适用的原停止依据及现有 Books 处置；没有恢复其他候选或方向。

| 复审点 | 实读证据和判定 | 候选与 Books |
| --- | --- | --- |
| 1. 工程确版与布局 | 重对 [SGLang wheel 时钟与 SHA](VERSIONS.md#sglang)、Triton [#6130](https://github.com/triton-lang/triton/pull/6130) / [#6033](https://github.com/triton-lang/triton/pull/6033) 的主线合入与已留 diff，以及 [FlashInfer #921 diff](https://github.com/flashinfer-ai/flashinfer/pull/921.diff) 的 `csrc/norm.cu`、`include/flashinfer/norm.cuh`。SGLang wheel 的交付日不作实现首披露；两 Triton 日期只认合入，#6033 讨论早于本窗，#6130 的 PR 讨论也早于合并。#921 按分支传 input/output 或 input/residual 各自的 `stride(0)`，检查或依赖末维连续，不支持任意布局。 | 不增删、不改日期和分值；SGLang 仍 Ch51 已有覆盖，其余三个 PR 仍仅报告。未改 Books。 |
| 2. STORM 对照 | 实读 [v1 Table 5 与表注](https://arxiv.org/html/2503.04130v1#S5)：同为 32 training frames；只池化、不启用测试抽样的 temporal/spatial 两行均 2K、1.82 秒。Temporal 的 MVBench、MLVU 高于 spatial，反向是 spatial 的 LongVideoBench 更高；VideoMME 接近，不能说整体谁胜。该比较不是 Table 3 的 128F 扩展，不推净服务性能。 | 补精确对照文字，不改候选、分值或 Ch23 已有覆盖，无书稿差额。 |
| 3. START 时间和路径 | 重开 [v1 §3.2–3.3](https://arxiv.org/html/2503.04625v1#S3)的普通数学/受控解释器训练边界；重新打开[当期 CS.CL 页](https://web.archive.org/web/20250308204234id_/https://arxiv.org/list/cs.CL/new)，实见 Friday, 7 March 2025 与 `/abs/2503.04625` 共页；对照 [03-09 Daily §5/§6](../../../03/09/README.md#5-缺口与下一步) 的 03-08 日期排除，未列入其候选表。不以 v2 提交补日，不扩其他方向。 | 同一 W10 家族，日期保持 03-07；Ch78 已有覆盖维持，未改 Books。 |
| 4a. More Documents 的证据权限 | 回读 [v1 §§2–3/Figs. 2–3/Table 1](https://arxiv.org/html/2503.04388v1)和 Ch76 的[实际正文及末注](BOOKS_PROPOSAL.md#实写记录)：等长条件下的答案词面 F1 和不同干扰反侧只是测量证据，不给事实支持认证；Table 1 的未扩展/无文档两组不混入等长曲线。 | 候选与已实写的窄整合不变，本轮无书稿修改，不代签 POST。 |
| 4b. Apprehension 的量尺 | 回读 [v1 §3.1/§4.4 Fig. 6](https://arxiv.org/html/2503.01688v1)：分域错误排序和经验正确率校准是两个对象；题型难度 proxy、格式过滤及单一基准不授拒答阈值或可识别的真实不确定性分解。 | 候选/分值不变，Ch66 仍已有覆盖；仅保两种测量分责。未改 Books。 |

作者本轮不签 §6。15 项准入校准与四处作者复审均不替代剩余独立终验。
