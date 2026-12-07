# 2024-12-26 Daily｜来源与窗口证据

唯一窗口为北京时间 `2024-12-25`，执行于 `2026-12-02` 北京时间晚上。[正文 §2](../../26/README.md#2-来源覆盖)保留逐源覆盖及限制。每周来源不扫；历史界面未恢复、指定单项暂停与主题明确排除分开处理。

## 日期、覆盖与停止位置

- [arXiv cs 日榜原页](https://web.archive.org/web/20241225023302id_/https://arxiv.org/list/cs/new)的原始 HTTP 日期为 `Wed, 25 Dec 2024 02:33:03 GMT`，回放时间 `02:33:02 GMT`；原页标题 `Showing new listings for Wednesday, 25 December 2024`，不是抓取当天当前榜。按[2024 时段规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)的 EST 周二 20:00 批次，对应北京周三上午；[年末停发公告](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)停的是美东 12-25/26 两晚，不能向前抹掉本批。`02:33Z` 只是原榜当日已存在的上界，不是逐篇发布精确分钟。
- 原榜单页 `show≤2000`，New `347/347`、Cross `73/73`、Replacement `250/250`，页中锚 `item0 / item348 / item421`，结束于 Replacement 尾部，无下一页。按 arXiv ID 去重，从 `cs.CL/LG/AI/DC` 按 language model、Transformer、pre/post-training、reasoning、RAG、batching、token budget、prefill/decode/verify、quantization、kernel、KV/parameter migration、agent/workflow；在 `CV/RO` 补 multimodal、vision–language、VLA、world model、video/audio、codec/diffusion；在 `AR/PL/OS/PF` 补 accelerator/tiling/GEMM/资源/运行时，在 `IR/MA` 补检索、记忆、协作和评测同义词。以同一日榜相关标题弥补拼写/缩写变化，再按题摘语义筛选；不是固定命中正则或全分类逐项队列。对保留项定位精确 v1 HTML、核心对照和关键限制，以原始作者版本支撑，不拿推荐日期、会期或之后的修订页面作为本窗首公开凭证。
- [Qwen RSS](https://qwenlm.github.io/blog/index.xml)的 QVQ 项 `pubDate=Wed, 25 Dec 2024 00:00:03 +0800`，原 [Blog](https://qwenlm.github.io/blog/qvq-72b-preview/)与其模型卡合并为同一预览。前项 QwQ 为 11-28，下一项 process supervision 为 2025-01-14。原文和模型卡分别支持作者结果、实现入口与局限；卡片继承的 Qwen2-VL 引用不是这次预览的独立技术报告。
- Seed 英文接口使用 `x-tt-locale: US`，`article_type=1/2&publish_year=2024&count=20&page_token=0&order_desc=true`。当前两栏返回 19 / 2、各降序首项 12-19 / 12-12，无本窗后一页可能；独立作者 arXiv 批次不因机构目录年份漏载而排除。DeepMind 网站把 SpeechSSM 的 [ICML 出版条目](https://deepmind.google/research/publications/126936/)标为 2025-07-13；本窗 v1 身份/日期来自 arXiv 原榜，与[作者项目页](https://google.github.io/tacotron/publications/speechssm/)归并。
- Anthropic 12-26 原始新闻回放返回 HTTP 200，边界可见 Alignment Faking 的 `publishedOn=2024-12-18T14:16:00.000Z`；没有把回放日期当发布日。MoonshotAI、MiniMax-AI 的 `created:2024-12-24..2024-12-25` 仓库过滤各返回 `total_count=0`，只用于定点查漏；不能单凭建仓计数推断当时技术目录。
- [智谱模型仓库历史](https://huggingface.co/zai-org/cogagent-9b-20241220/commits/main)的 `publish` `4437983` 与 `finish` `0de2cad` 可见性未知，[网站公告](https://www.zhipuai.cn/zh/news/76)是 12-30。没有把 `20241220` 字串、Git 对象创建及当前公开等同窗口当时发布。MiniMax 现代博客与 Agent 技术档未复原 12-25 的出处；这两源只在恢复相应原件后重开。暂停源和精确暂停事件未另寻入口。

## 准入边界与代表性排除

- [2412.17836](https://arxiv.org/html/2412.17836v1)：通过 BERT/GPT stitching 预测尚未生成的段落类，§4–5 的改进锚在 LASI/noise 任务；没有新的一般架构口或跨任务稳定性反证。[2412.17837](https://arxiv.org/abs/2412.17837v1)为埃塞俄比亚多语言多标签情绪识别数据及模型对比，不由低资源数据空缺推出新的评价机制。[2412.17964](https://arxiv.org/abs/2412.17964v1)把现有 SQL、RAG 和路由组合做合同问答，未披露新的执行语义或失败对照；与对具体 state/control 边界执行检验的 AutoDroid-V2 不同。
- [2412.17846](https://arxiv.org/html/2412.17846v1)用训练真值提示影响教师示范，再做 LoRA 蒸馏；比较集中在同一 GSM8K 数据/模型组合，没有控制示范答案正确性、长度与训练预算来支持超出局部提示选择的机制。与 CoLoR 的任务结果进入 preference 目标、或 Mulberry 对树搜索和反思轨迹的独立对照不等同。[2412.17963](https://arxiv.org/html/2412.17963v1)在受限关系推理任务用文本抽图、选路径及 LLM 推理；未提出新路径/索引合同，区分 GeAR 用 query 条件三元组把段落召回与外部图节点和回链决策接起来的检索接口。
- [2412.18051](https://arxiv.org/html/2412.18051v1)：两个商用模型在三个歧义 QA 变体做提示和引用打分；数字依赖答案集合和定位规则，不能作为引用生成因果依赖结论，表中大幅变化本身不建立可迁移的设计条件。[2412.18072](https://arxiv.org/html/2412.18072v1)组合检索工具、多个生成方案和性能度量路由，测小批视觉方案组装；不把 committee 投票或选指标宣为通用资源可行性/质量批准。[2412.18293](https://arxiv.org/abs/2412.18293v1)提供 Minecraft 训练开发包及模块组合，未给新的状态责任或跨环境约束变化。领域推荐、医疗/分子应用及攻防材料不进入本窗知识采用；不是因主题词相似而阅尽这些条目。
- 前日归属仅用于去重。诸如 [RoboVLMs v1](https://arxiv.org/abs/2412.14058v1) 和 [YuLan-Mini v1](https://arxiv.org/abs/2412.17743v1) 已分别见 [12-20](../../20/README.md#3-候选与判断)和 [12-25](../../25/README.md#3-候选与判断)；Replacement 另核具体版本差异而不是再记为新论文。必要的技术根稿、日期或来源目录缺口只在正文 §5 统一管理。

## 本窗 Replacement 的版差抽核

当日档案链接未固定版本，另结合 [arXiv 公告截点](https://info.arxiv.org/help/availability.html)及官方 Submission History 定位该批处理的版本，不用当前页最新版。现有 arXiv 31 个候选论文家族的当前摘要页均取得 HTTP 200，定点查看公开注释和摘要内是否有撤回/纠错信号，不用当前版实验替代固定历史版本。材料编号的存在不证明本窗实质变化。

- 纳入 [SageAttention v3](https://arxiv.org/html/2410.02367v3)：v2→v3 Appendix A 新增量化格式/平滑的直接误差对照与 RTX 3090 工作点；[YuLan-Mini v2](https://arxiv.org/html/2412.17743v2)：v1→v2 明确 μP 试验的 0.05B 迁移起点和训练配置，不以 0.2B 代入；[XRAG v2](https://arxiv.org/html/2412.15529v2)：v1→v2 明确条件分母及噪声干预人口。三项只审新增的机制/评价条件，不复评分旧家族。
- 不重列 [RoboVLMs v3](https://arxiv.org/html/2412.14058v3)：相对 v2 的受影响正文主要是连续动作比较对象引文/分类表述；§II 的 backbone、action-head 与跨本体实验没有因这次 v3 重新验收的结论。[EIT v2](https://arxiv.org/html/2412.16964v2)的 §6.1 领先结果段把原有文字拼接，ERP/ERS、表内结果无新版独立证据。[2412.14368v2](https://arxiv.org/html/2412.14368v2)更新推理与记忆的背景引文，保留原任务与对照。[TableRAG v2](https://arxiv.org/html/2410.04739v2)核 schema/cell retrieval、表的引用重编号及 checklist；现存 v2 未为本窗新增可单立的检索或评分改变，NeurIPS 收录不是首公开，12-26 以后提交的 v3 非本次版差。
