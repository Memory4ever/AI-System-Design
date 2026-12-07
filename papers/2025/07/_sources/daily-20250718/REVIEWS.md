# 07-18 Daily：作者证据审阅

仅审北京 07-17 的精确版本，作者未运行代码、复现实验或修改书稿。独立首批准入见 [CALIBRATION](CALIBRATION.md)，不替代后续证据、来源和 Books 验收。

## A · 首批标准证据

### 11662 SGV

[v1 §3–5、Tab. 1–3、App. A.1](https://arxiv.org/html/2507.11662v1)。把同模型的任务成功条件生成放在轨迹进入前，第二步才将轨迹和这些条件交给评审。独立的是输入时序，不是模型或真值。逾 1,200 个 VisualWebArena／OSWorld 轨迹，Tab. 2 的环境检查器成功率为 43%／22%；以同表 CoT 对 SGV+CoT，VisualWebArena 的失败识别 TNR 54%→77%、成功识别 TPR 89%→75%，OSWorld 对应 59%→80%、97%→89%。改进是减少放行同时多拒，不能把高 TPR、单一 accuracy 或汇总宣传当可靠性。基准脚本本身有宽松例，仍需人审和应用真值。

Tab. 3 线上模拟交互以表列值为准：VisualWebArena 基础 agent 46、SGV 50，使用相对 token 1.0×→1.9×；OSWorld 成功率 21.4→24.5。不是相同调用预算、真实外部业务、线上速度或执行安全证明。完整评审调用、重试和人审都需计费。不摄入操作性安全材料。

`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有独立判据、误报和分母区分；本稿的窄差额是**在拿不到外部 rubric 时，将自产规则从候选上下文中前置隔离，并与既可执行判据同时验误拒**。拟作长期差额，尚待独立复核与 Books ownership；暂缓写入，不把自产规则授予独立真值权限。

### 11851 Apple MTP

[v1 §2.1–2.5、§3.1–3.3、Tab. 1、Fig. 6–7](https://arxiv.org/html/2507.11851v1)。同一基座在 mask forward 同时保有原 NTP 信号与额外 MTP 槽；门控 LoRA 只改变草稿侧输出，草稿第一个不吻合处按重新取得的 target NTP 纠正。线性模式不完整接受时丢弃下一批草稿；quadratic 多放 mask 以保后续提案，增加并行位置到 (k^2)。只在 target 的前缀、位置、可见性和原 token 选择一致时讨论已验证的输出；不从相等 token 检查推出任意随机采样、分布等价或有限精度全等。

训练是冻结 Tulu3-8B SFT、8 张 A100、每卡 batch 1 的适配；主表 8 mask 的 HumanEval 5.35、GSM8k 5.22、PopQA 1.91，都是每步生成 token 数 (G/T)（最多 100 步并可遇 EOS 早停），不是 tok/s 或实测用户时延。Fig. 7 分出线性/二次、sampler 与一致性损失，但比较不计各路径额外 mask 成本。推理硬件、精度、并发、长度分布和 SLO 不由该表披露。

`INFER-SPECULATIVE-DECODING` [Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md)约 249、389–392 行已覆盖共享权重的单 call 因果验证、mask/cache 身份、拒绝后提交及真实费用。本文提供同底座双路和额外并行位置的一例，不改变已述输出与成本合同，已有覆盖。

### 11959 PoTPTQ

[v1 §4–5、Tab. 1–2、4、6](https://arxiv.org/html/2507.11959v1)，定位加深只为表文冲突。权重 PoT 先拟合比例，再用少量文本作输出对齐；单纯把原 PTQ 的格式换为 PoT 时仍会退化。Tab. 1 WikiText-2 的 2.25 平均 bit LLaMA1-7B，PoT 9.79 与该表最好对照 9.77 反向，故不把整体趋势写成逐切片全胜。Tab. 4 的有无初始化/微调分开，显示先初始化在所测低位宽重要；作者在 V100 32GB 用 128 条 2,048-token 校准样本，不能拿它代其它训练或领域泛化。

Tab. 6 的主计量为 GPU warp cycles（Uniform FP16 vs PoT）：V100 110→30，RTX 4090 98→60，约 3.67×、1.63×。与正文所报约 3.66×、1.48× 不一致，尤其 4090；只录表的原始周期、不选一个正文倍率当共同测量。局部反量化不含完整 GEMM、HBM 流量、batch/concurrency 和服务 SLO；未复现。 `INFER-TENSORRT-LLM` [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)约 120、263 行已把编码、舍入合同、分项 dequant 和实际端到端开销分开；本文只报告这条码制的受限实现及矛盾，不新增普适部署处方。

## B · 系统稿标准证据

### 11980 EC-Diff

New #198，[v1 §3、§4.1–4.3、Tab. 1–2、App. A.5–A.6](https://arxiv.org/html/2507.11980v1)。强模型先建立语义，弱模型接手完善细节；在交接前用噪声近似替掉一部分重调用，并以重算校正累积误差。先调近似、再调切换位，不能把两重收益都归因于切到边缘。单 A800 80GB 模拟两阶段，DDIM 50 步；COCO 图像与 VBench 视频。在 SDXL-base + SSD-1B，HybridSD(k=10) 5.87s、LPIPS 0.046；作者方法 2.77s、0.061（更差），不能声称所有质量指标不掉。视频两条路径模型相同但调度不同，Tab. 1 105.61s 对 211.17s，VBench 81.54 对 81.57；不跨表混分母。App. A 的传输按 18.88 Mbps 推算、不等真实端云共享链路。所有校正、调参、数据交接与本地算力均计费。

`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)约 400、464 行已有级联切换、上游状态的误差和实测总费用义务；用近似调整交接点是受限实验分支，先仅报告。

