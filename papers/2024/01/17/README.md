# Daily Research — 2024-01-17

**规范：** V3
**窗口：** 2024-01-16 ～ 2024-01-16
**状态：** 完成  
**Books：** 纳入本次
**检查时间：** 2026-12-03T20:55:18+08:00

## 1. 结论

三个家族均通过标准审阅和独立复核，不拆计旧子项目。GLM-4 All Tools 只采发布时披露的工具接口，不承诺执行、并行或 Assistant API 全量可用；OpenAI grants 复盘只采招募、采集时钟和转录对反馈代表性的影响，不是已经训练上线；XVERSE-13B-256K 披露两阶段扩窗，但 LongBench 常规分项和配置上限不等于验证 256K 有效利用。三项长期约束已由 Ch78、Ch66、Ch22 承载，不改书。MiniMax abab6 发布经核后筛除，未将厂商榜单当技术对照。

注册 arXiv CS 常规路径在日窗内无新公告；没有把两侧原榜当成本窗材料。几个机构的历史目录及两条单件归属不能由现有证据补齐，按 §5 隔离。各来源命中数只指实际检查的入口，不是当日全网的研究产出。

## 2. 来源覆盖

下表范围均为北京 01-16（UTC `2024-01-15T16:00Z` 至 `2024-01-16T16:00Z` 左闭右开）；[发现记录](../_sources/daily-20240117/DISCOVERY.md)保留原件、范围及排除依据。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)实际解析 1,441 条，窗内仅 08:00Z grants 复盘；定点读官方正文、团队早稿与 01-16 报告。 | 已检查 | RSS 只覆盖其载明目录；GitHub 精确分支查询限流，但不阻塞已读发布稿及子项目原稿。 |
| SRC-ANTHROPIC | [01-19 Research 回放](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research) 32 条，首 01-14、次 2023-12-07、末 2021-12-01，无下一页；[01-17 News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)可见头部 2023-12-19，只作旁证。 | 已检查 | 恢复范围内无窗内材料；不宣称目录外均无。 |
| SRC-GOOGLE-AI | [DeepMind 第 7 页](https://deepmind.google/research/publications/page/7/) 六条 01-16 标签，按范围或版本逐项关闭/隔离；[Research 1 月博客](https://research.google/blog/2024/01/)日期夹到窗两侧。 | 受阻 | [01-18 Google Publications](https://web.archive.org/web/20240118124302id_/https://research.google/pubs/)只还原筛选壳；GATS 原件日界见 §5。 |
| SRC-META-AI | [FAIR Publications 第 20 页](https://ai.meta.com/results/?page=20&content_types%5B0%5D=publication)保存原件实读 24 个不同卡片；近期段两条 01-18 后紧接 01-09 的 Triton SplitK，再到 01-06，无 01-16 标签；[MAGNeT 精确提交](https://huggingface.co/api/models/facebook/magnet-small-10secs/commits/main)只核具名工件，01-16 父子差分仅卡片元数据。 | 已检查 | 结算第 20 页目标日期截面，不宣称全站覆盖；AudioCraft 分支限流，唯一仍有当窗信号的 MAGNeT 工件首发待证，见 §5。 |
| SRC-QWEN | [01-30 Blog 回放](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)全部五项，2024 两项为 01-23 / 01-25，无分页；未收。 | 已检查 | 仅结算博客可见目录；Qwen/Qwen-VL 分支提交核验限流，不能据此断定无工程更新。 |
| SRC-DEEPSEEK | [同期附近官网回放](https://web.archive.org/web/20240113134135id_/https://www.deepseek.com/)为壳；[API 日志](https://api-docs.deepseek.com/updates/)为较晚序列，定点对照 [DeepSeekMoE v1](https://arxiv.org/abs/2401.06066v1)身份。 | 受阻 | 官网同期研究列表未回放；LLM/MoE 仓分支按日查询限流。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)及[可得最近回放](https://web.archive.org/web/20260330170939id_/https://platform.kimi.com/blog)、[团队现行研究仓目录](https://github.com/MoonshotAI)均未还原 2024-01。 | 受阻 | 缺同期长上下文/推理/Agent 公共原始目录。 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停的必查源，未访问。 | 受阻 | 仅在用户解除暂停后重开，不是零命中。 |
| SRC-ZAI | [现行 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)；定点实读 01-16 [活动回顾](https://www.zhipuai.cn/zh/news/8)及[同团队署名全文](https://developer.volcengine.com/articles/7324902081213497371)，一家族。 | 受阻 | DevDay 接口证据可用；研究目录同期回放未得，ChatGLM3 默认分支查询限流。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)和[公开论文](https://seed.bytedance.com/en/public_papers)、存档的 US/CN 两类目录 API 数据；US type 1 取得 47 个独立实体（提示 52），最早北京 01-19；其他切片均未落窗。 | 受阻 | 目录最早回放是 2025；分页差与空响应均不代表 Jan16 没有发布。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与最近 2025 回放；[ERNIE 默认分支](https://github.com/PaddlePaddle/ERNIE)日期参数返回 200 空数组；[千帆模型变更](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)一月表实读八行，01-12→01-19 邻接，无 01-16 条目。 | 受阻 | 分支与千帆版本表是有界证据，不能填补同期博客/公告。 |
| SRC-XIAOMI-MIMO | [小米发行人披露 p.3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)将首个开源 MiMo 推理模型定于 2025-04；注册的 MiMo 系列不适用于该窗。 | 不适用 | 非小米其他历史研究的覆盖声明。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Blog](https://agent.minimax.io/docs/techblog)未复原同期目录；[署名 abab6 发布说明](https://developer.volcengine.com/articles/7324726629756829722)与 [日期旁证](https://www.mingshivc.com/index/article?id=358)定点核实，筛除。 | 受阻 | abab6 单项已处置；缺历史研究目录，不以现站零命中表述。 |
| SRC-ARXIV | [同期公告延期表](https://raw.githubusercontent.com/arXiv/arxiv-docs/13add154e884df8501b38a929340c452660dac29/source/help/availability.md)与 [01-16 12:05Z 原榜](https://web.archive.org/web/20240116120500id_/https://arxiv.org/list/cs/new) / [01-17 05:19Z 原榜](https://web.archive.org/web/20240117051941id_/https://arxiv.org/list/cs/new)吻合：旧 01-15 New/Cross/Replace 466 项仍在，后继正文为 01-17 三栏 1,426 项。 | 已检查 | 结算含指定 CS 分类的常规公告路径；不扫次日池、不用 Catchup、不证明没有其他机构首次公开。 |
| SRC-OPENREVIEW | ICLR 定点触发：DeepMind 的 DRaFT 与 GKD。查 [DRaFT 论坛](https://openreview.net/forum?id=1vmSEVL19f)、[DRaFT 早版](https://arxiv.org/abs/2309.17400v1)、[GKD 会议稿](https://openreview.net/pdf?id=3zKtaqxLhW)与 [arXiv v2/v3 时序](https://arxiv.org/abs/2306.13649)。 | 受阻 | DRaFT 论坛到验证页，不绕过；已有旧技术原件，未确认窗内重要修订。GKD 未见窗内正文差额。未扩到 ICLR 投稿全池。 |
| 表外：[XVERSE](https://github.com/xverse-ai/XVERSE-13B) | 发布记录、[模型卡 `9dc8165`](https://huggingface.co/xverse/XVERSE-13B-256K/raw/9dc8165302b96ffb3079a646b7cabce01a4547bb/README.md)与紧邻父卡；发布写 01-16，父子实质内容相同；一个发布家族。 | 已检查 | 提交时间不当作工件公开时刻；不把 01-16 的行尾改动单计修订。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GLM-4 / All Tools，DevDay 发布说明](https://developer.volcengine.com/articles/7324902081213497371) | 2024-01-16 | 厂商披露从工具描述到函数与参数，再到工具结果回读的外部接口；多次调用和 API 开放状态必须分开。1+2+2=5 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#从生成文本到环境转移) |
| [OpenAI Democratic Inputs to AI：项目复盘](https://openai.com/index/democratic-inputs-to-ai-grant-program-update/) | 2024-01-16 | 观察时钟、招募入口及本地语言转录各可改变实际可用的反馈分布。1+2+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从目标到证据而不是从指标到目标) |
| [XVERSE-13B-256K，01-16 发布模型卡](https://huggingface.co/xverse/XVERSE-13B-256K/raw/9dc8165302b96ffb3079a646b7cabce01a4547bb/README.md) | 2024-01-16 | 以 32K 续训和 32K–256K SFT 分阶段扩窗；常规长文分项不足以验证配置上限的实效。1+2+2=5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#先拆开四种能力) |

## 4. 证据与知识整合

### [GLM-4 / All Tools，DevDay 发布说明](https://developer.volcengine.com/articles/7324902081213497371)

采用北京 01-16 的披露事件，以[智谱活动回顾](https://www.zhipuai.cn/zh/news/8)定日，具体证据是发布团队署名全文的「All Tools - Function Call」及紧邻的「GLMs & MaaS API」。前者区分用户给的函数描述、模型选出的函数与参数、外部函数回传后继续生成；还声称一次输入可对应多次调用。后者把扩大 MaaS API 提供和邀请内测的 Assistant API 分开。署名稿的火山引擎副本实际迟至北京 01-18 发布，不把转载日期当事件日期，也不以后续 API 文档倒填 01-16 可用性。

这比“模型有工具”多了一份可检查的输入输出契约，但一次输入到多次调用的基数不说明调用是否并行或按依赖序列化、运行时是否真正执行、校验与授权由谁负责，也没有控制相同工具集、工作负载和运行条件来证明泛化、成功率、安全或延迟费用。平台仍需分别核参数、授权、执行和返回值；这是设计判断，不是该发布稿已经实证的实现。未运行接口、未采宣传倍率。不补 Books：Ch78 的[提案→可信执行→观察→模型继续](../../../../books/part-07-agent/78-tool-calling.md#从生成文本到环境转移)及其必要性/准入两道门已覆盖分责，厂商展示未提供能改该机制的证据。

### [OpenAI Democratic Inputs to AI：项目复盘](https://openai.com/index/democratic-inputs-to-ai-grant-program-update/)

采用 01-16 官方复盘与 RSS 元数据，读「Key learnings」下关于时间变化、数字鸿沟两节，并与「Our implementation plans」对照。多组报告意见会随时间变化，未给出可概括的日间漂移幅度；有些团队报告线上招募的人较乐观看待 AI，不能凭此把相关性说成渠道因果。Rappler 的线上和线下讨论还遇到 Tagalog、Binisaya、Hiligaynon 等语言难以用现成工具转录的问题：人已经参加，不等于其发言能以相同质量进入机器可读反馈。复盘无同人口对照、逐语种转录分母、可配对 WER 或反馈后模型结果，不据此估计排除率或训练收益。

工程推断是分开记录目标人口、实际参与者、可用转录与采集时点，有可用记录也不能跳过样本构成和质量审计。补招募、复测和人工/双语复核均有成本，原文未做统一成本对照；本次不访问个人原始发言、不复现实验。「implementation plans」是拟建的反馈采集/编码与后续试点，不是训练、上线或模型行为改善。Moral Graph 与 GSC 的早公开证据不重计。Ch66 的[目标人口/可解析分母](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从目标到证据而不是从指标到目标)和[分布假设](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布)已覆盖这个测量链；不因案例新增对齐设计或书稿段落。

### [XVERSE-13B-256K，01-16 发布模型卡](https://huggingface.co/xverse/XVERSE-13B-256K/raw/9dc8165302b96ffb3079a646b7cabce01a4547bb/README.md)

采用发布日卡片 `9dc8165` 的「更新信息」「模型介绍」「评测结果」，与紧邻父卡以及[团队发布记录](https://github.com/xverse-ai/XVERSE-13B)对读。父子卡都明确作者选择 01-16 发布，差分只在 2023 旧条目行尾；父提交时间不是外部可访问时间，也不算当日技术修订。作者从 XVERSE-13B-2 出发，调整 RoPE 频率基数（10,000 到 500,000），以 32K 序列继续预训练，再用其所述 NTK 插值与 32K–256K 序列 SFT 覆盖更远位置和任务。卡片没有固定 SFT 数据、长度与训练预算后单独消融 ABF、继续预训练、NTK、SFT，不能把收益归给某项参数改动，也未验证作者声称的训练量节省。

作者列出的 LongBench 多数任务**平均** 5K–15K tokens；对照 GPT-3.5-Turbo-16K，XVERSE 在 HotpotQA 为 58.3 对 51.6，Qasper 为 30.2 对 43.3，PassageRetrieval-en 为 63.0 对 71.0。方向有反转，且卡片说明基线优先取已发表成绩、缺则自测，不能按同一配平运行协议读这些列。未提供足以验收 256K 的同模型长度/距离分层、同任务对照或 256K 运行资源/负载测量；未跑权重或代码，不采用 25 万字等价、跨语容量保证或吞吐结论。Ch22 现有[可接收长度、位置有效性、任务利用、系统容量](../../../../books/part-02-model/22-long-context.md#先拆开四种能力)和[目标距离验收](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)已区分四层义务；这是既有位置扩展分支的发布案例，不改书。

## 5. 缺口与下一步

- **本窗终态保留项。** 以下缺口均不用于正面证据、Books 或无遗漏断言，只有得到指定的公开材料才定点重开。
- **Google：GATS / DRaFT 两个定点，不作零命中**。GATS 的机构 01-16 标签与唯一全文链接身份已核；v1 提交已是北京 01-17。仅当有北京 01-16 的独立作者全文/已公开版本及日期凭证时重开 GATS 本窗判断。DRaFT 论坛遇验证，早版正文支撑旧稿、不能排除尚未可审的窗内实质差额；可重开材料是该论坛同期公开的版本和日期，且具体变更应影响奖励反传、截断或等价评价。二者目前不作正面证据或 Books；详见发现记录。
- **Meta：MAGNeT 首次公开工件**。已排除这次卡片元数据改动是技术修订，早论文不重计；首发仍只缺以 exact checkpoint 身份绑定的同期公开时间。恢复时用官方带日期发布记录或当日可访问原工件的保存原件来判，不能用创建、commit、当前公开或后续包版本代替。只重开原工件事件，不把同一家族旧机制迁日。
- **目录级外部保留**。Google Research Publications、DeepSeek、Kimi、智谱 Research、Seed、ERNIE、MiniMax 的缺口以 §2 的实际入口/切片为界。只在得到覆盖北京 01-16 的机构原始目录正文、当窗发布记录，或能证明目标时段端点与必要分页完整的公开存档/API 时，定点回到对应来源。Qwen 已查博客之外的 Qwen/Qwen-VL 分支限流，只在取得对应日期段提交/公告且有实际机制信号时重开 engineering 切片。失败的目录、空响应和个别具名补证均不作无遗漏声明；暂停混元不自动重开。

## 6. 复核

复核者：本对话主协调者（非本日报作者）。

结论：通过

实核延期表与当日 12:05Z 的 466 项旧榜、后继 1,426 项新榜，不把两侧名单算进本窗。独立复读 3 项原始证据、OpenAI RSS 的实际日期、GLM 发布事件与署名副本的日期区别、XVERSE 父子模型卡和同表正反结果，核三个稳定知识节点及正文链接，无 Books 写入。[独立准入](../_sources/daily-20240117/INDEPENDENT_FIRST.md)所列早稿、MiniMax 发布及旧会议原件与本日结论分开；另抽核 DeepMind 专域博弈摘要、FAIR 分页日期、MAGNeT 的卡片元数据差分和千帆当月表。§5 所列确版与目录缺口未冒充覆盖通过；机器校验只支持结构与可判定一致性。
