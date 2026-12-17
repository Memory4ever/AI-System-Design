# 2023-12-09 Daily：首批 Books 作者对照

据 `ROADMAP.md` 的现行 owner 和当前工作树。此为作者差额建议，不是独立 PRE 或 POST；未修改 Books，书稿仍由主对话协调。首批全文定位/数值以[日报 §4](../../09/README.md#4-证据与知识整合)为准。

## 建议送写前的窄差额

| 候选与 owner | 现章覆盖、拟加内容及不得外推 |
| --- | --- |
| rsLoRA · `TRAIN-LORA` [Ch30](../../../../../books/part-04-training-system/30-lora.md#学习率alpha-与初始化必须联合比较) | 现章已有有效 multiplier、零因子、方差与学习率分责及 SignSGD 单层条件；该条不是重写其 `η` 法则。独有贡献是固定零 B / 同方差 A 并把 `s=α/r` 和 `s=α/√r` 摆在同一有限 rank sweep（论文 §3 定理 3.2、§4 Fig.2–3）。只加一句为何在大 rank 做缩放对照及固定 optimizer/预算；不把平方根律称通用最优或高 rank 免费，原 `α/r` 仍可用。 |
| Nirvana · `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态) | 现章已有时间表与轨迹、跨请求按近邻借 features 并保 miss 回退；不重写这些。拟补的是同一 donor 不同深度是不同缓存对象，驱逐目标要区分频率与可节省的预期重算；用 v1 §5–7 的相似度选深和 LCBFU，保 8.6→6.9 s 平均、p95/median 1.02→1.21 的两个分母，绝不反推绝对 p95。相似度、索引/持久状态、初始平稳性与输出验证分别付费；条件不合则全部重算。 |
| Moirai · `INFER-TENSORRT-LLM` [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束) | 现章有目标 primitive/融合合法性与局部资源，但不是把可融合子图作为 **异构放置搜索** 的基本单元。§III 算法 1、§IV Fig.10/Table V 可支持把可融合组和单算子作为不同候选图；收益与后端亲和，以及重新可放置的可行域分开。跨机 GPT-3 2.7B 11.48→8.51 min 只为离线放置求解；在线 5.7%/3.8% 最高值不串成一条端到端因果。若 owner 已有异构放置同机制，或所核后端/基线不能限定此差额，留报告，不另写。 |

## 建议仅保留日报

- **LLMCompiler：** `AGENT-WORKFLOW` [Ch81 的部分结果可消费条件](../../../../../books/part-07-agent/81-workflow.md#并行-workflow-需要分离-dagtaskplacement-与-commit)已有从整组屏障降为记录级就绪且分离聚合与 commit 的例子。本文的 planner 是新的 producer 实例，不改变该原则；A.2.2 的 4.00→3.95 s 值留日报，不借总体 ReAct 对照夸大纯 streaming。
- **KOALA：** `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的监督粒度与执行网格分责](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#监督粒度执行网格与状态支持要分别匹配)已有训练对齐粒度、计算形状与推理费用分账；本文 Table 3 的静态层读出与局部反退可作报告证据。除非独核识别厚度/粒度的独有决策，而非同结论的新示例，章内不再加平行例子。
- **Attention Buckets：** `MODEL-POSITION-ENCODING` [Ch13 的频段分支](../../../../../books/part-02-model/13-position-encoding.md#rope的频段与坐标也可以成为设计变量)已解释变频与历史状态身份。该方法有不同的多路推理与输出融合接口，但当前 §5 主要与单路质量对照，未排除额外前向及一般集成，无法在同预算下改变部署选择；保报告暴露位置敏感性，不写可扩有效窗的主张。
- SmoothQuant+、CLadder、Chain of Code 保持原日报判定，不向现行 owner 动笔；前者没有隔离独立任务校准，第二项旧制品未对齐，第三项仅支持良性受控答题。

待非作者判断上述前三个差额和后三个仅报告提案。仅主对话协调下可进写入；实际保存后另做独立写后，日报才标整合。