### 12145 PRISM

New #291，[v1 §IV、§V-A/C、Fig. 4–5、Tab. V–VI](https://arxiv.org/html/2507.12145v1)。按位置分布 token，将远端特征压为 Segment Means，再用重排注意力减少重复 K/V 计算；自回归还要保住分区的因果边界。通信负载和每卡计算量与总时延是不同指标。主体以 RTX 2080／2080 Ti／A6000 模拟分布式；Fig. 5 另为两核 2.1GHz CPU、ViT batch 1 的带宽情景，不是 BERT 实测端侧 GPU 端到端。GPT-2 的 3 节点、CR=10 行有局部费用下降；最激进切片 Text8 BPC 从 1.21 到 1.32，微调只能部分回收。不能从 99.2% 传输压缩推出同比延迟、任务质量或隐私；需验数据出设备与近似误差。

`MODEL-LONG-CONTEXT` [Ch22](../../../../../books/part-02-model/22-long-context.md)约 153–164 行已有有限压缩状态对精确回取的代价；本实验只支持受限部署的分区近似，不作通用分布式执行合同。仅报告。

### 12205 EC-SpMV

New #317，[v1 §5–8、Fig. 8–11、Tab. 2–3](https://arxiv.org/html/2507.12205v1)。针对单向量 decoder 将不同大小的块与零散元素分流，压缩后者的索引；不以数学稀疏度直接预测物理存储。Tab. 2 的 90% 稀疏切片，过窄的 4-bit delta 需 padding 约 30.43%，未必优于 8-bit。Tab. 3 在 RTX 3090、SparseGPT 后 70% 稀疏 Llama2-7B 的 llama.cpp 测试，输出 128 token 的处理速率 49.97 vs 普通 llama.cpp 43.64 tok/s；非算子峰值倍率。所测 WikiText perplexity 从 5.12 到 24.00，首先是剪枝质量代价，不能把该结果与原模型当等质量部署。离线重排要摊销；未知输入长度/服务并发和 SLO 不补造，运行路径未复现。

`INFER-TENSORRT-LLM` [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)约 138、247 行已有稀疏布局、元数据、转换与完整质量/性能摄入的条件。本稿的 index-width 反例支持已述边界，不写一般 4-bit 策略。已有覆盖。

