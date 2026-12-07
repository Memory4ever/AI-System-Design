# Daily Research — 2024-02-27

**规范：** V3
**窗口：** 2024-02-26 ～ 2024-02-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T11:09:53+08:00

## 1. 结论

当窗收 52 个家族（28 深入、24 标准）。Ch17 整合 1 项：比较沿用与重算末端归一化尺度，辨别自修复读数来自归一化还是后续组件抵消；不能从 logit 回升推出真实任务恢复。其余 18 项已有覆盖、33 项仅报告，不为修订重评分。统计保证只覆盖声明的测试人口和指标；错误减少可伴描述覆盖下降，成绩提升也可伴方言差距扩大。外部缺口见 §5，不由有限索引宣称无遗漏。

## 2. 来源覆盖

北京时间 02-26 对应 UTC `[2024-02-25T16:00Z, 2024-02-26T16:00Z)`。见[当日发现与原件](../_sources/daily-20240227/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 News RSS 1,441 条日期全部可解析，本窗零；[02-29 Research 原档](https://web.archive.org/web/20240229042639id_/https://openai.com/research)近期首卡 Sora 02-15 | 已检查 | 限 RSS 与存档实际 Research 索引；具名社区提问不是正式披露 |
| SRC-ANTHROPIC | [02-29 News](https://web.archive.org/web/20240229121208id_/https://www.anthropic.com/news)首项 02-16，[03-02 Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)可见研究最新 01-14 | 已检查 | 限两份实际目录及其条目，不是全站 |
| SRC-GOOGLE-AI | DeepMind p5–6 有三个 02-26 目录，两个已有 2023 原稿；FroFA 有窗外 arXiv、CVF 和作者项目；Google Research 二月博客七项，最近 02-22；Genie 同一 arXiv | 受阻 | 普通 Publications 原档无逐日字段；FroFA 目录摘要和后期正文实验规模不同，缺同窗可读早稿；偏好估计论坛转人工验证 |
| SRC-META-AI | 02-23 Research 近邻原档仅精选、02-22 Blog 原档首屏；溯源论文 Meta 02-21 目录与 02-26 arXiv 原榜分记 | 受阻 | 缺 FAIR 同期可枚举技术目录或带日期的具名作者原件 |
| SRC-QWEN | Blog 第 8 页 02-04 / 03-28 跨窗，[02-20](https://web.archive.org/web/20240220050852id_/https://qwenlm.github.io/blog/)和[03-06](https://web.archive.org/web/20240306134117id_/https://qwenlm.github.io/blog/)原档最新均 02-04；Qwen-VL master 过滤终页零行 | 已检查 | 限 Blog 和具名公开分支，不代全部工件 |
| SRC-DEEPSEEK | 02-22 英文/02-25 中文原档均是产品入口，02-29 平台仅应用壳；DeepSeek-MoE、DeepSeek-LLM 本窗 main 各零行且无下一页 | 受阻 | 缺同期技术发布索引或具名作者稿，两个仓分支不能代研究目录 |
| SRC-MOONSHOT | 02-24 Kimi 原档为产品壳，现官方 changelog 最早可见 04-30、05-29 记平台博客上线 | 受阻 | 缺同期技术团队原件，不把后设目录写成当时零命中 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不扫描 | 受阻 | 仅用户明确恢复时重开 |
| SRC-ZAI | 现 Research p2 最早 2025-12；ChatGLM3 main 按提交时间本窗 4 条且无下一页。CPU 微调两提交属一变更，API/LangChain 两提交只是一组示例 | 受阻 | CPU 修补缺可定日的公开落位原件；历史研究目录未恢复。示例无新机制，不另入 |
| SRC-BYTEDANCE-SEED | 2024 美区论文实体 47/52，本窗零，目录邻界 02-23 MegaScale / 03-02 SDXL-Lightning；中区论文未返回实体，博客两区各可读 2 项窗外 | 受阻 | 分页读到终点，但缺论文/博客实体，不能据部分数据作全覆盖判断 |
| SRC-BAIDU-ERNIE | 现博客无同期技术档，千帆 2024 年 2 月产品表 02-05 / 02-27 跨窗；ERNIE develop 原 HTML 窗内终页零行 | 受阻 | 缺同期技术博客或带时间绑定的作者稿；不把产品表和仓库推全线 |
| SRC-XIAOMI-MIMO | [小米季度披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)载 2025-04 引入 MiMo | 不适用 | 本窗来源尚未存在 |
| SRC-MINIMAX | 当前双语博客为后期材料；中文 API p9 终页 5 条最早 2024-10-23 | 受阻 | 缺同期 abab 技术目录或作者原件，不记本窗零命中 |
| SRC-ARXIV | 02-26 02:34:57Z 官方 CS 原榜 334 New / 36 Cross / 259 Replace，页头与页尾均为 1–629/629；邻档日期为 02-23 与 02-27。主题筛查止于第三轮、七个末轮具名 Replace 对读及已具名安全/公平性线索，共入表 48 个家族 | 已检查 | 限[实际主题、公告和具名停点](../_sources/daily-20240227/DISCOVERY.md#来源最终停点)，不表示跨学科召回或逐条审查 |
| SRC-LLAMA-CPP | master 原 HTML 一页 25 条、两端无下一页，按主线提交时间重筛 14 条；四个实质变更另取官方 PR 合并时刻，Gemma 跟进同家族；API 403 未重试 | 已检查 | 四项确版及处置已有独立回执；仅主线范围，代表排除仍供抽查，未实跑后端、并发或全 release |
| SRC-OPENREVIEW | 只定点查 [DeepMind 偏好估计同题论坛](https://openreview.net/forum?id=YH3oERVYjF)，与 [arXiv v3](https://arxiv.org/abs/2311.14115v3) 交叉核对，原主张已有窗外版本 | 受阻 | 人工验证处停止；只有取得可定日且显示当窗实质变化的作者或出版方正文才复查 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Same Task, More Tokens v1](https://arxiv.org/html/2402.14848v1) | 2024-02-26 | 不换题目地改变输入长度、证据布置和填充性质，分离长窗验收的不同压力；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 的长度、背景竞争与证据分布分验](../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同) |
| [APTQ v1](https://arxiv.org/html/2402.14866v1) | 2024-02-26 | 把注意力非线性输出的局部响应纳入逐矩阵量化，再按敏感性分配位宽；3 + 2 + 2 = 7 | 深入完成 | 仅报告：等位宽质量读数不决定真实打包、内核或全链延时 |
| [Training Data Attribution v1](https://arxiv.org/html/2402.14904v1) | 2024-02-26 | 以既成训练数据的受控统计证据验归因，区分零假设显著性与具体来源证明；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只取防御性归因聚合；不作为取证事实、机制教程或通用阈值 |
| [MobileLLM v1](https://arxiv.org/html/2402.14905v1) | 2024-02-26 | 亚十亿模型把储存参数与逻辑深度解耦，端侧局部性与质量最优共享顺序未必相同；3 + 2 + 2 = 7 | 深入完成 | 仅报告：有限训练规模和 iPhone 台架约束，不把特定共享顺序写成长效规则 |
| [tinyBenchmarks v1](https://arxiv.org/html/2402.14992v1) | 2024-02-26 | 用独立模型校准锚题，并把加权观测与未测题预测分开，检验分布漂移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已要求实测与拟合排名分账，本版锚题仍是特定模型人口的估计器 |
| [Genie v1](https://arxiv.org/html/2402.15391v1) | 2024-02-26 | 从无动作标签视频提取离散潜动作并作为视频转移的可选条件，真实动作另验适配；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 视频表征与动作反馈](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-transition)、[VQ 潜动作与实际动作分界](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#inverse-dynamics-是有前提的-anti-collapse-regularizer) |
| [FP8 Quantization v2](https://arxiv.org/html/2208.09225v2) | 2024-02-26 | 重要修订：BERT/GLUE 新增逐任务 PTQ 明细，宏平均优势下仍有反向分项；不重复评分 | 深入完成 | 仅报告：补受控分项反证，不引申新格式、执行或部署选择 |
| [DataInf v2](https://arxiv.org/html/2310.00902v2) | 2024-02-26 | 重要修订：增加影响分数选样后实际重训的对照；不重复评分 | 深入完成 | 仅报告：合成错标与有限分类配置下的选样证据，不能给出跨任务或净训练费用保证 |
| [Ranking Large Language Models without Ground Truth v1](https://arxiv.org/html/2402.14860v1) | 2024-02-26 | 给无参考三元互评的劣项判定加上能力差与共同错答的约束；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 正确性 sensor 的同错边界](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#正确性-sensor-的特征不是独立真值) |
| [Distillation Contrastive Decoding v1](https://arxiv.org/html/2402.14874v1) | 2024-02-26 | 用同基座的弱条件分支替代独立弱模型，不消除每步对比分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留任务和 checkpoint 对照，不以弱分支复用批准算力、延时或泛化 |
| [Tokenization Counts v1](https://arxiv.org/html/2402.14903v1) | 2024-02-26 | 算术同题按数位重对齐，借分隔符与输出格式对照定位表述敏感性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：是闭源快照的输入格式干预，不能推出新 tokenizer 设计或通用算术算法 |
| [ChunkAttention v1](https://arxiv.org/html/2402.15220v1) | 2024-02-26 | 将物理 KV 复用和共享块优先读取分开，并用同页对照定位两类收益；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47 分页状态与跨 query 读取](../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子) |
| [CliqueParcel v1](https://arxiv.org/pdf/2402.14833v1) | 2024-02-26 | 合并独立 prompt 时，按长度调整计时，并另验答复偏移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：闭源调用、权重与任务限定的经验比较，不是 engine batching 基准 |
| [DyVal 2 v1](https://arxiv.org/html/2402.14865v1) | 2024-02-26 | 按变换类型生成并检查同源题对，分验重述与加难造成的准确率变化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 污染诊断须区别能力变化](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [Optimizing Language Models for Human Preferences Is a Causal Inference Problem v1](https://arxiv.org/html/2402.14979v1) | 2024-02-26 | 区分观测结果与可识别的干预目标，核分配、支持与估计偏差；3 + 2 + 2 = 7 | 深入完成 | 仅报告：限随机分配下的估计边界，胜率是文本对代理，非真实干预结果 |
| [Divide-or-Conquer? v1](https://arxiv.org/html/2402.15000v1) | 2024-02-26 | 固定分解/解答接口交换蒸馏部件，发现其迁移失效边界不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两类任务与特定 teacher/student 上的反侧，不设统一分解或选模型规则 |
| [Interpreting Context Look-ups v1](https://arxiv.org/html/2402.15055v1) | 2024-02-26 | 在目标词高激活集合定位头，再用头干预与解释预测分验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 重建、解释预测与干预效度分验](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#重建解释预测与干预效度分别验收) |
| [Spatially-Aware Transformer Memory v1](https://arxiv.org/html/2402.15160v1) | 2024-02-26 | 以地点组织读取和写入，再按指定任务选择驱逐策略；3 + 2 + 2 = 7 | 深入完成 | 仅报告：模拟环境地点标签与预设策略证明有限组织效应，不是新状态真值或通用记忆控制器 |
| [HiZOO v1](https://arxiv.org/html/2402.15173v1) | 2024-02-26 | 用额外前向和对角状态换曲率适应，区分单步成本与达标查询数；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 零阶探测方向、状态与总成本分验](../../../../books/part-04-training-system/28-pretraining.md#不保留反向图时更新仍须可复算) |
| [GPTVQ v1](https://arxiv.org/html/2402.15319v1) | 2024-02-26 | 以向量码本扩大低位权重重构选择，并用实际 BPV 与查表台架对照；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 码本执行与存储](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先解码再乘与直接查表是不同算术路径) |
| [Explorations of Self-Repair v1](https://arxiv.org/html/2402.15390v1) | 2024-02-26 | 将消融后 logit 补偿区分为末端归一化尺度与后续组件变化；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17 干预协议](../../../../books/part-02-model/17-transformer-layer.md#layer-冗余取决于干预协议)，末端 LayerNorm 对照边界已独立写后通过 |
| [In-Context Learning of a Linear Transformer Block v1](https://arxiv.org/html/2402.14951v1) | 2024-02-26 | 线性回归存在共享信号时，MLP 让一阶上下文更新能够使用学到的初始化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限风险与构造不等生产 softmax 模型内部执行同一算法 |
| [llama.cpp #5691](https://github.com/ggml-org/llama.cpp/pull/5691#event-11913770246) | 2024-02-26 | KV 逻辑位置变换和物理整理移入分立维护图，并有模型专属位置编码修正；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 位置变换不能补回上下文](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，物理碎片由 Ch47 承载 |
| [llama.cpp #5639](https://github.com/ggml-org/llama.cpp/pull/5639#event-11921955625) | 2024-02-26 | SYCL softmax 增加 ALiBi 消费路径并移除该后端的旧回退；2 + 2 + 1 = 5 | 深入完成 | 仅报告：后端兼容变化，不是新位置编码或全后端验证 |
| [llama.cpp #5711](https://github.com/ggml-org/llama.cpp/pull/5711#event-11913611318) | 2024-02-26 | IQ3_S 对 ARMv7 NEON 查表加兼容实现，重新纳入 Android 构建轴；2 + 1 + 1 = 4 | 深入完成 | 仅报告：有明确构建支持变化，不是新量化格式或跨 ABI 性能保证 |
| [llama.cpp #5714](https://github.com/ggml-org/llama.cpp/pull/5714#event-11913612794) | 2024-02-26 | 修正服务器系统输入的批边界处理；2 + 1 + 1 = 4 | 深入完成 | 仅报告：防御性的版本纠错，不外推为完整安全或稳定性验证 |
| [TReC v1](https://arxiv.org/html/2402.14843v1) | 2024-02-26 | 分开诊断扩散文本的自条件收益衰减与采样输入偏移；3 + 2 + 2 = 7 | 深入完成 | 仅报告：采用任务和采样配置下的反例，不把 BLEU 导出的尺度写成通用训练规则 |
| [GenCeption v1](https://arxiv.org/html/2402.14973v1) | 2024-02-26 | 把无问答标注图像上的描述与重生成漂移作为另一份测量；2 + 2 + 1 = 5 | 标准完成 | 仅报告：分数属于联合管线，不能隔离幻觉责任 |
| [CLoVe v1](https://arxiv.org/html/2402.15021v1) | 2024-02-26 | 比较合成标注、困难负例及同源权重插值对组合和原能力的作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CLIP 受测协议支持分别验组合和原任务，不采用固定插值系数 |
| [When in Doubt, Think Slow v1](https://arxiv.org/html/2402.15283v1) | 2024-02-26 | 决策时用想象后续修正当前 latent，短程重构与整集回报的最优长度可不同；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 的修正读数与 rollout horizon](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#repair-metric-必须与-rollout-horizon-对齐)，并分验外部回报 |
| [Echo Embeddings v1](https://arxiv.org/html/2402.15449v1) | 2024-02-26 | 不改 causal mask，通过第二遍输入让早位置看到第一遍后缀；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双份 prefill 与重复读出的受测取舍，不替代其他检索编码策略 |
| [AgentOhana v1](https://arxiv.org/html/2402.15506v1) | 2024-02-26 | 把异源轨迹格式、采样权重和分布式随机性分开定义；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留离线数据契约，未对数据加载器做同配方隔离实验 |
| [Energy-efficiency Limits on Training AI Systems using Learning-in-Memory v1](https://arxiv.org/html/2402.14878v1) | 2024-02-26 | 对指定存储物理模型分开给更新速度与状态留存的耗散约束；3 + 2 + 2 = 7 | 深入完成 | 仅报告：依赖已知 NTK 到物理系统的对应，未交付设备或闭合全训练系统的能量账 |
| [Towards Few-Shot Adaptation of Foundation Models via Multitask Finetuning v1](https://arxiv.org/html/2402.15017v1) | 2024-02-26 | 辅助任务的多样性只有在与目标一致时才可能改善低样本迁移，不是越多越好；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留任务构造和迁移条件，不用表示几何替代目标验证 |
| [Probabilistically-sound beam search with masked language models v1](https://arxiv.org/html/2402.15020v1) | 2024-02-26 | 稀疏遮罩下已有局部条件概率不直接给出序列联合分数，普通文本对照分开计顺序与校正；2 + 1 + 3 = 6 | 标准完成 | 仅报告：严格概率解释有兼容性前提，RoBERTa 有反侧 |
| [KIEval v1](https://arxiv.org/html/2402.15043v1) | 2024-02-26 | 受控暴露后把初题答对和知识追问表现分开，比较暴露阶段变化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 行为诊断与训练污染证据分开](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [On the Multi-turn Instruction Following for Conversational Web Agents v1](https://arxiv.org/html/2402.15057v1) | 2024-02-26 | 分开记录用户轮次和环境历史，离线验逐步正确是否能累积成整轮正确；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用离线历史协议及其评价，不采用在线执行方案 |
| [LoCoMT v1](https://arxiv.org/html/2402.15096v1) | 2024-02-26 | 固定每头的模态可见范围，按不同融合范围分配矩阵乘预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只取普通音视频对照，运算数不能替代真实延迟 |
| [Machine Unlearning of Pre-trained Large Language Models v1](https://arxiv.org/html/2402.15159v1) | 2024-02-26 | 忘记集、保留集和反事实重训参照不是同一测量；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 反事实重训与近似遗忘的界线](../../../../books/part-04-training-system/27-data.md#来源撤回之后unlearning-要对齐-counterfactual-optimizer-state) |
| [Transformers are Expressive, But Are They Expressive Enough for Regression? v1](https://arxiv.org/html/2402.15478v1) | 2024-02-26 | 分出某一离散化构造代价与有限模型的连续回归失败；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17 理论可表达性与实际工作空间](../../../../books/part-02-model/17-transformer-layer.md#理论可表达性与实际工作空间)，不采普遍不可能或最小深度断言 |
| [Skip-Tuning v1](https://arxiv.org/html/2402.15170v1) | 2024-02-26 | 固定权重改 U-Net skip 会改变 denoiser 定义，部分图像质量改善不是 solver 精度改善；3 + 2 + 2 = 7 | 深入完成 | 仅报告：受测权重、skip 与噪声区间，不写成抵消任意 ODE 下界 |
| [Attention-Guided Masked Autoencoders v1](https://arxiv.org/html/2402.15172v1) | 2024-02-26 | 不改随机可见区域，单独改变被遮区域的重构权重，和 attention 选 mask 分验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：外部前景代理和读出实验的局部结果，不批准无代价对象表征 |
| [Entropy-Regularized Control for Diffusion Fine-Tuning v1](https://arxiv.org/html/2402.15194v1#S8.SS3) | 2024-02-26 | 在普通图片上比较奖励提升和参考分布偏移，未约束的优化可有质量/多样性反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采普通图像对照，KL 与审美代理不能代人评或样本多样性 |
| [MemoryPrompt v1](https://arxiv.org/html/2402.15268v1) | 2024-02-26 | 冻结 LM，外置循环压缩分段历史；更新步数与同时活跃的事实数量施加不同容量压力；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 固定状态的容量与显式历史分工](../../../../books/part-02-model/22-long-context.md#context-switch-与重复表述暴露固定状态的真实边界) |
| [CLIP-Guided Decoding v1](https://arxiv.org/html/2402.15300v1) | 2024-02-26 | 分开模型似然与视觉一致性候选分数，减少物体幻觉不一定改善空间关系；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通图文范围，评分增益不认证事实正确或可在固定延迟下兑现 |
| [Mudjacking v1](https://arxiv.org/html/2402.14977v1#S5) | 2024-02-26 | 共享骨干修补后，分别验所测下游的防御结果与干净效用；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 的防御与良性回归分验](../../../../books/part-06-ai-infrastructure/72-security.md#backdoor-evaluation-必须测-trigger-邻域)，只保防御边界 |
| [ProTIP v1](https://arxiv.org/html/2402.15429v1#S4) | 2024-02-26 | 将图片输出的序贯判断和指定随机人口下的稳健性置信下界分开；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 的停止规则、风险人口与发布资格](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#发布验收要区分评估意识诊断与罕见风险证据) |
| [What's in a Name? v1](https://arxiv.org/html/2402.14875v1#S4) | 2024-02-26 | 成对审计区分身份代理、任务相关数值信息与仅增背景的差别；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 人口 cue 不是身份真值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口-cue-不能代替真实群体与公平目标) |
| [Unintended Impacts of LLM Alignment on Global Representation v1](https://arxiv.org/html/2402.15018v1#S4) | 2024-02-26 | 公开对齐阶段的切片对照表明绝对成绩改善可以伴差距扩大；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同家族 checkpoint 对照不隔离数据和训练配方，不把局部反侧升级为通用对齐规律 |
| [Exploring Memorization in Fine-tuned Language Models v2](https://arxiv.org/html/2310.06714v2#S5) | 2024-02-26 | 重要修订：新增普通任务内的模型规模对照，不重复评分 | 深入完成 | 仅报告：受测摘要与分类人口的评估反侧，不推出规模律或数据暴露判据 |
| [AMBER v2](https://arxiv.org/html/2311.07397v2#S4.SS4) | 2024-02-26 | 重要修订：新增已生成回答的截断分析，显示物体覆盖和幻觉读数可以同向；不重复评分 | 深入完成 | 仅报告：测量口径随回答长度联动，不能当成解码策略干预结果 |
| [Robust Agents Learn Causal World Models v2](https://arxiv.org/html/2402.10877v2#Thmtheorem3) | 2024-02-26 | 重要修订：Theorem 3 明示新目标父变量须落在模型变量集合内；不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 的目标、状态信息充分性和外部回归](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#policy-支持内的续写不等于任意干预下的动力学) |

## 4. 证据与知识整合

### [Same Task, More Tokens v1](https://arxiv.org/html/2402.14848v1)

N16。§3.3、§4.1–4.2/Figs. 3–4，固定 FLenQA 基题，在约 250 至 3,000 token 下比较复制关键段、同域无关段和异域填充，并区分证据相邻位置与分散。复制证据也可能反退，但有关填充使 GPT-3.5、GPT-4 受长度影响较轻；不能把全部反退说成找不到唯一证据。图每点 300 样本，复制、位置与间隔不是完全正交，论文限制也未单独控制段间距。§5 的下一词精确命中不是 PPL：闭源模型取不到全词表概率；该代理可升而同样本推理掉分。长窗应分验信息可访问、背景竞争与组合任务；对真实工作负载另付配对评测成本。Ch22 已承载此分验，不添写固定失效阈值。

### [APTQ v1](https://arxiv.org/html/2402.14866v1)

N33。§3.2–3.3：以注意力输出为重构目标，其他权重块固定时估计待量化块的 Jacobian 二次近似；梯度可跨 Q/K 到 softmax，但不是完整 Transformer Hessian 或跨块联合最优。再以曲率迹作 2/4 bit 分配代理。§4.1、Table 3：128×2,048 C4 校准 token、group 128、单 A100 80GB；LLaMA-7B 的手配/自动 C4 PPL 在平均 3.5 bit 为 5.84/5.54，在 3.0 bit 为 7.04/6.24。是等平均**权重**位宽的质量对照，不含全部产物字节、混合位宽 kernel 或服务吞吐；校准与曲率估计另有费用。保原精度或已验 quant artifact 作退路，仅报告这组质量对照。

### [Training Data Attribution v1](https://arxiv.org/html/2402.14904v1)

N60。仅取 §5 的受控检测与 Table 2 的聚合质量对照：既成指令微调数据中有已知来源的水印踪迹时，作者在 Llama-7B 的一项已知条件对照报告，约 5% 的关联数据切片仍达 `p < 10^-5`。这里的 p 值只针对所设零假设及其试验条件，不是某个来源有罪的概率、现实部署的误判率或单样本所有权结论；0% 与非零条件也不能当开放域完整校准。应独立预算校准、对照和人工取证，不把下游任务质量近似稳定等同归因可靠。只保留既成数据的防御统计结论，不记录标记、避检或操纵流程。

### [MobileLLM v1](https://arxiv.org/html/2402.14905v1)

N61。§2.2–2.3/Table 2、App. B 在亚十亿档比较深宽与共享次序；125M 基线/相邻共享/整段重复共享平均分为 44.6/45.0/45.2，相邻不是质量最优。§3.6/Table 7 的 iPhone 13（iOS 17.2.1）ExecuTorch/MPS FP16 台架平均 50 次，30 层、2×30 相邻共享、60 层非共享的执行时间分别 15.6/16.0/29.0 ms；加载 39.2/43.6/68.6 ms，初始化另计。共享权重减少新增参数存储，但仍执行复用层；实测共享版比浅层略慢，不能据较深非共享基线的对照声称所有输入、KV、吞吐或端侧能耗都改善。如目标负载不复用权重局部性，保已验浅层或原模型，仅报告运行点。

### [tinyBenchmarks v1](https://arxiv.org/html/2402.14992v1)

N95。§§3–5/Figs. 3、5–6、§6.2：训练模型的作答矩阵用于拟合 IRT、分簇选锚题，新模型只做少量题；gp-IRT 把按簇加权的实际答案与未见题预测混合。四个 benchmark 上最佳方案在每数据集或场景不超过 100 题时，报告平均误差约在 2 个百分点以内；非逐模型上界，99 个 MMLU 随机留出模型中还有超过 4 个百分点的离群。时间/机构分割不同；新增专门模型的题间作答关系变化，会使 correctness 锚退化。出题评委、既有全量校准和漂移复测均有成本。细粒度排序、跨模型族与高风险验收保全量或分层复测，不用代理集代替。

### [Genie v1](https://arxiv.org/html/2402.15391v1)

N281。§2/Figs. 2、4、6 先训练视频 tokenizer，再共同训练两个分工：潜动作分支从视频中的前后观测提出离散 code；转移分支以历史视频 token 加停止梯度的潜动作预测下一帧。生成时是选择潜动作，不需未来帧作为已知输入；不是读出真实 actuator command。§3.4/Table 2 的平台游戏像素输入对 token 输入，动作差异代理 1.91 对 1.33，但 FVD 40.1 对 38.8 且 2.5B 对 2.3B，不能说视觉质量同升或唯一归因输入。§3.3/App. E 的 CoinRun 转移另用少量目标环境有标签动作来对齐；作者约 200 个专家样本的受限对照不等于免示教或物理动力学。§5 约 1 FPS、16 帧记忆及不真实后续限制互动；保真实动作监督、可信短程模拟和独立环境反馈。Ch25 已区分有限码本、动作条件与真实执行，不改书。

### [FP8 Quantization v2](https://arxiv.org/html/2208.09225v2)

R391 对读 [v1 App. I](https://arxiv.org/html/2208.09225v1#A9) 与 v2 新 Table 4。旧版已报告跨模型汇总，v2 才展开 BERT 的各 GLUE 任务：INT8 与 3M4E flex 的宏均为 71.03/82.80，但 MRPC 为 88.53/87.35；5M2E flex 宏均 80.31，其 RTE 64.62 也低于 INT8 的 64.98。在原文静态 PTQ 条件下应验目标任务及低尾，不能由某个格式的平均优势替代分项验收。按模型、校准分布、bias 设定和目标内核分别核费用；本版未新增延迟实测、实现或生产结论，仅留反侧。

### [DataInf v2](https://arxiv.org/html/2310.00902v2)

R483 对读 [v1](https://arxiv.org/html/2310.00902v1) 与 v2 新 App. F/Fig. 7。v1 已评影响近似和错标识别，v2 在沿用 Fig. 2 的 20% 人为错标设置下按影响估计选 70% 样本，从头在选后数据上重训对应模型，并与 Random、Full、Hessian-free、LiSSA 对照测试集准确率，给 20 次独立运行的 95% 区间。对 Full 的局部改善与人工错标条件一起保留；这不证明所有优选子集都可胜过干净全量或一定节省墙钟。数据评分、重训和独立验证均计费，分布迁移未验时保全量或随机基线，仅报告。

### [Ranking Large Language Models without Ground Truth v1](https://arxiv.org/html/2402.14860v1)

N28。§3.3 Lemma 1 / Theorems 1–2：让三个模型轮流比较其余两者，只有在误答碰撞有界且强弱差满足充分条件时，两个较强者都判较弱者输；所有三元组均满足才支持 GTR 的排序结论，最前两位仍可能互换。§4/Figs. 2–4 以 HELM 的 CNN/DM、XSUM 模型作答和有参考 ROUGE 排名作事后对照，另做有已知准确率的模拟多选。可选答案少、错答碰撞高时三法均反退；FTR 枚举全部三元组，昂贵 evaluator 的成本不因无参考而消失。排序应保外部标注校准，不把互认视为事实正确或稳定的细粒度名次。Ch66 已分开同题共错与同答案碰撞，本次不另起规则。

### [Distillation Contrastive Decoding v1](https://arxiv.org/html/2402.14874v1)

N39。§3.3/Alg. 1 让同一来源 checkpoint 的正常分支和弱化分支分别对当前前缀出下一 token 分数；弱分支同时用对比示例和推理期 dropout，故免独立预训练弱模型不等只做一次前向、共用两份条件 KV 或运行时零开销。§5.3/Table 1，Llama2-7B 的 GSM8K 为 Greedy 14.32、CD 15.39、CP+CD 16.00、DCD Dropout 17.28；StrategyQA 同表为 60.04、61.62、63.23、65.15。§7 的 dropout 曲线并不单调，量化弱分支也没有普遍增强；任务独立选参和生成长度变化不能替代同预算比较。没有可供该项采用的同硬件批量墙钟或显存对照，保单分支或独立弱模型复验，本日仅报告。

### [Tokenization Counts v1](https://arxiv.org/html/2402.14903v1)

N59。§2–5/Figs. 4–6、9–11：多数对照用 GPT-3.5-turbo-0301，输入为配对的 7–9 位加数（通常 90 题）、greedy、1–8 shots；从右端加三位分隔符保持数值不变，却改变 text API 实际切分。8-shot 左/右对齐为 75.6%/97.8%，其他分隔符与额外思考 token 对照不支持把全部差额归给逗号语义或 token 预算；只改输出格式不足以复现重述后再作答的改善。长度不匹配切片错答集中在第四位，但作者未识别模型内部加法算法。测到的是特定模型和题型的输入对齐敏感性，不是替换词表或直接注入 token；验证其他位长、任务与快照仍费配对测试，仅报告。

### [ChunkAttention v1](https://arxiv.org/html/2402.15220v1)

N206。§3/Fig. 2：树用相同起始前缀共享物理 KV；chunk-first 批读共享页但为每个 query 生成独立 softmax max/归一量/value partial，sequence-first 合并并继续私有块。§4.1/Table 3 的 PagedAttn* 已共享物理块、却不按树两阶段调度，能分离硬件命中带来的收益，仍不是完整线上因子实验。§4.2/Fig. 5 在 A100 80GB、CUDA 11.8、Open Llama2-7B FP16、Poisson 到达、最大 decode batch 32 下，1024/2048 共享前缀时，在请求平均端到端耗时除以输出 token 数低于 40 ms/token 的线下，RPS 对照为 2.9/1.8、2.3/1.0；作者另报 Table 4 的受控输入/输出长度（如 1024/512）。不是 P99、通用 SLO 或其他后端保速。树、partial 写读和合并都计费。Ch47 已明确物理少存和跨 query 少读不同，query 依赖统计仍须独立；低复用或同一共享身份不成立时，保原分页 kernel。

### [CliqueParcel v1](https://arxiv.org/pdf/2402.14833v1)

N6。v1 HTML 错返 ACM 模板；以同版 PDF §3–4/Tables 2–4 为原件。它按概念、相似度、长度或随机将问题串进同一次生成，再拆回复，不是 GPU 多序列 batch。用输入和输出长度调整时间比，另将合并输出到独立输出的距离与对 gold 的答题结果分开。Table 3 的 ANLI/GPT-4 有调整后比值低于 1 的组合；不能用选中的最快点掩盖相似度损失。Table 2 仅局部长度控制，不能证明普遍线性时间模型；服务硬件、精度、底层 batch、并发和 SLO 为 Not Disclosed。另计分组/拆分与失败重试；不据此批准跨用户拼接，保独立调用和真实请求级回归。

### [DyVal 2 v1](https://arxiv.org/html/2402.14865v1)

N32。§3–5/Table 2、Figs. 4–5 对语义重述、选项重排、增信息或改推理复杂度分别设变换；GPT-4-Turbo 分别扮演生成和检查者，多数模型/集合在变题后准确率下降，但 ARC-C 单独洗牌对某些模型反而有益。相对原 DyVal 的动态造题，本版可比较同源变换及类别；两个角色共享模型，且增难与知识需求本来可能改变 gold 或难度。三次评价不等独立验证等价性，也不能从掉点反推训练污染比例。须保存原题、变换、判官、外部答案核查及两套题逐题差；Ch66 已区分测得的变体行为和训练暴露证据。

### [Optimizing Language Models for Human Preferences Is a Causal Inference Problem v1](https://arxiv.org/html/2402.14979v1)

N89。§3–4/App. A 把观测相关值与指定人口的随机分配结果分开；随机分配、无干扰与目标生成分布落在已覆盖的支持内是识别条件。直接加权不能填补未观测支持，双稳健形式用 outcome model 加校正；两项估计都失配时不保证无偏，也不保证有限样本方差变小。§6/Figs. 1–2 的既成对照使用 GPT-4 作偏好 judge，人审抽样只校准文本对判定；一个切片 DR 未优于直接加权，不能把代理胜率当真实人群因果效果。随机数据、权重诊断及独立结果测量另计；仅保留估计与审计边界，不采用面向人的干预流程或优化配方。

### [Divide-or-Conquer? v1](https://arxiv.org/html/2402.15000v1)

N99。§§2–5/Tables 1、3–4：GPT-3.5-Turbo-0615 产子题与解答示范，Vicuna-13B 分别学分解和解答；用 gold 筛分解是单列分支。GSM8K 的 EM 与 DROP 的 F1 不合并，固定另一个接口换部件时，分解蒸馏较能迁移，但解答蒸馏跨任务有明显反退。§4 报价以假设的模型大小比例折算 Vicuna token 费，不是实测部署成本，两阶段调用仍串行。保原解答器，按任务单测子题偏移和结果；不可从减少分解单价推出更低尾延时。

### [Interpreting Context Look-ups v1](https://arxiv.org/html/2402.15055v1)

N125。§§3–5.6/Fig. 6：选能强写向特定完整词的 MLP neuron，按头输出对其 preactivation 的贡献筛选，把 GPT-4 文字解释用于未见 prompt 判别，再针对 active/inactive prompt 零消融对应头。GPT-2 三个规模的 active 组目标 token 概率下降更大，绝对变化小；随机神经元与说明迁移也有反侧。这个干预支持局部头参与预测，不证明 neuron 是唯一中介或 GPT-4 解说还原了算法。要另付可比样本、干预和行为复验；Ch66 已区分解释预测与干预效度。

### [Spatially-Aware Transformer Memory v1](https://arxiv.org/html/2402.15160v1)

N174。§2/Fig. 2 把 location embedding、分地点写入/分层读取和 AMA 策略选择分开；后者从预设集合按任务选择，不是学成任意驱逐器。§3.1/Fig. 4(b) 在 Room Ballet、200K 训练步、chunk 32，比较 flat FIFO、时间分块与地点分块；房间变多时，地点组在该任务中更稳。Fig. 4(c) 的 576 步/288 帧容量对照给定任务与地点，任务按预置策略构造，无法分出任意新策略或现实定位的收益。§5 仍依赖空间标注；真实重访、地点身份漂移、全记忆成本和动作效果另验。本版只支持该模拟读写组织的局部结果。

### [HiZOO v1](https://arxiv.org/html/2402.15173v1)

N184。§3/Alg. 1 保存同参数维数的对角曲率近似并以 EMA 平滑，默认单方向额外一次未扰动前向；与 MeZO 的 2 次相比为每步 3 次，非无状态，也未估计完整 Hessian。§5/Tables 2–3 与 App. F 的 OPT、RoBERTa、常用分类/生成目标表明可少迭代但有持久显存代价；§5.4 的 RoBERTa 运行费结论用该设置的步数和每步时间关系，不作通用达标时间上界；部分 RTE 设置的最终得分并不高于 MeZO。调优、精度、总训练查询和同质量墙钟应分报。Ch28 已写方向尺度可换持久状态、前向数可与墙钟相逆，不另增算法条目。

### [GPTVQ v1](https://arxiv.org/html/2402.15319v1)

N252。§§2–4/Alg. 1/Table 2：在 GPTQ 的相关误差传播下逐向量选择码本索引，异质向量维度、码本训练和组大小共同决定 rate/distortion，按实际 BPV（含码本开销）比较 WikiText2 PPL 和六任务均值，不把更大维度当免费。§4.2/Table 3 的 Snapdragon 台架只测权重搬运/解码；例如 2D 2.25 BPV 的一个配置相对 INT4 约 0.56× 占用、0.96× 解码搬运时延；另一组同 BPV 可到 0.87×，码本和布局不可省略。原文另一个 Llama-v2-7B 生成实验用 **1D** VQ 内核，不可拿它给 2D 数据签端到端收益。SoC 型号与请求 SLO 为 Not Disclosed。Ch49 已分验码本、布局、内核和 serving，本次不加设备阈值。

### [Explorations of Self-Repair v1](https://arxiv.org/html/2402.15390v1)

N280。§2/Figs. 1–3 将对正确下一词的直接 logit 贡献与实际替换后的 logit 差分开；以 Pythia-1B 为例遍历 The Pile 约百万 token，但跨头摘要常取每头 direct effect 最强的 2%，均值补偿不代表逐 token 完整恢复。§3/Figs. 4–6/App. B 固定下游组件并允许末端 LayerNorm 尺度变化，也能得到部分恢复；Figure 5 是 Pythia-160M 末层并行 Attention 的对照。作者将比例截到 0–100% 才得到约 30% 的方向性统计，不采为常数。§4/Fig. 8 另外观察所选模型/头下少数末层神经元减少反向抵消；未证明全部自修复由稀疏神经元完成。Ch17 已仅补“沿用原/重算末端归一化尺度”的诊断对照，不外推至所有 Norm、任务成功或剪枝。非作者已读回新增段及两侧，确认与原例和回归要求衔接；见[独立写后回执](../_sources/daily-20240227/DISCOVERY.md#第二批作者确版与-books-交接)。

### [In-Context Learning of a Linear Transformer Block v1](https://arxiv.org/html/2402.14951v1)

C340。§3 Assumption 3.1、§§4–5 Theorems 4.1、5.2–5.3：在指定线性任务分布和平均平方损失下，非零共享参数会带来纯 LSA 相对 LTB 的近似差；带可学初始化的一步预条件 GD 能达到 LTB 的最优风险。不是任意参数下模型执行完全同一算法，信号为零时不能沿用正差距。一个 6 层、4 头 GPT-2 小配置在相同合成回归上做有/无 MLP 对照，不是自然语言 ICL 或改变真实服务模型结构的验收。训练与在线适应验证各自计费，仅报受限模型类的区别。

### [llama.cpp #5691](https://github.com/ggml-org/llama.cpp/pull/5691#event-11913770246)

[确版 `bf08e006`](https://github.com/ggml-org/llama.cpp/commit/bf08e00643fd529f748f0a858fd79f3061e3fa18) 将 pending K shift 与 defrag 分别建图；`llama_kv_cache_update_internal` 先应用位置相关的 K 变换，再整理物理槽，decode 构建主图前消费更新，另可显式调用。CPU 逐层拷贝备选未启用，不能据它估开销。PR 有 Gemma 输出回归报告；同窗 [`269de86b`](https://github.com/ggml-org/llama.cpp/commit/269de86ba073b5dc9ce687c11a3bc4d7d873b962) 将该模型的 RoPE 分型从 NORM 换成 NEOX。处理未应用的逻辑位置与搬运布局是两个成本，不减已配物理容量，也不表示能够在不同 causal 条件下重用 KV；没有同流量的同步、碎片收益或端到端对照。Ch45 的旋转恒等式与 Ch47 的物理碎片论证已分担该边界，保已有已验执行路线。

### [llama.cpp #5639](https://github.com/ggml-org/llama.cpp/pull/5639#event-11921955625)

[确版 `e849078c`](https://github.com/ggml-org/llama.cpp/commit/e849078c6e09e72fdd2c95ba61f5fba9a7b2d9ef) 中 SYCL FP32 softmax 消费 mask、位置与 head bias；旧 ALiBi fallback 的删除只覆盖 SYCL，Vulkan/Kompute 的代码还保回退。独立分开调度路径存在、数值正确、真实硬件净收益；作者本次只核接口、消费方与回退 diff，不从 PR 通过推断逐形状等价或净速。属于既有 ALiBi 的后端支持，不写 Books。

### [llama.cpp #5711](https://github.com/ggml-org/llama.cpp/pull/5711#event-11913611318)

[确版 `abbabc5e`](https://github.com/ggml-org/llama.cpp/commit/abbabc5e51d0d4656b438aec10b7fae9479ef37d) 对 IQ3_S 的 NEON 查表加架构兼容 wrapper，并解除 Android 示例/CI 对 armeabi-v7a 的排除；变更的是已有量化数据的消费者，不是权重码本或码位。本版注释标出部分 wrapper 未测试，不以加入构建矩阵签实机结果；按 ABI 各验构建、数值和性能，不把配置同步写成跨 ABI 通用保证。纠错信号按深入处理，仅报告该版本事实。

### [llama.cpp #5714](https://github.com/ggml-org/llama.cpp/pull/5714#event-11913612794)

[确版 `f7625019`](https://github.com/ggml-org/llama.cpp/commit/f7625019c51ca437a5840576d92362cfa710e4a2) 修正服务端系统输入的批边界正确性。只取版本、受影响边界和防御性复验要求；不记故障触发方式，不运行复现，也不外推为所有调度、输入或部署已有保护。维护端仍须按已有服务测试做合法边界与回归，只报已合入的修复。

### [TReC v1](https://arxiv.org/html/2402.14843v1)

N13。Pitfalls 的 Fig. 1 用有/无自条件的同模型增量发现，训练继续时首轮预测可变好而第二轮增益回落；总 loss 改善不证明 refinement 有效。Methods 用两路候选的 BLEU 差监督这次 refinement，并分开用时变噪声尺度处理训练/采样偏移。Table 2 在 QQP 核去掉奖励、换固定尺度及重排数量；Fig. 3 在 Quasar 给三种 seed 的趋势而非全任务保证。原训练 4 V100、2000 步噪声日程，采样 20 步，候选数和重排仍另计，不能由 BLEU 宣布同总计算提速。训练噪声和受测生成形态的局部选择仅报告，保原采样或独立预算对照。

### [GenCeption v1](https://arxiv.org/html/2402.14973v1)

N85。§2–3/Fig. 2/Table 2 用同一图像种子交替描述、重生成，再用图像编码器的相似度度量语义漂移。MME 样本的视觉、文本两组须分报；作者在少数模型上报告与 HallusionBench 同向、与本样本 MME 聚合却可反向。分数同时消费图像生成器、视觉编码器与轮数；重生成遗漏文字或添加风格不一定是描述模型幻觉，也不是无标注真值。每轮多次调用和独立人工/任务校准计费，仅保联合管线的漂移诊断。

### [CLoVe v1](https://arxiv.org/html/2402.15021v1)

N112。§3 与 §4.3/Tables 4–5、Fig. 3 从 CLIP ViT-B/32 起步，分别比较重写图文标注、语义困难负例和把同源微调权重与初始权重插值。ARO/SugarCrepe 的组合读数和 ImageNet、一般检索不应混报；部分 LAION 文本中名义负例没有可见的对应，且困难负例增加每步负载，作者为此另给半 batch 对照。0.6 的插值是本配置选参，不签新域留存或数据因果最优；须另验数据和训练费用及双路指标。

### [When in Doubt, Think Slow v1](https://arxiv.org/html/2402.15283v1)

N238。§3–4/Fig. 3 固定 DreamerV3 权重，用想象后续状态定义的目标迭代修正当前 latent，不是重新训练或改成动作搜索。同一 DMLab 2 600K 预训练点、100 episode 下，horizon 1 对当前重构的改变更强，horizon 8 对轨迹累积改变更强；回报不随重构单调，作者归为全可观测对照的 Atari 也不支持统一加长。每次额外 rollout、梯度和调参计费，论文不签在线延迟或真实控制安全。Ch25 已把局部修正与随 horizon 变化的实际未来/任务验收分开。

### [Echo Embeddings v1](https://arxiv.org/html/2402.15449v1)

N312。§3/Figs. 2–3 对同前缀、后缀有区别的合成对加入末 token 噪声；末位池化虽理论可见全句，在该干预不稳定。保留 causal mask，第二遍的早 token 已能读取第一遍的后半。§§4–5/Tables 1–2 给 Mistral-7B 等的 MTEB 及同训练下末位池化对照；零样本与微调收益不同，也不等检索每个子任务都升。重复产生更长输入，消融不等端到端等计算比较。受长度预算、吞吐或域漂移限制时保普通池化或独立双向 encoder。

### [AgentOhana v1](https://arxiv.org/html/2402.15506v1)

N333。仅采用 §2.2–2.4 的离线轨迹标准、数据源比例与进程随机种子的职责，以及 §3 的汇总对照。轨迹里的角色/观测不是线上权限，抽样随机性不保证 rank 缓冲独立、精确去重或回放一致。作者在 8 H100 上用四位 QLoRA 微调 Mixtral，平均约三遍；Tables 2–4 的 WebShop PlanAct、HotpotQA 等配置有反侧，模型分数未单独对比相同训练数据下不同 loader。清洗、过滤与混合应独立复核，不采用在线执行流程或从榜单反推加载器因果。

### [Energy-efficiency Limits on Training AI Systems using Learning-in-Memory v1](https://arxiv.org/html/2402.14878v1)

N42。§3 Eq. 10/16、Figs. 6/8–10 把驱动参数写入的外部能差、完成后防止状态翻转的能垒和有限时间下有效更新率分开；更快拉高留存能垒也可令更新率更早衰减。模型针对不可逆、不回收耗散能的特定物理存储，假定预知 NTK 与物理能量函数的对应。§4 的曲线是选择给定 schedule 后的数值投影，不能与 Fig. 10 引述的整机数据直接作实测倍数，不采脑尺度外推。映射、读写与控制、互连、误差和达到同质量的墙钟均未从下界得到，保传统系统作为实际能耗基线。

### [Towards Few-Shot Adaptation of Foundation Models via Multitask Finetuning v1](https://arxiv.org/html/2402.15017v1)

N108。§3 的辅助任务覆盖与相对目标的 consistency 分别约束迁移，理论用按类别抽取的任务与受限的表示/读出假设；实际选择器用嵌入空间统计近似，不是直接观测理论量。§4/Table 1 对比直接适配及多任务迁移，App. F.4.1–2 查相同样本复杂度下的一致性；App. F/Table 11 的 CLIP Flower 一格，去掉 consistency 的 81.03 反高于完整方案 80.28，不能由总体趋势认定所有任务必升。目标信息、预估任务统计和额外微调均付费，不外推为默认选任务策略。

### [Probabilistically-sound beam search with masked language models v1](https://arxiv.org/html/2402.15020v1)

N111。仅普通文本：§3–4 的概率解释要求正且相容的全条件分布；既有 MLM 不必满足，加入相对共同 pivot 的比分校正也不自动恢复真实联合分布。对同一次前向已有类别分数作校正无需额外前向，但多次遮罩、beam 和顺序仍付费。§6.1/Tables 1–3 中 BERT-base 在 Brown/SNLI/XSUM、2–5 token 文本补全可改善 top-k，BERTScore 差别小，RoBERTa 有标准 beam 获胜反侧。保固定模型下校准与原 beam，不能授任意模型精确联合分数或加速。

### [KIEval v1](https://arxiv.org/html/2402.15043v1)

N119。§§3–4/Tables 2–4 在初题之后围绕同一知识追问，静态正确率与交互表现分报；GPT-4-1106-preview 同时扮演 interactor 和 evaluator，各数据集选 200 样本、至多 5 轮。Table 4 中 MT-Bench 由 3.96 升至 5.75，同时 KIEval 由 62.60 降至 57.46；预训练暴露与 SFT 暴露的检出规律也不同。固定 seed 或同一 judge 不提供独立真值，不可据掉分反演未知训练暴露。保原题、受控追问和独立参考，Ch66 已分开行为诊断、已知训练污染与运行时泄漏。

### [On the Multi-turn Instruction Following for Conversational Web Agents v1](https://arxiv.org/html/2402.15057v1)

N126。§3 正文报 720 段会话和 3,525 个指令/动作序列配对；Table 1 按划分报 2,896、191、218、216 turn，合计 3,521。两个数量按原口径分别报告，不假定等同或补齐差额。外层用户历史和轮内环境历史分开。对照取 [Tables 2–3](https://arxiv.org/html/2402.15057v1#S4.T2)，分别报元素级、步级、整轮级；逐步对不保证整轮保真，标注切分和历史压缩也改变可见信息。只采用离线记录、标注和评估，不采用自动执行方法。

### [LoCoMT v1](https://arxiv.org/html/2402.15096v1)

N141。§2 按头在初始化时固化单模态、成对融合或全范围视图，缩小部分 QK/AV 消费的形状，保证取决于视图频率与序列长度，不承诺端到端。§3/Tables 1–2 仅取 AudioSet 普通音视频的 mAP 与矩阵乘 GFLOPs 对照；压缩不同融合层可损跨模态信号，未披露同 shape 的实际硬件时延、batch 或 SLO。保全融合或较宽视图回退，医疗域不采。

### [Machine Unlearning of Pre-trained Large Language Models v1](https://arxiv.org/html/2402.15159v1)

N173。仅防御性审计。§4.2–4.5/Tables 1–3 将目标集、保留集、独立未见近似语料与下游任务分开；Yi-6B 的 arXiv 子集及其他受限对照显示，更接近“忘记”侧读数可伴保留质量下降。作者的 approximate retraining 以已知未见集代理反事实，不是原预算、原数据减去目标后的匹配全量重训；调到相近 PPL 不证明等价、完全擦除或端到端省费倍率。保原 checkpoint、明确近似状态与可行时的匹配重训审计；Ch27 已承载这条限制。不含检测规避或实验操作。

### [Transformers are Expressive, But Are They Expressive Enough for Regression? v1](https://arxiv.org/html/2402.15478v1)

N322。对读 [Yun 等原定理](https://arxiv.org/abs/1912.10077)与本稿 §3.3/§4/Theorem 4.1、App. A：前者是紧域上可随误差预算选择模型的存在结果（无位置编码时限定置换等变，有位置编码另有定理）。本稿先指定分段常数的构造和误差度量，再引用该构造的深度量级；构造成本不是对所有近似器的最小深度下界，也未给所有浮点精度的排除定理。§5/Figs. 3、7 的固定训练、有限层宽及合成数据实验对比连续回归和量化分类，目标与误差口径随任务变，不能把实际拟合失败当存在性反例。Ch17 已区分形式能力与实现的工作空间、精度、优化条件；只保留该诊断，不增书稿。

### [Skip-Tuning v1](https://arxiv.org/html/2402.15170v1)

N181。§3–5/Tables 2、4–5、8 在已有 EDM 的 U-Net 内缩放 skip，权重文件不变却改变 denoiser 输出，不是原向量场换更准的积分器。ImageNet 64 的调用预算对照支持本实验的 FID 改善；Table 8 像素 score-matching 由 0.5238 升至 0.5253，特征误差却改善。NFE 只计模型调用，不含超参数搜索、特征评价和墙钟；跨架构到无同类 skip 的 DiT 未证。保原 denoiser 和任务自己的质量/成本基线，不宣称打破任意扩散系统的理论极限。

### [Attention-Guided Masked Autoencoders v1](https://arxiv.org/html/2402.15172v1)

N183。§3/Fig. 2 将冻结的对象发现图只用作 masked patch 的重构权重，普通随机 mask 不变。§4 在 ImageNet-1K 报 linear probe、k-NN 与背景替换测试，§5/Tables 9–11 在 ImageNet-100 另拆生成图的来源、改 mask 与改 loss 的选择；二者作用不能互换。报告训练循环开销低于 1% 不含提前生成注意力图的一次性成本，代理错置也会压低有用背景的权重。只保受测监督权重分支，旧 MAE 仍是对照。

### [Entropy-Regularized Control for Diffusion Fine-Tuning v1](https://arxiv.org/html/2402.15194v1#S8.SS3)

N195。仅普通图像：§8.3/Fig. 3 与 App. F.2/Table 8 在 Stable Diffusion v1.5、4 A100 下分验审美奖励和 KL。No KL、本文方法、PPO+KL 的奖励/KL 分别为 8.80/6.03、8.62/0.34、5.98/0.03；最高报告奖励和最小 KL 不由同一策略得到。Fig. 3 横轴是奖励查询数，不是同全训练预算或硬件跑时。数值 KL 和美学代理不证明独立人评、多样性或任一绝对最优；保原模型和外部评价。

### [MemoryPrompt v1](https://arxiv.org/html/2402.15268v1)

N229。§3/Alg. 1 冻结自回归 LM，用分段末 token 的状态更新外置 MLP/LSTM，产出后段的连续记忆前缀；训练仍需穿过冻结 LM。事实更新以 [Table 2](https://arxiv.org/html/2402.15268v1#S5.T2) 为准（邻近段落误引 Table 3）：OPT-125M + MemoryPrompt 在 long nd 为 92.14%，long md 为 25.83%，是同一模型跨事实负载的反侧，不是相对所有 full-context 基线都退。Table 3 是 MSC 会话及 WikiText-103 PPL/TREx 的独立人口，不能与事实更新合并。额外循环、前缀与 BPTT 付费；Ch22 已区分固定容量摘要与可精确回读的历史。

### [CLIP-Guided Decoding v1](https://arxiv.org/html/2402.15300v1)

N245。§§3–5 用句子候选与图像的 CLIPScore 配合 LM 自身似然；与同 TopK 设置、greedy 等对照，RTX 3090 上取三次运行平均。COCO/NoCaps 的 CHAIR、CIDEr/SPICE 以及 MM-Vet Fig. 4 必须分报：空间关系切片反退，域外回复也较短。候选采样、视觉评分、拒选和回退都付费，硬件台架不替同请求分布的尾延迟 SLO。保普通解码及独立 grounding 验收，不把降低物体幻觉推广到完整图文事实。

### [Mudjacking v1](https://arxiv.org/html/2402.14977v1#S5)

N87。仅防御者视角：§5 Tables 1–2 对受控修补前后的视觉骨干和语言骨干分别报告下游分类与干净效用。下游是接在骨干上的受控分类器，不是生产系统或完整生成服务；所测修补后可同时保住部分正常任务表现并压低受测风险读数，不意味着每个下游或将来适配兼容。模型/头的版本与良性评价应逐项保留，受控复验和替换均付费；不具备相应证据时保可信未受影响的骨干与隔离。Ch72 已分开防御效果、良性回归与可发布范围。不采用觅触发、规避或攻击操作。

### [ProTIP v1](https://arxiv.org/html/2402.15429v1#S4)

N300。§3.3–3.4 / Theorem 3.1 分两层：先把普通图像输出的两次采样读成预定代理下的判定，再对声明的独立随机人口作可随合法停止点使用的置信下界。下界的输入是该判定，不能消除内层错分、CLIP 代理误差或依赖；不拒绝差异也不等分布相同。§4 Table 2 汇总 36 个 prompt 的阶段停止比例，显示受测 SD 版本的部分判断可提前停止，不是最坏情况保护、现场速度或真实风险率。全样本生成、判定复核和未决回退仍计费；Ch66 已限定一份统计保证的采样、停止和发布资格。

### [What's in a Name? v1](https://arxiv.org/html/2402.14875v1#S4)

N40。§3 与 Figs. 2–4 固定场景后变换受感知的名字线索，比较低背景、较详细的定性背景与决策相关数值信息。42 个模板、40 个名字，各组合重复 100 次是对回答随机性的观测，不是 100 位独立个体；解析和聚合口径另计。购置场景中数值锚减弱差异，房屋切片仅增定性背景却可放大差异或改变方向。名字不是身份标签，模型报价不是人类决策或社会效应。Ch66 已要求保成对输入、分项行为和真实人口边界。

### [Unintended Impacts of LLM Alignment on Global Representation v1](https://arxiv.org/html/2402.15018v1#S4)

N109。§3–5/Figs. 3–4 以 Llama 2 和 Mistral 系列可取得的 base、SFT 与偏好训练阶段为比较单位；MD3 方言意图预测在部分同家族阶段均提高，美国英语改善更多，绝对表现与差距不等。多语的 Belebele 阅读与 TyDiQA 取答案也须分看：Zephyr 在后一测量六个语言显著下降，不支持各语言与任务共同改善。系列间数据、checkpoint、评价口径并未因配对而配平，不能将差值全归给 DPO 或 RLHF；保分项与阶段对照，报告有限发布评估边界。

### [Exploring Memorization in Fine-tuned Language Models v2](https://arxiv.org/html/2310.06714v2#S5)

R491。与[原 v1](https://arxiv.org/html/2310.06714v1)的任务间观察对读。新增 §5/Fig. 3 中，普通 Multi-News 摘要的评估读数随受测规模增长，而情感分类等任务读数保持较低且未同升；只采用这个任务内的聚合反侧。产出形式、checkpoint 与估计目标不同，任务效用和记忆读数也不同，不能用参数规模签泄露风险或模型通用规模律。另验实际任务人口和良性效用；不纳数据提取方法、示例或医疗域。

### [AMBER v2](https://arxiv.org/html/2311.07397v2#S4.SS4)

R512。与[原 v1](https://arxiv.org/html/2311.07397v1)对读，新增 §4.4 Figs. 4–5：所选四个生成模型的对象错误有位置差异；对同一已生成描述逐段截断，保留更多回答内容时 Hal（含幻觉回答比例）与 Cover（已标注对象覆盖）可同时上升。后一对照不等重跑短回答策略，也不证明中后段天然不可信；模型选择、长度归一和对象标签影响分母。只保覆盖与错误要并报的反侧，不把变动的模型表值与旧版混用。

### [Robust Agents Learn Causal World Models v2](https://arxiv.org/html/2402.10877v2#Thmtheorem3)

R578。对照 [v1 Theorem 3](https://arxiv.org/html/2402.10877v1#Thmtheorem3) 和 v2 同定理：v2 在定理正文给目标函数父变量加 `Pa_U ⊆ C`，指其输入须落在模型已描述的环境变量中。v1 App. E 已限定对图兼容且只涉及图内变量的情形；这是将原适用域写清，不是新机制或新实验，更不改变 Theorem 2 的有界遗憾前提。在同适用域内，近似条件分布还要满足定理的小误差条件；域外目标不能由原模型推出策略保证。Ch25 已区分原任务的状态支持、换 reward 后所需信息与独立环境验收。不展开诱导或操控。

## 5. 缺口与下一步

**本窗终态保留项**：见[来源最终停点与逐项重开条件](../_sources/daily-20240227/DISCOVERY.md#来源最终停点)。Google 普通论文库缺同期逐日字段，FroFA 缺同窗可读早稿，TMLR 偏好估计缺可定日且有实际改动的正文；ChatGLM3 CPU dtype 只有 SHA 和提交时间，缺对应公开落位。其他机构有限历史入口和混元暂停均保持原口径。这些限制不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

[首批独立确版与 Books 复核](../_sources/daily-20240227/INDEPENDENT_EVIDENCE_A.md)已通过：包括原榜三个栏目、N16/N33/N60/N61/N95/N281 六项及代表排除 N23/N104，另复算 llama.cpp 14/25 主线身份。这个范围不包括具名主线 patch、余来源、余候选或日级验收。

主会话另独立校准第二批 14 个原榜完整题摘，并确版通过 R391 的新增分项及 R483 的选样重训证据；通过 R576/R554 的不另入判断。具体范围见[接力记录](../_sources/daily-20240227/DISCOVERY.md#后批独立准入与修订回执)。不代后批确版、Books 判断或日级验收。

非作者随后核对第二批其余 13 项的正文与关键原件，证据与不新增书稿的 Books 处置通过；N280 独立写后通过。另核对四个 llama.cpp 确版 patch 与有限采用范围，通过静态证据判断，不含运行或复现。见[逐项范围](../_sources/daily-20240227/DISCOVERY.md#第二批作者确版与-books-交接)。

第三批 19 项的确版证据和限定 Books 处置见[非作者分批回执](../_sources/daily-20240227/DISCOVERY.md#第三批独立确版回执)。按反馈修正 N126 与 N229 的分母、表号，以及 N195 的普通图像质量／代价比较。末批七项也已核正文：N87 仅保防御和干净效用对照；N300 的 36 个提示是受测停止比例，不是普遍安全保证；N40/N109 的重复观测与语言分项不作跨人群因果；R491/R512/R578 分别只取新任务内反侧、长度／覆盖与错误的双指标、定理适用域明示，未重报旧机制。

独立复算原榜范围，核 R487/R520/R584/R627 的邻版正文差额，确认不另入；N14 有同 tokenizer 与双模型付费限制，不作为新防御保证。其余明确排除抽检了范围外的一般调度、已有流程拼接和题库，未通读全部 629 条。FroFA 当日机构目录和后发正文不能互相代证；受限论坛不重试，没用主线提交时间代替 ChatGLM3 公开日。§5 按窗口隔离这些外部缺项。V3 结构与一致性校验、Git 空白检查通过，不代替语义复核。
