# Daily Research — 2023-05-13

**规范：** V3
**窗口：** 2023-05-12 ～ 2023-05-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:31:05+08:00

## 1. 结论

InstructBLIP 与 FLARE 分别把任务信号放到视觉压缩前、检索发起前，让系统更早选出当下需要的材料。前者不保证视觉载荷无损，后者的草稿只是查询线索，不是事实。独立的 DLRM 通信实验把部分前向 All-to-All 提前到 slice 计算完成点；实机融合段和 128 节点模拟须分开看。

本窗 14 个家族均经独立验收，4 项深入（包括 100K API 发布）与 10 项标准。FLARE 的 Ch76 单段已写入并通过独立 POST；其余有限机制已有书稿具体覆盖或仅报告。外部档案的限域不支撑无遗漏判断。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 当前保留 1,492 条，按 `pubDate` 换算北京自然日，本窗无。 | 已检查 | 不等同期 Research 目录全部发布。 |
| SRC-ANTHROPIC | [100K 正文](https://www.anthropic.com/news/100k-context-windows) 与 [发布帖](https://x.com/AnthropicAI/status/1656700154190389248) 实读；[平台 oEmbed](https://publish.twitter.com/oembed?url=https%3A%2F%2Ftwitter.com%2FAnthropicAI%2Fstatus%2F1656700154190389248&omit_script=true)给身份与内容，帖子 ID 时钟为北京 05-12 00:37:51。 | 受阻 | 可定日的具体发布已处置，未恢复其余同期 Research 目录，也不为官网补造初始精确公开时刻。 |
| SRC-GOOGLE-AI | [Research Blog 当窗 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-11T16:00:00Z&published-max=2023-05-12T16:00:00Z&max-results=50) 零条、无续页。 | 受阻 | [Google Publications](https://research.google/pubs/) 与 [DeepMind Research](https://deepmind.google/research/) 同期日期目录未复，博客不能覆盖。 |
| SRC-META-AI | 实读 [Meta Lattice 英文原稿](https://ai.meta.com/blog/ai-ads-performance-efficiency-meta-lattice/) 与[葡语同稿](https://about.fb.com/br/news/2023/05/novos-avancos-de-inteligencia-artificial-impulsionam-o-desempenho-e-a-eficiencia-do-sistema-de-anuncios-da-meta/)；后者 `article:published_time/datePublished=2023-05-11T21:01:41Z`，归 05-12 BJT。两类排序资源共享已披露，未给可比拆因。 | 受阻 | 只裁此具名发布，不以葡语页面时间代英文首发或以现稿代完整同期 Research 目录。 |
| SRC-QWEN | [04-11 官方原发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)证明当时已有公开产品。 | 受阻 | 本窗模型、训练或推理技术原件待同期记录。 |
| SRC-DEEPSEEK | [官方组织](https://api.github.com/orgs/deepseek-ai) 2023-10-18 创建，当前注册公开研究入口晚于本窗。 | 不适用 | 不外推非此组织。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 当前入口不能检到同期内容。 | 受阻 | 需本窗具名技术发布或日期索引，不把现目录停点作历史事实。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不查替代入口。 | 受阻 | 待用户重新授权。 |
| SRC-ZAI | [ChatGLM-6B 项目日志](https://github.com/zai-org/ChatGLM-6B/blob/main/UPDATE.md) 近邻公开更新为 05-15 和 05-17，不计本窗。 | 受阻 | 项目日志不代同期 Research 一览。 |
| SRC-BYTEDANCE-SEED | [官方 2023 档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 论文/博客 × US/CN 为 11/0/0/0，无续页，北京 05-12 无条目。 | 已检查 | 只限现在可读年档。 |
| SRC-BAIDU-ERNIE | [官方 develop 分支日期筛选 HTML](https://github.com/PaddlePaddle/ERNIE/commits/develop?since=2023-05-12&until=2023-05-13) 实取，页面嵌入的 `commitGroups=[]`；[REST 当窗查询](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-05-11T16:00:00Z&until=2023-05-12T15:59:59Z&per_page=100) HTTP 403。 | 受阻 | 空列表仅限这条分支的 HTML 筛选；不能外推其他分支或本窗整套日档，[技术博客](https://ernie.baidu.com/blog/zh/) 同期档仍未恢复。 |
| SRC-XIAOMI-MIMO | [官方组织](https://api.github.com/orgs/XiaomiMiMo) 2025-04-19 创建，所列公开模型晚于本窗。 | 不适用 | 无。 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog) 当前入口未恢复同期技术正文。 | 受阻 | 需要本窗模型/基础设施公告或存档索引。 |
| SRC-ARXIV | [同期 cs/new 原榜](https://web.archive.org/web/20230512010327id_/https://arxiv.org/list/cs/new) 的 New 277、Cross 32、Replace 195 均为 `Fri, 12 May 23`，至 item504；[当窗 DataCite](../_sources/daily-20230513/AUTHOR.md) 672 登记、3 页仅辅助。[指定主题的相关替换](../_sources/daily-20230513/AUTHOR.md#其他题摘与-replace-定点关闭)按确版比较。 | 已检查 | 限原榜中所述主题，不把全 CS 条目当候选或逐项细审。 |

## 3. 候选与判断

代表性去重与排除：SRTK v2 新写 DBpedia 支持，但 [0.0.5 的 PyPI 工件元数据](https://pypi.org/pypi/srtk/0.0.5/json) 已在前窗公开。八语种商用模型横比不能把不同提示与有监督 baseline 的差异归于语言或训练机制。Meta Lattice 同时改变广告域、目标、排序阶段及模型规模；正文没有同条件分离两种资源共享的收益、代价或通用训推边界，保留发布事实，不入选。更多版本及同批排除见[定点记录](../_sources/daily-20230513/AUTHOR.md#其他题摘与-replace-定点关闭)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [InstructBLIP: Towards General-purpose Vision-Language Models with Instruction Tuning](https://arxiv.org/abs/2305.06500v1) | 2023-05-12 | 问题条件移入视觉抽取而非只给语言解码；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 Cross-attention fusion](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion)。 |
| [Active Retrieval Augmented Generation](https://arxiv.org/abs/2305.06983v1) | 2023-05-12 | 下一句草案产生前瞻检索查询，再回写该句；2 + 3 + 2 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76 证据缺口后、RaLMSpec 前](../../../../books/part-07-agent/76-rag.md#多跳检索的停止条件应由-evidence-gap-驱动)，[独立 POST](../_sources/daily-20230513/BOOKS_POST_INDEPENDENT.md)通过。 |
| [GPU-initiated Fine-grained Overlap of Collective Communication with Computation](https://arxiv.org/abs/2305.06942v1) | 2023-05-12 | 算子内已就绪分片做早发送而非等整个 pooling kernel 结束；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 kernel 内远端内存](../../../../books/part-04-training-system/36-distributed-training.md#从-collective-call-到-kernel-内-remote-memory)。 |
| [Introducing 100K context windows](https://x.com/AnthropicAI/status/1656700154190389248) | 2023-05-12 | API 输入容量边界从 9K 到 100K；2 + 2 + 1 = 5，公开能力约束变化 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 名义容量不等有效上下文](../../../../books/part-02-model/22-long-context.md#token-数不等于-effective-context)。 |
| [INGENIOUS: Using Informative Data Subsets for Efficient Pre-Training of Large Language Models](https://arxiv.org/abs/2305.06677v1) | 2023-05-12 | 从模型已学表示定期挑代表性小语料；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限语料预算的 BERT 对照，不推出通用最优 selector。 |
| [Evaluating Open-Domain Question Answering in the Era of Large Language Models](https://arxiv.org/abs/2305.06984v1) | 2023-05-12 | 比较同答案在词面、语义裁判与人评下的排序翻转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：样例表明需保留分开的答案与支持评价，不批准任意自动裁判。 |
| [EfficientViT: Memory Efficient Vision Transformer with Cascaded Group Attention](https://arxiv.org/abs/2305.07027v1) | 2023-05-12 | 注意力比例与头的载荷布局影响真实访存和吞吐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定视觉模型与平台，不等 LLM 的端到端推理路径。 |
| [Multimodal Contextualized Plan Prediction for Embodied Task Completion](https://arxiv.org/abs/2305.06485v1) | 2023-05-12 | 将多模态计划和执行器分开，以 oracle 确定另一段残差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：TEACh 的模拟闭环，不保证真实执行、权限或安全。 |
| [Self-Chained Image-Language Model for Video Localization and Question Answering](https://arxiv.org/abs/2305.06988v1) | 2023-05-12 | 问题条件选帧，用回答反馈给时间定位弱监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部读帧权衡，答题标签不是时间真值。 |
| [AfriQA: Cross-lingual Open-Retrieval Question Answering for African Languages](https://arxiv.org/abs/2305.06897v1) | 2023-05-12 | 把跨语检索、翻译及 gold passage 下的读者分验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部语种与语料的证据覆盖。 |
| [Musketeer (All for One, and One for All): A Generalist Vision-Language Model with Task Explanation Prompts](https://arxiv.org/abs/2305.07019v1) | 2023-05-12 | 共享多任务模型中用结构化描述告知读取/输出目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测提示消融，不声称消除多任务干扰。 |
| [Region-Aware Pretraining for Open-Vocabulary Object Detection with Vision Transformers](https://arxiv.org/abs/2305.07011v1) | 2023-05-12 | 在预训练位置表上模拟 ROI crop/resize 条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定开放词检测协议中局部结构约束。 |
| [Patch-wise Mixed-Precision Quantization of Vision Transformer](https://arxiv.org/abs/2305.06559v1) | 2023-05-12 | patch 粒度分配混合位宽，不以层为唯一精度单位；2 + 1 + 2 = 5 | 标准完成 | 仅报告：PTQ 选择代价不等实际部署速度。 |
| [Chain-of-Dictionary Prompting Elicits Translation in Large Language Models](https://arxiv.org/abs/2305.06575v1) | 2023-05-12 | 在缺平行示例时将多语词典映射链写入提示，与拆链对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：低资源翻译及其词典条件，不视作推理能力普遍提升。 |

## 4. 证据与知识整合

更完整的位置、关键对照与限制见[确版作者核对](../_sources/daily-20230513/AUTHOR.md#独立校准补充与确版正文)。

### [InstructBLIP: Towards General-purpose Vision-Language Models with Instruction Tuning](https://arxiv.org/abs/2305.06500v1)

v1 §2.3/表 2 用指令条件化 Q-Former 的固定视觉载荷，在 FlanT5XL 上去条件让 GQA 48.4→45.9、VizWiz 32.7→25.1；26 集分成 13 held-in 和 13 held-out，局部消融不证明跨模型或所有输出空间保真。Ch23 已将当前任务参与视觉读出与作为语言端后缀分开。

### [Active Retrieval Augmented Generation](https://arxiv.org/abs/2305.06983v1)

v1 §3–5 表 3 比较上一句与暂拟下一句作查找，在 2WikiMultihopQA 的 EM 为 39.0 vs 48.8，ASQA-hint 为 42.5 vs 45.9；同模型搜索质量不等总调用/墙钟，掩码与置信度也不是真值。图 5 检索比例升高后，一项饱和、另一项退步，不把比例当通用阈值。Ch76 实际段落将草案提案、原文支持和片段提交分开，保持原停止权限；这一独立证据与回答 gate 是书稿约束，不是原实现所宣称的机制。[POST](../_sources/daily-20230513/BOOKS_POST_INDEPENDENT.md)已核覆盖范围、前后正文和唯一标记。

### [GPU-initiated Fine-grained Overlap of Collective Communication with Computation](https://arxiv.org/abs/2305.06942v1)

v1 §3–4 让已完成的 embedding slice 可与其余工作交叠发送，仍要满足接收侧可见性。2×MI210 跨两节点相对 RCCL，实机融合段平均降低约 31%，4×MI210 节点内约 25% 另含零中间复制；128 节点模拟约 10% 的总体缩短只涉及重叠前向 All-to-All。不授 LLM 后向或任意吞吐外推。

### [Introducing 100K context windows](https://x.com/AnthropicAI/status/1656700154190389248)

[作者公告正文](https://www.anthropic.com/news/100k-context-windows)证实 9K→100K API 容量，同一模型 72K 输入的 22 秒只是一例找改句任务，不是均值、TTFT、模型上限可靠性或与 RAG 的头对头实验。官方发布帖与同窗 beta 澄清已确日；Ch22 不把可输入 token 等同可靠读取，无需整合这条历史容量。

### [INGENIOUS: Using Informative Data Subsets for Efficient Pre-Training of Large Language Models](https://arxiv.org/abs/2305.06677v1)

v1 §3–4 表 1 的 BERT 在 250K 步选样与随机子集的 GLUE 为 81.60 vs 80.64，仍低于 1M 满训练 82.76。同训练步不含同量表示生成与重选开销；不宣布同质量的通用加速。

### [Evaluating Open-Domain Question Answering in the Era of Large Language Models](https://arxiv.org/abs/2305.06984v1)

v1 表 1 同 301 个 NQ-OPEN 输出，InstructGPT few-shot EM 33.9、人评 75.8，且与 EMDR2 的排名反转；语言自动裁判未完全复现人评排序。保留还要独立核回答的证据支持，不能以放宽词面直接宣布事实正确。

### [EfficientViT: Memory Efficient Vision Transformer with Cascaded Group Attention](https://arxiv.org/abs/2305.07027v1)

v1 图 2 的 Swin/DeiT 访存 profiling 至表 6 的 M4 局部消融，将串联分组头换成 MHSA 后 ONNX 吞吐下降 5.9%、ImageNet-1K top-1 下降 1.1 个百分点。限披露 CPU/GPU 和视觉网络，不把吞吐、手机延迟和算子比例合并归因。

### [Multimodal Contextualized Plan Prediction for Embodied Task Completion](https://arxiv.org/abs/2305.06485v1)

v1 表 1–2 在 TEACh 的 direct/assisted 两路径提供 oracle plan 参照；计划无误时仍非完全执行成功，计划编辑距离与闭环成功有各自分母。只推出应分验计划与执行。

### [Self-Chained Image-Language Model for Video Localization and Question Answering](https://arxiv.org/abs/2305.06988v1)

v1 §3–4 表 1/3 比较均匀取 4 帧与从 32 帧按问句挑 4 帧、以及回训是否启用。部分数据集有正增量；额外输入语音、dense 帧不是匹配比较，弱伪标签不能证明定位真实原因。

### [AfriQA: Cross-lingual Open-Retrieval Question Answering for African Languages](https://arxiv.org/abs/2305.06897v1)

v1 §3–5 图 1/表 4–7 把跨语召回与 gold passage 给定后的抽取、生成拆开。部分翻译器不支持某些语种；人工译文或 gold 证据的结果只作相应分支参照，不能以整体均值代替各语人口。

### [Musketeer (All for One, and One for All): A Generalist Vision-Language Model with Task Explanation Prompts](https://arxiv.org/abs/2305.07019v1)

v1 §3 和表 3 在同一共享 backbone 及训练集切片改变任务 prompt 的结构；这支持不同任务可以通过显式输入条件选择行为，不证明任务干扰为零或相对每个 specialist 的成本可比。

### [Region-Aware Pretraining for Open-Vocabulary Object Detection with Vision Transformers](https://arxiv.org/abs/2305.07011v1)

v1 表 5 匹配 LVIS 受测 ViT-B/16 的较窄 CPE 对照，APr 23.8 vs 21.4，直接裁 feature 为 20.6；focal/候选区域变化须分开计，不对任意类型位置输入外推。

### [Patch-wise Mixed-Precision Quantization of Vision Transformer](https://arxiv.org/abs/2305.06559v1)

v1 §III/IV 表 I–II 用 patch 敏感度和 attention 分配 2–8 bit 的 PTQ，不把可达的精度折衷当作底层异精度 kernel 的吞吐证明。作者比较 Hessian 的耗时是构造敏感度指标、不是在线实际推理。

### [Chain-of-Dictionary Prompting Elicits Translation in Large Language Models](https://arxiv.org/abs/2305.06575v1)

v1 §2–4 把缺上下文示例时的词项桥接单独供给模型；与相同词典信息拆成独立提示的对照支持结构增量。FLORES-200 上从英语到西里尔塞尔维亚语的 ChrF++ 3.08→42.63 只是单语向与界定模型条件，并未匹配总 prompt token、收词费用或测其他任务的词义泛化。

## 5. 缺口与下一步

- 本窗终态保留：§2 未恢复的同期机构目录不用于正面证据、Books 或无遗漏判断；仅在取得当窗可定日的原始官方索引、具名精确版本或明确研究公告时，定点重开对应来源。Hunyuan 保持暂停，仅用户重新授权时恢复。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日独立回执](../_sources/daily-20230513/FINAL_INDEPENDENT.md)核对原榜限域、13 篇确版论文及 Anthropic 具名发布、分层排除与实际 Books；SRTK 的前窗 PyPI 工件未重列，ERNIE 单分支结果不扩大为机构全档。FLARE 的独立 [PRE](../_sources/daily-20230513/BOOKS_PRE_INDEPENDENT.md) 与[实际 POST](../_sources/daily-20230513/BOOKS_POST_INDEPENDENT.md)均通过。V3 格式与一致性校验通过，不代语义复核。