### 12442 SSM 长上下文

New #408，[v1 §3–4、Fig. 1、4–7](https://arxiv.org/html/2507.12442v1)。区分权重、激活、KV 与 allocator reserve，在 BF16 的 RTX 4090 24GB 和 Jetson Orin Nano 8GB 作真实模型切片；Jetson 使用 NVMe swap，不能与纯 GPU 容量混读。4090 图文：Mamba/Mamba-2 约 790M 可到 220K、Qwen2.5-0.5B 到 57,344、Llama3.2-1B 到 65,536；模型版本、算子和训练能力不同，不把运行上限当同质量的架构孤立因果。Fig. 1 短输入 Qwen TTFT 较好，长输入方向翻转，Jetson 的一个 SSM 路径扫描核占时逾 55%；计时受 CPU/GPU 同步和后端影响，不承诺任意运行时。只采原文的具体对照，不扩查外部模型。

`MODEL-LONG-CONTEXT` [Ch22](../../../../../books/part-02-model/22-long-context.md)约 50、153–164 行已将计算、历史存储和回取质量分开。本稿提供实际设备上的交叉点，不证明 SSM 替代 attention。已有覆盖。

## C · 初批版本差异

### 250703220v2 Symbiosis

Replacement #656，对比 [v1](https://arxiv.org/html/2507.03220v1) 与 [v2 的新增 Fig. 20、Tab. 4](https://arxiv.org/html/2507.03220v2)。旧 [07-09 仅定点归属](../../09/README.md#3-候选与判断)已审拆分执行和 adapter 状态所有权，不能重收机制。新 Fig. 20 在 Llama2-7B、1K 请求长度、双 GPU 分置的 40GB client 上报告在 24 个及以上请求时无法容纳 KV；CPU client 容纳数约 8×，但每条更慢，文中另报 7.5 tokens/s，不能把容量倍率当吞吐。新 Tab. 4 说明 vLLM 的相同 adapter 小长序列混跑会拖累尾部，但不是同预算 cluster 全面比较。仅审防御：共享基座若可见中间态，租户独立配额并不证明参数或请求数据机密；未采实现/攻击段落的可操作细节，不授安全保证。

`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md)已明确共享冻结基座、资源和状态的 split，服务容量数字只留版本证据；不修改已有书稿。

### 241207682v4 TRIM

Replacement #545，比较 [v3](https://arxiv.org/html/2412.07682v3) 与 [v4 §6–8、Tab. 3、Fig. 3、App. A](https://arxiv.org/html/2412.07682v4)。同一流程生成时省词、再用小模型恢复，v3 已有；v3 已有目标词位置对齐的 Θ precision、recall 与 F1；v4 新增五类叙述任务的 NaDA，并用同指标报告新人口和分任务反侧。Tab. 3 的 token 减少均值 19.41%（括号为作者表列 5.84），不是等比例实际费用；原始回答和省词回答由不同生成过程给出，长度差不能直接解释成省去这组目标词。重写、摘要、翻译相对开放叙述的重构表现较弱；不同语义度量不保证关键信息忠实。作者用历史价格和额外 169 prompt tokens 推算 break-even，不是当前价格、实测 E2E 延迟或鲁棒质量；还须计恢复模型和独立验收。

`INFER-DECODE` [Ch44](../../../../../books/part-05-inference-system/44-decode.md)已有自回归输出长度和完整生成成本分责；v4 是另一个评价切片，不采用为透明输出压缩。仅报告。

### 不另立候选的定点版本

- **#667 Decoder-Hybrid-Decoder**：[v1](https://arxiv.org/html/2507.06607v1)与 [v2](https://arxiv.org/html/2507.06607v2) 的门控展开中，v2 将若干乘积的输入符号 `x` 订正为源层 value `v`，使式内记号和两版随后“对原 value 线性”的文字一致。未见主法、消融或短/长表现变化；[既有归属](../../11/README.md#3-候选与判断)的采用命题是 compact readout 不等全局历史，未依赖错误下标或符号。记算式纠正供独核，不重收算法。
- **#668 Nexus**：[v3](https://arxiv.org/html/2507.06608v3)与 [v4](https://arxiv.org/html/2507.06608v4)在 §4 的建模、两目标和静态/反应式反侧的主结果未变；v4 主要将摘要的动态争用和亚秒调整说得更明确。无新的可归因控制边界，不重复既有家族。

## D · 评价、VLA 与跨模型 KV

### 11625 MapIQ

New #33，[v1 §3、§5、Fig. 5–6、App. A.2–A.3](https://arxiv.org/html/2507.11625v1)。以三类地图和六组分析任务测试 VLM；真正增量不是 14,706 问答的规模，而是改图例、配色、朝向/题名后同类任务的鲁棒性诊断。Qwen2-VL 在按任务分组的 15 种变化里有 11 种退化；Claude 3.5 Sonnet 并非对每项都稳。改图例等有时不得不同时改题目，颜色变化不适用于比例符号地图，缺图例无法答的任务也不进入该切片；不能由聚合差异唯一识别模型视觉 grounding，也不能把少量人类读图对照视为跨域真值。只采模型诊断，不采地理事实。

`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已把输入规范和任务人口列入评价合同；这个受控部分扰动给设计反例但不改统一量尺，先仅报告。

