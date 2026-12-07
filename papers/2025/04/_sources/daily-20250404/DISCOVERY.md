# 2025-04-04 Daily：作者来源与首批准入

本窗北京时间 2025-04-03，日报作者记录，不是独立签收。仅本日，非今日/Weekly；不访问混元、不用 Catchup、不绕验证。

## 同期官方原榜与日期

- [04-03 CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250403&to=20250403&filter=statuscode:200&output=json&fl=timestamp,original,statuscode)限定官方 `arxiv.org/list/cs/new`。`20250403000026` 虽是 04-03 UTC 抓取，实际页头仍为 Wednesday, 2 April，不采用。实取 `20250403025632` 与 [20250403031332 原样响应](https://web.archive.org/web/20250403031332id_/https://arxiv.org/list/cs/new)皆为 Thursday, 3 April 2025，两个抓取皆处北京时间本窗。展开响应 SHA-256 `a42f2be95a1375f6eafd0e06753ad4983e9197e478d56a10b48002289e141ab1`，New 417／Cross 40／Replacement 275，实际解析 732 个唯一 arXiv ID。时间是快照时刻，不是发稿时刻；榜头确认该组公告不是把提交日归档。
- 宽榜供从训练、推理、模型、Agent、多模态等主题取得线索，第一轮已用长上下文/KV、测试时推理、量化、蒸馏、MoE、世界模型与语言动作术语浏览命中标题。按题摘与机制决定是否进入审阅，不因词命中入选；可见而尚未读题摘的线索不是已完成候选。待补不靠术语的标题切片。

## 首批准入交接

给非本日作者：先复核原榜、四个精确 v1 完整题摘、两个代表排除与 PaperBench 去重。不签证据/Books 或整个窗口；在通过及必要纠错落盘后方按合同展开。原榜计数只是发现量。

| 榜位 | 本日事件 | 拟准入或裁决 | 校准限界 |
| --- | --- | --- | --- |
| New #108 | [ThinkPrune v1](https://arxiv.org/abs/2504.01296v1) | 6：部署裁尾无法调整策略；逐轮 RL 在更紧 token budget 下不给未完成轨迹奖励，改变训练对预算的响应 | 对照运行时提前退出、单阶段与迭代，训练费用和离域长度不混入；不因 headline 报倍数 |
| New #118 | [Adaptive Rectification Sampling v1](https://arxiv.org/abs/2504.01317v1) | 6：固定地延长每条轨迹有浪费；过程打分触发具体步骤的反思 | 检查 PRM 的阈值、触发与回归所需总预算，不能把过程分当正确性权威 |
| New #287 | [InfiniteICL v1](https://arxiv.org/abs/2504.01707v1) | 7：超窗历史通常丢弃或检索；原文把任务知识先提取再写入参数，改变长期状态身份 | 核写入选择、保真反例、跨轮覆盖及训练成本，不能借标题批准所谓无限 readback，也不把权重等同 KV |
| New #404 | [OpenCodeReasoning v1](https://arxiv.org/abs/2504.01943v1) | 6：把训练轨迹执行过滤视作唯一质量闸门可能牺牲题目/答案覆盖；具名实验可检验这一选择 | 区分是否去掉题、轨迹分布和匹配训练预算，不能用训练对照解除上线执行/正确性核验 |
| New #208 | [Test-Time Alignment for Tracking User Interest Shifts in Sequential Recommendation v1](https://arxiv.org/abs/2504.01489v1) | 代表范围排除：完整摘要限定于序列推荐兴趣迁移，设计和三组评测都依赖 next-item 任务 | 不否定 test-time learning 的价值；仅在发现有通用大模型更新/恢复合同的源内对照时重开 |
| New #3 | [Mesh Compression with Quantized Neural Displacement Fields v1](https://arxiv.org/abs/2504.01027v1) | 代表范围排除：网格压缩码率是对象，不能因标题含 Quantized 就当大模型低比特执行 | 不是 LLM 权重/activation/KV 量化；仅当材料给大模型生命周期或通用多模态 codec 的新消费者界面才重开 |

## PaperBench 去重与具名下一步

- #350 [2504.01848v1](https://arxiv.org/abs/2504.01848v1) 的 arXiv 事件在 04-03 New，题摘与 [OpenAI 官发](https://openai.com/index/paperbench/)同为 20 篇、8316 个可打分节点及 judge 另验；[原报告](../../03/README.md#paperbench)以官方 RSS 的 `Wed, 02 Apr 2025 10:15:00 GMT` 即北京 04-02 18:15 档归。此处只做同核心去重，不重跑其证据或更改候选日。
- **#529 MagicDec 具名修订作者排除。** 精确 [v4](https://arxiv.org/html/2408.11049v4)→[v5](https://arxiv.org/html/2408.11049v5)；版本元数据显示 v5 04-02 01:58:38 UTC 提交，公告归所见 04-03 Replacement。结构化对比正文段、标题、表行、图注两版各 242 块，MathML 各 128 项一致；唯一正文块变化在致谢增加 Li Auto 支持，并非 verifier 成本、测试协议或可用性重大变化。未对独立图像字节、二进制 artifact 或许可做等同宣称，不重收既存机制。

## 本窗补检与接续

- 首批四项、两个代表排除和 PaperBench 去重已有非作者 [INDEPENDENT](./INDEPENDENT.md)；不重核准入。作者[精确 v1 证据及 Books 比差](./EVIDENCE.md)已落盘，交后续非作者核证。未申请共享 Books 写入。
- 追加标题切片使用 `language model / agentic / transformer / latent / parallel / throughput / sparse / compiler / decode` 等混合主题；实际读了 #31 重复机制、#92 Plan-and-Act、#123 Slow-Fast、#128 C2R、#306 Style over Substance、#351 技术安全官发同族、#352 Code Red、#379 STAR-1、#394 Reversal Curse、#399 ILLUME+ 的完整榜摘。C2R、Slow-Fast、Style、Reversal 的局部采用差额以及安全相关项有实质线索；待完成精确版本、去重及下一批作者定案，不把此清单计为已独立候选或 `732` 项正文队列。

### 下一批有界准入交接

- **#128 [C2R 精确 v1](https://arxiv.org/html/2504.01337v1#S3)，拟 3 + 2 + 2 = 7。** 原路由允许专家广泛共选，单 expert 负载均衡不能代表跨设备重复传同一 token 的程度。§3.3–3.4 将 per-layer 共选约束、原模型权重再训和同设备专家复用连起来；与只放置专家不改路由不同。§4 首检有原 top-k、随机共选约束等对照；还要拆实际 A2A/模型速度、理论或投影、EP 配置、质量分项反侧。先交独立准入，未完成深入和 Ch21/36 唯一 owner 对比。
- **#123 [Slow-Fast 精确 v1](https://arxiv.org/html/2504.01328v1#S3)，拟 3 + 2 + 2 = 7。** 预先全压缩会删指令相关细节；这里自注意力读压缩总览，文本 query 可通过额外跨注意力读取保留的未压缩视觉 token。§4 Table 3 在同组消融中 cross-only 49.5、slow/fast 均有的 58.3（直接采样）或 60.7（时间池化）；与 64→16 的压缩仅自注意力 56.1 比也不是等物理费用。还须核资源、驻留/投影开销和 Ch23 确切差额。先交准入，不采摘要的普适倍率。
- **#101 [PORAG/ATLAS 精确 v1](https://arxiv.org/html/2504.01281v1#S3) 暂不纳候选。** 摘要的「无额外训练」不能描述 §3.1 的 QLoRA 和 reward heads 训练；§4 的对照有固定触发门、无过滤等切片，但尚未核清组合成绩能否单独为无需重训的 ATLAS 策略作证。接续仅核 §3.2、Table 7 与实际条件，避免靠全系统分数给 CRITIC 或 test-time scaling 记账。
- **#351 具名安全报告同族跳过。** [DeepMind 04-02 官文](https://deepmind.google/blog/taking-a-responsible-path-to-agi/)明确介绍同题技术报告，[_sources 前日的定点记录](../../_sources/daily-20250403/SOURCES.md)已领此事件。#351 的当日 arXiv 出现不作新的安全发布，也不宣称前日已完成。不记录可能帮助复现滥用的操作。#352、#379 的当窗安全证据仍须单独核失败条件、误报/漏报或能力反侧，不因 #351 去重代替。

### 具名机制与安全证据定案

- **#101 PORAG/ATLAS：作者排除。** 实读 [v1 §3.1–3.2、Tables 5–7](https://arxiv.org/html/2504.01281v1#S3)。PORAG 有 QLoRA、训练和奖励头，ATLAS 是另一层推理期触发／查询设计。Table 5 的单层替代、固定门和不做语义过滤在 PORAG+ATLAS 组合内有局部对照，不是固定原底座、对齐额外检索和生成预算的独立门控收益。Table 7 的 `0.8/0.5` 比 `0.9/0.5` 的 Joint F1 更高（71.32 vs 67.84），Joint EM 却更低（45.29 vs 55.26）；不从其中选跨指标默认。与现有 Ch76 动态检索相比，实际增量仍是局部触发信号选择，未支持值得独立保留的成本／正确性边界，不收组合分数。若补来固定底座和同检索预算的独立门控实验才定点恢复。
- **#352 Code Red：作者排除，留安全测量边界。** [v1 §§3.2–3.4、4.4–4.6、6.9.3](https://arxiv.org/html/2504.01850v1#S3)刻意排除含糊与双用途请求；三人复标 1,000 个输出，人工组内 Krippendorff `α=0.95`，但短警告漏判、无害回答与拒绝仍混淆。自动分类是文本标签，不是执行验证；原文明确无法区分不工作和可运行的输出，且无同口径正常用途控制可估误拒。可作为拒答／文本安全评价的局部实例，不支持新增运行安全判断或较稳的模型选择，不采排名或操作性材料。[窗前 Zenodo](https://zenodo.org/records/14930306)为同题 replication 软件，不当同版论文；论文日期无须为排除继续追查。若有良性配对和独立结果验证，才重开方法判断。
- **#379 STAR-1：作者准入 `2+2+2=6`，按安全反侧深入。** [精确 v1](https://arxiv.org/html/2504.01903v1#S4)可见的同基座含／去安全推理反侧因模型类型不同而翻转，另有良性补训降低误拒却使安全均分回落。采用结果与 Books 仅报告见 [作者证据](./EVIDENCE.md#star-1--250401903v1安全反侧深入)。不采用安全数据样例、晚版或风险操作。待独立核准入及正文投影。
- **Multi-SWE：作者准入 `2+2+2=6`，标准、仅报告。** 04-03 采用的是具名开放事件而非晚出的 arXiv。不同生态的不只是样本语言，还包括基线版本、依赖工具链、测试结果与训练／评测资产身份；固定快照的结构与单 repo 反例已见 [来源实核](./SOURCES.md#multi-swe-bench-发布线索)。待独立核采用范围，不追跑实现或全库比对。

### 下一组定点交接

作者重取 04-03 官榜原件，结构化定位到 #31、#92、#306、#352、#379、#394、#399；732 个原榜记录只用来匹配指定 ID。以下四项是已准备的准入交接，未计入当前九项完成证据，待独立校准后进入正式审阅；不是把其他榜项全加入待办。

- **#31 [Repetitions are not all alike v1](https://arxiv.org/html/2504.01100v1)，拟 `2+2+2=6`。** 若自然续写循环和 in-context 诱发循环对相同干预的反应不同，按重复字面统一施加惩罚就可能误治。只核论文的自然／诱发人口定义、相同模型和干预切片、混杂与反侧，再比 Ch20；不从 attention head 相关性推通用根因。
- **#306 [Style over Substance v1](https://arxiv.org/html/2504.01738v1#S4)，拟 `2+2+2=6`。** Tables 1–2／附录 C–D 给完整轨迹、仅答和替换末答：Llama 3.2 3B MATH500 的正确合成轨迹 64.2、末答错误 48.2、仅答 40.6、原模型 36.4。错误组保留前段近似正确推导；仅答另来自 ST，教师和长度不齐，不能称隔离纯风格或证明错误监督有效。准入命题锁定为末答过滤与轨迹内容不能互相代签，再比 Ch27/33。
- **#394 [Reversal Curse v1](https://arxiv.org/html/2504.01928v1#S2)，拟 `3+2+2=7`。** Table 1 的普通 Transformer 在抽象实体输入下已能在留出逆向关系上取得非平凡 MRR，反驳不带表示前提的「必不能反转」。下一步核 §§2–4 的字符串实体、JEPA、记忆层对照及规模、随机／正向反侧；不把可解性结果写成真实 LLM 的唯一失败机制。
- **#399 [ILLUME+ v1](https://arxiv.org/html/2504.01934v1#S3)，拟 `2+2+2=6`。** §§3.1–3.3 的连续双路输入、语义后接像素的离散输出和独立扩散解码是三个不同合同。Table 6 只用同消融人口区分表示、生成和理解分项；继续认定与原 ILLUME 的角色不同，并比 Ch23/24，需把额外扩散、多码本和训练费单列，不从生成质量推出理解或编辑统胜。
- **#92 [Plan-and-Act for Interactive Agreement v1](https://arxiv.org/html/2504.01252v1#S4)，作者排除。** 与 03-14 的同名 planner/executor 不是同家族。§IV–V 的核心对照是从同一 HRI skill 删机器人当前动作说明，导致等待与重复动作；四个 engage 情境没有等状态信息的成熟控制器、不同动作授权或更多环境对照。它是现有观察和执行状态分责的局部应用，不支持新通用 replanning、闭环安全或状态契约。

### 有界主题补检与停止点

- 重取 [04-03 原始 CS 三段](https://web.archive.org/web/20250403031332id_/https://arxiv.org/list/cs/new) 完整响应，2,171,210 bytes、SHA-256 `a42f2be95a1375f6eafd0e06753ad4983e9197e478d56a10b48002289e141ab1`；按题目和实际分类筛 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，与先前长文、低精度、蒸馏、强化学习及具名补检合用。末次三组分别为：`speculative decoding / paged attention / KV cache / model serving / inference engine / continuous batching / tensor/expert/sequence parallel / all-to-all / GEMM`；`retrieval-augmented / agent memory / tool calling / tool learning / multi-agent collaboration / web agent`；`world model / vision-language-action / diffusion language model / vision/multimodal tokenizer / block diffusion`。得到 #101、#128、#155、#164、#344、#370、#403、#529、#642 共 9 个不同 ID；#101、#128、#529 沿用，余项读题摘和有实质信号的证据。另不按关键词读 Cross #418–435 的 18 个连续标题；#430 题摘显示是传感器内运动预测，未形成大模型/VLA 的状态或执行合同，作为代表范围排除保留。一次传输超时截到 265 个完整记录，未用截断件判断；同一已可读入口完整响应恢复后停止。无论原榜或切片都不宣称零遗漏。
- **#155 [Online-Mind2Web / WebJudge v1](https://arxiv.org/html/2504.01382v1#S4)，作者准入 `2+2+2=6`。** 把环境截图与动作轨迹作测量证据，而非让 Agent 自报完成；Tables 2–3 的同任务人工对照能分离高一致率和成功率高估。正文只用固定 v1、公开测试协议和汇总，不涉及操作性轨迹。
- **#164 [ToolACE-R v1](https://arxiv.org/html/2504.01400v1#S3)，作者准入 `2+2+2=6`。** 同模型有界重复生成的停止标准可以降低部分迭代，却不证工具真执行；Table 3 有同模型不反思对照和选样组件反向消融。与早期 ToolACE 数据配方区分，不把旧训练数据重复报新。
- **#344 [LRAGE v1](https://arxiv.org/abs/2504.01840v1)，作者排除。** 完整题摘核到语料、检索、重排、模型和指标的五轴 GUI/CLI 实验，三语言对照仍限定法务评估；未给一般可迁移的 evaluator 或控制混杂的新协议。相对一般 RAG evaluation 的差额是行业适配，不按 RAG 关键词入选。
- **#370 [CoRAG v1](https://arxiv.org/html/2504.01883v1#S3)，作者准入 `2+2+2=6`。** 与同名链式/混合检索稿不是一作；共享训练 passage store 和 FedAvg 的证据是改变语料加入政策，而不是线上共享访问或隐私。原榜 New 已核；arXiv Comments 的「NAACL 2024」与同题同作者的[原始 ACL Anthology](https://aclanthology.org/2025.naacl-short.23/)冲突，[主办方](https://2025.naacl.org/)明确记该 2025 论文集 04-29 开放。只采用已证的 04-03 arXiv v1 事件，不用会议月份或 DOI 登记断言全球首公开。
- **#403 [WoTE v1](https://arxiv.org/html/2504.01941v1#S3)，作者准入 `2+2+2=6`。** 保留该工作是因为对同一候选评分器给了加入预测状态的对照，不是仅换驾驶场景。分 NAVSIM 预测状态消融、CARLA 闭环和真实物理执行；仅报告受限状态读口。
- **#642 [TS-RAG v1](https://arxiv.org/html/2503.07649v1) → [v2](https://arxiv.org/html/2503.07649v2)：具名修订排除。** 04-01 21:23:59Z 为 v2 提交，当期 04-03 为实际 Replacement。取两版精确 `<article>`，规范版本链接后对段、标题、表行与图注（162/163 块，各 59 MathML）；唯一成组可见正文差异是引言相关工作把一段拆二并补 TimeRAG/RATD/RAF，未见方法、表格或主要结论变化。未比较图像二进制或 repo；新引用不算本窗重要修订。
