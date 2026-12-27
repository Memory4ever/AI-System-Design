# 2023-02-05 Daily：非作者日级复核

复核者：Laplace（非 02-05 作者）

结论：通过。已独立读回作者补正的 §2、§5 和发现侧记；零候选成立于已处理来源及隔离边界内，可以归档，不能据此声称没有遗漏。

- 日期与发现边界：独立检查了窗内三个 `id_` 原回放与窗口右端外 3 分 3 秒的普通回放。四份实际页头都是 `announced Fri, 3 Feb 23`，提取的 456 个唯一 arXiv ID 完全同序，New/Cross/Replace 起始为 1/270/310。首件文件 SHA-256 与作者记录相同。DataCite 精确窗 `total=0` 仅作登记旁证；无例行公告另有适用的 EST 周末日程和实际旧榜支撑。未把宽榜当成逐篇队列。
- 机构抽核：重新解析 OpenAI RSS 1,492 项，北京 02-04 为零；Google Atom 唯一野火卫星跟踪稿换算为北京 02-04 02:05，领域应用排除；Meta Newsroom 原响应 `[]` 与 FAIR 研究体分开。核 Google Pubs 完整 JSON 19,968,089 字节、SHA-256 和 15,015 条/2023 年 71 条，仅 year，不给精确公开日。Anthropic、DeepMind、FAIR 只有已记录的页面切片；GLM/ERNIE 的 403 故障不是零项，没有尝试规避；Hunyuan 暂停不是覆盖。
- 具名复核：Self-Consistency `2203.11171v1`、Recitation `2210.01296v1` 均有 2022 版本；`2301.12245v1` 在 01-31 原榜 New #157。GPU→CPU 除 Rodinia 通用负载不支持本项目设计增量外，同名机制早见于 [2207.00257v1](https://arxiv.org/abs/2207.00257v1)，不以 02-25 卷会重排。题名边界旁抽的 Teacher Guided Training 已见 [2208.06825v1](https://arxiv.org/abs/2208.06825v1)，不新增本窗候选。RepSet 的 Crossref 仅有 2023-01-12 `created` 与 2023-05 卷期、无 `published-online`；与发布方现有正文不足以确认当窗的首次全文可见，按具名原稿条件隔离有效。
- 已解决更正：[同期目录的 Activation Sparsity](https://research.google/pubs/on-emergence-of-activation-sparsity-in-trained-transformers/)与 [2210.06313v1](https://arxiv.org/abs/2210.06313v1) 作者、ReLU-MLP 与 T5-Base/ViT-B16 激活稀疏证据对应，旧稿在 2022-10。作者已在 §2、§5 和 DISCOVERY 限定只有取得带 02-04 日期且能验证相对早稿实质增量的 ICLR 版原件才重开；没有把论坛/API 403 当零。侧记也已补 GPU→CPU 的 2022 早稿。RepSet 的首公开日继续按原件条件隔离，不扩大到会议或年度题录全扫。
- 其余结构：未发现应进入 Books 的当窗证据，也没有实际 Books 改动待审。`python3 -B scripts/validate_research.py --report papers/2023/02/05/README.md` 与目标范围 `git diff --check` 通过；不把结构校验当作本次语义结论。
