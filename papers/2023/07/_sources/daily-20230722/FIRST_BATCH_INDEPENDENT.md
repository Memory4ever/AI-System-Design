# 2023-07-22 Daily：首批非作者校准

复核者：主协调（非 07-22 作者）。通过四项首批准入，以下精度修正留给作者，不代全日 §6 或 Books 决策。

实际读 [窗前段旧榜](https://web.archive.org/web/20230720160253id_/https://arxiv.org/list/cs/new)、[07:02:22Z 当榜](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new) 与 [15:41:02Z 当榜](https://web.archive.org/web/20230721154102id_/https://arxiv.org/list/cs/new)：三者槽位 518/678/678。四个 ID 不在旧榜，在两份当榜分别同为 #160、#278、#333、#396。日期取榜日，非作者提交秒。

| 榜位 / 证据 | 判定及更正 |
| --- | --- |
| #160 [EMQ v1 §§3–4/Table 4](https://arxiv.org/html/2307.10554v1#S3) | 6 分。425 是测过的随机 PTQ bit 配置数，使用这些读数给候选代理算 Spearman@top-k，再择代理；复用代理评估不消除一次性基准测量成本。Table 4 的 BOPs、模型存储和准确率是所报 ResNet-18 配置，不直接支持端侧实测延迟，保留报告实例。 |
| #278 [Meta-Transformer v1 §3.2–3.4/Table 3](https://arxiv.org/html/2307.10802v1#S3.SS2) | 7 分。确认冻结图像预训骨干和各输入 tokenizer、任务头是不同参数边界，也不是用 12 种模态的配对数据共同学习跨模态对应。在文字 SST-2 上冻结 B16 为 54.6%、继续训练为 81.3%；不从其任务接口推出语义对齐、无代价迁移或普遍共用。窗前同名页面具体证明另由作者收口；不把仓创建当全文日。 |
| #333 [FLASK v1 §§3、5/Tables 2–3](https://arxiv.org/html/2307.10928v1#S5) | 6 分。12 技能，每题相关标注加其特定 rubric。Table 2 是人机相关（所用 GPT-4-0613 Pearson 0.685）；Table 3 人-人/机-机 Krippendorff alpha 与人机 Pearson 两类量尺，不能把 0.833 读成人机一致。易读和简洁相关性较弱，而逻辑正确、常识较强；局部相关不授权代替人评。 |
| #396 [L-Eval v1 §5.4/§6 Tables 2–3](https://arxiv.org/html/2307.11088v1#S5.SS4) | 6 分。411 文档、逾 2,000 人工检查 QA 与**裁判对比的人评实验**是不同事项。§5.4 仅给 12 文档/85 题的人评设计并称结果将公布；长度偏好由作者受限观察和 Table 3 的长式基线支撑，不写成已有人评结果。Table 2 依 benchmark 和检索输入条件，不能证明更长输入始终差或可用等于有效理解。 |

代表性排除：#6 为模型任务分类综述，完整题摘无新可复查机制；#98 明确为降水临近预报、#171 明确为具体施工资源控制，不因潜扩散或数字流程改作模型/平台机制。#80 IncDSI 的 [PMLR 确版](https://proceedings.mlr.press/v202/kishore23a.html) 与 [卷提交](https://github.com/mlresearch/v202/commit/2b93c4af27abbb7dd9406219ca3b815ecb3243c7) 支持确有同稿早日期反证、暂不进正表；不在缺同期可访问正文时冒称该元数据是上线时钟。余项不包含在本回执内。
