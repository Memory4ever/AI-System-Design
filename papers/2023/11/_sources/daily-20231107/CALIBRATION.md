# 2023-11-07 Daily：非作者首批准入校准

复核者：11-12 至 11-16 作者子任务（非 11-07 作者）。首批范围见下；另增第二批与高信号排除的确版回执。窗口 2023-11-06 BJT，执行 2026-12-11。不改 11-07 正文、不签 §6。

## 日期与发现范围

- 解压并复算 [同期原榜](raw/arxiv-cs-20231106151404.html.gz) SHA-256，匹配 `5a25725a31207d01911a73f179c49aeb6d562db4bda51045e830d9d397fe924f`；总数 456，New/Cross/Replace 三处均写 Nov 6，实际读了 New #1/9/13/25/28/37/51/58/63/103/122/125/168/191/195 的完整题摘。按 [同期官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md) 复算 11-05 20:00 EST = 11-06 09:00 BJT，快照 11-06 15:14:04Z 对应 11-06 23:14:04 BJT；据榜确定当窗 arXiv New 事件，不能据此认证其他平台全球首发或精确发布时刻。首轮相关主题有界，宽表不是逐项审阅队列；未复核其余 New、Cross、Replace、机构全覆盖。
- 结论：12 项具体贡献理由均可进入对应证据路线；其中 #37、#168 有具名早稿入口，保留当窗 arXiv 事实，但首公开归属做下述定点核。#1、#122 排除同意，#63 从未决定改为建议拟准入。并非 13 个已验收候选。

| 原榜 | 校准与下一关 |
| --- | --- |
| #9 [FAITHSCORE v1](https://arxiv.org/abs/2311.01477v1) | 保留 6：不是新增多模态榜单；抽原子命题、验图像的过程改变失败定位。拆开原子分解质量、视觉验证器和人评，reference-free 不等无验证模型。现页有后版，证据绑定 v1。 |
| #13 [ComVint v1](https://arxiv.org/abs/2311.01487v1) | 保留 5：分阶段合成复杂指令是数据制备机制，而非只增加样本。题摘给四模型适配，仍需等量及切片对照，不预认复杂度独立因果。现页有后版；v1 证据不得由当前仓库 README 替代。 |
| #25 [Divergent Token Metrics v1](https://arxiv.org/abs/2311.01544v1) | 保留 5：对齐基准后显式定位生成轨迹首次分岔，解释维度不同于平均 PPL。只测分岔，不把语义等价判为损失，也不能把单组件筛选外推到组合剪枝或净收益。 |
| #28 [Instruction Distillation v1](https://arxiv.org/abs/2311.01555v1) | 保留 6：教师成对比较与在线逐项评分分开，跨训练和检索成本。单算在线排序可省请求，不等蒸馏校准、全部输入输出 token、索引和端到端时间都变好。 |
| #37 [Shallow Transformers v1](https://arxiv.org/abs/2311.01575v1) | 贡献成立，保持 5 的建议：有限宽度、浅 encoder 和特定缩放/初始化给出充分条件。查精确假设、优化目标和证明，不把有限条件当深 decoder。开放日期疑点见下。 |
| #51 [FLAP v1](https://arxiv.org/abs/2311.01615v1) | 保留 5：可见音频 token 与跨模态对齐/重构目标分责，文本增广是额外变量；R@1 不能证明遮盖单独有效或部署推理收益。 |
| #58 [RTP v1](https://arxiv.org/abs/2311.01635v1) | 保留 7 深审：轮转分片、分区计算和参数通信时序是独立于框架的设计选择。核 v1 分片/梯度归属、Flyweight 适用域、对照的设备数与峰值内存；区别接近 DDP 性能和提高吞吐。 |
| #103 [SAC³ v1](https://arxiv.org/abs/2311.01740v1) | 保留 6：同采样结果一致不够，引入问法和模型两条可分别观测的轴。核是否语义等价、模型相关错误与 base rate；并非事实验证保证。现页有后版，不把出版稿替换为 v1。 |
| #125 [AFPQ v1](https://arxiv.org/abs/2311.01792v1) | 保留深审：正负分别设尺度，非学习到更强 kernel；存储比较基线是非对称 INT，而非所有 FP 表示。耐久分 3 需以稳定表示边界（非一个模型的分数）支撑；即使定为 2，仍可因明显的量化设计边界深审。 |
| #168 [Simplifying Transformer Blocks v1](https://arxiv.org/abs/2311.01906v1) | 贡献成立，保留 8 方向：删组件的成立条件来自信号传播与特定联合配置。v1 的节标题、实验分项、摘要吞吐描述与 [2024 v2](https://arxiv.org/html/2311.01906v2) 必须分开；只核差异影响当窗主张，不从会议稿倒填原版。开放日期疑点见下。 |
| #191 [Benchmark Leakage v1](https://arxiv.org/abs/2311.01964v1) | 防御范围保留 6：可复核的分数膨胀反证与数据来源/判分职责是评价边界，不收可用于规避审核、操纵成绩的流程、参数或数据细节。结论按受控的评估范围，不泛化到所有基准。 |
| #195 [ProSG v1](https://arxiv.org/abs/2311.01981v1) | 保留 6：把 prompt 表示转为序列专有的临时低秩参数变动，不是增加显式 KV，也不是永久权重写入；需核对基准边界及多请求 adapter 隔离与成本，后两者不可写成已验证。 |
| #63 [MARRS v1](https://arxiv.org/html/2311.01650v1#S2) | 建议随证据核拟准入（2+1+2=5，AGENT-CONTEXT Ch75）。§2、2.3：实体 ID + 引用 span 保留可消费的绑定，rewrite 是可独立消费的 query；原 query 仍保留，两分支可独立执行；检测器给更贵的消歧路径作门。§4 Table 2 是组件指标，并未签整体延迟或隐私，也不等于现代 LLM/VLA。Apple 作者页只写 Nov 2023，不构成更早日反证。 |
| #1 [Creating Trustworthy LLMs v1](https://arxiv.org/abs/2311.01463v1) | 同意排除：医疗场景建议与未来展望，题摘未给可改变通用模型/系统选择的新支持。只核范围，不取医疗细节。 |
| #122 [TCM-GPT v1](https://arxiv.org/abs/2311.01786v1) | 同意排除：任务与证据人口均为专域数据上的既有 LoRA 路径，不能反向认领一般训练新机制。不展开医疗数据、技术流程和结论。 |

