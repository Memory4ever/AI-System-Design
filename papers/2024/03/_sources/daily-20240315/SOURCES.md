# 2024-03-15 Daily：来源与筛选原件定位

目标源日：北京时间 2024-03-14 自然日；2026-12-03 +08 执行。新窗，未继承其他日报的候选、分数和审阅。只据本日原件及已定位的同家族日期/版本差。

## 机构停止位置

独立终审补核：[Meta 历史 p8](https://ai.meta.com/blog/?page=8) 的可见原始日期字段及 article links 包含 2024-02-15 V-JEPA 和 2024-03-20 SceneScript，同一可见切片夹定 03-14。不是用 p9 的返回次序推算，也不保证完整 FAIR 发布目录。

| ID | 入口、限定和实际停止点 |
| --- | --- |
| SRC-OPENAI | [RSS 原件](https://openai.com/news/rss.xml) 在 Wed 13 Mar 2024 07:00 GMT 的 Healthify／治理条目与 Mon 18 Mar 2024 07:00 GMT 的合作/更新条目之间无 March 14 日记录。日期值保留 GMT；只用已知日期的 RSS，不用当前 Research 首页作历史零命中依据。 |
| SRC-ANTHROPIC | [News](https://www.anthropic.com/news?subjects=alignment) 排序段 March 13 [Haiku](https://www.anthropic.com/news/claude-3-haiku) → March 19 Claude 3 on Vertex AI；Haiku 详情 HTML 的 time 为 2024-03-13，JSON-LD datePublished 为 2024-03-13T00:00:00.000Z。仅依源页面日期，不将可能归一化为午夜的字段写成发布时刻。 |
| SRC-GOOGLE-AI | [Google Research March 月份](https://research.google/blog/2024/03) 检索 March 14；[Cappy Blog](https://research.google/blog/cappy-outperforming-and-boosting-large-multi-task-language-models-with-a-small-scorer/) 原页标 2024-03-14，核心小模型打分/重排、弱监督、PromptSource、BIG-Bench 与所链 [NeurIPS 2023 Cappy](https://arxiv.org/abs/2311.06720v1) 重合，没有新增版本、更正或改变结论的对照。DeepMind [Research p8](https://deepmind.google/research/?page=8)/[p9](https://deepmind.google/research/?page=9) 的 March 2024 卡片仅 [SIMA](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/) 与 [TacticAI](https://deepmind.google/blog/tacticai-ai-assistant-for-football-tactics/)，详情显示 March 13 与 19；无本日新候选。 |
| SRC-META-AI | [Blog p8](https://ai.meta.com/blog/?page=8) 可见 March 20 至 April 25 的历史帖，向 [p9](https://ai.meta.com/blog/?page=9) 定点查看；现 p9 出现 Llama 3.1 等更晚材料，不是可推断的降序前后页，未恢复目标日；需目标 2024-03-14 日档、可信历史捕获或精确机构原稿。不给博客/机构覆盖通过。 |
| SRC-QWEN | [旧 Blog p8](https://qwenlm.github.io/blog/page/8/) 5 篇，最近夹定 February 4 Qwen1.5 和 March 28 Qwen1.5-MoE；切片再到 January 25/April 16 即停。 |
| SRC-DEEPSEEK | [DeepSeek-VL 原仓](https://github.com/deepseek-ai/DeepSeek-VL) 记录家族 March 11 发布；本日 LiveCodeBench 提及旧 DeepSeek 模型，不是 DeepSeek 自己发布研究。现入口未取得当月技术目录。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 可见最早 May 29，另查 [MoonshotAI](https://github.com/MoonshotAI) 公开仓目录及本日论文线索；未恢复 3 月官网主题分页。 |
| SRC-TENCENT-HUNYUAN | 本批特意保留暂停；不使用镜像、关联主页或等价材料恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 当前可见研究卡与 [Release Notes](https://docs.z.ai/release-notes/new-released) 未取得当月有序日期段；未发现当日本项目具名材料。 |
| SRC-BYTEDANCE-SEED | 英文 Research/Blog 与可复查的 [官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)，header x-tt-locale: US。article_type=1，token=0、20、40 各返回 19/18/10 个实际条目（合计 47；服务器 total=52）；40 has_more=false。围目标日的相邻 BJT 日期为 2024-03-10 Painting with Words 和 2024-03-20 Magic-Me；前者 API 原 UTC 03-09 16:00、后者 03-19 16:00。article_type=2 的 token=0 有 2 个条目（在 10 月和 12 月；服务器 total=31），20 为空并 has_more=false；40 强制探测同样空，不当成新页。目录日期不替论文首公开，不以 total 作覆盖计数；回传缺口不能由邻近日补满。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/) 可见技术/产品系列未到 2024，查 [ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) 与当日题名线索；没有恢复旧日期段。 |
| SRC-XIAOMI-MIMO | [小米 IR](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 及 [MiMo](https://github.com/XiaomiMiMo/MiMo) 证实 2025-04 首个开源推理模型，不以搜索空白判历史未创。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog) 可见条目末端不是本窗（中文可见 MiniMax-01 2025-01-15）；[官方旧系列](https://www.minimax.io/news/abab7-preview-release) 是 2024-11-06，不能补齐 3 月。 |

GitHub REST 辅助路径为各相关组织的 repos 公开列表（type=public、sort=created、direction=asc、per_page=12），空缺日期的四个组织在本次返回匿名额度信息（非零结果）；其余以直接官网或原件限定。当前不继续无指向扩扫；恢复证据是相应机构公开的 2024-03-14 日期档或具名、可核的研究原件，而非更多搜索摘要。当前可见材料不能补齐这些历史机构切片。同月相邻日只用于原始来源停止点，不移动既有归属。

## arXiv 日榜和专题边界

[2024-03-14 官方 cs/new 捕获](https://web.archive.org/web/20240314041940id_/https://arxiv.org/list/cs/new)（20240314041940 原件 SHA-256：15e04ec6eb76d596024496339950c3c97cd109cff49b980d3a6b80ae8ccdf47b）。核 New/Cross/Replacement 三个标题均是 Thu, 14 Mar 24，实际分别 436/50/277 条（公告行，合计 763，不代表不同论文、题摘/审阅分母或候选）。快照是 arXiv 公告而非提交记录、作者版本上传时刻或 Catchup。精确 ID 在 arXiv 现档案核提交历史、版本/撤回标记；书稿证据用当日版 HTML，不偷用后来补证。

- cs.CL/LG/AI：language/foundation models、MHA/attention/transformer、long context、MoE、instruction tuning、pretraining/continual/scaling、preference、LM evaluation/benchmark、generation/decoding；按语义补模型学习/有限理论。
- cs.DC/AR/PL/OS/PF：training/inference、batch/state/memory、GPU/parallel/kernel/optimization、collective、scheduling/communication 和图执行，不全扫工业 CFD、普通云微服务/HPA、不相关并行。
- cs.CV/RO：多模态/vision-language 基础机制、diffusion endpoints、text/video/temporal generation、world/action/embodied、grounding、robot planning；开放视觉/控制和 AI for Science 非默认队列。
- cs.IR/MA/AI：retrieval/structured environment、memory/context、tools/Agent/coordination、可执行性和版本审计；一般推荐、博弈及传统信息检索不扩池。
- 对各主题用公告三分组标题/类别关键词播种，补看片名未直接写模型类词但显露相关机制的条目；可能相关者看完整题摘，必要时定点核心节；同 ID 跨分类归并，Replacement 仅查本次精确变化。榜的停止点为三组末尾；不把其余不相关原始行转换成待逐篇关闭队列。没有另触发会议新批次或版本/协议入口；已标记暂停的源和等价链路均不扫描。

接受的首公开事件由 New 各锚点支持（均为 2403 前缀，以下写后缀→item 序号）：07974→69、08058→103、08081→113、08140→142、08245→203、08248→205、08293→237、08312→246、08350→267、08370→276、08381→284、08540→349、08593→370、08635→388、08693→406、08699→409、08715→414、08730→420、08763→432、08764→433。Anchor 形式为公告 URL 加 #item 序号；余版提交不改这个公开日期。CacheGen 2310.07240v2→606（v2 3/13 05:55:39 UTC 提交）、AMSP 2311.00257v2→620（v2 3/13 14:28:03 UTC 提交）、SeeAct 2401.01614v2→664（v2 3/12 23:14:33 UTC 提交）；三者在 Replacement，而不是将历史 v1 重新归为当日。SOTOPIA 的 v2 提交在 3/14 03:13:20 UTC，不把该提交或 v3 当作本日 New 的 v1 证据。

## 代表性筛选、修订止点

| 主题 | 具名记录 | 关闭/保留依据 |
| --- | --- | --- |
| World Model / video | [WorldGPT 07944](https://arxiv.org/abs/2403.07944v1)、[AesopAgent 07952](https://arxiv.org/abs/2403.07952v1) | 前者用隶属已有扩散的 prompt 增强及关键帧插值，证据未建立可干预状态转移，也未给出足以改变视频采样机制的对照；后者是 story-to-video 编排，不单以 workflow 模块/更好成片作为可迁移执行机制。 |
| 领域改装 | [LLaVA-Rad 08002](https://arxiv.org/abs/2403.08002v1)、[osmAG 08228](https://arxiv.org/abs/2403.08228v1)、[ActionDiffusion 08591](https://arxiv.org/abs/2403.08591v1) | 医疗应用暂缓；osmAG 以文本地图 QA 作为入口而非通用闭环模型；ActionDiffusion 注入有序动作但仅在教学视频补全离线程序序列，本窗仅作局部应用边界，不得借此证明物理可执行或世界演进。 |
| LM / Agent | [Knowledge Conflicts Survey 08319](https://arxiv.org/abs/2403.08319v1)、[Contrastive Reasoners 08211](https://arxiv.org/abs/2403.08211v1)、[CleanAgent 08291](https://arxiv.org/abs/2403.08291v1) | 分类整理不构成新的冲突解析或对照；新增提示短语/若干模型收益没有区分回复预算替代解释；单一数据标准化流水线没有独立改变执行可靠性/复用条件。 |
| MoE / 端侧 / PEFT | [Merino 07921](https://arxiv.org/abs/2403.07921v1)、[UltraFuser 08281](https://arxiv.org/html/2403.08281v1#S4)、[PEFT 08433](https://arxiv.org/html/2403.08433v1#S5)、[FISH IRD 08484](https://arxiv.org/html/2403.08484v1#S4) | 在小模型形状选择中熵目标与分开的设备/模型实验不能独立量出搜索机制的收益，少参数和不同配置主要解释部署数字。UltraFuser 读三个 13B 专家输出做 logits 融合，框架与数据/全参微调同时变，局部扩专家组合未给保持单模型资源或稳定跨域的增量；VL PEFT 仅两类任务代理是否一致，配方与分布共变，反例不形成可信的控制规则。IRD 为 BERT/GLUE 的有限稀疏参数加样本缩圈，搜索仍需计算 Fisher 梯度，原稿无直接大模型执行边界。均不因“主题相关”纳入。 |
| 表示诊断 | [Diffusion Human Alignment 08469](https://arxiv.org/html/2403.08469v1#S3) | 仅 odd-one-out 心理相似性代理与几套固定特征，按层/噪声序作诊断并非 grounding/生成评价的新能力验证；不以单指标的中层优势作跨设置设计建议。 |
| 安全信号 | 日榜 #48、#301、#305、#325、#327 | 未采攻击、绕过或复现实操；#325 防御主题可见摘要比较 DP/低秩与观察到的隐私折中，但作为综述性证据不支持现实防护或通用保证，本日报未采用。只为复核保留公告号。 |
| 同族修订 | [Speculative Contrastive Decoding](https://arxiv.org/html/2311.08981v2)、[CTM](https://arxiv.org/html/2310.02279v2)、[MAGVIT-v2](https://arxiv.org/html/2310.05737v2) | SCD v1 §3–6 已有两种对比 target、温度、相同任务和接受率→理论倍率，不把 v2 T1 的 expected acceleration 或额外不确定性报法成新实测，v2 超参曲线未改变主机制。CTM v1 §3.2、Fig.13 已有 local/global/soft 比较；v2 重排证据并增加训练解释，不把该核心消融当首见。MAGVIT v1 §4.3 已用 MCL-JCV 人评与同 bpp 的 LPIPS/PSNR/MS-SSIM，v2 补充全文解释/曲线，不重算旧指标。 |
| 同族修订 | 日榜 #527、550、559、584、587、588、591、599、619、624、630、652、658、687、708、727、755、759、763 | 仅定点 v1/上一版机制、判别性图表/修订说明。举例：RoPE #599 核延拓推导的两端/关键维度，v2 §4 相关工作扩写不是新定标；#687 LongAgent 的分片、leader 和冲突处理在 v1 已有；#759 StableToolBench 缓存→模拟→稳定评估主机制和 §§2–4 对照两个版本相同，措辞与格式未构成新的可迁移契约；#763 随机/顺序记忆的 §3–5 对照未改变实质，保持 v1 日期。 |

以上是公告原件与有判别作用的筛选样例；日期已足以排除或贡献不合范围的材料，不追加无关版本/时间戳恢复。正文 §4 的精确版本，以及这里的原件/锚点供非作者复核。
