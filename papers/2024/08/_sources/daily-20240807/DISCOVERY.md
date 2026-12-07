# 2024-08-07 Daily：原始发现、筛选与版本定位

仅检查北京时间 `2024-08-06`，2026-12-03 北京时间重建。当前候选、审阅与独立回执以[报告](../../07/README.md)为准；不以别日的首测、后版本或 Weekly 反推。

## 原榜与停止条件

- [arXiv CS New 原回放](https://web.archive.org/web/20240806025052id_/https://arxiv.org/list/cs/new)页内 `Tuesday, 6 August 2024`，`557 of 557 New / 53 of 53 Cross / 360 of 360 Replacement`，Wayback CDX digest `6W4JIJSHLDSFCWRXRFFOTD6HNNNO3F7C`。本地副本 `/private/tmp/asd-julaug24.Wfv7wY/20240806.html` 与 `browse.rb` 只辅助取题摘。三段页内到末尾，结果为宽榜的原始展示量，不是逐项待办或候选量。没有用 arXiv Catchup。
- `CL/LG/AI` 主题查 language/foundation model、Transformer、attention、state-space、LoRA/PEFT、alignment、long context、eval 和受约束输出；`CV/RO` 查 latent/codec、video generation、text-to-image、多图/视频 MLLM、world model/闭环规划、视觉路由、语音双工与表示；`DC/AR/PL/OS/PF` 查 GPU、kernel、编译、分布式训练、batch、缓存、低比特、serving；`IR/MA` 查 retrieval、RAG、tool retrieval、Agent 信息/事件流。度量、训练和安全术语只作用域线索；相关条目读完整题摘，另看检索结果的邻近标题/同义入口（如图模型的感受野、角色时序与聚合、全景闭环、录音打断、程序表示、隐式视频编码、语义路由），不把无关视觉、系统、科学或应用领域变成候选队列。
- 按 ID/家族归并，`2408.02288` 走 CS Cross：原始类别是 cond-mat，正文检验的是合成 ICL 机制，非用 AI 解科学任务。其他拟入选从 New 取 `v1`，CS 榜公告日而不是元数据提交日是本窗依据。Revision 按当前元数据中的提交历史匹配当日 Replacement，并只读可影响原判断的相邻精确正文；HTML 不可用时才换 PDF。后续会议名、最新摘要/分类或许可证不回填。
- 首批准入与排除样本交独立 reviewer 校准：OpenAI schema 运行契约、CogVideoX-2B/3D Causal VAE exact 发布、STBLLM 位宽和实核分账、LiSA 分数状态、受限格式的测量混杂与 LSLM 并发输入；代表排除自动停车应用、行业微调、临床 agent 流及攻击复现数据。独立反馈要求格式论文不要冒充 OpenAI 首发实验、头间/层间分数不冒充 KV、CogVideo 不引入后报，已落实。候选标准审阅保核心机制、对照和边界；深入仅重要发布/修订、Caution 的防御性安全判断和 LiSA 的真实书稿缺口。

## 日源定点证据

- [OpenAI RSS](https://openai.com/news/rss.xml)按 `item/pubDate` 把 `Tue, 06 Aug 2024 10:00:00 GMT` 换成 `2024-08-06T18:00:00+08:00`；该日唯一可见相关条目是 [Structured Outputs 公告](https://openai.com/index/introducing-structured-outputs-in-the-api/)。左右控制是 07-25 SearchGPT、08-08 System Card；现代 API 文档不替历史行为作证。Anthropic 官方 Research/News 限 08-06 日期、模型/解释性/Agent，7 月 Circuits 项不足以恢复当日快照。
- [Google Research 08 月目录](https://research.google/blog/2024/08/)实见 08-09、16、21、22；查 DeepMind 的同期发布段与可见论文入口，ShieldGemma v2 仅按具体差分处理。Meta [FAIR 第 13](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)／[14 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)的 08-08→07-29 可见夹口配作者原文；[CyberSecEval 3 07-23 官方稿](https://ai.meta.com/research/publications/cyberseceval-3-advancing-the-evaluation-of-cybersecurity-risks-and-capabilities-in-large-language-models/)判定 2408.01605 是后来的同内容 arXiv 事件，不审或重述攻防流程。
- Qwen 原 [RSS](https://qwenlm.github.io/blog/index.xml)夹口 08-08/09，DeepSeek [Changelog](https://api-docs.deepseek.com/updates/#date-2024-08-02) 08-02，Moonshot [Changelog](https://platform.kimi.com/blog/posts/changelog) 07-31 到 08-28；项目仓只点查本日相关入口，不用可见产品日志替完整研究目录。Hunyuan 与不可分割材料不恢复；特定暂停的 OpenReview 对象不读取，也不通过替代路径恢复。
- Z.ai 正式 Research 现页未回到日级目录，作者 [Changelog](https://github.com/zai-org/CogVideo/blob/main/README.md) 同日列 CogVideoX-2B 与 3D Causal VAE 双事件。[HF API](https://huggingface.co/api/models/zai-org/CogVideoX-2b/commits/main?limit=100)列较早的 `57c28fa...` 08-05 14:33:31Z 和当时 `84c5dee...` 08-05 19:13:24Z；前者是 UTC/北京时间前一日的初始化记录，不能证明提前公开；后者同官方日标吻合，固定 [快照树](https://huggingface.co/zai-org/CogVideoX-2b/tree/84c5dee92bf485c65bd83dbc9880774f64bbfaa3)、[codec 目录](https://huggingface.co/zai-org/CogVideoX-2b/tree/84c5dee92bf485c65bd83dbc9880774f64bbfaa3/vae)、[model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/84c5dee92bf485c65bd83dbc9880774f64bbfaa3/README.md)中可分 config、权重及“预告 arXiv”。没有下载权重运行。8 月 13 日另有 arXiv 链接变更，8 月 27 日另有 5B 和许可变更。
- Seed [论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)英语 0/20/40 实见 19/18/10、`total=52`、末页 `has_more=false`，所见近窗条目夹口未定位 08-06；[技术博客](https://seed.bytedance.com/en/research)返回英语 2/0 条、中文 2/0/0（同游标范围），中文论文返回缺子项。ERNIE 日志和 MiniMax Blog（英语、中文）未恢复该自然日的档，接受原始日期目录或具名公开正文。MiMo 官方项目晚于 2024。
- 表外仅围绕候选点查：[OpenBMB](https://github.com/OpenBMB/MiniCPM-V) 08-03 技报引用同一 arXiv ID（提交时间 15:02:21Z）；08-06 新版本指向 [2.6](https://huggingface.co/openbmb/MiniCPM-V-2_6)，API 的对象创建时间 08-04T06:24:29Z 不证公开，版本历史访问受限。2.5 报告可核日期由 CS 公告提供。[Alpha-VLLM](https://github.com/Alpha-VLLM/Lumina-mGPT)回顾中 `2024-07-08` 与 [HF 7B-768 对象创建](https://huggingface.co/api/models/Alpha-VLLM/Lumina-mGPT-7B-768) 07-29T13:19:11Z 不是同正文的有日期首发；08-11 训练代码不记当日。边界、可接受的首发正文见报告 §5。
- 没有触发清单内需另扫的正式会议/发布批次：Camera-ready 或会议接受备注只核具体 Replacement，不把会期当再首发；[ACL 官方](https://2024.aclweb.org/)为 2024-08-11～16，7 月已有接受目录，不证明 08-06 论文批次；COLM/ICML/ECCV 注释同理。不打开暂停对象，不扫描每周组。科学应用与不可分割暂停材料不扩大范围。

## 代表性排除与保留边界

| 材料或入口 | 窄处置与依据 |
| --- | --- |
| 2408.01427、2408.01708、2408.01986 | 固定图像 few-shot、音画分割与视觉分类的具体模型。完整题摘未建立跨任务/系统边界；不以 Transformer/Mamba 标题收录。 |
| 2408.01453、2408.01552 | T5 文本分类式能耗个案及 HPC 能耗上限估计；监测范围、假设与分母不足以归为 LLM 训练/推理的新增运行边界。 |
| 2408.01723、2408.02231 | 生成图后做图相似度受生成器混杂；空间渲染插件借已定义关系，窄场景提高指标而非证明通用空间表示。 |
| 2408.01869、2408.01933、2408.02233、2408.02302 | 医疗药物警戒、临床笔记、法律与金融的既有 Agent/RAG/微调应用；不由受监督任务分数推出系统机制。 |
| 2408.02061、2408.02213、2408.02232、2408.02535 | 停车与导航任务栈、数据库 knob 基准、特定软件任务编排，并未给可与当前主线分离的新执行机制；不误收任务分数，也不扩展部署流程。 |
| 2408.02085、2408.02205、2408.02479、2408.02545 | 通用数据选用综述、guardrail 分类、软件 Agent 综述、RAG 工作流工具打包；没有足以替换生命周期、语义评价或运行契约的新证据。 |
| 2408.02193、2408.02599、2408.02654 | CodeACT 选取和微调预算共变，PSLE 混合奖励/原则优化未分证阈值，Sobol 初始化实例只证小型 MNIST/CIFAR/IMDB；具体差别不足以调整本项目主线设计或解释。 |
| 2408.02237、2408.02439、2408.02361 | 多语言迁移、俄语长任务集合或传统关系抽取，没单独建立需要先于已有正式协议、模型/语料与论文新增的稳健边界。 |
| 2408.01705、2408.02153、2408.02416、2408.02509、2408.02632、2408.02651 | 攻击或复现/自动扩展链及相类案例不进入操作证据或 Books；只保留排除身份，不读取或复述攻击流程。与 2408.02544 可分离的良性环境模拟不同。 |
| 2408.01426、2408.01556、2408.02043、2408.02426 | 分子、天文检索、超声与医学图像等特定领域；按 ROADMAP 暂缓科学应用，不由 retrieval/模型标签绕开。 |
| 2403.02691、2402.06046 | 有安全信号的 Replacement；分别以旧论文身份和单一车辆事故分析记录，不讨论复现或现场细节，不授通用 Agent/物理安全保证。 |

### Replacement 版本核对

经精确版本正文局部比较，报告 §3–4 收录 14 个有具体新增证据的修订，而不是把已收核心再计分。其余重点：

| 本窗对照 | 关停理由 |
| --- | --- |
| [2406.04216v2](https://arxiv.org/html/2406.04216v2)→[v3](https://arxiv.org/html/2406.04216v3)、[2407.00569v3](https://arxiv.org/html/2407.00569v3)→[v4](https://arxiv.org/html/2407.00569v4)、[2407.21772v1](https://arxiv.org/html/2407.21772v1)→[v2](https://arxiv.org/html/2407.21772v2) | Structured Task Hypothesis 与视觉幻觉 snowballing 的相邻 HTML 主实验无差别；ShieldGemma 只见少量元数据/正文标点改动，未把正式收录或后出现的 URL 当当日新方法。 |
| [2408.00230v2](https://arxiv.org/html/2408.00230v2)、[2408.00657v2](https://arxiv.org/html/2408.00657v2)、[2408.01091v2](https://arxiv.org/html/2408.01091v2)、[2408.01355v2](https://arxiv.org/html/2408.01355v2) | 与各自 v1 的公开文字对照，前 3 项 normalized 文本只有版头行变化，最后一项章节格式重排；抓取尺寸变化本身不构成新分析，未见需要替换原主文的题目、表或机制结论。影像像素未复现。 |
| [2404.14462v3](https://arxiv.org/html/2404.14462v3)、[2405.10051v4](https://arxiv.org/html/2405.10051v4)、[2406.07831v2](https://arxiv.org/html/2406.07831v2)、[2407.14477v3](https://arxiv.org/html/2407.14477v3) | 分别核对架构命名/小模型对照、工具说明、剪枝归因与偏好数据核心；版本差分未建立新的主线边界，保原版身份而非引用版本宣传。 |

来源回放范围至原榜三段末尾；只对具体的安全、纠错、较早公开与实际修订信号定点核。不依据搜索分页缺失声称无遗漏，也不无限追求反事实更早公开。
