# 2023-12-23 Daily：首批准入、来源与时窗

窗口为 2023-12-22 BJT，UTC [12-21 16:00, 12-22 16:00)。检查：2026-12-09T22:24:11+08:00。

由 [同期 arXiv 日程](raw/arxiv-schedule-20231219.md) 定周四 12-21 20:00 EST = 本窗 09:00 BJT。CDX exact `arxiv.org/list/cs/new` [记录](raw/arxiv-cs-cdx.json)，首尝遇 TLS 失败；HTTP/1.1 重试 [05:02Z](raw/arxiv-cs-20231222050231.html) 与 [15:47Z](raw/arxiv-cs-20231222154734.html) 均 200，三段标题 Fri 22；两个序号/ID 列表相同，New #1–293、Cross #294–341、Replacements #342–554。只按主题查漏，非 554 个待深读。

[DataCite](raw/datacite-window-p1.json) 对 `arxiv.content` 的 2312 DOI 查询 UTC 全窗 `registered`，一页 867 条，标题按 language model/transformer/attention、训练/并行/GPU、生成/diffusion/vision、Agent/工具/retrieval 做初轮切片；不足以覆盖整日论文与修订。阳性：DSPy Assertions 唯一 v1 `2023-12-20T19:13:26Z`，同期最早 12-22 01:00Z（该提交在美东周三截止之后），登记上界 12-22 02:00:48Z，和新榜一致。V*、Diffusion Reward、T-Eval 组合及实际榜皆落当窗。

