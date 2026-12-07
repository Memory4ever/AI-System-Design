# Daily Research — 2024-07-09

**规范：** V3
**窗口：** 2024-07-08 ～ 2024-07-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T00:47:59+08:00

## 1. 结论

- **训练吞吐与故障可恢复性不由同一布局指标决定。** Lazarus 把热门 expert 的副本数与故障后是否仍能覆盖全部 expert 的副本放置分开；比固定 expert parallel 组更灵活，但热点偏斜本身可能减小恢复空间。测试中的恢复多数时间花在通信超时与重建，不是搬运本地存活状态。
- **可用上下文和评测协议要拆开看。** SWiM 固定文档集合后移动答案文档，用固定位置的重复推理对照重排投票；Google DeepMind 的弱评审试验则表明，是否看得到原证据决定 debate 能否稳定胜过直接答题。两者都不是把多次调用或多一个评审角色当作保证。
- **两份重要推理修订收紧旧结论。** KVQuant v4 增加首 token 的高精度例外与校准、评估；Infinite-LLM v2 将实例内放不下、实例间借用容量、固定多实例与单大实例比较分别讲清，不能把同一个最大吞吐倍数当全负载、同 SLO 的结论。

宽榜的原始位置不是候选数。筛出的 31 个材料家族中，21 项标准审阅、10 项深入审阅（含 8 项重要修订、其中 1 项为纠错；另有 1 项因安全证据加深，见 §3–4）。Lazarus 写入 Ch36；首 token 的测量边界已有 Ch66 正文。另从 Seed 机构目录定点补入同窗 Seed-ASR，评估边界已有 Ch23 覆盖。报告经独立复核，外部历史目录缺口不支撑全量覆盖。

## 2. 来源覆盖

