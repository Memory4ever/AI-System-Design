# Daily Research — 2023-10-25

**规范：** V3
**窗口：** 2023-10-24 ～ 2023-10-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T20:19:41+08:00

## 1. 结论

已验收 23 个家族（12 个首版公告、1 个早发机制的新增对照、10 个重要修订）。扩大训练坐标跨度不等于读过被跳过的内容，该边界已整合进 Ch22 并通过独立写后。按模型差异选人评题改变测量人口；SpecTr 的 PaLM-2 墙钟晚于小模型实验；OmniQuant 新增的是 Falcon-180B 容量和质量对照，不是校准表或服务吞吐。

同期 arXiv 官方回放已确认 1–1324 是一页全部公告位置，而不是候选数。已进行第二轮 New/Cross 主题发现、21 组具名父子版本核对和非 CS 登记主题补检；无法恢复的原件按 §5 隔离，不把缺档当全覆盖。详见[同日来源](../_sources/daily-20231025/SOURCES.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)全量 1,481 项有时区日期，窗内 0，紧邻 10-19、10-25 UTC；[10-23](https://web.archive.org/web/20231023110608id_/https://openai.com/research)和[10-25](https://web.archive.org/web/20231025164958id_/https://openai.com/research)策展页同有 20 条可见研究链接 | 受阻 | RSS 已检查；两端快照不代本窗完整 Research 目录。只在取得同期目录或能定窗的具名技术原件时重开；#239 确版差额见 OpenReview |
| SRC-ANTHROPIC | [10-23 研究目录](https://web.archive.org/web/20231023072207id_/https://www.anthropic.com/research)读到 10-17 CCAI；现行 Research 实取 | 受阻 | 前置快照与现首页不构成当窗覆盖；需同期可枚举目录或官方技术原件 |
| SRC-GOOGLE-AI | [DeepMind Pubs p8–9](https://deepmind.google/research/publications/page/9/)、[Research 10 月博客](https://research.google/blog/2023/10/)与[2023 论文目录](https://research.google/pubs/?category=2023)；SpecTr #707 已与 10-15 论坛回放确版比较 | 受阻 | 书目年级字段不能定更多材料的公开日；以同期可定日的研究目录或当窗具名首方材料恢复 |
| SRC-META-AI | [Research 近窗历史页](https://web.archive.org/web/20231022094403id_/https://ai.meta.com/research/)、Blog p13–15、具名日期搜索；[HomeRobot 目录卡](https://ai.meta.com/research/publications/homerobot-open-vocabulary-mobile-manipulation/)日期为 10-24，但[六月 arXiv 家族](https://arxiv.org/abs/2306.11565v1)已有核心系统 | 受阻 | 现行精选与旧首页不支持完整覆盖；如有本窗新增确版及可证公开时点，只重开具名差额 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)及 Qwen/Qwen-VL/Qwen-Audio 三主支和九个 HF 仓（含 VL-Chat 第二页），所核窗口均无项 | 受阻 | 公开主支只说明具名版本，需同期 Research 索引或可定日新技术原件恢复 |
| SRC-DEEPSEEK | Coder/LLM 两主支限窗组空；近同期官网本轮 503 | 受阻 | 需同期 Research 可枚举目录或实际可定日的早期技术原件 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)与[官方 Cookbook 主支](https://github.com/MoonshotAI/MoonshotAI-Cookbook/commits/master/)限窗提交组空 | 受阻 | 需当时的 Kimi 技术目录或具名可定日原件 |
| SRC-TENCENT-HUNYUAN | 按用户指示暂停，未访问 | 受阻 | 仅明确授权恢复才重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)和[官方发布说明](https://docs.z.ai/release-notes/new-released)实取；ChatGLM2/3、CogVLM 主支限窗组空 | 受阻 | 现行文档和公开分支不是同期目录，需原始当日公告、制品或研究入口 |
| SRC-BYTEDANCE-SEED | [官方 2023 题录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true)全 11 条无后页，紧邻北京时间 10-20 SALMONN、11-18 Make Pixels Dance | 受阻 | 当前回填库窗内 0；只用同期发布原件扩大覆盖声明 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与 ERNIE develop / release/v1.5 两主支，限窗组空 | 受阻 | 缺同期可枚举技术目录或具名 10-24 原件 |
| SRC-XIAOMI-MIMO | [官方 MiMo 仓](https://github.com/XiaomiMiMo/MiMo)与[公司 2025 记录](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)将注册研究线定位在 2025 | 不适用 | 不对小米其他工作外推 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Blog](https://agent.minimax.io/docs/techblog)和[官方仓](https://github.com/orgs/MiniMax-AI/repositories)实取，不能回溯为 2023-10-24 发布账 | 受阻 | 需早期 abab 具名技术原件或同期索引 |
| SRC-ARXIV | [同期 CS 全页](https://web.archive.org/web/20231024144735id_/https://arxiv.org/list/cs/new)：Tue 24，New #1–723、Cross #724–795、Replacement #796–1324；题摘语义补检、21 对精确版及 681 个榜外登记项的主题发现见[来源账](../_sources/daily-20231025/SOURCES.md#后批覆盖与早稿处置) | 受阻 | 全 CS 现存页已处理，十二分科回查未取得该日独立列表与专属修订；如恢复带日期及分页的目标分类原件，只筛未被当前全 CS 证明的相关段 |
| SRC-OPENREVIEW | 具名 iCT、O3D、SpecTr：前二固定稿官方 HTTP 403、当前档无正文，SpecTr 10-15 公开回放实取并已比较新增实验 | 受阻 | iCT 与 O3D 只在目标 ICLR 当批固定附件或可认证相同内容的首方等件恢复时比差分；不扫整届会议、不采晚版数字 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Extending Input Contexts of Language Models through Training on Segmented Sequences](https://arxiv.org/pdf/2310.14633v1) | 2023-10-24 | 在加载 token 预算不变时跳过文档内部分片段但保留原坐标，测试跨更远距离训练；2+2+3=7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 的位置与可见性](../../../../books/part-02-model/22-long-context.md#位置索引一致性需要保持内容与可见性不变)，补充抽片但不压缩坐标这条分支，独立写后通过 |
| [Tree of Clarifications: Answering Ambiguous Questions with Retrieval-Augmented Large Language Models](https://arxiv.org/pdf/2310.14696v1) | 2023-10-24 | 搜证后展开多个解释，并对原始问题的范围做剪枝；2+2+2=6 | 标准完成 | 仅报告：[Ch76](../../../../books/part-07-agent/76-rag.md)已有查询改写和分支证据验收，Ch78 才拥有向用户确认；这里是受限自动答复对照 |
| [Which Prompts Make The Difference? Data Prioritization For Efficient Human LLM Evaluation](https://arxiv.org/pdf/2310.14424v1) | 2023-10-24 | 按各模型预测分布差异优先选人评题而非平均抽题，减少局部不分胜负题；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已区别高信息题、比较人口与不确定排序 |
| [HallusionBench: You See What You Think? Or You Think What You See?](https://arxiv.org/pdf/2310.14566v1) | 2023-10-24 | 成对编辑图像改变正确答案；补图前后另测语言先验与视觉条件冲突；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已分输入干预和逐能力评价，不引入后版榜单 |
| [MCC-KD: Multi-CoT Consistent Knowledge Distillation](https://arxiv.org/pdf/2310.14747v1) | 2023-10-24 | 多理由经多样性筛选，对同题答案分布加双向一致性，不强制理由文字一致；2+2+2=6 | 标准完成 | 仅报告：[Ch29](../../../../books/part-04-training-system/29-sft.md)监督轨迹选择和结果验收仍独立；此小规模目标对照不改通用合同 |
| [Beyond Yes and No: Improving Zero-Shot LLM Rankers via Scoring Fine-Grained Relevance Labels](https://arxiv.org/pdf/2310.14122v1) | 2023-10-24 | 同任务比较等级的语言语义与映射方式，增加同级数的数字标签并不等价；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有 query 内顺序与分值校准分责；不宣称分桶为概率真值 |
| [ALCUNA: Large Language Models Meet New Knowledge](https://arxiv.org/pdf/2310.14820v1) | 2023-10-24 | 人工构造新实体并对已有项做属性变更和删减，拆开记住新事实、辨父实体和新旧多跳关联；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已区分参数记忆与受控新证据，不把人工实体当真实世界泛化 |
| [Penalty Decoding: Well Suppress the Self-Reinforcement Effect in Open-Ended Text Generation](https://arxiv.org/pdf/2310.14971v1) | 2023-10-24 | 将重复惩罚限定于近期 token，另外控制 EOS，分开验重复、短答与连贯；2+2+2=6 | 标准完成 | 仅报告：[Ch44](../../../../books/part-05-inference-system/44-decode.md)已有历史依赖 logits 变换及停止条件分责；此版为单模型局部对照 |
| [SpecTr: Fast Speculative Decoding via Optimal Transport](https://arxiv.org/pdf/2310.15141v1) | 2023-10-24 | 新论文对照：从早稿 6M/97M 的每次调用 token 数扩至 PaLM-2 墙钟和块效率，二者不同比例；2+2+3=7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)已有多候选分布合同和接受率不等延时，只收确版新增证据 |
| [ATMAN: Understanding Transformer Predictions Through Memory Efficient Attention Manipulation v3](https://arxiv.org/pdf/2301.08110v3) | 2023-10-24 | 重要修订：新增 BLIP 的归因对照，像素粒度表为其他方法的比较，不重复评分 | 深入完成 | 仅报告：[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有 attribution 的对象、扰动和量尺合同 |
| [Context-faithful Prompting for Large Language Models v2](https://arxiv.org/pdf/2303.11315v2) | 2023-10-24 | 重要修订：Llama-2 分开测取上下文与真实答案，展示二者可以反向移动，不重复评分 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)的相关性、真实性和消费分离 |
| [Towards Being Parameter-Efficient: A Stratified Sparsely Activated Transformer with Dynamic Capacity v2](https://arxiv.org/pdf/2305.02176v2) | 2023-10-24 | 重要修订：增加 OPUS-100 同总参数但非等计算的对照；多语切片未一致改善，不重复评分 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)已有容量、活跃参数和负载分责 |
| [Active Retrieval Augmented Generation v2](https://arxiv.org/pdf/2305.06983v2) | 2023-10-24 | 重要修订：增加旧上下文查询长度扫参，为向前生成的 query 增更强对照，不重复评分 | 深入完成 | 仅报告：[Ch76](../../../../books/part-07-agent/76-rag.md)已分主动取证和回答消费，不写模型通用最优检索窗 |
| [Grammar-Constrained Decoding for Structured NLP Tasks without Finetuning v3](https://arxiv.org/pdf/2305.13971v3) | 2023-10-24 | 重要修订：语法约束扩到句法分析，并把 CPU 约束执行与模型解码分账，不重复评分 | 深入完成 | 已有覆盖：`INFER-DECODE` [Ch44](../../../../books/part-05-inference-system/44-decode.md)的输出支持、语义检查及代价合同 |
| [Enhancing Retrieval-Augmented Large Language Models with Iterative Retrieval-Generation Synergy v2](https://arxiv.org/pdf/2305.15294v2) | 2023-10-24 | 重要修订：新开放模型对照区分跨模型迁移与增加检索迭代的实际效果，不重复评分 | 深入完成 | 仅报告：[Ch76](../../../../books/part-07-agent/76-rag.md)已有迭代检索与回答验证的边界 |
| [Optimized Network Architectures for Large Language Model Training with Billions of Parameters v2](https://arxiv.org/pdf/2307.12169v2) | 2023-10-24 | 重要修订：通信式、单卡带宽和训练批量一并修正，域大小的估计转折相应变化，不重复评分 | 深入完成 | 仅报告：[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)的跨域带宽模型不得沿用旧参数或当实测 |
| [OmniQuant: Omnidirectionally Calibrated Quantization for Large Language Models v2](https://arxiv.org/pdf/2308.13137v2) | 2023-10-24 | 重要修订：新增 Falcon-180B 的同低位格式容量与质量对照；并非端到端吞吐，不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)已有校准人口与后端独立验收 |
| [Revisiting Block-based Quantisation: What is Important for Sub-8-bit LLM Inference? v2](https://arxiv.org/pdf/2310.05079v2) | 2023-10-24 | 重要修订：新增 W6A6 不同模型的 PPL 与 FP32/INT8 对照，限制只报告一种模型的适用边界，不重复评分 | 深入完成 | 仅报告：[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)现有块统计和低位格式合同，不从 PPL 推部署吞吐 |
| [LoftQ: LoRA-Fine-Tuning-Aware Quantization for Large Language Models v3](https://arxiv.org/pdf/2310.08659v3) | 2023-10-24 | 重要修订：表 5 的一个 QLoRA 基线下修，缩窄原 PPL 优势，不重复评分 | 深入完成 | 仅报告：修正 [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)相关比较的引用边界，不改 10-15 的材料归属、不写章 |
| [Ensemble-Instruct: Generating Instruction-Tuning Data with a Heterogeneous Mixture of LMs](https://arxiv.org/pdf/2310.13961v1) | 2023-10-24 | 小型教师先按任务类型拆模板，再以独立来源的一致度筛生成实例；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)已有生成来源、筛选人口与终验分账 |
| [Orthogonal Subspace Learning for Language Model Continual Learning](https://arxiv.org/pdf/2310.14152v1) | 2023-10-24 | 按任务冻结已有 LoRA 并对新增输入子空间施相互正交损失，在保留旧任务与容量增加间切换；2+2+3=7 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)的任务因子正交、支持与保留输出分验，方法作为有限旧证据 |
| [The BLA Benchmark: Investigating Basic Language Abilities of Pre-Trained Multimodal Models](https://arxiv.org/pdf/2310.15061v1) | 2023-10-24 | 固定图像和语法构造比较真假描述及其独立精度，隔离语义角色和简单字符串匹配；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有成对干预与按构念拆分 |
| [Federated Learning of Large Language Models with Parameter-Efficient Prompt Tuning and Adaptive Optimization](https://arxiv.org/pdf/2310.15080v1) | 2023-10-24 | 先确定参与客户端共同训练的 prompt 层，再分别维护端侧与中心更新状态，非把全部可训练参数视为通信对象；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#联邦协作先定义共同对象再定义-merge)已分共享坐标、局部更新与聚合 |

## 4. 证据与知识整合

### [Extending Input Contexts of Language Models through Training on Segmented Sequences](https://arxiv.org/pdf/2310.14633v1)

New #461；采用当窗 v1 §§3–5、Fig. 1 机制、Fig. 2 OOTB 外推、Tables 3–5，不换用后续会稿。续训抽取连续不重叠的片段并保留原坐标，实际省略其它 token。Table 4 的 OOTB 已经在原长度完成 arXiv 域适配；对比此基线，抽片续训的四倍长度 PPL 在 Pythia 为 69.288→5.891、Bloom/ALiBi 为 7.773→7.295，不是域适配本身的效果。Table 5 单独比较原长度再训与抽片，ALiBi 为 7.417/7.295、APE 为 7.050/6.425（均在四倍长度评价）。Table 3 的开发集 APE 完整长训用两倍长度，四倍测试为 7.819，抽段 0.25 为 7.989；RoPE 缺对齐的完整长训数。局部 PPL、不变的训练输入长度均不能替代长文任务、硬件预算或线上成本。Ch22 把保留同内容的位置扰动与实际删片分开，保留短窗和连续长文回归。

### [Tree of Clarifications: Answering Ambiguous Questions with Retrieval-Augmented Large Language Models](https://arxiv.org/pdf/2310.14696v1)

New #491；v1 §3、Fig. 2、§4 Tables 1–3。用外部证据展开候选释义，给节点回看根问题，删虽然自洽却答偏原范围的节点；不取真实用户意图，也不是可靠拒答。ASQA 开发集同 GPT-3+RAC，树不剪/剪的 D-F1 为 32.4/33.7，ROUGE-L 却 40.0/39.7；Table 3 自证过滤剩 4,239 个节点且 Answer-F1 59.3，未剪为 12,838 个及 40.9，分母和人口同时变化。检索、树扩张、自评分、最终重写全计费；训练量、证据相同或不同 API 总调用未配齐。Ch76 的信息需求拆分、证据消费与最终答案独立验收可承载，保有限证据，不转写为 Ch78 的向用户询问机制。

### [Which Prompts Make The Difference? Data Prioritization For Efficient Human LLM Evaluation](https://arxiv.org/pdf/2310.14424v1)

New #342；v1 §§2–4、Table 2，§5/Figs. 5–6。先以模型输出分布 KL 或条件交叉熵排序 prompt，再分配人工成对标签，不把预测差异当标签。Flan-T5-XXL/XL 的同对 top20% KL 子集比随机相对少 54.64% 的平局，交叉熵对应 51.15%；不是减少了 54.64% 的总标注或跨模型都保留排名。完整人工汇总的作者 Elo 是这批人口的参照，不是外部应用真值；Elo 更新顺序及被选人口会变，弱覆盖不能静默认证。Ch66 已分高区分度选题、人口变化、区间重叠时 tie/unknown 与成本；保随机人口及未过筛覆盖，另外核部署分布，不再写 Books。

### [HallusionBench: You See What You Think? Or You Think What You See?](https://arxiv.org/pdf/2310.14566v1)

New #426；取 24 页 v1 §2.1–2.4、Figs. 1–3、13、18，不用 CVPR 2024 的 question-pair 榜或后来仓库统计。固定问题，对必须看图的题换局部内容让真值翻转；对有常识基线的题加/去视觉补充，区分用错语言先验与没读懂图。文中报告 GPT-4V 能说出若干错视名称，却不能随编辑图更新回答；Fig. 18 的旋转又改变模型作答，不能只从文字推断错误来自哪一层。材料是有意挑选的难例，不估计真实分布频率或检测器因果；核对干预后真值、视觉支持和原始作答。Ch66 已有成对视觉输入和原图/中间表示的分段验收；此版仅留反例。

### [MCC-KD: Multi-CoT Consistent Knowledge Distillation](https://arxiv.org/pdf/2310.14747v1)

New #516；v1 §§3–4/Tables 2–4。多条候选理由筛多样性，再让同题不同理由条件下的答案分布通过双向 KL 接近；一致是目标而不是真值，老师也可能出错。表 2 的 LLaMA-7B Vanilla KD→MCC-KD，GSM8K 38.01→41.58；13B 的 CommonsenseQA 78.42→78.46，不能将所有任务写为显著上升。表 3 固定五条理由的所核消融区分去掉损失与去掉筛选，仍非跨不同学生、训练语料和费用的共同结论。制备、筛选、多个前向及独立任务回归全计费；Ch29 不将答案一致当轨迹可信或新的人工监督，论文只保局部实验。

### [Beyond Yes and No: Improving Zero-Shot LLM Rankers via Scoring Fine-Grained Relevance Labels](https://arxiv.org/pdf/2310.14122v1)

New #206，v1 §§3–4/Tables 2–3/Fig. 2。对点式重排的等级 verbalizer，以分布期望或峰值似然得到排序分；8 个 BEIR 集均值 NDCG@10 从文本 2 级 0.4789 到 3 级 0.4992，而恰同为三档的数字 0–2 为 0.4768。更多档可退，且期望不是每题都胜峰值；分数不是 calibrated relevance，另计候选集曝光、每文档评分调用和独立域回归。Ch66 已把 grade 的语义、局部顺序与跨 query 校准拆开。

### [ALCUNA: Large Language Models Meet New Knowledge](https://arxiv.org/pdf/2310.14820v1)

New #553，v1 §3/Fig. 1/§4 Tables 1–3。受控改变相关实体、属性或边，让旧模型记忆不能作为答题真值；分别测试理解、区分和多跳关联。ChatGPT zero-shot CoT 对三种构念为 68.75/61.78/35.36；换到 ChatGLM，CoT 的关联比 vanilla 由 10.29 降至 4.97。题生成依赖结构化源，合成标签与现实新事实、部署全域、模型参数更新不等；有些问题还依赖已有实体边。Ch66 已能用外部真值与反事实切片验知识边界，不能以本表签全球准确。

### [Penalty Decoding: Well Suppress the Self-Reinforcement Effect in Open-Ended Text Generation](https://arxiv.org/pdf/2310.14971v1)

New #626，v1 §§3.2–3.4/§4 Tables 2–4/附录 B。保留窗口内重复惩罚，独立调整 EOS 而非扩大整个历史惩罚。GPT-2 XL/WebText 下相对 contrastive，diversity 98.73 对 91.26、MAUVE 95.43 对 92.54，但 coherence -2.15 对 -1.38、平均长度也不同。局部指标不保证事实、读出稳定性或推理性能。算法印刷和数学叙述不作为未经独立验证的可执行 EOS 公式；Ch44 已分别验停止、分数变换与实际输出。

### [SpecTr: Fast Speculative Decoding via Optimal Transport](https://arxiv.org/pdf/2310.15141v1)

New #707。实际读到 [10-15 公开论坛回放](https://web.archive.org/web/20231015073609id_/https://openreview.net/pdf?id=d0mGsaheuT) 18 页、§§4–7/Table 1：按目标边际验多候选、优化集合命中及 6M/97M 的 LM1B 测试已存在。10-24 arXiv v1 §§5–7/表 1/App. E 只收新的 PaLM-2 Gecko/Bison 工况：同为长度 8，单草稿相对基线墙钟 1.56×，八草稿 2.13×；block efficiency 2.9→4.0，不可替墙钟；长度 4 单草稿反而比长度 8 的同法快（1.67× vs 1.56×）。1,000 个测试提示、三 seed，无端到端服务队列复现。候选选择及残差须仍保留目标边际；近似命中最优不是近似最终分布，更不认证任何 tree verifier。Ch48 已分多候选 proposal law、残余和执行开销，不重复写，也不宣称 10-24 首发机制。

### [ATMAN: Understanding Transformer Predictions Through Memory Efficient Attention Manipulation v3](https://arxiv.org/pdf/2301.08110v3)

Replacement #923，[v2](https://arxiv.org/pdf/2301.08110v2) 15 页到 v3 23 页。新增 App. A.10 的 BLIP Table 3，相对 Chefer，mAP 59.7→64.6、mAR 20.2→26.4。Table 2 的像素粒度是 IxG/IG/GC 的比较，不是 ATMAN 的像素级消融；v2 已讨论这些基线。不能把另一模型的支持及另一个粒度的分数当同口径热图，也不能据此证明内部归因真值或省所有请求显存。Ch66 已规定归因的路径与干预预算，留此边界而不复写。

### [Context-faithful Prompting for Large Language Models v2](https://arxiv.org/pdf/2303.11315v2)

Replacement #961，对比 [v1](https://arxiv.org/pdf/2303.11315v1) 只有原 GPT-3.5 主对照，v2 §4.2/Table 2 增 Llama-2-7B-chat，把遵从来源的相对量和任务准确并报。反事实检索任务中 counter-demo 基线至 Opin+Instr 的 `ps` 76.3→77.3，F1 却 38.9→36.9。引用/指示改变读取方式，不证来源真实或事实忠实；保有冲突的外部真值，不传播样例的反事实结论。Ch76 已分证据是否交付、是否使用、输出是否正确，采用为局部反侧。

### [Towards Being Parameter-Efficient: A Stratified Sparsely Activated Transformer with Dynamic Capacity v2](https://arxiv.org/pdf/2305.02176v2)

Replacement #988；固定 [v1](https://arxiv.org/pdf/2305.02176v1) 至 v2 §5/Table 3 补 OPUS-100。沿用 Table 2 各自配置，Vanilla MoE 和 SMoE-4-12 均为 963M 总参数，但分别为 606M、656M FLOPs/token。平均 BLEU 31.36→32.37，低资源译向英语则 33.21→31.37。均分不保各语言；这是非等计算的质量对照，未实际测专家通信。Ch21 已分总/激活参数、容量和负载，不添默认路由方案。

### [Active Retrieval Augmented Generation v2](https://arxiv.org/pdf/2305.06983v2)

Replacement #999，[v1](https://arxiv.org/pdf/2305.06983v1) 已有用预生成下一句触发检索和前后句比较。v2 §6.2/Table 4 增历史窗长度 16/32/48/全部；2WikiMQA 的 EM 分别 43.2/43.6/40.0/39.0，旧历史全窗不是对照最强点。不能从一套检索/提示推出通用最优长度；更多检索、候选生成与可用证据仍需回归，Ch76 无新增机制。

### [Grammar-Constrained Decoding for Structured NLP Tasks without Finetuning v3](https://arxiv.org/pdf/2305.13971v3)

Replacement #1033；固定 [v2](https://arxiv.org/pdf/2305.13971v2) 15 页和 v3 21 页。v3 §4.3–5/Table 3–5/附录 H 新增 constituency parsing 与按任务计约束开销；CPU 约束估测 cIE/ED/CP 各 69/1/4 ms/token，而 A100 未约束 7B 解码为 54 ms/token，异设备、不能直加承诺 E2E。合法集合内仍可优先出空串，旧版已有长归一缓解，不认作新语义保证。Ch44 已分 token 支持、最终解析与业务语义，保原无约束对照、失败回退和完整性能验收。

### [Enhancing Retrieval-Augmented Large Language Models with Iterative Retrieval-Generation Synergy v2](https://arxiv.org/pdf/2305.15294v2)

Replacement #1074：固定 [v1](https://arxiv.org/pdf/2305.15294v1) 12 页的闭源对照不假设可迁移。v2 附录 Table 8 新列 Llama-2-13B/70B。13B StrategyQA 一轮为 62.8，低于直接使用检索的 63.3；二轮 67.2。这里的 Acc† 用 text-davinci-003 评分，不等人工 gold，不把一轮与二轮的费用等同。Ch76 已要求重检索和最终正确分验，保可观测反侧。

### [Optimized Network Architectures for Large Language Model Training with Billions of Parameters v2](https://arxiv.org/pdf/2307.12169v2)

Replacement #1140，固定 [v1](https://arxiv.org/pdf/2307.12169v1) 到 v2 §§2–4/Eqs. 1–3/Figs. 7–8。名义每卡带宽 7.68→7.2 Tbps、跨域式的模型通信项改为原两倍，GPT-3 输入假设 32M→3.2M tokens；模拟 32→64 的训练迭代降幅从 GPT-3/第二工况 12%/37% 改 28%/33%，512→1024 的 v2 仅 3.8%/5.3%。它同时修正多个假设；不将模拟数写成任意部署实测，选择域仍应看 collective、工作负载及可用带宽。Ch36 不靠旧估计，本次不另写。

### [OmniQuant: Omnidirectionally Calibrated Quantization for Large Language Models v2](https://arxiv.org/pdf/2308.13137v2)

Replacement #1166，核 [v1](https://arxiv.org/pdf/2308.13137v1) 至 v2 §4.1/App. A6 Table A9：Falcon-180B 同为 W3A16g512，RTN 与 OmniQuant 均报 65 GB、单 A100 80 GB；WikiText2 PPL 5.33/3.71，BoolQ 78.37/84.03。浮点参照报告 335 GB、5 张 A100、PPL 3.29、BoolQ 86.85，设备不配平。不把模型放置容量当吞吐或两个方法的总成本；低位质量改善也未追平浮点参照。校准量与域的表在 v1 已有，不计本窗新增。Ch49 已分校准、目标格式、实际后端和上线回归。

### [Revisiting Block-based Quantisation: What is Important for Sub-8-bit LLM Inference? v2](https://arxiv.org/pdf/2310.05079v2)

Replacement #1223。v2 §4/Table 4 较 [v1](https://arxiv.org/pdf/2310.05079v1)新增家族同格式比较；LLaMA-7B BFP/FP32 PPL 5.83/5.79，Vicuna-7B 7.08/7.06。表 4 明示不含 GPTQ、SmoothQuant-c，不能作这些方案的部署排序；仿真算术密度和局部 PPL 也不等实际硬件吞吐、任务质量或对全长输入安全。Ch49 既有格式/执行分责，无需扩写。

### [LoftQ: LoRA-Fine-Tuning-Aware Quantization for Large Language Models v3](https://arxiv.org/pdf/2310.08659v3)

Replacement #1254，固定 [v2](https://arxiv.org/pdf/2310.08659v2) 与 v3 Table 5/p.12。LLaMA-2-7B、4-bit、r64、五 seed 中位数：QLoRA WikiText-2 PPL 7.41→5.70，LoftQ 仍 5.24；差额从 2.17 降为 0.46，同表 GSM8K 35.1 vs 35.0 不改。只把它视作新的公开表值，不猜修订原因、训练运行改变或仓库权重日期；不移动 10-15 的原家族，不改 Books。

### [Ensemble-Instruct: Generating Instruction-Tuning Data with a Heterogeneous Mixture of LMs](https://arxiv.org/pdf/2310.13961v1)

New #131，v1 §2/Fig. 1/表 3–4。同一任务实例的三个较小模型输出先跨源作 ROUGE-L 两两比较，最低一致度过门槛后用最高一致对中的文本，不是独立事实核验。表 4 同一 Pythia-1.4B：FALCON 单源 30,537 条 34.4，异构实例集 26,701 条 37.1，同源 ensemble 26,503 条反而 32.9。训练人口不同，不能隔离为「集成净提升 2.7」；训练每个教师不等服务部署，所有生成及异构答案核验计费。Ch27 已区分标签生产和过滤是否可信，保目标人工回归或单教师对照。

### [Orthogonal Subspace Learning for Language Model Continual Learning](https://arxiv.org/pdf/2310.14152v1)

New #218，v1 §3 Eq. 4–8/Fig. 2、§4/Table 2。只训练当期 LoRA 因子和其输入子空间相对冻结旧因子的正交罚，把旧参数不变与旧输出不变分开；有限损失不保证精确正交，叠加贡献仍可能改旧任务。T5-large 表 2 三次的最后任务后平均：标准组 O-LoRA 75.8、ProgPrompt 75.1；更多任务组 69.6 对 77.9，不能跨任务规模宣称全局胜出。存储随任务因子增长，正则、训练及旧任务验证全计费，质量不合可退按任务部署或保原 adapter。Ch30 已分因子坐标、共享/独占支持、实际叠加与是否遗忘，不另写。

### [The BLA Benchmark: Investigating Basic Language Abilities of Pre-Trained Multimodal Models](https://arxiv.org/pdf/2310.15061v1)

New #670，v1 §§3–5.1/Table 2。按主/被动、并列、关系从句造图句真假对，再分真侧/假侧 precision，不将一个偏好总分等同结构理解。BLIP2 零样本主动/被动 64.15%、并列 52.10%、关系从句 52.19%；相同三类人参考为 92/90/85%，其否定和正例精度并不对称。人工比较规模、自动构造和不同模型读法限定适用范围；不从此单题推端到端视觉语义或工具性能。Ch66 已用配对干预和人口分轴保这些判断。

### [Federated Learning of Large Language Models with Parameter-Efficient Prompt Tuning and Adaptive Optimization](https://arxiv.org/pdf/2310.15080v1)

New #679，v1 §§3.2–3.4/Alg. 1/Fig. 2/Tables 1–3。冻结主干后先同步全部层的 prompt 参数若干轮；随后以隐状态关联和曲率启发式、经中心汇总筛选共享层，进入选择性通信和本地与中心分开的状态更新。选层不消除起步通信。Table 2 达到同目标时，FedPepTAO/MomS+AdamD 在 MRPC 为 230/1178 秒，QNLI 反为 781/697 秒，斜杠是未达门槛而非零时间；跨任务阈值不可混成总倍数。网络负载、参与人口与长期状态仍需分验，不授隐私或任意规模收益。Ch36 已分共享状态、通信资格与局部训练。

## 5. 缺口与下一步

- **本窗终态保留项，不用于正面证据、Books 或无遗漏断言。** [iCT](https://openreview.net/pdf/fe6fad62242db75fbcb857932decf47a79fd1af4.pdf) 与 [O3D](https://openreview.net/pdf/f54d2dddbd15b3e5b7e598b50100f7b7ea4e251d.pdf) 同属早 ICLR 批；当批记录可定身份和较早公开窗，不能代确版。只在绑定同一指针的 PDF 或可认证同内容的首方副本恢复时比早晚正文；不凭当前正文宣称本窗新机制或无差额，不重开邻日报。
- **机构与分科原件：** §2 已列每条实际访问范围。新得同期官方分类页须含日期和页段，机构须有当窗可定日研究记录或具名制品/技术原件；只重开相应来源切片，不把当前目录或旧仓零记录计为整站零命中。

## 6. 复核

复核者：Nietzsche（非日报与 Ch22 新段作者）

[独立复核](../_sources/daily-20231025/INDEPENDENT-REVIEW.md#修订后日级复核)覆盖 23 项日期、确版对照和 Books 决定、当日来源范围及高信号和代表排除；实稿已纠正 #461 训练基线、#988 计算量、#1166 版本差额、#923 像素对照对象和 #679 暖启通信。复核者另读回 [Ch22 实际写入和相邻段](../_sources/daily-20231025/INDEPENDENT-REVIEW.md#461-实际书稿-post)，核定跨段监督例仅适用于拼接抽片，不延伸到另一连续后缀分支。外部缺档留有定点条件，不是未处理的普通待办。

结论：通过
