# 2025-07-17 日报：候选审阅及续跑位置

北京时间 2025-07-16 自然日。日期入口是[当日 CS 公告原件](https://web.archive.org/web/20250716123305id_/https://arxiv.org/list/cs/new)，以下四项均在 New 栏。保留版本原件与公告的不同责任：原件负责机制和实验，公告负责该次公开通知。不取 abs 页提交时间替公开窗口。下列是作者逐项标准审阅和 Books 初判，不是整日报验收。

## 首批准入复核

独立复核者 Avicenna 实读题摘、窗口和代表性排除，准入校准通过四项：`2507.10613`、`2507.10628`、`2507.11017`、`2507.11507`。`2507.11273` 的 [OpenReview 匿名原件](https://openreview.net/attachment?id=7ehKrxl5hZ&name=pdf)具有相同主机制，但未取得其首公开日期；本窗保留且不将较晚的有日期通知冒充首公开，也不入 Books。只有带公开时间且与同机制版本关联的记录才重开。`2507.10593` 的局域 MCP 并发实现未新增接口、失败或权限语义；报告的吞吐倍率不构成协议收益。`2507.11181` 未提交可迁移机制反例；`2507.10571` 属单领域分类中的已有系统组合，未形成可迁移的新约束。三者不入候选。

## 作者标准审阅

### SF-2025-ARXIV-2507-10613 · Sub-Scaling · 6

[精确 v1 §2.1、§3.1–3.2、Table 1、Fig. 10、附录 A.2–A.3](https://arxiv.org/html/2507.10613v1)。旧拟合把 D 近似成 token 数，混入重复分布后不一定在相同算力下等价；作者把聚类密度代理和重复影响加入 loss 拟合，代价是依赖嵌入、分簇与实验配方。§2.1 的文字称近邻，式子却是相对全局质心的距离；不把它移植为统一密度定义。作者的 20M–7.03B 训练配置并非每档固定 batch/LR；Table 1 的 5B 格子新拟合 MAPE 0.00887，高于基线 0.00757，作者列的更大算力档才反向，不是所有预算均优。密度是经验代理，不是数据 Shannon entropy，也不单独建立数据多样性的独立因果效应。`WORLDVIEW-SCALING-LAW` 的[数据质量小节](../../../../../books/part-01-worldview/07-scaling-law.md#数据质量改变d的含义)已经解释 token 数、重复和有效数据的分离；本项特有拟合与反侧留在日报（仅报告），不让含义不一致的代理覆盖正文。

### SF-2025-ARXIV-2507-10628 · GHPO · 6

[精确 v1 §3.1–3.5、§4.3–4.5、Tables 1–2](https://arxiv.org/html/2507.10628v1)。在线同题组全错时相对优势没有差异；机制是从难组选择实例、用部分解答改写提示后再进行带提示采样，并基于该分支的训练信号更新，不等同把参考完整答案直接当 SFT。作者将 OOD 学习优于 in-domain 当成动机假设；全错也可能只是输出格式错误，故实验有普通 GRPO 预热分支。Tables 1–2 的 Qwen2.5 7B、每题 8 样本、短训练预算且无提示测试条件下，Mixed Base 7B 的 OlympiadBench 0.389 仍低于 GRPO 0.396。额外重采样、提示/验证来源和无提示评估均要计账；不能用同题池当同端到端预算，也不混用 AIME avg@32 与别的 pass@1。`TRAIN-GRPO` 的[难题提示条件与无提示样本对照](../../../../../books/part-04-training-system/33-grpo.md)已有覆盖，核 ADHint 段，不新增近义段落。

### SF-2025-ARXIV-2507-11017 · FOEM · 6

[精确 v1 §3.1–3.3、Eqs. 9–10、§4.1 Tables 2/4](https://arxiv.org/html/2507.11017v1)。先前列量化后的误差补偿会改变剩余列所处状态，原权重的局部重建驻点不能直接沿用；FOEM 在重建代理下纳入一阶残差，不等于可取得真实下游 loss 梯度，也未消除校准。Table 2 的 SpinQuant W4A4KV4、Llama3-8B 下 FOEM+ 的 PIQA 76.0 低于所对照 GPTAQ 的 77.1，C4 11.7 持平、MMLU 56.5 对 56.1，说明平均之外须保任务反侧。Table 4 文称 weight-only、字段却列 W/A/KV=4；不从该表迁移速度比较，也不把作者校准时长当 GPU Decode。`INFER-TENSORRT-LLM` 的[执行计划量化正文](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)已区分 surrogate、遍历更新和部署侧证据，本项留在报告作为选定参考点前提的受限例子（仅报告）。

### SF-2025-ARXIV-2507-11507 · MIRAGE · 6

[精确 v1 §3.3–3.4、§4–5、§7.1–7.6](https://arxiv.org/html/2507.11507v1)。固定的权重/KV 分配容易复现，但 KV 突发时，权重副本、增长中的 KV 与搬运并不具有相同恢复责任。保留 host master 的只读权重可释放 device backing 而无须写回；运行时从 host 按层预取恢复该权重，释放的物理页可给增长中的 KV，既有消费者同步和恢复顺序仍必须明确。原文实测 GH200、vLLM 0.7.3，含 ShareGPT、Alpaca 与仿真混合突发；不是任意 PCIe 配置。§3.4 的逐方向标称带宽不是实测可遮蔽带宽；层算得比搬得快时常驻最低权重仍必要。§7.6 轻负载过度激进可损平均 TBT，不能从 KV 省下空间推出所有负载都加速。`INFER-GPU-MEMORY` 的[联合 HBM 预算](../../../../../books/part-05-inference-system/54-gpu-memory.md#提高利用率)已覆盖共享页提交和近邻双精度分支；是否补出“不改变数值身份的权重借页无需写回，而动态 KV 不可按不可变副本处理”这一条，尚待对真实正文/相邻 Ch45、55 的独立写前核。未写 Books，不能计作已整合。

## 重要版本与窗口限界

- **DroidSpeak，Replacement #572。** [v3 §4.4–4.5／§5.1](https://arxiv.org/html/2411.02820v3)已用同底座和离线敏感层轮廓选择重算、从远端取得 KV/E。不可把远端存取本身算 v4 新机制。[v4 §4.3–4.4／§5.5–5.7／§6](https://arxiv.org/html/2411.02820v4)新增以首个重算层需要的输入 E 状态为关键依赖，重叠其后的 receiver 重算和可复用层 KV 搬运；图 13 仅解释执行次序，图 20 是链路带宽对照。不同网络与排队时延会改变是否值得搬运，绝对收益随带宽变大而减小，不签完全隐藏传输。v4 的八对模型与 v3 的列表不完全相同，前后峰值不可作配对归因。版本明确未来才尝试按网络带宽调 recompute ratio；保存 source/receiver 版本与 prompt、重算层的输入就绪、跨 stream 同步、bytes 和本地重新 Prefill 后验收分开核。初判归 `INFER-KV-CACHE`，Ch55 拥有传输与阶段约束但不重复模型级缓存身份机制；先独核既有跨模型复用是否已涵盖变化，不写书再倒推证据。
- **Nexus，Replacement #762。** [v2 §4.1](https://arxiv.org/html/2507.06608v2#S4.SS1)已经逐算子建模计算饱和和带宽争用，以 KV 占用切优化目标并做 SM 贪心搜索；[v3 §4.1／§5](https://arxiv.org/html/2507.06608v3#S4.SS1)突出 proactive，与旧版的模型预测、滞回、GreenContext 和 70% gate 相同，名称和措辞变化不是已核实的执行机制增量。[Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md)与已经归属的 [07-11 报告](../../11/README.md)有原家族，不重复列入。只否决目前核到的相关变化，不认定版本逐字相同。
- **EXAONE，New #397。** [7 月 15 日韩国研究院 Blog](https://www.lgresearch.ai/blog/view?seq=576)已公开混合通用/推理方式、两种大小、使用方式和 benchmark 比较；[作者仓 News](https://github.com/LG-AI-EXAONE/EXAONE-4.0#news)亦标同日两模型发布。不能把现在导出的 arXiv 跳转当 07-15 正文公开时刻，也不拿 07-16 CS New 盖过先前 asset。已给相邻日期窗口具名链接作定位；不移动已知归属。
- **CoT Monitorability，New #421。** [论文 v1](https://arxiv.org/abs/2507.11473v1)提交 `2025-07-15T16:43:41Z` 不是公开日。[作者本人发布](https://www.alignmentforum.org/posts/7xneDbsgj6yJDJMjK/chain-of-thought-monitorability-a-new-and-fragile)的公开 HTML `postedAt=2025-07-15T16:23:17.588Z`（本窗北京时间 00:23:17.588），是同题作者摘要事件。[AISI](https://www.aisi.gov.uk/research/chain-of-thought-monitorability-a-new-and-fragile-opportunity-for-ai-safety)目录和 [Apollo](https://www.apolloresearch.ai/science/chain-of-thought-monitorability-a-new-and-fragile-opportunity-for-ai-safety)只标 7 月 15 日，不能给文章或全文排序。只核原站日期与非操作评价证据，不读规避内容。待定点处置机构公告日与首公开关系、以及 position paper 是否给出新的独立设计对照。

## 续跑

- 对上述四项做独立证据复核；保留已读 exact-v1 段，不按工作量扩读全文。
- [第二批完整题摘、版本及机构入口](CALIBRATION.md)继续做准入与证据。候选总数尚未冻结，未知条目不得按“无结果”关闭。
- 继续核有信号的重要修订和剩余主题分层；已有日期不移动。完成报告正文与独立日级验收前，本日不是完成态。