### 11633 Modular Harness

New #36，[v1 §3.3、§4.1–4.2、Tab. 2](https://arxiv.org/html/2507.11633v1)。在同游戏及同底座切换无脚手架、仅 memory、仅 perception 和两者；用任务差异定位成功是由感知输入还是长期反馈起作用。Gemini 2.5 Pro 在 Sokoban 仅感知 6.0、全模块 4.3；在 2048 原始 120.5、全模块 117.3，不写“全开一定胜”。对随机基线的效应尺寸又排除零方差的 Sokoban，不能混为四游戏的全胜比例。每局环境、预算、分数和工具输入都限制迁移；更好的游戏成绩不等生产状态协议。原榜早于 07-18 MAS workshop，近稿轨迹见来源；无证不把接受通知当首次公开。

`AGENT-WORKFLOW` [Ch81](../../../../../books/part-07-agent/81-workflow.md)已有外部环境状态和衍生历史分责；本文提供受限游戏里的模块选择证据，不扩展为通用 agent 平台，先仅报告。

### 11953 IAM

New #180，[v1 §3、§4.1–4.5、Fig. 5、Tab. 3](https://arxiv.org/html/2507.11953v1)，[ACL 版本](https://aclanthology.org/2025.acl-long.959/)不把本版迁入更晚会议。小模型的注意力矩阵近似代替大模型指定层的权重；目标层仍持有自己的 V，不是把另一 checkpoint 的 KV 当等价状态复用。先定位对替换敏感的层区，再按实际质量选择比例；两模型、附加 KV、同步和数据搬运均费。Tab. 3 Qwen2-72B/0.5B、50% 映射，batch 64、512+512 长度时 KV 158.7→124.2 GB、TTFT 2.67→2.39s，长上下文 batch 4 的 187.4→143.1 GB 与列出的 77.5% 不严格相符。保留表中原始数，不能把百分比汇总写成统一保障。Fig. 5 的不同映射比例/小模型不能直接与 50% 系统收益拼成等质量。所测环境 PyTorch 2.4／Transformers 4.45.1，非并发线上 SLO；因关键内存百分比差异局部加深。

`INFER-KV-CACHE` [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)约 28、192 行已区分物理容量与身份，当前差额是**替换的是部分层的近似注意力权重而不是跨权重声称 KV 同一**。这里只报受测实现，暂缓 Books，待独核内存分母、质量对齐与跨模型选择后判是否需要窄补充。

### 12440 EgoVLA

