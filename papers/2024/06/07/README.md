# Daily Research — 2024-06-07

**规范：** V3
**窗口：** 2024-06-06 ～ 2024-06-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:39:41+08:00

## 1. 结论

- Block Transformer 让全局因果路径持有粗粒度的历史 KV，局部 token KV 只在当前块驻留。Ch18 接入这条训练和解码分工，相近质量的实测前沿仍需计参数、块宽和近饱和 batch。Llumnix 的迁移先拷历史、再切换控制权，已由现有运行边界覆盖，本日证据仅报告。
- 六个重要修订按前后版实证处理。QJL 的 Query／Key 非对称估计需要独立验范数与投影代价。VTC v2 把租户权重和长度预测引入服务计账，理论最坏界不因预测改善。工件中，Qwen2 的固定依赖和 CogVLM2 的输入批契约各有精确 PR；模型正文、权重可用和运行性能另由对应证据判定。
- 原榜 880 个唯一身份。逐项证据表 53 家族，其中 36 New、9 Cross、6 重要修订、2 工程工件。20 深入、33 标准，1 项整合、52 项仅报告，余下历史原件缺口见 §5。整日报独立终审通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml)、[API 历史](https://developers.openai.com/api/docs/changelog)、[Python 发行](https://pypi.org/pypi/openai/json)。 | 已检查 | 1.31.1／1.31.2 当窗确有工件，仅测试与版本差。GPT-4 SAE 可证可读正文和精确 arXiv 在后窗；RSS 日期不作公开时刻。 |
| SRC-ANTHROPIC | [Research 与 News](https://www.anthropic.com/news)、[API](https://platform.claude.com/docs/en/release-notes/overview)与 [Python 发行](https://pypi.org/pypi/anthropic/json)。 | 受阻 | 可读近邻为 05-30 Tools GA、06-20 Sonnet，目标窗无 SDK 首文件。同期完整研究目录回放未恢复，保留历史缺口。 |
| SRC-GOOGLE-AI | [DeepMind 论文 p4–5](https://deepmind.google/research/publications/page/4/)、[博客 p9](https://deepmind.google/blog/page/9/)、[Google Research 06 月](https://research.google/blog/2024/06/)、[2024 年论文](https://research.google/pubs/?category=2024)、[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)。 | 受阻 | 可见的月级及年级目录不能验全部本日日线。软件工程原文标 June 6，但可核原文捕获为 17:23:38Z，日期角色待同期原证。既有指定 Google OpenReview 停止。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[Engineering 06 月](https://engineering.fb.com/2024/06/)、[Llama 3 #135](https://github.com/meta-llama/llama3/pull/135)、[Cookbook 原 commit](https://github.com/meta-llama/llama-cookbook/commit/d5b67ab4e7a89cd0b7ff00ea8b94e9120ed76cb2)。 | 受阻 | #135 实际合并但为旧检查点入主线。RAFT 分支 exact d5b 已由公开 PushEvent 绑定；只是评估教程和对照契约，未新增闭合机制。同期 FAIR 完整目录未恢复。 |
| SRC-QWEN | [官方博客 p7](https://qwenlm.github.io/page/7/)、[当窗 #478](https://github.com/QwenLM/Qwen3/pull/478)、[续项 #479](https://github.com/QwenLM/Qwen3/pull/479)、[Qwen2 正文原回放](https://web.archive.org/web/20240606161711id_/https://qwenlm.github.io/blog/qwen2/)。 | 已检查 | 同族首方 main 的软件环境与推理示例差分当窗可证。正文可读回放及已定点公开权重线索属相邻窗，不从仓中的现成链接推权重时点。 |
| SRC-DEEPSEEK | [首方](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/)和 [V2](https://github.com/deepseek-ai/DeepSeek-V2)、[Coder](https://github.com/deepseek-ai/DeepSeek-Coder)目标主线。 | 已检查 | 该公开 Git 范围无当窗提交、API 日志无当窗可核版本。仅限已检查入口。 |
| SRC-MOONSHOT | [平台日志](https://platform.kimi.com/blog/posts/changelog)、[技术博客](https://platform.kimi.com/blog)、[Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook)目标主线及具名历史站定位。 | 受阻 | 现有日志和可见仓未见目标窗条目，完整历史技术目录未恢复。 |
| SRC-TENCENT-HUNYUAN | 全源及可识别同身份延续用户停止。 | 受阻 | 未访问，恢复须明确授权。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布日志](https://docs.z.ai/release-notes/new-released)、[GLM-4](https://github.com/zai-org/GLM-4)、[CogVLM2 #85 原始公开 PR](https://github.com/zai-org/CogVLM2/pull/85)、[ChatGLM3](https://github.com/zai-org/ChatGLM3)与 [CogVLM](https://github.com/zai-org/CogVLM)精确分支。 | 受阻 | 证实 #85 当窗批处理示例。历史完整 Research 日目录未恢复，主仓与原 PR 阳性另列。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)、[官方 2024 分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true)、[火山 2024 归档](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 论文 19+18+10=47/52，博客 2/31，继续为空。返回的可见条目无当窗可证发布，缺失数量不能转成当日阳性。 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)、[千帆官方变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[Paddle ERNIE](https://github.com/PaddlePaddle/ERNIE/releases)、[erniebot](https://pypi.org/pypi/erniebot/json)及 [qianfan](https://pypi.org/pypi/qianfan/json)。 | 受阻 | 此窗无两 SDK 首文件，0.3.15 17:35:44Z 属后窗；现代博客没有覆盖本日的同期目录。 |
| SRC-XIAOMI-MIMO | [MiMo 原项目](https://mimo.xiaomi.com/)与 [2025 精确报告](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 本窗早于该研究项目。 |
| SRC-MINIMAX | [英文末页](https://www.minimax.io/api/news?page=9&locale=en)、[中文末页](https://www.minimaxi.com/api/news?page=9&locale=zh)到 p10 空、[技术博客](https://agent.minimax.io/docs/techblog)。 | 受阻 | 可读现有入口未到 06-06 同期，未认证对应历史目录。 |
| SRC-ARXIV | [早原榜](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new)与[后原榜](https://web.archive.org/web/20240606095117id_/https://arxiv.org/list/cs/new)内标 Thursday 6 June；再核 [OAI](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-06-06&until=2024-06-06&set=cs)与 DOI 注册。 | 已检查 | 442 New／72 Cross／366 Replacement，共 880 个唯一 ID。OAI/DOI 各按本身日期含义；完整首发位置以原榜为准，替代宽分类入口并不新增一轮。 |
| 表外：[GitHub公开事件](https://www.gharchive.org/) | 只定点已识别主仓、PR、分支在当窗的公开事件；用有时间和对应 head 的 GitHub 原 PR 复核。 | 已检查 | #85 的精确补项成立。原小时文件部分超时仅为下载缺口，未拿其截断区间证明空。其他角色只据已证日期与差分。 |
| 表外：[PyPI](https://pypi.org/) | openai、anthropic、erniebot、qianfan 的首上传文件与 GitHub tag/实际差分。 | 已检查 | OpenAI 两项当窗、其后首文件留下一日报；所核制品元数据不代表服务器变化。 |

[实际来源和日期回执](../_sources/daily-20240607/SOURCE_EVIDENCE.md) · [原榜、精确版本和代表排除](../_sources/daily-20240607/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Contextual Counting: A Mechanistic Study of Transformers on a Quantitative Task](https://arxiv.org/html/2406.02585v1) | 2024-06-06 | 训练分布内的计数正确性无法区分不同解。对缩短序列和减少区域各自打破任务训练相关性。 3+2+2=7 | 深入完成 | 仅报告 |
| [ACCO: Accumulate while you Communicate, Hiding Communications in Distributed LLM Training](https://arxiv.org/html/2406.02613v1) | 2024-06-06 | 分两段累积梯度换通信覆盖但改变更新契约。分开等待、预测参数和同步基线。 3+2+2=7 | 深入完成 | 仅报告 |
| [Adaptive Layer Splitting for Wireless LLM Inference in Edge Computing: A Model-Based Reinforcement Learning Approach](https://arxiv.org/html/2406.02616v1) | 2024-06-06 | 无线端云切层需要跟踪资源变化。按实际通信与终端算力变化对比分割边界。 2+2+2=6 | 标准完成 | 仅报告 |
| [Progressive Inference: Explaining Decoder-Only Sequence Classification Models Using Intermediate Predictions](https://arxiv.org/html/2406.02625v1) | 2024-06-06 | 逐层读出可评估判断何时出现。对比同前向中间读出与多次扰动结果。 2+2+2=6 | 标准完成 | 仅报告 |
| [Block Transformer: Global-to-Local Language Modeling for Fast Inference](https://arxiv.org/html/2406.02657v1) | 2024-06-06 | 全局块 KV 和局部 token KV 分开驻留。让固定 subword 块形成全局表示，再由局部因果 decoder 细化。 3+3+2=8 | 深入完成 | 整合 `MODEL-DECODER-ONLY` [Ch18 内部预测粒度可以不同于输出粒度](../../../../books/part-02-model/18-decoder-only.md#内部预测粒度可以不同于输出粒度) |
| [iQRL -- Implicitly Quantized Representations for Sample-efficient Reinforcement Learning](https://arxiv.org/html/2406.02696v1) | 2024-06-06 | 隐式量化的状态化控制同时受表示与样本量约束。区分潜状态离散容量和训练策略的实际收益。 2+2+2=6 | 标准完成 | 仅报告 |
| [Textless Acoustic Model with Self-Supervised Distillation for Noise-Robust Expressive Speech-to-Speech Translation](https://arxiv.org/html/2406.02733v1) | 2024-06-06 | 语音风格嵌入使用噪声对照而非整体音频损失。分清风格、译文与抗噪复原。 2+2+2=6 | 标准完成 | 仅报告 |
| [Multi-layer Learnable Attention Mask for Multimodal Tasks](https://arxiv.org/html/2406.02761v1) | 2024-06-06 | 多模态 attention mask 在层间可学习。对于指定跨模态路径分别学习 mask 及层间作用。 2+2+2=6 | 标准完成 | 仅报告 |
| [Chain of Agents: Large Language Models Collaborating on Long-Context Tasks](https://arxiv.org/html/2406.02818v1) | 2024-06-06 | 多段阅读链要核串联信息损失。分段 worker 消化到 manager 汇总，重点检验证据保留。 2+2+2=6 | 标准完成 | 仅报告 |
| [Exact Conversion of In-Context Learning to Model Weights](https://arxiv.org/html/2406.02847v1) | 2024-06-06 | ICL 固定前缀转换区分线性与软最大。将线性 attention 前缀纳入额外项，普通 attention 仍为近似。 3+2+2=7 | 深入完成 | 仅报告 |
| [PLaD: Preference-based Large Language Model Distillation with Pseudo-Preference Pairs](https://arxiv.org/html/2406.02886v1) | 2024-06-06 | 蒸馏选择候选偏好和学生自身分布。把教师伪偏好与普通目标序列蒸馏分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [HYDRA: Model Factorization Framework for Black-Box LLM Personalization](https://arxiv.org/html/2406.02888v1) | 2024-06-06 | 外部个性化可封装为检索与本地适配两段。冻结黑箱基座，拆历史检索与个性预测修正。 2+2+2=6 | 标准完成 | 仅报告 |
| [Scaling Laws for Reward Model Overoptimization in Direct Alignment Algorithms](https://arxiv.org/html/2406.02900v1) | 2024-06-06 | 直接偏好法的拟合继续改善也可过优化。独立生成和 KL 漂移不能用训练 pair 排序替代。 3+2+2=7 | 深入完成 | 仅报告 |
| [Open Grounded Planning: Challenges and Benchmark Construction](https://arxiv.org/html/2406.02903v1) | 2024-06-06 | 良性开放规划评测把有依据目标与完整次序分开。实际输出检验限定固定模拟描述和人评协议。 2+2+2=6 | 标准完成 | 仅报告 |
| [Visual-Text Cross Alignment: Refining the Similarity Score in Vision-Language Models](https://arxiv.org/html/2406.02915v1) | 2024-06-06 | 视觉文本检索以局部匹配修正总体相似。单列全局相似、局部对齐和实际排序变化。 2+2+2=6 | 标准完成 | 仅报告 |
| [Rethinking Spiking Neural Networks as State Space Models](https://arxiv.org/html/2406.02923v1) | 2024-06-06 | 时序脉冲和连续状态映射须按动力学条件比较。分开脉冲字与状态序列的卷积和训练双路径。 2+2+2=6 | 标准完成 | 仅报告 |
| [Addressing Index Collapse of Large-Codebook Speech Tokenizer with Dual-Decoding Product-Quantized Variational Auto-Encoder](https://arxiv.org/html/2406.02940v1) | 2024-06-06 | 乘积量化加双解码可分检码利用和音频表征。大总码本的选择率与重建／下游效用分别看。 2+2+2=6 | 标准完成 | 仅报告 |
| [PrE-Text: Training Language Models on Private Federated Data in the Age of LLMs](https://arxiv.org/html/2406.02958v1) | 2024-06-06 | 联邦私有语料与可共享训练文字之间需要独立预算。采用发布方合成训练的角色和可审计隐私口径。 3+2+2=7 | 深入完成 | 仅报告 |
| [Adversarial Moment-Matching Distillation of Large Language Models](https://arxiv.org/html/2406.02959v1) | 2024-06-06 | 语言蒸馏可比较轨迹分布的矩与逐 token 目标。把学生访问状态和教师条件分开计。 2+2+2=6 | 标准完成 | 仅报告 |
| [Quantifying Task Priority for Multi-Task Optimization](https://arxiv.org/html/2406.02996v1) | 2024-06-06 | 任务优先关系的梯度估计需看保留原任务的对照。划分估计关系和用该关系控制优化的两个阶段。 2+2+2=6 | 深入完成 | 仅报告 |
| [Towards Detecting LLMs Hallucination via Markov Chain-based Multi-agent Debate Framework](https://arxiv.org/html/2406.03075v1) | 2024-06-06 | 文档事实核查对可取证据和模型一致分别计。采用良性断言与公开检索，定义每项判断边界。 2+2+2=6 | 标准完成 | 仅报告 |
| [Computational Limits of Low-Rank Adaptation (LoRA) for Transformer-Based Models](https://arxiv.org/html/2406.03136v1) | 2024-06-06 | 低秩更新的计算界取决于表示尺度。分开理论范数条件、目标路径和真实训练复杂性。 3+2+2=7 | 深入完成 | 仅报告 |
| [Tiny models from tiny data: Textual and null-text inversion for few-shot distillation](https://arxiv.org/html/2406.03146v1) | 2024-06-06 | 少样本蒸馏图像的准备开销不可略去。拆可变任务合成数据及小模型的部署成本。 2+2+2=6 | 标准完成 | 仅报告 |
| [Aligning Transformers with Weisfeiler-Leman](https://arxiv.org/html/2406.03148v1) | 2024-06-06 | 图 Transformer 的 WL 表达性要绑定位置属性。分开可表达的图同构类与实际任务。 2+2+2=6 | 标准完成 | 仅报告 |
| [Global Clipper: Enhancing Safety and Reliability of Transformer-based Object Detection Models](https://arxiv.org/html/2406.03229v1) | 2024-06-06 | 对象检测对非故意故障的拒绝与正常性能分证。比较裁剪保护的固定噪声人口和原任务效用。 2+2+2=6 | 深入完成 | 仅报告 |
| [Fine-Grained Causal Dynamics Learning with Quantization for Improving Robustness in Reinforcement Learning](https://arxiv.org/html/2406.03234v1) | 2024-06-06 | 解耦动态变量的粒度改善需在控制台架重测。分别观察表示量化、图结构和估计。 2+2+2=6 | 标准完成 | 仅报告 |
| [Llumnix: Dynamic Scheduling for Large Language Model Serving](https://arxiv.org/html/2406.03243v1) | 2024-06-06 | 生成未结束的请求可逐阶段搬移已写 KV。目的方先为每阶段分配，最终停止来源并转移执行。 3+3+2=8 | 深入完成 | 仅报告 |
| [FusionBench: A Comprehensive Benchmark of Deep Model Fusion](https://arxiv.org/html/2406.03280v1) | 2024-06-06 | 参数融合要在同输出身份上测任务交叉。保同基座合并、功能清单与单模型上界。 2+2+2=6 | 标准完成 | 仅报告 |
| [Audio Mamba: Bidirectional State Space Model for Audio Representation Learning](https://arxiv.org/html/2406.03344v1) | 2024-06-06 | 长音频表示的双向 SSM 另验输入分辨率与实时时延。拆开分类表现和 encoder 的显存/吞吐。 2+2+2=6 | 标准完成 | 仅报告 |
| [IrokoBench: A New Benchmark for African Languages in the Age of Large Language Models](https://arxiv.org/html/2406.03368v1) | 2024-06-06 | 低资源语言评测须绑定译制流程和语言群。分别看语言、任务与提示模板交互。 2+2+2=6 | 标准完成 | 仅报告 |
| [Log Parsing with Self-Generated In-Context Learning and Self-Correction](https://arxiv.org/html/2406.03376v1) | 2024-06-06 | 良性日志解析分开样本生成、模板纠错与实时更新。以结构模板和变量边界检验转换。 2+2+2=6 | 标准完成 | 仅报告 |
| [LW-DETR: A Transformer Replacement to YOLO for Real-Time Detection](https://arxiv.org/html/2406.03459v1) | 2024-06-06 | 实时目标检测把窗口结构和其它部署消融分开。比固定视觉对照的 backbone、投影与实例配置。 2+2+2=6 | 深入完成 | 仅报告 |
| [SpikeZIP-TF: Conversion is All You Need for Transformer-based SNN](https://arxiv.org/html/2406.03470v1) | 2024-06-06 | 脉冲表达替换 softmax 和归一也须绑定数值范围。比较转换后的质量与硬件成本条件。 2+2+2=6 | 标准完成 | 仅报告 |
| [QJL: 1-Bit Quantized JL Transform for KV Cache Quantization with Zero Overhead](https://arxiv.org/html/2406.03482v1) | 2024-06-06 | QJL 把 Key 的方向草图和幅度分开。非对称 Query 路径有条件估计注意力分数，Value 另设编码。 3+3+2=8 | 深入完成 | 仅报告 |
| [Grokking Modular Polynomials](https://arxiv.org/html/2406.03495v1) | 2024-06-06 | 模乘和多项式的机制需要独立解析对照。从单一加法电路拓展到可控有限域条件。 2+2+2=6 | 标准完成 | 仅报告 |
| [Wings: Learning Multimodal LLMs without Text-only Forgetting](https://arxiv.org/html/2406.03496v1) | 2024-06-06 | 多模态粗粒度注意变化不等文字保持。用额外视觉、文字支路分别探三组人口。 3+2+2=7 | 深入完成 | 仅报告 |
| [Less Peaky and More Accurate CTC Forced Alignment by Label Priors](https://arxiv.org/html/2406.02560v1) | 2024-06-06 | CTC 对齐应看边界而非只有转写正确。以标签先验降低过尖路径并检验 forced alignment。 2+2+2=6 | 标准完成 | 仅报告 |
| [Gated Low-rank Adaptation for personalized Code-Switching Automatic Speech Recognition on the low-spec devices](https://arxiv.org/html/2406.02562v1) | 2024-06-06 | 低算力语音切换把说话者适配与共享参数拆开。比较固定底座和按门控 LoRA 选择。 2+2+2=6 | 标准完成 | 仅报告 |
| [Symmetric Kernels with Non-Symmetric Data: A Data-Agnostic Learnability Bound](https://arxiv.org/html/2406.02663v1) | 2024-06-06 | 对称 kernel 的可学习性还依赖训练数据不对称。以有界谱和方向结构约束学习收益。 2+2+2=6 | 标准完成 | 仅报告 |
| [You Only Accept Samples Once: Fast, Self-Correcting Stochastic Variational Inference](https://arxiv.org/html/2406.02838v1) | 2024-06-06 | 单样本变分优化把估计方差移到接受和停止规则。比较 Monte Carlo 样本成本和成功停机质量。 2+2+2=6 | 标准完成 | 仅报告 |
| [USM RNN-T model weights binarization](https://arxiv.org/html/2406.02887v1) | 2024-06-06 | USM 语音权重二值化需把误差分解到具体模型组件。比较全精度、2 bit、binarization 的训练和 WER。 2+2+2=6 | 标准完成 | 仅报告 |
| [Achieving Near-Optimal Convergence for Distributed Minimax Optimization with Adaptive Stepsizes](https://arxiv.org/html/2406.02939v1) | 2024-06-06 | 分布式 minimax 的步长需跟踪各 worker 差，直接合用局部值会失败。把非收敛反例与修正条件分别读。 2+2+2=6 | 标准完成 | 仅报告 |
| [High-Dimensional Kernel Methods under Covariate Shift: Data-Dependent Implicit Regularization](https://arxiv.org/html/2406.03171v1) | 2024-06-06 | kernel 分布变动使同训练评估精度可失效。分析隐式正则的协变量及维数条件。 2+2+2=6 | 标准完成 | 仅报告 |
| [Relaxed Quantile Regression: Prediction Intervals for Asymmetric Noise](https://arxiv.org/html/2406.03258v1) | 2024-06-06 | 不对称噪声时等尾分配未必给最好区间。放开两尾概率并分开区间宽和局部覆盖。 2+2+2=6 | 标准完成 | 仅报告 |
| [The PESQetarian: On the Relevance of Goodhart's Law for Speech Enhancement](https://arxiv.org/html/2406.03460v1) | 2024-06-06 | 音质代理的高分可与盲听背离。分别比较增强指标、干扰与完整听感。 3+2+2=7 | 深入完成 | 仅报告 |
| [SqueezeLLM: Dense-and-Sparse Quantization](https://arxiv.org/html/2306.07629v4) | 2024-06-06 | SqueezeLLM v4 补极低位和同尺寸基线的反例。不重记稠密加稀疏量化，新增 QuIP/OmniQuant 工作点。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Gated Linear Attention Transformers with Hardware-Efficient Training](https://arxiv.org/html/2312.06635v5) | 2024-06-06 | GLA v5 扩召回强度对照。保旧物化与不物化内核，补真任务事实检索工作点。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Fairness in Serving Large Language Models](https://arxiv.org/html/2401.00588v2) | 2024-06-06 | VTC v2 增服务等级权重与预计输出长度账本。租户权重、先计未来成本和已交付服务量三者分责。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Linear Transformers with Learnable Kernel Functions are Better In-Context Models](https://arxiv.org/html/2402.10644v2) | 2024-06-06 | ReBased v2 新增真实任务一例评测及检索定位对照。保持旧核映射和合成 MQAR，分开准确率与实际注意证据。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Are More LLM Calls All You Need? Towards Scaling Laws of Compound Inference Systems](https://arxiv.org/html/2403.02419v2) | 2024-06-06 | 更多调用 v2 增事实核验任务的失败切片。保已知非单调总体，增 AVERITEC 对照及难度预测条件。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [How do Transformers perform In-Context Autoregressive Learning?](https://arxiv.org/html/2402.05787v2) | 2024-06-06 | 自回归上下文学习 v2 新增 softmax／MLP 深度反侧。区分已有线性解和全 Transformer 的有限训练行为。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Qwen2：CUDA12.1 入口和已固定的依赖](https://github.com/QwenLM/Qwen3/pull/478) | 2024-06-06 | 把 Qwen2 的启动示例与实际固定的 CUDA、Transformers 和 vLLM 环境绑定。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CogVLM2：将图文样本组为 CLI batch](https://github.com/zai-org/CogVLM2/pull/85) | 2024-06-06 | 多样本 CLI 的右 padding、图像配对及输出截取要照接口分别验。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [Contextual Counting: A Mechanistic Study of Transformers on a Quantitative Task](https://arxiv.org/html/2406.02585v1)

[原榜 New #12](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item12)，精确版 `2406.02585v1`。§§2.2、3.2–3.6/Figs.2–5 原合成计数任务可学到不同候选算法，训练内同样准确，但缩短序列、减少区域分别让相反的解失效。RoPE 和无位置编码的数据表现是特定构造，测量相关性不代表任意大模型的唯一内部计数机制。 仅报告。

### [ACCO: Accumulate while you Communicate, Hiding Communications in Distributed LLM Training](https://arxiv.org/html/2406.02613v1)

[原榜 New #31](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item31)，精确版 `2406.02613v1`。§§3–6/App.A.2 比较把一个 batch 分阶段、延后更新及前瞻参数来重叠通信，与重新排期通常同步算法的语义分开。对照梯度近似误差、收敛与通信压力对应。TinyStories、GPT-Neo 125M 和 SFT 人口成果不等任意拓扑满覆盖或无状态代价。 仅报告。

### [Adaptive Layer Splitting for Wireless LLM Inference in Edge Computing: A Model-Based Reinforcement Learning Approach](https://arxiv.org/html/2406.02616v1)

[原榜 New #34](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item34)，精确版 `2406.02616v1`。模型与实施段分别给定终端资源、传输和优化决策，模型式 RL 本身与真实在线实验分开。单场景 latency、能耗或在测试中切层不能覆盖任意网络条件，需核状态观测、连续负载和切换开销。 仅报告。

### [Progressive Inference: Explaining Decoder-Only Sequence Classification Models Using Intermediate Predictions](https://arxiv.org/html/2406.02625v1)

[原榜 New #38](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item38)，精确版 `2406.02625v1`。§§3.1–3.2.2、4–5 分开针对 decoder-only 分类的单前向与重复输入方式，检验有限评测人口中的归因和扰动。读出变化不自动给因果必要性、生成普适途径或同一预算。 仅报告。

### [Block Transformer: Global-to-Local Language Modeling for Fast Inference](https://arxiv.org/html/2406.02657v1)

[原榜 New #53](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item53)，精确版 `2406.02657v1`。§§2.1–2.4/Fig.1/Table 1 与 §§3.2–3.4/Table 2/Figs.2–3 分开 block prefill 和块内解码。先前已完成块只在粗层建全历史 KV。等参数、相近效果和近饱和 batch 三者不能混用，部分相近效果比较用了约 2–3 倍参数，H100 路径和块宽约束吞吐。部分 prompt padding 进入 block 表示，App.H 的训练修订在高规格量测未普遍用。实际书稿只提这条缓存责任和验收。 整合 `MODEL-DECODER-ONLY` [Ch18 内部预测粒度可以不同于输出粒度](../../../../books/part-02-model/18-decoder-only.md#内部预测粒度可以不同于输出粒度)。

### [iQRL -- Implicitly Quantized Representations for Sample-efficient Reinforcement Learning](https://arxiv.org/html/2406.02696v1)

[原榜 New #56](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item56)，精确版 `2406.02696v1`。§§3–5/Table 1 在指定良性模拟比较 FSQ 级数、码容量与学习表现。分箱、价值预测和探索样本彼此有代价，受测控制样本效率不推真实行动稳定或相同分布的普遍结论。 仅报告。

### [Textless Acoustic Model with Self-Supervised Distillation for Noise-Robust Expressive Speech-to-Speech Translation](https://arxiv.org/html/2406.02733v1)

[原榜 New #70](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item70)，精确版 `2406.02733v1`。§§3.1–3.3、4.1–4.2、5 在表达性 S2ST 对比原 PRETSSEL 和自蒸馏。输入噪声和语言域变化时分别验证译文内容与风格，主观听感不保证文本保真或泛化。 仅报告。

### [Multi-layer Learnable Attention Mask for Multimodal Tasks](https://arxiv.org/html/2406.02761v1)

[原榜 New #83](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item83)，精确版 `2406.02761v1`。§§3.1–3.4、4 比较普通遮罩与可学注入模块，视对照面覆盖视觉任务。额外控制结构、训练与推理成本都要保留，不能由模型得分推 mask 自然解释。 仅报告。

### [Chain of Agents: Large Language Models Collaborating on Long-Context Tasks](https://arxiv.org/html/2406.02818v1)

[原榜 New #114](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item114)，精确版 `2406.02818v1`。§§3.1–3.3、4.1–4.2、5 Fig.1/Tables 2–3 只采用良性文档 QA、摘要中的文本传递。工作分段和悄然丢失早段证据由查询放置和预算控制；模型调用串行化与总 token、latency 分别计，LLM 参与不改变来源引用责任。 仅报告。

### [Exact Conversion of In-Context Learning to Model Weights](https://arxiv.org/html/2406.02847v1)

[原榜 New #128](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item128)，精确版 `2406.02847v1`。§§4.1–4.5、5–6 在已知核条件和位置处理后，可把固定演示编码到线性前向。软最大只经核近似，GPT‑2 原试验的近似输出偏差和小模型训练损失分别观察，不当任意 prompt 等价、免费适配或缓存身份替代。 仅报告。

### [PLaD: Preference-based Large Language Model Distillation with Pseudo-Preference Pairs](https://arxiv.org/html/2406.02886v1)

[原榜 New #150](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item150)，精确版 `2406.02886v1`。§§4.1–4.3、5 比较教师和学生产出的候选及伪配对训练条件与 baselines；教师判断、候选采样和偏好数据量影响有效监督。受测语言任务不说明任意偏好已正确。 仅报告。

### [HYDRA: Model Factorization Framework for Black-Box LLM Personalization](https://arxiv.org/html/2406.02888v1)

[原榜 New #151](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item151)，精确版 `2406.02888v1`。§§3.1–3.4、4.1–4.5 在可见个性化数据切片对比检索重排、黑盒适配和局部学习器。独立用户、候选质量、上下文生命周期和服务成本要求仍在，原效用不认证隐私或权限。 仅报告。

### [Scaling Laws for Reward Model Overoptimization in Direct Alignment Algorithms](https://arxiv.org/html/2406.02900v1)

[原榜 New #158](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item158)，精确版 `2406.02900v1`。§§3.1–3.4/Figs.1–5 对 DPO/IPO/SLiC 固定采样与评价人口，报告 held-out 赢率、KL、同 epoch 曲线、字数修正与训练偏好指标。不同 judge 或目标任务引起总体偏差，训练优化损失和真实质量不能同义化。与 SimPO 的相似教训来自不同方法与控制。 仅报告。

### [Open Grounded Planning: Challenges and Benchmark Construction](https://arxiv.org/html/2406.02903v1)

[原榜 New #160](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item160)，精确版 `2406.02903v1`。§§3.1–3.3、4、5 分开任务人口、计划每步完整性和上下文 grounding。只采用普通规划文本的对照，外部行动许可、实机执行或有害流程都不根据评分推定。 仅报告。

### [Visual-Text Cross Alignment: Refining the Similarity Score in Vision-Language Models](https://arxiv.org/html/2406.02915v1)

[原榜 New #167](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item167)，精确版 `2406.02915v1`。§§3–6 给视觉和文本的局部对应与测量协议；局部对齐成本与全局向量复用必须独立看。比较的候选池不同不宜直接移用精度。 仅报告。

### [Rethinking Spiking Neural Networks as State Space Models](https://arxiv.org/html/2406.02923v1)

[原榜 New #172](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item172)，精确版 `2406.02923v1`。§§3.1–3.4、4 对脉冲状态空间定义及受测任务，分别评估序列表示、训练与运行成本。只有固定离散和阻断条件下的可计算路径，未证另种芯片能效和等价训练。 仅报告。

### [Addressing Index Collapse of Large-Codebook Speech Tokenizer with Dual-Decoding Product-Quantized Variational Auto-Encoder](https://arxiv.org/html/2406.02940v1)

[原榜 New #178](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item178)，精确版 `2406.02940v1`。§§2.2、3.1–3.3、4/Tables 1–3 以低维分组乘积和双解码避免单通道重建只激活少数码本项。码覆盖、生成语音与识别读数不是同一内在指标，受原语音语料及码长度范围约束。 仅报告。

### [PrE-Text: Training Language Models on Private Federated Data in the Age of LLMs](https://arxiv.org/html/2406.02958v1)

[原榜 New #183](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item183)，精确版 `2406.02958v1`。§3.1/§4.1–4.3 区分设备本地观测、服务器可共享合成文本及不同部署方式。只采用隐私预算、参与人口、通信和统计效用的防护边界，有限协议保证不自动覆盖另外传输、原文记忆或重识别。 仅报告。

### [Adversarial Moment-Matching Distillation of Large Language Models](https://arxiv.org/html/2406.02959v1)

[原榜 New #184](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item184)，精确版 `2406.02959v1`。§§3.2–3.3、4.1–4.3 将知识蒸馏表成统计模仿，用所选分布特征在任务无关和指定任务分别对比。学生 rollout 与教师处理成本、真实语料、序列质量不能只留一个损失；触达分布外不由原实验保证。 仅报告。

### [Quantifying Task Priority for Multi-Task Optimization](https://arxiv.org/html/2406.02996v1)

[原榜 New #205](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item205)，精确版 `2406.02996v1`。§§4.1–4.4、5/Tables 1–3、5 分阶段测估计和受训损失，在 HRNet-18 和公开视觉任务检查共享容量变化。相邻任务效果同时受标签和已有架构影响，梯度作用代理不说明任务知识的唯一因果联系。 仅报告。

### [Towards Detecting LLMs Hallucination via Markov Chain-based Multi-agent Debate Framework](https://arxiv.org/html/2406.03075v1)

[原榜 New #247](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item247)，精确版 `2406.03075v1`。§§3.1–3.3.2、4 比较 claim 切分、检索和多次文字核验。相关检索、无答案的人口和多个判官共享偏差可导致多数一致但错误。额外请求成本与独立原证须同时验证。 仅报告。

### [Computational Limits of Low-Rank Adaptation (LoRA) for Transformer-Based Models](https://arxiv.org/html/2406.03136v1)

[原榜 New #273](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item273)，精确版 `2406.03136v1`。§§3–5 给细粒度复杂度模型下的 Q/V 与 Q/K/V 情形，区分有界范数的近似效率和高范围的下界假设。参数 rank、序列/embedding 维度和精度不能互换，不用定理推框架训练速度或可接受的实际模型误差。 仅报告。

### [Tiny models from tiny data: Textual and null-text inversion for few-shot distillation](https://arxiv.org/html/2406.03146v1)

[原榜 New #280](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item280)，精确版 `2406.03146v1`。§§3.1–3.3、5 在固定视觉少样本集以反演构造数据、对比学生和教师工作点；另计生成器准备、每个 episode 的开销和实际分类质量，多样性不随样本数普适上升。 仅报告。

### [Aligning Transformers with Weisfeiler-Leman](https://arxiv.org/html/2406.03148v1)

[原榜 New #281](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item281)，精确版 `2406.03148v1`。§§3.1–3.2、4.1–4.2、5 比较节点与邻接可识别位置编码，以及更高阶的工作成本。理论上能表达和数据集训练学到是两类命题，构造的 token 维数与运行代价不从一般化同阶等号推断。 仅报告。

### [Global Clipper: Enhancing Safety and Reliability of Transformer-based Object Detection Models](https://arxiv.org/html/2406.03229v1)

[原榜 New #321](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item321)，精确版 `2406.03229v1`。§§3–5.4 只采用公开的随机硬件误差假设、正常输入及防护质量评估。层敏感性、误差分布和裁剪副作用按指定模型作用域，未采纳生成脆弱性或复现办法。 仅报告。

### [Fine-Grained Causal Dynamics Learning with Quantization for Improving Robustness in Reinforcement Learning](https://arxiv.org/html/2406.03234v1)

[原榜 New #325](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item325)，精确版 `2406.03234v1`。§§3.2–3.4、4 在受控良性模拟把量化、图分解与后续学习放在同对照。从固定干预和任务信号得到的图关系不直接等现实世界因果或运行控制保证。 仅报告。

### [Llumnix: Dynamic Scheduling for Large Language Model Serving](https://arxiv.org/html/2406.03243v1)

[原榜 New #332](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item332)，精确版 `2406.03243v1`。§§4.2–4.4/Fig.6、5–6 分开源继续计算、目的预分配、最终切换、缺块与一方失败的终止。最终通过后来源释放并通知目的提交；复制中的块、请求结束与在途增长不能被调度器当作可用状态。作者硬件/合成及实测流量各有条件，不能广称透明无中断，Ch52/56 已有 owners。 仅报告。

### [FusionBench: A Comprehensive Benchmark of Deep Model Fusion](https://arxiv.org/html/2406.03280v1)

[原榜 New #349](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item349)，精确版 `2406.03280v1`。§§3.2–3.4、4.1–4.3 比较实际算法、任务覆盖及泛化/鲁棒任务，要求检查目标任务分布和基座参数兼容。共有框架比较可复用，没法由分数推出任意身份可融合。 仅报告。

### [Audio Mamba: Bidirectional State Space Model for Audio Representation Learning](https://arxiv.org/html/2406.03344v1)

[原榜 New #374](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item374)，精确版 `2406.03344v1`。§§2.1–2.2、3.1–3.5 用双向状态组合和频谱序列，比较 AST 和设计消融。双向意味着依赖未来音频，不等流式低延迟；训练前史和总帧率需对齐。 仅报告。

### [IrokoBench: A New Benchmark for African Languages in the Age of Large Language Models](https://arxiv.org/html/2406.03368v1)

[原榜 New #383](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item383)，精确版 `2406.03368v1`。§§3.1–3.5、4.1–4.2 按数据来源、语言与 few-shot 设立低资源评价，语言平均、引导文本和翻译人口都不同，不因分数被同表汇总而代表语料覆盖。 仅报告。

### [Log Parsing with Self-Generated In-Context Learning and Self-Correction](https://arxiv.org/html/2406.03376v1)

[原榜 New #385](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item385)，精确版 `2406.03376v1`。§§3.1–3.4、4 比较树归档、生成式 ICL 与模板匹配/变量抽象各环节。只采用已有正常日志和结构评测，不处理漏洞或攻击。新模板出现时检查误归并、真实标注和处理耗费。 仅报告。

### [LW-DETR: A Transformer Replacement to YOLO for Real-Time Detection](https://arxiv.org/html/2406.03459v1)

[原榜 New #423](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item423)，精确版 `2406.03459v1`。§§3.1–3.5、4.1–4.3/Figs.1–3/Table 1 在公开良性图像上分开窗口/全局注意、尺度投影与部署。COCO、TensorRT、精度参数及 shape 是测量约束，误检、高分辨率、实时部署要另验。 仅报告。

### [SpikeZIP-TF: Conversion is All You Need for Transformer-based SNN](https://arxiv.org/html/2406.03470v1)

[原榜 New #427](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item427)，精确版 `2406.03470v1`。§§3.1–3.3、4 分别看限步脉冲动态以及各运算近似。局部同能量代理、量化及任务精度不能证明任意硬件、连续梯度或实测速率相同。 仅报告。

### [QJL: 1-Bit Quantized JL Transform for KV Cache Quantization with Zero Overhead](https://arxiv.org/html/2406.03482v1)

[原榜 New #434](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item434)，精确版 `2406.03482v1`。§3.1/Algorithm 1 对每条 Key 留向量范数与随机投影符号，Query 在同投影中保连续值。Thm.3.6 的 softmax 扰动边界依赖范数、草图维度、上下文和失败概率；§3.2 给 Value 独立常规量化。§4 的量化模拟质量与 A100 80GB 的作者自定义 kernel 口径分开，统计时计符号包、幅度和共享投影的驻留，不承诺每元素一位、普遍无损或其他硬件净收益。永久采用位置需 Ch45 定点独核，本日报保证据。 仅报告。

### [Grokking Modular Polynomials](https://arxiv.org/html/2406.03495v1)

[原榜 New #441](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item441)，精确版 `2406.03495v1`。§§2–4 将已知求解的频谱、乘法映射和训练后表示对照。给定有限域与任务结构的解不提供任意表达的训练时钟或自然语言因果预测。 仅报告。

### [Wings: Learning Multimodal LLMs without Text-only Forgetting](https://arxiv.org/html/2406.03496v1)

[原榜 New #442](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item442)，精确版 `2406.03496v1`。§§2.1–2.2、3.1–3.3、4 提取图像前后注意偏移并以 rank-adapter/轻路由做补偿；分开纯文字、图文和已有基座回退比较。百余变体相关性、路由输出或单一总分不能推出独有因果位置；额外计算和前史训练必须计。 仅报告。

### [Less Peaky and More Accurate CTC Forced Alignment by Label Priors](https://arxiv.org/html/2406.02560v1)

[原榜 Cross #446](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item446)，精确版 `2406.02560v1`。§§2.2–2.4、3.2–3.4 区分普通 CTC 和加标签先验后的对齐路径。字符和帧错误口径固定，转写分母、定位延迟和语音人口需一起核。 仅报告。

### [Gated Low-rank Adaptation for personalized Code-Switching Automatic Speech Recognition on the low-spec devices](https://arxiv.org/html/2406.02562v1)

[原榜 Cross #447](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item447)，精确版 `2406.02562v1`。§§3.1–3.4、4.1–4.2 比较受测韩语/英语 code-switch 语音和 adapter 调整，不把音频人口变化等于多语泛化；门控和设备的真实开销独立验。 仅报告。

### [Symmetric Kernels with Non-Symmetric Data: A Data-Agnostic Learnability Bound](https://arxiv.org/html/2406.02663v1)

[原榜 Cross #463](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item463)，精确版 `2406.02663v1`。§§2–4、5.1–5.3 用核函数的对称假设和数据不同分布分析样本复杂度与代理，对奇偶和 copying head 示例位置不能从核表象推出一个深网通则。 仅报告。

### [You Only Accept Samples Once: Fast, Self-Correcting Stochastic Variational Inference](https://arxiv.org/html/2406.02838v1)

[原榜 Cross #469](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item469)，精确版 `2406.02838v1`。§§3.1–3.4、4/Table 1 在 Gaussian mixture 与选定数据比较接受过程、ELBO 和终止，接受失败、优化器、实际误差与时间需分证。不以一轮单样本当无偏、收敛更快或任意后验认证。 仅报告。

### [USM RNN-T model weights binarization](https://arxiv.org/html/2406.02887v1)

[原榜 Cross #473](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item473)，精确版 `2406.02887v1`。§§2、3、4.1–4.3 分开 1B RNN-T 训练压缩路径和 CTC 背景的目标，权重 bit、激活、运行算子与实际 WER 各有证明。固定语言与模型不认证实际硬件时延。 仅报告。

### [Achieving Near-Optimal Convergence for Distributed Minimax Optimization with Adaptive Stepsizes](https://arxiv.org/html/2406.02939v1)

[原榜 Cross #477](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item477)，精确版 `2406.02939v1`。§§2.1–2.2、3.1–3.2、4 限非凸-强凹及网络约束，对常规直套、跟踪与性能对照。优化误差下界不替训练吞吐，通信频率及局部稀疏条件改变须重验。 仅报告。

### [High-Dimensional Kernel Methods under Covariate Shift: Data-Dependent Implicit Regularization](https://arxiv.org/html/2406.03171v1)

[原榜 Cross #492](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item492)，精确版 `2406.03171v1`。§§2–4.1 以指定高维核和协变量假设拆偏差与方差，核结果不说明实际数据机制。分布变化后测同评价人口；不能推所有模型对移位均可靠。 仅报告。

### [Relaxed Quantile Regression: Prediction Intervals for Asymmetric Noise](https://arxiv.org/html/2406.03258v1)

[原榜 Cross #496](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item496)，精确版 `2406.03258v1`。§§3.1–3.3、4/Fig.3 分别实现区间宽与覆盖优化，所测人口、噪声和校准方式给出约束。较窄区间没有单实例保证，边缘覆盖、条件覆盖与实际触发权责独立。 仅报告。

### [The PESQetarian: On the Relevance of Goodhart's Law for Speech Enhancement](https://arxiv.org/html/2406.03460v1)

[原榜 Cross #514](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item514)，精确版 `2406.03460v1`。§§3.1–3.4、4.1–4.3/Figs.1–2 用固定增强网络和专家盲听考察 PESQ 及局部听感，受测有指标偏差和可闻退化。小样本听感、单句优化和语音质量各自限定，不由指标高低推出用户效用。 仅报告。

### [SqueezeLLM: Dense-and-Sparse Quantization](https://arxiv.org/html/2306.07629v4)

[原榜 Replacement #558](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item558)，精确版 `2306.07629v4`。v3 已有敏感度量化、稀疏保存及逐层 vs 输出消融。v4 App.F.1–F.2/Tables F.8–F.10 补 QuIP 的 4096 复算、未能在 7B 得同质量以及 OmniQuant 的 2048 原报告对照。2 bit 稠密-only 可退步，稀疏矩阵/容量及基线复算路径必须跟 benchmark，不合并序列长度。 [前版](https://arxiv.org/html/2306.07629v3)。 仅报告。

### [Gated Linear Attention Transformers with Hardware-Efficient Training](https://arxiv.org/html/2312.06635v5)

[原榜 Replacement #614](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item614)，精确版 `2312.06635v5`。v4 §§3–5/Fig.2/5 与 App 已有 chunkwise 双 kernel、H100 测速和长序列结果。v5 §5.2/Table 3 新列三个 recall-intensive benchmark，保受测参数、基线训练条件与特定数据。不能由新增表认 gate 任意长程记忆或改称双 kernel 为本日首发。 [前版](https://arxiv.org/html/2312.06635v4)。 仅报告。

### [Fairness in Serving Large Language Models](https://arxiv.org/html/2401.00588v2)

[原榜 Replacement #629](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item629)，精确版 `2401.00588v2`。v1 已有按 token 服务成本、计数提升与最坏公平界。v2 §§4.3–4.4、Appendix B.1/B.3 Figs.16/19 和 Alg.3 增按客户权重归一化虚拟计数，以及请求入列后在选中时先计预测输出开销，解码超过预估就补账、结束低于预估则退账。四个持续积压客户端的合成实验用 A10G 24GB/Llama-2-7B；准确预测可能降低观测差异，§4.4 保理论最坏界未改善，实际 SLA、真实流量和运行路径需另验。Ch56 已区分配额、实际服务折算与反压，本日仅报告。 [前版](https://arxiv.org/html/2401.00588v1)。 仅报告。

### [Linear Transformers with Learnable Kernel Functions are Better In-Context Models](https://arxiv.org/html/2402.10644v2)

[原榜 Replacement #679](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item679)，精确版 `2402.10644v2`。v1 已有可学习核与 Based/MQAR。v2 §§5.5–5.6/Tables 3–5/Fig.4 增 LM Harness、SuperGLUE 1-shot 与合成 MQAR 的实际目标位置 IoU，标准 attention 仍可能较高。1-shot 有限人口，注意图一致性不等内部因果，也不从模块推服务速度。 [前版](https://arxiv.org/html/2402.10644v1)。 仅报告。

### [Are More LLM Calls All You Need? Towards Scaling Laws of Compound Inference Systems](https://arxiv.org/html/2403.02419v2)

[原榜 Replacement #716](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item716)，精确版 `2403.02419v2`。v1 已有易难混合解释、真实任务和非单调结果。v2 §6/Fig.4 与 App D 的 AVERITEC 固定公开检验集合新增按难度切片，对 vote／filter-vote 分别核随次数收益和下降。调用间错误相关、难度标签和额外生成 token 不受旧理论保证，保预算和证据要求。 [前版](https://arxiv.org/html/2403.02419v1)。 仅报告。

### [How do Transformers perform In-Context Autoregressive Learning?](https://arxiv.org/html/2402.05787v2)

[原榜 Replacement #869](https://web.archive.org/web/20240606015243id_/https://arxiv.org/list/cs/new#item869)，精确版 `2402.05787v2`。v1 §5.3 与 Figures 5–7 已有位置-only、深度/头对照。v2 §5.2 与附录模型组/Fig.9 增 softmax 与 MLP 的有限架构对比，显示深层线性路径的退步不能普遍转接至实际架构。只保单变量分组和合成 AR 的对应，不能推出全训练等价。 [前版](https://arxiv.org/html/2402.05787v1)。 仅报告。

### [Qwen2：CUDA12.1 入口和已固定的依赖](https://github.com/QwenLM/Qwen3/pull/478)

官方 PR #478 于 06-06 14:40:04Z 开启、14:41:53Z 合并。原 diff 把 CUDA 12.1 镜像内 torch 2.1.2→2.2.2、Transformers 4.37.0→4.40.2、vLLM 0.3.1→0.4.3并加入 AutoAWQ 0.2.5；固定容器版本与文档对 Qwen2/Qwen2MoE 的最低依赖要分别读。变更 CLI/Web demo 和 Qwen2 示例；#479 至 15:41:09Z 的合入只记录同族跟进。仓内指向 HF、ModelScope 的链接不认证权重已可用；下一日博客与权重按自己的证据处理。基于原 patch 静态对照，未复跑各量化后端。 仅报告。

### [CogVLM2：将图文样本组为 CLI batch](https://github.com/zai-org/CogVLM2/pull/85)

官方 #85 于 06-06 06:35:32Z 开启，公网事件 06:35:33Z 对应精确 head 4666b35a…。原 diff 新增 basic_demo/cli_demo_batch_inference.py，为输入 ID 右 padding、token type/attention mask 逐项补零，图像逐样本保序；生成结果按统一 padded input 宽度截取。只认现有示例的图像输入、padding 值和代码上的计时点。原稿未证明有缺图或变长 batch 都正确，也未测批量加速或后端通用性。 仅报告。

## 5. 缺口与下一步

- 本窗终态保留项。Anthropic、Google、Meta FAIR、Moonshot、Z.ai、Baidu、MiniMax 当前入口和已正常尝试的同期恢复未提供完整日目录；Seed 的现有历史目录返回早于公布总量结束。仅在目标日完整目录、同期可读正文或带明确公开日期的具体原件到达时定点重开。现有静态工件、月/年索引和注册范围不能覆盖缺口。
- Meta Cookbook RAFT 已由精确公开事件绑定前后仓库对象，按 §2 的教程评估差额处置，未收入新候选。Google June 6 软件工程文章日期只有日级，其定点后档在本窗结束后；需要同期时区明确的原文或发布指针才可移动权威日期。
- 腾讯混元全源与可识别同身份、已有明确访问停止的 Google OpenReview 同身份继续停止。恢复须原停止条件解除。前述缺口不用于正面证据、Books 或无遗漏断言。
- 跨窗交接。北京时间 06-07 的 Qwen2 正文和后续证实的公开权重、OpenAI GPT-4 SAE 原文与 arXiv、OpenAI Python 1.32.0 及 Qianfan 0.3.15 分开处置。CogVLM2 的本日报告只处理已证的 #85 初开 exact 源码。相关模型与服务没有复跑运行时。

## 6. 复核

复核者：/root（非本日作者）

结论：通过

- /root 已独立校准 New 初批及代表排除，确认 Block Transformer、Llumnix 和 Qwen2 工件的准入边界。报告作者核新旧原件、日期及源码差分，整日报独立完成。
- Ch18 的写前与实际写后由 /root 分别通过。单段在 OLMo 与 Bolmo 之间，写前 `1c02a404812821167d086b5112fb676ca77faf7727231d8e4432884fe16aea80`，写后 `4ed484e72993db16e770b228ff54385e1403d64a4c7514e51a812b21d917e44e`，索引 `0453c41eaa9348372860c0695f727e6a6e89e064` 保持。原 v1 的粗／细粒度 prefill、块内 token 前缀与生成质量边界见 §4。
- 独立复算两份原榜 `91381bd2db2c…` 的 Thursday 442/72/366（880 个身份），53 候选与证据对为 36 New、9 Cross、6 重要修订、2 工件，20 深入、33 标准。复核 v1 的 QJL asymmetric estimator、单向量范数和实验／理论分账，以及 VTC v2 的分级虚拟计数、预测长度扣账与原最坏边界。S-LoRA、Conveyor 和 PyramidInfer 的旧实证保原角色。
- 核 Qwen #478 与 CogVLM2 #85 各自的开、并、包与实际源代码证据。另直接校阅公开 RAFT PushEvent `39038770437`，原小时去压连续前段覆盖该事件，将 `f44281a…→d5b67ab…` 绑定本窗；对读基线/RAFT 教程文件变化和评价对照条件，关闭该候选缺口。Google 同期资料另保 §5 的时间依据缺口。已核其它固定来源、代表排除和 Books 实盘。V3、本地链接和 Git 两侧空白检查通过。
