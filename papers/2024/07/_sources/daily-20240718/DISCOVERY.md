# 2024-07-18 Daily 发现记录

窗口：2024-07-17 ～ 2024-07-17（北京时间）。检查开始：2026-12-03T02:12:21+08:00。只使用本日原始材料；不以旧 Weekly、Catchup 或其他日报重构本窗。

## 官方公告与筛选停点

- [arXiv CS 官方原榜的存档](https://web.archive.org/web/20240717015747id_/https://arxiv.org/list/cs/new)，存档时间 `2024-07-17T01:57:47Z`，登记 digest `2GC5O3MRERY6SG7ZEHLCN4GJ4OMVC7RA`；New 515/515、Cross 54/54、Replacement 295/295，三段均标 `Wednesday, 17 July 2024`。这是原榜的发现规模，非相关研究数；不以现今 `recent`、V1 提交时间或宽榜 ID 范围代替公开日。
- 按 `cs.CL/LG/DC/AI` 检索分词、表示/优化、语言模型、稀疏/低精度训练、长上下文、Agent 规划和检索；补检 `cs.CV/RO` 的多模态、扩散、world model/VLA，`cs.AR/PL/OS/PF` 的 GPU / kernel /编译、并行和运行时，`cs.IR/MA` 的 RAG、索引、Agent 交互。两次词族/标题查漏用过 `large language model|LLM|foundation model|transformer|world model|VLA|vision-language|attention|pretrain|quantization|retrieval-augmented|test-time` 和 `checkpoint|collective|all-reduce|GPU|quantiz|pruning|decoding|throughput|request scheduling|state-space|semantic operator|generative agent|token`；同义表达与边缘候选依题摘语义补读，词命中不决定取舍。三段均到页末；按稳定 ID 去重，Cross 不另计。清楚无关的标题不进入题摘池；相关/含混线索读完整摘要，再为准入未定的具体事实打开方法或评价小节。
- 对收录稿查看当前官方 `abs` 的 `Submission history`、`Comments` 和重要变更说明，然后回到当窗精确版。罕见较早提交如 `2407.10998`（6 月 25 日）和 `2407.11009`（6 月 25 日）按原榜首次公开线索归窗，不把 UTC 提交日期误并为其他日。归属例外和已核修订见下。

## 原始机构入口与窄补检

| 来源 | 检查、边界与止点 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml)解析 1435 个订阅条目，取 7 月 10 日 → 17 日 → 18 日近邻；唯一 7 月 17 日相关项 `Wed, 17 Jul 2024 10:00:00 GMT` = `2024-07-17T18:00:00+08:00`。[正文页](https://openai.com/index/prover-verifier-games-improve-legibility/)已经载有训练与人评；[官方 PDF](https://cdn.openai.com/prover-verifier-games-improve-legibility-of-llm-outputs/legibility.pdf)同标题/作者/核心实验；[arXiv v1 元数据](https://arxiv.org/abs/2407.13692)的 `Thu, 18 Jul 2024 16:58:18 GMT` 是晚于官方发布的投稿，同一家族，不是另一首发事件。 |
| Anthropic | [News](https://www.anthropic.com/news)、[Research](https://www.anthropic.com/research)与 `2024-07-17+model/agent/training` 官方域定点；7 月 16 日 Android 邻近项是客户端扩展，7 月 17 日[基金原公告](https://www.anthropic.com/news/anthropic-partners-with-menlo-ventures-to-launch-anthology-fund)说明投资主题/资源，没有披露新的模型、训练或部署机制。 |
| Google AI | [Google Research 2024/07](https://research.google/blog/2024/07/)读至七月月档边界；7 月 16–18 日日期近邻中，7 月 16 日 FireBench 属暂停领域，[代码迁移一项](https://research.google/blog/accelerating-code-migrations-with-ai/)日期级标 7 月 18 日；[DeepMind News 七月切片](https://deepmind.google/blog/page/9/)和官方域 `July 17 2024 inference/model/training/VLM` 定点。未据 Blog 窗口断言出版目录完整。 |
| Meta | [FAIR Research](https://ai.meta.com/research/)及官方域 `July 17 2024 site:ai.meta.com` 加论文/架构/训练词定点；以 [6 月 FAIR 研究模型](https://ai.meta.com/blog/meta-fair-research-new-releases/)和 [Llama 3 报告](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)为恢复边界；当天 arXiv 出现的具体 Meta 合作论文按各原稿判，独立历史目录未恢复。 |
| Qwen | [官方 RSS](https://qwenlm.github.io/blog/index.xml)44 项，窗口两侧是 6 月 7 日 Qwen2 和 8 月 8 日 Qwen2-Math；另在 arXiv 当日 Replacement 单独核 Qwen2 v2，不把 RSS 空窗当作所有机构渠道无事件。 |
| DeepSeek / Moonshot | [DeepSeek 官方更新](https://api-docs.deepseek.com/updates/)的七月 24–25 日切片、[组织项目](https://github.com/deepseek-ai)；[Kimi changelog](https://platform.kimi.com/blog/posts/changelog)七月近邻、[组织项目](https://github.com/MoonshotAI)，各查官方域 `July 17 2024` 加 inference/context/training。只有日期近邻及项目入口，不是完整的本窗正文列表。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)及官方域按日检索 GLM/训练/推理，现存目录未恢复本窗档案；未由未命中推定无事件。 |
| Seed | 官方[论文](https://seed.bytedance.com/en/public_papers)和[研究/Blog](https://seed.bytedance.com/en/research)。`get_article_list_v2` 查询 `publish_year=2024&count=20&order_desc=true`；`article_type=1` 美国 locale 游标 `0/20/40` 返回实际正文条目 `19/18/10`，`has_more=false`；目标近邻 7 月 10 日（Seed-ASR、IDA-VLM、LLaVA-NeXT-Interleave）至 7 月 29 日 ByteCheckpoint。`article_type=2` 美国 locale 游标 `0/20` 分别返回 2/0 条，末页仍无目标月份；中文对应游标 `0/20/40` 同样未恢复七月技术 Blog。 |
| ERNIE / MiMo / MiniMax | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[官方版本材料](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)及指定日/主题查询，不能还原全部历史 Blog；[MiMo 首代引入](https://github.com/XiaomiMiMo/MiMo)晚于本窗；[MiniMax 英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)定点查询和[可核 8 月近邻](https://www.minimax.io/news/3-billion-interactions)，七月历史目录未恢复。 |
| 已暂停来源 | Hunyuan 连不可拆分替代路径、指定 OpenReview 条目 `FDruZlKWUb` 和 AI for Science 均不检查、不用作覆盖。不扫描周频站点。 |
| 具体 workshop 线索 | CharED [作者主页](https://dmelis.github.io/)与 [Foundation Models in the Wild](https://fm-wild-community.github.io/index_2024.html)指向 7 月 26 日 workshop、7 月 17 日 AOE camera-ready deadline；同题 [OpenReview](https://openreview.net/forum?id=HOjEOnuwAR)与公开 API 均要求额外核验，无早于官方 arXiv 公告的确定公开证据。投稿或录取通知不等于公开；保留确切先公开日原件的重开条件，未扩扫场次。 |
| H2O.ai | [7 月 17 日厂商新闻](https://h2o.ai/company/press-media/2024/h2o-announces-the-launch-of-danube3-series/)是现成 500M/4B 权重及技术报告的发布说明；[公司研究索引](https://h2o.ai/resources/research-papers)指向已公开论文家族，消息没有独立新原理、受控对照或权重格式变化。稿件、厂商新闻和 artifact 不互证明日期。 |
| Hugging Face | [SmolLM 公开作者 Blog PR #2217](https://github.com/huggingface/blog/pull/2217)于 `2024-07-16T15:23Z`（北京时间 7 月 16 日 23:23）已公开，精确[当前日前的正文提交](https://github.com/huggingface/blog/blob/d2d674b66c23042ddf8723844332493a431a2619/smollm.md)已有受控配比筛选和训练结果；正文合入 `2024-07-16T16:26Z` 落在北京时间本窗，不再计算同一科学材料。最终 Blog 不提供有独立研究增量的另一个对照。 |
| OpenCompass | [作者数据仓库历史](https://huggingface.co/datasets/opencompass/NeedleBench/commits/main)与 v1 原件定点；框架配置或数据条目不是同一篇报告的逐长度/多任务受控证据，目标日用 arXiv 官方原榜，不按资源创建时间倒推论文公开。 |

## 代表性排除、限制和关键标题查漏

- `2407.11046` LoRA Survey、`2407.11511` Reasoning Survey、`2407.11484` role-playing 调查：题摘提供路线分类和文献覆盖，未定位新可改变判断的对照或机制。`2407.11003` 公共交通与 `2407.10991` 地质描述：应用已有提示/适配，未给主线机制；医学、气候和生物应用只识别领域范围，不消化方法。
- `2407.11965` UrbanWorld：生成和布置城市资产，交互发生在成品模拟环境；题摘要未给学习的 action-conditioned transition、rollout 误差或规划状态更新。`2407.11298` ThinkGrasp、`2407.11385` simulated humanoids、`2407.11562` RobotKeyframing 对各自抓取、运动和稠疏奖励任务有贡献，但不是普遍 VLA 训练或 action/observation 模型证据；视觉关键词不等于基础模型。
- `2407.11061` edge hierarchy 基于通用嵌入式分类器、五台端设备测定，展示小分类器/远端转发的精度-成本边界，不涉及 foundation-model checkpoint、token 状态、生成路径或可据以修改这些系统机制的对照；`2407.11324` ApproxPilot 是专用近似算术单元设计；`2407.11790` 是 HGNN GPU 工作负载，均非可迁移的大模型系统证据。
- `2407.11033` [Hadamard Adapter](https://arxiv.org/abs/2407.11033)当前注记 CIKM 2023 长文，旧正式发表不是当天首发；`2407.11691` VLMEvalKit 的工具仓库/排行榜已早存在，当日论文题摘要新增为可复用工程接口说明而非明确评价盲区的新对照，不以支持模型数加分。`2407.10996` Visualization Literacy 是考试式图表能力任务；仅比较一批模型的绝对表现，不同于对同一事实应用成对改写的诊断。
- 其他定点核验：`2407.11488` HIP 将既有 autotuner 移植并扫 4 个 benchmark kernel，不给可直接用于 LLM 模型/精度/端到端集成的边界；`2407.11855` 多语手语预训练有任务内数据/模型放大结果，现有对照未建立数据质量、视频配比、跨语种知识的可分离规约，故不采用为通用训练或视觉 token 结论。`2407.11470` RACE 诊断多维代码指标，但对指定提示偏好的排序不提供训练机制或足够可复用的相关性边界。`2407.11005` RAGBench 受测工业数据的标签需与[既有作者 Luna 报告](https://galileo.ai/blog/galileo-luna-breakthrough-in-llm-evaluation-beating-gpt-3-5-and-ragas)分开：检索/回答度量及小模型判官方案已有，题摘给本新数据集的判官相对表现，未采用为跨标注协议的判官有效性依据。
- 安全/纠错信号显式检查：`2407.11686` [CCoE v2](https://arxiv.org/abs/2407.11686v2)单独撤回（不纳入、不评分）；v1 采用多领域专家、依赖任务选择，其混合结果未隔离固定任务切分/专家选择和额外训练， v1 本身不支持新的通用多专家控制结论。`2407.11282` 只记录部署评测应区别校准与预测正确率，不续查或采用攻击实现；`2407.11969` 与 JailbreakBench 当日替换线索仅保留为泛化验证警示，不纳入可操作评测、材料构造或反复尝试策略；`2407.11059`/`2407.11072` 不采用攻击构造。`2407.11121`、`2407.10995` 代表防守方向：受测建模/语境改变不签发泛化安全保证，未将其专门数据或威胁模型升级成可移植系统原语。
- `2407.11717` [Turbo](https://arxiv.org/abs/2407.11717)原件标有与 [2312.07408v1](https://arxiv.org/html/2312.07408v1)重大文本重合；并排 §3–4 加附录可见 token 信息度由冗余和语义贡献定义，理解端去冗余/生成端的基本算法及速度取舍此前已公开。新行文或新增模型适用例不改变接口设计，不按首次论文重计。
- [2407.05000v2](https://arxiv.org/html/2407.05000v2)、[2407.10718v2](https://arxiv.org/html/2407.10718v2)对照旧稿未见核心正文段落或表格变化；[2306.00317v2](https://arxiv.org/html/2306.00317v2)可见变化在摘要表达，element-wise rounding / scale 定义和对照未变。`2406.04516v3` 是图/表表达和讨论清理（并非新的 agent 训练路线）；`2406.12373v3` 更正模型标签等呈现，不另发表同一网页 Agent 任务成功率。`2407.11585v2` 于 7 月 17 日提交，当前对照的候选机制与表格无增量，不能用 v2 提交时间给 v1 另计一次。
- `2403.13298v2` §3.3 新增有限频率 2D Fourier 重建的解释图；v1 已定义 axial/mixed 及对角方向区别，未发现新的部署取舍或泛化边界。`2406.16989v2` 的 RouterLoRA、检索后动态组合和异构批处理均已有 v1 §4；排版及与旧会议版的回溯不作为本次新发现。`2309.14316v3`、`2309.14402v2` 对新增 Llama/Mistral 架构及数据规模作核对：所采结论仍为专门构造的 biography/extraction 及变换/反向查询的选择，未给改变旧论点的反证；不把追加架构覆盖自动升级成新的规则。
- `2407.10671v2` 不能按格式修订关闭：比较 Eq. 2 的 MathML，v1 为未加权和，v2 增加被选专家的 `p_i`。参考代码的已经存在的门控机制与选中归一化选项只用于分清文档纠正与架构变更，不作运行验证。其余三项重要修订的精确新旧对照在日报 §4。

判分与证据的正文入口为[当日报告](../../18/README.md#3-候选与判断)。上述没有扩大为所有宽榜行、所有历史目录或命令式安全攻击审阅。
