# 2024-01-30 Daily：Ch37 与 Ch76 写前独立复核

复核者：主协调者（非日报作者）。来源窗北京时间 2024-01-29。两项在原榜 New #37 / #206；只签下面可采用的差额，不替代其它候选、来源或实际写后复核。

| 材料与唯一 owner | 现文差额及受证边界 |
| --- | --- |
| [模型与硬件协同](https://arxiv.org/html/2401.14489v1) / `TRAIN-TENSOR-PARALLEL` | [Ch37 当前 TP degree 段](../../../../../books/part-04-training-system/37-tensor-parallel.md#tp-degree-的约束)是先给定模型再按整除、local GEMM、KV 复制、互联和 reshard 选择。v1 §III/Table II 把相近全局 FLOPs 写成随模型参数和 TP 变化的局部矩阵；§V/Fig. 5 V100/A100 的 tile/wave 是实测针对具体 shape 的解释，不是通用倍数。§VII-A 的 Summit 六卡节点和下游 2/4/8 卡例提供反向约束：模型尚未冻结时，先为不同训练及部署目标枚举各自可用 layout，再把候选结构是否同时存在合格路径纳入模型宽度/头/FFN 选择。各目标不必物理 TP 度相同；GQA/KV 复制、通信、质量和速度须实测。SwiGLU 8/3 是参数配比起点，tile 形状不是规则常量。批准融入原 TP degree 末段，不在 Ch36 重复，不把微测等同端到端。 |
| [The Power of Noise](https://arxiv.org/html/2401.14887v1#S5) / `AGENT-RAG` | [Ch76 实际 reader 诊断](../../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口)已有 no evidence/full/retrieved/oracle 对照，后文的难负例则是训练支持标签。v1 §§4–5/Tables 1–2 在 gold 保持时分别加入相似但不支持的检索文档与无关随机文档；Llama2 远位置的相关无答案格下降，随机四份的同 near 格 MPT 与 Falcon 方向不同。NQ-open/Contriever/4-bit/greedy、生成上限 15 及字符串命中都限制原结果；排除了截断，篇数不等于 token 数，不能由分数给噪声因果、引用质量或荐线上填随机文档。批准将“固定支持且等条件区分近似非证据和非相关占位，另检查位置与谁实际留在 context”作为 reader 诊断设计，控制严格程度须标为工程建议而非原文已有。 |

本轮仅授权上述差额。共享文件使用原段落窄改，保留运行前已有的其它写入；之后由非写者复核实际段落、精确证据、§3/§4 镜像和相邻衔接。