## 定点日期疑点

- #37：[Warwick 作者机构库](https://wrap.warwick.ac.uk/id/eprint/180822/) 分列接受 09-24、该库首个 Open Access 11-08、正式发表 12-10；接受不是公开。该库指向 [OpenReview 8ZveVHfmIE](https://openreview.net/forum?id=8ZveVHfmIE)，页面验证挑战、Notes API 403；[NeurIPS 征稿](https://neurips.cc/Conferences/2023/CallForPapers) 说明接受稿对应评审公开政策，不给本件公开正文时刻。定点取该 forum 的首次 public-readable 版本/存档，若早于窗，判定 arXiv v1 是否有实质 delta；不能因接受时间自动排除。
- #168：[OpenReview RtDok9eS3s](https://openreview.net/forum?id=RtDok9eS3s) 是同作者同名根稿线索，页面验证挑战、Notes API 403；[ICLR 2024 作者指南](https://iclr.cc/Conferences/2024/AuthorGuide) 带 11-10 Review Release，投稿截止与评审公开时间不分别等于本稿正文的首次公开。定点恢复具名 forum 的首个公开 PDF 和公开标志；拿不到时标出该日期限制，不把当前相邻版本日期倒写。
- 非本首批两项线索（供作者，未入选）：[OpenAI DevDay 公告](https://openai.com/index/new-models-and-developer-products-announced-at-devday/) 的 1pm PT 是功能 rollout，不是正文发布时间；对应 11-07 BJT。应拆 keynote 首公开与实际功能生效，只在同事件得到带时区的原始依据后归档。[Yi 作者仓 README](https://github.com/01-ai/Yi/blob/main/HUGGINGFACE_README.md) 与 [Yi-6B-200K 当前卡](https://huggingface.co/01-ai/Yi-6B-200K/blob/main/README.md) 的 11-06/11-05 冲突真实；HF commits API 的 main 默认仅返回最近 50 条，空的 2023 筛选不能关闭，而 [34B 被指为旧版的树](https://huggingface.co/01-ai/Yi-34B-200K/tree/069cd341d60f4ce4b07ec394e82b79e94f656cf) 现见文件元数据已有 11-21 重写，不能直接替 11-05/06 的公开证据。恢复应取两模型更早的权重/索引及可证外部可见的公告，不把 git 对象创建时间当首公开。

首批只改本独立回执。后续复核见第二批；稿件合并、实际 Books 决定与全部来源停止点仍需按正文的最终状态验收。

## 第二批确版校准

重读当日入口、[交接题摘](DISCOVERY.md#第二批题摘与日期校准交接)、[作者证据](SECOND_EVIDENCE.md) 和 [Replace](REVISION_REVIEW.md)，另解析同期快照 893,976 字节、456 项，SHA256 同上。下表独读榜中 12 项完整题摘与精确 v1 的所列章表；不是重跑首批，也不是全榜背书。以 11-06 09:00 BJT 为同期 arXiv **名义**发布时点；早版提交、制品已入库与当时公众可读取分别判断。

| 原榜 | 独立判断与后续 |
| --- | --- |
| #34 [SeqMatch v1](https://arxiv.org/html/2311.01570v1#S5) | 保留 `2+1+2=5`。§4–5/Table 1 固定每类样本数不是等总算力；§5.4 也承认顺序蒸馏可能令总训练时间增至约两三倍，IPC=1 未测。只支持按准备阶段组织合成集，不能承诺端到端省费。 |
| #38 [MetaReVision v1](https://arxiv.org/html/2311.01580v1#S4) | 保留 `2+1+2=5`。§3–4/Table 1 COCO/VLBERT novel pair：无 retrieval 的 MAML 9.03%，普通 Top 4 11.15%，diverse 4 为 13.50%；object accuracy 改善不相称。拆分在配对样本与本次任务数据层，不能证明 VLM 预训练没见过；每 episode 要取 support 并适配，不等只检索免训练。 |
| #79 [DFKD-T³ v1](https://arxiv.org/html/2311.01689v1#S5) | 保留 `2+2+2=6`。Tables 1–2 同用 Wiki 的 CoLA MCC 22.73→35.66，仍低于有原数据的 Vanilla KD 44.21；其中 Table 1/2 对 OOD KD 标准差印法有差，正文用点估计即可。这是借通用语料和教师合成任务监督，不是无数据或替代已知原始训练集。 |
| #95 [CaRot v1](https://arxiv.org/html/2311.01723v1#S3) | 保留 `2+2+2=6`，仅通用 ImageNet 分类。Table 2 更新间隔 500→1000，OOD accuracy .6197→.6266、ECE .1093→.0781，但 ID ECE .0395→.0511；更新很快或只看准确率都不能认证 OOD 校准。正表和事后温度缩放列须分开。 |
| #99 [Proto-lm v1](https://arxiv.org/html/2311.01732v1#S5) | 保留 `2+1+2=5`。Table 1 的示例 BERT-base MNLI 84.0 对 84.6；Table 2 的 SST-2 三名标注者按原型复现决策 90.0%、LIME 87.3%，是人可模拟性，不能代模型内部因果解释或开放生成证据。 |
| #112 [TinyFormer v1](https://arxiv.org/html/2311.01759v1#S4) | 保留 `2+2+2=6`。§IV/Fig. 11 同一个稀疏模型对照两个实现，目标 MCU 为 STM32F746；正文介绍的 3.9 秒与 runtime 段的 3.8 秒不混作一个精确配置。局部最高倍率不等端到端；准确率、Flash、SRAM、索引与实际算子需分别验。 |
| #115 [PPTC v1](https://arxiv.org/html/2311.01767v1#S4) | `2+2+2=6` 技术判断成立，日期边界见下。Table 1 GPT-4 的创建 turn/session 75.1/22.7，编辑 turn/session 38.1/6.0；两类任务和两个分母都不能混报。Table 2 ToT 编辑 session 为 4.0、token 高于 baseline，不由单步改善推出会话有益。 |
| #118 [Point Diffusion Implicit Function v1](https://arxiv.org/html/2311.01773v1#S4) | `2+2+2=6` 技术判断成立，首公开另核。Table 2 同一场景未用二模块/只背景/只 diffusion/完整是 9.28/21.05/22.93/27.58 PSNR，Table 3 是另外的三场景总体；按场景训练，不进 World Model，不由减采样推出净时延。 |
| #128 [Diffusion Generalization v1](https://arxiv.org/html/2311.01797v1#S3) | 受限深入 `3+2+2=7` 成立。§2、Theorem 1 是紧支撑等条件下的随机特征 score、固定特征只训练读出和目标到所学分布的 KL；Theorem 2 另作一维单位方差双高斯及 mode separation，不能拼作任意高维界。有限样本/特征项随优化时间增长而逼近项变化，不保证任意早停或真实文本/图像系统。首公开边界见下。 |
| #133 [FETV v1](https://arxiv.org/html/2311.01813v1#S5) | `2+2+2=6` 技术判断成立，日期边界见下。619 提示、四生成系统；§5/Table 2 样本级对齐的相关系数与分布质量/整体视觉质量不是一个分母，少类别的人评相关性也不认证真实时序。不要把 UMT 改善写成普遍可靠。 |
| #184 [HICL v1](https://arxiv.org/html/2311.01949v1#S3) | 保留 `2+1+2=5`。Table 1 同为 5 个示范的 GPT-3.5/DPR，标准到 HICL 平均 EM 49.22→51.44；Table 2 的 HER 是另外的离线选例器变化。等示范数不等调用费或证据可信，标准 ICL 仍是低成本基线。 |
| #193 [Language of Prompting v1](https://arxiv.org/html/2311.01967v1#S5) | 保留 `2+2+2=6`。Table 5 同 LLaMA-30B 的 PPL/准确率 Spearman：SST .23、IMDB -.17；任务、模型、相关系数都不能互换。覆盖所选同义改写、措辞与分类协议，不证明只要语义近似便处处性能相同。 |

### 日期与家族改判

- **#115 PPTC：** 同窗 [05:22:08Z 仓库档](https://web.archive.org/web/20231106052208id_/https://github.com/gydpku/PPTC) 已回放。窗前 [10-30 05:27:18Z 确版 README](https://github.com/gydpku/PPTC/blob/5d56c1681cc621fbc78454756369e6e416d967aa/README.md) 已有 PPTX-Match 属性/相对位置、单轮/全会话和九模型结果入口，不只是建仓；但 GitHub 当前 commit clock 不能证明窗前公众读到。可确认当窗 arXiv v1 的论文事件和仓库已可公开枚举；**不宣称评估机制全球首发**，旧制品不单独计。若保守按首次公开去重，隔离这项直至出现窗前可访问原件/公告，再比较 Table 1 的评测差额。
- **#133 FETV：** 同窗 [02:46:29Z](https://web.archive.org/web/20231106024629id_/http://github.com/llyx97/FETV) 和 [05:47:26Z](https://web.archive.org/web/20231106054726id_/https://github.com/llyx97/FETV) 两档均实取。作者 [10-17 确版 README](https://github.com/llyx97/FETV/blob/2ce0ea9c86520ef95155908d9df82522d1b8307f/README.md) 与 [HF 数据帐本](https://huggingface.co/api/datasets/lyx97/FETV/commits/main) 证明 06-14 已有具名数据对象，HF 当前 `private=false` 不是六月访问记录。[同题 NeurIPS 论坛](https://openreview.net/forum?id=yWpY5I3XyX) 的 PDF 身份可辨，不从搜索抓取日期推公开日。只报本日 v1 榜事件，若要采“新基准/新机制”先取得窗前 public capture 或可定日同稿；再核 §5 人评及两种诊断是否已公开。不把 06-13 仓创建当作日期证据。
- **#118/#128：** [Point Diffusion](https://openreview.net/forum?id=k8U8ZijXHh) 与 [Diffusion Generalization](https://openreview.net/forum?id=hCUG1MCFk5) 有具名同会稿，但独立重取 Notes 返回 403；正式会议页不提前确证。保留 v1 实质和当窗榜事件；若日报要求首公开确定，则在 §5 隔离，按“具时钟且当时可读原 PDF + 受影响表/定理”定点重开。#128 不把后日 v2 当 11-07 v1。
- **Yi-34B-200K：** 实取 [精确树](https://huggingface.co/api/models/01-ai/Yi-34B-200K/tree/68bff3e3cdbaffc15f7c4b80bcfbb92bc8c67f76) 的七片权重、索引、tokenizer、配置，确见 `max_position_embeddings=200000` 和 `rope_theta=5000000.0`，复核 [15:20:33Z 外部见证](https://hacker-news.firebaseio.com/v0/item/38163758.json) 与 [15:39:59Z 仓内讨论](https://huggingface.co/api/models/01-ai/Yi-34B-200K/discussions/1)。建议 `2+1+2=5`、**仅报告**：同系列以独立权重与位置配置交付额外的名义窗口，比更改文档或 CLI 更实质。Ch22 已区分位置配置、长程证据利用与成本回归；不知 200K 的可靠召回、上下文质量或在线 SLO，不移入 Books。不要给 6B 同一日首发背书。

### 样本排除及改判

- **#101 [CoPriv v1](https://arxiv.org/html/2311.01737v1#S3) 建议由排除改标准拟准入，`2+1+2=5`。** §3/Fig.1 在作者 CrypTFlow2/ResNet-18 设定里预处理卷积占通信逾 95%，ReLU 数并不能代表线上与离线总通信；§5 另用 ResNet-18/32 比较，不外推到 Transformer、LLM 或任意保密保证。不记录可利用路径。独立设计增量是替换失效的总成本代理，不是把 Winograd 搬到 LLM。
- #73 [DialogBench v1](https://arxiv.org/html/2311.01677v1#S5)：Table 3 确有人类分数行，不能说“没有人评”；但 §3–5 的 12 类主要是合成多选任务和规模化评分，表上的人物不等自由长对话/构念外部验证。维持不入选，不把差距归因为 SFT 单因素。#155 [Concept-Aware LLMs v1](https://arxiv.org/html/2311.01866v1#S4) 的 Figs.1–3 有行为关系测试，Fig.4 的预训练方案仍是草案；若可恢复同模型、同读口下独立的人工对照，可重评“层级关系诊断”而非准入架构。
- #14、#26、#50、#204、#214 维持排除：分别是入门代码释义的可读性观察、竞争政策、传统 MARL 学位论文、非语言的离线目标 RL、评价综述。#36/#132 仅是特定视觉应用，Cross #232/#246/#257/#264/#269/#273 按应用范围或身份有界排除，不把跨列当首发。#59/#84/#421 只作防御/范围身份判断，不取攻击或规避方法、风险评测的具体输入与操作证据。没有用题名关键词单独判安全技术无效。

## Replace 与 Books 写前判断

| 版对 | 终核前的独立判断 |
| --- | --- |
| #339 Flover [v2](https://arxiv.org/html/2305.13484v2)→[v3](https://arxiv.org/html/2305.13484v3) | **纠正作者差分归因。** v2 §V-C 的 Algorithm 1、Fig.6 和 §VI-D/Fig.9 已有同一压紧与移动最少的思路，§VI-E 还量了跨/同节点 TP；不是 v3 新发。v3 的独立差额是将退役、重排触发和硬件调度路径在主循环显式给出，并有 §VI-E/Fig.7 的 Llama-13B 同 32 请求、512 最大生成、500 ms 等间隔调度对照。若保留重要修订，贡献限新实验与轮间接口的明确化，不复算重排分、不拼 v2/v3 倍率；动态结束、同步与 copy 费用仍需验证。 |
| #352 APA [v2](https://arxiv.org/html/2306.02231v2)→[v3](https://arxiv.org/html/2306.02231v3#S4.SS1) | 同意重要修订；v2 已有主目标/旧对照，没有 v3 §4.1/Figs.1–2/App C.4 的 StackExchange 同源奖励对照与 GPT-4 偏好评判。参考 chosen response 与训练数据类型相关，GPT-4 是另一评分者非独立真人；奖励曲线、KL、LoRA/更新预算与评判都分开，不当成整种 RL 机制新发。 |
| #368 Transformers in RL [v3](https://arxiv.org/html/2307.03864v3)→[v4](https://arxiv.org/html/2307.03864v4#A3) | 同意重要修订。v3 本来已有长记忆/信用分配实验与 actor/critic heads；v4 App C.1 新补具有共享 history encoder 的 DDPG 梯度推导（32–39）。从 actor loss 的 critic 读口停参数梯度，仍保从 Q 经动作到 actor 的梯度；critic loss 仍可更新共享 encoder。固定参数值的路由对照不证明共享和独立两条优化轨迹等价或保证稳定。 |
| #319 Pre-train Basin [v1](https://arxiv.org/html/2303.03374v1)→[v2](https://arxiv.org/html/2303.03374v2) | **建议新增重要修订（不重计原工作）。** v1 Fig.4 已有 CIFAR-100C 与 supervised/self-supervised 分组，不能把这写成新增。v2 §6 的 StarSSE 才是实质增量：从同一首次微调权重并行展开后续分支，而不是把上一轮末端继续当下一轮初值；Figs.3–4 将并行/顺序基线、ensemble/soup 与 ID/OOD 分开，较局部的 OOD ensemble 仍可弱于独立深集合。不同超参/并行墙钟不能当固定总 GPU 成本；仅受限视觉迁移，暂不写入 Books。 |
| #305 Blame Game [v2](https://arxiv.org/html/2212.09146v2)→[v3](https://arxiv.org/html/2212.09146v3) | 同意 arXiv 相邻版本实质更新、公开日仍保留。§4.3.3/App D.3/Table 9 的 340 条已知真实检索条数下得到缺至少一条时 54/290、齐全时 17/50 正确，不等 oracle 的 50 条人工归因，也不能按缺失与否作干预因果。OpenReview 论坛与 PDF 本次尝试 403，无法独立确认同表早发；按已具名版本原件/公开存档重开，不扩大。 |
| #308 Tracr、#322 Slot Diffusion、#345 Diffusion reasoning | v4/v5 Tracr §5/Figs.7–8 的压缩准确与内部变化和旧限制仍在，v5 重排架构背景及附录；不把编译或可解释性实验报新。Slot Diffusion v4 C.1/C.2 已有 Control-LSD 和 LSSD，v5 重命名为 Stable-LSD 的相应条件未扩大。Diffusion reasoning 两版的可解析段、图注与章节 107/107 相同；限正文主张，不声称全部图或 PDF 字节一致。 |
| #349 Grammar prompting、#356 Monitor Guided Decoding | #349 v2/v3 Table 2 的主方法和 oracle 行数值一致，NewFunc 预给 DSL、Table 7 多调用在 v2；v3 确有另一个对照来源，但不改变主张；不读取生物双用途内容。#356 v1 已有语法监视和仓库证据用途，v2 Appendix I 新列用于识别评测目标的制品，未改变语法通过不能签功能正确的验收限制；只核用途和范围，不抄查询、案例或可用于漏洞操作的流程。 |
| #421 Training-data detection、#448 CapsFusion、#451 Simulated Audiences、#454 FlashDecoding++ | #421 防御性范围查验不出现提升保护或误报的新可采用证据，不取规避方法。#448/#451 两版解析出的相关正文与图注分别 96/96、263/263 一致；不重报融合/对话协议。#454 两版相关核心、硬件与 1.37×/1.24× 都在 v1，77 个正文/标题/图注块的变化仅两章标题措辞；不判二进制/图像全同。 |

**Books PRE（只判断，无写入）：** Ch22 开篇与“信息利用”已定义名义窗口区别于位置、有效证据与成本，Yi 仅报告；Ch46 的成员变更与执行边界已在，Flover v3 只是新情境反证，旧 compaction 不作为整合理由；Ch31/32 的偏好评分、状态值/动作值和停止梯度均已分责，APA 是有限新对照，#368 若提书稿只限“共享 history encoder 的 critic 读口应 stop-gradient、动作路径仍贯通”的 DDPG 小例，须和 PPO/GAE 保持边界，由主对话决定。#128 尚有日期保留，不能用作 Ch24 新证据；#319 限视觉迁移，#101 另顾私有推理领域，仅报告。未授权写前判断之外的任何共享文件。

**续接：** 先将 #339 的旧版归因纠正、#319 的新 StarSSE 与 #101 的代理反例交作者处置；只有作者把采纳或异议写回本日正文、收口来源/日期保留并完成最终 Books 决定后，才核实全表与 §6。本回执不代表整份通过。
