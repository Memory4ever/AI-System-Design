# 2025-04-18：首批必要证据

北京 04-17 的 [实际原榜](DISCOVERY.md#原榜)及[非作者准入回执](INDEPENDENT.md#首批准入与代表排除)已在盘。本批覆盖十项精确 v1；FLIP 的作者早稿归属与机构具名项另核，不以 V3 或此作者记录代替独立复核。

## #4 SFT or RL?

[v1 §§3–4、Tables 2/3/5](https://arxiv.org/html/2504.11468v1#S4)。在所测视觉语言起点，先 SFT 复现带自我反思措辞的轨迹，并不保证测试时更强。监督数据分别按风格筛约 55K、困惑度筛约 25K 及全量约 126K，改变的是样本和人口，并非三档定量抽取等价分布。在论文比较的 Qwen 视觉模型上，先用 25K SFT 再 GRPO 没有优于直接 GRPO；冻结视觉部分及采样、训练预算和 VLMEvalKit 验收限定这组结论。另在 Qwen2.5-VL-3B Table 5 比较无 RL、规则反馈、规则叠加 open-ended feedback，分别看 MathVision、MathVerse、WeMath 和去掉不同分量；有按任务下降，不能用奖励一项的提升解释全部 SFT 对照，也不能由反思字样或取样表现推内部结论。正文的部分百分比叙述相互冲突，使用原表各档而不复述合成倍率。

[Ch29 数据质量](../../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难)已把表面轨迹、解题信号、任务分布和回归分开。本论文新增的是特定视觉监督集合与 reward combinations 的反侧，不足以改写稳定机制或取消 SFT；仅报告。

## #37 ReTool

[v1 §§2.2–2.3、§3.1 及主结果](https://arxiv.org/html/2504.11536v1#S2.SS3)。冷启动以能执行、经验证的 tool-augmented 轨迹 SFT，之后用真实解释器返回继续 PPO rollout；解释器输出是读取的条件，不是可训练 policy 动作，`interpreter` 段从 loss 屏蔽。Qwen2.5-32B-Instruct、verl PPO、mini-batch 512、长度上限 16384、KL 系数零的对照，在 AIME24/25 按多次采样估单次通过率；不能把开工具结果、仅文本对照及外部不同协议数字视为同起点同计算量的中立比较。所报 400 和 1080 只说明不同训练路径达到作者比较点的 step，不计冷启动、解释器队列/执行、rollout 长度与成功反馈协议，不是净训练成本。工具调用奖励不能替部署权限、工具可靠性或一般数学推理能力签字。

机制比差：[Ch33 工具结果 loss mask](../../../../../books/part-04-training-system/33-grpo.md#L2016)已解释观察可改变后续模型分布但不是模型动作；[Ch29 视觉工具示教的分段验收](../../../../../books/part-04-training-system/29-sft.md#L235)已解释示教初始化与实际工具反馈训练是不同人口。标 `已有覆盖` 只指上述稳定机制，保 ReTool 为一项经过限定的实际佐证，不把 PPO 说成 GRPO。

## #40 NodeRAG

[v1 §2.5、§§3.2–3.3、§4、App. A/B](https://arxiv.org/html/2504.11544v1#S2.SS5)。让实体/术语精确命中与语义稠密入口共同定位起点，再用浅层 PPR 传递分数，而不是先把同一邻域所有内容拼成摘要。实体名称与上层标题只用于导航，不当答案证据；PPR 后返回仍按 retrievable 类型过滤。GPT-4o-mini、temperature=0 和统一答案提示的对照区分取回 token、答案 judge 和入库建设/查询费用。App. B.1 从 MuSiQue 抽 175 题做总体评估，§4 在同设置下另做局部消融；20 条估计只指 MuSiQue 以外的 GraphRAG global 查询时间与取回 token，GraphRAG local 也存在更快情形。末答评估为 LLM judge，不是人工逐条验引用，因此不从胜负率推证据可信度、通用 latency 或多类型图的各独立收益。

[Ch76 关系导航](../../../../../books/part-07-agent/76-rag.md#关系导航要分开实体身份边语义与查询约束)已经区分结构类型、候选检索边、身份绑定、回到源文本与 Reader，且要求独立验假关系；NodeRAG 的 PPR 深度、具体结点类型和消融结果作为版本和局部验证留日报，不追加新的知识节点。

## #70 DFloat11

[v1 §§3.1–3.3、§§4.1–4.2](https://arxiv.org/html/2504.11651v1#S3)。BF16 符号/尾数原样保存，以 Huffman 变长码保存指数。每大块用原始变长流和每线程 5-bit 启始差定位码字，先数出本线程负责的解码元素，再以 block 内 offset 还原正确输出次序；这将变长存储与固定输出顺序连接起来，而不是将权重值降精。按 Transformer block 解压到暂驻缓冲，仍需为元数据、在线 codec、线程不均衡及物化 scratch 付费。§4.1 的公开数值从空 prompt 生成 100 token、每配置五次，涉及压缩后可驻留对比 CPU offload 或双 GPU；§4.2 的 Llama3.1-8B/A100-40GB 十次测量才单独展示原权重已能驻留的 decode 开销及摊销趋势。解码后 bit-exact 不代表所有 kernels、环境或生成路径有实测逐输出一致，也不担保端到端更快。

[Ch54 lossless weight 论证](../../../../../books/part-05-inference-system/54-gpu-memory.md#lossless-weight-compression-需要与-gemm-tiling-联合调度)已写 bit-exact 与算术精度分离、变长索引/offset、暂存费用、offload 反侧，但对应 NPU 规则化低/高位宽工作。GPU 路径在未固定码宽时怎样恢复输出 offset 是可复查的具体替代；拟交非作者在这个局部判断是否值得一句融合并完成必要 PRE，不先写章。

## #119 Climbing the Ladder

[v1 §§2.1–2.5、§3、App. B / Table 2](https://arxiv.org/html/2504.11741v1#S2)。用公开参照模型的多次实测对 AIME24 分组，查看 Qwen2.5-32B-Instruct 使用 OpenR1-Math-220k 不同范围的正确示范之后，易题和难题的提升及错误类型是否一样。实验一般每题 8 次、T=1，分别报平均成功率和至少一次成功的 coverage；AIME24 数量有限，参照模型先界定难度，不是独立的普遍难度标尺。加同类数据在最难切片收效受限，不说明增加新类型示范，改变模型、训练机制或工具路径都无效，外部 o1 等比较不能补等预算证据。[Ch29 监督质量与有效性](../../../../../books/part-04-training-system/29-sft.md#为什么少量高质量数据也可能有效)已要求按样本有效信号与泛化验收；该分组和特定平台结果不是训练路线通用阈值，仅报告。

## #123 CPU–GPU Coupled Inference

[精确 v1 §3.1、§4.2、§5.4，Figs.10–11](https://arxiv.org/html/2504.11750v1#S5.SS4)。追踪主机发出 kernel 到 GPU 真正开始的间隔；所定义 launch interval 还含排队、隐式搬运或驱动开销，不自动隔离 CPU 指令。FP16 PyTorch 2.4.1/CUDA 12.6、Intel+H100 / AMD+A100 / GH200：BERT-Base 的 TTFT 优劣在不同 batch 有交叉，在 BS=1 GH200 可更慢，BS 较大则比另外两组快，GPT2 和 Llama3.2-1B 的切点又不同。位置与 CPU/GPU 空闲 trace 解释哪段先饱和；不同 CPU、互联、设备配置均变，不能把性能差单归共享速度；encoder 的首个返回在作者定义下也非通用服务 p95。Ch52/56 的瓶颈/预算分层已经存在，保具体 trace 定义与局部反侧，只有报告。

## #128 Shared RAG-DCache

[精确 v1 §§3.1–3.2、§4.2](https://arxiv.org/html/2504.11765v1#S4.SS2)。预先按文档 chunk 存磁盘 KV，等待队列中可由另一设备提前生成、供多个实例共用。存在文件不等可安全接到任意前文；需要同模型、位置、前缀依赖、版本和匹配假设，核搜索或读取错误后的回退。作者双 GPU/同主机 Llama3.2-1B、SQuAD v1.1 千问流、40 req/s、top-k 1 或 2，故队列预测能重叠；刻意关内存 cache、只看 Prefill、未独立测回答质量。GPU 独占生成对比 CPU 提前生成时还改变两 GPU 用途，队列为空或磁盘受挤压时不能预计相同收益。[Ch45 模型/上下文身份约束](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)与 Ch76 已分 precomputation、cache validity 和 RAG，有限离线路径仅报告。

## #153 InferSave

[精确 v1 §§IV-C–F、VI](https://arxiv.org/html/2504.11816v1#S4.SS3)。先把权重、activation 和 KV 按显存可行性分类，允许 KV offload；再用 per-phase 的实测校准性能估计，在预测 TPS 门内按价格选 VM，时间预算不是显存过滤条件。在线 128/512 token、3,000 个请求，离线 1024/128、1,000 个请求、三次实例测量，代表比较 OPT-2.7B batch 32；短线上可全驻留，强行 offload 或只看卡峰值不是同一个约束。以 400/600 TPS 阈值选取的实例不能换算成 p95 延迟、当前价格或其它量化模式；离线把 SLA 放宽后选择相对容量与货币换取带宽费用，是另一分支。Ch54/70 已分容量、实测与买单对象，有限 VM/价格事实仅报告。

## #332 d1

[精确 v1 §§3.1–3.2、4.2/Table 1](https://arxiv.org/html/2504.12216v1#S3.SS2)。mask SFT 与强化更新各有角色；扩散整序列不能按 causal chain 精确相乘。用从原提示采集的回答，再对提示加概率随机 mask、一次前向估各位置 log-prob，乘积是 mean-field 近似，不能把 token 独立或 KL 的精确性写成 GRPO 同义。扰动带来同迹多视角，论文在 LLaDA-8B-Instruct 上分别比较无 SFT、SFT、diffu-GRPO 及组合；四任务、三预设长度、不同有效 token，非相等解掩步/语料/训练预算，不能推广所有生成机制。[Ch33](../../../../../books/part-04-training-system/33-grpo.md)已有样本概率、更新对象和 rollout 对齐，是否需要把**被遮罩条件下的替代 log-prob**明确接到多步扩散路径需独立比差，先不写。

## #364 Trajectory Following

[精确 v1 §3.2、§4.3/Table 1 & Fig.4](https://arxiv.org/html/2504.12299v1#S4.SS3)。IDM 在当前观察和所选未来参考目标的约束下执行，偏离后未来条件可能相对当前位置太远，环境又出现随机变化；应分“预测看似像参考”与是否完成追踪。作者在游戏回放做 general、specific、微调设置，ConvNeXt 在受测 general encoder/head 配置的轨迹度量领先；AUC 不直接认证每条轨迹成功，单例路径仍脱离。参考轨迹来自已知目标而非控制器新采真实观测，算入观察、编码、重选未来点与吸收失败代价；不把游戏帧一致转成实机、任意世界模型预测或控制许可。Ch26 已分目标、观察与控制，有限反侧仅报告。
