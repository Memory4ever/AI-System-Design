# Daily Research — 2024-02-23

**规范：** V3
**窗口：** 2024-02-22 ～ 2024-02-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T19:28:37+08:00

## 1. 结论

本窗 27 个家族已通过独立复核（13 项标准、14 项深入）；两处实际 Books 整合均已独立写后通过，其余为 4 项已有覆盖、21 项仅报告。CAMELoT 的合并态不是完整历史，IVA 的软回读不是跳帧，评价的选项打分不能替代实际生成。三组 ICLR 早期附件和机构档缺口按 §5 隔离，不作覆盖证明。

## 2. 来源覆盖

见[当日发现记录](../_sources/daily-20240223/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 原始状态事件与本窗 write-up；02-21 20:24:52Z Research 同窗快照、官方 News RSS 1,441 项逐条对窗 | 已检查 | 限可见 Research 索引、RSS 和具名事故；事后说明没有暴露完整实现与事故配置 |
| SRC-ANTHROPIC | Research 两份原样回放各 28 个发布日期，News 02-14/02-29 回放各 59/60 个；可见项无本窗 | 受阻 | 不是连续的新闻或独立发布档；缺能覆盖目标日的完整技术切片 |
| SRC-GOOGLE-AI | Google Research 2 月档唯一同日为 VideoPrism 解说；DeepMind 第 6 页两项逐一回源 | 受阻 | OmniPred 本窗机构全文未恢复；普通论文库不能按日重建 |
| SRC-META-AI | 02-22 10:16:01Z 同日 Research 原件是精选目录，Toolformer 精确旧稿去重 | 受阻 | 缺同期 FAIR 日级目录或能证明另外首发的具名原件 |
| SRC-QWEN | 官方历史博客第 8 页有序覆盖源日，相邻 02-04/03-28，无当日条目 | 已检查 | 仅博客切片；GitHub Releases API 403，不宣称所有 artifact 均无更新 |
| SRC-DEEPSEEK | 02-22 01:39:28Z 官方主站原件为项目入口；具名 DeepSeekMath/LLM v1 日期排除 | 受阻 | 缺同期技术发布索引或当窗具名原件 |
| SRC-MOONSHOT | 02-21 18:30:57Z 同日 Kimi 回放只含早期产品入口，现平台博客/变更表不及本窗 | 受阻 | 缺同期平台原档或公开技术正文 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不扫描 | 受阻 | 仅用户明确恢复重开 |
| SRC-ZAI | Research 当前 200，最近可定位历史回放为 2026；官方发布说明与具体 GLM 版本回源 | 受阻 | 缺 2024 年 2 月的可读正式技术档 |
| SRC-BYTEDANCE-SEED | 2024 年论文 API 英文实返 47/52、中文无实体，博客两语言各两项；复算可读实体为零 | 受阻 | 未返实体与非目录发布不作零命中 |
| SRC-BAIDU-ERNIE | 千帆官方 2024 年 2 月更新表 02-05 与 02-27 间无项；研究站与仓库是后来档 | 受阻 | 产品表不是技术史档；缺 ERNIE 同期机制正文 |
| SRC-XIAOMI-MIMO | [2025Q1 披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 2025-04 引入 MiMo | 不适用 | 来源尚未存在 |
| SRC-MINIMAX | 中文新闻 API 第 9 页到末页，5 个实体最早 2024-10-23；英文、Agent 技术博客未及本窗 | 受阻 | 缺同期归档或具名同日模型报告 |
| SRC-ARXIV | 02:26:56 与 05:18:09 UTC 同版 359/36/297；按登记主题筛、对重要差异与代表排除核原件，另 15 项增量已[非作者核正文](../_sources/daily-20240223/INDEPENDENT_COVERAGE.md#15-项作者正文投影) | 已检查 | 仅约定主题和有界筛选；三组 ICLR 修订的历史可见性缺口见 §5 |
| SRC-OPENREVIEW | [微调 scaling 的 02-06 同一论坛](https://web.archive.org/web/20240206022338id_/https://openreview.net/forum?id=5HCnKDeTws)与作者 PDF；另查三组 ICLR 论坛与 InfinityBench 匿名稿 | 受阻 | scaling 首稿及 InfinityBench 分测去重已处理；三组 ICLR 修订缺早稿附件时序，不把现稿回推 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ProPD](https://arxiv.org/html/2402.13485v1) | 2024-02-22 | 同一次 target verification 内用中间层裁后层工作，不改变最终提交责任；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#verification-可以稀疏化但-exactness-不能稀疏化)，独立写后通过 |
| [Ouroboros](https://arxiv.org/html/2402.13720v1) | 2024-02-22 | 目标验证结果反哺有界 phrase pool；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-lexical-reuse-到-verifier-state-semantic-retrieval) |
| [LongRoPE](https://arxiv.org/html/2402.13753v1) | 2024-02-22 | 非均匀缩放、长训后冻结再搜、短窗另搜；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-POSITION-ENCODING` [Ch13](../../../../books/part-02-model/13-position-encoding.md#从共同频谱到内容条件坐标)，独立写后通过 |
| [Hopper 微基准](https://arxiv.org/html/2402.13499v1) | 2024-02-22 | 以真实指令和片上拓扑限定测量层次；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体微基准工作点；Ch54 通用流量与路径原则已在 |
| [ProSparse](https://arxiv.org/html/2402.13516v1) | 2024-02-22 | 分阶段训练激活稀疏并给出不同推理执行对照；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-FFN` [Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md#从条件-gate-到可执行稀疏)，固定训练配方仅留日报 |
| [Retrieval Helps or Hurts](https://arxiv.org/html/2402.13492v1) | 2024-02-22 | 按实体/关系共同频率分层看参数记忆与检索干扰；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#扩库与缩库都必须回到指定-reader-的净收益) |
| [OpenAI 生成异常事后说明](https://status.openai.com/incidents/01JMYB5NB6F20YWVCM96ABDTC1/write-up) | 2024-02-22 | 配置特异的 kernel 数值错误已在服务生成中外显；2 + 2 + 2 = 6，纠错走必要深入 | 深入完成 | 仅报告：厂商披露未给实现或独立回归凭据 |
| [Transformer 首层预计算 v1](https://arxiv.org/html/2402.13388v1) | 2024-02-22 | 按位置编码与 FFN 依赖识别可查表的首层部分，权衡常驻字节与每步计算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限首层的形状与成本估算，未测墙钟 |
| [Do Efficient Transformers Really Save Computation? v1](https://arxiv.org/html/2402.13934v1) | 2024-02-22 | 用 DP 任务分开每层计算的稀疏化与为保持同一任务族表达力所需的尺寸扩张；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#先拆开四种能力)；定理只在日报保留 |
| [BABILong v2](https://arxiv.org/abs/2402.10790v2) | 2024-02-22 | 重要修订，不重复评分：最长长度表述改为 11M；QA3 每题最少混入的 facts 从 2 改为 4，所需支持事实仍为三条 | 深入完成 | 仅报告：口径纠正及 10M/11M 原文冲突，不采 11M 容量或性能主张 |
| [MDTv2 v2](https://arxiv.org/pdf/2303.14389v2) | 2024-02-22 | 重要修订，不重复评分：等步数逐项消融分开训练配方和长／密捷径，不重算已有架构和 1.58 FID | 深入完成 | 仅报告：保留局部图像训练对照，不改 Ch24 |
| [FlipFlop v2](https://arxiv.org/html/2311.08596v2#S6) | 2024-02-22 | 重要修订，不重复评分：新增 SFT 对照显示，减少道歉不等于减少复答反退 | 深入完成 | 仅报告：保留单底座的合成分类干预，不改 Ch29／Ch66 |
| [CAMELoT v1](https://arxiv.org/html/2402.13449v1) | 2024-02-22 | 限容量内按相似度合并、按年龄替换，改变冻结 LM 的外部键值维护；2 + 2 + 3 = 7 | 深入完成 | 仅报告：冻结模型的历史缓存分支，不作精确长窗替代 |
| [RefuteBench v1](https://arxiv.org/html/2402.13463v1) | 2024-02-22 | 把即时接受、旧题复问和迁移到新题拆成不同评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限可验证反馈，不要求无条件服从 |
| [一致性 QAT v1](https://arxiv.org/html/2402.13497v1) | 2024-02-22 | 用增强视图的一致性作为视觉低位训练的额外监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉分类局部收益和反侧，不外推 LLM |
| [Self-Attention 与 Markov v1](https://arxiv.org/html/2402.13512v1) | 2024-02-22 | 证明可辨识的是指定单头 next-token 读口，不是一般 LLM；2 + 2 + 3 = 7 | 深入完成 | 仅报告：约束模型的形式对应，不用来解释任意模型复读 |
| [ARL2 v1](https://arxiv.org/html/2402.13542v1) | 2024-02-22 | 让黑箱 reader 为 retriever 提供有针对性的相关性学习信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：标注成本及下游答案需分别验 |
| [IVA v1](https://arxiv.org/html/2402.13546v1) | 2024-02-22 | 分离覆盖全视频的粗 token 与依指令进行的中间层细粒度回读；2 + 2 + 3 = 7 | 深入完成 | 仅报告：局部准确率/回读预算案例，不等于稀疏 I/O |
| [AlgoFormer v1](https://arxiv.org/html/2402.13572v1) | 2024-02-22 | 为迭代计算分离一次性坐标变换与循环共享参数；2 + 2 + 3 = 7 | 深入完成 | 仅报告：给定目标构造与合成误差，不当作通用训练结论 |
| [User-LLM v1](https://arxiv.org/html/2402.13598v1) | 2024-02-22 | 用户编码器条件与近邻文本可分开，适配更新但丢粒度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限推荐实验，不替代权限和服务成本 |
| [MlingConf v1](https://arxiv.org/html/2402.13606v1) | 2024-02-22 | 将同一问答在不同语言上的置信读出集成，改变排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定语言/题库的排序证据，不代表概率已校准 |
| [CODIS v1](https://arxiv.org/html/2402.13607v1) | 2024-02-22 | 用去上下文和描述替代图像两种干预拆开依赖与视觉提取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：子集诊断，不批准用 caption 替图 |
| [MORE v1](https://arxiv.org/html/2402.13625v1) | 2024-02-22 | 把检索内容、提示长度和检索件数分开控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CommonGen 生成合成范例，不外推生产检索预算 |
| [SDFT v1](https://arxiv.org/html/2402.13669v1) | 2024-02-22 | 以原标签约束 seed 重新表达监督，分测目标和保持任务；2 + 2 + 3 = 7 | 深入完成 | 仅报告：留受限自生成 SFT 反例，不承诺语义/能力全保 |
| [CriticBench v1](https://arxiv.org/html/2402.13764v1) | 2024-02-22 | 反馈、对比、修正和评语核查分开量尺；2 + 2 + 2 = 6 | 标准完成 | 仅报告：窄基准诊断，不把评价员当真值 |
| [Beyond Probabilities v1](https://arxiv.org/html/2402.13887v1) | 2024-02-22 | 同模型同题不同读出选项，改变评估接口而非只改展示；2 + 2 + 3 = 7 | 深入完成 | 仅报告：受限协议反例，不认定生成映射是真实用户效用 |
| [Sample Consistency v1](https://arxiv.org/html/2402.13904v1) | 2024-02-22 | 多样本一致性可以改进置信度读出，但调用量和概率可靠性另算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：持出/预算敏感的测量结果，不作自动接受条件 |

## 4. 证据与知识整合

### [ProPD](https://arxiv.org/html/2402.13485v1)

[§4.1–4.2／Fig. 5](https://arxiv.org/html/2402.13485v1#S4)：中间 head 的 top-k 只筛后层仍要验证的路径，不接受 token；剩余路径由完整 target 验。误剪主要缩短当轮可交付的草稿前缀；避免逐候选概率的主机通信仍要付额外 head、掩码切片与候选重组开销。§5/Table 2 的 batch 4 无剪枝平均接受长度 2.46，层 1、top-k 50 为 2.26（剪枝率 79%）；不能从剪得更多推出进度更大。主对照用 greedy，7B/A6000、13B 和 33B/A100，33B batch 4、8 采用 4-bit，不推出随机采样等价或真实并发 SLO。按[独立写前复核](../_sources/daily-20240223/INDEPENDENT_SECOND.md#可采用的两个独立差额)，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#verification-可以稀疏化但-exactness-不能稀疏化)已加一段，区分**同轮 target 中途裁剪**和前置 proposal 预算、历史 KV 裁减；保留祖先、位置、完整目标提交与缺路径时的逐步推进。[实际段落独立写后通过](../_sources/daily-20240223/INDEPENDENT_BOOKS_POST.md)。

### [Ouroboros](https://arxiv.org/html/2402.13720v1)

[§2.2–2.6](https://arxiv.org/html/2402.13720v1#S2)：有界 phrase 池可回收当轮 target 拒绝的片段，但它只能在后续已成立的前缀上重新提议和验证，不能凭旧路径直接提交或复用 KV。§3 Tables 2–4 将 cold 每条重建与 warm 跨样本保池分开；Fig. 5 的 Yi-34B/6B、HumanEval、池上限 20 下，变宽不单调改善速度。额外验证、池驻留/检索、预热、数据隔离和混流收益不从作者对照代签。Ch48 的 verifier-state retrieval 已明确拒绝分支可回到提案池、最终只有 target 提交，并单独计跨请求授权和淘汰；该历史对照不改书。

### [LongRoPE](https://arxiv.org/html/2402.13753v1)

[§3.2–3.4](https://arxiv.org/html/2402.13753v1#S3) 先搜频率维的非均匀缩放和开头免插值区间；LLaMA2 示例在 128k 训练 400 步，再切到 256k 训练 600 步。第二次长窗搜索在**已长训且冻结的 checkpoint**上只换位置缩放表，不追加 2048k 训练；短窗另搜一套 4k/8k 配置。Table 6 的 Books3 长窗 PPL（20 本、256k 滑步）、passkey、短窗回归各有分母；Table 11 再加开头位置保护后，16k/32k 的 PG19 PPL 改善，而 2048k/Books3 仍为 7.08，不能把它当固定配方。按[独立写前复核](../_sources/daily-20240223/INDEPENDENT_SECOND.md#可采用的两个独立差额)，[Ch13](../../../../books/part-02-model/13-position-encoding.md#从共同频谱到内容条件坐标)已加一段，限于分阶段位置标定、checkpoint/目标窗/缩放表/切换规则的版本关系及短长窗分别回归。[Ch22](../../../../books/part-02-model/22-long-context.md#先拆开四种能力)的证据利用和系统容量仍单独判断，不改写。[实际段落独立写后通过](../_sources/daily-20240223/INDEPENDENT_BOOKS_POST.md)。

### [Hopper 微基准](https://arxiv.org/html/2402.13499v1)

[§III-B](https://arxiv.org/html/2402.13499v1#S3.SS2)区分指令、库和应用，warp 同步 mma 与 warpgroup 异步 wgmma 的操作完成延迟不等整层吞吐。DSM 方法在 [§III-D.3](https://arxiv.org/html/2402.13499v1#S3.SS4.SSS3)，§III-C 是 Transformer Engine。Fig. 8 的 ring-based copy 比的是同一 H800 PCIe 内不同 cluster 规模（含 2、4）、block 及指令并行的跨 SM 工作点，不是 GPU 间通信；Fig. 9 histogram 的较优 cluster 随 block 大小变，另受竞争和同步影响。未重跑基准。Ch54 已要求按实际流量、访问路径与共享范围估有效带宽；本项把具体拓扑和测量边界作为历史案例，不用各图曲线给 FFN 或在线推理签吞吐。

### [ProSparse](https://arxiv.org/html/2402.13516v1)

[§§3.1–3.3、4.3／Table 2](https://arxiv.org/html/2402.13516v1#S4.SS3)分开三件事：替换激活造成精确零，渐增 L1 改变训练中支持集，阈值移动再提高零比例。固定较强 L1 也能得到高稀疏，但主表有质量反侧；带移动阈值的版本未进当时的 PowerInfer/稀疏算子对照。预测非零召回和预测稀疏度衡量选择器；PowerInfer tok/s 含其实际路径，作者两阶段 GPU 单步计时只覆盖受测算子。漏选非零会改变值，精算已选项不能补回；不要拼这三种分母。Ch16 已把“已知支持集的时点、真正跳过的投影、漏选和稠密回退”合到同一决策；本文训练调度只按受测模型和预算保留，不改通用规则。

### [Retrieval Helps or Hurts](https://arxiv.org/html/2402.13492v1)

[§§3.1、4.1–4.4／Fig. 6](https://arxiv.org/html/2402.13492v1#S4)：Wiki/Wikidata 给实体与实体—关系频次代理，不是对特定模型预训练的计数。需要分开闭卷回答、BM25/Contriever/BGE 检回的实际片段、GenRead 自生成上下文与按支持条件构造的 Oracle；后者回答的是给到支持时的 reader 能力，不是线上可达召回。部分大型模型在常见事实切片被实际检索干扰，不能用频次阈值普遍关闭检索；子串答案匹配也不是逐断言证据核验。Ch76 已分初检候选、支持内容、真正交给 reader 的上下文及最后的事实核验，并以指定 reader/人口比较净收益。

### [OpenAI 生成异常事后说明](https://status.openai.com/incidents/01JMYB5NB6F20YWVCM96ABDTC1/write-up)

厂商报告特定 GPU 配置下 inference kernel 产生错误数值并传导到生成，修补后恢复是同一运营方披露，不是独立回归。初报北京时间 02-21，归因更新北京时间 02-22，本窗只计后者。kernel、GPU 型号、精度、复现配置和修复实现未披露；不推断某种采样算法或具体缺陷。Ch44 的 Decode Step 已把数值读出和最终 token 决策分开；历史披露只说明仍须独立核数值与生成回归，不写新的故障机制、不宣称复现。

### [Transformer 首层预计算 v1](https://arxiv.org/html/2402.13388v1)

New #42。[独立第二批复核](../_sources/daily-20240223/INDEPENDENT_SECOND.md)确认 §§1–3：按词 ID 预存只依赖 embedding 的首层 Q/K/V，读出后才给 Q/K 施加该位置的 RoPE。并行 FFN 共读 embedding 可另建表，串行 FFN 消费 attention 新值则不可。§3 对 Pythia、Mistral 和假设中的并行 Mixtral 比较原权重与额外查表字节，不是实测时延。少做投影的收益取决于词表规模、驻留及带宽，有限首层工程案例仅留日报。

### [Do Efficient Transformers Really Save Computation? v1](https://arxiv.org/html/2402.13934v1)

New #322。[独立第二批复核](../_sources/daily-20240223/INDEPENDENT_SECOND.md)区分两类结果：[§4.2](https://arxiv.org/html/2402.13934v1#S4.SS2) Theorem 4.2 在对数精度、常数深度和头数、指定 sparse/linear 架构（稀疏块长与输出序列长度的平方根同阶）下，给出宽度随输出长度增加的构造，总计算仍可达到标准注意力的二次上界。Theorem 4.4 的宽度下界另限 regular DP 和输出、输入长度同阶，论证是信息瓶颈，不是 GPU 时间下界。§5 的受限算术/局部依赖有可获益分支，不推广到任意线性或混合状态。[Ch22](../../../../books/part-02-model/22-long-context.md#先拆开四种能力)已分别处理容量与任务能力；不把算子变便宜当成等任务成本必降。

### [BABILong v2](https://arxiv.org/abs/2402.10790v2)

Replace #656。[v1 Table 1](https://arxiv.org/html/2402.10790v1#S2) 与 [v2 Table 1](https://arxiv.org/html/2402.10790v2#S2) 对读：QA3 仍是需要三条 supporting facts 的任务，改的是每题最少混入的 facts，从 2 改为 4，最多仍为 320。v2 标题、摘要及 Fig. 1 图注改称 11M；但 §5 仍描述 1M/10M 对照，附录 A 明载整套测试集只用于至 1M，10M 只报告前 100 项，未公开可对应到 11M 的独立实跑。[独立第二批复核](../_sources/daily-20240223/INDEPENDENT_SECOND.md)只采评价口径修订；若找回同 seed、同生成配置和 11M 原始运行，再定点重开。不能把 10M 子集与 1M 整集等量比较，也不改 Books 的性能或容量判断。

### [MDTv2 v2](https://arxiv.org/pdf/2303.14389v2)

Replace #450。[v1](https://arxiv.org/pdf/2303.14389v1)已有掩码 latent 建模；v2 §3.4、§4.4 的新增对照才是此处证据。Table 6 在 MDT-S/2、600k 迭代下依次叠加 Adan、MinSNR、较宽的 mask 比例，再改宏结构和 decoder 位置，FID-50K 由 50.26 经 43.82 恰到改变结构之前，最终为 35.67。Table 8 从 43.82 加 encoder 长捷径到 41.12，再加 decoder 密输入捷径到 38.41，增加 decoder 深度后到 35.67；密捷径让 decoder 访问原带噪片段，与给出干净目标不同。Table 9/Fig. 6 中固定总深度为 12 时，移动 side-interpolater 与改变 decoder 深度不是两个独立干预；600k 的 Last4/6 为 36.53/35.67，1500k 的 Last4/6 为 31.05/30.81，Last8 反退。消融为固定步数、单任务图像生成，既不是固定总 FLOPs，也不是跨架构吞吐或净训练成本证明。[窗前同家族仓记录](../_sources/daily-20240223/DISCOVERY.md#作者补检精确修订与早稿)已含架构及 1.58；只采用新增的报告级比较，不改 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。[非作者已通过](../_sources/daily-20240223/INDEPENDENT_INCREMENT.md#已有两项修订)。

### [FlipFlop v2](https://arxiv.org/html/2311.08596v2#S6)

Replace #566。[v1](https://arxiv.org/pdf/2311.08596v1)已测用户质疑前后准确率；本次只审新增 §6、Table 4、Appendix A.5 和 §7 的反侧。Mistral-7B-Instruct 的 QLoRA 为单 A100、一 epoch；训练样本平衡应纠错和应坚持的对话，只对末次助手回答计算 SFT 损失。Table 4 的全评估口径中，基线 ΔFF −9.5 个百分点；单任务 A/B 虽几乎不再道歉，ΔFF 却为 −17.3/−19.4。三任务并混一般指令数据的 D 为 −3.8，初答准确率为 59.5%（基线 60.6%）；单列的困难任务与质疑词组合仍为 −12.9（基线 −26.5）；C→D 的全量 −5.7→−3.8 变好，困难交集 −12.1→−12.9 反退。D 同时改变训练混合，不能把收益归因于单一变量，也不能把诸配置的全量与困难分母混合，或推广到真实用户、多轮开放题或一般对齐。仅报告训练干预与评价分母的范例，不改 [Ch29](../../../../books/part-04-training-system/29-sft.md) 或 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。[非作者已通过](../_sources/daily-20240223/INDEPENDENT_INCREMENT.md#已有两项修订)。

### [CAMELoT v1](https://arxiv.org/html/2402.13449v1)

N75。§3/Fig. 3 对每个记忆增强层维护有界 KV 槽；读出与当前 token 相似的键值拼到原窗，新增的是近似前缀，不保原 token 身份。写入遇到熟悉键就加权合并；低于相似阈值才判新并替换最久未更新的槽。§4 的 LLaMA2-7B、10K 槽、App. A.2 两张 A100 80GB 分别运行 LM 和驻留记忆的配置与 §5/Table 3 的 PG19-sampled PPL 要分清：完整 6.85，随机替换去 recency 9.25，去 novelty 7.23，去 consolidation 7.00。新颖判定和淘汰都依赖度量和阈值；合并会丢细节，每层检索、驻留、搬运及随后更长 attention 都收费。仅保实际消融，不支持任意有效长度。

### [RefuteBench v1](https://arxiv.org/html/2402.13463v1)

N81。§4–5 单反馈对同题复问和相关新题分开，并插入 0/3 轮无关对话；多反馈另造序列。Table 2 GPT-4 QA 旧题 95.00→94.50，迁移 73.45→69.68，多反馈 68.89 不作同队列第三个时点。指标是可核约束的满足率，含反事实设定，不是事实真值；100 条 QA 抽检的自动标注对人 κ=0.59，也不覆盖全部场景。分别保判分、人审和额外轮次费用；仅留评价口径案例。

### [一致性 QAT v1](https://arxiv.org/html/2402.13497v1)

N99。§3 用量化学生与其指数滑动平均教师对不同增强视图约束一致，另保有标签损失；不是无需标签，也不是免费增益。Table 1 的 CIFAR-10/ResNet-18/2W4A 同 5000 训练样本条件、同 1000 测试样本切片，LSQ 67.39±1.55、CR 70.49±0.99（十 seed）；Table 3 分开无标签样本，Table 6 ImageNet W4A4 ResNet-18 70.85 仍低于 LSQ 71.10 和 FP 71.00。训练需额外视图/教师，不据此准许无损量化或声明端侧时延。

### [Self-Attention 与 Markov v1](https://arxiv.org/html/2402.13512v1)

N107。§2/Lemma 2.2、Theorem 2.6 把同一 token 的 prompt 出现次数作为转移列的条件权重；单层单头、identity value、线性独立词嵌入且线性读头满足 `CE^T=I`，才在指定子空间把严格正的转移矩阵映到唯一合并权重 `W`，不分别识别 Q、K。附录 A 的对应只涉及该 next-token 分布。§3 IID prompt/输出的识别另需各末 token 的共现图连接；§5 单轨迹中输出支持限初始 prompt 的 token，频率可塌向少数 token，不能把 IID 的覆盖或优化结论移植过去。保形式反例，不声称所有多层 LLM 的采样坍缩或不可辨识。

### [ARL2 v1](https://arxiv.org/html/2402.13542v1)

N126。§3 黑箱 reader 对问题与候选片段给相关性监督，按证据成对和列表损失训练 dense retriever，另做负样本和自训练，未把 generator 端到端改变。Table 4 NQ answer acc/R@20 为 62.3/84.3，去负样本后 62.1/77.0；去 pairwise 为 59.0/82.1。两指标不同比，相关性不等严格事实支持；继续单列模型标注、检索训练和换 reader 的再验证。局部对照仅报告。

### [IVA v1](https://arxiv.org/html/2402.13546v1)

N128。§3.3 Eq. 3/4 先由中间层动态 token 查询帧级全局键，对帧细粒度特征做 softmax 加权，随后由 interactor 交叉注意力回写动态 token；不等于离散选帧或未选帧零 I/O。Table 1 的 LifeQA 无 IVA 31.7，16 查询/8 层 50.5；32 查询下 LifeQA 51.9，但 Social-IQ 64.9→57.1。§4.6 增至 16 注入层也有反退，额外 272K 训练数据是不同比较。视觉预编码、特征驻留、读回与注入全部收费，未证明端到端节省。

### [AlgoFormer v1](https://arxiv.org/html/2402.13572v1)

N144。§3.1/Theorem 3.1 与 App. A.1 的构造先用前部 FFN 作指定表示的变换（注意力可为恒等），单层双头 loop 用上下文例子实施多变量回归迭代，后部解码预测；§3.2–3.3 换为给定阶数 AR、带位置的 MLP 构造，并不是任意算法由优化自然学会。§5/Figs. 2–3 比合成任务误差，App. B 展开不同训练循环/推理步数，额外循环要按展开深度收费，不能用参数共享签同算力、精确推理或线上延迟。

### [User-LLM v1](https://arxiv.org/html/2402.13598v1)

N160。§3–4 的序列 encoder/Perceiver 将事件压成固定条件，经 cross-attention 给 LM 消费；可以冻主干，也可保近期原文本。Table 7 MovieLens NextItem R@1，10/50 事件文本 0.049/0.060，50 事件纯 embedding 0.054，与 10 条文本混合 0.059。长度变小不保证细节保存；Table 3 FLOPs 估算以 LLM 输入 token 为主，并忽略 encoder/Perceiver 预算，不是含更新、检索、跨注意力和驻留的 SLO。仅报告条件压缩反侧，不推通用用户建模或跨租户复用许可。

### [MlingConf v1](https://arxiv.org/html/2402.13606v1)

N165。§§3–5 把同一问答的多语读出汇合，Table 4 GPT-3.5 Turbo 只用英语 AUROC 87.14，所选 en/fr/de/it/id 为 93.43，全语言 92.43；加入语言不是单调收益。比较依赖翻译质量、任务和事前选语，且增加翻译和多次模型读出；AUROC 是判别顺序，不是各语言上的可靠概率，接收方仍需按人口独立校准。

### [CODIS v1](https://arxiv.org/html/2402.13607v1)

N166。§4.2/Table 4 移除上下文核输出是否跟条件变；§5/Table 5 用人写详细 caption 替像素，改变的是上游视觉取证而不是同样输入多算几步。后者只选 96 幅可描述图/302 问，GPT-4V 的配对 Accp（两题均对才计分） 35.1→51.0；不能跟全人口指标相减，也不能归因给任意自动 caption。另计人写或生成描述的成本及可能泄露额外语义；仅保两个诊断分母。

### [MORE v1](https://arxiv.org/html/2402.13625v1)

N176。§5.2–5.3/Table 4 的 T5 32/64 可学习提示、随机检索和相关检索 SPICE 分别 30.95/30.90/30.73/31.94；有资源和相关性控制，纠正原先只看到组合涨点的判断。Fig. 3/App. D 的单/多模态检索件数变化下可先升后降，更多外部线索不是免费或一定相关。只保同任务局部反例；图文索引、检索、融合以及实际下游质量仍另验。

### [SDFT v1](https://arxiv.org/html/2402.13669v1)

N200。§3 的监督来自 seed 在原问答条件下的改写，目标是保原语义又减少分布偏移，不是只多采一轮，也不能由教师输出推标签真值。§4/Table 1 同 OpenFunctions 微调的 vanilla/SDFT 目标 34.8/36.6，GSM8K 21.5/29.1（seed 29.4），不签无损；目标能力与保持切片不加总抵消。Table 4 的提示替换只能支持若干格式下的有限稳健性，不确认分布偏移是唯一因果。计 seed 生成、筛选与重训，审阅仅采用普通任务聚合对照，不展开有害样本或攻击步骤。

### [CriticBench v1](https://arxiv.org/html/2402.13764v1)

N241。§4–5/Tables 1–2 区分产生反馈、比较候选、用反馈修正和判断反馈；客观与主观项目另评分。Table 2 GPT-4-turbo 对原来正确答案的反馈列 16.84，修正列 69.67%，不能相减当修复收益；反馈为空、自写与参考反馈也是不同条件。独立验正确样本是否误伤，判分量表/人评费用和长度偏差另记，不能凭生成评语批准自动修复。

### [Beyond Probabilities v1](https://arxiv.org/html/2402.13887v1)

N298。§3 在同一 zero-shot 题上分别读选项标签概率、完整选项序列似然，或自由生成再映射回选项。Table 2 Mistral-7B/MMLU 前两者对生成的 agreement 43.5%/64.9%，不是准确率；Table 3 只在正确选项集合核重叠，是不同分母。序列长度/格式会影响似然，生成后映射也会错或失去歧义，不能用一个榜名揉平。测量成本含多个选项打分、生成和映射核验；不批准某个读出普遍真实。

### [Sample Consistency v1](https://arxiv.org/html/2402.13904v1)

N303。§§4–6 将 agreement、entropy、头两答案频率差 FSD 和口述/logit 基线分开；每题默认 40 样本、温度 0.4、最终多数票。Table 1 GPT-4 FSD Brier 0.114 对口述百分比 0.181，跨四任务域和五提示平均；不是同调用数、固定同一回答的无条件收益，部分关系推理/规划切片与基线无显著区分。先验采样与提示改变分布，多个同错不构成证据；需另验选择性风险、校准和总调用。

## 5. 缺口与下一步

**本窗终态保留项。** 以下记录不用于正面证据、Books 或无遗漏断言。仅取得指定原件后定点重开，不改已有候选日期。

- R496 只等窗前公开 §5.2–5.3/Table 2 及受影响附录，R521 只等 Fig. 2b/App. C 的同期内容，R542 只等 Apps. L/M Tables J/L 的同期原件；带公开时间且披露相应对照的作者回复亦可。三组均隔离，不从早期 forum 时间和后版 PDF 拼出首次公开。
- N217 的分测与配套结果在窗前公开 README 和实际公开 push 中已见，未证 arXiv v1 有独立实质差额，不计候选、不声明论文首公开日。只在取得带公开时序的同版匿名正文或可核本日新对照时比较差额。
- [OmniPred](https://deepmind.google/research/publications/78451/) 的 arXiv v1 已定位于北京时间 02-23 源榜 New #245，不属于本窗。仅保留 DeepMind 02-22 是否另行公开带正文版本的缺口；窗前基础代码和本窗注释补丁不能代替。微调 scaling 的核心正文窗前已公开，只有当窗可验证的独立版本含实际训练/评估增量时才重开，不能凭目录标签收入。两项均不计入本日候选；依据见[具名机构原件定点](../_sources/daily-20240223/DISCOVERY.md#具名机构原件定点)。VideoPrism 的[官方仓库发布记录](https://github.com/google-deepmind/videoprism#updates)标编码器权重为 2025-06-03；现有 2024-02-22 博客不作为独立权重事件，论文首发不重复计入。
- [复核前定点补证](../_sources/daily-20240223/DISCOVERY.md#复核前定点补证)另核了 PoSE、QLLM 的窗前公开 push 与实际作者仓原件；它们不含待证的新增图表，未解除 R521/R542 的早稿缺口。R496 不重试已核访问拦截。
- 不把厂商未披露的事故实参写成推断事实；如出现官方 postmortem 或公开、匹配同一事件的变更再定点重开。暂停混元仅按用户决定恢复。
- [逐机构复开条件](../_sources/daily-20240223/DISCOVERY.md#机构切片复算)保留实际字节和边界，取得当日可定日官方切片或具名第一方原件后再定点核查；Seed 仅补未返实体或具名本窗原文。外部缺口不作覆盖通过。

## 6. 复核

复核者：本对话主协调者（非日报及两处书稿作者），汇总分批独立回执。

结论：通过

[日级独立回执](../_sources/daily-20240223/INDEPENDENT_COVERAGE.md)核并汇总全部 27 项证据和 Books 决定、14 个日常来源与一个实际触发、重要排除和其余分层样本。[实际 Ch13/Ch48 写后](../_sources/daily-20240223/INDEPENDENT_BOOKS_POST.md)通过，其余没有待写入。R450/R566 仅采用真实版本差额，R461/R639 不重记，外部时序及研究目录缺口按 §5 隔离。V3 格式与一致性校验通过，不代语义验收。
