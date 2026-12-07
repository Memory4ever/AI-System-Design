# 2026-08-21 日报：08-20 自然日补查记录

执行：2026-11-21，北京时间约 20:02–20:17。工作窗口为 `[2026-08-20 00:00, 2026-08-21 00:00)`（北京时间）；本日日报原滚动窗不参与新增候选筛选。[冻结原稿](./baseline-before-supplement-20261121.md)在改动前存字节相同副本；原 20 条候选与原 §4 保留。相邻 08-20 只取原稿 21 条精确 arXiv v1 身份核重复，不复用其分值、判断或归属。

## 发现入口与停止点

- 先以当日 arXiv 主题查询获取候选题目，避免将一个分类或一个编号区间变成逐项任务。官方 Atom API 探针 `ti:inference AND submittedDate:[202608181600 TO 202608191600]` 返回 HTTP 429；公开 advanced search 的摘要/提交日表单未得到可解析结果。改用 [DataCite DOI 搜索](https://api.datacite.org/dois)做主题发现（不是论文署名与发表状态的裁决机构），再回 arXiv 主页做一次语义筛选。通用查询为 `registered:[2026-08-19T16:00:00Z TO 2026-08-20T15:59:59Z] AND (titles.title:"词1" OR ...)`，`client-id=arxiv.content`，每组 `page[size]=70`（补词组 75），`meta.totalPages=1` 后停止。以下是实际原始命中（各组有交叉，不合计成日级论文数）。

| 主题组 | 实际题目词（OR） | 第 1 页原始命中 |
| --- | --- | ---: |
| 推理与硬件 | KV cache；key-value cache；LLM serving；language model inference；speculative decoding；memory bandwidth；mixture of experts；prefill；GPU kernels；inference scheduling；GPU inference；serving large language | 3 |
| 训练 | post-training；language model training；distillation；pretraining；reinforcement learning；policy optimization；distributed training；gradient accumulation；data mixture；test-time scaling | 24 |
| 架构 | long context；language model architecture；linear attention；sparse attention；Transformer；language model optimization；reasoning models；instruction tuning；MoE；neural scaling | 9 |
| 多模态 | multimodal language models；vision-language model；world model；vision language action；diffusion transformers；video generation；autoregressive image；flow matching；embodied policy；action chunking；diffusion language | 9 |
| Agent / 评价 | language agents；LLM agents；tool calling；tool use；agent memory；computer use；evaluation harness；retrieval augmented；agentic；model benchmark；language model evaluation | 13 |
| 部署平台 | observability；inference runtime；model routing；inference gateway；GPU scheduling；evaluation protocol；model registry；LLM inference；tensor parallelism；checkpointing；GPU resource；LLM deployment | 2 |
| Agent 同义词 | long-horizon；tool-using；workflow；agent reliability；RAG；computer-use；harness；agent benchmark；agents；memory consolidation；agent routing；LLM-as-a-judge | 27 |
| 架构/多模态同义词 | vision-language-action；VLA policies；visual autoregressive；robot policy；action-conditioned；KV；FlashAttention；Mamba；context window；expert routing；diffusion | 13 |
| 系统同义词 | parallelism；GPU memory；prefill；runtime；serving systems；speculation；scheduling；quantization；kernel；reproducible inference | 9 |

- 官方 [arXiv 月度分类页](https://arxiv.org/list/cs.LG/2026-08?skip=1360&show=50)补看主题标题，按 `(skip, show)` 记录实际月页：cs.CL (875,100)、cs.LG (1260,100)/(1360,50)、cs.DC (124,50)、cs.AI (1390,100)、cs.CV (1540,100)/(1640,100)、cs.RO (525,100)、cs.AR (70,50)、cs.PL (24,25)/(36,50)、cs.OS (6,25)、cs.PF (18,50)、cs.IR (150,50)、cs.MA (58,50)。用旧公告 ID 段 `2608.18078–2608.19197` 仅缩小月页上的标题浏览，不赋日、不是全文审阅的队列，也不把带跨列的非连续月页当完整日公告。先按主题挑阅读题摘，再按实际贡献语义决定准入。该补看发现了 19168、18448、18399 与 18669 等，停止于已列页。DataCite 检索可能漏索引/迟登记；分类页有限，不宣称全学科召回。没有扫描周频源。
- 机构入口见日报 §2。OpenAI 原 RSS 有 1,421 个条目到 2015 年，但只读取和决策北京时间窗口的三个命中，按同 slug 回官方正文；Anthropic 原页面嵌入的 August `publishedOn` 可见 08-10（science）、08-12（economics）、08-26（societal impacts）、08-31（safeguards）。Google DeepMind 新闻及 Research Blog 日期在 08-17～08-21 处定点；Google 论文只查当日主线关键词，不通过主页无结果判全站为零。Qwen 以迁移后的官方模型发布记录给出 08-19/08-24 相邻边界，HF repo `createdAt` 不作为正文首次公开。Moonshot 平台 Blog 最前日期在 2025，另外核官方 K3 发布与 Kimi Code 日期条目，不用旧镜像填当日。Seed publications 第 1 页到 08-06 为止（可见条目跨过 08-20）。中文 ERNIE Research 的技术目录到 2026-05-09→2026-11-05 的可见区段，Repo release 补核；MiMo 仅窄查公开 Research/项目卡与官方组织的主题线索，无单独历史分页依据；MiniMax 以官方发布日期将 Music 3.0 和财报夹在本窗两侧。腾讯混元动态 Research 已按明确平台停止执行，不做探测或复访。

## 日期证据

对 arXiv 正式入选项逐一读 `https://arxiv.org/abs/2608.<尾号>v1` 底部唯一 v1 history，并核 `https://api.datacite.org/dois/10.48550/arXiv.2608.<尾号>`。下表的 DOI 均为相同 ID、`findable`、`arxiv.content`；只使用 `registered` 作上界。根据 [arXiv 公告规则及发号说明](https://info.arxiv.org/help/availability.html)及 [DataCite 对 created/registered 的定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)，2026-08-19 14:00 EDT 截止对应 18:00Z；表中 18 项均在上一截止后与本截止前，最早可能公告为 08-19 20:00 EDT，即 08-20 00:00Z / 北京 08:00；所有上界均在北京时间 08-20。此为窗口内公告日推断，不是实际公布时刻、任意更早渠道确证或 DOI 登记在 arXiv 页面展示的时间。

| arXiv exact v1 | v1 提交原值（UTC） | DataCite registered 原值 |
| --- | --- | --- |
| 2608.18271v1 | Tue, 18 Aug 2026 19:42:16 UTC | 2026-08-20T01:50:34.000Z |
| 2608.18324v1 | Tue, 18 Aug 2026 21:16:43 UTC | 2026-08-20T01:51:46.000Z |
| 2608.18389v1 | Tue, 18 Aug 2026 23:46:11 UTC | 2026-08-20T01:53:14.000Z |
| 2608.18399v1 | Wed, 19 Aug 2026 00:10:38 UTC | 2026-08-20T01:53:27.000Z |
| 2608.18410v1 | Wed, 19 Aug 2026 00:38:23 UTC | 2026-08-20T01:53:42.000Z |
| 2608.18448v1 | Wed, 19 Aug 2026 02:23:50 UTC | 2026-08-20T01:54:33.000Z |
| 2608.18489v1 | Wed, 19 Aug 2026 03:28:11 UTC | 2026-08-20T01:55:29.000Z |
| 2608.18524v1 | Wed, 19 Aug 2026 04:19:21 UTC | 2026-08-20T01:56:16.000Z |
| 2608.18578v1 | Wed, 19 Aug 2026 06:17:13 UTC | 2026-08-20T01:57:31.000Z |
| 2608.18607v1 | Wed, 19 Aug 2026 06:53:14 UTC | 2026-08-20T01:58:10.000Z |
| 2608.18669v1 | Wed, 19 Aug 2026 08:21:28 UTC | 2026-08-20T01:59:33.000Z |
| 2608.18746v1 | Wed, 19 Aug 2026 09:56:39 UTC | 2026-08-20T02:01:27.000Z |
| 2608.18852v1 | Wed, 19 Aug 2026 12:24:03 UTC | 2026-08-20T02:04:22.000Z |
| 2608.19066v1 | Wed, 19 Aug 2026 16:08:10 UTC | 2026-08-20T02:10:37.000Z |
| 2608.19072v1 | Wed, 19 Aug 2026 16:17:39 UTC | 2026-08-20T02:10:48.000Z |
| 2608.19098v1 | Wed, 19 Aug 2026 16:50:39 UTC | 2026-08-20T02:11:33.000Z |
| 2608.19168v1 | Wed, 19 Aug 2026 17:46:08 UTC | 2026-08-20T02:13:12.000Z |
| 2608.19181v1 | Wed, 19 Aug 2026 17:54:58 UTC | 2026-08-20T02:13:30.000Z |

具名日期反例：

- `2608.18183v1` : `Tue, 18 Aug 2026 07:16:48 UTC`；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2608.18183) `registered=2026-08-20T01:48:34.000Z`、`created=2026-08-20T01:48:33.000Z`。最早可公 08-19 00:00Z，北京 08-19 08:00，不是 08-20。Search/RSS mirror 的 08-20 只是线索；无原作者当日直接公告或官方该篇日公告，保留。
- `2608.18149v1` : `Tue, 11 Aug 2026 03:27:42 UTC`；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2608.18149) `registered=2026-08-20T01:47:48.000Z`、`created=2026-08-20T01:47:47.000Z`。可能最早日更早，作者[出版列表](https://chenxuniu.github.io/publications/)没有绑定该版本的自然日公开时间；不得按登记日猜归属。
- `2608.18234v1` 的注册日落在窗内，但[作者 GigaBrain-WBC-0.5 正文项目页](https://shepherd1226.github.io/gigabrain-wbc-0.5/)给同材料 `datePublished: 2026-08-18`；不是没有更早原始信号的情况。项目页日期级元数据不造时分，不把这个家族当 08-20 首公开。日期信号不作为稿件在早日的逐字历史。
- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)同一篇 `offering-zero-data-retention-for-frontier-models` 的 `pubDate=Wed, 19 Aug 2026 19:00:00 GMT`，换算落 08-20；文章当地日期保留。Intelligence Age（08-20 07:00Z）为政策/杂志导语、Stampli（08-20 00:00Z）为单项目使用案例，读核心后排除。标为 08-20 的 [内部模型事件](https://openai.com/safety-alignment/misalignment-reports/)首公开标注 11-04，不从 incident date 归入。
- Meta 正文明确 `August 20, 2026`；HTML 同 slug `article:published_time=2026-08-20T00:00:00.000Z` 只作日期旁证。方法 PDF 由同份正文直接链接；[08-05 上线公告](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2)不重复计。
- [llama.cpp b10524](https://github.com/ggml-org/llama.cpp/releases/tag/b10524) release 标记 `datetime=2026-08-20T03:40:19Z`，不是提交钟；`b10505` release `datetime=2026-08-20T02:36:34Z`，同日但 [#27346](https://github.com/ggml-org/llama.cpp/pull/27346/files)只影响 opt-in 的模型列表发现：按解析到的 HF 本地模型路径隐藏纯 cache 项，presets 自身不合并，未触及参数/权重身份、route 可达性或缓存内容。按普通兼容配置版本事实保留，不冒充通用 registry 机制。第三方带版本 `0.2.0` 未获精确官方 tag 且索引指到 08-21，不作为来源。
- [OpenRouter Ox Alpha](https://openrouter.ai/stealth/ox-alpha)明确写 08-20 预览及后续回填身份；[Z.ai 官方](https://docs.z.ai/release-notes/new-released)写 08-26 才以 GLM-5.3-Flash 名义发布并交代架构。前一个事件是匿名能力/服务条目，不据后刊结构倒填。已读页面不把服务公开等同于首公开技术正文。DeepSeek API Vision-Exp 是 08-21 官方发布日，亦非本窗。

## 代表性语义处置及修订

- 与相邻 08-20 原稿相同的 exact 事件仅去重，例如 `2608.18098v1`、`2608.18261v1`、`2608.18307v1`、`2608.18398v1`、`2608.18484v1`、`2608.18656v1`、`2608.18682v1`、`2608.18931v1`、`2608.19013v1`、`2608.19147v1`；其余原 21 条未迁移。重复的 security 条目未重新打开攻法、复现或扩大搜索。
- `2608.18312`、`2608.18508` 等科学工作流/计算化学是暂缓范围；`2608.18133` 的 power transformer 是故障预测设备，不是神经网络架构机制；`2608.18952` 的推荐知识蒸馏只检索到领域特定评价，不自动移作 LLM memory。
- `2608.18710` CamWorldQA：完整题摘提供摄像机控制生成视频的人类分数与拟合分数，在已采生成领域比较 VQA 评分器；未检验动作影响、目标相机路径的独立一致性控制或改变 world-state 选择。与已纳 18746 的真实候选排序是不同论题；不按 benchmark 名称入选。
- `2608.18280` 训练一个 issue difficulty 分类，在静态特征中包含任务修补后才知道的 patch fragmentation；AUC 不能直接转成事前路由有效性，未额外提供 prospective 验收。 `2608.18933` 主要在可测代码覆盖上自造 repo 问题再抽 skill，摘要没有可分离的索引/状态可信门或行为转移的普遍证据。 `2608.18884` 用模型自己返回的停止令牌，受测 clean BBH 无可靠正确率提升，未将末态外部决策或预算控制与已知生成—自省循环区分；只保定点线索。 `2608.18810` 小任务的备选 optimizer 短试与验证回选不提供模型训练规模上的共享优化器状态或稳定性证据；一般 hyperparameter 筛选不自动入选。
- `2608.18592` 在 Transformer 与 Mamba 的 full-block Jacobian 谱观察到相邻的慢模态指数；测得的经验谱不等价于两者可替换或真实 task memory horizon，当前题摘仅保相似统计形态线索。 `2608.18734` 展示输入变成时变点云的表示与新动作集合；原对照跨 RGB/点云和数据人口，当前不能隔离该表示变更，未把宣传的跨厂模型优势归为一般视觉机制。 `2608.19085` 的 driving workload 用预测 latent 打分候选，标题与 18746 相邻但证据为训练组件结合与固定 driving 基准，不是同候选的真实尺度保序验证，仅保分场景线索。
- `2608.18324` v2 的明确 prospective 重复把 v1 的选择因果限制到初始固定种子：同一组八个训练种子所见 VAL vs model-self 有两正一负，主体 self-24 仍每臂优于 base；不开展窗外全文/另计候选。 `2608.19072` v2 新中途 human trigger 不倒填 v1； `2608.18389` v2 新语言设计不倒填； `2608.19168`（摘要 metadata）与 `2608.18578`（署名）官方注为格式，不据版本号新增事件。 `2608.18669` 当前摘要范围有措辞调整，本文采用 08-20 exact-v1 的已见方法、两个 backbone 及失败域。 `2608.18607` 采用 v1，之后的版本与 code 不回填当日。未见入选 exact-v1 撤回标记。
- 独立准入校准：`/root` 分批核对 18271/19098/18410/19072、18746/18852/18578/18389/18324、随后 19168/18448/18399，以及 Meta、OpenAI 和 b10524 的日期和代表排除。Ch25 针对 18746 单段/章尾完成 PRE→保存→独立写后校准，原任务 Book 变化仅此一处（其审批未授日报终审）。
