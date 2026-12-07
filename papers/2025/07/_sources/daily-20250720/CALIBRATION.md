# 2025-07-20 Daily：首批准入校准（待主会话）

仅限北京时间 2025-07-19 00:00 至 2025-07-20 00:00（不含）。主会话在当前对话已返回首批准入校准；本文件同时保留追加候选，不启动其他代理。

| 角色 | 原始材料及具体验证点 | 作者初判 / 请求校准 |
| --- | --- | --- |
| 拟入选 | [OpenAI IMO 2025 解答](https://github.com/aw31/openai-imo-2025-proofs)包含第 1–5 题的自然语言证明，无第 6 题；[官方回顾](https://openai.com/index/first-proof-submissions/)记 35/42 并反链公告 `1946594928945148246`（该标识对应北京时间 07-19 23:36；原 X 入口 403，未绕过）。 | 局部能力证据而非训练配方；保留评估协议与未独立验证的限制。请校准是否属于对通用推理评估的实质边界，而不是只因分数高收录。拟对照 Ch66。 |
| 拟入选（新增 release/安全边界） | [智谱官方 GLM-V 主分支历史](https://github.com/zai-org/GLM-V/commits/main/?since=2025-07-18&until=2025-07-20)，`a9be612`/`3f1cd8b` 于北京时间 07-19 11:32/11:35 合入 PR #77/#78；`c27fa95` 增 Agent 任务 verifier 及配置。历史示例出现疑似明文凭证，仅记风险，不保留值、不试用。 | 不是 07-01 原论文重新公开。校准新增评分接口是否为可复用边界：同一训练入口可用不同数据来源映射到专用判分，但离线动作或 judge 得分不能认证目标环境达成。需按变更和安全边界深入审阅，对照 Ch31/Ch66。 |
| 代表性日期排除 | [CUDA-L1 v1](https://arxiv.org/abs/2507.14111v1)：提交 `2025-07-18 17:43:56 UTC`；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2507.14111) `registered=2025-07-21T01:35:11.000Z`、`findable`。按 [2025 当期规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)周五 14:00 EDT 前提交最早周日 20:00 EDT；上下界同落北京 07-21。 | 不把提交日期当公开、不判定为已有有效审阅。也是后邻正控；不将该非空事件计入窗内。 |
| 代表性非首公开 | [ICML 主会 PMLR](https://proceedings.mlr.press/v267/)明确：会期 07-13～19，出版日 10-06；[官方 Workshop](https://icml.cc/Conferences/2025/CallForWorkshops) 07-18～19。 | 日期范围不是主会论文首公开；核工作坊的实际公开批次与有线索的相关正文，不把整个会议程序变成待新审队列。 |
| 追加拟入选 | [NVIDIA OpenReasoning-Nemotron](https://huggingface.co/blog/nvidia/openreasoning-nemotron) 的 `datePublished=2025-07-18T17:39:59.057Z`，即北京 07-19。32B 的数学对照均为 64 条候选：AIME24 GenSelect 与多数票都是 93.3，HMMT Feb 25 为 96.7 对 86.7；沿用 AIMO-2 GenSelect，修改为完整 teacher trace，而非选择摘要。 | 拟 5 分。不是新选择算法或等预算胜出；可以校准多数票／额外模型选择器的保留边界。原文无 full-trace 对 summary 的配对消融，也无净成本。请独立复核本项。 |
| 追加拟入选 | [T-Bank 作者工程原稿](https://habr.com/en/companies/tbank/articles/928956/)的 `datePublished=2025-07-19T17:00:50+03:00`（北京 07-19）；内测零温度 EAGLE 随 batch 增大收益消失，另有俄语 tokenizer 与时延对比。 | 拟 5 分，仅收可复查运行边界，不从不同模型的对比得 tokenizer 的净因果。 |

已收到的校准：IMO 仅收已公开能力评估，不以提交证明文件公开；GLM-V 仅当公开 merge 存在新的 verifier 接口和离线判分与真实环境的分界才入选，按 5–6 分标准审阅，不读取或使用疑似泄露值。CUDA-L1 日期排除、ICML 会期不等于正文首公开均获同意；工作坊定点核批次，不扩全会。以上是准入校准，不是整日签署。

第二批主会话校准：NVIDIA、T-Bank 均按 5 分标准审阅，保同模型 AIME24 无新增、HMMT 有差别，不混淆 Avg@64 和 pass@64 或不同领域候选预算；T-Bank 只保内部、零温、批量变化的局部边界，不当普遍拐点。GLM verifier 留待主会话认定增量及去重，不扩查敏感路径。以上均不构成 DAY 或最终签署。
