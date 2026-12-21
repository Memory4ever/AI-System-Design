# 2023-10-06 Daily：10-05（北京时间）发现记录

检查：2026-12-19 17:06:58 +0800（检查时刻，不作发表筛选）。归属窗口 UTC 左闭右开 `2023-10-04T16:00:00Z` 至 `2023-10-05T16:00:00Z`。启动时本日无 README、§5、§6 或同日收据；Learning State 仅确认本日尚未写档。未继承相邻日报候选，也没有改动其归属。

## 首批准入校准

[arXiv 历史公告及发号依据](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)与[现行原页](https://info.arxiv.org/help/availability.html)：纽约 10-04 周三 14:00 EDT 截线，正常最早周三 20:00 EDT，即 10-05 00:00Z、北京 08:00。下表的 DOI 原件均为 `arxiv.content`、`findable`；用 `registered` 作公告最晚界，不用 `created`，不把上界视为实际公告时刻。

| 材料及原件 | 日期收据 | 校准问题 |
| --- | --- | --- |
| [Towards Monosemanticity](https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning) · [作者报告](https://transformer-circuits.pub/2023/monosemantic-features/index.html) | 官方日级 `Oct 5, 2023`，不补时区或时刻；正文直取成功，网页工具原件报错不再阻塞 | 单神经元有多义 → 冻结模型，在实际 activation 上学习过完备稀疏字典并比较 feature 与 neuron → 应重选解释与干预单位，但不把稀疏重构当语义证书。 |
| [Retrieval meets Long Context v1](https://arxiv.org/abs/2310.03025v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.03025) | v1 提交 10-04 17:59:41Z；登记 10-05 01:40:48.000Z。OpenReview 同题主要 note `xw5nxFWMlo` 的 `odate=2023-10-13T16:17:52.796Z`，并非更早公开；不采用 v2 的九任务口径。 | 把检索和扩窗视作替代会混淆证据选择和消费容量 → 同基座比较窗口×检索组合 → 评估何时两者互补而非一味扩窗。 |
| [Reward Model Ensembles v1](https://arxiv.org/abs/2310.02743v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.02743) | v1 提交 10-04 11:34:22Z；登记 10-05 01:34:13.000Z。OpenReview 同题有公开时间的搜索结果最早为 `dcjtMYkpXx` 的 `odate=2023-10-13T16:17:52.796Z`；其他为 11 月或无 `odate`，不以创建时间推断公开。 | 单代理的高奖励会掩盖真实效用退化 → 比较 ensemble 聚合目标在 BoN 与 PPO 中的效果 → 选择是否把成员分歧纳入目标，并另验外部结果。 |

抽检边界：[DeepMind 博弈动力学](https://deepmind.google/research/publications/29062/)的完整题摘讨论纳什收敛的一般动力学，不提供当前基础模型或 Agent 协作机制；不因同日机构命中入选。[LLaVA-1.5 作者发布](https://llava-vl.github.io/)及[仓库](https://github.com/haotian-liu/LLaVA)标 10-05，属于独立项目公告事件，不先排除其工程增量；[论文 v1](https://arxiv.org/abs/2310.03744v1)提交 10-05 17:59:56Z，[DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.03744)登记 10-06 02:18:43.000Z，纽约截线/登记界同落北京 10-06；不能将论文首公开挪到本窗，或使公告和论文成为两个本窗候选。

独立首批准入校准（主线程用户，非作者）：点读 Anthropic、两项 arXiv 确版题摘、作者 LLaVA 发布和日期回执，三项首批准入，Game Dynamics 排除理由通过。LLaVA 项目仅在当窗公开的具体版本与载荷可证时作为 artifact 入选。未复核正文、Books 或整日。

**LLaVA 校准后恢复。** [README 窗口提交查询](https://api.github.com/repos/haotian-liu/LLaVA/commits?path=README.md&since=2023-10-03T00:00:00Z&until=2023-10-09T00:00:00Z&per_page=25)中两次具名 Release LLaVA-1.5 的提交时钟为 [10-06 01:08:03Z](https://github.com/haotian-liu/LLaVA/commit/44e0562f9497fb79f042427307472a87d266d90a)与 [01:35:38Z](https://github.com/haotian-liu/LLaVA/commit/5718b350ed9f6f0fc2a68376ed89328bb0843e09)，都不是本窗可见回执。官方模型仓 [7B](https://huggingface.co/api/models/liuhaotian/llava-v1.5-7b)、[13B](https://huggingface.co/api/models/liuhaotian/llava-v1.5-13b)的创建下界是 10-05 18:25:51Z、18:27:40Z（北京均 10-06）；现有 shard 名称不能证明窗内已有公开权重。保留 README 10-05 的原日期口径；没有能绑定本窗载荷的公开回执，本窗不纳入 artifact，不改变论文归属。只接受早期公开模型 manifest、同期公告存档附可用下载指向，或能把具体 projector/模型配置与公开时刻关联的原始发行记录。

## arXiv 入口与实际边界

- [DataCite 查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2310.%2A%20AND%20registered%3A%5B2023-10-04T16%3A00%3A00Z%20TO%202023-10-05T15%3A59%3A59Z%5D&page%5Bsize%5D=1000&fields%5Bdois%5D=titles%2Csubjects%2Cdates%2Cregistered%2Cstate%2Ccreated%2Cregistrant)：北京时间 10-05 的首次登记发现切片，`meta.total=761`、`totalPages=1`，页面用 `page[size]=1000` 获取；不是当日论文数，也不覆盖 Replacement。按来源表 12 类与语言模型、长上下文、表示/生成、训练/稀疏/剪枝、RLHF、系统/能耗、评测、工具与具身主题查漏，不把全量登记变成逐项审阅队列。考虑不含典型关键词的题名如 Dodo、NOLA、MAD Max。
- 对 `cs/new` 与 12 类 `recent` 查 Availability（查询锚 `20231006030000`）。[聚合 CS New 回放](https://web.archive.org/web/20231007141030id_/https://arxiv.org/list/cs/new)实得 1,136,264 bytes，New、Cross、Replacement 头均是 `Fri, 6 Oct 23`，不能充当目标日。[cs.AR](https://web.archive.org/web/20231007142207id_/https://arxiv.org/list/cs.AR/recent)、[cs.IR](https://web.archive.org/web/20231007142318id_/https://arxiv.org/list/cs.IR/recent)、[cs.DC](https://web.archive.org/web/20231007141916id_/https://arxiv.org/list/cs.DC/recent)及 AI/CV/LG/RO/PL/OS/PF/MA 的 10-07 回放返回 HTTP 429；cs.CL 无该锚的近邻回执，试 10-07 定点回放同样 429。下一恢复点是 `Thu, 5 Oct 23` 的原始 New/Cross 和有实质信号的 Replacement 日期行（或同期官方邮件/网页档）；不用次日列表替代。
- 后续调回官方原 URL 的 `http://` 回放变体，实取 [AR #2–4](https://web.archive.org/web/20231007142207id_/http://arxiv.org/list/cs.AR/recent#item2)、[DC #10–20](https://web.archive.org/web/20231007141916id_/http://arxiv.org/list/cs.DC/recent#item10)、[IR #11–16](https://web.archive.org/web/20231007142318id_/http://arxiv.org/list/cs.IR/recent#item11)、[MA #7–14](https://web.archive.org/web/20231007142611id_/http://arxiv.org/list/cs.MA/recent#item7)、[OS #2–3](https://web.archive.org/web/20231007142909id_/http://arxiv.org/list/cs.OS/recent#item2)、[PL #2–3](https://web.archive.org/web/20231007143057id_/http://arxiv.org/list/cs.PL/recent#item2)、[PF #3](https://web.archive.org/web/20231007143022id_/http://arxiv.org/list/cs.PF/recent#item3) 的 `Thu, 5 Oct 2023` 段，且均越过到前一天。跨类同编号合并；这是 New/Cross 的可见段，不覆盖 Replacement。AI/CV/LG/RO 返回 200 但只显示 10-06 的第一批 25 条（对应共 71/73/154/29 条），并未到 10-05；CL 仍缺回执。目标日的 `cs/new`、CL/LG/AI/CV `new` 改查原 URL 的 10-05 12Z Availability 仍只得到窗外最近捕获，不能替代目标日。
- [同期第三方镜像](https://github.com/zoq/arxiv-updates/issues/614)的结构化正文 `datePublished` 和 issue `updatedAt` 同为 10-05 06:00:22Z，标题为 `New submissions for Thu,  5 Oct 23`，文本有 69 个 arXiv 链接，包含 CTM、不含 `2310.02277`。它按关键词聚合，非原始整榜，也不是 arXiv 原始发号回执；CTM 获得了同期同日标目线索，仍不靠此单独解除日期保留项。

## 代表性修订与筛选

- 对两份相邻日报和 09 月底的 20 个具名型号/系统论文只查版本提交史，不重跑旧证据。以 [SIMD v1](https://arxiv.org/html/2310.00574v1) / [v2](https://arxiv.org/html/2310.00574v2) 为可能当窗的代表：v2 10-03 18:29:44Z 已过周二 14:00 EDT，最早可能在北京时间 10-05，论文 DOI 无 v2 的公开上界。全文段、章标题、表和图注归一化差异仅为 v2 新增致谢；题录还更正一名作者拼写。核心机制、实验和结论未变，且受测负载仍为 CPU CNN。因此按无实质增量、即使当日公告也不入选关闭，不为该项另求日期；不把后来题名 YFlows 当 v2 的技术差异。[Ring Attention v2](https://arxiv.org/abs/2310.01889v2) 的官方页面虽写 revised 10-05，实际是 10-05 06:25:34Z 提交，最早公告北京 10-06，留给真实归属窗，不在本日重审。没有从样本推出完整修订覆盖。
- ARCH / IR / MA 排除样本（看官方 10-05 标目和必要题摘）：`2310.02959` 是通用多核任务及 cache partition，未给模型负载；`2310.02654` 是特定 FPGA 时间序列模型，迁移到基础模型无证据；`2310.02800` 的 GPU 图挖掘核未涉及模型服务负载；`2310.02961` 是流行度公平推荐，不是 LLM 检索信息访问；`2310.02346` 通用路径启发式比较没有模型或语言控制接口。不把这些排除理由扩展到 MAD Max 或 OneAdapt。
- 防护边界样本：`2310.02446v1`、`2310.02949v1` 的确版题摘为跨语言/派生制品的安全回归信号，分别有 DOI 登记 10-05 01:27:08Z、01:39:01Z，提交均在对应周三截线前。仅保留评测应覆盖不同语言、父子制品安全验收不可继承这两个防御结论；停止研究受限构造与复现，不把未做部分记为通过，也不从该结果给部署安全保证。`2310.02304v1` 题摘涉及自主自改进代码的执行边界，只用作未授权执行应封闭的风险线索，不研究规避或工作流复制，不以此作当窗正面候选证据。
- 第三组从题摘推进到具体方法/反侧后已列入 §3–4，仍待独立抽检，不标整日筛选完成。`2310.02905` 有贡献信号但 v1 提交 10-02 02:01:16Z、登记 10-05 01:37:58Z，不能由组合定日，须目标日原榜或等价同期证据。

## 机构恢复切片

- OpenAI [Research](https://openai.com/research/) 的[原站 RSS](https://openai.com/news/rss.xml)实取 1,481 个带 pubDate 的条目；按本窗 UTC 区间无命中，目标日前后各五个完整天的近邻仅见 DALL·E 3 card（10-03 07:00Z）。10-10 Research 历史回放 HTTP 429；RSS 不替代研究目录的完整性。
- Anthropic [Research](https://www.anthropic.com/research)实取主题目录，并核本窗 Monosemanticity 正文和同题公告链接；Availability 最近为 10-01（窗前），不能补足同日其他事件。
- Google [Research Pubs](https://research.google/pubs/)、[DeepMind Research](https://deepmind.google/research/)及 [Google Research 十月 Blog](https://research.google/blog/2023/10/)均返回正文。定点命中 [Climate information](https://deepmind.google/research/publications/43202/)（匹配 [2310.02932v1](https://arxiv.org/abs/2310.02932v1)，只算一族）与博弈动力学。Pubs 最近快照在 10-01，DeepMind 最近快照在 2024-10；当前首页不能补历史分页。
- Meta [FAIR](https://ai.meta.com/research/)在 Availability 无该锚最近回执，定点 10-04 回放 429；缺跨过窗的技术列表。
- [Qwen](https://qwenlm.github.io/blog/)、[DeepSeek](https://www.deepseek.com/)、[Kimi](https://platform.kimi.com/blog)、[智谱](https://www.zhipuai.cn/zh/research)、[Seed](https://seed.bytedance.com/en/public_papers)、[ERNIE](https://ernie.baidu.com/blog/zh/)、[MiMo](https://mimo.xiaomi.com/)、[MiniMax](https://www.minimax.io/blog)执行历史锚与现入口定点检查：Qwen 最近捕获 2024-01、DeepSeek 2023-11（回放 429）、智谱 2026-06、ERNIE 2025-06、MiMo 2025-12、MiniMax 2026-06；Kimi/Seed 没有最近快照。现入口中除 DeepSeek 试档外均成功返回 HTTP 200，不把后来的页面或空快照当同日无发布。只在有官方首发证据时将具体来源判为历史不适用。
- 混元保持暂停。未用 arXiv Catchup、未扫 Weekly 来源。
- 二次定点：[Qwen Blog 末页](https://qwenlm.github.io/blog/page/9/)、[题录](https://qwenlm.github.io/publication/)与[旧仓库版本记录](https://github.com/QwenLM/Qwen)均实际取得；旧仓发布边界 09-25（Qwen-14B）与 10-17（Int8）跨窗，无具名窗内发布，不称其整个提交历史已取。[Google Blog 10 月第 2 页](https://research.google/blog/2023/10/?page=2)覆盖目标日前后，近邻为 10-04 球面 CNN、10-02 ICCV 导览及第 1 页 10-09 SANPO；不是 Pubs 全目录。[Meta 官方索引 p10](https://ai.meta.com/global_search/?page=10)实得窗前 09-27 的 Llama Connect 与窗后 10-06 的 Stable Signature 卡片，未扩大阅读到敏感机制或把两张卡片间的空档视为 FAIR 清单。
- 末轮具名恢复：[DeepSeek-Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)与 [MiMo 作者仓](https://github.com/XiaomiMiMo/MiMo)可读，但 Coder 现 README 无 2023 的日期字段，MiMo 的现 README 只给出 2025 技术报告和 05-30 更新，均不能构成 2023 当窗原件/完整首发证据；两仓元数据 API 返回 403 限流。[MoonshotAI 组织元数据](https://api.github.com/orgs/MoonshotAI)同样 403；须早期官网/公开模型目录或明确对应项目的当窗原公告。[智谱沿革](https://www.zhipuai.cn/en/about)确认 2023 已有 ChatGLM，且 [ChatGLM2 仓](https://github.com/zai-org/ChatGLM2-6B)可读；其[窗内 commit 过滤](https://api.github.com/repos/zai-org/ChatGLM2-6B/commits?since=2023-10-04T16:00:00Z&until=2023-10-05T16:00:00Z)和 ChatGLM3 元数据 403。百度[官方季度公告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-third-quarter-2023-results)只确认 ERNIE 4.0 为 2023-10，不从月份推 10-05；[ERNIE 项目同窗查询](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-10-04T16:00:00Z&until=2023-10-05T16:00:00Z)也为 403。[Seed 官方新闻](https://seed.bytedance.com/en/blog/peking-university-bytedance-doubao-large-model-system-software-joint-laboratory-established-focusing-on-key-issues-in-ai-system-software)只确认 2023 成立；没有原始 10-05 题录。[MiniMax 早期资料入口](https://www.minimax.io/news/3-billion-interactions)当前文章没有 2023 的当日技术记录，仍需早期同主题官方档或具名发布，而非近年博客首页。不把限流、无 date 字字段或用近邻产品查漏视为无遗漏。

## 后续确版与日期样本

以下实取[确版提交历史](https://arxiv.org/abs/2310.02409v1)和各 DOI 原件，均匹配 `arxiv.content / findable`。两篇 10-03 20:xxZ 均过纽约周二截线；其余为周三纽约截线前。下界皆为 10-05 00:00Z。时间列为 UTC，日期归属北京 10-05；不是发表秒。后续的 v2 或正式版不补入 v1 的结果。

| 确版 | 提交 UTC | DOI 登记上界 UTC |
| --- | --- | --- |
| [Dodo / Nugget2D](https://arxiv.org/abs/2310.02409v1) | 10-03 20:07:06 | [10-05 01:26:17](https://api.datacite.org/dois/10.48550/arXiv.2310.02409) |
| [MoQE](https://arxiv.org/abs/2310.02410v1) | 10-03 20:11:23 | [10-05 01:26:18](https://api.datacite.org/dois/10.48550/arXiv.2310.02410) |
| [NOLA](https://arxiv.org/abs/2310.02556v1) | 10-04 03:30:24 | [10-05 01:29:43](https://api.datacite.org/dois/10.48550/arXiv.2310.02556) |
| [ReForm-Eval](https://arxiv.org/abs/2310.02569v1) | 10-04 04:07:37 | [10-05 01:30:02](https://api.datacite.org/dois/10.48550/arXiv.2310.02569) |
| [AdaMerging](https://arxiv.org/abs/2310.02575v1) | 10-04 04:26:33 | [10-05 01:30:11](https://api.datacite.org/dois/10.48550/arXiv.2310.02575) |
| [Foundation Actor-Critic](https://arxiv.org/abs/2310.02635v1) | 10-04 07:56:42 | [10-05 01:31:35](https://api.datacite.org/dois/10.48550/arXiv.2310.02635) |
| [MAD Max](https://arxiv.org/abs/2310.02784v1) | 10-04 13:00:53 | [10-05 01:35:10](https://api.datacite.org/dois/10.48550/arXiv.2310.02784) |
| [Climate Information](https://arxiv.org/abs/2310.02932v1) | 10-04 16:09:48 | [10-05 01:38:37](https://api.datacite.org/dois/10.48550/arXiv.2310.02932) |
| [Never Train from Scratch](https://arxiv.org/abs/2310.02980v1) | 10-04 17:17:06 | [10-05 01:39:44](https://api.datacite.org/dois/10.48550/arXiv.2310.02980) |
| [Kosmos-G](https://arxiv.org/abs/2310.02992v1) | 10-04 17:28:44 | [10-05 01:40:01](https://api.datacite.org/dois/10.48550/arXiv.2310.02992) |
| [From Words to Watts](https://arxiv.org/abs/2310.03003v1) | 10-04 17:41:59 | [10-05 01:40:16](https://api.datacite.org/dois/10.48550/arXiv.2310.03003) |
| [Discrete-function ICL](https://arxiv.org/abs/2310.03016v1) | 10-04 17:57:33 | [10-05 01:40:35](https://api.datacite.org/dois/10.48550/arXiv.2310.03016) |
| [OneAdapt](https://arxiv.org/abs/2310.02422v1) | 10-03 20:36:03 | [10-05 01:26:35](https://api.datacite.org/dois/10.48550/arXiv.2310.02422) |
| [Security & Privacy Advice](https://arxiv.org/abs/2310.02431v1) | 10-03 20:54:29 | [10-05 01:26:47](https://api.datacite.org/dois/10.48550/arXiv.2310.02431) |
| [LAVE](https://arxiv.org/abs/2310.02567v1) | 10-04 03:59:57 | [10-05 01:29:59](https://api.datacite.org/dois/10.48550/arXiv.2310.02567) |
| [DOMINO](https://arxiv.org/abs/2310.02804v1) | 10-04 13:29:47 | [10-05 01:35:38](https://api.datacite.org/dois/10.48550/arXiv.2310.02804) |
| [Feature Reuse](https://arxiv.org/abs/2310.02396v1) | 10-03 19:39:30 | [10-05 01:25:59](https://api.datacite.org/dois/10.48550/arXiv.2310.02396) |
| [Grokking on XOR Cluster Data](https://arxiv.org/abs/2310.02541v1) | 10-04 02:50:34 | [10-05 01:29:21](https://api.datacite.org/dois/10.48550/arXiv.2310.02541) |
| [Geometry-Adaptive Denoising](https://arxiv.org/abs/2310.02557v1) | 10-04 03:30:32 | [10-05 01:29:44](https://api.datacite.org/dois/10.48550/arXiv.2310.02557) |
| [MagicDrive](https://arxiv.org/abs/2310.02601v1) | 10-04 06:14:06 | [10-05 01:30:46](https://api.datacite.org/dois/10.48550/arXiv.2310.02601) |
| [Diffusion Memorization](https://arxiv.org/abs/2310.02664v1) | 10-04 09:04:20 | [10-05 01:32:15](https://api.datacite.org/dois/10.48550/arXiv.2310.02664) |
| [JsonTuning](https://arxiv.org/abs/2310.02953v1) | 10-04 16:44:23 | [10-05 01:39:07](https://api.datacite.org/dois/10.48550/arXiv.2310.02953) |
| [DQ-LoRe](https://arxiv.org/abs/2310.02954v1) | 10-04 16:44:37 | [10-05 01:39:08](https://api.datacite.org/dois/10.48550/arXiv.2310.02954) |
| [ECoFLaP](https://arxiv.org/abs/2310.02998v1) | 10-04 17:34:00 | [10-05 01:40:09](https://api.datacite.org/dois/10.48550/arXiv.2310.02998) |
| [Soft Convex Quantization](https://arxiv.org/abs/2310.03004v1) | 10-04 17:45:14 | [10-05 01:40:17](https://api.datacite.org/dois/10.48550/arXiv.2310.03004) |

**登记簇不能直接定日的样本。** [CTM v1](https://arxiv.org/abs/2310.02279v1)提交 10-01 05:07:17Z，公告下界北京 10-03 08:00，[DOI 上界](https://api.datacite.org/dois/10.48550/arXiv.2310.02279)北京 10-05 09:23:07；[剪枝难任务反证 v1](https://arxiv.org/abs/2310.02277v1)提交 09-29 22:55:06Z，公告下界北京 10-02 08:00，[DOI 上界](https://api.datacite.org/dois/10.48550/arXiv.2310.02277)北京 10-05 09:23:04。题摘各有明确待验增量（任意起讫时间的轨迹接口、按任务难度分层的剪枝失败），不因日期受阻排除贡献，也不由相邻 arXiv 编号或注册批次单方面定 10-05。需要这两个 ID 的同日原榜标目、官方邮件或能直接限定两份正文公开日的同期快照。

## 作者补查：八组确版、具名排除与分类停点

复用 761 条登记的单页和已恢复的小类原榜；只沿已知词别名补查跨任务适配、跨层复用、数值表示、独立诊断与图像几何的高信号题摘，不把登记或第三方镜像扩为整榜队列。[实际 §3–4](../../06/README.md#3-候选与判断)新增八个家族，无既有候选改日。下表逐一核 arXiv 唯一 v1 提交记录和 DataCite 的 `arxiv.content`、`findable`、`registered`。周二纽约截线为 10-03 18:00Z，前三个周二提交均已过线；其余周三提交均未过 10-04 18:00Z。八项最早公告界皆为 10-05 00:00Z， 08:00 北京时间；表列登记为最晚界而非公告秒。当前抽核的源制品和论坛未给出更早的同项正文。

| 精确论文 | 提交 UTC | 最晚界 UTC |
| --- | --- | --- |
| [ResidualTransformer v1](https://arxiv.org/abs/2310.02489v1) | 10-03 23:31:48 | [10-05 01:28:08](https://api.datacite.org/dois/10.48550/arXiv.2310.02489) |
| [Novice Learner and Expert Tutor v1](https://arxiv.org/abs/2310.02439v1) | 10-03 21:19:50 | [10-05 01:26:58](https://api.datacite.org/dois/10.48550/arXiv.2310.02439) |
| [Secure and Effective Data Appraisal v1](https://arxiv.org/abs/2310.02373v1) | 10-03 18:52:57 | [10-05 01:25:27](https://api.datacite.org/dois/10.48550/arXiv.2310.02373) |
| [CITING v1](https://arxiv.org/abs/2310.02527v1) | 10-04 01:58:34 | [10-05 01:29:01](https://api.datacite.org/dois/10.48550/arXiv.2310.02527) |
| [Smart MoPs v1](https://arxiv.org/abs/2310.02842v1) | 10-04 14:11:12 | [10-05 01:36:31](https://api.datacite.org/dois/10.48550/arXiv.2310.02842) |
| [xVal v1](https://arxiv.org/abs/2310.02989v1) | 10-04 17:26:16 | [10-05 01:39:56](https://api.datacite.org/dois/10.48550/arXiv.2310.02989) |
| [Consistent-1-to-3 v1](https://arxiv.org/abs/2310.03020v1) | 10-04 17:58:57 | [10-05 01:40:41](https://api.datacite.org/dois/10.48550/arXiv.2310.03020) |
| [LanguageMPC v1](https://arxiv.org/abs/2310.03026v1) | 10-04 17:59:49 | [10-05 01:40:49](https://api.datacite.org/dois/10.48550/arXiv.2310.03026) |

- [CITING](https://openreview.net/forum?id=nLxH6a6Afe)、[MoPs](https://openreview.net/forum?id=oaTkYHPINY)、[xVal](https://openreview.net/forum?id=OinvjdvPjp) 的同题公共 ICLR notes 的 `odate=1697213872796`（北京 10-14）；[MoPs R0-FoMo](https://openreview.net/forum?id=AwEQ0YrW17)和[xVal AI4Science workshop](https://openreview.net/forum?id=KHDMZtoF4i)的公共 notes 更晚。Novice Learner 只有无 `odate` 的同题索引 `zszz2gYDgG`，不作早发证据；Consistent-1-to-3、LanguageMPC、Appraisal 的定点题名查询无确题早公开证据，ResidualTransformer 的 [微软会务版](https://www.microsoft.com/en-us/research/uploads/prod/2024/05/ICASSP2024_ResidualTransformer.pdf#page=1)属 2024，不回填。MoPs v2 提交已是北京 10-06，且相邻版复对没有实质新表，不在本日重计。
- [xVal 作者仓元数据](https://api.github.com/repos/PolymathicAI/xVal)实返 `created_at=2023-10-04T16:27:23Z`（已是本窗），不作仓公开或机制首发时钟；未把代码当第二材料。Appraisal 的 2023 v1 标题、四作者由确版题录锁定，不用 2025 改题的版本；[v1 源包](https://arxiv.org/src/2310.02373v1)为 10-05 00:04:06Z 打包的 gzip，传输在 16 MiB 处超时，但前部 `eval.tex` 可实读，对到 [v1 PDF](https://arxiv.org/pdf/2310.02373v1#page=7) 的选择预算与效果段。包时间不是公告时间，PDF 的会议页眉也不是本窗已正式发表；只核防御性数据选择的评价，不审密码保护的削弱、规避或攻击。
- [Linguistic Priors v1](https://arxiv.org/pdf/2310.02777v1#page=3)的 ARO 对照有价值：COCO order 的文本 GPT-2 95.28 对 CLIP 47.73，不能把任务分当视觉组合能力。[7 月 SCIS 官方接收页](https://sites.google.com/view/scis-workshop-23/accepted-papers)同题同作者，且[活动排程](https://sites.google.com/view/scis-workshop-23/schedule)在 07-29 HST；同题旧 note `WxO8cfgtCu` 当前公开，`odate=null`、`tmdate=1690513099956`，不能用其字段替当时附件。当前旧会稿摘录已能看到文本-only ARO 分析，哈希 PDF 回放 403；10-05 的另一同题 workshop note `JZaTnRVuuN` 不是新机制的证据。仅在可定日的旧稿或本窗新增的 §5/Fig.1 分桶对照可逐差时重开，不收整家族首发或写 Books。
- 代表排除：[2310.02421v1](https://arxiv.org/abs/2310.02421v1) 是蒸馏综述，未展示本项目新对照；[ViLing-MMT v1 §III](https://arxiv.org/html/2310.02506v1#S3) 的去图 F1 确有差额（模拟 .645/.838，实景 .734/.857），但数据挑选了已知意图场景，输出是描述和主动建议触发，未给基础模型变化或独立闭环任务成功；不升格。[MagicRemover v1 §4.2–4.3](https://arxiv.org/html/2310.02848v1#S4.SS3) 的 80 张图/30 人偏好是完整流程，Fig. 7 的 50 步增强支路每步有额外工作，属于定性图而非等耗时消融；不采同预算加速或通用生成增量。专科、实体风险和安全分支不扩开：仅保此前防御汇总及已定范围排除。
- 分类继续到网页给出的真实 10-05 偏移：AI `skip=71`、CV `73`、LG `154`、RO `29`，均 `show=25`，对 `http://arxiv.org/list/cs.<类>/pastweek` 以 `20231007141900` 查询。AI/CV 返回无快照；LG 最近为 2019-08-14，RO 为 2022-04-19；CL 无参数 `pastweek` 最近也只是 2023-04-09。用途限判定这些精确分页不能取当日，非零项。原榜 Replacement 和大类缺片仍只以可定日官方原文（榜、邮件、带版本的缓存或可核的稍后当日分片）重开。
- CTM 与 INSTINCT 均实际在[同期关键词镜像](https://github.com/zoq/arxiv-updates/issues/614)里，不只 CTM；剪枝 `2310.02277` 不在该镜像。镜像是日期旁证，原榜段仍不全。CTM [作者仓元数据](https://api.github.com/repos/sony/ctm) 10-10 才创建，[同题论坛](https://openreview.net/forum?id=ymjI8feDTD)和 [INSTINCT 论坛](https://openreview.net/forum?id=6ujgouOiAA) 均北京 10-14；[INSTINCT 作者 MIT 论文副本](https://web.mit.edu/~jaillet/www/general/2310.02905.pdf#page=1)可读，但版头 10-02 是提交，站点不是同期时钟。三份保留原日期区间，只以具名同日官方标目或等价可定日原件重开；不借后发制品纳入候选。

## 作者补查：机构实际恢复与 Books 交接

- OpenAI [Research Nuxt payload](https://web.archive.org/web/20231005165149id_/https://openai.com/research/_payload.js) HTTP 200，Brotli 解压 199,697 B，SHA-256 `37010a7571daaf23635a301b8bb5c00e9fb57fad650f1f8df33f97b9cd0010eb`。只用 AST 静态解析并还原字面数据，不运行远端 JS；`prerenderedAt=2023-10-04T23:53:46.939Z` 在本窗，抓取时间在北京次日。真实 `resource-index-research` 第 1 页、20/166、末页 9，展示期从 10-03 到 2022-05-28，无 10-05 条目。[实际 Research API 的 CDX](https://web.archive.org/cdx/search/cdx?url=openaicom-api-bdcpf8c6d2e9atf6.z01.azurefd.net%2Fapi%2Fv1%2Fresearch-publications%2A&from=20231004&to=20231006&output=json&filter=statuscode:200)共 11 数据行，按北京窗只有 10-04 21:09:44Z 的 safety-alignment 定点查询；实取 200、50,613 B、SHA-256 `e158a66b05f299be072cdc758f5b9c3f9f3e27c7b4b5e5d1a9944a0aa5f5af10`，第 1 页 4/32、末页 8，日期为 10-03、08-01、07-06、05-09。只核目录身份和日期，未读例子。不代跨完整自然日或其他站点渠道；只重开本窗后段的已归档页/API 或带日官方技术正文。
- Meta [旧域首页](https://web.archive.org/web/20231005133513id_/https://research.facebook.com/)实取 HTTP 200（窗内 BJT 21:35）、82,890 B、SHA-256 `1ba2a5c6e5fca02cba215dc9e1e554a2a95b7f9a025d6ccb6e795f1878ce7984`，六精选论文和三条旧新闻不代表历史论文目录。[旧域 Publications 首屏](https://web.archive.org/web/20231006184530id_/http://research.facebook.com/publications/)是北京 10-07，HTTP 200、Brotli 解压 116,499 B，十条不同卡片（页示会议日 06-19 至 08-06），出现实际下一页 `/publications/page/1/?s`；确址 Availability 最近 11-28，2023 年过滤型入口最近 2024-03-28，不能交叉当成本窗分页。仅以同期论文目录或具名技术正文重开。
- [Seed 当前 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)带 `x-tt-locale: US` 返回 HTTP 200、`total=11`、`has_more=false`、无下一 token；以北京日期本窗前最近 09-09 (ID 17)，之后 10-20 (ID 16)，只关闭这份现行年度快照的本窗切片，不证明同期站点为空。用 [小米官方 2025 Q1 披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)与[官方首代 MiMo 仓元数据](https://api.github.com/repos/XiaomiMiMo/MiMo)（2025-04-26 创建）关闭 MiMo 研究线，不替小米全研究打结论。
- DeepSeek-Coder 和 ChatGLM3 [仓创建记录](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)／[记录](https://api.github.com/repos/zai-org/ChatGLM3)分别为 10-20 和 10-26，只定这些仓的下界。原限流后的 ChatGLM2-6B、PaddlePaddle/ERNIE 具名仓重试本窗 `commits` 均 HTTP 200 `[]`；不代 release、别仓或机构档。Kimi API 具名仓查不到，不把 404 扩成机构空窗；Anthropic 同期入口查到的最近仍是 10-01，须同窗目录。其余入口保留日报 §2 的具名条件，不访问暂停源、不生成周报。
- **作者侧 Books 自查，不是 POST。** [Ch31 实际段](../../../../../books/part-04-training-system/31-rlhf.md#reward-model-也有-policy-relative-state)仍在 policy 级最坏 RM 的直接前文与 SHF-CAS 后文之间；[Ch22 实际段](../../../../../books/part-02-model/22-long-context.md#长上下文能力是联合架构属性)仍在架构属性的原段与「从机制演进到系统设计」之间。各 source-family 标记唯一。重新对确版必要位置 [2310.02743v1 §§3–5](https://arxiv.org/html/2310.02743v1#S3)及 [2310.02980v1 §3/Table 2](https://arxiv.org/html/2310.02980v1#S3.T2)：前者保先按回答聚合与先求期望不交换、方差项与 policy KL 分责、噪声/零 KL 反侧及 gold 双用；后者保 rotary 和 S4 的四数、PathX-256 缺少对称对照和预训/调优/执行预算。不重复插入，未另改 Books；两个实际 POST 与整日终核交非作者。先前只核九项的回执不覆盖本轮八项。