New #406，[v1 §3–5.2、Tab. 1–2、Fig. 7](https://arxiv.org/html/2507.12440v1)。人类视频学手/腕动作，重定向到机器人动作空间，再用 target embodiment 的示教微调；同底座无真人预训练与有真人预训练分开比较。比较 Unitree H1 + 双手在 Isaac 的 12 种仿真任务，seen 每任务 27 rollouts、unseen 66；不做机器人后训练时 zero-shot 成功为 0%，机器人示教减半的作者长任务切片 45.93%→7.41%。背景变化不是新本体、传感噪声或实机接触；仿真进度也非真实工作完成。视频重建、retarget、后训练与仿真域数据全计费。

`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)约 187–197 行已明确人类动作标签不等可执行机器人控制，仍依赖机器人示教。本篇增强这条边界的受限实证，不改书，已有覆盖。

## E · 训练证据与评估纠错

### 11554 Inversion-DPO

New #11，[v1 §3.2、§4、§5.4–5.5、Fig. 3、Tab. 1–3](https://arxiv.org/html/2507.11554v1)。用 DDIM inversion 为偏好样本追回去噪轨迹，选择比相邻随机噪声近似更贴近实际的训练条件；反转步数越多可能减近似误差，也增加制备成本。作者对照报告 20-step inversion 的 1,000 训练步 PickScore 0.2247、Diffusion-DPO 2,000 步 0.2245；作者复作与官方 checkpoint 不作为同一基线，反转本身、评分器、多样本筛选和最终部署耗时不由步数衡量。SDXL 与 SD1.5、普通偏好和组合式配对各自用对应表，不能拼接为普遍画质或墙钟收益。

`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已有噪声时钟、轨迹读写及训练和采样费用分责。仅把受测偏好训练与制备权衡留本日报。

### 11742 CRABS

New #80，[v1 §3、§5、Tab. 2–3](https://arxiv.org/html/2507.11742v1)。不运行陌生 notebook，静态 AST 先给确定与可能的数据流，再让模型判二者之间的歧义。50 个 Kaggle notebook，数据流 F1 98.57 对直接模型 70.10，整图完全一致率仍是 74%；1,397/1,425 是静态分析未决项的子人口，不能替整图或实际重放。四个整图正确样本根本不调用模型。Python 动态绑定、运行时资源和环境状态不由源码图证明；没有执行安全的经验或保证。

`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)约 197、2491 行已有静态代理与实际执行分支，两种结果不混作 correctness；本稿是静态推断覆盖的局部对照，先仅报告。

### 11809 Tracing Facts

New #106，[v1 §2、§4.2–4.4、Fig. 2–8、App. B.1](https://arxiv.org/html/2507.11809v1)。针对“促进事实的 attention head 辨识并压制错误”做反证：分别令上下文与事实一致／矛盾，并看加主管头后下一个 token 的输出类别；如果正确上下文也被压低，则仅凭减弱错误复述不能证明识别真实性。GPT-2、Pythia 的单 token CounterFact 限定在原模型本能回答的子集，要保留 neither 类和随干预过强的非单调性；同层随机头对照及不同域的变化不是同机制跨全部模型证明。未声称运行代码或复制中间态。

`MODEL-MULTI-HEAD-ATTENTION` [Ch15](../../../../../books/part-02-model/15-multi-head-attention.md)拥有头分工、相关证据与受控干预的边界；本文增加区分 copy suppression 和事实识别的受限反例，先仅报告，不把具体头当跨任务真实性传感器。

### 250417791v2 LiDPM

Replacement #611，[v1 Tab. I–II](https://arxiv.org/html/2504.17791v1)对[v2 Tab. I–II 和注 1](https://arxiv.org/html/2504.17791v2)。作者明确以 Voxel IoU 计算纠错更新数值，原生成机制不重计。SemanticKITTI validation，LiDPM 完整路径 0.2 m IoU 44.0→25.8，LiDiff 完整对照 38.9→23.0；0.2 m 下 LiDPM 纯 diffusion 旧 43.9 高于完整 LiDiff 38.9，新 19.5 低于完整 LiDiff 23.0。v2 §IV-A 仍写前者在 0.2 m 优于后者，冲突不消音；另 0.5 m 本文 refinement 前后由 45.5→44.4 变成 34.1→36.6，不能沿用“略降”的旧文。CD/JSD 表项保持，不能把更正当重新训练、重跑或真实道路闭环安全。

`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已把 metric 实现和原基准版本绑定；这次是可实证的计算依赖与失效范围，只留勘误，不把感知指标或更正当路线决策。

