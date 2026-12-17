# 2023-12-13 FP8-BERT 与 Spreeze 独立证据

复核：批次协调者（非该日报作者）。复用 [N213/N402 准入及窗口](ADMISSION_FOLLOWUP.md)，不以提交行取代同榜日期，也不重作其它候选。

- **N213 FP8-BERT v1，6 分，仅报告，Ch49。** [方法](https://arxiv.org/html/2312.05725v1#S4)采用静态 min/max、权重按通道与激活按层的 scale，只把 GEMM 转低位，LayerNorm、GELU、softmax 等保留 BF16；实际对照仅 E4M3。[§5 T1/T2](https://arxiv.org/html/2312.05725v1#S5) 的 BERT-base GLUE MNLI-m FP32 / INT8 PTQ / FP8 PTQ 为 84.58 / 34.39 / 84.63，SQuAD v1.1 的 EM/F1 为 80.8/88.5、0.18/4.42、78.89/86.44。同设置不等于所有 INT8 校准策略的边界。论文分别提到 FP32 模拟和 Photon 原生评价，但表未明确逐项运行后端；不签 H100 实测、端到端速度或所有模型无损。已有 Ch49 的格式、scale、混精度和部署测量分离，无新增规则。
- **N402 Spreeze v1，5 分，仅报告，Ch31。** [§III](https://arxiv.org/html/2312.06126v1#S3)区分共享内存反复取 replay 的经验路与低频通过 SSD 各进程读写权重的路；锁、过期数据和 checkpoint I/O 不随队列等待消失。双 GPU 分开 actor/critic 是特定消融，不是跨框架对比硬件。作者[§IV/T II–III](https://arxiv.org/html/2312.06126v1#S4)的单卡 Walker2D 标准配置报 15,342 采样帧/s、约 370,000 更新帧/s、45.2 次更新/s；BS128 则约 42,000 更新帧/s、330.3 次更新/s。更新帧率 = batch × 更新频率，不是唯一新经验数，也不等策略更新更频繁。[T I 与 Fig. 5](https://arxiv.org/html/2312.06126v1#S4)用到达任务指定回报的墙钟，比较选用不同算法和各自配置，不能分离框架单因果，也没有支持 LLM rollout 的样本时效性或质量保证；Ch31 既有不同速度与 policy lag 的边界，无须改书。

结论：两项可按标准审阅写入日报，不生成 Books PRE/POST。
