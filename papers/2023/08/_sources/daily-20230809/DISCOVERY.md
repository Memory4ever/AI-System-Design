# 2023-08-09：来源与筛选

窗口：北京时间 2023-08-08；UTC `[2023-08-07T16:00:00Z,2023-08-08T16:00:00Z)`。本次查阅于 2026-12-16。用 [CS New 的 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230808&to=20230809&output=json&filter=statuscode%3A200&fl=timestamp,original,digest) 定位后，实取 [08-08 01:18:35Z 原榜](https://web.archive.org/web/20230808011835id_/https://arxiv.org/list/cs/new)。正文三个标题均标 8 Aug 23；编号连续，New #1–568、Cross #569–657、Replacement #658–984；页面上限 2000，未见下一段分页。用于窗口和事件标志，不把 984 行当作候选或审阅分母。`20230808000910`、`20230808012033`、`20230808021256` 备用回放未取得正文，不抵销已核原榜，也不据 CDX 状态字段断言内容相同。

## 首批准入与分层抽样

先按 `cs.CL/LG/AI` 语言机制、蒸馏、推理与评价，`cs.CV/RO` 通用生成与多模态，`cs.IR/MA` Agent/RAG，以及 `cs.DC/AR/PL/OS/PF` GPU 执行、并行与运行时命名初筛，再打开榜内完整题摘；Cross/Replace 不从主题词或版本号推断增量。当前候选仅为首拟，非整日分母：

| 公告项 | 题摘后的可检验增量和次步 |
| --- | --- |
| #42 [GPT-4 as a rater](https://arxiv.org/abs/2308.02575v1) | 对同类文本分开测打分重测和风格干预，检查一致性是否能和参照效度拆开。核评价人口、重测、提示及是否存在独立人类参照。 |
| #45 [Adapt and Decompose](https://arxiv.org/abs/2308.02582v1) | 把每问取示例改成预先覆盖 SQL 操作、再对目标数据库适配的固定示例；核适配成本、测试协议和有无同预算检索对照。 |
| #372 [Influence Functions](https://arxiv.org/abs/2308.03296v1) | 用近似曲率和批查询做训练数据贡献探针；需区分 PBRF、移除样本重训和 52B 模型实际可搜索范围。[Anthropic 原始论文页](https://www.anthropic.com/research/studying-large-language-model-generalization-with-influence-functions)与[作者研究说明](https://www.anthropic.com/research/influence-functions)均标 08-08，同一材料家族。 |
| #376 [LoRA-FA](https://arxiv.org/abs/2308.03303v1) | 冻结低秩输入投影以减少求参数梯度所需保存的激活；核其它激活、可学习子空间和配对内存数据。 |
| #430 [RecycleGPT](https://arxiv.org/abs/2308.03421v1) | 交替用紧凑模块消费旧的中间状态，不等于把相同 target 的多个生成步骤无损合并；核训练依赖、残差质量与测时配置。 |
| #542 [AgentBench](https://arxiv.org/abs/2308.03688v1) | 把 Agent 评测接到实际可动作环境，核失败类别、处理无效动作和回合预算的口径；不把新榜或任务数量本身当贡献。 |
| #654 [Linear Convergence Bounds](https://arxiv.org/abs/2308.03686v1) | 分开反向 SDE 离散化误差、得分估计和末端噪声假设；这是 Cross，先核主类公告及早稿，再审理论结论。 |

首批题摘反例：#8 视觉编程例展示技能不迁移，需区分实际视觉输入、串行化表示与常规 Python 任务差异，不能按标题直接判视觉模型；#124 EduChat 是教育应用，仍看有无可迁移结构/监督，不能用教育指标支撑通用结论；#245 只有把 HVAC 观察与例子送入 GPT-4 的描述，尚未看到接口/泛化对照能改变通用控制选择；#435 TPTU 的 one-step/sequential 题摘偏框架分类，仍需核有无等预算反证；#559 Tiny LVLM-eHub 的裁判与人评校准可能成立，需区别原 LVLM-eHub 数据重包装与新增的裁判对照。连带核 #325 平均硬注意力 uniformity、#361 目标蒸馏、#368 位宽搜索、#399 机器人执行、#422 动态视觉路由、#437 注意力和 #442 无重训剪枝是否有机制差额，不以当前章节有同名词作排除。明显领域排除样本为 #536：小麦病害检测用高效 Transformer 提高域内识别，未提出通用结构/训练验收变化。

## 后续来源与修订

- Replacement 先核 #707 I-ViT、#767 RepQ-ViT、#825 eP-ALM、#862 检索增强视觉语言预训练、#925 MLP Fusion、#929 PLM Generalization、#937 ICL 标签关系、#952 mask tuning、#969 Glass-Box、#972 OpenFlamingo、#982 临床匹配是否有实际改动。安全/纠错信号 #797/#890/#894/#910/#963 只做防御证据及候选边界，不作攻击或漏洞复现；其余范围外项不逐项展开。#982 只需定点核正文变化，不把同家族的旧证据重算。
- 原榜仅代表 CS New 及其 Cross/Replace，不能自动证明各主题外部主类覆盖。续补当窗分榜现存范围与主题切片；两家机构原页只合并同一项，不用网络错误当零。

## 121 与当窗来源

- 本轮为作者侧补证，未回填旧 §6。UTC `08-07 16:00Z–08-08 16:00Z` 左闭右开。 [PR API](https://api.github.com/repos/QwenLM/Qwen/pulls/121) `created_at=09:48:59Z`、`merged_at=09:54:55Z`、`merge_commit_sha=84cbc73…`，固定修改为 `9139fbd…`（09:45:41Z）；不是把提交时间当合并。[固定脚本](https://raw.githubusercontent.com/QwenLM/Qwen/9139fbdf99a425b97f37a728dcfe302c59d026d0/eval/evaluate_plugin.py) `is_callable` 只比清理与小写后的名称；正样本总体分别统计名称与参数，负样本使用输出标记作 proxy。另有 HF Agent 代码分支，不并入此数。未装依赖、下载样本或跑模型。
- [Qwen 主线历史页](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-07T16%3A00%3A00Z&until=2023-08-08T16%3A00%3A00Z)首屏 25 条经 `committedDate` 过滤 19 条窗内：5 条早于左界，#79 日语 README 合并 `08-08 16:46:07Z` 晚于右界。保留 #121；#116 单项 `scipy` 依赖与 #115 分词说明、其余 UI/demo、文档及合并不另立候选。未把主线提交当所有同期发行渠道。
- 机构：OpenAI RSS 1,470 条中 `08-01 07Z` 至 `08-15 07Z` 无中间条目；Anthropic Research 实取同期两个作者原页归同一论文，Alignment 不增加家族；Google Research 第 2 页确取 `08-09/08-08/08-03`，08-08 AdaTape 复用旧核；FAIR 公开出版页 24/25/26 定点，页 25 的 `08-10/08-06` 之间无日期卡。Seed 2023 论文正序/倒序查询口径取倒序首批 `11/11, has_more=false`，博客空不是同期 0；ERNIE 只用 `2023年8月` 段，DeepSeek 模型记录最早 10 月、Kimi Blog 可见最早 2024-05、MiniMax 技术博客未给同窗原件，混元未访问。
- 原榜：直接 CS 档只复用已有 `20230808011835` 的已解析三段；[精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs.CL%2Fnew&from=20230807160000&to=20230808155959&output=json&matchType=exact&filter=statuscode%3A200)连续按 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 查询，12/12 HTTP 200 `[]`；另 CS/CL/CV recent 回空。历史分榜缺回放，原榜已存在的具名修订不因此失去可执行性。
- StableCode：作者公告 HTML `datePublished=2023-08-08T13:31:08+0000`、`dateModified=2024-10-14...`；[long](https://huggingface.co/stabilityai/stablecode-completion-alpha-3b/tree/d820f812383c66d250d7204f8d70bfc64e911533)与 [4k](https://huggingface.co/stabilityai/stablecode-completion-alpha-3b-4k/tree/8d12871dff807063858cca5f91d8f76110c307a2)的权重提交分别 `08-07 19:35:03Z`/`19:57:14Z`；只交回来源日期，未读足当期配置与评价，不纳入本轮 #121 候选范围。

## StableCode 确版判定

作者发布与 [4K 卡](https://huggingface.co/stabilityai/stablecode-completion-alpha-3b-4k/raw/8d12871dff807063858cca5f91d8f76110c307a2/README.md)、[16K 卡](https://huggingface.co/stabilityai/stablecode-completion-alpha-3b/raw/d820f812383c66d250d7204f8d70bfc64e911533/README.md)显示同规模模型。4K 卡写 300B token；16K 卡描述从该长度与预算继续用增广长样本再训练 200B；作者公告的系列总数 560B 不与该确版的训练阶梯混用。作者卡明确沿用六月 [XGen](https://www.salesforce.com/blog/xgen/#training-details) 短到长的训练方案。公告 HumanEval `pass@1/pass@10` 是代码任务得分，示范补全不是按距证据位置或上下文长度分组、等训练预算的对照；长度、数据增广和额外 token 同时变化。不将 16K 配置视为可稳定跨文件读取的证明，未定位改变 Ch22 或 Ch28 设计选择的增量。按发布事实保留来源，不抬为候选。

## 原榜交叉核对与修订差额

- Avicenna 对读主档、[01:20:33Z](https://web.archive.org/web/20230808012033if_/https://arxiv.org/list/cs/new)、[02:12:56Z](https://web.archive.org/web/20230808021256if_/https://arxiv.org/list/cs/new)，实际三栏编号、ID、标题一致：568 New / 89 Cross / 327 Replacement。另一个 [00:09:10Z](https://web.archive.org/web/20230808000910if_/https://arxiv.org/list/cs/new) 虽在窗内抓取，显示的是邻日旧批 421 项，排除。十二精确分类回放仍缺，不称原榜为全学科。抽核 #1/#8/#124/#399/#536 维持窄排除；#536 理由是局部改动尚无可迁移证据，不是没改结构。#437 表 6 的内存只低于 RMHA，不低于普通 MHA。#177 有 [IACR 早稿](https://eprint.iacr.org/2023/1190)，#534 的硬件并行早见于 [2022 QDax](https://arxiv.org/abs/2202.01258)，不以同日 New 当同贡献首次。
- 复点 #245 [v1 §4.5](https://arxiv.org/html/2308.03028v1#S4.SS5) 后撤回“只有 HVAC 应用示例”的旧理由，收闭环中自评反向对照；#862 [REAVL v2 §C.3](https://arxiv.org/html/2304.13923v2#A3.SS3) 是早期 [v1](https://arxiv.org/html/2304.13923v1) 之后新增 K 扫描与资源说明，按 08-08 原榜 Replacement 入，不移动已有候选日期。
- 逐对定点比较后，不重列 #707 [I-ViT v3](https://arxiv.org/html/2207.01405v3) / [v4](https://arxiv.org/html/2207.01405v4)（§4.2 把同结构写成同加速的推论，但没有新增 ViT 对照）；#767 [RepQ-ViT v1](https://arxiv.org/html/2212.08254v1) / [v2](https://arxiv.org/html/2212.08254v2)（署名资助，不改尺度重参数化）；#825 [eP-ALM v2](https://arxiv.org/html/2303.11403v2) / [v3](https://arxiv.org/html/2303.11403v3)（八月版未新增六月已有的 OOD、零样本与稀样本结论）；#925 [MLP Fusion v2](https://arxiv.org/html/2307.08941v2)（§3 为旧分解补文献，未改对照）；#952 [Mask Tuning v2](https://arxiv.org/html/2307.15049v2)（同方法与实验）；#969 [Glass-Box v1](https://arxiv.org/html/2308.01157v1) / [v2](https://arxiv.org/html/2308.01157v2)（数据可获取文案变化，不授新模型诊断）；#972 [OpenFlamingo v2](https://arxiv.org/html/2308.01390v2)（机构署名）；#982 [临床匹配 v2](https://arxiv.org/html/2308.02180v2)（§4 调整支持/平台描述，不改早稿的原子与合取评价分母）。#929 是撤回后更名；08-08 04:18:34Z 的 [v3](https://arxiv.org/html/2307.10457v3) 晚于 01:18:35Z 原榜，正文章节和比较对应 [v1](https://arxiv.org/html/2307.10457v1)，不把后者当该快照已发布新增技术。
- #937 [v2 §7、附录 C](https://arxiv.org/html/2307.12375v2#S7) 的新增段把已有题例与魏等人的结论对读，指出 accuracy 不变仍可伴随概率变化；该概率与翻标签反侧已在 [v1 §§5–7](https://arxiv.org/html/2307.12375v1#S5)。交叉复核这份新增解释是否因更新可采用判断而算增量，不把陈述变化伪作新增独立实验。
- 继续可判 #453 COPA 的语言条件 patch 保留与融合、#65 PPIMCE 低带宽的防护成本口径、#75 ConceptLab 的自适应约束反侧、#566 Mask Frozen-DETR 的冻结提议成本及 Cross #628 正交单神经元小批次边界。安全信号 #797/#890/#894/#910/#963 已定位身份和确版时钟，剩余只比较修订的防御或评测适用性，不提取漏洞复现或攻击操作。

五项具名主题已实际回到精确版必要证据：#453 [COPA](https://arxiv.org/pdf/2308.03475v1) Table 10；#65 [PPIMCE](https://arxiv.org/pdf/2308.02648v1) Table II 与 Fig. 6；#75 [ConceptLab](https://arxiv.org/html/2308.02669v1) §§4.1–4.2 与 Fig. 13；#566 [Mask Frozen-DETR](https://arxiv.org/html/2308.03747v1) Tables 8–12；Cross #628 [SGD Autoencoder](https://arxiv.org/html/2308.03215v1) §4 Thms. 1/2/4。前四条落 New，最后一项 `stat.ML` 主类的 v1 08-06 21:54:07Z 提交、[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.03215)08-08 01:57:02Z 登记，与 08-08 原榜 Cross 的日期一致，只按同一家族计。不是用提交字段定公告日。作者侧最小证据已入日报，不替独立复核。

## 防御与评价修订停点

整日复点 #437 [v1 表 6](https://arxiv.org/pdf/2308.03429v1#page=10)：相对普通 MHA，准确率小升但 loss、PPL、平均内存更差；省平均内存只相对 RMHA。不据摘要标示批准省显存或重开为有效候选。

独立复算 [DataCite 北京日登记切片](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-08-07T16%3A00%3A00Z%20TO%202023-08-08T15%3A59%3A59Z%5D&page%5Bsize%5D=1000) 两页（1,000 + 267），共 1,267 个唯一 findable DOI；带十二个目标分类标记的 493 个全部命中原榜，差集为 0。只收口该登记切片，不能还原分榜续页或修订栏。#937 的 v2 新讨论段引用 v1 已有的翻标签结果，不新增实验，独立复核确认不重列。

这批五项的事件归属使用在窗内存下三栏的历史原榜，不用提交时间代替公告；只有 #894 纳入，仍需非作者核。只看适用范围、评价证据和可保留的防御判断。

- #797 [v1 PDF 5.5、6.3](https://arxiv.org/pdf/2302.07801v1) 已比较同小样本数据上不同生成器、已讨论 DP；[v2 V-F、VI-C](https://arxiv.org/html/2302.07801v2#S5.SS6) 补低假阳性工作点等读数，但与 FID 不同的模型配置仍混在一起，不证明训练范式因果或新有效防御。仅在范围记录，不记新候选。
- #890 [v1 第 8–9 页](https://arxiv.org/pdf/2305.18462v1) 与 [v2 §5、Table 6](https://arxiv.org/html/2305.18462v2#S5) 已有 AG News 上的 DP-SGD 对照及文本适用限制；七月 [ACL 版本](https://aclanthology.org/2023.findings-acl.719/)同家族，不重计八月版。
- #894 [v2 §VI、Table III、Fig. 8](https://arxiv.org/html/2306.01953v2#S6) 增加生成时水印的防御对照，[v1 §5](https://arxiv.org/html/2306.01953v1#S5) 无这一组合实证。按当日重要修订纳入 §3–4，只保检测与图像改变量，不给绕过步骤。
- #910 [v1 §7–8](https://arxiv.org/html/2307.01292v1) 与 [v2 §VII–VIII](https://arxiv.org/html/2307.01292v2) 在防御的模型规模、有效请求比例和比较结果相同；稿件重述并未提供新的可采用防护结果。不重计。
- #963 [v2 精确题摘](https://arxiv.org/abs/2308.00121v2) 仍聚焦攻击活动，未给本报告需要的独立防御收益证据，范围排除；不取攻击过程与复现代码。
