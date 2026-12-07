# 2025-03-22 Daily：原榜与首批准入交接

北京时间 2025-03-21 00:00 至 03-22 00:00（右界不含），即 `2025-03-20T16:00:00Z` 至 `2025-03-21T16:00:00Z`。作者记录，不代独立复核。

## 官方榜与窗口

- [CDX 精确定位](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250321&to=20250321&filter=statuscode%3A200&output=json&fl=timestamp,original,statuscode,length,digest)与 [Availability 近时定位](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250321040000)只供取原件。实际 HTTP 200 的 [01:19:32Z 早快照](https://web.archive.org/web/20250321011932id_/https://arxiv.org/list/cs/new)首页仍标 Thursday, 20 March 2025，不采用。实际 HTTP 200 的 [05:18:15Z 原样重放](https://web.archive.org/web/20250321051815id_/https://arxiv.org/list/cs/new)首页为 Friday, 21 March 2025，实取 2,453,971 bytes，SHA-256 `62bcddf3222ea8c1f7c2b0ffad0f48215a0f174d7bf04bb3f0dd071630371858`；三段完整：469 New、45 Cross、305 Replacement，819 榜位、819 唯一 ID。快照时间不作发稿时刻；按该实际公告，不按 v1 提交日归档。
- 原榜只作发现。首轮按模型训练/推理、KV/量化、分布式、Agent/RAG、多模态生成与世界模型的题名切片，保新发和 Cross，并定点查 runtime／多模态的具名修订信号。首轮 13 个题名线索不等审阅队列，后续补短标题/近义词与代表 Cross；未用 Catchup。

## 首批独立准入

请主协调只校准三项拟入选、两项代表排除，确认本窗原榜、精确 v1 题摘、贡献边界及审阅深度；不代签证据或 Books。余项并行初筛。

| 当期榜位 | 材料 | 作者判断与拟分 | 后续核对 |
| --- | --- | --- | --- |
| New #249 | [Adaptive Group Policy Optimization v1](https://arxiv.org/abs/2503.15952v1) | 2 + 2 + 2 = 6。GRPO 组内无奖励差时失去相对信号；改 advantage 与加入长度 reward 是两项干预，需分开判断是否改善稳定性、减少输出而不损正确率。 | v1 自标 unfinished；核公式、零方差组的参照、分项对照和计费，不借 v2/v3。ROADMAP `TRAIN-GRPO`。 |
| New #377 | [Small-LLM RL v1](https://arxiv.org/abs/2503.16219v1) | 2 + 2 + 2 = 6。固定 1.5B 已蒸馏底座和有限 A40 资源，后段训练与长度约束出现反侧，值得核“增加 RL 就持续提高”的局部失效。 | 核三组是否同数据、生成上限或同预算，准确率分母和取点方式；不采用题摘成本或跨模型榜单作普遍结论。ROADMAP `TRAIN-GRPO`。 |
| New #388 | [VidKV v1](https://arxiv.org/abs/2503.16257v1) | 3 + 2 + 2 = 7。视频 token 的 Value 量化轴可能不同于文本模型默认；极低比特 Key 和 Value 采用不同代价与保留方式，值得核是否改变实际缓存设计。 | 核同预算 per-channel／per-token 对照、异常通道和显著 token 渠道、真实缓存位宽元数据/残差、失败任务和端到端口径。ROADMAP `MODEL-KV-CACHE` / `INFER-KV-CACHE` 待比差唯一 owner。 |
| New #103 | [Pancreatic Cancer Staging v1](https://arxiv.org/abs/2503.15664v1) | 代表范围排除。问题、数据和评价都是专病分期，使用已有 RAG 作为临床对照，不是新通用检索/模型机制。 | 不做医学结论，不因 RAG 关键词准入。 |
| New #292 | [Test-Time Scaling for Legal Reasoning v1](https://arxiv.org/abs/2503.16040v1) | 代表贡献排除。题摘是英语/汉语法律任务上的已有推理模型比较，未给推理 budget、停止、质量控制或算法的新合同。 | 法域榜上得分不可替代等成本推理或系统消融。 |

首批按可见原件校准。#345 量化 RAG judge 有贡献线索，但 v1 明指 ICLR Workshop；需定点核对该稿的具名投稿公开日期，不把 workshop PDF 可见性直接当早发或证明未早发。

## 345 workshop 身份与停止点

New #345 [Towards Lighter and Robust Evaluation for Retrieval Augmented Generation 的 arXiv v1](https://arxiv.org/abs/2503.16161v1)列四作者，`Comments` 明指 ICLR 2025 QUESTION；[同名 workshop 原件](https://openreview.net/pdf/9a518168d3b51419b1acd0124955900e056e9201.pdf#page=1)的首页纸名、四作者、会名及摘要互相吻合，仅可定同族。定位[精确 OpenReview forum `3XWwf65dFW`](https://openreview.net/forum?id=3XWwf65dFW)后直接打开一次即跳 `challenge?redirect=/forum?id=3XWwf65dFW`（Verifying your browser）；未重试、不换接口绕行，也未取得公开时标或早版正文。[主办方原页](https://uncertainty-foundation-models.github.io/)实读 02-05 AoE submission、02-28 AoE author notification、04-27 Singapore 活动和 non-archival 说明；均不定稿件公开。03-21 是已确认的 arXiv 公告，不证明无更早公开。未列确定候选；只接受用户提供的同版公开时标及可核身份、或当期主办方公开存档，再重开这一稿，不扫 workshop 全量。

## 第二批准入与主题补检

在同一原始榜页用运行路径近义语义辅助定位：`rollout / verifier / serving / decode / caching / kernel / collective / scheduler / memory bandwidth / pretrain / distillation / context compression / video-language`。对 New/Cross 只打开信号指向主线的原题摘；另实际抽 Cross #479–#488 的连续题名，未把材料、量子/经典通用算法、医学设备变成 AI System 队列；Replacement 只筛 `tensor parallel / speculative decoding / KV cache / collective communication / model serving / context parallel / multi-token prediction / tool use / group relative` 等受影响信号，命中 #736；这不是全部修订覆盖。第一轮找到的 #314/#439 同下批比较，#345 继续隔离。以下获 [独立准入](INDEPENDENT.md#03-22-第二至第四批准入补充)；正式正文见 [EVIDENCE](EVIDENCE.md)，不是凭这张初筛表完成审阅。

| 原榜 | 原件与拟分 | 入选条件和欲核反侧 |
| --- | --- | --- |
| New #346 | [SpeCache v1](https://arxiv.org/abs/2503.16163v1)，3 + 3 + 2 = 8 | 完整 CPU KV、低位 VRAM 索引副本和预测预取是三个不同状态；针对压缩不可逆与同步取回延迟，后核漏选、时间线、冷/热与真实 CPU/互连/显存账。不能把 CPU 仍持完整数据当每次注意力精确。拟 `INFER-KV-CACHE`。 |
| New #240 | [V-Droid v1](https://arxiv.org/abs/2503.15937v1)，3 + 2 + 2 = 7 | 枚举离散 GUI 候选后用仅 prefill 的 verifier 排序，从自回归动作生成中分离动作支持与选择；对照须核候选覆盖、进展偏好、同任务失败与真实每步计时。v2 是 `03-21T03:19:57Z` 提交，未见它在本窗 Replacement，不以提交当公告也不借后版。拟 `AGENT-WORKFLOW`，与 `AGENT-TOOL-CALLING` 比差唯一 owner。 |
| New #314 | [OThink-MR1 v1](https://arxiv.org/abs/2503.16081v1)，2 + 2 + 2 = 6 | 动态 KL 用于多模态 RL，着重核是否在同奖励/数据/模型下真正隔离该调节，以及跨任务迁移有没有负侧；不把摘要跨任务 claim 当已证。拟 `TRAIN-GRPO`。 |
| New #439 | [DLCoT v1](https://arxiv.org/abs/2503.16385v1)，3 + 2 + 2 = 7 | 提出教师/学生不相近时长 CoT 迁移退化的反侧；把切段、剔除冗余/不可解、改中间错误拆成可核的训练数据干预。后核同数据/同训练量、教师/学生与任务选择、修订及验证代价。拟 `TRAIN-SFT`，与 `TRAIN-DATA` 比差唯一 owner。 |

#480 的 Cross 题名为经典 SMC 调参，未立大模型/系统贡献，不作为新增正文候选；不据此给其它未读题目贴排除标签。该轮其余具名裁决见下方。

## #736 重要修订定点

当窗原榜 **Replacement #736**；[official v2](https://arxiv.org/abs/2503.04784v2)→[official v3](https://arxiv.org/abs/2503.04784v3) 同一 `2503.04784`，两版原方法和评测差见[作者证据](EVIDENCE.md#kunlunbaize-重要修订)。只按 03-21 公开的修订处理，不重列 v1，不重复评分；非作者已确认版本差，处置为仅报告。3 月已有稿使用精确 family id 查询未找到早版记录，不补写其他日期；不把 v1 提交字段当早版首发日。

## 第三批既有具名线索

仍只在同一原榜的已具名 New 项内。三候选已独立准入；下面保留初筛依据，[正式证据](EVIDENCE.md#作者正式续批-c)另列。

| 原榜 | 作者拟处置 | 边界 |
| --- | --- | --- |
| New #169 | [Video-VoT-R1 v1](https://arxiv.org/abs/2503.15807v1)，2 + 2 + 2 = 6 | [§3.1](https://arxiv.org/html/2503.15807v1#S3.SS1)把 image size 信息随 patch pack 交给视频 encoder，结合 AoE；[§4.7](https://arxiv.org/html/2503.15807v1#S4.SS7)的 NExT-QA 有去 AoE/去 RL 两个对照，不能把它们视作单独验证 packing 或证明服务提速。与 #736 为相关 backbone 线但不同工件，本项只审视频接口，拟 `MULTIMODAL-REPRESENTATION`。 |
| New #203 | [MiLA v1](https://arxiv.org/abs/2503.15875v1)，2 + 2 + 2 = 6 | [§3.2–3.3](https://arxiv.org/html/2503.15875v1#S3.SS2)以低 FPS 锚和早先高 FPS 帧递进补视频时间分辨率；[§4.3](https://arxiv.org/html/2503.15875v1#S4.SS3)有 anchor、TPD、JDC 条件对照。只拟采视频生成的跨段稳定／运动误差，不称有可部署动作闭环，拟 `MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| New #434 | [JARVIS-VLA v1](https://arxiv.org/abs/2503.16365v1)，3 + 2 + 2 = 7 | [§2.2–2.3](https://arxiv.org/html/2503.16365v1#S2.SS2)把非轨迹知识/视觉/空间监督置于策略轨迹学习之前；[§3.2–3.3](https://arxiv.org/html/2503.16365v1#S3.SS2)有 raw、仅 IL 与 VLP 三系及各数据类型拆分。窗口承载是 arXiv v1，作者项目页不证明更早公开。拟 `MULTIMODAL-EMBODIED-VLA`；不把 Minecraft 控制扩成实体鲁棒性或免轨迹。 |
| New #289 | [ULTIMATE v1](https://arxiv.org/abs/2503.16034v1)，范围排除 | 题摘实读是不同类型的互依随机模型的形式表示、验证及综合；`world models` 指形式随机系统，不是从多模态数据学习的 state/action dynamics，没有可复用的基础模型训练/推理接口，不以题名关键词准入。 |

### #264 反证与 SLLM 日期待定

[InhibiDistilBERT v1](https://arxiv.org/html/2503.15983v1)实读方法、Tables 1–2 与 Results/Conclusions。新的是每 head 的可学 inhibitor 标量与 DistilBERT 上的层对齐；附加/ReLU 的算子直觉在作者常规服务器实测方向反转（能耗更高、吞吐更低，未披露硬件计数和详细协议，不能给幅度或预测 FPGA）。是具名设计反证，不因结果不好排除。原 [SLLM 同名原 PDF](https://openreview.net/pdf?id=AhU7OrtMVI#page=1)可从已索引首屏核同名首作者/次作者、Tiny paper；[主办方](https://www.sparsellm.org/home)的 03-05 AoE 通知、活动前公开承诺与 04-27 活动都不提供该稿发布钟点。现仅确认 03-21 原榜公告；同版公开起点未知，留缺口而非确定候选。未在已出现验证的 OpenReview 域另起绕行；只接受这条原帖的可核公开时标或同期官方稿记录，不扫描同会其余稿件。

## 系统分类补检

同一原始重放内按 `cs.DC/cs.OS/cs.PF` 分类标签提取 New/Cross 的 12 个题名，Replacement 交叉有 `gpu/accelerat/training/inference/serving/model/llm/kernel/scheduler/prefill/collectiv` 信号才输出（0 条）。分类补检不是逐条全文。#349 [通用集群调度 v1](https://arxiv.org/abs/2503.16166v1)实读题摘，使用 Google 的常规云作业轨迹估平均响应，讨论固定总算力下服务器数和分阶段集群，不提供 LLM 队列、请求/序列状态、KV 或 token/SLO 策略，按贡献作代表排除。不把其它分类都记为已扫完。

| 榜位 | 已独立准入 | 证据边界 |
| --- | --- | --- |
| New #144 | [ATTENTION2D v1](https://arxiv.org/abs/2503.15758v1)，3 + 3 + 2 = 8 | 把 Q 与 K/V 两维分给设备网格；需核精确 softmax 合并/反向通信、网格比例与 topology、A100/H100 的工作负载及相对 Ring Attention 的测量分母。v2 提交在 06-28，不能代本窗。拟 `TRAIN-TENSOR-PARALLEL`，与 `INFER-PREFILL` 比差唯一 owner。 |
| New #231 | [SPIN v1](https://arxiv.org/abs/2503.15921v1)，3 + 3 + 2 = 8 | 异构 draft 选择、请求拆分验证与 GPU pipeline 联合，在常规 target 验证约束下拟改变批内资源分配。需分拆无先验难度的 selector、分布保持/接受率、GPU 竞争和 TTFT/吞吐，不能把题摘约 2.28× 当普适。拟 `INFER-SPECULATIVE-DECODING`，不借后版。 |

SPIN `Comments` 指已接收 INFOCOM，触发精确会议工件，不扫会议：由 [IEEE 记录](https://ieeexplore.ieee.org/document/11044522)定位同题 DOI，用 [IEEE 存交出版社元数据](https://api.crossref.org/works/10.1109/INFOCOM55648.2025.11044522)实核 `published` 为 05-19、会议 05-19～22、记录 `created` 为 09-12；这些不是同版最早上线证明，但这里没有比 03-21 官榜更早的已确认公开承载。确认事件用 03-21 arXiv v1，不改日期，也不拿接受状态当公开。

另外实读原榜 #286 和 #441 的题摘：[iDynamics #286](https://web.archive.org/web/20250321051815id_/https://arxiv.org/list/cs/new#item286) 是可调微服务调用图、链路延迟与带宽的云边调度评估环境，未以 AI 训练服务状态 / KV / token 作为被测约束，按本项目贡献作代表排除。[Graph of Effort #441](https://web.archive.org/web/20250321051815id_/https://arxiv.org/list/cs/new#item441)仅取防御范围：提议用威胁模型作为资产优先级输入，摘要明确设计尚待经验验证；独立原件未取得，不用作攻击概率、风险校准或防御强度证据，不记录漏洞复现或自动化攻击路径。按防御范围排除、不计候选，原入口不重试；保留日后经验证的防御口径作为唯一新证触发。

## 架构编译与检索协作补检

从与上文 SHA-256 一致的原样回放提取原件 `Subjects`，按 `cs.AR/cs.PL/cs.IR/cs.MA` 交集去重。实际浏览 **25 New、1 Cross、12 Replacement** 题名，以架构/编译是否服务模型计算、检索/记忆是否改变模型或 Agent 边界、协作是否针对大模型为判断，不按 38 条逐篇入队。实读题摘的代表非候选：#142 CATCH 只以芯片尺寸、缺陷、I/O 与封装做早期通用 chiplet 成本设计，没有大模型负载约束；#125 是 Overcooked-AI 的多智能体 RL 队伍专门化，不是 LLM 协作的角色/状态/工具合同；#172 是通用空间编程语义，不是大模型编译或推理调度；#672 版本说明仅增加嵌入相关工作，题摘仍为综述，不作为新机制。#314 已在原 13 项，不重复计数。十个具体信号的续查如下；不扩至同类全文。

## 十条具名线索的作者处置

原样榜上 `#28/#44/#50/#70/#206/#310/#430` 是 New 的 v1 链接，`#643/#750/#754` 是 Replacement，分别精确链 v3/v3/v2。以下均已处置：六个新发和两个重要修订入选，两个排除，不留作者待审；八项的[正式证据及 Books 比差](EVIDENCE.md#作者正式续批-e)等独立回签。既有 13 项独立结果及两个 POST 继续有效。

| 榜位 | 作者处置与日期/贡献停止点 |
| --- | --- |
| #206 [Typed-RAG v1](https://arxiv.org/html/2503.15879v1#S3) | 2+2+2=6：直接 RAG 在多方面问答中不能保证覆盖，按题型拆问、定向找证据，是否采纳要看同 scorer 的收益与反侧。03-21 是已确认论文公开公告。[NAACL SRW 同名五作者接收页](https://naacl2025-srw.github.io/accepted)只列身份，[日程](https://naacl2025-srw.github.io/)的通知、交稿、poster 均非论文公开。[作者仓](https://github.com/TeamNLP/Typed-RAG)把 03-13 记为接收、03-20 记为 paper/code available，论文只指 arXiv/HF 同一条，不另给更早公开正文和带区时间。[早提交](https://github.com/TeamNLP/Typed-RAG/commit/6fb520aa2f0c5314841a27e07e75e2be523bc4bf)有实现和实验目录，[03-14 修改](https://github.com/TeamNLP/Typed-RAG/commit/6dc14dd44b071fd5121d6d39db0e0e6cfc301644)不含论文；提交时间不是仓公开时间，也不以代码代论文。[ACL XLLM 2025-08 条目](https://aclanthology.org/2025.xllm-1.14/)为同作者后续工件，不反向使用。 |
| #310 [RAG-Tuned-LLM v1](https://arxiv.org/html/2503.16071v1#S3) | 3+2+2=7：索引与长上下文有局部/全局反侧，GraphRAG 生多粒度训练对再由 LoRA 内化，是否替换读取仍要预算及旧能力回归。 |
| #44 [SymLLM v1](https://arxiv.org/html/2503.15540v1#S3) | 2+2+2=6：整段重试失败时，以可执行候选构造新 I/O 约束而非仅改反思文本，在 PBE 难例是可审恢复替代；不等实际业务中泛用计划。 |
| #70 [Code Data Profiling v1](https://arxiv.org/html/2503.15571v1#S4.SS3) | 2+2+2=6：离线制规则和线上确定性抽取让跨语言 profile 不需逐样本 LLM；跨语法范式失配与无训后验收均保留，不把 profile 当数据 utility。 |
| #430 [CaKE v1](https://arxiv.org/html/2503.16356v1#S3.SS2) | 2+2+2=6：单事实编辑不会自动传播到多跳消费，定向合成跨跳训练有局部可验收益，旧能力和不同逐跳指标不等价；只读 WIP v1。 |
| #50 [Prompt Flow Integrity v1](https://arxiv.org/html/2503.15547v1#S4) | 3+3+2=8，只核防御：无权限边界的共享上下文不能把观察升级为执行授权；用分离信任域与执行前校验后，安全完成率和正常任务效用必须分账。以原榜 v1 §4–6 与汇总评价为止，未采原型复现、攻击方法或工作流。 |
| #643 [OpenCoder v2→v3](https://arxiv.org/html/2411.04905v3#S2.SS1.SSS1.Px5) | 重要纠错：v3 §2.1.1 校正采样前 Java/HTML；§6.1 Table 9 增两项保留比例，支持改算数据口径，不改采样后体积或实测增益。不重计早版。 |
| #754 [Search-R1 v1→v2](https://arxiv.org/html/2503.09516v2#S3.SS1) | 重要纠错：PPO/GRPO 两式 ratio 的比较策略换为 rollout `pi_old`，KL 仍是 reference；§4.2 增基线说明、Tables 2/4 未换结果。只计当日修订，[03-14 v1](../../14/README.md#search-r1)不重复。 |
| #28 [Towards Computer-Using Personal Agents v1](https://arxiv.org/html/2503.15515v1#S6) | 排除：§§5–7 是个人知识图谱受控读取、互操作与协作路线图，未给可验证执行实现或防护对照，不能当安全机制。另外[同题同作者大学存档](https://openaccess.city.ac.uk/id/eprint/34788/)提供同题稿全文，`Date available in CRO` 为 03-12 08:26（非仅 01-31 月底活动标签），确有窗前公开承载；不移动或补写任何旧日。 |
| #750 [Shedding Light in Task Decomposition v2→v3](https://arxiv.org/html/2503.08738v3#S4) | 排除本窗重要修订。原榜实际 v3；与 [v2 §§3–4](https://arxiv.org/html/2503.08738v2#S3)逐结构比较，ExeDec/重新生成子目标模型、两 DSL 的设置和结果/局限核心文本未变，附录 D 对照也未变；无新可采实质差额。[作者机构公告](https://www.isse.tu-clausthal.de/en/about-us/news-overview/news-detail/7-papers-accepted-at-iclr-2025-main-conference-and-workshops)只证 workshop 接收，不能升为新机制或日期。不重开原论文或已受限 OpenReview。 |

这十项无新增作者可执行队列或真正外缺。其余先前精确外部保留仍在；不重开 #264/#345/#441，不以此声称全学科零遗漏。
