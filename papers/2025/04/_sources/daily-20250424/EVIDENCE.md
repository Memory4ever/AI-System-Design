# 2025-04-24：分批必要证据

本日北京 04-23，[首批独立准入](INDEPENDENT.md)之后开始。以下是作者实核；不代正式非作者复核。

## D2MoE

[v1 §§3.2–3.4、§5.1、§5.3–5.4](https://arxiv.org/html/2504.15299v1#S3.SS3)。先选专家，再对所选专家选精度；配置细调和校准使用不同 C4 样本。低位宽是可独立重构的基底，高精度请求再搬二值残差位与相关 scale，执行前反量化到 FP16，不把整份 INT2/3/4 同时装入。批中热度和显存预算影响优先级与淘汰；高精度部分可逐出不等任意低精度回退都不损质量。LLaMA-MoE-3.5B、Mixtral 8×7B、128 输入／128 输出的两套端边环境，报告吞吐和峰值占用，另外验任务分与困惑度；准备耗费 GPU、精度 router 加约束和反量化，少请求时摊薄更差。不同极值不当一个共同配置；[Ch54 位片分开驻留](../../../../../books/part-05-inference-system/54-gpu-memory.md#L674)已讲按质量许可调实际算术，论文更早的残差增量载荷和 router 选择只作同原理的另一路有限例子，不写默认方案。

## RAGDoll

[v1 §§4.1–4.4、§§6.1–6.4](https://arxiv.org/html/2504.15302v1#S4.SS2)。检索、生成两个工作者可用不同 batch，跨请求交错但同一请求必须等待检索证据；向量索引分区、权重和 KV 共同竞争 GPU/CPU/disk，切换配置在批边界重新放置及发起队列预取。单 A30 或 A5000 的两台节点负载不同，关闭流水时被迫同批量，不是只有一两个 stream 调用；关闭动态选择或替换预取是另一个对照，70B 的 I/O 变重时相对预取收益小。缺少同线上尾部 SLO、任意质量/检索代价的外推；保共同容量治理和实际任务校验。Ch54/56/76 各自已有资源、批次、检索证据局限；是否值得把三者共享预算闭环集中一处，交非作者核章差额。

## KeyDiff

[v1 §3.1–3.3、§4.2–4.3、A.2](https://arxiv.org/html/2504.15364v1#S3.SS3)。实现用原始 keys 的均值作 anchor，再按 cosine 评分，不计算 Q 的实际权重；Eq.10 的排序最优只针对以全体单位 key 均值替代子集均值的固定参考松弛，不是原两两相似度组合目标的精确最优。§4.3/Table 2 的 normalized mean 是对照。Llama3.1-8B/3.2-3B 的 LongBench、128 token 输入块、2K–8K KV 预算下应分别看平均与单任务，部分 prompt 未触预算前不能称统一省 23%。还要算 anchor、排序/gather 和误淘汰成本；前四 sink 和最近 32 是基线口径，不是 KeyDiff 的固定保留。[Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L1139)已有相关性、真实 attention 和语义保真的区别，具体策略及松弛只留日报。

## LithOS

[v1 §§4.3–4.7、§5–6、§§7.1/7.4](https://arxiv.org/html/2504.15465v1#S4.SS3)。TPC 级给每次 kernel 分配空间位并暂借空闲，人为的有限提交队列与对 kernel 时长预测防优先级反转；把部分长网格拆成较短 thread-block atom，使短停点处能换分配，而不是中断任意在途 warp。实现基于 NVIDIA MPS 和 Driver API 拦截的原型，直接应用可透传不等任意 kernel 都可拆或已验证隔离。单 A100 SXM 40GB、Triton/TensorRT-LLM 0.16、受测推理/训练共存；关 right-sizing/DVFS 的调度对照与另测功耗不混。Fig.19/20 的 HP 时延收益可伴 BE 吞吐退步，预测误差、拆步数、透传和共同 L2/HBM 保持现实成本。[Ch63 既有合法 atom 分支](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#L177)写 PTX offset 与有限队列；此稿另将**同一可调小任务派至会借还的空间 TPC**，是否值得局部衔接交非作者比差。

## Adaptive Parallel Reasoning

[v1 §§3.2–3.3、§§4.3–4.4、App. A.7](https://arxiv.org/html/2504.15466v1#S4.SS3)。父输出 spawn 及上下文分配，子生成后 join，监督起点与终局反馈一起调节父/子的搜索。关键路径的顺序 token 是延迟下界代理，不是总 token 或算力。固定上下文、固定总 token 及固定 wall time 分开比较，实测在八 RTX A6000 给主线程一张、子用剩余 GPU，单秒快不等同 GPU·s 等价；并发调度、重复上下文和 join 慢支路会耗费。Ch79/82 的任务划分与合流由框架或策略负责，论文为 Countdown 上的局部学习对照，只报告，不推出一般任务/推理集群最佳。

## Bigram Subnetworks

[v1 §§3.1、4.2、5.1、6.3、App. A.1](https://arxiv.org/html/2504.15471v1#S6.SS3)。固定 Pythia/GPT-2 的真实预训练参数，训练连续稀疏 mask 去近似只给当前 token 的经验 next-token 分布，再比较同层同参数量随机消融或直接拟合完整 LM 目标的子网。英语 OSCAR 且模型上至约 1B，破坏子网时 held-out loss 上升与第一层激活方向变化不是找到唯一或足以运行全模型的电路；mask 优化也消耗计算与候选范围。乃有限干预及效果的对照，不以少参数命名“模型全部知识”；Ch5 关于受控干预的原则不改，保实验证据仅报告。

## WALL-E 2.0

[v1 §§3.1–3.2、4.2–4.5](https://arxiv.org/html/2504.15785v1#S4.SS5)。用探索轨迹提取可执行规则及关系/场景表示，让模拟的未来状态预测参与回看计划；无 RL 更新不等无交互或无需迭代。Mars 的 achievement reward 与几何平均 success score、ALFWorld 的最终成功率不同；规则/图分开移除有性能退步，单加 world model 的收益很小，不能推同时更强或目前的符号规则为真实因果。要保计划、环境探测、更新规则和拒绝执行分工，限定游戏环境，不延伸真实机器人权限或物理安全。本篇局部证据仅报告。

## StreamRL

[v1 §§4.1–4.2、5.2–5.3、7.1–7.4](https://arxiv.org/html/2504.15930v1#S4.SS1)。即使保持同步更新，样本完成即可发给 reward/reference 等消费者，不必等待整个固定生成批；GPU 动态合批不等中途改变这批参与更新的 policy 版本。异步允许固定滞后，必须保存采样版本、训练版本、实际回报、允许过期条件；长度预测另负责慢尾分流，绝非删除长样本或奖励高低的标签，依据历史 P50/P90 会遇策略分布漂移。7B 生成池异构试验将 32 张 H20 与 H800 trainer 组合，报告的是对硬件费用归一的局部吞吐；32B PPO 一步滞后的内部样本只给一条经验可行性反证，不证明加速倍率/收敛普适。一并计模型权重搬运、跨域环境、动态批、空转与未用样本，保同步基线。[TRAIN-RLHF Ch31](../../../../../books/part-04-training-system/31-rlhf.md#L1773)已有按字段完成交付，且在冻结生成策略、等待全批 optimizer 的前提下提前消费；不在 Ch36 另写。

## LiveCC

[v1 §3.1–3.2、§5.2/5.4、App. 8.2/9.1](https://arxiv.org/html/2504.16030v1#S3.SS2)。粗 ASR 片段的词时间由均分近似得到，SFT 还有 WhisperX 词级对齐；交错帧与文本，视觉 token 作为输入而非生成目标，区分帧间暂无讲话和真实结束。该策略新加弱标签、编码与流式后处理中间状态，不证明口述都观到了正确画面。LiveSports-3K 用经提示的 GPT-4o-08-06 以 ASR 参考评成对语义和风格，同版本也产出比较基线；交换次序不能使裁判独立，不是新训练的裁判或人类真值。和须等待整 clip 的模型比首响应，等待输入本身已不同，不能替代同视野、生成预算、吞吐和准确率对照。只报告受限结果，不写通用实时控制或数据规模阈值。

## MMInference

[v1 §2.3–2.4、§3.2–3.3、§4.2–4.6](https://arxiv.org/html/2504.16083v1#S3.SS2)。某些 head 仅 Q 或 Q 与 K/V 都跨模态出现稀疏模式断点，先分类型再以 permutation 把同模态查询/键聚到可处理的范围，并保顺序/因果条件，而不是改变全局 token 位置含义。选各模态末段估索引与离线 head-pattern 搜索叠加近似；视频网格与语言 pattern 不通用。作者对指定长 VLM 与合成针插、视频 QA 分别作质量验证；1M 的局部 kernel 与所报 prefill 端到端按各自基线比，不移给 decode、全部 prompt 或线上 GPU 集群，重排、meta 与选择器都算。现有长上下文／Prefill 章节已有模态与计算稀疏边界；具体跨边界置换要不要局部采用，先独立比差。

按[精确写前复核](INDEPENDENT.md#三处实际逐字-pre)，实际仅在 [Ch43 L503](../../../../../books/part-05-inference-system/43-prefill.md#L503)写入批准的 MMInference 段与唯一 marker。作者重新读盘 L501 的原分工、L503 的受控布局和 L505 的 page/batch 后续约束：三段保留算法选择、逻辑可见性和 engine 消费的分工。全文件写后 SHA-256 `1edb786179e2f2bbc809f73300c8e03fb81e83bba8e84e6002e8aefc38b2efc2`；该路径 `git diff --check HEAD` 通过；待独立实际写后回执，未标整合。

## TTRL

[v1 §§2.1–2.2、3.1–3.3、4.1–4.3](https://arxiv.org/html/2504.16084v1#S4.SS3)。模型多次作答及抽取，多数答案当伪标，再把命中伪标的信号给 RL 更新；这仍是从模型先验来监督，不是外界正确性。每个测试 benchmark 单独拿其无标签输入做适配再报告 greedy pass@1，另报 Avg@64；与 Fig.3 跨数学题集评测是两种口径，不当未见题泛化。Qwen2.5-Math-1.5B、Llama3.1-8B-Instruct 在 AIME24 并未同样获益，原因不唯一。样本量、问题难度、错误多数、自举不稳、全采样/更新/独立评价均计；不是模型在回答期间自然升级。[TRAIN-GRPO Ch33](../../../../../books/part-04-training-system/33-grpo.md#L650)已有同目标人口适配和独立泛化区别，不重写。

## OpenAI gpt-image-1 Images API

[精确发布正文 Safety / Pricing / Get started](https://openai.com/index/image-generation-api/)。当期把已有产品能力开放到一套可程序化 Images 接口；支持生成与图像编辑的参数约束、资源与组织验证因调用入口而异。内容审核和 C2PA 来源元数据各自解决不同问题：有凭证不是图像真实、安全或版权证明，审核可选配置也不是无害保证。按当时正文，Responses 集成是未来能力，不能拿现在文档倒推；价格和调用限制是历史版本事实，非性能或安全对照。仅报告上线接口与访问资格，不把两次同族推出分别算架构首发。

## TensorRT-LLM v0.20.0rc0

[官方固定预发布 Highlights](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc0)。定点区分服务入口 `trtllm-serve` 的多模态接入，与 `trtllm-bench` 的多模态例当时仅图像；还有 MLA unfused RoPE 支路和实验 Triton LLM API backend 的范围，不能说这些入口及设备能互相代用。验收要固定 rc、模型、实际请求格式、设备、与旧 fused 路径的行为/数值/质量对照；发布页没有给可转用的全栈性能证据，未运行此历史版本。Books 仅报告当时支持边界，不更新 Ch49 的常设原则或产品清单。

## RAGDoll 与 LithOS 实际写入

按[实际重新批准的逐字稿](INDEPENDENT.md#ch43-实际-postch56-修订-prech63-局部重签)落稿。作者读回完整新增与两侧，不代非作者写后。

- [RAGDoll Ch56 L318](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L318)：L316 原 operator DAG 及 backpressure → 两阶段批量、批间驻留与异步预取 → L320 总结稳定取舍，未动两肩。全章 `f159340432d3719e28c89cab8be7f6f5bc471f4127807d4c8611865ee5dca371`。
- [LithOS Ch63 L183](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#L183)：L179 时间复用及 L181 原 marker → 空间容量的借还权 → L185 独立的重放资格，未覆盖同文件其他并行修改。全章 `9f4faee8de33c1f3e345ba1197dcdae47cc96d25712fae48fbfef551ffd32080`。
- 限两路径 `git diff --check HEAD` 通过，均待非作者按实际写入做 POST。
