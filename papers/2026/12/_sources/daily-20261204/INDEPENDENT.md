# 2026-12-04 Daily：定点证据和独立准入复核

窗口为北京时间 2026-12-03。核对时，[arXiv CS 官方新公告](https://arxiv.org/list/cs/new)明示 Thursday, 3 December 2026，含 New 883、Cross 64、Replacement 525；保存响应 SHA-256 `b541a2a02b0636f039089c0554373f488ba42962ceddab8a7892261bbe3af678`。宽目录用于定点查漏，并不是审阅队列。模型、系统及机构先分别提供首批准入样本，再按分工读精确原件。

## 定点补查

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Unwrite: Deleting Records from Linear Attention Memory without Replay](https://arxiv.org/pdf/2612.04321v1) | 2026-12-03 | 证实只推送删段瞬间的旧态差异会漏掉后缀写入变化；将同输入反事实分支的维护提前；3+2+2=7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 定向编辑](../../../../../books/part-02-model/22-long-context.md#从累加到定向编辑写入擦除与训练并行)。 |
| [PreLat: Prefill States as Latent Messages Between Model Families](https://arxiv.org/html/2612.02983v1) | 2026-12-03 | 以固定共享编码面解耦接收侧训练；用错配、逐字反事实和整队吞吐拆开验收跨家族信息交接；2+2+2=6 | 标准完成 | 仅报告：Ch82 已有类型兼容、错配和显式消息退路；这里是特定条件问答的接口实现和实证。 |
| [Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization](https://arxiv.org/html/2612.03270v1) | 2026-12-03 | 低位宽可能破坏局部输出代理的可信度；选择混精度配置还需在同预算重验，而非只看全局排序；2+1+2=5 | 标准完成 | 仅报告：是有限视觉模型的权重量化对照，不是 LLM 或 KV 压缩的部署结论。 |

### [Unwrite: Deleting Records from Linear Attention Memory without Replay](https://arxiv.org/pdf/2612.04321v1)

官方当日 New 链和 [abs v1](https://arxiv.org/abs/2612.04321v1) 对应；官方 HTML 未找到可读正文，补取 PDF v1，作者 GitHub 元数据 `2026-12-02T19:04:55Z` 也只落北京时间当日，未作主公开证据。§§3.2、4.1–4.4、图2将主状态与跳过单个指定 span 的分支分别推进同一后缀；分支经过各层，因此保住后来输入本身相同但隐状态不同所造成的新写入。无截断、纯递推、单记录且固定后缀的状态等价是数学比较，不是移除原始文本或所有系统痕迹。§5 与附录 D 的状态检查和仿真/真实问答分别看，低秩会有偏差，混合层只屏蔽原 span 的 KV 会保留受影响的后缀条目；显式跟踪增加逐步计算成本。§7 的机制需要读入时就跟踪，独立差额不能覆盖多删交互。无本地复现，不采用作者删除时延为端到端收益。

### [PreLat: Prefill States as Latent Messages Between Model Families](https://arxiv.org/html/2612.02983v1)

在官方当日 New。v1 §§3.2–3.4 用带查询的发送方一次 prefill 产生固定槽，经模型专用 reader 送进冻结接收者的输入 embedding；不是直接搬原始 KV。训练时用精选文字消息的回答分布蒸馏，接新模型仍需训练其接入模块并依赖既有公共接口。§§4.1–4.3、5–6 中，仅发送者见证据的错配实验证实本设置的消息内容有用，但陌生组合可能落后专门训练的配对，原证据逐字替换时也不及文字传递。§4.5、附录 C.5：Llama/Gemma 在单卡、batch=1 的少解码步优势不等队列吞吐优势；不采用通用倍数、训练常数成本或隔离保证。Ch82 已把审计和显式退路作为通道条件。

### [Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization](https://arxiv.org/html/2612.03270v1)

在官方当日 New。v1 §3 对实际量化扰动计算 logit 方向的一阶响应，比较标量逐层加和、保留向量干涉项和逐层真实输出差；后两者也不能恢复所有高阶跨层耦合。§§5.3–5.6、6 比较多个分类模型和 DeiT-Tiny，INT4 拟合较好，可用的 INT3 子集仍有信号，INT2 明显退化；相同参数 bit 预算下全验证重跑显示全局相关性好的代理也未必选出更好的配置。没有 LLM token 生成或服务验证，与 Ch45 的 KV 量化不是同一对象，不写通用档位阈值。

## 准入反侧

- [Born Attention](https://arxiv.org/html/2612.02459v1)精确的是更换后的有限复值二次核，不是指数 softmax 或量子硬件加速；当前 Ch22 已解释多项式特征展开、固定状态及维度代价。论文所标 10-30 属 v1 提交，采用 12-03 官方公告并为更早同机制另作边界判断。
- [EEG 专域对照](https://arxiv.org/abs/2612.03068v1)虽测试可逆表示，但验证作用在 EEG 学科数据，未给模型主线额外约束，按范围排除；[形式化数学链接任务](https://arxiv.org/abs/2612.02458v1)同理，不把既有模型组件进入专门流程当新执行机制。
- [Gemini 4 Live / Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)官方 `datePublished=2026-12-02T17:00Z` 即北京时间 12-03，不从美国日期记为重复；Ch23/24 既有独立流时钟、首份确定译文与后续译文滞后分账，厂商卡的新版本实证不意味着公开了可移植的内部实现。