| 本窗榜位及精确原件 | 初筛判断 |
| --- | --- |
| #28 [DSPy Assertions](https://arxiv.org/abs/2312.13382v1) | 拟入选。仅优化提示不能表达每次执行的输出约束；应用断言同时在编译侧参与提示优化、在推理侧可回溯重试，改变约束在哪一层落实（Ch81），需区分合规与任务得分。 |
| #174 [On Task Performance and Model Calibration](https://arxiv.org/abs/2312.13772v1) | 拟入选。小样本 ICL/SFT 的任务准确率和校准非同向；示例/提示变化自集成可在多次调用下改变折中，需知道何时任务增益不足以替置信度验收（Ch66）。原始 v1 标题不同于 DOI 当前题名。 |
| #256 [T-Eval](https://arxiv.org/abs/2312.14033v1) | 拟入选。将工具利用拆成不同可独立测量的能力步骤，对比整体榜分不能定位失败的缺口；需验证阶段隔离和端到端现实编排是不同任务（Ch66）。 |
| #286 [Diffusion Reward](https://arxiv.org/abs/2312.14134v1) | 拟入选。从专家条件视频模型的预测分布构造探索代理，改变只有稀疏环境奖励时能消费何种示范数据，不把熵代理当实际任务回报（Ch26 待 owner 复核）。 |
| #287 [V* / SEAL](https://arxiv.org/abs/2312.14135v1) | 拟入选。不盲目扩全图视觉预算，语言先决定该找什么，再按搜索得到的局部视觉证据回答；改变高分辨率查询的预算与 failure boundary（Ch23）。 |
| #282 [VideoPoet](https://arxiv.org/abs/2312.14125v1) | 已有 [Google Research 12-19 原技术发布](https://research.google/blog/videopoet-a-large-language-model-for-zero-shot-video-generation/) 同核心生成机制并转链正文；不把当窗 arXiv 上架重算为首次公开。若要采用新增正文实测，需明确不同事件、版本或差额。 |
| #173 [AppAgent](https://arxiv.org/abs/2312.13771v1) | 公告窗成立，技术首发不重计；定点确版依据见下。不恢复混元每日扫描。 |
| Cross #311 [遗传变异评估工作流](https://arxiv.org/abs/2312.13521v1) | 排除，领域应用。输出和评价围绕遗传变异文献证据；未交付改变通用语言模型系统或评测契约的机制，不以 GPT-4 名称扩大暂停范围。 |
| [Google 年度汇编](https://deepmind.google/blog/2023-a-year-of-groundbreaking-advances-in-ai-and-computing/) | 日标 12-22，无给定时区。读核心说明为已发布事件年度回顾，区分公告日与被汇总材料首发；不作为本窗新机制。 |

## AppAgent：同一机制先在工程发布公开

[作者项目的历史发布栏](https://appagent-official.github.io/)明确记录 12-21 公开仓库，[仓库确版 `2e64d24`](https://github.com/TencentQQGYLab/AppAgent/commit/2e64d246c0f2cc28f73a2d454132f9ad22ca9fb2) 的作者及提交者时间为 12-21 22:54:12 BJT。事件依据是作者公告，不以 Git 提交时间单独冒充发布时间。该版 [README](https://raw.githubusercontent.com/TencentQQGYLab/AppAgent/2e64d246c0f2cc28f73a2d454132f9ad22ca9fb2/README.md) 已讲明在常规界面探索或人工示范中生成每个控件的文档，再给执行端消费；与 v1 同一个核心机制。[当窗 `64a9bbc`](https://github.com/TencentQQGYLab/AppAgent/commit/64a9bbc19096b8122ee2cc0027e58c7303f871dd) 只更新 BibTeX。arXiv 排名 #173 证本窗公告，版史的 12-21T11:52:45Z 仅是提交。这不倒推 12-21 的完整论文或实验已披露；现不重计同机制，若有能实际改变评价的明确本日先公开内容才定点恢复。VideoPoet 仅做本窗去重、不改别日报。

## 机构及追加来源

- Seed：[官方分年 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 按中英文页面及 `article_type=1/2` 核 2023，`page_token=0`、`count=20`、倒序。英文研究总数 12、无下一页，实际有 11 条有效，最新有效为 12-12 Vista-LLaMA；中文研究总数 12、无下一页但无实际条目。博客查询空响应不证明覆盖；接受带同期题名/日期的官方档案或确版作者发布作为恢复入口。
- ERNIE：[技术博客](https://ernie.baidu.com/blog/zh/) 的当次现代发布列表成功返回但没有 2023/2024 条目，既不是同期目录，也不能判断零命中；[千帆 12 月日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 有 12-21、12-26 相邻行而无 12-22 行，只界定该日志。
- Z.ai 追加首批拟入选，待独立校准：[ChatGLM3 #637](https://github.com/zai-org/ChatGLM3/pull/637) 进主支时间 2023-12-22T07:51:40Z，合并为 [`f53ea7c`](https://github.com/zai-org/ChatGLM3/commit/f53ea7c791cea889cd54b29018ae9791328da4dc)。[#636 用户报告](https://github.com/zai-org/ChatGLM3/issues/636) 是流在约 15 秒截断；[实际改动 `9030d0c`](https://github.com/zai-org/ChatGLM3/commit/9030d0c7fba11bf6fcc8a5bd08f53e117dbbaad9.patch) 只把 `EventSourceResponse.DEFAULT_PING_INTERVAL` 设为 1000。确版依赖下界 `sse-starlette>=1.8.2` 的 [v1.8.2 实现](https://github.com/sysid/sse-starlette/blob/v1.8.2/sse_starlette/sse.py) 用该类默认值控制发送心跳前的间隔。原变更注释把它称请求计时，不按注释写成 server deadline，更不证明所有环境都不再断线。原问题不是复现对照，作者证据仅先限定可见机制和定点来源。
- OpenAI：[Research 同期快照](https://web.archive.org/web/20231221173022id_/https://openai.com/research)在窗内 12-21 17:30:22Z，HTTP 200 真实标题 Research index；[之后的 12-22 20:14Z 快照](https://web.archive.org/web/20231222201400id_/https://openai.com/research)已过窗右界，两个回放均有 Weak-to-strong 正标题，不把旧稿重复入选。官方 RSS 全部 1,450 条的 pubDate 折算无本窗命中，未将标题/两回放夸成历史全集。
- Anthropic、Meta、Moonshot、MiniMax：现站有响应，但 `anthropic.com/index`、`ai.meta.com/blog`、`moonshot.cn`、`minimaxi.com` 的 [Wayback CDX](https://web.archive.org/cdx/search/cdx) exact `from=20231221&to=20231222&output=json&filter=statuscode:200` 各实际 200 空。没有可重放条目，不代表当时没有发布；Meta 的作者技术原件另外在 Fairy 核。
- Google/DeepMind：[Google 12 月月档](https://research.google/blog/2023/12/) 中 12-22 具名条是[两机构共同年度回顾](https://research.google/blog/2023-a-year-of-groundbreaking-advances-in-ai-and-computing/)，与 DeepMind 同文，不重复计。DeepMind 旧 `discover/blog` 的两天 exact CDX 200 空；[出版索引第 7 页](https://deepmind.google/research/publications/page/7/)给出 12-25 邻近点，未见 12-22 行；尚不能证明 Google 论文目录完整日级覆盖。
- 代码分支切片 `since=2023-12-21&until=2023-12-23`：Qwen 主支两行时间均 12-21 BJT；DeepSeek-LLM、DeepSeek-Coder 主支与 PaddlePaddle/ERNIE 的 develop 均实际显示该入口无提交；ChatGLM3 主支返回 12-22 两行对应 #637，并有窗外 12-23 三行。只证指定分支，不能据此判定模型工件、其他仓、原网站的论文零命中。
- Seed 以 `x-tt-locale: US/CN` 和 `article_type=1/2`、同一 2023 页首重试，四路实际 HTTP 200。US 论文 `has_more=false`，`total=12`，`sub_article_list` 的有效实体 11；CN 论文同总数但未返回实体；两地 Blog 只返回顶层状态、无实体。不将参数返回的 0 当完整历史 Blog。Moonshot [Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook/commits/main/?since=2023-12-21&until=2023-12-23)、[站点仓](https://github.com/MoonshotAI/moonshotai.github.io/commits/main/?since=2023-12-21&until=2023-12-23) 与[配置仓](https://github.com/MoonshotAI/.github/commits/main/?since=2023-12-21&until=2023-12-23) 同一夹窗 200 均显示 `No commits`；仅限这三主支，不代用户端当期文章。

## 主题近邻补筛

从已恢复日榜的主/跨列中按 12 类标签和模型、Transformer、压缩、并行、Agent/工具、检索与视觉生成等标题触发词提取，再打开入围及代表性排除的题摘。下面的新增准入只送一次独立校准；不是仅有这些条目，也不把所有宽表标题当队列。

| 榜位和原件 | 初筛与限制 |
| --- | --- |
| New #8 [Progressive Diffusion v1](https://arxiv.org/abs/2312.13307v1) | 拟入选。既有统一去噪器共享训练；按时间步分组、用 SNR 代理难度决定组大小并微调，改变步内算力与常驻模型权重的折中。需核资源口径和可比性，不能把 CIFAR10 局部收益当端到端速度。 |
| New #34 [Time Vectors v1](https://arxiv.org/abs/2312.13401v1) | 拟入选。按时间片微调所得权重差可在推理前插和组合，不只是再训一个时期模型。需核相邻时间切片、训练预算和未来样本隔离，不把插值认作知识库时效性。 |
| New #91 [How to Prune Your Language Model v1](https://arxiv.org/abs/2312.13547v1) | 拟入选反证。BERT 稀疏微调的恢复受剪枝时钟/学习率与目标稀疏率耦合影响，反对以一套配方下的单榜否定经典 GMP；只核 BERT 任务和实际对照，不推部署加速。 |
| New #96 [LASER v1](https://arxiv.org/abs/2312.13558v1) | 拟入选。选择层/矩阵降低秩作为推理前干预，不以全局模型容量大小必然决定任务分数。层选择、人为搜索和失效任务须独立看，不等于低秩压缩能普遍提高推理。 |
| New #197 [Fairy v1](https://arxiv.org/abs/2312.13834v1) | arXiv 公告由实榜、12-22 02:12:08Z 的[精确 DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2312.13834)支持，但同核心早已公开。[作者 12-19 确版](https://raw.githubusercontent.com/fairy-video2video/fairy-video2video.github.io/6c27ea67f280d0138669f8552d1d66d06f18ad6b/index.html)已说明缓存 anchor 视觉特征并让后续帧跨帧访问的机制，含图 3–4；[GH Archive](https://data.gharchive.org/2023-12-19-1.json.gz) 公共 PushEvent 34266119764（01:58:50Z 即 09:58:50 BJT）同 head，不以提交日期代公开。12-22 [精确补丁](https://github.com/fairy-video2video/fairy-video2video.github.io/commit/7f9323f1b9807f2663d7aa0ff32216384c806f9d.patch)和公共 PushEvent 34354917610 本窗只补论文链接及 BibTeX；不重计技术首发，不自行给别日报加候选。如发现 v1 有独立且实质的新增证据才重开。 |
| New #242 [Carve3D v1](https://arxiv.org/abs/2312.13980v1) | 拟入选。把重建后同视点渲染与原生成视图的差作为多视图一致性代理，对比继续 SFT 的保真/多样性代价；先验证这不是几何真值或 evaluator 偏置的循环保证。 |
| New #18 [MonoCoder](https://arxiv.org/abs/2312.13322v1)、#72 [InfoVisDial](https://arxiv.org/abs/2312.13503v1)、#116 [SCD](https://arxiv.org/abs/2312.13616v1) | 代表排除。前者主证特定 HPC 语言域语料与 OpenMP 任务、规模与数据构成共同变化，尚没有分离通用模型机制的证据；第二项 GIT 描述接 GPT-3 造问答，主要增加数据集，未见训练或评估契约反证；第三项结构化表格预测的反事实解释不建立基础模型训练、生成或系统设计分歧。 |
| New #154 [Meta-control](https://arxiv.org/abs/2312.13715v1)、#223 [AsyncMLD](https://arxiv.org/abs/2312.13925v1) | 代表排除。场景脚本与说话者轮替是具名对话系统；前者只展示流程可按既定场景执行，后者在机器人发声期间做数据库查找，未报告新的普适流水调度、时序控制或故障约束。 |

替换段已点出 [检索预训练 v3](https://arxiv.org/abs/2304.06762v3)、[Qwen-Audio v2](https://arxiv.org/abs/2311.07919v2)、[Cascade Speculative Drafting v2](https://arxiv.org/abs/2312.11462v2)、[Can It Edit? v2](https://arxiv.org/abs/2312.12450v2) 与 [Sequential Function ICL v2](https://arxiv.org/abs/2312.12655v2)。官方版本序列分别指向这些版；日期仍以替换栏为准。前两个篇幅变化本身不证内容增量，当前未完成版差；无需把 213 条替换段都深读。

## 五条具名替换的确版核对

只比较本窗 Replace 中下列材料。直接取得十份精确 HTML，按顺序归一空白读取标题、段落、表格单元、图表说明；对有差的技术/数值反查两版原位置，不用字节数代替版本差。

| Replace | 对读结果与处置 |
| --- | --- |
| #399 [Retro v2](https://arxiv.org/html/2304.06762v2) → [v3](https://arxiv.org/html/2304.06762v3) | 565 个表格单元一致，115 个正文段有 6 处差别；5.3B chunks/330B tokens、批量约 4 ms 查询分摊与单条约 0.1 s 在 v2 已明确。另一篇 48B 引用改写不作为本家族新实测；关闭，不重复列。 |
| #492 [Qwen-Audio v1](https://arxiv.org/html/2311.07919v1) → [v2](https://arxiv.org/html/2311.07919v2) | Fig. 1 补基线名称，目标描述/引用调整；T1 的 VSC 从 Others 组移到 Speech，时长仍 <1k，VocalSound 测试项目与实测单元无新差。保留 v1 已有的阶段冻结及任务标记，关闭为说明更正，不从表移动推断训练语料新增。 |
| #532 [Cascade Speculative Drafting v1](https://arxiv.org/html/2312.11462v1) → [v2](https://arxiv.org/html/2312.11462v2) | **送独立窄校准：算法 1 的递归接口修订。** v1 已有两种 cascade、leniency 仅在内层和两草稿插值定理；v2 补显式递归 `False` 并比较扣掉共享 prefix 的本轮草稿长度，不是新算法首发。两版算法 1 接受分支均在满足接受条件时跳出，且补采样只写分布之差，不能由 v2 的注释直接认证最终分布精确；须将印刷算法和 §2.1 的纠正机制分别核证。报告用的 SWI 是模型大小或旧调用成本归一，不是本论文端到端墙钟；不因 72% 改性能结论。 |
| #539 [Can It Edit? v1](https://arxiv.org/html/2312.12450v1) → [v2](https://arxiv.org/html/2312.12450v2) | 84 段、19 图表说明、207 数据与 26 表头单元归一同序一致；未见数据、判分或训练机制变化。不宣称图像字节无变化；关闭该替换。 |
| #543 [Sequential Function ICL v1](https://arxiv.org/html/2312.12655v1) → [v2](https://arxiv.org/html/2312.12655v2) | 两版 16 数据、5 表头、13 图表说明同序；抓到的 HTML 表现对 §6 附段有差异，另一次直取两版均保留约 10M toy 训练与线性可分限制。§3.2 的受限函数定义和已有图表不变；不靠访问层文本差宣称取消限制或加入新实验。原 12-22 日报作者证据不重列。 |

Time Vectors 的 [ACL Anthology 正式正文](https://aclanthology.org/2024.acl-long.141/)属 2024 年 8 月，匿名评审副本未取得能支持 12-22 以前公开的时钟；候选依赖当窗 arXiv 榜与 v1，不以晚出的收录日期或匿名副本反推。后续若取得作者确版与可信的较早公开证据，只重开该家族日期。

[CSD 独立确版回执](REVISION_REVIEW_CSD.md)已消费：只报告递归长度/内层标志，旧拒绝歧义和使用 SWI 的边界保持；不重复评分，不认证 exact。

## 右界主题近邻二次筛选

在 15:47 UTC 真回放按 12 类标题与题摘补看 New #1–293 和 Cross #294–341；用架构/低比特/视觉任务、时序/动作、长视频及生成的同义名扩大相邻标题，不将 341 个榜位变成候选。下表只写待独立校准的技术增量；同期项目或版本日期仍须另判。

| New | 拟入选边界 |
| --- | --- |
| #4 [SimQ-NAS](https://arxiv.org/abs/2312.13301v1) | 以同一多目标搜索联合选超网络子结构与量化策略；核 ViT/BERT/BEiT-3 的目标、预测器与实测区别，不把各列最大倍率合并。 |
| #20 [Variable-Action-Space ICRL](https://arxiv.org/abs/2312.13327v1) / #155 [CGDT](https://arxiv.org/abs/2312.13716v1) | 两个家族：前者不固定 action head 的类别数，用随机动作嵌入考察上下文识别，验证只限 bandit；后者以 critic 的期望回报为 RTG 监督反侧，需分开专家数据、价值偏差和环境随机性。 |
| #140 [DreamTuner](https://arxiv.org/abs/2312.13691v1) / #276 [HD-Painter](https://arxiv.org/abs/2312.14091v1) | 前者让压缩主体条件和参考细节注意力在不同层发挥作用，不把可插拔子模块等同整套无需训练；后者用提示驱动注意力和采样重权改变局部填充，核对未编辑区与后续超分，不由 2K 单推保真或速度。 |
| #166 [Align Your Gaussians](https://arxiv.org/abs/2312.13763v1) / #219 [Paint3D](https://arxiv.org/abs/2312.13913v1) / #281 [Neural Point Cloud Diffusion](https://arxiv.org/abs/2312.14124v1) | 三家族分别核跨图像/视频/多视角 teacher 的 4D 生成职责、先粗纹理再 UV 补全/超分以减少 baked lighting、点位置与局部属性的条件采样。生成/重光照示例不是几何或物理真值；后三者的生成成本和控制基线不混。 |
| #183 [TinySAM](https://arxiv.org/abs/2312.13789v1) | 区分 prompt hard-sampling 蒸馏、低比特及 everything 模式局部层级搜索，核覆盖丢失/启动成本，不把一支模式速度给整个模型。 |
| #232 [Typhoon](https://arxiv.org/abs/2312.13951v1) | Thai tokenizer 粒度变化与继续预训练改变数据预算和迁移，核 2.62 的 token 分母、指令质量、早期作者 release 原件；不以局部考试榜笼统准入。 |
| #265 [Temporal Video-Text Alignment](https://arxiv.org/abs/2312.14055v1) | 将原 ASR、LLM 整理过程步骤与视觉定位分别消融，核数据噪声实际影响及对齐估计是否还是时间真标。 |
| #273 [LiDAR-LLM](https://arxiv.org/abs/2312.14074v1) / #290 [TagAlign](https://arxiv.org/abs/2312.14149v1) | 前者用可区分方位的桥接读稀疏 3D，不让 caption 得分替定位；后者在同源图文外增加对象/属性拆出的训练监督，核属性噪声、分割对照与原对比目标，不能由解析结果保证定位。 |

代表排除：Cross #294 为 10 月 ASR 语言模型组合，本窗 Cross 不是首发；Cross #338 RetailSynth 是零售价格与留存模拟而非当前 LLM/评测机制。#5 RealGen 交通行为合成只在特定驾驶数据示例贴任务，未体现真实环境模型/安全的验证机制；#11 并行局部学习的证据限 VGG/ResNet 视觉数据，未给本项目训练栈的规模、通信和净费用；#124 场景迁移只在专用定位数据的弱监督设置，不把局部 UDA 结果当通用视频模型判断；#215 提示辅助工业机器人编程缺本项目的动作转换及实体回验机制；#212 摘要仅有带摘要的推荐对话概念，无状态版本、回滚或保持信息的独立评价。#106 LLM-ST 另核工业长音频和时间戳，不能由把旧模块拼接直接准入，也不据题摘判零。#120 只记录为攻击方向范围排除，不转录操作或复现。

只先送下列两个具名行为学习反例，不将其他题名直接准入：

- **#20 Headless-AD 拟准入。** [exact v1 方法与实验](https://arxiv.org/html/2312.13327v1)以候选随机嵌入消除固定动作类别头，推理仍在可用列表近邻匹配，不生成任意新控制指令；Fig. 1 是奖励分布切换，Fig. 2 是 4–20 臂训练向最多 50 臂测试，训练教师是 UCB，500 bandits、每配置 3 seed，不证明开放动作语义或跨状态控制。独立者看有限反例是否改变 Ch26 动作词表与候选约束。
- **#155 CGDT 拟准入。** [exact v1](https://arxiv.org/html/2312.13716v1)区分单条高回报轨迹与同状态动作的期望回报，critic 在训练策略时按目标回报约束预期，不是部署用真值重新标注历史。Fig. 3 的两臂结果和 D4RL 控制不能合上限；T2 的 delayed reward Medium-Replay HalfCheetah 40.9→40.2 是反退，Hopper Medium 65.9→78.1 是另一条件。只看设计范围与 critic 估计/数据支持，不为整套 RL 或控制安全背书。

[#4/#232/#265/#290 的非作者确版](CALIBRATION_MODEL_DATA_CONTRACT.md)已消费。以下小批只看可指认的设计反侧，未作为最终日签；未判项不归零，混元仍暂停。

### 生成与稀疏模态的具名补判

两份历史 CS 实榜对齐以下 New 序号和 ID；当前作者读 exact v1，区分方法、局部比较与未成立的命题，只送具名项目，不把生成或驾驶题名当准入条件。

| New | 作者拟准入及独立检查点 |
| --- | --- |
| #106 [LLM-ST v1](https://arxiv.org/html/2312.13585v1#S2.SS4) | 语音窗口按模型返回的最后一个时间 token 推进口径改变系统切片，而非一次吃下任意长音频。T6/7 分开翻译分数和时间定位；Long Video BLEU 对商业系统 37.6 vs 41.0，但 COMET 82.8 vs 81.8，F1 又是另一个对照（对 Whisper）。时间的错误传播和 30 秒滚动费用不能由总体均值抹去，Ch23 仅日报。 |
| #140 [DreamTuner v1](https://arxiv.org/html/2312.13691v1#S4) | 把压缩参考主体和细节注意力放在不同位置，T1 CLIP-T/CLIP-I `0.281/0.767` 不同时胜 MasaCtrl 的文本侧 `.296` 和 DreamBooth 的参考侧 `.788`；§4.4 的编辑退化是有界图示，整法仍有 800–1,200 步主体微调。不同主体和预算不配平，不据信代理认证身份或通用编辑。Ch24 仅日报。 |
| #166 [Align Your Gaussians v1](https://arxiv.org/html/2312.13763v1#S4) | 多视角/图像/视频 teacher 分别施加约束，同一动态形变表示需同时满足。前景同提示的有界人评与 R-Precision T5 的 4D `81.7` 对 MAV3D `83.7` 反侧分开，后者不测动态。附录 C.9 说明项目页用另两阶段加训，不能替论文条件；[NVIDIA 项目 CDX](https://web.archive.org/cdx/search/cdx?url=research.nvidia.com%2Flabs%2Ftoronto-ai%2FAlignYourGaussians%2F&matchType=exact&from=20231217&to=20231222&output=json&filter=statuscode:200)最近可见 12-22 19:28:25Z 已出窗，不能以项目页日期否证 New。Ch24 的局部 4D 生成，不当物理世界模型。 |
| #273 [LiDAR-LLM v1](https://arxiv.org/html/2312.14074v1#S4.SS6) | 给稀疏 BEV 的跨模态桥显式方位，T4 比较 MLP、加 QTrans、再加 VPE 的 caption 消融（BLEU-4 `11.37/15.41/19.26`）；T2 Car 的 14.3 BEV mIoU 没有该表同 mIoU 基线，不能拿 5/19 类识别准确率替定位。依赖合成 caption 与 nuScenes，不能授真实驾驶或控制安全。Ch23 的分开验收，仅日报。 |
| #281 [NPCD v1](https://arxiv.org/html/2312.14124v1#S4.SS3) | 点坐标作为粗形状、附着特征含局部几何及外观，可固定一侧重采另一侧；Fig. 3 是独立控制的有界案例，T1/T2 的渲染质量不是完整解耦证明。SRN Cars T2 的 SSDNeRF FID `11.08` 优于 NPCD `28.38`，却不是相同条件控制。训练 Point-NeRF、联合扩散、渲染均费。窗前 [固定 README](https://raw.githubusercontent.com/lmb-freiburg/neural-point-cloud-diffusion/8b18aee2b308b77cc29efde1a9f53a4c266e6119/README.md) 只有题名和 Coming soon，不证明机制/评估公开。 |

**#219 [Paint3D v1](https://arxiv.org/html/2312.13913v1)**：实解析 [GH Archive 12-21 13Z](https://data.gharchive.org/2023-12-21-13.json.gz)，公共主支 PushEvent `34340123747`（13:59:36Z、BJT 21:59:36）绑定 [9adbb85 README](https://raw.githubusercontent.com/OpenTexture/Paint3D/9adbb85e3b4eab0793fd75f30c4a77a8623a1e87/README.md)。该版早有 depth-aware 跨视角投影融合、两种 UV diffusion 和去烘焙光照的目标、示例图；论文链接仍空。只问当窗 v1 是否新增有限的比较证据：T1 文本到纹理的 FID/KID 和 60 网格/30 人的纹理质量/提示忠实，不等重光照物理真值；图像提示是另一测试。不能重计同核心。另，#281 早期题名已证公开：[12-15 13Z](https://data.gharchive.org/2023-12-15-13.json.gz) `34200615874` 绑定上述 8b18aee，只能证明占位。

**#276 [HD-Painter v1](https://arxiv.org/html/2312.14091v1#S4)**：GitHub 12-19 建仓，`6accdc8` 作者日期 12-21 19:26:04Z（已进本 BJT 窗）；[固定 README](https://raw.githubusercontent.com/Picsart-AI-Research/HD-Painter/6accdc8943da194e27ba21ecf0de00b297565659/README.md) 已写 PAIntA/RASG、2K 超分、方法图和“Code will be released soon”。[12-19 20Z](https://data.gharchive.org/2023-12-19-20.json.gz) 与 [12-21 19Z](https://data.gharchive.org/2023-12-21-19.json.gz) 两个真实解析小时均未见该仓公共事件，不把有限阴性或 Git 时钟当最早公开证明。v1 T2 在 Stable Inpainting 的对照里，RASG 单用的 Acc 62.0 高于组合 61.4，而组合 CLIP 26.34 高于单用 25.85；正向候审只取提示/区域保持不同角色及后接 2K 超分，不能合质量分数、估速度或认作同期代码已公开。

HD-Painter 的 [12-22 06Z 公共记录](https://data.gharchive.org/2023-12-22-6.json.gz) 实筛：PushEvent `34356673987` 在 06:26:16Z 上 main，head `65e634c68c74b058d28d39a53713c82a7086eb5b`，06:32:19Z 有 WatchEvent。只证本窗的公共交付，README 与 v1 同家族，不双计，不倒填代码首发。

## TinySAM 公开时钟交叉核对

定点补读 #183，不改变 arXiv New 的 BJT 2023-12-22 公告日。独立[确版回执](CALIBRATION_SEARCH_SEGMENTATION.md)对内容有效：§4.4/T2 在单 V100、COCO val2017 最小 ID 的 100 张图，同 TinySAM 默认网格/两阶段网格为 1.7790/0.9303s，表值 .6137/.6061；不能称无损或拼接 ViTDet 框条件的 AP。不将研究内容核验代作站外日期证明。

- GitHub [初始提交](https://api.github.com/repos/xinghaochen/TinySAM/commits/1147033a64412f50427f98f2c6e44c4f9ba97893)窗前只加 LICENSE。窗前的 [9ce0554 确版 README](https://raw.githubusercontent.com/xinghaochen/TinySAM/9ce0554a34615e3216e6f554c54b4b7d5c9babab/README.md)已描述分层全图和蒸馏/量化，空论文链接，自述 12-18；窗内 [caa1802 确版](https://raw.githubusercontent.com/xinghaochen/TinySAM/caa1802afe9aea791fcff5fff4f5853dae8a0b32/README.md)填真实论文链接但未改自述日期；[现行作者 README](https://github.com/xinghaochen/TinySAM)改记代码和预训练发布 12-22。前两提交字段为 12-21 12:29:25Z、12-22 01:21:37Z，不能当公开 push。
- [MindSpore README 路径历史](https://gitee.com/api/v5/repos/mindspore/models/commits?path=research%2Fcv%2FTinySAM%2FREADME.md&until=2023-12-22T16%3A00%3A00Z&per_page=10)给 623d412d，作者和 committer 均为 12-21 11:36:44 +08。[提交详情](https://gitee.com/api/v5/repos/mindspore/models/commits/623d412d57849b8cd15956e11dce61b0df6c120f)列 README、图、demo 与实现；[确版 README JSON](https://gitee.com/api/v5/repos/mindspore/models/contents/research/cv/TinySAM/README.md?ref=623d412d57849b8cd15956e11dce61b0df6c120f)解码后同样明示分层分割、蒸馏和量化。commit/pulls 返回 Commit not found，不作为 PR 不存在的证明。
- [作者 HF 工件史](https://huggingface.co/api/models/xinghaochen/tinysam/commits/main)初始 12-22 13:07:56Z，文件上传 15:05:31Z，均落窗，只证明该工件历程，不能抹去更早路径。
- [独立公开时钟回执](TINYSAM_PUBLIC_CLOCK.md)通过 [PR #5305 真实合入](https://gitee.com/api/v5/repos/mindspore/models/pulls/5305)绑定唯一确版 623d412d，BJT 12-21 20:04:24 已公开同核心。作者另解码实看该提交的[原图 JSON](https://gitee.com/api/v5/repos/mindspore/models/contents/research/cv/TinySAM/fig/tinysam.png?ref=623d412d57849b8cd15956e11dce61b0df6c120f)：799×290，SHA-256 `9e7cd49e799a925ea42f8aa4307f32a4cec4af6b9f29ab8ecad1d617600553a7`；图已明确 Everything Mode 1.78s→0.93s 与同结构路线（且已列 COCO/LVIS 成组对照）。T2 提供 100 图、V100 与 mIoU 小幅退步等原图未给的边界；它澄清“几乎无降”不是“无损”，但并非发明新加速或跨越原证据中具体的质量门槛。只留版本对照于本记录，不重计同核心，也不把早图倒读成 T2 全同或当可复现口径。

