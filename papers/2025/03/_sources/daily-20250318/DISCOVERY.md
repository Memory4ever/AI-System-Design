# Discovery — Daily 2025-03-18

只处理北京时间 2025-03-17（UTC `[03-16 16:00, 03-17 16:00)`）。历史独立重建，不取 Weekly、Catchup 或上一窗的候选表。

## 最后具名查漏与来源停止位置

- **Anthropic Engineering：** [收窗后的 03-19 12:15:22Z 原档](https://web.archive.org/web/20250319121522id_/https://www.anthropic.com/engineering)实际解包 229,652 B。读取首批全部三个带 `publishedOn` 的正文卡（01-06/2024-12-19/2024-09-19），不把静态资源更新当公开；与本站 Research、News 有界实档合读，工程栏无当窗主要卡。
- **Seed：** 实读[论文第 2 段](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=20)15 项，及[技术第 1 段](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=20&page_token=0)17 项（40,489/33,757 B），按实际数组 `ArticleMeta.PublishDate`；北京 03-17 唯一论文卡 ID 200，FlexWorld，技术卡在 03-12 与 04-14 间无日级条目。[作者项目](https://ml-gsai.github.io/FlexWorld/)给方法和示例无放行日期，项目历史可用性查询超时无快照；Seed 卡的 Download PDF 指向同 arXiv，未取得可定日更早实质正文。按具名补检，`ByteDance-Seed/verl` 与 `ByteDance-Seed/veScale` Releases 未取得可读原件；仅留 9 B 的 `Not Found` 文本，无足以确认响应码的头，不替换路由重试，不把范围纳入覆盖；只有授权的可读同期官方 tag/差额原件才重开。
- **智谱：** [可读官方版本日志](https://docs.z.ai/release-notes/new-released)实际下界是 2025-09-30；对照下节历史可用性、GLM/ChatGLM3 具名 commits 结果和当前 Research，仍无法恢复当窗历史目录，不以较晚日志填充旧覆盖。百度、MiniMax 按下节各自归档／命名仓停止位置，不把同产品标签、搜索或仓为空视作全部官方文本为零。
- **分层排除补检：** #10 [RAG 命题抽取 v1](https://arxiv.org/abs/2503.10654v1)完整题摘的 63 条电信新闻查询只证相同 embedding 的 top-rank 相似度，没有独立相关性、答案或异域对照来区别是更相关还是相似度代理移动。#28 [RAG Survey](https://arxiv.org/abs/2503.10677v1)为术语和参考工作分类，无作者新机制/反证。#324 [低成本集群部署](https://arxiv.org/abs/2503.11246v1)用 GTX 1650、Slurm、NFS 等建实验集群，题摘要未给新训练 collective、调度或完整成本边界。#395 [驾驶能力分类](https://arxiv.org/abs/2503.11400v1)是四轴分类和两个示例，不提供实际推理、策略校验或可泛化故障对照。
- **#364 [Contextual Similarity Distillation](https://arxiv.org/html/2503.11339v1#S3)：** 完整题摘与 §§3–4 确有对 ensemble uncertainty 的近似接口贡献；但[第一作者新闻页](https://anyboby.github.io/news/)实载一条「Sep 10, 2024」声称在 arXiv，未链任何旧稿或版本。这是具名矛盾，不能只据公告充作首次公开，也不能反过来认定 2024 确已公开。仅靠这张当前新闻卡和本日榜不能恢复两者关系；待作者给同核早稿日期或确认旧条为误记，再只重开此家族。现不进正面证据和 Books，不开新评价结论。
- **#15 [Jensen–Shannon Score Distillation v1](https://arxiv.org/pdf/2503.10660v1)：拟 2+2+2=6；明确纠错加深。** §4/Eqs. (6–12) 用有界目标替代 reverse KL，但表达为假设最优 log-odds 判别器的代理，再经额外样本与 score 近似梯度。宣传句把 JSD 本身称三角不等式的度量，简单离散反例即可否定；不把该错嫁给近似方法的实测或替作者改推导。正式稿须分开 toy 梯度、300 prompts 的 ImageReward 与 BLIP→GPT-4 应答评测、生成费用和多视角不一致。
- **#212 [LUSD v1](https://arxiv.org/html/2503.11054v1#S3)：拟 2+1+2=5。** §3 候选空间范围为注意力估计的平滑权重，另以更新再采样排分散梯度，不把全局提 learning rate 当局部编辑。§4 Table 4 同设置的正反侧和 §4.5 的耗时会决定只报或是否有 Books 差额。作者后稿和海报不作本窗原件；当前未见具名更早同核心。

## 原榜与首批准入

[03-17 arXiv CS 原榜快照](https://web.archive.org/web/20250317100006id_/https://arxiv.org/list/cs/new)于 03-17 10:00:06 UTC 抓取，本次实载 2,435,253 bytes，页面原标 Monday, 17 March 2025，490 New／40 Cross／283 Replacement。按 [2025 年当期公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，美东周日 20:00 是北京时间 03-17 08:00。原榜位、版本和原题摘是发现依据；不以提交日起算，不把 813 榜位算成已筛候选。

以下读了原榜完整题摘，本日首批拟入与代表排除交非作者校准：

| 原榜及精确材料 | 可核的贡献或停止原因 |
| --- | --- |
| New #250 [Limits of KV Cache Compression](https://arxiv.org/abs/2503.11108v1) | 标准 attention 的 memory 下界不能自动搬给 tensor-structured attention；本文按 (d) 和序列长度的关系给两档边界。拟 2+2+3=7，核计算问题、近似条件和归约模型，不让下界变成所有压缩实现的实机结论；对读 Ch22/Ch45 主责。 |
| New #264 [X-EcoMLA](https://arxiv.org/abs/2503.11132v1) | 把已预训练 Attention 部分或全部改为 MLA，再通过离线蒸馏修复，而非只提供从头训 MLA；拟 2+2+2=6，核混合比例、教师大小、质量退步/分布、KV 字节和制备成本，不采摘要容量与平均分作为服务证明。 |
| New #192 [Residual Policy Gradient](https://arxiv.org/abs/2503.11019v1) | 将残余控制从软 Q 更新拓展到 policy gradients，在指定 MDP 条件下把相对先验策略的 KL 写到逐步奖励权衡上；拟 2+2+2=6，核先验支持和折扣等假设及 MuJoCo 对照，不借其保证 LLM 偏好或策略不退化。 |
| New #12 [RouterEval](https://arxiv.org/abs/2503.10657v1) | 先核早公开。固定评价轨迹可比较单模型、实际路由与可实现上界，可能揭示候选模型扩张的基线混淆；拟 2+2+2=6，要求分开 oracle 和实际决策的费用、模型污染与难度人口，不采题摘规模当有效规模收益。 |
| New #195 [Beyond A Single AI Cluster](https://arxiv.org/abs/2503.11023v1) | 代表排除：完整题摘以分类法、进展与案例归纳为主，未提出可证的新同步、收敛或端到端成本结论；不是排除整个分布式学习方向。 |
| New #8 [Energy Stated Preference Surveys](https://arxiv.org/abs/2503.10652v1) | 代表排除：完整题摘比较 prompt 和已有模型对能源问卷的代理效果；其反侧主要改变特定调查使用决策，没有新的通用模型训练、推理或系统机制。 |

不要预签后续：New/Cross 的 Agent、评估、学习、视频/世界模型、KV、运行时与优化等标题主线已出现待分流线索，尚未完成相应完整题摘筛选；Replacement 仅按受影响具名项取版本。#163 Anthropic [审计原件](https://www.anthropic.com/research/auditing-hidden-objectives)在前窗有同核心官方正文和盲查设计，见原 `publishedOn`，本窗只是 arXiv 公告，须定点比较有没有实质差分，不自动重计。无须重审协议以外的进攻细节。

## 机构具名补查

- [Meta FAIR reWordBench](https://ai.meta.com/research/publications/rewordbench-benchmarking-and-improving-the-robustness-of-reward-models-with-transformed-inputs/)实际可读且标 03-17（未见时区），题摘提出等语义变换的 RM 稳健性与训练对照，值得定点。榜内没 `2503.11751`，应继续查可读早期原文、正式 arXiv 公告与是否同事件，不能用提交日期／今日 FAIR 目录日期自动锁窗口。
- [Seed FlexWorld](https://seed.bytedance.com/en/public_papers/flexworld-progressively-expanding-3d-scenes-for-flexiable-view-synthesis)的历史 Research 数据 `PublishDate=1742140800000` 对应 03-17 北京；今日定点官方题摘描述视点合成与持续 3D 表示融合，非动作闭环。原榜未列 `2503.13265`；继续比较作者项目原件、论文公告和这张目录卡的日期权限，不把后来正式版放回本窗。两项均先留作具名线索，不将未决日期算零命中。
- OpenAI [官方 RSS](https://openai.com/news/rss.xml)实际 1,434 日期项，唯一近窗两侧 03-14 09:00Z、03-18 00:00Z；[03-16 Research 原档](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)为前窗近档，不能独立覆盖本窗，待核后档。Anthropic [03-19 Research](https://web.archive.org/web/20250319161904id_/https://www.anthropic.com/research)实载 342,784 bytes；[04-04 News 历史实页](https://web.archive.org/web/20250404231652id_/https://www.anthropic.com/news)的 `2025-03-17T21:42:03Z` 是编码产品路由的 `_updatedAt`，亦在本窗后，不是技术发表。Research 只在此近窗见 03-13 16:00Z 的历史发布字段，News 原发布时间夹窗。

### 两条论文公告已定日期，机构更早正文仍未证

在 [北京时间 03-18 的 CS 原榜](https://web.archive.org/web/20250318095638id_/https://arxiv.org/list/cs/new)只定点检索这两个 ID：reWordBench 为 [#58](https://web.archive.org/web/20250318095638id_/https://arxiv.org/list/cs/new#item58)，FlexWorld 为 [#795](https://web.archive.org/web/20250318095638id_/https://arxiv.org/list/cs/new#item795)。[两份原注册上界](https://api.datacite.org/dois/10.48550/arXiv.2503.11751)（[FlexWorld DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.13265)）分别是 03-18 03:28:47Z 与 04:04:38Z，均 findable，只作原榜佐证。reWordBench 的 03-14 17:59:41Z 和 FlexWorld 的 03-17 15:18:38Z 是 v1 提交，不是本窗公开。当日报告不读取 03-18 其他榜项。

FAIR 文章最近档是 [05-02 原路由](https://web.archive.org/web/20250502000154id_/https://ai.meta.com/research/publications/rewordbench-benchmarking-and-improving-the-robustness-of-reward-models-with-transformed-inputs/)，无近窗原件；Seed 具名页 [回放可用查询](https://archive.org/wayback/available?url=https%3A%2F%2Fseed.bytedance.com%2Fen%2Fpublic_papers%2Fflexworld-progressively-expanding-3d-scenes-for-flexiable-view-synthesis&timestamp=20250318)无近档。Seed 4 月历史目录和 Meta 现页只支撑机构题摘及标注日期，不证明论文正文当日已经公开。FlexWorld 的 [HF 对象](https://huggingface.co/api/models/GSAI-ML/FlexWorld)建档 03-14 09:12Z 不能证明仓当日公开或已上传完整权重；[公开模型卡改动](https://huggingface.co/GSAI-ML/FlexWorld/commit/6651d653ea12d23770580312c82a70681d3beda9)在后来。保留当窗机构线索但不计正面候选；由可定日机构正文、可证在先的作者公开原件或有效旧快照定点重开，不将日期缺口延伸到其他已核项。

### OpenAI 后档

[03-20 21:52:42Z Research 原件](https://web.archive.org/web/20250320215242id_/https://openai.com/research/index/)解包 239,901 bytes，实际 9 张日期卡，先为 03-20/03-10，然后到 01-31。与前档和 RSS 各有独立范围；不以历史页不收录某条证明全网无报告。

下个检查点：校准首批，完成其他每日来源和本窗 arXiv 主题筛选，再正式审阅。两条已定位的 arXiv 公告交 03-19 日报，未因此启动该日报。混元仍未访问。

## 3 月 17 日的官方目录停止位置

2026-12-02 重读以下实际目录，仅记录北京时间 03-17 的技术切片；没有靠其他日报的零候选推断。

- [Qwen Blog p3](https://qwenlm.github.io/blog/page/3/)同页 03-24 VL-32B 接 03-06 QwQ-32B；[QwQ-32B 具名版本线](https://huggingface.co/Qwen/QwQ-32B/commits/main)最晚一组 03-11，两个 tokenizer 更新不重报。限已读官方博客和该原仓，无当窗公开技术项。
- [DeepSeek API 日志](https://api-docs.deepseek.com/updates/#date-2025-03-24)直接由 03-24 到 01-20；由[官仓索引](https://github.com/deepseek-ai/open-infra-index)取 FlashMLA、DeepEP、DeepGEMM、DualPipe、EPLB、3FS、smallpond 的 Releases，各首屏（`per_page=100`）分别返回 0/1/10/0/0/0/0 条，所有 `published_at` 在 `[03-16 16:00Z,03-17 16:00Z)` 内无命中；DeepEP/DeepGEMM 最早可见 release 为 09-16/09-29。另在 [官方组织建仓搜索](https://api.github.com/search/repositories?q=org%3Adeepseek-ai+created%3A2025-03-16..2025-03-17&per_page=100)取到 `total_count=0,incomplete_results=false`，只证当前可见建仓切片，不推断原仓没有提交、后来删除的仓不存在或创建就等于公开。
- [Kimi 技术博客](https://platform.kimi.com/blog)04-07 到 03-03，读到对应两条原卡；具名 [MoBA master](https://github.com/MoonshotAI/MoBA/commits/master/)04-03 到 03-07、[Moonlight master](https://github.com/MoonshotAI/Moonlight/commits/master/)03-28 到 02-28；上述可核切片没有当窗技术变更，不当作全部组织历史。
- [小米 2025 Q1 披露 p3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)明确首个开源推理模型 MiMo 在 04 月发布。当前模型技术线在本窗不适用；不从今日页面返回状态推测历史。
- [Google Research 03 月 Blog](https://research.google/blog/2025/03/)从 03-18 差分隐私旧论文解说到 03-06 医学应用卡；[DeepMind News p8](https://deepmind.google/blog/page/8/)的 [Gemini 2.5 原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)03-25 与 [Gemini Robotics 原文](https://deepmind.google/blog/gemini-robotics-brings-ai-into-the-physical-world/)03-12 在此窗之外；[DeepMind Publications p3](https://deepmind.google/research/publications/page/3/)03-24 Gensors 到 03-11 Embedding。独立的 Google Research Publications 历史段未取，尚不签完整源组。
- [百度 ERNIE 原锚](https://ernie.baidu.com/blog/zh/)实际仅载 2026 近页；[千帆 2025 年 3 月模型日志](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)03-21 的 detail 字段、03-16 的 ERNIE-4.5-8K-Preview 对话上架夹窗，均不重计 03-17。技术博客历史及仓库有界切片未定，不能把这一产品日志当完整覆盖。

## 原榜第二轮：从标题线索到可验证增量

2026-12-02 对本窗同一原榜解出 813 个相邻 `dt/dd`，按榜位 #1–490、#491–530、#531–813 分 New／Cross／Replacement。标题词和分类交叉过滤结果如下，重叠不相加，也不代表已经读了所有命中题摘：

| 路径 | 分类与初检词 | New／Cross／Replacement | 初检最末命中 |
| --- | --- | --- | --- |
| 模型与训练 | cs.AI/CL/LG；LLM、language model、MoE、(pre/post)train、attention、distillation、quantization、scaling、in-context、fine-tuning | 85／0／40 | #479／—／#773 |
| 运行时 | cs.DC/AR/PL/OS/PF/LG/AI；dataflow、kernel、KV cache、inference、GPU、accelerator、compiler、bandwidth、batching、profiling | 7／0／8 | #324／—／#803 |
| 多模态与生成 | cs.AI/CV/RO/LG；world model、video/image generation、diffusion、vision-language、multimodal、visual token、embodied、robot foundation、VLA | 53／0／33 | #475／—／#777 |
| Agent 与评价 | cs.AI/CL/IR/MA/LG；agent、tool use/call、RAG、retrieval augmentation、planning、reward model、preference、verifier | 27／0／12 | #470／—／#760 |

另读完 Cross #491–530 的 40 个原题标题，定点读 #496、#499、#501、#506、#512、#514、#520、#522 完整题摘。粗检在 Cross 中没命中，不等于无增量；补获 #514。以下拟入项的完整摘要已读，以原榜 03-17 的 v1 归属，不把 PDF 日期行、后续版本或题摘性能宣传当公开日期和结论：

| 原榜 v1 | 初筛判断、评分和验证位置 |
| --- | --- |
| New #31 [GuideDiffuSeq](https://arxiv.org/html/2503.10683v1) | 拟 2+1+2=5。连续 latent 的每步投影会过早锁定离散输出，提议在中间步随机投影，并把 CFG 的强度和投影时机分开调；读 §4.1 与 QQP 对照，不把机器翻译或 LLM 解码推广自同义改写。公式 argmax 与“最近 token”文字相反，须对实现定点查符号，不直接采用展示式。 |
| New #52 [Error Analysis of Auto-Regressive Video Diffusion](https://arxiv.org/html/2503.10704v1) | 拟 2+2+3=7。分开已生成历史误差与真实历史截断的不可避免信息损失，使加入历史、压缩历史和训练 denoiser 的代价可以分别定位；核 v1 §3–5 下界条件及 DMLab/Minecraft 反例。 |
| New #57 [ZeroMerge](https://arxiv.org/html/2503.10714v1) | 拟 2+2+2=6。逐 head 分预算后用 residual 归并被丢记录并校正打分，与只剪掉及改容量布局不同；沿 v1 §3.2–3.5、§4 核质量和实验预算，不借后来的 ZSMerge 修订或 54K 数字。 |
| New #60 [AttentionRAG](https://arxiv.org/html/2503.10720v1) | 拟 2+2+2=6。让 next-token 式 answer hint 把证据查询压成少数 anchor，再分配压缩预算，和按照词频或只做文档检索不同；核答案暗示的错误传播，以及相同压缩预算与离线 hint 成本的有无。 |
| New #136 [AdaLLaVA](https://arxiv.org/html/2503.10905v1) | 拟 2+2+2=6。设备争用或期限变化下的配置选择依赖请求内容、时间预算和实际 profile；核重配置范围与对照，不将作者的单请求计划误称集群 P99 保证。只审原榜 v1。 |
| New #173 [From Condorcet Paradox to Nash Equilibrium](https://arxiv.org/html/2503.10990v1) | 拟 2+2+3=7。异质群体聚合可以产生标量奖励无法同时表示的多数循环；核无环与可排序的区别、混合策略与 winner 的条件及评价设计，不把普通协商一概等同论文零和博弈。 |
| New #177 [JuICE](https://arxiv.org/html/2503.10996v1) | 拟 2+2+3=7。干预一个 head 可能同时改变冲突的两种知识倾向；对比一次与两次前向的归因和成本，不按某一数据集的 head 列表泛化或把上下文断言当事实。 |
| New #213 [FlowMo](https://arxiv.org/abs/2503.11056v1) | 拟 2+2+2=6。视觉 tokenizer 的量化重构先匹配条件分布再交给感知目标，改变在相同极端 bottleneck 下比较表示的方式；核 v1 matched budgets、生成与重构的不同评价，不因复用了 diffusion 排除。 |
| Cross #514 [When Do Transformers Outperform Feedforward and Recurrent Networks?](https://arxiv.org/html/2503.11272v1) | 拟 2+2+3=7。控制数据生成器且不限制算力时，位置由输入给出的稀疏动态检索显示单层 head 数、RNN 状态与样本需求的不同约束。核 §2–5 的容量/算法假设和简化任务反侧，不化为任意 Transformer 必须有同样 head 数。 |

本轮 Cross 代表停止：#501 是电力/交通预测的两网均值与方差估计，摘要未显示新的 SSM 状态、长程或服务不变量；#506 的双模态说话人条件有明确任务对照，但仍须核内容独立的条件究竟只是该音画转换管线，先作下一轮具体线索；#499 是有明确定界的卷积网可达集问题，不直接改写本项目的生成、控制策略或服务边界；#520 只证 MPEG 帧外推，未引入持久场景状态或动作结果可检验条件；#522 的认证只在给定参数范围作传统混合整数求解，不用它证明学习策略的一般可靠性。#496 潜因果变量可辨识、#512 有损底图和无损残差的精确码率仍需看是否能落到现有问题，暂不因 Cross 标签改判。

另读了 New #79、#183、#228、#279、#292、#300、#322、#328、#330 完整题摘；下一步按缓存预算、动态视觉预算、压缩/约束工具三个实际增量辨别，不按“新 frame/cache/agent 名称”改判。Replacement 的 #678、#712、#760 仍须确认精确版本上的真实差额。日报仍在途。

定点补读：重新按原榜 #79/183/228/279/292/300 读完整题摘，并逐项取得精确 v1 HTML。#79 KVTP、#228 LaRMA、#279 MSP、#292 FastVID、#300 LLaVA-MLB 的对照证据已纳入 [§3–4](../../18/README.md#3-候选与判断)，待独立证据和实际 Books 处置。#183 [VA-AR v1](https://arxiv.org/html/2503.11004v1)定点核 Overall Architecture、Velocity-Aware Transformer 与 Datasets：对象是小型 skeleton 分类，输入关节点、输出动作类别，窗口分支只在该任务上对速度变化验证；没有 foundation-model 的视频 token、控制、交互或服务执行迁移证据，按项目范围排除，不评价既有动作识别领域的价值。具名排除供日级分层抽样。

## 机构日查补档和仓库切片

- Google Research Publications 的 [03-16 13:17:28Z](https://web.archive.org/web/20250316131728id_/https://research.google/pubs/)（解包 262,310 字节）和 [03-18 09:37:40Z](https://web.archive.org/web/20250318093740id_/https://research.google/pubs/)（260,080 字节）各为 15 个实际首页条目，均无可用的逐日发布时间排序，不能把卡片出现/消失当首发。[SSDTrain 稿](https://arxiv.org/abs/2408.10013v1)、[Gemini & Physical World 旧稿](https://arxiv.org/abs/2405.18732v1)和 [Sufficient Context 的 arXiv 版本历史](https://arxiv.org/abs/2411.06037)排除本窗新正文；后者 2024 两版、下一 arXiv 修订为 04-23，不从 URL 的 `-2` 推断修订。[H2E](https://research.google/pubs/h2e-hand-head-eye-a-multimodal-cascade-of-natural-inputs/)是人机输入手势/视线选择，不是多模态模型表示创新；[广告 moderation](https://research.google/pubs/zero-shot-image-moderation-in-google-ads-with-llm-assisted-textual-descriptions-and-cross-modal-co-embeddings/)官卡只标年份，支持具名任务架构线索而非出版日，补核与通用主线的增量。Google Blog 串与 DeepMind 各入口见上；快照间目录可能遗漏，不能签每日历史全集。
- Meta 的 [03-18 08:39:25Z Research](https://web.archive.org/web/20250318083925id_/https://ai.meta.com/research/)（251,028 字节）为策展主页，不是逐日论文榜；[同日 08:38:54Z 官方博客存档](https://web.archive.org/web/20250318083854id_/https://ai.meta.com/blog/)（188,210 字节）逐卡到 03-12、03-06、03-05，[后来当月 SXSW 页面](https://ai.meta.com/blog/sxsw-meta-llama-open-source-innovation/)标 03-18，为案例活动而非 03-17 技术原件。旧 publications 路由的 [实际归档可用性](https://archive.org/wayback/available?url=https%3A%2F%2Fai.meta.com%2Fresearch%2Fpublications%2F&timestamp=20250318160000)只返回 2026-10-06，不能恢复论文组的当窗全表；reWordBench 仍保留为已确认次日原文的具名线索。
- Seed [04-27 13:41:32Z Research 原始存档](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research)（160,890 字节）载 Research/Blog 及历史 `PublishDate`。已锁 03-17 FlexWorld 字段，03-18 相邻 RL、LLM 字段不得当本窗；公开论文目录最近 [08-17 存档](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers)不能替代近窗原件。[官方组织建仓搜索](https://api.github.com/search/repositories?q=org%3AByteDance-Seed+created%3A2025-03-16..2025-03-17&per_page=100)返回 `0 / incomplete_results=false`，只能界定可见建仓切片，须定点检查已有系统仓的版本事件。
- Z.ai [当前官方 Research 论文目录](https://www.zhipuai.cn/zh/research)及 [归档可用结果](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.zhipuai.cn%2Fzh%2Fresearch&timestamp=20250315000000)，最早可用近似回放远至 2026-06-28，不以其回填本窗。[zai-org 建仓检索](https://api.github.com/search/repositories?q=org%3Azai-org+created%3A2025-03-16..2025-03-17&per_page=100)返回 `0 / incomplete_results=false`；具名 [ChatGLM3](https://api.github.com/repos/zai-org/ChatGLM3/commits?since=2025-03-16T16%3A00%3A00Z&until=2025-03-17T15%3A59%3A59Z&per_page=100)、[GLM-4](https://api.github.com/repos/zai-org/GLM-4/commits?since=2025-03-16T16%3A00%3A00Z&until=2025-03-17T15%3A59%3A59Z&per_page=100)秒精度默认分支 API 均实返空数组（当日 00:00–23:59:59 北京），待对发布说明及最靠近原件定点收束；非全组织。
- 百度的 [ERNIE 历史 Blog 可用性](https://archive.org/wayback/available?url=https%3A%2F%2Fernie.baidu.com%2Fblog%2Fzh%2F&timestamp=20250315000000)最近为 06-30 09:24:52Z；[中文研究列表](https://ernie.baidu.com/zh/research/)可读的最早具名开源卡为 [06-30](https://ernie.baidu.com/zh/research/posts/ernie4.5/)，不可提前入窗。[PaddlePaddle/ERNIE 默认分支窗口](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2025-03-16T16%3A00%3A00Z&until=2025-03-17T15%3A59%3A59Z&per_page=100)接口实返空数组，既不说明没有分支改动也不取代历史博客；[千帆可读的 03-16/03-21 产品记录](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)仅支撑相邻两条。
- MiniMax [中](https://www.minimax.cn/blog)/[英文当前 Blog](https://www.minimax.io/blog)均回看至 [01-15 MiniMax-01 原件](https://www.minimax.io/news/minimax-01-series-2)，最近的[历史归档索引](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.minimax.io%2Fblog&timestamp=20250315000000)仅返回 2026-06-01；[Agent Tech](https://code.minimax.io/docs/techblog)是当前目录且无 2025 的日期卡，不能由此认定不存在历史技术内容。[MiniMax-AI 建仓切片](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A2025-03-16..2025-03-17&per_page=100)返回 `0 / incomplete_results=false`；[MiniMax-01 默认分支窗口](https://api.github.com/repos/MiniMax-AI/MiniMax-01/commits?since=2025-03-16T16%3A00%3A00Z&until=2025-03-17T15%3A59%3A59Z&per_page=100)实返空数组。限核上述，不扩成全部模型仓/历史发文。

## 定点修订差额与附加候选

仍以 03-17 原榜归属，日期只在身份可确认后入表。定点比较以下版本的题摘、影响正文/表和资源提示，不重读无关附录。

- **Replacement #678 Hallucinogen [v2](https://arxiv.org/html/2412.20622v2#S4)，拟实质修订。** [v1](https://arxiv.org/html/2412.20622v1)已有依赖视觉前提的题型，不能作为今天新增。v2 §§4.3–4.6 和 Tables 2–5 增加显式/隐含条件对照、同模型有无推理提示与否定提醒、退化视觉输入对照，使“推理提示会修复视觉证据缺失”受到具体反证。Table 4 的四 VLM 在三类所测常见对象任务里，加 CoT 后各栏均低于不加的对照，例如 LLaVA-1.5 localization 82.20→79.51，mPLUG-OWL2 同栏 65.50→62.12；Table 2 的提醒效果则有正有负，不混述。Fig. 4 attention 是观察而非因果，去信息视觉是 OOD 的特定诊断、不能代表正常部署；不展开诱导模板、医疗推断或生产风险结论。只复核防御评价、标注与 Ch66/Ch23 差额；待独立准入。
- **Replacement #712 EPO [v2](https://arxiv.org/html/2502.12486v2)，拟实质纠错。** 对比 [v1](https://arxiv.org/html/2502.12486v1) §3 Eq. 4–5：v1 的 loss 显式用 `R_t` 而文字称 max-absolute normalization；v2 把归一化回报写入式，却以 `max(R_{1:T})` 与“absolute”文字并存。对 `R=(-2,-1)`，若照非绝对值分母会翻转符号；若最大值为零仍需明示 guard。不自行选择一版当真实实现、不把符号更名写成新算法。序列/turn 定义也改了；继续定点找真实 reward 支持、可用实现及本次修订是否足以消除歧义，保留固定 actor 与离线轨迹的原有约束，不从 REINFORCE 推无偏离线/必无 SFT。
- **Replacement #760 ReMA [v1](https://arxiv.org/html/2503.09501v1)→[v2](https://arxiv.org/html/2503.09501v2)。** 拉取精确 HTML（394,182、393,315 bytes），可见二、三、四级节标题差额为零、长度 >65 的正文段归一化双向差额皆为零。表/公式需要再定点核对有无实质变动；不得拿 05-27 [v3](https://arxiv.org/html/2503.09501v3)的 multi-turn extension 回填本窗。
- **New #163 Anthropic [arXiv v1](https://arxiv.org/html/2503.10965v1)定点去重。** [官方 Research 早件](https://www.anthropic.com/research/auditing-hidden-objectives)的当前明示标签 Mar 13，与历史时区字段见机构段。将 arXiv v1 §§1、4–5、7 对到官件训练说明、盲审比赛、三组有内部访问成功/仅 API 组未发现及非普适限制，核心结论一致；不能只因本窗出现独立 arXiv ID 再计首次贡献。没有发现需要单独新审的中心更正，不展开构造或复现方法。
- **New #322 [LLMPerf v1](https://arxiv.org/html/2503.11244v1)，拟 2+1+2=5。** 定住 GPU 与程序类后，静态源码、工作组和标量参数用于估算内核时长；受限生成样本中输入与 global size 相关，外部一组真正不训练的 SHOC/Rodinia 1D 内核暴露该相关性断掉时的代价。§IV/Table IV 真实集 12 个、按通常 100 次实测均值做标签，所用 2B-400K 模型外部 MAPE 46.11%，内部分割 24.25%；不是不同同分布切片的可比误差，也不等不需要 profile。具体增量是对 static estimator 的 OOD 前提与停用边界，不是“LLM 用到 GPU 就入选”；待独立核 §II–IV、表内比较和 Ch54 实测立场。
- **New #328 [Step-Video-TI2V v1](https://arxiv.org/html/2503.11251v1)，拟 2+1+2=5。** [作者仓 News](https://github.com/stepfun-ai/Step-Video-TI2V#-news)载正文、代码、权重、测试集均为 03-17，原榜 v1 与其同家族。§2 迁移 T2V 时只在首帧填图像条件 latent、其余 pad 并扩大 patch embedding 输入通道；把训练 optical-flow 强度统计另作为 AdaLN 条件，与图像条件分开。具体增量是运动强度与稳定反侧下如何选择明确的连续控制项；不是动作可执行、视角可控或 30B 榜分证据。待对 §4.2 同模型不同强度与外部 benchmark 逐列读；不建立额外独立 artifact 候选。
- **New #330 [Line of Duty v1](https://arxiv.org/html/2503.11256v1)，拟 2+2+2=6。** 自己生成临界任务后再分类可行性，对同一模型“说不能→实际愿不愿答”的协议稳定性有转移压力。§3.2 各模型对人工剔畸后的 400+400 平衡自生成任务处理；Table 2 某单协议的两阶段标签一致率最高 0.80，是作者标题/摘要“>80% 不确定”反侧，不可写为真实人类请求对错、授权或服务能力自知。需独立复核指标分母和 Ch66 的现有归责，再决定只报还是采纳。

后续对 Replacement #760 的精确比较：162 个 MathML 原公式、15 个图注及 153 个可见段落/表注双向无差，31 张表仅一处文本差。v2 去掉 Llama3.1 8B 的 Judge 表中第二个 `Average 61.51 / 66.65 / 65.53 / 70.00`（并不是该组两行的均值）；保留能由该组两行重算的 `60.39 / 67.41 / 67.02 / 68.31`，Qwen2.5 行及均值未变。它修了会误读成绩的展示，不是新增训练机制/评测，待独立核能否仅作重复与修表说明；未扫描 v3 的无关新增。

三条暂挂 Cross 进一步查到实际项目差额：

- **#496 [Causal Abstractions v1](https://arxiv.org/html/2503.10834v1)，拟 2+2+3=7。** §3 Theorem 3.1 从成对的未知**子集干预**中，用可保持不变的非后代集合划分哪些 latent 只能整体辨认；即便不能逐变量独立干预，也可以有商图边界。这为 Ch25 区分主动观测、被动相关与状态粒度提供候选命题。精确结论要求同一系统的成对反事实样本、潜变量图/忠实性、光滑生成与密度、靶变量干预后独立假设，不能从纯轨迹或随机 token 构造推现实因果；§4/App. C/D 的条件和实践差异待独立核。
- **#506 [MAVFlow v1](https://arxiv.org/html/2503.11026v1)，拟 2+1+2=5。** 在保持同一语义单位翻译器后，分别增删语音和视觉条件，检验内容翻译与副语言信号是否能分别改；不是仅报道动图效果。v1 Table 7 的视觉单加让 CREMA-D emotion accuracy 28.66→26.83，双条件比纯音频该项 35.85→36.46、说话人代理 0.391→0.388；没有单因素处处改善。Table 3 的同翻译器约束与 ASR-BLEU 升降不支持所有内容不变。只考虑条件分路与评价的可转移信息，不采身份确认或任意跨语种生成保证。
- **#512 [Masked Lossless Image Compression v1](https://arxiv.org/html/2503.11231v1)，拟 2+1+2=5。** 先发布有损 base，再从编码/解码双方共同可见的已恢复残差推断下一批，最终 residual 依算术编码逐位重建，不靠网络猜图。§3.6 读取真实符号的方向造成编码可搭接、解码步骤更串行；Table 3 Kodak 只计 residual，`T=12→32` 为 8.11→8.04 bpp、3.246→8.758 s decode，不把这组与全码率合算，不引用为生成质量。待核随机 mask 同步、CDF 精度、顺序与实际精确回环验收，不能从理论接口替代码验证。
