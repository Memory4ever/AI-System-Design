# 2023-05-16 Daily 首批接力（北京时间 2023-05-15）

## 原始日期、范围与停止点

- [本日 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230515010000&to=20230515155959&filter=statuscode:200&fl=timestamp,original&limit=8)；[01:43:57 UTC 原回放](https://web.archive.org/web/20230515014357id_/https://arxiv.org/list/cs/new) HTTP 200，三段实际 `Mon, 15 May 23`，New 262、Cross 32、Replace 137；完整列表停止 item431。另 01:00:34 UTC 回放也可取，01:15:31/01:20:28/02:07:20 虽有索引却 TLS 失败，不扩大核查范围。北京周一批次对应纽约周日 20:00 EDT，目录身份而非提交日归属。本次检查模型基础、训练与硬件、跨模态表示/生成、Agent 与 IR 主题；全 CS 431 只是发现范围。
- [登记辅助首屏](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-05-14T16%3A00%3A00Z+TO+2023-05-15T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)，实际缓存三页、625 个全学科登记项，取于 `2026-12-25T09:18:39.621190+08:00`。同官方榜定点核对，不把登记当真实公告时刻或覆盖 Replace。
- [Google Research Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-14T16:00:00Z&published-max=2023-05-15T16:00:00Z&max-results=50) 零 `entry`、无分页；不是 Google Pubs 或 DeepMind 日档恢复。[OpenAI News RSS](https://openai.com/news/rss.xml) 日期过滤零。
- [ChatGLM-6B v1.1 作者记录](https://github.com/zai-org/ChatGLM-6B/blob/main/UPDATE.md) 明示日期 `2023/05/15`、checkpoint 更新和增补英文指令数据。是明确模型维护事件，不是新论文或新模型架构。双语示例可证作者观察，未量化混入中文的频率，也未固定解码、训练和其他数据成分以隔离原因。拟仅留来源：没有足以导出双语数据配比原则、离线指标或兼容破坏的证据；若发现当窗权重实际变更日志或可比旧新评估可重开。

## 首批准入建议（均已读原 v1 完整题摘）

| 材料 | 核心设计或取舍 | 拟评分与 owner |
| --- | --- | --- |
| [MEGABYTE](https://arxiv.org/abs/2305.07185v1) | 局部 byte patch 和跨 patch 全局 decoder 共同保自回归 factorization，降低全局序列成本并可重新分配 FFN 计算；百万 byte 容量不能折成百万 token 或长推理能力。 | 3+3+2=8，`MODEL-LONG-CONTEXT` Ch22；先比较已有 block/patch 上下文论述，不把 tokenizer 历史误写成替代。只读论文机制与数据指标，不取媒体。 |
| [NevIR](https://arxiv.org/abs/2305.07614v1) | 测排序能否在只差否定的同题候选中翻转；cross-encoder、late interaction、bi-encoder 与 sparse 的不同失效直接影响敏感检索测试集。 | 2+2+2=6，`AGENT-RAG` Ch76。 |
| [Generative and Pseudo-Relevant Feedback for Sparse, Dense and Learned Sparse Retrieval](https://arxiv.org/abs/2305.07477v1) | 文本生成扩展与首次召回的语料反馈互补；同模式对照尝试区分“外部语义补充”和“目标库 grounding”，并评混合代价。 | 2+2+2=6，`AGENT-RAG`。 |
| [Knowledge Refinement via Interaction Between Search Engines and Large Language Models](https://arxiv.org/abs/2305.07402v1) | 检索输入和生成提示交替修订，不是只做一轮 query 扩写；核两次循环、成本与简单检索基线。与后来标题改名一致家族。 | 2+2+2=6，`AGENT-RAG`。 |
| [Continual Vision-Language Representation Learning with Off-Diagonal Information](https://arxiv.org/abs/2305.07437v1) | 流式更新 CLIP 可改变对应模态间相对几何，保旧关系的非对角项可抑制漂移；核相关与因果、旧新联合训练条件及检索。 | 2+2+2=6，`MULTIMODAL-REPRESENTATION`。 |
| [Towards Versatile and Efficient Visual Knowledge Injection into Pre-trained Language Models with Cross-Modal Adapters](https://arxiv.org/abs/2305.07358v1) | 不更新 PLM 全部权重，按任务分别用 VLM 的图像专家与文本专家向语言底座注入知识；核冻结、双专家和任务选路的对照。 | 2+1+2=5，`MULTIMODAL-REPRESENTATION`。 |
| [ZARA](https://arxiv.org/abs/2305.07355v1) | 小 LM 不盲学自己合成的解释；将解释与回答的对齐筛选拆成 NLI 支持，将结果作训练样本；核合理性、正确性和人评。 | 2+1+2=5，`TRAIN-SFT`。 |
| [Surfacing Biases in Large Language Models using Contrastive Input Decoding](https://arxiv.org/abs/2305.07378v1) | 固定模型改变输入，常规解码不显露预测差；以成对差异的生成结果作为诊断，而不是把解码差异当人群公平指标。只检查良性扰动与行为评价。 | 2+1+2=5，`PLATFORM-EVALUATION-SYSTEM`。 |
| [Is ChatGPT a Good Causal Reasoner?](https://arxiv.org/abs/2305.07375v1) | 识别写在文本中的因果关系和在证据不足时作因果判断并不同；评估按 prompt 和 ICL/CoT 区分，不能把未经隔离的 RLHF 当原因。 | 2+1+2=5，`PLATFORM-EVALUATION-SYSTEM`。 |
| [Prompt Learning to Mitigate Catastrophic Forgetting in Cross-lingual Transfer](https://arxiv.org/abs/2305.07393v1) | 多语生成适配时保留语言建模接口，而非只看目标语种任务提升；核同预算迁移与旧语言反退对照。 | 2+1+2=5，`TRAIN-SFT`。 |

代表性排除：[DAISM v1](https://arxiv.org/abs/2305.07376v1) 有 PIM 器件与代价，但主要实证是 CNN 近似 SRAM GEMM，不是 LLM/Transformer 工作负载，已读题摘不套用能量倍率；[Beyond Prompts](https://arxiv.org/abs/2305.07465v1) 是 UI 偏好与交互设计空间，报告主贡献止于人群体验，不导出模型/Agent 执行与权限状态机制；[Harvesting Event Schemas](https://arxiv.org/abs/2305.07280v1) 为封闭事件 schema 诱导，不当作运行时 world state、Agent 计划或通用工具合约；非项目应用和安全双用途只到排除身份，不深读。

## 首批停点与最终回执

首批停在 MEGABYTE、NevIR、Mod-X 的可比条件及 Replace 选例；后续确版与来源补核见下文。非作者整日复核已通过，见 [FINAL_INDEPENDENT.md](FINAL_INDEPENDENT.md)。本日无 Books 写入；未恢复来源只按[日报 §5](../../16/README.md#5-缺口与下一步)的条件定点重开。

## ChatGLM-6B v1.1 工件复核与准入补报

撤回“只可能是来源笔记”的初判。官方 [GitHub 主线公告](https://github.com/zai-org/ChatGLM-6B/blob/main/UPDATE.md) 标 05-15，[HF 原作者变更卡确版](https://huggingface.co/zai-org/chatglm-6b/raw/a10da4c68b5d616030d3531fc37a13bb44ea814d/README.md)也记录 v1.1 指向 `942945df047dee66f653c68ae0e56655045f1741`；[主分支历史](https://huggingface.co/api/models/zai-org/chatglm-6b/commits/main)显示变更卡提交 `2023-05-15T04:06:54.000Z`，确切权重上传提交为 `2023-05-13T11:28:30.000Z`。公告日期是本窗事实；Git 提交日期不等历史公众访问时刻，不重分发任一前窗。

[标签引用](https://huggingface.co/api/models/zai-org/chatglm-6b/refs)与树[B0: v0.1.0](https://huggingface.co/api/models/zai-org/chatglm-6b/tree/v0.1.0)、[B1: v1.1.0](https://huggingface.co/api/models/zai-org/chatglm-6b/tree/v1.1.0)均实检 HTTP 200：8 个模型分片的 LFS ID 均异，`config.json`、`tokenizer_config.json` blob ID 同。未下载权重或运行模型；标签之间还跨越其他提交，不能从两个 config 读数断言完整二进制/tokenizer 相同或兼容。作者报告增加英文指令微调数据，并提供若干示例；尚无规模、混中英文频率、匹配解码/测试集或其他同步训练更改的消融。归入 `TRAIN-SFT`，2+2+1=5，具体 checkpoint 发布/行为约束变化需深入审阅受影响范围；只建议报告精确模型 ID、行为回归分界与指标不足，不拟书写全局语言比率或一般兼容性。请非作者对版本、日期和处置校准。

## 确版证据及 owner

- **MEGABYTE** v1 §2–3、表 2/3/5/9：全局模型只读已完成的等长 byte patch，局部模型在跨 patch 条件下逐 byte 生成，错位保证训练位置不看本 patch 未出现的 bytes；global attention 按 patch 而 local 按块内成本单算，FFN 的容量重分配也不是注意力单因子。表 2 同训练算力/数据的 PG-19 1.000 vs byte Transformer 1.057 bpb，代码 0.411 vs 0.575；模型参数/有效历史不同。表 5 共 1,228,800 的 ImageNet640 输入是 bytes，不是百万语言 token 或长文问答。表 9 使用等训练算力、非等参数的 1.3B+218M 和 350M 生成比较，不外推任意 batch、GPU 或生产时延。[Ch18](../../../../../books/part-02-model/18-decoder-only.md#内部预测粒度可以不同于输出粒度) 是精确机制 owner `MODEL-DECODER-ONLY`：已把固定粗粒度块上的因果更新和局部逐 token AR 与动态 byte 分段分述。本次对 decoder 机制用已有覆盖，不去 Ch22 再写一份。
- **NevIR** v1 §3–5、表 2：两个相似文档中其中一个有否定改动，再设两边查询，需 **两次排序都正确**才计中；随机 25%，未做专项训练的 ColBERTv1 19.7%、MonoT5-base 34.9%、3B 50.6%。训练数据/参数规模不同，不能从模型排行得出 cross-encoder 必然优胜；后续微调须同时核原 MS MARCO，不由成对任务推出大库召回和回答。Ch76 的[配对否定与 taxonomy](../../../../../books/part-07-agent/76-rag.md#让反馈留在训练侧也必须绑定线上检索消费者) 已分成对准确率、正常语料与证据约束，无新写入。
- **PRF+GRF** v1 §3–4 表 2：检索库首轮反馈与 LM 生成扩展分别排序，再做加权 RRF；6 评测×3 检索范式中融合的 R@1000 在 14/18 个组合最高，不能变成所有 MAP 都增加，也没有同端到端预算。Ch76 [Hybrid Fusion](../../../../../books/part-07-agent/76-rag.md#hybrid-fusion-先定义分数接口再检查逐-query-伤害)已实写融合、按 query 伤害与总成本的限制。
- **InteR** v1 §3–5 表 2：迭代从原 query、LM 扩展示例和既有召回交替精炼；TREC DL20 nDCG@10（×100）随 0/1/2/3 轮为 48.0/61.0/63.5/59.3，更多轮不单调。实验不是严格同调用或做知识更正，生成内容不能直接作为 grounded 事实。
- **Mod-X** v1 §4–5、图 7、表 2：新训练数据构造图文非对角相似性，两阶段模型的关系匹配作为约束；COCO 双向 R@1 14.5/10.1，无 buffer 的 Mod-X，5k buffer 15.3/11.0，联合训 16.1/11.7。该上界并非同数据可见性和同预算；只支持旧关系结构作为迁移诊断，不把角度代理或 replay 互换成真实不遗忘。
- **X-adapters** v1 §3–4 表 5：冻结两底座，以不同用途接 T/V 专家；同 V-expert 的 COCO/Wiki 适配，颜色推断 62.08 vs 32.72，而 NLU 81.90 vs 82.04，数据变化和任务不可跨列合并成普遍精度收益。
- **ZARA** v1 §3–5 表 3/图 5：使用 NLI 近似器筛学生解释·答案对，在同添加量随机/低分子集对照前者所选伪样本质量较好，但为真答案能找到似真错误解释、为错误答案亦可生成说得通段落；NLI 和 plausibility 不证明理由忠实，保留独立任务评价。
- **CID** v1 §3–4 图 2：固定模型、相同提示模板做成对文本扰动，`lambda=0` 回原 greedy、改变 λ 可放大差异但也会改变所测文本生成分布；人工判断所见是诊断样本，不等真实部署的偏差发生概率、受保护属性因果或补救。
- **Causal Reasoner** v1 表 1–3/5：分别试文本事件因果识别、因果发现任务及解释生成；同 CD 数据 gpt-4 的两选一结果居前，但二元判断对负例可退，提示协议和模型服务版本会改排序。任务不能证明模型干预、结构因果识别或 RLHF 引起变化；不采用跨领域例子。
- **跨语对话提示** v1 §3–4 表 3 与表 5：固定提示调整的是语言生成和目标任务的训练输入（并非可学习 soft prompt 参数）；6 种语言的 sacreBLEU 与多样性各列不是同度量，质例仍见非目标语言或异常回复。以固定预训底座与受测转换口径作机制对照，不把域迁移当全部模型能力未损。

## Cross / Replace 定点差异

- Cross 栏按登记分类和指定主题扫标题，周期性物理和科学表征、医疗等领域命中未展开；不把全部 32 项计为已读题摘。
- Cross 边界补核：#267 [Stability and Convergence of Distributed Stochastic Approximations with large Unbounded Stochastic Information Delays v1](https://arxiv.org/pdf/2305.07091v1) 全题摘及 §II–III 定理 1/引理 2 给出受步长衰减、时延矩条件和稳定漂移联立约束的渐近结论；无确定性时延上界不等不断档或有限预算的训推稳定，未提供实际模型调度、运行时状态或可比训练约束，留为范围边界、未纳候选。#280 [Distributed Gradient Descent for Functional Learning](https://arxiv.org/abs/2305.07408v1) 全题摘限定 RKHS 函数回归与其学习率收敛条件；不从多机数或核回归结果推基础模型并行机制，不扩审。
- #330 [SimLM v2](https://arxiv.org/pdf/2207.02578v2) 对 [v1](https://arxiv.org/pdf/2207.02578v1#page=6)：两版实体为 13/15 页。v1 §4 表 4 已有 27 GB 对 150 GB（均未压缩）及单阶段对两阶段；v2 表 3 只把 150 改成 >150，不视为新增实验或体量边界。v1 已区分无标注预训练及有监督检索实验；v2 §Limitations 第 9 页新增明确的作者否定：该预训练没有对比目标，不能当零样本稠密检索器，高质量依赖有标注的微调。保留重要修订，仅因这条明示限制会改变是否可无标签直接采用 checkpoint 的判断，不因索引体量、微调方法或新质量结果重列。无 matched recall/压缩后索引/服务墙钟，不作端到端性能或其他稠密检索设计推论；仅报告具体发布边界。
- #347 [FewGen v2](https://arxiv.org/pdf/2211.03044v2) 对 v1，GPT3Mix 对照、RoBERTa-Large consumer、CoLA 指标区别及主要差已存在；增加相同 5,000/类的实施说明、模板、全监督参考与样例，不把新增披露说成同费搜索或新训练增量。
- #363 [Grounding LLMs in Interactive Environments with Online RL v2](https://arxiv.org/pdf/2302.02662v2) 对 [v1](https://arxiv.org/pdf/2302.02662v1)：旧稿已用 BabyAI-Text 与 PPO 环境反馈并测试动作空间大小，v2 Appendix B.1、图 6 增每任务拆分（4 seeds、150 万训练步后、已有 1000 测试 episodes 的细分），简单导航/抓取强于受测组合任务，存在较难物件交互无可靠策略；B.5 新干扰项条件限单任务、2 seeds，不能把不同子实验合称同协议。是均值掩盖长任务残差的可采用负面证据，重要修订不重复评分；`AGENT-PLANNING` 只讨论良性文本仿真行为与分项验收，不做真实执行、开放环境或权限推断。
- #391 [GPT-NER v3](https://arxiv.org/abs/2304.10428v3) 原 v2 已有生成式标记、self-verification 与主要训练比例对照；原 PDF 重排、相关工作与同表版式变化不当新实体抽取机制。
- #409 [SUR-adapter v2](https://arxiv.org/pdf/2305.05189v2) 对 [v1](https://arxiv.org/pdf/2305.05189v1) 两份实际 PDF 均 15 页且无需修复；去分页、按抽取对齐后，只有新增官方代码链接及排版差别，方法与对照未改。仓库 [GitHub 元数据](https://api.github.com/repos/Qrange-group/SUR-adapter) 创建于 05-12，旧 [README 确版](https://raw.githubusercontent.com/Qrange-group/SUR-adapter/cf338868abaceb8e1f657b9496ae65b86cb49314/README.md)有训练与调用示例，明确未公开 SURD 和 checkpoint；旧 commit 时间不能单证外部首次看到时刻。[releases](https://api.github.com/repos/Qrange-group/SUR-adapter/releases)空数组只指 tag release 端点。记录 v2 提供实现入口但没有验证新增模型工件、复现同证据权重、训练规则或许可变更；旧能力结论不再列。只在取得可归属本窗的新工件和具体复现/兼容约束变化时重开，不要求重新收集作者训练集。
