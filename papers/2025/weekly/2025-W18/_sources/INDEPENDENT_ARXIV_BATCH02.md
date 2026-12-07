# 2025-W18 · arXiv 第二批独立复核

复核者 `/root/weekly_projects`，2026-12-02 北京时间。未撰写本批作者记录或 Ch55 书稿。复核范围包括 26 个候选的 v1 日期夹界、10 篇的证据与 Books 判断、Comparative UQ 的对照配置，以及 EcoServe 在 Ch55 的实际写入。[作者筛选与核验记录](./ARXIV_DELTA.md)

## 日期与来源

对 [26 个精确 v1 的原始元数据](./ARXIV_PRIMARY_02.json.gz) 逐项核对 ABS 的 `Submitted`、DataCite 的 `arxiv.content` 客户端与 `findable` 状态。用作者记录的官方公告日下界与登记上界换算北京时间，14 条同落 04-29，10 条同落 04-28，另 2 条跨日。核读 [12 类官方月索引及定点公告快照](./ARXIV_DISCOVERY_02.json.gz) 的切片、分类来源角色及跨日反例。日期结论适用于所查版本的 arXiv 公开夹界。其他渠道的更早公开需按同族、同一技术增量另核。

- PARD `2504.18583v1` 的夹界为 04-24 08:00 至 04-29 11:06:52。[AMD 04-03 技术说明](https://www.amd.com/en/developer/resources/technical-articles/accelerating-generative-llms-interface-with-parallel-draft-model-pard.html)已公开 parallel mask prediction。条件化掉落训练的精确 v1 增量仍缺可归期上界，暂不入选。
- BadMoE `2504.18598v1` 的夹界为 04-25 08:00 至 04-29 11:07:15。[04-29 cs.AI 公告快照](https://web.archive.org/web/20250430040112id_/http://www.arxiv.org/list/cs.AI/recent?skip=233&show=250)的 cross-list 已显示 v2，无法定出 v1 首日。用途限于防御性的模型供应链评估，暂不入选。

## 十篇 exact v1 的证据与 Books

| 来源与已读范围 | 支持的结论、反侧与处置 |
| --- | --- |
| [EcoServe](https://arxiv.org/html/2504.18154v1) §3.2–3.5、Alg. 1/2、§4 | 单实例交替执行较长的 P/D 时段，执行实例持续保存 KV。多个执行副本错开 prefill，入口结合 decode 进度、累计 TPOT 余量、预估 TTFT 与容量选择接收实例。调整 macro instance 的控制关系与已有 KV 的运行位置分别核。Alg. 1 明示先检查当前实例，推进到下一实例后直接转发，不能从中推出所有路线均经过硬约束。§3.3 比较口径中 TTFT 含阶段切换等待，TPOT 自切换后计。L20／10 Gb Ethernet、A800／25 Gb RoCE 和具名模型的原型对照中，短输入 Alpaca 存在 NoDG 相当或略好。`2+2+3=7`，深入。`INFER-PD-DISAGGREGATION` Ch55 可仅吸收跨副本滚动激活与原实例 KV 留驻。 |
| [Streaming, Fast and Slow](https://arxiv.org/html/2504.17999v1) §3.2、§4.2、§5–6 | §3.2 首个试验招募 100 人，排到 79 组有效配对，剔除条件包括在较复杂文本上偏好更快速度，方向性结果受筛选影响。§5 是另一个 200 人试验。生成后的复杂度信号可改呈现速度。只有对后续生成施加服务端控制才可能改变计算分配，论文的 WPS 是模拟代理，未验 SM/KV 释放、并发 decode 尾时延及公平性。`2+2+2=6`，标准。`INFER-SCHEDULING` Ch56 的 Reasoning Budget 讨论调度与评估身份，已查章节无明确相同的人类阅读速度回压机制。按有限模拟证据仅报告。 |
| [PCCL](https://arxiv.org/html/2504.18658v1) §4.1–4.3、§5.2、§6.2 | 按本地 GPU 位置分组后将组分布到 NIC，节点内外分别选择通信路径。AllGather 末尾转置以恢复全局 rank 顺序，ReduceScatter 逆向组织。Frontier 的 128／256 GCD 下 RCCL 与 PCCL 若干对照接近。Perlmutter 256 GPU 的训练对照中 NCCL 约好 6%。7B／13B ZeRO-3 对照度量 batch time，版本、拓扑、规模和消息形状决定边界。`2+2+2=6`，标准。Ch36「拓扑映射为什么不能事后处理」已有覆盖。 |
| [VLM Training Data Audit](https://arxiv.org/html/2504.18349v1) §3.1–3.4、§4.1–4.3、§5 | LLaVA-1.5、LLaVA-OneVision、Cambrian 与 Molmo 的同来源已知训练／测试成员配对，先用 blind classifier 和 WiRED 查可分性。ChartQA／InfoVQA 仍有残余可分性，同来源并不能证明 i.i.d.。所测 COCO 条件下若干方法接近随机，BER 估计适用于所选特征和条件。仅采用防御性设计与负结果。`2+2+3=7`，深入。Ch72「Membership Signal 必须先通过可识别性审计」已有覆盖。 |
| [Fast-Slow Thinking](https://arxiv.org/html/2504.18458v1) §3.1–3.3、§4.1–4.7 | 题目复杂度代理参与数据选择和长度调节，有限 rollout 的答对比例参与 reference KL 调节。§3.2 对复杂度和推理长度关系的叙述不一致，§3.3.2 的反比例表述与印出的有界仿射系数不同。保留两个信号的职责与对照。§4.5 Table 6 使用长度奖励后，MathVision 由 31.5 至 30.6，实际以 Qwen2.5-VL 与数学视觉任务为界。短输出本身不证服务时延。`2+2+2=6`，标准。Ch33 已有长度驱动力与 reference 约束分别验收的分支。 |
| [Adaptra](https://arxiv.org/html/2504.19232v1) §3–5、§7.1、§7.4–7.5 | 运行时调前向 warmup 来吸收通信抖动，预算受 GPU activation 容量和 CPU offload 成本限制。将部分慢路径的传输进度交给 CPU，仍受依赖与完成顺序约束。128 H800／400G IB 的实验含人工延迟、RNIC 故障，60B 全走 CPU 的约 17% 额外成本提供反侧。`2+2+2=6`，标准。Ch38「Runtime Variability 下由 Readiness 取得 Dispatch Authority」和 Ch36 的 CPU 通信进度分责已有覆盖。 |
| [Learning to Drive from a World Model](https://arxiv.org/html/2504.19077v1) §3.1、§4.3–4.6、§5.1–5.4 | Policy 消费自身闭环 rollout 的观测，在对应状态学习未来锚定模型给出的动作。需区分重投影观测、learned rollout、开环轨迹误差和真机。MetaDrive 使用 24 个回中与 20 个变道情景，实地仅由学习的 policy 控制横向转向，纵向是经典 ACC。无完整驾驶自治和安全结论。`2+2+2=6`，标准。Ch25「从平均预测误差到分层的 Rollout Admission」和「Imagined Rollout 只有经过校准，才能进入控制」已有覆盖。 |
| [GVPO](https://arxiv.org/html/2504.19599v1) §3.1–3.5、Theorem 3.1/3.3 | 定理 3.1 绑定 `πs=πref` 的总体最优，推广必须保持相应支持集。经验损失 `1/(k−1)` 是给定 prompt 的样本方差校正，依赖组内采样假设。v1 无实际收敛、成本或性能结果。`2+1+2=5`，标准。Ch31 已承载理想 KL 约束与 reference support。此方差形式仅报告。 |
| [RAG safety](https://arxiv.org/html/2504.18041v1) §3–5、§7、Limitations | 11 个模型中安全评价变化随检索路径而变，联合验收需固定模型、检索和任务设置。个别模型的“不下降”与未能消费文档信息混淆。保留检索组件与模型联合评估的防御结论。`2+2+2=6`，深入。Ch72 的信任边界和 RAG 声明分层已有覆盖。 |
| [DREAM](https://arxiv.org/html/2504.18053v1) §3–4、§5.1–5.3、§7、Table 4 | 对图文来源风险及联合语义分别评价，正常需求的拒答与有效性分测，适用域限已测图文与模型。Table 4 的 Effective 为 Base 82.63、DREAM 79.04，无法推出维持全部能力。只保防御性联合风险验收。`2+2+2=6`，深入。Ch72「图文输入的控制通道与联合语义」已有覆盖。 |

## Comparative UQ 配置纠正

[2504.18346v1](https://arxiv.org/html/2504.18346v1) §V、Table V、Appendix A 明列 TriviaQA、TruthfulQA 两个数据集。v1 摘要称六种相关方法，Table V 按模型使用不同组合，同一模型最多有五个配置。正文不支持第二批候选段旧写法的三数据集或七方法。该论文虽以综述命名，确实有作者对照。例证为 TriviaQA Llama-3.1-8B 的 Platt Scaling ECE 从 few-shot 0.046 到 0.013，而该组 AUROC 从 0.532 到 0.495，需分开解释校准与排序。不同模型可访问的信号、样本筛选与长文本答案正确性代理也须限定。此处只校正读到的结果和配置，独立 Books 判断待主作者提出具体命题。

## Ch55 写后检查与余项

[Ch55 共驻与分离之间](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用) 新增的 EcoServe 两段与原文 §3.2–3.5 和 §4.2 一致。保留了相位协调、原执行实例 KV、预测与状态上报、短输入反侧、回退路径。相对 Git index 的单个 hunk 只有 Semi-PD 两段与 EcoServe 两段。邻近原有 2026 来源段落保留，目标文件 `git diff --check` 通过，index blob 为 `7fe9a639c03ff96681f6812660dfb0c9eb6c482d`。

本次初审后的正文与 Books 全审余项为 `2504.17950`、`2504.18085`、`2504.18274`、`2504.18346`、`2504.18735`、`2504.19191`、`2504.19277`、`2504.19298`、`2504.19314`、`2504.19333`、`2504.19373`、`2504.19444`、`2504.19445`、`2504.19457`。其中 `2504.18346` 已定点核上述正文与对照边界。[独立续审](./INDEPENDENT_ARXIV_BATCH02_REMAINDER.md)关闭其中十项、核两个补发候选，并恢复 ICPC 同族的窗外公开日期。两篇跨日条目的日期仍待相应旧版本原公告或最早公开凭证。
