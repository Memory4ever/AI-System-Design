# 08-28 · arXiv 原榜与首批校准

日报只覆盖 2025-08-27 北京自然日。按本日合同重新加载日频范围，正常[档案定位](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250827120000)首个连接超时，之后同入口正常返回指针并实取[原榜](https://web.archive.org/web/20250827120057id_/https://arxiv.org/list/cs/new)，页头 Wednesday, 27 August 2025。HTTP 200，解压原件 2,426,539 bytes，SHA-256 `cae66776480d84f831a3ebfd8b836aea7610f7fb32101122a57217ca4410059e`；442 New、46 Cross、319 Replacement，807 个唯一 ID。捕获时点不是逐项公开分钟。不用 Catchup，不启动混元。

| 榜位与固定对象 | 首批提议，等独立校准 |
| --- | --- |
| #143 [OwlCap v1](https://arxiv.org/abs/2508.18634v1) | 核运动和细节补齐数据的差异，以及双向单元评分能否控制空泛或幻觉；SFT 数据变化和 GRPO reward 不能一起归因，仅看良性视频评价。 |
| #164 [MUA-RL v1](https://arxiv.org/abs/2508.18669v1) | 只取模拟用户状态（静态回答对照、反馈和最终目标分开）及良性交互的评价口径，不取工具执行、危险案例或操作。看独立模拟器对照和 rollout 总费，不从模拟用户推出人群或线上可靠性。 |
| #167 [MoE sparsity and reasoning v1](https://arxiv.org/abs/2508.18672v1) | 分开固定训练计算下总参数、活跃参数、top-k 和任务准确性。已有 ICML workshop 线索，先核可能更早的公开原件/实际新差额；不从会期或现在的公开状态倒推。 |
| #207 [SISO v1](https://arxiv.org/abs/2508.18736v1) | 语义结果缓存要付错误复用和过期成本，并把覆盖阈值与负载对应；核语义错误、采用预算、SLO 及对照，不混作 prefix KV 或无损复用。 |
| #220 [UltraMemV2 v1](https://arxiv.org/abs/2508.18756v1) | 查找式稀疏表示与专家前向的访存、活跃密度和质量比较是不同账；核此前 UltraMem 的机制已有项、V2 的具体变更、同算量是否含查找及不同长窗量尺。 |
| #264 [ConfTuner v1](https://arxiv.org/abs/2508.18847v1) | tokenized Brier 的严格 proper 性限于定义的报告与事件，进一步区分实际准确率、概率校准及级联系统效能；核受测良性非高风险问答和对照，不引入医疗等应用判断。 |
| #363 [CARMA v1](https://arxiv.org/abs/2508.19073v1) | 共置准入分账 GPU 内存预测、干扰限制及可恢复；核 trace 是否来自线上还是以真实统计模拟、预测误差、拒答/重开与端到端费用，勿引用摘要速度作为实网结果。 |
| #437 [MemoryVLA v1](https://arxiv.org/abs/2508.19236v1) | 只有能独立分开读入长期观察状态的评价才提议；核内存移除的匹配邻组、单次与长窗回合而非具体动作/控制实施，不推出安全界限。 |

代表排除：#75 是面向 Yahoo anomaly benchmark 的领域训练，完整题摘没有大模型优化或推理接口；#230 披露中文特定语法纠正分数，没有可分离的新更新机制。后续按正式日报完成有界题名和修订候选、来源与独立准入；本页不是候选或已验收日报。
