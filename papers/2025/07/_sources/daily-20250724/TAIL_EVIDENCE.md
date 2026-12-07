# 2025-07-24 Daily：后批必要证据与 Books 判断

窗口 2025-07-23 BJT。11 个 New 的原榜位置、精确 v1 身份及评分沿用[本日独立后批准入](INDEPENDENT_TAIL_20261123.md#可继续审阅)；#730 仅比较补正，不重复计分。11＋#730 的必要证据由 [Hume 独立复核](REVIEW_HUME.md)，另记三项狭义评价及 [SpeLLM 独立 POST](SPELLM_POST_20261123.md)。首批八项及已验收的 Ch36 不重开。没有运行作者代码、下载复现包或访问混元。

## #145 · RealBench

[v1 §§II–III，Tab. III/IV、Fig. 4](https://arxiv.org/html/2507.16200v1)。开源 IP 的模块任务和系统任务不能共用分母；作者用 testbench 检出可见功能差异，再按综合后的参考设计做形式等价。100% 行覆盖针对参考 Verilog、不是参考规格完备或生成结果全输入等价。o1-preview 模块 formal@1 为 13.3%，系统所有所报门槛为 0；它因调用成本只采一次，不能当其他模型 20 样本设置。Fig. 4 的 44.2% 是 GPT-4-Turbo 在旧 RTLLMV2 中已过 testbench 的结果被后续形式检查否决，不是 RealBench 的总体失败率。合同是双闸，不以形式 solver 替代规格和时钟环境，也另付综合/形式运行成本。

Books：`PLATFORM-EVALUATION-SYSTEM`（[Ch66 形式验证及意图](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#形式验证先证明所提交规范意图忠实度仍需独立验收)）已有证明对象与真实意图的分责。仅报告模块/系统及两门槛反例，不把硬件 IP 的参照同构推广成任意程序等价。

## #178 · ToFe

[v1 §IV–VI，Tab. I/IV](https://arxiv.org/html/2507.16260v1)。中间阶段让保留 token 走完整 ViT block，冻结者保留位置与特征，后续用残差近似后恢复到原空间顺序供再次选择；最后阶段没有近似恢复器。骨干、选择和恢复模块有联合训练，不是已有 ViT 的透明推理开关。Table I 同 LV-ViT-S、3.3 GFLOPs：ToFe 比 IdleViT 提升 top-1（81.9 对 79.5%），但吞吐较低（3265.1 对 3365.7 imgs/s）；测单 RTX4090、batch 128、100 次 ImageNet-1K 推理。保留近似器训练、冻结表示与重排成本；没有证明单请求、其他视觉任务或 decoder-only KV 等价。

Books：`INFER-TENSORRT-LLM`（[Ch49 执行计划](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#layout-plan-必须跨算子优化并单独验证-cost-model)）将运行路径和真实执行成本分开。仅报告该视觉分类的「较高质量但不一定更快」实对照；不以类似“跳过 token”的专用执行路径宣称已有或通用等价。

## #276 · ICR Probe

[v1 §§4–5，Fig. 3–4、Tab. 1](https://arxiv.org/html/2507.16488v1)。读残差更新的跨层贡献特征，在 token 维聚合，输入受监督分类器；HaluEval 部分的第 11 层 0.7690 AUROC 是单层特征，不是分类器整体。相同 Qwen2.5/TriviaQA，ICR Probe 0.7684，SAPLMA 0.8225，不能用别的模型或数据集领先覆盖这项反侧。§5 同数据集有训练/测试分组，跨数据集矩阵另列，需付内部激活可观测性、特征抽取与标注校准；AUROC 不能给实际量值阈、误拒预算或事实判决。

Books：`PLATFORM-MONITORING`（[Ch67 域校准](../../../../../books/part-06-ai-infrastructure/67-monitoring.md#小-monitor-的跨域能力需要独立训练与校准)）已分开 monitor 证据、转移有效性与 gate。仅报告一种受模型内部权限约束的诊断输入，不形成额外自动拦阻规则。ACL 会期不替较早可读正文。

## #397 · RTL 时序变形对照

[v1 §§III-C、IV、Table I](https://arxiv.org/html/2507.16808v1)。被作者报告为做过 ABC 形式检查与 Icarus 仿真的等价对象是原始测试输入和构造变体，不等于所有模型生成结果都已独立证明正确；优化后另以综合网表算指标。Table I 统一按 `Yosys_org` 归一，`GPT_mut` 延时/面积/功率 = 0.86/7.93/3.00，`Yosys_mut` = 1.01/2.93/1.00。不能照录“所有指标一致变差”或用低延时宣称总体更优；结果只限样本、综合流程、指标与原选定时钟条件，不是实硅计量。

Books：`PLATFORM-EVALUATION-SYSTEM`（[Ch66 测试、执行与判决](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#测试意图实际执行与缺陷判决分层取证)）已分责；只报告固定编译器归一的 PPA 反证，不写排序定律或其它优化工作流。

## #385 · Cooling Matters

[v1 §§IV–VI，Table I/II](https://arxiv.org/html/2507.16781v1)。同为 8×H100 80 GB；液冷节点用 EPYC 9474F，风冷用 9534。Mistral-7B-v0.3 同 4.42% 可训，液/风 2702.03/2721.13 秒、GPU 合计 3503/3658 W、节点 5051/6135 W，说明节点功率、GPU 功率及墙钟不是同比；Table II 的 X-CLIP 节点 5890/5975 W 又是更小的差。GPU Burn 才是 52.9–54.6 对 45.2–46.8 TFLOPs/GPU，不移入训练或 serving。无单节点交叉控制、缺部件分表，没有厂级冷却能耗/大集群外推依据。

Books：仅报告同任务测量反例。项目节点监控所需是硬件/负载/指标版本一致；本次两节点比较不足以写成冷却设计或机房节能机制。

## #204 · SpeLLM

[v1 §2、§4–5、Fig. 2/3 和 §6](https://arxiv.org/html/2507.16323v1)。原 BPE 输入词表保留，用共同的最后 hidden state 并行预测下一输出单位的各字符；固定头数设上限、特殊 padding 表示较短串，不是生成多个完整 token。原模型自蒸馏训练新头并微调末五层 FFN；后续合法 token 对照与 AutoCorrect 仍依赖词表，字符序列不能无损继承教师的完整 token 概率。Fig. 3 把 5000 余样本的投影计时与 500 条 100-token prompt 后仅计 99 个生成 token 的解码分开。平均 5.1% 是后者，不计 prefill，也不是同文本长度/同质量的服务收益。Fig. 2 的 GSM8K 和摘要有反侧，纠错不总提高任务分数；熵回退还要保原头和实际花费。

Books：`MODEL-TOKENIZER` [Ch11 输出粒度](../../../../../books/part-02-model/11-tokenizer.md#输出粒度改变的是预测问题不只是长度) 的前两段后、CharBench 前，已按 [Hume 实际 PRE](REVIEW_HUME.md#books-实际-pre2026-11-23-1349-0800)窄整合一段。共享 V 仍是常规基线；字符头的候选重评分与完整原头回退分责。保留字符集/长度上限和实际消费 ID，明确各头分数不是原 token 概率，未采固定 top-k 或端到端倍率。主会话[独立 POST](SPELLM_POST_20261123.md)已通过，实读该段及两侧；公式、AdaptMix 与其他章节未纳入本次写入。不代 DAY。

## #264 · 策略 guard

[v1 §3、§8.3 Table 5](https://arxiv.org/html/2507.16459v1)。防御侧把自然语言政策经构建期映射为受测工具规则，运行时在工具动作前检查；构建测试只覆盖被翻译并被调用的合同，不证明规则文本完整或缺字段时都能裁决。Airlines 的 22 类、220 实例，fully automatic 有 100 实例被 flag、共 217 个告警；两个 reflection 分支是建议性检查，不阻断执行。不能把 217 当真违规、算 recall/precision 或与可执行封锁直接归因。生产还要确认许可覆盖、误拒、被拦任务和工具身份版本。本次只读防护机制、告警分母与误拒边界，不读越权路径或样例。

Books：`AGENT-TOOL-CALLING`（[Ch78 Side-effect Class](../../../../../books/part-07-agent/78-tool-calling.md#side-effect-class-决定控制)）已有提议、授权、实际提交之别；仅报告规则构建/告警的早期对照，未证完整可信编译，不加第二种权限 owner。

## #381 · WGRAMMAR

[v1 §§3–4、§6，Table 1/Figs. 5–6](https://arxiv.org/html/2507.16768v1)。将稳定结构预编译成可重用模板，运行时依参数实例化；有限状态算子用于可受限表达的结构，非通用 PDA 保义替代。mask 缓存的效应与 tokenizer、状态身份、温热复用有关；作者明确手工模板成本和正则非贪婪语义。A100、Qwen2.5、逐请求串行。Outline-Generation 的不加约束 TTFT 525.55 ms；XGrammar / WGrammar offline 的新增开销 2747.83/10.93 ms；Figs. 5–6 把全请求和局部阶段另报，不能说 250 倍端到端。Reference-Lookup 上 offline 的新增 TTFT 4.70 ms 还高于 online 4.17 ms，不能说预编译普遍优于在线，更无并发 SLO。

Books：**已有覆盖**，唯一 owner `INFER-SGLANG` [Ch51 偏好探索与约束执行开销](../../../../../books/part-05-inference-system/51-sglang.md#偏好探索与约束执行开销)。实际 STATIC 段后已写固定部分预编译、变量 span 动态检查、跨 span token 边界、cache 身份与失配回完整在线 GCD。原拟增补的机制已被该段承载，按 Hume 的实际比较撤出写书提议；本作仅为报告内例证，不称 SGLang 已实现，也不把 mask cache 当请求状态。

## #386 · 任务校准 QAT

[v1 §§3–4，附录 C／Table 9、12](https://arxiv.org/html/2507.16782v1)。教师参与构造具类别和框的合成训练输入；再分检测、知识蒸馏与特征恢复目标，QAT 而非只用合成数据预校尺度。Table 12 同 YOLOv11s、512 张合成图、MS-COCO，W4A8 的 mAP，ZeroQ / 本法在 PTQ 为 11.3/11.2，QAT 为 37.9/41.2；说明收益与恢复训练相联，不能只归合成图片，更不能推任意 bit 都更好。Table 9 的 2k 张／4-bit YOLOv5-s 去损失消融另计；教师合成、训练和独立真实验证都有成本。不给等部署速度、隐私或无原模型统计依赖证明。

Books：`INFER-TENSORRT-LLM`（[Ch49 校准人口与重构](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)）已经分“见哪些输入”与“保哪个目标”；仅报告检测头的受限同位宽反侧，不把该工作升格为 LLM 校准接口或框架特性。

## #176 · 视觉鲁棒监督

[v1 §4.2–4.3 Tables 2–3](https://arxiv.org/html/2507.16257v1)。取训练监督的标签 vs 图像描述对照及评价；不展开任何攻击设置或扰动生成。Table 3 中同一 QT-AFT 系统，标签/描述的 16 个零样本评测数据集平均 clean 为 49.7/51.6%，robust 为 23.3/25.8%，但训练源 ImageNet clean 58.0/51.9、robust 26.9/19.6，说明平均迁移更好不等源域也更好。不同描述教师/内容、具体检测条件、数据集重叠与成本均限制解释；零样本是评测协议，不证所有类别训练中未见、部署防护无失败。

Books：仅报告 CLIP 对齐监督和测试总体的反侧。在没有同成本/同覆盖地分离属性内容与描述教师贡献前，不对任一视觉系统推通用防护训练规则。

## #14 · ARC-AGI 组合留出

[v1 Experiments #1–2，Tables 4–5、附录 B/C](https://arxiv.org/html/2507.15877v1)。14 个训练任务和 7 个由同批原语新组合的任务，每个 10 份网格实例；构造时删会把测试任务变成训练任务的某些几何增广。Table 4 每实例名义 3 分钟，GridCoder 2 平均 80%、TTFT 10%；第 7 类仅 50% 而另一基线 AlphaEvolve 100%，不是逐任务全胜。A40 的 TTFT 目标时限包含 LoRA 合并、推理和投票，训练数据、预训练、模型和搜索空间不同，近似时限不构成等算力/等能力。Table 5 的预训练与增广有不同分工，不能把结论改成所有 TTFT 都只会分布内恢复。

Books：`PLATFORM-EVALUATION-SYSTEM`（[Ch66 测试人口与反馈权限](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自适应出题同时改变测试人口反馈权限与停止规则)）已区分测试人口与反馈/预算；仅报告同原语重组的评价做法，不外推到一般推理。

## #730 · GUI-G2 重要比较补正

[v2 Table 1](https://arxiv.org/html/2507.15846v2) 与 [v1 Table 1](https://arxiv.org/html/2507.15846v1) 定点差：GUI-G1-3B 前三格从空补为 ScreenSpot v1 的 98.6、85.8、96.4，对齐 [GUI-G1 精确 v1 Table 4](https://arxiv.org/html/2505.15810v1) 的 Mobile/Text、Mobile/Icon、Desktop/Text。三数并非新跑的结果；与 GUI-G²-7B 同栏的 96.7、90.8、95.9 比，前、第三列基线更高，平均仍 90.3 对 92.0，SSv2 的基线仍空。只更正比较边界，不用空值算失败，不复用旧均值推分栏全胜。精确本窗事件是原榜 Replacement v2；这不是重新发表 v1 或单立 GUI-G1 新机制。

Books：仅报告分组基线纠正，不改变通用评价设计、不采两种训练奖励的因果/通用优越性，也不新增家族评分。

## 三条狭义评价

原榜 New #29、#41、#392 均定位精确 v1；按 [Hume 独核的狭义评价证据](REVIEW_HUME.md#三条可独立采用的狭义评价信号待作者准入处置)落盘，仅保可分离的评价和测量，不取受限方法或样例。每项 2 + 1 + 2 = 5，均仅报告，不批准部署或安全等级。

- **#29 [HalMit v1 §4.4、Tables 1–2](https://arxiv.org/html/2507.15903v1#S4.SS4)**：可在没有内部激活权限时按 Agent/领域做外部诊断，因此评估要分目标域和域外。New York City 话题实际为 SelfCheckGPT 更好；标签是词面代理，不作事实金标、通用泛化界或上线误报率。只收按域校准和留反侧，不采查询构造、阈值或自动阻断。
- **#41 [推理预算与鲁棒性 v1，Figs. 3–4](https://arxiv.org/html/2507.15974v1)**：最终输出和可见中间状态的评价事件并不相同；所测预算变化方向可异，最终输出的某些切片无显著改变。只收“最终输出通过不认证另一可见通道”的评价反例。不是严格同终点的因果反转，不给通用预算、披露、攻击或复现建议。
- **#392 [CAFT v1 §§5–6／Fig. 7](https://arxiv.org/html/2507.16795v1#S5)**：限 Gemma-2-2B 良性双选题。独立同分布留出均至少 97%；去掉伪相关后，两种受测条件分别只有 10/16、5/16 种任务的 OOD 准确率超过 50%。说明同分布准确不能替该 OOD 验收，不能支持一般任务效用或安全。