补查入口、查到的位置、暂缓范围和日期排除见 [DISCOVERY](../_sources/daily-20240709/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 RSS 1435 条；北京日边界 06-27 CriticGPT → 07-10，07-08 无 RSS 命中 | 已检查 | 无；仅指可见官方 RSS |
| SRC-ANTHROPIC | Research、Alignment Science 子流、07-05～07-11 官方域主题检索；定位 07-01 评估资助 | 受阻 | Research 完整 07-08 当日主线日期段未恢复，见 §5 |
| SRC-GOOGLE-AI | Google Research 7 月 Blog 读至 07-09；DeepMind 出版物目录＋主题检索，作者原稿 `2407.04622v1` 同 arXiv 合并 | 受阻 | 两机构研究出版物的 07-08 日期切片不足，见 §5 |
| SRC-META-AI | Meta AI Blog p9，06-20 → 07-23；作者站定点排除 07-02 Meta 3D Gen | 受阻 | Research 的 07-08 日期切片未恢复，见 §5 |
| SRC-QWEN | Qwen RSS 44 条，06-07 Qwen2 → 08-08 Qwen2-Math；同机构 Tongyi 声音家族定点与原稿合并 | 已检查 | 无；RSS 不等于整个阿里生态发布 |
| SRC-DEEPSEEK | 官方开发日志 06-28 → 07-24；当窗有作者论文 ESFT Replacement，见 §3 | 已检查 | 日期明确的开发日志及具名原件只覆盖所查主题 |
| SRC-MOONSHOT | Kimi 开放平台日志 07-01 → 07-10；组织工件定点无具名当窗新增 | 已检查 | 不把 API 日志范围外的活动当作技术发布 |
| SRC-TENCENT-HUNYUAN | 按暂停范围不查整源、跨入口不可分材料亦不纳入 | 不适用 | 本次暂停；不属于覆盖断言 |
| SRC-ZAI | Research、release notes、WAIC 回顾；CodeGeeX4 首发在 07-05，具名 demo 更新另辨 | 受阻 | 07-08 研究目录日期切片未恢复，见 §5 |
| SRC-BYTEDANCE-SEED | Paper/Blog 年档 US/CN 游标到 `has_more=false`、火山引擎有界补查；目录线索指向 [Seed-ASR 当窗原件](../_sources/daily-20240709/SEED_ASR_SUPPLEMENT.md) | 受阻 | API 返回数与宣称总数不一致，具名原件不代替历史目录闭合，见 §5 |
| SRC-BAIDU-ERNIE | 千帆产品日志 07-04 → 07-08 → 07-10，07-08 为 SDK 文档变更，不是模型机制；WAIC 回顾确认为 07-05 发布，PaSE 为早期文献再收录 | 受阻 | ERNIE 技术博客的 07-08 日期切片未恢复，见 §5 |
| SRC-XIAOMI-MIMO | 官方 MiMo 站和作者项目资料指向 2025 年首次推出 | 不适用 | 历史窗口尚无该来源 |
| SRC-MINIMAX | 中/英文 Blog、Agent Tech Blog、中文 News p9 终页，区分 WAIC 预告与迁入日期 | 受阻 | 当日技术档未恢复，见 §5 |
| SRC-ARXIV | 07-08 原 CS 公告档 630 New / 93 Cross / 415 Replacement；所列 12 分类按系统主题交集、标题释义补检与 ID 去重；日期与版本查精确原件 | 已检查 | 不宣称全学科召回；§5 单列证据补查 |
| SRC-OPENREVIEW | 不启动会场扫描。只按所需评审原件触发，指定单项继续暂停 | 未触发 | 不纳入停用材料 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Seed-ASR](https://arxiv.org/html/2407.04675v1) | 2024-07-08 | 语境文本与连续声学表示交同一模型，分测词错误与强语境词召回，不能以总体错误率代替语境验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#方向性压缩先声明谁依赖谁) |
| [HEMM](https://arxiv.org/html/2407.03418v1) | 2024-07-08 | 多模态榜单整体分看不到失败维度 → 拆技能和信息流 → 按真实能力切片验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：观测性切片，不采架构因果 |
| [Lateralization LoRA](https://arxiv.org/html/2407.03604v1) | 2024-07-08 | 交错生成共享 LoRA 干扰 → 以模态专用结构分别适配文字与视觉 patch → 专用参数与空间结构要分开对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：EMU2 和该训练集的适配结果 |
| [DSLR](https://arxiv.org/html/2407.03627v1) | 2024-07-08 | 固定 passage 携带噪声 → 句级重排后恢复叙事顺序 → RAG 设计同时核对证据保留和 token 预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只支持所测 QA 的后处理选择 |
| [MEHL-Soup](https://arxiv.org/html/2407.03641v1) | 2024-07-08 | 训练模型混合权重时全部模型同时驻留 → 合成模型配合分块坐标更新 → 把 mixture 优化峰值显存和成员总量解耦；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ViT 后处理对照，未证实同样节省于 LLM |
| [SWiM](https://arxiv.org/html/2407.03651v1) | 2024-07-08 | 标称窗口和 NIAH 不衡量业务使用 → 固定题与文档、分别移动位置和增加干扰 → 按位置和证据密度验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把单文档 QA 案例当普遍模型定律 |
| [Probabilistic Tokenization](https://arxiv.org/html/2407.03678v1) | 2024-07-08 | CoT 自一致可能只有文字近似变体 → 从同一字符串不同有效分词采样 → 评估时将输入表示方差与解码抽样分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不变更 tokenizer 训练与兼容语义 |
| [Q-Adapter](https://arxiv.org/html/2407.03856v1) | 2024-07-08 | 适配新偏好可能破坏旧目标 → 用 residual Q 与冻结策略合成 → 将多目标保留与单一新偏好优化分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论限定，实证单底模与代理评审 |
| [Timestep-Aware Correction for Quantized Diffusion Models](https://arxiv.org/html/2407.03917v1) | 2024-07-08 | 单步量化误差在扩散迭代传播 → 按时刻纠偏兼顾校准暴露 → 对比 FID 与真实 kernel 代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：非通用低精度推理时延或生成质量结论 |
| [Uncertainty-Guided Optimization on Large Language Model Search Trees](https://arxiv.org/html/2407.03951v1) | 2024-07-08 | beam 扩展只依局部排序 → 给未展开后续 token 分布建先验 → 需要分别比较似然、搜索开销和输出质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小范围似然搜索，非端到端替代 |
| [Benchmarking Complex Instruction-Following with Multiple Constraints Composition](https://arxiv.org/html/2407.03978v1) | 2024-07-08 | 多约束逐项等权隐藏依赖 → 规则辅助并按依赖聚合 → 测指令约束的组合语义，而不只看单项命中；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者与人工比较的量表协议 |
| [Offline Energy-Optimal LLM Serving: Workload-Based Energy Models for LLM Inference on Heterogeneous Systems](https://arxiv.org/html/2407.04014v1) | 2024-07-08 | 固定每调用成本忽略输入输出长度 → 离线条件下按形状归因能耗与运行时间并联合选模型 → 应为能耗/精度目标设独立路由；2 + 2 + 2 = 6 | 标准完成 | 仅报告：真实在线 SLO 与每请求质量均未验证 |
| [Orchestrating LLMs with Different Personalizations](https://arxiv.org/html/2407.04181v1) | 2024-07-08 | 不能读 expert 权重 → 逐 token 混合可取得的预测分布 → 以解码成本换免权重访问的偏好组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：黑盒是可读分布，不是只返回文本的任意 API |
| [T2IShield: Defending Against Backdoors on Text-to-Image Diffusion Models](https://arxiv.org/html/2407.04215v1) | 2024-07-08 | 不可信生成模型不能只查正常输出 → 利用模型可见的内部异常证据做检测 → 修复前后分别验异常抑制和良性质量；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限防御基准，非任何生产环境的安全保证 |
| [Corki: Enabling Real-time Embodied AI Robots via Algorithm-Architecture Co-Design](https://arxiv.org/html/2407.04292v1) | 2024-07-08 | 逐帧调用慢模型耦合控制频率 → 预测短轨迹并把高速控制下沉 → 验证闭环质量不能只看推理调用数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限具身平台和任务，不采倍数入书 |
| [MobileFlow: A Multimodal LLM For Mobile GUI Agent](https://arxiv.org/pdf/2407.04346v1) | 2024-07-08 | GUI 单步动作准确不能证明结束正确 → 单列 EDR 并做视觉/MoE 对照 → 整程、动作和终止分别验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：内部业务数据、训练配方及端到端运行条件不足 |
| [AriGraph: Learning Knowledge Graph World Models with Episodic Memory for LLM Agents](https://arxiv.org/html/2407.04363v1) | 2024-07-08 | 仅读全史或向量段落导致关联证据失联 → 连结原观察 episode 与派生图边 → 可对照检索后是否还需要取回特定事件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：文本游戏的状态投影示例，不视为环境状态或动力学 |
| [ARM: Efficient Guided Decoding with Autoregressive Reward Models](https://arxiv.org/html/2407.04615v1) | 2024-07-08 | 引导解码要逐候选评估 prefix → 复用前缀并一次输出各候选 reward → 变更引导器的 backbone 成本而不牺牲同任务对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不泛化为实际 serving 吞吐 |
| [Speculative Speech Recognition by Audio-Prefixed Low-Rank Adaptation of Language Models](https://arxiv.org/html/2407.04641v1) | 2024-07-08 | 只根据已识别文本预测尚未到达的语音 → 增加已听音频的 soft prefix → 单独评估预测覆盖与后续确认；2 + 1 + 2 = 5 | 标准完成 | 仅报告：没有实测流式确认策略和用户可见时延 |
| [On scalable oversight with weak LLMs judging strong LLMs](https://arxiv.org/html/2407.04622v1) | 2024-07-08 | 弱 judge 无法直接拿到证据 → 控制 debate、consultancy 与 direct QA 的信息条件 → 引入代理评审前按信息不对称检验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：推理时二选一实验，非训练中有效性或安全证明 |
| [Lazarus: Resilient and Elastic Training of Mixture-of-Experts Models with Adaptive Expert Placement](https://arxiv.org/html/2407.04656v1) | 2024-07-08 | 旧 EP 完整组同时约束吞吐与容错 → 分开优化副本数和故障后全 expert 覆盖的放置 → 资源缩减时可从幸存副本恢复而非必回盘；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#expert-parallel-从静态放置到动态-token--weight-spill) |
| [Rethinking Visual Prompting for Multimodal Large Language Models with External Knowledge](https://arxiv.org/html/2407.04681v1) | 2024-07-08 | 把 mask/OCR 线索变文字丢空间对应 → 将专用模型输出保留在图像局部位置并随视觉表示输入 → 将定位先验的通信方式作为对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：额外外部模型的受限对照 |
| [ANAH-v2: Scaling Analytical Hallucination Annotation of Large Language Models](https://arxiv.org/html/2407.04693v1) | 2024-07-08 | 新标注不是手工可靠性提升 → 比较逐轮训判分器与不渐进扩标 → 单查标签误差是否沿自训练放大；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ANAH 同家族评价，不能外推新域 |
| [Infinite-LLM: Efficient LLM Service for Long Context with DistAttention and Distributed KVCache (v2)](https://arxiv.org/html/2401.02669v2) | 2024-07-08 | 重要修订：重写跨实例分配条件与长短请求基线；不重复评分 | 深入完成 | 仅报告：版本专有借用目标与历史 workload，不重复写通用调度结构 |
| [KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization (v4)](https://arxiv.org/html/2401.18079v4) | 2024-07-08 | 重要修订：首 token 高精度例外及受影响校准；不重复评分 | 深入完成 | 仅报告：保留针对具体码表/模型的例外，不推广为所有 KV 量化规则 |
| ["My Answer is C": First-Token Probabilities Do Not Match Text Answers in Instruction-Tuned Language Models (v2)](https://arxiv.org/html/2402.14499v2) | 2024-07-08 | 重要修订：在 OpinionQA 之外新增 MMLU，直接检验错配对任务准确率的影响；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#合法完成输出合规与授权边界不能相互代签) |
| [Transformer-Lite: High-efficiency Deployment of Large Language Models on Mobile Phone GPUs (v3)](https://arxiv.org/pdf/2403.20041v3) | 2024-07-08 | 重要修订（纠错）：FP16 矩阵乘计算性能的单位由 FLOPS 改为 TFLOPS；不重复评分 | 深入完成 | 仅报告：纠正测量口径，不迁移手机工作点 |
| [Memory Sharing for Large Language Model based Agents v2](https://arxiv.org/html/2404.09982v2) | 2024-07-08 | 重要修订：明写从种子回答交互扩张共享库的冷启动环节和域内/跨域对照；不重复评分 | 深入完成 | 仅报告：同一个代理评分闭环下的局部证据，不将派生回答晋升为事实 |
| [EasyAnimate: A High-Performance Long Video Generation Method based on Transformer Architecture (v2)](https://arxiv.org/html/2405.18991v2) | 2024-07-08 | 重要修订：新增 image conditioning 的双流分工，明确视频片段的 codec 边界；不重复评分 | 深入完成 | 仅报告：结构描述已公开，未给足单变量实证 |
| [Evaluating Quality of Answers for Retrieval-Augmented Generation: A Strong LLM Is All You Need (v2)](https://arxiv.org/html/2406.18064v2) | 2024-07-08 | 重要修订：judge 替换为 Llama 3 8B，拒收阈值改变后的表现另列；不重复评分 | 深入完成 | 仅报告：内部领域数据与特定 rubric，不能推广成通用 judge 排序 |
| [Let the Expert Stick to His Last: Expert-Specialized Fine-Tuning for Sparse Architectural Large Language Models (v2)](https://arxiv.org/html/2407.01906v2) | 2024-07-08 | 重要修订：消融固定每 token 选中 expert 比例，区别于可训练 expert 规模；不重复评分 | 深入完成 | 仅报告：补清 Fig.7 专家粒度控制，不重复引入 ESFT 核心 |

## 4. 证据与知识整合

### [Seed-ASR](https://arxiv.org/html/2407.04675v1)

v1 §3.4–3.5 与表 1：同一模型消费声学与可选文本语境，训练先做语境适配，再优化词错误。作者多域集合中，普通 WER 奖励使总体错误从 2.02% 降为 1.98%，强语境子集的关键词召回却从 80.63% 降为 75.34%；关键词加权后分别为 1.94%、78.01%，再混入含语境样本为 1.94%、80.63%。作者统一标 WER，中文按字符错误计。§4 表 7 的有／无语境还换了解码策略，不能把差额单归于文本提示；表 9 也只支持这一语料、模型和训练组合。现有 Ch23 已要求分验总转录、偏置词、非偏词与声学支持，不从该历史结果签发实时或普遍准确性保证；不改书稿。归属的[原始公告组合和作者回放](../_sources/daily-20240709/SEED_ASR_SUPPLEMENT.md)只用于证实北京 07-08，不把随后机构目录的 07-10 当首发。

### [HEMM](https://arxiv.org/html/2407.03418v1)

§2–4、Tables 1–5、Fig. 4：用多模态交互类型、粒度、推理／外部知识和信息流做切片；闭源模型受到查询次数限制，主对照为同一随机子样本，文本结果主量表是 BARTScore，另有人类成对比较。跨多个独立设计的视觉语言模型，不是固定训练量/参数量的单因素实验。复用的是按能力切片的局部结果；纯应用或科学题材不纳入。

### [Lateralization LoRA](https://arxiv.org/html/2407.03604v1)

§4、§6–7 与 Tables 1–2：同 EMU2／LeafInstruct 上比较共享线性 LoRA、两套线性 LoRA 与图像 patch 的卷积分支，区分“分参数”的收益与“分空间结构”的收益。InterleavedBench 指标不等同真实图片质量；原文也观察到基础 EMU2 的感知质量劣势仍存在，不能从跨 API 比较归因到 adapter 结构。

### [DSLR](https://arxiv.org/html/2407.03627v1)

§3–5、Table 1–2、Fig. 3–4：在同一初检文档下句级重打分，再按局部顺序重建；BM25/密集检索与 MonoT5/RankT5 等对照分开，消融拆阈值、排序和重建。平均 token 减少与 QA 指标改变都在所测开放域 QA 和阈值内成立；若检索没召回真证据或句级阈值截断跨句依据，重建不能补回。没有把新增 reranker 计算、并发和 SLO 当作实测净节省。

### [MEHL-Soup](https://arxiv.org/html/2407.03641v1)

§3–4、Tables 1–2：用同一组 fine-tuned checkpoint 在 RTX 4090／256 GB RAM 对比，把梯度传给混合后模型一次、块内计算各权重系数所需梯度，避免常驻所有模型和其计算图。包含 ImageNet CLIP ViT-B/32 的 72 个成员与不同数量 ViT-L/14 测试；目标是后处理构造，不是训练吞吐，成员读取/迭代和数据验证仍需付费。不把视觉结果归为大模型多节点实测。

### [SWiM](https://arxiv.org/html/2407.03651v1)

§4.1–4.3、Figs. 3–5：同一模型的答案位置试验固定文档集；不同模型随各自窗口可用文档数改变。Cosmopedia 合成单证据 QA 上，位置重排后三次起可用嵌入 medoid 选原答案，超过固定位置且温度 0.7/1.4 的重复采样对照，但也可能冲淡最佳位置表现。拒绝无证据回答的过滤仅在知道答案已在上下文中才合理；额外多次 prefill 和生成必须计价。不是多文档推理、引文定位或线上延迟结果。

### [Probabilistic Tokenization](https://arxiv.org/html/2407.03678v1)

§2–3、Tables 2–3、§5：同一原字符串仍用原词表，以从 FineWeb 约 10B token 估计的 unigram 选不同合法分段。比较标准分词的 CoT＋自一致性和分词变化的多路径结果，覆盖五模型家族、四推理数据集；单例路径分类只说明可能改变中间步骤，不证明独立因果路径。需有域内概率估计，分段变化也可能改变 token 数、prefix cache 命中和单次成本；后两项没有 serving 实测。

### [Q-Adapter](https://arxiv.org/html/2407.03856v1)

§3–5、Tables 1–2、Figs. 2–3：在 soft RL 与原策略假设下学习新目标相对于旧策略的残差；用 Llama-3 8B 的 DSP／HH-RLHF 适配，对照 SFT、DPO、PPO，在一般任务能力与 GPT-4-turbo 的偏好判分间观察折中。表明冻结底模后可改变偏好，并不保证运行时底模的能力、对齐或所有旧奖励不变。旧奖励可识别性与代理评审误差限制外推。

### [Timestep-Aware Correction for Quantized Diffusion Models](https://arxiv.org/html/2407.03917v1)

§3–5、Tables 1–5：误差不是各去噪器互不影响；纠正到底是预测偏差还是累积输入分布差异要用分量消融。对照包括 DDIM CIFAR-10 100 步、LSUN 的不同 LDM 和步数、原 FID 口径；速度表仅像素空间 CIFAR-10，不能拿来给其他 scheduler、分辨率或 INT kernel 背书。

### [Uncertainty-Guided Optimization on Large Language Model Search Trees](https://arxiv.org/html/2407.03951v1)

§3.6、§5.1–5.2：对未展开节点用近似分布计算搜索收益，减少为取得相近或更高序列 likelihood 的节点扩展。GPT-2／Llama-2-7B 的生成例是 200 input tokens、20 predicted tokens，单 RTX 2080 Ti／A40；分布 iid 近似并不在远离高似然路径时保证成立。节点少不等同端到端快，更不等于人类或下游任务偏好的序列质量。

### [Benchmarking Complex Instruction-Following with Multiple Constraints Composition](https://arxiv.org/html/2407.03978v1)

§3–5、Tables 3–4：约束组合（如必须同时满足或只允许择一）定义聚合规则，能机械判定的交给规则，其他子题仍由 judge 决定。200 条指令和 5 个生成模型作人工 meta-eval、500 对回复作排序一致性，和直接全局打分对照。支持依赖定义和受限 rubric 的价值，不证明规则、自然语言判定或任意模型都可靠。

### [Offline Energy-Optimal LLM Serving: Workload-Based Energy Models for LLM Inference on Heterogeneous Systems](https://arxiv.org/html/2407.04014v1)

§§3–6、Fig. 3：节点有 8× A100 40GB、AMD EPYC；batch 32、禁跨试次 KV 重用，固定输出 32 扫 8～2048 输入，固定输入 32 扫 8～4096 输出；重复试次。500 条 Alpaca 和 Llama-2 7/13/70B 使用已知离线输入/输出与模型榜单精度代理，求加权能耗／精度选型。可采的是“已知长度和成本曲面下的离线模型路由”，不是 GPU/CPU 动态卸载或在线质量估计；输出长度未知、状态缓存、并发、队列及 SLO 会改变结论。

### [Orchestrating LLMs with Different Personalizations](https://arxiv.org/html/2407.04181v1)

§3、§4.3–4.7、Tables 2–5：轻量偏好控制器从描述和当前前缀输出 token 层 mixture 权重；与 prompt 和模型权重合并的偏好分数比较，也用 GPT-4 成对评价。外部 expert 必须返回可合并的预测，服务每 token 可能访问多个 expert，作者指出计算和内存随 expert 数增加。没有证实这是对碎片化生产 API 的低成本通用方案。

### [T2IShield: Defending Against Backdoors on Text-to-Image Diffusion Models](https://arxiv.org/html/2407.04215v1)

安全相关，深化只读防御条件与评价。§3.1 假定防御方能看到且有权改模型；§4.1–4.4、Tables 1–2 和 Appendix B 比较统计与学习型检测，以及改动后的良性输出质量，训练和测试各含 3000 份良性与 3000 份受控异常样本，分开样本与目标内容。不同评测分布的误报／漏报及不同编辑方法对良性画质的影响各异；抑制异常不代表正常生成没受损。作者的检测计时不是端到端图像生成、无权访问模型的在线防线或新分布下防护保证。不采用攻击构造和复现内容。

### [Corki: Enabling Real-time Embodied AI Robots via Algorithm-Architecture Co-Design](https://arxiv.org/html/2407.04292v1)

§§3–6：以 RoboFlamingo 为底，改每次预测单动作成近未来轨迹，把轨迹到较高频控制的段与模型以不同周期执行，并用硬件流水重叠通信。实验为 CALVIN 仿真、seen/unseen 情形及硬件原型分别考察成功率／计算时长，不能把少调用的倍数当作等倍控制效果。旧逐帧重规划在扰动大或轨迹预测不准时仍可合理；本文不提供部署安全包络证明。

### [MobileFlow: A Multimodal LLM For Mobile GUI Agent](https://arxiv.org/pdf/2407.04346v1)

PDF §4.1–4.4、Tables 2–5：Ant Group 的 GUI 域适配与 MoE/混合视觉编码对照支持本任务结果；EDR 把“到目标页却继续动作”从单步指标中分离。实验证据与私域业务集相连，公开 v1 训练段部分指标/超参仍是占位；内部比较不能证明单一视觉分支因果、生产隐私或通用可迁移性。这是停止判据指标，不是动作授权协议。

### [AriGraph: Learning Knowledge Graph World Models with Episodic Memory for LLM Agents](https://arxiv.org/html/2407.04363v1)

§3.1–3.2、Fig. 2 将观察文本保存在 episodic vertex，再连接从该观察提取的 triples；semantic graph 可更新，retrieval 将相关的图关系与较早观察重新组装到 prompt。§4.3、Figs. 4–5 对同类环境 full history、summary、RAG 与去 episode 的图比较：cooking 明显依赖早先任务指令，cleaning 反而被重复 episode 加噪。episode 关联支持溯源检索，但图中可错可旧的陈述并非 authoritative environment；没有学到 action-conditioned dynamics。

### [ARM: Efficient Guided Decoding with Autoregressive Reward Models](https://arxiv.org/html/2407.04615v1)

§§3–4、Figs. 2–4 和 Table 1：一个自回归奖励 backbone 可缓存 prefix 并用候选输出嵌入得到各后续 token 的 reward；不同于需要对 k 候选重复调用 backbone 的重排。蒸馏和仅用属性标签的表现随任务变化；受控结果仅 toxicity/fluency 与 sentiment，不能把不同 Perspective API 版本的值拼接。该表是 backbone 调用数，不是部署时延实测。

### [On scalable oversight with weak LLMs judging strong LLMs](https://arxiv.org/html/2407.04622v1)

§§3–4、Table 1、Fig. 2–4：assigned-role 比较弱模型 judge 的 direct QA、单 consultant 和双人 debate，同一问题下受限证据视野。原文在 extractive 信息不对称任务上 debate 高于 direct QA；闭卷或双方皆有信息的任务结果混合。改为可选答案的辩论仍少有错误说服于 consultancy，但更长轮次和代理优化不稳定改善。只采用无攻击流程的受限协议发现，不外推人类评审、训练时监督或强 adversary 的安全性。

### [Speculative Speech Recognition by Audio-Prefixed Low-Rank Adaptation of Language Models](https://arxiv.org/html/2407.04641v1)

§2、§3.2–3.5、Tables 1–3：100M 级 Conformer Transducer 给已到语音的初步转写，另一个 100M 级 decoder 结合音频 soft prefix、当前转写与低秩适配预测尚未到达的后缀；对照只用文本的预测与同 trainable setup 的无音频 prefix，LibriSpeech、多域表现并不完全相同。SOWER 和 oracle WER 是候选中有正确后缀的上界证据，v1 明确只测 speculator，而不是已确认的流式 ASR 输出、同分布验证或实际端到端时延。Cross 与主分类同一 v1，只计一次。

### [Lazarus: Resilient and Elastic Training of Mixture-of-Experts Models with Adaptive Expert Placement](https://arxiv.org/html/2407.04656v1)

§§4–5：用 expert 路由历史评估负载，热 expert 可有更多副本；同时对固定 slots 的 placement 评估故障组合下是否每一 logical expert 都留有副本。flexible dispatcher 改执行位置，恢复从存活 rank 收集权重／优化器状态；必须先中止并重建通信，在某个 expert 无存活副本时回退已提交的 checkpoint，不由存活 GPU 数承诺完整状态。并行完整组是执行约束，副本跨故障域是另一个目标。

§6.1–6.5：五主机共 10×RTX 3090、100Gb/s，GPU 当成独立故障节点；GPT-2 型 521M/1.3B/1.7B MoE、Wikitext-2、FP16、top-1、每 GPU batch 4、序列 1024，以既有 routing trace 模拟。80 分钟 AWS spot trace 缩至最多 10 节点；对同样支持恢复且采用同 checkpoint 周期的 DS(FT)，GPT-S/L 有效样本数为 1.2×/1.8×，并非 5.7× 的不同频率对照。故障重配 20–40 秒，NCCL 超时和重组占主；偏斜合成消融同时显示吞吐提升与恢复概率下降。结果不代表相同物理故障域、任意规模、长期收敛相同或固定 RTO。

Books：已在 [Ch36 动态 Token / Weight Spill 段](../../../../books/part-04-training-system/36-distributed-training.md#expert-parallel-从静态放置到动态-token--weight-spill) 紧邻唯一 home 与热点权重搬运的边界补充“放置影响故障后完整状态的可能性”，并保留 Ch35 的同一 step/phase 和回盘合同。未改 Ch35，不采用实验倍率作为通用结论。

### [Rethinking Visual Prompting for Multimodal Large Language Models with External Knowledge](https://arxiv.org/html/2407.04681v1)

§3–4、Tables 1–5：对比 OCR/分割信息作为文本和带位置的视觉提示，约束同 Mipha-3B 底模，区分 feature fusion 与 feature addition，另有 LLaVA-1.5 检查。视觉专家与融合本身带来额外质量/计算变量，VQA 切片差异不能推广到所有视觉任务；本日不采用 ScienceQA 子项或科学应用。

### [ANAH-v2: Scaling Analytical Hallucination Annotation of Large Language Models](https://arxiv.org/html/2407.04693v1)

§§3–4、Tables 2–5：不同 stage 的扩大标注与改进 InternLM2-7B annotator 耦合，通过非渐进／自一致性设置与保留 ANAH 测试集比较。F1/准确率是标签正确性一部分，ROUGE-L/BERTScore 是说明相似性，不代替事实正确或新任务校准。保留扩标协议的局部证据，不确认 7B 可一般替代更强评审。

### [Infinite-LLM: Efficient LLM Service for Long Context with DistAttention and Distributed KVCache (v2)](https://arxiv.org/html/2401.02669v2)

以 [v1](https://arxiv.org/html/2401.02669v1) §4/§6 为旧口径；DistAttention、rBlock、借贷不是 v2 首发。v2 §§5–7 明确谁可提供容量、借用多长及净收益。Fig. 10 的九档长度分布把两个不同对比分开：可装入分实例的短请求与同布局 vLLM-multi 比，较长请求与能装入它们的单大池 vLLM-single 比。作者在 32× A100 上用 LLaMA2 系列和泊松到达模拟负载，最大吞吐没有在统一固定 SLO 下比较，不能跨基线拼出一个倍率，且远端带宽与调度仍付费。请求可把 query 送到已持有 KV 的位置执行，不是只搬 KV、也不是 P/D 必须拆。

[Ch56 已有远端容量借用的架构分支](../../../../books/part-05-inference-system/56-inference-scheduling.md#多模型-serving-必须分离离线模板与在线分配)，本文保留 Infinite-LLM 的历史流程、门限和对照，不把 KunServe 的权重释放机制等同作者 debtor/creditor 模型。

### [KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization (v4)](https://arxiv.org/html/2401.18079v4)

[v3](https://arxiv.org/html/2401.18079v3) 已有 pre-RoPE、per-channel K 和 dense/sparse；不把它们归为本日。v4 §3.5 与 Appendix I 新增首 token 保持 FP16，训练后校准排除该首 token，再量化其余分量。Tab. 11 在 Wikitext-2 的多型号、多位宽对照中支持困惑度收益，2-bit 尤敏感；Appendix O LongBench 仅测延长至 32K 的 LLaMA-2 7B。内存估算的 10M 与长输入的可用精度／系统实测应分开，不能用 perplexity 或可装内存代替任务质量与绝对吞吐。

[Ch45 通用约束](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#quantization-objective-应对齐-attention-distortion) 已分开按位置精度、校准、实际字节和 packed kernel 验收；本次 v4 细节只报告，不用具体首位置例外替代那套合同。

### ["My Answer is C": First-Token Probabilities Do Not Match Text Answers in Instruction-Tuned Language Models (v2)](https://arxiv.org/html/2402.14499v2)

相对 [v1](https://arxiv.org/html/2402.14499v1) 已有 OpinionQA，v2 §4.1/Table 3 加入零样本 MMLU 的正确性对照，将选择偏好与任务正确分别核算，进一步展示错配与准确率差额。首 token 的选项概率、完整生成是否表态、人工或模型解析成所选项不是同一对象；拒答也不是另一项选择。[Ch66 具体段落](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#合法完成输出合规与授权边界不能相互代签) 已明确保原始输出、按首 token 读口与生成协议分开、先校正抽取器并保无有效答案状态。本次是已承载测量边界的额外可复查实例，不改书。

### [Transformer-Lite: High-efficiency Deployment of Large Language Models on Mobile Phone GPUs (v3)](https://arxiv.org/pdf/2403.20041v3)

[v2](https://arxiv.org/pdf/2403.20041v2) 对照 v3 PDF 第 11 页 “Performance gap relative to theoretical limits”：骁龙 8 Gen 3 的半精度矩阵乘内核 1.6 及 ArchProbe 5.6 两处的单位由 FLOPS 改为 TFLOPS，比较的是计算工作点与估计可达值。数值、二者比值与团队 Prefill/Decode 吞吐表不因此更新；FLOP 数/设备计算率/完整 token 吞吐不是同一测量。报告修正单位，既不反推峰值 FLOPs，也不把端侧能装入和稳定性能合并。

### [Memory Sharing for Large Language Model based Agents v2](https://arxiv.org/html/2404.09982v2)

[v1](https://arxiv.org/html/2404.09982v1) 已有 agent 生成的问答对和共享检索。v2 §3.3/§4 进一步给从少量种子回答反向构造问题、经其他 agents 回答并筛入库的 cold start 路径，对照不同 few-shot 记忆量和领域内／共享池。指标来自小范围开放生成任务，有同源题库／打分偏好与重复反馈的风险，不证明共享内容在新上下文仍对、可授权、无错误放大。不给未经验证的问答对事实状态。

### [EasyAnimate: A High-Performance Long Video Generation Method based on Transformer Architecture (v2)](https://arxiv.org/html/2405.18991v2)

保持 [v1](https://arxiv.org/html/2405.18991v1) 的 Slice VAE、motion module 及渐进视频训练。v2 §3.1–3.2、Figs. 3–5 强调空间切片仍受帧数压制，逐段处理则有边界 buffer/时间一致性代价；相较 v1 明确并画出图像条件语义 stream 和通过 codec 进入的参考/遮罩 stream。图例和作者个例不隔离 codec、motion 和数据训练谁解释质量变化，也不是新的端到端 memory profile。保留可核结构差别，不把它说成一般视频扩散解法。

### [Evaluating Quality of Answers for Retrieval-Augmented Generation: A Strong LLM Is All You Need (v2)](https://arxiv.org/html/2406.18064v2)

[v1](https://arxiv.org/html/2406.18064v1) §4.4 的 Llama 2 7/13B 与 v2 的 Llama 3 8B 对照不拼成模型代际 A/B。v2 §4.3–4.4 在 155 条内部支付网络 QA 上以同一 5 档 rubric 判正确性、完整性和承认无依据，按 1–3/4–5 做二分；GPT-4/人工的逐档 29.7% 不等于二分 82.6%，Llama 3 8B 两种口径 23.9%/36.8%。这里可观察的是任务特定同意率依赖 judge 与 scoring contract，不是所有答案质量或一般商业生产采用依据。

### [Let the Expert Stick to His Last: Expert-Specialized Fine-Tuning for Sparse Architectural Large Language Models (v2)](https://arxiv.org/html/2407.01906v2)

对照 [v1](https://arxiv.org/html/2407.01906v1) §6.5 与 v2 同处 Fig. 7：在 DeepSeek-V2 对 expert 人工分组时，按组共享平均 affinity，固定每 token 选总数的 1/8，使运行激活比例在解释上不与 trainable expert 数混用。作者总体对比结果和“粗化后 math 分项对 ESFT 更敏感”方向不变；该组间模拟不是重新训练的粗粒度 MoE 底模，不笼统断言参数量或硬件吞吐受控。源码链接新增本身不计机制贡献。

## 5. 缺口与下一步

本窗终态保留项不支持正面证据、Books 或无遗漏断言：Anthropic Research、Google Research / DeepMind 出版物、Meta FAIR、Z.ai Research、Seed 论文/博客、ERNIE 技术档和 MiniMax 技术档缺 `2024-07-08` 主线的历史目录切片（实际查询停点见 §2）。取得原机构按日可枚举目录、对应历史快照或能确定当日日期的同机构可核验原始发布清单后，只定点重开相应来源。Seed 另需将 2024 年档游标漏项补齐或取得同日期权威清单。

窗外线索：FunAudioLLM 原组件最迟 07-05 已公开可见（[原件](../_sources/daily-20240709/DISCOVERY.md#具名日期和代表性排除)）；若恢复同日精确工件的语音 token 到声学输出接口及发布记录，只补[归属日报](../06/README.md)，不重跑其它候选。本窗未将后来论文中的同一整链示例重评分。

## 6. 复核

复核者：主智能体（非本日报及 Ch36 增量作者）

结论：通过

核对了 14 个每日源的停点、当窗三栏公告与候选日期，逐条检查 30 项候选的归因、审阅深度及处置；定点复看 SWiM、Lazarus、KVQuant、Infinite-LLM、First-Token、ESFT 和 RAG evaluator 的原版本、对照及边界。复核 Loki、PaSE、CodeGeeX4、FunAudioLLM 首公开和代表性范围排除；安全相关项仅检防御证据，不采用复现细节。校正 First-Token 的新增 MMLU 表号，去除跨不同基线的聚合吞吐倍率。检查 Ch36 实际写入及 Ch35 相邻回退，确认每个 logical expert 仍需可用且同一训练步一致的状态；Ch66 已明确分开评分读口与实际生成。未复现实验或遍历宽榜全部附件，§5 外部保留项无证据采用。

机器检查：V3 格式和一致性、报告内本地引用、`git diff --check` 通过；语义验收独立于机械检查。

Seed-ASR 定点补查：独立复核者 `jul09_seed_post` 核验原始日期组合、精确 v1 表 1/7/9 与 Ch23 现有覆盖，通过。补充按建议区分加权奖励与语境样本作用，只验收本次新增 1 项，原 30 项的结论、日期和 Books 决定不变。
