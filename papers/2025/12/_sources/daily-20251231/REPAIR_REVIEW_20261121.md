# 2025-12-31 Daily 增量独立复核

复核者：`01a1fddd-6c6f-7852-a527-62ce98294b1f`（2025-12-31 单日独立 reviewer，非报告作者、非 Books 写入者）；作者 `01a1fddd-6ce0-7f10-84d7-101182327bc4`。用同一 reviewer 校准、复核必要证据及拟稿并检查实际终稿。原稿及既有记录不写入。

## 站点、时段与有效层

- 已读当前 AGENTS、Research/Report 合同、Sources 使用/每日/arXiv/按需、Prompt、ROADMAP、本日 State 路由及 Books 背景三文。本日原稿与[真实启动冻结档](baseline-before-supplement-20261121.md)启动时 `cmp` 返回 0，原候选表无数据行，原 `2025-12-30T09:00:00+08:00 ～ 2025-12-31T09:00:00+08:00` 和原 §4 仍须保留。补充窗仅 2025-12-30 BJT；不能把旧范围内零候选、旧通过标签或来源保留项继承成本轮结论。
- 核本日 [SCAN](SCAN.md)、[ADMISSION](ADMISSION.md) 受影响条目、[OFFICIAL_CORE](OFFICIAL_CORE.md)、[DATEHOLD](DATEHOLD.md)、[原根复核](ROOT_ADMISSION_REVIEW.md)和[原必要局部独核](INDEPENDENT_LOCAL_REVIEW.md)。复用十四每日源有限目录原始邻接、两次旧非作者实读停点。具体复用 SynRAG 检索/语法服务分别归因、SemCom 仅 channel KB 有隔离消融、AGRO-SQL execution 一致不担保文本忠实、MESA-MIG 指标协议与 23480 无可复核分母的审计/检测分工边界，不把旧准入局部直接当本轮所有候选 Evidence。机构负侧 Qwen-Image-2512 的作者核心无新机制/可归因边界，按该材料关闭，不普遍排除产品和小实验。
- [续跑发现](REPAIR_DISCOVERY_20261121.md)四组 DataCite 登记补检实际一页到尾，组内词按模型、系统、Agent、多模态设界；194 个唯一 DOI、171 个合同分类身份及 128 个初步单日线索是不同人口，均非候选数。单 DOI、精确 v1 与已知早发需分责；原标题检索漏周末投稿，不能以旧保留把整个新窗归零，也不把宽目录变成 Methods 待办。核[2025 当期假日公告](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/)与 [DataCite 字段说明](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)：12-30 美东停发的是通常落 12-31 BJT 的公告，12-29 美东晚仍对应 12-30 BJT。提交不是公开；`registered` 要配同身份和发号规则，`created` 不作上界；用整段不截跨日。确认旧 86 条恢复组中可进窗 13 条、其余明确 01-01 公告 73 条；另一组 13 条中 10 下界不早于次年、3 仍跨，其中 2601.11572 贡献已关闭，不把三项都写成候选外部阻塞。仅定点核早发，不展开次年队列。
- WeDLM 采用已证的固定 12-29 作者发布和 PDF 对同一 23 页 v1 的去空白逐页文本差额：只有首面 arXiv 页眉改变，其余页文本一致；非像素核验。12-30 arXiv 后到不形成独立新事件。HY-MT1.5 精确区分 12-30 作者快照的模型/报告与 01-01 arXiv 版；复用作者 PDF 页首、固定发布提交、模型卡和针对 §2.4 的逐页比较，不由 Git 上传赋公开时刻。原报告 Table 4 只有 FP8/Int4 与原权重，2-bit 当日明确未提供，提案不等受控实证或部署许可。

## 首批校准和必要反侧

已直接交作者：Nightjar、RollArt、RobustRL、KernelEvolve、Bayesian Geometry、HY-Motion、HY-MT1.5、NestBrowse、InfTool 均有独立局部准入理由；仍按精确公开范围、证据与 Books 判断闭合。WeDLM 不重复，LIMO/传统 MPC 分别因 annealer 与传统行为覆盖不服务主线关闭；VLA-Arena、AKG、HiFi-RAG 不把已知早期项目/比赛状态当同日首次，定点对独立实质差额。22877、23480 仅限防御性机制和非操作性评价边界。未重读旧 86 或宽目录的全部题摘/正文；剩余候选、分层排除与实际来源停止依据待对照作者同日稿，不授 day gate。

