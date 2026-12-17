# 2023-12-19｜作者后续定点修订

BJT 2023-12-18。续 [准入停点](ADMISSION_HANDOFF.md)，按 Mon Replace 位置定位上传窗口内确版，PDF 文本停止在具体变更；不重审旧论文。

| 榜位 | 实得差额与处置 |
| --- | --- |
| R455 [Label Words v2](https://arxiv.org/pdf/2305.14160v2) / [v3](https://arxiv.org/pdf/2305.14160v3) | 各 16 页。新增 saliency 聚合法的替代定义脚注，称结果类似；TREC labels 的脚注与旧正文语句有移位。未见新增实验支持采用替代定义、未可将此作为既有层因果发现的独立重复；维持既有首次稿，不进本日评分。v4 的 12-19 提交不倒填。 |
| R534 [Yuan 2.0 v2](https://arxiv.org/pdf/2311.15786v2) / [v3](https://arxiv.org/pdf/2311.15786v3) | 各 31 页。数据出处几处由 GPT-3.5 指名换成一般 large language model 或删除具体出处，输入分隔说明移位，未见新 localized attention 机制。**不再将具名教师当 v3 的明示结论**，也不猜实际生成教师换了。v4 属后窗，非 R534 v3；若确认早稿证据被当前 Books 依赖，定点改版本限定，不重拉 benchmark。 |
| R581 [SpeedUpNet v2](https://arxiv.org/abs/2312.08887v2) | 精确 PDF 不返正文，原版本页明示 **withdrawn**，官方历史注明 v2 1 KB。按撤回排除、不评分/不采用；不将原件不可访问作普通缺档，也不用仍可见 v1、v3/v4 替代 v2。 |

已将新筛四候选送独立校准；仍需确定剩余修订是否有本项目采用信号，另保日报 §5 的机构归窗条件。

后到 Replace 与检索主题回执见 [TERMINAL_REVIEW](TERMINAL_REVIEW.md)、[CALIBRATION_RETRIEVAL](CALIBRATION_RETRIEVAL.md) 和 [CALIBRATION_FINAL_NEARBY](CALIBRATION_FINAL_NEARBY.md)，正式处置以[日报 §4/§5](../../19/README.md)为准。R497 的官方 BAAI-MTP 当前页只取到 764 字节的 HTML 应用壳；两篇论文明确列出的来源差别和总数如日报所记，目前没有两版相应的训练清单。

## OpenAI Research 同期目录定点

当窗 exact CDX 两笔均由作者实际原件回放，取 `<a href>` 的相对 `/research/` 路径集合；此前非作者同址实取 429 并非永久不可达。

| 回放 | HTTP、标题、字节 | SHA-256 |
| --- | --- | --- |
| [00:32:21Z](https://web.archive.org/web/20231218003221id_/https://openai.com/research/) | 200 / Research index / 334384 | `697e53126bcb35816ce9e3053e7a5be9b473b712cf907bb3a84126caf62476ab` |
| [15:06:03Z](https://web.archive.org/web/20231218150603id_/https://openai.com/research) | 200 / Research index / 334384 | `18d3b795595eaa5536212ed2cb9900833d516a4e6a3303855406a73953690fd8` |

两次均为 86 个去重 `<a href>` 值，21 条相对 `/research/` 路径一致（包含 `overview`、`weak-to-strong-generalization` 和 `practices-for-governing-agentic-ai-systems`）；不是页面字节同 SHA 或 21 个当日发表。它们只支持该目录在两个时点相同，不排除中间、右缘或其他入口的发布。Beta 仍按精确的窗外公开信号处理，不靠目录缺项定日。
