# 2025-03-01 Daily：arXiv 作者 B 批

窗口为 2025-02-28 BJT。以下是从目标日原榜完整题摘筛出的机制及固定版本必要证据，不代替独立复核。首批审阅边界见 [PRE](INDEPENDENT.md#pre首批题摘校准)。尚有日期疑点的材料不计为已入选。

| 榜位及原件 | 提议及证据状态 | 作者 Books 判断 |
| --- | --- | --- |
| #175 [Mixtera v1](https://arxiv.org/html/2502.19790v1) | 3+2+2=7；深入；待回读同一工作论文的 ETH 日期字段 | 对 `TRAIN-DATA` 的潜在差额是动态配比的声明和实际交付分开，并把耗尽重分配当作可追踪状态；待验证书稿现有覆盖 |
| #189 [Comet v1](https://arxiv.org/html/2502.19811v1) | 3+2+2=7；深入；核 Flux 的早期版本是否已有相同 MoE 路径 | `TRAIN-DISTRIBUTED-TRAINING` 的潜在差额是两个方向按 consumer 的依赖轴切分再重组 tile，待对位 |
| #211 [RingAda v1](https://arxiv.org/html/2502.19864v1) | 2+2+2=6；标准证据 | 仅报告：窄 mBERT 模拟不足以改变通用 adapter、流水与版本合同 |
| #228 [Order-Centric Augmentation v1](https://arxiv.org/html/2502.19907v1) | 2+2+2=6；标准证据 | 仅报告：同一逻辑依赖的先后约束需要保护，受测改写不能成为一般数据增强策略 |
| #232 [SkipPipe v1](https://arxiv.org/html/2502.19913v1) | 3+2+2=7；深入 | `TRAIN-PIPELINE-PARALLEL` 可能缺按微批省略实际模型 stage 的另一条优化合同，不能混进普通 1F1B；待对位及审稿 |
| #259 [Do Sparse Autoencoders Generalize? v1](https://arxiv.org/html/2502.19964v1) | 2+2+2=6；标准证据 | 仅报告：单一模型版和选择程序的可答性不能充稳健概念识别；不移植为通用监测阈值 |
| #268 [Lookahead Limitation v1](https://arxiv.org/html/2502.19981v1) | 2+2+2=6；标准证据 | 仅报告：Ch8 的机制研究与行为切片分账不变；不能将当前受测启发式写成架构下界 |
| #311 [Collab-Overcooked v1](https://arxiv.org/html/2502.20073v1) | 2+2+2=6；标准证据 | 仅报告：游戏内过程与终局分计是有效诊断，不足以另设生产多 Agent KPI |
| #315 [LongRoPE2 v1](https://arxiv.org/html/2502.20082v1) | 3+2+2=7；深入必要证据；作者仓声称 02-27，公告落 02-28，个案日期待核 | 入选及章节采用暂缓，先核最早同正文公开。Ch22/13 不因作者命名「near-lossless」采普遍无损 |
| #333 [Concise Reasoning v1](https://arxiv.org/html/2502.20122v1) | 2+2+2=6；标准证据 | 仅报告：有限数学验证下的自产训练配方，未建立省时、可迁移或无能力损失 |
| #433 [RAPID v1](https://arxiv.org/html/2502.20330v1) | 3+2+3=8；公式与实现协议中的中心精确性按受影响必要段深入 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48 放宽接受的过量质量](../../../../../books/part-05-inference-system/48-speculative-decoding.md#L1282)；同构 EARS 反例已经明确补样无法撤回逐点超额，没必要再抄一个案例 |

## 固定版本证据

### [Mixtera v1](https://arxiv.org/html/2502.19790v1)

v1 §4–5、§6.1/6.3。用只读 metadata query 和带配方身份的 chunk 将存量语料、采样分布和 loader 局部处理分开。不是替换存储或让 trainer 对配比反传。The Pile 241M 样本上，查询 29 s、建索引 18 s，首次额外 checkpoint 序列化可达 13 min；单 node 4×GH200 的 162M/FSDP BF16 对照，随机定位的低 worker 反侧和 4+ worker 近似同速均保留，扩展 256 GPU 的条件不含 PP/TP。超大语料不是超大受测模型。ADO 配方和数据面能力是两条证据：小模型最终点不一致，图 6 中 Books3 耗尽后用 best-effort 再分配；需要同时记 requested 与实际消费，不拿请求的 token 配比签实际数据血缘或普适收敛。ETH 记录明确链接同一 DOI 且显示无时刻 Date 02-27，不能把它自动认作独立更早正文。

### [Comet v1](https://arxiv.org/html/2502.19811v1)

§2.2、§3.1–3.2/Figs. 4–6：dispatch→GroupGEMM 按可独立消费的 token 行组织 tile，在远端请求进行时先用本地就绪输入；GroupGEMM→combine 沿独立输出列切，待该列所需 experts 输出齐便归并和发送，不能用某个 expert 完成代所有 top-k 已就绪。CTA 分工使 NVSHMEM 处理通信而不把长延迟远读塞进计算管线，仍付 buffer/排序/资源争用。§5.1–5.3 的 8×H100 80 GB/NVLink，Fig. 9 针对 Mixtral、Qwen2-MoE、Phi-3.5-MoE 的受测前向运行；Attention 在对照间相同，论文所报相对四项基线延迟少 31.8–44.4%，FasterMoE 只支持 EP。不能将 MoE 层或前向倍率当长程训练、线上生成、跨节点 SLO 或普遍正确性验证。通用 CTA/融合不是精确 MoE 两侧轴的实验证据。

### [RingAda v1](https://arxiv.org/html/2502.19864v1)

§III–IV/Fig. 3：在同一 ring 依次转运 activation，由当前拥有数据的起点算 loss；adapter 前段冻结时反传可在最早需更新的 stage 停止，冻结部分可以分开排前向，仍受正在更新的 stage 的数据/版本约束。作者以 mBERT/SQuAD 与 RTX3090 四次运行、trace-based 设备和网络模拟比较环形方案；模拟不是已部署的移动设备群。只有固定轮次的冻结分支减少相应反向，不是省去 encoder forward、所有传输或一般无陈旧性保证。留作 [Ch38 流水与状态](../../../../../books/part-04-training-system/38-pipeline-parallel.md#异步-pipeline去掉-bubble-会把成本移到参数版本) 的局部案例。

### [Order-Centric Augmentation v1](https://arxiv.org/html/2502.19907v1)

§§4–6、Tables 1/2/4 分开打乱独立前提和按生成的依赖 DAG 重排解答。LLaMA3-8B-Instruct 的 RuleTaker shuffled test 中 Vanilla SFT 68.65% 对前提增强 80.15%；答题步骤的比较另选 CoT SFT（78.80% 对 82.70%）。FOLIO 的同底座 DAG 76.85% 对随机打乱步骤 69.21%（shuffled test），但 LogicNLI 的随机臂和组合增强不总与同方向。新增样本量、自动抽取依赖、四轮全参数训练和任务内划分限制因果及迁移；不同的合法排序不是新增证据，也不由形式化外观保证推理忠实。

### [SkipPipe v1](https://arxiv.org/html/2502.19913v1)

§3.1/3.2 与 Fig. 3/4：固定一条完整计算图时，流水调度只改变等价工作的时间；这里以逐微批省略部分中间 stage 改变训练 forward/backward 的路径，需约束首尾、跳过比例和中间 stages 的均匀曝光，再按路径冲突、链路和空泡安排。1.5B / 6 stage / 20 个逻辑节点 / 33% 跳过下，16K token/microbatch 跨 50 网络条件测得最高 55% 的 pipeline 时间改善；H100 承载多个模拟节点、0% 对手只有 18 节点并按 18/20 校正，未测 DP 参数聚合。RedPajama 500M 从头和 TOPv2 8B LoRA 的 validation loss 另在完整模型上独立重跑，不能把它拼成相同硬件等质量生产收益，也不能给更大模型的任意跳层颁发保证。原固定 stage/1F1B 在需保持训练目标和稳定恢复时仍合理。

### [Do Sparse Autoencoders Generalize? v1](https://arxiv.org/html/2502.19964v1)

§3–4/Figs. 2–6：Gemma 2 IT 固定 131K 宽 SAE，取第 20/31 层末 token。在 SQuAD 约 2K 平衡样本上找 1-sparse feature，用 residual 线性探针对照，再查不同可答/不可答人口。合并 feature 增强域内表现时 OOD 不一定超过最佳单 feature，换用 BoolQ 训练可让迁移大幅变差；其中负样本生成方式只代表一种不可答。部分域内本来有可用 feature，不等标准搜索会找出可迁移者。仅对读出能力与评估迁移提出反证，不从单任务 probe 证明或否定真实拒答机制；[Ch5 已区分表征读出和使用](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md)。

### [Lookahead Limitation v1](https://arxiv.org/html/2502.19981v1)

§§2–5、App. F/G：把低位背景分成单位邻近就可裁决和必须看更远进位的切片，结合不同 tokenization 的 Mistral/Gemma/Llama 在受控加法上的逐位准确率和 probe。App. F/Table 3 的零样本 Llama 全答案正确率，二操作数 0.992、四操作数 0.595、八操作数 0.037；八操作数的各位差别仍大，不可换成统一随机猜测。App. E/Table 2 的简化期望假设不能当估计实际自然语言样本，probe 可读取不等模型因果上只能看一位。该证据只限制受测模型及设定，不证明训练不能学到长进位或该限制来自所有 AR Transformer。

### [Collab-Overcooked v1](https://arxiv.org/html/2502.20073v1)

v1 §§3–5/Table 2、Fig. 3：两个角色行动权限不同，必须互相提供资源，分开观察协作发起/响应、成功率与进度。10 个基础模型，30 任务、6 层难度，每任务重复 10 次；GPT-4o Level 1 成功/进度 94.00/85.92，Level 5 2.00/29.13。两个量尺不能相加；难度变化也同时改变最小动作与步数，很难单独归因于语言沟通，闭源 API 与开源 vLLM 不是等预算扩模实验。不能把新版的模型组、外部 leaderboard 或最终合作得分当生产授权、协同效率或推理阈值。

### [LongRoPE2 v1](https://arxiv.org/html/2502.20082v1)

§3.2/3.3、§4/Tables 1/2：按相关针的 answer-token PPL 搜非均匀旋转尺度，以原尺度继续短窗和重标尺度长窗的混合训练缓解两个目标争用；长窗接受并不等任务有效，原台架最大 128K 的 RULER 均分对照中 Phi3-mini LongRoPE 53.71 对 LongRoPE2 58.81，而 4K NTK 91.34 对 LongRoPE2 90.41。加长不保证无能力损失，也不能从跨 recipe 预算比推出相同质量的训练成本倍数；额外 needle 校准、混训、长窗 KV 与短长 check 另计。

### [Concise Reasoning v1](https://arxiv.org/html/2502.20122v1)

§3–5/Table 2：让 few-shot 条件扩大自产候选中较简洁正确解的比例，而不是对已生成过程直接截断。五个受测模型的 budget-matched 8+8 候选在 GSM8K 为 76.24/160.59 token，普通零样本为 78.06/241.87；MATH 为 47.52/384.43 对 46.40/480.37，不同数据集反侧保留。生成候选条数配平不代表生成 token、验证、示例制作或总成本配平，且没有正确候选的题会退出训练池。少输出 token 不等时延、正确性或泛化同质；不把训练的例子选择当测试阶段停止阈值。

### [RAPID v1](https://arxiv.org/html/2502.20330v1)

§2.3/2.4、Algo. 1 与 App. B：全上下文仍由 verifier 保持，短检索上下文只做 proposal 时，可以用传统 ratio/residual 维持原目标。将草稿的信息并入 verifier logits 则是另一种策略。令原分布 `p=(.5,.5)`、草稿 `q=(.7,.3)`、转移强度为 1，则按 Eq. 6 得 `p_hat≈(.5987,.4013)`，未触发尾裁剪。第一个 token 已接受的无条件质量就是 `min(.7,.5987)=.5987>.5`：Eq. 29 推得负残差，算法中的正部裁剪不能撤消已经交付的超额。因此不采用 App. B 原目标分布的普遍结论，不把反例外推成对实验或后续实现的否定。v1 Table 1/§3、App. C 的 2.10× 是 120K 输入、最多 1K 输出的 LLaMA-3.1-8B 同规模 draft、LongBench v2 Long/CoT 的相对 decode 吞吐，prefill 26.37 s 对 25.89 s 不降；更大草稿配置另用七块卡。检索准备、双上下文 KV、接纳率和独立质量照样必须验。Ch48 已有覆盖，不再写同构反例。

## 第二批必要证据

以下按固定 v1 的本窗公告路由，不预签独立准入或 Books。

### [ConvCodeWorld v1](https://arxiv.org/html/2502.19852v1)

New #205，2+2+2=6；良性代码题的评估协议。§§3–5/Table 3：在 9 种编译、测试覆盖与模拟文字反馈组合中，任务终点覆盖与早点解决分别计分。静态 ConvCodeBench 复播固定参考模型的代码和反馈，让待测模型只在给定状态接手续写；这不是评价自己先前动作形成的在线轨迹。作者在该任务和参考日志下报告与动态测试的模型排名相关性 .82–.99；换参考强弱会改看见的错误人口，且模拟反馈不是真实用户。仅报告：Ch66 仍需独立核真实状态和目标反馈，不由高相关替代多轮环境验收或操作权限。

### [Optimus-2 v1](https://arxiv.org/html/2502.19902v1)

New #227，2+2+2=6。§4.1/4.2、Table 2 只采 Minecraft 仿真：任务 planner 提出子目标，低层把带有历史动作的观测压成定长行为表示，用目标约束下一动作；训练同时用示教和 VPT teacher，不能单独归因于历史压缩。GOAP-VPT 在原子采集任务的平均 logs 奖励 15.0，GROOT 14.3，GOAP-MLP 7.2；这些是计数型奖励，不是百分比成功率，模型的读口和教师也共变。仅报告：游戏内局部接口不取消 Ch26 的状态观测、实体控制和闭环验收。

### [Meta-Reasoner v1](https://arxiv.org/html/2502.19918v1)

New #235，2+2+2=6。§4.2–4.3、Tables 5–6、Fig. 3：让报告当前进度的模型与选择继续/核验/换策略的控制环分工；固定可选策略或动态增添策略均依赖进度/成本代理。Game of 24 的 GPT-4o-mini 完整配置 89%，去报告 85%，改成直接选策略 82%，直接 CoT 4%；不能假定这些是同生成 token 或同服务时延。动态臂有更多策略及额外管理开销，归一化成本图也不覆盖任意控制任务。仅报告：不以自评进度批准普遍停机、可靠规划或等预算最优。

### [Joint Fusion and Encoding v1](https://arxiv.org/html/2502.20008v1)

New #278，2+2+2=6。§3.2、§4.6/4.7/Tables 2/4/5：同一多模态 backbone 在单个查询或候选内部先联合编码各模态，再以独立 embedding 检索；不是对每个 query–document pair 做 cross-encoder。GeneCIS 条件检索均值 R@1 20.1，所报相同数据 BLIP-FF 17.9，但换 backbone、两阶段适配和交互方式，不能将差值纯归早融合。M-BEIR 子集有采样和 LoRA 参数的异向结果；不按视图数或局部 recall 支付编码、索引重建和线上预算。仅报告：不以局部图像条件评价改变 Ch23 与 Ch76 的表示和检索职责。

### [AsymLoRA v1](https://arxiv.org/html/2502.20035v1)

New #293，3+2+2=7。§3.1–3.2/Eqs. 2–3：联合训练一份共享输入因子 A，在不同任务/专家上保留各自 B；当 A 相同且约定尺度一致，线性输出可写成 `(sum_j w_j B_j)(A x)`，而不是给任意独立训练的两个 adapter 找一个必然无损的同 rank 基。输入依赖的权重仍在线计算，不能离线归成一个静态 delta。固定 LLaVA-1.5/Vicuna-7B 冻结底座、默认 rank 32，Table 4 的 TextVQA 为 54.25 对 MoE-LoRA 53.84，VizWiz 的 Unanswerable 23.65 低于 24.80，Yes/No 78.10 低于 82.15；不以平均分覆盖各任务反侧。§6 明示 inference 路由有开销、未验证新模态。候选差额在 Ch30：结构上共同学 A 不是事后从独立 delta 保证求交，是否已有明确覆盖仍待同章邻段独核，不能把 per-request 中间激活或基座 state 自动复用。

### [GPU Frequency Switching Latency v1](https://arxiv.org/html/2502.20075v1)

New #312，2+2+2=6。§V–VII/Tables I–II：请求设频后实际稳定有独立代价，作者以微基准迭代稳定分布识别完成，避免大样本计时的均值标准误过小而误判单次达到目标；从各始/末频率配对而非只测单个升频点。表中 A100 SXM-4 的 worst-case 汇总最大 22.716 ms、GH200 最大 477.318 ms，是过滤异常值后的受测频率配对极值，不是任意 GPU、当前驱动或 SLO 的最坏界。该结论不替硬件测温、应用端到端与负载变化，开关频率的代价已由 Ch56 纳入路由净收益；仅报告，不用通用微基准改 Serving 默认。

## 具名日期与范围边界

- #185 [DiffuSearch arXiv v1](https://arxiv.org/html/2502.19805v1)的同题 ICLR 原件已定位：[会议条目和全文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f93df618c6907bc0a03222040d70d004-Abstract-Conference.html)。OpenReview 具名 forum `A9y3LFX4ds` 返回验证，不绕；仅确认同核心，仍需可定位到窗前或窗内的公开版本记录，不能按会议录用日或第三方索引时间裁定。
- #192、#218 不读或转写操作；#209 与 #256 依项目范围排除领域应用；#319 是固定农作物图像数据集，不进入具体机制证据。#205、#227、#235、#278、#293、#312 已在第二批记录；#215、#216 见下。其余具名查漏 #234、#241、#252、#260、#263、#269 等按是否改变机制、对照决定，不能只凭标题命中先收。

## B 批第三次必要证据

### [C-Drag v1](https://arxiv.org/html/2502.19868v1)

New #215，2+2+2=6。§3 将用户指定的对象轨迹，与其余物体受影响后的候选轨迹分开；感知生成对象位置/类别，再让上游推测相互作用，将多条轨迹作为视频生成条件。§4/Table 1 的 VOI 是 72 个视频、711 条标注轨迹；Eq. 3 单独核所有受评移动物体的平均二维位置误差，不拿画质分代替。Table 2 的 MOC 为 46.47，对 DragAnything 71.50、DragNUWA 72.09；这组对照同时有感知、轨迹和生成器差异，不能证明语言推理单独造成增益或视频遵守物理定律。需要计对象识别、轨迹预测和生成各层成本；未披露线上预算。仅报告，例证可控视频中外观、运动与可执行状态应分开验收，不当作机械控制器。

### [MMKE-Bench v1](https://arxiv.org/html/2502.19870v1)

New #216，2+2+2=6。§3–5/Tables 2–3 分别看原编辑问题、未编辑输入是否保留、变体能否读出编辑、组合问题能否使用它；以实体、视觉语义和用户特定结果拆分失败。BLIP-2 的 SERAC 在视觉实体切片 I-Loc 99.69、I-Gen 20.49、Port 19.76；视觉语义切片为 99.16、17.96、3.81。高局部保留率不是新知识可迁移；统一 token-level accuracy、生成后人工核改的题库与被测模型限制解释。顺序编辑评价第一个知识项，也不等全部历史安全或运行成本。仅报告：不推广为真实用户数据的写入、权限或泛化保证。
