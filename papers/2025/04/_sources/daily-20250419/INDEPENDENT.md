# 2025-04-19：非作者准入校准

## Default MoE v1：正式证据和 Ch21 精确 PRE

主会话 Codex（非本日作者）。**#76 正式证据与 [Ch21 本单段 PRE](BOOKS_PRE_DEFAULT_MOE.md)通过，限此一处书稿，不是写后或日级验收。** 对读 [v1 §§3.1–3.2 Eqs.6–11](https://arxiv.org/html/2504.12463v1#S3)、[§4.1–4.4](https://arxiv.org/html/2504.12463v1#S4)、[App. A.1/Fig.8–11](https://arxiv.org/html/2504.12463v1#A1.SS1)及 [ROADMAP 的 MODEL-MOE](../../../../../ROADMAP.md)。Eq.10 在前向对实际已选样本更新 EMA，Eq.11 将同一时刻默认向量混入前向加权，未选专家不因此执行该 token 或得到其真实参数梯度。图 2 的反传措辞不替代 Eq.11 及 A.1 的前后向与仅反向对照；Fig.11 的优势是所测训练 perplexity，非通用无偏或生产效果。Eq.9 被选择样本与两端链式系数并未被经验均值抵消保证。32-expert 组收益可能较晚、EMA 需分配置调，且表 2 固定 2048 的单 GPU 测量 26,393→25,913（1.96B）、1,393→1,391（7.33B），不推出无代价或分布式规模结论；表注与正文速率单位不一致，书稿只写有代价不抄名义单位。未运行实验，不以图 1 的 FineWeb-Edu/§4.1 的 FineWeb 差异拼成统一数据 recipe。

