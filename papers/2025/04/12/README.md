# Daily Research — 2025-04-12

**规范：** V3

**窗口：** 2025-04-11 ～ 2025-04-11

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T21:39:33+08:00

## 1. 结论

已恢复 04-11 的 CS 原始公告：399 New、50 Cross、257 Replacement 是宽榜数，不是候选数。13 个候选家族完成材料审阅及整日独立验收，标准 4、深入 9（含两项重要修订）；撤回、重复和待证公开日期均不计其中。推理侧，容量稳定不等于延迟 SLO，语义接受和多候选选路也不等于严格保持 token 分布；评价侧，有／无题干与筛后子集是不同协议。Books 共 1 处实际整合、3 项已有覆盖、9 项仅报告。按下列实际查验范围完成，不把历史缺片当无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [实读官方 RSS 和 Research 历史精选](../_sources/daily-20250412/SOURCES.md) | 已检查 | 04-10 BrowseComp 不入窗；仅限实际两路 |
| SRC-ANTHROPIC | [Research、News、Engineering 的历史正式卡各自夹窗](../_sources/daily-20250412/INDEPENDENT.md#anthropic-三目录的本窗日期夹界) | 已检查 | 不外推目录外覆盖 |
| SRC-GOOGLE-AI | [月 Blog、DeepMind p7/p8、Cloud Next 首发与回顾](../_sources/daily-20250412/SOURCES.md#具名原件日级入口和未恢复边界) | 受阻 | Publications 缺逐稿当窗日期，不算零命中 |
| SRC-META-AI | [FAIR 日级覆盖检索、公开稿 04-05／04-17](../_sources/daily-20250412/SOURCES.md#具名原件日级入口和未恢复边界) | 受阻 | 未恢复当窗 FAIR 原档；不能从非时间序 p8 断言完整 |
| SRC-QWEN | [官方 Blog p2/p3](../_sources/daily-20250412/SOURCES.md) 原卡 04-29／03-28 夹窗 | 已检查 | 只限该日期切片 |
| SRC-DEEPSEEK | [04-11 历史官网、API 夹窗、具名外部型号迁移公告](../_sources/daily-20250412/SOURCES.md#具名原件日级入口和未恢复边界) | 已检查 | 已核入口没有本窗技术增量，不视为机构全量 |
| SRC-MOONSHOT | [平台 Blog 04-07／05-06、Kimi-VL 版本比对与 MoonViT 固定树](../_sources/daily-20250412/SOURCES.md#具名原件日级入口和未恢复边界) | 已检查 | 已公开家族不重收；不把固定 artifact 提交时间当公开时刻 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户恢复授权可重开 |
| SRC-ZAI | [现行 Research、发布日志与 GLM-4 作者更新 04-14](../_sources/daily-20250412/SOURCES.md#具名原件日级入口和未恢复边界) | 受阻 | 缺本窗 Research 实档 |
| SRC-BYTEDANCE-SEED | [实际论文及技术数据分页、具名首稿与 API 事件](../_sources/daily-20250412/SOURCES.md) | 已检查 | 04-10 首稿不冒作 04-11 技术发布 |
| SRC-BAIDU-ERNIE | [实页 2026 切片、Baidu 04-25 技术发布与官仓](../_sources/daily-20250412/SOURCES.md#具名原件日级入口和未恢复边界) | 受阻 | 缺目标窗历史技术条目 |
| SRC-XIAOMI-MIMO | 首代公开目录晚于 04-11；核对[首代开源模型、官仓及模型元数据](../_sources/daily-20250412/SOURCES.md#具名原件日级入口和未恢复边界) | 不适用 | 无 |
| SRC-MINIMAX | [官方技术页、01 首发和 Agent 发布夹窗](../_sources/daily-20250412/SOURCES.md#具名原件日级入口和未恢复边界) | 受阻 | 中英文及 Agent 历史切片不全，releases API 403 |
| SRC-ARXIV | [04-11 历史 CS 原榜、主题筛选和版本核对](../_sources/daily-20250412/DISCOVERY.md#日级验收交接) | 已检查 | 范围限已记录的主题与原榜；REBEL 首公开待补，不作零遗漏断言 |
| SRC-OPENREVIEW | [只核 REBEL 具名 Workshop 条目](../_sources/daily-20250412/DISCOVERY.md#日级验收交接) | 受阻 | 原稿入口要求验证；不重试或绕过，不扩大为全会扫描 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Foundation Model Programs](https://arxiv.org/html/2504.07247v1) | 2025-04-11 | 将整请求的模型选择拆到程序节点；2+2+2=6 | 标准完成 | 仅报告：及时标签和代理成本限定结果 |
| [COMET](https://arxiv.org/html/2504.07257v1) | 2025-04-11 | 由可访问的模拟器状态校验对象转移，再另做语言注释；2+2+2=6 | 标准完成 | 仅报告：特权状态访问和共变反例 |
| [Apt-Serve](https://arxiv.org/html/2504.07494v1) | 2025-04-11 | 比较逐层未投影激活与直接 KV，并分开评估混合缓存和组批决策；2+2+3=7 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45：重建起点与宽度](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#恢复代价取决于重建的起点) |
| [HellaSwag 评估有效性](https://arxiv.org/abs/2504.07825v1) | 2025-04-11 | 无题干与更正标签分别挑战分数的构念有效性；2+2+3=7 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66：控制项与度量协议](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合) |
| [浏览 Agent 的动作提交边界](https://arxiv.org/html/2504.07112v1) | 2025-04-11 | 模拟站把开始预订与最后提交分计；2+2+2=6 | 标准完成 | 已有覆盖 `AGENT-WORKFLOW` [Ch81：不可逆提交与确认](../../../../books/part-07-agent/81-workflow.md#task-state-alignment-是每次-dispatch-的前置条件) |
| [SpecReason](https://arxiv.org/html/2504.07891v1) | 2025-04-11 | 推理段级效用分数与内层 token 投机可叠但不等价；2+2+3=7 | 深入完成 | 仅报告：段级配置和评价证据不授普遍新分支 |
| [Scaling Laws for Native Multimodal Models](https://arxiv.org/pdf/2504.07951v1) | 2025-04-11 | 从头训练时，分计融合路径的视觉计算和文本／图像配比；2+2+3=7 | 深入完成 | 仅报告：结论限于比较的模型族与预算估算 |
| [Throughput-Optimal Scheduling](https://arxiv.org/html/2504.07347v1) | 2025-04-11 | 给出特定工作保守家族的稳定阈值，并单独考察延迟；2+2+3=7 | 深入完成 | 仅报告：服务率近似与该策略族的定理不普遍外推 |
| [UniCAIM](https://arxiv.org/html/2504.07479v1) | 2025-04-11 | 同阵列分开减驻留、选读与精细 ADC 计算；2+3+2=7 | 深入完成 | 仅报告：电路模拟和软件 QA 分账，不能推出实机路径 |
| [C-Prune](https://arxiv.org/html/2504.07807v1) | 2025-04-11 | 校准输出分簇并让层内／跨层专家保留配比变化；2+2+2=6 | 标准完成 | 仅报告：特定任务反退，未独立证同训练或运行预算 |
| [Pangu Ultra：深度缩放 Sandwich-Norm](https://arxiv.org/html/2504.07866v1) | 2025-04-11 | 用同深的普通 Sandwich 对照分开 Norm 位置与可学习初始增益；2+2+3=7 | 深入完成 | 整合 `MODEL-TRANSFORMER-LAYER` [Ch17：残差写回尺度](../../../../books/part-02-model/17-transformer-layer.md#尺度几何与训练路径的条件控制) |
| [Lamina v2](https://arxiv.org/html/2405.01814v2) | 2025-04-11 | 重要修订：送端提交也离开 host 同步路径；不重复评分 | 深入完成 | 仅报告：受 PCIe、RNIC 和 Decode 测试边界约束 |
| [MTAD v4](https://arxiv.org/html/2407.09722v4) | 2025-04-11 | 重要修订：从只验最终 beam 到一次验多条中间候选；不重复评分 | 深入完成 | 仅报告：选择改变采样语义，单配置速度不外推 |

## 4. 证据与知识整合

[精确版本、表图和证据边界](../_sources/daily-20250412/EVIDENCE.md)与[独立副读](../_sources/daily-20250412/INDEPENDENT.md)保留逐项依据。

### [Foundation Model Programs](https://arxiv.org/html/2504.07247v1)

§§3–5 给节点配置策略可用的真实标签和局部成本；节点可分开选择后端，任务误差仍相互耦合。Fig. 2 中部分近似计算预算下节点级路由的 F1 较好，最高 F1 却不超过整请求路由和单大模型。F1 与另一任务的准确率不合并；代理成本不包含线上排队或训练反馈，保留为报告实例。

### [COMET](https://arxiv.org/html/2504.07257v1)

§§2–4 从可运行环境的内部状态匹配对象变化，并以符号回归拟合候选转移，再用语言标注变量。Pong 的共变反例说明语义标签和拟合不识别唯一因果状态，自动干预也不是当前结果。只有这种访问条件下的机制证据，不写作视觉端到端的通用世界模型。

### [Apt-Serve](https://arxiv.org/html/2504.07494v1)

§§3–6 对匹配权重、mask 和位置的逐层输入激活重做 K/V 投影，保留直接 KV 为另一选择。OPT-13B/ShareGPT、A100、5 req/s、CV 1，固定 adaptive 时直接 KV → 混合缓存的 SLO 达标率 94.7% → 95.9%；固定混合缓存改调度是另一对照，不能把两者混作一项收益。Ch45 已比较同精度每 token 每层 residual 的宽度与两份 KV 的 `2H_kv d_h`，明确 GQA 可翻转容量结论、投影重建另消耗时间。本报告的配置证据不另写书。

### [HellaSwag 评估有效性](https://arxiv.org/abs/2504.07825v1)

[v1 PDF §§3–5](https://arxiv.org/pdf/2504.07825v1)区分 token 似然与选项生成，去题干后同预测并非准确率不变。作者的 Claude 辅助审看提示可能存在多个合理选项；GoldenSwag 1,525/10,042 是筛后子集，不能把模型在两个人群上的变化解释为智能增减或无污染。Ch66 已把构念、反事实扰动与计分协议分别处理。

### [浏览 Agent 的动作提交边界](https://arxiv.org/html/2504.07112v1)

§3、§4.1 把模拟预订开始和完成区分开。同一 Browser Use 接口的有限样本结果绑定模型、提示与 UI，不反推真实扣费，也不证明某一词触发提交。Ch81 已要求在权限和人工确认边界分开准备动作与不可逆提交。

### [SpecReason](https://arxiv.org/html/2504.07891v1)

§§4–5 由轻模型先提整段、主模型单次 prefill 打效用分；拒绝则主模型返工。同一 token 历史不等于共享两个模型的 KV；内层 exact 投机不把外层语义接受变成精确采样。QwQ-32B＋R1-1.5B 双 A6000 代表子集显示提阈值同时改变时延和准确率，不能取同质量倍数。只留这一具体策略和代价，不另写章节规则。

### [Scaling Laws for Native Multimodal Models](https://arxiv.org/pdf/2504.07951v1)

§§2–5、8 比较从头训练的早、晚融合，计算估算须分辨语言解码器与视觉编码器。低计算预算侧的 loss 排序不外推到大预算、继承预训练 encoder 或任意下游任务；文本比例也改变对照。报告保留训练族中的结果，无跨模型推广。

### [Throughput-Optimal Scheduling](https://arxiv.org/html/2504.07347v1)

§§2–5/Theorem 1 在 iid 到达和请求、给定矩条件、特定工作保守策略族与近似批服务时间下，区分到达 token 率小于或大于满批服务率的情形，不补写等号。CodeLlama-34B/Sarathi 的端到端中位数是另一个实测，不能证明尾延迟、公平或任意在用引擎的稳定性。保留窄定理及使用条件。

### [UniCAIM](https://arxiv.org/html/2504.07479v1)

§§III–IV 的同一 FeFET 阵列，分别做可再次选的行、不可逆覆盖、被选键的较精细读出；点积式不能当已证 cosine 或 dense 等价。576-token/64 ADC 的电路模拟与 LongChat-7B 的两项软件 F1 没有共同端到端分母。留报告，不推导实际部署速度。

### [C-Prune](https://arxiv.org/html/2504.07807v1)

§§3–5 用专家在校准样本上的平均输出分簇，不用摘要的“参数相似”当函数等价。同名义保留数的局部／全局配比在均分和高中 CS 上方向不同，Qwen 名义 20% 剪枝的 HumanEval 仍由 49.40 降至 32.90。剪枝、参数融合、路由与任务微调不能合计为某一机制的受控效应。

### [Pangu Ultra：深度缩放 Sandwich-Norm](https://arxiv.org/html/2504.07866v1)

§2.1 在 Attention 与 MLP 写回前再归一化，只以 `c_branch / sqrt(L)` 初始化这个可学习增益，不缩放 identity。§5.4.1 的 13B／300B token 比的是整套 DSSN 与 Pre-Norm；94 层 1.6B 同 Sandwich 的 Fig.8 去因子对照只支撑局部 loss。在 Ch17 把该例融入残差初始尺度段；[实际写后回执](../_sources/daily-20250412/INDEPENDENT.md#pangu-ch17-实际-post)保留局部验证、增加归约和 checkpoint 兼容界线，不以训练完成线或 NPU 统计授普适稳定。

### [Lamina v2](https://arxiv.org/html/2405.01814v2)

v1 已有 attention 下放、GDR 和接收端 GPU polling；v2 §4.1 的差额是发送也由 GPU 提交给 RNIC。§6.3 的两节点 400 Gbps RoCE 小包往返 33.0/66.6 μs 是当时 FHBN/NCCL 的微基准，不是 v1→v2 的单独收益或含 prefill 的 SLO。Ch55 仍按算子分工和阶段移交分别计状态、同步与恢复。

### [MTAD v4](https://arxiv.org/html/2407.09722v4)

v4 §3.3 对多条中间 beam 读 target 似然，分母是最终 draft beam 同长度前缀的 `q`，最长通过者优先，不是重新按各分支 proposal 做 exact 校正。Theorem 3.8 比较的是有假设的 deterministic exact MTJD；Table 5/§5.3 的单 L40、batch 1 读数也显示质量或能耗反例、接受进度与真实时间可分离，不借旧 v3 配置作同条件差分。

## 5. 缺口与下一步

- **本窗终态保留项** 不用于正面证据、Books 或无遗漏断言；按条件定点重开。[REBEL](https://arxiv.org/abs/2504.07104v1)的 [Scale 作者卡](https://labs.scale.com/papers/rerank_beyond_relevance)标 2025-03-14，与 arXiv v1 提交日重合，不能独立证明当天正文已公开。OpenReview 验证限制不绕过。只接受同期可公开核对的固定技术原稿或带日期的作者发布记录，不先计入候选。R2E-Gym 已证早于本窗公开，Ring-Lite-Distill 报告与 2D-Curri-DPO v1 后续撤回，三者不是等待中的候选。
- Google Publications、FAIR、智谱、ERNIE、MiniMax 只按[已记录的可接受原件](../_sources/daily-20250412/SOURCES.md#具名原件日级入口和未恢复边界)补确切窗口。混元仅在用户恢复授权后检查。各覆盖缺片隔离为本窗终态保留项，不作无命中断言。

## 6. 复核

复核者：Mencius（非本日报告及 Ch17 新段作者）。

结论：通过

[整日独立签收](../_sources/daily-20250412/INDEPENDENT.md#整日非作者签收)核对实际来源和精确窗口、13 项逐项证据、撤回与日期隔离、已有覆盖锚点与 Ch17 实际写后。机器检查 V3 通过，未用其替代语义复核。
