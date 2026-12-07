# 08-26 · 两项后批准入和范围

复核者：主协调者（非本日报作者，仅此批准入；不替代 Avicenna 的首批实际证据与后续终审），窗口 2025-08-25 BJT。对应 [作者来源和四条版本差分](SOURCES.md#四条具名版本先验的实际差分)，不是整日或 Books 判定。

- **New #92 [HyperFlexis v1](https://arxiv.org/html/2508.15919v1#S8.SS3)：准入 6。** 官方当窗 New 而非 08-21 的提交日。能把请求的调度/SLO 与迁移启动的权重驻留、ready、带宽和已有可用源分开，属 Ch55/56。Table 2 精确 Qwen32B 行为 D2D 2.05 s、CPU 19.41 s、磁盘 28.84 s；19.39× 的最大值来自另一 LLaMA70B 行，与生产请求无关。只继续必要域：实际调度/扩容流程、隐藏与不可隐藏成本、故障和迁移条件；不改机制或加速数字表述，待书稿差额判断。
- **Replacement #573 [DRP v2](https://arxiv.org/html/2505.13975v2)→[v3](https://arxiv.org/html/2505.13975v3#S6.SS1)：重要修订，准入，不重复评分。** 独读表 2 的 v3 新增 `No decomposing`，v2 对应消融没有此臂。只采同 7B 模型的新增对照对分解、生成 token 和质量的影响。GSM8K 91.0%/434 与 AIME24 13/30、6201 是新增臂；Default AIME24 4678 低于 DRP 4966。离线制作与参数更新仍付费，不重收整篇或外推普适思维链。
- ERNIE、Anthropic、RFSQ 与 AgentFly 继续按各自明确问题处理；本页不签其日期或安全分离，也不把可执行核对写成受阻。

## 续核：八项 New、一项重要版差、一项公告归属

复核者：主协调者，本批由 08-26 日期作者另行提出，本回执不代写 §3/4。八项均依据 [2025-08-25 日 CS 原榜快照](https://web.archive.org/web/20250825121029id_/https://arxiv.org/list/cs/new) 的 New 栏与固定 v1，未在仓内已有 Daily 正文查到同一精确 ID。日期不是 v1 提交日。本轮只采指定的有限命题和原件结果，不预签成稿、来源覆盖、写书或整日。

| 具名项 | 独立准入结论、采用命题与必要反侧 |
| --- | --- |
| #84 [Jet-Nemotron v1](https://arxiv.org/html/2508.15884v1) | **6（2+2+2）**。§3–4 冻结既有 MLP，迁移并筛选 full/linear Attention 位置、混合 block 与硬件实际选择。§4/Table 3/Appendix A.3 的单 H100、64K、Transformers 4.52.0 测量对每模型分别取不同 batch 并调 prefill chunk；256K 峰值不能挪进 64K 图或称等并发。Appendix A.2 仍有显著搜索和继续训练费用；不是结构免费替换或等质量证明。 |
| #237 [FoCa v1](https://arxiv.org/html/2508.16211v1#S4.T1) | **6（2+2+2）**。复用间隔内对 DiT 中间特征做预测和校准，不保存跨请求 KV，也不等于直接减采样步。方法与 FLUX.1-dev/50 步 DrawBench Table 1 的时延、FLOPs、ImageReward 与 CLIP 各走一列，不能拿 FLOPs 比代同数据测时或称无损；只采 FLUX 对照。 |
| #238 [OmniCache v1](https://arxiv.org/html/2508.16212v1#S4.SS2) | **6（2+2+2）**。先从轨迹分配适合复用的步，再在复用步校正噪声，与 FoCa 的特征预测命题不同。§4/Table 2 的 RTX 4090、16 步 CogVideoX-5b-I2V-distill 对比原模型与适配 AdaCache；Table 4 固定相同复用步数，校准/过滤改变 Q-Align。文本遵从的人评反侧仍在，不能据峰值或少步数称普适无损。 |
| #331 [OPERA v1](https://arxiv.org/html/2508.16438v1#S4) | **6（2+2+2），仅静态多跳问答**。§3 分开提问规划、查询改写和证据使用，§4/Table 2 在 MuSiQue 固定 OPERA 架构的训练臂比 GRPO 34.8% EM 与 MAPGRPO 39.7%；另拆去规划臂，不以混合两组对照宣布同成本的训练增益、事实可靠性或在线执行能力。 |
| #367 [FLAMES v1](https://arxiv.org/html/2508.16514v1) | **6（2+2+2）**。受控合成数学数据研究在同一生成预算比较保题覆盖和只保高置信答案。主要对照是合成→筛选→SFT；生成预算相同不等筛后保留条数、学生训练 token 或验证总费相同。不同学生与 OOD 集不直接合并，不说更多噪声普遍更好，也不证明在线 RL 泛化。 |
| #77 [Spatial Policy v1](https://arxiv.org/html/2508.15874v1) | **5（2+1+2），仅抽象接口与普通仿真评价**。计划表示、想象阶段纠正和执行阶段反馈是三种责任。Table 5 同任务分层比较无重规划、仅生成重规划、两阶段；困难组仅生成臂与无重规划同为 24.0%，故不以总体均分授普遍成功。额外观察/重规划有代价，不采控制实现或物理安全保证。 |
| #276 [IVA v1](https://arxiv.org/html/2508.16292v1) | **6（2+2+2），仅普通仿真真假前提评价**。Table 1 分列真假前提；抽查普通任务的真实前提成功 32% 对 40%，和虚假前提检测改善并存，不得以总体平均代真实任务能力。只可用于说明检测与任务能力应分别验收，不授开放环境安全。 |
| #391 [MV-RAG v1](https://arxiv.org/html/2508.16577v1#S3) | **6（2+2+2），普通物体**。受检索噪声扰动的多视角条件与纯 2D 检索图的留一视角预测不是同种监督。§4/Table 2 的 OOD 人评与 Table 3 的 50 个域内目标有不同证据权限：域外重渲染相似不是真实三维测量，检索重复/失真还会传播。 |
| Replacement #447 [矩阵感知 v1 PDF](https://arxiv.org/pdf/2309.01796v1)→[v2 §2.2](https://arxiv.org/html/2309.01796v2#S2.SS2) | **重要修订，不重评分。** v1 §2 用一个固定测量算子做低秩因子梯度下降；v2 Thm. 2.9 与附录 E 新支持每步独立 Gaussian 线性测量、一定批规模条件下的高概率重构界。不能把重新生成观测等同重用固定数据集 mini-batch，也不推出实际 LLM 的隐式偏置或算力收益。 |
| CS Cross #395 [RFSQ v1](https://arxiv.org/html/2508.15860v1) | **本窗准入 5（2+1+2），仅 scale 分支。** 新取 [2025-08-25 官方 EESS 原公告回放](https://web.archive.org/web/20250825120035id_/https://arxiv.org/list/eess/new)，70,428 bytes，SHA-256 `58413c2eed5f2c1c243570e9e9a7864bbf88719df5f0e3320c64bee09b4ac45e`。该 ID 在 New #2，主类 eess.IV，链接固定 v1；[08-21](https://web.archive.org/web/20250821114931id_/https://arxiv.org/list/eess/new)与[08-22](https://web.archive.org/web/20250822115144id_/https://arxiv.org/list/eess/new)同站原件无此具名 ID。仅以原公告定新项，提交/登记不改日期，也不重复计 Cross。§3.3/算法 1 的逐级 scale 与同为四级的 None 可比较；Table 1 的 PSNR 22.9 对 22.2、感知损失 .101 对 .121 是作者 ImageNet 台架，不代真实传输码率。没有采用未交代 decoder 统计量来源的可逆 LayerNorm 断言。 |

读回既有实际 §4：HyperFlexis 采用独立的权重来源/可用源就绪问题与请求状态，并把表 2 Qwen32B 2.05/19.41/28.84 s 只归该实验；Ch55 的相应段确实已有两种状态与独立迁移成本。DRP v3 相对 v2 只采用新增的不分解消融，AIME24 保留 Default 更短的反侧，Ch29 已有轨迹选择、终答、留出与训练费用分别验证。AgentFly 现有 §3/4/5 只把缺失的固定底座、离线非执行对照记为保留项，不支撑 Books/性能/安全；不打开额外操作材料。

## 成稿读回与机构准入

读回 [实际 §3/4](../../26/README.md#3-候选与判断)入表的十条后批证据及 Books 理由。**八篇 CS New、EESS RFSQ、Replacement #447 的窄采用均成立。** §4 的独立校核如下：

- Jet-Nemotron Table 6 的 2885 对 61 tok/s 是不同饱和批且 2B 的检索分仍略低；[官方 NVIDIA 论文条目](https://research.nvidia.com/labs/eai/publication/jetnemotron/)只标月并链接同一 arXiv 正文，[NVlabs README](https://github.com/NVlabs/Jet-Nemotron)回述 08-22、仍仅指同一报告而非有原时标的更早独立正文，实见 08-22 官方原榜不含此 ID。仅采用本窗公告所证的原稿与台架，不宣称仓公告与 v1 同日发布。FoCa 的 25.82→7.46 s 与 3719.50→893.54 TFLOPs 是两个分母；OmniCache 则保留适配支路不同复用步数和人评负项，不使用已暂停对象的实验。
- OPERA Table 2 训练/架构两类干预不能合并；FLAMES 的 150K 三解、边沿 60K 被纳入与 45K 等条数对照区分开；只支撑数学 SFT 和静态 RAG 的条件性结果，不给在线训练或执行保证。
- Spatial Policy 仍保 Hard 组生成重规划的零增量；IVA 保真前提任务的可见回退；MV-RAG 区分稀有物体的检索/重渲染代理与 50 个域内真配对、域内 PSNR 反侧。表格只取良性仿真和普通物体，不进控制实现。
- RFSQ 只对比四级同网格的 Scale/None；PSNR、感知误差取自同一表，真实码流、总体编码/解码合同和 LayerNorm 反解都不获证。矩阵感知 v2 的保证未被改写成固定数据集小批、LLM 的收敛或 wall clock。两项均为局部约束，不代 Ch23/Ch4 的一般结论。
- 首批 SurfaceLogicKV 的成稿点修实际读回，旧独审要求的三段已被分开：离线头画像、头/层预算、近期窗内 query 指导预算外淘汰。Info. Retrieval 反退与 FullKV 不同预算仍明示。补齐既有首批中这一项实质修订。

**ERNIE，两个精确合入事件准入。** [PR #1160 公共页](https://github.com/PaddlePaddle/ERNIE/pull/1160)真实原 JSON 的 `baseBranch=develop`、`mergedTime=2025-08-25T07:20:57Z`、`mergeCommitSha=aaa95ccde08917fd383179b6168652aded5088c5`；[固定 patch](https://github.com/PaddlePaddle/ERNIE/commit/aaa95ccde08917fd383179b6168652aded5088c5.patch)可见 VL 三个生产、三个消费点和 PP 三处均接上原重算分支的 sparse 开关。**6，纠错仅深入受影响边界。** 这证明合入后分支一致性/静态责任变化，不证明旧故障触发、数值或运行收益。另 [PR #1168 公共页](https://github.com/PaddlePaddle/ERNIE/pull/1168)状态 merged、`mergedTime=2025-08-25T07:20:32Z`、`mergeCommitSha=08fbf8c3e046701b6c1b8b564452b5690eac772f`、`baseBranch=develop`。其[固定 patch](https://github.com/PaddlePaddle/ERNIE/commit/08fbf8c3e046701b6c1b8b564452b5690eac772f.patch)改重算包围范围及视觉/时间层 LoRA 匹配，**5，标准审阅只取作用域改变**，不把模块名变动当已训练完成或泛化。两者报告的是已证日期的合入事件而非 PR 首次打开日期。8aa7bf86 的静态 patch 另有移除三旗标的 async-save 入口护栏及视频默认值；须分开，未取得正式合入原件前不推动日期或功能保证。

**Anthropic 本窗试点排除。** 官方页可见 08-25 及计划招募的 1,000 Max 用户，不等实际样本或靶指标；后续普及/企业权限段分别标了后续日期。只提取原次试点与访问确认职责，已有 [Ch78 权限与真实结果分责](../../../../../books/part-07-agent/78-tool-calling.md#安全执行需要-preventive-gate-与-evidential-gate)。未采用攻击材料或由内部评估宣称浏览器安全；没有新的可单独完整主张可进入候选。本回执尚不签整日。

**其余具名排除分层。** 独读 [撤回的 v3](https://arxiv.org/abs/2412.16761) 的官方撤回和理由原字段，#497 不收也不为其 v2 寻找训练证据；#579 [SpecExtend v1](https://arxiv.org/html/2505.20776v1) 与 [v2](https://arxiv.org/html/2505.20776v2) Table 1 的四臂及草稿大小并未变；#614 [Parity-Aware BPE v1](https://arxiv.org/html/2508.04796v1) 与 [v2](https://arxiv.org/html/2508.04796v2) 同 30 语言配置 Gini 项一致，既有方法和相关新信号不得由此出新；#650 [Hydra v2](https://arxiv.org/abs/2508.15099v2) 只改 typo，原设计仍无完整主张证据。只核各自受影响域，不声称全版逐字一致。普通抽查 #148 的视觉分类/目标检测蒸馏和 #303 的特定法域 QA 两条；二者题摘提供局部应用但不提供本项目的独有设计约束。这补原首批三条分层样本，不代表 681 条全读。没有为普通明确排除补查精确历史时间。

**来源实查抽样。** 独立实读 [Qwen Blog](https://qwenlm.github.io/blog/) 的 08-19/Qwen Image Edit 与 09-23/Qwen3Guard 相邻卡，[Kimi Blog](https://platform.kimi.com/blog) 的 08-22/09-05 相邻卡，[ERNIE 中文 Blog 第 2 页](https://ernie.baidu.com/blog/zh/page/2/) 的 08-14/09-12 两条；上述是有序站点切片。逐项读回作者对 Google Pubs、智谱历史 Research 和 MiniMax 历史技术站点的停止条件，均不由博客、空仓、当前版分页或错误 HTML 推「无遗漏」；只有目标日原件到达才定点重开。混元不检查。按现行来源表已核日频 IDs 齐全，ARXIV 的范围含 New/Cross/Replacement 和 12 类主题，无 Catchup。未对该日报具名以外的未入选论文、未请求的旁系研究目录和站点全史作完整声明。

**ERNIE 收尾准入及成稿。** 实际日报 #1160 限静态生产与消费一致性，没有将已有 gather 写成新算子；#1168 分开 LoRA 匹配和 full recompute 包围范围，没有由两者联动反推收益。两处实际「仅报告」成立：Ch38 的微批边界协议和 Ch30 的实际更新集合均不由单次代码修复替代。另独立实取 [PR #1182 公共页](https://github.com/PaddlePaddle/ERNIE/pull/1182)，原 JSON `baseBranch=release/v1.1`、`mergedTime=2025-08-25T12:29:05Z`、`mergeCommitSha=74ebdee675a6dd56ff5ddf7112bb2c5326b7951c`。其 [发布分支 patch](https://github.com/PaddlePaddle/ERNIE/commit/74ebdee675a6dd56ff5ddf7112bb2c5326b7951c.patch) 与 [开发分支事件对应 patch](https://github.com/PaddlePaddle/ERNIE/commit/8aa7bf86525f03449d271bbd5b3362d420e53166.patch) 的 stable patch ID 均为 `b4477dc08e611e712d8ab1c27568c421c37464f8`；只收一次可确证的公开发布分支合入。**准入 5（2+1+2），因恢复入口变更，只深入实际删去的前置条件与下层未核范围。** 去掉 VL trainer 本地“请求异步且分片保存且分片装载”的合取，并不证明父级异步 writer 对所有格式可用、不阻塞或可精确恢复；同 patch 的抽帧默认不是该结论证据。Ch35 仍以可恢复状态、真实写完与原子可见为前提，仅报告实现修正，不可据此新增格式兼容保证。

## 2026-11-24 独立日级验收

复核者：主协调者（非本日 Markdown 正文作者），首批复用 Avicenna 的原榜、准入及必要证据回执。结论：**通过当前可采范围**。实际读回第 26 项 [#1182 §4](../../26/README.md#ernie-1182异步-checkpoint-入口约束)，验收的是正式发布分支 20:29:05 BJT 唯一事件、入口移除本地合取、默认并非由此开启、父类 writer 和恢复行为未获验证；不把提交时标或已删除 YAML 开关升级为正确性证据。现存 [Ch35 异步保存](../../../../../books/part-04-training-system/35-checkpoint.md#异步保存移动了-pause而没有删除-io)已解释状态一致、写入完成、失败和资源压力，不需针对这一次实现改写。

实际核对 §2–5：26 个不同材料家族对应 26 个具名证据段，21 标准完成、4 深入完成、1 证据隔离。五项已有覆盖、20 项仅报告、一项暂缓均有理由，没有 Books 写入待验；候选日期不以其他版本或提交日期替换。原榜、路由主题及三类公告使用真实独立原始材料与前述确定范围；普通排除复用首批三例并续查两例，另外核四个具名重要/撤回信号与机构具名排除，并不宣称逐条读完全部 681 篇。

日频表包括全部 14 个到期 ID 并区分已查与外部隔离。Google Pubs、智谱旧 Research 和 MiniMax 历史技术流没有目标日原件；AgentFly 无可分离非执行对照，混元零请求，均不作本窗正面证据、不进入 Books、不支撑无遗漏陈述；重开条件与所需证据在 §5。未见未处理的当前可执行项。V3 结构和差分空白检查通过（未跟踪文件 `--no-index` 的差异退出码不视为错误）；不是机器替语义签名。接受作者只做完成状态及复核摘要同步。
