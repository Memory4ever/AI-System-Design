# 2024-04-09 Daily 原始发现与筛选

报告日 2024-04-09；窗口北京时间 2024-04-08 整日。重用的是官方原件缓存，不继承其他日的筛选、审阅、评分或完成结论。不跑 Weekly、实时日报、arXiv Catchup，不访问暂停的混元、OpenReview FDruZlKWUb 或不可分等价；不扩暂缓的 AI for Science。

## arXiv 公告与检索边界

[arXiv CS 官方榜、Wayback 原始回包](https://web.archive.org/web/20240408225509id_/https://arxiv.org/list/cs/new)：页内三个标题均为 `Mon, 8 Apr 24`；以 New / Cross-lists / Replacements 三组和完整末端实解析出 252 / 25 / 213 个条目。gzip 原回包 SHA-256 `c741a8662bdc4a91d1d3f550b32a098951b841834add39e5d22b94c2b5528626`。[官方日程](https://info.arxiv.org/help/availability.html)与[历史规则快照](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)对应 EDT 周日公告入 04-08 北京日；榜头而不是 Wayback 的捕获时间或 arXiv 提交时刻定归属。New/Cross-list 用 ID 去重，不把 Cross-list 当第二次首次公开；Replacement 只检有实质信号的主题项。

对三组主题切片先查 CL/LG 的训练、偏好、语言模型/上下文与表示；AI/IR/MA 的 search/retrieval/planning/tool/agent；CV/RO 的 diffusion/flow、一致性、图文/视频、世界表示、模仿/动作；DC/AR/PL/OS/PF 的并行、compute/latency/KV/编译；补看标题有明确机制暗示但名称不常见的项（如 Hopfield、Semantic SQL、TS2）。主题相关或标题含糊时读完整摘要，具名 corrections/revisions 回到版本史与对应差分。榜最后一组结束即停，不用其计数表示项目候选或逐项审阅数。

## 每日机构入口

范围：北京 04-08；用 04-08 / April 8, 2024 / 2024 年 4 月 8 日日期变体与 model / training / inference / multimodal / agent 限官方域定点补检，辅以紧邻日期识别跨日材料；不以第三方列表、社区讨论或结果数量代替官方档。

| 入口 | 实查范围、日期字段与停止位置 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml) XML `item/pubDate` 转 +08:00；范围 04-01～04-21，04-04 fine-tuning API、04-05 Klarna、04-14 OpenAI Japan、04-20 Instruction Hierarchy；未找到 04-08 RSS 条目。定点补 [Research](https://openai.com/research/)；搜索返回的是社区帖而非官方研究。 |
| Anthropic | [Research](https://www.anthropic.com/research)与[Alignment 历史页](https://www.anthropic.com/news?subjects=alignment)旧卡片区，04-02 已知原始可靠性技术发布为参考；以日期及 Claude/model/agent 官方域补检一次，未找到合窗研究正文，不以现目录覆盖证明任意其他入口为空。 |
| Google | [DeepMind p8](https://deepmind.google/blog/page/8/)/[p9](https://deepmind.google/blog/page/9/)中夹 3 月与 4 月的研究旧段；[Research 四月档](https://research.google/blog/2024/04/)止于该月列表尾，以 04-09 和 [04-19 AI assistants](https://deepmind.google/blog/the-ethics-of-advanced-ai-assistants/)邻接定点；在[发表页](https://research.google/pubs/)仅按目标日与主线补线索。[Google Cloud Next 官方原帖](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-next-2024-generative-ai-gemini/)明示 Apr 09，不归本窗。 |
| Meta | [Blog p8](https://ai.meta.com/blog/?page=8)旧段在 03-20 SceneScript 与 04-11 OpenEQA 间检查；相关 [MTIA 官方原帖](https://ai.meta.com/blog/next-generation-meta-training-inference-accelerator-AI-MTIA/)为 04-10，官方域日期补检不扩大到后续发布。 |
| Qwen | [Blog p8](https://qwenlm.github.io/blog/page/8/)取 04-02 到下一批 4 月记录；[32B 正文](https://qwenlm.github.io/blog/qwen1.5-32b/)和 [base](https://huggingface.co/api/models/Qwen/Qwen1.5-32B/commits/main)/[chat](https://huggingface.co/api/models/Qwen/Qwen1.5-32B-Chat/commits/main)提交列表分记，无合窗新技术正文线索。 |
| DeepSeek | 官网、[更新](https://api-docs.deepseek.com/updates/)旧端及 [VL](https://github.com/deepseek-ai/DeepSeek-VL)与 [V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)历史锚点，限定 04-08 检索；无官方日级档。 |
| Moonshot | [平台博客](https://platform.kimi.com/blog)旧端与 [MoonshotAI](https://github.com/MoonshotAI)可见早期长上下文项目；仓库可见不是当日技术发布覆盖。 |
| Hunyuan | 暂停，不访问主入口、镜像或官方组织。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)卡片、[版本公告](https://docs.z.ai/release-notes/new-released)旧端、[GLM-4](https://github.com/zai-org/GLM-4)与[CogView3](https://arxiv.org/abs/2403.05121)具名锚点；未追到日级原档。 |
| Seed | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)及 2024 官方[论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)／[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)缓存原件。按 `ArticleMeta.PublishDate` 毫秒转 +08:00；论文 token 0/20/40 实返 19/18/10，`total=52`；博客 0/20 实返 2/0，`total=31`。以末页 `has_more=false`、空下一 token 停止，49 条实返中无 04-08。ArticleID 74 Magic-Boost 原字段 `1712592000000` 是北京 04-09 的日期槽，不是本窗，不据此猜实际发布时间。 |
| Baidu | [技术博客](https://ernie.baidu.com/blog/zh/)旧端，[官方仓](https://github.com/PaddlePaddle/ERNIE)和[一季度原件](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)补线索；季度信息无法恢复当日公告列表。 |
| MiMo | [官方仓](https://github.com/XiaomiMiMo/MiMo)与[首篇技术报告](https://arxiv.org/abs/2505.07608)界定为 2025 年后来源；本窗按不适用停止。 |
| MiniMax | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[工程博客](https://agent.minimax.io/docs/techblog)及[组织](https://github.com/MiniMax-AI)可见旧端和 [04-17 abab6.5](https://www.minimax.io/news/abab65-series)日期锚；无本日旧目录。 |

## 具名按需与窗外项

- [llama.cpp #6513](https://github.com/ggerganov/llama.cpp/pull/6513)时间线 `2024-04-07T17:33:59Z` 合入，北京 04-08；[提交补丁](https://github.com/ggerganov/llama.cpp/pull/6513.patch) `9a0aa24ac7d00c45838868860e65062862d201b4` 只在 README 新增 GritLM-7B 与 8x7B 两个链接。未改运行、模型格式或 API；不把已公开论文、权重或兼容能力归成新贡献。GitHub API 返回 rate limit，网页原时间线与 patch 可核，不扫普通维护 PR。
- [llama.cpp #6519](https://github.com/ggml-org/llama.cpp/pull/6519)为 04-08 Report §5 留下的具名目标，不从整仓扩扫。提案北京 04-07，合入 `2024-04-08T13:02:30Z`（北京 21:02:30）。最终 [`e3c337d` patch](https://github.com/ggml-org/llama.cpp/commit/e3c337d87ca650972105a51c6ce302dd236c07ad.patch)更改默认采样索引、实际产出行计数及 getter 的负索引，不是一般数值修正，也不是本窗首次讨论。入选合入版接口合同。
- [DPFM 短版](https://openreview.net/pdf?id=55iCzZ1TtD)是 2404.04125v1 自报扩写的具名线索；forum 遭挑战，复核采用 [Oxford 出版元数据](https://ora.ox.ac.uk/objects/uuid%3Ab1d94a36-389e-491a-a21e-4e7a7f27790f)与[完整作者存档 PDF](https://ora.ox.ac.uk/objects/uuid:b1d94a36-389e-491a-a21e-4e7a7f27790f/files/r6108vc55d) SHA-256 `1705e93f13c30391cb66812340b3518687a6072793664ef291ec6c56c8bd1916`；比较短版 §3/Figs. 1–3 与长版 §§3–6。Oxford 记录 acceptance 01-15、publication 03-04、event 05-11、repository deposit 06-10；不可将后两者作短版首次公开日期。只核这个身份，不扫会或恢复暂停条目。
- [2404.04633](https://arxiv.org/abs/2404.04633v1) 04-06 提交非本窗公开，[04-09 New 第 180 条](https://web.archive.org/web/20240409041802id_/https://arxiv.org/list/cs/new#item180)给出公告组；当前不评审。

## 准入校准与恢复点

首批独立准入校准核 2404.03715、2404.03865、2404.03683、2404.04057、2404.04102、2404.04125 与 2404.03745、2404.03788、2404.03881、2404.03969 四类代表排。采纳限制：不从循环比较推出标量奖励应普遍下线，FFN 不能把完整 KV 的写路径说成数值 exact，SiD 的 data-free 限蒸馏阶段，ROPO 必须保均匀翻标假设，04125 只采可核的新证据。第二批定点校准 03673、03774、03827、03828、03900、03862、03921、04044、04163、04237、04240、04251、04254；保具体控制/比较的可迁移判断，不从评测名字、榜单或安全相关性入选。校准不等完成复核。

最终集合、精确版本和关键证据见[日报 §3–4](../../09/README.md#3-候选与判断)。38 个材料家族（11 个重要修订或扩展，含独审核回的 #6519 合入事件），不把新会议发文或某一重叠原组件算额外家族。具体首公开/去重信号另记：

- [FFN-SkipLLM v1](https://arxiv.org/abs/2404.03865v1) 的 admin note 明示与 [LLM-KICK v2](https://arxiv.org/html/2310.01382v2) 有文字重合：旧方法为剪枝/量化的知识密集测试和相应评价，新 v1 §3 Alg. 1 是按 token 决定的 FFN-only 计算策略。既有测试协议不重复收，保有本窗来源证据的条件执行分支，不从重合推出撤回或两者相同。
- 概念频率：03-04 短版已披露 CLIP 概念频率与零样本下游表现的关系和图文不匹配；04-08 长版只收明确扩展且影响判断的实验，不能归为整个家族首次出现。源自两个精确原件的内容和日期对照，不继承查阅搜索摘要。
- 同组 Cross-list 有独立相关项 [2404.03900](https://arxiv.org/html/2404.03900v1)，它的稀疏支持与非参数回归贡献不同于同日 [2404.03827](https://arxiv.org/html/2404.03827v1) 学习分离特征和 [2404.03828](https://arxiv.org/html/2404.03828v1) 增维缓冲激活异常，三组按论文身份各计一次；不按作者或 Hopfield 词近似合并。

### Replacement 代表与实质信号

Replacement 日期取原榜。精确修订号取版本史中落在本批公告的提交，再对比紧邻必要段（采用处理或排除具体来源变更，不从 PDF 大小、发表场会或未改摘要直接推断）。

| 具名版本 | 差分或闭止理由 |
| --- | --- |
| [2303.16854v2](https://arxiv.org/html/2303.16854v2)、[2306.14975v3](https://arxiv.org/html/2306.14975v3) | 前者相较 v1 新 §4 ConIR 构造及表 6–7；后者相比 v2 增补子样本对照、谱近似与 toy 附录，改变实证可解读范围。两者入选。 |
| [2309.08963v3](https://arxiv.org/html/2309.08963v3)、[2309.12288v3](https://arxiv.org/html/2309.12288v3)、[2310.05452v2](https://arxiv.org/html/2310.05452v2) | 分别核结构/内容双评及人评、模板反序的新 instruction 实验、内容替换干预与层级分析；对应 v2/v2/v1。入选，不重列原任务。 |
| [2311.09635v2](https://arxiv.org/html/2311.09635v2)、[2312.03052v2](https://arxiv.org/html/2312.03052v2) | 与各 v1 对比，前者增加未配对训练资料/命名控制；后者确认 Appendix B.4 运行口径另增，未把原有视觉程序蒸馏重当贡献。入选。 |
| [2402.07087v2](https://arxiv.org/html/2402.07087v2)、[2402.13917v2](https://arxiv.org/html/2402.13917v2)、[2404.01054v2](https://arxiv.org/html/2404.01054v2) | 各与 v1 差分：校正方法增 MNIST 锚实验，语际迁移增 COMET-22 校核及距离分层，BoN 增 helpful/harmless 不同结果。入选。 |
| [2309.06629v4](https://arxiv.org/html/2309.06629v4)、[2311.00176v5](https://arxiv.org/html/2311.00176v5)、[2312.12337v4](https://arxiv.org/html/2312.12337v4)、[2401.14295v3](https://arxiv.org/html/2401.14295v3) | 分别比 v3/v4/v3/v2 的正文段、标题、表格与图注，没有检测到机制或对照改动。ChipNeMo 的累计 comments 说更新 70B 数字，但本批 v4→v5 可读证据不变，不用累计说明把旧变化归入本窗。 |
| [2310.20092v4](https://arxiv.org/html/2310.20092v4)、[2310.20550v3](https://arxiv.org/html/2310.20550v3)、[2311.08046v3](https://arxiv.org/html/2311.08046v3) | 各与 v3/v2/v2 定点比较。Missing U 原动态 ODE block 与生成表主对照未换，新增相关工作及图注的测量说明不足以另收；CapsFusion 重排/收起小标题，caption fusion 流程与 caption 数据对照沿用；Chat-UniVi 主文本/图注不变，表格展示修订未改变所述混合视觉 token 机制。 |
| [2402.04520v3](https://arxiv.org/html/2402.04520v3)、[2402.08787v3](https://arxiv.org/html/2402.08787v3)、[2403.19655v2](https://arxiv.org/html/2403.19655v2) | 各与 v2/v2/v1 对比。Hopfield 复杂度补说明和文献，未见更改定理的条件/结论；LLM unlearning v3 可见少量正文措辞改动、原表及图不变；GaussianCube v2 结构、方法图和主要评价未替换。仅核本批差分，不承接后续版本。 |
| [2404.00498v2](https://arxiv.org/html/2404.00498v2)、[2404.01365v2](https://arxiv.org/html/2404.01365v2)、[2404.01744v3](https://arxiv.org/html/2404.01744v3) | CIFAR 单卡记录改 flip 解释、主要度量表未变；GRIFFIN [版本说明](https://arxiv.org/abs/2404.01365)称重跑 Table 4 的 top-k+sampling，精确 v1→v2 确认只有该表和说明，方向与 04-04 已采的 prompt-conditioned FFN 路由不变；Octopus v2 的 v2→v3 主体架构与接口无变化，局部表格不视为新执行语义。 |
| [2403.13793v2](https://arxiv.org/abs/2403.13793v2)（治理证据限定） | 已知安全信号，核 v1→v2 章节结构与治理/外推说明，仅比对可分离的预测口径和引用修订，未发现改变防御验收、披露或门槛的本批治理结论。敏感能力/操作部分不参与报告、复现或采用；不把情景预测当能力证据。 |

### 非候选的代表性分层

- [2404.03662](https://arxiv.org/abs/2404.03662v1) 是云事故中的跨工件应用，原题摘只显示按 lifecycle 合并数据后任务得分，没有 LLM 服务链的独立可归因诊断；[2404.03664](https://arxiv.org/abs/2404.03664v1) 为医疗规则引擎夹带 LLM 的领域 case study。[2404.03745](https://arxiv.org/abs/2404.03745v1) 测用户看到警示后的感受，不等新模型或平台验收机制。
- [2404.03788](https://arxiv.org/abs/2404.03788v1) 推荐应用综述、[2404.03881](https://arxiv.org/abs/2404.03881v1) 局部关系三元组提取和 [2404.03887](https://arxiv.org/abs/2404.03887v1) CoT→PoT 的固定课程，与本项目有关但题摘不足以把指标增长归因于新可解释机制；03868 单独入选的门槛是局部 schema 检索/规范化契约、含消融而非「也是 KG」。
- [2404.03836](https://arxiv.org/abs/2404.03836v1) 以多模态模型辅助 3D 局部分割，不改变生成状态或控制；[2404.03924](https://arxiv.org/abs/2404.03924v1) 为固定视觉骨干的空间结构建模，所测任务不支持更一般的表示/计算取舍；[2404.04219](https://arxiv.org/abs/2404.04219v1) 对单类手部使用已有控制器蒸馏/回放，未分离出跨动作域依赖。03969 分子属性综述、04224 化学应用及临床主题按范围暂停，不沿通用标签重新扩池。
- [2404.04042](https://arxiv.org/abs/2404.04042v1) 针对 Estonian 将既有继续预训和翻译 SFT 串接，关注语言资产而非新系统机制；[2404.04167](https://arxiv.org/abs/2404.04167v1) 作为开放中文优先配方是可用例，不把语料比、规模、训练配方和语言评价同时变化当数据比例的可识别因果证据；未见独立控制主张。04204 的 LLM 社交训练为应用，04256 的分割模块组合以指标为中心，不等多模态基础模型机制。
- [2404.03818](https://arxiv.org/abs/2404.03818v1) 用 Wikidata 编辑轨迹构造可能性排序，时间切片不证明模型从未见过这些关系，也未显示可测量哪个新能力缺口；[2404.03820](https://arxiv.org/abs/2404.03820v1) 为闭合话题的数据配方，在作者合成干扰下改善 topicality，不支持独立的运行时权限或治理机制；[2404.03891](https://arxiv.org/abs/2404.03891v1) 用更小模型蒸馏固定桌面技能序列，适用范围并未与教师的大域控制支持对齐，保见过布置的本地模型可用不等可迁移规划。
- 两条初拟纳入、准入独审后关闭： [JUICER v1](https://arxiv.org/html/2404.03729v1) §§III-B/C、IV Figs. 4–5 对四个任务专用仿真装配构造示范瓶颈附近的纠偏监督；对准局部动作且策略包还有结构/超参变量，未检验可迁移的跨任务 VLA/基础策略机制。 [GNNBench v1](https://arxiv.org/html/2404.04118v1) §§IV–V、Figs. 3–6 以 DLPack 等分开单卡 GNN 的 kernel 与框架，仍是经典图模型接口及其测量负载，未直接检验 foundation-model 执行路径或界定相关的新系统约束。原证据保留作排除依据，不在最终候选分母或评分表。
- [2404.03877](https://arxiv.org/abs/2404.03877v1) 的核心为多 GPU 共享互联上的攻击方法，本任务只可留高层防御边界（共享物理资源不等获得独占隔离，不自动证明某种配置安全）；原题摘未给可分离的隔离有效性证据。不提取或复验攻击操作，不作候选。03823 和 03994 不从软件安全评测读操作样本；无具体可分离、可遵从的系统防御新增证据时关闭。不为排除补猜确定日期或扩扫安全主题。

停点：有界来源、候选和当日材料家族归并已完成。独审见[日报 §6](../../09/README.md#6-复核)；只按 §5 重开机构的定点外部保留，不重开日外材料和暂停入口。
