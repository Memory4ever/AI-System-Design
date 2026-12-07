# 2025-04-23 作者 Books 比差

记录目标 owner 的现有正文、处置及拟文。[Mencius](INDEPENDENT.md#十六项正式证据与-books-比差回读) 已回读首批十六项证据和 Books 比差，指出两处可起逐字预案，不等于已验 PRE 或获共享写权。拟整合还需逐段独立 PRE、窄写位协调及实际 POST。

## 第一批

| 材料 | 读到的现有论点与差额 | 作者处置 |
| --- | --- | --- |
| Context Parallelism v3 | `INFER-PREFILL` [Ch43 不少算，也能改变数据放置与执行顺序](../../../../../books/part-05-inference-system/43-prefill.md#不少算也能改变数据放置与执行顺序) 的相邻段已分清轮转 KV 和保留 KV 轮转 Q、返回局部统计，以及临界点同时受链路、头比例、覆盖量和末端 collective 约束，未写反该比较。 | 仅报告，更正一处局部不等式，并非机制或普遍阈值更新。 |
| LServe v2 | `INFER-KV-CACHE` [Ch45 Dense-to-Sparse](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#dense-to-sparse-转换要保留-head-level-exact-owner) 已要求检索关键 heads / exact attention 的职责和失配回退。新增是限定的一种蒸馏生成器、两道评测集的兼容性结果，不改变稀疏选择责任；Artifact 的不同模型不能补这个边界。 | 仅报告，不给普通 dense 等价或新 owner。 |
| Think Deep, Think Fast | `MODEL-SAMPLING` [Ch20 统一核算生成、筛选与选择的预算](../../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算) 现文同时计 prefill/KV、候选、judge 和延迟，保留 low-cost greedy、多数及独立 verifier；少量模型切片的优劣翻转不增普遍策略。 | 已有覆盖；对照和反侧留报告。 |
| JETTS | `PLATFORM-EVALUATION-SYSTEM` [Ch66 Anchor 先固定比较坐标，再验证目标人口上的效度](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#anchor-先固定比较坐标再验证目标人口上的效度) 的过程 judge/诊断段已明确末答排序不批准过程 judge、semantic critique 与 step index/最终成功分账；前邻迭代文字条件段要求反馈是否保原任务及独立质量验证。 | 已有覆盖；JETTS 的三协议上限、局部负面和开销留报告。 |

## 第二批

| 材料 | 读到的现有论点与差额 | 作者处置 |
| --- | --- | --- |
| CAOTE | `INFER-KV-CACHE` [Ch45 从统一额度到随 Workload 变化的保留预算](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一额度到随-workload-变化的保留预算) 已直接给出固定 Q/K/V 单删重归一的输出向量差，以及小 value、高 attention 时 L1 proxy 会误判的反例。 | 已有覆盖，不重写公式。分块推进与多候选淘汰不是该单删等式的适用条件；有限质量对照留报告。 |
| Enterprise AI Assistant | `PLATFORM-EVALUATION-SYSTEM` Ch66 的评测人口和标注预算要求保持标签可复查、误差及固定对象；本篇只是同一全标注基线的 coreset 对照，未给未来期或重尾事故预测证据。 | 仅报告，不将标签数下降变成普适预算或安全判据。 |
| a1 | `AGENT-PLANNING` [Ch79 rollout 预算](../../../../../books/part-07-agent/79-planning.md#rollout-预算应投向边际信息而不是均匀扩树) 的相邻段已区分有状态、失败文字/历史、实际反馈、追加分支成本和显式预算；a1 数学消融仅给特定字段有用的局部测量，没有再定义执行权限或反馈可信性。 | 仅报告，保数学反侧与局部因果边界。 |
| H2M2 | `INFER-GPU-MEMORY` [Ch54 异构近数据与池化状态](../../../../../books/part-05-inference-system/54-gpu-memory.md#从单设备-hbm-到异构近数据与池化状态) 已区分带宽/容量、状态放置、异构侧执行和端到端开销；同一次模拟的动态页映射不能批准实践中替换 HBM，更未提供服务侧新增 gate。 | 仅报告，保模拟及 8-HBM 反侧。 |

## 第三批

| 材料 | 读到的现有论点与差额 | 作者处置 |
| --- | --- | --- |
| Eagle 2.5 | `MULTIMODAL-REPRESENTATION` [Ch23 长视频回读](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#长视频从固定输入窗口走向可回读的视觉记忆) 已区分固定保留量、时间取样及空间证据损失，要求按消费任务而非输入上限验收。ADS/IAP 是本训练 recipe 的有限预算选法。 | 仅报告：未支持普遍最佳帧/空间分配。 |
| ProVideLLM | 同 Ch23 长视频节先定义近期状态与压缩历史双职责，后文明确“最近片段事件＋更早摘要”会失细节、对象及动作错会传播，保真实近窗与回读。交错 FIFO 属同一机制的具体实现，速度归运行时评价。 | 已有覆盖，实测的阶段与总 FPS 区别留报告。 |
| ViMo | `MULTIMODAL-WORLD-MODELS` [Ch25 可控视频与可执行环境](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#可控视频世界与可执行环境模型必须保持边界) 现文把预测仅作 proposal、由环境观察校正；`MULTIMODAL-REPRESENTATION` Ch23 独有区域/文字回填的归属与错配代价。局部 UI 文字准确的增量不授权修改动作结果合同。 | 仅报告：有限模拟和 step 指标不足以改变两者分工。 |
| DDT-LLaMA | `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 生成目标塑造表示与解码](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成目标怎样反过来塑造表示与解码器) 已分清表示/decoder 的目标和费用，但未写前向噪声步限定可读码前缀和先完成 AR 码串再反向消费的接口。 | 暂缓：[Ch24 逐字拟文](#ddt-llama--ch24) 待独立 PRE 与写位协调；不写第二 owner。 |

## 第四批

| 材料 | 读到的现有论点与差额 | 作者处置 |
| --- | --- | --- |
| SlimPipe | `TRAIN-PIPELINE-PARALLEL` [Ch38 分块、保存与重算](../../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择) 的 InfiniPipe 邻段已保切片依赖、K/V 和 dKV 寿命及重算成本；前文跨 stage 分的是不同 micro-batch 的整段 attention。差额只在同一次因果 attention 的局部工作跨 stage 分担后归并。 | 暂缓：[Ch38 逐字拟文](#slimpipe--ch38) 待独立 PRE 与写位协调；不重复切片/1F1B 或 Ch36 通用部分归并，不采用摘要冲突倍率。 |
| Yoda / Drift | `INFER-PD-DISAGGREGATION` [Ch55 同池分时或分区](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用) 现有动态 SM 份额的段已保独立队列/stream 与同设备、共享显存带宽的非隔离、真实 SLO 及 profile/切换费用；紧邻 MPS 段区分计算份额调整与 KV 状态交接。GreenContext/gang 的本地实现点不足以另写一条稳定约束。 | 已有覆盖，原地复用及分组/Graph 代价和吞吐反侧仅报告。 |
| gLLM | `INFER-SCHEDULING` [Ch56 从单轮填满到跨轮进度](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从单轮填满到跨轮进度) 已区分限批/限 token、Decode 进度、低效 Prefill chunk 以及主机回调不等设备完成；这里特定 PP 分摊、元数据通道与低载反退是局部实现。 | 仅报告，不用系统峰值推动普遍动态节流或排除静态配置。 |
| Saliency-Aware Partial Retraining | `INFER-TENSORRT-LLM` Ch49 的量化校准段已将目标重构、离线优化质量和最终部署成本分开。该实验仍未拆出数据量与冻结权重各自的作用，正则系数跨配置可反退。 | 仅报告，受限 ApiQ 负面对照不得升级为 QAT 必要条件或通用规则。 |

## 两段逐字 PRE（待独立复核）

下列代码块内每项是一段完整拟写正文，含来源 marker；不含两侧现文。每章只计划新增该段，前后文、标题与相邻 marker 均保留。所列 SHA-256 是本次实读的整章工作树基线，不表示已锁定写位；将来写前须再次核对基线与上下文。若拟文或邻接逻辑改变，重新交对应 PRE。

### DDT-LLaMA / Ch24

- 唯一 owner：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24「生成目标怎样反过来塑造表示与解码器」](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成目标怎样反过来塑造表示与解码器)。
- 写位：在「前面的 mismatch 不只发生在采样历史上」整段之后、以「表示是否容易生成，还可通过隔离 tokenizer 的梯度来源来调整」起首的段落之前（该方向现见 Ch24 L4356 / L4358）。上段承接表示目标与 decoder 消费者；下段继续讨论梯度隔离，拟文不改其结论。
- 章基线 SHA-256：`c767e7e13cf7aa3f79b313b79651ac34bc347c8cc6affae446a25f82ecf32eb7`。原件边界为 v1 §3 Eq.1、§4 Inference、§5.4 Table 4、Appendix G；不把重建或编辑对照改写成端到端效率因果。

```markdown
生成目标也可以直接规定解码器在每个噪声步能读取哪些视觉码，而不只决定码按什么空间顺序排列。[DDT-LLaMA 的受限做法](https://arxiv.org/html/2504.14666v1#S3)从干净图像得到有序离散码，按前向加噪编号训练解码器：噪声越强，步号越大，只用较短前缀就越难补足丢失的信息，因此步 `t` 允许读取前 `t` 个码。生成时，自回归模型先出完整码串；扩散解码器从大 `t` 走向小 `t`，随去噪进程缩短可读前缀，两者不交替生成。这改变了视觉码的消费规则，仍须分别计入完整自回归采样和扩散计算。原 tokenizer 在 256×256 ImageNet 上训练，开放域重建仍弱于用更大数据训练的 MOVQ；不能从局部对照推出空间码难以学习或新码保真更好。比较时应分开验码预算、完整生成费用与目标域重建和编辑质量；这些门槛不合时，保留经过验证的空间码与原解码器。<!-- source-family:SF-2025-ARXIV-2504-14666 -->
```

### SlimPipe / Ch38

- 唯一 owner：`TRAIN-PIPELINE-PARALLEL`，[Ch38「分块、保存与重算怎样共同选择」](../../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择)。
- 写位：在 InfiniPipe 正文及其 `<!-- source-family:SF-2025-ARXIV-2509-21275 -->` marker 之后，在以「保留还是重算还可以和“保留在哪里”共同选择」起首的 WATOS 段之前（基线 Ch38 L162 / L164 / L166）。上段已有切片与跨块状态寿命；下段仍讲让 Helper 承担驻留而非代算，拟文不替它重定义 activation 卸载。
- 章基线 SHA-256：`3d2367af55f4eb70989fc9d079cbb356c24c297c43678fd2c565c1f42261c3c7`。原件边界为 v1 PDF §§4.1.2、4.2.1–4.2.3/Figs. 7–8、§5；Fig. 8 支持前向分派与回传局部结果，不能据此还原反向通信协议。

```markdown
等长切片能限制在途激活，却不意味着各流水 stage 同样忙：同一因果序列的后片要读更多历史 K/V，持有短历史的 stage 可能已经在等通信。[SlimPipe 的受限分担](https://arxiv.org/pdf/2504.14519v1#page=6)让重载 stage 把当前位置的 Q 和可见前缀中的部分 K/V 交给轻载 stage，收回同一次 attention 的局部结果，与本地部分按 online softmax 的共同归一合并，而不是移动一整个层或平均两个已归一的输出。切片反向按前向的逆序安排；原切片的对应反向完成后才释放该部分 KV。引入远端分担时仍要单独验证 K/V 与 dKV 的最后消费者和梯度归属，不能从前向图推定反向协议。比较时须把 Q/K/V 与结果往返、预交换、缓冲和反向流量都放进同一次训练步；链路争用或搬运抵消所省等待时，保留本地因果 attention 和已经验证的流水排程。<!-- source-family:SF-2025-ARXIV-2504-14519 -->
```
