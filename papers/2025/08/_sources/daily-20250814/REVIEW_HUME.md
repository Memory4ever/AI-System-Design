# 08-14 Hume 独立标准证据与 Books 判断

执行：2026-11-23 16:27 +08:00。非本日报／书稿作者；只核 2025-08-13 BJT。复用 [独立准入](ENTRY_HUME.md)，直接按 [实报 §4](../../14/README.md#4-证据与知识整合) 定点核精确 v1，不复跑历史公告或机构入口。M3 Agent、OpenAI PDF、日频机构与后批留主会话。

## 第一批：前三个系统案例与 Tokenization

| 材料 | 独立核验与实际 owner |
| --- | --- |
| **Adapter Caching：标准通过、已有覆盖。** | [v1 §§IV–VII/Table I](https://arxiv.org/html/2508.08343v1#S7)：单节点、adapter 已预置 CPU；作者把吞吐低于 token 到达标尺的 90% 定义为 starvation，不是逐租户等待上限。ShareGPT 长度与不同 rank、到达率、8–384 slots 的回放里，Full/Mean 两版本 × 两模型的吞吐 SMAPE 2.25–5.08%，TTFT 17.44–18.95%；右侧放置误差是另一组验证，不能由吞吐拟合代尾延迟或最优保障。实际 [Ch56 在线校准及紧邻放置段](../../../../../books/part-05-inference-system/56-inference-scheduling.md#calibration-是在线-routing-state) 已有 resident set、cold penalty 和 profile 后的 rank 负载/放置/SLO 分账；本篇是单节点量化反例，无新增写入。 |
| **Packing-Prefetch：标准通过、已有覆盖。** | [v1 Table I/Fig. 5](https://arxiv.org/html/2508.08457v1#S5) 的 Timeloop TPUv6e-like、Llama3.1-8B FP16 将预取放进另一请求 prefill 剩余带宽，用额外 512 MB 片上容量（基线 80 MB）。2048 prefill／128K KV 时相对串行 8.06× decode、packing-only 1.41×；1.83× packed-stage 总时延比在 512／16K，并非同一测量。在较短 prefill 和更长 KV 下窗口耗尽，不能据模拟签实际芯片或线上 SLO。实读 [Ch54 扩展层级](../../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级) 已同时约束带宽、可重叠窗口与实际目标缓冲；保为实例。 |
| **Apple Silicon Profiling：标准通过、已有覆盖。** | [v1 §§3–5/Figs. 12–18](https://arxiv.org/html/2508.08531v1#S5)：llama.cpp 的实机测量与 M2 Ultra/Llama 70B 的单块剖析分开，Figs. 13–14 的 14 方案是 profile 子集。§5.5 正文明确 IQ1_M shader wait 26.29%、IQ3_S 19.24%；该处小标题问法与正文方向相反，取正文的具体格式比较，不推位宽单因素、所有 Metal/MLX 或性价比。实读 [Ch44 端侧测量](../../../../../books/part-05-inference-system/44-decode.md#端侧-decode-的测量边界) 与端侧融合邻段，格式消费者、tile、解包与整路径验收已齐。 |
| **Rich Morphology Tokenization：标准通过、已有覆盖。** | [精确 v1 PDF §§3–4/Table 3](https://arxiv.org/pdf/2508.08424v1#page=4) 为 Telugu/Hindi/English 的 BERT encoder-only 设置（8.5M 不含 embedding、分别预训练后监督适配）；Telugu 8192 的 BPE／Morfessor+BPE／Unigram 总体 66.40／68.16／73.32，相似性 63.28／63.39／62.22，后者不是各项都优。形态对齐相关性及压缩内指标不能替下游任务，训练预算不等本结果可外推到生成模型。实读 [Ch11 多语言段](../../../../../books/part-02-model/11-tokenizer.md#多语言中的隐藏不公平) 的 language×domain 切片和 held-out quality 门；现处置成立。 |

第一批已独核实际 §4 命题。后三个待定 owner 与 Steerable Pluralism 另批记录；不写日报／书稿。

## 第二批：两条 Decode/KV 机制与两项偏好证据

### ASPD：标准证据成立，§4 需更正位置表述

- [精确 v1 §§3.2–3.3、4.1、Table 1](https://arxiv.org/html/2508.08895v1#S3.SS2) 支持受训的分叉、分支内逐 token 串行及等分支完成后主序列继续。质量对照是两臂使用相同训练配置、序列臂去掉并行标记后的模型，由 Qwen3-235B-A22B 判公开基准；Vicuna 的 V-Seq/V-ASPD 7.70/7.74 是均分，Generic 9.20/8.80；Q-Seq/Q-ASPD 9.11/9.03。这里没有旧目标分布的验证机制，不能将作者 TPS 当同分布、线上尾延迟或不必付训练/控制/合流开销的证据。
- **最小修正：** §4 的「隔离私有位置与可见域」换成「分支共享主前缀、彼此不可见；同一生成时刻可共享位置 ID，合流后主序列按完整展开的顺序继续」。逻辑分支身份不同不意味位置编码互斥。[§4.5.3 Table 8](https://arxiv.org/html/2508.08895v1#S4.SS5.SSS3) 提供直接反侧：相同时间位置共享下，Same-Seq `7.64 / 104.21 TPS`，按序重排并重新 Prefill 的 Same-Re `7.29 / 95.24 TPS`；是该比较，不是所有 join 策略都可免费。
- **Ch44 是唯一窄差额，可进 PRE 比较，不是既有覆盖。** 实读 [为什么不能并行写出未来 Token](../../../../../books/part-05-inference-system/44-decode.md#为什么不能并行写出未来-token) 的原分解及 [Decode-only 分支](../../../../../books/part-05-inference-system/44-decode.md#decode-only-compute-branch-仍必须尊重单一-kv-owner)：已有 exact 逐 token 依赖、模型深度分支和单状态所有权，还没有「改变同一答案的可见依赖图而保各分支内因果，再以兼容的位置约定合流复用 KV」。可在原精确串行论证之后用一段限定变体说明（不改掉原条件），只写适配、可见性、位置与合流合约和成本；不迁到 Ch48，不改成可接受结论/目标采样的验证器。分支不独立、质量或净收益未过门，保串行。

### RetroAttention：标准证据成立，§4 需更正流量口径

- [精确 v1 §§3.3–3.5、§4/Figs. 5–6、App A/D](https://arxiv.org/html/2508.09001v1#S3.SS3)：已取回页的去重补算，利用短窗 output cache 修订过去位置的 attention 中间输出，再重投影覆盖后层旧 KV；不修改已发 token。App A 明说合并的各份输出用的是不同时间的 Q 表示，只近似同一 Q 的合并，不能从页去重推原位置精确恢复。Fig. 6 / App D 用 A100 80GB、batch 8、相对检索预算 0.15、1024 decode steps 平均；相对 Quest，`w=2` 额外 <1 ms/token，`w=8` 约 2 ms。Table 2 的 GPQA-D 为 33.6 对 33.6，非所有任务提高。
- **最小修正：** 将「新增读取开销」改为「相同相对 KV 取页预算下，相对 Quest 报告的额外内存流量：CSQA 3.0%、MMLU 1.6%、GSM8K 2.0%（各任务平均）」。勿取成纯读流量、额外显存、吞吐或尾延迟。可另补上一句 Fig. 6 的配置，勿将质量切片等同于时延基准。
- **Ch45 是唯一窄差额，可进 PRE 比较，不是既有覆盖。** 实读 [读、保留与淘汰的分责](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么) 和 [受控状态干预](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从只读复用到受控状态干预)。现文已有 sparse read 不等 eviction、状态干预是新 revision、代理替换/回退重算；尚未覆盖「使用后续 query 已支付的取页去修订短窗内旧近似并向后层写回，为将来续写换质量」，不是当前步漏页回补、输出回滚或跨请求缓存修复。若授权，仅在 sparse read 分责后作为一段明确的状态变体；绑定页去重与窗口/层/位置，必须计 output cache、补算和写回。保普通稀疏／FullKV 退路，不授因果等价、早已发文本被改正、低显存或生产延迟保证。

### 两项偏好审阅

- **Beyond Ordinal Preferences：标准通过，Ch31 已有覆盖。** [精确 v1 §4 Theorem 4.1/App A、§5.1–5.2](https://arxiv.org/html/2508.08486v1#S4)：只观测题内顺序且存在跨题折中时，两个效用体系可给同一序数数据、却选不同可行模型；这是没有一条规则对所有可行集和偏好都保证最优，不是每个集合都无解，也不排斥另加已校准的频率模型、可分目标或强度测量。五位标注者共对逾 25,000 个题/回答对给申报支付意愿，耗时是主观报告；留出 MSE 是拟合该代理，不能升级为跨人的真效用或发布资格。实读 [Ch31「输入证据、长背景与可更换的评分资产」](../../../../../books/part-04-training-system/31-rlhf.md#输入证据长背景与可更换的评分资产) 下以「即使每道题的偏好次序都可靠」起的段及两段强度邻文：已经直接给出同题名次不变、跨题效用差改变、共享最优选择可反转，并保留评分锚与评估退路。数学长期判断记已有覆盖，WTP/cDPO 的局部协议只保报告。不取高风险示例或操作。
- **Steerable Pluralism：标准通过，维持仅报告。** [精确 v1 §§4.1、5.1、5.3 Tables 1–2、App E/Table 9](https://arxiv.org/html/2508.08509v1#S4.SS1)：先对同组候选逐属性相对评分，再对照声明的目标向量选择；最近构造标签是评价口径，同距排除，不是实际用户效用。Table 1 为贪心下全目标的三种 regression 对照；Table 2 是采样目标集合上的贪心直接提示对照，MIC/Llama3B 从 50.1 到 49.4，不宣称显著普遍退步。Table 9 单 RTX A6000、全属性、同 Llama3B/贪心的 MIC `131.0s` 对直接提示 `8.2s` 是分项调用和结构化输出一并支付的运行时间，不与不同 population 的准确率拼成统一成本收益。没有核临床或行为部署；不重试先前出版社拒绝。

本组八项结束：六项标准证据无正文修复，ASPD、RetroAttention 两项的机制和主要对照成立，只待作者同步上述两处原文表述。本席未授书稿写入、非 PRE/POST，不签来源覆盖、DAY 或 FINAL。仅写本回执；混元全渠道零请求，未用 Catchup，未绕平台限制。

## 同日尾批准入与撤回（2026-11-23 16:46 +08:00）

按 [作者尾批](SOURCES_AND_TAIL.md#撤回与精确尾批) 独立复核 2025-08-13 BJT。复用同一 [完整官方 CS 回放](arxiv-cs-20250813-official.html)，重算 SHA-256 `89b70e160e85abc5792091cf290c6516f4eaec407973e9b496ca5c0da4e00356`，415 New／50 Cross／270 Replacement。只解析具名位置、完整题摘与必要原文；不复跑先前八项或其余榜单。以下准入不是最终分数、标准审阅完成或 Books 采用。

### New：七项按限定通过

| New／精确版本 | 具名贡献与后续止点 |
| --- | --- |
| #21 [MinionsLLM v1](https://arxiv.org/html/2508.08283v1#S5) | `AGENT-WORKFLOW`：语法/允许动作只约束候选合法，环境反馈另给学习数据增加任务相关性。Fig. 2、§§5.1–5.2 将两个数据生成路径、合法率及模拟任务效果分开；较难任务仍有子指标未达，不能把有效树或未用非法原语当任务完成或真实执行资格。只采良性仿真验收，不取控制操作。 |
| #90 [Margin-Sigmoid / APO-hinge-zero v1](https://arxiv.org/html/2508.08466v1#S3.SS2) | `TRAIN-DPO`：Eq. 11 给 chosen/rejected **各自**独立 hinge 阈值，可以只剩一侧梯度；§5.2 的「整对差值过阈就两侧都停」不能替代该式，也未验证长度分桶活跃率。Table 1 的受测 APO→APO-hinge-zero 有 +2.00／+1.39 个百分点（原始／长度控制）；Margin-Sigmoid 的两项反低于 Instruct。保不同目标的受测反侧，不替作者证明长度偏置成因。 |
| #153 [DocThinker v1](https://arxiv.org/html/2508.08589v1#S4.SS2) | `MULTIMODAL-REPRESENTATION`：最终答案、证据区域 IoU、问题改写等监督对象分开。Table 3 在同一图像分辨率和数据切片分别去 RoI IoU 和改写项，影响分布不同，不是只换提示语。须核人工/数据集框、任务与持出身份；框对齐或答案正确都不证明模型确实以该框为因果证据，不延伸到医疗或金融用途。 |
| #169 [Dynamic Rank Adjustment v1](https://arxiv.org/html/2508.08625v1#S4.SS3) | `TRAIN-LORA` 仅限可移用的训练空间取舍：在固定低秩之外给受控全秩区间，再回低秩，不是保持冻结基座只调 adapter 宽度。§5 Table 4 至少有 DeBERTaV3-base/GLUE 同任务对照；该低噪微调把全秩阶段置于开头，而非照搬从头训练日程；Comp 0.115 对 AdaLoRA 0.017，不能把接近全量效果说成保低秩费用，也不签大模型规模通则。 |
| #175 [Classifier LM / AdaPT v1](https://arxiv.org/html/2508.08635v1#S3) | `TRAIN-LORA` 的稀疏更新与输入资产分责：扩任务词表并训练新增 embedding，同步更新被选中的原参数；不是加侧路 adapter，也绝不是「没有新增 token 或参数」。§4.2/Fig. 3 切换新增 token 的消融，部分任务差异不显著；§4.3/Fig. 4 比纯微调仍有小幅推理开销。保 tokenizer、embedding 和参数选择三者的对照，不推冻结比例等于净省。 |
| #293 [Reasoning/Code 分工 v1](https://arxiv.org/html/2508.08882v1#S5) | `AGENT-WORKFLOW`：只收数学任务的角色接口和结构反证。§3 的一体 code 模式在作者的过程代理上有退步，critic 路径评价不是独立真值，且该节装置说明与结果段分别写 Qwen2.5-3B／7B。§5 明说结果只到双角色 imitation，**完整 RL 仍进行中**；不能照摘要写 RL 已验证，亦不签匹配预算或认知负荷因果。只看输出正确性与职责，不取执行样例、操作或复现。 |
| #346 [MSQ v1](https://arxiv.org/html/2508.08991v1#S5) | `MULTIMODAL-REPRESENTATION`，只收时空分尺度的表达粒度、组合与共享解码的共性机制。§§5.1–5.2/Table 1/MotionFix 和 App C.4 支持重建及编辑是不同验收，尺度加多后部分高层指标趋饱和；不从可编辑实例推同 token/码率预算优越、物理执行或身份复现，不开项目演示。 |

### 单独处置：#133 与 Cross #454

- **New #133 SSPO：不重计当窗新贡献。** 先实读 [ACL 同题官方条目](https://aclanthology.org/2025.acl-long.227/)；[08-08 ACL Anthology 固定公开仓 revision](https://github.com/acl-org/acl-anthology/commit/c1dcfc7df0dbadeb93822ded08eb8c4a36882e7f) 下的 [2025.acl.xml / long.227](https://raw.githubusercontent.com/acl-org/acl-anthology/c1dcfc7df0dbadeb93822ded08eb8c4a36882e7f/data/xml/2025.acl.xml) 实含同作者、DOI、摘要与 PDF 对象引用；出版方 PDF HEAD HTTP 200，当前 Last-Modified 为 `2025-07-14 11:33:21Z`，只作旁证，不当精确首公开。定点对读 [出版版 App C.3](https://aclanthology.org/2025.acl-long.227.pdf#page=19) 与 [arXiv v1 App C.3](https://arxiv.org/html/2508.08550v1#A3.SS3)：同一前缀下的逐段偏好比较是同一机制，未见需另计的当窗差额。早的是可定界的同核心公开记录，不用会期、版权时间或 DOI 月份造首次公开日。不取音色复制、仿真、音频样本或其实现。
- **Cross #454（栏内 #39）[2508.08890v1](https://arxiv.org/abs/2508.08890v1)：不收。** 官方题摘说明这是强瞬态噪声下补缺失语音的专用恢复流程；有本领域的语音/音素约束及有无转写对照，不是没有方法，但未提供可移用的通用基础声学表示、生成接口或系统权衡。止于题摘与分类，不作全球首公开日判断，不打开音频、方法或演示。

### 两条本窗资格撤回

- **Replacement #622（栏内 #157），[2507.17659v2](https://arxiv.org/abs/2507.17659v2)。** 本日公告与精确 v2 官方 `withdrawn`（08-12 13:51:37Z 提交）相合。作者记系统性数据遗漏使 Table 2 和中心结论不成立。只记该资格事实，不取故障脚本、失效结果或旧版。v2 事件归 08-13 BJT；版本历史另列 v3，不把次日报替换混成本次状态。
- **Replacement #632（栏内 #167），DynaSwarm 2507.23261v2。** 精确带版本入口本轮 Cache miss；实读 [官方家族事件页，当前明确为 v2](https://arxiv.org/abs/2507.23261)，submission history 明列 08-12 02:11:51Z 的 `v2 (withdrawn)`、状态横幅及 `content error`，与本日公告一致。不声称带版本 URL 已重取成功，不推断错误机制或读 v1/实现。两条均不入候选、不评分、不用于 Books。

停在本组 7 项限定准入、1 项同核心不重计、1 项范围排除及 2 项资格撤回。未做机构或日级收口，未修改作者文件。混元零请求、无 Catchup、不绕拒绝、不取风险操作。

## 两段 Books 独立 PRE（2026-11-23 16:54 +08:00）

只核 [实际两段拟文](BOOKS_PRE_20261123.md) 与实际书稿邻接。定点回读 [日报 §4](../../14/README.md#4-证据与知识整合)：ASPD 已写分支可见域隔离和同刻可共享位置 ID；RetroAttention 已改为同相对取页预算下相对 Quest 的额外内存流量，并加 Fig. 6 的试验条件，两处原问题均闭合。[§3](../../14/README.md#3-候选与判断) 的 Beyond Ordinal 已落 `TRAIN-RLHF` 章内锚点，实对到 [Ch31 跨题折中现文](../../../../../books/part-04-training-system/31-rlhf.md#输入证据长背景与可更换的评分资产)，不提新段。

### ASPD Ch44：窄 PRE 通过

- 实读 [Ch44 正常自回归论证](../../../../../books/part-05-inference-system/44-decode.md#为什么不能并行写出未来-token) 的最后一句「这不是 GPU 不够强，而是计算图中存在真实 data dependency。」与下一节「一次 Decode Step」开头。就在两者之间插这一段；不改原概率分解、标准单步例子，也不传播至 Ch48。这个插入点先保任意未来位置不可 exact 并行，再说明改变的是可见依赖图，不是优化同一分布。
- [精确 v1 §§3.2–3.3、§4.5.3 Table 8](https://arxiv.org/html/2508.08895v1#S3.SS3) 支持分支内仍自回归、共享主前缀但彼此不可见、同一并行时刻共享位置 ID；等本轮分支都完成后，主序列用展开顺序的实际下一位置续写。转写时宜将「相互独立」限定为「共享前缀后可分成无需互读的分支」；把重算费用限定为需要重排或回退时，不能暗示 Same-Seq 常态必须重算，也不能承诺任意布局无重算。保适配、批状态、合流等待和串行退路；不授同分布、无损或线上收益。

### RetroAttention Ch45：按两处措辞收紧通过

- 实读 [Ch45「读取、保留与淘汰」](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么) 的三动作表、紧邻的「前者的选择结果不能冒充后者的未来效用真值」和下一段 Write-Gated KV。只在该分责段末、以「在这三种动作之前」起的写入准入段前加一段。定位为稀疏读下的旧状态近似补偿，不立第四种页保留政策，不改写入准入、延迟压缩或淘汰的现有论证。
- 对读 [精确 v1 §§3.3–3.4 及 App A](https://arxiv.org/html/2508.09001v1#S3.SS3)。开头宜写「稀疏读未选中的 KV 页仍可保留；可以为最近若干步保存近似 attention 输出，不要求当步补回所有未读页」，避免暗示本步能先判哪页被错误漏读。把「各份结果来自不同时间的 Query 表示」明确成「同一历史位置的 Query 会随跨层重投影更新；合并来自不同更新时刻的部分结果只是近似」。不是拿新位置的 Query 替旧位置，也不补认证全部因果 mask。保只更新同请求供以后读的后层状态、不回滚已发文本、不作为跨请求原始状态、各项费用与常规稀疏或 FullKV 退路。

PRE 仅限以上每个实际位置的一段与对应出处记录，可由主会话据此协调作者写入；上述短词在转写时落实即可，不需整段重提。未改日报、Books 或拟稿，未签写后、日级或来源覆盖。其它材料不重开。

## 两段 Books 实际独立 POST：通过（2026-11-23 17:00 +08:00）

只读实际两段及直接邻接，对照 [修订后的两段拟文](BOOKS_PRE_20261123.md) 和 [独立 PRE](#两段-books-独立-pre2026-11-23-1654-0800)，未重审论文原源。

- **ASPD／`INFER-DECODE`：POST 通过。** [Ch44](../../../../../books/part-05-inference-system/44-decode.md#为什么不能并行写出未来-token) 实际段与修订拟文逐字相同。置于原自回归依赖论证之后、「一次 Decode Step」之前。条件明确为共享前缀后无需互读，仍保每分支内逐 token、分支可见域分离与位置 ID 可重合；需要重排或回退才计重算。原标准路径保持，未把替代依赖图说成同分布或无损；`SF-2025-ARXIV-2508-08895` 唯一且与精确 v1 链接相邻。
- **RetroAttention／`INFER-KV-CACHE`：POST 通过。** [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么) 实际段与修订拟文逐字相同。置于读、保留、淘汰分责之后、Write-Gated KV 段之前；未选页仍可留存，同一历史位置的 Query 随重投影更新，合并只是近似。未改已发文本或保留/淘汰规则；`SF-2025-ARXIV-2508-09001` 唯一且与精确 v1 链接相邻。
- **共享章点检。** 两章各只有一个工作树相对现有索引的未暂存增量，各为四行插入，无删除。把实际段、空行和该 marker 移出比较后，两个文件各自与索引逐字节一致；本次未动同章其它位置、旧来源标记或既有暂存改动。不声称复核了其它日期本身，也不改它们。

两段可同步为整合且独立 POST 通过。这不是 DAY／FINAL，不接管七项在办的作者必要域，也未改日报、书、拟稿、索引或 State。

## 尾批七项独立标准证据与 Books 判断（2026-11-23 17:14 +08:00）

对照实际 [日报 §3](../../14/README.md#3-候选与判断)、[§4](../../14/README.md#4-证据与知识整合) 与公告已定位的七项精确 v1 必要段。七项采用范围和 5 分维持；下列应修之处以实际日报读回才闭合。首八项及两段实际 POST 不重做。

- **#21 MinionsLLM｜Ch81 已覆盖；修正实验归因。** [v1 §3.4 的 A、B 与 Metrics-Based Dataset Filtering、§§4–5/Tables 2–3](https://arxiv.org/html/2508.08283v1#S3.SS4)：A 随机填入类型匹配的可用动作，B 由 LLM 按固定树结构提出场景化填充并验结构。指标筛选另述为树填充后的环境校验，原文没有将它确认为 B 独享的隔离对照。§3 改为“区分结构/动作校验和环境指标筛选”；§4 改为“两路都从受约束的树开始，A 随机填充，B 由 LLM 提案并验结构；填充后另可按模拟环境指标筛样，本实验限最小有意义指标，不把 B−A 归因于独立的模拟筛选”。三档均值 39.5/85.2/92.6% 与 Clean、Maintain 的末段指标为零属实。[Ch81 实际段](../../../../../books/part-07-agent/81-workflow.md#synthetic-environment-必须先证明可执行再用于训练)已区分结构、语义、可行性与真实 canary，无新段。
- **#90 APO-hinge-zero｜标准证据成立；Ch34 有可定位的窄差额。** [v1 §3.2 Eq. 9–12、§4.1/Table 1、§5.2](https://arxiv.org/html/2508.08466v1#S3.SS2)；§4 的表定位改为“§§3.2、4.1/Table 1、5.1–5.2”。同 Qwen2.5-0.5B-Instruct、805 题 AlpacaEval 1.0、同评价器设置，APO 34.02/15.68 → hinge 36.02/17.07，两个差分别 +2.00/+1.39 pp；Margin-Sigmoid 31.11/13.91 比 Instruct 32.92/16.39 都低，保留这个反侧。Eq. 11 两侧分开；§5.2 写的整对 margin 已够就零梯度不能用于它，也未测长度分桶的两侧激活率。Eq. 10、11 与 §5.2 的 `beta` 记法不一致，不抄尺度或具体阈值，不能把 LC 自动评价当去除长度因果或真实人偏好。
- **#153 DocThinker｜Ch23 已覆盖，通过。** [v1 奖励定义及主文 §4.2/Table 3](https://arxiv.org/html/2508.08589v1#S4.SS2)用 7B、1536²、4data4k 同组消融：InfoQA 0.689/0.637/0.658，TextVQA 0.827/0.803/0.772，顺序为全量/去区域 IoU/去改写。不同奖励可分别去除，不等相互统计独立；改写奖励受正确答门控。报告没有把辅助项写作答案实际使用区域的因果证据，[Ch23 实际段](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#辅助几何监督不替代任务使用证据)已覆盖，不提新段。
- **#169 Dynamic Rank Adjustment｜仅报告，通过；建议把 `Comp.` 写全。** [v1 §§3–5、§5.1/Table 4](https://arxiv.org/html/2508.08625v1#S5.SS1)明定 `Comp.` 为训练期间可训练参数的平均比例；0.115/0.017 与平均得分 0.8714/0.8564 对应 Dynamic Rank (SVD)/AdaLoRA，不能换算 FLOPs 或 GPU 加速。DeBERTaV3-base/8 个 GLUE 任务的全秩时段在微调开头，不推广到从头训练时机，也不等只扩 frozen base 上的 adapter。保持仅报告，无大生成模型同条件证据。
- **#175 AdaPT｜仅报告；给计时补实际配置。** [v1 §§3–4/Figs. 3–4](https://arxiv.org/html/2508.08635v1#S4)实写新 token ID、对应 embedding 与预训练参数稀疏选择，不能采用文中无新增参数的笼统描述；Fig. 3 有/无新词项对照不保证各方法及任务同增。§4 的 0.96/0.97 分钟出自 Fig. 4 邻接正文；最小补“BERT-large、单 A100、batch 5、5,000 样本，作者对五个分类数据集平均”，保它是其推理计时，不是训练时间、LLM 生成或线上 E2E。处置不变。
- **#293 Reasoning/Code 分工｜仅报告，通过。** [v1 §3 与 §§4–5](https://arxiv.org/html/2508.08882v1#S3)实验装置写 Qwen2.5-3B，难度分层结果文字写 Qwen2.5-7B；不要做匹配模型归因。§5 对模仿学习的双角色改善是作者定性报告，正文未给足配对数字及同预算对照，不能把自动过程指标当独立真值，完整 RL 尚未完成。保有限数学输出/接口假设，不采代码段、执行流程或复现。§4 在“双角色模仿学习”前补“定性报告”即可，去留不变。
- **#346 MSQ｜仅报告，通过。** [v1 §4.1、§§5.1–5.2/Tables 1–2、App C.4](https://arxiv.org/html/2508.08991v1#S5)：多尺度残差编码，经共享解码路径；同 MotionFix、同有 source input，target R@1 为 68.18/62.90，另有独立的 source retrieval 列；都不是逐部位保真或等码率效果。App C.4 只显示本配置部分高层指标约四尺度后趋饱和；原作者还指出更多 token 会增第二阶段推理成本。§4 可把“多套编码”收紧为“多尺度量化、额外 token 与第二阶段预测成本”，不推任意任务、物理执行或身份复现。

### APO 的 Ch34 差额与下一许可

实读 [Ch34「相对 Margin、输出锚与两侧更新不是同一件事」](../../../../../books/part-04-training-system/34-dpo.md#相对-margin输出锚与两侧更新不是同一件事) 开头及 margin、RC 和 HyPO 邻段。已有自适应整对间隔、单独重权梯度、截断负 reference margin；都未写固定 reference 上的两个 score 各到阈值才停对应的直接压力。比较用同一个整对 margin 即可辨别：在已吸收比例的 score 坐标中，以 1 为两侧目标幅度，`(3, 0)` 和 `(1.5, -1.5)` 的差都为 3；前一对 rejected 项仍施加直接压力，后一对两项都已经停止。不等实际共享参数中两侧概率互不影响。这一对照改变的是如何读训练停更及诊断分布，不只是换损失名字。

建议主会话将 §3 的“暂缓：比较”转为已定位窄差额、待实写审查，按合同只加深本命题；可在该小节引言之后、输出锚例子之前提一段拟文，保整对对照、按侧活跃率/似然/行为回归、reference 和调参成本，以及失败时退普通 DPO 或已有目标。不要传播到 Ch31 或新增章，更不要机械移植原 `beta`。若此次不排书稿可在日报明示仅报告并记录未实写，不称已覆盖；本回执不是正式 PRE、POST 或整合，也未获写权。

## 08-14 机构外缺：独立停止条件

核 [日报 §2](../../14/README.md#2-来源覆盖) 与 [实查切片](SOURCES_AND_TAIL.md#已实查的日期切片)，只补已有具体缺口。所述正常公开入口未取得更完整的日期流；保留各部分状态，不改成全源零命中或完整覆盖。

- **Anthropic：** 当窗 08-13 21:34 BJT 的 [Research 原响应](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/anthropic-20250813-window.html.gz) 解压 284,133 bytes；另正常取得 [08-14 11:22 BJT 的窗后同入口回放](https://web.archive.org/web/20250814032211id_/https://www.anthropic.com/research)（HTTP 200，HTML 284,133 bytes）。两份读得站点 HTML，但均无可用的日期卡片/条目链接、`time` 或 `2025-08-13` 文字，窗后也不是内容发布日期。停在目录壳；仅实际日期化 Research 流或当日具名原件可重开，不再猜时间戳。
- **Google：** [八月 Research Blog 原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/google-research-aug.html)的 08-12/14 只夹博客；[DeepMind Publications p2](https://deepmind.google/research/publications/page/2/)自称选录，可见 09-03 与 08-08 跨日但不是全量；[Google Pubs](https://research.google/pubs/)是现行入口，[DeepMind News p6](https://deepmind.google/blog/page/6/)所见八月条目只给月份。停在已夹博客及论文选录，不能签学术源全覆盖；只有日期化正式目录或具名 08-13 技术原件可重开。
- **Meta：** [Engineering AI Research p1](https://engineering.fb.com/category/ai-research/)与 [已存 p2](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/ai-meta-engineering.html)只支持工程分类可见切片，p2 的历史带日段包括 08-04 与 07-16。作者对 FAIR 定点只能定位到 2026-10-06 非窗内档，未把它作 2025 正证，也没有再试。保持 FAIR 缺片，精确当日目录或具名发布才值得重开。
- **Z.ai 与 MiniMax：** [Z.ai Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/zai-research.html)/[版本说明](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/zai-release.html)未给历史 08-13 目录，08-11 GLM-4.5V 是窗外边界；[MiniMax 正常 News p6](minimax-news-en-p6.json)的原 UTC 换为 BJT 后是 08-22、08-11、08-05，已夹住 News 日窗，[Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/minimax-research.html)/[Agent Tech](../../../07/_sources/daily-20250719/minimax-agent-tech.html)仍无该日技术序列。不扫更老 News，也不让它替技术流；具名发布或可定日的正式技术流才重开。
- **不要重开：** [OpenAI 与 Seed 两条时间冲突](SOURCES_AND_TAIL.md#两条具名时间冲突)依现有证据继续隔离：前者等具日期旧稿或正式改动表，后者等可定时的公开早期同核心正文；不由 PDF 日期标签、上传提交或次日公告回填。本轮未重查它们或重试 403。混元零请求，维持用户停查；不使用 Catchup。

本节是具名外缺的有界停止回执，不签整日、全部原类、普通待办或其它日报。仅更新本独立文件。

## 第二次具名补漏 A：五个 New 的独立准入

先回读上节七篇必要域回执和 [日报 §3／§4](../../14/README.md#3-候选与判断)：七篇独立记录已保存；回读时 #21 的筛选归因、#90 表定位、#175 台架条件和 #293 定性限定尚未由作者同步，不重读这些原文、不把修复写成闭合。以下只核 [本次具名范围](SOURCES_AND_TAIL.md#第二次具名补漏)；按 [官方 CS 当日报](arxiv-cs-20250813-official.html)逐个记录核到 New 栏、报告窗 08-13 BJT 和 exact-v1，提交日不替公告日。五项均可入，但这里只签准入，不签标准审阅、评分或 Books 写入。

| New／来源定位 | 可进入的选择，以及不采用的结论 |
| --- | --- |
| #384 [READER，v1 §§4.3–4.5、Table 3](https://arxiv.org/html/2508.09072v1#S4.SS5) | **准入。** 草拟不只依赖已训练 drafter：从已有文本检索提案并入树，由 target 核验。更深的成功路径能增加接受长度，却造成 batch 内不同序列的 KV padding 与搬运；重排本身也要付费。Table 3 的速度相对自回归，温度 0、每测试集跑一次，必须绑定 base/drafter、batch 和负载，不能把绝对倍率、RAG headline 或所有采样模式的等价当结论。后续核 Ch48 实际 owner 是否已有这一对照，不因 owner 可能覆盖而拒绝准入。 |
| #232 [SARM，v1 方法节、Table 2](https://arxiv.org/html/2508.08746v1) | **仅序列诊断准入。** 奖励头既要给分也要能检查信号，可在序列表示上做稀疏读出，而非假定逐 token 特征能代表序列判断。4+0.2B 的随机线性层、token 级预训练、序列级版本 Overall 为 68.4／71.5／73.6；Safety 子项后两者反为 92.9／91.3，整体不等逐项改善。结果支持该模型/人口的分数和读出诊断，不证明特征忠实、完整或更安全；不取操纵、干预方向、运行步骤或样例。 |
| #179 [AME，v1 §§3.2–3.3、Table 4](https://arxiv.org/html/2508.08644v1#S3.SS2) | **准入。** 少数据视觉分类蒸馏中，保 teacher/student 的蒸馏约束，再对两路投影后重组的共享表示做熵约束；不能把未对齐表示直接低熵当作类别可分。Table 4 比的是可学习 projection，11 数据集平均 HM 79.68→80.19，EuroSAT 幅度更大，不把这一消融归作孤立的熵或稳健性证明；止于该类视觉分类迁移，不推通用 VLM。 |
| #71 [ReLSum，v1 方法、Tables 3–4](https://arxiv.org/html/2508.08404v1) | **准入。** 重排的输入预算有限，可提前生成文档侧压缩资产并用同类下游排序信号选压缩内容，不等线上逐 query 摘要。离线尾部排序与生产 interleaving、14 日 A/B 是不同端点；A/B Units/Orders 正向且论文 p 值低于 .05，GMV/Converted Visits 则不是同档统计证据。实际索引/更新、线上评分及生成成本还需分账，不推生成延迟或业务全指标同增。 |
| #79 [Selective KV-Cache Sharing，exact-v1 摘要](https://arxiv.org/abs/2508.08438v1)／[仅防御误判与服务性能段](https://arxiv.org/html/2508.08438v1) | **仅防御准入。** 对照全共享、每用户/隔离域不跨用和按敏感信号限制复用。漏判使应隔离状态进入共享域，误判使可复用状态被隔离；检测容量与缓存命中、TTFT、吞吐要分账。原文固定 16 RPS 的 token 吞吐，与用户隔离相比受测变化不是跨负载保证，亦不替租户强隔离或证明保密。只提取防御误判/成本，未读或记录攻击流程、探针、输入推断、攻击实验配置或复现材料。 |

停在 5 个普通 New 准入（含两条边界准入）。不将未做作者标准审阅写成外部保留；Replacement 另记。

## 七项必要证据修复读回：通过

定点读 [实际 §3／§4](../../14/README.md#3-候选与判断)，不重审原文。#21 两路生成与独立的环境筛样已分开；#90 归正到 §4.1/Table 1 且补 Qwen2.5-0.5B-Instruct 与 805 题；#169 `Comp.` 已释为可训练参数平均比例；#175 已补 BERT-large／单 A100／batch 5／5,000 样本与五数据集平均；#293 贵在把作者结果明确写成定性、仍未完成 RL；#346 已落实额外 token 和第二阶段费用。#153 表值、非因果边界和 Ch23 处置未被改动。七篇标准证据的待改项闭合；#90 Books 的写前、写后仍各有自己的门槛。

## Ch34 APO 单段 PRE：一句限定后通过

实际 [拟文](BOOKS_APO_PRE_20261123.md) 与 [Ch34 引言和下一段](../../../../../books/part-04-training-system/34-dpo.md#相对-margin输出锚与两侧更新不是同一件事) 对读。插在引言之后、剪枝生成器输出锚之前，既不改标准 DPO 论证、也不把两侧阈值归给输出锚或反向重权。按 [精确 v1 Eq. 10–11](https://arxiv.org/html/2508.08466v1#S3.SS2)，固定共同 reference、同 prompt，且将正尺度吸收入两侧分数后，两项为 `max(0, 1 - s_chosen)` 和 `max(0, 1 + s_rejected)`。拟文两组都严格离开阈值：`(3, 0)` 只有 rejected 项非零，`(1.5, -1.5)` 两项均为零，整对差相同。这只是在该偏好对上的直接压力，不签共享参数下只改变一边，也不引用原文不一致的 beta 数值或 §5.2 的整对停止解释。原拟文保留了每侧读数、独立任务回归、reference/选参与回退条件。

**最小修法：** 把首句“给整对设置有限间隔之后，还可以……”改为“有限间隔既可以约束整对的差，也可以改为分别决定何时停止推高 chosen、压低 rejected。”Eq. 11 是另一种目标，不是满足整对 hinge 后再叠加侧阈值。其余原稿和位置通过；通过条件仅这一句，限 `TRAIN-DPO` Ch34 一段及对应来源标记，不传播、不授权我写书、不视作已写或 POST。

## 第二次具名补漏 B：两项修订、三项排除

只对 [官方 CS 榜](arxiv-cs-20250813-official.html)对应 Replacement 全榜编号和五家族官方版本记录。08-13 BJT 来自公告。各页面上的 08-12 UTC 是版本提交，不是另一个首公开日；两项修订不重计家族、不重复评分。只对 Echo/DMA 原归属做 ID 定点，不载入其它日期候选。

- **#652 Echo，v2→v3：实质修订可收，只收新模型点。** 对比 [v2 §3/Table 1](https://arxiv.org/html/2508.05387v2#S3)、[v3 §3/Table 1](https://arxiv.org/html/2508.05387v3#S3) 和 [v3 历史](https://arxiv.org/abs/2508.05387v3)；原家族定点见 [08-09 原报告](../../09/README.md)。新增 Qwen3-30B-A3B-Thinking-2507 Sokoban 基座 72.75% 和 Echo(GRPO) 82.20% 两行，也更换/补充了部分基座对照，不是一个新同步协议。两数字是同基座训练前后，不是新 MoE 架构匹配的 co-located Verl 比较；Fig. 2 的已有三条训练曲线不新增该 MoE 的时钟或收敛结果。v3 §3 明说实验使用 Sequential，异步 lag 仍是提议。可记异构 rollout/训练分置的一处可行性证据，建议仅报告；不据此改后端、宣布异步收敛或推广净效率。
- **#641 DMA，v1→v2：实质证据与比较口径修订可收。** [v1 Table 2、§6](https://arxiv.org/html/2508.02124v1#S6) 与 [v2 同处](https://arxiv.org/html/2508.02124v2#S6)、[v2 历史](https://arxiv.org/abs/2508.02124v2)；原 [08-06 家族记录](../../06/README.md)。v2 的 Table 2 增列按场景选择 SDPA backend 的说明，不能替作者补具体 backend，亦不当新增 kernel 测量。§6 从 Discussion 改 Analysis，增 Fig. 8 和局部/较远/广覆盖的头部模式描述；它不提供跨输入稳定的功能分工或因果消融。RTX 4090 forward kernel 表、Qwen3-1.7B 架构训练和 v2 热图是不同证据；不得用图支持速度或逐头普适解释。作为正式说明/观察采用，建议仅报告，不覆盖原机制或改 Books。
- **#530 AdEval，精确 [v5](https://arxiv.org/abs/2501.13983v5)：可靠性排除，不是 v5 已正式撤回。** 官方 v5 评论明确对数据与方法自报严重学术问题，足以使中心评价证据不可用；不判论文之外责任、不复述可操作内容。官方历史只标 v2、v4 `withdrawn`，08-12 14:19:15 UTC 的 v5 未标撤回。只记资格、无得分/无 Books；只有正式更正与可独立核验的替代材料才讨论技术证据。
- **#685 Klear-Reasoner：[v1](https://arxiv.org/html/2508.07629v1)→[v2](https://arxiv.org/html/2508.07629v2)，无实质差额。** 两版官方 HTML 正常取得。标准 HTML 解析取 `article` 文本块与 MathML `alttext`、压空白，对齐 253 块；唯一差别是作者行新增一位作者。未发现 clipping 机制、实验或结果不同，不开后版、不入本窗修订候选。
- **#686 Semantic Caching：[v1](https://arxiv.org/html/2508.07675v1)→[v2](https://arxiv.org/html/2508.07675v2)，无实质差额。** 同法对齐 267 块，唯一规范化差别是 CMU affiliation 的上标修正；作者附件记了一处重复公式渲染，本次比较不把呈现差异认作数学差额，也不宣称像素级相同。实际同一上界、无新在线策略证据；不重开 [08-13 已有家族](../../13/README.md)，不看后版。

本组对受支持的修订和资格判定已签；作者若纳入日报，记录两个修订事件的边界与原家族，不把三项排除放进候选或整合计数。不签本日整体验收。

## 第二次具名补漏 C：五项实际标准证据

读 [实际 §3](../../14/README.md#3-候选与判断) 五行、[实际 §4](../../14/README.md#4-证据与知识整合) 五段；复用 A 批的定日、身份和受限准入，只回对确有采用的证据。五项准入和仅报告处置一致；以下明确区分通过与需要正文补的最小项。

- **#384 READER｜仅报告可签；§4 补一个同条件读数。** [v1 §§4.3–4.5/Table 3](https://arxiv.org/html/2508.09072v1#S4.SS5)：§4.2 提出的任意并树并未直接采用，实际是保固定形状的单条检索分支或单枝加深，由 target 核验；KV 重排的成本另计。可补“Llama3.1-8B/EAGLE-3、GSM、greedy；batch 8 时 EAGLE-3／READER 相对 AR 为 4.35×／4.92×，batch 32 时为 3.42×／3.99×；每数据集一次”，不是线上吞吐保证。实读 [Ch48 候选与提交](../../../../../books/part-05-inference-system/48-speculative-decoding.md#历史-logits-与-n-gram-cache-只能提出候选) 及实际异长 batch 的 padding/compaction、KV 写入段，已有相同设计分责；没有书稿新段。
- **#232 SARM｜通过，仅报告。** [v1 Fig. 2、方法与 Table 2](https://arxiv.org/html/2508.08746v1) 序列访问用该层末位置表征，稀疏编码接入读出，不是逐 token 可解释性累加；同参数三路 Overall 68.4／71.5／73.6，Safety 92.9→91.3 是有效反侧。实际稿不把总体分、可读出与忠实或安全等同；只读诊断方法与表，不取操纵章节、附件或操作。
- **#179 AME｜通过，仅报告。** [v1 §§3.2–3.3、Table 4](https://arxiv.org/html/2508.08644v1#S3.SS2) 区分两路投影后的联合表示、蒸馏约束和熵约束；79.68→80.19 为 11 数据集 base/new HM，表中切换的是可学习投影，未隔离熵项或实测置信校准。把“提高边界样本利用”读作设计目的；如收紧可写“用于处理边界样本”，不称已分项证实的中介因果。只留所测视觉分类迁移。
- **#71 ReLSum｜仅报告可签；区分文档侧和具体索引实现。** [v1 §3、Tables 3–4](https://arxiv.org/html/2508.08404v1#S3) 模型输入是文档资料，query 进冻结评分器作为训练反馈；可预生成摘要，原文不披露实际索引刷新调度。§3 “前移到索引侧”宜改为“前移到文档侧，可预生成”；§4 “随文档资产更新”改成“可作可复用文档资产，具体刷新未披露”。补一组 Table 3 对 `None` 的 NDCG@5 增益：GRPO full/tail +0.80%/+1.03%，不能并入 14 日 A/B 的 Units +0.34%／Orders +0.26%（报告 p 值均低于 .05）；GMV/Converted Visits 不能写成同档证据。末句改“不能由排序或业务读数推出生成服务延迟”，不用没有在此采用的点击或答案读数。
- **#79 Selective KV-Cache Sharing｜仅防御、仅报告可签；§4 补明确比较。** [v1 防御误判、Fig. 12 吞吐段](https://arxiv.org/html/2508.08438v1) 显示相对 Cache Partitioning，固定 16 RPS 的受测 token 吞吐为 1.36×–2.66×；正文加这一组即可，不能写相对全共享更快、P95/TTFT 同倍率、跨任意租户或保密有保证。漏判与过度隔离保持分开，检测费用不因异步归零；保原隔离/授权底线。未进一步读取任何攻击、实验探针、输入推断、样本或复现材料。

五项的 Books “仅报告”成立；#384／#71／#79 的 §3／§4 补差待作者实写再作点核，不把已完成原证独核冒充修复闭合。#232 与 #179 无必改项。仅改本回执，不签 DAY。

## Ch34 APO 实际独立 POST：通过

实读 [Ch34 的小节、两侧及新段](../../../../../books/part-04-training-system/34-dpo.md#相对-margin输出锚与两侧更新不是同一件事)。首句已改成“有限间隔既可以约束整对的差，也可以改为分别决定……”，不再暗示先满足整对再加侧阈值；整段与修订后 [正式拟文](BOOKS_APO_PRE_20261123.md) 一致。两项各自停止、固定 reference、同整对间隔的严格内点反例、非共享参数独立与非长度因果限定都保留。实际新增段在引言后、输出锚例子之前，唯一 marker `SF-2025-ARXIV-2508-08466` 紧邻来源链接。工作树相对现有索引仅三行插入，移除新段/marker/空行后二者逐字节一致；未动其它日期共用内容。本轮复用 PRE 的 Eq. 11 原证，不重审论文、不改书稿。可由作者同步 §3 为 `整合：TRAIN-DPO` 指到实际章内锚点。

## 五项补差及两条版本正文读回：通过

对照 [当前实报 §3](../../14/README.md#3-候选与判断) 与 [§4](../../14/README.md#4-证据与知识整合)：#384 固定单枝与 GSM 两个 batch 的同目标对照，#71 文档侧可预生成、不披露刷新、Table 3 与 14 日业务对照分列，#79 固定 16 RPS 且只对 Cache Partitioning 的 1.36×–2.66×，均实际写对；#232 维持诊断边界，#179 已明确“处理边界样本”并保投影消融范围。两处修订正文也已实际落盘：Echo 的 72.75%／82.20% 是训练前后且只用 Sequential；DMA 的 Table 2 比较口径与 Fig. 8 描述性读数分开，不称新增 kernel 时间。七项仅报告不变，未再读风险段或重复已验对照。此处签语义读回，V3 表格措辞和日级覆盖另核。

## DAY 前 Coverage 点检：两项可执行，不签 DAY

**原始目录边界。** [08-13 官方 CS 完整公告](arxiv-cs-20250813-official.html) 的 SHA-256 与首批准入相同；复算 415 New／50 Cross／270 Replacement，735 个唯一 ID，约定 12 类 union 342／30／214。每类在同一原件中的 New／Cross／Replacement（类别可重叠）为 CL 77/1/52、LG 103/16/79、DC 14/0/4、AI 154/8/87、CV 87/5/84、RO 30/1/25、AR 8/0/1、PL 1/0/2、OS 3/0/1、PF 7/0/0、IR 14/0/8、MA 8/3/10。现有具体正控与分类字段足以对这个窗内公告做主题补检，不需要为同一批材料逐类补抓或把 735 条当全文队列；不声称每一类中的所有论文都审过。结合首轮、两个定点尾批，此次只针对之前可能遗漏的 DC/AR/PL/OS/PF“语言模型/Transformer/MoE/KV/Attention/GPU”与“执行/服务/训练/通信/编译/性能”的标题交集，以及 IR/MA 的“RAG、检索重排/Agent 记忆协作”题名，定点提出 9 个命中，其中 #54/#79/#86/#123 已有回执，另外 5 个如下。未查其它未具名条目的必要域，也不把这次有界抽检报作无遗漏。

| 具名项 | 独立处置 |
| --- | --- |
| New #215 [Parallel Text Generation v1](https://arxiv.org/abs/2508.08712v1) | 已读官方榜题摘：按 AR／非 AR 梳理已有方法、速度质量取舍和研究方向，未给独立新增机制或对照。主题匹配但不进入贡献候选。 |
| Replacement #588 [HYDRAVIPER v2](https://arxiv.org/abs/2505.19316v2) | 官方榜完整题摘为小型环境中的决策树代理与 MARL 交互预算，有本域方法增量但无语言模型、基础模型或 Agent 运行时的可移用对照。止于题摘及 metadata，不因 AIES 接收说明扩扫会务或环境实现。 |
| Replacement #649 [RCR-Router v2](https://arxiv.org/html/2508.04903v2)→[v3](https://arxiv.org/html/2508.04903v3) | 官方 [版本记录](https://arxiv.org/abs/2508.04903v3) 绑定本榜 exact-v3。两版 HTML 结构化抽正文及公式文本、对齐 602/603 块，仅相关工作/引用差异（加入 Malladi 等、引文和参考条目调整），无路由、Evaluator 或表中结果差额。不重计 [08-09 v1 家族](../../09/README.md)，不打开 2026 v4。 |
| Replacement #567 [HD-RAG v1](https://arxiv.org/html/2504.09554v1#S5.SS3)→[Mixture-of-RAG v2](https://arxiv.org/html/2504.09554v2#S4.SS2) | **有实质证据差额，可入修订。** [官方版本记录](https://arxiv.org/abs/2504.09554v2) 与本榜 v2 相合。v1 §5.3/Table 3 的检索行与 v2 Table 1 同值，v1 Table 4 的 QA 用真值文档、排除检索，不可把 H-RCL、两阶段检索和原消融算新。v2 §4.2/Table 1 新将不同检索器实际 Top-1 文档交同一 RECAP，记录 Table Retrieval／MixRAG 的 Hit@1 0.3705／0.5410、下游 EM 0.2541／0.3228。v2 Table 3 的另一个 0.3238 属消融块，不能强行当同一读数。改变的是能否看同一回答端在不同检索入口上的实际任务表现，不跨版本相减、也不推单独表示变换或净部署收益。各检索/表资产、重排、后段推理与持出回归付费，建议仅报告，不改 Ch76。 |
| Replacement #610 [RAGtifier v1](https://arxiv.org/html/2506.14412v1#S4.SS4)→[v2](https://arxiv.org/html/2506.14412v2#S4.SS4) | **有实质证据差额，可入修订。** [官方版本记录](https://arxiv.org/abs/2506.14412v2) 与本榜 v2 相合。v1 §4.4 已有扩大检索再重排的主张，而且 Table 1 原有答案结果不能重计；v2 新 Fig. 3 公开一个可量化的压缩点：Falcon-3-10B 上下文约 50 份文档的受测设置，Pinecone@50 的 gold-document 比例 76.2%，Pinecone@80＋BGE@20 为 76.7%，送入文档数更少。只证明该 DataMorgana 设置的证据保留与上下文预算折中；不等答对率、同 latency 或普适收益，额外检索/重排成本仍须计。建议仅报告、不改 Ch76。 |

**代表排除复用。** 明确范围/迁移与同主题但不构成贡献的六个代表是 #268（领域时序）、#358（医学分割，仅题名/类别）、#359（综述）、Cross #454（领域语音恢复）、上述 #215（并行生成综述）、#588（小型 MARL 决策树）。#133 的出版版早于本窗同核心，另列重复而非“未处理”；#622/#632 两条正式撤回、#530 可靠性隔离、#685/#686/#649 无实质新版本，均有具名边界，不作普通题名排除。ACL 首发线索已走出版方正常入口；AIES 正式页曾拒绝，#114 精确 v1 已足支撑本窗 arXiv 判断，不重试、不扩扫会议，日报可在 §2 附短注记录已触发的定点核验与限制。

**机构停止与刊稿门槛。** 回读 14 个日频 ID 均有行；在保存原件另抽核 Qwen、DeepSeek（两流）、Kimi、ERNIE、MiMo 带日两端，均和 §2 可见切片一致。与 [已有独立机构停点](#08-14-机构外缺独立停止条件) 及 [§5 终态保留](../../14/README.md#5-缺口与下一步) 合看，未发现需重试的具体当日机构原始入口；不签这些机构完整覆盖。OpenAI 旧稿、Seed 早期同核心公开正文仍按各自重开条件隔离；混元零请求、无 Catchup、不绕拒绝。

**尚不能签 DAY。** #567、#610 的原始对照已独核并给出仅报告处置，可直接由作者用精确旧/新版落 §3/§4，写“重要修订，不重复评分”；它们是本窗可执行工作，不是外部保留项。当前稿已有 20 个 New＋2 项修订的 22 行、对应 22 段；最后一次 V3 已通过（修订两行确用“不重复评分”）。作者仍须把 Ch34 从暂缓改为已实写且独立 POST，更新 §1 的实际处置数量、§2 arXiv 的有界查止、§5／§6 各批状态，再定点读回。若只加入这两条且去留无其它变化，待同步核对的结果应是 20 个 New＋4 项修订、3 整合／7 已覆盖／14 仅报告。已经通过的原证、POST 与真外部保留不重做；未写 DONE 或 FINAL。

## 独立 DAY：通过

Hume，非日报作者、非本日书稿写入者。读回 [08-14 实际六节日报](../../14/README.md)，窗口为 2025-08-13 北京自然日。按同日已完成的独立首批准入、后批证据、各批修复和三处实际 POST 复用原证；此处核其在当前稿中是否全部落位，不重复取证。

- **Coverage：** 14 个日频来源均有行；§2 arXiv 已写实际范围及止点：同一官方公告 415/50/270、735 个不同 ID 及约定原类/主题补检，不把它当全量证据复核。ACL 同核心早稿和 AIES 拒绝分别记录定点动作；六个普通代表、同核心重复、两条撤回、可靠性告警和三条无差额版本分层留档。已知两条普通可执行 RAG 修订均实际入 §3/4，不留作外部。OpenAI、Anthropic、Google/DeepMind、FAIR、Z.ai、MiniMax 与 Seed 只保明确缺件和重开条件，不作正证或零命中；混元全渠道停查，零请求，不用 Catchup、不重试拒绝。当前限定范围未见尚未执行的具名高信号。
- **Evidence：** §1、§3、§4 吻合：24 个不同材料家族在本窗被处理，20 个 New＋4 个已公开家族的实质修订；四个修订均精确旧/新版本、不重复评分，对应 24 个证据段。Echo/DMA 续前次读回。#567 第 1 表的原 Hit@1 和新 Top-1→同 RECAP 的 EM 对照正确，另标消融 0.3238 不是同表；#610 的 76.2%→76.7% 仅是受测文档证据保留、投入 50→20，不是同延迟或答案质量。五项后补修复、原七篇和首八篇的有效边界没有被覆盖掉；#79 只防御，#232 只诊断。
- **Books：** 3 整合（Ch44 ASPD、Ch45 RetroAttention、Ch34 APO）在 §3 都有实际 owner、章内链接和独立 POST；三个 marker 仍各唯一。7 已有覆盖、14 仅报告，合计 24；两条 RAG 修订均仅报告，不改变 Ch76。没有暂缓写书项或待写一段再补签的情况。
- **机械核对：** 本轮 V3 `validate_research.py`、本地报告链接和锚点、24 对行段的精确版本、`git diff --check` 通过。它们不代替上述语义复核。

同意作者进入终稿状态保存：仅同步页首完成、§6 通过，以及 §3 开头/§5/§6 中仍指向“待整日验收／待最后读回”的状态句和日索引；保留所有证据、Books 及外部边界。此回执是 DAY，不是作者终稿保存或写后 FINAL。待实际保存并自读后只看该状态差分与落盘索引。

## 实际 FINAL：通过

同一独立复核者 Hume，在作者确认保存后定点读回 [实际完成稿](../../14/README.md)。页首为「完成」，§6 为「通过」且引用 [当日独立 DAY](#独立-day通过)；§3、§5、§6 不再留待复核语句。将 §3 已验收状态句还原为 DAY 时的待验收句，§1 到 §4 可与 DAY 的实际稿逐字节对上，24 项证据与 3／7／14 Books 处置无变化；§5 的外部保留与单源停查未被放宽。无须重查论文、机构或 Books。

[八月索引](../../README.md) 的 14 日已标完成，统计 19/31；[Learning State](../../../../../docs/LEARNING_STATE.md) 只保余七月 4／八月 12 份，08-14 已移出活动续跑，完成依据留在本日报。已独立重跑 V3 与 `git diff --check`，均通过。本席确认最终落盘状态；仅写本回执，不改日报、索引、State 或 Books。
