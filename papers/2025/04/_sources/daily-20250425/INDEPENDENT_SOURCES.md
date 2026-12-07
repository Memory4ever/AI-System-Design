# 2025-04-25 非作者回执：来源、具名补查与代表排除

复核者：Mencius（Codex，本日非作者）。范围仅北京 2025-04-24；对照 [SOURCES](SOURCES.md)、[DISCOVERY](DISCOVERY.md) 和实际官件。Harvey 所领 New #116/#138/#163/#333/#384、#30/#39/#83/#151/#235/#259/#285/#386 未复核；已签其他候选也未重读。仅签下列分项，**不签 DAY**。

## 实际来源及停止范围

| 来源 | 独立复验与边界 |
| --- | --- |
| SRC-ARXIV | 两份 [04-24 同榜原件](https://web.archive.org/web/20250424053543id_/https://arxiv.org/list/cs/new)分别实算 2,121,893 B、同 SHA-256 `df4251378a0142fc780361f5ecc0f7e1390650725a1075b336b63b13bf8d269c`、同 Thursday 04-24 页头；解析三段为 388 New、52 Cross、272 Replacement，712 个唯一 ID。北京时间窗为 UTC `[04-23 16:00,04-24 16:00)`；[历史日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)周三 20:00 EDT 是北京周四 08:00 的计划钟，不是实际换榜钟。只抽原榜具名位置，不把数量当已读篇数。 |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,435 条按原时区复算，本窗唯一条为 [Business webinar](https://openai.com/business/learn/new-in-chatgpt-for-business-april-updates-2025/) 04-24 00:00Z，北京 08:00；左邻是 04-23 10:00Z 图像 API，右邻是 04-29 18:00Z Sycophancy。webinar 日期也见于原正文，已有能力演示不支持新的模型、机制或上线时钟。[Research Index 实档](https://web.archive.org/web/20250424225417id_/https://openai.com/research/index/)解包体 238,747 B，有 9 个实卡 `time`，最新 04-16。两条入口的限定范围通过，不外推其它渠道。 |
| SRC-ANTHROPIC | 两份 News 缓存 587,177/587,305 B 指同一政策卡 `04-23T15:05:00Z`，为北京 04-23 23:05、在左界前；只核条目身份。04-26 Research 缓存 366,392 B 的 [model welfare](https://www.anthropic.com/research/exploring-model-welfare) 为 `04-24T10:59:00Z`（北京 18:59），正文是启动研究计划，未交付新评价/机制；排除成立。补读 [04-25 Engineering 实档](https://web.archive.org/web/20250425151510id_/https://www.anthropic.com/engineering) 247,933 B：置顶的 04-18 Claude Code 指南与下一张 03-20 Think Tool 卡均窗外，只签可见卡。SDF 作者日期为 April 24，沿用既有 Basic Science 非敏感证据签收，不重查、不扩双用范围。 |
| SRC-GOOGLE-AI | DeepMind 两页近邻 04-26/22，04-24 [MELODI 卡](https://deepmind.google/research/publications/121073/)与 [2410.03156v1](https://arxiv.org/abs/2410.03156v1) 同名同作者且同缓存压缩主张；不是改期。04-24 [Music AI](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)官文说明 Lyria 2/访问与编辑能力，无新可核算法/同条件评价；ZAPBench 是领域脑活动预测。Google Pubs 04-25/27 两份真档重算每份 15 个不同详情 URL、86 个空 `li`、交集 **4**，两档均窗后，卡无日级证据；这一路受阻而非零命中。 |
| SRC-META-AI | 当前同筛选 p8/p9 可见 04-25/17，[04-25 Blog 实档](https://web.archive.org/web/20250425162024id_/https://ai.meta.com/blog/) 实见 04-23 Litmos 前邻；Engineering WP 有界查询原 HTTP 200、`X-WP-Total: 0`、`[]`。这三条限定成立，但不是 [Research 根](https://ai.meta.com/research/) 的同期历史目录；当窗原根未获。本次近窗可用性入口未返回可读结果，不重复请求；不能把检查结果外推至全部 FAIR。 |
| SRC-QWEN | [p2](https://qwenlm.github.io/blog/page/2/) 末 Qwen3 04-29、[p3](https://qwenlm.github.io/blog/page/3/) 首 QVQ-Max 03-28。仅签相邻 Blog 卡，不签仓历史。 |
| SRC-DEEPSEEK | [官方 API 日志](https://api-docs.deepseek.com/updates/) 03-24 / 05-28 界成立；新闻、API 与论文首发不是同一事件，Seed 卡提 DeepSeek-Coder 不作发布。DeepSeek-V3、DeepEP、DeepGEMM 三份具名请求缓存均 HTTP 403/`x-ratelimit-remaining: 0`，未重试；还缺当窗官方 Research 原件。不能只写“仓缺口”而暗示 Research 已关。 |
| SRC-MOONSHOT | 重新解析 [平台更新记录](https://platform.kimi.com/blog/posts/changelog) 的 04-07 / 05-06。已读 [Kimi-Audio 官仓 News](https://github.com/MoonshotAI/Kimi-Audio#-news)：04-25 是 Instruct 权重、推理代码、评估套件及技术报告，**Base 权重写 04-27**。两个 registry 元数据接口本次不可读，SOURCES 转录的容器创建字段不代权重时钟；官仓日标已足以排除这几件发布落本窗。Kimi-VL、Kimi-k1.5、Mooncake 的缓存均为 rate-limit JSON，不报零、不换通道。 |
| SRC-BYTEDANCE-SEED | 重算 API 论文 token40=19、Blog token0=17、token20=19。论文原相邻卡是北京 04-22 Prompting Depth Anything、04-24 PIE、04-25 ShadowKV；博客 ICLR 04-23 至 Embedding 05-12，后页首 05-28。PIE 外链是 `2407.03157`，[精确旧 v1](https://arxiv.org/abs/2407.03157v1) 同名同作者；未声明新版本。论坛缓存为验证页，未重试，不拿目录日期重计。 |
| SRC-XIAOMI-MIMO | 官公开史只给 2025 年 4 月；实解析 [首代 Base 元数据](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base) `04-29T23:41:27Z`（北京 04-30）。本窗早于所核注册 MiMo 技术线公开资产，可限定写不适用；不外推小米其余研究，不把建档时间说成发布。 |
| SRC-ZAI、SRC-BAIDU-ERNIE、SRC-MINIMAX | 重新解码指定 CDX 缓存均为 `[]`，不是论文零命中证据；现 Z.ai Research / MiniMax Agent Code Research 不是本窗目录。ERNIE 4.5 Turbo / X1 Turbo [原官文](https://cloud.baidu.com/news/news_01bea4b7-a6b4-432d-a8cb-647c288c7fda) 标 04-25；窗内百度云 MCP 接入也不填 ERNIE 研究缺口。这三路保持受阻。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问、不替代；仅授权恢复后重开。 |

## 实际触发与具名机构排除

- **SRC-OPENREVIEW。** 两个具名访问要分开记。PIE 的 `zqzsZ5cXbB` 实得验证页，旧 arXiv 已足够判再上目录不重计。Google [一般卡](https://research.google/pubs/sufficient-context-a-new-lens-on-retrieval-augmented-generation-systems/)与 [ICLR 卡](https://research.google/pubs/sufficient-context-a-new-lens-on-retrieval-augmented-generation-systems-2/)同题同六作者；[Google 会期目录](https://research.google/conferences-and-events/google-at-iclr-2025/)列同项，作者所记 `Jjr2Odj8DJ` 官方 PDF 访问受阻，未再次请求。将 OpenReview 必要原件标「受阻、只指两具名页」，但不把缺件计成新候选、也不推倒已有 arXiv 修订判断。只在原入口恢复或有同版本作者正式公开原件时重开逐字差额。
- **ICLR 与百度/MCP。** [ICLR 实际日程](https://iclr.cc/Expo/Conferences/2025/talk%20panel/37440)明确 Thu 24 Apr 13:00–14:00 +08；说明仅给方向，不给新算法或可审对照，不把讲演安排作论文首次公开。百度[原公告 3238](https://cloud.baidu.com/support/news?action=detail&id=3238)的页面 `11:22` 与内嵌 `11:22:36+00:00` 各自都落 04-24，但不是同一个已证钟点；[Comate v3.7.0](https://cloud.baidu.com/doc/COMATE/s/Qlup6nu65)的当日块仅是产品支持和规则选项。[当时 MCP 规范](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)已区分旧 HTTP+SSE 与 Streamable HTTP，不能用产品的接入支持证明它实现了新传输或新权限机制。均只签具名排除，不扩 ICLR/协议发布史。
- **SRC-DEEPEP / SRC-DEEPGEMM。** 如果在 §2 展开实际做过的具名仓检查，仅用清单 ID 和「受阻」；不是已有同窗重大 release 的正面触发证据。也可把两条精确范围和 403 留在 SRC-DEEPSEEK 的依据中，以免当成另一轮扫描。无证据触发其他组件的普通发布史。

## 高信号改判（作者仍可执行）

- **Replacement #527 Attention Tracker，须从重复改为重要修订。** 同榜身份 `2411.00348`；直接比较固定 [v1 Table 1/2](https://arxiv.org/html/2411.00348v1#S5) 和 [v2 Table 1/2](https://arxiv.org/html/2411.00348v2#S5)，不是同表。Table 1 两套评价都新增 Mistral 行；原 deepset 检测列中 Qwen2 0.99→0.98、Phi3 0.99→0.97、Llama3 0.93→0.99，方向不一；Table 2 的 All AUROC 也从 0.809→0.821。保留检测评价人口/数值发生变化，不猜重跑、模型改变或更安全。请作者深审**仅聚合防御评价**并投影为修订、不重复评分；不采用输入、检测参数选择细节、规避或复现材料。该项不是外部受阻。
- **New #242 JEPA for RL，改判准入 2+1+2=5，标准审阅。** 原榜 `2504.16591v1` 的 [§3/Fig. 3](https://arxiv.org/html/2504.16591v1#S3)有明确的梯度路径对照：保留 JEPA 损失、无方差正则时，切掉 actor/critic→encoder 梯度会塌缩且奖励不起；保持断梯度但加正则可避免塌缩、策略仍学得比端到端梯度慢。每配置五次、首 100k 环境步、仅像素 CartPole。Fig. 3 画 episodic return，方差结论来自 §3 正文；该反侧能区分“防塌缩”与“学习可被控制器有效消费的状态”，不是仅单任务换模块，也不能普推多任务或真机。作者只需核 Fig. 3 和对应结果描述、§2 方差项，按 ROADMAP 路由 Ch25 比对现文，不扩大其他 JEPA 项或预签 Books。

## 其余具名排除与抽检

- **#103 [Symmetry-Aware v1](https://arxiv.org/html/2504.16312v1#S3)，维持限定排除，改用准确理由。** §2.2、Table 2/4 的 Random Label Embeddings 是**随机初始化固定的标签向量，encoder 实际受监督训练**，不是随机猜测或未训练负对照；Table 2 的随机猜测是独立 50% 行。训练法在同一 Wikidata 关系族、模板内饱和；Table 2 所报样本数、MNLI 遗忘同为所测条件，不证明结构目标独立于模板/搜索预算的跨关系收益。不要以“随机模型也 100%”作关闭论据。若将来有实际跨关系/模板对照，只重开这项。
- **#185 [Harden and Catch v1](https://arxiv.org/html/2504.16472v1#S3)、#228 [GoalAct v1](https://arxiv.org/html/2504.16563v1#S4.SS2)、#314 [HEMA v1](https://arxiv.org/pdf/2504.16754v1#page=6)，维持排除。** #185 是既有 JiT 经验与防御性的测试/oracle 定义，§3 区分现版通过以防未来回归与现版失败但需 oracle 判定的缺陷；限定精度再看召回是建议，非本次新部署实证，不把预期行为变化当缺陷。#228 在同 GLM-4-Plus、单 LegalAgentBench 上只证明去各组件有代价（去全局计划 0.8710→0.7896），不隔离共享预算下与其它层次执行器的稳定机制差。#314 §4.1 表的 AUPRC 是 0.19（Raw）/0.46（Compact）/0.72（Compact+Vector），相对 Compact 不是翻倍，0.53 仅相对 Raw 的绝对差；§4.3 的 21.4→14.1 ms 是 lookup，R@50 同时 0.74→0.72，不是端到端或新持久化契约。保留证据冲突，不采用摘要倍率。
- **#529/#610/#652 三对非实质修订通过。** 比较 [LumosCore v3](https://arxiv.org/html/2411.01503v3)→[v4](https://arxiv.org/html/2411.01503v4) 的 Interleaved Wiring、调度和实验正文，21 个已识别结果/数据表文本相同；[单序列并行 v2](https://arxiv.org/html/2503.20533v2#S4)→[v3](https://arxiv.org/html/2503.20533v3#S4) 的 §3/4 方法与 3 表无变化；[CAOTE v1](https://arxiv.org/html/2504.14051v1#S3)→[v2](https://arxiv.org/html/2504.14051v2#S3) 的 §3/4 及 10 个已识别数据表内容无变化。只签看过的段/表，不推所有资产字节相同。
- **学习/应用/范围外抽检。** 从原榜读完整题摘：#25 是于两语警务公报上组合既有 RAG，无可迁移新检索契约；#150 是 24 人工种子例的竞赛蒸馏流水，排名不识别组件收益；#206 是导航融合和单类任务对照，未呈现独立的新状态/动作接口；Cross #440 的对象为钙成像运动解码，暂缓领域。以上只证明所列抽样，不外推其他条目。

## 交作者：普通待办与外部保留分开

1. **可执行：** 改正 #527 两版同表的错误、#242 的单任务理由，按上文完成相应正式审阅及投影；改准 #103 的随机标签表述。来源记录可直接补 Anthropic Engineering 真档与 Kimi-Audio Base 04-27 日标；Google Pubs 保本日交集 4，FAIR 与 DeepSeek 不把旁路日志写成 Research 日目录。Harvey 的 13 项仍由原 owner 处理，不在此回执签收。
2. **本窗终态保留项：** Google Pubs、FAIR/DeepSeek/Z.ai/ERNIE/MiniMax 未恢复的日级档，须实际带日原始目录或具名同时期正式正文才重开受影响源；六个限流仓只等同窗正式 release、可定日合入原件或原入口恢复；OpenReview 只等两具名页可读或同版本官方原件。混元只待用户授权。均不用于正面证据、Books 或无遗漏断言。不再重试受限路径，不做广泛搜索。

## 定点正式复核预留及 §2 实盘回核

Mencius 作为本日非作者接 **#527 / #242** 的后续正式复核；Dirac 仍为作者。当前 [作者证据](EVIDENCE.md) 还没有这两项正式稿，本段只登记范围，不预签证据、Books 或 DAY。作者落稿后，#527 只核 v1→v2 防御聚合 Table 1/2 的人口与数值差额、反向变化和 Books 边界；#242 只核 exact v1 §2 及 §3/Fig. 3 的四种配置、方差正文与回报图各自能证明什么、Ch25 的实际处置。另回核 #103 排除措辞；不重复任何既签候选或 Harvey／Feynman 的分批工作。

- **已对上实盘。** [§2](../../25/README.md#2-来源覆盖) 的 Google Pubs 两档均窗后、每档 15 真卡并相交 4 个 URL、必要资料受阻；OpenReview 两具名验证页、MCP 仅旧兼容、混元暂停，以及 Qwen、Seed、MiMo 的限定范围均已体现。arXiv 行当前「未完成」与仍待正式处理的候选/修订相符；不是待扫 712 条。等可执行项完结后再同步停点。
- **须同步的缺口。** `SRC-META-AI` 保留三个已核入口，补「FAIR 同期 Research 根未恢复」，必要根缺件应记受阻，不把三切片当根目录覆盖；`SRC-DEEPSEEK` 去掉「仅仓库历史留项」，同时保留当窗 Research 目录缺口和三仓限流。§5 两项均列独立重开条件：当期可读根目录或可定日具名正式原件；仓限流只随原入口恢复或实际具名发布/合入原件定点重开，不作为正面证据、Books 或无遗漏断言。
- **可直接同步的范围/日期。** `SRC-ANTHROPIC` 将含混的「两侧实际页」按入口写清：News 的两档与左界前政策条目，Research 的 04-26 实档及窗内 welfare，再列已读 04-25 Engineering 实档、可见两卡在窗前。不要把档案捕获时间当发布日期或把两张 News 档叫作窗界夹窗。`SRC-MOONSHOT` 明写作者官仓所列 Instruct/推理/评测套件/报告 04-25、Base 权重 04-27；创建记录只作独立工件字段，仓限流状态不变。

最终汇总由没有参与当日作者稿的复核者完成；本段不授权变更 canonical，不代替 Dirac 的作者同步。修后只需回核这些实际位置，不重扫来源。

## 两项正式证据与来源修后回执

复核者：Mencius（Codex，本日非作者）。定点对照 [Dirac 实际正式稿](EVIDENCE.md#来源回执改判的两项证据)、原版必要段表及当前 Books owner。沿用已核日期和准入，不重扫或重读其他候选。

- **#527 Attention Tracker：重要修订的正式证据通过（按下列限定投影），不重复评分，Books 仅报告。** 精确 v1/v2 [Table 1](https://arxiv.org/html/2411.00348v2#S5.SS1.tab1) 的两个数据集块均增 Mistral；deepset 原模型的检测 AUROC Qwen2 0.99→0.98、Phi3 0.99→0.97、Llama3 0.93→0.99，非同方向。精确 v1/v2 [Table 2](https://arxiv.org/html/2411.00348v2#S5.T2) 的 All 0.809→0.821，但**两版表题均明确是 Llama3/deepset**，不是 Table 1 跨模型平均。作者稿的「所属模型人口已变」不能修饰 Table 2；最小改为「Table 2 在两版均标 Llama3/deepset 的 All 条件下由 0.809→0.821；标称模型和基准相同不证同批重跑或差异原因」。Table 1 扩了受测模型并不解释 Table 2 差额。限聚合防御评价；不核或采用攻击材料、检测配置操作或复现。当前 [Ch66 L436](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L436) 正文已分排序、独立校准、低误报工作点与实际放行，保目标人口、回退和复验成本；这次表格差额不改变该判据。
- **#242 JEPA for RL：exact v1 标准证据及仅报告通过，2 + 1 + 2 = 5。** [§2/Eq. 2](https://arxiv.org/html/2504.16591v1#S2) 确为逐维 batch 方差先平均、上限 1 后取负；动作条件的 predictor 与 EMA 目标编码另算，后者不反传。[§3/Fig. 3](https://arxiv.org/html/2504.16591v1#S3) 四配置各五次、前 100k 环境步、只画像素 CartPole 回报：纯 PPO 也有部分学习；保 JEPA 无方差时断训练梯度出现塌缩而回报不起；保持断梯度而加方差项恢复学习，仍慢于 JEPA 加 actor/critic 直接更新 encoder。方差和继续训练有时恢复是正文报告，不是 Fig. 3 轴或永久塌缩证明。未测匹配墙钟，不引出多任务或真实控制。实读 [Ch25 L1043](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L1043) 的反塌缩、状态充分性与实际闭环分工及其后诊断改善但 PushT 规划点值反退段；本项仅补局部 PPO 梯度对照，不需改书。
- **#103 与四条覆盖回核通过。** DISCOVERY 已分「固定随机初始化标签向量下的受监督 encoder」与另列 50% 的 Random Baseline，不把模板内饱和写成跨关系能力。日报 §2 已将 FAIR Research 根及 DeepSeek Research 同期目录分别隔离，DeepSeek 三仓仍限定限流；Anthropic 分开 News／Research／Engineering 实际切片与发布钟，Kimi-Audio 分清 04-25 Instruct 等与 04-27 Base。§5 已点名两个历史 Research 缺口与具名材料重开。终态措辞仍建议明写「不用于正面证据、Books 或无遗漏断言」，不新增来源请求。

本回执允许作者按更正限定投影两项，不提前验收正改写的 §3/§4 或签整日。只追加本文件。