### 12428 提前监测（仅防御）

New #401，[v1 §4 的 Tab. 1–3、§5 结果、§6 限制](https://arxiv.org/html/2507.12428v1)。只核风险探测与防护失效：输出轨迹文本不可靠时，受限白盒读数比只看文本的监测对象更有预测性；Tab. 1 的 7B 单模型、固定轨迹口径、五个种子的分项中，第一组白盒 F1 69.1、所列 GPT-4.1-nano 52.1。并非所有指标对等，少量人审比较是单独人口；最终标签是相应基准评审器，不等人工安全真值。研究对象限数学推理适配模型的拒答数据，不证明普遍的早停阈值、误报／漏报、用户效用、线上时延或因果。部署还要处理无白盒访问和新模型重新标定。未记录训练配置、提示、数据生成、利用方式或复现材料。

`PLATFORM-MONITORING` [Ch67](../../../../../books/part-06-ai-infrastructure/67-monitoring.md)已有白盒风险传感器的模型身份、标签、基线及失效分责；这组弱监督对照不是实际防护执行证书。仅报告。

## F · 断流恢复后的具名版本

### 241015460v4 SenD

Replacement #524，[v3](https://arxiv.org/html/2410.15460v3)已提出按 checkpoint 变化处理敏感表征并近似评估幻觉；[v4 Fig. 3、Tab. 1–4 与 App. E](https://arxiv.org/html/2410.15460v4)补了成本、模型和下游反侧，并非新发明 dropout。Llama 8B 的部分设置 FactScore 0.39→0.44，但 HaluEval Accuracy 同为 0.74；同版 MedHalt 训练切片的 MMLU 是普通 0.64、SenD 0.42，不能由 App. E 的“多在 2%”概述抹平。熵下降是置信代理，不是错误率、真值或医疗用途验证；近似谱计算的时长也不等完整训练成本。精确 v4 只采用新增对照，不重复评分或采用安全／临床含义。

`TRAIN-PRETRAINING` [Ch28](../../../../../books/part-04-training-system/28-pretraining.md)约 264 行已有按训练状态调目标仍需独立持出与下游回归，不能由控制器代理给更新签发泛化。v4 加一个重要反例，不改变 Book 机制，先仅报告。

### 250311579v2 Vamba

Replacement #586，[v1](https://arxiv.org/html/2503.11579v1)已有长视频压缩读取与混合 decoder；[v2 §9–10、Tab. 6](https://arxiv.org/html/2503.11579v2)新增推理均匀取半视频 token 与原 Vamba 的对照。表中 GPU memory 45,791→33,847 MB，LVBench 42.4→41.6、VideoMME 57.4→56.9、MLVU 65.9→66.5，既不是 token 减半所以显存减半，也不是同质量。该表不给 E2E、SLO 或一般长视频的最优删除比例，且新版训练语料描述较泛，不将版本之间作严格等训练对照。用途只限同表的两个路径。

`MODEL-LONG-CONTEXT` [Ch22](../../../../../books/part-02-model/22-long-context.md)约 131、153–164 行已将历史读取、有限状态和实际容量分开，当前删 token 是叠加在混合执行上的独立预算开关。论文只给一个固定比例和少数数据，不新增取舍规则，先仅报告。

### 其余定点排除

