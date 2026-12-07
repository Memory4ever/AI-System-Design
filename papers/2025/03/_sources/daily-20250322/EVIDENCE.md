# 2025-03-22 Daily：首批作者证据

准入与证据范围见 [独立回执](INDEPENDENT.md)，公开日仍为 2025-03-21 arXiv 官榜。作者未复现；唯一 Books 写入是独立 POST 已通过的 VidKV 单段。

## AGPO（6，标准）

- 原件 [v1 §3.1–3.2](https://arxiv.org/html/2503.15952v1#S3)：式 (6) 的 guard 是组平均 reward 等于上／下端，不是显式检测 `std=0`；在论文二元设定分别覆盖全对／全错并广播 `+1`／`−1`，其余仍除以组标准差，任意非二元常值未闭合。它新增绝对方向，不制造相对排序；旧目标的 KL 项独立。式 (7) 只用平均正确性判断全对并把长度奖置零；式 (8) 的错答分支（含全错组）也直接给零，不进入长度归一；混合组仅对正确子集取长度最大最小值，只有一条正确或正确答案等长时无分母保护。原件 unfinished，不依赖新版补齐。
- [§4.1–4.3 / Fig. 1–2 / Table 1](https://arxiv.org/html/2503.15952v1#S4)：Qwen2.5-Math-7B、MATH train/MATH500 pass@1、veRL mini batch 32、5 candidate rollouts。Fig. 1–2 仅比较 GRPO/m1 的策略损失与测试曲线，Fig. 2 各自最佳点 76.2/78.2，不与表数值作跨协议相减。Table 1 独立比较 GRPO/完整 AGPO：77.2/77.2、平均 640/463 tokens，Level 4 76.4/72.4。没有同表 GRPO/m1/m1+m2 三臂或多 seed、总训练 token、部署延迟对照；缩短输出不等量省平台成本。
- [TRAIN-GRPO / Ch33](../../../../../books/part-04-training-system/33-grpo.md#L1479)已区分 zero-advantage 过滤补采、采样人口和截断塑形。v1 额外的组级符号是与过滤不同的候选接口，但规则未闭、效果未充分隔离，**仅报告**；不引入通用借用分数或训练配方。

## Small-LLM RL（6，标准）

- [v1 §2.2 / §3.1–3.5](https://arxiv.org/html/2503.16219v1#S2.SS2)与[附录 B.1/E](https://arxiv.org/html/2503.16219v1#A2.SS1)：用已蒸馏 DeepSeek-R1-Distill-Qwen-1.5B，不是从随机初始化直接 RL；4×A40 48GB、约 24h、每题 6 采样。零样本 pass@1 以问题为分母，最终答案要能按 boxed 格式提取。正确和格式用规则判，第三组的余弦奖励依正确性及回答长度调整，不能把格式使用当正确性修复。
- [§3.5.1–3.5.3 / Fig. 2–5](https://arxiv.org/html/2503.16219v1#S3.SS5)：实验 1 使用 18,615 个样本和 4096 上限，约一 epoch 需 1,500 全局步、资源只支撑 500；50–100 步 AMC23 63%→70%，200 步后跌至低于 60%，长度和语言漂移。实验 2 使用 7,000（3k+3k+1k easier）、上限 3584，正确/格式两奖不变；早期 AMC23 到 80%，150–200 步后退。实验 3 同数据和上限，换余弦正确奖励且增英文 prompt；早期 AMC23 至 72.5%，作者报告长度更稳，但分数低于实验 2 峰值且仍混语。§3.5.4 Table 1 外部模型行来源混杂，Table 2 金额按租价估算；未得同生成预算、同选点、多 seed 或全成本对照。
- [TRAIN-GRPO / Ch33](../../../../../books/part-04-training-system/33-grpo.md#L1515)已要求把采样人口、任务难度、生成截断和全成本分别验；这里的窄实例只表明当前小模型固定设置下，多更新不保证保持早期分数。比较数据难度或余弦奖励本身仍缺单变量控制，**仅报告**。

## VidKV（7，深入）

- [v1 §4.1–4.3](https://arxiv.org/html/2503.16257v1#S4)和[附录 A/Algorithms 1–3](https://arxiv.org/html/2503.16257v1#S1a)：K 通过各通道跨 token 的极差做异常通道筛选，把其保留为 2-bit，普通通道做 1-bit；相关形态先做 FFT，分开实/虚部、还原时逆变换（不是给 V 使用同一套 FFT）。V 基础是 ternary `−1/0/+1`，显著 token 由视觉与输入文本注意力筛选、可给 2-bit；20% 保护的实验名义 V1.66 对未保护 V1.58。附录 A 区分 prefill 的压缩与 decode 合并新高精度残余，每步消费前还原 K；有量化/恢复伪代码，但不等真实融合 kernel 验证。§5.1 使用 group 32 / 残余长度 128，LLaVA-OV-7B 最多 32 帧（8×4090），Qwen2.5-VL-7B 最多 16 帧（8×A6000），不混合两模型算速度。
- [Table 1](https://arxiv.org/html/2503.16257v1#S3.T1)的 LLaVA-OV-7B、group-32 模拟：两行均固定 K-C 与 K1.5/V1.58，仅从 V-T 到 V-C，MovieChat 47.08→13.76。这与 [Table 3](https://arxiv.org/html/2503.16257v1#S5.T3) 的 2-bit K-C，两模型 VATEX CIDEr 随 V-T→V-C 上升（26.27→27.57、41.98→43.15）并存；两表都不推出单轴通用最优，也不能跨任务当作只改位宽的严格因果对照。表 3 第一模型 2-bit C/C 的 METEOR 19.79 仍低于 FP16 的 19.85；K1.5（FFT）/V1.58 相比 FP16 的 CIDEr 分别 27.42→20.09、41.87→29.76，V1.66 仅追回至 23.06、31.72。
- [§5.3–5.4 / Fig. 5 / Tables 4–5](https://arxiv.org/html/2503.16257v1#S5.SS3)：有等保护比例的随机 token 对照和开关 FFT 对照，只支持测试内局部取舍；LLaVA-OV-7B 的 1-bit 两侧配置仍可见如 MovieChat、TempCompass 退步，不能从尚有作答推无损。附录 B 另有阈值系数局部调参，附录 C 的跨帧规律是观察，不作普适外推。不拿 `1.58≈log2(3)` 的符号信息量当存储格式；FFT 实/虚、I/O 与临时张量、ternary packing、scale/zero、选择索引/掩码和残余都可能入账。v1 §§5/A 没给足这些物理布局与请求峰值、吞吐/SLO 的实测，亦未核代码或测性能。
- [Ch19](../../../../../books/part-02-model/19-kv-cache.md#一个容量小例子)给 KV 写读和容量的模型语义；[INFER-KV-CACHE / Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#inner-dimension-grouping-把量化误差与物理读取布局绑在一起)是物理分组及字节/内核约束的唯一 owner。由独立 PRE 指定反侧后，只实写「视频也须一起选 V 的轴和位宽」，只改一段。[独立实际 POST](INDEPENDENT.md#vidkv-实际-books-写后复核)已通过，[交接](BOOKS_HANDOFF.md#实际写后交接)保留两肩和双 hash，写权释放；不采 1.x-bit 标称性能或长视频通用最优。

## KunlunBaize 重要修订

- 榜位 Replacement #736。逐段比较 [v2 §3.2–3.3](https://arxiv.org/html/2503.04784v2#S3.SS2) 与 [v3 §3.2–3.3](https://arxiv.org/html/2503.04784v3#S3.SS2) 的正文与公式可见差仅为 DeepSeek 引用编号变化；已有 multiscale conv / MTPIM 不是 v3 新机制。两版目录保相同方法与四张评测/消融表；v3 首页移除 v2 的 multimodal benchmark Fig. 2。
- 对比 [v2 §5.4–5.5 Tables 1–4](https://arxiv.org/html/2503.04784v2#S5.SS4) 与 [v3 §5.4–5.5 Tables 1–4](https://arxiv.org/html/2503.04784v3#S5.SS4)：v3 重做了多列基线，Table 2 替换部分模型，Table 1 KunlunBaize 的 MMLU-Pro 88.0→63.6、SimpleQA 87.3→20.3、LongBench v2 90.7→51.3；Table 3 并非新表，KunlunBaize 的 128k 行值 0.957→0.948，且 v3 新说基线主要来自引文。Table 4 同为消融，不是 v3 新补实验，完整配置的 MMLU-Pro 印值 87.89→63.6。v3 仍有正文 HumanEval-Mul 63.7 与 Table 1 `91.7` 的内在不一致；按表分别原样记录，不选一个充当正确的可复现数值。版本整体更换结果时缺少可将降幅单独归因 checkpoint、题目或推理参数的配对记录，不作模型真实降级/回归断言。
- Books 比差已独立确认：[INFER-SPECULATIVE-DECODING / Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md#L935)已区分 MTP 训练目标和推理接纳/运行设计；本次修订不新增 MTP 机制与等负载加速证据。仅报告重要证据改写与原件内部冲突，不引用新榜为通用模型或系统结论，不改 Books。

## 作者正式续批 A

准入复用 [独立补充](INDEPENDENT.md#03-22-第二至第四批准入补充)。以下只交本批两项的正文证据与 Books 比差，未复现、不改共享章。

### OThink-MR1（6，标准）

[v1 §3、式 (1)–(5)](https://arxiv.org/html/2503.16081v1#S3)区分格式/正确性奖励与参考 KL。式 (3) 按步数从 `βmid` 到 `βmin` 再到 `βmax`，不是观测驱动；式 (4) 印成先对 ratio 和 clip 取 min、再乘 advantage，且负号与正文“maximize”的约定不闭合，不能照抄或推断实现相同。[§4.1](https://arxiv.org/html/2503.16081v1#S4.SS1)的 Fig. 4 调格式奖、Fig. 6 在 GeoQA 分别用 0–0.05 的固定 KL；不是同一消融。§4 数据分别为 GeoQA 8k/753 与 CLEVR 37k/SuperCLEVR；[Table 1](https://arxiv.org/html/2503.16081v1#S4.T1)固定 KL→动态 64.50→76.50%（VC）、30.24→34.35%（GR），SFT 为 68.50/32.49%。[§4.2/Fig. 7](https://arxiv.org/html/2503.16081v1#S4.SS2)相对**未后训练**的两个迁移方向作者报 +58.82% 与 +3.09%（相对数）；没有跨任务固定 KL 对照把差额归给 schedule，也没有据 v1 确证等 rollout token/重复预算。训练日程本身不等额外自适应控制器，仍付参考前向、rollout、调参和分任务回归。`TRAIN-GRPO` [Ch33](../../../../../books/part-04-training-system/33-grpo.md#L157)已区分局部 clipping 与参考锚点；v1 只支持特定 2B 双任务的局部对照，配方不闭，**仅报告**。

### DLCoT（7，深入）

[v1 §3.1–3.2](https://arxiv.org/html/2503.16385v1#S3)的 segmentation/聚类只给过程候选，删同簇冗余仍保至少一路，改写是重新衔接删节后的文本，不证明修对每个中间步骤；错步实验是进一步删除被判错误的路径。 [§4.1、Table 1](https://arxiv.org/html/2503.16385v1#S4.T1)的 6k 分层样本来自 NuminaMath；另有 Bespoke-Stratos 数据，来源见 [Appendix Table 5](https://arxiv.org/html/2503.16385v1#A4.T5)。答案先用规则验，不能代过程真实性；训练标三次、batch 96、6 epochs，不等匹配训练 token 或数据构建费用。QwQ 的 Qwen/非 Qwen 差异同时涉及底座与容量；对 Llama-8B 换 R1 的 AIME/MATH 改善，但 OmniMath 23.3→13.5。

[Tables 2–3/Fig. 5](https://arxiv.org/html/2503.16385v1#S4.T2)：QwQ→Qwen14B 删完冗余，AIME 33.3→40，输出均长 15095.2→14699.1；只删一条时同分而长度升至 18833.3。R1→Qwen14B 在全部删冗余后 MATH500 91.7→91.4、GSM8K 97.6→96.8，并非全增。再删判错路径使 QwQ→Qwen14B AIME 40→33.3、MATH500 87.7→84.5；R1→Llama8B 则 AIME 8.3→6.7、MATH500 62.8→65.5。平均输出长度只属推理读数；教师生成、分段、聚类/评审、改写、训练总 token 不能从同 epoch 或输出代价推出。所核文本未建立测试题与训练来源的零重叠，不由诸数学集推出训练收益到 RL 或更广任务。

`TRAIN-SFT` [Ch29](../../../../../books/part-04-training-system/29-sft.md#L181)已直接处理教师—学生配对、重复试探与必要探索、独立 held-out 评价；本稿反例把这个取舍量化而未改变设计义务，**已有覆盖**，不改书。

## 作者正式续批 B

### SpeCache（8，深入）

[v1 §§3.1–3.4／Fig. 3](https://arxiv.org/html/2503.16163v1#S3)的 prefill 逐层保留 CPU 16-bit 完整副本，在 GPU 保低位副本并用一次 pre-decode 建立预测。正式 token 与猜测 token 共做一步前向；猜测路径提前触发下一步 top-k 取回，正式路径把选中项换为高精度，其余仍消费量化值。猜错或时序不合不能宣称原 full-KV 输出；未见像 speculative decoding 的 target token 接纳/回滚校验，也未建立网络延误的完整生产 fallback。§4.1 与 KIVI 的预算是 128 条高精残余对 64 条残余加 64 条临时高精载荷，不是全请求显存等量；加上 CPU 副本、选择/索引、传输同步、低位反量化和额外 lane。重新反应式选择或 FullKV 是对照/可选回退，不说原型实现了完整回退。

[Table 1](https://arxiv.org/html/2503.16163v1#S3.T1) Mistral-7B 的 1-bit g64 LongBench 28.9→40.4，FP16 为 42.3，PRe 76.8 仍低于 87.0；不能从接近的整体分数签无损。[Table 4](https://arxiv.org/html/2503.16163v1#S4.T4) 2-bit 的非推测→推测为 877→643 ms/step，均分 42.6→42.5；1-bit 为 1144→775、42.4→41.9；前者是改用上一输出查询后再计算的串行取回对照，不是 FP16。Table 5 原始 1-bit KIVI 即使加取回，Qasper 3.7→4.1；连同改 scale/zero point 才到 43.2，不能只归预取。Table 3 的 32k 10.3→47.3 tokens/s 是单 A6000、FP16 max batch 3 对 1-bit max batch 36 的解码吞吐，不是固定 batch、TTFT 或生产 SLO。

`INFER-KV-CACHE` [Ch45 的 Offload/Context Residency](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从主动-offload-到按需分页的-context-residency)已在同一段落链拆开 GPU 代理、host 真值、选中集、重叠及实际到账，并举跨层预取漏选和竞用；本稿用同层猜测 token 替代跨层预测头，不改变上述约束，其实现和数字保留报告，**已有覆盖**，不重开已释放章位。

### V-Droid（7，深入）

[v1 §§3–4／Fig. 4、6](https://arxiv.org/html/2503.15937v1#S3)：UI 结构枚举加默认类型，Llama 8B 在共享前缀下批量做首 token Yes/No 排序。枚举不是合法性或完整召回证明；被选的启动 app、文本和回答约 12.4% 仍要生成补全。训练用正负进展对，不是执行授权。恢复标签由预设反向映射构造，负状态采样约占训练集 2.5%；过量导致反复返回，不能从真实执行个案推出通用可逆。§5.2/Fig. 11：人工起步 9k 对到人机联合 110k 对，AndroidWorld 15.0%→59.5%，数据数量、来源与 app 多样性一起变化，不是单一规模因果。

[§§6.1–6.5／Fig. 8–9](https://arxiv.org/html/2503.15937v1#S6)：AndroidWorld、AndroidLab、MobileAgentBench 是各自任务成功率，不是候选召回；0.7 s 是平均决定，3.8 s 是完整一步，工作记忆均约 3.03 s。Table 2 同为 Llama 3.1 8B 的 P3 verifier、selector SFT、generator SFT 为 47.4/35.8/27.4%，配对训练标签/训练策略与执行形式同时变化。Table 3 换规则记忆 3.03 s→约 1e-5 s 的只是记忆更新，SR 59.5→46.1%；只留历史为 40.0%。前缀 warmup、候选批、补参、观察/记忆及真实执行全要付费，手机 NPU 时间为估算，不是本地端到端实测。

`AGENT-PLANNING` [Ch79 的枚举／schema](../../../../../books/part-07-agent/79-planning.md#L94)已要求评估动作支持、参数实例化和执行验证；Ch81 不由评分授执行权。首 token scorer 是本有限候选和标注配置的工程实例，对照不隔离 P3 或 scoring 架构，也不证明行动权限，**仅报告**，不新增 owner 或章段。

## 作者正式续批 C

### Video-VoT-R1（6，标准）

[v1 §§3.1.2、3.1.4–5](https://arxiv.org/html/2503.15807v1#S3.SS1.SSS4)：greedy 把多图 patch 拼入同序列，分块 mask 隔离不同图，调整位置编码并带 `(w,h)` SizeEmbedding；不是删 token，也不表示独立图互相 attend。AoE 先为全体专家算低秩 down-projection，再按范数取 top-k 延续，仍有全专家前段、选路与存储成本。§4.2–4.3 的 OpenCLIP 教师、视频帧缩放、LoRA 与 RL 属联合系统。[§4.7/Table 7](https://arxiv.org/html/2503.15807v1#S4.T7) NExT-QA Acc@All：完整 73.80，去 AoE 66.73，去 RL 69.80；比较给出各自有另一项时的表现，缺双关 factorial 和 packing 单独对照。Table 6 的 24 帧质量不是吞吐或峰值；没有匹配形状/实效 token 的后端对照。

[§4.7/Tables 7–8](https://arxiv.org/html/2503.15807v1#S4.SS7)正文称拆四个开关，实表只列 AoE/RL，未见 packing 或 VoT 独立开关，不能拿文字声明补作析因。`MULTIMODAL-REPRESENTATION` [Ch23 的可变长度 packing](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4705)已要求 mask 隔离、尺寸/位置映射及实计执行成本。仅把本稿 SizeEmbedding/AoE 组合及两开关局部对照留在报告，不把 #736 的版本数据混入，不改书。

### MiLA（6，标准）

[v1 §§3.2–3.4/Fig. 3](https://arxiv.org/html/2503.15875v1#S3.SS2)先生成低 FPS 锚，细化每段时共同消费前段较高 FPS 生成帧及粗阶段锚，JDC 将不可靠预测锚重新加噪并和密集帧联合校正，不只插值或完整递归全历史。附录 B 的模型输入为 16/32/48 帧片，1 或 4 条开头条件帧（有些另带尾帧）；这是单段输入，不等整段历史恒定或精确可访问。 [Tables 3–4](https://arxiv.org/html/2503.15875v1#S4.T4)同 TPD 的无锚／GT锚／伪锚／伪锚+JDC，正视角 FVD 63.6/38.1/85.7/60.4，多视角 23.8/11.8/28.5/18.8；生成锚本身反可有害，校正后也未追平 GT。另 [Table 6](https://arxiv.org/html/2503.15875v1#S2.T6) 主体一致性 90.02→89.93%，不是全指标提高。nuScenes 视频 FID/FVD 不验真实转移；附录 B 64 A100 三阶段、生成 50 步的设置不提供匹配端到端速度，粗生成、密化、重加噪、多视图与解码皆付费。

`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的长视频段交接](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L174)已有相邻 latent 条件与噪声身份/连续性、实际交付费用；此处保“双时间密度+可修伪锚”的有限驾驶数据配方作**仅报告**，无可采用的通用校正规律或闭环控制证据，不把 Ch25 改成生成质量指标。

### JARVIS-VLA（7，深入）

[v1 §§2.1–2.3/Fig. 2](https://arxiv.org/html/2503.16365v1#S2.SS2)先做知识问答（约 277k）、再解冻 VLM 做视觉语言监督（35k keyframes）和空间定位（>404k data points），动作阶段冻结视觉侧、扩 Minecraft 专用 51-action-token 词表、用轨迹做 IL。数字是不同数据单位；后段仍消费人类轨迹、3M rollout frames 和约 6.4M GUI 合成 entries 所构成的动作池，不从作者的 21% 轨迹比例推总费用或免轨迹。§3.1 评测为 Minecraft 1.16.5，每类至少 5 个任务、每个至少 30 次；VLM 辅助评测另有人工参考与 LLM judge，不是同一成功率。 [§§3.2–3.4/Table 1/Figs. 4–6](https://arxiv.org/html/2503.16365v1#S3.SS2)同 Qwen2-VL 7B 的 raw、跨任务 IL、VLP 经后段任务轨迹适配；Smelt 均分 .07/.29/.70，仍未全成功。Fig. 4 的三种前段监督以同后段 gameplay 量/IL 检验，空间监督在三个受测任务整体最有用，不是任意知识/grounding 的通则。更大 IL 及前段 checkpoint/loss 关系不等因果通用 scaling law。附录 B 同总 batch 256 但序列上限 3584/512；作者报视觉语言/动作阶段 128/512 GPU-hours（32 A800），不同配方的总数据与总算力非匹配，固定记录一个 seed，未实证 40 Hz 或实体迁移。

`MULTIMODAL-EMBODIED-VLA` [Ch26 两种监督的消费](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L408)已要求把没有成规模动作示范的感知/空间监督与最终本体动作学习分开、分别验收，非轨迹/VLA 的游戏前阶段是一个实验实例，**已有覆盖**；不把像素/按键任务拿去兜实体动力学和安全。

## 作者正式续批 D

### ATTENTION2D（8，深入）

[v1 §§3.1–3.3／Alg. 1–3](https://arxiv.org/html/2503.15758v1#S3)：同一个 attention head 的 Q 与 KV 都按 token 切，令设备按二维交点计算不同 `(Q片, KV片)`，并非把环并行和 head parallel 绑在一起。块的逐 query 最大值、归一化分母和加权值分子在共同 max 下重标后合并，不平均局部 softmax；真实实现用 LSE。NO 的 1D cyclic 输入先重布置 KV，行 gather Q、列 gather KV，行用 AttnFix reduce-scatter 回原 1D query owner。反向重 gather Q/O/dO 与 KV，对应原全局归一统计重算；`dQ` 行内求和归约，`dK/dV` 列内求和归约并转回原布局。完全覆盖、因果 mask/位置与空块处理仍须验证，不说数值逐位等且 v1 伪码省略实际 mask。对 `P` 台均分、方形网格、等宽 Q/KV 定义的 per-rank、每样本/层/head，交换主项 `O(NH/√P)`，不等总网络字节或整步缩放；KV 转置量另为 `O(NH/P)`，线性层 ZeRO、重算、workspace/缓冲及拓扑竞用另算。[§3.4、附录 B](https://arxiv.org/html/2503.15758v1#A2)把行列通信流水化，不能用前向重叠自然推出反向无同步。

[§§4.1–4.3／Figs. 4–6](https://arxiv.org/html/2503.15758v1#S4)：A100 为每节点 4 GPU、节点内 PCIe／节点间 Ethernet，TP/PP/DP degree=1，余设备 CP，其他层启 ZeRO；13B 的 64k/128k 有 activation checkpointing。固定 2.7B/131072 tokens 从 16→64 GPU 的 2D-NO 实际训练步约 1.4×，不是按方网格理想得 2×。O 不是总胜 NO：原 kernel 因阶梯 mask 需把一块 FlashAttn 拆迭代，ring collectives 也不等拓扑感知 NCCL。H100 的 9.4× 是 64 个单卡 Ethernet 节点上的 175B 配置**一个流水级**，不能与 A100 GPT-like 的倍率合并或称端到端千卡训练/推理提速。

- 具体反侧：[Alg. 3 第 5/6 行](https://arxiv.org/html/2503.15758v1#alg3)把梯度 reduce-scatter 的输入印成 `Q_g` / `{K_g, V_g}`，而非 `dQ_g` / `{dK_g, dV_g}`；只用 [§3.2 正文](https://arxiv.org/html/2503.15758v1#S3.SS2)与[附录 B](https://arxiv.org/html/2503.15758v1#A2)支持 `dQ` 行归约、`dK/dV` 列归约，不从印刷伪码推断原实现、mask 或梯度已复现。

唯一 owner `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束)：既有分支是保局部 Q、分 KV 多环，Ch37 仅边界，Ch43 的两种推理路径择一侧移动；同一头同时切两轴及行/列归约职责是净新增。独立 PRE 与窄位授权通过后仅写一段，[独立实际 POST](INDEPENDENT.md#attention2d-实际-books-写后复核)已核新增段和两肩、通过并释放窄位；原型性能未写入章段。

### SPIN（8，深入）

[v1 §§IV–V](https://arxiv.org/html/2503.15921v1#S4)：chunk 内留同一 drafter 做探索，再用估计 accepted tokens/s 对请求和有容量上限的 draft slots 作匹配；预先重算预计目标 drafter 上已有前缀 KV，猜错和预计算仍付费，匹配不证明真实最优。没有复核正文所引用技术报告的 regret 证明，不采用该界。§V-A 把同一请求的过长 KV 拆行，减少 padding 但复制对应 Q；按原请求身份归并同一分母。式 (13) 示意归一支持，实际还必须明确分子有效域、跨请求隔离、原位置/因果屏蔽和接受后提交，印式只在分母列了身份指示，不用它宣称已验证可执行的全域 mask。§V-B 用不同请求的微批重叠 draft 与 target，不能越过同一请求的验收与缓存提交。§II-A 按与 target 输出是否一致说明验收，未建立对随机 sampling 的 proposal/residual 实现与等分布验证。

[§§VI-A–B／Figs. 10–13](https://arxiv.org/html/2503.15921v1#S6)：五种小模型分别用 V100，target 7/13/30B 用 1/2/4 V100；主对照 batch 8 的指标是 accepted tokens/s，Vanilla 为同构 drafter，不自动配平整个机器资源或真实到达。7B/CP 仅异构 1.45×、加拆批 1.81×、再流水 1.99×，属作者同组逐层结果而非通用倍率。Alpaca batch16 的验证阶段 529.21→335.46 ms，按两数独立复算约 36.61%，与 v1 的 33.61% 冲突；日报只保原时长。这是 stage latency，不能代整轮/TTFT。Alpaca 微批 4 有局部改善，9 可退；CP 最优工作点不同。全部 draft 计算、探索/KV prefill、Q复制、mask和布局、队列/互连与流水空泡须付费，未据 v1 证实并发 SLO 或随机输出语义。

`INFER-SPECULATIVE-DECODING` [Ch48 的多 drafter](../../../../../books/part-05-inference-system/48-speculative-decoding.md#多个-drafter-可以非破坏地嫁接到共享-speculation-tree)已经区分估计反馈、prefix 补齐与 target 提交；同章 [验证 packing](../../../../../books/part-05-inference-system/48-speculative-decoding.md#L841)也要求把 token、位置、KV 与原请求边界匹配。SPIN 的具体 KV 拆行/复制 Q 仍是已知 target 不变量下的原型选择，v1 未闭 mask 实现，联合数字只留报告，**仅报告**，不新开章位。

## 作者正式续批 E

六篇新发的日期取 03-21 官榜精确 v1，两个修订只判当天 Replacement。原件静态审阅，未运行代码或复现实验；下列八项由作者完成，独立准入和正式复核请主协调核签。[原榜、跨源和排除](DISCOVERY.md#十条具名线索的作者处置)另列。

### #206 Typed-RAG（6，标准）

[v1 §3、§4.1–4.2、Table 1、§5 及 Limitations](https://arxiv.org/html/2503.15879v1#S3)。按开放问答意图选检索路径：单方面证据题直接 RAG；比较题按目标检索后合并；原因/指令题按方面拆再汇总。Wiki-NFQA 以固定 scorer 对参考列表作 LINKAGE 排序，并非事实正确率。Llama-3.2-3B 作生成器、GPT-4o mini 作 scorer 的 NQ-NF，MRR 从直答 0.4934、直接 RAG 0.4187 到 Typed-RAG 0.8366；反侧同表 Mistral-7B 作生成与评分的 2WMH-NF，Typed 0.4747 低于直答 0.4821 和 RAG 0.4789，不能沿 §5 写成所有配置均胜。增加分类、多路检索/生成和汇总，未与通用拆问或改写作等预算对照，也未隔离 scorer 偏差。`AGENT-RAG` [Ch76](../../../../../books/part-07-agent/76-rag.md#先确定检索域与信息需求再改变查询表达)已有按信息需求改写、直接检索基线及预算核，具体问型路由仅报告。

### #310 RAG-Tuned-LLM（7，深入）

[v1 §2.3/Table 2、§3.1–3.4、§4.1–4.4/Tables 4–5](https://arxiv.org/html/2503.16071v1#S3)。用 GraphRAG 产实体/关系的全局问答和文本片段的局部问答，再以 rank-64 LoRA 内化进 7B；实验中普通 SFT 与本法共享底座和 LoRA 设置，VanillaRAG、GraphRAG 用 GPT-4o-mini，长上下文用 Gemini-1.5-pro-001，不能把全部差额归于表示选择。Table 2 新闻上长上下文对 VanillaRAG 的均胜率 local 47.80%、global 57.55%，Podcast 不反转；Table 4 本法对平均 GraphRAG 的 Journaling local/global 为 51.67%/59.31%，是四项 LLM-judge 指标的胜率，不是事实召回率。§4.3 只在 Podcast 见局部/全局相克与合训改善，未证等合成 token；News 适配后 MMLU 80.80→73.50（Table 5），不能假定原能力无损。需另计图、合成、LoRA、更新与原文回查成本，未证 TCO。`AGENT-MEMORY` [Ch77](../../../../../books/part-07-agent/77-memory.md#评估-memory)已有参数写入对检索、无关行为和重放更新的验收，Ch27 参数/索引分配仅作相邻边界；已有覆盖，不写特定数据合成配方。

### #44 SymLLM（6，标准）

[v1 §§3、4.4、5.1–5.2/图 5、5.4/图 6](https://arxiv.org/html/2503.15540v1#S3)。PBE 不只重写整段失败程序，而把仍有用的候选全部、前缀或后缀转为新 I/O 子问题；仅当子程序可运行、接口有效时适用，§4.4 没有学习或验证通用触发顺序。GPT-4o 在 Python 的 665 个难例（先排除单次或最多四次追加 self-reflection 可解者）中，单轮各策略联合救回 210/665，Excel 公式另一过滤集 223/1134；不能跨过滤集归因语言，也不能当同调用预算全体胜率。首个错程序和子调用、解析与执行都付费，Python 三种单路各含初次合成约 2、2、3–4 次模型调用；样例外正确性不保证。`AGENT-PLANNING` [Ch79](../../../../../books/part-07-agent/79-planning.md#抽象粒度过程先验与约束分解)已要求子目标守约束及原任务终验；PBE 的实际子问题构造仅报告。

### #70 Code Data Profiling（6，标准）

[v1 §4.3/图 4、§6.1–6.3](https://arxiv.org/html/2503.15571v1#S4.SS3)。离线制备特定语言的 AST→公共 UBSR 规则及包语义规则，线上用版本化规则确定性分析，不为每样本调用模型。§6.1 Table 3 的三门语言、选定概念是对人工 AST 基准的**计数一致**，不能当逐样本语义正确；同语法范式提示生成规则的平均准确 90.33%，跨范式部分类型明显退化。§6.2 包分类对 libraries.io，语义类别可混淆；§6.3 只给合成语料 profiling 输出，没有冻结数据配比/模型的下游训练对照或端到端开销。离线制备、复核和新语言维护不能省略。`TRAIN-DATA` [Ch27](../../../../../books/part-04-training-system/27-data.md#代码可运行不等于它适合训练代码模型)已区分检查指标与训练效用；可复查的抽取分工仅报告，不晋升为筛选权重。

### #430 CaKE（6，标准）

[v1 §3.2、§4/Table 3–5、§5.1 与 Limitations](https://arxiv.org/html/2503.16356v1#S3.SS2)。知识更新不只记单跳新事实；用释义和要求在后续推理消费该事实的合成任务做 LoRA。MQuAKE-CF 的 Llama3-8B 多跳准确率 57.3（普通 LoRA 27.6），但 MQuAKE-T 的逐跳 91.5 低于 LoRA 92.3，Llama3-8B 的独立 MMLU 63.83→62.98；70B 只跑 LoRA/MeLLo 对照，部分 IFMET 为作者复现，训练数据与预算不等同，不能把差额唯一归到诊断的 circuit，也不复述摘要跨设置均值。计合成、适配和独立旧能力回归，不泛化到未测长 CoT、多次更正。`AGENT-MEMORY` [Ch77](../../../../../books/part-07-agent/77-memory.md#评估-memory)已有参数写入须分测读出、冲突与 locality；具体更新局部有效性仅报告，不把权重编辑当持久状态系统。

### #50 Prompt Flow Integrity（8，深入，仅防御）

[v1 §§3.1、4.1–4.3、5.1–5.2/图 11、§6](https://arxiv.org/html/2503.15547v1#S4)。防御面把工具返回按来源信任分类，不可信内容交受限代理，派生结果保持来源约束，在有权限的副作用执行前核数据流；仅能在来源分类、隔离和人工权限策略实际成立时评估。作者改造的 AgentDojo/AgentBench OS 上，图 11(a) GPT-4o 的同时成功且满足安全判据的任务比率为 61.86%/68.42%，无防护基线为 12.37%/0%；与基线的普通任务成功率 81.44%/89.47% 不是同指标。§5.2/§6 明示部分普通任务退化、额外代理/校验和手配策略代价；有限任务与运行前提不提供生产安全证明。`AGENT-TOOL-CALLING` [Ch78](../../../../../books/part-07-agent/78-tool-calling.md#observation-也不可信)已有外部观察来源、typed admission 与执行前权限的边界；本道受限代理与校验实现仅报告，不转抄实验流程、样例或复现细节。

### #643 OpenCoder（v2→v3，重要纠错）

原榜 #643 链到 v3。实比 [v2](https://arxiv.org/html/2411.04905v2#S2.SS1.SSS1.Px5) 与 [v3 §2.1.1 Data Sampling](https://arxiv.org/html/2411.04905v3#S2.SS1.SSS1.Px5)：采样**前** Java 409→449 GB、HTML 213→474 GB，采样**后**仍为 Java 200 GB/HTML 64 GB，原始比例因而不能继续按 v2 复算。[v3 §6.1/Table 9](https://arxiv.org/html/2411.04905v3#S6.T9)为原 32.74B/99.47B 保留 token 加 2.4%/7.5% 标注，原行数、原 Fig. 8 对照解释和最终采样体积未改；不替表中百分比猜分母，也不作新训练增益。`TRAIN-DATA` Ch27 的[版本化配比](../../../../../books/part-04-training-system/27-data.md#静态-mixture-到版本化-data-control-plane)已要求绑定输入人口，具体数据纠错仅报告；不重复评分。

### #754 Search-R1（v1→v2，重要纠错）

只核 [03-14 的 v1 记录](../../14/README.md#search-r1)与原榜 #754 所指 [v2 §3.1](https://arxiv.org/html/2503.09516v2#S3.SS1)：Eq. (1) PPO、Eq. (2) GRPO 的 clipped surrogate 分母从 `pi_ref` 改为实际生成 rollout 的 `pi_old`，GRPO 的 KL 基准仍是 `pi_ref`；PPO 随式说明仍定义了未作 ratio 分母的 `pi_ref`。§4.2 明确 R1 baseline 是用其数据重训且不能调用搜索，并非另加实验组；Tables 2、4 的值未改（Llama3.2-3B-base 掩码消融 0.305 对 0.147）。因此修正的是可复用公式口径，不证明历史运行真的切换分母、原分数因修订提升或结果无检索成本。`TRAIN-GRPO` [Ch33](../../../../../books/part-04-training-system/33-grpo.md#L157)已有 current/old 的行为比率及对外部观察的独立掩码，已有覆盖，不重复评分、不回改 03-14。

## 历史定点预读

以下是此前预读原记录，当前正式证据以续批 A、B 为准，不作为剩余待办。

- **SpeCache**：[v1 §3.2–3.4/Fig. 4](https://arxiv.org/html/2503.16163v1#S3.SS2)在 prefill 逐层把完整 16-bit KV 送 CPU、GPU 留量化副本；pre-decode 后每步并行消费正式 token 和猜测 token，并用猜测路径的分数发下一轮 top-k 的 16-bit 取回。实际消费只把被选位置替成高精，其余仍是近似；这不是 speculative decoding 的拒收验收。§4.1 对照 KIVI 残余 128，SpeCache 用残余 64 和取回 64；[§4.4/Table 3](https://arxiv.org/html/2503.16163v1#S4.T3)单张 A6000、同 Mistral 7B、32k，FP16 batch 3 / 10.3 tokens/s 对 1-bit batch 36 / 47.3 tokens/s；按各自能容纳的最高 batch 测解码总吞吐，不是同 batch 短请求。Table 5 的原 1-bit KIVI 加 SpeCache 仍退化，修改 scale/zero point 后才明显恢复；§4.5 的真实下一步查询取回更准、串行更慢。下一步核 §4/A 的各模型质量反侧、同步和计时控制；实际 [Ch45 已承载跨层预测](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L1676)，本项若有差别限不用另训的同层下一步双 token proxy，不与 VidKV 共用本段。
- **V-Droid**：[v1 §3.1–3.4/Fig. 4](https://arxiv.org/html/2503.15937v1#S3)枚举 UI 条目和默认动作后逐候选单 token 打分，使用 vLLM APC 复用提示前缀；选中的动作仍可能调用生成模型补 app、文本或答复，原测试约 12.4%，不能写全步无需 decode。§4 的 P3 是进展正负对，恢复对过量会导致重复撤销等退步（实用方案约 2.5%），不保证每一步合法。`v1` 的 [§6.2/Fig. 9](https://arxiv.org/html/2503.15937v1#S6.SS2)实为平均 0.7 s decision 对 3.8 s whole step，约 3.03 s 花在工作记忆；[§6.4/Table 2](https://arxiv.org/html/2503.15937v1#S6.T2)同 Llama-3.1-8B 的 P3 verifier/selector SFT/generator SFT 为 47.4/35.8/27.4，训练标签目标不同，不能只归架构。继续精确核 §5 的标注分母、§6.4–6.5 负面/花费，再择 Ch79 的动作支持 vs Ch81 的循环执行唯一 owner；未验证部署能力。
- **OThink-MR1**：[v1 §3.1–3.2](https://arxiv.org/html/2503.16081v1#S3.SS2)用可验证答案与格式奖励，KL 系数的式子其实是 `mid→min→max` 两段，按训练步而不是反馈自适应。印式把 advantage 放在比率 `min` 外并把带负号的式子称为最大化，不能当作已核实现等价的 GRPO clipping。Fig. 6 是固定系数面板；[§4.3/Table 1](https://arxiv.org/html/2503.16081v1#S4.T1)同 Qwen2-VL-2B-Instruct 上，固定 KL 的 VC/GR 为 64.50%/30.24%，动态为 76.50%/34.35%。§4.2 只测视觉计数⇄几何两个方向的迁移，不能推出 SFT 普通只记忆、RL 普通泛化；还要核相同训练预算和多 seed 披露。拟 Ch33，不采通用最优 schedule 或完整更新算式。
- **DLCoT**：[v1 §3.2](https://arxiv.org/html/2503.16385v1#S3.SS2)是长思维链样本的解析、聚类、删冗与最小改写，不是训练 verified step 监督，也不是修复每个错误分支。§4.1 说明 16k NuminaMath 和 17k Bespoke-Stratos，比较区的 6k 来自前者；三次训练、batch 96、6 epochs 不等同暴露 token 或教师/清洗总费。[Table 1](https://arxiv.org/html/2503.16385v1#S4.T1)的 QwQ 同族/异族不能把不同容量与底座贡献分开；R1 相较 QwQ 在 Llama-8B 的 AIME/MATH 读数提高，但 OmniMath 23.3→13.5。[Table 3](https://arxiv.org/html/2503.16385v1#S4.T3)在删完冗余后再删判错路径，QwQ→Qwen14B 的 AIME 40→33.3；R1→Llama8B 的 MATH500 62.8→65.5 而 AIME 8.3→6.7，不能写每项都退。实际 [TRAIN-SFT / Ch29](../../../../../books/part-04-training-system/29-sft.md#L181)已承载 teacher/student 匹配、错误删掉必要探索及分开持出验证；待 Table 2、Fig. 5 和附录数据构成收尾后再定是否已有覆盖，无书稿预约。
