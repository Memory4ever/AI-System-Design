# 2024-03-28 历史 Daily：发现与筛选依据

报告日 2024-03-28，只处理北京时间 2024-03-27 完整自然日。这是历史补跑，检查于 2026-12-03 09:33–09:48 +08:00。研究清单按每日和具名触发执行，不做 Weekly，不用 Catchup，不访问用户暂停来源或其不可分等价材料。

## arXiv 当日原始公告、查询和停止点

- [官方全 CS 原公告的历史捕获](https://web.archive.org/web/20240327130858id_/https://arxiv.org/list/cs/new)，捕获键 `20240327130858`；页面自己三处日期头均为 `Wed, 27 Mar 24`，New 431 / Cross-list 54 / Replacement 307，原始 HTML SHA-256 `67558825dfa53be22b8ad2b0a2a8d986bb5a0272c5ac656fb3141764a29ff366`。截止 Replacement 最后一行 [#item792](https://web.archive.org/web/20240327130858id_/https://arxiv.org/list/cs/new#item792)（2403.16971）；UTC 捕获键不是公开时分秒。2024-03 使用纽约 EDT，官方日程的晚间公告跨到次一北京时间自然日；本捕获标示的本地日头与整页编号是本窗公开证据，不用题目当前摘要的提交标签倒推。
- 在这一个公告执行下列**主题切片**后辅以相关分类题名补览；不存在为新闻/传统领域 NLP/计算机视觉等全 792 项逐项闭包的队列。按 arXiv ID 合并 New/Cross 发现，再用源家族核首公开正文、实质修订及明确后续出版。只对可能相关而非标题即可辨出的范围外条目读完整公告题摘；筛选是语义判断，不是命中即入选。

| 分类入口 | 实际主题和术语线索 |
| --- | --- |
| cs.CL / cs.LG / cs.AI | language model、LLM/Transformer、sparse/moe/expert、pretrain、continual、RLHF/PPO/align、层采样、compressed/quantize、representation、上下文窗口、模型编辑；夹入 output format、评估置信、subgroup 和训练数据影响的同义补查 |
| cs.DC / cs.AR / cs.PL / cs.OS / cs.PF | GPU/kernel/fused、inference、cache/offload/activation/memory、稀疏和吞吐；补看与基础模型确有交点的 CPU/GPU 动态切换、并行、重算，非领域 SpMV 通扫 |
| cs.CV / cs.RO | perturb/guidance、diffusion sampling、semantic reconstruction、vision-language、多模态 encoder、world/trajectory/simulator、VLA；补看语言标注、初始化与仿真转移边界，不把所有扩散应用当基础机制 |
| cs.IR / cs.MA / cs.AI / cs.SE / cs.CR | retrieval/rerank/context merge、agent/tool/planning/eval、合作者、代码翻译/修复；SE/CR 仅同榜基础模型防御评估/相关原件定点，攻击类不摘录操作 |

候选中的 arXiv 版本直接链接见报告 §3–4。全榜内容本身只是开榜原依据；不称其 792 项为通过初筛数或来自全站的独立家族数。

## 排除、同家族与修订定点

以下命中来自上述主题切片与有界补览。分列原因供独立抽检；同一个原始事件只对相同 ID/作者/正文作查重。

| 主题/条目 | 处理与理由 |
| --- | --- |
| [2403.17017](https://arxiv.org/abs/2403.17017v1)、[2403.17092](https://arxiv.org/abs/2403.17092v1) | Seer 的 GPU SpMV selector、统一 CPU/GPU GNN 训练执行分别是稀疏数值/GNN 专用工作点；题摘不支持大模型 runtime 的替代执行或跨骨干条件。对照保留 2403.17607 具体跨层数据驻留，不因关键词 “GPU” 淘汰或吸收领域应用。 |
| [2403.17319](https://arxiv.org/abs/2403.17319v1)、[2403.17848](https://arxiv.org/abs/2403.17848v1)、[2403.17859](https://arxiv.org/abs/2403.17859v1)、[2403.17760](https://arxiv.org/abs/2403.17760v1) | JMultiWOZ、ArabicaQA、ChroniclingAmericaQA 分别增加日语对话、阿语、历史报章覆盖；前者互动提示该数据/语言的任务失败，未建立共同任务回报条件对一般执行选择的证据。NLI 形容词构式消歧实验针对小语法簇，不作所有推理捷径的独立泛化机制。 |
| [2403.17089](https://arxiv.org/abs/2403.17089v1)、[2403.17359](https://arxiv.org/abs/2403.17359v1)、[2403.17927](https://arxiv.org/abs/2403.17927v1) | 生活目标任务和领域动作组合不等可靠执行协议。Chain-of-Action 的检索/动作组件及多参考聚合未在题摘建立跨工具恢复/真值权限新边界；MAGIS 的角色分配和 end-to-end 对比混预算、工具与角色，未依题名把角色分工重命名为新的多 Agent 协作机制，也不扩到软件攻防。 |
| [2403.17411](https://arxiv.org/abs/2403.17411v1)、[2403.17863](https://arxiv.org/abs/2403.17863v1) | 前者聚合既有压缩器/任务，所读题摘无可核的选择／成本失败条件；后者聚焦多可穿戴环境设备互操作，模型主线关系不够。 |
| [2403.17480](https://arxiv.org/abs/2403.17480v1) | 单任务单固定速率 server 的 provisioning 与实际大模型 batching、KV、SLO 不能相互替代，题摘未建立可迁移条件。 |
| [2403.17238](https://arxiv.org/abs/2403.17238v1)、[2403.17497](https://arxiv.org/abs/2403.17497v1) | 前者时间/语义度量在后验标签上与随机对照，不证明改变 VLA 训练/低层控制；后者协作 reference game 的启发式已验证为更强对照，贡献仍限手制代价与该游戏，不把定义的 effort 代理当跨系统资源或协作协议。 |
| [2403.17213](https://arxiv.org/abs/2403.17213v1)、[2403.17217](https://arxiv.org/abs/2403.17217v1)、[2403.17936](https://arxiv.org/abs/2403.17936v1) | 4D 表情、单脸 reenactment、手势合成的选模或专用条件绑定主要改变应用，不以“扩散/多模态”自动纳入。 |
| [2403.17611](https://arxiv.org/abs/2403.17611v1) | 表格 false-positive/column rank 仍是 OTT-QA 的特定标签和 min/max 列预训练；无需否定其任务价值，但不把领域目标映射作大模型检索训练通用设计。相反 2403.17749 对实际推理可折叠、训练态 BN 不可等同的影响点上保留。 |
| [2403.17811](https://arxiv.org/abs/2403.17811v1) | [ACL Anthology EMNLP 2023-12 原稿](https://aclanthology.org/2023.emnlp-main.983/) 同题、同作者、同 18 种压缩设置与结论，arXiv New 只是更晚镜像，不计本窗。 |
| `2403.17336`、`2403.17710`、`2403.17674`、`2403.17775`、`2403.17160` | 安全信号独立可抽检。前三项不提供能分离为合格本项目机制的防御证据，不翻取 payload/利用复现；Secure Aggregation 是专用 FL 设置上的已知“只隐藏单更新不构成正式隐私保证”提醒，未采用攻击或审计步骤；CYGENT 的系统证据是日志摘要相似度，不能代替环境检测、操作验证或权限保证。不同于日报所留 2403.17218 的独立 defensive 判别反证。 |
| [2403.17343](https://arxiv.org/abs/2403.17343v1)、[2403.17834](https://arxiv.org/abs/2403.17834v1)、[2403.17889](https://arxiv.org/abs/2403.17889v1) | 医学与抗体领域模型或任务评价；AI for Science 暂缓。不读可操作生物方法，不从 Cross 重新纳入。 |

### 当日 replace 处理的具体必要差额

- 拟入选并深入：2309.17078 v2 新的 BM25 扩展，2312.08533 v3 理想 guidance 与真实实现差额，2310.02129 v4 失真比归一纠错，2401.11911 v4 BM25／gold 对照，2402.08644 v3 索引/表格修正，2402.11537 v2 语料干预解释，2403.16167 v2 增加 COCO 训练迁移评价。NBCE 和 Ch3Ef 虽列 New，按源家族保旧公开机制、只审并评分其独立新实证。终审补检信号 MEP、CropMAE 查 exact-v1；PlainMamba 由同榜相关 state-space 同义复查补进。
- 开过版本差而未发现采用点变化：`2307.05300 v3→4` 感谢和现有游戏表重排；`2312.12730 v1→2` 缩写正文/局部说明，主要 constraint/实验章节与关键结果不变；`2403.08281 v3→4` 对原 MT-Bench 表改评述；`2403.08763 v2→3` 增“compute-equivalent”措辞、setup 与 replay 数据说明，图表设定/核心对照不新增；`2403.10949 v1→2` 主要摘要措辞；`2403.14077 v1→2` Fig.4 示例图注和致谢，不更改采纳的检测评估；`2403.14438 v1→2` 相同关键文本；`2403.14633 v1→2` 开头措辞；`2403.16649 v1→2` 相关正文没有差异；`2403.16915 v1→2` 元数据/版面但核心正文未见不同；`2403.16950 v1→2` 与 `2403.16971 v1→2` 经定点对比为摘要/动机文字，PairS／AIOS [原日首次候选](../../27/README.md) 不移走。这里只核相关版本文本、节/表变化，不将所有 307 个 replacement 当逐篇全文队列。
- [OPTIN 2403.17921v1](https://arxiv.org/abs/2403.17921v1) 是可能成立的 one-shot 裁剪贡献，New 确证其 arXiv 公告；[作者页](https://www.samirkhaki.com/optin-transformer-pruning/)另链一个可辨认同题 ICLR forum，历史可见正文年代未闭合，原入口返回 challenge，索引又将多个年月混列。不能以投稿日证明已公开；见报告 §5 只求可验证同版首次公开或本窗实质增量。

## 官方站点、具名触发和日期边界

机构各自只查可见日期切片、具名入口和必要公告。使用查询 `site:机构域 "March 27, 2024" research model / inference / architecture` 或 `2024-03-27 模型 技术`（仅本日，必要时 03-25～29 抓邻窗对照），检查前排命中的原站而不按所有搜索结果遍历。显式可核示例：OpenAI RSS 03-25 Sora、03-28 education、03-29 synthetic voices，另核本日 NTIA 政策意见；Anthropic [03-04](https://www.anthropic.com/news/claude-3-family) 和 [04-02](https://www.anthropic.com/research/many-shot-jailbreaking) 正文边界；Meta [Blog p8](https://ai.meta.com/blog/?page=8) 近窗 03-20／后至 Llama 3；Google [Research March](https://research.google/blog/2024/03/) 03-20 到 03-28，DeepMind 近窗两个书目卡（其链接指向次日 arXiv 原榜，非作者在本日另存完整正文）。

Seed API 按 `publish_year=2024`、`count=20`、`order_desc=true`，只核公开字段用于本窗切片：

| 入口 | 实返／声明 total | 可见停止依据 |
| --- | --- | --- |
| [论文 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) | 19／52 | `has_more=true`，20 |
| [论文 20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true) | 18／52 | `true`，40 |
| [论文 40](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true) | 10／52 | `false`，空 |
| [Blog 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) | 2／31 | `true`，20 |
| [Blog 20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true) | 0／31 | `false`，空 |

沿 47／2 可见对象只在本窗比对 PublishDate/原件；材料年份不是首次公开证明。配合本站作者域与 arXiv 主题补检，未见能精确归本日的新增 Seed 研究；后台声明与可见数据差不能记作零。Moonshot、ERNIE、MiniMax 的独立历史入口/限窗限制已在报告中逐源明示。

- MLPerf 本日触发是 [Inference v4.0](https://mlcommons.org/2024/03/mlperf-inference-v4/) 一轮，不含 May 的 Mobile 同名版本或训练版。技术筛在 [Llama 2 协议](https://mlcommons.org/2024/03/mlperf-llama2-70b/)、[r4.0 LoadGen 配置](https://github.com/mlcommons/inference/blob/r4.0/mlperf.conf)、本轮工件和后续更正停止，不扫所有提交。被失效 4.0-0038 无资格支撑结论。
- Databricks 的模型研究页连同 Base/Instruct 为一个家族。[Databricks 署名发布稿](https://www.prnewswire.com/news-releases/databricks-launches-dbrx-a-new-standard-for-efficient-open-source-models-302100601.html) 为 `2024-03-27 08:00 EDT`，即北京 03-27 20:00；[技术页](https://www.databricks.com/blog/introducing-dbrx-new-state-art-open-llm) JSON-LD 的 03-27 18:34 UTC 对应北京次日 02:34，只补机制细节、不搬动模型已公开事件。March release notes 的特定区域和付费形式是同模型的独立产品菜单，不进入候选；也不把官方的产品性能与 MLPerf 或原文 Fig.2 合成比较。基础 TensorRT EA 是不同事件；3/27 EA 日期与 4/3 OSS release 不等同。