- **#532 Sparse Orthogonal Parameters Tuning**：[v1](https://arxiv.org/html/2411.02813v1)／[v2](https://arxiv.org/html/2411.02813v2)的可读对照未见主法、消融或结果表变化，不以版号重收。
- **#579 BRIDGE**：[v4 §5](https://arxiv.org/html/2503.02445v4)／[v5 §5](https://arxiv.org/html/2503.02445v5)的 AirPassenger 和 Sunspots 零样本预测对照、去 instance／background 等项在两版已有同值；新增明确图注不等新实验。数据说明调整不改变原来报告的机制判断。
- **#612 TD-EVAL**：[v1](https://arxiv.org/html/2504.19982v1)／[v2](https://arxiv.org/html/2504.19982v2)先比 turn／dialogue 的计算与主表，未见新评价证据；新增资助和额度致谢不改变方法。
- **#623 How Hungry is AI?**：[v2](https://arxiv.org/html/2505.09598v2)／[v3](https://arxiv.org/html/2505.09598v3)已核图表文本与主数，图注将中等规模表述为三个规模，未建立未经假设的实测能耗或新比较。保持模型估算口径，不以图注重收。

## G · 有界 New 尾批

### 11882 Marco-Bench-MIF

New #141，[v1 §3.2、§4、Fig. 3、Tab. 10–11 及表后分析](https://arxiv.org/html/2507.11882v1)。语言、文化内容和可判的书写约束要一起本地化，不能只有机翻文本。30 语建设里只有 5 语有平行机翻／本地化原组。Yoruba 的 prompt-level 平均是本地化 22.13%、机翻 19.77%，而表后分析泛称复杂任务机翻会高估，与列举的 Arabic（51.29% 本地化 vs 48.77% 机翻）方向不一致。定点保留对照，既不推出机翻总低估，也不把人工编辑造成的难度、判分器或约束改变归给模型语种能力。单条 constraint 正确和整条 prompt 都满足分别统计。

`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有按人口和判据分验的要求；本地化实例仅报告，非普适语言排名。

### 11932 Hyperphantasia

New #167，[v1 §3–5、Tab. 2、§5.3](https://arxiv.org/html/2507.11932v1)。程序生成的四个视图推断任务分别提高难度并测试外部视觉提示；这是可判定行为切片，不是直接观察模型“心象”。容易的连点任务部分模型达 96%，而容易的七段显示就能出现模型接近零，说明测的任务人口不能并成单标尺。人类七段分数来自少量预查，不与其它任务每题至少三人的人工基线混算；人类在较难抛物线任务也退到约半数。程序生成题和后训练演示只能说明受测任务选择与输入依赖，不证真实物理模拟。

`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有过程、任务难度和独立指标分责；保留这组具体评价，仅报告。

### 11939 PolyChartQA

New #171，[v1 §3、§4.2–4.3、Tabs. 2–3](https://arxiv.org/html/2507.11939v1)。先拆图数据与渲染，再同步翻译图中字符和问答，避免仅把问题翻译却留原语图。验数值用 5% 容差、非数值 exact match，两语人查不是所有语言人工 gold；裁掉无法还原的样本改变支持范围。Qwen2.5-VL-3B 的 0-shot 总计 0.537，2-shot 为 0.505，7B 的 8-shot 0.560 高于其 0-shot 0.538，不能把多示例当统一改善。单次运行，不从平均差分离字体、翻译、判分与视图支持。

`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有证据人口与评分语义分离，本文只是设计特定的多语 chart QA 切片，仅报告。

### 12201 RODS

New #314，[v1 §3–4、Fig. 4、Tab. 1](https://arxiv.org/html/2507.12201v1)。把生成轨迹局部几何当重新计算信号；“hallucination”是该图像集合的畸形／结构缺陷标注，不是真实事实、提示安全或其它生成领域。Fig. 4 的 40 个已标异常检出 29、改善 9；图注和小节标 FFHQ，正文一句写 AFHQ，不用矛盾的文字为数据集归属签字。不能用检测分母充替最终纠正。11k-hands 对照 Euler 的残余 19.4%／2.71s、RODS-CAS 14.3%／4.82s，另一路 Heun 是 18.0%／5.38s，性能方向依分母；不把“无新异常”的有限表格当普适保证。阈值、纠正前向和图像质量评定都计费；模型实现及实际生产 E2E 未测。

`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已有采样误差／复算成本与独立输出评价，该数据集的局部几何 proxy 只作报告。定点检索的十月原资料只留下七月线索，非复用当天候选或已审结论。

