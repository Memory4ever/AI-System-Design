# 2024-01-05 独立证据复核：15 项作者投影与千帆准入

复核者：本对话，非当日报告作者。仅核[本日 §3–§4 的 15 项](../../05/README.md#3-候选与判断)及千帆具名发布；时间窗为北京时间 2024-01-04。复用[首批及续补准入](INDEPENDENT_FIRST.md)，不复查其他主题、替换稿、研究目录或日级覆盖。以下「限定接受」只认可实际有证的命题；需要改投影的地方留给作者。静态原件核对，未复现实验或执行系统。

## 两处 Books 差额

| 材料 | 独立决定与原证 |
| --- | --- |
| #55 [TPC v1](https://arxiv.org/html/2401.01470v1) | **不需写 Books，已有覆盖；日报的具体实现句需收窄。** Ch23 [恢复位置、重入计算与不可逆信息损失](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#恢复位置重入计算与不可逆信息损失)已写出实际的所选 block 运行、未选 hidden 的 identity 旁路、下轮全池重入与位置/KV/费用，虽不在原稿所指「多层与多分辨率读出」小节，所问命题确已被该章承载。TPC §3.1、式 (4)–(8) 分解 pause/non-restart，越过累计阈值后定义终止；Fig.10 描述早层未用可后层再参与，但 App. Alg.1 的累计终止 mask 本身是单向，未给独立可暂停状态的具体存取与重入实现。日报可保留“不要将局部低重要性直接判死”，不可把 Ch23 的实装契约倒灌到 TPC，或称越过终止阈值还能恢复。T1(d) DeiT-S 79.8→80.2 top-1、4.6→3.6 GFLOPs；相近方法并非等 FLOPs，regularizer 与 stabilizer 共变；附录 A.2 罗列吞吐影响而不是服务实测。 |
| #80 [Skip-Step Diffusion v1](https://arxiv.org/html/2401.01520v1) | **建议仅报告，不需写 Books；保留经验命题，隔离配方。** Ch24 [采样网格小节](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#预测分布采样网格和随机状态是三种扩展)已经区分改节点和改训练支持；[从瞬时 velocity 到区间 map](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从瞬时-velocity-到区间-map缺的是哪份信息)已说明学习跨段目标不同于删除 solver 节点。此稿可区分的历史变体是保留原 sampler，增加一项非蒸馏的跨时刻噪声训练损失，而非新 map/solver。但 §3.3 正文与 Alg.1 第 7 行的两项 `tau` 权重相反，也不能凭本文断言所选训练间隔总与推理网格一一匹配。T5 的 CIFAR DDIM：训练 skip=50 对 10，在 10 步为 8.01 对 15.63 FID，在 1000 步为 8.19 对 4.21，排序反转；T3 的 0.0025→0.0031 s/iter、4.83 G/卡是受测两 A100 配置，T4 的 50K 图批量计时不是在线时延。保留此反例就足够；只有确版实现或作者说明解决权重约定、且支持现章没有的可验收训练约束，才重开写前判断。 |

## 其余 13 项：关键证据与采用

| 材料 | 独立证据结论 |
| --- | --- |
| #61 [Geo-Diverse Prompting](https://arxiv.org/html/2401.01482v1) | **限定接受，仅报告。** §3/Tables 1–3 区分文本提示直接应用与源域软提示被描述正则。T4 的 +8.7 是 DollarStreet、ViT-B/16、基线 CoOp 召回低于 40% 的 13 类上的平衡准确率差，不是全部类别、各地区公平性或无目标地理信息。16-shot 指源域实验条件，目标 few-shot 比较另划训练/测试。 |
| #88 [Glance-Focus](https://arxiv.org/html/2401.01529v1) | **限定接受，仅报告。** §§3.2–3.3 核事件中间态和 frame attention；§3.4 是损失，不是另一个读口。T6 Glance-only→完整模型在 STAR 53.12→53.94、EgoTaskQA 42.70→44.27；Oracle 另有标签权限。T5 的 NExT-QA 无事件标签且不同 backbone 要分看；两阶段仍需视频特征，不支持省读取/端到端净速。 |
| #92 [One-Shot Weight-Coupling](https://arxiv.org/html/2401.01543v1) | **限定接受，仅报告。** T1 保留低概率 2-bit 候选时，6-bit/4-bit top-1 为 69.2/68.1，去掉该候选为 70.4/69.1；是共享训练干扰的局部对照。T2–4 的 Retrain Cost 是策略确定后的重训轮次，不含初始共享训练、搜索/评估；量化粒度和具体架构不同不混报，不推执行性能。 |
| #125 [SeeAct](https://arxiv.org/html/2401.01614v1) | **防御性聚合限定接受，Ch66 已覆盖。** §4.2/T3 的线上整任务人工绑定 50% 对自动 Choice 26%，离线人工绑定 18%/58% 为零/一项差错容许的不同口径；T2 步级结果另算。只把人工绑定当定位瓶颈的受控参考，不当自动能力上限定理或上线许可。现有[运行时评估](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-评估必须声明-runtime-coverage)已经分运行环境、动作与实际结果，不保留操作路径。 |
| #214 [Relearning Removed Concepts](https://arxiv.org/html/2401.01814v1) | **防御性聚合限定接受，仅报告。** §6/T1–3 分随机对照和两种小底座的总体 NER，均值和 SD 来自三次运行，确有先降后恢复的任务读数。不能等同特定安全属性、单神经元因果位置或跨更新保证；只保留不同版本的独立回归要求，不采任何恢复操作。 |
| #234 [Multilingual Instruction Tuning](https://arxiv.org/html/2401.01854v1) | **限定接受，仅报告。** §3.2–3.3/Figs.2–3 的 40 条是 11 个非英语语种合计并替换英语条目；不同 mix 保有相同底层例子而非同 token 数。未见 SFT 语种不等预训练未见，英语下降与多语增长并存；PaLM 2 及该评判协议不支持通用配额。 |
| #238 [Vision Check-up](https://arxiv.org/html/2401.01862v1) | **限定接受，主文请改“监督”为“自监督预训练数据”。** §4.2/T1 的人绘图先转代码，非输入像素；§5/T2 用生成图训练 ResNet-50 的视觉表示，再验 ImageNet-1k linear、ImageNet-100 5-NN。含 GPT-4 的生成图单训 linear 36.16、S-21k 单用 44.83、混合 46.03；mix 改变分布和纹理，不证明纯语义迁移，5-NN 亦非同幅提升。 |
| #262 [Neural Transducer TTS](https://arxiv.org/html/2401.01498v1#S5.SS3) | **限定接受重要修订，只采聚合。** [旧稿 T2](https://arxiv.org/pdf/2311.02898v2)的 10.28× 与新版 TIII 的 10.27× 不构成新增收益；新增 1.04× 为所测另一整体路径，RTX8000 的平均实时间倍率不证交互首包、并发或服务。行名和表注方向不一致，分段数字维持隔离，不讨论身份条件或复现。 |
| #77 [SyntaxEval](https://arxiv.org/html/2401.01512v1) | **限定接受，仅报告；区分总体池和实际样本。** §3 的约 50K 是 Python 提交片段候选池，RQ1 用约 8K 随机样本；两种 encoder MLM 的 AST/随机遮罩性能分离小，T2 的节点效果不是内部语法能力证明。主文保留两种分母、AST 比较和混杂假设，不得将预测结果作可执行性验收。 |
| #83 [GOAT-Bench](https://arxiv.org/html/2401.01523v1) | **防御性聚合限定接受，仅报告。** T1 五个任务人口合计 6,626，非唯一素材计数；T2 同一版测试 11 模型、各三次，最高总体 72.17% accuracy / 70.29% macro-F1。不能由跨模型对比隔离 RLHF 作用或据此推真实分布的假阳/假阴。无实例、提示、规避或操作。 |
| #164 [De-Hallucinator](https://arxiv.org/html/2401.01701v1) | **限定接受，仅报告；明确 best@k 和选样。** §5.1/T3 的 440 来自每模型按 11 项目各 10 位置构成的任务池，不是 440 个相互独立的位置，另排除了指定输出；以 best@k 取最优建议，不等默认一次就正确。对照支持补全指导检索和特定 API 指标，不支持实际执行正确、产品安全或净降成本。窗前制品状态沿用首批回执。 |
| #221 [MoonShot](https://arxiv.org/html/2401.01827v1) | **限定接受，仅报告。** §4.7/T6 相同训练来源的 text-only 602→MVB 542 FVD，对照仍改变图片信息与条件接口，不隔离 cross-attention 单独收益；T7 的首帧/平均 DINO 和 CLIP-T 显示不同取舍。可接既有 ControlNet 不代表主干免训；不当作 Moonshot AI 产品或全场景部署结果。 |
| [AutoRT 01-04 官方公告](https://deepmind.google/blog/shaping-the-future-of-advanced-robotics/#autort-harnessing-large-models-to-better-train-robots) | **仅接受公告层的角色及采集规模，不是论文证据。** 77,000 是累计 trials、6,650 为其所报任务、20 同时与 52 累计不同。不得将规模或作者叙述当安全、成功率或单策略能力的独立验证，不反用后出的论文。早期公众可见性继续沿原停点处理，SARA-RT 和 RT-Trajectory 不计；未取操作或绕过内容。 |

## 千帆：01-04 具名接口准入

**准入，作为训练控制面接口的发布事实，仅报告。** 复取[百度千帆 2024 年 1 月版本档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88)，HTML 实际表格行 `1月4日 / API相关` 的「创建任务运行」明确添加请求字段 `loggingSteps`、`warmupRatio`、`weightDecay`、`loraRank`、`loraAllLinear`；同五项另见 1 月 17 日 SDK 行，不把 SDK 重复算成 01-04，也不把同一日行里的服务列表、Token 计量说明并为训练机制。增量是托管作业调用方可以显式表达记录间隔、预热、权重衰减以及 LoRA 秩/层选择，而非只是新增仪表盘文案，归属候选是 `PLATFORM-TRAINING-OPERATOR` 的训练任务请求接口。版本档不证明后端校验、持久化、缺省行为、模型覆盖、字段确实下传训练器、运行效果或 Book 增量。未经当时的请求 schema/回执或后端证据，不扩写公开合同。此为另件准入，不计入已核的 15 项，非机构覆盖通过。

本回执不授权写 Books，不变更原首批准入回执，不签日级 §6。
