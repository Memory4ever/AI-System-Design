# Daily Research — 2023-11-03

**规范：** V3
**窗口：** 2023-11-02 ～ 2023-11-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T18:17:00+08:00

## 1. 结论

本窗的三个反例都要求分开验收目标：合成图域内的高准确率不能替代真实图迁移；视频检索的单帧与多帧选法不同，减少交互帧不等省掉预采帧编码；同一音频扩散模型增加 DDPM 步数虽改善无条件 FAD，却让两种编辑的 FAD 变差。另有一次确版表格删去两个反向项，不能据修订表复算正文的总体胜数。DeepSeek-Coder 与 ChatGLM3 分别只采仓库公开与初提案，不代模型端点首次可用或上线验证。

完整 cs/new 510 行是全 CS 各分区原始行数，不是主题审阅或候选数。§3 列 27 个唯一家族：25 项采用，原有两项因同核心早稿可见性未定而保留原 arXiv 事件日期，不作本窗正面证据。其余外部归属缺口不计入 27 项。AGRAF 的 Ch36 窄段已经落稿并通过独立写后；其余复核与归属保留分别见 §6 和 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 的 1,457 个 `pubDate` 逐项转北京时间，本窗为零 | 已检查 | 只对应可解析 RSS 公告范围 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 11-01～04 exact CDX 空；[发言](https://www.anthropic.com/news/uk-ai-safety-summit)标 11-01、政策回顾标 11-05 | 受阻 | 这两项非本窗，不证明源为零；缺 11-02 公开目录、具名技术报告或原公告 |
| SRC-GOOGLE-AI | [Google Research 11 月博客档](https://research.google/blog/2023/11/)只命中 11-02 [COSP/USP 解读](https://research.google/blog/zero-shot-adaptive-prompting-of-large-language-models/)，方法与图证已见旧原件；[DeepMind 两具名条目](../_sources/daily-20231103/DISCOVERY.md#机构旧档与-chatglm3-原始提案)定点回到 1 月、5 月 arXiv | 受阻 | 当前机构页不等于历史目录；仍缺 11-02 Publications 同期目录或具名研究发布原件，不重收同方法 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)和旧站同路径 11-01～04 exact CDX；只有 [11-04 北京时间快照](https://web.archive.org/web/20231103180658id_/https://ai.meta.com/research/)可作邻接定位 | 受阻 | 缺覆盖 11-02 的同期目录或具名研究原件，不能用后窗快照反推零 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/)、[主仓近窗](https://github.com/QwenLM/Qwen/commits/main/?since=2023-11-01&until=2023-11-03)无落窗 commit group；对读[云栖议程](https://www.alibabacloud.com/en/apsara-conference/apsara-conference-2023?_p_lc=1)和 [10-31 首发](https://www.alibabacloud.com/en/press-room/alibaba-cloud-launches-tongyi-qianwen-2?_p_lc=1) | 受阻 | Qwen 2.0 首发不在本窗；未恢复同期完整模型卡目录或当日 API 变化日志，不能从主仓或议程推零 |
| SRC-DEEPSEEK | [同期主干](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-01&until=2023-11-03)、固定初稿 `a4ba628d`、[33B 卡](https://huggingface.co/deepseek-ai/deepseek-coder-33b-base/blob/fd806a62233f6e2c36dd2026e958c970ad948b76/README.md)及公开事件证仓稿；[端点及制品补检](../_sources/daily-20231103/DISCOVERY.md#12-19-续查修订差额定点找钟与制品覆盖)未恢复同期权重可见性 | 受阻 | 仅权重、端点及独立公告缺档，不否定仓稿；用本窗官方发布记录或具名制品的同期可用记录恢复 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)和现行仓当窗点查；官方 Blog 11-01～04 exact CDX 空 | 受阻 | 缺 11-02 原始公告或同期目录，本窗不称零 |
| SRC-TENCENT-HUNYUAN | 按用户指令继续暂停 | 受阻 | 授权边界；只在明确解除暂停后恢复，不据此声明覆盖。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)与[主干近窗](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-11-01&until=2023-11-03)有 13 条本窗 Git 时钟；#118 首提案与 merge 同 10 个 blob，#131/#140 分别是初提案与文档澄清，见[确版记录](../_sources/daily-20231103/DISCOVERY.md#12-19-作者续查待独立校准的确版判断) | 受阻 | 已定公开提案，不倒填后来合并；Research 历史目录或具名本窗直接发布仍缺 |
| SRC-BYTEDANCE-SEED | [2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 的 11 个具名实体逐条按北京时间筛，无 11-02；[正反序、单条页复核](../_sources/daily-20231103/DISCOVERY.md#日源差额与榜题补检) | 受阻 | `total=12`；定位为倒序位置 0／正序位置 11 无实体；不把排序位置当第 12 项日期 |
| SRC-BAIDU-ERNIE | [ERNIE 技术 Blog](https://ernie.baidu.com/blog/zh/)及 [PaddlePaddle/ERNIE 近窗](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2023-11-01&until=2023-11-03)无落窗提交组；[官方季度信息](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-third-quarter-2023-results)回指 4.0 的 10 月发布 | 受阻 | 确定既有 4.0 不重复；仍缺同期技术档或 API 变更新增原件 |
| SRC-XIAOMI-MIMO | [MiMo 官方模型/技术报告](https://github.com/XiaomiMiMo/MiMo)首批日期 2025 | 不适用 | 不外推至 2023 其他小米研究 |
| SRC-MINIMAX | [官方 Research Blog](https://www.minimax.io/blog)与旧中文 blog 11-01～04 exact CDX 空；官方语音模型回顾只给 2023 年 11 月服务月份 | 受阻 | 不能落到 11-02，须带该日的原公告、目录或对应模型原件 |
| SRC-ARXIV | [同期 cs/new 原榜](https://web.archive.org/web/20231102010932id_/https://arxiv.org/list/cs/new)显示 11-02；单页主题题名查漏到 New #262、Cross #301、Replace #510，具名材料读完整相关题摘、核早稿或比较确版；另核 Cross 两项的原分类 New，见[发现记录](../_sources/daily-20231103/DISCOVERY.md#12-19-作者续查待独立校准的确版判断) | 已检查 | 只验证原榜和约定主题。具名前稿公开权限或正文差额作为 §5 保留项，不将宽榜条数当审阅或无遗漏证明 |
| 表外：[01.AI](https://github.com/01-ai/Yi) | 两款 Base 的官方发布日期与同期固定作者卡相符；核两个 HF 权重树与模型配置，见 [Yi 发布核查](../_sources/daily-20231103/DISCOVERY.md#yi-两款基座发布核查) | 已检查 | 日级发布不等于逐端点开放时间；厂商分数不能证明非尺度的技术增量，未收后续 200K 制品 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Diversity and Diffusion: Observations on Synthetic Image Distributions with Stable Diffusion](https://arxiv.org/abs/2311.00056v1) | 2023-11-02 | 比较真/合成交叉训练和评估，揭示判别训练的分布迁移非对称；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限于合成分类的迁移反例，真实留出和代理的原则已见 Ch27。 |
| [Score Normalization for a Faster Diffusion Exponential Integrator Sampler](https://arxiv.org/abs/2311.00157v1) | 2023-11-02 | 改变积分使用的得分尺度，使既有采样器的低 NFE 质量改变；2 + 1 + 2 = 5 | 受阻 | 暂缓：同核心和同数字已见会议附件，实际公开日待确认，见 §5。 |
| [Rethinking Decision Transformer via Hierarchical Reinforcement Learning](https://arxiv.org/abs/2311.00267v1) | 2023-11-02 | 对 adaptive high-level prompting 与低层优化目标作分开消融，检验离线轨迹拼接；2 + 2 + 2 = 6 | 受阻 | 暂缓：同对照见 ICLR 匿名稿，缺历史公开可见时钟，见 §5。 |
| [LatentWarp: Consistent Diffusion Latents for Zero-Shot Video-to-Video Translation](https://arxiv.org/abs/2311.00353v1) | 2023-11-02 | 在共享 K/V 外用相邻帧 latent 对齐 Query，并选择何时保留历史；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限时间一致性实验，不扩大到世界状态或生产费用。 |
| [Performance Optimization of Deep Learning Sparse Matrix Kernels on Intel Max Series GPU](https://arxiv.org/abs/2311.00368v1) | 2023-11-02 | 比较稀疏算子与融合映射，在同设备上分出单核局部收益与缓存边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：暖缓存下可复核的 kernel 口径，不等模型部署。 |
| [DeepSeek-Coder：同期项目披露](https://github.com/deepseek-ai/DeepSeek-Coder/tree/a4ba628dfdc2e56f1fd6cdd86df103ce4d3df73e) | 2023-11-02 | 项目级仓库披露代码语料与填中接口，明确用户可核的接口变化；2 + 2 + 1 = 5 | 标准完成 | 仅报告：限定仓库公开事件，不把后来论文、各权重开放或有效长度当本窗实证。 |
| [YaRN: Efficient Context Window Extension of Large Language Models](https://arxiv.org/abs/2309.00071v2) | 2023-11-02 | 重要修订 v2：补预 softmax 温度控制与位置分段消融；不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#position-encoding-的外推边界) 已分长度外推与独立能力；本次留历史对照。 |
| [PTQD: Accurate Post-Training Quantization for Diffusion Models](https://arxiv.org/abs/2305.10657v4) | 2023-11-02 | 重要修订 v4：新增可用 kernel 的混合精度延迟/质量对照，暴露论文配置与部署制品间的差异；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#格式字段与分组缩放必须有共同消费者) 已分量化表示与实际执行资格。 |
| [How to Build Low-cost Networks for Large Language Models (without Sacrificing Performance)?](https://arxiv.org/abs/2307.12169v3) | 2023-11-02 | 重要修订 v3：迭代预测与既有测量对读，新增非 rail-aligned 流量边界且公式有争议；不重复评分 | 深入完成 | 仅报告：定位原式冲突，不把争议比值作为部署或建模证据。 |
| [Efficient LLM Inference on CPUs](https://arxiv.org/html/2311.00502v1) | 2023-11-02 | 补同分组、同硬件短负载的实跑对照，限定既有 INT4 运行时主张；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#格式字段与分组缩放必须有共同消费者)的格式与执行路径验收，不收为机制首发或普遍倍率。 |
| [De-Diffusion Makes Text a Strong Cross-Modal Interface](https://arxiv.org/html/2311.00618v1) | 2023-11-02 | 同一文本消费者下，图像语境替换的结果随任务而异；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用确版两任务比较，不重收早期演示中的编码机制或声称表示无损。 |
| [Attention Alignment and Flexible Positional Embeddings Improve Transformer Length Extrapolation](https://arxiv.org/html/2311.00684v1) | 2023-11-02 | 以短序列注意力集中度校准长序列，对比位置切片的收益与反退；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#position-encoding-的外推边界)已分机制校准、长度条件与留出任务验收。 |
| [Syntactic Inductive Bias v1](https://arxiv.org/pdf/2311.00268v1) | 2023-11-02 | 以同一低资源小模型比较句法预训练约束，发现下游任务方向可相反；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定小模型及五种语言范围，不推普遍的低资源训练结论。 |
| [Are Large Language Models Reliable Judges? v1](https://arxiv.org/pdf/2311.00681v1) | 2023-11-02 | 将摘要中事实性评分分误差类型核对人标，区分相关量级与显著性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 FRANK 和历史模型，不能据此取消或接受一般模型评判。 |
| [Transformers as Recognizers of Formal Languages: A Survey on Expressivity](https://arxiv.org/html/2311.00208v1#S7.SS1.SSS1) | 2023-11-02 | 对照正式假设，说明同一个 parity 问题上分类可识别不等于低 KL 生成可行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史综述消歧，不将既有定理重算为新结论，也不外推到现代 decoder。 |
| [An Empirical Study of Frame Selection for Text-to-Video Retrieval](https://arxiv.org/html/2311.00298v1#S4.T1) | 2023-11-02 | 将帧数预算、冗余聚类与 query 引导排序分别对照，观察单帧和多帧的效果反转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限于 BLIP 视频重排，不作统一帧策略或端到端加速。 |
| [A Systematic Comparison of Syllogistic Reasoning in Humans and Language Models](https://arxiv.org/pdf/2311.00445v1#page=5) | 2023-11-02 | 同一形式评价里总体逻辑准确与变量在命题中的排列偏好并未同步改善；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自适应出题同时改变测试人口反馈权限与停止规则) 已要求分验语义、形式和输入呈现；本次保留不同扰动的历史反例。 |
| [Text Rendering Strategies for Pixel Language Models](https://arxiv.org/html/2311.00522v1#S5.T2) | 2023-11-02 | 在同参数像素语言模型上改变字符渲染边界，比较句级结果与词级结果，并核训练、微调错配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 PIXEL/Vision Transformer 路径，不能据此推广任意字形或替换通用 tokenizer。 |
| [Explicit Morphological Knowledge Improves Pre-training of Language Models for Hebrew](https://arxiv.org/html/2311.00658v1#S5) | 2023-11-02 | 在词表大小受控的希伯来语预训练里观察任务分歧，并以词表扩大解释可追回的部分差距；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#在固定id下改变训练切分与允许发射集合) 已将形态边界、原文曝光、训练阶段和下游表现分开。 |
| [Controllable Music Production with Diffusion Models and Guidance Gradients](https://arxiv.org/html/2311.00613v1#S4.T1) | 2023-11-02 | 固定音频模型和 DDPM，比更多步在无条件生成与两项编辑上的 FAD 反向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：评价反例只限受测音频编辑，不用无条件 FAD 选编辑预算。 |
| [State-space Models with Layer-wise Nonlinearity are Universal Approximators with Exponential Decaying Memory](https://arxiv.org/html/2309.13414v3#S2.SS3) | 2023-11-02 | 重要修订 v3：补衰减量测口径、重复数与近似证明的条件；不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#ssm把累加器推广为有动态的状态) 分开核响应和可寻址回读；不采用非严格谱界推出指数遗忘。 |
| [Enhancing the Spatial Awareness Capability of Multi-Modal Large Language Model](https://arxiv.org/html/2310.20357v2#Sx4.T6) | 2023-11-02 | 重要修订 v2：删除两条反向评价切片，保留原胜数叙述；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自适应出题同时改变测试人口反馈权限与停止规则) 要求保留原与排除人口，不把修订表当重测。 |
| [ChatGLM3：Add finetuning demo code，初提案 #131](https://github.com/zai-org/ChatGLM3/pull/131) | 2023-11-02 | 多轮示教把可见工具返回与要监督的输出分开，明确 predictor/target 对齐；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#一个-loss-mask-小例子) 的 shift、角色可见性与监督政策；不称同日合并或上线。 |
| [Asynchronous SGD on Graphs: a Unified Framework for Asynchronous Decentralized and Federated Optimization](https://arxiv.org/pdf/2311.00465v1#page=4) | 2023-11-02 | 从每步混合放宽到有限窗口混合，分别约束同质与异质目标的参与；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合)新增窗口混合与参与概率分责，独立写后通过。 |
| [AMSP: Super-Scaling LLM Training via Advanced Model States Partitioning](https://arxiv.org/html/2311.00257v1#S5.SS3) | 2023-11-02 | 分开选三类训练状态的分片域，在同硬件网络对照里随集群规模改变配置优劣；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-ZERO` [Ch39](../../../../books/part-04-training-system/39-zero.md#zero-移动-communication-瓶颈) 已分状态、域、驻留和同步代价；不采用未闭的初版成本式。 |
| [Optimal Budgeted Rejection Sampling for Generative Models](https://arxiv.org/pdf/2311.00460v1#page=4) | 2023-11-02 | 在固定期望提议预算下比较接受后分布，并对照把该分布用于训练的正反结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有条件的最优性及 GAN 反例，不推固定延迟、无偏或其它生成架构收益。 |
| [ChatCoder: Chat-based Refine Requirement Improves LLMs' Code Generation](https://arxiv.org/html/2311.00272v1#S4.T3) | 2023-11-02 | 拆开自动猜测规范与人工确认规范，在同代码生成器上见相反效果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：候选只是题集里的人类校对反例，不推广到安全、完备规格或线上收益。 |

## 4. 证据与知识整合

### [Diversity and Diffusion: Observations on Synthetic Image Distributions with Stable Diffusion](https://arxiv.org/abs/2311.00056v1)

[v1 §2 表 1](https://arxiv.org/html/2311.00056v1)保持 ResNet-RS-152 模型族，真图训练/真图评估 80.8%；两个合成集迁移到真图为 23.0% 与 26.3%，各自在合成分布内却达 98.5% 和 98.8%。作者用通用的类名消歧仅恢复一小部分差距。该交叉表足以说明「逼真且易分类」不是分布覆盖；不能从同表独立量出样本多样性、概念偏移或质量各自的影响。

### [Score Normalization for a Faster Diffusion Exponential Integrator Sampler](https://arxiv.org/abs/2311.00157v1)

[确版 PDF](https://arxiv.org/pdf/2311.00157v1) §3–5 和图 2–3 固定 CIFAR-10 noise-prediction U-Net、DEIS-tAB3 及 DEIS 时间网格，用 256 次离线高 NFE 生成估计各时点的平均绝对得分，将其倒数替代原参数化。10 NFE 时 FID 6.44→5.57，较高 NFE 两条曲线接近；不是替模型再训练、也不是在同一 FID 下测延迟。须摊销离线采样；此证据不向其他模型/分辨率或并发外推。

### [Rethinking Decision Transformer via Hierarchical Reinforcement Learning](https://arxiv.org/abs/2311.00267v1)

[v1 §5.2 图 2、4](https://arxiv.org/html/2311.00267v1)把价值条件和低层优化分拆：困难 diverse 离线集上 value prompt 提升，play 的作用弱；还保留自适应高层、换回常规低层目标作为反证对照。G-ADT 不在所有离线 AntMaze 组优于 HIQL。结果不是语言推理时增加提示模板的证据，也不证明任何未观察的动作路径都能拼上。

### [LatentWarp: Consistent Diffusion Latents for Zero-Shot Video-to-Video Translation](https://arxiv.org/abs/2311.00353v1)

[v1 §4.1–4.3](https://arxiv.org/html/2311.00353v1)先用原视频的光流把上帧 latent 的对应部位转到本帧，再用遮挡和扭曲残差选择能否继承，最终由对齐 latent 生成 Query；共享 K/V 仍保留。§5 在 SD1.5、ControlNet 和 20 去噪步（前 16 步使用对齐）的设定，只编辑关键帧，其余依既有传播。表 1 去掉对齐到完整组，warp error 3.8→2.9（`×10^-3`），CLIP-Text 29.79→29.88；显著性与墙钟没有同表依据。§6 明确形变编辑超出假设，原光流未必对应生成的几何；不是所有视频生成、物理状态持续或线上加速的证明。

### [Performance Optimization of Deep Learning Sparse Matrix Kernels on Intel Max Series GPU](https://arxiv.org/abs/2311.00368v1)

[v1 §5–5.1](https://arxiv.org/html/2311.00368v1)同 oneMKL 测试在 Intel Max 1550 单 stack 上；每 kernel 连续 20 次取最小，作者明确指出该时点大部分数据已在 L3，不代表首轮 HBM。跨 V100 借用不同硬件实现结果，不能识别 ESIMD 语言/算子本身的因果收益。动态稀疏 Attention、模型吞吐、服务延迟和 BF16 不是该 FP32 warm kernel 的测量对象。

### [DeepSeek-Coder：同期项目披露](https://github.com/deepseek-ai/DeepSeek-Coder/tree/a4ba628dfdc2e56f1fd6cdd86df103ce4d3df73e)

公开事件索引出现同仓 `PublicEvent` 于 `2023-11-02T14:48:15Z`、`14:58:20Z`；[开发者同期 issue #3](https://github.com/deepseek-ai/DeepSeek-Coder/issues/3)提供本窗交叉边界。原始 [初稿 README](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-Coder/a4ba628dfdc2e56f1fd6cdd86df103ce4d3df73e/README.md)把依赖文件排序、仓级去重、初训 4K 后续训 16K 和填中接口分别列出，确版 33B 卡是另一个制品证据。示例有缺口两侧的条件，不等于标准单向续写；这里只采仓稿披露及接口，不把示例当等预算质量比较，也不宣称所有 checkpoint 同时首次公开或 16K 的有效能力。与 2024 论文实验不合并。

### [YaRN: Efficient Context Window Extension of Large Language Models](https://arxiv.org/abs/2309.00071v2)

[v1](https://arxiv.org/html/2309.00071v1)已有插值、局部高频保护和温度修正；[本窗 v2](https://arxiv.org/html/2309.00071v2) A.2 图 2–4 在 `s=8`、LLaMA 7B、896 条 16k RedPajama 文档上试 pre-softmax scaling，按 2048 token 分段比 `t=1`；图 4 只支持同设定下较优温度在多数分段和样本接近，不证明通用最优。B.2 所列 passkey accuracy 是该最大测试长度以内各档的平均，而非最长一档的准确率；PPL 与受控回读也不互为保证。[Ch22 的外推边界](../../../../books/part-02-model/22-long-context.md#position-encoding-的外推边界)已拆位置可定义、位置切片与任务使用。作者侧倾向保留固定 corpus 的样例，不当作统一服务温度；待独立核是否需更窄整合。

### [PTQD: Accurate Post-Training Quantization for Diffusion Models](https://arxiv.org/abs/2305.10657v4)

[v3](https://arxiv.org/html/2305.10657v3)已有逐步精度策略；[本窗 v4](https://arxiv.org/html/2305.10657v4) §5.5 表 4 在 RTX 3090 上固定 LDM-4、ImageNet 256px、250 步，测 CUTLASS 矩阵乘/卷积。FP32 是 `5.46 s / FID 5.05`，W8A8 为 `2.68 s / 4.02`，实际部署 MP 为 `2.45 s / 6.44`。由于缺少快 W4A8 kernel，MP 用 W8A8/W4A4；不能把旧主表中另一个 MP 配置的质量与新表延迟并用。W4A4 单行虽更短但未报告 FID。没有服务 batch、并发和 SLO，不能外推端到端收益。

### [How to Build Low-cost Networks for Large Language Models (without Sacrificing Performance)?](https://arxiv.org/abs/2307.12169v3)

[v2](https://arxiv.org/html/2307.12169v2)已提 rail-only；[v3](https://arxiv.org/html/2307.12169v3) §6.1 图 8 将迭代模型计算的 HFU 与此前论文 DGX A100 结果对读，并不等于对 rail-only 部署作真实整机性能验证。[确版 PDF 附录 D，第 16 页](https://arxiv.org/pdf/2307.12169v3#page=16)给出 All-to-All 多一道高速域内转发的模型。按式 (20)/(21)，在参与数因子近似相等时，相对增量应是 `CS/CF`，而式 (22) 的 PDF 和 HTML 均印 `CF/CS`。保留原文与复算，独立核符号和采用条件；不以争议值背书 MoE 或当窗网络方案。

### [Efficient LLM Inference on CPUs](https://arxiv.org/html/2311.00502v1)

[Intel 作者 10 月原文](https://medium.com/intel-analytics-software/efficient-streaming-llm-with-intel-extension-for-transformers-runtime-31ee24577d26)已披露 4/8-bit 权重、间接 KV、AMX/VNNI 等路径，不将其重新记为首发。v1 §§2.2、3.3 的新增用处，是在第 4 代 Xeon 的 32 入/32 出 next-token 代理负载里辨明对照：GPT-J-6B 两端同 group32，22.99 对 31.62 ms；GPT-NeoX 的 61.21 对 92.36 ms 则分别用 group128/32，不能把差额全归给算子或预分配 KV。同组不代表质量相同，表 2 还存在 group 标注不一致。未报告生产并发、长输入尾延迟或 SLO；保留真实运行路径的比较要求，不将这组数字搬入 Books。

### [De-Diffusion Makes Text a Strong Cross-Modal Interface](https://arxiv.org/html/2311.00618v1)

[早期固定项目页](https://raw.githubusercontent.com/dediffusion/dediffusion.github.io/863fdd17953bc42faea6aa880ac5d30cef0878ab/index.html)已有固定扩散 decoder、重建与视觉问答样例，论文链接仍为占位；[11-02 的固定网页](https://raw.githubusercontent.com/dediffusion/dediffusion.github.io/bd407bd5738c01a3185233187c10b9363ac36f07/index.html)增加了 arXiv 链接，仍未见表 2 的分任务对照。只采用同期 New #233 确版 §4.2/Table 2：同一 PaLM 2-L，名义 0-shot 的 VQAv2 65.2 对人标 63.1，OKVQA 57.0 对人标 59.0。该 0-shot 仍含无图语境的格式示范，附录 B.2 给出数量影响；未和连续视觉表示做等 token、等训练预算比较，不能从此推出可读文本可以无损传输图像或所有视觉任务。

### [Attention Alignment and Flexible Positional Embeddings Improve Transformer Length Extrapolation](https://arxiv.org/html/2311.00684v1)

v1 §§3–4 用注意力最大概率或熵做短窗参照，再调长窗的内部注意力温度；它不是输出采样温度，不换位置编码，也不减少密集注意力开销。§5.3/Table 6 的 Flan-T5-XXL 输入 30 篇且含正确文档时，Pmax 使七个位置的平均准确率 52.4→54.0，但末位 61.2→59.1；熵对齐的 53.4 是另一组。部署前仍要另付校准和验证成本，不能把平均改善当各位置都耐长、也不能代检索和生产负载验收。

### [Syntactic Inductive Bias v1](https://arxiv.org/pdf/2311.00268v1)

§4–5 在低资源单语 MicroBERT 上对比仅 MLM 与加入短语/树关系对比目标，也另查词性监督和限制可见邻域的注意力变体。Table 2 五种语言的依存句法平均 LAS 中，MLM 77.90，对两种句法损失同开为 77.16；Table 3 三种语言的实体识别平均 F1 却从 84.36 到 87.80。句法解析并未受益，不能用单一指标确认或否定先验；语言数和可获得的标注也随任务变，非多语言迁移或通用 LLM 预训练结论。[CoNLL 正式稿](https://aclanthology.org/2023.conll-1.17/)在 12 月归档，不用它替换本窗 v1。

### [Are Large Language Models Reliable Judges? v1](https://arxiv.org/pdf/2311.00681v1)

§4.1–4.3 以 FRANK 的人类摘要事实标注为参照，分别让同一模型完成问答式计分或直接评分。作者在 Table 2 给 PaLM-2 的整体问答式分数与人标的 Spearman 偏相关 −0.0632、p=0.0121：能检出不等于相关足够强，也不是线性相关结论。Table 3 的直接评分按错误类型拆开，个别 GPT-3.5 子类超过 0.3；不把幅度筛选当统计等效或把所有子类混成一个授权阈值。问答方案多次生成与模型自身偏差均存在，不把结果推广到所有 judge；[GEM 会稿](https://aclanthology.org/2023.gem-1.25/)列了额外模型，本稿不回填。

### [Transformers as Recognizers of Formal Languages: A Survey on Expressivity](https://arxiv.org/html/2311.00208v1#S7.SS1.SSS1)

确版 §7.1.1 与表 1 不把 attention 类型、识别与生成的目标、位置特征和归一化合并成一个定理。左端 hard attention 子类不能识别 parity；`i/n` 位置特征的 softmax encoder 可分类识别，Lipschitz 构造并不因此满足低 KL 生成；零 ε 的另一个 LayerNorm 构造不满足该 Lipschitz 假设。释疑保留为历史报告，不向后版本借章节，也不将任何一项界限直接赋予现代 decoder、无限精度或训练可达性。

### [An Empirical Study of Frame Selection for Text-to-Video Retrieval](https://arxiv.org/html/2311.00298v1#S4.T1)

确版 §§3.2、4.2 表 1–2：以 COCO fine-tuned BLIP 为初始化，实验 4 张 A40、batch 4；全部预采样候选帧先经 ViT，帧选择减少的是随后跨模态交互，不免掉所有帧编码。MSR-VTT 单帧 Redun-A/N-InT 的 R@1 为 39.4/41.7，四帧反为 49.0/44.0；只检一帧时 query 分数能保相关帧，多帧冗余聚类可保更宽的证据。表 2 的 DiDeMo `462.9→241.9 ms` 是每 query 与图库交互的计量，非端到端视频读取、解码、建索引或生产 SLO；没有足够并发条件，不能把结果搬到通用视频 LM 或所有图库。作者的文本偏置解释仍是推测。

### [A Systematic Comparison of Syllogistic Reasoning in Humans and Language Models](https://arxiv.org/pdf/2311.00445v1#page=5)

确版 §§3–4、图 3–5：64 种形式中只有 27 种可推出有效结论；模型读打乱的九个候选后生成，剔未匹配选项的输出再按多数选择，不是 logprob 排名。四个 PaLM 2 尺度中，图 4 对比的是变量在两前提内的排列及结论方向，不是只调换两个前提的展示顺序。作者观察到总体逻辑性随规模提高、同时变量极向偏好并未消失；139 人来自既有实验，人与模型的题面抽样和评分不同。Ch66 已说明应固定形式与标签口径并单独改变展示因素；不把这个受限比较作人和模型的内部机制共因证据。

### [Text Rendering Strategies for Pixel Language Models](https://arxiv.org/html/2311.00522v1#S5.T2)

确版 §§3、5–6 表 2–3：22M PIXEL 以连续/bigram 渲染分别预训练，GLUE 均值 `71.0→75.4`；UDP `76.2→76.1`，但 UDP 微调出于逐词定位令两路均作词边界对齐，不能把 UDP 当成直接不同微调渲染的反证。GLUE 表 3 才直接显示预训练／微调渲染错配可伤害结果。与旧 86M 基准还改变 batch、步数和模型尺寸，不证明等 FLOP 或通用提速；该结果仅说明像素表示的 patch 边界和消费者应共同验收。

### [Explicit Morphological Knowledge Improves Pre-training of Language Models for Hebrew](https://arxiv.org/html/2311.00658v1#S5)

确版 §§4–5、表 2、图 1/附录 E：希伯来语 BERT 在相同 32K 词表上，先做形态分割再 WordPiece，NEMO token NER F1 `82.99→86.43`，HeQ F1 `58.55→54.69`。扩到 64K 后普通基线可追回、个别任务反超；更换切分还会改变序列和预算内的原文曝光，且外部预处理会引入错误与额外成本。该历史对照与 Ch11 的分项验收一致，不因一次形态划分准确或 NER 上升推断预训练和各类 QA 都获益。

### [Controllable Music Production with Diffusion Models and Guidance Gradients](https://arxiv.org/html/2311.00613v1#S4.T1)

v1 §4 表 1 固定 FMA 的 44.1kHz stereo、1B latent 模型与 DDPM；50→500 步时无条件 FAD `1.10→0.72`，infill/regeneration 的 FAD 分别 `0.39→0.55`、`0.42→0.49`，regeneration 的 mel 重建距离反而 `2.30→1.72`。FAD 对的是训练集参考统计，mel 距离与盲偏好是另两种量尺；步数不等墙钟，另付 VAE 与条件求值。不据此推广到别的 sampler、音频分布或线上速度。Ch24 已分开条件改写、允许更新的范围与各自的产物验证；本例只留报告。

### [State-space Models with Layer-wise Nonlinearity are Universal Approximators with Exponential Decaying Memory](https://arxiv.org/html/2309.13414v3#S2.SS3)

对 [v2](https://arxiv.org/html/2309.13414v2) 的真正差额是 v3 §2.3 在线性情形用卷积核解释阶跃响应导数、补有限差分口径，图 5 声明 100 次重复，附录 B.4 补连续外函数在紧致条件下的逼近衔接。随机 S4 与朴素 SSM 的比较及衰减命题已在旧稿；两版 Thm. 3.13 的按字面特征值界不足以推出严格指数衰减，附录可积连续核不代该离散条件。Ch22 已有固定距离响应与真正回读的分界；不以更慢衰减、固定状态或通用逼近推出历史可定位与真实任务胜出。

### [Enhancing the Spatial Awareness Capability of Multi-Modal Large Language Model](https://arxiv.org/html/2310.20357v2#Sx4.T6)

对比 [v1 表 6](https://arxiv.org/html/2310.20357v1#Sx4.T6)，v2 将 11 个已印切片减为 9 个，共同列数值不变；删去的 RK/ROKG 两列中，同 BLIP-2-12B 加作者几何和场景辅助分别 `38.9→35.1`、`5.2→5.0`。两版均称 16 中胜 10，两版表都不足以复算该分母。这里只判断反侧可见性，不推作者动机、实验已重测或机制普遍有效。Ch66 已要求保留原人口、选后分母及排除记录，不新增书段。

### [ChatGLM3：Add finetuning demo code，初提案 #131](https://github.com/zai-org/ChatGLM3/pull/131)

[当日公开 opened 对应 head](https://github.com/zai-org/ChatGLM3/blob/7559fe2fffee4bfe34a24e5d930af36a54753a52/finetune_demo/preprocess_utils.py)在 `format_conversation` 给系统/用户与工具观察分配不监督的预测位置，工具请求示范可进入目标；`MultiTurnDataset` 把预测位 mask 转成目标 mask，段边界由前一位置标记决定，不能以当前 token 角色直接归纳所有标签。可读的条件不是要模型生成的事实，截断和补齐也不代表多轮质量或真实工具权限已验证。11-02 公提案、11-04 才合并，未跑代码或训练；Ch29 已有相同训练约束。

### [Asynchronous SGD on Graphs: a Unified Framework for Asynchronous Decentralized and Federated Optimization](https://arxiv.org/pdf/2311.00465v1#page=4)

[原分类数学 New #89](https://web.archive.org/web/20231102014028id_/https://arxiv.org/list/math/new) 与同日 CS Cross #290 是同一 v1。§2.2 式 (3) 允许两次梯度完成之间没有通信，但 §3 Assumption 2 要窗口内的通信乘积向平均收缩；异质分支还约束参与时序与目标权重，同质 smooth 分支有最大计算延迟项。§5 的 loss-network 结果带真实时延上界假设，且其证明注明借自旧稿；只采窗口混合、步间独立和边际参与率匹配目标权重的条件，不用迭代数背书跨机吞吐、无条件收敛或 LLM 训练。

已在 [Ch36 本地更新与聚合](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合)的 `2604.09970` 固定连通 gossip 段之后、`2511.14501` 的服务端反馈段之前加一短段。已有论点能分共识与本地状态，但未解释单次无通信、只在窗口混合的资格以及混合不代参与公正。独立核原件和假设 2–4 后由 Noether 落稿，Codex / root 对实际相邻正文作写后复核，见 §6。

### [AMSP: Super-Scaling LLM Training via Advanced Model States Partitioning](https://arxiv.org/html/2311.00257v1#S5.SS3)

v1 §4.3 按权重、梯度和 optimizer 的消费关系先筛掉不对齐的分片，再按显存与跨节点通信的代理代价选配置。Table 6/Fig.13 固定 LLaMA-6.7B、每卡 micro-batch 4、A100 80GB 和 800Gbps：`(1,1,DP)` 在 64 卡较 `(8,8,DP)` 高约 6%，到 128/256 卡后者胜出；512 卡则 `(1,1,8)` 最优。微批梯度归约移近不等全局边界通信消失。§4.3 的 `Comm_G` 使用 `shard_P`，而同节表 3 有 `P` 复制但 `G` 分片的归约，不能把印式当可靠算量实现或以它判全局最优。不混入 v2 MFU，不由短 loss 曲线推生产训练等价。Ch39 已写明按状态拆域、额外驻留及跨域收尾，保确版反转为历史对照。

### [Optimal Budgeted Rejection Sampling for Generative Models](https://arxiv.org/pdf/2311.00460v1#page=4)

v1 §3 的命题针对有限样本空间、固定 proposal 与准确密度比，约束的是每条接纳样本的期望提议次数，不是单请求硬上限。§5.3 Fig.6 在同 `K=2` 比有无接纳后目标的 BigGAN 训练，CIFAR-10 的 FID `8.98→11.18`，CelebA `6.33→5.42`，不能从理想最优接纳推出加入该目标总会训练得更好。判别器比值只是估计，被拒样本、判别打分与训练校准均付费；未对扩散模型或 LM 验证。

### [ChatCoder: Chat-based Refine Requirement Improves LLMs' Code Generation](https://arxiv.org/html/2311.00272v1#S4.T3)

v1 §§4.4–4.5 表 3 使用同 gpt-3.5-turbo-0613；Sanitized-MBPP 的原需求、无人工修正的 Auto-Refine、人工校改后 ChatCoder 的 pass@1 是 `56.95/52.82/71.25%`，HumanEval 是 `70.12/68.90/79.87%`。人的确认可以引入题面缺失信息，模型猜测也可能使误解更明确；结果不隔离新增信息、额外 token/调用与每次人工工作，不能泛化到完整规格、一律先提问或人力更少。

## 5. 缺口与下一步

**本窗终态保留项。** 不用于正面证据，不进入 Books，不支持无遗漏或性能与安全保证。只按下列具名证据定点重开。

- #34 DEIS-SN 与 #82 分层 Decision Transformer 保留 §3 的 arXiv 公开日期；[同核心早稿](../_sources/daily-20231103/CALIBRATION.md)已含必要对照，不能当本窗首次公开。只有带当时可见性时钟的对应附件或确版独有命题到达才重开，不移现有日期。
- #77/#80 [证据位置](../_sources/daily-20231103/DISCOVERY.md#四项原稿与会稿对照)、#189/#260 [分母和前稿](../_sources/daily-20231103/DISCOVERY.md#续跑五项准入与原文对照)、#224/#279/#348/#408 [本轮定点](../_sources/daily-20231103/DISCOVERY.md#12-19-续查修订差额定点找钟与制品覆盖)及 [#349](../_sources/daily-20231103/CALIBRATION.md#第二批定点量化执行文本接口和外推)：只收具名旧附件与当时公众可见日期，或可明确定位的确版独有证据。空 CDX、论坛验证、早提交和后发会议终稿不解决历史可见性，不用这些保留项支持候选数、Books 或日源无遗漏。#224 仅在合适日期证据到达后重开 Ch28 的连续空洞判断；不得把作者局部结果提前整合。
- New [#16/#107/#255 的具名早稿线索](../_sources/daily-20231103/DISCOVERY.md#12-19-new-题名查漏的具名对照)分别为 Trifle 的 ICLR 附件、偏差评价的 SoLaR 附件、EGS 的作者实验室目录与未带时间的 PDF；恢复对应命题当时可见的稿件，或确版独立的新差额。#41/#221 则已有公开旧稿，不混为外部缺口。
- GVIL 的 10 月项目公开不搬归本日。§5.4 干预改变了题目，不能隔离注意力因果；v1 App. A Table 4 的 13/202 与印出的 12.89 不符，不能引用原统计。只在取得确版计数与评价协议、作者勘误或同分析的早期正文时重开。#421 的 Eq. (22) 与按前式复算方向冲突，只用独立勘误或带已声明负载条件的可核结果重开定量判断。
- §2 机构旧档继续隔离：Anthropic、DeepMind/Google Publications、Meta、Qwen、Kimi、Z.ai Research、ERNIE、MiniMax 各只接受覆盖北京时间 11-02 的同期目录或具名当日原件；DeepSeek 只缺具名平台/端点可见性，不否定同日仓稿。Seed 只在拿到包含身份和 `ArticleMeta.PublishDate` 的第 12 条记录时重开那个位置。混元仅在用户明确解除暂停后才恢复。

## 6. 复核

复核者：Codex / root（非原作者），复用首批、第二批及五项定点独立回执。

结论：通过

核对同期原榜的 262 New、39 Cross、209 Replace 的主题停止边界与 SHA-256，一并核 25 项采用和 2 项隔离的位置、公开日期、证据及 Books 决定。[原独立回执](../_sources/daily-20231103/CALIBRATION.md)限其具名范围；另读 #83/#252 的跨任务反向和偏相关表，#190/#233/#253 的原件与落稿，校准 #232 的音频量尺、#442 的 100 次重复和谱界、#505 被删两列、#131 的标签右移，#76/#86/#178 的分片反转、人类确认和相同期望采样预算。原候选日期未改。

高信号抽核包含 #479 官方撤回、#421 原式、#1 原计数、#457/#462/#472 修订及 #140 实际双语文档补丁；安全项只确认排除适用范围，不取方法。分层样本含 New #121/#162/#206、Cross #270/#271/#278/#292、Replace #439，以及 Google 旧稿、Yi 制品和 ChatGLM3 提案。未全读被排除材料、未复现，档案缺失按 §5 保留。V3 结构校验通过。

Ch36 独立写后：Codex / root（非写入者）核实际 `SF-2023-ARXIV-2311-00465` 与紧邻固定连通 gossip、服务端 EF21 段及 v1 §2.2/§3。无通信时用单位矩阵；窗口内的条件期望收缩和异质目标的加权参与是不同前提。原文假设 3 的参与是在步之间 i.i.d.、固定边际比例匹配目标权重，不要求同一步内各节点独立；同质结果仍有最大延迟边界。实稿未据此给生产加速、任意网络或动态故障收敛保证。通过，限该书段。
