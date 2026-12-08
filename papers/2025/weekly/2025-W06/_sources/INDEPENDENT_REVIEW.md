# W06 独立复核笔记（写前与研究证据，不是 §6）

2026-12-08（北京）。本复核者不是 W06 作者或 Books 写入者。核对范围为本窗周源、七份已验收 Daily 的复用边界、现有 29 项及下列明示的排除/保留样本；没有重扫日源、使用 Catchup、访问暂停范围或复现问题。除本笔记外不改稿，不签 Books 写后或整周结论。

## 优先反馈：两处 Books PRE

- **`INFER-REQUEST-LIFECYCLE` Ch42：支持窄改，位置正确。** 读 [2.42.0 Release（列 #50054）](https://github.com/ray-project/ray/releases/tag/ray-2.42.0)、[#50054](https://github.com/ray-project/ray/pull/50054)、发版标签的 [`_process_batch`](https://github.com/ray-project/ray/blob/ray-2.42.0/python/ray/serve/batching.py#L288) 和 [`CancelledError` 分支](https://github.com/ray-project/ray/blob/ray-2.42.0/python/ray/serve/_private/replica.py#L1633)。代码先 `wait_for_batch`，随后只过滤检查时已经 cancelled 的 future，全部被滤掉则不调用函数；已涉及批调用时，仅在存在且未完成的 `receive_task` 上按 wrapper 标记分支，批方法不在该取消分支主动终止它。这不是活成员数检查，也不是“最后成员取消后必停”或跨各种 adapter/传输的保证。保护的是共享执行仍可能消费的输入与其它成员的交付权；等待、批、接收和设备回收须分验。放在 [Ch42 迟到副本清理](../../../../../books/part-05-inference-system/42-what-happens-during-inference.md#请求状态机) 与 retry 的 logical call/attempt/execution 段之间；前者补迟到取消，后者讲同 call 的重连，并不重复跨请求共用批。采用 [作者 PRE](./BOOKS_PROPOSALS.md)时将“在批形成时”改为“收齐批次后、调用批函数前”，将“保护的是仍在运行”改为“保留共享执行仍可能需要的输入接收”。只核源码，未运行或复现。
- **`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24：支持窄改，位置正确。** 读 [2502.01441 v1](https://arxiv.org/html/2502.01441v1) §§3–4／式 (4)、(6)–(8)／Figs. 1–2／§5.2 Table 2(a,b,c,d)。TD 是同一数据—噪声对的两个相邻时刻、在线与 stop-grad target 映射的差，不是噪声先验的尾。固定 `c>0` 时，按式 (6) 对残差 `r` 的梯度为 `2r/(2c²+||r||²)`：小残差约线性，大残差梯度范数按 `1/||r||` 衰减；Pseudo-Huber 的梯度范数趋常数，不能写成 Cauchy 更强惩罚极值。§4.1 像素 CIFAR-10 与 latent CelebA-HQ 是不同数据和形状，只能说作者观测粗尾，不能归因给 codec 本身。表 2(a) 首步 `37.15→13.02` 后另加小噪声 diffusion、OT、尺度调度、NsLN；表 2(c) 是最佳配方内换 loss。两者都限 CelebA-HQ 256、1400 epochs、1 NFE 的 FID/recall，非跨 codec、固定总训练 FLOPs 或服务时延保证。式 (8) 的归一常数和相邻文字不一致，不抄竞争损失饱和值；也不要声称稀有结构已被实验确认丢失，只保留可能性。放在 [Ch24 sCM 的离散/切向段](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收) 之后、运动监督前；表述为“保留离散配对的另一分支”，不暗指 Cauchy 是 sCM 的组成部分或外置 teacher 蒸馏的条件。作者 PRE 缺列的 NsLN 宜补作独立组件；只需写损失衰减和局部实验边界，不改前向噪声部分。

## 应退回作者修正

1. **漏入 ÉCLAIR `2502.04223v1`（02-07 北京）：排除理由不成立。** 旧稿日期回执给出 v1 提交 `02-06T17:07:22Z`、下界 `02-07T01:00Z`、登记 `02-07T03:01:13Z`；七份 Daily 未见此 ID。[原文 §3.4/Table 7](https://arxiv.org/html/2502.04223v1#S3.SS4) 用同一来源 PDF 的两种提取结果从头训练 Nemotron-8B（抽取 43.6B 对 55.1B token，因此不能识别读取顺序或等 token 的单一因果）；[§3.5/Table 8 和 §S2](https://arxiv.org/html/2502.04223v1#S3.SS5) 报训练 n-token、消费时可仍只取首 token，以及不验证的多 token 贪心提交；在该 OCR 设置 2 token/step 的 WER 0.13、3/4 token 为 0.15/0.17，原版 0.14，H100 bf16 只计 `generate()`，不是整套 OCR。两条中至少后一条改变提交路径，前一条改变训练入口，不能按“只是抽取器/评测”关闭。建议作为一个家族回 §3–4、至少标准审阅；拟采未经验证的多 token 与已有精确 verifier 对比时，定点加强该边界而不臆称概率等价。先对读 `TRAIN-DATA` Ch27 与 `INFER-SPECULATIVE-DECODING` Ch48 的具体旧论点，不能从本笔记直接宣告 Books 写入。
2. **已知后窗材料不再作外部请求。** `2502.06807` 在 [02-13 Daily 的原始验收来源](../../../02/_sources/daily-20250213/SOURCES.md) 中为官方 02-12 原榜 New 第 8 项，且[实际已验收](../../../02/13/README.md#3-候选与判断)。移到 W06 的窗外说明，不需要再请求日榜。不是把提交日移到别日。
3. **ZebraLogic 的早公开需进入 §4。** [作者 2024-07-27 公开原文](https://huggingface.co/blog/yuchenlin/zebra-logic)已经给 CSP 数据、按规模分难度、榜和采样/greedy 对照；02-04 仅新报告中可查的 Z3 难度、Table 2 oracle／多数表决／RM 对照，不能报成 benchmark、复杂度分层或“随规模变难”的首次公开。现有可保窄切片、至少标准，不需为此动已验收 Daily。
4. **收窄真实比较，不用相同评分覆盖。** Sample, Scrutinize and Scale 的 Verification@k 依赖当次池内有正确答案及额外排除题，集合会随 k 改变；正文的“控制 pass@k”应写成对该条件人口的分析，不是始终用同一题集配平。PyCapsule 是轮次条件人口的**趋势**，存在小样本后轮反弹，不是每个数据集/轮次单调。Latent CT 按上列同数据不闭合收窄。29 行全用 `2+2+2` 未表达实际改变量；例如 openpi 主要是版本/分发增量（可用 `2+2+1`）、PhD 是一个评测人口/停止实验（`2+1+2`）、SynCD 是局部参考图消费（`2+1+2`）、PyCapsule 也是局部评测诊断（`2+1+2`）。这些调整不降低标准审阅义务，也不取消纠错、重要发布或确认缺口的受影响域深入。
5. **源状态漏传。** 29 条每周必查 ID 均在 §2；[机构](./WEEKLY_ORG.md)和[工程](./WEEKLY_PROJECTS.md)记录可见止点，不是全站查全。两处「无」实际丢掉了有界范围：[02-03 Daily](../../../02/03/README.md#2-来源覆盖)的 ERNIE 明说现站不提供逐日历史，[02-08 Daily](../../../02/08/README.md#2-来源覆盖)的 MiniMax 不以现站证明历史全覆盖；两项可保「已检查」但须注明是实际可见主题/具名切片，不虚构 Daily 曾标「受阻」。`SRC-THINKING-MACHINES` 的最早可见研究卡本身不证明机构在目标周未公开，若维持“不适用”应补公开成立日期原件，否则限可见目录。没有新的触发理由时不扫描未触发源。

## 29 个现列家族：逐项最低深度与可采边界

所有日期为北京。对照 §3 与 [具名日期原件和回执](./LEGACY_DATES.md)：21 条 arXiv 逐项对身份/日期，其中 AceCoder、SynCD 依据同期官方原榜代替跨日包络；InferenceGuard 有单列 DOI 回执。另八项分别核机构公告、具名制品或标签。七份 Daily 独立状态已逐一在正文核到：报告 02-03～09 对应 02-02～08，各自 `完成` 且 §6 `通过`。下表是独立复核所用证据及最低投入，不替代作者的 §4，未写验收状态。

| 家族／日 | 所读原件、最低档与具体判断 |
| --- | --- |
| vLLM 0.7.1/0.7.2 · 02-02/06 | **深入**。两标签时间读[工程回执](./WEEKLY_PROJECTS.md)；V0.7.2 tag 的 logits processor 按序列提交线程任务，汇合写回，序列内仍串行；V0.7.1 tag 的 MLA 选择禁 chunked prefill 与 prefix cache。只纳确版相容边界与局部并行，不把发布性能、风险触发或新旧引擎路径互授。 |
| openpi · 02-04 | **标准**。作者 Checkpoints 章分别给 π₀ flow／FAST AR、base 与 DROID/ALOHA demo；后者不授任意机体。旧算法不是此日期新发，未读设备实际运行，保版本物料。 |
| SYNTHETIC-1 · 02-06 | **标准**。作者 GENESYS 与周源回执：异步库、任务/判定与后续轨迹分离；不纳风险任务或推广沙箱保障，不把 task 当实际已验轨迹。 |
| Ray 2.42.0 · 02-05 | **深入**。Release 和确版两个实现见 PRE。另核公开 #49753 说明是旧 transport type hint 的显式接口改写，不由 API 名认定新传输机制或净效率；不需要另开候选。 |
| SGLang post2/post3 · 02-05/08 | **深入**。独立拉三版 PyPI 的首 wheel 及 SHA256 字段，与原包内回执一致；使用已有精确 ZIP 回执核 segmented GEMM、共享 rank/scale，以及工具数组只收声明名与 EAGLE 接口变化。没重新执行或重算全部 wheel，不从版本字符串授安全授权/实速。 |
| Gateway Extension rc.1/v0.1.0 · 02-05/07 | **深入**。日期读发行回执；重读 `0b6b6eb…` 两个 v1alpha1 Go schema，ModelName/TargetModels/权重/PoolRef 不等 selector/endpoint picker，也不接管引擎迭代。不混后来 v1 或生产支持。 |
| VectorQ `03771` · 02-07 | **标准**。§5 的阈值区域、核验采样/不确定性门；§6.2/6.3 限制和未来 error guarantee。不能倒填后版，也不能把再生成并判答成本当一次 ANN。Ch45 原有 entry 与回退分责可承载。 |
| VideoJAM `02492` · 02-05 | **标准**。§3–4/Table 3 同 4B 下去 inner guidance/去光流的分项变化，人工偏好不是动力学真值，跨厂模型对比不是机制单变量或延迟。 |
| UltraIF `04153` · 02-07 | **标准**。§2–4/Fig. 6 检查约束—检查题共同生成及取消 filter 的 SFT 反侧，判定和回答共享来源不能变独立。 |
| Transformers 4.48.3 · 02-07 | **深入**。重读确版 Llama `original_inv_freq.to(device)` 与 Trainer capability 优先，分别是 reset 状态和 loss kwargs producer/consumer，不证模型真的消耗 batch 归一参数。 |
| Inverse Bridge Matching `01362` · 02-04 | **标准**。§§2–3/5–6 已有定位，原文 limitations 明示额外 bridge、teacher、student 反传；无成对 clean target 不等免教师，NFE 不等同质量墙钟。 |
| Latent Consistency `01441` · 02-04 | **深入**。式 (4)/(6) 与 Table 2 见 PRE；诊断数据不配平，不能称 codec 已识别为唯一根因。 |
| ZebraLogic `01100` · 02-04 | **标准**。v1 §5/Table 2 原件与 2024 作者同核基准对读；仅保新 oracle/选择器分离和 Z3 局部实验，勿报原基准新发。 |
| AlignVLM `01341` · 02-04 | **标准**。§3.1/Fig. 2、Table 3：软概率组合确在词嵌入凸包，非离散 token 压缩；语言头、训练与词表计算有成本，文档噪声对照不代表域外信息无损。 |
| PhD Knowledge Not Required `01584` · 02-04 | **标准**。原文 `finish thinking` 段的两个极端 prompts、128K 的短实验，止于“未完成不是已答错”，不推广全流量比例或隐藏停止系统。 |
| Direct Alignment Blur `01237` · 02-04 | **标准**。阶段与 β 比较、Table 2 及 Pareto；3B 的多项分数相近，8B 受测情形中 pairwise 较强，judge、β/学习率搜索和训练人口不许外推。 |
| LongDPO `02095` · 02-05 | **标准**。§3 限本工作内共享前文的 step 比较；Table 3 memory/外部 critique 的参与说明不是 loss 单变量，模型评分不能代事实。仅精确作者/原件，未访问暂停入口。 |
| Sample, Scrutinize and Scale `01839` · 02-05 | **标准**。Figs. 2.2–2.4，固定验证尝试不固定候选生成预算，且按 pool 有正确答案和去部分题的条件样本，见修订建议。 |
| AceCoder `01718` · 02-05 | **标准**。官方原榜回执；§4.5/Table 5 比较普通算法任务 Best-of-16 有无 test filter，不能由代理通过授独立真值或保证训练收益；不检查安全任务/样例。 |
| SynCD `01720` · 02-05 | **标准**。官方原榜回执；Table 4 显示多图 shared attention 与单图 global feature 的不同消费需求，Table 5 不替全域身份验收。 |
| AStar `02339` · 02-05 | **标准**。§3–4/Table 3/4 局部图文搜索：离线提取指导与在线次数分开，在线五轮不含离线与每次候选费用。 |
| AIM `02421` · 02-05 | **标准**。§3/Table 1，通常同共同基座的改前改后；多任务中有退步、系数调优和激活校准不能省去，不由 HV 宣称保全基座。 |
| PyCapsule `02928` · 02-06 | **标准**。§4.2 原式 `S_i/N_i`、Fig. 3 与附录按轮次结果，只采一般程序质量；难题留后与反馈是混杂，局部晚轮回升不是矛盾。 |
| AlphaGeometry2 `03544` · 02-07 | **标准**。2024 官方比赛原文与 v1 §§2,6 辨析；过滤私有辅助点后只共享已证且与原题有关的事实，不能把旧比赛或联合改进全部归到共享。 |
| MAGA `04235` · 02-07 | **标准**。Tables 2/4 和 Fig. 6：真实 FineWeb/Open-Web-Math 与合成 Cosmopedia validation loss 可反向；仍另验下游，不把更多派生 token 当独立样本。 |
| HMA `04296` · 02-07 | **标准**。§4 的动作分支、RTX 4080/Table 1 与 held-out Table 2 分开；异构条件插口、视觉质量、真实控制与安全三项不能互证。 |
| Meta Frontier AI Framework v1.1 · 02-04 | **深入**（治理约束变化）。官网原公告核公开承诺与日期身份；PDF Table 1 只复用[含日期/页码/完整哈希的作者回执](./DAILY_REUSE.md#meta-原件恢复)，本轮独立重取超时，**未复算完整 PDF**。原件为 02-13 捕获的 v1.1；不是发布日逐字相同，也不是实际安全/执行。仅保开发与发布是两个治理动作。 |
| InferenceGuard `01208` · 02-04 | **深入**。v1 abs 原题名、§4 Eq. (9)、定理 1–2/附录 B 限模型成本的 almost-sure 与期望之差；假设 A1–A2 及有限代价最优策略不能授给近似 critic。§5 只查两个 base/judge 的良性评价边界；另与 [v2 §4/5](https://arxiv.org/html/2502.01208v2#S4) 定点对读，采用的 Def. 4.1、A1–A2、Eq. (9)、定理 2 与两底座汇总仍支持同一窄命题，未见该切片的实质修订；不把 02-05 提交当新公告，不读对抗样本。 |
| COCONut-PanCap `02589` · 02-05 | **标准**。§3–4/Table 3 与附录的同 23K 图等量换 caption，对应模型与 mask 来源必须分层；人写、mask 与训练策略不能全归一因素。 |

## 保留与分层排除抽查

- **晚窗、早稿与已处理：** Competitive Programming 已解决如上；以原回执定点复核 On-device Sora 等四项为 02-10，不倒拿旧稿提交日；RandLoRA（02-05 Daily 精确官方早稿）/Satori（02-06 Daily 早期作者站同核心）保留既有不重入。Prime Intellect SYNTHETIC-1 与 PRIME 算法不是同物；后者已有一月核心和代码，不能默认 2 月正文内容全新。只重开可证明新消融的精确差额。
- **外部日期保持隔离：** Constitutional Classifiers 用 [02-04 Daily](../../../02/04/README.md#5-缺口与下一步)的明确字段：作者标日、关联快照、arXiv v1 的日期包络和 ID 月份冲突不是一件事；不采防护结论或攻防细节。BFP 的窄精度 v1 绑定原提交/登记但跨窗，标题排期不给全文时间。Analytic-Precond 的 ICLR 正式稿不证明原匿名稿可见时限；原帖已有 challenge，未重访/绕过。日榜缺页、细分 Replacement 缺口及授权暂停分开保留。
- **普通排除样本（六项）：** Mistral Le Chat 对读[主公告](https://mistral.ai/news/all-new-le-chat/)和[Cerebras 的同一部署原文](https://www.cerebras.ai/blog/mistral-le-chat)，可证明后端合作但仍无同质量/配置，排除速度机制；MakeAnything 涵盖 21 种教程任务，不写成“仅单域”，非对称适配和多步输出是实作，但未见独立证明普遍设计变化；LayerTracer 的 raster→vector 与 CAD-Editor 的定位→填充只保局部工作流事实，不推通用编辑接口；TwinMarket 仍是金融模拟外推。TensorRT-LLM 查看既有 stub/发行仓回执，只能证明有包标识，不授实际 wheel 的同窗日期与机制；若要改变处置只需构建身份/变更说明，不下载运行旧二进制。未抽查全部旧稿排除项，不以此签全量召回。
