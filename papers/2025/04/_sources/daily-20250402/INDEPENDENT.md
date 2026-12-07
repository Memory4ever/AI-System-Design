# 2025-04-02 Daily：独立复核

复核者：本轮主协调 Codex（非报告作者）。本回执只签首批准入；证据、Books 与整日覆盖未签收。

## 首批

实核 [4 月 1 日官方 CS 原榜](https://web.archive.org/web/20250401055524id_/https://arxiv.org/list/cs/new)，日期与北京窗口相同，三段数量为 795/87/542。以下均位于 New，逐项对照精确 v1 原题摘，不用提交日期或更晚版本定日。

| 榜位 / 原件 | 准入与条件 |
| --- | --- |
| #37 [ShieldAgent](https://arxiv.org/abs/2503.22738v1) | 通过 6，安全影响域深入：观察行动轨迹并用可核输入验证规则条件，不只是把回复替换成好看的拒答。要分开规则是否覆盖、观测是否真实、检测是否实际拦截，不给未知风险或生产安全做证明。 |
| #71 [DiTFastAttnV2](https://arxiv.org/abs/2503.22796v1) | 通过 6：从统一缓存/压缩转向按 head 及联合序列块切分，须分开规则搜索、压缩近似和融合实现的收益；不采摘要倍率。 |
| #97 [Quamba2](https://arxiv.org/abs/2503.22879v1) | 通过 7：选择性 SSM 的通道和递推输入不能随意用同一量化尺度；核重排条件、分组、精度组合与不同执行负载。 |
| #119 [Factored Agents](https://arxiv.org/abs/2503.22931v1) | 通过 6：按规划 / API 结构记忆分责，而不是所有子任务按模型大小分流。需核具体字段错误、动态 schema 与双模型调用成本。 |
| #208 [MoLE](https://arxiv.org/abs/2503.23100v1) | 通过 7：共享潜在投影改变专家的参数化；拆开从头训、转换后的近似与充分条件，不能从更少参数推出实际通信更低。 |
| #299 [Cocktail](https://arxiv.org/abs/2503.23294v1) | 通过 7：块为搜索和量化执行粒度，重排支持统一位宽计算；需核位置、近似质量、可重用元数据与跨请求的适用条件。 |

两项代表排除：[冰雹临近预报](https://arxiv.org/abs/2503.22724v1)是范围外预测任务，未见应迁移的模型系统机制；[医学问答措辞](https://arxiv.org/abs/2503.22746v1)的肯定语气与临床字段删除，不能在没有对照的情况下推出一般评估系统的因果诊断或新路由。仅判断该来源目标日分段和上述条目，新候选及具名修订后续复核，不宣称宽榜全部已读或 4 月 2 日已完。

## 两项拟入 Books：独立证据与写前复核

非作者定点重读精确原件和当时工作树里的 owner、上下相邻正文，逐字对照 [作者原窄案](REVIEW.md#共享-books-待协调-pre)。窗口归属沿用当日原榜，不重判已有日期。

- **Quamba2，#97，7 分，证据及窄案通过。** [v1 §4.1–4.2、Fig. 5、Tables 3–5](https://arxiv.org/html/2503.22879v1#S4) 的 x 先聚类 head，再在每头簇内聚类 channels，使用独立的组合尺度；B 和 C 各按状态组，不应用 x 的尺度。输入投影与因果卷积按次序改，SSD 保持通道顺序，norm 参数和输出投影对应的输入行也改；未量化配对置换才是重标记，不给量化后的结果或任意实现签等价。Table 4 中 A5000 W4A8/W4A16 TPOT 7.43/7.58 ms，Orin Nano 则 79.91/78.77 ms，两个方向不一致，且 SSD 单算子 Table 3 是 batch 8。Ch49 已讲变换和共享尺度、数学等价与 kernel 的区别，但没有在这段区分选择性 SSM 的 x 通道组与 B/C 状态组和配对重排。准原稿限定为这两类分组和消费者；不把论文写成 TensorRT-LLM 原生支持，不移走 Ch22 的模型机制，不宣称实跑或复现。
- **DyPRAG，#587，7 分，证据及窄案通过。** [v1 §3.2、式 5–7、§4.4 Table 3、§4.7](https://arxiv.org/html/2503.23895v1#S3.SS2) 表明离线逐文档 LoRA 是 translator 的监督，不是新检索文档的在线优化。在线仍检索，编码文档，再预测因子并装载；联合版本还读取原文，不能把组合收益都归给动态 adapter，也不能免算原文 prefill。IIRC 的 Llama-3-8B 表 3 为 43.27→57.90 F1，差 14.63 点，正文 13.63 不一致；仅前 300 测试例，不把 Table 4 冲突标签作为证据。Ch76 已讲逐文资产、原文/adapter 双载荷和有限共享池，但池为离线文档 ID 寻址，不能直接处理新文档用表示生成临时参数。准原稿放共享池之后；文档、base、生成器、更新绑定和撤销是工程要求，非作者已验证的能力，不增加任意知识吸收或生产净收益的说法。

两项本回执只签证据和拟稿；实际写入、独立写后回读和整日验收另记。

## 首批另外五项：证据与 Books

均对精确 v1 的限定方法及相关评价／反例定点独立复核；以下通过候选证据和所述 Books 处置，不包含整日日级验收。

| 候选 | 独立判断 |
| --- | --- |
| [ShieldAgent](https://arxiv.org/html/2503.22738v1#S3) | 安全分支按必要域深入。§3.2–3.3 的规则图、动作谓词检索和工具证据判定，并没有授权执行；Table 3 ST-Web 的准确率 91.1 对 74.1，FPR 同时从 4.2 到 4.4；反馈 Table 4 按成功任务条件统计，不能当全量防护率。已有 Ch72 “Always-on Guardrail”区分证据、漏选和 policy 最终 authority，不补攻击细节或扩大保证。 |
| [DiTFastAttnV2](https://arxiv.org/html/2503.22796v1#S3) | 标准通过。逐 head 的空间箭头支持与按步旧输出复用是不同近似。原文实验条件的 16,384 视觉＋512 文本和值 2.76 ms 为高稀疏 kernel 读数，不能与 FLUX 生成提速混用；SD3 Table 4 的 .2906 反侧保留。Ch24 的当步块支持及相邻跨步复用已明确两个误差和计费口，认可已有覆盖。 |
| [Factored Agents](https://arxiv.org/html/2503.22931v1#S3) | 标准通过。拆分的是 planner 选择和小模型结构化手段；数据过滤的是 JSON 忠实，不是业务授权。按 Table 1，4B 的 Retail 0.45 对 0.37、Airline 0.25 对 0.29，方向相反。保第二次调用开销及缺严格约束解码对照。Ch78 的执行准入、工具契约已承载，不为更换两个模型新写。 |
| [MoLE](https://arxiv.org/html/2503.23100v1#S3) | 深入通过。新训练和已有 Qwen MoE 的矩阵低秩转换独立；Table 4 的 all 扩到 down 时 GSM8K 43.2，不把更少 FLOPs 或共享参数当实测通信／无损。Ch21 MoBE 的同类映射共享基、私有变换、保留原 down、active 成本处理同一决策；本表反侧保留日报，不重复写。 |
| [Cocktail](https://arxiv.org/html/2503.23294v1#S3) | 深入通过。§III-B/C 的块打分决定精度，随后按位宽布局；统一 softmax 仅在 K/V 与相应位置、mask 同置换时可讨论等价，不补未展示的实现。Table V 去 Module II 显存 20.6→全法 13.7 GB、TPOT 29653→15201 µs；去另一模块有质量反侧。Ch45 的 KV identity 加量化共享轴/读布局已涵盖设计，数字仅是该单卡人口。 |

## 两处实际写后复核通过

复核者为两段 Books 的非写稿人。逐字读取新增正文、直接两侧原段及两处受限 diff，均为单段插入，无相邻段删除；两段各有精确 v1 链接及唯一家族标记。本回执不接纳章节里的其他并行改动。

- **Quamba2 → Ch49 通过。** [实际段落](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#变换与-scale-范围不能独立于共享轴选择)由 ConvRot 的实现开销切到 SSM 算子角色，再连到下一段按 query 选择量化轴。原稿没有丢掉未量化配对重排的适用条件；A5000 和 Orin Nano 8GB 的低位 TPOT 排序方向相反、TTFT 两处改善，和 v1 Table 4 一致，并保留批 8 的微测与批 1 整请求分别计费以及质量／kernel 验收。
- **DyPRAG → Ch76 通过。** [实际段落](../../../../../books/part-07-agent/76-rag.md#参数化知识的边界)在 Poly-PRAG 共享池后解释新文档用共享生成器生成临时参数，随后自然交给下段另一条「预计算 KV」路径。保逐文离线教师、在线检索/编码/因子生成/装载，联合分支仍付原文 prefill；文档、底模和生成器身份、撤销核验及原 RAG 回退均未丢失。没有把这条路径写成来源保证、已支持事务撤销或已证服务净收益。

实际写入已闭合两处 Books 处置；不代其他候选、来源覆盖和整日独立验收。

## 扩展第一批：八项独立证据

复核者：Codex，本日日报非作者。复用首批 6 项、DyPRAG 及两处已签的 Books POST，不重审。本批实取 [04-01 官方 CS 原榜](https://web.archive.org/web/20250401055524id_/https://arxiv.org/list/cs/new)，4,219,912 bytes，SHA-256 `27b3758682751c4dca58f303c1bdb4ba2c9447aa9cfe04d676f0e72850cd468f`；榜日 Tuesday, 1 April 2025，795 New / 87 Cross / 542 Replacement。只查 [SECOND 首批](SECOND.md#续审第一批)的八条 New 原榜身份和精确 v1；#154 不带版本的原榜家族链接用精确 v1 核题摘，不把提交时间当公告日。

| 材料 | 独立证据及限采边界 | Books |
| --- | --- | --- |
| #154 [FindTheFlaws v1 §4.2/5.1、Tables 3–4](https://arxiv.org/html/2503.22989v1#S4.SS2) | 6，标准通过。Match 对整解的 CORRECT/FLAWED；error-grading 在金标 FLAWED 人口按任务核首错或错误描述等价。Table 3 Std./Meta Python650 的 .984/.922 是 Match 基线，Table 4 .596 是 Meta 的 633 条定位基线；另 Adv. MedQA .344 的分母 125，不能用 Table 3 的 160 或混成统一定位率。§4.2 的 Claude 3.5 名称与 3.7 标识不合，附表仍写 3.5，不裁定实际 scorer。 | Ch66，仅报告，留任务、人工标注与代理评分分离；不采临床判断。 |
| #164 [S2MoE v1 §3.2 Eq.3、§4/Table 1](https://arxiv.org/html/2503.23007v1#S3.SS2) | 5，标准通过。原表示和扰动表示各走 SMoE，门控组合两路输出，另有 balance/uncertainty loss，不是 router logit 加噪。WikiText-103 单 expert 31.31 输普通双 expert 30.16；93.19 和 60.79 在 One Billion Word，正文错标。28% 是所报 expert 数下 FLOPs 口径，不是实测 dispatch 或墙钟，不补推理关噪。 | Ch21，仅报告；活跃计算、迁移与质量应分别验收，有限尺度不证明普遍防 collapse。 |
| #202 [LiReF v1 §3.2/4.1/4.3、Fig.6](https://arxiv.org/html/2503.23084v1#S4.SS3) | 5，标准通过。按 GPT-4o 题类评分与任务族分组，干预残差方向；Llama3-8B MMLU-Pro-R 24.2→33.5，Mistral MGSM 12.0→12.0。GSM-Symbolic 为 100 模板×50，抑制下比原 GSM8K 更易退；不是删训练数据的反事实，也不是线上可盲用的路由或唯一形成机制。 | Ch66，仅报告；保已知题类和干预强度的局部诊断，不验出训练泄漏。 |
| #286 [PromptDistill v1 §2.2、Alg.2、§3 Tables 2–3](https://arxiv.org/html/2503.23274v1#S2.SS2.SSS2) | 6，标准通过。第 r 层按末 token 的 Q 对 K 选择，Basic 只缩减后续 hidden 并保留浅层历史可读；Truncation 进一步删已完成层的 KV。InfBench 1,024 档 Llama3.1 8B 28.44 vs GemFilter 28.15，但 Full 35.73，KV retrieval 66.6→2.0。层位校准、已付浅层计算和重新访问失败都计入，不以 LongBench 局部消融授无损。 | [Ch43 永久裁剪](../../../../../books/part-05-inference-system/43-prefill.md#永久裁剪省下后续工作也失去重新读取的机会)已有覆盖：单遍/重启及浅层完整 KV 仍可读的实际取舍。 |
| #385 [SpeculativeETD v1 §4、§6.2–6.3/Tables 4–7](https://arxiv.org/html/2503.23439v1#S6.SS3) | 6，标准通过。端模型识别非发声区间，服务端再判 pause/gap，非同一输出空间的投机验收。真实音频三状态段 F1 为 28.0 vs Wav2vec 30.3、GRU 24.8（Table 5），不是 Table 4 片段二分类。0.26 ms 为 iPhone 12 mini 的 GRU 局部均值，每 100 ms 一轮，不含发包或服务端，也不是对话 P95。 | Ch84，仅报告；观察/控制和 TTFC 边界不因端上局部延迟改变。 |
| #629 [Rethinking KV v1 §4.2–4.4/§5.4 Tables 4/8](https://arxiv.org/html/2503.24000v1#S4.SS3) | 7，深入证据成立，**日报 Table 4 须明记人口**：200 条 ShareGPT 请求先按压缩输出比 FP16 更长选出，用 LLaMA-7B 比语义分 50.7 vs 49.6、长度 1.69×；不是全样本均长，也不同于 §4.3 的 1,000 条长度分布和 §4.4 的质量负样本。§5.4 四 A6000/LMDeploy、1,000 条/10 req/s：全 GEAR 13.4 s、全 FP16 11.4 s、联合预测 7.4 s 用 1 FP16+3 压缩卡；不归为仅改压缩器。原文称 throughput 与 length 的乘积；若单位是 token/s 应为长度除吞吐，不据此复原 router。 | [Ch45 SnapKV-D](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)已有覆盖：长度、不可终止、单步吞吐与 E2E 分账。 |
| #659 [TransMamba v1 §2.2–2.3 Eqs.7–9、App.A.2.1、Table 6](https://arxiv.org/html/2503.24067v1#S2.SS3) | 7，深入通过限采结论。对单位置令 B=K=1、x=V=1、Δ=1/2，Eq.11 的对角为 1，Eq.8 给 1/2、字面 Eq.9 给 1；共享投影不能补出缺失的 Δ。Table 6 的 8,192 序列、21B-token 检查点，统一 4,096 为 2.346 PPL、细粒度 V9 为 1.813、Transformer 2.194，只支持转点 schedule 取舍，不验证 converter 无损。 | Ch22，仅报告；参数共享不是状态继承，更不是恢复旧位置可寻址性。 |
| #776 [SQuat v1 §3.2–3.3、Table 1、App.E.3](https://arxiv.org/html/2503.24358v1#S3.SS3) | 7，深入证据成立，**日报「正交压缩」须澄清为软约束**：式 (2) 是残差在 prompt Q 基底方向的二次惩罚，逐块只改尚未量化坐标；最终不保证严格正交，未来 Q、V 误差与 RoPE 另验。Fig.2 整回复基底只作离线参照；Llama2-7B 19.7% KV 时平均 19.59 vs KIVI 18.86/FP16 20.87。App.E.3 在另一基座 Llama3.1-8B 的 r=5，λ=.001→.1 使 GSM8K 72.71→4.47，不得混人口或写约束越强越好。 | [Ch49 变换与 Scale](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#变换与-scale-范围不能独立于共享轴选择)已有覆盖：匹配真实 query 方向、量化轴及 reader 成本。 |

本批 8 项的准入和限定证据支持保留；两处日报措辞待作者同步，不签整日或新的实际 Books 写入。

## 七项重要修订独立回执

继续使用上列 04-01 原榜，每项核 Replacement 行带版本的 `View HTML` 和前版受影响部分；日期为公告日，不是提交日，不重复评分。六项支持保留；PTQ v3 的准入理由不通过，待作者改判。

| 原榜 / 原件 | 独立决定与边界 |
| --- | --- |
| #993 [CARDS v2 App.D.1/Table 9](https://arxiv.org/html/2406.16306v2#A4.SS1) | 通过。与 [v1](https://arxiv.org/html/2406.16306v1) 分开：分段及拒绝采样框架已存在，v2 新增概率接受和确定阈值的同表对照。Llama-7B/HH-RLHF，概率法 8.71 vs 阈值 9.01，66.1 vs 105.9 min，LLM/RM 调用数同时下降。代理 reward 和时间方向不同，不止写提速，不推独立质量或安全。Ch20 仅报告。 |
| #1009 [PQCache v2 §4.2/Tables 5–6](https://arxiv.org/html/2407.12820v2#S4.SS2) | 通过。[v1](https://arxiv.org/html/2407.12820v1#S4)已有 PQ 近似选择及 LongBench；v2 的 8B InfiniteBench Table 5 以 1/5 token、1/64 额外通讯口径比较，Full/PQC/MInf/联合均分 47.63/47.31/41.04/40.18、Retr.KV 为 55.60/54.60/13.60/13.40。联合并未找回已改写的 Prefill 条件；表中预算不是任意模型叠加定律。70B/128K 是四 A800 80GB 的 PP 及模拟 CPU 资源对照，勿与 8B 混算。Ch45 状态身份、压缩与 producer 条件已有覆盖。 |
| #1070 [PortLLM v3 App.A/B](https://arxiv.org/html/2410.10870v3#A1) | 通过。[v2](https://arxiv.org/html/2410.10870v2)已有 patch 搬用；v3 的四轮为同一起点 Mistral-7B 依次在不同集合继续预训练，T=4 GPT4-LLM 底模 GSM8K 14.94、带原 patch 31.77，低于 T=2 带 patch 42.15。同代无 patch 才是本次主要对照；不能拿不同轮次做单一因果或宣称任何闭源版本可用。App.B 的 rank 结论限 OpenOrca/三个下游任务。Ch30 仅报告。 |
| #1121 [DICE v2 §5.3/Tables 2–3](https://arxiv.org/html/2411.16786v2#S5.SS3) | 通过。[v1](https://arxiv.org/html/2411.16786v1#S5)已有 interweaving、选择性同步与条件通信；新的是短采样反侧。256² ImageNet，10 步/2 同步步 DICE 15.13 FID/1.20×，displaced EP 27.61/1.28×，同步 EP 10.24；20 步/4 同步步分别为 8.60/1.24×、15.27/1.33×、6.41。异步质量改善换来较小速度收益，不能说在速度和质量同时严格支配，也不把两个采样协议相乘。Ch24 仅报告。 |
| #1201 [On-device Sora v2 App.B.3/Table 7](https://arxiv.org/html/2502.04363v2#A2.SS3) | 通过。[v1](https://arxiv.org/html/2502.04363v1)已有 LPL、时域合并与动态装载；v2 才核 Pyramidal Flow 2B/MiniFLUX 同类 rectified-flow。1280×768 三次均值 262.03→165.15 s、DiT forward 270→159；相邻 prose 另写基线 264.60 s，保不一致、不平均。Fig.15 主要定性，不混用 Open-Sora/iPhone 条件或授其他模型质量不降。Ch24 仅报告。 |
| #1212 [PTQ benchmark v3 Table 6、App.B.3/C](https://arxiv.org/html/2502.13178v3#S3.T6) | **按现有理由不通过。** [精确 v2 Table 6](https://arxiv.org/html/2502.13178v2#S4.T6)已逐项给出相同组合、PPL、Acc（包括 Llama3.1-8B 35.28/33.27 和 Mixtral 56.28/45.26）；表所在章节变了，不能说它新增。v3 真差分是 App.B.3 Tables 14–15 的逐任务 FP16 参照及 App.C 对既有失败/鲁棒表现的机制解释，包括 AWQ 2-bit 舍入后小 scale 可能落同格。App.C 未提供独立机制消融，新增 FP16 参照在当前稿也没有导出新的、同口径的采用判断。建议撤「新增跨架构表」的本窗候选说法；若维持入选，须先以真实新差分重写贡献，并给能改变判断的直接证据再复核。不移旧版日期、不采 Books。 |
| #1324 [UI-R1 v2 App.B.2/Fig.6](https://arxiv.org/html/2503.21620v2#A2.SS2) | 通过，**修订应只记新增图证**。对读 [v1 §3.2](https://arxiv.org/html/2503.21620v1#S3.SS2)，约 6% 的叙述与 format reward 已有；v1 Fig.6 是轮次。v2 原图展示 Qwen2.5-VL-3B/ScreenSpot 的 web、desktop、mobile，带 reasoning 组均较高，轴是 accuracy；不把近似差写成相对收益或逐行表格，也不证明过程忠实、真实 UI 状态或执行成功。Ch84 仅报告。 |

## 具名排除与来源停点抽检

- **撤回和更名不计新稿。** 原榜 New #548 [2503.23796](https://arxiv.org/abs/2503.23796) 当前明示 withdrawn / replicated submission，评论指向同题作者的有效 [2502.04363v2](https://arxiv.org/abs/2502.04363v2)；不为已撤版本保留评分或 Books。#995 [Cascading KV v3](https://arxiv.org/html/2406.17808v3)→[v4](https://arxiv.org/html/2406.17808v4) 与 #1242 [分时 DiT PTQ v1](https://arxiv.org/html/2503.06930v1)→[v2](https://arxiv.org/html/2503.06930v2) 的正文及附录标题、段、表行/图题按空白归一分别 208、148 个元素，序列相等；非文件字节相同，未见需重开判断的变化。
- **贡献差额不足。** #1221 [DeltaBench v3](https://arxiv.org/html/2502.19361v3) 对 [v2](https://arxiv.org/html/2502.19361v2) 新增策略转换的注释定义和约 15 美元/数据单元制备成本，不是换验证方法或结果；#1077 [MIRAGE v2](https://arxiv.org/html/2410.13716v2) 把 Kendall τ 表从每行五语种改四语种，18 个值和 0.909 平均同 [v1](https://arxiv.org/html/2410.13716v1)，oracle passages 和 GPT-4o 代理仍在，不认证 retrieval 或人类 judge。#1252 的榜位没有带版本 HTML，独立读 [v1](https://arxiv.org/pdf/2503.11816v1) 和 [v2](https://arxiv.org/pdf/2503.11816v2) 两份 7 页 PDF，文本差分只在 SSM 存储示意的 Layers 标签提取顺序，未见新实测或采用边界；不把榜位单独作为精确 PDF 版本证明。上述均维持不入选。
- **安全仅保防守边界。** #711 原榜 [精确 v1](https://arxiv.org/abs/2503.24191v1) 的防守反证成立：输出格式合规不授内容或执行权限，约束输入在信任边界内应另验。#979 [2406.01637v2](https://arxiv.org/abs/2406.01637v2)、#1094 [2411.01705v2](https://arxiv.org/abs/2411.01705v2)、#1230 [2503.00223v2](https://arxiv.org/abs/2503.00223v2) 独立确认原榜精确版本和用途，仅此；不复现、不整理攻击或规避流程，不给生产防效、候选或 Books 正面证据。
- **先前公开尚未绑定。** #751 [ORZ v1](https://arxiv.org/abs/2503.24290v1) 为本榜 New，但 [作者 News](https://github.com/Open-Reasoner-Zero/Open-Reasoner-Zero#news) 确列 02-18 WIP/权重与 03-31 新结果、小模型、训练材料。后者没有时区且不能绑定该日可读稿，不拿提交时间判发布先后；同意只在证据能限定重大差额首次公开的北京日时重开，未重试被限流接口。
- **代表抽检（四个 arXiv、两个机构）。** #377 [Onboarding Buddy](https://arxiv.org/abs/2503.23421v1) 的 8 人/单项目有主观帮助证据，不建立新的通用调度/验收；#726 [GPU-centric Communication](https://arxiv.org/abs/2503.24230v1) 是数据面直达与控制面移交的综述，不是新执行对照。#625 [Rubric §5.1、Tables 2–3](https://arxiv.org/html/2503.23989v1#S5.SS1) **需修订排除理由**：确有 GPT-4o-mini 与 Claude 3.7 的 OOP CRE 对照；§7 又说主要 GPT-4o。题目专用 rubric 在 DSA 改善，但在 OOP 同一 EME 的 Spearman .902 并未超过通用规则 .909；两套学生作业及窄模型切片未改变跨任务裁判选择，仍排除，不称没有另一模型。#600 [Model Hemorrhage §6](https://arxiv.org/html/2503.23924v1#S6) **确有实测**，如 50% structured pruning WikiText2-PPL 随方法和有无微调明显分叉；横比 70% sparsity 与 4-bit 并未对齐实际存储、kernel 和硬件预算，不能据合称建立统一门槛；维持贡献排除。DeepMind [Snowplow](https://deepmind.google/research/publications/127036/) 是通用内核测试，Seed [电解液力场](https://seed.bytedance.com/public_papers/a-predictive-machine-learning-force-field-framework-for-liquid-electrolyte-development) 属暂缓的 AI for Science。两者不作本项目系统候选。

**来源停点。** 原榜分段 #1–795 / #796–882 / #883–1424 和约定 12 分类的四组定位说明可重查；结合 Cross #828 另行按音视频题名补进、重要信号受影响部分定点补读，同意有限筛查范围，不把 1,424 条当关闭队列。不独立复算作者各正则的分组命中数。

- **OpenAI 可关闭原覆盖缺口。** 实取 [04-13 官方 Research Index](https://web.archive.org/web/20250413005102id_/https://openai.com/research/index/) 原 HTML 解压 241,270 bytes，九张带日期卡按时间排序：04-10 BrowseComp、04-02 PaperBench、03-25 4o 图像生成及系统卡补编、其余更早。直接夹住北京时间 04-01，无须由毫无条目的 04-06 路由壳推断；只批准当期 Research 有界覆盖，不把相邻日材料纳入本日。建议作者同步从「受阻」改「已检查」。
- **独立实取的夹档/具名范围。** [Anthropic 04-04 News](https://web.archive.org/web/20250404231652id_/https://www.anthropic.com/news) 解压 578,080 bytes，内嵌 04-02 13:00Z 与 03-27 21:00Z 夹档，限 News 可见 Research 卡；[DeepMind p3](https://deepmind.google/research/publications/page/3/) 明列 03-28 / 04-01 Snowplow / 04-08，[Google Research 月档](https://research.google/blog/2025/04/) 最早 04-02。Qwen 相邻 [p3 03-28](https://qwenlm.github.io/blog/page/3/) / [p2 04-29](https://qwenlm.github.io/blog/page/2/) 的内嵌 +08:00、[DeepSeek 技术更新](https://api-docs.deepseek.com/updates/#date-2025-03-24) 03-24/05-28、[Kimi Blog](https://platform.kimi.com/blog) 03-03/04-07 的时标同作者记录，只签相应入口。[Meta 04-02 Blog](https://web.archive.org/web/20250402050801id_/https://ai.meta.com/blog/) 有 03-26 卡，不由该片段批准 FAIR 历史 Research 目录。[MiMo 官方模型对象](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-RL) 的创建时间 04-29 23:48:55Z 不等发布时刻，仅支持该对象不在窗内。
- **Seed 家族日期。** [04-27 Research 历史原页](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research) 解压 160,890 bytes，#204 Recitation 卡及 `PublishDate=1743436800000` 同家族 arXiv 链可回查；这是 04-01 北京日期标。[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2504.00509) findable，v1 提交 04-01 07:57:58Z、登记 04-02 02:13:37Z；日程与登记把 arXiv 公告限在 04-02 北京日，不能借提交日期改名。RoR 只按 Seed 入窗；论文正文证据另核。
- **仍受限。** Z.ai、ERNIE、MiniMax 的独立公开入口回读未恢复本窗历史完整技术目录；不在本回执独立确认作者对每条具名公告或按需检索的全部访问记录。保作者明确的已查范围和外部限制，只有新原件到达才定点重开。混元为用户停查、未访问、无重试，不作零命中；不复扫 Weekly 或 Catchup。以上为分层取样，不签整日。

## 扩展第二批：十项独立证据

与 [SECOND 第二批](SECOND.md#续审第二批)逐条核对；十条均由 04-01 CS New 原榜链接至下列精确 v1，只签受测内容和所列 Books 决定。

| 材料 | 独立证据及限采边界 | Books |
| --- | --- | --- |
| #362 [Auditory Cognition v1 §3.1/§4.2/Table 1](https://arxiv.org/html/2503.23395v1#S4) | 5，标准通过。前提示、音频与后置选项定位了听觉任务；人工观察只有 10 人。LLM-Top1 是选多样本中的 verifier 高分；最难 Task 3 在 Qwen2-Audio .250→.167、Audio-Flamingo 2 .250→.583；不能把加采样一概说成提升，音频条件、候选生成和重评均付费。 | Ch23，仅报告。 |
| #491 [三方 Turing 测试 v1 §1.3/§2.1/§4.6](https://arxiv.org/html/2503.23674v1#S4.SS6) | 6，标准通过。每轮同一询问者并行比较一名人类与一个模型；两独立招募群体分别测试，persona 分析的 logistic mixed effects 含 model 与 interrogator ID 的随机截距。ELIZA 是辨别力检查，不显著异于随机不等效性证明。观察只限五分钟相对判断，不推广到真实身份核验或复用 persona。 | Ch66，仅报告。 |
| #532 [STI-Bench v1 §4.1–4.3](https://arxiv.org/html/2503.23765v1#S4.SS3) | 6，标准通过。1 fps、五选一随机 20%；Gemini-2.5-Pro 总体 40.52、方位 55.74、位移/路径 30.81，Qwen2.5-VL 总体 40.84 属另一模型。任务/坐标与断帧限制结论，没有实际闭环控制、异常或安全验收。 | Ch25，仅报告。 |
| #549 [FlexiDepth v1 §2.2/Fig.3/§4](https://arxiv.org/html/2503.23798v1#S2.SS2) | 6，标准通过。跳过 Q 和本 token attention 仍物化同层 K/V 给后继，存在该位置不等与全路径同值；路由和 adapter 仍训练。§4 明确当前 GPU 实现吞吐**没有改善**，批内分支/不规则访问抵销 FLOPs；建议日报直接保这个负结果，不只说无部署证据。 | Ch17，仅报告；历史状态与跳计算不混。 |
| #550 [Thinking Longer, Not Larger v1 §3.2–3.4/Table 2](https://arxiv.org/html/2503.23803v1#S3.SS3) | 6，标准通过。SWE-bench Verified 内部训练消融 37.6，去长 CoT 28.8、去 rejection 33.0；外部预算研究随机取 100 个议题，budget 2/4 的宽度 2，budget 8 的宽度 4。不得把全榜 46.0%、100 题曲线和某个 verifier 开销相乘。仅采用正常维护的质量与费用结论，通过测试不等通用正确；不采漏洞流程。 | Ch79，仅报告。 |
| #556 [MVDRAM v1 §VIII/Fig.12](https://arxiv.org/html/2503.23817v1#S8.SS2) | 6，标准通过。片内组织输入/横向矩阵布局减少预整理和输出转置；32,000×4,096、1-bit vector/2-bit matrix：0.14 ms 片内 + 0.05 ms 聚合，受测 CPU/GPU 1.44/1.70 ms，异源硬件不可视为单变量。GeMV 微测 1,000 次、50% bit sparsity；llama.cpp 的固定 256-token/10 次运行是另一口径。物理阵列未改不等普通控制器不需时序支持。 | Ch49，仅报告。 |
| #565 [OrchMLLM v1 §5.2/§6/§8.2–8.3](https://arxiv.org/html/2503.23830v1#S6) | 7，深入通过。先按原 DP 抽样，交换长度等元数据定映射，原样本由分层 all-to-all 搬运，不全量 all-gather。encoder 与 LLM 的排列直接合成，省的是这两次搬运的中转，不是所有训练通信减半。10B / mini-batch 60 由 64→2,560 卡，额外开销 16.66→53.88 ms，forward 3.79→4.05 s；84B 仅平衡 LLM 的 OOM 及缩 batch 18 后运行不是同负载性能比。 | [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#长上下文训练负载不能只按-token-数均衡)在原 step 内按实际成本重排并独立计通信，已有覆盖。 |
| #593 [Hint-GRPO v1 §3.2–3.3/Tables 3–4](https://arxiv.org/html/2503.23905v1#S3.SS2) | 6，标准通过。全组同回报没有相对 reward advantage，不等含 KL 的目标无更新。训练提示改 rollout 条件，原/新数据无提示 40.40→44.59，答中插提示 48.78；测试视觉校准的双前向另付费，Geo170K 强度 0/.8/1.6 为 45.62/46.68/44.69，非单调。 | Ch33，仅报告；不将有提示成功写成无提示保证。 |
| #611 [AirCache v1 §3.3–3.4/§4 Tables 3/5](https://arxiv.org/html/2503.23956v1#S4) | 6，标准通过。完整 Prefill 后选择文本观察点、按层给预算，只压视觉 KV；10% 不是整请求显存。8×A100 测试，batch 8、32k/512 固定形状下 Prefill 25.2→26.4 s、10% Decode 35.9→12.3 s。DocVQA 的连续 32 窗 64.1 vs 73.2 属 Table 5 的组件切片，不混作同一延迟测量或多租户尾延迟。 | Ch45，仅报告。 |
| #654 [ReaLM v1 §VI-A/VI-E/Table II](https://arxiv.org/html/2503.24053v1#S6.SS1) | 6，按可靠性信号定点深入通过。256×256 PE 的 14 nm RTL 综合/时序与受控错误模型，不是生产实硅；阈值验收只限 OPT/WikiText-2 的 PPL +0.3、Llama/HellaSwag 的准确率下降 0.5% 口径，恢复另假设标称电压重算。Q/O 分别 28.68%/3.38% 与 24.26%/2.40%，是表内组件能耗，不授真实整机、故障关联或尾延迟。只采防守可靠性结论。 | Ch49，仅报告。 |

## 扩展第三批：八项独立证据

对 [SECOND 第三批](SECOND.md#续审第三批)核独立待办八项。#828 取 CS Cross 原榜精确 v1，Seed #204 取机构日标及同族 v1，其余六条取 CS New 精确 v1。DyPRAG 不复读或重签。

| 材料 | 独立证据及限采边界 | Books |
| --- | --- | --- |
| #745 [Top-AFA v1 §4–7/Thm.2/App.K](https://arxiv.org/html/2503.24277v1#Thmtheorem2) | 5，标准通过。线性 decoder 和列归一化准正交下比较输入与稀疏 code 范数；印式的有用上界须 `1−ε(h−1)>0`，实际诊断用 SAE 估计 code 代替未知真特征。1,000 条/128 token 的 OpenWebText 诊断不等重训。App.K 层 7，Top-AFA λ=1/64 的 L0/NMSE 为 1930.10/.000195，Batch Top-k 2048 为 2048/.000186；仅近似预算、层 7 不支持统赢。 | Ch5，仅报告，范数/重构诊断不替代因果语义。 |
| #762 [SWIFT v1 §4及§5/Table 2](https://arxiv.org/html/2503.24320v1#S5.T2) | 6，标准通过。多候选视频接续按组合代理 verifier 搜索，不等把文字评价直接回填基座。COSMOS-4B N=16 FVD 590.34/120.48 vs PRM 616.89/121.07，另 Waymo 由本法 N=4 的 114.27 退到 120.48；两集分别报，不签普遍 scale law 或物理正确。生成分支与重评独立计费。 | Ch25，仅报告。 |
| #786 [SEED-Bench-R1 v1 §3/§5.1–5.2/Table 2](https://arxiv.org/html/2503.24376v1#S5.SS2) | 6，标准通过。固定 Qwen2-VL-7B 比 outcome GRPO 与 SFT；L3 跨环境且换任务，44.89 vs 38.15。**未经人工逐项确认金标唯一的是训练数据**，§3 明写验证集经人工核验；不得混写。过程不连贯和 attention 图是诊断，不以终局分数签过程正确或跨任务因果。 | Ch33，仅报告。 |
| Cross #828 [Aurelia v1 §4.4/§5 Tables 4–5](https://arxiv.org/html/2503.23219v1#S5.T5) | 6，标准通过。生成、摘要、评估模型在推理时生成文本条件，不更新目标权重。固定生成及评价模型换摘要，AV-GeoIQ 36.5→38.0；另迭代 1→5 时 27.5→38.0，允许用的费用仅表 Time 16.28→74.01（生成 reasoning/样本，不补单位或完整服务价格）。开放题自动判等价不是独立人类真值，已定制数据的对照不与零样本合并。 | Ch23，仅报告。 |
| Seed #204 [RoR-Bench 作者归档](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research)，[同族 v1 §3.2/§4 Tables 1/3](https://arxiv.org/html/2504.00509v1#S4) | 6，标准通过。改题要求改变解法，不只是改常数；158 对文本题分别测五次、GPT-4o-1120 二元判断。DeepSeek-R1 原 86.46、改 22.66；直接提醒改题 26.33，原题示例加提醒 28.99、改题五示例 27.84。提示另加信息和计算；变化不能唯一归因训练集曝光或直接估记忆比例。入窗仅 Seed，arXiv 公告不移入。 | Ch66，仅报告。 |
| #167 [DAT v1 §4–5 Tables 3–5](https://arxiv.org/html/2503.23013v1#S5.T3) | 5，标准通过。LLM 按查询判断两路 top-1，再决定归一化 BM25/向量的混合系数。全量 GPT-4o-mini P@1 SQuAD .8676 vs .8461、DRCD .8417 vs .8113；Table 4 的 1,111 / 1,523 是对融合权重敏感人口，最优 α 要靠已知金段排序来评。不是将最优 α 或该人口标签作为部署输入，双检索/模型打分不能免，也不证生成事实率。 | Ch76，仅报告。 |
| #403 [OpenDriveVLA v1 §3/§4.5–4.7 Table 5](https://arxiv.org/html/2503.23463v1#S4.T5) | 6，标准通过。对齐 2D/3D 观测、其他参与者和 ego 历史/指令，再产出轨迹。Table 5 的 **0.5B** 全输入下 UniAD/ST-P3 口径 Avg L2 .68/.35 m，是同离线消融的两种算法口径；不与表中 3B/7B 的 QA 比较合并。原文明确开环与高速度的延迟风险，不授权实车或安全保证。 | Ch26，仅报告。 |
| #426 [RARE v1 §3.3/§4.2/Table 1](https://arxiv.org/html/2503.23513v1#S3.SS3) | 5，标准通过。训练也给当时可检索证据，QwQ-32B 生成示范并有限次重试；简单 SFT 是题到 gold answer，RAG 基线不补训练，因此监督信号、教师、材料与预算一起变。表 1 两个 Llama3.1-8B 切片 82.10 vs 69.60、76.60 vs 74.40，只能证受测配方，不验出参数无记忆或归因唯一；不采临床主张。 | Ch76，仅报告。 |

扩展待办 8＋10＋8 均已独立读到所列证据并作 Books 判断；作者仍须同步第一批分母与软约束、七项修订中的 PTQ 改判及 UI-R1 差分、排除理由和已恢复的 OpenAI 入口。不代替作者实际修复或整日复核。

## 整日独立终验

复核者：Codex（本日日报非作者）。

结论：通过

对 2025-04-02 日报、北京时间 2025-04-01 窗口作实际落盘回读。[日报 §3、§4](../../02/README.md#3-候选与判断)的 39 条候选与 39 个精确事件证据标题一一对应，均有前述独立回执，33 个新家族（首批 6 项、DyPRAG、扩展 26 项）与 6 项不重评分的重要修订，没有候选日期移动。保留 [Quamba2 和 DyPRAG 两处实际 POST](#两处实际写后复核通过)，本次复用，未重审或扩大到其他书稿。

- **实际修复通过。** 日报 Rethinking KV Table 4 已明确是先筛出输出变长的 200 条 ShareGPT 请求，不代 1,000 条分布统计；SQuat 改为 query 子空间方向的二次软惩罚，不授严格正交；SEED-Bench-R1 已分开未逐项确认金标唯一的训练数据与经人工核验的验证集。UI-R1 只采用 v2 的 ScreenSpot web/desktop/mobile 新图，旧版约 6% 叙述未重计；PTQ v3 已从表及证据段移出，在 [REVISIONS](REVISIONS.md#有实际贡献差额的修订)保留 04-01 榜位、旧表和新增 FP16 参照/解释的真实差额及排除理由。实际 [DISCOVERY](DISCOVERY.md#主题补检和停止点)已保 Rubric 有限 Claude 对照与 OOP 反侧，以及 Model Hemorrhage 有实测但没有等资源通用阈值。
- **有界来源与排除通过。** 复用本文件的原榜分段、四组十二分类、各层代表样本、安全边界及具体按需入口；不称逐读 1,424 行。日报 §2 已实际引用 04-13 OpenAI Research Index 的 03-25/04-02 相邻日期卡；[SOURCES 的 OpenAI 行](SOURCES.md#4-月-1-日来源覆盖原始记录)末句仍是恢复前状态，以日报 §2 及本回执的完整实页为准，交协调方同步旧日志。Meta 除已核 [04-02 Blog 捕获](https://web.archive.org/web/20250402050801id_/https://ai.meta.com/blog/)与具名发布外，本次定点实开 [官方 Publications 第 9 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9)，相关近日期段从 04-04 Multi-Token Attention 直接接 03-30 Through-The-Mask，未见 04-01 相关日期卡。它是当前官方目录的有界夹档，不是历史全目录快照；页面后段夹有早年非严格排序卡，未据它作全目录或无遗漏断言。未发现仍须处理的具名 Meta 缺口。
- **终态保留。** Z.ai、Baidu、MiniMax 仍限已见具名发布与实际可读目录，未恢复的当期历史技术片段不用于正面证据、Books 或无遗漏断言；取得带日期的当期官方原件才定点重开。ORZ 只在可把同一重大更新的公开证据绑定到北京日期时重开；不移论文日期。混元为用户停查、未访问、无重试，只有用户恢复授权才重开。不因这些外部限制追加无明确材料的扫描。

本次实跑 V3 报告校验通过；上述是独立语义结论，机器检查不代替它。仅写此回执，日报 §6、状态及旧日志同步由协调方接手。
