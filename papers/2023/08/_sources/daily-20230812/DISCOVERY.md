# 2023-08-12：发现和初筛

北京时间来源窗 2023-08-11，对应 UTC `[2023-08-10T16:00:00Z,2023-08-11T16:00:00Z)`。实际回读 [原始 CS 页面](https://web.archive.org/web/20230811004946id_/https://arxiv.org/list/cs/new)和[第二回放](https://web.archive.org/web/20230812013305id_/https://arxiv.org/list/cs/new)，三段标题均标 08-11，New #1–233、Cross #234–268、Replacement #269–416。第二捕获在窗后，复核的是同一旧批正文而非另一批或新的公开日。 不用 Catchup，不把列表原始命中当候选。

## 首批题摘

先按语言模型与学习、通用多模态/生成、Agent/评估、系统执行四方向收窄：语言、训练和提示切片为 cs.CL/LG/AI；多模态、音视频和开放操作为 cs.CV/RO；工具、评价/检索为 cs.IR/MA；推理/通信资源为 cs.DC/AR/PL/OS/PF。下表保留当时读完整题摘后的首拟条件，校准结果见下。

| 原榜 | 作为首拟的增量及约束 |
| --- | --- |
| #14 [RustAssistant](https://arxiv.org/abs/2308.05177v1) | 利用编译器拒绝/诊断反馈反复选修复策略，拟判断编译通过与行为正确的条件；不涉及发现或利用漏洞。 |
| #16 [PromptPaint](https://arxiv.org/abs/2308.05184v1) | 让操作者按区域和去噪时间分次应用条件，比一条固定 prompt 多出可编辑控制维度；查跨软状态与人机测量的受限证据。 |
| #77 [RTLLM](https://arxiv.org/abs/2308.05345v1) | 分离语法、功能与设计质量，尤其能观察已合成但未达质量门槛的结果；核准确的评测层次和基准。 |
| #178 [NUPES](https://arxiv.org/abs/2308.05600v1) | 把非均匀网格参数也纳入优化，而不是只做均匀步进取整；核实际整数路径、测试模型和未验证收益。 |
| #209 [vClos](https://arxiv.org/abs/2308.05692v1) | 为训练作业联设逻辑拓扑和通信路径以隔离网络争用，另有光交换缓解碎片；核 32 V100 测试和模拟分母，并定点查此前 KDD 原件及当前 Ch63 最近边界。 |
| #220 [Tool-assisted GPT-4 evaluation](https://arxiv.org/abs/2308.05713v1) | 测同一计量体系下调用工具是否确实转换成正确工具输入和任务结果；核 105 题、不同插件任务选择与报告条件；科技题只作助手可靠性评价，不延伸领域结果。 |

## 排除样本、定点补查

#75 的多步提示需先查是否是等调用预算与可转移反馈，而非仅拟人术语；#127 作为 DBA 诊断应用还需具名可复用观测/恢复证据；#164 是交互展示和用户研究，不从可视化推模型记忆恢复；#167 是哲学论证，未见系统验证或新可执行边界；#33 小数据 VQGAN 有受限消融，核正反例能否转移；#177 安全分类、span 与生成分别筛，不提供操作性规避。首批修订定点 #307、#310、#338、#363、#376、#394、#399、#402；与旧版只核明确变动，早稿不迁日。

机构：两页 [Google Research 月档](https://research.google/blog/2023/08/)夹在 08-09 与 08-15；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)的日期夹点为 08-04 与 08-19，只支持当前返回列表，不代替历史独立论文发现。[Generative Graph Dictionary Learning](https://ai.meta.com/research/publications/generative-graph-dictionary-learning/)标 08-11；摘要的图字典和节点/图嵌入对照未建立大模型表示的直接变化，登记为代表排除。Anthropic [News](https://www.anthropic.com/news?subjects=alignment)的当前历史段是 08-09 与 08-15 相邻，仍需 Research/同期档案的有界核查。其它入口见当日 §2。

## 首批校准与确版日期

作者写入前的独立准入回合：六项首拟保留，补收 #127，#363 只审 v4 增量。复核覆盖题目/评价口径、局部视觉证据、系统范围和防御边界的代表样本，不签整日。正文作者确版证据在当日 §3/4。以下按同一论文 DOI、原榜、唯一 v1 提交和 DataCite `arxiv.content`/`findable` 复算；公告最早界 `2023-08-11T00:00:00Z`，`registered` 是最晚界而非真正公告时刻，整个联合区间落北京 08-11。下表 `registered` 日期为 2023-08-11 UTC。

| 榜号与 DOI | arXiv v1 提交（UTC） | registered（UTC 时刻） | 本次处置 |
| --- | --- | --- | --- |
| #14 [2308.05177](https://api.datacite.org/dois/10.48550/arXiv.2308.05177) | 2023-08-09 18:30:27Z | 01:02:56.000Z | 标准，编译与行为 |
| #16 [2308.05184](https://api.datacite.org/dois/10.48550/arXiv.2308.05184) | 2023-08-09 18:41:11Z | 01:03:05.000Z | 标准，交互条件与人评 |
| #77 [2308.05345](https://api.datacite.org/dois/10.48550/arXiv.2308.05345) | 2023-08-10 05:24:41Z | 01:06:50.000Z | 标准，综合、功能、PPA |
| #127 [2308.05481](https://api.datacite.org/dois/10.48550/arXiv.2308.05481) | 2023-08-10 10:12:43Z | 01:10:00.000Z | 从排除升格，标准，仅诊断证据 |
| #178 [2308.05600](https://api.datacite.org/dois/10.48550/arXiv.2308.05600) | 2023-08-10 14:19:58Z | 01:12:44.000Z | 标准，分开 NUPES 视觉对照和 PowerQuant LLM 表 |
| #209 [2308.05692](https://api.datacite.org/dois/10.48550/arXiv.2308.05692) | 2023-08-10 16:48:57Z | 01:14:49.000Z | 深入，隔离条件、实机/模拟；后续写前判断见同日窄 PRE |
| #220 [2308.05713](https://api.datacite.org/dois/10.48550/arXiv.2308.05713) | 2023-08-10 17:22:28Z | 01:15:18.000Z | 标准，共用题池非实际调用分母 |

## 具名差额

- #209 vClos：按 `vClos`、`Isolated Scheduling for Distributed Training Tasks in GPU Clusters`、通讯作者与 KDD 2023 定点查 [KDD 官方会期](https://www.kdd.org/conferences/kdd-2023/)、[DBLP 论文索引](https://dblp.org/db/conf/kdd/kdd2023.html)及[作者目录](https://jhc.sjtu.edu.cn/~shizhenzhao/)。初始 v1 不提 KDD，作者目录对应 2025 Computer Networks 的另一版题名及扩展技术报告，不足以证明此前公开同正文；真实早稿须有带公开日期的匹配作者稿/DOI，再定点核技术差额。保留原 [v1](https://arxiv.org/pdf/2308.05692v1) 当日公告归属。复核纠正：质数前提及合数填充均在 §6.1 开头，不在 §7.1；不采用尺寸公式。
- #127 D-Bot：初筛不足以直接关闭，独立回读 [v1 §9、表 1](https://arxiv.org/pdf/2308.05481v1)发现同 GPT-4 与数据库观测对照，能分离表面有效性与诊断命中，不把局部案例当作修复或消融因果。
- #220 两个系统共用 105 道题；[v1 §§4–5、表 3–7](https://arxiv.org/pdf/2308.05713v1)的配对表与时间、实际调用和重跑条款并存。初判「不预认每插件 105 题」收窄为「不是 105 次实际工具调用或固定重复」，不影响准入。
- #363 DDM：v4 提交 08-10 11:54:53Z，原 Replacement 归属仍为北京 `2023-08-11`，不借 v1 DOI 登记改日期。[v3 完整 PDF 附件式 (16)–(17) 与 §2](https://arxiv.org/pdf/2306.13720v3#page=15)已有任意步长推导、单步退化、双输出架构和训练表，对应 [v4 的式 (28)–(29) 与附录 B](https://arxiv.org/pdf/2306.13720v4#page=15)。旧 HTML 显示不全，不能推断旧稿没有这些材料。撤回「新增推导及配置」的初判；同日记录保留于此，不再作为重要修订候选，不影响既有 v1 或 v3 日期。
- #307 v4→v5：旧版已有 NuSMV 模型检查与示例；#310 v1→v2：两协议、DAAM 对照、时间步消融已在旧版；#376 v2→v3：涂鸦、实现及消融已在旧版，限制章移位不重计。#338 v4→v5 是图说明变更，#394 v1→v2 是引言/论述与示例描述调整，未见新增评价协议，#399 v1→v2 为术语更名，#402 v2→v3 是引言局部变动；均不支持同家族再准入。
- #33 只保留小数据 VQGAN 的受限消融，未得足够可转移证据；#75 无等预算机制对照，#164 的人机交互无法证明持久化记忆，#167 无可执行系统验证；#177 分开分类、片段与生成的指标，只保留防御性评价边界。
- Meta 的图字典在 [PMLR 2023 七月 ICML 原件](https://proceedings.mlr.press/v202/zeng23c.html)已有，机构目录 08-11 日期不作论文首发证据；正文的嵌入对照仍未连到项目主线。

## Ch63 vClos 写前核对

- 版本：[arXiv:2308.05692v1](https://arxiv.org/abs/2308.05692v1)，核[同版 HTML §§5.2–5.3、6.1、7](https://arxiv.org/html/2308.05692v1#S5.SS2)及[同版 PDF §§8.1–8.2、9.2/9.5、11.1](https://arxiv.org/pdf/2308.05692v1)。链路不重叠限制的是作业间争用；作业内仍依赖叶级置换和匹配的源路由，§5.3 双二叉树分支不能给所有流分出独占链路。§7 只重连空闲链路，不移正在运行作业的路径；重连要计时延，§11.1 有 RDMA 不稳定反例。§8 是小规模实机和光交换原型；表 4 列的是 ECMP、冗余 ECMP、SR 与 vClos，不是各光交换方案的实机 A/B。§9 的大规模结果来自模拟，不能换算成实机吞吐或生产 SLO。
- Owner：ROADMAP 的 `PLATFORM-GPU-SCHEDULER` / [Ch63](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生)。上一段是 Cassini 的一致偏移及平均兼容分不能保证每条链路不拥塞；下一标题是「Gang、Queue 与 Fairness」，首句解释最小成员共同获得可运行资源。现文已写 topology segment 可行性、DP/PP 通信组映射与错峰，不重复这些内容。下面是作者侧报告记录；Books 由主会话决定和写入，不授整日回执。

> 若跨叶交换机的训练作业要求与其他作业隔离链路，准入时不仅要凑齐 GPU，还要同时找到能为该作业预留、满足其通信形状的网络子拓扑。vClos 为跨叶作业联合选择设备和可保留的链路、端口，再按分配的路径路由；这与让仍用同一条链路的作业错开通信峰不同。空间隔离会缩小可放置集合：即使 GPU 数量够，凑不齐合适链路仍可能排队，并产生网络碎片。光交换可重连空闲链路缓解碎片，但不能免费挪动已占用路径，也要计入重配置时间与可靠性。

不写尺寸规则、性能数字或任意 collective 无争用；不把共同选择表述为论文已证明跨控制面的原子提交。可用 `SF-2023-ARXIV-2308-05692` 唯一标识将来实际段落。

## 同日原榜有界补查

2026-12-16 北京时间 14:57 批，重取 [08-11 原榜](https://web.archive.org/web/20230811004946id_/https://arxiv.org/list/cs/new)，三个分段仍为 08-11。只对已约定的泛用模型、工具/诊断、GPU 通信与系统方向用下列标题词定位同页的完整题摘或精确版本，并复用首批已筛记录；没有逐篇读 416 项，不把关键词未命中判为学术排除。定位式为 `large language model|foundation model|LLM\b|GPT-4|instruction tuning|in-context learni|vision.language|model serving|speculative decoding|GPU cluster|distributed training|large.scale training|LLM inference|neural network compil|inference engine|diffusion language|attention kernel`（忽略大小写，HTML 题名取可见文本）。New 命中 #21/#75/#77/#99/#127/#130/#209/#220，Cross 无此式命中，Replacement 为 #274/#338/#341/#361/#394/#397/#399/#402；与首批其它具名题摘合用，不把标题式当单独覆盖证明。补查新增以下 7 个本窗处置对象（新增候选 2、排除 5），无新主类触发，不加扫其它原榜或日期。

| 原榜 | 新判断与停止依据 |
| --- | --- |
| #21 [gZCCL 固定 v1](https://arxiv.org/pdf/2308.05199v1) | 新入选。v1 提交 `2023-08-09T19:38:39Z`，[arXiv DOI 原登记](https://api.datacite.org/dois/10.48550/arXiv.2308.05199) `arxiv.content / findable / 2023-08-11T01:03:26.000Z`；与原榜、`2023-08-11T00:00:00Z` 公告最早界一致，区间落北京 08-11。项目索引的 PPoPP 海报及 ICS 正式版均在 2024 年，不替代 v1。§3.3.3、§4.4 图 9/10 与 §4.5 表 2/图 13 支持压缩算法选型边界，图 10 的固定大消息放大 GPU 数时 Ring 相对表现反转；无训练收敛证据。Ch36 的编解码及逐跳代价已有覆盖，待非作者核。 |
| #99 [Enhancing Trust in LLM-Based AI Automation Agents](https://arxiv.org/abs/2308.05391v1) | 排除。原榜完整摘要是可信度既有分类、产品观察与待研究问题，没有给出可验证的新控制接口或作用边界，不由工具或 Agent 主题关联升格。 |
| #130 [AutoFL 固定 v1](https://arxiv.org/html/2308.05487v1) | 新入选，仅普通回归测试的评价。v1 提交 `2023-08-10T10:26:55Z`，[arXiv DOI 原登记](https://api.datacite.org/dois/10.48550/arXiv.2308.05487) `arxiv.content / findable / 2023-08-11T01:10:08.000Z`；同上与原榜共同归北京 08-11。只核 §§3/4.1–4.2/5.1 的测试条件、方法级匹配、对照与污染限制，不提供工具流程或可执行步骤；位置标签不是原因、修复或安全真值，待非作者核。 |
| #274 [VT-CLIP v2](https://arxiv.org/html/2112.02399v2) → [v3](https://arxiv.org/html/2112.02399v3) | 对齐 §3–5、图表与段差：视觉引导文本融合、11 数据集 few-shot 协议、头数／层数消融已在 v2，修订未形成新的选型证据。 |
| #341 [Domain Mastery Benchmark v2](https://arxiv.org/abs/2304.11679v2) | arXiv 事件页标为作者撤回，不入选、不评分、不读取失效正文作结论；保原榜身份，不移旧日期。 |
| #361 [RemoteCLIP v1](https://arxiv.org/html/2306.11029v1) → [v2](https://arxiv.org/html/2306.11029v2) | §III–IV 对照：框／掩码转标注、继续预训、检索与分类/计数评价均已在旧版。图注、数据描述与引文有更改，不以同一领域配方重收。 |
| #397 [Wireless Copilot v1](https://arxiv.org/html/2308.04033v1) → [v2](https://arxiv.org/html/2308.04033v2) | 核同版摘要与正文段差，主要新增致谢，现有无线规范资料检索方案和其评价不是本窗新增机制。 |

## 来源停止点

- 2026-12-16 北京时间 10:50 批，实取 [DeepMind Publications 第 9 页](https://deepmind.google/research/publications/page/9/)并读到页尾：08-19 Levin Tree Search 之后直接是 08-04 Lattice-QCD，下一导航是第 10 页；停止当前按日排序的目录片段，不把它冒充 Google Research 的论文同窗覆盖。
- Meta 具名 #机构-图字典：重读 08-11 官方页的作者和出版字段，比对 PMLR 同名正文/作者、会议日期。该条停止，仍待其它 FAIR 当日原始入口。
- 14:57 批 OpenAI：实取 [官方 RSS](https://openai.com/news/rss.xml)解析全 feed 日期，用北京自然日对照 `2023-08-11`。八月相邻作者正文为[会议论文集 08-01](https://openai.com/index/confidence-building-measures-for-artificial-intelligence/)与[内容审核 08-15](https://openai.com/index/using-gpt-4-for-content-moderation/)；同期 [08-10 Research 快照](https://web.archive.org/web/20230810094455id_/https://openai.com/research)回读为 Research index，论文集仍为最新可见具名项。该公开目录范围到此止，不把状态站或社区帖当研究原件。
- 同批 Anthropic：浏览 [现行 Research](https://www.anthropic.com/research)未及 2023，回读 [08-15 同期快照](https://web.archive.org/web/20230815154338id_/https://www.anthropic.com/research)的 Research Index 可见日期，最晚是 [Influence Functions 08-08](https://www.anthropic.com/research/studying-large-language-model-generalization-with-influence-functions)。News 历史目标段由 [Claude Instant 1.2 08-09](https://www.anthropic.com/news/releasing-claude-instant-1-2)与[合作公告 08-15](https://www.anthropic.com/news/skt-partnership-announcement)夹住；已恢复的两原始切片到此止，不外推到未出现在目录的工件。
- 同批 Google / FAIR：Google 论文目录实查 `?year=2023`、`?filter=year%3A2023`，返回仍是默认近年卡片，年份控件未激活；目录粒度为出版年。用精确日期和语言模型/系统/多模态限定发现，未恢复当日原始索引或新增具名原文。FAIR Publications 返回不可用，Blog 最近原回放为 08-03；限 08-09～08-14 的 Blog 原捕获索引未给出记录；[AudioCraft 08-02](https://ai.meta.com/blog/audiocraft-musicgen-audiogen-encodec-generative-ai-audio/)和 [Code Llama 08-24](https://ai.meta.com/blog/code-llama-large-language-model-coding/)由作者正文排除窗内复计，不以二者代替连续档。两源停止在上述日级正文缺档；提供同窗历史目录、带日公开正文或工件，才重开对应主题。
- 同批 Qwen：按北京窗口 UTC `[2023-08-10T16:00:00Z, 2023-08-11T16:00:00Z)` 取原作者仓提交页，两条皆为单提交补丁：[8a05d38](https://github.com/QwenLM/Qwen/commit/8a05d38c6ff12041b00128dc7f671eb1981e640c.patch)仅把演示依赖列成文件；[9b00721](https://github.com/QwenLM/Qwen/commit/9b00721a66401ed12222a43c174c47dce0f8382c.patch)仅修三份 README 的致谢。Git 作者／提交字段不用来假定首次公开时刻，也不需为无贡献项另外求发件证明。初代 Base/Chat 的现有 HF 返回历史末端到九月，不能据其证明八月镜像状态；仅在出现当时可见的权重、推理实现或评估协议差额时重开该项。
- 同批 Seed：实取现行前端同源 `/api/get_article_list_v2`；[Publication](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&count=20&order_desc=true&publish_year=2023)与 [Blog](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&count=20&order_desc=true&publish_year=2023) 分别返回 `StatusCode=0,total=0,has_more=false,next_page_token=""`；[异年同参数正对照](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&count=2&order_desc=true&publish_year=2026)返回非空条目和后页。现行目录限于 2023 的分支止于第一页；同期站点或有准确公开日的 ByteDance 技术正文才可补覆盖。
- 同批百度／智谱：百度[当前研究列表](https://ernie.baidu.com/zh/research/)当次页面最早可见日期为 2025-06-30；同一相邻日期筛选下，ERNIE 的 [develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-08-10&until=2023-08-12) 和 [release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-08-10&until=2023-08-12) 均 `commitGroups=[]`、无后页，旧文心站的最近索引指到 08-02，未跨目标窗。智谱的 [ChatGLM2-6B](https://github.com/zai-org/ChatGLM2-6B#更新信息)注明 32K 在 07-31，主分支同范围查询无行；标题检索所见材料不补机构日切片。停止两仓具名切片；其余等带日期的 ERNIE 或 GLM 技术原件、工件或历史目录。
- 同批 DeepSeek／Moonshot／MiniMax：DeepSeek-Coder 仓公开页面的 `repo.createdAt` 是 `2023-10-20T06:38:01Z`，所试早期主页时戳查询超时；Moonshot [官网历程](https://www.moonshot.cn/about/)与[平台博客](https://platform.kimi.com/blog)未达当日技术记录，官方组织页所见驻留仓非 2023 首发；[旧官网最近捕获](https://archive.org/wayback/available?url=moonshot.cn&timestamp=20230811)指 12-10。MiniMax [中文博客](https://www.minimaxi.com/blog)当前可见尾到 2025；[旧主页最近捕获](https://archive.org/wayback/available?url=minimaxi.com&timestamp=20230811)指 2024-01-12。日期定点检索未找到有窗内署名正文的新主张；停止点不是机构发布起点。恢复条件分别为各自 08-11 带日期原件、可定日公开工件或同期主题目录。
- KDD 只为 #209 去重查上述官方资料，未扩大会议索引请求；若提供带日期同机制早稿才重开。混元维持原授权暂停，未访问。

终审补正：上列 Seed 首次空列表来自默认请求。以 `x-tt-locale: US` 调同一 2023 出版接口实取 11 条、无续页，06-13／08-28 夹住目标日；默认和 CN 出版切片为空，US/CN 博客切片均为空。以有明确区域的返回为本轮档案结论，仍不将现行档当同期技术博客全集。
