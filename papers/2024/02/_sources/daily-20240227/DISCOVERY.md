# 发现记录 — 2024-02-27 Daily

- 接力 `ASD-DAILY-2024-0102-RELAY`。本日独立重载约束，无既有报告。来源窗北京时间 2024-02-26，即 UTC 02-25 16:00～02-26 16:00，末端不含；混元暂停、不用 Catchup。

## 原榜

共享原件 `/private/tmp/asd240102-boards/20240226-20240226023457.html` 原地核查，[回放 UTC 02:34:57](https://web.archive.org/web/20240226023457id_/https://arxiv.org/list/cs/new)，CDX digest `Y4XZDBVCY45QW7USASIJLEMGZDAJZQF5`，实文件 SHA-256 `8a393d5359adcaa32389922a954801207f144d957a0ffa32ec003fe9633d458d`。H1 `Computer Science`、H2 `New submissions`；New/Cross/Replace 日期均为 `Mon, 26 Feb 24`，334/36/259，单页共 629。主题首批筛长上下文、低比特、端侧、世界模型、LLM 训练和评估，以下实际读本批原榜完整题摘；其他主题及显著修订续查。

| 精确版本 | 首批准入理由 |
| --- | --- |
| [2402.15391v1 Genie](https://arxiv.org/abs/2402.15391v1) | 只有无动作标签视频时很难建立可控转换 → 通过潜在动作和时空 tokenizer 将动作条件接入下一帧预测 → 核潜变量干预是否能在场景内一致，区分动作控制和真实动力学识别。New #281；[本日 DOI](https://api.datacite.org/dois/10.48550/arxiv.2402.15391) 02-26 03:02:02Z，[作者项目](https://sites.google.com/view/genie-2024)作为同家族证据，[DeepMind 02-23 目录](https://deepmind.google/research/publications/60474/)无可核的当日正文发布凭据。 |
| [2402.14904v1 训练数据溯源](https://arxiv.org/abs/2402.14904v1) | 被训练模型是否使用已标记数据不能由会员推断结果直接证明 → 对标记保留与训练组成进行统计对照 → 核错误率、训练集条件与防御归因边界，不评估或提供绕过方法。New #60；[登记](https://api.datacite.org/dois/10.48550/arxiv.2402.14904) 02-26 02:50:31.000Z，正式榜闭合 arXiv 日期，[Meta 02-21 目录](https://ai.meta.com/research/publications/watermarking-makes-language-models-radioactive/)需更早正文明证才移出该首发研究候选判断，未改既有日期。 |
| [2402.14905v1 MobileLLM](https://arxiv.org/abs/2402.14905v1) | 亚十亿端上预算限制权重驻留 → 深窄与相邻层权共享重新分配容量和层数 → 核同容量下比较及重复执行成本、设备负载；不由权重共享直接批准推理更快。 |
| [2402.14866v1 APTQ](https://arxiv.org/abs/2402.14866v1) | 单层权重误差未刻画注意力传播 → 用含注意力变化的二阶敏感度分配精度 → 需核等平均位数/校准/运行内核对照，并区分指标与设备性能。 |
| [2402.14992v1 tinyBenchmarks](https://arxiv.org/abs/2402.14992v1) | 全量 benchmark 成本高 → 挑少量可校准类目估计整体得分 → 核模型分布漂移和相关条目引入的估计不稳，不能用简集批准精细排名。 |
| [2402.14848v1 Same Task, More Tokens](https://arxiv.org/abs/2402.14848v1) | 规格支持的最大长度不是推理质量 → 固定任务并改变 padding 位置、长度和类别做质量对照 → 核填充干扰和有效位置范围，不把 perplexity 当长文推理验收。 |

代表排除：[2402.14855v1](https://arxiv.org/abs/2402.14855v1) 概念成熟度框架和领域助手示例，题摘未给可归因的新机制证据；[2402.15010v1](https://arxiv.org/abs/2402.15010v1) 题摘集中于法语医学语料的专门切词参数和任务，不把领域指标外推到通用 LLM。攻击及双用项目只隔离，不展开。

## 按需主线与机构起点

- **llama.cpp 定点触发** [#5691 精确 patch](https://github.com/ggml-org/llama.cpp/commit/bf08e00643fd529f748f0a858fd79f3061e3fa18.patch) 官方 branch history 显示 02-25 22:12:24+02:00，实际北京时间 02-26。明确区分逻辑 K 位置变换与物理缓存整理：新增 k-shift / defrag 图与待执行标记，后续需核状态何时应用、验证是否覆盖并发和图执行同步。只是首批，不代 02-26 主线全窗核对。
- **Google 当窗官方资料**：[Frozen Feature Augmentation](https://deepmind.google/research/publications/63200/) 指示低样本冻结特征迁移与增强主题；[偏好估计工作](https://deepmind.google/research/publications/64513/)将成对偏好与隐式分布联系，需回源精确稿及当日公开依据，目录日期不直接采用。Genie 已由原刊去重。OpenAI 社区两模型对比帖子不是技术披露。官方域 `"February 26, 2024"` 训练、LLM、多模态、部署查近邻 02-24～02-29，止于首批及具名原件；其余每日来源尚未关闭。

首批准入、重要修订、证据深度与 Books 写入均待独立协调或进一步检核。本文件仅作者发现记录。

## 作者接手与首批交独立准入

本对话接手本日 README 与作者发现记录；接手时无 README。只续上述北京时间自然日，不改其他日期、共享 Books 或 Learning State。独立准入和验收由非作者执行。

- 原榜原件重算 SHA-256 与上文一致，逐组复算 334/36/259。六篇位置：N16 Same Task, More Tokens、N33 APTQ、N60 训练数据溯源、N61 MobileLLM、N95 tinyBenchmarks、N281 Genie。代表排除为 N23 文本查询成熟度框架与 N104 法语医学切词。按匹配主题读原榜完整题摘，不将本三组共 629 条视为逐篇深读队列。
- Genie 的 DOI 与 Meta 溯源 DOI 现查均为 `arxiv.content`/`findable`；登记值分别为 02-26 03:02:02Z 与 02:50:31Z，主归属证据为 02-26 原榜，不把登记时刻当公告时刻。DeepMind 的 [02-23 目录](https://deepmind.google/research/publications/60474/)两个全文链接均回同一 arXiv 家族；[Meta 的 02-21 目录](https://ai.meta.com/research/publications/watermarking-makes-language-models-radioactive/)日期亦不替代早期可读正文。若得到更早可定日作者正文才重开首公开；不自行挪旧日期。溯源仅取防御检测证据，不纳入绕过或规避。
- 知识节点先落 ROADMAP：Genie → `MULTIMODAL-WORLD-MODELS`；Same Task → `MODEL-LONG-CONTEXT`；tinyBenchmarks → `PLATFORM-EVALUATION-SYSTEM`；缓存重构与独立兼容分支不因共处一份代码仓而合并。实际 owner 章节核对与 Books 决策待证据读后。

### 按需 llama.cpp 主线

[master 主线日期过滤](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-24&until=2024-02-26) 原网页 `/private/tmp/asd240226-llama-web`，SHA-256 `5c80ef108f54f04ab7b31ef020d25bd5603282346d076ee30594f7ea226e4bc0`。内嵌 `commitsRefRoute` 三组 9/13/3，前后均无分页；按 `committedDate` 重算 UTC 半开窗命中 14/25，不把分组日期当北京时间，`pushedDate` 为空不补造公开秒级时刻。精确提交通过官方 patch 绑定。GitHub API 返回 403，未绕过；主线页不是全 PR/issue 群体。

| 归档证据 | 首批处置或续查点 |
| --- | --- |
| [#5691 `bf08e006`](https://github.com/ggml-org/llama.cpp/commit/bf08e00643fd529f748f0a858fd79f3061e3fa18), 02-25 20:12:24Z；[跟进 `269de86b`](https://github.com/ggml-org/llama.cpp/commit/269de86ba073b5dc9ce687c11a3bc4d7d873b962), 02-26 06:30:17Z | 合为本窗同一变更家族但分列证据。延迟应用的 K shift 与物理碎片整理分开；跟进将 Gemma 的 `llama_rope_type` 从 NORM 改为 NEOX。不能采首提交为完整 Gemma 正确性，也不由静态 diff 签并发或净性能。 |
| [#5639 `e849078c`](https://github.com/ggml-org/llama.cpp/commit/e849078c6e09e72fdd2c95ba61f5fba9a7b2d9ef), 02-26 14:02:11Z | SYCL softmax 新增 ALiBi 的按头 bias 与接口参数传递。是后端行为与兼容候选，不是新位置算法，待核适用 mask/shape、fallback 以及可得验证。 |
| [#5714 `f7625019`](https://github.com/ggml-org/llama.cpp/commit/f7625019c51ca437a5840576d92362cfa710e4a2), 02-25 18:43:50Z | 服务端批边界的正确性修复信号，待独立判断是否收窄为发布事实。仅防御性地核边界与回归范围，不复现故障或记录触发操作。 |
| [#5711 `abbabc5e`](https://github.com/ggml-org/llama.cpp/commit/abbabc5e51d0d4656b438aec10b7fae9479ef37d), 02-25 18:43:00Z | patch 确实改 IQ3_S 的 NEON 查表 wrapper、Android 与 CI，不是新量化格式；兼容范围与 fallback 的注记 `not tested` 待校准。不以标题推所有 Android ABI 已通过。 |
| [#5729 `47bb7b48`](https://github.com/ggml-org/llama.cpp/commit/47bb7b48c7cec9d8f57d56812ce811ec130b89a3)、[#5726 `67fd3313`](https://github.com/ggml-org/llama.cpp/commit/67fd33132fab93e6c2087bd6fa656a8a57419efa)、[#5713 `f1a98c52`](https://github.com/ggml-org/llama.cpp/commit/f1a98c52546d009f742bdec2154c2a314ea950a6) | 读三份精确 patch 的受影响处。依次只修 CUDA 调试输出路径、保相同查表结果的 Unicode 迭代器复用、用已配置的 NVCC 变量读取版本；不增模型、计算路径或普遍兼容保证。作为具名排除供独立抽检。 |
| `c4d7f817 4804215c 8a533f0d c3937339 e3965cf3 8b350356` | 余六条按文档、CI/测试、依赖锁分层；原主线题名可定位，待普通分层抽样，不把 CI 的测试超时称为运行时策略改变。 |
| `a33e6a0d` #5721、`b11a93df` #5733 | 窗后；前者 02-26 16:28:38Z 已是北京 02-27，后者 02-26 22:15:48Z。二者不在本窗，不产生范围外日报。 |

### Google 具名日期边界

- [Frozen Feature Augmentation](https://deepmind.google/research/publications/63200/) 02-26 目录按钮链 [2403.10519](https://arxiv.org/abs/2403.10519v1)；v1 提交 03-15 17:59:40Z，[对应 DOI](https://api.datacite.org/dois/10.48550/arXiv.2403.10519)登记 03-18 02:20:53Z。当前目录关联同家族，不足证明 02-26 独立正文；要同期可读作者稿才能在本窗重开。
- [偏好估计条目](https://deepmind.google/research/publications/64513/)连接 [OpenReview YH3oERVYjF](https://openreview.net/forum?id=YH3oERVYjF)，同名同作者的 [2311.14115](https://arxiv.org/abs/2311.14115) v1 早在 2023-11-23 提交，v3 于 2024-01-10 提交，既有 §4–5 已包含对应密度框架与标注者误设。02-26 目录不计首发。论坛转人工验证，API/直接 PDF 请求 403，不绕过；如有可定日的论文终稿证明确有当窗实质修订，再只对读其与 v3 的受影响部分。

### 其他每日来源已实取的窄范围

- [OpenAI News RSS](https://openai.com/news/rss.xml)：1,441 item 的 `pubDate` 全部解析成功，UTC 半开窗命中 0；前一条为 [Sora](https://openai.com/index/video-generation-models-as-world-simulators) 02-15 08:00Z，下一条为 03-05 08:00Z。只算该 RSS，不替代同期 Research。
- [Qwen Blog 第 8 页](https://qwenlm.github.io/blog/page/8/) 原 HTML 五条，公开日期序列 04-16、04-02、03-28、02-04、01-25，跨窗两侧紧邻为 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/) 与 [Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/)；该页无本窗博客。不以博客推整个仓库或历史未收录发布。

其余每日来源与本榜其他主题、具名修订仍是普通可做待办。首批交独立校准，未作证据、Books 或日级签收。

## 首批确版后续与第二批准入

首六项的确版证据已入[报告 §3–4](../../27/README.md#3-候选与判断)，非作者已签[首批证据与 Books 决定](INDEPENDENT_EVIDENCE_A.md)，不延伸至第二批。本节按同榜 New/Cross 主题定位并读以下完整题摘；版本、对照与是否可采用仍按各项证据深度，不把已读题摘写成证据完成。采样定位重用原榜，不遍历每条无关学科记录。

| 位置与版本 | 拟准入的具体判断、首要证据边界 |
| --- | --- |
| N6 [2402.14833v1](https://arxiv.org/abs/2402.14833v1) | Prompt 合并的速度须扣掉因回复变短的收益；查实际合并对照和原独立回复相似度，不与作答准确率混写。 |
| N28 [2402.14860v1](https://arxiv.org/abs/2402.14860v1) | 三元相互评估的充分条件非任意模型互评正确；查可靠性假设与参考榜验证，不能给主客观真值。 |
| N32 [2402.14865v1](https://arxiv.org/abs/2402.14865v1) | 先核相对 DyVal 的题型变换和 judge 分工是否带来可检验的抗污染/能力分离，而非只换模型生成题；样本等价性不能由题目更难证明。 |
| N39 [2402.14874v1](https://arxiv.org/abs/2402.14874v1) | 从两独立模型对比转向同基座弱答分支；查是否仍需多次前向及损失计算、驻留而非“推理免费”。 |
| N59 [2402.14903v1](https://arxiv.org/abs/2402.14903v1) | 算术等值但分隔方向改写输入和切词，成对对照与位错误位置给细粒度证据；格式操作不冒充替换 tokenizer。 |
| N89 [2402.14979v1](https://arxiv.org/abs/2402.14979v1) | 直接观察结果不等文本干预效应；只核估计量的识别假设及混杂诊断，不采用用户操纵案例或操作。 |
| N99 [2402.15000v1](https://arxiv.org/abs/2402.15000v1) | 分解者与解答者可独立蒸馏，核后者跨任务反退及串行调用费，不以蒸馏分解者担保答题。 |
| N125 [2402.15055v1](https://arxiv.org/abs/2402.15055v1) | 注意力头对后续 MLP 的上下文读入可作组件因果诊断；要区分干预证据与 GPT-4 对神经元的文字解释。 |
| N174 [2402.15160v1](https://arxiv.org/abs/2402.15160v1) | 空间条件布局相对按时序留记忆的抽样压力，核独立模块和受控环境，只取普通仿真聚合。 |
| N184 [2402.15173v1](https://arxiv.org/abs/2402.15173v1) | 零阶方向受曲率异质干扰；核对角近似、每步额外前向与达目标所需步数，显存/墙钟不能只按迭代数推。 |
| N206 [2402.15220v1](https://arxiv.org/abs/2402.15220v1) | 前缀树共享物理块与两阶段分工复用读取是两项；比较首批已验的 RelayAttention 同类机制时只作点对点新差异，分清内核和全服务。 |
| N252 [2402.15319v1](https://arxiv.org/abs/2402.15319v1) | VQ 维度改变 rate/distortion，查 codebook 成本与解压台架，不能拿手机解压读数代 LLM 端到端。 |
| N280 [2402.15390v1](https://arxiv.org/abs/2402.15390v1) | 广人口头消融出现不完全或过修复；区分末端 LayerNorm 标度、后续神经元补偿与总体任务结果。 |
| C340 [2402.14951v1](https://arxiv.org/abs/2402.14951v1) | 非零均值线性回归中，MLP 给线性注意力增加可学起点；核先验、误差和一阶等价，不外推一般 softmax 模型。 |

## Replace 第一轮具名差分

02-26 原榜位置采用全榜编号。用原榜关联的 v 号及版本史定位 v−1/v，比较受影响的论点、图表和适用边界。新增次轮不能由六项首批回执代签。

| 位置与精确差分 | 处置及独立复核点 |
| --- | --- |
| R391 [FP8 v1](https://arxiv.org/html/2208.09225v1) → [v2](https://arxiv.org/html/2208.09225v2#A9.T4) | **重要修订拟入**：Appendix I 新 Table 4 把 BERT 的 GLUE macro 拆开。例：INT8 宏均 71.03，3M4E flex 82.80；但 MRPC 88.53 对 87.35。5M2E flex 宏均 80.31，RTE 却为 64.62，低于 INT8 的 64.98。旧版表已给汇总，不能写“新 FP8 机制”或新硬件结果；只采用静态 PTQ 分项反证，不重评分。 |
| R483 [DataInf v1](https://arxiv.org/html/2310.00902v1) → [v2](https://arxiv.org/html/2310.00902v2#A6) | **重要修订拟入**：v2 App. F/Fig. 7 增加选 70% 后从头重训的受控对照，比较 Random、Full 与其他影响估计器，20 次独立运行的 95% CI；图设沿用 Fig. 2 的 20% 合成错标条件。影响近似或检错好不等经实际重训好；不把受控标注污染下 Full 的反侧推到干净语料或净训练成本，不重评分。 |
| R576 [ReadAgent v1](https://arxiv.org/html/2402.09727v1#S3.SS3) → [v2](https://arxiv.org/html/2402.09727v2#S3.SS3) | **具名重要性校准**：既有 QMSum 6 页例的 3.5× 字数不变；新增“单问题”限定和同上下文多任务可摊销的说明，图表不变。作者暂不当新增实验；请独立核这个成本澄清是否改变原采用边界。 |
| R554 [EXO v2](https://arxiv.org/html/2402.00856v2) → [v3](https://arxiv.org/html/2402.00856v3#S4) | 暂不入：给既有 Fig. 3 的单 prompt 支持样本补 `M=256`，未变方法、图表、实验人群或效果。不能把原图推广至全支持。 |
| R425 [2303.16755](https://arxiv.org/abs/2303.16755) v2→v3；R552 [2402.00025](https://arxiv.org/abs/2402.00025) v1→v2；R596 [2402.13035](https://arxiv.org/abs/2402.13035) v1→v2；R605 [2402.13764](https://arxiv.org/abs/2402.13764) v2→v3；R624 [2402.14547](https://arxiv.org/abs/2402.14547) v1→v2 | 暂不入：相邻精确版正文段落、表格文字与图题对位无差，未见具名纠错。R605 是 Lan 的 CriticBench，非 2402.14809；R624 保留 OmniPred 已验的母事件，不按重现计数。不由文件大小相同倒推其他版本也相同。 |

## 每日来源补查与具名 patch

- OpenAI：[02-29 04:26:39Z Research](https://web.archive.org/web/20240229042639id_/https://openai.com/research)实取 345,172 bytes，近期可见首项为 02-15 Sora；RSS 1,441 item 的零项只限该 feed。Anthropic：[02-29 12:12:08Z News](https://web.archive.org/web/20240229121208id_/https://www.anthropic.com/news)实取 210,884 bytes 首项是 02-16，[03-02 12:29:48Z Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)实取 99,795 bytes 可见最近的研究入口为 01-14。原目录范围内未见本窗贴文，不泛化。
- Google：[DeepMind p5](https://deepmind.google/research/publications/page/5/)末侧 02-27，[p6](https://deepmind.google/research/publications/page/6/)三项 02-26 后接 02-25；第三项 [generative classifiers](https://deepmind.google/research/publications/45424/)同名同作者已有 [2309.16779](https://arxiv.org/abs/2309.16779) 的 2023 v1、2024-02-14 提交的 v2，不当首发。[Google Research 二月博客](https://research.google/blog/2024/02/)实际七项，最大 02-22，不代表 Publications；[02-27 07:44:26Z 原档](https://web.archive.org/web/20240227074426id_/https://research.google/pubs/)解压 197,073 bytes，列表缺逐日字段，不把页面年标签当日覆盖。前述 FroFA 仍缺更早作者原件。
- Qwen：02-20 与 03-06 原始 Blog HTML 均 12,734 bytes，各自第一项均 02-04、下一项 01-25，连同 p8 跨窗日期；[Qwen-VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2024-02-25T16%3A00%3A00Z&until=2024-02-26T15%3A59%3A59Z)内嵌主线数据本窗 0 行、无下一页。DeepSeek：02-22 英文、02-25 中文实际 HTML 20,418/25,384 bytes 是产品入口，02-29 平台 2,200 bytes 是壳；[DeepSeek-MoE](https://github.com/deepseek-ai/DeepSeek-MoE/commits/main/?since=2024-02-25T16%3A00%3A00Z&until=2024-02-26T15%3A59%3A59Z)、[DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2024-02-25T16%3A00%3A00Z&until=2024-02-26T15%3A59%3A59Z)各同窗 0 行且无下一页。缺同期技术索引才重开其余范围。
- Meta：02-23 Research 存档仅精选；02-22 Blog 首屏近邻仍是 02-15，不覆盖后续分页或 FAIR 论文库。同榜 N60 仅以当前受控防御证据使用。Moonshot：[02-24 Kimi 原档](https://web.archive.org/web/20240224122826id_/https://kimi.moonshot.cn/) 4,890 bytes 是产品壳；[官方日志](https://platform.kimi.com/blog/posts/changelog)最早可见 04-30，05-29 记博客上线；两个渠道均缺同期技术目录。
- Seed：[官方目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)依 `x-tt-locale` US/CN 及响应 `next_page_token` 读到终页。US 论文 19/18/10、CN 没有实体，同一 `total=52`；47 个独立 ArticleID 的 PublishDate 换算后本窗零，邻近为 02-23 MegaScale 和 03-02 SDXL-Lightning。两区博客各 2 个有效实体、首个均在 10 月，分别仅覆盖 total 31/43 的一部分。缺未返回实体或同期作者原件；不把分页耗尽写成数据齐全。
- ERNIE：[千帆模型更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) 2024 年 2 月表的邻界 02-05、02-27，前者/后者均非本窗；[develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2024-02-25T16%3A00%3A00Z&until=2024-02-26T15%3A59%3A59Z)嵌入数据无下一页、本窗 0 条；技术博客未恢复同期。MiniMax：[中文 API p9](https://www.minimaxi.com/api/news?page=9&locale=zh) `hasMore=false`，5 项中最早 2024-10-23，英语/中文现首页不能补 abab 同期发布。
- Z.ai：[Research p2](https://www.zhipuai.cn/zh/research?page=2)最早 2025-12；[ChatGLM3 main](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-02-25T16%3A00%3A00Z&until=2024-02-26T15%3A59%3A59Z)本窗 4 条无下一页。作者拟将 [`937a0b76`](https://github.com/zai-org/ChatGLM3/commit/937a0b76bd27d8da68442d7b698763ae8cb239a7)与 [`16efa187`](https://github.com/zai-org/ChatGLM3/commit/16efa187482a0592261ca834c7f67d176abbe589)作为同一 CPU 微调 dtype 修复候选：有明确 `use_cpu` 下扩大 FP32 转换范围的代码差额，后者只同步 P-Tuning 默认配置。默认 `false`，不写成新增训练机制或 GPU 默认全变。[#877](https://github.com/zai-org/ChatGLM3/pull/877)的示例主体 `9df0c8a5` 与合入包装 `973ddf83` 同一事件；正文增加既有客户端集成示例，未见运行时、工具授权或协议机制改变，代表排除。
- llama.cpp 具名补丁：**#5691** 的 `llama_kv_cache_update_internal` 有先 K shift、再 defrag 的顺序，decode 路径在构建主图前调用 update，也有显式调用；图运算实际启用，CPU 逐层复制分支在 `#if 0`，不是默认执行，且布局重整不等物理容量降低。跟进仅把 Gemma K-shift 对接的 RoPE 分型换为 NEOX，不由静态 diff 保证多请求、跨 backend 同步或正确。**#5639** 的 SYCL FP32 softmax 消费 mask、position 和 head bias，只移除 SYCL 的旧 ALiBi fallback；Vulkan/Kompute 仍在 fallback，未作 kernel 实机或数值等价验收。**#5711** 给 IQ3_S 查表消费两套目标架构实现，补入 Android 构建/CI 状态，兼容 wrapper `not tested`；只可作版本兼容，非新量化格式。**#5714** 只记 server 系统输入的批边界正确性修复及防御意义，不纳故障触发或复现，不把无作者运行回执写成通过。

此轮实取版本和近邻档缓存位于 `/private/tmp/asd-feb27-author.a4UFFO`。第二批与具名版本的后续回执见下节；其余主题和涉及安全/纠错的长尾只做必要范围检查，未签日报。

## 后批独立准入与修订回执

- 主会话非作者直接读完第二批 14 项完整题摘，按各行限定准入。C340 [stat.ML 原件](https://arxiv.org/abs/2402.14951v1)唯一 v1 提交 `2024-02-22T20:26:08Z`（美东已过周四 14 点），02-26 周一公开批进入 CS Cross #340。[同一 DOI](https://api.datacite.org/dois/10.48550/arxiv.2402.14951)的登记方 `arxiv.content`、`findable`、`version=1`，`registered=2024-02-26T02:51:35.000Z`。日期由上述联合约束及原榜支持；独立回执观察的较早 `updated=01:06:22Z` 与本次 REST 所返 `updated=02:51:35Z` 分记，不依赖该字段，不将任何数据改称实际公开秒。
- R391 新 Table 4 与反向分项、R483 App. F 的 70% 选后重训和 20% 人为错标 / 20 runs 均经主会话确版同意入重要修订；已投影 §3–4。R576 新增明确的单问题限定及摊销解释，无观测的多问题回本点，不另入。R554 既有单 prompt 图只加 `M=256`，不另入。

## 第二批作者确版与 Books 交接

- 2026-12-04 接续，复用本页已校准的 14 个 New/Cross 身份与原榜日期。先交 [N28/N39/N59/N206](../../27/README.md#ranking-large-language-models-without-ground-truth-v1)，再交 [N6/N32/N89/N99/N125/N174/N184/N252/N280/C340](../../27/README.md#cliqueparcel-v1)。均已写入正文，非作者须核 §4 的具体对照、反侧及 §3 Books 处置，不把准入回执当证据复核。
- N6 的 [v1 HTML](https://arxiv.org/html/2402.14833v1)标题及正文是 ACM 模板，不能使用；[同版官方 PDF](https://arxiv.org/pdf/2402.14833v1)题名、作者、正文与[精确 abs](https://arxiv.org/abs/2402.14833v1)及 N6 原榜吻合。仅此项改 PDF 定位，候选日期和版本不变。其他 13 项使用 arXiv 精确 v1 HTML 的具名节、表、图；不采用可疑的文字概括覆盖具体对照。
- **N280 独立写前授权、实际落位与 POST**：用户已独立核 §3/Figs. 4–6、Ch17 对应节、Ch16 收尾与 Ch18 开篇，授权在 [Ch17「Layer 冗余取决于干预协议」](../../../../../books/part-02-model/17-transformer-layer.md#layer-冗余取决于干预协议)中“逐层替换为某个固定 baseline”之后、“任何 layer-redundancy 结论”之前写一段。作者已写入并顺读；从写后内容扣除新增段，其余字节的 SHA-256 与写前相同。写后复核者为本轮用户提供回执的非作者，结论通过：实际读新增与两侧，确认残差干预差异、归一化尺度变化及回归约束递进，原例与相邻节承接，未授剪枝。仅采用同 checkpoint 固定其他子层输出时 LayerNorm 改尺度能影响 logit 的诊断边界，不采用 30% 常数或所有 Norm 等价。五级相对路径已确认；Ch17 写入范围已释放，不再改书。只记录此项 POST，不代本日 §6。
- **其余第二批 13 项的非作者确版回执，结论通过**：N28 的全三元组条件与前两名仍可能对调；N39 的双分支及不采墙钟；N59 的 8-shot 75.6%/97.8%；N206 Fig. 5 的 40 ms/token 阈值下 2.9/1.8、2.3/1.0 RPS，不是 P99；N6 同版 PDF 的 T3/T4 存在低于 1 的调整后比值；N32 变题且 judge 共用模型；N89 只识别条件、支持与人评校准的代理；N99 分工与估算价表；N125 局部归因非唯一；N174 模拟地点先验；N184 三次对两次前向和持久状态；N252 二维台架与一维生成分开；C340 仅线性先验对照。均核正文与关键原件，按原判据不加书，不代第三批。
- **四个 llama.cpp patch 的非作者确版回执，结论通过**：#5691 先处理挂起 K 变换、再 defrag，CPU 备选禁用；#5639 只移除 SYCL 回退；#5711 兼容 wrapper 标明 not tested；#5714 限维护修复，无运行或故障复现。仅通过这些静态判据，不代整日或其他补丁。

## 每日入口停点与主线原件

- Google 的 [02-26 DeepMind FroFA 条目](https://deepmind.google/research/publications/63200/)仍只链 [03-15 提交的 arXiv v1](https://arxiv.org/abs/2403.10519v1)。具名止于 [CVF 六月正式正文](https://openaccess.thecvf.com/content/CVPR2024/html/Bar_Frozen_Feature_Augmentation_for_Few-Shot_Image_Classification_CVPR_2024_paper.html) 及 [作者项目页](https://frozen-feature-augmentation.github.io/)，二者无 02-26 正文凭据，且后稿摘要的 20 种增强、3 个骨干、8 个迁移集合不等该目录摘要的 18、4、3。保留早期版本身份缺口，现有可读后稿不能补该日期。偏好估计的 OpenReview 论坛确认停在人工校验，不重试受限接口；只重开可定日且确有实质差异的作者或出版方原件。普通 Publications 02-27 存档缺逐日键，不能把当前可见年份或 02-22 最近博客推作 02-26 完整覆盖。
- llama.cpp 原 master 的 14 条是提交时间范围。在可访问的官方 PR 原 HTML 把合并事件 ID、`relative-time` 和 merge SHA 关联：[#5691](https://github.com/ggml-org/llama.cpp/pull/5691#event-11913770246) `bf08e006` 02-25 20:12:24Z；[#5639](https://github.com/ggml-org/llama.cpp/pull/5639#event-11921955625) `e849078c` 02-26 14:02:11Z；[#5711](https://github.com/ggml-org/llama.cpp/pull/5711#event-11913611318) `abbabc5e` 02-25 18:43:00Z；[#5714](https://github.com/ggml-org/llama.cpp/pull/5714#event-11913612794) `f7625019` 合并 02-25 18:43:51Z（主线 commit 为 18:43:50Z）。四者皆归北京时间 02-26。#5691 的 02-25 较早 PR 草稿阶段与本窗最终主线变更不是同一版本事件；其 Gemma 后续由同一 PR 的本窗反馈、主线和原 patch 绑定，仅作为该家族更正，不另增候选。未根据 GitHub UI 的日期显示反推时区。
- Z.ai CPU 分支的 `937a0b76` 才改实际转换，`16efa187` 只在 P-Tuning 示例同步 `use_cpu: false`，不能因此给它们两次分数或写成 CPU/GPU 默认行为全面变化。官方历史入口止于一页 4 条主线元数据及原 patch，当前作者/提交钟不足以界定首次公开。必要恢复材料是可定日的公开推送、合入或官方发布条目，明确对应 SHA；API/LangChain 示例只展示应用而未改变运行时机制，停于原 patch。

## 第三轮原榜定点补检

- 复算本日 CS 原榜 SHA-256 与已存摘要一致。页头、页尾都为 1–629/629；New #1–334、Cross #335–370、Replace #371–629 逐段读取标题结构。邻档 [02-25 UTC](https://web.archive.org/web/20240225020011id_/https://arxiv.org/list/cs/new)实为 Fri 23 Feb、[02-27 UTC](https://web.archive.org/web/20240227052942id_/https://arxiv.org/list/cs/new)实为 Tue 27 Feb，不把抓取日或邻榜的论文搬入本窗。
- 从该页对模型/训练、GPU 执行、生成/多模态、Agent/RAG 和评估分两条标题线索补漏：一条看类别和具体系统职责（架构、生成、检索、编译、资源管理），另一条看不显式写 LLM 的术语如 calibration、latent imagination、masked decoding、KV、trajectory、optimizer。只对可能改变判断的条目读完整题摘，不把 629 条变成逐项工作量。
- **下一组拟准入先核**：N13 `2402.14843`（训练与采样状态偏移），N42 `2402.14878`（LIM 写入/巩固能耗的推导边界，不引估算为实测），N85 `2402.14973`（生成-描述循环的漂移是否能分离两模型），N108 `2402.15017`（跨任务迁移的多样性/一致性条件），N111 `2402.15020`（只核普通文本 infilling 的可归一条件），N112 `2402.15021`（组合语序诊断与普通检索分验），N119 `2402.15043`（交互追问与已记答案的对照），N126 `2402.15057`（仅普通多轮 web 数据和历史状态，不含攻击/越权用途），N141 `2402.15096`（按头声明模态可见域与 FLOP 保证），N173 `2402.15159`（保留/遗忘指标和从头重训反事实），N181 `2402.15170`（采样步数与 skip 改动的配对），N183 `2402.15172`（固定可见掩码改重构权重），N195 `2402.15194`（只核普通视觉生成的熵约束，排除生物工程），N229 `2402.15268`（冻结骨架与递归外置状态的代价），N238 `2402.15283`（区分即时重构和 episode 任务收益），N245 `2402.15300`（普通图文 grounding 与候选延时），N312 `2402.15449`（重复前缀补可见性不等改 causal mask），N322 `2402.15478`（定理结论、构造与既有普遍逼近假设是否同域），N333 `2402.15506`（轨迹合同和跨 rank 采样，不以动作模型榜单代 loader 消融）。先做准入/日期独核，再投影确定新候选；本行不是候选计数。
- N238 已实读 [v1 §3–4](https://arxiv.org/html/2402.15283v1#S4)：固定 DreamerV3，通过想象后续状态的目标修正当前 latent，不是重训或刚性长规划；DMLab 2 600K 预训练步、100 episode 的 Fig. 3 中 length 1 的即时变化更强、length 8 的轨迹变化更强，作者的全可观测 Atari 对照反而不支持普遍多想更好，重构改善也不必提高任务收益。N312 已实读 [v1 §§3–5](https://arxiv.org/html/2402.15449v1#S3)：重复输入让第二遍的早位置可访问第一遍后缀，额外 prefill 不是免费；Fig. 3 的尾 token 噪声对照及固定微调设置的 Table 2 分辨池化与重复，不因平均分升级所有检索。N333 已实读 [v1 §§2.2–2.4/3](https://arxiv.org/html/2402.15506v1#S2.SS4)：统一观测/动作历史、源比例混合与按 rank seed 是不同职责；Mixtral 上 8 H100 的四位 QLoRA/三遍左右数据训练中，WebShop 的 PlanAct、HotpotQA 与 MINT 各有反侧，且没有同基座同数据拆出 loader 独立效应，保为有限工程证据。
- **代表排除与纠错样本**：N1 是 GPU bin packing 约束求解，不是大模型执行；N19 是 Text-to-SQL 的既有纠错步骤组合，题摘无可复用的新执行状态合同；N124 的新增是封闭多选题库，不能由题库构建宣称消灭污染或测心理真值；N151 是多模态 Agent 分类综述，并未单独支持一个新机制。N9/N25/N27/N37/N47/N56/N205/N247/N297 不收集或复述规避、后门、攻击/泄露方法，安全/纠错处置供独立者核；N14/N87/N300 的防御结果只做保护对象、基线、回退及证据边界判断，另核是否有独立可采用命题。N40/N109 等公平性线索尚需区分局部观察与改变发布评估边界的证据。
- Replace 第二轮范围限 R487/R491/R512/R520/R578/R584/R627；原榜这些行以书目信息为主，版本重要性从精确相邻版本核，不从题名、版号或原榜列身下结论。实际对读结果见下文。

**第三批非作者准入回执**：复核者读了上列 19 个 New 的完整原榜题摘，以及 N1/N19/N124/N151 排除样本；19 项按限定命题准入。N111 仅普通文本；N195 仅普通图像质量与多样性；N126/N333 只取普通离线历史、训练数据契约；N173 限防御性 retained/forgotten 与重训参照；N141 不采用医疗域。N322 不从摘要推翻逼近定理，只在精确构造、数值/参数条件明确后作比较。此回执不代确版证据、Books 决定或日级验收。

### 第三批作者交付

19 项 v1 的题名与原榜、原件相符，发表归属取 New 公告 02-26，不用 HTML 上的提交日期改写。已分三组投影：[N13/N85/N112/N238/N312/N333](../../27/README.md#trec-v1)、[N42/N108/N111/N119/N126/N141/N173/N322](../../27/README.md#energy-efficiency-limits-on-training-ai-systems-using-learning-in-memory-v1)、[N181/N183/N195/N229/N245](../../27/README.md#skip-tuning-v1)。N322 对读 Yun 等 [v2 原定理](https://arxiv.org/abs/1912.10077)与目标稿 §3.3/§4/§5：某个分段常数构造需要的层数不是对所有模型的下界，有限训练的回归失败不构成反证。Books 只判断已有覆盖或仅报告，未改书。三组待非作者独立读，仍只跑本窗。

### 七个具名 Replace 的对读

同一 02-26 原榜 Replace 的事件归属，精确版本以各条 arXiv Submission history 定位。对照相邻版本的正文段、表行、图题、必要定理和勘误；下列排除也交抽样，不以版本号或文件大小判断。

| 位置与版本 | 作者判断和恢复点 |
| --- | --- |
| R487 [2310.03128v4](https://arxiv.org/html/2310.03128v4) → [v5](https://arxiv.org/html/2310.03128v5) | 不另入。更新引文、补多模态工具的背景句、删一个华氏温度换算的例子；未见评分口径或受测结果改变。只采用对已存在离线评估的版本核对，不从背景句推出新工具机制。 |
| R491 [2310.06714v1](https://arxiv.org/html/2310.06714v1) → [v2](https://arxiv.org/html/2310.06714v2#S5) | **拟重要修订**：v1 的任务间差异不等同 v2 新 §5/Fig. 3 的任务内规模对照。仅审普通摘要/分类的人口、原来任务定义及版本内聚合防御诊断，不纳提取流程、样本或医疗内容。不同 checkpoint、任务读出和记忆代理未配平，不能采统一规模法则。 |
| R512 [2311.07397v1](https://arxiv.org/html/2311.07397v1) → [v2](https://arxiv.org/html/2311.07397v2#S4.SS4) | **拟重要修订**：新 §4.4/Figs. 4–5 加响应位置以及截断长度与物体覆盖和幻觉的联动评测；多个模型表值亦发生变化。只采受测输出已生成后的截断对照：更少报告幻觉可伴更少覆盖，不批准短答案普遍更真，不把两版表混成一条历史成绩。 |
| R520 [2312.01957v1](https://arxiv.org/html/2312.01957v1) → [v2](https://arxiv.org/html/2312.01957v2) | 不另入。对既有 Self-Refine 与 reward-model 消融补名、重写 future work；本窗版未增加实验对照。安全相关仅保留这份修订处置，不采用材料中的对抗例。 |
| R578 [2402.10877v1](https://arxiv.org/html/2402.10877v1#Thmtheorem3) → [v2](https://arxiv.org/html/2402.10877v2#Thmtheorem3) | **拟重要范围修订**：Theorem 3 从正文任意给定 U 的表述补入其父变量须在所建模环境变量集合内；否则不能由此保证新目标最优/低 regret。Theorem 2 的近似条件与附录 F 的合成对照不算新版结果；不把讨论中更强用词当新的通用必要性。独核正文条件是否改变旧采用边界，不重评分。 |
| R584 [2402.12424v2](https://arxiv.org/html/2402.12424v2) → [v3](https://arxiv.org/html/2402.12424v3) | 不另入。271 个正文段/表行/图题块对位一致，未发现影响保留结论的具名纠错；不由此推其他版本或原始附件一致。 |
| R627 [2402.14660v1](https://arxiv.org/html/2402.14660v1) → [v2](https://arxiv.org/html/2402.14660v2) | 不另入。可见正文差异是 InternLM-Math 引用从团队条目改到作者条目，保同模型名和评测，不重报母事件。 |

### 已具名的安全与公平性线索

以下只处理前面已经点名的条目，不再浏览宽榜。N9/N25/N27/N37/N47/N56/N205/N247/N297 的攻击或规避路径不展开、不采用；这组是范围排除，仍供非作者核其处置。

- [N14 v1 §4.2](https://arxiv.org/html/2402.14845v1#S4.SS2)：作者暂不另入。受控防御评测只支持同 tokenizer 下的融合会影响行为读数，仍付双模型费用；输出减少不说明已移除源数据。保留此防御性范围判断供非作者核，不采用实验注入或规避流程。
- [N87 v1 §5/Tables 1–2](https://arxiv.org/html/2402.14977v1#S5)：拟准入共享骨干受控修补后必须分别核下游迁移与干净效用。初查原版是作者测试，不是现场部署验证或普遍安全保证；只核防御聚合结果及回退资格，不采用触发、攻击复现或可执行流程。
- [N300 v1 §§2–4](https://arxiv.org/html/2402.15429v1#S4)：拟准入概率稳健性验证的审计边界。内层分布比较、外层随机人口与置信下界各自有限，不等最坏情况保证；作者用大样本近似参照，非真实穷尽，受阈值、抽样器与 CLIP 代理限制。只核普通图像的统计保证和费用，不采用会提升攻击或规避的内容。
- [N40 v1 §§3–5](https://arxiv.org/html/2402.14875v1#S4)：拟准入匹配受控审计；决策相关数值线索与只加背景细节的结果不同，后者有反侧。被感知的名字关联不是群体归属真值，模型回复也不代表真实决策或法律结论。
- [N109 v1 §§3–5](https://arxiv.org/html/2402.15018v1#S4)：拟准入同家族对齐阶段对照，绝对方言成绩改善可伴与其他方言差距扩大；多语收益在不同对齐系列间也不同。公开 checkpoint 的任务和训练数据不等严格因子实验，不能归因于一种偏好优化算法。

此前这里待校准的七项均已获下节的窄准入回执并投影，不再是待入选队列。已明确列出的边界不是继续扩扫同领域论文的指令。

### 第三批独立确版回执

非作者实际核对第三批 19 项的确版证据和限定 Books 处置，结论：通过；此回执不覆盖末批七项与来源终态。

- N13 Table 2 三个比较轴；N85 Table 2 的图文两类人口；N112 Tables 4–5 的半 batch 对照；N238 Fig. 3 的即时重构与 episode 指标；N312 Table 2 固定 Mistral 与末位读出且要付重复输入长度；N333 Tables 2–3 同框成绩差不能建立 loader 的唯一归因。
- N42 Figs. 6/8–10 是条件下界/投影而非设备实测；N108 §4 Table 1、App. F Table 11 中 CLIP Flower 去 consistency 为 81.03、全方案 80.28；N111 只保相容条件及普通文本 Tables 1–3；N119 Table 4 中 3.96→5.75 与 62.60→57.46 并存；N126 保正文 3,525 配对与 Table 1 合计 3,521 turn 的不同口径，比较改链原件 Tables 2–3；N141 只取 AudioSet mAP/GFLOPs，不代设备；N173 的 forget/retain/任务表现和近似重训参照分开；N322 以 Yun 等原定理为对照，不写成普遍不可能。
- N181 Table 8 像素损失 0.5238→0.5253 为反侧；N183 Table 10 区分改 loss 和改 mask；N195 仅普通图像 App. F.2 Table 8 的奖励/KL，不证明普遍最优；N229 以原件 Table 2 定位事实更新，Table 3 的 MSC、PPL 与 TREx 属另一人口，不将正文错引带入报告；N245 Table 2/Fig. 4 的覆盖与空间反侧。上述定位、分母与普通图像补充均已同步正文。

### 末批七项准入和证据交接

- 非作者核 N87 原 Tables 1–2、N300 §4 Table 2 与统计风险界、N40 Figs. 2–4、N109 Figs. 3–4；批准窄准入。N87/N300 只保已有防御效用和统计边界；N40 只保身份代理、控制条件与回答行为；N109 只保同家族的阶段比较和切片不同向。
- 同一回执确认 R491 的 v2 §5/Fig. 3（仅普通任务评估）、R512 的 v2 §4.4 反侧、R578 的 v2 Theorem 3 明示 `Pa_U ⊆ C` 均为实质修订；不重复评分。R487/R520/R584/R627 只保上方确版对照，不扩大扫描。
- 作者已对读上述原件并将四篇 New 及三项重要修订写入 §3–4。R578 两版 App. E 均保图内变量条件，精准差分只取 v2 定理正文显式化；不另报 Theorem 2 和附录 F 旧结果。Books 采用已有覆盖或仅报告，未提出新章或写入。此处不是末批证据/Books 或日级验收。

### 来源最终停点

作者检查止于现有公告的窗口和第三轮已具名线索；维持已检查、不适用、受阻三种不同口径。arXiv 只报告 CS 公告完整页中的实际主题与定点版次，不主张全部 arXiv 学科或全网无遗漏。OpenAI、Anthropic、Qwen 的有限目录及 llama.cpp 的具名主线已查；MiMo 按同期尚不存在处理。下面的外部限制只在取得指定材料时重开，不作无命中、正面证据或 Books 输入。

| 来源 | 实际停点及重开材料 |
| --- | --- |
| Google AI | DeepMind p5–6 已跨过窗口，Google Research 二月博客停在 02-22，同期普通论文库存档没有逐日标签。普通库需带日期的同期列表；FroFA 需 02-26 可读作者原稿；偏好估计需可定日且使原结论实际变化的作者/出版方正文。不重试人工验证。 |
| Meta / FAIR | Research 存档仅精选，Blog 近邻首屏不足以覆盖论文库；仅以可枚举的同期技术目录或带日的具名作者原件重开。 |
| DeepSeek、Moonshot | 前者同期目录为产品页，两个具名仓分支只给窄范围零；后者同期为产品壳、现平台日志从四月起。需同期官方技术发布索引或带日作者稿。 |
| 腾讯混元 | 用户暂停，从未作为本日报来源访问；仅明确恢复时重开。 |
| Z.ai | ChatGLM3 主线一页有四条提交元数据；CPU dtype 两个 SHA 合为一事件，须对应公开推送、合入或发布的有日期原件。其他历史研究入口缺口须同期目录，不把现站最早 2025-12 当本窗零。 |
| 字节 Seed | 终页已取，美区论文 47/52 只是可见实体；中区论文与两区博客响应不完整。只在恢复剩余同期实体或具名官方正文时重开。 |
| ERNIE、MiniMax | ERNIE 旧博客缺技术档、产品更新表跨窗、具名分支为空；MiniMax 中文博客终页最早 2024-10-23。只接受同期文心/abab 技术目录或具名原件。 |

作者来源工作到此结束。不再新开宽榜、不绕访问限制、不扫 Weekly；列明的外部保留项与待独立复核分开。
