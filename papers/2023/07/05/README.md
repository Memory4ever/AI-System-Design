# Daily Research — 2023-07-05

**规范：** V3
**窗口：** 2023-07-04 ～ 2023-07-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T16:34:12+08:00

## 1. 结论

同期两份 07-04 公告逐项复算为同序 930 个唯一 ID；换榜前的 423 项属于 07-03，均不是候选数。当前 §3–4 有 23 个家族：17 项新公开证据（16 篇论文、1 项独立制品）和 6 项重要修订。原稿两处表列已更正，三条具名漏项中补入 Active Forgetting、SSP，MVDiffusion 因更早公开同证据不重收。Books 为已有覆盖或仅报告，无写入；上述差额均已非作者回读，外部保留项见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [原始目录回读](../_sources/daily-20230705/DISCOVERY.md#机构入口回读)的 06-27/07-05 Research 各 20 张卡片同序、首项 05-31；[官方 RSS](https://openai.com/news/rss.xml)1,481 条中 07-01～08 只见 07-06、07-07。另核 07-05 窗外组织计划。 | 已检查 | 限恢复的两份 Research 目录和 RSS，不外推全站。 |
| SRC-ANTHROPIC | [旧官方 News 快照](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)实际解析 58 个不同的带时区 `publishedOn`，按北京时间在 06-29 和 07-11 之间没有日期。 | 已检查 | 限恢复的目录；不推断未入目录的正文。 |
| SRC-GOOGLE-AI | [Research Blog 7 月月档](https://research.google/blog/2023/07/)最早为 07-06；Atom 同窗空。Research Publications 历史回放为分类入口；DeepMind 06-28 和 07-06 的旧出版首屏均可解析 25 张同序卡片，日期降序 05-29 至 01-25，无 07-04 项。 | 受阻 | 首屏是带分页的历史切片而非全部论文或同期 RSS，不外推完整覆盖。 |
| SRC-META-AI | [官方 Publications](https://ai.meta.com/research/publications/)不可用；两域同路径的近邻 CDX 精确查询为空。#37 Meta 合作论文只计 arXiv。 | 受阻 | 无 FAIR 目标日可枚举目录，不能从一条合作论文外推。 |
| SRC-QWEN | [原厂 Qwen-7B 版本表](https://qwenlm.github.io/zh/blog/qwen/)为 08-03，Qwen/Qwen-VL 默认主支在窗内时间过滤均为空。 | 受阻 | 缺同期技术发布账，不以现行仓库空响应排除历史条目。 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)首页只见当前项目，Coder/LLM 主支本窗过滤均为空。 | 受阻 | 缺该时段可核历史发布账。 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog)不跨本窗；10-16 云厂商原稿回述 10-09 Kimi Chat 首版。 | 受阻 | 只限定具名产品，不证明机构同期无其它材料。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 仅用户解除暂停后恢复。 |
| SRC-ZAI | [ChatGLM2 主支公开事件](../_sources/daily-20230705/DISCOVERY.md#chatglm2-公开制品)证实首套微调脚手架；同窗还见 API 合并及文档改动。Research 首屏未跨 2023，ChatGLM-6B/GLM-130B 默认主支过滤为空。 | 受阻 | 该工件不代同期研究目录；后续 padding 补丁缺确版公开钟。 |
| SRC-BYTEDANCE-SEED | [2023 英文 locale 目录](../_sources/daily-20230705/DISCOVERY.md#机构入口回读)论文 11 个唯一记录，全页且目标日无项，博客业务返回零。 | 受阻 | 只覆盖现行回填切片，不将目录日期当同期公开证据。 |
| SRC-BAIDU-ERNIE | [历史版本表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)确定 0704 仍为 4K，优化和修复无可比方法或测量；现行技术入口不跨本窗，原仓默认主支日过滤为空。 | 受阻 | 0704 判定只覆盖该版本，缺其它本窗技术原件。 |
| SRC-XIAOMI-MIMO | [一季报](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)给首款 MiMo 开放推理模型为 2025-04。 | 不适用 | 仅 MiMo，不外推其他小米研究。 |
| SRC-MINIMAX | [现行 Research](https://www.minimax.io/blog)不跨本窗，发行人模型年图无日时钟。 | 受阻 | 缺同期可读研究日期账或可定日技术原件。 |
| SRC-ARXIV | [同期换榜](../_sources/daily-20230705/DISCOVERY.md#同期公告)与[主题查漏、具名版差](../_sources/daily-20230705/DISCOVERY.md#有界题名查漏)：New 480、Cross 71、Replace 379；宽榜含登记的 12 个分类，按主题及同义簇筛选，读取命中确版。 | 已检查 | 12 个窄分类各自的同窗精确 CDX 无 200 索引记录；以宽榜实物作有界覆盖，不把 930 当证据审阅数，也不推全渠道召回。 |
| SRC-OPENREVIEW | [确名会务触发](../_sources/daily-20230705/DISCOVERY.md#机构入口回读)核论坛、PDF、公开 notes 和可恢复快照；部分正文不可读或无公开钟。 | 受阻 | Variation-aware ViT、MissDiff 不采；TinT 只采确证的 arXiv 事件，Squeezing 只采更早演示未证明的论文工作点。定点恢复条件见 §5。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LLM-Blender v3](https://arxiv.org/html/2306.02561v3#S3.SS2) | 2023-07-04 | 重要修订：更正 PairRanker 两候选中第二项的标签系数，旧印刷式与互斥标签不相容；不重复评分 | 深入完成 | 仅报告：版本特定公式纠错，无实现重训或新结果，Ch20 的候选与排序职责不变 |
| [Meta-training with Demonstration Retrieval v1](https://arxiv.org/html/2307.00119v1) | 2023-07-04 | 使小模型在元训练、适配和使用时消费跨任务有标签示例，并分开示例库与事实检索；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 示例检索与事实支持分开](../../../../books/part-07-agent/76-rag.md#示例检索的目标是条件适配不是事实支持) |
| [InstructEval v1](https://arxiv.org/html/2307.00259v1) | 2023-07-04 | 自动指令选择未稳定胜过空、通用与人工指令，且 zero-shot 与 few-shot 排序不同；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74 自动 Prompt 优化的对照与回归](../../../../books/part-07-agent/74-prompt.md#自动-prompt-优化还要区分设计信号与采样噪声) |
| [ProbVLM v1](https://arxiv.org/html/2307.00398v1) | 2023-07-04 | 冻结检索表示后另训不确定性读口，给出不改变原检索排序的质量诊断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：校准指标是分桶相关代理；Ch23 的表示与检索消费者边界不变 |
| [TensorGPT v1](https://arxiv.org/html/2307.00526v1) | 2023-07-04 | 比较逐 token 张量链与整表分解，分开查表行的可独立变更、存储与重构；2 + 1 + 2 = 5 | 标准完成 | 仅报告：历史选择点，未测与 Ch12 相邻运行方案同口径的在线重构成本 |
| [Polite Flamingo v1](https://arxiv.org/html/2307.01003v1) | 2023-07-04 | 重写视觉指令的响应监督时，风格代理改善可与图文对应代理回退并存；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 数据质量比格式整齐更难](../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难) |
| [Trainable Transformer in Transformer v1](https://arxiv.org/html/2307.01189v1) | 2023-07-04 | 把更复杂辅助模型的可更新权重编码成前向激活，定点比较其对外置动态评估的近似；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 构造与实际学习分开](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#in-context-learning-改变了任务接口) |
| [PromptRank v3](https://arxiv.org/html/2205.12650v3#A4.SS1) | 2023-07-04 | 重要修订：新增 2WikiMQA 多跳路径评价，已有码序和成本试验不重收；不重复评分 | 深入完成 | 仅报告：新增数据集上的窄路径召回对照，不改变 Ch76 检索、reader 与事实验收的分工 |
| [CAB v3](https://arxiv.org/html/2210.07661v3#S4) | 2023-07-04 | 重要修订：新增任务表中的 FlashAttention 与 S4D 对照，区分原有四类协议；不重复评分 | 深入完成 | 仅报告：新行不改变 Ch14 精确注意力的数学和 I/O 边界，也不是新 adapter 工件 |
| [Task-Specific Skill Localization v2](https://arxiv.org/html/2302.06600v2#A2.SS3) | 2023-07-04 | 重要修订：相近有效参数比例下，新增 graft 对 LoRA 等 PEFT 的域内准确率、ECE 和 OOD 对照；不重复评分 | 深入完成 | 仅报告：固定 RoBERTa 和任务的事后局部取舍，不指导 Ch29 训练默认或 Ch30 适配选择 |
| [ChatGLM2-6B fine-tuning 脚手架](https://github.com/THUDM/ChatGLM2-6B/commit/3be48aa44a023b622b3e9fefa3df3494acc99761) | 2023-07-04 | 首次公开脚手架区分载入前缀子状态与全量 checkpoint，具有具体制品消费契约；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59 模型身份覆盖行为](../../../../books/part-06-ai-infrastructure/59-model-registry.md#identity-必须覆盖模型行为) |
| [DoReMi v1](https://arxiv.org/html/2307.00329v1) | 2023-07-04 | 把计划偏离检查移到执行中而非只在步骤结束，检验触发重规划的时点；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 状态机、独立检查与重规划](../../../../books/part-07-agent/79-planning.md#decomposition-language-让计划成为可执行状态机) |
| [Recursive Algorithmic Reasoning v1](https://arxiv.org/html/2307.00337v1) | 2023-07-04 | 分离 toy DFS 的提示、状态存取和逐步输出收集，反驳堆栈本身解释全部长度泛化；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 计算状态与实际可学习性分开](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#in-context-learning-改变了任务接口) |
| [Contextual Prompt Learning v1](https://arxiv.org/html/2307.00910v1) | 2023-07-04 | 用局部图像特征条件化提示，定点拆出全局特征所漏信息及额外开销；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 局部与全局对齐不互代](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单) |
| [TACO v1](https://arxiv.org/html/2307.00342v1) | 2023-07-04 | 共享检索器用任务前缀和参数级差异更新，消融拆出聚合收益与任务回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：KILT 检索训练的局部取舍，未改变 Ch76 对候选检索与事实支持的分工 |
| [TSKD v1](https://arxiv.org/pdf/2307.00811v1) | 2023-07-04 | 用同输入的学生历史特征增量构造可更新的蒸馏目标，并比较与固定特征序列的差别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉分类的历史监督对照；未给等总训练成本或语言模型验证，不改 Ch29 的蒸馏目标和验收合同 |
| [Goal Representations for Instruction Following v1](https://arxiv.org/html/2307.00117v1) | 2023-07-04 | 用起始与目标图像之间的变化对齐语言，让部分标注的演示与语言条件共享策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部家居桌面对照，不改变 Ch26 感知、动作目标和执行验收的职责 |
| [UniFine v1](https://arxiv.org/html/2307.00862v1) | 2023-07-04 | 细粒度图文融合对不同判别子类影响相反，反驳局部证据必然逐类改善；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 对齐与下游消费者分开验证](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单) |
| [Squeezing Large-Scale Diffusion Models for Mobile v1](https://arxiv.org/html/2307.01193v1) | 2023-07-04 | 保留 stock TFLite 下完整 GPU delegation 与阶段驻留的论文证据，不重收更早手机演示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 S23/SD2.1 工作点，不改变 Ch54 对驻留、传输与实测时延的区分 |
| [Active Forgetting v1](https://arxiv.org/html/2307.01163v1#S3) | 2023-07-04 | 预训练周期性重置词嵌入及相关优化器状态，让后续新词表可适配，同时暴露原语种和部分目标语种回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch28 是训练策略 owner、Ch12 承担新行初始化；固定 RoBERTa 与低数据工作点，不改默认策略 |
| [SSP v1](https://arxiv.org/html/2307.00569v1#S6.SS2) | 2023-07-04 | 用主题切分、指代和重建做对话检索编码器后训练，单项消融揭示训练信号的贡献；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`AGENT-RAG`（Ch76）的候选/事实交接不变；两个 CAsT 基准不改变通用多轮检索策略 |
| [Budget-Aware Pruning v2](https://arxiv.org/html/2210.08101v2) | 2023-07-04 | 重要修订：新增跨视觉域测试，指出共享预算降低占用时分域得分可反向；不重复评分 | 深入完成 | 仅报告：特定视觉骨干及预算点，不改通用推理或适配默认 |
| [Shikra v2](https://arxiv.org/html/2306.15195v2#S6) | 2023-07-04 | 重要修订：表 6 改报 OK-VQA 数字并拆开 VQAv2 切片，不能继承旧单格排序；不重复评分 | 深入完成 | 仅报告：指标更正，无机制变动或受控回归证据 |

## 4. 证据与知识整合

### [LLM-Blender v3](https://arxiv.org/html/2306.02561v3#S3.SS2)

当日 Replace #848 和[官方履历](https://arxiv.org/abs/2306.02561v3)绑定 v3；06-30 只是提交时刻。对读 [v2 §3.2](https://arxiv.org/html/2306.02561v2#S3.SS2)，第二项的标签系数由 `1-z_j` 改为 `z_j`。原标签对只可能是 (1,0) 或 (0,1)，旧式会在第一候选胜出时激活两项，在第二候选胜出时激活零项；勘误后才只激活胜者项。主结果 Tables 2、3 没有变化。不能由印刷修订推断训练时曾用旧式、重训或性能变化。[Ch20 的候选与选择](../../../../books/part-02-model/20-sampling.md#从候选集合到选择状态)承担比较图、候选与排序预算，不依赖旧式，不改书。

### [Meta-training with Demonstration Retrieval v1](https://arxiv.org/html/2307.00119v1)

§3 的 440M BART 用 DPR 从跨任务库取有标签示例形成条件输入，元训练、适配及评估都依赖它，不是冻结小模型直接变成大模型能力。表 3 对同一最强检索基线，SQuAD F1 80.0→83.9，TriviaQA 66.6→62.9；标注测试示例替换示例库是 oracle，不是可部署对照。图 4 的 SQuAD/MNLI 随示例数很早饱和，不能省去索引、示例 token 或适配费用。Ch76 已区分供类比的示例和供事实验收的原始证据。

### [InstructEval v1](https://arxiv.org/html/2307.00259v1)

§§3–5 按指令、演示、测试项的条件分工并列七种选择法。§5.1/表 5 中，空指令或通用指令在九任务里的五个 few-shot accuracy、六个扰动 accuracy 上占首；zero-shot 下人工 PromptSource 在六个任务领先。表 6 的选择/排列敏感性不是正确率。受测 13 个开放模型、九项任务不含摘要等难以客观评价的长生成；部分自动方法不覆盖全部任务，也没有统一搜索成本。故应保留同一评测样本上的短指令基线，但不写成短指令总赢。Ch74 已要求固定候选预算与独立验收。

### [ProbVLM v1](https://arxiv.org/html/2307.00398v1)

§3.2、§4.1/表 1：冻结 CLIP/BLIP，在已有表示上训练 MLP 参数化分布，用模态内与跨模态对齐目标估计不确定性。BLIP 在 COCO 训练、按同方向评估时，image-to-text 的 `-SR²` 是 COCO 0.80、FLO 0.50（COCO 的 PFE/PCME/TTDA 对照为 0.58/0.62/0.29）；FLO 的 0.14 属 text-to-image，该方向 COCO 为 0.22。该读数描述分桶不确定性与 R@1 趋势，不是单样本概率校准，同一底座检索也未因此改进。须另付配对数据的适配与新域检验；Ch23 已把表示与实际检索消费者验收分开。

### [TensorGPT v1](https://arxiv.org/html/2307.00526v1)

§§4.2、5.1–5.4 按单 token 行分解并重构；示例 GPT-2 的 768 维行补零至 1,024 再因子化。表 1 的 3.31×、38.40× 是嵌入表参数数之比，不是全模型字节。短句重构 generation loss 分别为 9.01、20.77，原表 13.71，且整表分解的 23.64× 工作点为 10.14。没有等运行时成本、通用任务或端到端时延对照；逐行局部维护与整表压缩互有取舍，不能把选中的超参点当默认。对照 Ch12 已有的驻留、查读与重构分账，本结果只留报告。

### [Polite Flamingo v1](https://arxiv.org/html/2307.01003v1)

§§3–4 以扰动回答到高质量原答训练重写器，重写后另筛语义和图文对应；不是把原视觉标签无条件替换成更长文本。§5.4/表 3 的两个重写器，A-OKVQA 风格 reward -1.19→-0.68，CC-3M 的 CLIPScore 23.88→23.25，指标来自两个人口，不能相减或称同题因果效应；风格代理也不证视觉细节真实。§5.2 的跨模型训练数据和底座未对齐，仍有物体幻觉。Ch29 已要求把原观察、目标支持和重写代价分开验收。

### [Trainable Transformer in Transformer v1](https://arxiv.org/html/2307.01189v1)

§§2.1–2.5 以 prefix 激活存辅助模型权重，在固定 simulator 的一次前向中作近似更新；其中 attention 反传仅走 value 路径，不是精确重现训练。§3/表 2 的 WikiText-103 上，OPT-125M 30% 序列用于更新时，原模型、外置动态评估、TinT 的 PPL 分别为 29.6、29.0、29.3。一次前向指不到 2B 的 simulator 对 125M 辅助模型作一步近似更新，不是 125M 的成本，也不证明一般预训练模型学出它。Ch8 已明确区分可构造的前向程序、预训练是否选到及实际资源。

### [PromptRank v3](https://arxiv.org/html/2205.12650v3#A4.SS1)

Replace #615 的 [v2](https://arxiv.org/html/2205.12650v2) 已有按给定路径生成问题的条件概率、HotpotQA 顺序互换和检索成本，均不重收。v3 App. D.1 表 A2 新增 2WikiMQA：T5-XL 使用寻优后指令与温度，表列 no ICL，正文报告使用 128 个标注样本调指令及温度；相对于 TF-IDF+BM25，R@2 7.6→19.3、AR@2 20.7→33.9。没有独立拆解指令搜索与温度，也不是最终回答 EM/F1；不能把同附录另一数据集和最大显存 batch 的成本移作本表端到端成本。保新增基线对照，不改 Ch76。

### [CAB v3](https://arxiv.org/html/2210.07661v3#S4)

Replace #667。对读 [v2](https://arxiv.org/html/2210.07661v2) 原四类模式与 §4 表 3，v3 才增 FlashAttention 的 self-attention 结果及 causal-self 的 S4D 行。表 3(b) 的 PG-19/GPT-2（训练窗口 8,192）原 vanilla 为缺项，FlashAttention PPL 16.02、S4D 15.78、LongShort 15.52；不能将缺项当失败幅度或证明 FlashAttention 改了注意力定义。表 2 的 cross 空位是此实验的实现覆盖，附录 J 的表 13 是方法分类，两者不拼；§4 的单 A100 dummy 输入与任务训练分开。此论文修订与早期 CAB 制品是不同事件；Ch14 的 I/O 与精确性边界不变。

### [Task-Specific Skill Localization v2](https://arxiv.org/html/2302.06600v2#A2.SS3)

Replace #723。比对 [v1](https://arxiv.org/html/2302.06600v1) 已有的掩码、BitFit 和小规模域外结果，仅收 v2 App. B.3 表 6–7 的新增 PEFT 对照。表 6 4096-shot、同为约 0.05% 参数比例：LoRA rank 1 对 graft 的均值 Acc./F1 为 88.2 对 86.5，ECE 7.3 对 2.7；表 7 跨 MPQA/QNLI 的平均 OOD 为 64.9 对 78.9，但域内为 88.3 对 87.4。Graft 先有已微调权重再选子集，参数比例不是端到端训练成本等价，也没有认证“技能唯一位置”。不由此改 Ch29/30 的默认路径。

### [ChatGLM2-6B fine-tuning 脚手架](https://github.com/THUDM/ChatGLM2-6B/commit/3be48aa44a023b622b3e9fefa3df3494acc99761)

主支公开事件 03:57:39Z（北京 11:57:39），见[确版事件账](../_sources/daily-20230705/DISCOVERY.md#chatglm2-公开制品)。精确 [ptuning README](https://github.com/THUDM/ChatGLM2-6B/blob/3be48aa44a023b622b3e9fefa3df3494acc99761/ptuning/README.md) 与 [main.py](https://github.com/THUDM/ChatGLM2-6B/blob/3be48aa44a023b622b3e9fefa3df3494acc99761/ptuning/main.py) 区分读取 `transformer.prefix_encoder.` 子键、与训练侧 `pre_seq_len` 一致的前缀状态，与直接恢复全量微调 checkpoint；脚本有 source/target 截断及可忽略的 prompt、padding 标签。未运行、未确认起始版本的边界输入或质量/速度。其长期身份与消费差别已在 Ch59；后续 padding 差额仍须单独定日。

### [DoReMi v1](https://arxiv.org/html/2307.00329v1)

只采用 §§4.2–4.3、5.1 的普通模拟积木任务：以状态约束和视觉问答检测器在执行中观察偏离，触发语言层重规划。表 2 无扰动堆叠时各组都是 100%、7.2 s；一组中度扰动时，结束后重规划的 Inner Monologue 为 88%、15.2 s，本方法为 96%、10.2 s（4 seed、每 seed 12 episodes，失败按超时）。表 6 另有多次观测汇聚的对照，不能把全部收益都算作早触发；检测误判、查询成本和实际控制验收仍是独立合同。Ch79 已承载具名完成条件、独立检测与触发重规划，不采实机或通用安全结论。

### [Recursive Algorithmic Reasoning v1](https://arxiv.org/html/2307.00337v1)

§§3–5 在玩具 DFS 中缩减节点级提示、监督栈操作并逐步收集输出。表 3 的 96 节点准确率：主对照 53.92%、全图栈 73.00%、去栈 72.88%、不收集输出 25.08%；节点级栈为 100%，但无 teacher forcing 的全图栈对照为 43.88%。全图栈的去除实验不能替节点级栈的归因，且任务提供中间标注和固定图族，不能推出任意长度或 LLM 学会递归。Ch8 已将任务可见支持、计算状态和实际学得程序区分。

### [Contextual Prompt Learning v1](https://arxiv.org/html/2307.00910v1)

§§3–5 用局部图像特征条件化并重新加权提示。表 3 保持全局 attention，在 DTD unseen 类由全局特征的 39.9 提高至局部特征的 50.0，Caltech101 unseen 则为 94.1→94.9；不是所有域同幅提升，§6 的 EuroSat unseen 反退。Caltech101 的完整评估集合耗时分别 1:34（CoCoOp）和 2:05（CoPL），不能当逐图 latency；额外训练也是成本。Ch23 已区分整图语义对齐与局部读出和任务验收。

### [TACO v1](https://arxiv.org/html/2307.00342v1)

§3 用 T5-base 共享双塔、查询任务前缀和按任务与参数敏感度调整的更新；该更新只用于最后一轮 ANCE 负例挖掘训练。§4 表 3 的 KILT 验证集平均页级 R-precision 为 73.74，去自适应为 72.66，去任务前缀为 72.12；同表 NQ 在引入自适应后却从 62.81 降至 61.86。表 2 测试集比同文多套专用检索器的均值 70.05→72.84；另用数据或知识的模型只列参考。前缀需要事先确定任务，反复负例挖掘与敏感度更新要计训练费；没有在线延迟、最终回答或普遍胜过独立检索器的证据。Ch76 已分开检索覆盖与答案支持，本例不改检索默认。

### [TSKD v1](https://arxiv.org/pdf/2307.00811v1)

§3/图 3 用历史学生快照对同输入重算特征，Conv-LSTM 消费相邻注意力图增量，预测量再对齐当前学生与固定教师的差。§4 表 5 的 CIFAR-100 ResNet-56→20，直接特征序列 71.19%，增量序列 71.76%；表 2 在 ImageNet 的 ResNet-50→MobileNet-V2，TSKD 72.22% 低于 ReviewKD 72.56%。额外快照、前向和时序模块没有等总成本对照；不据此推导训练加速、语言蒸馏或教师目标是真实学习轨迹。Ch29 的可见监督、比较目标和验收约束无需改写。

### [Goal Representations for Instruction Following v1](https://arxiv.org/html/2307.00117v1)

§4 以开始和结束观察的成对表示同语言任务对齐，未标注演示仍供图像目标的行为克隆，不是把目标终图当语言监督。§5/图 3、附录 E 表 2 的 15 个普通桌面任务里，同一比较设置下只有共享训练但无显式同空间对齐的 LLfP 与 GRIF、BC-Z 存在不同局部结果：例如把蘑菇放入容器 0.5、0.9、0.4，而放锅到布上 0.3、0.8、0.9。三场景、人工终态判定；未分离所有 encoder 与训练设计影响，不授普适执行。Ch26 已规定感知表示不替代执行验收，保为历史受限对照。

### [UniFine v1](https://arxiv.org/html/2307.00862v1)

§§3–4 把全图匹配加上局部视觉区域、文本候选的细粒信息。表 3 的同 CLIP-Large SNLI-VE 消融中，从仅 baseline 到只加 Faster R-CNN 区域支路，aggregate 48.05→48.15，Neutral 却 25.17→20.97。OFA caption 是另一列；生成端 `All (Generation)` 总体 50.16，使用真值条件的 `All (GT)` 是 52.84，不能混作同一实现，也不消去区域支路反例。各任务还需候选和匹配规则；附录 A.4 的类别中心涉及验证人口。额外区域与文本模型均计费；保分组证据，不推全域优势。

### [Squeezing Large-Scale Diffusion Models for Mobile v1](https://arxiv.org/html/2307.01193v1)

§§3–4/图 4：保持去噪器驻留，文本编码器与图像解码器错峰装入；配合原版 TFLite 的 GPU 委派可执行图和 FP16 数值处理。表 1 只保论文的 SD2.1、S23 移动 GPU、512×512 约 7s 工作点；12s/15s 对照的模型、引擎或硬件不同，不做同比倍数。压缩后的质量借重构代理及示例图检验，不证明通用无损。早期公开演示及作者对 S22 与自定义委派的回顾不证明同一 stock TFLite 路径和 S23 工作点，手机运行和异步阶段管理本身不再计入增量。

### [Active Forgetting v1](https://arxiv.org/html/2307.01163v1#S3)

New #465。§3 Algorithm 1 在 RoBERTa-base 的英语预训练中每 1,000 次更新重置 token embedding、其优化器状态和学习率调度位置，骨干权重及其更新继续。新语种阶段换词表、冻结骨干、只适配 embedding，且不再重置。§4 表 1 每种目标语用 5M subword tokens 适配，XNLI 非英语平均 53.3→62.7；越南语 65.8→62.8，英语 86.1→85.1。重置与学习率同时改变，标准/重置模型的预训练 checkpoint 选择口径也不同；算完整预训练和适配费，不推线上擦除、所有语言受益或自回归模型同效。[Ch12 新行初始化](../../../../books/part-02-model/12-embedding.md#新增行怎样初始化并保持身份)承载词表消费，Ch28 承载预训练策略；这组受限对照不足以变更通用训练建议。

### [SSP v1](https://arxiv.org/html/2307.00569v1#S6.SS2)

New #242。§§4–6 用主题切分、指代识别及词重建初始化对话查询编码器，段落向量仍由固定 ANCE 生成；CAsT-20 还消费历史响应，与 CAsT-19 的输入设置不同。表 3 的 CAsT-20 **MRR** 为完整 0.526、分别去三项 0.513/0.515/0.512；**NDCG@3** 对应 0.365、0.355/0.351/0.357。表 2 的 CAsT-19 ContQE NDCG@3 为 0.499，高于 SSP 0.480，且 query encoder 不同，不能当同配置因果。额外后训练、索引及评价预算要计，不等最终回答更准确。Ch76 仍由检索排序交接原始证据；仅留报告。同日作者代码为同一家族，不另加候选。

### [Budget-Aware Pruning v2](https://arxiv.org/html/2210.08101v2)

Replace #668，原 [v1](https://arxiv.org/html/2210.08101v1) 的共享掩码机制不重新入表；v2 表 2 的 ResNet-50/ImageNet-to-Sketch 是新人口。在同名预算系数 0.5 下，BA2 → 共享掩码的归一化 FLOP 为 0.559→0.412、参数 1.03→0.71；WikiArt 70.6→75.8，但 Cars 90.8→87.4、S-score 1012→909。共同系数不等同实际预算，选择需分域验收；另需联合看到各域训练数据，不是独立适配器任意合并或运行时已测加速。

### [Shikra v2](https://arxiv.org/html/2306.15195v2#S6)

Replace #901。对 [v1](https://arxiv.org/html/2306.15195v1#S6) 与 v2 表 6：未分切片的 VQAv2 83.3 被分开的 val/dev/std 75.33/77.36/77.51 取代，不能把三者之一直接拿来算回归。同名 OK-VQA 的 Shikra-13B 53.8 改报 47.16，导致对 50.6 基线的表内排序翻转，但没交代同次运行、数据或配置变化；只撤旧对比，不推模型实际退化。表 2 坐标表示对照和表 7 同组负例评价仍是旧证据，不作为 v2 新方法。

MVDiffusion 的更早同稿排除详见[本轮五项处理](../_sources/daily-20230705/DISCOVERY.md#独核差额处理)。Flex-V、MobileViG 等同证据排除见[来源回执](../_sources/daily-20230705/DISCOVERY.md#有界题名查漏)；[首批三个定点判断](../_sources/daily-20230705/DISCOVERY.md#首批定点判断)另保留。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**
- 首公开保留：[#195 Conformer LLMs](https://arxiv.org/html/2307.00461v1) 已证 07-04 arXiv 公告，作者更早同版上传未绑定公众可见时刻。Variation-aware ViT #143 与 MissDiff #198 有同题会务线索，现有来源不能确定原件成为公开的时点；详见[题名和早稿检查](../_sources/daily-20230705/DISCOVERY.md#有界题名查漏)。只接受同步公开快照、可读官方 `odate` 或带明确公开日期的同版作者原件，不将提交/会期作替代；三项不作本窗候选、Books 或覆盖证据，也不搬候选日期。TinT 与 Squeezing 只在出现早于或同窗、能够比对同一已采证据的公开原件时重开对应行。
- 制品保留：[ChatGLM2 `a33cb4f`](../_sources/daily-20230705/DISCOVERY.md#chatglm2-公开制品) 未找到本窗绑定该对象的公开 push；用同一对象的公开事件或确版公示恢复；不污染已确定的微调脚手架，也不先采 padding 修复。
- 来源保留：§2 与[机构入口回读](../_sources/daily-20230705/DISCOVERY.md#机构入口回读)所列历史壳、主支空响应和不跨窗目录，不支持无遗漏。只在取得可枚举的同期机构目录、可定日同窗官方技术叶或各行所列替代时定点恢复；暂停的 Tencent 不主动恢复。

## 6. 复核

复核者：Averroes（非报告作者）
结论：通过

[独立终审](../_sources/daily-20230705/INDEPENDENT_REVIEW.md#六处差额回读及非作者整日日签)复用原稿 19 项和既有来源及分层排除抽核，重新核对更正的 ProbVLM、UniFine、两项新增、MVDiffusion 早稿及 DeepMind 实际可读首屏。SSP 表 3 的 0.526 为 MRR，不再沿用早期回执误标；两项新入以及外部隔离未授权 Books 写入，无写后待办。首批 Helmholtz 非作者旧回执仅覆盖 LLM-Blender 公式、ERNIE 窄排除和 Conformer 日期隔离。

机器校验通过：23 个候选与 23 个证据小节同序，全为 07-04 事件。不得代替语义复核。
