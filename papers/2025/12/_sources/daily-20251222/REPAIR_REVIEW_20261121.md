# 2025-12-22 Daily 增量来源补查：独立复核

复核者：本日配对独立复核者 `01a1fd5b-94c3-7303-b951-73e7ecf9cce7`（非报告作者 `01a1fd5b-953d-74c2-a66b-006a8663086e`，非 Books 写入者）。本记录不改已有报告、冻结档、旧独核记录、Books、State、索引或公共规则。

## R1：冻结、日期通道与首批准入

已重读 AGENTS、当前 Research/Report、Sources 使用/每日/arXiv/实际触发 OpenReview 及恢复规则、Prompt、ROADMAP 与 State 本日路线；读回运行前日报六节、Newton 必要日期与 DAY/FINAL 停点、root 实际接纳、本日 WINDOW_REVIEW 的原窗口与具名差额。复用旧有效证据而非旧完成标签：Atlas 官方 RSS/6 分/Ch72 实际两段与非作者 POST；原四窄主题到页尾及 120 导航身份、Newton 已核的反侧与精确版本分别保留，不重开原 67 个 arXiv 潜力的 Methods 队列。原小时窗 `2025-12-21T09:00:00+08:00 ～ 2025-12-22T09:00:00+08:00` 和唯一 Atlas 原完整候选行、连续原 §4 均是冻结约束；新增窗只为 2025-12-21 BJT，即 UTC `[2025-12-20T16:00Z, 2025-12-21T16:00Z)`。

