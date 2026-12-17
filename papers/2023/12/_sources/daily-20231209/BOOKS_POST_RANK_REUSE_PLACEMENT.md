# 2023-12-09 rsLoRA / Nirvana / Moirai 独立 Books 写后复核

复核者：本对话（非本日报作者，未写三处 Books）。只验 [PRE](BOOKS_PRE_RANK_REUSE_PLACEMENT.md) 所列实际段落及紧邻正文，不代日报 §6。

结论：通过

## rsLoRA｜Ch30

- 实读 [学习率、Alpha 与初始化](../../../../../books/part-04-training-system/30-lora.md#学习率alpha-与初始化必须联合比较)：前段区分有效缩放与学习率对双线性更新的不同作用，新段分开 rank 容量与固定 alpha 下的缩放，后段接有限模型的 alpha/LR 联合搜索。保留同 rank、匹配搜索预算的普通缩放对照及较低 rank 的退路，不把放大 alpha 当作提高学习率。
- 对照 [v1 §3 定义 3.1／定理 3.2](https://arxiv.org/html/2312.03732v1#S3)、[附录 A](https://arxiv.org/html/2312.03732v1#A1) 和 [§4 Fig. 2–3](https://arxiv.org/html/2312.03732v1#S4)：定理是零 B、A 独立同分布且零均值和秩无关方差、规定输入矩及反向量级条件下，基于 SGD 递推、对初始化取期望的随秩渐近结果。Llama 2 / OpenOrca / AdamW 的实验是另一层证据。正文只用它解释量级，不把它写成有限秩、任意优化器或泛化保证。

## Nirvana｜Ch24

- 实读 [Cache 小节](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)：前段是同一请求的刷新与自适应步长，本段改问跨请求借谁的状态、从哪个去噪步接续，后段是视频的分阶段近似复用。没有把跨请求的近邻状态当作同一轨迹的缓存，也保留新条件修正与独立质量验收。
- 对照 [v1 §§5.3–5.4](https://arxiv.org/html/2312.04429v1#S5.SS3)：近邻检索和选择去噪步是两决策；LCBFU 的 `f_i × K_i` 是单个中间状态的频率与可省步数代理，不是净 GPU 时间。目标深度被逐出时，原型取不超过所选深度的最晚可用状态；正文保留更早合格状态和从噪声开始两种退路。核 [Table 2](https://arxiv.org/html/2312.04429v1#S7.T2)：6.9/8.6 秒为均值，1.21/1.02 为各自 p95/median，不能据此算绝对 p95；书稿未搬这些数，明确另外计检索、存储、剩余计算和尾延迟。

## Moirai｜Ch49

- 实读 [融合范围与调度粒度](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束)：从前段离线生成 kernel 切换到按后端规则组图后再作放置，后面交给 lowering 的验收边界；明确不是 TensorRT-LLM 的现有功能。正文保留后端更换时重验与退回细图、已验分片，没有把粗图说成保留原图所有切法。
- 对照 [v1 §III 算法 1、输入 profiling 与 MILP](https://arxiv.org/html/2312.04025v1#S3) 和 [§IV Fig. 10／Table V](https://arxiv.org/html/2312.04025v1#S4)：按融合规则和连边合法性先缩图，再消费设备显存、任务依赖、计算和通信代价；融合后的组是单个放置节点。GPT-3 2.7B 的 11.48→8.51 分钟是离线生成放置，5.7%/3.8% 是两种互连下各自最大的端到端推理时延降幅，不能当同一测点的联合提速。正文正确要求分开结算，也没声称对原图或线上调度通用最优。

三条 source-family 标记在 Books 中各只出现一次。实际段落（含末尾换行）SHA-256：

- `SF-2023-ARXIV-2312-03732`：`e47dba903fdcc7e926c2613d61fc23dcf39d2c4c7181d07e3ba6f2e1cb0fa331`
- `SF-2023-ARXIV-2312-04429`：`3d0a12fd2b27d05f17fb5013e798cf9dba52442ae768af9688f34d2399310b3b`
- `SF-2023-ARXIV-2312-04025`：`11e6fca5e3d0992c412e27070506d44b5024b389446fd1c94621cd6cd5673542`
