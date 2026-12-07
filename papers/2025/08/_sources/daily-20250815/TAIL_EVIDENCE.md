# 08-15 Daily：后批必要证据

仅 2025-08-14 BJT。[Gibbs 的独立准入](TAIL_CALIBRATION_GIBBS_20261123.md)通过五个 New、#600 的重要修订和两项代表排除；五个 New 与 RIZE 版差的[独立 Evidence 及 Books 处置](INDEPENDENT_EVIDENCE_20261123.md#后六项实际证据通过)随后全部通过，不代新具名余项或 DAY。本附件未运行仓库或修改章节。

## #26 Camel

[v1 §1 Fig. 1、§3 和 §4 的两段评价](https://arxiv.org/html/2508.09173v1#Sx4.SSx2)。每个选项是一对可用 GPU 频率与 batch，代价计每请求 GPU 能耗和到达至完成的平均时延，装满 batch 的等待与 GPU 执行分开；加权代价不等能量乘时延的 EDP。Jetson AGX Orin、llama.cpp、Q5_K_M 的 Llama3.2-1B/Qwen2.5-3B，默认 1 秒到达间隔、最多生成 70 token、温度 0。49 轮搜索的比较是搜索期费用，双方最终得到相同配置；另用 Alpaca 验该固定配置与三个默认角点。以 max-frequency/max-batch 为参照，验证阶段 EDP 分别少 29.94%/12.46%，能耗却高 16.67%/5.66%；1B 对 max-frequency/min-batch 的平均延迟为 3.4 倍。没有服务 P99、同质量生产端验证或普适最优搜索。

Books 已有覆盖：`INFER-SCHEDULING` [Ch56 目标函数不止吞吐](../../../../../books/part-05-inference-system/56-inference-scheduling.md#目标函数不止吞吐)与后文 `SF-2025-ARXIV-2509-04827` 频率、队列和批边界；Camel 是同一取舍的单机受测点，不另加在线最优机制。

## #29 DQT

[v1 §4 Eqs. 3–4、§5、§6、Table 1 与附录 C/E](https://arxiv.org/html/2508.09176v1#S4)。用幂二约束把各位宽 scale 绑到高位 master，从该整数向低档逻辑移位；式 4 明示误差及截断，不可从已丢位的低档还原高档。必须另改写整数算子、缓存 scale 倍数；所用自定义 MAC 有 2–3 项运算，不是一条指令代替所有计算。控制器按输入选择层位宽，master 仍存（实验 `n=8`），控制器/倍率另计。ImageNet ResNet50 约 4-bit 的 DQT、DQNet、LSQ Top-1 77.00/76.94/76.70，BitOPs 相近，不同于 28.3M 移位与 56.6M 浮点操作的过位数；两种指令不按计数比推硬件净速。只验 CNN 准确率与操作量，未给等精度 Transformer 实际内核或部署全费。

Books 仅报告：[Ch49 多精度视图](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#多精度视图共享存储不共享自动验收资格)分账父权重、档位读取与执行器验收；本例的整数约束和附加算术停在所测 CNN，不新增 TensorRT-LLM/INT 路径。

## #108 CXL 内存侧遥测

[v1 精确 PDF §§II–IV、Figs. 1–3、Table 1](https://arxiv.org/pdf/2508.09351v1#page=2)，HTML 不可得，用精确 PDF。Emerald Rapids 上的真实 FPGA CXL Type-3 logger 分用 256 GB 用户 DRAM、256 GB 日志 DRAM，抓到的是该设备的所选命令/物理地址，不是任意主机/GPU 访存。作者用访问画像做 oracle hot-page 选择，并以受控放置测负载，不是现成 HMU 在线闭环迁移。mmap 微基准里 PEBS 命中的热页准确率约 87%，却只覆盖目标 hot-page 配额的约 6%；检测准确与覆盖不能合并。DLRM embedding bag Table 1：画像放置 65,454 μs、Linux NUMA balancing 127,294 μs、全 DRAM 63,324 μs，前者顶层 1.85/20.48 GB；保持的是该选择下的推理读路径，完整日志驻留、处理/映射、动态冷热切换及双向迁移未由表内速度结算。

Books 仅报告：[Ch54 CXL 容量与可调度状态](../../../../../books/part-05-inference-system/54-gpu-memory.md#从可见的-cxl-容量到可调度的跨节点共享-kv)已有不能以新增容量替可兑现运行的条件；此处只支持主机内存遥测及离线对照，未形成新的 GPU/KV 合同。

## #278 EffiEval

[v1 §§3–5、Tables 1–4、Appendix F Table 12](https://arxiv.org/html/2508.09662v1#Sx3.SSx1)。指示模型先生成全数据输出，按逐层贡献阈值为每题取激活神经元集合，选题覆盖的是集合并集，不是直接按待评得分选题或已识别真实能力。默认 LLaMA-3.1-8B-Instruct 也出现在 17 个受评模型表，不能写成严格模型隔离；替换指示模型属于另列的稳定性检查。随机、K-means 和本法各重复五次。按 80% 神经元覆盖的 Table 3，GSM8K 446 题，本法 Kendall 96.3 对随机 94.6，但 MAE 1.99 对 1.03 较差；ARC/MMLU 固定小样本也非逐项最优。滑窗稳定选大小需用排行相关性，不能称无评估标签/验证成本；满集指示模型采样、激活和贪心搜索付费，覆盖代理不是稀有失败放行。

Books 仅报告：[Ch66 采样与覆盖证据](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从目标分布走向迁移采样与覆盖证据)已有区分排序、误差与目标人口。在一机的激活覆盖及小样本比较未给能改变正式评价权限的证据。

## #390 Memory Decoder

[v1 §§3.1–3.2、§5.3–5.5、Tables 3–5、§9](https://arxiv.org/html/2508.09874v1#S3)。域内离线用非参数邻居分布教小 decoder，线上与冻结基模型吃同上下文，各出 token 概率再按 α 插值；用额外前向替检索，不是免费检索或提供文献出处。共 tokenizer 的 Qwen 家族可直接插值；例如 Table 3 的 Qwen2-1.5B 金融 PPL 10.96 至 3.61，而跨词表 Table 4 要重置 embedding/head 再花约原训练 10% 的对齐，Llama3-8B 法律域 4.46 反不及 LoRA 4.12。作者图 4 的时间比较限特定基模、额外 0.5B 模型与运行条件，离线构索引/教师查询、额外驻留及更新代价仍在。只取非临床对照，不用域内 PPL 或有限 QA 签事实正确、证据可追溯、资料即时更新或生产净省。

Books 仅报告：[Ch76 生成与检索事实分责](../../../../../books/part-07-agent/76-rag.md#表示目标可以来自生成但生成文本不成为检索事实)已将训练目标与证据交付区分；该实现替 token 检索，不应增加可溯源 RAG 的承诺，也未证长期动态资料消费优势。

## #600 RIZE v2

Replacement，本窗只处理[精确 v2 §4.2 Eqs. 9–12、附录 A.1–A.3、§5.3 Fig. 5](https://arxiv.org/html/2502.20089v2#S4.SS2)相对[精确 v1 同段](https://arxiv.org/html/2502.20089v1#S4.SS2)的改变。v1 把界述为两目标的凸组合；v2 在策略与两目标固定、`c>0`、专家与当前策略占用率和非零的点上，最优点含归一占用率差加项，整体上下界分别可以越过最小/最大目标 `1/(2c)`；占用率相同才抵消差项。附录的目标同值为额外最优条件，不可回填两个占用率均零的状态。作者明确实用交替 SAC 无正式收敛证明，既不是每一步满足点态界，也不是学习到唯一真奖励。新 Fig. 5 是 MuJoCo 的三示范、回报分布 critic 与点估计 critic 的局部对照，Humanoid 点估计未达示范；不推通用 critic 优越性、跨任务泛化或语言模型训练。

Books 仅报告：保留重要纠错，不重复评分，不重收原 RIZE 机制。[Ch31 从示范推测奖励](../../../../../books/part-04-training-system/31-rlhf.md#从示范推测奖励不等于恢复唯一动机)已分开行为拟合、奖励识别与运行验收，不能把局部 IRL 点态公式迁成 RLHF 结论。
