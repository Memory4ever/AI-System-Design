# 2024-04-17 Daily：来源与筛选记录

- 报告日：2024-04-17。独立材料窗：北京时间 2024-04-16（UTC 04-15 16:00 至 04-16 16:00，不含右端）。实际检查始于 2026-12-03 约 11:38 +08:00。继承的只有证据入口和原件，不继承其它报告的候选或评分。
- 不使用 arXiv Catchup，不扫描每周来源组，不进入暂停的腾讯混元、暂停的 OpenReview 条目或其等效入口；AI for Science 不纳入。

## 1. arXiv 公告入口与停止点

[arXiv CS 官方公告的存档原件](https://web.archive.org/web/20240416042920id_/https://arxiv.org/list/cs/new)于 `2024-04-16T04:29:20Z` 捕获，原件 SHA-256 `bde0deebf31b33e5a0ea6627c7c79c09c8f5e94a0e7406cc4eb34fe1cafe4fd4`。顶部 `Tue, 16 Apr 24` 的 New / Cross-lists / Replacements 三分组分别是 657 / 57 / 498 行，对应 [arXiv 当时的公告日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)的周一 20:00 EDT 批（北京时间周二）。筛选按此公开事件，不把 `submitted` 或捕获时刻改写成单篇发布时间。截于三个同日分组末，未翻无关分类；同 ID、不同分类只作一件材料判断。宽列表及相交分类条数不计为看过的题摘或贡献数。

使用 `board-rows.rb` 从同一页解析标题、分类、ID 和原摘要。筛选先与 CL/LG/DC/AI 及 CV/RO/AR/PL/OS/PF/IR/MA 相关主题相交，再以语义查漏，以下是实际使用的主题和同义入口，不把词命中设为准入条件：

| 主题 | 标题发现入口和有界补检 |
| --- | --- |
| 训练、模型及对齐 | `LLM / language model / GPT / foundation model / Transformer / preference / data / low-rank / long context / order / in-context`；复查 threshold、memory、loss、命名缩写及从已见修订的老 ID 定点查正文。 |
| 多模态、生成、VLA | `multimodal / vision-language / temporal / diffusion / image / audio / video / embodiment / policy / rollout / robotics`；把基础表示、输出控制、模型状态和纯垂直任务分开。 |
| 编译及分布式推理/训练平台 | `prefill / decode / speculative / GPU / kernel / quantization / pruning / sequence parallel / inference / communication / scheduling / deployment / straggler / compiler / cache / serving`；同时检查异名 CATS、LoongServe、Prepacking、LoRAP 和替代硬件。 |
| Agent、RAG 和评估 | `reflection / calibration / tool / agent / retrieval / reasoning / memory / evaluation / benchmark / table / query / grounding`；保留具名能力边界、数据依赖和失效测量，不按 Agent 字样扫所有应用。 |

判定顺序：New 直接证明该 arXiv 批次；Cross-list 是检索入口，不凭交叉分类重新赋首发；Replacement 仅从同日组按实质变化选具名家族，从精确版本比较变化的公式、对照、机制或边界。拟入选还查看当前 `abs` 页版本历史、comments 和已知更早公开线索；未用后来会议日期替代论文日期。

## 2. 机构每日入口与时间证据

| 来源 | 实际入口和停止位置 |
| --- | --- |
| OpenAI | [RSS](https://openai.com/news/rss.xml) `pubDate` 在北京时间 04-12～04-20 的邻接项为 Japan（04-14）和 Instruction Hierarchy（04-20）；RSS 不覆盖所有 API 机制。追 [官方 Changelog](https://developers.openai.com/api/docs/changelog) 四月的 Batch 条目，作者员工论坛首帖的[原始 JSON](https://community.openai.com/t/batch-api-is-now-available/718416.json)作者 `jeffsharris`、`created_at=2024-04-15T17:19:47.059Z`；转换到北京时间为 04-16。固定本窗是该发布，不把现在 endpoints/限制当成 2024 年。 |
| Anthropic | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news) Alignment 切片，再以官方域用 April 16, 2024 / research / Claude / model / Agent 截在 04-14～04-19 查漏；具名原件 [Measuring model persuasiveness](https://www.anthropic.com/research/measuring-model-persuasiveness) 是 04-09，[Mapping the mind](https://www.anthropic.com/research/mapping-mind-language-model) 是 05-21，均不作为本窗新贡献。当前列表不是历史完整档。 |
| Google AI | [Research Blog 四月档](https://research.google/blog/2024/04/) 读完八张卡，唯一 04-16 的 [minimum cut](https://research.google/blog/solving-the-minimum-cut-problem-for-undirected-graphs/) 讲通用无向图最小割，不对主线增加机制。DeepMind [春季第 9 页](https://deepmind.google/blog/page/9/) 读三月 SIMA 至五月 ICLR 邻段，月级四月卡回到原文为 04-19；[Publications](https://research.google/pubs/) 用 TransformerFAM、working memory、April 16, 2024 定点回到作者 arXiv v1，同论文只计一次。 |
| Meta AI | [官方 Blog 第 8 页](https://ai.meta.com/blog/?page=8) 04-15 Llama 2 应用案例至 04-18 Llama 3 卡间无居中项目；核日期和研究/产品界线，Megalodon 学术原稿按 arXiv 事件核，不以无博客卡排除。 |
| Qwen | [官方 Blog 第 8 页](https://qwenlm.github.io/blog/page/8/) 的 CodeQwen1.5 原始标签带 `2024-04-16 13:33:00 +0800`，中英原文同日。被发布的是 Qwen1.5 家族的 7B code 专门化 Base/Chat 发布事件；[Base API](https://huggingface.co/api/models/Qwen/CodeQwen1.5-7B)与[Chat API](https://huggingface.co/api/models/Qwen/CodeQwen1.5-7B-Chat)的仓库 `createdAt` 分别为 `2024-04-15T05:38:30.000Z` 和 `2024-04-15T07:17:06.000Z`，既不能把仓库建档当权重首公开，也不能把 04-16 Blog 当所有 artifact 同刻首公开。 |
| DeepSeek | [Research 首查](https://www.deepseek.com/)未提供这一历史日期档；用 Coder/VL/MoE、April 16 和确切年，查 [DeepSeek-VL Release](https://github.com/deepseek-ai/DeepSeek-VL#2-release)、[DeepSeek-V2 News](https://github.com/deepseek-ai/DeepSeek-V2#2-news)、[API 日志](https://api-docs.deepseek.com/updates/)；项目记录夹在 03-11～03-14 和 05-06，不能证明 04-16 无遗漏。 |
| Moonshot | [平台 Blog](https://platform.kimi.com/blog) 可见历史下沿为 05-29；[组织索引](https://github.com/MoonshotAI)及官方域查 Kimi / long context / Agent / 2024-04-16，不外推后来 K2 API 的时间与能力。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research) 没有恢复该日可证切片；同名定点 [GLM-4 项目更新](https://github.com/zai-org/GLM-4#project-updates) 与 [release notes](https://docs.z.ai/release-notes/new-released) 中 GLM-4-32B-0414 为 2025 年，而非 2024，GLM-4-9B 开源记录为 2024-06-05。 |
| ByteDance Seed | 交叉 [Research/Blog](https://seed.bytedance.com/en/research) 与 [Public Papers](https://seed.bytedance.com/en/public_papers) 的官方目录缓存：类型 1 offset 0/20/40 回 19/18/10、声明 total 52、末页 `has_more=false`；类型 2 offset 0/20/40 为 2/0/0、声明 total 31、offset 20 已结束。`ArticleMeta.PublishDate` 毫秒转北京时间后，04-12～04-20 可见 HQ-Edit ID 215（字段 `1713110400000`、04-15），同 arXiv ID 当日 New 批次处理身份核验；[Seedream 3.0](https://seed.bytedance.com/en/seedream3_0) 是 2025-04-16。返回条数和声明差，不把目录当应有零发布。 |
| 百度 ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)与 [ERNIE repo](https://github.com/PaddlePaddle/ERNIE)当前 ERNIE 4.5/ERNIEKit 段不覆盖这天；官方域同时检索 2024 / 4月16 / April 16 / 文心 / 训练推理架构。未获当日档，不以现有产品页证明零命中。 |
| 小米 MiMo | [官方 MiMo](https://github.com/XiaomiMiMo/MiMo) 与 [初代报告](https://arxiv.org/abs/2505.07608) 均始于 2025；这条登记入口对 2024 窗不适用。 |
| MiniMax | 核 [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 与 [项目索引](https://github.com/MiniMax-AI) 的模型/长上下文切片，具名 [abab6.5](https://www.minimax.io/news/abab65-series) 原页面为 04-17，未获得覆盖 04-16 的历史技术档。 |

## 3. 具名初筛、排除和隔离依据

下列原件只对其各自的日期、身份或设计判断有效，不用后续厂商、会议或再上传的日期替换。同日候选的正式证据和 Books 处置见[日报 §3–4](../../17/README.md#3-候选与判断)。

| 材料 | 停止判断 |
| --- | --- |
| [2404.08806 CreativEval](https://arxiv.org/abs/2404.08806)、[2404.09486 MMCode](https://arxiv.org/abs/2404.09486) | RTL 创意子分项及编程题视觉输入分别改变评测目标/任务集；前者没有把功能正确性之外的量化同通用生成验收校准，后者不把图表编程任务成绩推广为视觉推理机制。 |
| [2404.09022 LLM 微调综述](https://arxiv.org/abs/2404.09022)、[2404.08811 Foundation Model Training 基建估算](https://arxiv.org/abs/2404.08811) | 前者归纳已知路线；后者是设备、能耗与成本趋势分析，并非本窗一项实际可归因的训练机制、资源执行或可靠性改动。 |
| [2404.08727 Can LLMs substitute SQL?](https://arxiv.org/abs/2404.08727)、[2404.08950 RELMAS](https://arxiv.org/abs/2404.08950)、[2404.09686 AntBatchInfer](https://arxiv.org/abs/2404.09686) | 第一项以小型事务查询把替换 SQL 执行器当比较前提；不能推通用 agent/RAG 的结构。后两项分别使用 Simba/Eyeriss generic DNN SLA、离线 DLRM/CV/NLP pipeline，未建立迭代解码、KV 生命周期或 Foundation workload 新的适用边界。 |
| [2404.08865 Prompt-dependent Recall](https://arxiv.org/abs/2404.08865)、[2404.08846 Active Transductive Inference](https://arxiv.org/abs/2404.08846) | 前者确认 needle/retrieval 表述敏感，但单式测量与推测训练偏好不能决定通用读写或数据因果；后者用主动请求外部标签改善 few-shot 示例选择，不能直接对比在线不带人工标签的选择器；不把在线附加人力当零成本。 |
| [2404.08707 CEM](https://arxiv.org/abs/2404.08707)、[2404.09127 Collaborative Calibration](https://arxiv.org/abs/2404.09127) | CEM 是从错误题目找语料再补训，局部知识定向修正不能说明纠错与跨期遗忘被共同分离。Collaborative Calibration 经 multi-agent deliberation 重估信心，缺足以把改善唯一归到协作而非增加工具或推理预算的证据；仅题摘无法授泛化校准。 |
| [2404.08704 MM-PhyQA](https://arxiv.org/abs/2404.08704)、[2404.09794 Helmholtz PINN](https://arxiv.org/abs/2404.09794) | 领域题目及解 PDE 的专用过程属于暂停范围，不借评估章节重新准入。 |
| [2404.08676 ALERT](https://arxiv.org/abs/2404.08676)、[2404.08793 JailbreakLens](https://arxiv.org/abs/2404.08793)、[2404.09066 CodeCloak](https://arxiv.org/abs/2404.09066)、[2403.09792 修订](https://arxiv.org/abs/2403.09792) | 安全信号只记录原件身份及排除：不传播攻击、规避、数据外泄复现或工作流；未从这些材料采用任何安全保证。 |
| [2403.02181 AdaInfer v2](https://arxiv.org/html/2403.02181v2)、[2404.01744 Octopus v2 的 v4](https://arxiv.org/html/2404.01744v4) | 精确比较各自 v1/v3 底稿。AdaInfer 新增相关工作、重述 mean FLOP 削减与可组合主张；实质支持仍是既有的 gap/top-prob、SVM/CRF、任务正反例，没有正交性的组合实验或长生成 KV 证据。Octopus 进一步单列 Functional token 一节，仍是已核的闭集 token—函数绑定，没新增开放发现、工具授权或并行/嵌套验证保障。 |
| [2309.03409 OPRO v3](https://arxiv.org/html/2309.03409v3) | 精确 v2→v3 对照：Camera-ready 细化评估模型标识、原有 optimizer 数据流和已有 EvoPrompt 比较的引导说明；没有新增凭同预算验证的 prompt 优化机制，不把成稿日期当新方法首发。 |
| [2404.09990 HQ-Edit](https://arxiv.org/abs/2404.09990) | 04-16 New 确认该 arXiv 公告；Seed 目录 04-15 与作者数据仓库 `createdAt` 04-13 不单独证明早期同核心正文或公开可见性。对保留项不先作候选；定位见日报 §5。 |
| [Google Research：无向图 minimum cut](https://research.google/blog/solving-the-minimum-cut-problem-for-undirected-graphs/) | 04-16 官方文章是 SODA24 通用图问题，不等于新的 LLM 编译或资源调度机制。 |
| [Reka Core 发布](https://reka.ai/news/reka-core-our-frontier-class-multimodal-language-model)、[Reka 技术报告](https://publications.reka.ai/reka-core-tech-report.pdf) | 发行方的作者页面及新闻 PDF 同标 04-15，发布日期不拿搜索/后续 arXiv 改归 04-16；本窗未复审该报告。 |
| [WizardLM 2 官方发布页](https://wizardlm.github.io/WizardLM2/) | 作者页原字段为 Apr 15，后续转载或模型渠道标签不替换作者日期；原发行版本的分发变化不从第三方制品复原，不用任一镜像支撑效果或安全。 |

停止位置：当日三个 arXiv 分组末、每日机构表中的页/时间边界、开源原件存在可复查的身份，补检只针对确定的候选及具体修订。暂未用未披露性能、受限目录或主题搜索来支持覆盖无遗漏。
