# 2024-07-13 Daily 原始入口、边界与处置

- 公告窗口：北京时间 2024-07-12。执行：2026-12-03 01:06 起（+08:00）。仅本日 Daily。
- [2024-07-12 arXiv CS 当日原榜](https://web.archive.org/web/20240712015921id_/https://arxiv.org/list/cs/new)，CDX digest `FA2ALHVCMQ5U2R3J47MGE3YKMOVCVXWM`；取得的 HTML SHA-256 `dfa936d14cc2cf3f94d8055ba9c3ab0260c0cd53d187e2dadb151c7cdcd30adb`。榜头分别是 374/374 New、41/41 Cross、294/294 Replacement。快照抓取 `01:59:21 UTC` 属窗口，但不是逐篇公开时刻。用 New/Cross 的非重复 ID 指向是否首次公开，用 Replacement 所属公告指向特定修订；历史精确版本与当前公开页都核对。
- 结果在[报告](../../13/README.md) §2–4；原件用稳定链接重查。期刊/会议收录、论文首次公开和制品发布分别定性；不从 Weekly、Catchup、提交日或搜索索引反推报告窗口。

## 主题与停止点

注册表分类仅用于读本日主线相关标题。依照栏目定位题摘，不以词串作入选判据。以下同类搜索之间不累计同一 ID，阅读完整摘要后才判断贡献；有实质疑问的定点读方法、评价和版本差分。

| 本日分类切片 | 实际发现与补检范围 |
| --- | --- |
| cs.CL、cs.LG、cs.AI | LM / language model / LLM，instruction tuning、preference/β、optimizer、precondition、reasoning、in-/long-context、synthetic/dedup、contamination、tokenizer/grammar、benchmark/reliability 等同义表达；另看新命名的 Adalayer、HDT、KVMerger 与 MATHCHECK。 |
| cs.DC、cs.AR、cs.PL、cs.OS、cs.PF | kernel、GPU、accelerator、distributed training、communication、serving、scheduling、quantization、speculation、memory bandwidth 等表达；把普通调度、云监控与特定模型/系统执行分开。定点核对 FlashAttention-3、Flex-TPU 并读 WGMMA/TMA、precision 与 shape 口径。 |
| cs.CV、cs.RO | vision-language、multimodal、diffusion、VLA、embodied、world/state、imitation、motion 与 real-time；不把医学图像或一般场景改善当 foundation/系统机制。 |
| cs.IR、cs.MA | retrieval augmented、RAG、query、embedding similarity、tool use、agent planning、state orchestration；不全扫传统推荐、普通信息检索与博弈。 |

停止点是原榜三栏目末尾的这些相关主题和有明确信号的当前事件页；未逐项关闭全 CS 目录。New/Cross 共享论文 ID 只留一份。Replacement 中只要旧题同核心不改变结论，就不因 version bump 重新准入。

## 独立日期与家族核验

- FlashAttention-3：当日 New 的 [2407.08608v1](https://arxiv.org/html/2407.08608v1)。[GitHub 提交](https://github.com/Dao-AILab/flash-attention/commit/7f67966cc742029c0a93755a20c583667836f9d5) 的作者/提交者时间都是 `2024-07-11T16:53:36Z`，标注初始代码 release；提交时间本身不是公开时间。合作方作者 [NVIDIA 联合公告](https://developer.nvidia.com/blog/next-generation-of-flashattention/) 的 `datePublished=2024-07-11T17:46:06+00:00`（北京 07-12 01:46）链接可用实现/论文，[PyTorch 同作者公告](https://pytorch.org/blog/flashattention-3/) HTML 的 `article:published_time=2024-07-11T23:22:00+00:00` 与 JSON-LD `2024-07-11T23:22:00-07:00` 原件不一致，但两者都落北京 07-12；不选择其中任一作为精确时刻。可确认本窗公告与 artifact，不能把 Git 历史代替公开证据。[Tri Dao 作者页](https://tridao.me/blog/2024/flash3/) 与 [Together 联合作者页](https://www.together.ai/blog/flashattention-3) 显示本地/未说明时区的 07-11，隔离潜在更早技术披露；不以多家报道重复计数。
- [Lynx/HaluBench](https://www.patronus.ai/research/lynx-hallucination-detection-model)：由 Patronus 供稿的[发布声明](https://www.prnewswire.com/news-releases/patronus-ai-launches-lynx-state-of-the-art-open-source-hallucination-detection-model-302194659.html)标出 2024-07-11 09:00 ET（北京时间 07-11 21:00），明确当时已有模型/bench。本窗 arXiv [v1](https://arxiv.org/html/2407.08488v1)只处理性质不同的方法/构造/训练与可核对实验正文，不把前日制品或新闻结果再记一次。
- Infinite Motion：[GitHub Pages 早期部署列表](https://api.github.com/repos/shuochengzhai/Infinite-motion.github.io/deployments?environment=github-pages) 显示 `2024-07-11T08:01:00Z` 至当日多次 deployment；[早期同 SHA 原件](https://github.com/shuochengzhai/Infinite-motion.github.io/blob/fcb21caa3d0d17196c069e3f6fc46381ccc687df/index.html#L119) 含摘要、两阶段概述与空 Paper/arXiv 链接，旧状态仅保留 inactive。无法证明早期准确公网首达或同正文；单列本日 [v1](https://arxiv.org/html/2407.08443v1) 的方法/比较，无重复计分。
- [llm.c 讨论 #677](https://github.com/karpathy/llm.c/discussions/677) 原作者首帖的 `datetime=2024-07-11T16:29:28Z` 为北京 07-12 00:29；区分 1.56B 原运行与更早 124M 工作，也分开报告中的理论多机扩展、作者实际训练和没有跑过的对照。
- [RoLoRA](https://arxiv.org/abs/2407.08044)、[Q-GaLore](https://arxiv.org/abs/2407.08296) 等当前摘要页日期是 submission history，不用当地 UTC 页日期替代当日榜头。[Speculative RAG](https://arxiv.org/abs/2407.08223) 的 [Google Research 博文](https://research.google/blog/speculative-rag-enhancing-retrieval-augmented-generation-through-drafting/) 为 2024-08-21，为同工作后发解释，今天不另记。
- [SEED-Story](https://arxiv.org/html/2407.08683v1) 名称不归属字节 Seed。作者署名 ARC Lab/PCG/HKUST 等而非 Hunyuan，v1 App. A 的语言底座是 LLaMA2-7B，§3 的图像生成端是 SDXL；[作者开源说明](https://github.com/TencentARC/SEED-Story#model-weights)所列 Llama/SDXL/Qwen 视觉编码器支持其可独立取证。不查混元入口或用此恢复混元研究。
- [COLM Automata](https://openreview.net/forum?id=BDBdblmyzY) 能核出版版本与同一论文身份；公共 API 定点访问遇 403，未用索引时间移动论文日期，v1 按可复查 arXiv 公告。当前论文页标出 camera-ready later version，后版编译对比不能移给 v1。暂停的 OpenReview 条目未打开。
- [OSDI](https://www.usenix.org/conference/osdi24/technical-sessions)、[ATC](https://www.usenix.org/conference/atc24/technical-sessions) 官方议程明确全文与 proceedings 自当地 07-10 起公开。核当地 07-11 下午 ML/breakout 及 07-12 标题和相关媒体入口：MAST、Quant-LLM、SuperBench、Conspirator、dLoRA、Parrot、USHER、Fairness in Serving LLMs、MonoNN 等。不把会场重讲、论文重链或未定首公开的媒体视为 07-12 新正文；本窗口没有可核实的独立额外技术 release。

## 每日机构边界

- [OpenAI RSS](https://openai.com/news/rss.xml)：取 2024-07 切片，pubDate 转 +08；本日空，07-10 到 07-17 的相邻事件均不移动归属。
- [Anthropic Research](https://www.anthropic.com/research)：日期限 07-10 至 07-13 的模型机制、对齐、Agent/可靠性定点官方域查询；[Circuits Updates](https://www.anthropic.com/research/circuits-updates-july-2024) 原页 `time=2024-07-31`，不是本日；未见当窗相关公开原件。
- [Google Research 07/2024](https://research.google/blog/2024/07/) 到月最后条的 Jul 9，标题日期序列为 9、16、18、18、22、25、26；[DeepMind Research](https://deepmind.google/research/) 与同日作者论文对照。Automata、Still-Moving、Speculative RAG 不作三份来源各自计数。
- [Meta Research](https://ai.meta.com/research/) 和 [当时段 AI Blog](https://ai.meta.com/blog/?page=9)：定点核模型研究/训练/内核与关联原件，Llama 3.1 的 Blog 日期是后段；FA3 为合作而非单独项目。Q-GaLore/RoLoRA 论文署名中的咨询角色不升级为机构单独发布。
- [Qwen RSS](https://qwenlm.github.io/blog/index.xml) 44 项中 2024-07 切片为空（不外推所有 channel），[Qwen2](https://qwenlm.github.io/blog/qwen2/) 官方为 06-07；[DeepSeek 更新](https://api-docs.deepseek.com/updates/) 记录跨 06-28、07-24、07-25，团队 [版本史](https://www.deepseek.com/en/news/deepseek-v2-5/)对应 V2-Chat-0628/Coder-V2-0724。
- [Moonshot changelog](https://platform.kimi.com/blog/posts/changelog) 历史自 07-01、07-10 到 07-31，在 [团队 GitHub](https://github.com/MoonshotAI) 定点查看研究链接。07-10 日缓存实践/降成本文章不归本窗。
- [智谱 Research](https://www.zhipuai.cn/zh/research) 与 [GLM-4 official](https://github.com/zai-org/GLM-4) News，后者维护的 06-18 技报为窗外；以 [Release Notes](https://docs.z.ai/release-notes/new-released) 定点对照窗口，未见待处理的技术正文。
- [ByteDance Seed public papers](https://seed.bytedance.com/en/public_papers) 官方 API 的 `article_type=1&publish_year=2024&count=20`，英文 token 0→20→40 的返回条目为 19/18/10，末页 `has_more=false`（服务端 total=52，与可见英语条目 47 有差，不据此认定覆盖所有语言内部记录）。同型 `article_type=2` blog 查 0→20，末页无后续。相邻 July 目录日期：IDA-VLM、LLaVA-NeXT-Interleave、Seed-ASR 标为 07-10；ByteCheckpoint 标为 07-29，实际公开仍跟精确公告。
- [百度千帆](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 年 7 月表：07-12 SDK 支持调用 ERNIE-4.0-Turbo-8K-Preview，更新获取批量预测任务列表的 `run_status` 参数。发布文字只有调用新增与能力描述，没有训练/推理机制、对照或模型首发技术卡可归本窗；[现行仓库](https://github.com/PaddlePaddle/ERNIE) 也不支持将后续 4.5 倒推。
- [小米 MiMo](https://github.com/XiaomiMiMo/MiMo) 公开项目历史始于 2025；[MiniMax 英语](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog) 定点核原站日期，并对 [官方 News 2024-08-31](https://www.minimax.io/news/3-billion-interactions)、[MiniMax-AI](https://github.com/MiniMax-AI) 当前可见材料做落窗区分；未从现行技术博客的日期缺失推出历史上绝无发布。
- SRC-TENCENT-HUNYUAN、指定 OpenReview 材料及 AI for Science 不恢复。其余按需源没有与本日已识别事项相关的触发；不额外轮询每周源或全站历史。

## 代表性排除、版本判别与复核样本

以下不是全集；按范围、已有机制、日期/修订、信号类型分层。读了题摘而明确不改变贡献的，不全做无意义的首次日期复核。安全相关材料只作边界与防御判断，不展开任何攻击、复现步骤或操作。

| 口径 | 材料/版本 | 结论及理由 |
| --- | --- | --- |
| 领域应用 | [2407.07913 CaseGPT](https://arxiv.org/abs/2407.07913)、[2407.08273 RB-SQL](https://arxiv.org/abs/2407.08273)、[2407.08563 Vox Populi](https://arxiv.org/abs/2407.08563) | 以现有 RAG/大模型服务法律案例、SQL 或民调；所报任务效果不能分离出一般检索或 Agent 执行的新假设。 |
| 主题相关但增量不足 | [2407.08176 FM Engineering](https://arxiv.org/abs/2407.08176)、[2407.08475 Public Fine-Tuning Datasets](https://arxiv.org/abs/2407.08475)、[2407.08388 Attribution of Confidence](https://arxiv.org/abs/2407.08388)、[2407.08516 Converging Paradigms](https://arxiv.org/abs/2407.08516) | 提出愿景/分类或归因哲学；未新增可执行模型/平台机制或能判出取舍的证据。 |
| 多模态/系统委托边界 | [2407.08473 Verilog benchmark](https://arxiv.org/abs/2407.08473)、[2407.08394 Diff-Tracker](https://arxiv.org/abs/2407.08394)、[2407.08476 VideoMamba](https://arxiv.org/abs/2407.08476)、[2407.08694 Cloud Atlas](https://arxiv.org/abs/2407.08694) | 第一个给电路生成应用增加图示输入；第二个复用 T2I 内部表示做跟踪；VideoMamba 的扫描和位置对照绑定动作分类、未形成生成/长状态系统新增限制；Cloud Atlas 是一般云故障定位，不是 AI 训练/服务的可观测性路径。 |
| 规则评测与综述反侧 | [2407.08029 Causal Reasoning Benchmarks Review](https://arxiv.org/abs/2407.08029)、[2407.08428 Human Video Generation Survey](https://arxiv.org/abs/2407.08428) | 有评估问题和分类，但无法定位到本窗新对照证据；不因为综述副标题否定真正可测的 RuleBench、MATHCHECK。 |
| 安全/可靠性边界 | [2407.08422 LLM App Stores](https://arxiv.org/abs/2407.08422)、[2407.08708 eyeballvul](https://arxiv.org/abs/2407.08708)、[2407.08707 Document VQA](https://arxiv.org/abs/2407.08707)、[2407.08441 Bias Robustness](https://arxiv.org/abs/2407.08441)、[2312.01648v3](https://arxiv.org/abs/2312.01648v3) | 只完成范围、发布身份和安全信号检查。无可在本窗独立使用的新防护验证或纠错链；不收操作性内容，不以其支持安全保证或攻击方案。字幕/标题或新版本不能当作安全性增量。 |
| 暂缓阶段 | 2407.08270 科学应用及同类领域稿 | 仅确认不是本项目本窗范围；未继续回溯或评价内容。 |
| 同一核心的样本 | `2405.14908v1→v2`、`2406.08702v2→v3`、`2406.18459v3→v4`、`2406.18664v2→v3`、`2407.00402v1→v2`、`2407.07565v1→v2`、`2407.07614v1→v2`、`2407.07788v1→v2` | 精确 HTML 对方法/主评估的版本对照，无改变当日目标的结果或机制变化；同长度不是唯一判据。 |
| 需仔细比较的轻改样本 | `2406.09403v1→v2`、`2406.14228v1→v2`、`2407.03978v1→v2`、`2407.04965v1→v2`、`2407.06581v1→v2`、`2407.06645v2→v3`、`2407.07796v1→v2`、`2407.07874v1→v2` | 核对主结论和相关图表，不因前言/排版变化重复记分。压缩安全 v2 的 §4 变动只在图注/描述，主要评价结论与 33 表标题未变；[已有首发表格](../../10/README.md#beyond-perplexity)保留。BlindTest v1 和 v2 的 Appendix 0.A.6 均有 Bunny、10K/20K/50K、距离切片与 EOS 反侧：这不是 v2 新正控，沿用[首发处置](../../11/README.md#vision-language-models-are-blind)。 |
| 论文重新编排、换会务版本 | `2401.01325v2→v3`、`2402.16075v3→v4`、`2403.11627v1→v2`、`2403.02178v1→v2` | 受限检视 SelfExtend 伸缩与 passkey、行为细化和 LoRA-Composer 的核心 ablation；没有可独立更改主张的当窗变化。Masked Thought v2 增加合并非数学域的 OOD 评估，不能用综合分支持统一迁移，只留窗内可用的结构性线索，不引入暂停的领域研究。 |
| 实质变化样本 | `2302.13939v5`、`2309.17074v2`、`2310.00927v2`、`2310.03716v2`、`2406.02061v3`、`2406.12822v2` | 按当日 Replacement + 精确 submission-history 取位，只审新增消融、数据/协议差分或设计反证；具体前版与对照见报告 §4。 |

本日未运行论文代码、没有复现实验，没有将局部指标改写成完整产品结论。独立 review 由报告 §6 维护。