### 12318 Discrete Latent Code

New #358，[v1 §3–4、Tab. 2–3、Fig. 5](https://arxiv.org/html/2507.12318v1)。分离嵌入真实图像作为条件时的重建质量，与从零生成可用条件的难度。DiT-XL/2、400 epochs、不用 CFG 或 remasking 的 Tab. 2，DINOv2 gen/enc-dec FID 37.90/2.12，DLC-512 为 4.21/4.09；离散条件更好生成并不保证还原更好。不同基线部分来自既发表数字，Vendi 多样性不是语义 OOD 或真实世界组合保证；SSL 编码、条件模型与图像扩散全部计费。

`MULTIMODAL-REPRESENTATION` [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已分离 codec、语义表示和独立读出。此同表方向翻转保作局部实证，不将无类标签合成当开放分布保证；仅报告。

### 12370 Ambiguity Debate

New #376，[v1 §3–4.4、Fig. 6–7、Tab. 1–2](https://arxiv.org/html/2507.12370v1)。按 leader 与全体请求比较，而非只取达成共识的尝试。Tab. 1 的 conditional success 88%～95% 不等给全部请求的端到端正确，正文的非共识比例亦不能反推表中到达率为同一人口；仅保留已说明的条件分母，不能合成一个净成功率。高基线 Gemma2-9B 单模型报告 80%，辩论反退；所测讨论平均 22.5～28.1 秒，不能拿不同模型默认单次时延算成本净赚。共识不是用户真实意图。

`AGENT-MULTI-AGENT` [Ch82](../../../../../books/part-07-agent/82-multi-agent.md)约 139 行已有共识、未达成、兜底与完整人口分责。本稿为该边界的受限反侧，已有覆盖。

### 12391 视觉路径评价

New #386，[v1 §3–4、Fig. 2、7、Tab. 2–4](https://arxiv.org/html/2507.12391v1)。同一规则的合成网格上分列 text zero-shot、text few-shot、加图；有效路径和“有效才算”的最优率分开。8×8 的大模型组，文本 zero-shot 平均成功 34%、加图 33%，换 20×20 大模型组也只约 4%～5%。部分条件图像有效但群组不是等模型、等输入成本；不能把成功样本上的接近最优等同可靠路径生成。网格没有动态物理误差，不认可实机导航安全。

`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)已有感知、计划、实际执行分开验。这里只增给定输入接口的一组反例，仅报告。

### 12414 AutoVDC

New #393，[v1 §III–IV、Tabs. I–II](https://arxiv.org/html/2507.12414v1)。把疑错框的候选提议与 VLM 验证分开；候选召回限制最终可纠正范围。KITTI 人工合成标签错误的 Tab. I，前段召回 0.96、精确 0.72；Llama 未微调完整系统 F1 0.60、经适配的具名系统 0.93，差异既是学习也受合成错误分布影响。作者排除严重不可见框，不能据此预测真人标注的漏检、良性修改，或自动驾驶安全。清理候选与标签最终接受需分开，未运行训练。

`TRAIN-DATA` [Ch27](../../../../../books/part-04-training-system/27-data.md)已有生成、筛选和真实持出标签的合同，具体视觉数据清查只报告，不将代理等同人工真值。

### 12443 Clarify（仅防御）

New #409，[v1 摘要和评估](https://arxiv.org/abs/2507.12443v1)。本地有效的更新仍可能和旧策略发生语义冲突；只在已界定的原型中先做非执行差异比较和人工澄清，再另行验证。合成拓扑的增量测试只支持这道审查门有意义，不代表合成意图、更新顺序与跨网络安全可自动验证。不保留配置样例、命令、可执行步骤或复现材料。

`AGENT-TOOL-CALLING` [Ch78](../../../../../books/part-07-agent/78-tool-calling.md)约 119、131、151 行已有参数合法性、业务含义与效果时授权互相独立；原型在给定语义冲突下提供防御反例，已有覆盖。