实际 Ch21 文件 SHA-256 为 `7db5c9523ac94702371d98668768c7b1d58892b53105c224df44907bcc170f06`；两个紧邻段实际是“固定 Top-k 集合内部”与“均衡目标还可能在概率层面”。核读其全文：前者建立任务反馈和选择不连续，后者使用阶段化增加实际 dispatch 的曝光，所提段独立比较“保持实际 k 不变、改变按权重合成的反馈”，不重复已有曝光或负载方案。通过的是 [拟写完整单段](BOOKS_PRE_DEFAULT_MOE.md#2025-04-19default-moe-的-ch21-单段-pre)精确文字与 marker，未批准其它插入位置或 numerics。作者保存后先顺读新增及两邻段，再交非作者基于真实内容做 POST。

## Default MoE：Ch21 实际写后通过

复核者：主会话 Codex（该段非作者）。逐字打开[目前实盘 Ch21 L580](../../../../../books/part-02-model/21-moe.md#L580)、上肩 L578 与下肩 L582，与 [原 PRE](BOOKS_PRE_DEFAULT_MOE.md)和[作者顺读](EVIDENCE.md#default-moech21-实际写入待独立-post)对照。新增段与原 PRE 逐字相同；全 Books 仅见一条 `SF-2025-ARXIV-2504-12463`。三段不含换行 SHA-256 依次 `c566ba90bc945e6dbf9f0917fea0449b8c3469a6353136d767966af7dad6e2ae`、`a07ae7127018338b1db4eb9df12d98c49899e8748c8e50fb472430c53182f03b`、`2a657d34f0575744a13bc9eec7fbb004b4ffed42bb15ef9e7b91a5b6a1e0e942`，均符合原插位及实盘记录。上文提出任务信用的梯度路径，本段接近似反馈而不多执行 expert，下文仍讲实际 exposure 的不同设计；没有删改两肩。全章当前 SHA-256 `ad9b51b24aa32c8dc03970ef8488f854e3b8d8e09864508d9892c8aa1c0c92b3` 已异于作者保存时的全章版本；本段及两肩仍相同，当前行号移动不回滚其它位置，也不声称其它改动已验收。该路径 `git diff --check HEAD` 通过。本 POST 只允许同步本项 Books 为整合，不代表 04-19 日级通过。

只核北京 04-18，非日报、准入拟文及正式审阅作者。独立重读 [实际 CS 原榜](https://web.archive.org/web/20250418051633id_/https://arxiv.org/list/cs/new)，SHA-256 `eaecd4ddc3640c26be66910335057845ee19dda9d93a77151bb74c61bd3c7338`，Friday 18 April 的公开 New/Cross/Replacement。实拆所列榜位和完整题摘，对身份、版本及投稿/公开不等价分别判断。全榜只是主题发现入口，不按 704 条逐篇深审。

| 原榜 | 确认的准入与正式审阅边界 |
| --- | --- |
| #23 [Speculative Thinking](https://arxiv.org/abs/2504.12329v1) | 2+2+2=6，标准。分段/反思信号触发较大模型代写，改变策略，不是 token 的目标分布校验。保持两模型及上下文同步、实际介入率和估计资源；正文百分比标签不代绝对百分点。 |
| #76 [Default MoE](https://arxiv.org/abs/2504.12463v1) | 3+2+2=7，深入。用 historical EMA 的默认输出给 **router** 梯度做代理，不将未激活专家变成本 token 的实际反传或完整 dense 两侧。核 EMA 更新、稀疏度/时间和在线训练费用。 |
| #87 [Pre-training Indicators](https://arxiv.org/abs/2504.12491v1) | 2+2+2=6，标准。同参数规模来比较代理排序是否能预测固定 SFT 后的相对效果，50 个训练变体不等 50 种架构。核 pair 切分是否防同一模型跨集，不以固定尺度反证跨尺度规律。 |
| #106 [MOM](https://arxiv.org/abs/2504.12526v1) | 3+2+2=7，深入。把 MLP 等瞬时激活分块与逐层 KV offload 合作，不能混同只切 prompt；应拆能装下、等 token 吞吐、质量验收和 CPU/传输成本，正文有型号矛盾不替作者补 ID。 |
| #286 [ICL Dynamics](https://arxiv.org/abs/2504.12916v1) | 2+2+2=6，标准。输入协方差导致线性回归 Transformer 训练时标分离，非线性复用谱和子空间诊断不是同闭式解；限分析假设和实际相位证据。 |
| #310 [Tilus](https://arxiv.org/abs/2504.12984v1) | 3+2+2=7，深入。非标准位宽存放/布局→加载/解码→支持的算术指令，不声称 Tensor Core 任意位宽。算子基线和完整 serving 变化逐条件核，不拼速度。 |
| #336 [NoisyRollout](https://arxiv.org/abs/2504.13055v1) | 2+2+2=6，标准。视觉输入扰动改变 rollout 人口而不是简单提高 token 温度；核混合样本在何种输入下反传、各组样本数和影响验证标签的破坏。 |
| #382 [MIB](https://arxiv.org/abs/2504.13151v1) | 3+2+2=7，深入。电路定位和因果变量定位用不同介入条件，不在有/无高层监督时宣称同实验资格；保反事实样本与模型限制。 |
| #387 [CLIMB](https://arxiv.org/abs/2504.13161v1) | 3+2+2=7，深入。以数据语义聚类与小模型实训代理更新下一次 mixture；同族控制与跨配方榜分分开，不把 cluster 当已知因果域。 |
| #393 [Sleep-time Compute](https://arxiv.org/abs/2504.13171v1) | 3+2+2=7，深入。预计算上下文的可重用文本，与在线 query 无法预知时的回退一起核；跨请求摊销、时间/成本权重和过期不等总资源免费。另有明确同核心早稿再定点去重。 |

**排除与时间抽检。** #59 估算重制语料劳动成本而非具体训练系统的采用，#94 是对已有训练方法的教材组织，#102 的 1,266 道有唯一短答的 BrowseComp 与 [04-10 官方首发](https://openai.com/index/browsecomp/)同核心，不计二次发布。#378 的官方精确 v1 原件已标撤回，保身份、不评分、不采用。#157 FramePack 实取的 [当期作者 PDF](https://web.archive.org/web/20250417095920id_/https://lllyasviel.github.io/frame_pack_gitpage/pack.pdf) 在北京 04-17 17:59:20 之前存在；与 [arXiv v1](https://arxiv.org/pdf/2504.12626v1) 独立用 pypdf 对照两份 7,027 词，去空白差异后仅提交占位水印改为 arXiv ID。故不同发布日期的同一机制，排除于本窗，不据此断言确切更早时刻。

**明确的额外项。** [Gemini 2.5 Flash 预览](https://developers.googleblog.com/en/start-building-with-gemini-25-flash/) 2+2+2=6 准入：对照 [Google 原文](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-flash-preview/) 的日期字段 `2025-04-17T19:00:00+00:00`，北京 04-18 03:00；0 关闭、其余是当时能配置的上限，不是实际用量、免费额度或 SLO。#655 [ReTool v1](https://arxiv.org/html/2504.11536v1)→[v2](https://arxiv.org/html/2504.11536v2)确认是重要评价澄清、不重复评分：同一主数值，Table 1 脚注新增 text cold-start 初始化与 Cold-start-only 在线解释器；40.9% 在 v1 已有，不写成 v2 新分数或新 mask，不用两条原有分数反推接受/权限或全费用。

仅签首批准入、具名排除和上述精确版本差分，不替作者同步候选表，不签其余批次、实际 Books 或整日。

## 首批正式证据与 Books 处置

主会话，非证据作者。以下复核与前面的首批准入互补，不重复签既过的 #76／#655。

- **#23／#87／#286／#336 标准通过，均仅报告。** [Speculative Thinking](https://arxiv.org/html/2504.12329v1#S3)是内容条件触发的大模型段间介入，Table 2 的 FLOPs/PREFILL/Decode 折算不是 GPU 墙钟或 exact 验证；Ch48 的分布承诺不改。[Pre-training Indicators](https://arxiv.org/html/2504.12491v1#S4.SS2)先按 50 个 1B 基座分组后分别构造 pair，未把单一 base 混到同次分割两侧；近并列差识别、配方和跨模型族均未解决，不推翻其他尺度定律。[ICL Dynamics](https://arxiv.org/html/2504.12916v1#S3)的对角共享基、任务期望和连续小步极限给出按协方差特征值平方的分速，非线性 rank/subspace 只属观察。[NoisyRollout](https://arxiv.org/html/2504.13055v1#S2)视觉扰动只介入部分 rollout，策略 loss 统一以 clean 图更新；12 对 6+6 请求数相配不等 token 或整机预算，有破坏信息的变换与两边都用 noisy 的反侧，不当作 GRPO 新目标。
- **#106／#310 深入通过。** [MOM](https://arxiv.org/html/2504.12526v1#S3)把暂态激活切片与 KV 逐层 offload 分开，80GB A100 的 fit 图不是质量证明；正文 checkpoint 名自相矛盾，不能猜定其 ID；128K 级以上要分 prefill 完成与可继续生成，固定输出 Table 2 亦有限。对 Ch45／54 没有超出状态/峰值已知区分的耐久差额，仅报告。[Tilus](https://arxiv.org/html/2504.12984v1#S8.SS1)的非标准位宽经布局和解包到原生算术，算子试验和模型试验分别 50、10 次，CUDA events 中位且清 L2，不能拼基线峰值成服务上界；Ch49 的低位码算术消费者段已有覆盖。
- **#382／#387／#393 深入通过。** [MIB](https://arxiv.org/html/2504.13151v1#S4.SS7)分别查保因果任务行为的电路和对齐假设变量的干预，DAS 高层监督不能视为等信息对照，精确 patch 的 IOI 优势不跨模型；Ch66 已分诊断量与干预，已有覆盖。[CLIMB](https://arxiv.org/html/2504.13161v1#S3.SS2)的聚类加实训代理迭代确有差额，62M→350M 小代理消融约 60.11→60.41；不把同起点 40B 和 400B 跨配方榜混作同因果，不省代理再训成本，Ch27 不新增通则，仅报告。[Sleep-time Compute](https://arxiv.org/html/2504.13171v1#S5.SS3)预测性以预先无权获得的后验题目作分箱，多查询成本假定在线 token 加权十倍；Ch77 已区分提前构造、晚绑定及原证据回退，已有覆盖。
- **Gemini 标准通过，仅报告。** [当时发布说明](https://developers.googleblog.com/en/start-building-with-gemini-25-flash/)的 0 与 24,576 是该 preview 启停／预算，不是使用量或同请求时延；官方日期字段、模型标签、当时 API 控件与此后稳定版分别处理。无需为单项上限改 Ch44/56。

## 具名修订与代表性排除的差分回执

- #480 [FoA v2](https://arxiv.org/html/2405.06691v2)新增 WebShop 50 题，用 GPT-3.5，与其它主要用 GPT-4 的实验分开；保重采样的质量/成本反侧，不把模拟站当真实授权。#497 [ToolSandbox v2](https://arxiv.org/html/2408.04682v2)新 Table 9 的四模型中 GPT-4o 73.0→73.6、Sonnet 63.8→63.7，不等 harness 永不影响排序。#503 [DisBack v3](https://arxiv.org/html/2408.15991v3)新 app 的局部细节和全局结构反侧成立，不以作者推测定 U-Net 因果。#522 [Attention-Gate v3](https://arxiv.org/html/2410.12876v3)增显式自费、训练条件说明和跨模型反例，旧版已有 learned eviction，FLOPs 减少不等更好的线上 SLO。上述均深入仅报告。
- **#540 [InferMax v3](https://arxiv.org/html/2411.07447v3)：重要修订仅报告，旧新边界需修正。** [v2](https://arxiv.org/html/2411.07447v2)已含 Algorithm 1、contention、CSP 和短请求择优驱逐洞察。新实证是 v3 §6 将设计落到优先保留长的正在 decode 请求、内存不足优先驱逐短的，并以在线直方图估输出的真实 vLLM-Sys 对照。Fig.16 为 Azure 一小时 19.7K 请求、Llama-3-70B、四 A100、16,384 token 配置及 100K KV 预算，实测总时间约 7K→6K 秒，仅最左无限内存约 5K 为估计；§4 的仿真不能冒充 Fig.16 全是估计或全是真实外推。保短长结构、估计误差及 trace 条件，Ch56 已把重新算、队列和预测分账；此处不作工程默认。
- #618 [GPG v2](https://arxiv.org/html/2504.02546v2) App. A 的同一有效梯度和分别除以全局原始数 B 与有效数 S，原始均值等于有效均值乘 S/B，条件为各 rank 等原样本且无效梯度零，不等局部有效均值等权。另增视觉对照。#644 [CameraBench v2](https://arxiv.org/html/2504.10090v2)复算 Table 1 五选题的 0.280→0.444、0.280→0.551、0.290→0.646 三行，随机基线 0.200；只签表纠错，不断言重跑。两项深入，仅报告。
- #463 精确 v1/v2 按任务与深度重排后，现有两模型分数并无从头约束反证；后续仅标题、引用或格式的 #452/#534/#621/#646/#664 不是新贡献。#619 与 #647 的正文差分未新增稳健性证据；#575 的权限讨论未新增可独立采用的协议或防御证据；#585 从旧 PDF 与新版读 Table 1，不把四行同值的重排算新实验。支持 [作者关闭理由](REPLACEMENTS.md#代表排除和定点剩余)，不扩审无关附件。

## 第二批另外八项正式回执

主会话，非报告与作者证据编写者。按历史原榜重新定位下列八个 New 的 ID 与题摘，明确日期是 Friday 18 April 公告，不由各 v1 提交日期倒推。以下均已按精确稿复核必要切片，未运行实验。

- **#169 [VLMGuard-R1](https://arxiv.org/html/2504.12661v1#S3.SS3) 2+2+2=6，通过，仅报告。** 仅审防御层职责、正常任务效用、计时和无法授权真实动作的边界。VLGuard-Safe 表中固定各下游模型并非同方向（InternVL 38B 93→94、LLaVA-7B 85→83、Qwen2-VL-72B 97.5→96.5）；另外 4×A100、100 prompts 的设置只测该实验平均响应成本。Ch66 的正常效用/拒绝分别验收足以容纳，不以此认证安全、泛化或尾延迟。
- **#174 [ACoRN](https://arxiv.org/html/2504.12673v1#S5.SS3) 2+2+2=6，通过，仅报告。** Table III T5-Large/NQ 的 0.4966→0.6425 为 PAR，定义是答案字串在压缩中被保留，既非独立证据完整也不是发生率；训练使用按噪声类型构造的人群及代理标签，限制真实误报和多跳外推。Ch76 的检索来源与压缩后状态角色不同，保持既有规则，另记压缩和推理两路成本。
- **#257 [MLRBench](https://arxiv.org/html/2504.12845v1#S4.SS2) 2+2+2=6，通过，仅报告。** Table 1 的 Prompt CoT/Fewshot 最高档 ECW 是 16K；两个 retriever 加同类提示可到 32K，但只在作者选定的模型、七语合成任务、离散步长和参考定义内成立。相对无干扰的降幅和绝对准确率不混；不宣称一题混多语言、宣称长度不可达或线上截断阈值。Ch22 早已拆有效长度、容量和任务。
- **#350 [Conflicting Evidence](https://arxiv.org/html/2504.13079v1#S6.SS2) 2+2+2=6，通过，仅报告。** 真实问题线索多义、支持证据不平衡、外部噪声分别施加。§6.2 中一份支持仍可能对应一个有效答案；原分数要求集合不缺也不多，不能当 recall。§6.3 噪声加大所提法也退，聚合代理和新增调用的证据边界保留。Ch76 不新增默认多 Agent 拓扑或把多数来源判为真。
- **#370 [FreshStack](https://arxiv.org/html/2504.13128v1#S6.SS1) 2+2+2=6，通过，仅报告。** Table 4 和 Fig. 3 的池构造用参考内容，不能旁路线上查询；nugget 未入池不等真正无关。五主题 BM25 加 rerank 均改善，dense 的 Laravel/Angular 有系统性反侧，不能把它说成所有检索器统一的效果。仅保检验难度和判定人口，Ch66 现有分母接口不变。
- **#372 [EBRM](https://arxiv.org/html/2504.13134v1#S4.SS2) 2+2+2=6，通过，仅报告。** 固定 base RM、用中间表征训练外层条件能量函数，推理求分最多 50 步，不能说免训练或免费。RewardBench chat 78.21 对 base 81.01，chat-hard 35.53 对 31.03；不将预测分布宽度当校准置信，或基准分当真实策略收益。Ch31 保偏好、估计与回归各自职责；不采用双用实验输入。
- **#391 [REVERSE](https://arxiv.org/html/2504.13169v1#S4.SS2) 2+2+2=6，通过，仅报告。** 训练偏好 span 不确定提示，解码才对未提交 span 重采样。Table 5 训练后 Cover 53.2、加重采样 51.0，同时 CHAIR 7.2→6.0，说明不能只看幻觉。自评分是同模型判断，不代输入证据；最大尝试和重算另计。Ch44 已有预算和回退分责，不以测得数值作为通用阈。
- **#395 [MIRAS](https://arxiv.org/html/2504.13173v1#S4) 3+2+2=7，通过，已有覆盖。** 分开记忆对象、写入目标、保留约束与在线规则；非线性小批共享前状态是近似而非原逐 token 递推的等价并行。Table 2 760M 的纯架构 Moneta/Yaad/Memora Wiki PPL 21.18/20.99/22.28，不能只摘混合版本收益；对混合 Gated DeltaNet-H2 的 19.88 都不优，p sweep 亦非单调。[Ch22 的 test-time memory](../../../../../books/part-02-model/22-long-context.md#将写入变成学习过程test-time-memory-的目标与生命周期)实际已有 MIRAS 四轴与近似边界，论文局部对照留报告。

另复查 #9 轻量多模态 recipe、#24 常规多路工具和合成、#123 以图路径代理因果验真、#126 领域数据效果、#128 Atari 上的策略探索：分别缺识别出的新机制、受控交互增量、真实因果对照、范围内受控迁移证据或适用于本主线的条件，支持 [原排除](BATCH2.md#实际核对与独立准入名单)。#169 防御只按同模型的正常效用、限制及费用，保持原统计，不审操作；不将五个抽样当全榜验证。

## #373 Ch44 修订段逐字写前通过

主会话 Codex（非本日作者）读回[修订段](BOOKS_PRE_SMC.md#唯一拟段)、[原写前异议](INDEPENDENT_SECOND_B.md#ch44-373-写前回读只待一句精确修改)和 [Ch44 实际前后文](../../../../../books/part-05-inference-system/44-decode.md#L279)。段 SHA-256 `cf1ad262d3d1bc0f7a93caa14e41a914aab396d0001d82a3ceacaf1117827c56`，目标基线 `ae44fc2bdf0e971edee62740fa12f7f178042bdb4d02cf23cc857d690b3fbbc4`。修订明确每段按各自中间目标校正，延后的是约束进入权重而非全部校正；终点前重采样是可选步骤。对应 [v1 §2](https://arxiv.org/html/2504.13139v1#S2) 与 [附录 E.1](https://arxiv.org/html/2504.13139v1#A5.SS1)。有限粒子、Spider 区间重合以及全链费用仍在，不把支持条件外推成准确率或净省保证。仅授权作者在 DISC 段原尾标之后、停止与恢复小节之前原样写一段及相连空行；如该局部因其他改动变化，先停止并报差异。未验实际写后。

## #373 Ch44 实际写后通过

主会话 Codex（非写者）实际顺读 [Ch44 L282](../../../../../books/part-05-inference-system/44-decode.md#L282) 及前后的 L279 与 L286，确认先讲完整候选校正，再讲中间可判约束下的预算重分配，下一节仍交付给服务的停止和恢复权限。实稿单段不含 LF 为 `cf1ad262d3d1bc0f7a93caa14e41a914aab396d0001d82a3ceacaf1117827c56`，与逐字 PRE 相同；前后段分别仍为 `174c9fc0176ef34579842f700b7d515c175353a5d6fb3dcc6db4229b7b8ccbe5`、`554e73c2492912b8171731d4ee1f280b4b691260dc4a5a336572b8005f6f77fe`。全 Books 只一处 `SF-2025-ARXIV-2504-13139`。整章 SHA-256 `f5470b052e2c75c0d6e547577822fa50137a87728ebe57452d965f05fcd9475b`；在内存中仅去掉 L282 和相连空行，即逐字恢复基线 `ae44fc2bdf0e971edee62740fa12f7f178042bdb4d02cf23cc857d690b3fbbc4`。未动磁盘；该章限定 diff 检查通过。可在日报区分此段整合和其它已签处置，不代签整日。
