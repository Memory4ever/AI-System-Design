# Daily Research — 2023-11-03

**规范：** V3
**窗口：** 2023-11-02 ～ 2023-11-02
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-12T11:21:46+08:00

## 1. 结论

已有两条受限对照：合成图内的高准确率不能替代对真实图的迁移测试；视频检索中，单帧预算下 query 引导优于去冗余聚类，增加帧预算后方向却反转，减少交互帧也不免除全部预采帧编码。DeepSeek-Coder 的同期仓库披露了项目级代码与 16K FIM 接口，其实际作用仍须与后续论文和独立评测分开。

完整 cs/new 原榜已恢复，510 是全 CS 的未筛分区行数，不是入选数。§3 暂列 19 个唯一家族：17 项完成标准或深入审阅，其中原表七项和新入表五项有独立原件核查；后五项尚待非作者核落稿。另两项保留原 arXiv 公开日期，但同核心早稿可能在前，不作本窗正面证据。剩余候选、排除和机构覆盖还需复核，尚未签收整日，也未修改 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 的 1,457 个 `pubDate` 逐项转北京时间，本窗为零 | 已检查 | 只对应可解析 RSS 公告范围 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 11-01～04 exact CDX 空；[发言](https://www.anthropic.com/news/uk-ai-safety-summit)标 11-01、政策回顾标 11-05 | 受阻 | 这两项非本窗，不证明源为零；缺 11-02 公开目录、具名技术报告或原公告 |
| SRC-GOOGLE-AI | [Google Research 11 月博客档](https://research.google/blog/2023/11/)只命中 11-02 [COSP/USP 解读](https://research.google/blog/zero-shot-adaptive-prompting-of-large-language-models/)，方法与图证已见旧原件；[DeepMind 两具名条目](../_sources/daily-20231103/DISCOVERY.md#机构旧档与-chatglm3-原始提案)定点回到 1 月、5 月 arXiv | 受阻 | 当前机构页不等于历史目录；仍缺 11-02 Publications 同期目录或具名研究发布原件，不重收同方法 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)和旧站同路径 11-01～04 exact CDX；只有 [11-04 北京时间快照](https://web.archive.org/web/20231103180658id_/https://ai.meta.com/research/)可作邻接定位 | 受阻 | 缺覆盖 11-02 的同期目录或具名研究原件，不能用后窗快照反推零 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/)、[主仓近窗](https://github.com/QwenLM/Qwen/commits/main/?since=2023-11-01&until=2023-11-03)无落窗 commit group；对读[云栖议程](https://www.alibabacloud.com/en/apsara-conference/apsara-conference-2023?_p_lc=1)和 [10-31 首发](https://www.alibabacloud.com/en/press-room/alibaba-cloud-launches-tongyi-qianwen-2?_p_lc=1) | 受阻 | Qwen 2.0 首发不在本窗；未恢复同期完整模型卡目录或当日 API 变化日志，不能从主仓或议程推零 |
| SRC-DEEPSEEK | [同期 Git 主干](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-01&until=2023-11-03)有 6 条 BJT Git 时钟，固定初稿 `a4ba628d`、确切 [33B 卡](https://huggingface.co/deepseek-ai/deepseek-coder-33b-base/blob/fd806a62233f6e2c36dd2026e958c970ad948b76/README.md)，并核同期 `PublicEvent` 与公开 issue | 未完成 | 已证仓库披露，单个权重对外可见事件与独立公告仍待点查 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)和现行仓当窗点查；官方 Blog 11-01～04 exact CDX 空 | 受阻 | 缺 11-02 原始公告或同期目录，本窗不称零 |
| SRC-TENCENT-HUNYUAN | 按用户指令继续暂停 | 受阻 | 授权边界；只在明确解除暂停后恢复，不据此声明覆盖。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)和[主干近窗](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-11-01&until=2023-11-03)有 13 条本窗 Git 时钟；#118 此窗合并，#131/#140 [公开提案 head 已核](../_sources/daily-20231103/DISCOVERY.md#机构旧档与-chatglm3-原始提案) | 受阻 | #118 首提案已在前窗，后两项不算本窗合并；技术选择待独立，Research 需要同期目录或直接发布 |
| SRC-BYTEDANCE-SEED | [2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 的 11 个具名实体逐条按北京时间筛，无 11-02；[正反序、单条页复核](../_sources/daily-20231103/DISCOVERY.md#日源差额与榜题补检) | 受阻 | `total=12`；定位为倒序位置 0／正序位置 11 无实体；不把排序位置当第 12 项日期 |
| SRC-BAIDU-ERNIE | [ERNIE 技术 Blog](https://ernie.baidu.com/blog/zh/)及 [PaddlePaddle/ERNIE 近窗](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2023-11-01&until=2023-11-03)无落窗提交组；[官方季度信息](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-third-quarter-2023-results)回指 4.0 的 10 月发布 | 受阻 | 确定既有 4.0 不重复；仍缺同期技术档或 API 变更新增原件 |
| SRC-XIAOMI-MIMO | [MiMo 官方模型/技术报告](https://github.com/XiaomiMiMo/MiMo)首批日期 2025 | 不适用 | 不外推至 2023 其他小米研究 |
| SRC-MINIMAX | [官方 Research Blog](https://www.minimax.io/blog)与旧中文 blog 11-01～04 exact CDX 空；官方语音模型回顾只给 2023 年 11 月服务月份 | 受阻 | 不能落到 11-02，须带该日的原公告、目录或对应模型原件 |
| SRC-ARXIV | [同期 cs/new 原榜](https://web.archive.org/web/20231102010932id_/https://arxiv.org/list/cs/new)显示 11-02，单页 510 行；另份完整回放及三分组在[发现记录](../_sources/daily-20231103/DISCOVERY.md) | 未完成 | 原榜已完整恢复；主题题摘、早稿与修订对照继续 |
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

公开事件索引出现同仓 `PublicEvent` 于 `2023-11-02T14:48:15Z`、`14:58:20Z`；[开发者同期 issue #3](https://github.com/deepseek-ai/DeepSeek-Coder/issues/3)提供本窗交叉边界。原始 [初稿 README](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-Coder/a4ba628dfdc2e56f1fd6cdd86df103ce4d3df73e/README.md)和确版 33B 卡能定位项目级语料、原公开的 16K 与填中目标。本次仅收仓库披露与可查接口，不宣称所有 checkpoint 同时首次公开或模型在 16K 的有效能力。与 2024 论文实验不合并。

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

## 5. 缺口与下一步

- #34 DEIS-SN、#82 分层 Decision Transformer 保留已列日期作为 arXiv 事件；[同核心早稿](../_sources/daily-20231103/CALIBRATION.md)含所涉对照，不能作为本窗首次公开的正面证据或 Books。取得当时附件确版、公开可见日期，或能定位本次确版独有的新证据后定点核查，不改变已有候选记录的日期。
- 首批与后半榜的[发现记录](../_sources/daily-20231103/DISCOVERY.md#确版反例与机构差分)记录 CPU 推理、图像文本接口、T5 外推、Energy Transformer 与 ChatGLM3 的确版证据、CodeFusion 撤回排除；需独立校准后定候选。#479 不再请求已撤回正文；剩余修订按具名停点处理。作者不能签 §6。
- [第二批定点](../_sources/daily-20231103/CALIBRATION.md#第二批定点量化执行文本接口和外推)和当前正文记录了 #190/#233/#253 的窄处置；要另核实际落稿。#349 只在其新表的公开可见记录或确版独特差额到达时重开。其余同批主题没有按这些定点一并验收。
- [四项定点](../_sources/daily-20231103/DISCOVERY.md#四项原稿与会稿对照)确认 #83/#252 的标准证据，新增正文待非作者回看；#77/#80 各有同题论坛线索，暂不计首发、不改旧候选日期。
- [续跑五项首轮独立回执](../_sources/daily-20231103/CALIBRATION.md#续跑五项独立准入与原件复核)覆盖 #55/#103/#171/#197/#246 与 #183 早会稿；五项实际落稿已核，不重做。#121 单机 FedAvg 控制器对照仍需排除抽核。#189/#260 分别需确切会稿可见记录或可判的新版差额，现不计作本窗新增。
- [榜题补检](../_sources/daily-20231103/DISCOVERY.md#日源差额与榜题补检)已定位 #232 的音频编辑反例、#442 的证明口径、#505 的删列反侧，送独立准入/重要修订核查；#206 早讲稿、#439 教学数据出处、#162 Distil-Whisper 已由本窗前公共仓稿覆盖，交抽核。#224 同题会稿可读但公开钟未恢复，不能以 allocator 确版价值代日期，若获同稿可见日或实质新差额再送 Ch28 写入判断。仍需检查具名主题中未处理的 Cross／Replacement 条目与高信号排除，不重读无关全榜。
- GVIL [v1](https://arxiv.org/abs/2311.00047v1)的官方榜日期已确认；[10 月公开推送及正文差额](../_sources/daily-20231103/DISCOVERY.md#gvil-早公开与正文差额)确认项目页早已披露主结果，不能重收。只待独立判断 §5.4 诱导物对照、Appendix A 排除 N/A 的非等频检验能否单独改变评价；有带这些分析的同期早全文才重开早稿核对。暂不入候选或 Books。
- Yi Base 独立复核处置：官方日级发布已定位；[两版配置与厂商榜单](../_sources/daily-20231103/DISCOVERY.md#yi-两款基座发布核查)暂仅作为发布背景，不列机制候选。若有同期公开下载的直接冲突证据，只重开对应制品的日期，不转移到别日报。Google COSP/USP 已对旧 ACL、`2305.14926v2` 的图表，仅需独立核本窗解读排除口径。
- ChatGLM3 [#131/#140 初提案](../_sources/daily-20231103/DISCOVERY.md#机构旧档与-chatglm3-原始提案)分别交独立核：前者是多轮训练监督接口拟入选，后者是模板文档歧义纠错，不是 tokenizer 修改。只接受当时提案 head 或有时钟的必要实现证据；不得借后日合并作本日验证。
- 日级机构外部缺档按 §2 隔离，以具名本日官方发布/同期目录恢复；Seed 缺一实体，只有取得含公开日期的第 12 条才关闭覆盖缺口；混元不恢复。

## 6. 复核

[首批独立核查](../_sources/daily-20231103/CALIBRATION.md)覆盖主表九项：七项必要证据有界通过，两项存在同核心公开时钟缺口；另有四项定点，但未覆盖全来源、其余标题和排除项，也未签全日。本报告仍进行中。

[续跑五项独立核查](../_sources/daily-20231103/CALIBRATION.md#续跑五项独立准入与原件复核)完成五项确版的准入、必要证据与采用边界核对，并抽核一个重复事件。非作者 `Codex / root` 在作者落稿后核对 §3/§4：保留 parity 的识别／生成边界、BLIP 及选帧阶段、PaLM 2 两前提内变量而非换整句、PIXEL 的 UDP 词对齐条件、希伯来语小词表的分项反向。五项处置与局部回执一致，未改 Books；不代其他批次或整日验收。

本次 V3 结构检查、42 项日期窗口测试及本次三个文件的 diff 空白检查通过；报告仍为进行中。