- [Nightjar v1](https://arxiv.org/html/2512.22420v1) §2/Eq.3/Table 1 和 §3/Tables 2–3：启用投机时把 batch 并行补齐按最大未追齐 token 数和 batch size 查实测表，并非可泛化到所有实现的定律。7B ShareGPT 吞吐更高而均延迟慢于 DSD/no-SD，13B SpecBench 平均延迟慢于固定 SD；不能推 p95、TTFT/TPOT 或同采样律验证。Ch48 现有 re-prefill 与换 drafter 补齐，仅“按批内最大未追齐量计零转正代价”值得比较拟写。
- [Bayesian Geometry v1](https://arxiv.org/html/2512.22471v1) §2.5、§3.1–3.4、§4.1–4.2：原句的 `iff` 确被 `p=(0.9,0.1)`、`q=(0.1,0.9)` 反证，双射任务也可给同样大小的错误支持而不改熵。保留小 Transformer 对匹配参数 MLP 在指定合成任务的熵轨迹对照，HMM 用隐状态后验作直接监督、长度外熵误差升高；不承认内部精确算法、架构必需或等熵校准足够。Ch08 现有受控 ICL 拟合不证明内部后验的段落，不等于同标签输出后验验收反例已写入。
- [RobustRL v1](https://arxiv.org/html/2512.22492v1) §5.1.2/5.1.3/5.2/7.2：trainer 恢复按每步 checkpoint 及同一批轨迹衔接，rollout 可仅替换故障机器；已完成工具轮记录及 AgentWorker/sandbox 在其故障域外。首步、同一步重复或重复恢复失败回退整任务；借 rollout 热备限非全同步、同数据中心、同构机器。传输按版本复连，trainer 拉取途中故障清除部分更新；ETTR 还计无效重做的 rollout，和墙钟及训练曲线分别解释。§7.2 写 128 GPU，摘要写 256，不拼为同一试验；相似 reward trend 不证确定性或训练轨迹无损。Ch35 原跨域一致快照是必要前提，不替代按角色缩小恢复域。
- [RollArt v1](https://arxiv.org/html/2512.22560v1) §5.3/§7.2/§7.4：区分可并行的数据传输和更新屏障，暂停采集、载入权重、续跑及 KV 重算均存在；重算后历史动作不获新行为版本。约束启动版本差、超界中止会重塑样本人口，不是重要性校正。异步界 2 的初期快没有转化为后期同目标更快，环境注入/冗余试验不和总体倍率相乘。旧 AReaL 先限累计生成量与训练版本差，再优先消费较旧轨迹，不使用作者的“批平均”简报替其规则；具体先例见发现记录。
- [KernelEvolve v1](https://arxiv.org/html/2512.23236v1) §3.4/3.5：只采用目标硬件解释环境、参考/候选统一评测与按实测反馈迭代的组合改进；KernelBench 已有编译、运行与精度阈值，不能从局部测试通过推任意 shape/dtype 正确或将广告排序结果迁到 LLM。后出工程博客不作当期事件证据。
- [NestBrowse v1](https://arxiv.org/html/2512.23647v1) §3.2/4.3–4.5：外层持续保存浏览工具与任务决策，内层逐片过滤页内文字；同 GPT-OSS-120B 四臂可比较 toolkit 和 extraction，曲线的外层驻留不计所有内层处理。128K/100 次调用是实验上限，不是证明浏览费用、DOM 完备或跨视觉页面可操作；抽取掉证据句或定位信息均可导致失败。
- [Taming the Tail v1](https://arxiv.org/html/2512.23087v1) §3.3/Appendix A.2：Prop.3.2 的训练点 `p_a` 不能替代推导中的中间点。两 token 取 `p_a=0.9`，扰动 `(-0.1,+0.1)`，得到 `|Delta_a|=log(0.9+0.1*exp(0.2))>0.02`，严格超原右侧。§4.3 训练与推理支持分别截断；只在训练支持内的动作无法用推理采样做 IS 恢复，不接受无条件无偏。§5 单 Qwen3-14B/DAPO/AIME25 在 RLOO 与 token-level TIS/MIS 的局部曲线仍有信息，不能以理论错误抹去受限设计/观察，也不为其签普遍稳定。
- [CoT v1](https://arxiv.org/html/2512.22631v1) §2/T1：DPO preference 对与 GRPO 四信号/采样计算不同，文本同时写 one epoch 与 three epochs；可采用分开量测准确、NLI 对 reference 与生成质量 judge，不能归因算法本身或采信内部忠实、固定规模阈值。[细粒度反馈 v1](https://arxiv.org/html/2512.23693v1) §4/T2：stepwise edits 与完整 rewrite 对比分同预算下采样及全 1,303 条，完整 rewrite 的对差区间含 0；A/B 非相同 SFT 初始化，Elo 与 per-pair 标注成本不证通用胜出。[视觉格式 v1](https://arxiv.org/html/2512.23572v1) §3.1/5：同批 5,000 图派生视觉/文字与格式条件，抽检标注视觉一致和遵从分别为 95% 与 83%，只支持实验里的内容/格式分测，不是整体视觉能力下降保证。

## 恢复差额与具名早发

- [23422 EntroDrop v1](https://arxiv.org/html/2512.23422v1) 已由作者恢复 HTML/PDF。独核实际打开 §3、§4/Table 3：低熵门遮输入 embeddings，不删除 CE 目标；同论文随机项是全 token eligible、定向项是 50%，无等实际遮蔽率的证据时不授同量因果；从一开始强遮蔽可拖慢早期。原 503 不再作为必要缺段。
- [22414](https://arxiv.org/abs/2512.22414v1) 已由 [Physical Intelligence 12-16 作者页](https://www.pi.website/research/human_to_robot)及其[报告](https://www.pi.website/download/human_to_robot.pdf)公开核心人体至机器人迁移与数据多样性对照；[22615](https://arxiv.org/abs/2512.22615v1) 的[作者仓库](https://github.com/DreamLM/Dream-VLX)与[组内技术博客](https://hkunlp.github.io/blog/2025/dream-vlx/)确认 12-23 发布行为、并行 action chunk 和主要对照，不重复旧内容；更晚的训练/评测代码另属版本事件。[22629](https://arxiv.org/html/2512.22629v1) 的[工作坊稿](https://openreview.net/pdf/1dbc9a66c49440bb860cf29f46b8c0d759763ac2.pdf)已写相同评判器、人评与排序对照，会议宣称和[工作坊](https://responsible-fm.github.io/)时序共同支持早发线索，不将相同内容列 12-30 首发；没有逐字扫描全部附件或精确地给整个早稿赋时间。[HiFi-RAG v1](https://arxiv.org/html/2512.22442v1) §3/Table 2–3 限 100/300 个开发子样本及自造时效集，prompt-only 已解释一部分收益，单加 rephrase 在后者反退；竞赛日期和冠军名次本身不是所读方法或新消融日期。
- [BOAD v1](https://arxiv.org/html/2512.23631v1) §5/Tables 1–3：团队 helpfulness 为选择信号、不是单 agent correctness，大小不单调；Verified 中最大输入变小但总 token 略升，Live 上下降不能替代相同任务预算。[TV-RAG v1](https://arxiv.org/html/2512.23483v1) §4.4/Table 4 的表实际是分别拿掉一个组件，不由文章顺序话术推逐步叠加因果；只认同条件视频 QA 输入预算下的局部时间对齐，索引、ASR/OCR 与延迟另计。[InfTool v1](https://arxiv.org/html/2512.23611v1) §5/Tables 2–5 分测模拟工具方案，去 MCP Tree/去 self-refine 是组合对照，多轮纠错率明显比单轮低。可比 BFCL 分数也可由更多 SFT 合成数据做到，不能以训练样本量称总费用更低或真实工具调用可靠。

## 四处书稿 PRE 与实际写后检查

[作者实存及自读](REPAIR_20261121.md#书稿局部保存2026-11-21-1935-bjt)后，独立由磁盘逐段读四处目标段、其前后完整相邻段与限域 diff；本日四处写入通过。观察到 Ch8、Ch36、Ch48 另有其他日期改动，文件同章不等同争用；本复核仅认下列段及其直接衔接，不把并发的其他段归本日。不等待第三复核，不要求仅为行政记录重存。

| Owner | 实际增量、两侧衔接和限制 |
| --- | --- |
| [INFER-SPECULATIVE-DECODING · Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md#verify-length-不是孤立的固定超参数) | 动态预算成本式后、在线算法不天然最优之前；按 batch 大小与最大未追齐量估计重新启用，分清特定补齐路径和一般调度，不由吞吐签平均或尾延迟，保 target-only 与验证提交边界。 |
| [TRAIN-DISTRIBUTED-TRAINING · Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#agentic-rl-的弹性单位是可恢复-rollout) | 弹性 rollout 总论后、phase 弹性执行前；累计样本的生成超前约束与 SampleBuffer 中逐轨启动年龄分离；实际保暂停、装载、KV 重算、拒收/中止和同质量耗时，不将重算变更历史行为版本或证明 IS。 |
| [TRAIN-CHECKPOINT · Ch35](../../../../../books/part-04-training-system/35-checkpoint.md#rlhf-的多模型-checkpoint) | 多模型一致性与环境恢复事务之间；按角色恢复的原批次、已完成工具轮、原环境与版本分别有身份，热备要求同 DC、同构及非全同步，首步和反复故障全任务退路，ETTR 不签无损。 |
| [WORLDVIEW-LLM-INTELLIGENCE · Ch8](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#怎样识别一次forward内执行的算法) | 解析参照到内部机制和干预的过渡处；同熵错标签、需对齐标签坐标比较逐类概率或 KL，输出校验和内部机制二责；保 HMM 直接监督及超训练长度误差。 |

Ch49「反馈改变候选，不改变验收责任」实际已写结构化 profile 进入下一轮、目标后端独立编译/验证、按硬件作用域检索反馈与跨后端验证，核准为 KernelEvolve 的具体已有覆盖。HY-MT1.5 不能以成熟 QAT/offset 本身或未经公开的 2-bit 实验证据要求写书。

## 第二批校准与新反证

- [Modality Inflation v1](https://arxiv.org/html/2512.22695v1) §3/4/6：单 A100 80GB / 4 个约 7B–8B VLM。等输入 token 的对比固定输出 1，阶段拆账固定输出 32，饱和功率另以 batch 32 测；不能拼作共同口径。发现 encoder 本身和视觉 token 拉高 prefill 是分开的代价，DVFS 是两模型离线静态配置，实时 SLO 控制仍未完成，NVML GPU 功耗非整机。 [Argus v1](https://arxiv.org/html/2512.22925v1) §III–V：输入轨迹真实，所设 edge/cloud 算力、精度、阶段单位与请求敏感参数不是实测，长时均值控制有 Slater 等假设，不授在线 deadline 或部署收益。两项可按局部系统机制入选。 [23029](https://arxiv.org/abs/2512.23029v1) 固定量化 30B 消费卡服务的人口负载基线无新资源决策对照；[23707](https://arxiv.org/abs/2512.23707v1) 目标是多个科学领域的研究计划训练，按暂缓范围关闭，不扩大到应用或生物相关正文。
- [VACP v1 PDF](https://arxiv.org/pdf/2512.22682v1) §3.2 T1 声称平均 3,247 个 token 各自 `p>1e-5`，但 rank>1,000 的平均尾质量只有 0.031%。逐样本阈值计数为 `N` 时，尾部至少有 `max(N-1000,0)` 项过阈，因此该总体的尾质量至少 `(3247-1000)*1e-5=2.247%`；不采用两数字的联合叙事。§4.1 的边际界要求固定 mask 及条件校准的交换性；有限样本未见漏项不证明 `p=1`，同 calibration 选温度也非另留校准。T2 mask+temperature 89.7%，T4 只换测试到 WikiText 为 88.4%，不获“90% 覆盖已验证”或逐请求保证。可保词表支持和集合大小折衷，不采错误表或等预算泛化。
- [OmniAgent](https://arxiv.org/html/2512.23646v1) §4/T4 与[作者仓库](https://github.com/KD-TAO/OmniAgent)：明确三事件 12-28 仓库、12-30 论文、次年 03-11 代码，不把当前项目页回填为更早已公开全文。音频引导按需视觉验证与密集抽帧区分；同一 benchmark 上与 DVD 的均时差是框架联合对照，不识别音频的唯一归因或所有工具的净费用。 [LLM-PeerReview](https://arxiv.org/html/2512.23213v1) T1 加权在 AlpacaEval 小幅低于简单均值；T2 每集只计 200 题四候选的评分费，不是全流程。 [GaussianDWM](https://arxiv.org/html/2512.23180v1) §4.5/T4 高级条件单用失败、与低级结合只改善部分 FID；附录 T7 较大视移 FVD 反退，均不证明真实性或行动。 [EPD](https://arxiv.org/html/2512.22796v1) §III-B 的真实轨迹存在性不保证 `K=2` 的 Euler 试点精确；Para.NFE 不等计入每次模型前向的工作量，冻结参数的局部反侧不等普遍消除代理奖励退化。

## 实际终稿验收

结论：通过（仅 2025-12-31 日级补查）。已核作者完成实际磁盘保存、[全文自读与机械检查](REPAIR_20261121.md#作者终稿自核)后通知的同一份 [V3 完成稿](../../31/README.md)，报告 SHA-256 `d4b96138ee3502d478a7781da3e0d61f8bcc1e0abdb24bbf7c05a307fd725d53` 与作者实测一致，只用于标明本次同一文件，不替代以下实际阅读。

1. **结论。** 实读 §1 与 §3、§4 逐一对照：35 个唯一家族，4 项整合、2 项已有覆盖、29 项仅报告；不混入早发重计、未定日或单纯目录线索。不将独核通过泛化为全部原文主张成立或行业性能验证。
2. **来源覆盖。** 核 14 个到期每日源的有界停止与实际触发的 OpenReview、ICCA 等具名原件；四组登记检索均到尾，系统同义词、相关标题检查及正反控的实际入口/停止点在作者记录与发现记录。用磁盘记录复算 86 个旧精确身份：13/73 并集正好为原池，无重合遗漏；13 个上、下界同属 12-30 BJT，且提交均早于年末延期段起点。新 22695/22925 与恢复的 23422 由精确 v1、相同登记方及登记界支持；六个源历史切片不足、arXiv 日目录不全和 OpenReview 平台验证分别保留，未越界复查。
3. **候选与判断。** 逐项核 35 个候选的题名/精确版本、日期关系、具体准入、分数与最低审阅深度；非候选负侧抽核 5 项（23212、23445、23029、23707、Qwen-Image-2512，复用有据旧层与本次直接题摘），另核 4 项早发或同证不重计（WeDLM、22414、22615、22629）及 22539 日期隔离；23480 的 12-23 ICCA 议程、22442 赛事旧结果均区别于论文方法/评价正文，NestBrowse 不由不可读入口推全球首发。核过本日具名纠错、安全、设计反证及实质修订线索；未把未采样宽命中当全量验证。
4. **证据与书稿。** 核已要求的新反例、版本、更早证据和局部读数修正实际进入正文：VACP 不采用不可能的尾质量，DVP 不采用原训练点全局界或失配支持上的无偏说法，HY-MT 固定作者报告不代 2-bit 制品实证。安全记录限防御性分责、非操作性评价与证据限制。对齐作者实际保存的四个局部 Books 插段及两侧，均通过前述写后检查；Ch49 的硬件反馈/验收和 Ch75 的根/子与外置原文确实已说明相应命题。未声明执行复现、全补表或逐像素对照。
5. **缺口。** 逐段核 §5 和作者具名重开表，没有普通可执行扫描、证据审阅、Books 写入或独核待办。外部历史目录、跨日公告与早正文的可读性问题只作隔离保留，不支持无遗漏或正面保证；明确窗外的发现不另开日报。本轮实际恢复的 23422 不再列为访问保留项。
6. **复核与校验。** 已从磁盘顺读终稿六部分；§6 的通过范围与本记录一致。旧小时窗、原候选零行基线及原 §4 正文原块保持，所有新行只列 12-30，自查 35 行与 35 节标题 URL 配对及四处写入与两项覆盖。实跑当前 `validate_research.py --report`（1 V3，通过）、本地链接及其锚点、报告/来源记录/四书稿的限定 `git diff --check` 均通过，只将同章本日的四段计入。未改他日、原稿、Books、State 或 Git index。