实际读 [2025 arXiv 公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/95c71658adbaa987dc2ba1105ef9c5201ecde4ce/source/help/availability.md) 和 [DataCite 日期定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。历史规则为公告时才分配最终 ID/DOI，周日到周四 20:00 美东，无周五、六常规公告且可能审核延期。12 月美东 EST；相邻常规批次 Dec18 20:00 ET 和 Dec21 20:00 ET 折成 BJT Dec19 09:00 和 Dec22 09:00，都不落窗。文档列的 Dec25/30 延期不影响本窗。此仅是下界与查漏设计，不单靠周末宣布无 arXiv 特例、早稿、重要修订或其他来源事件。

实际查八个具名 DataCite DOI 的 v1 Submitted / registered / state；再复算入选家族。典型同日正控 [18932](https://api.datacite.org/dois/10.48550/arXiv.2512.18932)：唯一 v1 Submitted `2025-12-22T00:43:29Z`，Fri14:00–Mon14:00 ET 桶，最早 `2025-12-23T01:00:00Z`；同 DOI 的 `arxiv.content` findable 登记 `2025-12-23T03:52:40.000Z`，包络同为 BJT Dec23。18558/18725/18933/18934 的原始日期字段按同一晚批次给出 Dec23 时间包络；不借日期释放旧 DPSR 邻接与概率证明反侧。21354/20677/2601.08846 晚登记的区间跨日，不截取某天当确切公告日；下界晚于补窗，仍不排除另一渠道的先行正文。没有把 Submitted、created、Updated、月份或登记时刻改名为实际公开时刻。

- **准入：Word to World（2512.18832 家族）**。实际完整读 [exact-v1 题摘](https://arxiv.org/abs/2512.18832v1)与 [Mind Lab 作者正文](https://www.mindlab.im/zh/updates/how-world-models-unlock-scalable-agentic-rl)的核心与引用。后者有相同署名/家族自引及对应方法实验，可见发布日期 `12.21.2025`、HTML 的 `article:published_time` 和结构化 `datePublished` 均为日期级 `2025-12-21`，无补造时分；旧 macaron 链接现重定向到首页，不作为正式正文入口。[DataCite 原件](https://api.datacite.org/dois/10.48550/arXiv.2512.18832)同 ID、`arxiv.content`、`arXiv`、findable；唯一 v1 Submitted `2025-12-21T17:28:42Z` 与 v1 提交史相同，最早 `2025-12-23T01:00:00Z` 至 registered `2025-12-23T03:50:16.000Z` 整段 BJT Dec23。入选的是 Dec21 作者公开技术正文，不是 Dec23 arXiv 事件；同家族仅一行；不声称现网页字节等于历史快照。
- **具体增量及评分**：真实前缀上的单步状态/奖励 EM 适合诊断局部预测，不能替代仿真诱导的行动序列在参考环境里的可执行性；原文把仿真中自评成功、参考环境重放成功、原策略直接调用参考环境的基线分开（跨模型→策略→环境）并给出覆盖/观测边界。稳定的是分账和局部证据，不是比值阈值。独立同意 `2 + 2 + 2 = 6`；具体设计反侧只加深重放、真实观察锚定及适用边界，非整篇重审。
- **必要证据**：实际读 [exact-v1 §3–5 / 表 1–2、§6.5 / 表 3、§7.1 / 表 4](https://arxiv.org/html/2512.18832v1) 的受影响层。§4 的 Qwen2.5-7B/Llama3.1-8B SFT 用 GPT-4o 收集交互，保成功及失败；ALFWorld/SciWorld 有初始全状态，WebShop 部分可见，跨环境均值不作单因素因果。表 2 以同 agent 的 Real 为基线，不拿 WM 作分母；Qwen2.5-7B 的 WebShop/GPT-4o 为 Real 29.36%、WM 17.43%、W2R 16.51%，CR 0.56。原 §5.2 的近 1.0 是先注入真实搜索结果的一项局部对照，改变信息输入并消耗真实观察；CR 可超过 1、低基线不稳，不能解释为单轨迹正确率或动作安全概率。StableToolBench 单轮，不进入该长程表；表 3 训练行为覆盖与 ID/OOD 双侧，表 4 额外验证预算并非单调有益，不由一处相对增益推出任意部署/安全或省总成本。
- **代表性日期负侧与访问边界**：MiMo Flash [官方发布正文](https://mimo.xiaomi.com/mimo-v2-flash)明确 Dec16，正文 GA:SWA、轻量 MTP、MOPD 与旧具名核心一致；[同作者 Day-0 说明](https://www.lmsys.org/blog/2025-12-16-mimo-v2-flash/)日期及 SWA/MTP 对上。已知首发窗外，不证明历史逐字稿或独立修订绝不存在；More 历史另保缺段。GLM 已知 Dec22 release 窗外，旧已核实际核心有效，不由迁移字段推早稿。Reflection 的已触发 OpenReview 旧 403 停点保留，不重试；Less is More 另有同名 forum `kgfTFgPxQ9`，本次页面明确要求浏览器验证，停止该访问链，不改路径、端点或委派绕行，未取得该论坛日期。其他证据不替该论坛的公开时间。

已读 PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，核到 Ch25 owner `MULTIMODAL-WORLD-MODELS` 以及 Ch24 生成/commit、Ch26 控制器与真实反馈的交接。Ch25「转移准确率不等于规划可用性」已有单步/访问支持域/规划与 belief 分责，现有离线冻结 reader 替换诊断不是固定仿真诱导动作在参考环境重放、同 Real 基线分账。该局部增量可考虑一次窄整合，实际插位需协调、两侧顺读和拟稿核验；本节不是写入许可或日级通过。

## R2：Word to World 窄段写前通过

作者交来的单段拟稿已核；亲读 [作者 README News](https://github.com/X1AOX1A/Word2World/blob/main/README.md)，其 Dec21 正文、Dec22 代码/模型/数据与 Dec23 arXiv 分开的声明与 R1 一致，不把 Git commit 时间当发布日。论文表 2 两种基座/多个 agent 保持分账，不将 Llama3.1-8B 行的 0.77 与 Qwen2.5-7B 行的 0.56/文字观察锚定拼接；写书只用定性反侧。

仅核过 [Ch25：World Model 评测要分离三种结论](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#world-model-评测要分离三种结论) 的主段及其 hook 后、ScratchWorld changed-field 诊断前的一段及同家族 hook，不加末注，不锁整章。现场已读两侧与后续 SmallWorlds 的给定动作测预测分工；按 `2512.18832` / W2R / Word to World 核无同家族和同插位在场冲突。段落只采用同测试任务集与同 agent 配置的三份成功率、真实搜索结果锚定不是纯仿真、低分母及预算边界；参考环境是可重置文本 benchmark，不授任意真实动作权限。复核通过时要求作者保存前现场确认前后未被并发替换；我不持有书稿写位。待实际保存、自读、POST，非日级签字。

## R3：实际书稿 POST 与额外负侧抽检

作者已报告真实窄保存、自读。独立实际读回 Ch25 指定小节首段、保存段及 hook（检查时 L2262–2263，局部 SHA-256 `2f07adf10b1875f95c98ec8f15b3f4c61ecc2f929e0f1ce84a2967aa69cc8cb0`）、后续 ScratchWorld 和 SmallWorlds 与对应 diff hunk；实际一句已改为「在同一测试任务集和同一 agent 配置下」。新增只一自然段和标记，未与同期其余书稿改动混计。正文守住先验单步诊断用途、三环境成功率分账、大小/零分母、真实查询的额外代价与控制提交权；上下衔接由三层评价分别进入参考环境重放与局部状态诊断，不生重复 owner。指定书稿实际 POST 通过，限定书稿路径 `git diff --check` 无输出，无待 POST；未复现，无书稿执行/安全采用声明。

补检另按日期/主题/处置分层取具名负侧：一篇同窗音频访谈、两篇从 Dec21 二次索引定位的具体原作。不把补检结果扩大为全源零或全量题摘：

- [Hamming 音频架构访谈](https://hamming.ai/blog/are-speech-to-speech-models-ready-to-replace-cascade-models)（官方博客 Dec21）：实际读 GLM4.6 选择、native vs cascade 及可观测性/调试权衡等核心。内容为转述 Ultravox 的性能判断与工程经验，未交付可复审的新模型机制、评价协议或同条件反侧；博客事件贡献前关闭。未因此否认原始独立 benchmark 的潜在增量，也不扫描其全部产品材料。
- [EgoX v1](https://arxiv.org/abs/2512.08269v1)（多模态几何条件）与 [AuditDM v1](https://arxiv.org/abs/2512.16921v1)（多模态评价/修复）具备与主线相关的机制，但其原作公开不随 Dec21 二次推荐迁移。读各精确题摘/唯一 v1 并复算官方登记：[EgoX DOI](https://api.datacite.org/dois/10.48550/arXiv.2512.08269) Submitted `2025-12-09T05:53:39Z`，arXiv v1 公告包络 `2025-12-10T01:00:00Z ～ 02:52:03Z`（BJT Dec10）；[AuditDM DOI](https://api.datacite.org/dois/10.48550/arXiv.2512.16921) Submitted `2025-12-18T18:59:57Z`，包络 `2025-12-19T01:00:00Z ～ 03:09:59Z`（BJT Dec19，窗前相邻常规批次实际正控）。两份同 ID、arXiv publisher、`arxiv.content`、findable；未发现 Dec21 实质修订的具名信号，不开窗外 Methods。

## R4：Diffusion Attention 1.0 公开 artifact 与具体反证

补检最初只恢复 SSRN 的同名论文 5953096，Written Dec21、Posted Dec23。定点查作者的同家族代码入口后，[GitHub release API 原件](https://api.github.com/repos/JDCurry/Diffusion-Based-Attention/releases/tags/1.0)显示 `published_at=2025-12-20T23:23:53Z`，draft/prerelease 均 false，为 BJT Dec21 07:23:53；[tag ref](https://api.github.com/repos/JDCurry/Diffusion-Based-Attention/git/ref/tags/1.0)指向 `35a29501d2b55f0c2e056d0c4b7f9418638d696b`。官方 release 空说明、无额外上传资产不等没有公开核心：固定快照 README、实现和原实验日志齐全，不能以空文或 SSRN 日期排除 artifact；不从 repo created、commit 时间或目前 main 反推公开。报告应以一次 Dec21 artifact 计家族，论文另窗不重复评分。

已实际读固定 [README](https://github.com/JDCurry/Diffusion-Based-Attention/blob/35a29501d2b55f0c2e056d0c4b7f9418638d696b/README.md)和同名论文完整题摘。增量拟命题是固定与输入自适应两种内部 attention 温标改变校准或 LM 质量，继而发现自适应设计的因果失效及特定评价反证；不是仅新名词。校准 `2 + 1 + 2 = 5`，对实际因果/标签反证加深；以下只限该 release，不把此发现外推到所有理论结论或 SSRN 后续版本：

- [固定实现](https://github.com/JDCurry/Diffusion-Based-Attention/blob/35a29501d2b55f0c2e056d0c4b7f9418638d696b/diffusion_attention_torch.py#L57-L87)默认 `use_squared_distance=False`。点积除 `2t` 后仍做同 axis 的 softmax；相对 `QK/sqrt(d_k)` 是调 scale，不是移除 softmax、另求有限步扩散、稀疏化或端到端提速。对归一化向量的核等式不能升级为未归一 Q/K 的逐项距离实现。
- [自适应温标计算](https://github.com/JDCurry/Diffusion-Based-Attention/blob/35a29501d2b55f0c2e056d0c4b7f9418638d696b/diffusion_attention_torch.py#L209-L235)在 mask 前对全序列两轴的 Q/K 相似度、均值/最大值及分布统计归约，由小网络产生每样本每头共享的温标，后面才对注意力矩阵掩码。因而未来后缀可沿温标改变已可见边的相对权重；三角 mask 不能阻断该旁路。此为源码可见的信息依赖反证，不是实测 effect size 或所有输入所有参数值都改变前缀。
- [固定 trainer](https://github.com/JDCurry/Diffusion-Based-Attention/blob/35a29501d2b55f0c2e056d0c4b7f9418638d696b/train_diffusion_attention.py#L369-L376)的数据集已将标签移一位；L226–234 对标签再次移位计算 CE/PPL，L535–540 的校准则直接将 logits 对 dataset 标签，以 15 bin top-label ECE、top-label confidence 的平方误差等计算。该 runner 的 CE 与校准没有同一 token 目标，不能把数值解释成同一 next-token 任务的联合收益。没有据此声称每份历史日志已追溯到同一代码构建。
- 核配对配置与日志：4 层和 12 层，宽 256/4 头、seq 256、batch 32、seed 42、500K-token 输入流上限、1 epoch、相邻重叠窗口；README 给出 RTX A4000，运行 dtype/重复 seed/独立测试未披明，服务并发/SLO 不适用。4 层 step500 ECE `0.12045→0.10631` 而 PPL `1045.96→1066.17`，step3000 两项为 `0.27686→0.24516` 和 `5592.08→6479.32`；12 层 step500 同见较低 ECE 与较高 PPL，后点方向可变。日志只作审计反侧，不支持等目标校准提升、深度通律或等总费用。额外候选 scale 选择、全序列统计、MLP 和重训验证应计费；未运行代码、训练或实验。

Books 对读：Ch14 的 temperature 小节已有固定、pair-specific 与按 query/长度控制；Ch17 的 prefix invariance 接管 mask 外依赖与逐层检验，Ch18 的概率分解已说明一次 next-token 标签对齐。只可能新增具体设计选择：数据依赖的共享 head 温标必须由该 query 可见的范围求得，否则已允许的边本身仍读到未来；可留固定温标并按 Ch17 验证。温标反侧的合适 owner 为 `MODEL-SELF-ATTENTION`，不在三个章节重写原则。等作者核具体同命题、实际插位/拟稿；未预签书稿或整日。

## R5：Ch14 实际 POST、日期覆盖与来源分层

作者先提出 Ch17 已有覆盖，实际对读仍有一个窄的新设计判断：即使改成逐行先遮罩，若跨未来 query 合成共享温标，仍无法保证前缀不变；Ch14 现有逐 query/长度校准并未明确这条跨 query 反侧。读 Ch13 位置语义/Ch15 head 分工交接，确认保留 Ch17 不变量及 Ch18 标签语义，最终只整合至 `MODEL-SELF-ATTENTION` [Ch14 温标小节](../../../../../books/part-02-model/14-self-attention.md#attention-temperature-必须随-score-gap-结构校准)。同作者协调并确认仅 Tabular 末段与下一个「从概率读取到差异与连续读取」标题间一段及标记；未见同命题/同插位冲突，无末注。写前要求把全称失败改成「若共享统计仍取决于未来 query，也不能保证前缀不变」。

作者真实保存并自读后，我读回 Ch14 实际 L368–369（局部 SHA-256 `24aa6d9716ca8220717f471ab4876de0b1afd274cf861eff787d763390724c8b`）及两侧 Tabular、下节正文、ISA 例子，检查对应 R4 必要源和 Ch17 本地锚点。实际稿符合校准措辞，保当前 query 允许的 keys/前缀统计、独立 prefix invariance 与已验固定温标退路，不宣源码算了扩散或日志证明校准收益。Ch14 限定 diff 为 3 增 0 删、`git diff --check` 无输出，没有本轮 Ch17/18 写入。实际书稿 POST 通过；与 R3 一起为两处已写后复核，无待 POST，不等同六节终审。

实际读 [作者本日来源与停点](./REPAIR_20261121.md)，独立精确 DOI 查询复算：

- 67 旧身份 + 4 测试身份，71/71 一页，唯一身份均对应请求；旧 67 的唯一 v1 Submitted、同 DOI 与 client、publisher/state、registered 及纽约 14:00 桶一致。59 个公告界完全落 BJT Dec23；8 个跨日保持无精确断言，八条 identity、register 均与作者表一致。所有 67 的下界均已晚于 Dec21；此结论只针对 v1 arXiv 公告，不取消 Word to World 同家族 Dec21 作者正文，也不判定 Reflection 或 Less is More 的另渠首公开。
- 额外十个多模态标题的同款 DOI 查询 10/10 一页，9 个 Dec23 单日界、22208 跨日且下界窗外；另外复算了窗后 InSPECT `[2025-12-22T01:00:00Z, 2025-12-22T02:54:50Z]`，与 R3 的 AuditDM 前正控分立。老四窄组页尾与现代三主题投影继续复用，新多模态同义词组作者记录 1–120/120、first submitted Dec20–22 仅作缓冲、唯一 ID 取十个具体相关线索；不按整页送 Methods，未用 registered 范围正控失配或月页回首段证明完整性。
- 所有本轮拟入选家族（2/2）和作者包内直接触发的因果/评价反证已复核；旧 Atlas 及旧具名安全/纠错层仅复用实际 Newton/Feynman 记录，不作第三次 POST。负侧按来源/主题/理由抽查：R1 两机构的发布角色、R3 一个语音访谈及二个 arXiv 机制相关窗外样本；本节亲核 CAFE 出版页日期 Dec19、VLM field guide 的 First online 2026-11-06 与页面标签 Dec21 分工、SSRN Written/Posted 字段及其具名发布反例（已重开，不再归整家族负侧）。已读 Hamming 对应 [Ultravox 首发](https://www.ultravox.ai/blog/introducing-ultravox-v0-7-the-world-s-smartest-speech-understanding-model) Dec04 可用/Dec22 默认，Dec21 迁移截止不成为另一机制公告。不声称全 120 导航/全原 53 不准入项二读，不重需验证的 OpenReview 会话或已停 GitHub tree 入口。

实际比对冻结档与改动前历史 `6c5fa32^` 的原日报逐字相等；当前 HEAD 已含旧补查，不能照抄 Newton 当时「baseline=HEAD」为这轮现状。启动时现稿的 Atlas 行与原小时窗相等，旧连续 §4 是现稿 §4 的原样前缀；这些需在实际终稿再核。待六节实际稿保存、自读、V3/引用/限定 diff 与独核终审。

## R6：实际六部分 DAY 通过

独立完整读回 [2025-12-22 日报的六节保存稿](../../22/README.md)，其检查时间 `2026-11-21T17:22:01+08:00`、状态进行中、SHA-256 `dbc707d830fbe396a683d226176b94f7cd3e7fc4f65f750a0b622a3b8a0d2750`。逐节对照如下：

1. §1 将原 Atlas 1 个和本轮 2 个分开，没把 67 个日期线索和 120 个导航身份计为公开成果；两处 Books 仅陈述真正新增判断。
2. §2 全部 14 个 Daily 入口及实际触发的 OpenReview；Mind Lab 仅定点读作者正文，未扫每周组；表外 GitHub 为具名 release 原件。邻接、批量停止与题摘角色符合 R5；阻塞和失败的正控没有被记为查完或零命中。
3. §3 三个候选家族、原 Atlas 完整原行、两条新增均为 2025-12-21 独立事件，6 分与 5 分的证据要求及实际触发域与 R1/R4 一致，未重复后到公告、论文或 artifact。
4. §4 连续原文全保留；新证据锚、对照、成本与失败边界到位，书稿两处均有真实 R3/R5 POST，不授安全、通用性能、复现或部署收益。完成态只需澄清原 §4 的日期与 Books 作者角色均属历史，及三路成功率同任务/agent 设定而非独立核准所有分母。
5. §5 明确隔离历史源、具名日期/旧证明及版本，分别给出替代原件和重开范围；保留旧安全反证，不把可继续的研究改叫外部 hold。研究和书稿普通待办已清；本进度稿只余作者完成态保存和实际 FINAL。
6. §6 指定本轮唯一独核者，未把旧 Newton 或 Feynman 结果移签本次。当前 V3 通过；实际 16 处本地引用（12 个不同相对引用）与锚点机械核验通过，日报/本日目录/两个 Books 路径的 unstaged 和 cached `git diff --check` 通过；原 Atlas 行/原窗口/连续原 §4 均实际逐字匹配冻档。此为保存中状态的真实 DAY，不是尚未保存的完成态 FINAL。

## R7：实际完成态 FINAL 通过

作者已明确回证实际保存、磁盘六节全文自读、当前 V3、本地引用和限定差异检查通过。我随后独立实际读取同一份完成态 [日报](../../22/README.md)的六节，检查时间 `2026-11-21T17:25:48+08:00`，SHA-256 `043f85d3902006375230ce786373b803df8990c5117b568985c002b72d4c3b23` 与作者报送、独立计算一致。终稿以历史说明化解原 §4 的日期/作者角色歧义，采用同任务设定与 agent 配置的三路成功率，不替未核齐的各分母作保证；其余来源、候选、两处 Books 实际 POST 及外部隔离与 DAY 一致。当前 §5 无可执行待办，§6 记本轮通过，不转正外部缺口或移签旧验收。

终稿 V3 再跑通过，17 条来源、三个家族、完整六节；日报 16 处本地引用含 8 锚，另核作者过程、独核记录及 Ch14 新增到 Ch17 的锚点。原小时窗、补充自然日、Atlas 完整行及原 §4 连续前缀逐字保留，冻档 SHA-256 `b179f09eff9157689d3366b37de70d720657b3e3ac9a5eebdbd3738f7266cdcf`，未新造或覆盖。日报、同日来源与两个实际 owner 路径的 unstaged/cached `git diff --check` 均无输出，新增同日未跟踪记录另做 no-index whitespace 检查。未修改任何作者/Books 文件、索引、State、其他日期，未 stage、commit 或 push。

结论：2025-12-22 单日增量终稿验收通过；总 3 个家族（原 Atlas 1、本轮新增 2），本轮实际 Books 写入 2 处且均独立写后通过。日级验收结果供 root 做最终机械核与 State 接续；不在本线程计年度进度，不要求为 FINAL 回指再保存报告。
