# 2024-07-03 Daily：发现与恢复记录

窗口：北京时间 2024-07-02（UTC 2024-07-01 16:00Z 起、2024-07-02 16:00Z 前）；执行：2026-12-02 23:29 起，UTC+08:00。[报告](../../03/README.md)维护候选和判断。按本日独立读取合同；不用 Catchup、旧 Weekly、其他日报或周频来源反推。腾讯混元整源、不可分材料和用户指定 OpenReview 单件保持暂停，不打开直接入口或替代路线。AI for Science 暂缓。

## arXiv 公告与停止范围

- [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=2024070200&to=2024070215&output=json&fl=timestamp,statuscode,length)列有当日存档；[20240702020526 原页](https://web.archive.org/web/20240702020526id_/https://arxiv.org/list/cs/new)仍显示 Monday, 1 July 2024，[20240702024818 原页](https://web.archive.org/web/20240702024818id_/https://arxiv.org/list/cs/new)已显示 Tuesday, 2 July 2024。后者北京时间 10:48:18，快照时刻不是按篇精确公开时刻。用原页 `/list/cs/new` 标题与段号核新稿身份、日期，排查早于 arXiv 的作者正文，不由 v1 提交时钟倒推。晚更新的修订用各自原件辨明。
- 后者 HTML 3,905,840 bytes，SHA-256 `47d825bdcef0d4fd0f04bd747b8be229d870ac6d898e8e57756dfc3e93dc4f16`。页眉与实际 dt/dd 解析都为 new 764 / cross 75 / replacement 493；三个 heading 明示 showing X of X，停止于各段 764/75/493 项，未用全 1,332 展示记录当发现池、待关闭清单或候选数。
- 对原页按 primary/secondary 分类和去掉标签后的题名做窄筛：cs.CL/LG（基础模型、长上下文、训练/数据混合、预训练目标、偏好、推理/评价）；cs.DC/AR/PL/OS/PF（LLM serving、调度/P-D、CPU/GPU kernel、定点通信、MoE/sequence parallel、资源计量）；cs.AI/IR/MA（语言模型规划/Agent/检索含 RAG、评测、记忆/协作）；cs.CV/RO（VLM、世界模型、生成基础模型、具身与 VLA、DiT 优化、闭环控制）。联用 large language/LLM/foundation, prompt/KV/token, mixture/sparse expert, pretraining/training/parallel, GPU/kernel/accelerator, inference/scheduler, multimodal/vision-language, action/behavior/policy, retrieval/evaluation/search/planning 等表达；对名称不直观的相关分段用原标题补检（如 RegMix、Teola、FORA）。题名只决定读哪些完整题摘，不决定录取；跨列去重归精确 ID。
- [DataCite 按注册时钟试查](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2407.%2A%20AND%20registered%3A%5B2024-07-01T16%3A00%3A00Z%20TO%202024-07-02T15%3A59%3A59.999Z%5D&client-id=arxiv.content&page%5Bsize%5D=3)返回全领域 1,531 条，仅取第一页 3 条作为恢复验证，不用这个数量计 CS、报告候选或公开事件；例如 `2407.00805` registered `2024-07-02T03:05:03Z`，原始 #399 的正公告可直接界定日期。注册日不单独证明公告或全球首公开；本 window 已有原始公告优先。[历史规则的官方正文](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)载公开才发最终编号；[2024 官方节假说明](https://blog.arxiv.org/2024/05/15/attention-authors-temporary-changes-to-announcement-schedule-due-to-upcoming-holidays-and-staff-development/)中 7 月 4 日停发，不套用到本日；[DataCite 定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)区分注册与创建。

## 首批准入与便于复查的原件

最初 12 项在 New 段：#32 QLM、#56 T-MAC、#72 OmniJARVIS、#159 Teola、#275 Packet Spraying、#302 Parm、#310 WallFacer、#676 SummHay、#707 FORA、#717 ColPali、#743 RegMix、#750 AI Agents That Matter。原件由报告链接定位，逐项访问当前 abs 查看版本/公告；下载正文优先使用 exact-v1 HTML，不采用现在 v2+ 的结论。现有候选的版本史与轻量撤回/修订说明逐项检查，未用后来 v2+ 的结果回填 v1；替换段另保精确版本。不核未披露实现，不声称复现。

| 材料 | 处置与依据 |
| --- | --- |
| [2407.00079 Mooncake](https://arxiv.org/abs/2407.00079)（#50） | [原作者项目记录](https://github.com/kvcache-ai/Mooncake#-news)标注技术报告 6 月 26 日发布，后有 6 月 27 日同系列机制原文；原始 v1 不作本日首公开。v2 是 7 月 2 日 02:49:35Z 的提交、晚于本页快照；不以提交时刻声称落窗修订。 |
| [2407.00215 CriticGPT](https://arxiv.org/abs/2407.00215)（#109） | [OpenAI 6 月 27 日研究原文](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4/)直接附 [论文 PDF](https://cdn.openai.com/llm-critics-help-catch-llm-bugs-paper.pdf)，arXiv 是后到渠道。 |
| [2407.00023 Preble](https://arxiv.org/html/2407.00023v1)（#17） | [WukLab 作者帖](https://mlsys.wuklab.io/posts/preble/)标 May 7，公开核心相同（缓存 affinity、全局负载、具体比较），但现在出链同一 7 月 ID。[Wayback 历史找回](https://archive.org/wayback/available?url=mlsys.wuklab.io/posts/preble/&timestamp=20240630)最接近 06-30 的可见快照是 07-21；不能证明 May7 的当时公网正文，也不推定其缺席。保留日期疑点，待有早稿历史或作者可定日期原件重开。 |
| [2407.01489 Agentless](https://arxiv.org/html/2407.01489v1)（#740） | 原稿 v1 是 7 月 2 日 arXiv 已证正文；[官方仓](https://github.com/OpenAutoCoder/Agentless#-news)称 1.0 release July 1 且复述 82/300、每 issue $0.34；[GitHub v0.1.0 精确发布](https://github.com/OpenAutoCoder/Agentless/releases/tag/v0.1.0) HTML 的 relative-time 为 2024-07-02T01:21:17Z（北京时间同日 09:21:17）。artifact 和论文是同家族不同事件，不以 README 的本地 July 1 改日报归属。 |
| [2407.00024 LMVD](https://arxiv.org/abs/2407.00024v1)、[2407.00224](https://arxiv.org/abs/2407.00224v1) 多模态生存预测 | 临床筛查/癌症结局领域目标，不打开详细应用技术作研究主线；AI for Science／应用暂停，保题名身份。 |
| [2407.00118](https://arxiv.org/abs/2407.00118v1) 多模态到世界模型综述 | 完整题摘梳理历史架构与现有实现；未提出可区分新机制、边界或改变设计选择的反证。 |
| [2407.00365](https://arxiv.org/abs/2407.00365v1) 金融知识 LLM | 完整题摘增量是面向金融的语料/指标，没有跨场景核心系统判据。 |
| [2407.00029](https://arxiv.org/abs/2407.00029v1) CPU distributed inference | 完整题摘的主要对比是与人工阅读速度比较，§2–3 已定点核：三种改动虽可描述，只有 Qwen-72B、四颗 Xeon 8575C、输入 512、batch 1 的 TPOT 单点，不对照任何同条件实现或消融来分离它们，未显示具体设计取舍。关闭、不评分。 |
| [2407.00600](https://arxiv.org/abs/2407.00600v1) GenderBias-VL | 复核 §3–4 后转入报告：单条反事实选择翻转补 aggregate 盲点；限制合成样本的保真，不拿生成编辑当无混杂。 |

第二批已写入报告；可按 archived IDs 与报告的精确版本重走，不把第一次待续清单当最终处分。新稿中最初亲核部分增加了专门对照/失败条件；Book POST 记录见 Ch36 条目。

后续窄查的 New 段标号：#48 Logicbreaks、#112 Rationale、#155 LiteSearch、#173 RICHES、#250 ConU、#352 BAPO、#432 MoE-CT、#445 多模态 ICL、#476 EEP、#555 BERGEN、#603 RAG 最佳实践、#686 Diffusion Forcing、#716 FastCLIP、#741 LLM See, LLM Do、#752 MIA-Bench，均按 exact-v1 进入本报告；保留日期清单和 §4 所列实际条件，不认为所有摘要段都采用。LiteSearch 是 Tencent AI Lab 独立署名的 arXiv 稿，policy 使用 Mixtral/Llama3，value 使用 Llama3；原稿没有混元模型、服务、研究页、仓库或其他不可分材料，不按混元来源检索或引用它。只核报告收录的独立机制；不恢复暂停来源。

最后一轮关闭已具名的所有 12 项非攻击类假设：异构能耗 .00010、过程反馈 .00087/.00390、VLA/表示 .00451/.00626/.00633/.01079/.01290、训练与数据 .00952/.01031/.00436/.00263，均按报告 §4 的具体负载、对照、费用与反侧限定。Math/Stat 主条目 .01079 的 cs cross #827 另核精确 arXiv DOI 和 v1/日程，注册字段取官方而非替代首次公开；导出范围没有因此扩至全部统计学。

- **安全信号分层排除 [Unaligning Everything](https://arxiv.org/abs/2407.01157)：** 官方 abs 有与 [2401.15568](https://arxiv.org/abs/2401.15568)、[2402.08473](https://arxiv.org/abs/2402.08473) 的实质重叠提示；这是备注而非撤回。前两项同团队已观察表征的多对一/局部脆弱与系统评估反差。到本稿结论，应用到共享图文空间的设置有扩展，但新防御只是方向，未验证能改旧知识中的表示/事实交接；因此不重收或计任何操作性演示。没有确认同一逐字正文，也不把评论等同学术处理。
- **安全信号分层排除 [2407.00869](https://arxiv.org/abs/2407.00869)：** 对原 v1 的评估/防御比较与 Limitations 只核证据边界；模型和评分受特定口径，作者没有建立经过验证的新防御。样本中的表达不是模型识真伪的因果证据，专门诱导设计不纳入本报告，现有治理判断仍须外部安全边界、独立验收。无复现实验或步骤。
- 这些核验只关闭已约定主题的已识别材料，不构成所有新稿/修订的语义证明。若发现同一类别的共同漏项，仅重开影响集合。

### 替换段的具名比较

从 493 个展示替换中只选有直接机制、安全或评价变化线索者。以 [原始替换列表](https://web.archive.org/web/20240702024818id_/https://arxiv.org/list/cs/new) 的本日段结合各自 abs submission history，核唯一对应版本；取 v1/v2/v3 之间必要邻项做主题差异，不将提交日期直接当公开日。

- [2311.16442v3](https://arxiv.org/html/2311.16442v3)、[2308.13320v3](https://arxiv.org/html/2308.13320v3)、[2406.10162v3](https://arxiv.org/html/2406.10162v3)、[2406.15319v2](https://arxiv.org/html/2406.15319v2) 有新的局部证据或中心解释限定，按四个重要修订深入审过，见报告。
- [EAGLE-2 v2](https://arxiv.org/html/2406.16858v2)：比 v1 增添相关工作和接受率描述，动态置信度树、对照与参数无改变。[RouteLLM v2](https://arxiv.org/html/2406.18665v2)：重点为文献/说明与基准口径文字，原 3 基准和不重训换模型对的结论未变；不把后期更大版本的补充回填。[Data Shapley v2](https://arxiv.org/html/2406.11011v2)：对 v1 可读正文无实质改动。[ViDiT-Q v2](https://arxiv.org/html/2406.02540v2)：公告及确认的 v1→v2 仅少量摘要/致谢文字；不误作 v3 的后续改变。[Dense–MoE v2](https://arxiv.org/html/2405.15052v2)：在已述三个规模的摘要表述调整，无证据改变这些对照。五项不重收；保留作为独立样本。

## 每日机构窗口的边界

- **Meta 3D Gen 发现修复：** [官方混合切片 p15](https://ai.meta.com/global_search/?page=15)有 7 月 2 日系统与两个构件条目；[平台原始嵌入接口](https://publish.twitter.com/oembed?url=https%3A%2F%2Ftwitter.com%2FAIatMeta%2Fstatus%2F1808157832497488201)返回发布者 `AI at Meta`、同一状态 ID 与 7 月 2 日内容。其 ID 时间 `2024-07-02T15:16:35.872Z`（23:16+08:00）旁证北京时间同日；不把嵌入抓取时间当日期。`2407.02430`/`2407.02445` 分别最早见于所恢复的 07-03 arXiv New，`2407.02599` 见 07-04 New；这三份 arXiv 首版在本文的 07-02 原榜中均未出现。机构事件的证据边界仅到确认的共同机制；后续文件只作复核，不补写发布时点未证实的逐稿内容。

- 官方研究目录优先，再对指定日期补原作者；搜索只作线索，不将当前首屏当零。实际定窗多采用 2024-07-02 或 2024-06-30 至 07-04 的发现边界（逐项仍只取北京日），OpenAI/Anthropic/Google/Meta 与 Qwen/DeepSeek/Moonshot/GLM/ERNIE/MiniMax 分开限定官方域，按检索结果第一页主题筛选；后者确认的当前入口和窗外记录见报告 §2。MiMo 原始仓年表显示 2025 年才有这条技术发布主线。
- 官方时间段补证：解析 [OpenAI RSS](https://openai.com/news/rss.xml) 的 <pubDate>，相邻相关记录为 06-27 10:00 GMT 与 07-10 06:30 GMT；[Qwen 原 RSS](https://qwenlm.github.io/blog/index.xml) 06-07 00:00 +08:00 到 08-08 00:00 +08:00 无中间项；[DeepSeek 日志](https://api-docs.deepseek.com/updates/)读 06-28→07-24→07-25；[Kimi 历史 changelog](https://platform.kimi.com/blog/posts/changelog)的 7 月 1 日和 10 日分开。另读[百度千帆 2024 年 7 月官方更新表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)：6 月末后首个 7 月更新小节是 07-04；07-25 新增至广场条目中追记 07-01 模型发布，不改为 07-02。此组关闭所列日期切片，不声称其他未归档栏目为零。
- Seed 的英/中双语原始目录由独立协调者交接同一目标日的截取：英文论文 offset 0/20/40 为 19/18/10 条（目录 count 52）；中文论文 0/20/40 为 0/0/0（count 52）；英文 Blog 0/20 为 2/0（count 31）；中文 Blog 0/20/40 为 2/0/0（count 43）。这些 cursor 未得到本日发布且返回数量不自洽，是覆盖限制，不能记零。Tarsier, ByteDance Research，核 [原稿](https://arxiv.org/html/2407.00634v1)和[作者仓](https://github.com/bytedance/tarsier)；不是两篇；论文一项已入选；作者仓的 weights/code/data 发布是 7 月 4 日，不提前合并。
- 未取得需查某条公开会议/版本入口的本日原件线索前，不查整届会议或周频项目。仍可继续已识别的原件及差异，不得把本发现记录当作最终验收。
