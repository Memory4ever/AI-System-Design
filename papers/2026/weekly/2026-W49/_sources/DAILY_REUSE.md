# W49：七份 Daily 的复用与家族归并

北京时间 2026-11-29～12-05。七份 V3 日报窗口逐日覆盖，均已独立验收；不重扫日频目录、重做筛选或改动候选日期。

| 日报 | 实际窗口 | §3 事件行 | 原日 Books 判断 |
| --- | --- | ---: | --- |
| [11-30](../../../11/30/README.md) | 11-29 | 3 | 1 整合、2 仅报告 |
| [12-01](../../../12/01/README.md) | 11-30 | 44 | 3 整合、7 已有覆盖、34 仅报告 |
| [12-02](../../../12/02/README.md) | 12-01 | 46 | 3 整合、43 仅报告 |
| [12-03](../../../12/03/README.md) | 12-02 | 103 | 6 整合、3 已有覆盖、94 仅报告 |
| [12-04](../../../12/04/README.md) | 12-03 | 109 | 6 整合、3 已有覆盖、100 仅报告 |
| [12-05](../../../12/05/README.md) | 12-04 | 75 | 8 整合、2 已有覆盖、65 仅报告 |
| [12-06](../../../12/06/README.md) | 12-05 | 2 | 1 已有覆盖、1 仅报告 |

共 382 个事件行，110 个深入、272 个标准；27 个整合、16 个已有覆盖、339 个仅报告。这些是原日事件行的统计，不是周独立家族数，不是本周新增 Books 次数。归并规则：精确 arXiv 基 ID、明确同一研究或交付的原件、同一代码产品的周版本链；保留各自的日期、机制变化和证据。

| 周内归并 | 事件数→家族数 | 仍分开的内容 |
| --- | --- | --- |
| Qwen Code | 6→1 | 11-29 至 12-04 的 nightly、稳定版本与各自失败/恢复合同。Qwen4-35B-A3B 不是 Code 家族。 |
| Kimi Code | 5→1 | 窗口内 CLI／桌面 canary 的各自执行与交付边界；不把预发行当稳定。 |
| Claude Code | 4→1 | v2.1.334 至 v2.1.337 的许可、传输、分支及重启行为留在原日；Bedrock Claude Managed Agents 与 Anthropic 的研究评估不是 CLI 版本。 |
| Which Signal Should Select a Compressed LLM? | 2→1 | [v1](../../../12/01/README.md) 与 [v2](../../../12/03/README.md) 同基 ID `2611.35558`，v2 保持重要修订、不重复评分。 |
| Millie 2 | 2→1 | [v1](../../../12/02/README.md) 与 [v2](../../../12/04/README.md) 同基 ID `2611.41874`，v2 的驻留池对照保留在各自证据。 |

因此复用 **368 个家族**；其它家族不因同厂商、相近题材或共用仓库而合并。周频重复处置：

- [DeepSpeed v0.20.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.2)、[METR fixed-task](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/)、[MolmoWeb 2](https://allenai.org/blog/molmoweb2) 分别复用 11-30、12-01、12-03 报告，同一原件或同一事件不再评分、不重新改书。
- [FLUNG 作者技术文](https://bfl.ai/research/flung)的 12-03 日期另保；[arXiv v1](https://arxiv.org/html/2612.06003v1) 的 12-04 公告和原 Daily 深入审阅不搬动。vLLM 的 [Qwen4 联合说明](https://blog.vllm.ai/2026/12/04/qwen4-35b-a3b)复用同一模型事件，不计一个 vLLM release。
- [METR 趋势便签](https://metr.org/notes/2026-12-05-possible-explanation-for-trend-break-discrepancies/)仅为 [W48](../../2026-W48/README.md)同一训练损失话题的方法旁证：平均输出长度不是已识别的因果贡献，不回写原日、原周或 Books。
- 继承各日隔离限制，特别是腾讯混元停查、正式日序缺失及候选身份／修订疑点。精确恢复从原日报 §5 进入；只打开受影响原件，不重新运行日频组。
