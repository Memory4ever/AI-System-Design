# 2023-12-09 Daily：rsLoRA、Nirvana、Moirai 独立写前

主对话，非本日作者。限 2023-12-08 BJT 三个既有候选的可写增量；沿用原公开日期，不代其他候选或整日复核。

- **rsLoRA / `TRAIN-LORA` [Ch30](../../../../../books/part-04-training-system/30-lora.md#学习率alpha-与初始化必须联合比较)：** [精确 v1 §3 定义 3.1/定理 3.2、附录 A、§4 Fig.2–3](https://arxiv.org/html/2312.03732v1#S3)明确零 B、A iid 零均值且初始方差与 r 无关、输入矩和上游梯度条件、对初始化取期望及随 rank 渐近；证明用 SGD 递推，不能外推所有 optimizer 或任务。Llama 2 / 20K OpenOrca / AdamW 轨迹是另一层实证；附录两法跨 adapter 平均的 pre-LayerNorm 激活都可不明显塌缩。现章已有统一 LR 非公平条件及 SignSGD 的 `η` 尺度，新增只分清容量和 `s=alpha/r` vs `alpha/sqrt(r)`，保普通缩放作对照，不承诺大 rank、质量或部署成本。
- **Nirvana / `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)：** [精确 v1 §§5.3–5.4、7.3/T2、7.5/T3](https://arxiv.org/html/2312.04429v1#S5.SS4)将检索命中的 prompt 和实际可借的 timestep 分开，每个 timestep 可单独逐出；频率 × 预期可省步的代理并非净 GPU 时间，T3 统计与服务质量分开。近邻不证明语义相同，选较早仍在库的状态意味着更多剩余步，最坏独立从噪声开始。T2 的 6.9/8.6 s 是均值、1.21/1.02 是各自 p95/median，不能推绝对尾时延。现章已有近邻跨请求借特征，此处仅合并阐明同一 donor 的深度、逐出单位和命中价值。
- **Moirai / `INFER-TENSORRT-LLM` [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束)：** [精确 v1 §III 算法 1、§IV-C/Fig.10、TIV–V](https://arxiv.org/html/2312.04025v1#S3)据 backend fusion rules 把能一起执行的操作映到粗化图，再做受显存/DAG/通信约束的 MILP；这改变候选的粒度，不保证保留所有原图跨设备切分。真实对照中的 5.7%/3.8% 是不同互连的最大值；T V 的 11.48→8.51 分钟是 GPT-3 2.7B 离线求放置，不是在线请求，不假定与同一个图点配对。现章 kernel 融合与设备资源已有，新增仅为“组后再放置”的 graph→backend 约束，不外推整个 LLM 集群的线上 scheduler 或当前 TensorRT-LLM 功能。保细图和已验分片作回退。

三项均需非写者回读实际正文后才能把候选改 `整合`。12-28 的同族恢复版不作为本窗额外证据。
