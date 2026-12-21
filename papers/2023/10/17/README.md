# Daily Research — 2023-10-17

**规范：** V3
**窗口：** 2023-10-16 ～ 2023-10-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T18:36:00+08:00

## 1. 结论

已取回同期 arXiv 公告三段。日报列 22 个材料家族，含四组有实际差额的修订以及 Qwen、PaddleNLP 两项工程变更。Tokenizer 的分词密度、视觉导航的受测历史状态与解码的证据支持分值，都不能替代实际任务验收。首发与上榜分开；早稿差额无法确证时不倒填。无 Books 改动；批次复核及余项见 §§5–6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)实读 1,481 项、UTC 窗内 0；[当窗 Research API](../_sources/daily-20231017/DISCOVERY.md#同期日源补查)实读一份有主题筛选的首屏，4/53 项，最晚是 10-03 DALL·E 3。 | 受阻 | RSS 和 API 首屏不代未过滤目录或第 2–14 页；仅在取得同期页面或正文时定点重开。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)当窗 CDX 无成功正文；最近指针在 10-20 | 受阻 | 缺当日 Research 页面或可定日确版技术叶 |
| SRC-GOOGLE-AI | [当月 Blog](https://research.google/blog/2023/10/)实见 10-16 的交通疏散工作，不属模型机制；Research Pubs、DeepMind Publications exact CDX 当窗无目录 | 受阻 | PaLI-3 已单据会场日期先后处理；仍缺同一目标日研究档，不将博客应用层置为候选 |
| SRC-META-AI | [旧 Research 当窗回放](https://web.archive.org/web/20231016032928id_/http://research.facebook.com/)实得 LLaMA、Presto 等精选，窗后 FAIR 也非日期化索引 | 受阻 | 读到策展页不等当日 Publications，缺可枚举技术目录 |
| SRC-QWEN | [具名制品和仓的限定检查](../_sources/daily-20231017/DISCOVERY.md#机构制品确版与限窗边界)：`main` 公开事件与固定 README、`master`、VL 两补丁、7B-Chat 和 VL-Chat 托管版本 | 已检查 | 只限已列源与确版，代码变更未运行；不外推所有仓栈 |
| SRC-DEEPSEEK | [官方入口](https://www.deepseek.com/)恢复未得同期档，[DeepSeek-Coder main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-10-15&until=2023-10-17)可读、没有受查窗口提交 | 受阻 | 本窗原官网、研究目录或可核团队和日期的早期具名技术件未取到 |
| SRC-MOONSHOT | [官方入口](https://platform.kimi.com/blog)及[早期官网仓 main](https://github.com/MoonshotAI/MoonshotAI.github.io/commits/main/?since=2023-10-15&until=2023-10-17)切片，后者提交组空 | 受阻 | 10-10 产品首秀窗外；需本窗的早期官网正文或可定日具名技术件 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户恢复后重开，不写成无条目 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)可读现代入口；旧 ChatGLM2 与 CogVLM `main` 窗口提交组为空 | 受阻 | 无本窗可枚举目录或有公开日的旧 GLM 原始技术件 |
| SRC-BYTEDANCE-SEED | [官方 2023 年过滤](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true) US 切片 11 条，本窗 0，09-09／10-20 北京时间夹窗；同口径博客 `total=0` | 受阻 | 当前回填并非原发布账，需同期目录或具名原始发布 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)现代页与 ERNIE `release/v1.5` 限窗提交组；4.0 公告在 10-17。另见下方 PaddleNLP 具名原始变更 | 受阻 | 需同期 ERNIE 技术目录或可定日具名原件；PaddleNLP 只覆盖已证源码 |
| SRC-XIAOMI-MIMO | [MiMo 首个公开模型仓](https://github.com/XiaomiMiMo/MiMo)为 2025 年系列 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)与[中文](https://www.minimax.cn/blog) Blog 实读当前入口；当窗 CDX 未取得同期目录 | 受阻 | 需本窗旧目录或具名 abab 技术件，不能从现代博客推从未公开 |
| SRC-ARXIV | [当窗原榜](https://web.archive.org/web/20231016145501id_/https://arxiv.org/list/cs/new)；303 New、38 Cross、225 Replacement，按主题筛选、精确版差和早稿定点后完成具名审阅。 | 已检查 | 不代全榜逐篇审阅；缺早公开确版的少数差额见 §5。 |
| SRC-OPENREVIEW | [具名会场批与早稿](../_sources/daily-20231017/DISCOVERY.md#早稿与可执行停点)及 [New 对应的 6 条同题 note](../_sources/daily-20231017/DISCOVERY.md#后批确版与日期分流) | 受阻 | 当批原公开时间有限定证据；仍需具名匿名原件或可定版差额，不以正式稿替代 |
| 表外：[PaddleNLP](https://github.com/PaddlePaddle/PaddleNLP) | [具名事件](../_sources/daily-20231017/DISCOVERY.md#机构制品确版与限窗边界)实得 08Z public 提案、合并与同 SHA push；只打开相关两份补丁 | 已检查 | 只针对兼容性变更验证，未执行代码或扫该仓所有 PR |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [QUIK v1](https://arxiv.org/html/2310.09259v1) | 2023-10-16 | 同一线性算子把低位基底和高精通道分流；层级精度例外与实际执行开销要同时核。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 从表示压缩到可执行路径](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)已分数值例外、转换成本和执行链路。 |
| [Explore-Instruct v1](https://arxiv.org/html/2310.09168v1) | 2023-10-16 | 合成树的最大探索深度与最终样本量要分验，更深不是无条件更丰富。2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)已有样本覆盖与成本分账；局部曲线没有给出可迁移深度默认。 |
| [Counting and Algorithmic Generalization v1](https://arxiv.org/html/2310.08661v1#S3) | 2023-10-16 | 归一化可能抹去计数读出需要的幅度，不可把去 Norm 与改变 FF 层混作单因素。2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch17](../../../../books/part-02-model/17-transformer-layer.md#norm-的代数约束与转换边界)已有代数边界；只限小型受控计数。 |
| [Joint Speech/Text v1](https://arxiv.org/html/2310.08715v1) | 2023-10-16 | 把语音符号密度、成对表示方式与模态迁移分别验收。2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#声学内容音素与多源条件接口)已有对齐与读出；本地任务反例不批准通用 tokenizer。 |
| [World Model Novelty v1](https://arxiv.org/html/2310.08731v1) | 2023-10-16 | 潜状态先验/后验差与像素重构是不同检测信号，组合有误报代价。2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)已分预测、阈值和行动许可；只限受控检测。 |
| [Task-Agnostic Encoder Distillation v1](https://arxiv.org/html/2310.08797v1) | 2023-10-16 | 不同蒸馏目标下 teacher 末层与中间层排序不同，学生大小也不等实际特定硬件时延。2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch28](../../../../books/part-04-training-system/28-pretraining.md#模型压缩的-baseline-必须绑定训练预算与可执行粒度)已有训练、质量与目标硬件分账；只测 encoder。 |
| [Retrieval-Generation Alignment v1](https://arxiv.org/html/2310.08877v1#S5.SS3) | 2023-10-16 | 对同生成器提高实体召回不保证生成质量，排序和信心的作用还随注入接口变化。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#扩库与缩库都必须回到指定-reader-的净收益)按实际 Reader 和端到端结果验净收益，不以召回自签。 |
| [Adam-family with Decoupled Weight Decay v1](https://arxiv.org/html/2310.08858v1#S5) | 2023-10-16 | 区分不进入动量和不经过预条件器两种衰减；原说明的步长不能自动满足证明前提。2 + 2 + 2 = 6 | 深入完成 | 仅报告：[Ch4](../../../../books/part-01-worldview/04-why-models-learn.md#步长反馈与参数坐标)与 [Ch28](../../../../books/part-04-training-system/28-pretraining.md)区分参数步与矩统计；仅采条件结论，待作者步长更正，不补 AdamW 定理。 |
| [Qwen-7B-Chat `8857f77`](https://huggingface.co/Qwen/Qwen-7B-Chat/commit/8857f7754f11d6b5b9d8f3b4fbff416fc102ed30) | 2023-10-16 | 在 attention 使用位置缩放前显式匹配 query 类型，独立于此前提交的生成截断坐标。2 + 2 + 1 = 5 | 深入完成 | 仅报告：[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)已有 dtype 与执行路径分账；固定版本诊断，不作为加速。 |
| [Transformers as FO，v5 单步范围澄清](https://arxiv.org/abs/2210.02671v5) | 2023-10-16 | 重要修订：明确单步、多路输出和 causal mask 的适用范围；不重复评分 | 深入完成 | 仅报告：[Ch4](../../../../books/part-01-worldview/04-why-models-learn.md) 的表达能力不等求解或训练结论 |
| [FROMAGe v3](https://arxiv.org/html/2305.17216v3#S5) | 2023-10-16 | 重要修订：新增去检索损失的纯生成分支对照；不重复评分 | 深入完成 | 仅报告：[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的损失目标和输出独立验收不变 |
| [MM-Vet v2](https://arxiv.org/html/2308.02490v2) | 2023-10-16 | 重要修订：两条模型身份和评分更正；不重复评分 | 深入完成 | 仅报告：[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的模型制品、评委和评价版本分账 |
| [Synthetic Data Generation for Text Classification v2](https://arxiv.org/html/2310.07849v2#A2.SS6) | 2023-10-16 | 重要修订：加直接分类、合成后训练、真实训练三路比较；不重复评分 | 深入完成 | 仅报告：[Ch27](../../../../books/part-04-training-system/27-data.md) 分评价、入库和下游回归 |
| [MaxIG v1](https://arxiv.org/html/2310.08923v1) | 2023-10-16 | 按示例的边际信息增益而非单独相关性选择 prompt，选择预算和校准可分开验。2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch74](../../../../books/part-07-agent/74-prompt.md) 已分提示配置和跨任务评价 |
| [MM-BigBench v1](https://arxiv.org/html/2310.09036v1) | 2023-10-16 | 区分测试集挑到最好模板的上界与模板均值和波动。2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已分统一/适配协议 |
| [GLoRE v1](https://arxiv.org/html/2310.09107v1#S5.SS4) | 2023-10-16 | 多次改序/投票在中英文对照可反向，不能从更一致推得更准确。2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的逐样本、配对及预算约束不变 |
| [Learning To Teach v1](https://arxiv.org/html/2310.09158v1#S4) | 2023-10-16 | 用示例约束时间关系时，依检索的 F1 和一致性并不总同向。2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)、[Ch76](../../../../books/part-07-agent/76-rag.md) 的代理量尺与读出仍有效 |
| [Online Speaker Diarization v1](https://arxiv.org/html/2310.08696v1) | 2023-10-16 | 说话者历史能跨块积累，块长与更新间距是两种不同预算。2 + 1 + 2 = 5 | 标准完成 | 仅报告：[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 已分历史状态和读取身份；不临摹成全部语音模型 |
| [PaddleNLP #7240](https://github.com/PaddlePaddle/PaddleNLP/pull/7240) | 2023-10-16 | 引入两类 dtype 的分布式 batch 广播，静态不保证纯单 dtype 旧路径仍成立。2 + 2 + 1 = 5 | 深入完成 | 仅报告：[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)／[Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md) 已分进程参与和微批边界 |
| [Tokenizer Choice for LLM Training v1](https://arxiv.org/html/2310.08754v1) | 2023-10-16 | 固定 decoder 主干比较切分库、语料和词表规模；训练每词算量、推理词表成本与下游质量不等。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md)已有 fertility、语言切片、词表宽度和实测质量分账 |
| [Multimodal LLM for Visual Navigation v1](https://arxiv.org/html/2310.08669v1) | 2023-10-16 | 区分有限帧历史、历史状态编码、动作分布和训练时碰撞约束。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 已有动作提出与下游验证分工；HM3D 仿真不提供真实道路/设备安全 |
| [KCTS v1](https://arxiv.org/html/2310.09044v1) | 2023-10-16 | 将给定证据的支持信号加进生成树搜索；保留自然性、知识一致性和搜索费用的不一致。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口)和 Ch20 分证据、采样与最终评价，不改默认 |

## 4. 证据与知识整合

### [QUIK v1](https://arxiv.org/html/2310.09259v1)

§§2–3 先校准固定异常通道，低位主体与高精列分算后合出输出；Llama-2 的 8-bit Down-Proj 是独立层级决策，不是全模型 W4A4。WikiText2 的 Llama-2-70B [App. A/Table 4](https://arxiv.org/html/2310.09259v1#A1.T4)给出相同 256 outliers 条件下 4-bit 下投影、不 clipping 的 W8A8、clipping 的 W8A8 为 `6.91/3.87/3.74`，不要把第一与第三差额只归精度。Fig. 6 的 RTX 3090、B=1、2048 token prefill 上，OPT-66B 的 8 卡 FP16 为 439 token/s、2 卡 QUIK-4b 为 1253；不是同卡、decode 或 SLO 对照。Fig. 5 的单层形状变小后，转换更难靠计算隐藏。现有 Ch49 已分数值例外、非量化算子和实际执行，后版成本拆分不回填此窗。

### [Explore-Instruct v1](https://arxiv.org/html/2310.09168v1)

§3、§6 [Fig. 6](https://arxiv.org/html/2310.09168v1#S6.F6)把最终条数固定为 10k，比较深度 0–2，brainstorming 最好的是 1；扫 2k–32k 的是另一组固定深度的对照，均未等 teacher 采样、过滤和搜索费用。[Table 4](https://arxiv.org/html/2310.09168v1#S6.T4)同条数/深度下，重写去掉多样性过滤的自动偏好胜率 `75.56→69.77`，不是事实正确率或人评。报告只记录深度与最终条数不能替代人口验证，Ch27 的类目、样本筛选、训练与验收费约束仍成立。

### [Counting and Algorithmic Generalization v1](https://arxiv.org/html/2310.08661v1#S3)

算法 1 是按颜色选 cell 再求和的构造，不是证明网络实际学到这条实现。Table 1 用 1×1～6×6 训练，到 20×20 的标准/去两处 LN/仅 SA LN/仅 FF LN 是 `30.76/100/33.79/34.11%`，首行的两层 ReLU FF 与后三个线性 FF 同时不同。App. E/Table 5 固定两层 ReLU，15×15 的后三种条件 `44.95/33.35/28.29%`，去 LN 不再满分。仅说明该读出、归一化和训练组合的局部边界，不否定深层 Transformer 的其他计数构造；不能转为生产配置。Ch17 的无 Norm 路径仍须独立验信号、稳定性和质量。

### [Joint Speech/Text v1](https://arxiv.org/html/2310.08715v1)

§3 的 HuBERT 离散语音在相邻去重和 SentencePiece 10k/32k 后为 `33.33/17.67/14.33` token 每音频秒，不是执行延时。拼接 CST 需配对转录；交替 AST 还用外部对齐取得词边界。§5.5/Table 4 的 SLUE-SA、350M 模型 CST 的文本微调→语音 macro F1 `0.51`、语音→语音 `0.48`，相同 10k 的只语音模型后者 `0.56`，SLUE-NER 方向不必同。保表示长度和消费者表现两种账，不把少 token 换作信息等价或吞吐结论。

### [World Model Novelty v1](https://arxiv.org/html/2310.08731v1)

作者把 DreamerV2 时序隐状态的 KL、可选马氏距离及像素空间的重构差分开。Minigrid Table 1 的 DoorKeyStuck KL→KL+距离 AUC `.78→.89`，RIQN `1`；BrokenDoor `.939→.917`、RIQN `.92`。附录 Table 2 的前一场景召回增强时 precision 下滑。阈值校准、早步状态质量和错报代价仍有影响；这些离线/模拟信号不授闭环控制资格，Ch25 的验收界线不变。

### [Task-Agnostic Encoder Distillation v1](https://arxiv.org/html/2310.08797v1)

§4–5/Table 3 的窄 6L multilingual XNLI，DirectMiniLM 用教师末、倒二、倒三层 `66.1/65.9/64.8`；MiniLMv2 的倒二层 `67.5` 高于末层 `66.7`。Table 1 的 234M 与 106M 多语 6L CPU `34.02/12.52ms`，同两行 GPU `6.01/5.99ms`，各五次，不能从参数数值或 CPU 比率估 GPU，也非等任务质量、等训练费用或线上测量。BERT/XLM-R encoder-only 的对照不迁 decoder-only。

### [Retrieval-Generation Alignment v1](https://arxiv.org/html/2310.08877v1#S5.SS3)

§5.3/Fig.3 的 oracle 是指定顺序/置信度的简化库实体组，不是仅把同一输入的召回设为 100%。§5.4/Table 3 在 large-KB/T5-Base 中 prompt 分支去联合 MML，以 warm-up retriever 代替时 Entity F1 `50.69→50.41`，Recall@7 `92.74→91.39`。Table 4 的 conf-only / order-only Entity F1，prefix `47.35/49.88`，prompt `50.16/49.47`。只采条件与载体的交互，不据其定通用检索策略或同费用，已有 Ch76 分开验。

### [Adam-family with Decoupled Weight Decay v1](https://arxiv.org/html/2310.08858v1#S5)

Algorithm 1 是 `m+σx` 同过自适应预条件，与把衰减放在预条件之外的 AdamW 不同。只采 [Theorem 3.8](https://arxiv.org/html/2310.08858v1#S3) 按 Assumptions 3.1/3.3 的结论：在给定有界轨迹/预条件、噪声和步长条件下，几乎必然的聚点对正则目标驻定，目标值序列收敛。v1 §5 所印 `η≤1/(σε)` 一般不蕴含其证明代入 `M_v=1/ε` 后所需的 `η<2ε/σ`；不采用 5.2 对所印完整区间的覆盖。受测 CNN/CIFAR、LSTM/PTB 不能代证明，亦不推出 GPT、AdamW 或全局最优。首方更正可只重开这个前提，原稿更新式与 3.8 受限结论不混。

### [Qwen-7B-Chat `8857f77`](https://huggingface.co/Qwen/Qwen-7B-Chat/commit/8857f7754f11d6b5b9d8f3b4fbff416fc102ed30)

对读父、子版同文件，来源时钟是模型仓 `08:03:10Z`。在 `use_logn_attn` 且非训练时，按量化与非量化 KV 两种原形状取既有切片，再在乘 query 前新增 `.type_as(query)`；并未改序位、KV 规模、缩放算法或生成坐标。后续 Flash 还需独立的设备、实现与 dtype 条件；此前乘法若本来同类型则不证明差别，未复现过往事故、逐位等价或净服务性能。

### [Transformers as FO，v5 单步范围澄清](https://arxiv.org/abs/2210.02671v5)

对读 v4／v5 母稿，v4 附录已有 causal mask；v5 主文脚注将单次调用、多路输出和后续生成的区别说清。不把 token 追加回输入后的反复执行放进这一结论，也不把固定架构及随输入长度有界的精度假设换为固定设备位宽、可训练性或长序列计算证明。

### [FROMAGe v3](https://arxiv.org/html/2305.17216v3#S5)

新增去 retrieval loss 的 generation-only 对照：VIST 5 字幕/4 图条件下，原模型 CLIP/LPIPS 为 .641/.693，去损失后 .636/.694，但不具原检索能力。两个生成分接近不是统计等效，亦没有控制全部训练费用或证明端到端能力相同。

### [MM-Vet v2](https://arxiv.org/html/2308.02490v2)

父子 Tables 2–4 的 OpenFlamingo 和 Otter 基座改标 MPT-7B，overall 分分别 21.8→24.8 和 24.6→24.7；这不是同 checkpoint 因果重跑。早期已有 LLaMA-Adapter 的 31.4 分制品，本窗不重收；objective 子集的 judge MAE .042 不变。只采制品身份与数字的更正，不添训练来源或 generic leaderboard 结论。

### [Synthetic Data Generation for Text Classification v2](https://arxiv.org/html/2310.07849v2#A2.SS6)

App. B.6 加 GPT-3.5 直接、GPT-3.5 合成再训 BERT、真数据 BERT 的六任务比较。Tweet Emotion macro F1 54.3/58.5/77.7，IMDB 82.8/81.2/87.6；前两条排序反向，不授全任务、等费或同数据预算优先级。

### [MaxIG v1](https://arxiv.org/html/2310.08923v1)

§3 与 Table 1 GPT-3 同 1-shot 的随机/MaxIG/CBS MaxIG 平均 63.4/68.3/70.3；Table 2 的另一模型上，校准后 SST-2 降而 DBPedia 升，不能用通用“校准”作保证。候选打分及重排另需预算。OpenReview 的 10-07 接受字段不是公开时钟；有效公开时间在 12-01，不能以较早接受日覆盖当窗 arXiv 正文。

### [MM-BigBench v1](https://arxiv.org/html/2310.09036v1)

Table 12 第 7 个提示的 MOSI 两类/七类是相对基线 MRG 26.55/−27.73，不是准确率，且不是只改变类别数的隔离对照。max-over-instructions 从同一测试集合择优，不能当先验选定的协议；另一栏的模板均值/方差更能表示稳健性，输入帧、字幕和答案抽取仍须准确绑定。

### [GLoRE v1](https://arxiv.org/html/2310.09107v1#S5.SS4)

Tables 6–7 中 ChatGPT LogiQA 2.0 单答转投票，英文 52.37→54.58、中文 53.18→52.01；另一张 shuffle 对照不能拆入该差额。更多采样付更多预算，也可能因改序改变语义。窗前公开代码带来机制/制品去重，本窗仅收当期论文比较，不宣称 10-16 为代码首次上线。

### [Learning To Teach v1](https://arxiv.org/html/2310.09158v1#S4)

Table 2/Fig.6：全放示例到检索，Turbo/Causal-TimeBank 的 F1/LI 从 20.0/36.8 到 22.0/11.3，GPT-4/MAVEN 从 37.3/8.3 到 33.5/28.8。随机一致后处理可得 LI=0 且 F1=17.0；一致性约束不替对照真值，不能由这组来决定同 token 或成本的收益。

### [Online Speaker Diarization v1](https://arxiv.org/html/2310.08696v1)

Cross #315，Table I 的 DIHARD III Eval 用 ResNet 与 0.8s shift，2→16s 历史窗口的 DER/JER 从 15.31/34.65 到 13.31/33.83；Conformer 同步长 8s 的 DER 15.33 优于 16s 的 15.86，调长并非普遍单向改善。单 RTX 3090 RTF 是另一测试，不能由窗口长度直接推出首次提交延迟或 GPU 耗时。

### [PaddleNLP #7240](https://github.com/PaddlePaddle/PaddleNLP/pull/7240)

08Z 的 [公开事件](https://data.gharchive.org/2023-10-16-8.json.gz)与[固定 diff](https://github.com/PaddlePaddle/PaddleNLP/commit/dd9bec075cf030dff88dafe23e6f9d541b3e43cf.patch)同 SHA。首批缓存 int64/float32 两组的键与计数，shape metadata 仍按批传送；后续现序 zip 首批 keys 不表示动态改变键、顺序或 dtype 会被拒绝或正确绑定。两组无条件调用，实际广播源端的空组会在 `assert data.dtype` 前没有赋值，故不能称原单 dtype 路径静态兼容。只作确版控制流核对，未执行程序或支持吞吐、生产故障或 ERNIE 的推断。

### [Tokenizer Choice for LLM Training v1](https://arxiv.org/html/2310.08754v1)

§§3–6，Tables 1–3。24 个实验自训 tokenizer 各配约 2.6B decoder、约 52B token（§5.1 给 52.6B），另有两条 GPT-2 tokenizer 基线。相同名义 BPE、50k 词表，Hugging Face 与 SentencePiece 词表重叠在英语 .76、多语 .62；预处理配置不同，不归因于库运行速度。fertility 不是准确率的跨任务代理；西语 BPE-HF/SP 为 42.28/41.96，英语单语 32k/100k 为 46.34/45.88。式 (1) 与 Fig. 3 的每词 FLOPs 估算不等实际墙钟，近似相同 token 预算也不等相同原文词数，不从五个语言切片推出中文词表默认。

### [Multimodal LLM for Visual Navigation v1](https://arxiv.org/html/2310.08669v1)

§§3–4，Tables 1–3。比较连续 15 次观察（含图像、位姿相关输入与先前动作）、历史编码＋直接输出、历史编码＋有限动作分布，Success 为 .0910/.4610/.6790，不能当等成本的模型规模对照。室内 HM3D-Semantics validation 的 20 个场景、约两千 episodes、至多 500 actions；训练标签消融的表列 Collision Count 39.7755→27.7615 仍非零。没有按距离归一的真实事故率或部署许可证，不将输入编码和训练标签当运行安全门。

### [KCTS v1](https://arxiv.org/html/2310.09044v1)

§§4–6，Tables 1–3。冻结 Flan-T5-XL 的基础生成，另训支持分类器指导分支选择，并非额外检索更多真实知识。WoW 未见主题使用金标证据，KCTS/KWD 的 UniEval groundedness 91.78/87.86，但自然性 62.32/70.27；CNN/DM 一致性 96.03/96.64，且该任务有 Flan 训练暴露。评价模型、供给材料和搜索预算应分开记录，不主张统计独立或等总算力。WoW 的人评表未含 KWD，不用它补两者胜负，也不合成事实或净延迟保证。Ch76 与 Ch20 分工不改。

## 5. 缺口与下一步

没有剩余普通待办。以下是本窗终态保留项，不支持本窗正面证据、Books 或无遗漏断言；原候选日期保留。

- **具名旧版附件：** #448/#495/#168 各有北京 10-14 的 ICLR 公开早稿记录，固定原附件不可得。只在恢复对应附表或可定日的 10-16 独有实验时重开（分别限关系探针、少样本实证、BiDiffuser 对照），不以父子差额单独推首公开。[确版及重开条件](../_sources/daily-20231017/CALIBRATION.md#最终追加批独立校准)。#53/#136/#236/#249/#303 的早公开核心已核，不重收；只有具名实质差额加同期原件才重开。
- **机构历史档：** 已读源及切片见 §2 和[实际补查](../_sources/daily-20231017/DISCOVERY.md#同期日源补查)。已核 OpenAI RSS、四项同期专题首屏结果、Google 月档与具名现场时间、FAIR 精选及 Qwen/百度的已知制品，不代缺失的同期完整机构目录。只在取得可枚举的同期 Research/博客页、分页响应或带时点的具名原文/制品时重开对应源，暂停的混元只在用户恢复后查。

## 6. 复核

复核者：主对话与 Carver（分别复核非各自所写的批次；回执列明范围）
结论：通过

- [三批独立回执](../_sources/daily-20231017/CALIBRATION.md)覆盖原稿的归属、采用命题、实际 Books 处置及相关修订的原件。保留 FF 混杂、步长印式、Paddle 静态兼容性与 arXiv 分栏的修正；不将 OAI、DOI、早 forum 修改时刻互相替代。晚补三项经 [Carver 实际改后复点](../_sources/daily-20231017/CALIBRATION-CLEANUP.md#三处实际修稿复点)通过，22 个家族均在已核范围，没有 Books 写入。
- 复点所用原榜的 303 New、38 Cross、225 Replacement 分区和 566 个题录身份；抽检有重要修订、设计反证、早公开与范围/安全界线的具名排除，包括 #402/#511/#530 以及五个已有早稿的 New。其他按来源、主题、理由抽检，不以 566 错当逐篇已深审；未扩至受限机制。机构局部原件、限窗查询和真实失败范围已列，不用 §5 的缺件建立覆盖或采用结论。
