# 2023-05-12 Daily 作者接力：北京时间 2023-05-11

## 当窗原始入口

- [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230511&to=20230511&filter=statuscode:200&output=json) 定点 [合并 cs/new 20230511014159](https://web.archive.org/web/20230511014159id_/https://arxiv.org/list/cs/new)，实得 HTTP 200，New 313、Cross 29、Replace 178，标题均 `Thu, 11 May 23`，到 item520。5 月 10 日 EDT 晚常规公告对应北京 05-11；仅按日源限定分类和模型/训练/推理/多模态/Agent/检索主题筛，不把 520 条计入题摘审阅量。
- [DataCite 窗口首屏](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-05-10T16%3A00%3A00Z+TO+2023-05-11T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)，缓存 `20230511.datacite.json.gz` 共 689 项、3 页、`2026-12-25T09:18:37.180520+08:00`，全学科 DOI 登记元数据仅辅助初搜、身份和日期，不覆盖 Replace。
- [Google Research Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-10T16:00:00Z&published-max=2023-05-11T16:00:00Z&max-results=50) XML 零 `entry`，无 next；不是 DeepMind/Google 公司博客零发布。[PaLM 2 官方公告](https://blog.google/innovation-and-ai/products/google-palm-2-ai-large-language-model/) `datePublished=2023-05-10T18:02:00+00:00` 为北京时间 05-11 02:02，原始 PDF 链接今日 404。CDX 找到 [官方域同窗 PDF 捕获](https://web.archive.org/web/20230510183257id_/https://ai.google/static/documents/palm2techreport.pdf)；已核实际回放，非后来的 [arXiv v1](https://arxiv.org/abs/2305.10403v1) 重新首发。OpenAI News RSS 带时区筛同窗未见条目。

## 首批实际提案，供非作者校准

| 材料（各 arXiv 题摘已在同期原榜阅读） | 拟入选的最小问题 | 拟评分、owner |
| --- | --- | --- |
| [PaLM 2](https://blog.google/innovation-and-ai/products/google-palm-2-ai-large-language-model/) | 公开从固定大参数转向 compute-optimal、数据配比及混合目标的组合设计，核实同计算伸缩实验与最终 PaLM 2 能力对比的分界；不凭对外文稿补生产参数和耗时。 | 2+3+2=7，`WORLDVIEW-SCALING-LAW` 或依证据缩到 `TRAIN-PRETRAINING`，唯一 owner 待正文读回。 |
| [Fast Distributed Inference Serving for Large Language Models](https://arxiv.org/abs/2305.05920v1) | 当请求输出长度未知而输入可见，用 skip-join MLFQ + token 边界抢占，复用/搬运 KV 抵消运行到结束的队头阻塞；应比较公平的 Orca 负载、抢占次数和 offload 成本。 | 3+3+2=8，`INFER-SCHEDULING` Ch56；待 PRE 核 Ch56 对 partial information、初始队列与 GPU-host 状态移动的区别。 |
| [Alternating Gradient Descent and Mixture-of-Experts for Integrated Multimodal Perception](https://arxiv.org/abs/2305.06324v1) | 不维持多套模态 encoder；共享骨干下交替模态的训练输入/目标，配合稀疏专家。核 15% 算力句和相同基线、架构与任务是否同时变化。 | 2+2+3=7，`MULTIMODAL-REPRESENTATION` Ch23。 |
| [Automatic Evaluation of Attribution by Large Language Models](https://arxiv.org/abs/2305.06311v1) | 从回答符合预期改验给定引用是否支持主张；将 12 域真实搜索输出与合成对照拆开，大模型裁判只是度量候选。 | 2+2+2=6，`PLATFORM-EVALUATION-SYSTEM` Ch66。 |
| [Evaluating Embedding APIs for Information Retrieval](https://arxiv.org/abs/2305.06300v1) | 固定检索端点的表示质量不足以决定位置；英文和非英文的 sparse→re-rank 与 hybrid 全库检索比较可能改查询路径、资金和建库选择。 | 2+2+2=6，`AGENT-RAG` Ch76。 |
| [Unsupervised Dense Retrieval Training with Web Anchors](https://arxiv.org/abs/2305.05834v1) | 以锚文本→目标文档替代标注搜索对，并过滤功能性锚文本，核模型/文档／合成 query 的公平对照。 | 2+1+2=5，`AGENT-RAG` Ch76。 |
| [Multilingual LLMs are Better Cross-lingual In-context Learners with Alignment](https://arxiv.org/abs/2305.05940v1) | 跨语 few-shot 分开选择语义相关示例和向目标任务对齐的标签；核语种、模板和同规模随机对照。 | 2+1+2=5，`AGENT-PROMPT` Ch74。 |
| [MMoT: Mixture-of-Modality-Tokens Transformer](https://arxiv.org/abs/2305.05992v1) | 控制条件不必每模态全服从；核区域特异的条件协调、平衡 loss 与采样方向是否实测。 | 2+1+2=5，`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24。 |
| [XTab: Cross-table Pretraining for Tabular Transformers](https://arxiv.org/abs/2305.06090v1) | 私有 schema adapter 与共享 Transformer 拆开，可对异列、异表的已见/未见数据检验迁移，而不是只把视觉预训练迁任务。 | 2+1+2=5，`TRAIN-PRETRAINING` Ch28。 |
| [Multi-Prompt with Depth Partitioned Cross-Modal Learning](https://arxiv.org/abs/2305.06221v1) | 把多路提示和视觉层深配对，检验属性表达是否改善未见类别而非只适配 base classes。 | 2+1+2=5，`MULTIMODAL-REPRESENTATION` Ch23。 |
| [Incorporating Structured Representations into Pretrained Vision & Language Models Using Scene Graphs](https://arxiv.org/abs/2305.06343v1) | 从仅配对图文转为少量场景图同时监督图像关系和文字构造；核结构敏感任务收益和原 zero-shot 反退。 | 2+1+2=5，`MULTIMODAL-REPRESENTATION` Ch23。 |
| [Introducing 100K context windows](https://www.anthropic.com/news/100k-context-windows) | API 已公开改 9K→100K，影响输入预算、分块与检索设计，但只有固定单例，不证明通用检索替代、上下文实现或速度。 | 2+2+1=5，`MODEL-LONG-CONTEXT` Ch22；日期先核官方 May 11 与底层 publication 字段，若窗口边界有冲突不下确定表。 |

代表性排除：[Meta Lattice](https://ai.meta.com/blog/ai-ads-performance-efficiency-meta-lattice/) 当地页 May 11，读公开核心说明，架构为广告统一目标且仅披露本业务指标，缺对基础模型/服务机制可迁移的比较；[ANALOGYKB](https://arxiv.org/abs/2305.05994v1) 的大规模图谱改作类比训练材料合项目，但题摘未给足迁移/反事实增量，继续定点核对是否超出本任务；[ChinaOpen](https://arxiv.org/abs/2305.05880v1) 中文视频数据范围值得检查，但主要贡献看似从英文站点扩大数据/标注，定点检验跨语言/跨站反证后再关。对双用途安全主题不展开。

## 恢复点

[本窗整日独立复核](FINAL_INDEPENDENT.md)已通过；输出落点和外部终态保留见[日报](../../12/README.md)。下列首批证据仍按作者历史记录保留，不作另一个待办。

### 已取得的关键证据（待独立复核）

- **PaLM 2，最早有效官方原件**：[20230510183257 `id_` 回放](https://web.archive.org/web/20230510183257id_/https://ai.google/static/documents/palm2techreport.pdf) HTTP 200、5,084,709 bytes、PDF 1.5、91 页，由解析器完整打开且无修复；SHA-256 `2b23c7bf3e477d0279f214be6aa5cc2750533f4532b203fb6286b4f7946b1a42`。另一个 `20230510213843` 回放 HTTP/2 中断，不作为证据。§2.1 用 `6ND`、四个等算力带 `10^19–10^22` FLOPs、按各自训练末尾完整 decay 的 LR，在这一实验族估计 N/D 接近同律增长；§2.2 表 1/15 同一固定混合与 `10^22` FLOPs 下 8.95B 的验证损失 2.400 比 14.7B 的 2.406 低，后者下游略强。报告该段有 N/D 排字互换和表 1 token 尺度不直接满足 `6ND`，不要从表的 token 列重建绝对配方；同算力排序可按 §2.2 实际表述。此为早期受限复核，**实际与 Ch7 [Loss 曲线不能直接推出具体能力](../../../../../books/part-01-worldview/07-scaling-law.md#loss-曲线不能直接推出具体能力) 已有覆盖**，该节明确先条件化验证人口、任务度量和额外预算，不需再写。§1/§3 的混合 objective 与更多多语/代码来源是最终模型公开设计，不是对相对 PaLM 提升的拆因实验，正式模型参数量与生产负载（硬件、长度、batch/concurrency、延迟 SLO）不以 scaling study 或作者定性判断反推。
- **FastServe v1 §4–6**：[确版 PDF](https://arxiv.org/pdf/2305.05920v1)。入队时 prompt 长度只认定已知第一轮开销，并据它跳过较短 quantum 队列，后续生成的时间与未知输出一起在反馈队列推进；需同时保留 preemption state 与 proactive KV 换出/换入。§6.1–6.2 图 9：GPT 175B FP16、两台 p4d.24xlarge 上 16 A100 40GB、各节点 NVLink TP、跨节点 Ethernet PP；以 Zipf 输入/输出和 Gamma 到达作合成 trace，Orca 在 FasterTransformer 上重实现（当时作者称原实现不公开）。固定其他参数时，与 Orca 的平均 JCT 从低负载相近到图 9a 的 4.3x，不能把摘要的不同实验峰值当同一负载。图 10/11 的机制验证是不同模型及单 A100；图 12 tail 指 p90 JCT，不是 TTFT 或 TPOT。**Books 比较待 PRE**：Ch56 [抢占先定义状态恢复](../../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界)已说明保留／换出／重算和恢复开销；可核的新差异只限「入队先把已知 prompt 工作量从未知剩余输出中剥离；避开第一服务量子容不下请求的高优先级层，后续才按耗用反馈；对比纯 reset/FCFS 在低负载合理」，不是再写通用 KV 搬运或性能纪录。不写 Books，待主线程确认唯一 owner 与 PRE。
- **Anthropic 100K 日期精度**：官方正文 `Published May 11, 2023`，JSON-LD `datePublished=2023-05-11T00:00:00.000Z` 保留原字段但零时不解释为真实上线时点。[当日 HN 原链接](https://hacker-news.firebaseio.com/v0/item/35904773.json)最迟仅提供 `2023-05-11T16:46:19Z` 的外部转载（北京时间次日），既不推翻官方日期也未补强本窗精确时刻；如复核人认为官方字段仅是美国日历且零时填充，先隔离，不按这条转载分配。有确切的 9K→100K API 事实，无注意力实现和等协议长文与 RAG 对照；22 秒是单个 72K 输入的改句定位，不报为均值或 TTFT。
- [官方 @AnthropicAI 发布帖](https://x.com/AnthropicAI/status/1656700154190389248)由 [Twitter oEmbed](https://publish.twitter.com/oembed?url=https%3A%2F%2Ftwitter.com%2FAnthropicAI%2Fstatus%2F1656700154190389248&omit_script=true) 返回原发布语和 author URL；按帖子 ID 生成时钟复核 `2023-05-11T16:37:51.416Z`，北京时间 05-12 00:37:51。[官方 beta 定价说明](https://x.com/AnthropicAI/status/1656743460769259521)同法经 oEmbed，帖子 ID 对应北京时间 05-12 03:29:56。同日两个可定时的明确公开事件都在下一窗；不把官方博客的午夜字段、帖子时间或 HN 时间任一个冒充官网正文首发确切时间。

### 标准审阅证据与受限消融（作者，待非作者复核）

- [IMP v1](https://arxiv.org/pdf/2305.06324v1) §3.1–3.3/表 2–3：表 2 的 IMP-MoE-L 报 350M parameters/token，16x512x512、每视频 8 clips 的测试配置。作者称在 256 TPUv4 上 6 天的总训练成本约为 VideoCoCa 的 15%，但这不是匹配数据、模型容量、同算子或同质量的控制。反向结果 ESC-50 为 65.1 vs AudioCLIP 69.4，不能推一套配方普遍适合所有模态。较干净的表 3 在 IMP-S、I21K、250k 总步、base batch 8192 下，交替 NCE/softmax 对总和的 ImageNet-1K linear 49.9 对 47.6，CIFAR-100 文本读出 52.4 对 51.6；交替每个目标只占半数步。这是目标交替的局部证据而非 MoE 或多模态全案归因。Ch23 [多模态联合训练](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#多模态联合训练)已经区分共享骨干和 loss/采样/路由配置；可单独讨论交替与每步混合，但单模态消融不足以替联合训练选默认配方，不能借总训练成本凑强结论。
- [AttributionScore v1](https://arxiv.org/pdf/2305.06311v1) §3–5、表 2：从参数世界知识改验给定证据能否支持陈述，并把反证和超出证据分开；真实 GenSearch 与模拟样本不合池。真实集零样本 ChatGPT F1 总分 55.0、反证 20.6；微调 FLAN-T5 Large 的 Combined 65.6、反证 34.9，试验版本、模板、证据截长 512 及 12 域限定，实证只反驳「较大的通用生成裁判必然更合适」。不是引用正确率等同回答真实性。
- [Embedding APIs v1](https://arxiv.org/pdf/2305.06300v1) §4 表 1–2：英文 BEIR 18 任务、BM25 top-100 + ada2 平均 nDCG@10 0.500，纯 BM25 0.424；ada2 不在全量同模型对照，不据此说重排必优纯向量。MIRACL dev 17 语言同 Cohere full-rank 0.512、重排 0.542、full-rank+BM25 0.579，Spanish 组合 0.349 低于 Cohere 重排 0.507；避免部署切换只看平均。服务成本是当时接口价格，未以同 batch/concurrency 实测端到端费用/SLO；[Ch76 召回与融合](../../../../../books/part-07-agent/76-rag.md#online-retrieval-pipeline)已有分阶段和混合召回机制，本条只保留受限反例。
- [Anchor-DR v1](https://arxiv.org/pdf/2305.05834v1) §3–4/表 3：将导航锚文本按规则和 query 相似分类过滤，再与链接文档配对、用迭代 hard negatives；“无监督”指未用目标相关性标签，不是假定网页链接无监督偏差。固定 400k 文档、400k 对，BEIR14+MS MARCO 的 nDCG@10（×100）35.5 ICT、35.7 co-doc、36.7 rule-only、37.2 full，Climate-FEVER 由 rule-only 21.2 回落至 18.3。外部 baseline 的不同文档、数据体量和检查点不能视作匹配归因，未证明替代 sparse/hybrid 或线上召回。
- [跨语 ICL v1](https://arxiv.org/pdf/2305.05940v1) §3.2–3.3/表 4–5：最近邻示例与类别标签对齐是两项干预；MARC 西语任务对齐 macro-F1 0.830 vs random 0.731，中文却 0.335 vs 0.462，采用共享标签空间才到 0.594。语言数据、模板和实验模型边界使这只是标签空间需要实证验讫的案例，不意味着所有跨语 ICL 效果依赖翻译。
- [MMoT v1](https://arxiv.org/pdf/2305.05992v1) §3.2–3.4/附录表 3：分层 token mixer、模态平衡 loss 和多模态 guidance 可联合使用；COCO-Stuff 256² 累加消融里 Text FID 23.04→17.91、All 12.23→11.75，但 Sketch 23.08→23.42。FID 不度量指定语义是否逐项服从；添加顺序也不是完整析因，不声称 guidance 对所有输入同时改善。
- [XTab v1](https://arxiv.org/pdf/2305.06090v1) §3/4.2、图 3/表 1：schema tokenizer/head 依表，共享编码器跨表吸收训练；84 个可放进 16 GB GPU 的表格任务、每任务 5 次，匹配 FTT 中轻/重微调均观察到提升，CatBoost 总体仍最强。不能用源表迁移成功证明不需目标表 adapter/标签，20 个无法放入的任务未覆盖。这是对 schema 与共享学习解耦的局部数据点，不改变 LLM 预训方式。
- [PMPO v1](https://arxiv.org/pdf/2305.06221v1) §3–4、表 3 及四提示消融：固定受测 CLIP 和 11 个 base-to-new 数据集，更多学习提示不单调，作者报告超过 4 项后未见类下滑；加入手写 ensemble 后 10/11 个新类结果较好，已见类均值却略下降。不得把默认配置归因全部给跨深度注入，模型、提示数量与数据规模不能抹平。
- [SGVL v1](https://arxiv.org/pdf/2305.06343v1) §4.1–4.5、表 4：由 Visual Genome 图构造训练描述和对象/关系 token，Winoground 同 BLIP base 的 Group 15.0；仅加图转文本 15.2；图文本/负样本/视觉 token 逐步合并至 21.5，对应综合 zero-shot 49.0→48.0。关系移除到 15.8 给受测例的反侧，但不代表预测了任意图关系；部分训练与评价具同源 Visual Genome，不能从任务提升宣布鲁棒结构理解。

### FastServe Ch56 单点 PRE 提案（不写 Books）

现有 [抢占先定义状态恢复](../../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界)讨论的是进度、KV 恢复与频率；[Prefill 抢占边界](../../../../../books/part-05-inference-system/56-inference-scheduling.md#prefill-的抢占边界不应等于执行-chunk-边界)讨论长工作可在哪里暂停，二者都没有讲「总服务时长未知但首个不可分迭代已有独立估计」如何影响最初排队。候选接在抢占定义后，兼容下一小节的 chunk/operator 方案：

> 当输出长度仍未知，最初的排队也不必完全未知：先用已知 prompt 长度和模型在目标硬件上的 profile 估计包含首 token 的首轮工作的量子需求，再加入能容下这次工作的最高优先级队列。后续耗尽量子再结合下一轮估计调整队列，等待门限触发晋升；这用于缓解饥饿，不是等待上界。[FastServe v1](https://arxiv.org/pdf/2305.05920v1#page=5) 的 skip-join 不预测完整输出，也不能取代 KV 恢复或 Prefill chunking。测得的改善依赖负载下原有队头阻塞；轻载、估计漂移或搬运占满时保留简单队列，把等待、迁移和全部请求的完成尾部一起计量。

[非作者 PRE](FASTSERVE_PRE_INDEPENDENT.md)通过后，主协调已指定唯一作者实写 Ch56；[实际独立 POST](FASTSERVE_POST_INDEPENDENT.md)已通过。上面是写前提案，实际证据以写后回执及日报为准。

### Cross 与 Replace 的当窗核对

- Cross 标题按登记分类与项目主题约束；统计推断、科学/医疗应用等没有进入模型训练/推理机制审阅。其他类别仅按语言、多模态、训练推理与检索主题补查，未逐条阅读宽榜。
- #372 [QAMPARI v3](https://arxiv.org/abs/2205.12665v3) 对 [v2](https://arxiv.org/pdf/2205.12665v2)：v2 已定义答案/证据召回及基于别名的 precision/recall/F1；v3 §3 明确 200 题扩充答案的人力限时、§4 加 DPR 与 GPT-3 比较，并以 gold evidence 给同类 reader 加 oracle。Appendix F 扩标签后的精度上升、相对排名不变；Appendix G、表 9 保留 FiD-MT oracle recall 47.5、PIG-MT 71.5（开发集），不是搜索全都找到就完全解决 reader 局限。重要修订，不重新评分，限模型诊断，不把 gold 供给变化当现实检索收益。
- #348 [Compressed Sub-layers v3](https://arxiv.org/abs/2101.00542v3)对 v2 的共享/压缩路径、主要实验不构成另一 decoder；变化集中在文字说明和文献。#409 [QuaLA-MiniLM v3](https://arxiv.org/abs/2210.17114v3)与 v2 的正文抽取只见 Hugging Face QA 样例目录链接路径更正。#446 [Fast Attention Requires Bounded Entries v2](https://arxiv.org/abs/2302.13214v2)与 v1 对照，仅保留注意力算法上下界的已存适用域，未见正式 Theorem 3.8 的关键假设变更；文稿补关联工作和结尾，不入本窗新机制，不展开任何安全主题。
- #387 [Out of the BLEU v2](https://arxiv.org/abs/2208.03133v2)对 v1：CoNaLa 的小分差对人评不可靠、HearthStone 的不同排序敏感性、由模型变体放宽比较样本在 v1 已给，v2 改写呈现和局限，不能新增一条通用 metric 阈值。#465 [Better Language Models of Code through Self-Improvement v2](https://arxiv.org/abs/2304.01228v2)主要增加 CodeXGLUE 数据描述、评论清理与出处，不把披露当新训练机制。
- #495 [X-LLM v2](https://arxiv.org/abs/2305.04160v2)增加解释及测试问题版式，仍为 LLaVA 小规模评估，不立新输入转接。#502 [Web Content Filtering v2](https://arxiv.org/abs/2305.05027v2)与 v1 的去版本行全文抽取词序无差；仅据该比较排除修订增量。#508 [CoScript v2](https://arxiv.org/abs/2305.05252v2)与前窗 v1 的变化为通讯作者版式及脚注空格，不更改方法和结果。

### 两个初步排除的重开证据

- [ANALOGYKB v1](https://arxiv.org/pdf/2305.05994v1) 图 4 固定 RoBERTa-Large、数据量与类比识别任务，分别比较真结构、仅同关系及不构成类比的伪对，图 5 另分模型量和训练量/追加 E-KAR。它不只是扩充条目；控制结构后与伪对差异值得纳入，限专门类比任务，不证明通用推理。拟 2+1+2=5，`TRAIN-DATA`，待独立校准。
- [ChinaOpen v1](https://arxiv.org/pdf/2305.05880v1) §5.3–5.4 表 5–6，英中检索混有 backbone、分辨率和训练来源，不能 isolate language；但 caption 对照同 GIT/GVT 骨干、同为 50k 的自动清洗 ChinaOpen 与随机 Bilibili 源，支持重新问清洗和 in-domain 收益，另有 VaTeX-CN 的受测反侧供比较。只作受限数据验证，不把跨语成绩称纯语言效应；拟 2+1+2=5，`MULTIMODAL-REPRESENTATION`，待独立校准。
