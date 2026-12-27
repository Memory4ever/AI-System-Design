# Daily Research — 2023-05-02

**规范：** V3
**窗口：** 2023-05-01 ～ 2023-05-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:42:25+08:00

## 1. 结论

已恢复 arXiv 综合公告 432 条（255 New、39 Cross、138 Replace），这是列表规模，不是新论文或审阅量。19 个候选家族完成 16 项标准审阅及 3 项深入审阅，并作出 Books 判定。Ch17 的双残差状态与 Ch66 的模板族划分已整合，独立写后及整日复核通过。Google 当窗唯一博客是 ICLR 导览，不代论文首公开；未恢复的历史目录按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 同期实体](https://web.archive.org/web/20230430211022id_/https://openai.com/research)于窗中捕获，实际读到第一屏 1–20/160，倒序最晚 03-17、页末 2022-01-27；[News RSS](https://openai.com/news/rss.xml)按 BJT 转换后 05-01 为 0，近邻 04-25/05-09。 | 已检查 | 同期快照不是当日滚动完整日志；官网未列材料不能据此排除。 |
| SRC-ANTHROPIC | [旧 Research 实体](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)与[旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)邻近可见 05-04 的研究，未见 05-01；当窗精确 Research CDX 无捕获。 | 受阻 | 两份晚档范围不同，缺当窗 Research 快照或相应历史分页。 |
| SRC-GOOGLE-AI | [定日 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-04-30T16%3A00%3A00Z&published-max=2023-05-01T16%3A00%3A00Z&max-results=50)的唯一条目 [Google at ICLR 2023](https://research.google/blog/google-at-iclr-2023/)在 BJT 05-01 14:37，实见是导览和已有论文入口；[DeepMind 预告](https://deepmind.google/blog/deepminds-latest-research-at-iclr-2023/)是 04-27。两家旧 Publications 精确 CDX 无捕获。 | 受阻 | 已有博客当窗全集，缺两家同期论文历史目录。 |
| SRC-META-AI | 旧 [FAIR Publications](https://ai.facebook.com/research/publications/)当窗精确 CDX 无捕获。 | 受阻 | 需恢复 05-01 同期分页面或带日期的研究原件。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)当窗精确 CDX 无捕获；已有[官方 04-11 模型公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)。 | 受阻 | 不用后来开源里程碑判断 05-01 无技术公开。 |
| SRC-DEEPSEEK | [DeepSeek 首页](https://www.deepseek.com/)当窗精确 CDX 无捕获。 | 受阻 | 无当窗研究页或定日官方技术原件。 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog)当窗精确 CDX 无捕获，当前博客可见日期在 2024 以后。 | 受阻 | 无同期目录或具名当窗原件。 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，未访问原入口或镜像。 | 受阻 | 仅用户解除暂停时重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当窗精确 CDX 无捕获；[GLM-130B 仓](https://github.com/zai-org/GLM-130B#news)公告近邻为 03-14、06-25；[ChatGLM-6B](https://github.com/zai-org/ChatGLM-6B)可达 368 条提交按 committer 日界为 0。 | 受阻 | 历史仓时间线不代替当日完整技术发布目录。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)按论文/博客 × US/CN 共 11/0/0/0，到终页；PublishDate 无落本窗。 | 已检查 | 仅当前存留的官方年筛。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)当窗精确 CDX 无捕获；[旧 ERNIE 分支](https://github.com/PaddlePaddle/ERNIE/branches/all?query=legacy)可达 512 条提交按 committer 日界为 0。 | 受阻 | 仅限旧分支；缺文心架构/训练推理的同期目录或官方原件。 |
| SRC-XIAOMI-MIMO | [小米原始业绩公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 Xiaomi MiMo 首个开源推理 LLM 在 2025-04 推出。 | 不适用 | 仅 MiMo 公开项目。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)当窗精确 CDX 无捕获；[MiniMax](https://ir.minimax.io/en/corporate-information/company-profile)此时已成立。 | 受阻 | 缺同期模型/训练/推理官方目录或原件。 |
| SRC-ARXIV | [综合公告实体](https://web.archive.org/web/20230501023709id_/https://arxiv.org/list/cs/new)实际读到 1–432；按所列 12 类的模型、推理和训练、多模态、GPU、评估和 Agent 主题取得 52 个线索，补看有实质变化可能的 Replace 和具名早稿。[DataCite 当日五页](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-04-30T16%3A00%3A00Z%20TO%2023-05-01T16%3A00%3A00Z%5D&page%5Bsize%5D=150)的 603 条跨领域记录只作反查。 | 已检查 | 仅同期 CS 综合公告与约定主题；[首批](../_sources/daily-20230502/ADMISSION_HANDOFF.md)和[尾批](../_sources/daily-20230502/TAIL_SCREEN.md)的去重、修订不支持声称全学科召回。 |
| SRC-OPENREVIEW | 当窗 ICLR 会议触发。[正式日程](https://www.iclr.cc/Conferences/2023/Dates)区分 05-01～04 会议和 05-05 workshop；[2023 会场](https://openreview.net/group?id=ICLR.cc/2023/Conference)原响应停在 Loading。核对 Google 导览的具名线索：[ReAct v1](https://arxiv.org/abs/2210.03629v1)、[DreamFusion v1](https://arxiv.org/abs/2209.14988v1)均不是会期新正文。 | 受阻 | 需要相关批次的可访问同期发布目录或带首公开日期的具名原件。会议日程和导览不代论文发布记录。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Are Emergent Abilities of Large Language Models a Mirage?](https://arxiv.org/pdf/2304.15004v1) | 2023-05-01 | 对固定输出换量尺，区分评价曲线跳变与能力机制变化；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#emergence现象指标与解释必须分开) |
| [Dissecting Recall of Factual Associations in Auto-Regressive Language Models](https://arxiv.org/pdf/2304.14767v1) | 2023-05-01 | 区分主语增强、关系传播、属性读出；2 + 1 + 3 = 6 | 标准完成 | 仅报告：特定事实查询及两个模型的机制个案。 |
| [ResiDual: Transformer with Dual Residual Connections](https://arxiv.org/pdf/2304.14802v1) | 2023-05-01 | 同批子层增量分别进入逐层归一主路和独立累积路；2 + 1 + 2 = 5 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#从-pre-norm-到可控-post-norm问题不只在-norm-的位置) |
| [Empirical Analysis of the Strengths and Weaknesses of PEFT Techniques for LLMs](https://arxiv.org/pdf/2304.14999v1) | 2023-05-01 | 同模型扫数据档，揭示少更新参数不等更短早停时间；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [Search-in-the-Chain](https://arxiv.org/pdf/2304.14732v1) | 2023-05-01 | 将多跳中间节点变为可检索并可局部纠正的接口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#多跳计划必须保留依赖被剪分支与原文支持) |
| [An Empirical Study of Multimodal Model Merging](https://arxiv.org/pdf/2304.14933v1) | 2023-05-01 | 在固定训练步下比较共同种子、专用训练、共享架构与合并规则；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合同限共同祖先与所测 VL 训练流程。 |
| [X-RLflow: Graph Reinforcement Learning for Neural Network Subgraphs Transformation](https://arxiv.org/pdf/2304.14698v1) | 2023-05-01 | 将允许中途反退的多步图改写与实际测量联动；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从计算图开始) |
| [LLaMA-Adapter V2: Parameter-Efficient Visual Instruction Model](https://arxiv.org/pdf/2304.15010v1) | 2023-05-01 | 视觉早层接入和纯文本/图文的更新分责；作者已披露的位置偏差使 Fig.5 不具采用资格，纠错未定首公开、不单列事件；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#重用语言计算与重新生产视觉表示)，不采用未纠偏评测。 |
| [Towards Automated Circuit Discovery for Mechanistic Interpretability](https://arxiv.org/pdf/2304.14997v1) | 2023-05-01 | 自动选择行为子图，暴露基线、阈值对可恢复边的限制；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#解释模型也有自己的-faithfulness-budget) |
| [Information Redundancy and Biases in Public Document Information Extraction Benchmarks](https://arxiv.org/pdf/2304.14936v1) | 2023-05-01 | 文档独立不等模板独立，重划后两类模型跌幅不同；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [Multivariate Representation Learning for Information Retrieval](https://arxiv.org/pdf/2304.14522v1) | 2023-05-01 | 受限分布距离改写为可交给现存 ANN 的内积算子；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测语料和对角分布，不推广通用概率语义。 |
| [A Unified Generative Retriever for Knowledge-Intensive Language Tasks via Prompt Learning](https://arxiv.org/pdf/2304.14856v1) | 2023-05-01 | 以内容 n-gram 统一标识，拆开生成合法性和候选撞标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：KILT 和固定索引配置的多任务实现。 |
| [It is all about where you start: Text-to-image generation with seed selection](https://arxiv.org/pdf/2304.14530v1) | 2023-05-01 | 冻结生成模型，少样本优化初始噪声；2 + 1 + 2 = 5 | 标准完成 | 仅报告：长尾及特选手部任务的采样预算取舍。 |
| [Learning a Diffusion Prior for NeRFs](https://arxiv.org/pdf/2304.14473v1) | 2023-05-01 | 在规整 NeRF 网格中学习先验再应用渲染引导；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成车辆/稀视角的表征规整对照。 |
| [MLCopilot: Unleashing the Power of Large Language Models in Solving Machine Learning Tasks](https://arxiv.org/pdf/2304.14979v1) | 2023-05-01 | 同一任务去相似经验示例或归纳知识，并比较直接复用旧配置与重新选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 HPO 设置的配置建议效果，非运行时可靠性。 |
| [CCpdf: Building a High Quality Corpus for Visually Rich Documents from Web Crawl Data](https://arxiv.org/html/2304.14953v1) | 2023-05-01 | 先判断原生 PDF 是否可直接抽取带位置文字，再决定是否付 OCR；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前路由阈值和错误只在该文档样本验证，不证明预训练质量。 |
| [Towards autonomous system: flexible modular production system enhanced with large language model agents](https://arxiv.org/pdf/2304.14721v1) | 2023-05-01 | 同一普通任务区分可执行、任务完成和最少步骤三类结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单示例的分层评价，不构成实际部署或可靠性论证。 |
| [SGAligner: 3D Scene Alignment with Scene Graphs](https://arxiv.org/pdf/2304.14880v1) | 2023-05-01 | 未知重叠下先识别对应，以少量高置信配对而不是全合并驱动配准；2 + 2 + 2 = 6 | 标准完成 | 仅报告：3RScan 的有限配准对照，不建立持久世界状态真值。 |
| [Representation Matters: The Game of Chess Poses a Challenge to Vision Transformers](https://arxiv.org/pdf/2304.14918v1) | 2023-05-01 | 在固定 move-time 预算下分检输入表示、模型骨干与价值监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定棋引擎和计时设置，综合 Elo 不归因单组件。 |

## 4. 证据与知识整合

[作者证据细表](../_sources/daily-20230502/EVIDENCE_AUTHOR.md)及[尾批证据和独核交接](../_sources/daily-20230502/TAIL_SCREEN.md)保存对照和边界。以下正文定位均为精确 v1，覆盖和证据已按 §6 独立复核。

### [Are Emergent Abilities of Large Language Models a Mirage?](https://arxiv.org/pdf/2304.15004v1)
Figs. 3–4 固定 InstructGPT/GPT-3 算术字符串输出，换 edit distance 或增样本分辨率可看见旧评分掩盖的变化；并不否认真实内部机制变化。Ch8 已并列连续与阈值指标。

### [Dissecting Recall of Factual Associations in Auto-Regressive Language Models](https://arxiv.org/pdf/2304.14767v1)
§§5–7 的主语/关系 attention 边阻断和局部 patch 分出早期属性增强与后期属性读出；只抽取两个模型原本答对的 CounterFact，不据此定全局定位。

### [ResiDual: Transformer with Dual Residual Connections](https://arxiv.org/pdf/2304.14802v1)
§2.2 的两条状态复用同一个子层增量，独立累积路在末端才归一。§3 的假设及 Table 5 的 E6D6/E12D12 翻译结果不支持任意模型的下界；Ch17 在 Keel 的单路比例后补双状态，其实际段落及衔接已独立复核。

### [Empirical Analysis of the Strengths and Weaknesses of PEFT Techniques for LLMs](https://arxiv.org/pdf/2304.14999v1)
Table 4 的 Flan-T5-XL 低/中数据早停用时反驳“更新更少就更快”，但验证损失停止不等达到同下游指标；Ch30 已把完整时间与参数预算分开。

### [Search-in-the-Chain](https://arxiv.org/pdf/2304.14732v1)
§3.2 按中间问题反馈并重生后续链，Table 4 的原本答对切片仍出现 6.33% HotpotQA 加检索后变错。不能从相关文档或更多步数证明来源真实、因果或等预算更优。

### [An Empirical Study of Multimodal Model Merging](https://arxiv.org/pdf/2304.14933v1)
Table 1、Figs.2–3 合并效果依赖共同种子和共享结构；200k 总预训练步不是等 FLOPs，也不支持任意异源模型合并。

### [X-RLflow: Graph Reinforcement Learning for Neural Network Subgraphs Transformation](https://arxiv.org/pdf/2304.14698v1)
§§3–4 复用 TASO 替换规则，允许中间代价变坏；Figs.4,6 使用 GTX1080 的目标测量，输入算子、搜索/编译时间与 runtime 要分计。

### [LLaMA-Adapter V2: Parameter-Efficient Visual Instruction Model](https://arxiv.org/pdf/2304.15010v1)
[早期代码/权重](https://github.com/OpenGVLab/LLaMA-Adapter/blob/1d8499110d8b161075c264ada023114c83fa31c7/README.md)与论文正文是不同事件；v1 归属 05-01 取自同期 arXiv 公告。[作者纠错](https://github.com/OpenGVLab/LLaMA-Adapter/commit/8b7758f3127b3a53696b0f1dc2249f17f5d75476)说明第一回答存在位置优势。README 原标签为 04-30，Git committer 时间为 05-01 07:57:57 UTC（北京时间 15:57），只定位提交，不能确定外部可见日。纠错独立首公开未定，不单列为当窗公开事件。Fig.5 不具采用资格；保留训练分责和不依赖该 judge 的有限对照。

### [Towards Automated Circuit Discovery for Mechanistic Interpretability](https://arxiv.org/pdf/2304.14997v1)
Figs.4–5 改变替换基线/阈值会改变恢复电路，IOI 的负向头漏检未消失；子图在所测行为的保真不等完整解释，Ch5 已覆盖这个验证边界。

### [Information Redundancy and Biases in Public Document Information Extraction Benchmarks](https://arxiv.org/pdf/2304.14936v1)
§3.2、Tables 1–2 用模板而非单页划分，两数据 F1 下降不一。商家/字段随重切共同变化，不能归因纯几何版式或预训练污染；Ch66 在数据血缘入口实际补两种评价任务和分账条件，已独立复核。

### [Multivariate Representation Learning for Information Retrieval](https://arxiv.org/pdf/2304.14522v1)
§4.3 的对角高斯负 KL 可作增广内积；Table 3 只测基线索引口径，不能引用为新方法自身的吞吐或时延。

### [A Unified Generative Retriever for Knowledge-Intensive Language Tasks via Prompt Learning](https://arxiv.org/pdf/2304.14856v1)
§§3.3–3.5 用 FM-index 限定有效 n-gram 并保留撞标候选；Tables 7–9 表明标识数、碰撞、生成难度和索引成本仍需权衡。

### [It is all about where you start: Text-to-image generation with seed selection](https://arxiv.org/pdf/2304.14530v1)
Fig.3 与 Tables 1–3 用少量参考优化冻结模型的 seed；参考数据和每次优化需计费，长尾分类及五种提示的人评不能证明通用多样性。

### [Learning a Diffusion Prior for NeRFs](https://arxiv.org/pdf/2304.14473v1)
§4 的颜色/密度规整让 3D 网格供 DDPM 学先验，Fig.3 仍有局部最优错误形状。结论仅限汽车合成视角和受测表示。

### [MLCopilot: Unleashing the Power of Large Language Models in Solving Machine Learning Tasks](https://arxiv.org/pdf/2304.14979v1)
§5.5/Table 5 同任务的 HPO-B 为 81.59±0.94，去示例 62.77±1.78、去知识 76.21±0.16。Table 6 的随机经验并非每项任务都更弱；用相似实例作为提示和直接采用旧配置是不同路径。结论仅限作者评估器和所测 HPO，经验库建设、调用、验证及搜索均计费，不支持自动执行可靠、等费端到端优越或未见架构泛化。

### [CCpdf: Building a High Quality Corpus for Visually Rich Documents from Web Crawl Data](https://arxiv.org/html/2304.14953v1)
§3.7/Table 3 以同一组 967 份文档的人工标注检验路由，规则选择 219 份免 OCR，precision 93.15%、recall 43.31%。15 个误报均来自背景 logo 文本。保守的路由把不少原生文件继续送 OCR，未给多语种预训练质量或统一的端到端速度。

### [Towards autonomous system: flexible modular production system enhanced with large language model agents](https://arxiv.org/pdf/2304.14721v1)
限制段在同一 text-davinci-003 示例的 50 轮中报告可执行 96%、完成任务 88%、最少步骤 6%。没有同模型换策略的消融，不把这个普通任务的三份指标作现场部署、成本或安全保证。

### [SGAligner: 3D Scene Alignment with Scene Graphs](https://arxiv.org/pdf/2304.14880v1)
§4/Tables 3–5 分开真实／预测场景图及重叠条件。在作者的 3RScan 设置，Top-2 可减少把低质量对应全部送入配准的影响；低重叠和相似/重复对象仍会引起问题。阈值、配对数量和运行代价随数据及图质量变化，不推广为统一阈值。

### [Representation Matters: The Game of Chess Poses a Challenge to Vision Transformers](https://arxiv.org/pdf/2304.14918v1)
§3/Table 4 的固定结构 V1/V2 policy 为 58.63±0.05 和 58.67±0.17，不支持稳定的单特征优势。§4 同时改输入和 value objective，约 180 Elo 的作者结果受骨干、计时和搜索预算约束，不归因一个输入平面或 ViT 本身。

## 5. 缺口与下一步

- 本窗终态保留项：LLaMA-Adapter v1 Fig.5 有作者位置偏差纠错，旧图不用于正面证据、Books 或无遗漏断言。只有取得重排序的等协议评测与可独核消融，才重开该图的采用判断；不回填旧图。纠错独立首公开仅在取得同期外部可见记录时重开日期判断，不影响论文 v1 的当窗归属。
- 本窗终态保留项：§2 标为受阻的机构目录和 ICLR 日界未得，精确 CDX 空或会场 Loading 不作零命中；不用于正面证据、Books 或无遗漏断言。需该机构当日官方快照、相关批次有日界的目录或带可证日期的具名正文，取得后只重开对应来源及事件。腾讯混元仍只在用户解除暂停时重开。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日独立复核](../_sources/daily-20230502/FINAL_INDEPENDENT.md)核了 432 条的公告实体、19 项精确证据与 Books 处置、具名排除和来源保留，并读回 [Ch17、Ch66 独立写后结果](../_sources/daily-20230502/BOOKS_POST_INDEPENDENT.md)。回执对纠错日期的限定已落实在 §3–5，保留论文 v1 日期及 Fig.5 隔离。
