# 2025-07-23 后五项独立证据

Avicenna，非日报作者。仅核 [07-23 §4 指定五段及后续指定七段](../../23/README.md#4-证据与知识整合)，窗口 2025-07-22 BJT 的身份和日期沿用[本日已有准入](TAIL_TRIAGE_20261123.md)，没有重跑日期、其它候选或 Coverage。不修改日报或 Books，不签 DAY。

| v1 与原稿定位 | 实际复核和 Books 决定 |
| --- | --- |
| #109 [NPUEval §§3、6/表 1、图 5](https://arxiv.org/html/2507.14403v1#S6) | **通过。** 在实际 AMD NPU 上对 Python 行为参考，而向量化是 VPU 周期占 NPU 总周期；功能失败核按 0 纳入平均，建议把这句放进正文。DeepSeek R1 开箱在选中核 50%+，含反馈/例子的全体 102 项平均约 10%，不能互代。其 RAG 条件下 VPU 平均反降，不保证更多例子总有收益。没有同延迟、功耗或 GPU 移植承诺。[Ch66 §量尺](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先确认量尺的含义再读取分数) 已分真实执行、测试覆盖与目标义务，仅报告。 |
| #222 [Cleanse §§3.2–3.3/Eq.3、4.1/Table 1](https://arxiv.org/html/2507.14649v1#S4.T1) | **通过。** Eq.3 用双向蕴含语义簇中余弦和除整体余弦和；替代整体 cosine 做区分，不是归一正确概率。LLaMA-7B 第二列是 CoQA：AUROC 78.5→79.4，PCC 48.4→47.6；前者以 ROUGE-L>0.7 二值参照，后者对连续 ROUGE-L。不给同错、换域或未限定余弦分母签校准/真值。多次采样、NLI、两两比较及独立核验均费；[Ch66 的排序、校准与放行分责](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) 不改，仅报告。 |
| #336 [Long CoT / Long Context §§2.1–2.3/Table 2](https://arxiv.org/html/2507.14849v1#S2.T2) | **通过。** NaturalQuestions 单一 gold 文档、10 个等间位置随机、10/20/30/50/80 文档，分开同 base 的 QA/Zero-CoT 与蒸馏权重/模板。例：同 base Llama-3.1-8B 的开放卷平均 EM 51.21→32.66；Qwen2.5-14B 为 57.12→59.14，但其 30 文档 55.67→55.56。蒸馏臂的 4096 输出限、专用模板与训练差异不授纯长度因果；EM 也没有直接验引用命中。Ch66 条件、参照和任务产物分账已在，不需新写长上下文规律。 |
| #365 [Feedback-Induced §III-B、§IV 首段、Table III](https://arxiv.org/html/2507.14906v1#S4.T3) | **此一处须改。** 同 16×16 无内部障碍，回合内在原组上加累计奖励反馈后 Llama/Qwen 均值 0.313/0.742→0.448/0.776；再加**回合内** PF 的读数是 0.000/0.262，仍没有独立学习阶段。只有其后的**跨回合** PF 行被 §IV 首段称有学习阶段，Table III 为 Llama 0.000、Qwen 空缺，不能把它合并进前一臂或当成权重训练。最小改法：改「再加回合内 PF 的相邻臂反退；另一个跨回合 PF 臂才有学习阶段且结果有缺，均非纯长度因果」。其它限定、Ch66 [隐藏需求/信息时序分责](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#交互任务须保存隐藏需求披露时点与状态变化) 与仅报告决定通过；仅保良性模拟评价，不取执行细节。 |
| #812 [Latent Denoising Tokenizer §3.2、§5、Tables 1–2](https://arxiv.org/html/2507.15856v1#S5.T1) | **窄通过。** 训练时既有 latent 噪声插值也有输入 patch masking，两者下游均关。Table 1 各自最优 CFG，MAR 3.71→2.43、RandomAR 11.78→5.22，而重建 rFID 0.53→0.68。语义对照 VA-VAE 在 MAR 较差而在 SiT 4.33 优于 5.13。建议直接说 Table 1 用了扩展 tokenizer（更大 encoder、200 epochs、后半 GAN），莫把全部差额归去噪；§5.1 同配置无噪/联合臂 SiT 6.97→5.50、MAR 3.31→2.65 才将噪声组合定点比较。Table 2 的长训/decoder 微调各自分列。[Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L310) 已明确重建与真实生成消费者的验收不同，保此有限结果仅报告。 |

首轮五项中四项可直接复用；#365 的点修已另行实读通过，见下方回执。无需重跑整篇、其余四项或日期。

## 前五项实际正文回读

逐段核当前作者稿 [§4:112–130](../../23/README.md#L112)，不是补签准入或仅核摘要。固定 v1 和 Books owner 的实读依据沿用上表；不重复其它候选或日期。

| 作者稿实际段落 | 覆核 |
| --- | --- |
| [NPUEval 正文](../../23/README.md#L114) | **通过。** 「选中核超过 50%」与「102 个算子全体均值约 10%」仍分开，后者有编译反馈/示例，且段末未从向量化推出时延、功耗或移植。可选补明功能失败按零计；非通过条件。 |
| [Cleanse 正文](../../23/README.md#L118) | **通过。** 实段保留同一 CoQA 列 AUC 78.5→79.4 而 PCC 48.4→47.6，且点明一致地错、参考错标和换域。只有命名上的建议：把「第二列」写成 CoQA；非通过条件。 |
| [Long CoT / Long Context 正文](../../23/README.md#L122) | **通过。** 实段确实拆开同基座直接 QA / Zero-CoT 和蒸馏 checkpoint，且不从平均 EM 认证证据命中。段落没有把 4096 或模板说成所有臂匹配，不需改判。 |
| [Feedback-Induced 正文](../../23/README.md#L126) | **点修后通过。** 实段先写更丰富反馈时的两项上升，再写回合内 PF 臂反退（Llama/Qwen 0.000/0.262）；下一句才把作者所称学习阶段归到跨回合 PF（0.000/未列）。与 Table III 的两行相符，未把两臂合并、未作纯提示长度因果。 |
| [Latent Denoising 正文](../../23/README.md#L130) | **窄通过。** 实段按各自最优 CFG 分开六个生成器对照、较长训练和 decoder 微调，不称去噪是全部差额的原因。两条可选具体补充：Table 1 的扩展 tokenizer 同时变更容量/训练/GAN；两种噪声仅训练期开启，交下游时均关闭。 |

## 后七项实际正文与必要证据

| 实际段落 | 精确 v1、反侧与 Books 判断 |
| --- | --- |
| [#295 Omni-Think](../../23/README.md#L134) | **通过。** [§4](https://arxiv.org/html/2507.14783v1#S4)、[Tables 1–2](https://arxiv.org/html/2507.14783v1#A1.T1) 支持规则/短答案监督先于开放式生成 judge、反向课程和混训/TIES 的不同读数；Table 1 的 General QA 52.2 vs 22.6 是正、反顺序，Table 2 的 Business 47.53 vs 49.81 才是课程/混训反侧。实际看 Fig.5：图注对 BWT 符号的描述与 §4.3 的 after−base、负值表示忘却相反；原稿未采图注符号，保持如此。Ch31 已分奖励来源与真实行为验收，Ch33 保训练时序与成本；仅报告。 |
| [#315 SegQuant](../../23/README.md#L138) | **需点修 Figure 10 量尺。** [§4](https://arxiv.org/html/2507.14811v1#Sx4)分输出特征/语义分段与激活双侧尺度；[Table 4](https://arxiv.org/html/2507.14811v1#Sx5.T4) 的 MJHQ W8A8 四臂 FID 15.92/15.73/13.07/12.38，而 COCO 只加分段 16.19→16.38 退步。实际读[图 10](https://arxiv.org/html/2507.14811v1#Sx5.F10)：RTX 4090/SD3.5 左是峰值显存，中是只计 backbone 的模型大小，右是每步端到端计时；INT8→SegQuant-8 单步 224.21→239.08 ms，不能把模型大小说成「容量仅 backbone」。最小替换：「单步端到端时间、峰值显存和仅计 backbone 的模型大小三者分开」。Ch24 管画质/全采样，Ch49 管低比特执行；不要求入书，不认端到端净省。 |
| [#358 SASFT](../../23/README.md#L142) | **通过。** [§4.2/Eqs.8–9、Table 3](https://arxiv.org/html/2507.14894v1#S5.T3) 是对非目标语言特征超过预估均值的 pre-activation 施加 SFT 辅助罚，不是推理清零。230k 的 Gemma-2-2B any→zh 1.02/0.78/0.32；any→ru 两个 SASFT 变体同为 0.15。当前段落未把 SAE 相关读出或低误切换率认证为无损推理。Ch29 保内部辅助目标与独立行为回归，和 #807 的解码支持集不同，仅报告。 |
| [#362 U-MARVEL](../../23/README.md#L146) | **需点修表示角色及成本词。** [§3.1](https://arxiv.org/html/2507.14902v1#S3.SS1) 把 decoder-only MLLM 改作**产出**向量的检索 encoder：双向注意力、mask 指令后均值汇聚；向量才由召回/索引消费。不把「学习投影」写成这份必要证据中的独立训练模块，改「分阶段编码器适配、采难负样本及重排教师成本」。Table 13 是累加阶段；另有 [Table 6](https://arxiv.org/html/2507.14902v1#S3.T6) 的 continue-hard 62.2/60.0、蒸馏 63.2/60.7、教师重排 64.5/61.7（Local/Global），支持有限拆项、也直接反证删重排后同质。Appendix E 的五训练/三留出任务是受测检索人口。Ch23 保向量产出与消费者不混、Ch76 保候选池与证据适用，仍仅报告。 |
| [#650 Brittle Mechanical World Models](../../23/README.md#L150) | **通过。** [Studies 2–3、Tables A3–A4](https://arxiv.org/html/2507.15521v1#A0.T3) 的组均值 accuracy 是 80.7% 与 50.8%，是不同测试与模型构成（四个 vs 两个），不是同模型同分母改一因素，更不是摘要 F1。Study 3 逼近机会水平不排除单模型弱偏离，也不证明内部世界模型不存在。Ch66 的构造负对照/评分人口和 Ch25 的表示解释维持分工，只取编码示意图的行为评价。 |
| [#807 Bilingual LLM Reasoning](../../23/README.md#L154) | **通过。** [§3.2、Figs.6–7](https://arxiv.org/html/2507.15849v1#S3.SS2) 同中文输入的 QwQ32B-preview 在 MATH500 禁止切换少 5.6 个百分点；Gaokao Cloze 方向反转。§4 的 probe 是额外训练和解码干预，不与这两条裸比较合并；一条跨数据结果在 AIME2024 为 +0.00，不是每个迁移都增益。Ch20 已把候选支持改变与原模型质量、安全/语义分开；不改用户要求的最终输出语言，仅报告。 |
| [#431 WebShaper](../../23/README.md#L158) | **通过。** [§§4.3.4–4.3.5/Fig.7](https://arxiv.org/html/2507.15061v1#S4.F7) 实看两张图：同 Qwen2.5-32B 的 formalization 对自然语言 Pass@1 44.66/35.92；固定 formalization 与 Expander 比层式/串行则为 44.66/36.89。两对不能拼为同一干预；另两种起点同向，仍不从相同 SFT 配置推出相同制备 token、合成题真实或网页证据有效。Ch27 已区分生成结构资格与独立真实效用；仅核良性离线数据对照和结果，不核网络代理执行、工具过程或复现。 |

## 三处点修实读

首轮标记的三个问题已在当前作者稿逐句回读，均通过。此前的反侧及仅报告判断不变。

| 实际段落 | 校正结果 |
| --- | --- |
| [#315 SegQuant](../../23/README.md#L138) | **通过。** 正文把 Figure 10 的单步端到端时间、峰值显存、仅计 backbone 的模型大小分开，仍保 RTX 4090、位宽对应基线和运行开销；未把单步当完整采样。 |
| [#362 U-MARVEL](../../23/README.md#L146) | **通过。** 实段明确 decoder-only VLM 是向量产出端，索引与召回是消费端；成本写成采难负、教师重排及分阶段编码器适配，不再单列「学习投影」。仍保 Table 13 的累加阶段和 Table 6 的 Local/Global 及移除重排反侧。 |
| [#365 Feedback-Induced](../../23/README.md#L126) | **通过。** 回合内 PF 的反退与下一行跨回合 PF 的学习阶段分属两臂；Qwen 跨回合数值仍明确未列。仅保良性测量。 |

只解除这三处实际正文的待改；不签 Coverage 或整日，不改作者稿。

## 四段旧正文定点回读

仅审 07-22 BJT 已具资格的四项实际 §3/4，不重做准入、日期、其它论文或 Kimi。以下按固定 v1 或当时制品采最小证据。

| 实际段落 | 独立原件及 Books 判断 |
| --- | --- |
| [Qwen3-Coder](../../23/README.md#qwen3-coder) | **通过，维持仅报告。** [官方发布的 Pre-/Post-Training](https://qwenlm.github.io/blog/qwen3-coder/#post-training)和[固定模型卡原文](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/raw/7dd863cfab5d9e28c4390dc7d8e47cdc7f9fc011/README.md)支持 262,144 原生、约 1M 为 YaRN 外推。20,000 是报告可并发运行的独立环境，不是训练样本数、实际同时运行总量或测试推理轨迹数；SWE-bench Verified 的厂家披露为无 test-time scaling，不证明环境规模单独导致得分或可泛化。当前段保持两条预算并未倒填新 parser；只核评测口径，不取案例、操作或目标漏洞。[Ch22](../../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同) 已区分配置长度和可用长窗，不写制品数字入书。 |
| [Communication](../../23/README.md#characterizing-communication-patterns-in-distributed-llm-inference) | **通过，维持 Ch56 已有覆盖。** [固定 v1 §IV/Table II、§V-C/Fig. 8](https://arxiv.org/html/2507.14392v1#S5.SS3)实证是 Llama-3.2-3B，不是 70B，单请求、128/128、FP16/BF16，四 H100/节点、NVLink 内与 NDR400 跨节点；TP4→两节点 TP8 的 TTFT 90→30 ms、TPOT 0.86→11.56 ms、E2E 210→1520 ms 与现稿一致。vLLM 0.8.5.post1 V0，禁用自定义 allreduce 与编译，NCCL 2.21.5；不等默认内核或并发尾延迟。Fig. 9 是另一个 PP 配置，不作 TP 的免费替代。[Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps) 已落逐步暴露通信和 hops/bytes/steps 联合预算；现稿可把 §V-C 加入定位，不改判。 |
| [Efficient LLM Inference](../../23/README.md#efficient-llm-inference) | **#107 点修实读通过，维持仅报告。** 现稿已按[固定 v1 §§2–3、§§4.4–4.5/Fig. 3 与附录 E](https://arxiv.org/html/2507.14397v1#S4.SS5)定位。固定 405B、128K、batch 1；TP8 是 200 ns 参照，TP128 扫 200 ns–10 μs，分 HBM3、3D-DRAM、SRAM 档；当前明确不假定两臂聚合容量或带宽相同。附录 E 的单个 405B/H100 GEMV 预测 146 μs、实测 736 μs，仍只用于说明模型边界，不代 Fig. 3 或服务实测。Ch44/54 既有分责不变，不从 1 μs 得生产阈值。 |
| [The New LLM Bottleneck](../../23/README.md#the-new-llm-bottleneck) | **#626 点修实读通过，维持仅报告。** 现稿已改为[固定 v1 §§V–VII/Eqs. 10–13/Figs. 9–11](https://arxiv.org/html/2507.15465v1#S6)，Eq. 10 按近均匀路由与指定 EP 布局平均每专家有效批，仅给接近 roofline 转折的参考点，与容量和 TPOT 各自验收，不是可运行性或达标硬门。Fig. 9 的 32 B200、8192 跨模型读点，Fig. 10 的 64 卡和 Fig. 11 的 32 卡加 XDR 实段也已明确不作同配置链路消融。Ch44 与 Ch54 分责不变，无生产实测和专用硬件普遍结论。 |

四项均已有实际正文通过回执。只复读 #107/#626 的已修改段，沿用此前固定 v1 和 Books 证据，未重抽、未修改日报，不签整日。
