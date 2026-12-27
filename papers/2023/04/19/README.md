# Daily Research — 2023-04-19

**规范：** V3
**窗口：** 2023-04-18 ～ 2023-04-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T11:53:39+08:00

## 1. 结论

4 月 18 日实际公告三栏及 20 项精确证据已通过整日独立复核。Gist 的近似压缩与精确前缀缓存分开；DisCo-CLIP 只物化每卡的本地行但不免梯度通信，该工作点已写入 Ch36 并通过独立 POST；OliVe 保护离群值的代价是普通邻值失真及专门执行。OpenAssistant 本窗只记论文的采集与评价证据，不记数据制品首次开放。

## 2. 来源覆盖

当日原件窗口、查询参数和主题边界见 [DISCOVERY](../_sources/daily-20230419/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1492 项本窗 0；[Research 原件](../_sources/daily-20230419/20230418151525.openai-research.html.gz)同窗 15:15:25Z 实际重放，Research Papers 最新可见日为 2023-03-17，本窗无。 | 已检查 | 限可见新闻 RSS 与 Research Papers 列表，不证归档或所有频道完备。 |
| SRC-ANTHROPIC | Research 与 News 固定端点同窗 CDX 200 空。 | 受阻 | 空捕获不等同期无研究。 |
| SRC-GOOGLE-AI | [Blogger Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-17T16:00:00Z&published-max=2023-04-18T16:00:00Z&max-results=50)总数 0；Google Publications、DeepMind Research 和 Blog 的精确 CDX 空。 | 受阻 | Blog 非论文和 DeepMind 全档。 |
| SRC-META-AI | [旧 Publications 原件](../_sources/daily-20230419/20230418061219.meta-publications.html.gz)同窗 06:12:19Z 实际重放；可见首批标的是 06-18～08-06 公布日期，另有 Load More；新站 Publications 精确 CDX 200 空。 | 受阻 | 可见未来日标与公告归属分开，未恢复覆盖本窗的后页或具名原件。 |
| SRC-QWEN | 官方站 URL 本窗 CDX 200 空；[阿里云原始通义发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)明标北京 04-11，不作本窗事件。 | 受阻 | 排除这个具名早发，仍缺同期目录或新发布原件。 |
| SRC-DEEPSEEK | 现行模型主页同窗 CDX 空。 | 受阻 | 缺同期模型线可检索目录。 |
| SRC-MOONSHOT | Kimi 平台博客同窗 CDX 空。 | 受阻 | 缺当期模型线原件。 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，未访问。 | 受阻 | 只在解除暂停后定点重开。 |
| SRC-ZAI | Research URL 同窗 CDX 200 空；[ChatGLM-6B 当窗主支历史](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-17T16%3A00%3A00Z&until=2023-04-18T15%3A59%3A59Z&per_page=100)复试遭 403 限流。 | 受阻 | 需要具名公开版本原件；提交时刻不代公网事件。 |
| SRC-BYTEDANCE-SEED | [2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) US/CN 论文/博客 11/0/0/0，均无下一页，`PublishDate` 转北京时间后本窗 0。 | 已检查 | 限现行年档四切片，不代同期全档。 |
| SRC-BAIDU-ERNIE | 文心中文技术博客精确 CDX 200 空；仓库 `develop` 当窗提交查询 403 限流。 | 受阻 | 需要同期内容或具名公开源码事件，不能把 403 当阴性。 |
| SRC-XIAOMI-MIMO | [公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首开源 MiMo 推理模型在 2025-04。 | 不适用 | 仅适用于该注册模型线。 |
| SRC-MINIMAX | 英文博客补查精确 CDX 200 空；中文端未恢复。 | 受阻 | 需要同期内容或具名技术报告。 |
| SRC-ARXIV | [真实榜单](../_sources/daily-20230419/20230418.arxiv.20230418004958.html.gz) Tue 18 Apr，505 New / 57 Cross / 320 Replace。主题筛选、实际题摘及代表替换记 [DISCOVERY](../_sources/daily-20230419/DISCOVERY.md)；辅助 DataCite 1204 项、5 页。 | 已检查 | 仅限日报列明主题及具名修订，不等全部题摘或全学科逐读；不把 DataCite 当公告。 |
| 表外：[OpenAssistant 项目](https://projects.laion.ai/Open-Assistant/blog/2023/04/15/open-assistant-released) | 项目作者原 release 明标 April 15；[制品卡](https://huggingface.co/datasets/OpenAssistant/oasst1)区分数据采集截止 04-12 与制品内容。 | 已检查 | 只做具名早发去重；不从文件名推首公开时刻。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAssistant Conversations - Democratizing Large Language Model Alignment](https://arxiv.org/html/2304.07327v1) | 2023-04-18 | 论文补树形采集流程、分层质量标注和受限评估；2+2+2=6 | 标准完成 | 仅报告：不把论文日重复成数据或模型制品首发 |
| [Tractable Control for Autoregressive Language Generation](https://arxiv.org/html/2304.07438v1) | 2023-04-18 | 用有限状态模型近似复杂词约束下的后续条件质量，再调整 AR 候选；2+2+2=6 | 标准完成 | 仅报告：HMM 的可算不等精确的原模型条件分布 |
| [OliVe: Accelerating Large Language Models via Hardware-friendly Outlier-Victim Pair Quantization](https://arxiv.org/html/2304.07493v1) | 2023-04-18 | 以普通值作牺牲给近邻离群值，换局部可解位布局；2+2+3=7 | 深入完成 | 仅报告：须共同验量化误差、数据对齐及加速器权限 |
| [Canvas: End-to-End Kernel Architecture Search in Neural Networks](https://arxiv.org/html/2304.07741v1) | 2023-04-18 | 搜索原语和局部图而非只调固定算子 schedule；2+2+2=6 | 标准完成 | 仅报告：不同网络、训练费与编译 runtime 不可互代 |
| [Towards Better Instruction Following Language Models for Chinese: Investigating the Impact of Training Data and Evaluation](https://arxiv.org/html/2304.07854v1) | 2023-04-18 | 把语料量、来源、词表和继续预训练拆成可比输入；2+1+2=5 | 标准完成 | 仅报告：旧模型、评价群与训练变化不支持通用最佳配比 |
| [Typos-aware Bottlenecked Pre-Training for Robust Dense Retrieval](https://arxiv.org/html/2304.08138v1) | 2023-04-18 | 把 typo 输入的词还原约束进瓶颈预训练，而非冻结索引后只修 query；2+2+2=6 | 标准完成 | 仅报告：重训改变表征空间，不承诺保旧文档索引 |
| [Benchmarking Faithfulness: Towards Accurate Natural Language Explanations in Vision-Language Tasks](https://arxiv.org/html/2304.08174v1) | 2023-04-18 | 流畅解释改由归因、充分性与完备性分别做有界干预；2+1+2=5 | 标准完成 | 仅报告：解释代理不认证内部推理 |
| [API-Bank: A Benchmark for Tool-Augmented LLMs](https://arxiv.org/html/2304.08244v1) | 2023-04-18 | 拆分调用时机、参数/状态一致性、检索与规划；2+2+2=6 | 标准完成 | 仅报告：限普通日程等工具，模拟成功不授外部动作许可 |
| [LongForm: Optimizing Instruction Tuning for Long Text Generation with Corpus Extraction](https://arxiv.org/html/2304.08460v1) | 2023-04-18 | 用保留的人类正文反向造指令，重分配输入输出的合成风险；2+1+2=5 | 标准完成 | 仅报告：长答案相关性和多语种边界需独立核 |
| [Learning to Compress Prompts with Gist Tokens](https://arxiv.org/html/2304.08467v1) | 2023-04-18 | 用训练时可见域 mask 将重复 prompt 变为少量可缓存 gist；2+2+3=7 | 深入完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md#从保真合同选择压缩机制) 的有损/精确路径分责 |
| [DisCo-CLIP: A Distributed Contrastive Loss for Memory Efficient CLIP Training](https://arxiv.org/html/2304.08480v1) | 2023-04-18 | 只物化本地 logit 行，显式归并远端梯度，避开每卡全矩阵；2+2+3=7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 实际单段](../../../../books/part-04-training-system/36-distributed-training.md)，[独立 POST 通过](../_sources/daily-20230419/DISCO_POST_INDEPENDENT.md) |
| [MLRegTest: A Benchmark for the Machine Learning of Regular Languages](https://arxiv.org/html/2304.07687v1) | 2023-04-18 | 独立改变长度、区分难度和形式语言族，约束序列泛化排名的可解释性；2+1+2=5 | 标准完成 | 仅报告：有限自动机任务不能代自然语言长上下文验收 |
| [Sabiá: Portuguese Large Language Models](https://arxiv.org/html/2304.07880v1) | 2023-04-18 | 继续预训练干预由原生和翻译人口分别验，不让翻译基准冒充本地知识；2+1+2=5 | 标准完成 | 仅报告：不另立跨语种规律或通用预算要求 |
| [VALOR: Vision-Audio-Language Omni-Perception Pretraining Model and Dataset](https://arxiv.org/html/2304.08345v1) | 2023-04-18 | 分模态集合切换训练对齐读口，同一协议下有既得模态反退；2+2+2=6 | 标准完成 | 仅报告：组合监督的受限反证，未形成可跨输入直接采用的训练配方 |
| [The MiniPile Challenge for Data-Efficient Language Models](https://arxiv.org/html/2304.08442v1) | 2023-04-18 | 为小预算训练按文档嵌入聚类、整簇筛并保留数据治理费用；2+1+2=5 | 标准完成 | 仅报告：属于受限小模型制品对照，非等预算必胜 |
| [MasaCtrl: Tuning-Free Mutual Self-Attention Control for Consistent Image Synthesis and Editing](https://arxiv.org/html/2304.08465v1) | 2023-04-18 | 分开目标布局与同源细节，再按阶段接入源自注意力记忆；2+2+2=6 | 标准完成 | 仅报告：原件给可解释的阶段反例，未据定性图规约一般身份与细节 |
| [LUT-GEMM: Quantized Matrix Multiplication based on LUTs for Efficient Inference in Large-Scale Generative Language Models](https://arxiv.org/html/2206.09557v3) | 2023-04-18 | v2→v3 重要修订：新增对显式反量化路径及分组质量/时间共同比较，不重复评分 | 深入完成 | 仅报告：限定设备、负载与量化器；不改泛用低精度执行验收 |
| [GLIGEN: Open-Set Grounded Text-to-Image Generation](https://arxiv.org/html/2301.07093v2) | 2023-04-18 | v1→v2 重要修订：把空间对齐图接入独立输入网格，不重复评分 | 深入完成 | 仅报告：新适配输入有原件，早期稀疏/密集比较不足以改 Books 的强约束边界 |
| [STAS: Spatial-Temporal Return Decomposition for Multi-agent Reinforcement Learning](https://arxiv.org/html/2304.07520v1) | 2023-04-18 | 将延迟团队回报拆成时间段与参与者分账，不把终局全部复制给每个 agent；2+2+2=6 | 标准完成 | 仅报告：限普通协作代理，归因代理不是已识别的真实贡献 |
| [Learning to Render Novel Views from Wide-Baseline Stereo Pairs](https://arxiv.org/html/2304.08463v1) | 2023-04-18 | 视图特征在图像极线上取样，取样预算受真实像素支持限制，不盲目增加体采样；2+2+2=6 | 标准完成 | 仅报告：重建代理、两视图约束、先验训练与渲染费用分别验 |

## 4. 证据与知识整合

### [OpenAssistant Conversations - Democratizing Large Language Model Alignment](https://arxiv.org/html/2304.07327v1)

v1 §§2–5 与数据附件：对同一前缀可新增多条回复，再在分支递归生成；保角色、parent、审核、兄弟排序，施加最小回复数、复核和抽样规则才可切出 SFT 各路径与偏好 pairs。OASST1 161,443 消息、461,292 评分、35 语言不是同一分母；低量语种与志愿者选择偏置仍在。作者的主观对照和满意度表不控制训练、词表或真实线上人口，不能从开源训练工件给效果因果。项目早发与 [当期纸质研究内容](https://arxiv.org/html/2304.07327v1)分记。

### [Tractable Control for Autoregressive Language Generation](https://arxiv.org/html/2304.07438v1)

v1 §§2–4 / Table 1：让在原模型输出上蒸馏的 HMM 负责约束后缀的概率估计，并与 AR token 分数结合；HMM 内可算的条件概率不等完整原模型的真实分布。CommonGen 的 PASGE 行在两个设置约束命中 100%，其他方法例如 NADO 一列成功率 88.8%；词命中、BLEU 和相关度分开。HMM 蒸馏、约束状态大小、traversal 与重采样均有成本。

### [OliVe: Accelerating Large Language Models via Hardware-friendly Outlier-Victim Pair Quantization](https://arxiv.org/html/2304.07493v1)

v1 §§3–5 / Table 2、GPU simulator 和 RTL 评估：按对编址，需要更多位的离群值使用邻近普通值释放出来的位，避免另行全张量变长索引；同一对两个离群值是失效反侧，GPT2-XL 实验比例 0.06%，不能假设任意层都可忽略。微体系 Verilog 用 22nm 库合成估算面积/功耗，GPU 估计另用 simulator（GPT-like batch 2、BERT-like 16），两者均非生产卡实测。要逐人口复查成对误差、对齐和真实内存路径，不替任意低比特与所有 token 的结论。

### [Canvas: End-to-End Kernel Architecture Search in Neural Networks](https://arxiv.org/html/2304.07741v1)

v1 §§3–8 / Table 1 及 §8.2：引入在同形状接口内可验证的原语搜索，采样新的小计算图和低层调度，组合进网络后仍要验证任务质量。作者对 Ansor 的模型套件 geomean 1.5×、最高 4.6×；16 GPU 搜索实验两周、评估超 30 万 kernel。性能与模型结构/搜索算力需分账，不支持任意相同语义、推理 LLM 端到端或编译一次免费。

### [Towards Better Instruction Following Language Models for Chinese: Investigating the Impact of Training Data and Evaluation](https://arxiv.org/html/2304.07854v1)

v1 §§2–4 / Tables 2–3：按扩大词表、基座变化、训练样本和来源对照。在表中 LLaMA-EXT 以 zh Alpaca+ShareGPT 0.670，另加入 Belle 0.762，改样本量也改语料分布；ChatGPT 0.824 不是同训练预算。保中文任务、评审方式和继续预训因素，不给数据越多普遍更好或语言安全结论。

### [Typos-aware Bottlenecked Pre-Training for Robust Dense Retrieval](https://arxiv.org/html/2304.08138v1)

v1 §§3–4 / Tables 2–3：密集检索的低维瓶颈与干净词恢复目标共同训练，和“文档塔不动”的查询适配是不同部署合同。MS MARCO typo MRR@10 SimLM 23.6、ToRoDer 38.3，原查询 41.0/40.8；DL-Typo 中未标注的 pool 比例也变化，不能只看绝对 nDCG。噪声制备、重新预训/索引、域外和干净输入回归均须计费。

### [Benchmarking Faithfulness: Towards Accurate Natural Language Explanations in Vision-Language Tasks](https://arxiv.org/html/2304.08174v1)

v1 §§4–6 / Tables 5.1、5.3–5.4：用输入模态删减和归因比较来测解释，不把充分性、完备性与归因相似度当等价。VCR 报告任务分 69.8、作者复现 35.1，说明复现和可见特征影响比较；e-SNLI-VE 更接近。生成解释也可能对内部过程不可识别，受限解释干预不批准内部推理真值。

### [API-Bank: A Benchmark for Tool-Augmented LLMs](https://arxiv.org/html/2304.08244v1)

v1 §§3–5 / Table 3：普通日程、天气等工具有实际可核调用输出；同数据库的新增、修改、查证必须按序，检索后还需生成合法参数，嘴上答对不算完成。混合基准整体 GPT-3.5 level-1/2 调用正确率 54.64%/40.74%（不是只在日程类的切片），用两级不同任务不量同题因果；不能把模拟执行结果当外部授权或服务可靠。未使用安全相关工具演示。

### [LongForm: Optimizing Instruction Tuning for Long Text Generation with Corpus Extraction](https://arxiv.org/html/2304.08460v1)

v1 §§2–4 / Tables 1–4：以已有长文充当人写目标，由模型造 instruction 并重验相关性，避免生成答案单方塑造全部训练分布。LongForm-LLaMA-7B 在作者平均 24.8 METEOR、T0++ 11B 5.9，不是隔离样本构造的同底模等预算对照；表中不同源和多语种外推需分别评。训练来源、造提示及高质量去重成本没有消失。

### [Learning to Compress Prompts with Gist Tokens](https://arxiv.org/html/2304.08467v1)

v1 §§2–6 / Tables 1–2：以训练时 attention mask 阻止下游越过 gist 直接见原指令，把若干 KV 压到 1 份；不是已有任意 prompt 的无损 post-hoc cache。FLAN-T5-XXL 在人写人口的 ROUGE-L 23.9→21.7，ChatGPT 偏好 50.0→42.5，有复制与细粒度约束反侧。无缓存、完整 instruction cache 和 gist cache 三种分母不可混用；减少稳态 FLOPs 不能免首次编制、prompt 变化后的重算和压缩训练。Ch75 已分表示有损、重用和消费者验收；不增重复假设。

### [DisCo-CLIP: A Distributed Contrastive Loss for Memory Efficient CLIP Training](https://arxiv.org/html/2304.08480v1)

v1 §§3–5 / Eq. 梯度分解、Tables 1、3–5：两个对比方向上每 worker 各只持有本地 anchor 的 logit 行，分开 local/remote embedding 的梯度贡献，再以 all-reduce 汇总回实际持有特征的 worker；每卡每方向相似矩阵从 B² 到 B²/N，仍物化全局 embedding。作者 Table 4 的 64 A100 40GB、总 batch 32,768：loss 计算小计 61.5→12.0 ms，605.6→481.5 ms 是 backbone、loss、backward 的计时总列，排除数据加载和 optimizer update，不作后向专项或全训练吞吐。梯度等价依全局样本、配对和归一分母一致，非逐 bit 等价；Ch36 只补全局特征驻留的工作点，和现有环式 tile 没有同机对照，见[实际独立 POST](../_sources/daily-20230419/DISCO_POST_INDEPENDENT.md)。

### [MLRegTest: A Benchmark for the Machine Learning of Regular Languages](https://arxiv.org/html/2304.07687v1)

v1 §§3–6 / Table 10：已知分类器的 1,800 个不同形式语言各制备正负样本，长度与样本构造采用不同测试切片。短／长随机平均准确率为 0.900/0.862，短／长难例 0.679/0.659；同类对比中，从随机样本改到难例的跌幅不能只归长度。未把小型网络对有限语言的结果外推到自然语言、LLM 远距离推理或通用架构排序。

### [Sabiá: Portuguese Large Language Models](https://arxiv.org/html/2304.07880v1)

v1 §§3–5 / Tables 1、3：从 GPT-J 或 LLaMA 继续用葡语预训，再把 Poeta 的原生与翻译数据分别打分。相同 7B LLaMA 起点到 Sabiá-7B，NPM 原生 20.2→43.4、译制 45.8→53.6；再换示例提示也改变得分。额外预训练、语料主题、本地知识和语言形式不等因果独立变量；3% 或更少是作者原预训练预算口径，不给跨平台端到端成本或各语言普遍净收益。

### [VALOR: Vision-Audio-Language Omni-Perception Pretraining Model and Dataset](https://arxiv.org/html/2304.08345v1)

v1 §§IV.B、V.C / Table VIII：对同套数据分别配不同模态组，表示对齐与条件文本描述是不同目标；该消融只启用对齐。M6 到 M7 在 VALOR-32K 文本至视听的微调 R@1 55.6→54.0，但视听组的另一些读向上升；如 A-TV 20.5→27.9。新增互监督不保证每个读向不退，仍需保缺失模态、标注/编码和数据混合边界；不处理音频制品，也不把其中指标当生成音频证据。

### [The MiniPile Challenge for Data-Efficient Language Models](https://arxiv.org/html/2304.08442v1)

v1 §§2–3 / Tables 2–4：嵌入、聚类、人工抽查簇而非逐文档审核，将源语料缩到 6 GB；同架构、更大语料 checkpoint 是结果参照，不是从零按同时间／训练 token 重训的反事实。BERT 的 GLUE 平均 80.9→79.0，而 CoLA 56.5→45.0；T5 SNI test 41.0→38.47。3090 阶段时间不囊括全部语料嵌入与筛选，平均分不能代小切片再验或证明采样策略优势。

### [MasaCtrl: Tuning-Free Mutual Self-Attention Control for Consistent Image Synthesis and Editing](https://arxiv.org/html/2304.08465v1)

v1 §§4、5.5、6 / Fig. 12：目标流的 query 可以读取源流 K/V，分前背景遮罩避免读取错侧；选去噪阶段和解码层让目标先建立布局。定性消融中过早或跨所有层会把源布局一并拷回，太晚失去源细节，源里没有的部件仍可能生成伪影。免现场微调不等没有源生成、反演、额外读写成本；不认定身份、几何或任意姿势编辑准确。

### [LUT-GEMM: Quantized Matrix Multiplication based on LUTs for Efficient Inference in Large-Scale Generative Language Models](https://arxiv.org/html/2206.09557v3)

确版替换 #645；[v2](https://arxiv.org/html/2206.09557v2) 已有查表内核及单卡生成实证。v3 Tables 2、5–6 的新增显式反量化对照：A100 80GB 上 OPT-175B 第一 FFN、FP16 激活与 INT3 权重条件下，OPTQ 0.3599ms、对应 LUT 路径 0.1956ms；同表单卡全模型 106.5→51.6ms/token 是另一层统计，八卡 FP16 为 42.4，非同资源。分组和 PPL 表有来自 OPTQ 的测量，不冒充完全同方测试。保设备容量、码表构造、分组解码、prefill/decode 形状和实际质量，不能单以 bpw 或内核分母批准端到端收益。

### [GLIGEN: Open-Set Grounded Text-to-Image Generation](https://arxiv.org/html/2301.07093v2)

确版替换 #752；[v1](https://arxiv.org/html/2301.07093v1) 已有在冻结主模型接入边框/关键点等稀疏条件。v2 §5.3、Appendix A/Fig. 8 增空间对齐的密集条件图作为 U-Net 输入，由显式网格而非只靠局部条件 token 递交；深度、边缘、法线和语义图结果主要是定性。不要借早版已存在的关键点量化表替新接口担保，也不把被冻结的基座权重当接口训练或完整采样免费。图的生成、空间对齐及内容/布局冲突需按目标域独立验收。

### [STAS: Spatial-Temporal Return Decomposition for Multi-agent Reinforcement Learning](https://arxiv.org/html/2304.07520v1)

v1 §§4、5.2、5.4 / Figs. 3、6：用因果遮罩读轨迹前缀，以分项加总拟合终局回报，并在时刻内近似联盟边际贡献；两层分账没有直接观察到反事实贡献。普通两代理合作玩具约 30k episode 后接近 0.9 成功率，Shapley 近似样本数 1 比 3/5 更不稳，不能从该近似承诺独立因果贡献、通用多代理收敛或扩展成本。归因训练与近似抽样都另计，保未分解团队回报基线。

### [Learning to Render Novel Views from Wide-Baseline Stereo Pairs](https://arxiv.org/html/2304.08463v1)

v1 §§3–5 / Table 3、Fig. 6：以相机几何把目标射线映到输入两图的极线，在可见像素上采样并匹配、由轻量注意力合成。RealEstate10K 消融只加二维采样的 PSNR 18.11→19.02；多视图正则随后可改善 LPIPS 而降低 PSNR。训练先验、两视图、相机姿态及跨域是不同约束；单视角像质和一致性都不认证真实遮挡区几何，64→48 个极线采样点的速度也不是端到端硬件规律。

## 5. 缺口与下一步

- **Books 已关闭：** DisCo-CLIP 唯一单段的[独立 PRE](../_sources/daily-20230419/DISCO_PRE_INDEPENDENT.md)与[实际独立 POST](../_sources/daily-20230419/DISCO_POST_INDEPENDENT.md)均通过，Ch36 授权位置已释放。
- **本窗终态保留项：** §2 未恢复的机构目录或具名版本只在有同窗可读目录、作者正文或精确公开事件后定点重开；Meta 首屏的未来日标不是当期发布，Z.ai/ERNIE 的限流不是空目录。混元只在解除暂停后定点重开。保留项不用于正面证据、Books 或无遗漏断言。OpenAssistant 早期 release 与本日论文已分别定点，不回改早报告。

## 6. 复核

复核者：主协调（非本日报作者、未写 Ch36 段落）
结论：通过

[整日独立回执](../_sources/daily-20230419/FINAL_INDEPENDENT.md)核路径、标题、北京源窗、实际 882 项公告、20 项精确证据和版本差、具名排除及来源恢复条件，并核唯一 Book 改动的 [Ch36 实际 POST](../_sources/daily-20230419/DISCO_POST_INDEPENDENT.md)。
