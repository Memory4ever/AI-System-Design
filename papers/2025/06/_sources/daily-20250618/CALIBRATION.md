# 2025-06-18 Daily：首批准入与停止口径

窗口：2025-06-17 北京时间自然日。此处为作者提出的少量样本，不是整日筛选结果，也不代替独立准入签收。

| 原始材料 | 建议 | 约束 → 可核增量 → 拟改变的判断 |
| --- | --- | --- |
| [CloudMatrix384 v1](https://arxiv.org/abs/2506.12708v1) | 入，3+3+2=8 | 预填、解码、KV 与 MoE 通信不是同一扩容瓶颈 → 作者实现三角色独立扩缩、UB 直连下的 EP320 与流水重叠 → 必须联合计算 fabric、KV 服务和 placement 的预算，不能照搬 GPU 吞吐比较。 |
| [HarMoEny v1](https://arxiv.org/abs/2506.12417v1) | 入，2+2+2=6 | 静态 Expert Parallel 受热点卡限制 → reroute 到空闲设备与异步 expert prefetch 同时使用 → 何时值得用搬运和临时驻留换少等 straggler，而非把调度收益视作常数。 |
| [Turning Down the Heat v1](https://arxiv.org/abs/2506.13681v1) | 入，3+1+3=7，纠错 | sampler 家族容易被调参预算混淆 → 复查原人评/统计、匹配 benchmark 搜索自由度 → 既有数据不足以宣布 Min-p 支配其他 sampler；也不命题反转为 Min-p 无用。 |
| [Equal-resource MoE v1](https://arxiv.org/abs/2506.12119v1) | 入，3+2+2=7 | 通常按活跃参数或训练 FLOPs 配平 → 额外配平总参数和唯一训练数据并扫描激活比例 → 在权重存储也受约束时不能先验排除 MoE，但结果不是部署成本定理。 |
| [Diffusion inference-time scaling plateau v1](https://arxiv.org/abs/2506.12633v1) | 入，2+1+2=5 | Best-of-N 可能默认引用外部打分器研究 → 在不引入额外模型的噪声优化上比较搜索预算与平台期 → 不把外部 evaluator 条件下的扩展性直接外推。 |

以上 DOI 的 v1 提交均处于美国东部时间当期周五 14:00 后至周一 14:00 前；按 arXiv 规则最早界为 2025-06-17 00:00Z，DataCite 同 DOI 的 `registered` 分别为 02:43:56Z、02:37:01Z、03:07:09Z、02:30:05Z、02:42:10Z；两界均属于北京时间 6 月 17 日。另核 [官方分类公告快照](https://web.archive.org/web/20250617131712id_/https://arxiv.org/list/cs/new)；提交字段不当作公开时刻。首批原文仍须继续检查对照、预算与反证。

同批代表排除（均查 v1 完整摘要或发布核心，不以当前 v3/v5 内容回填）：

- [Discrete Diffusion Survey v1](https://arxiv.org/abs/2506.13759v1)，主题相关但 v1 摘要所列为数学框架/方法分类与已有成果汇总；没有把引用的提速当作新的可比证据。
- [Levels of Autonomy v1](https://arxiv.org/abs/2506.12469v1)，把用户角色与 agent 能力分开有启发；五级交互分型、证书应用构想和评估设想没有给出新的可执行权限协议或可靠性证据。
- [SheetMind v1](https://arxiv.org/abs/2506.12339v1)，图表产品里加入拆任务、BNF 结构化动作和反思验证是域内实现；精确 v1 的结果未给出足以改变通用 workflow 判断的失效边界，不将后年更名的后版混入本窗。
- [Gemini 2.5 Pro/Flash GA](https://developers.googleblog.com/en/gemini-2-5-thinking-model-updates/)，作者明确两者分别不变自 06-05/05-20 preview；GA/价格调整不作新模型贡献。Flash-Lite preview 及默认预算策略另判，不与二者混同。
