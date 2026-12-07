# 2024-04-27 Daily 发现记录

本窗是北京时间 2024-04-26，处理时间 2026-12-03。去 [日报](../../27/README.md) 看当窗候选、证据和恢复条件；这里不是逐篇第二账本。

## 原始板和搜索停止范围

- [2024-04-26 arXiv cs/new 原始历史榜单](https://web.archive.org/web/20240426024426id_/https://arxiv.org/list/cs/new)，存档快照 2024-04-26 02:44:26 UTC。对取得的原始 HTML 做 SHA-256：`261f06c0c9d18a084f480a639f8e38d49e21953a80b7406fc366d872118903cb`；榜头与行分组是 387 New／44 Cross／194 Replacement。这个时间是快照界，不是每篇发表分钟；当日列表与公告日程闭合北京时间日期；未使用 Catchup。
- 导出原板分区与条目 ID、题名、category，按 ID 归并重复交叉项，保留原 New／Cross／Replacement 身份。主线 `cs.CL/cs.LG/cs.DC/cs.AI` 按 LLM/foundation model、上下文/RAG、后训练、reasoning/Agent、推理预算/GPU/并行与模型状态筛；补检 `cs.CV/cs.RO` 限多模态、图/视频生成、world model/VLA，`cs.AR/cs.PL` 限 Attention/编译/加速、`cs.OS/cs.PF` 限缓存/延迟/调度/资源，`cs.IR/cs.MA` 限 LLM 检索、记忆和 Agent。二次关键词加入 streaming、training recipe、instruction、latency、low-rank、model split、tentative state、retrieval 和 cache 等同义触发；对可能相关项回原板读完整题摘，核精确 headline 和版本。传统预测、领域图像分类和单闭环控制不是整板工作队列。AI for Science 暂缓。
- Replacement 用相关性、标题/摘要变化和有限纠错/安全提示定位，交叉核 [官方公告规则](https://info.arxiv.org/help/availability.html)、对应 `abs` 版本史和本窗落点，再对有限同家族版本核新的实验或合同。候选写入精确 `html/idvN`；合并掉只有标点、标题、目录或未影响采用结论的实现描述。没有逐条审 arXiv 的所有类别、通扫所有旧版本或把 625 当筛中合格数。
- [Anthropic 当日公告](https://www.anthropic.com/research/circuits-updates-april-2024)网页显式 4/26，结构化元数据 `datePublished=2024-04-26T00:00:00.000Z`，连接[作者原文](https://transformer-circuits.pub/2024/april-update/index.html)，一组结果而非逐小标题计篇。OpenAI [RSS](https://openai.com/news/rss.xml)以 BJT 4/24～29 为边界，4/26 Forum 重述 [2023-12-14 原论文](https://openai.com/index/practices-for-governing-agentic-ai-systems/)而非新机制。Google Research 4 月归档旧端至 4/23，DeepMind blog 在第 8、9 页交接，Meta 归档第 8 页、Qwen 归档第 7/8 页分别核邻近 4/25 Llama 3 更新和 Qwen1.5-110B。均不扩展成对整个机构历史的保证。
- [ByteDance Seed 论文目录](https://seed.bytedance.com/en/public_papers)与 [Research](https://seed.bytedance.com/en/research) 切 2024，论文分类 1 的 page token `0→20→40→结束`，有效 19、18、10，`total=52`；技术博客分类 2 的 `0→20→结束` 有效 2、0，`total=31`，额外探查 token 40 同为空且无更多。回执邻近日期 4/24～28 无匹配，但差额未恢复；新旧接口不得互代正面判断。SEED-Bench-2-Plus 通过原板发现，不是 ByteDance 来源命中。
- GitHub REST 仓库搜索 `GET /search/repositories?q=org:<org>+created:2024-04-26` 用于 DeepSeek、MoonshotAI、zai-org、MiniMax-AI，各得 `total_count=0`/`incomplete_results=false`。只说明仓库“创建”查询，不说明 release、既有 repo 或官方历史研究无新增；其余真实停止和恢复见正文 §2、§5。腾讯暂停不打开机构源；不接入 OpenReview，也不扫周度组。

## 代表性排除和困难裁决

| 原件或事件 | 判断和停止位置 |
| --- | --- |
| [Learning World Models With Hierarchical Temporal Abstractions](https://arxiv.org/html/2404.16078v1) | 预印论文在该板，不能凭晚出的 KIT 档案改写首次正文。定点比作者既有研究清单与 §§5–7：动作条件 RKN、HiP-RSSM 与[多时间尺度世界模型](https://papers.nips.cc/paper/2023/hash/54d8aab579b5a9ed3395764c7341ebec-Abstract-Conference.html)已有早期原件；就拟收的两项状态形式和机器人对照是整合回顾，没有独立新命题，不重收。 |
| [OmniSearchSage](https://arxiv.org/html/2404.16260v1) | 同作者的[实现原件](https://zenodo.org/records/10807698) 3/12 公开，[SIGWEB 说明](https://www.youtube.com/watch?v=npOmsVSgqio) 3/21、[ACM doi](https://doi.org/10.1145/3589335.3648309) 定位同作。arXiv §3–4 所测 query/pin/product 联合 embedding 与同方案指标不视为在本日首次技术增量；不移其他日报。 |
| [GraphRAG v1](https://arxiv.org/html/2404.16130v1)、[InternVL 1.5 v1](https://arxiv.org/html/2404.16821v1) | 分别与 [MSR 2 月原公告](https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/)和 [OpenGVLab 旧权重日志](https://github.com/OpenGVLab/InternVL/blob/main/README.md?plain=1)去重，只采 GraphRAG §3 的全文对照，以及 InternVL §4.3 图 6 的任务×图块反例。 |
| [Swallow Llama 2](https://swallow-llm.github.io/swallow-llama.en.html)、[Swallow Mistral](https://swallow-llm.github.io/swallow-mistral.en.html) | 核官方 changelog 4/26：前者有使用新指令数据的 7B/13B/70B 权重，后者 7B Instruct v0.1，不能顺推 Mixtral 和已有 base 同日重发。现有同窗发布说明不提供固定训练条件拆分指令数据增量或新的接口约束，不凭新权重号入选。 |
| [Prompt Cache v2](https://arxiv.org/html/2311.04934v2) | 与 v1 图 3–4 和 LongBench 表 1 抽核，同硬件 TTFT、相同 outlier 条件和可见表值已存在；修订缩短和重排不构成主张纠错，不按新结果计入。 |
| [BLINK v2](https://arxiv.org/html/2404.12390v2)、[RAGCache v2](https://arxiv.org/html/2404.12457v2) | 对照 v1→v2 的核心节／实验表，前者未新增改变视觉能力判定的对照，后者没有改变中间状态缓存／配置或证实新的性能边界；不重收家族。 |
| [Lemur v5](https://arxiv.org/html/2310.04870v5)、[Genixer v4](https://arxiv.org/html/2312.06731v4)、[ConvBench v2](https://arxiv.org/html/2403.20194v2) | 比前版模型条件、数据和核心评价。局部文本或图表说明变化，没有出现影响本窗采用的机制、阈值或反证；未读取无关旧版。 |
| [Fides v4](https://arxiv.org/html/2304.00083v4) | 代表性的相反判例：同一辅助验证主机制不重算，但 §6 表 2 与 v3 表 II 的结果实质变化。防守条件和误报/漏报仍要重新解读；候选中只留下安全的验证边界。 |
| [Hourglass dependency](https://arxiv.org/html/2404.16443v1) | 对照 §§3–5 图 4–5，新增 I/O 下界针对特定依赖图和矩阵分解，而非证明本日 LLM/QKV/编译执行改变；不凭类比加入。 |
| [Mamba-360](https://arxiv.org/abs/2404.16112)、[视频综述](https://arxiv.org/abs/2404.16038)、[LLM 持续学习综述](https://arxiv.org/abs/2404.16789) | 只在题摘找可改变现有解释的新证据；综述的分类或整理不足以改变目前的状态、数据或训练合同。 |
| [2404.16369](https://arxiv.org/abs/2404.16369)、[2404.16557](https://arxiv.org/abs/2404.16557) | 题摘与防守主张检查：不以攻击能力作为项目贡献或复现。仅对照有无独立发布约束变化；防守上继续区分拒答输出与授权，以及 token/延迟尾部与资源限额，不生成操作方法。 |
