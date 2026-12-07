# 2025-03-10 Daily：独立复核

复核者：主协调 Codex（非当日报作者）。仅北京时间 2025-03-09；阶段回执。

## 首批准入、证据与代表排除

- **AIBrix v0.2.1：准入与实现通过。** 独立读取 [GitHub 精确 release](https://api.github.com/repos/vllm-project/aibrix/releases/tags/v0.2.1)，发布时钟 `2025-03-09T13:25:02Z`，不是草稿、预发布或 commit。独立取 [v0.2.0→v0.2.1 完整变更清单](https://api.github.com/repos/vllm-project/aibrix/compare/v0.2.0...v0.2.1) 为 ahead/4 个 commits；按命题定点读 router、cache、autoscaler、gateway：Fleet add/delete 调用 HTTPRoute 创建/删除，worker 被排除，autoscaler 两个入口按 head 标签收窄；流式请求在 `user.Tpm != 0` 分支检查 `include_usage`，没找到实际终态/中断流计量实证。通过 2+2+2=6 与局部重大接口差分处置。
- **AIBrix 的已有 Books 覆盖通过；旁证硬件口径须明确。** [Ch53](../../../../../books/part-05-inference-system/53-kserve-llm.md#多节点分布式-replica)给一个分布式 replica、leader/worker 和 group readiness 的区别，下一小例进一步区分四个独立副本与一个四 worker 副本；现版本只是一个工程例子，不改书。头节点是端点/指标代理，不认证 group readiness。[原团队部署文](https://aibrix.github.io/posts/2025-03-10-deepseek-r1/)自身区分 16×80GB 的容量表述与测试实例的两台、每台 8×96GB H20；不要把前者改称作者实跑配置。未运行框架、未核实任何 SLO 或净加速。
- **arXiv 边界和 Vision-R1 排除通过。** 按[同期官方排程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，纽约 03-09 20:00 EDT 才对应北京 03-10 08:00；本窗没有常规日榜。重取 [DataCite 精确登记区间](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-03-08T16%3A00%3A00Z%20TO%202025-03-09T15%3A59%3A59.999Z%5D&page%5Bsize%5D=100) 为 0；这只补 v1 登记检查，不推无任何异常公开事件。[Vision-R1 v1](https://arxiv.org/abs/2503.06749v1) 03-09 20:06:45Z 才提交；[精确 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2503.06749) 为 `arxiv.content/findable`、`2025-03-11T04:05:43.000Z`，与适用公告下界同在北京 03-11，作者仓库日期不能反推 arXiv 已公开。
- **OpenManus-RL 数据包：维持排除。** [作者原数据卡](https://huggingface.co/datasets/CharlieDreemur/OpenManus-RL)的标签、引用和说明确认是训练轨迹聚合供 SFT；不是 RL rollout、训练运行时或独立模型评估结果，不为贡献排除再追至精确首公开分钟。

## 更正、来源与整日结论

- 已读回实际 §4：区分作者的运行实例（两台、各 8 张 96GB H20）与文中的 16×80GB 容量说明；不采用 SLO、吞吐或最小资源猜测。仍是一个发布家族和 Ch53 已有覆盖，没有新写入。
- OpenAI 已实际读取原始 Research Index 旧档的 Mar 10→Feb 27 跳段；Seed 旧官网内嵌字段，原数据 `1740931200000`→`1741536000000`，分别为北京 03-03 和 03-10，且 Seedream 卡在旧稿正文渲染为 03-11；两种日期均不进本窗。DeepMind 的 KiVA→TIPS 夹窗、Google 月博客可见项及 Kimi 的 Muon→价格公告已交叉检查。Anthropic 核作者所保存旧 Research/News 可见片段，不把当前站补洞或这次重放超时当作零命中。
- ZeroSumEval 对比图标签不是 release；[PR #64 平台记录](https://api.github.com/repos/ZeroSumEval/ZeroSumEval/pulls/64)独立读到 `2025-03-08T22:01:39Z` 合并、单文件模型池可视化脚本，不是首公开基准。随后读取文件列表及 #65 时 API 实际被限流，未绕过；#65 细节只保留作者读取的目录/版面差分，不将本次抽样称为两项均独立重读。已对比 arXiv demo 和主体精确 v1，最早提交都不在窗；不把当前 Meta 官方仓库的日期倒写为当时公开。代表排除共核三项：Vision-R1 的日期、OpenManus-RL 的训练数据贡献、ZeroSumEval 图题与仓库提交。普通非目标条目不逐项复核。

结论：**通过实际核查范围**。本日确证的 AIBrix 事件证据和 Books 处置通过，日级日期、必要来源的检查范围和有限外部保留项已区分。Google Research、FAIR、智谱、文心、MiniMax 的历史目录缺口，以及可能影响 ZeroSumEval 判定的带日期正式版本，只在取得当期原件时定点重开；混元用户停查不重试。以上保留项不支持正面证据、Books 或无遗漏断言。由该日报作者同步终稿并运行 V3 校验，不代签技术复现。
