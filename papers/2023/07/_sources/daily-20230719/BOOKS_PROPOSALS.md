# 2023-07-19 日报：Books 只读比较与待 PRE 拟案

以下为只读比较与历史拟稿，实际文字以 Books 为准。[独立 PRE](./BOOKS_PRE_INDEPENDENT.md)批准两个窄位，作者已各写单段并自查，尚无独立 POST。按每处新增段及后空行剔除复算，两章其余字节均与 PRE SHA-256 一致；未改 RetNet。

| 待独立 POST | 精确位置 | 写后 SHA-256（作者读回） |
| --- | --- | --- |
| CPET `SF-2023-ARXIV-2307-07705` | [Ch30](../../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)，写后第 192 行，QST 后 / Rank 前 | `cb6338f125500fb93305194023ef55e15739fcebe78905bd23ce7fe6a9c33b13` |
| FlashAttention-2 `SF-2023-ARXIV-2307-08691` | [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#保留读取语义再改变布局与工作划分)，写后第 1575 行，工作划分引入后 / 相对位置例前 | `053edce43870c75761774f62c0857e21f19680cc170c5b2e637719f87d5d3ae6` |

## CPET / Ch30

- `TRAIN-LORA` [Ch30，QLoRA](../../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)。拟位：QST 段后、Rank 与 target modules 标题前。此处的 QLoRA 在量化基座训练，QST 用独立旁路消费冻结基座逐层读出；[后文跨底座 GIFT 段](../../../../../books/part-04-training-system/30-lora.md)用目标的偏好为源端训练加权，不是将同任务已训练 adapter 作为压缩目标初值、再分开验恢复。这一区别不需要整合 CPET 的所有压缩配方。
- `SF-2023-ARXIV-2307-07705`，实际仅需[精确 v1 §3.3–3.4、§4.2–4.5 与 Tables 2–4](https://arxiv.org/pdf/2307.07705v1#page=4)。

> 压缩冻结基座后，起点也不必固定为随机任务 adapter。一条[受限的 CPET 路径](https://arxiv.org/pdf/2307.07705v1#page=4)先在未压缩底座训练同一任务的 adapter，若目标层形状和更新坐标仍兼容，就把它作为压缩底座的初值；压缩后继续适配，并另外比较是否要加恢复模块及教师信号。这不是可不经验证把旧 adapter 挂到任意压缩基座上，也不是 QLoRA 在压缩底座直接开始训练。T5-3B 局部对照中，混合压缩后的 SQuAD EM 提升而 F1 略降，非结构剪枝例的蒸馏也不是对恢复模块的单调改进。全底座训练、继续适配、额外训练参数和运行时恢复路径分开计费；目标坐标、任务质量或总成本不合时，保留在目标底座直接训练的对照，不以模型体积替实际速度。<!-- source-family:SF-2023-ARXIV-2307-07705 -->

## FlashAttention-2 / Ch49

- `INFER-TENSORRT-LLM` [Ch49，保留读取语义，再改变布局与工作划分](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#保留读取语义再改变布局与工作划分)。拟位：该小节引导段后、相对位置项示例前。按协调意见，不再拟写按 Q 行减少前向通信；Ch49 已讨论输出轴分责，向量机段还用每 lane 独立 Q 统计消除水平方向归约。唯一待核差额是反向列块驱动时 `dQ` 成为多写者，原实现的跨 block 原子归约与其取舍；下邻相对位置分支的唯一写者/bucket 梯度是不同依赖。如果现文已有这条具体 `dQ` 反例，撤整案，不改换角度强行补写。
- `SF-2023-ARXIV-2307-08691`，实际仅需[精确 v1 §3.1–3.3、Figs. 2–3、§4/Table 1](https://arxiv.org/pdf/2307.08691v1#page=7)。

> 前向的输出行有独立写者，不代表反向的查询梯度也有同样所有权。[FlashAttention-2 v1 的反向](https://arxiv.org/pdf/2307.08691v1#page=8)按 K/V 列块分给不同 thread block，同一 Q 行的 `dQ` 含多个列块各自算出的 `dS·K` 项；原实现对 `dQ` 做跨块原子加。因而不能把前向省掉的跨 warp 归并移作反向预算：此处分工以原子更新、浮点累加顺序及可能的竞争换列块并行，具体费用要按 shape 和实现单验，不能从训速或前向 kernel 数字倒推。<!-- source-family:SF-2023-ARXIV-2307-08691 -->

## 不写：RetNet

`MODEL-LONG-CONTEXT` [Ch22，固定预算、查询时点与训练信用](../../../../../books/part-02-model/22-long-context.md#固定预算查询时点与训练信用) 的 SSD 段已完整给出输入决定写读、每头标量衰减连乘、块内零初态并行、跨块边界状态 scan、加回块内贡献和同一有限状态 Decode。前面另有线性读写的矩阵形状、小分母与非 softmax 边界，后面已有固定容量与回读边界。RetNet 的常数头衰减是历史实例，没有必要重写这一论证；实测和架构名留日报。
