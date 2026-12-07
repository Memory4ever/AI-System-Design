# Daily Research — 2024-06-18

**规范：** V3
**窗口：** 2024-06-17 ～ 2024-06-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:40:13+08:00

## 1. 结论

- DeepSeek-Coder-V2 的作者技术稿在本窗已由公开主线确认，分析继续预训练、FIM 和长上下文的实际对照；06-14 托管路由和 06-19 arXiv 同稿各有独立角色。Gemini 1.5 新技术稿分 Pro/Flash 能力与测量条件，Vertex 的输入上限单列。
- HiP 的 Key 区间首样剪枝与 Quest 的分数上界分别占用选择和读集预算，Ch45 收敛到在线代表剪枝的新增验证边界。Qwen 镜像和 GLM-4 CPU 入口限当期实现证据。
- 原榜 681 个唯一身份。证据表 52 家族，其中原榜 32 New、1 Cross、14 重要修订，另有 5 个机构、作者稿与工程工件。31 深入、21 标准，1 项整合、1 项已有覆盖、50 项仅报告。本窗独立复核通过，包括后追加的同期 HAL 作者原稿。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) / [News RSS](https://openai.com/news/rss.xml)、[API 日志](https://developers.openai.com/api/docs/changelog)及 [Python 首工件](https://pypi.org/pypi/openai/json)。 | 已检查 | June17 RSS 的病种服务案例未带来本项目研究机制，Python 本窗无首工件。未把当前服务器行为倒推到 2024。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API](https://platform.claude.com/docs/en/release-notes/overview)、[Python](https://pypi.org/pypi/anthropic/json)和历史回放索引。 | 受阻 | 可读来源中未见本窗技术更新。缺覆盖当天的完整历史研究目录，无新 SDK 首工件。 |
| SRC-GOOGLE-AI | [Research 六月](https://research.google/blog/2024/06/)和[年度论文](https://research.google/pubs/?category=2024)、DeepMind [论文 p4](https://deepmind.google/research/publications/page/4/)与[博客 p9](https://deepmind.google/blog/page/9/)、[Gemini 日志](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex June17](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#June_17_2024)。 | 受阻 | Vertex 增输入上限，arXiv 有 Gemini 1.5 修订；DeepMind 当日目录三 CVPR 条目单独处置。同期完整日目录未复原，已停止的 Google OpenReview 同身份不访问。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[Engineering 2024 六月](https://engineering.fb.com/2024/06/)与 [Cookbook](https://github.com/meta-llama/llama-cookbook)／[Llama3](https://github.com/meta-llama/llama3)目标窗口。 | 受阻 | 本窗两个确切对象只改拼写词表，#553 对象钟已在次窗；完整同期 FAIR 历史目录缺。 |
| SRC-QWEN | [当期博客页](https://qwenlm.github.io/page/7/)和 Qwen 主线/视觉仓，读 [#660](https://github.com/QwenLM/Qwen3/pull/660) 的开放、合并和 patch。 | 已检查 | CUDA 12.1 镜像可选 FlashAttention pin 更改。旧仓路由重定向 Qwen3，按真实内容旧 Qwen 家族。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API 变更](https://api-docs.deepseek.com/updates/?release=deepseek-coder)、Coder/V2/Coder-V2 主线与四模型 HF 精确 Git 元数据、[当期公共 Git 事件](https://data.gharchive.org/2024-06-17-12.json.gz)。 | 受阻 | Coder V2 原 README/PDF 已证当窗公开；06-14托管路由、06-19 arXiv 同稿、HF 文件对象各在其角色，仍缺历史完整 Research 与各权重读取第一时刻。 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)、[变更日志](https://platform.kimi.com/blog/posts/changelog)、[Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook)主线及历史索引。 | 受阻 | 未在可读当窗范围找到新差额，缺同期完整日目录。 |
| SRC-TENCENT-HUNYUAN | 全源及已识别同身份按用户停止。 | 受阻 | 未访问。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)、[发布日志](https://docs.z.ai/release-notes/new-released)、四目标仓，以及 [THUDM GLM-4 公开小时](https://data.gharchive.org/2024-06-16-16.json.gz)。 | 受阻 | GLM-4 主线 a2e501f 精确公开与 ITREX 代码成立；完整同期研究目录缺。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)、[2024 API p20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true&locale=en)、[组织仓](https://github.com/ByteDance-Seed)、[火山 2024](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 论文有效 47/52、博客 2/31，本窗可读 0；较邻最近 Depth Anything V2/SD-Eval 目录为另一日。缺残页历史原文。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[千帆 2024 日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、ERNIE 主线、erniebot/qianfan 两个 PyPI 源。 | 受阻 | 06-17 仅服务列表/详情 SDK 文档的响应字段 creator，暂无同期版本工件或独立工程机制；旧研究目录未复原。 |
| SRC-XIAOMI-MIMO | [MiMo 入口](https://mimo.xiaomi.com/)及 [已定位 2025 技术原件](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 项目晚于本窗。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog) / [中文](https://www.minimaxi.com/blog) News p8–10、[GitHub](https://github.com/MiniMax-AI)与 [Agent Tech](https://agent.minimax.io/docs/techblog)。 | 受阻 | 双语列表有效最早分别 2025-02 和 2024-10，p10 都空，未复原本窗历史原页。 |
| SRC-ARXIV | [03:03Z](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new) 与 [15:36Z](https://web.archive.org/web/20240617153645id_/https://arxiv.org/list/cs/new) 两 Monday 原榜，前后控制、[OAI](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-06-17&until=2024-06-17&set=cs)与 [DataCite](https://api.datacite.org/dois?client-id=arxiv.content)。 | 已检查 | 382/38/261 共681，相关范围 314/27/209；OAI 397、DOI 811，各自是另一时间口径，420 New/Cross 全在注册集。 |
| 表外：[GHArchive](https://www.gharchive.org/) | [06-16 16Z](https://data.gharchive.org/2024-06-16-16.json.gz)／[17Z](https://data.gharchive.org/2024-06-16-17.json.gz)及 [06-17 11Z](https://data.gharchive.org/2024-06-17-11.json.gz)／[12Z](https://data.gharchive.org/2024-06-17-12.json.gz)。 | 已检查 | 主线 scope、时钟、Git 父与进入目标 SHA 具体列证，不将定点小时当全日全库。 |
| 表外：[PyPI](https://pypi.org/) | OpenAI、Anthropic、erniebot、qianfan 完整版本发布字典内按本窗 UTC 文件上传和该版本首工件。 | 已检查 | 各包当窗均无首工件，文档和 API 改动另看。 |

| 表外：[HAL 作者稿](https://hal.science/hal-04614247v1/document) | 同题 HPDC 作者稿的 v1、完整正文及[档库真实 UTC 公开钟](https://api.archives-ouvertes.fr/search/?q=halId_s%3Ahal-04614247&fl=halId_s%2CsubmittedDate_tdate%2CreleasedDate_tdate%2Cfiles_s)。 | 已检查 | 06-17T13:44:35Z 公开，有别于当日提交与会议书目信息；06-18 arXiv 同正文。 |

[实际来源和日期回执](../_sources/daily-20240618/SOURCE_EVIDENCE.md) · [原榜、精确版本和代表排除](../_sources/daily-20240618/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SViTT-Ego: A Sparse Video-Text Transformer for Egocentric Video](https://arxiv.org/html/2406.09462v1) | 2024-06-17 | 第一视角视频的稀疏预训练保留同视频片段难负例。以分块稀疏时空注意与片段判别验证视频对齐，密集对照与下游定位分开 2+2+2=6 | 标准完成 | 仅报告 |
| [Q-S5: Towards Quantized State Space Models](https://arxiv.org/html/2406.09477v1) | 2024-06-17 | 量化 S5 遇到长递推时要固定状态、非线性与尺度。超低位 QAT/PTQ 与动态系统、长序列分类各有边界 2+3+2=7 | 深入完成 | 仅报告 |
| [Talking Heads: Understanding Inter-layer Communication in Transformer Language Models](https://arxiv.org/html/2406.09519v1) | 2024-06-17 | 残差共享不等于已证层间通信，低秩方向需用干预测。区分矩阵构造的通路候选与行为依赖 2+2+3=7 | 深入完成 | 仅报告 |
| [Differentiable Reasoning about Knowledge Graphs with Region-based Graph Neural Networks](https://arxiv.org/html/2406.09529v1) | 2024-06-17 | 把变量依赖和分支绑定写进归纳知识图谱的推断图。路径、分支和关系变量的规则表达能力不替代实际可学性 2+2+2=6 | 标准完成 | 仅报告 |
| [Speech ReaLLM -- Real-time Streaming Speech Recognition with Multimodal LLMs by Teaching the Flow of Time](https://arxiv.org/html/2406.09569v1) | 2024-06-17 | 流式语音 decoder 把读下一语音帧与发文本作为分开的序列决策。把音频等待和文本产生纳入同一个模型合同 3+2+2=7 | 深入完成 | 仅报告 |
| [Multi-Modal Retrieval For Large Language Model Based Speech Recognition](https://arxiv.org/html/2406.09618v1) | 2024-06-17 | 多模态检索语音模型把证据形态和检索命中分开。比较文本、音频和混合索引对同一识别任务 2+2+2=6 | 标准完成 | 仅报告 |
| [Exploring Training on Heterogeneous Data with Mixture of Low-rank Adapters](https://arxiv.org/html/2406.09679v1) | 2024-06-17 | 异质任务中的 LoRA 可以按 router 混合或按任务隔离梯度。共享主干与专家参数、任务角色和训练代价一起核 2+2+2=6 | 标准完成 | 仅报告 |
| [Self-Knowledge Distillation for Learning Ambiguity](https://arxiv.org/html/2406.09719v1) | 2024-06-17 | 用层间条件分布而非统一平滑估计标注歧义。保留多标注分布、校准和任务准确率三种比较 2+2+2=6 | 标准完成 | 仅报告 |
| [Evaluating LLM-driven User-Intent Formalization for Verification-Aware Languages](https://arxiv.org/html/2406.09757v1) | 2024-06-17 | 验证器只检查规格与实现关系，用户要求还需要独立反例。比较形式化判据与自然语言一致性 2+2+2=6 | 标准完成 | 仅报告 |
| [Bootstrapping Language Models with DPO Implicit Rewards](https://arxiv.org/html/2406.09760v1) | 2024-06-17 | 迭代偏好训练可由隐式奖励生成下一轮数据。评分跟随显式参考分布与长度系数，重放另计 2+2+2=6 | 标准完成 | 仅报告 |
| [Optimizing Layer-Fused Scheduling of Transformer Networks on Multi-accelerator Platforms](https://arxiv.org/html/2406.09804v1) | 2024-06-17 | 多加速器 Transformer layer fusion 同时受片上缓冲与互连限制。把跨层驻留和映射代价放入统一估计 2+2+2=6 | 标准完成 | 仅报告 |
| [HiP Attention: Sparse Sub-Quadratic Attention with Hierarchical Attention Pruning](https://arxiv.org/html/2406.09827v1) | 2024-06-17 | 不建语义索引也能用连续 Key 区间的代表读数逐层剪枝。区分在线选 mask、实际 Attention 读集和历史 KV 驻留 3+3+2=8 | 深入完成 | 整合 `INFER-KV-CACHE` [Ch45 当前 Query 的稀疏读集](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#将-query-检索成本提前支付到-prefill) |
| [Dataset Condensation with Latent Quantile Matching](https://arxiv.org/html/2406.09860v1) | 2024-06-17 | 凝缩数据由只匹配均值改为匹配潜表示分位。用图像和图任务分别衡量代理分布的价值 2+2+2=6 | 标准完成 | 仅报告 |
| [QQQ: Quality Quattuor-Bit Quantization for Large Language Models](https://arxiv.org/html/2406.09904v1) | 2024-06-17 | W4A8 的保真补偿和真正计算 format 必须共同确认。对称量化、反量化/打包与端到端吞吐是不同层次 3+2+2=7 | 深入完成 | 仅报告 |
| [Knowledge Editing in Language Models via Adapted Direct Preference Optimization](https://arxiv.org/html/2406.09920v1) | 2024-06-17 | 知识编辑可把新事实与旧答案转成局部偏好对。同时检查重述、邻近知识和普通任务回归 2+2+2=6 | 标准完成 | 仅报告 |
| [Forgetting Order of Continual Learning: Examples That are Learned First are Forgotten Last](https://arxiv.org/html/2406.09935v1) | 2024-06-17 | 样本学习早晚可诊断持续训练遗忘，也改变定量回放选择。把按训练轮次定义的学习速度、回放容量和后续任务表现分开 2+2+3=7 | 深入完成 | 仅报告 |
| [H-Fac: Memory-Efficient Optimization with Factorized Hamiltonian Descent](https://arxiv.org/html/2406.09958v1) | 2024-06-17 | 分解一阶动量及二阶尺度可分别降低优化器矩阵驻留。与传统 Adafactor 仅近似二阶状态区别 2+2+2=6 | 标准完成 | 仅报告 |
| [ChartMimic: Evaluating LMM's Cross-Modal Reasoning Capability via Chart-to-Code Generation](https://arxiv.org/html/2406.09961v1) | 2024-06-17 | 图表到代码须分可执行与图像/低层图元一致。同一图表输入区分直接复刻和追加修改意图 2+2+2=6 | 标准完成 | 仅报告 |
| [A Better LLM Evaluator for Text Generation: The Impact of Prompt Output Sequencing and Optimization](https://arxiv.org/html/2406.09972v1) | 2024-06-17 | 判分模型的输出排列影响分值和稳定性。在同一评估输入上拆分打分顺序与提示搜索 2+2+2=6 | 标准完成 | 仅报告 |
| [Tilt and Average : Geometric Adjustment of the Last Layer for Recalibration](https://arxiv.org/html/2406.10017v1) | 2024-06-17 | 冻结特征后让末层类别向量变化，分看校准与分类能力。改变末层角度后聚合需分别计准确率、误差置信度和预测覆盖 2+2+2=6 | 标准完成 | 仅报告 |
| [Deep Bayesian Active Learning for Preference Modeling in Large Language Models](https://arxiv.org/html/2406.10023v1) | 2024-06-17 | 主动偏好采样同时考虑参数信息量和 batch 的提示覆盖。把省下的人标预算与中间 embedding 和 acquisition 算账 2+2+2=6 | 标准完成 | 仅报告 |
| [Towards Effective and Efficient Non-autoregressive Decoding Using Block-based Attention Mask](https://arxiv.org/html/2406.10034v1) | 2024-06-17 | ASR 块内 NAR 和块间 AR 可分别决定并行粒度。与纯 CTC mask 和传统 beam 比对每段误识与时间 2+2+2=6 | 标准完成 | 仅报告 |
| [Simul-Whisper: Attention-Guided Streaming Whisper with Truncation Detection](https://arxiv.org/html/2406.10052v1) | 2024-06-17 | Whisper 流式包装可据跨注意判断等帧并独立检测截断词。只有原实证的 chunk 选择、WER 与时延成立 2+2+2=6 | 标准完成 | 仅报告 |
| [Know the Unknown: An Uncertainty-Sensitive Method for LLM Instruction Tuning](https://arxiv.org/html/2406.10099v1) | 2024-06-17 | 知道自己不知道的训练标签不是外部知识真值。将未掌握、提示给证据和自评三个判断分开 2+2+3=7 | 深入完成 | 仅报告 |
| [BABILong: Testing the Limits of LLMs with Long Context Reasoning-in-a-Haystack](https://arxiv.org/html/2406.10149v1) | 2024-06-17 | 在旧 BABILong 任务上补同模型的分块／按句外部检索对照。测可见历史是否囊括相关事实以及模型能否组合，不再计基准本体 同族新增技术证据，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Automated Design of Linear Bounding Functions for Sigmoidal Nonlinearities in Neural Networks](https://arxiv.org/html/2406.10154v1) | 2024-06-17 | 按激活区间自动选择有方向保证的线性松弛。松弛的正确性、局部证界紧致度与全网验证开销分开 2+2+3=7 | 深入完成 | 仅报告 |
| [One-pass Multiple Conformer and Foundation Speech Systems Compression and Quantization Using An All-in-one Neural Model](https://arxiv.org/html/2406.10160v1) | 2024-06-17 | 一个语音超网同时训练多深宽和不同量化精度子网。共享参数的成本与独立部署质量另算 2+2+2=6 | 标准完成 | 仅报告 |
| [Misam: Using ML in Dataflow Selection of Sparse-Sparse Matrix Multiplication](https://arxiv.org/html/2406.10166v1) | 2024-06-17 | 稀疏矩阵形状和非零分布决定乘法的数据流选择。监督选择的评估需同时计预处理、转换和硬件 2+2+2=6 | 标准完成 | 仅报告 |
| [Practical offloading for fine-tuning LLM on commodity GPU via learned subspace projectors](https://arxiv.org/html/2406.10181v1) | 2024-06-17 | 梯度卸载时独立学习低维稀疏投影，在 host 低维更新。作者主要面对链路受限单卡，投影误差和 CPU 调度需分账 3+2+2=7 | 深入完成 | 仅报告 |
| [A Fundamental Trade-off in Aligned Language Models and its Relation to Sampling Adaptors](https://arxiv.org/html/2406.10203v1) | 2024-06-17 | 改采样集中度可提升高质量段的输出同时损失另一段。理论命题按条件定义，实践不用总体相关性当每段因果 2+2+3=7 | 深入完成 | 仅报告 |
| [Be like a Goldfish, Don't Memorize! Mitigating Memorization in Generative LLMs](https://arxiv.org/html/2406.10209v1) | 2024-06-17 | 词级监督抽除改变重复文本中的可记忆边界。仅防御比较正常语言建模和复述风险，分开代价 2+2+2=6 | 深入完成 | 仅报告 |
| [Regularizing Hidden States Enables Learning Generalizable Reward Model for LLMs](https://arxiv.org/html/2406.10216v1) | 2024-06-17 | Reward model 的隐藏表示可用额外生成损失约束。同一偏好数据下分别核 ID、OOD 和后续 RL 2+2+2=6 | 标准完成 | 仅报告 |
| [Optimizing Byte-level Representation for End-to-end ASR](https://arxiv.org/html/2406.09676v1) | 2024-06-17 | 语音 decoder 的符号表可按语料和恢复损失学习。区分字节长度优势、可解码性和识别指标 2+2+2=6 | 标准完成 | 仅报告 |
| [CrossGET: Cross-Guided Ensemble of Tokens for Accelerating Vision-Language Transformers](https://arxiv.org/html/2305.17455v4) | 2024-06-17 | 首次在同族交叉引导 token 合并里增加两类模型迁移实证。v4 的增量是 LLaVA-1.5 与 CoOp，旧 CLIP/BLIP 验证保原位 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Initial Guessing Bias: How Untrained Networks Favor Some Classes](https://arxiv.org/html/2306.00809v4) | 2024-06-17 | 初始化类别倾向也能发生在预训练骨干接随机下游头。v4 将无训练猜测从旧未训网络扩到特定迁移初始化 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Maestro: Uncovering Low-Rank Structures via Trainable Decomposition](https://arxiv.org/html/2308.14929v2) | 2024-06-17 | 低秩子空间的可排序分解用新的输入复杂度变化实验证实。v2 的 ImageNet 与变秩 PCA 对照有限，v1 已列嵌套分解 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Shedding the Bits: Pushing the Boundaries of Quantization with Minifloats on FPGAs](https://arxiv.org/html/2311.12359v2) | 2024-06-17 | 同位宽 FP 和 INT 比较加入逐项偏差修正的资源–质量对照。v2 重新列输出格的实际占用和硬件预算 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Run LoRA Run: Faster and Lighter LoRA Implementations](https://arxiv.org/html/2312.03415v2) | 2024-06-17 | LoRA 的前后向形状选择增加了训练闭环和保存激活的受限证据。v1 的 FLOPs 与小规模对照既有，v2 新的是实测谱系 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Exploring the Reversal Curse and Other Deductive Logical Reasoning in BERT and GPT-Based Large Language Models](https://arxiv.org/pdf/2312.03633v2) | 2024-06-17 | 在关系反问与集合推理中追加 Llama 3 对照。保 v1 的方向性诊断，不以同一主张重复评分 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [An Empirical Study Into What Matters for Calibrating Vision-Language Models](https://arxiv.org/html/2402.07417v2) | 2024-06-17 | 视觉语言校准的新语义层级与提示方法检验把迁移界限具名。v2 验证差额不是重新发现通用温度缩放 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [QuRating: Selecting High-Quality Data for Training Language Models](https://arxiv.org/html/2402.09739v2) | 2024-06-17 | 固定数据预算下 top-k 选择的已纠正结论应按 PPL 与 ICL 分开。仍有单项 ICL 获益，不能沿用旧版“多任务严重退化”一句 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Towards Robust Instruction Tuning on Multimodal Large Language Models](https://arxiv.org/html/2402.14492v2) | 2024-06-17 | 指令扩展从 OFA 对照补到带视觉 LLaVA 的常用基准。验证特定训练集表述和采样比例，未证明安全对齐 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context](https://arxiv.org/html/2403.05530v3) | 2024-06-17 | Gemini 1.5 技术稿新增 Flash、改版 Pro 与实测读取口径。与 May 等候名单、Vertex 输入上限和 Gemini API GA 分角色 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [TrustSQL: Benchmarking Text-to-SQL Reliability with Penalty-Based Scoring](https://arxiv.org/html/2403.15879v4) | 2024-06-17 | 拒答评测的新分型揭示阈值、可执行与正确答案的缝隙。v3 的罚分主结果保留，v4 新增难度和错误诊断 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Self-Play Preference Optimization for Language Model Alignment](https://arxiv.org/html/2405.00675v4) | 2024-06-17 | 自博弈偏好对齐加另一骨干和跨轮对照。避免旧 Mistral 与后追加的 Llama 指标混为一项 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Distilling Diffusion Models into Conditional GANs](https://arxiv.org/html/2405.05967v2) | 2024-06-17 | 扩散蒸馏增加独立人类偏好面，不由 FID 代理感知质量。v2 的人物评审是跟原 GPU cost 分开的新增实验 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [CinePile: A Long Video Question Answering Dataset and Benchmark](https://arxiv.org/html/2405.08813v2) | 2024-06-17 | 长视频评测加入 Flash 后，输入模式和复杂子集应各看。v2 同族多模型对照分开题型和原 API 输入接口 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DeepSeek-Coder-V2 作者技术稿与模型开放](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-Coder-V2/c84bfab8c9b6f5472fd9fb45d453a695fccae158/paper.pdf) | 2024-06-17 | 继续预训练、Lite/FIM、扩上下文和编译/学习奖励的对照分别定性。本窗作者主线交付，区别此前托管 API 和后到 arXiv。3+3+2=8。 | 深入完成 | 仅报告 |
| [Vertex AI Gemini 1.5 Pro 输入上限变更](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#June_17_2024) | 2024-06-17 | 平台输入支持由 1M 切到 2M，影响合法请求边界；区分可送入和有效长程利用。1+2+2=5。 | 深入完成 | 仅报告 |
| [GLM-4 Intel CPU 量化示例](https://github.com/zai-org/GLM-4/commit/a2e501f43e2f18e7c8b5e0200430e3ef061c254c) | 2024-06-17 | 公开主线新增带实际后端选项的 CPU 量化入口，并标出已有微调未验证的超长窗。2+2+1=5。 | 深入完成 | 仅报告 |
| [Qwen CUDA 12.1 镜像可选 FlashAttention 依赖更新](https://github.com/QwenLM/Qwen3/pull/660#event-13181229204) | 2024-06-17 | 可选依赖精确从 FlashAttention 2.5.6 升至 2.5.8；约束只及预装分支。1+2+2=5。 | 深入完成 | 仅报告 |
| [DataStates-LLM：延迟复制参数与 Optimizer 分片](https://hal.science/hal-04614247v1/document) | 2024-06-17 | 前反向的只读期允许把已知 step 的状态片后台搬到主存，区分稳定副本、持久化和训练停顿；3+3+2=8 | 深入完成 | 已有覆盖 `TRAIN-CHECKPOINT` [Ch35 状态提供者与异步传输](../../../../books/part-04-training-system/35-checkpoint.md#从统一-object-graph-到-composable-state-providers) |

## 4. 证据与知识整合

### [SViTT-Ego: A Sparse Video-Text Transformer for Egocentric Video](https://arxiv.org/html/2406.09462v1)

[原榜 New #20](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item20)，精确版 `2406.09462v1`。§§3、4.1–4.4/Tables 1–4。稀疏控制作用于视频 token 的时空连接和保留量，EgoNCE 同视频难负例是独立目标；Table 1 InfoNCE/EgoNCE 与 Table 2 同视频/跨视频准确率分开核对，Table 4 是 Ego4D 问句定位分项召回。用同 backbone、采帧、目标和 token 算账才可隔离训练图，不能从召回改进推实时视频吞吐。 仅报告。

### [Q-S5: Towards Quantized State Space Models](https://arxiv.org/html/2406.09477v1)

[原榜 New #27](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item27)，精确版 `2406.09477v1`。§§2、3.1–3.2/Fig. 2/Tables 1、4。定点模拟贯穿算子及递推，hard sigmoid 和量化 GELU 是面向有限动态范围的配套。Lorenz 动力预测比较步推进，sMNIST 与 LRA 比较分类准确率，PTQ 和 QAT 并非可替换，在低位运行下有退化。作者实验没有给部署实测速率，普通 S5 及已验证的高精递推仍可用。 仅报告。

### [Talking Heads: Understanding Inter-layer Communication in Transformer Language Models](https://arxiv.org/html/2406.09519v1)

[原榜 New #39](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item39)，精确版 `2406.09519v1`。§§3.1–3.3、4.1、5.1–5.2。先按 OV 和下游输入方向的组合提出低秩通道，再钳制或改变候选分量并评估 IOI 和列表索引的输出；支持给定模型、位置和任务下的传播，组织名字由语义标签得不出因果。原文较小的受控选择集与干预影响共同限制泛化。 仅报告。

### [Differentiable Reasoning about Knowledge Graphs with Region-based Graph Neural Networks](https://arxiv.org/html/2406.09529v1)

[原榜 New #42](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item42)，精确版 `2406.09529v1`。§§3–5、§§6.1–6.2/Tables 2–3。对关系变量建立受约束的消息掩码，用另一个传播构型表达带分支的规则，允许图网络参数化；规则可表示和从数据学到规则分别成立。Tables 2–3 的 Hits@10 每题只用 50 个负样本，结果限给定拆分、推断步数和构型，不能推广为开放域推理准确率。 仅报告。

### [Speech ReaLLM -- Real-time Streaming Speech Recognition with Multimodal LLMs by Teaching the Flow of Time](https://arxiv.org/html/2406.09569v1)

[原榜 New #56](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item56)，精确版 `2406.09569v1`。§§2–4/Tables 1–4。以 blank 表示当前帧不再发 token，早发要依赖已见的上下文；与 RNN-T、普通全句 decoder 和微调 7B 对照。LibriSpeech 80M 为 3.0%/7.4% WER 的条件局部，挪动 480 ms look-ahead 到另一侧会回退；另计 real-time factor、beam 和长句退化，不以架构名宣称零等待或所有音频质量。 仅报告。

### [Multi-Modal Retrieval For Large Language Model Based Speech Recognition](https://arxiv.org/html/2406.09618v1)

[原榜 New #77](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item77)，精确版 `2406.09618v1`。§§3.4–3.5、4.1–4.3/Tables 3–5。受控输入用中间表征匹配实例与下一个 token 候选；检索 recall 在特定验证分段上观察，WER 另在实际 ASR 数据集，耗时按模型、数据和检索策略区分。文本/语音装载粒度和分库都影响结果，不能以更高命中直接签团体音频识别收益。 仅报告。

### [Exploring Training on Heterogeneous Data with Mixture of Low-rank Adapters](https://arxiv.org/html/2406.09679v1)

[原榜 New #107](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item107)，精确版 `2406.09679v1`。§§3–5/Tables 2–3、5–11。MoLA-Router 在多 adapter 上学软路由，MoLA-Grad 让特定 adapter 只收对应任务梯度，主干仍联合训练。只采用 VLCS、OfficeHome、NYUv2 等普通视觉对照的多域/同输入多任务结果，rank、骨干和共享程度不同不直接比较。ICML PMLR 235（[同题作者](https://proceedings.mlr.press/v235/zhou24w.html)）为 07-21～27 的后到出版角色。 仅报告。

### [Self-Knowledge Distillation for Learning Ambiguity](https://arxiv.org/html/2406.09719v1)

[原榜 New #126](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item126)，精确版 `2406.09719v1`。§§3.1–3.3/4、Figs. 1–3。短预热利用层间验证熵下降定位来源层后重置权重，交替更新主网络与来源分类头，其中仅训来源头的子步冻结主网络；对预热识别的极歧义样本另作置信度重校准。人类标注分布只参与本文的对照，熵、分布匹配和任务准确率不能互代；比较限定所列任务和代理假设。 仅报告。

### [Evaluating LLM-driven User-Intent Formalization for Verification-Aware Languages](https://arxiv.org/html/2406.09757v1)

[原榜 New #145](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item145)，精确版 `2406.09757v1`。原稿 §3–5 的验证语言规格、测例与标注一致性。看同一个程序接口和测试下，规格语法通过、实现可证明、规格覆盖用户真实意图三者仍可分离；良性例子的有效与无效条件另记测试局限，不外推真实授权或把实现通过当意图对齐。 仅报告。

### [Bootstrapping Language Models with DPO Implicit Rewards](https://arxiv.org/html/2406.09760v1)

[原榜 New #147](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item147)，精确版 `2406.09760v1`。§§4.1–4.3、5.2–5.4/Tables 1、3–4。用当前模型与参考的隐式 reward 给当轮采样标偏好，作者加入长度相关项与历史对的 replay；与同底模不同长度控制、相同/不同 preference objective 和长度消融比较。改进同时依赖采样、配对及控制，不能把偏好模型当独立真值或不计反复生成费用。 仅报告。

### [Optimizing Layer-Fused Scheduling of Transformer Networks on Multi-accelerator Platforms](https://arxiv.org/html/2406.09804v1)

[原榜 New #172](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item172)，精确版 `2406.09804v1`。§§III–V 的 workload graph、层内与跨层映射及评测。工具扩展到 attention 相关计算并以逐层与跨层调度比较，需保持支持的算子、tile、片上 SRAM 与硬件映射相同。报告设计空间模型和所列性能约束，未将分析模型结果当生产 HBM/link 效果。 仅报告。

### [HiP Attention: Sparse Sub-Quadratic Attention with Hierarchical Attention Pruning](https://arxiv.org/html/2406.09827v1)

[原榜 New #184](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item184)，精确版 `2406.09827v1`。§§3.1–3.1.1/Figs. 2–3、§§4.1、4.3–4.4/Tables 1、3–4、App. D.4–D.6。用各区间首 Key 的点积在每轮候选中选前 K，tile 分支将代表 query-key tile 最大值用于 block 排序。代表不能证整支上界，剪掉的区间可能含关键匹配。作者用指定 dense 前层与周期 mask 刷新，一部分质量条件依赖保留层；32K 单 attention latency 与两 A100 的 Qwen1.5-14B-GPTQ 推理工作点分开，目标缩读不等释放全历史。量入 selector、重选、gather 和稀疏计算，保可验证 dense 路径。 整合 `INFER-KV-CACHE` [Ch45 当前 Query 的稀疏读集](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#将-query-检索成本提前支付到-prefill)。

### [Dataset Condensation with Latent Quantile Matching](https://arxiv.org/html/2406.09860v1)

[原榜 New #203](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item203)，精确版 `2406.09860v1`。§§4.1–4.2、5/Tables 1–4。均值可相同却漏掉分布尾部；在作者 embedding 与按类分位设置下生成小数据，固定合成预算重新训练，另看图增量的 AA 与 BWT。依赖 embedding、分位数和样本规模，准确率提升不等训练数据等价或替代任意网络上的真数据。 仅报告。

### [QQQ: Quality Quattuor-Bit Quantization for Large Language Models](https://arxiv.org/html/2406.09904v1)

[原榜 New #224](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item224)，精确版 `2406.09904v1`。§§3.1–3.3、4.2–4.5/Figs. 6–7/Tables 1–3。用校准自适应平滑与 Hessian 补偿改善 W4A8，再按 per-channel/per-group 两个内核路径处理权重 scales。LLaMA 带 A100-80G、vLLM v0.4.1 特定序列/批量，WikiText2 和常识质量、GEMM 峰值、端到端 tokens/s 各自有分母，并不能由最高 speedup 推任意小 batch 或将低精当相同输出。 仅报告。

### [Knowledge Editing in Language Models via Adapted Direct Preference Optimization](https://arxiv.org/html/2406.09920v1)

[原榜 New #231](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item231)，精确版 `2406.09920v1`。§§3.2–3.5、4.1–4.3/Tables 1–3。同一目标事实构造 positive/negative，并结合生成样本与偏好优化；在 ZsRE/CounterFact 的重述与 locality 评价与普通推理任务结果分开。作者事实人口和选对质量决定结论，不能从局部编辑分数推未测旧知识保持或通用删除。 仅报告。

### [Forgetting Order of Continual Learning: Examples That are Learned First are Forgotten Last](https://arxiv.org/html/2406.09935v1)

[原榜 New #238](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item238)，精确版 `2406.09935v1`。§§2–4/Eq. 1/Figs. 2–5。按当前任务各轮的预测正确率定义样本的学习早晚；作者在 CIFAR 增量任务按分层的早晚位置改变固定容量 replay 缓冲，并扫描容量和后续任务，观察中间区样本的维持与适应折衷。早晚关联不是遗忘的独立因果解释，模型、任务顺序及重训仍决定能否采用该选择。 仅报告。

### [H-Fac: Memory-Efficient Optimization with Factorized Hamiltonian Descent](https://arxiv.org/html/2406.09958v1)

[原榜 New #251](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item251)，精确版 `2406.09958v1`。§§3.1、4.1–4.3/5.1/Table 1。Hamiltonian 解释先覆盖 Adafactor 的二阶估计，再引入 rank-1 一阶动量与两矩均分解。ImageNet 上 ResNet/ViT 指标是在原设置下与已指定 optimizer 比较；训练动力学条件、实测端到端峰值和部署工作点不能由 sublinear 参数量直接得到。 仅报告。

### [ChartMimic: Evaluating LMM's Cross-Modal Reasoning Capability via Chart-to-Code Generation](https://arxiv.org/html/2406.09961v1)

[原榜 New #253](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item253)，精确版 `2406.09961v1`。§§2.1–2.4、3.2、4.1–4.4/Tables 1、3–4。作者 1000 个图、文字要求和实现配对，分别统计代码执行成功、高层图形比较及可提取的低层元素。相关性仅在人评样本，人评分一致不等每项任务合法，模型对 chart complexity 和指令方式敏感。 仅报告。

### [A Better LLM Evaluator for Text Generation: The Impact of Prompt Output Sequencing and Optimization](https://arxiv.org/html/2406.09972v1)

[原榜 New #258](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item258)，精确版 `2406.09972v1`。§§2、2.1、3、3.1/Tables 1–4。先理由还是先分数在同一组普通对话评级上改变均值与方差；再分别用 GRIPS/OPRO 选提示、在独立测试集与专家评分比 MAE、相关性。目标集与输出形状是判分器身份，搜索集上的改进不能当绝对分数或逐条真实偏好。 仅报告。

### [Tilt and Average : Geometric Adjustment of the Last Layer for Recalibration](https://arxiv.org/html/2406.10017v1)

[原榜 New #280](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item280)，精确版 `2406.10017v1`。§§3–4/Figs. 2–4/Table 1。把现有末层权重旋转为一组角度不同的候选头，通过各头结果聚合缓解单头准确率下降。测量分别看 accuracy、校准误差和 risk–coverage；均值权重与非线性归一后的预测聚合不等价。原图像分类及模型设置有界，旋转角度或聚合改动须另验。 仅报告。

### [Deep Bayesian Active Learning for Preference Modeling in Large Language Models](https://arxiv.org/html/2406.10023v1)

[原榜 New #283](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item283)，精确版 `2406.10023v1`。§§4、5.1/Figs. 2–4。BAL-PM 在候选偏好对中结合 Bayesian 信息量与 prompt 分布的 entropy estimator；固定学习器和人标规模，分别与随机、BALD 比 log-likelihood，Reddit TL;DR 的“减少约三分之一”是限定估计，不能替任意线上偏好或省去候选准备。 仅报告。

### [Towards Effective and Efficient Non-autoregressive Decoding Using Block-based Attention Mask](https://arxiv.org/html/2406.10034v1)

[原榜 New #287](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item287)，精确版 `2406.10034v1`。§§3.1–3.2、4/Tables 1–2。解码器保已提交历史，连续块的 masked token 并行更新；块级 beam 与固定解码设置分开报告。固定 Conformer、语料及计时口径下比较 WER 和 RTF，块长度与搜索成本权衡，不能用局部并行宣布任意流式 latency 或质量收益。 仅报告。

### [Simul-Whisper: Attention-Guided Streaming Whisper with Truncation Detection](https://arxiv.org/html/2406.10052v1)

[原榜 New #293](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item293)，精确版 `2406.10052v1`。§§2.1–2.2、3.2–3.3、4.1–4.2/Table 1。根据已有 alignment 判断当前 chunk 是否可发，再用单独训练的边缘截断识别留住半词；在 LibriSpeech / MLS 和固定采样/切分对照 WER 和提交延迟。需固定预读量与平均延迟定义，不能称不用辅助训练或全量语音实时无损。 仅报告。

### [Know the Unknown: An Uncertainty-Sensitive Method for LLM Instruction Tuning](https://arxiv.org/html/2406.10099v1)

[原榜 New #315](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item315)，精确版 `2406.10099v1`。§§3.1–3.4、4.1–4.4/Tables 1–3。以基座对问题的回答及证据上下文建立行为标签，两阶段先识别再针对可识别的提示响应；与仅训练自评或常规对照单独看拒答和正常 QA。标签依赖原模型、重复采样和裁判，不能由“我不知道”语言模式证明缺知识或自动校准。 仅报告。

### [BABILong: Testing the Limits of LLMs with Long Context Reasoning-in-a-Haystack](https://arxiv.org/html/2406.10149v1)

[原榜 New #340](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item340)，精确版 `2406.10149v1`。[早稿 2402.10790v2](https://arxiv.org/html/2402.10790v2)已定义 bAbI+长背景、用 RMT/RMT-R 与旧 LLM 比较；[June5 数据卡](https://huggingface.co/datasets/RMT-team/babilong/blob/9f24d1da5d3d/README.md) 仍引用它。本日 §3.2–3.3/Fig. 3/App. G 比较 GPT-4/Llama3 以 512-token chunk / sentence 的独立 RAG 管道，并与专门微调 Mamba/RMT 作分开的比较，部分 RAG 弱。只在早期合成事实、PG19 背景、该版 embeddings 和长度下诊断，作者未普遍优化 RAG，不把测试语义或精确初始化当无限上下文成功。 仅报告。

### [Automated Design of Linear Bounding Functions for Sigmoidal Nonlinearities in Neural Networks](https://arxiv.org/html/2406.10154v1)

[原榜 New #342](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item342)，精确版 `2406.10154v1`。§§2.1/3/5、Tables 1–5。仅比较对给定 sigmoid、tanh 等允许的有效线性上下界，从候选配置选更紧的证界；有效性由凸凹区间和符号约束决定，自动配置只在允许的族内优化。实验限文中网络、输入和预算；证界改善不会消除分支成本，也不代替验证具体运行条件。 仅报告。

### [One-pass Multiple Conformer and Foundation Speech Systems Compression and Quantization Using An All-in-one Neural Model](https://arxiv.org/html/2406.10160v1)

[原榜 New #345](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item345)，精确版 `2406.10160v1`。§§3.1–3.3、4.2–4.3/Tables 1–4。每轮组合训练嵌套深宽/量化 precision，使用 KL 正则对齐共享系统输出；分别在 Conformer 和 wav2vec2.0 比单独训练的相应压缩子网。共享训练去冗余但需要联合调参与训练存储，不能从 WER 推部署时间或多实例共享内存。 仅报告。

### [Misam: Using ML in Dataflow Selection of Sparse-Sparse Matrix Multiplication](https://arxiv.org/html/2406.10166v1)

[原榜 New #350](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item350)，精确版 `2406.10166v1`。§§V–VI 的预测输入与性能评估。对同一 SpGEMM workload 用矩阵统计特征估不同 dataflow 的成本，报告与单一 dataflow 及可测选择的比较；输入集的结构分布、特征抽取、数据搬运和硬件固定，不能用平均分类准确率解释全部 wall time 或默认适用于稠密 LLM。 仅报告。

### [Practical offloading for fine-tuning LLM on commodity GPU via learned subspace projectors](https://arxiv.org/html/2406.10181v1)

[原榜 New #357](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item357)，精确版 `2406.10181v1`。§§3.1–3.2、4.1–4.2、6、7/Tables 1–4。在 GPU 算和学习变换，把低维梯度交 CPU optimizer，逐层组织 transfer 和算子重叠；projector 训练和刷新、回映、CPU state 另计。4090/Llama7B、A1000 laptop/GPT2 及 GLUE 是不同验证，不能把接近原生版本的步时间推任意设备/长序列/训练等价，保 full-rank 或既有 offload。 仅报告。

### [A Fundamental Trade-off in Aligned Language Models and its Relation to Sampling Adaptors](https://arxiv.org/html/2406.10203v1)

[原榜 New #364](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item364)，精确版 `2406.10203v1`。§§3–5、6.1–6.2、7。将分布和人类偏好关系显式建模，再比较 sampling adaptors 对同一个底分布的移动，对不同质量族可能产生类似 Simpson 的平均方向。合成与实证用不同评分器，同信息下的不可兼得有假设，不证明任意真实 base model 或所有温度点的效果。 仅报告。

### [Be like a Goldfish, Don't Memorize! Mitigating Memorization in Generative LLMs](https://arxiv.org/html/2406.10209v1)

[原榜 New #366](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item366)，精确版 `2406.10209v1`。§§3、4.2–4.3、5.1–5.2/Figs. 3–6/Table 1。对部分 token 的 next-token loss 停止直接优化而保输入路径；验证正常任务效果、PPL 和重复保留现象，drop 后仍可能经上下文形成依赖。只纳入静态防御及复述观察，不复现提取、攻击或隐私保证。 仅报告。

### [Regularizing Hidden States Enables Learning Generalizable Reward Model for LLMs](https://arxiv.org/html/2406.10216v1)

[原榜 New #373](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item373)，精确版 `2406.10216v1`。§§3.1–3.3、4、5.1–5.2/Tables 1–4。配对 reward head 同时训练隐藏状态的 text-generation regularizer；用 UnifiedFeedback 的 40K 与 400K 分开，奖励模型和后置策略另比较。依赖辅助目标和裁判，RewardBench 提升不等开放世界的可靠反馈、自动安全或相同训练成本。 仅报告。

### [Optimizing Byte-level Representation for End-to-end ASR](https://arxiv.org/html/2406.09676v1)

[原榜 Cross #395](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item395)，精确版 `2406.09676v1`。§§3.1–3.5、4.1/Tables 1–3。向量量化将底层字节串映射到更紧的学习标签，从标签恢复以错误校正，比较字符、UTF-8 和 VQ 的同一 CTC-AED 路径。TER/标签数量的改善只在原多语设置，不能从可重建概率推逐文本无损或任意语音速度；Apple 作者目录为后到 August 2024。 仅报告。

### [CrossGET: Cross-Guided Ensemble of Tokens for Accelerating Vision-Language Transformers](https://arxiv.org/html/2305.17455v4)

[原榜 Replacement #444](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item444)，精确版 `2305.17455v4`。v3 §§3–4/Tables 1–6 已有 cross-token 与 complete graph matching、CLIP 和 BLIP 系列。v4 §§4.7–4.8、App. A.2–A.4/Tables 7–8、11 加 LLaVA-1.5 7B/13B 多评测与 CoOp few-shot 可迁移证据。输入长度、计算、吞吐、任务分和预计训练环境分别核，不以原来的检索效果替代新骨干质量。 [前版](https://arxiv.org/html/2305.17455v3)。 仅报告。

### [Initial Guessing Bias: How Untrained Networks Favor Some Classes](https://arxiv.org/html/2306.00809v4)

[原榜 Replacement #445](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item445)，精确版 `2306.00809v4`。v3 主要分析未训练网络类分布；v4 §5.3.3/Fig. 6、App. I/Figs. I.6–I.7 观察预训练 EfficientNetV2、ResNet、SwinT 等在新 CIFAR 类任务头的初始输出，§D.4 讨论非同分布类。输出先验与任务标签频率/真正不平衡分开，后续准确率、平均 seed 与网络分布另验。 [前版](https://arxiv.org/html/2306.00809v3)。 仅报告。

### [Maestro: Uncovering Low-Rank Structures via Trainable Decomposition](https://arxiv.org/html/2308.14929v2)

[原榜 Replacement #457](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item457)，精确版 `2308.14929v2`。v1 §§3、5 与 App. E 已有嵌套 dropout/组稀疏、静态恢复及 CIFAR/小 ImageNet。v2 §5.2/Table 3 增 ImageNet-1k、App. E.2/Fig. 7 才明确训练途中数据内在维度改变时的序响应。实际 layer 截断品质、GPU 延迟与训练时适应分别验证，秩恢复图不说明任意训练或模型方向稳定。 [前版](https://arxiv.org/html/2308.14929v1)。 仅报告。

### [Shedding the Bits: Pushing the Boundaries of Quantization with Minifloats on FPGAs](https://arxiv.org/html/2311.12359v2)

[原榜 Replacement #486](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item486)，精确版 `2311.12359v2`。v1 Figs. 3–10 已分析 MAC、精度与不同 PTQ 选项。v2 VII 及 Table II 将原有的精度比较与 FPGA 的 LUT 档逐项并列，Fig. 3 横轴仍按位宽预算绘制，不能当实测整模型显存。资源综合和训练/部署吞吐是不同证据，旧依赖的量化数据、模型和并行配置须保留。 [前版](https://arxiv.org/html/2311.12359v1)。 仅报告。

### [Run LoRA Run: Faster and Lighter LoRA Implementations](https://arxiv.org/html/2312.03415v2)

[原榜 Replacement #492](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item492)，精确版 `2312.03415v2`。v1 已构造等代数不同路径报告 FLOPs 和有限 PEFT 对比。v2 §3/Fig. 1、Tables 2–11 增若干架构、batch/rank/dtype 的前后向实测与 BF16 训练曲线，部分做法无需保存中间 XA，与旧路径空间不同。forward-backward 循环不等任何训练系统全端到端，重计算、激活生命周期和 A100 工作点另计。 [前版](https://arxiv.org/html/2312.03415v1)。 仅报告。

### [Exploring the Reversal Curse and Other Deductive Logical Reasoning in BERT and GPT-Based Large Language Models](https://arxiv.org/pdf/2312.03633v2)

[原榜 Replacement #493](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item493)，精确版 `2312.03633v2`。v1 原 Figure 2 和 Tables 1–5 已有关系方向、BERT 与 Llama2 集合任务；[v2 PDF](https://arxiv.org/pdf/2312.03633v2) Fig. 2 增 Llama3-8B 的关系反问对照、各表补 Llama3 受控集合答案。作者 GPT、BERT 与 Llama 的判分方式本来不完全相同，提示表述、样本集与闭集多选不能解释为整个模型逻辑或把全部错误归反向关系。[前版 PDF](https://arxiv.org/pdf/2312.03633v1)。 仅报告。

### [An Empirical Study Into What Matters for Calibrating Vision-Language Models](https://arxiv.org/html/2402.07417v2)

[原榜 Replacement #523](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item523)，精确版 `2402.07417v2`。v1 §§5–6 已有 calibration set 与 target set 距离、prompt transfer、合成数据。v2 App. A.6–A.8/Figs. 9–12、Table 2 增语义层级和高级 prompt 调整的对照，效果看标签族及 prompt 策略；OOD ECE、识别正确率与原模型集分别核，不能由一次校准迁移推跨任务通用温度。 [前版](https://arxiv.org/html/2402.07417v1)。 仅报告。

### [QuRating: Selecting High-Quality Data for Training Language Models](https://arxiv.org/html/2402.09739v2)

[原榜 Replacement #526](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item526)，精确版 `2402.09739v2`。v1 §5/Table 1 与 v2 §5/Table 1、App. D 的 top-k 重新核对。v2 指出贪心最高分虽使总体 perplexity 更差，却有强的单项 ICL 收益，并始终存在某项劣于 uniform；带温度采样结果较平衡。偏好判断的 criteria、分域 30B token 人口和评估集保原，保留 uniform 作为 coverage 对照。 [前版](https://arxiv.org/html/2402.09739v1)。 仅报告。

### [Towards Robust Instruction Tuning on Multimodal Large Language Models](https://arxiv.org/html/2402.14492v2)

[原榜 Replacement #536](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item536)，精确版 `2402.14492v2`。v1 已有 MIns/MIns+ 扩展和 OFA 及收集方式。v2 §§4.2/4.4、5.2/Tables 3–5 追加基于 LLaVA 的 59K 人口与参考，报告改写、权重及任务效应；不能将不同基础 corpus 的结果强归因于指令扩展或推普遍鲁棒，普通视觉指令评测外不引入对抗素材。 [前版](https://arxiv.org/html/2402.14492v1)。 仅报告。

### [Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context](https://arxiv.org/html/2403.05530v3)

[原榜 Replacement #549](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item549)，精确版 `2403.05530v3`。April v2 已有旧 Pro 单/多针及 MRCR。June v3 的 [PDF](https://arxiv.org/pdf/2403.05530v3) 与 HTML 同版，§§2、3.1–3.3/Tables 1–3 新列 May Pro 与旧模型的受测变化和 Flash 的 distillation/执行目标；§5.2/Figs. 11–12 给多针/MRCR 在相同对象下的新增 Flash 与新版比较。每输出字符的 API 均值、输入长度、服务方和有效检索不是同一指标；厂商内部探索规格也不作为产品可用性。早 May 产品和本日报 Vertex 字段不重复计算架构贡献。 [前版](https://arxiv.org/html/2403.05530v2)。 仅报告。

### [TrustSQL: Benchmarking Text-to-SQL Reliability with Penalty-Based Scoring](https://arxiv.org/html/2403.15879v4)

[原榜 Replacement #557](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item557)，精确版 `2403.15879v4`。v3 §§3–5 已有 feasibility 与罚分 benchmark；v4 Apps. B/C/E–F、Figs. 2–3/Tables 8–13 补按难度和不可解类型计检测、真正正确 SQL 在所有生成中的比例及验证集阈值。只解释普通/非临床 SQL 评测的选择边界，不将可执行等同 SQL 语义正确和访问权限。 [前版](https://arxiv.org/html/2403.15879v3)。 仅报告。

### [Self-Play Preference Optimization for Language Model Alignment](https://arxiv.org/html/2405.00675v4)

[原榜 Replacement #570](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item570)，精确版 `2405.00675v4`。v3 已有通用偏好框架和 Mistral 多轮，v4 §5.1–5.3/Tables 1–3 将 Llama-3-8B-Instruct 纳入同一代际和结果表。长度控制与普通 win-rate、LLM 评审及既有底模/生成预算分账，新增实验只支撑更多已测检查点。 [前版](https://arxiv.org/html/2405.00675v3)。 仅报告。

### [Distilling Diffusion Models into Conditional GANs](https://arxiv.org/html/2405.05967v2)

[原榜 Replacement #572](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item572)，精确版 `2405.05967v2`。v1 §§4.1–4.4/Tables 1–7 已有 latent LPIPS、条件 discriminator、FID、GPU days。v2 §4.3/Fig. 8 增统一 prompt 的主观成对比较，明确只是加一项视觉/文本一致性指标；原去噪分布、教师及样本范围不变，训练和上线时延仍另计。 [前版](https://arxiv.org/html/2405.05967v1)。 仅报告。

### [CinePile: A Long Video Question Answering Dataset and Benchmark](https://arxiv.org/html/2405.08813v2)

[原榜 Replacement #577](https://web.archive.org/web/20240617030305id_/https://arxiv.org/list/cs/new#item577)，精确版 `2405.08813v2`。v1 §5 已有 Pro 和 GPT 等；v2 §5/Table 3、App. F/G 加 Flash、所述抽帧与作者日期和非 exact 字符答案的其他度量。不是统一视频输入接口，帧选择、长度、输入模态及答案匹配都会改排序，某类项反退不能直接解释为模型规模因果。 [前版](https://arxiv.org/html/2405.08813v1)。 仅报告。

### [DeepSeek-Coder-V2 作者技术稿与模型开放](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-Coder-V2/c84bfab8c9b6f5472fd9fb45d453a695fccae158/paper.pdf)

[公开小时档](https://data.gharchive.org/2024-06-17-12.json.gz)记录 PushEvent `39360277391` UTC 06-17T12:12:56Z（北京 20:12:56）将 [同 SHA README](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-Coder-V2/c84bfab8c9b6f5472fd9fb45d453a695fccae158/README.md) 和 PDF 放到主线。原稿 §§2、3.1–3.4/Table 2/Fig. 2 区分继承 DeepSeek-V2 4.2T 中间检查点再约 6T、Lite 16B/2.4B 活跃与全模型 236B/21B 活跃，Lite 同时训练 FIM、全模型只 next-token，32K→128K 的继续训练与 NIAH/RepoBench/FIM 不能相互替代。§3.5.2/Fig. 3 原 in-house 正常编程测试中，有限编译用例反馈和由其数据学的奖励模型各有解释边界；非完整测试覆盖或因果训练消融。HF 模型分发与 LFS 写入时间仅作工件角色。独立 [06-19 New #68](https://web.archive.org/web/20240619020226id_/https://arxiv.org/list/cs/new#item68) 的 [arXiv exact v1](https://arxiv.org/html/2406.11931v1) PDF 文本差仅环境戳与 Fig.1 数值读取顺序；不另计。 [06-14 API 路由](https://api-docs.deepseek.com/updates/?release=deepseek-coder) 不是本次技术稿。 仅报告。

### [Vertex AI Gemini 1.5 Pro 输入上限变更](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#June_17_2024)

官方 Vertex release notes 按 June 17 记录 1M→2M 变更，日期粒度为服务日期、无时分。五月 [I/O waitlist](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-gemma-developer-updates-may-2024/) 是受限预览， [June 27 Gemini API/AI Studio GA](https://developers.googleblog.com/en/new-features-for-the-gemini-api-and-google-ai-studio/) 是另一产品渠道；不将已标配额传播到所有用户、地区或作用域，也不证明推理时延或 2M 内任务有效。 仅报告。

### [GLM-4 Intel CPU 量化示例](https://github.com/zai-org/GLM-4/commit/a2e501f43e2f18e7c8b5e0200430e3ef061c254c)

[06-16 16Z 公共小时件](https://data.gharchive.org/2024-06-16-16.json.gz) 的 THUDM/GLM-4 PushEvent `39340083736` UTC 16:10:05Z = 北京 06-17 00:10:05。标题说 finetune readme， [原 patch](https://github.com/zai-org/GLM-4/commit/a2e501f43e2f18e7c8b5e0200430e3ef061c254c.patch) 真增 ITREX CLI 与环境依赖，intel-extension 的 causal LM backend 指定 CPU、4-bit 装载和分开的转换；`finetune_demo` 只增、改文档，128K/1M 未测试。保原 GPU/default、模型或 CPUID 支持、缓存转码和整体性能不由静态 diff 给出；06-13 #155 是另一路 API backend。 仅报告。

### [Qwen CUDA 12.1 镜像可选 FlashAttention 依赖更新](https://github.com/QwenLM/Qwen3/pull/660#event-13181229204)

[原 PR](https://github.com/QwenLM/Qwen3/pull/660) 07:39:07Z 开放、07:46:33Z 合入（当天北京时间 15:39/15:46，合入 SHA `cc715a0…`），[exact patch](https://github.com/QwenLM/Qwen3/pull/660.patch) 仅 CUDA 12.1 Dockerfile 的 bundle 条件路径改变依赖版本，关闭则不经这次预装；另一行只补末尾换行。保 issue #512 归属，未构建或复现成功，不从镜像几行推上游处理层行为和通用性能。 仅报告。

### [DataStates-LLM：延迟复制参数与 Optimizer 分片](https://hal.science/hal-04614247v1/document)

[HAL 档库记录](https://api.archives-ouvertes.fr/search/?q=halId_s%3Ahal-04614247&fl=halId_s%2CsubmittedDate_tdate%2CreleasedDate_tdate%2Cfiles_s) 的 `submittedDate 06-17T13:37:59Z` 与 `releasedDate 06-17T13:44:35Z` 分立，后者是北京时间 21:44:35。作者原稿 §§4.2、5.1–5.3/6，Figs. 4–12。参数与 optimizer shard 在更新前有不变期，后台将它们拷到 host staging；若复制无法跨过这段只读期，写原缓冲前须同步。分别比较 host 快照、最终持久化及整轮训练用时。Polaris 所列 GPU 数、模型规模和最大摘要声明不是同一测量点，语义只限所报告的 DeepSpeed 以及相关并行/提交配置。现有 Ch35 已有版本与异步传输的 owner。HPDC 会程只支持宣讲；[06-18 原榜 New #248](https://web.archive.org/web/20240618050226id_/https://arxiv.org/list/cs/new#item248) 的 [arXiv v1 PDF](https://arxiv.org/pdf/2406.10707v1) 与已经释放的本稿 §§4–6 同核，书目及版式不同。已有覆盖 `TRAIN-CHECKPOINT` [Ch35 状态提供者与异步传输](../../../../books/part-04-training-system/35-checkpoint.md#从统一-object-graph-到-composable-state-providers)。

## 5. 缺口与下一步

以下为本窗终态保留项、证据边界和对应重开条件。缺失的必要材料不用于正面证据、Books 或无遗漏断言。

- Anthropic、Google Research/DeepMind、Meta FAIR、DeepSeek、Moonshot、Z.ai、Baidu、Seed、MiniMax 同期日目录的未见部分见[来源证据](../_sources/daily-20240618/SOURCE_EVIDENCE.md)。有当年可读完整清单、具名公开工件或能区分前后版的原文时，按对应行定点重开。腾讯混元整源及同身份、已停止的 Google OpenReview 范围遵守既有停止条件。
- DeepSeek 技术稿已有真实主线公开证明。Full/Lite 四种 HF 身份中的早 LFS 时间只说明上传对象，逐分片匿名首读与实际加载未复核；有带日期仓页及匹配 SHA 的同期公开事件，才细分该分发角色。
- Google Vertex 历史日志支持输入限制至日级，未恢复带当日正文和时区的早回放；取得该服务同代公开通知与具体配置可补时间证据。
- Qwen 和 GLM-4 已核代码变化与同期公开时钟，未实际构建镜像或加载权重，应用范围限静态实现。

## 6. 复核

复核者：/root（独立于本日报作者）

结论：通过

- /root 已独立校准初批候选与 Ch45 持久知识差额。HiP 的章节写前与实际写后复核通过；Ch45 只增一段，Quest、NOSA 与后续 Prefill 保留。书稿写前 `4643e4f6886e1796d7d24decbe9d8546a52f26aca1415c09ff47daa09b93054c`、写后 `d4eab3da8ac09d0b85c62f0503611b10b972a749a3f576b2e7d2d3c506a5ccc4`，索引 `bc8b61d6cc2aa49b42e8bc162303fe19cd09c763`。
- 检查两份 Monday 原榜与首尾控制，382/38/261、681 唯一身份，OAI/DOI 实际口径另列。对实盘 51 对候选/证据逐项复核精确版、条件和采用边界（32 New、1 Cross、14 重要修订、4 工程，30 深、21 标）。核 DeepSeek 真公开 Push 和同晚论文日期、Gemini 的模型版本/平台输入上限、GLM4 与 Qwen 具名差分及 HiP 读写边界。New #42、#126、#238、#280、#342 补了具名正反馈和反侧条件，特别区分 N126 的两个训练步骤。
- 按源、主题和排除类型分层抽检。包括 N16、N38、N74、N76、N88、N149、N202、N232、N239、N269、N284、N348、N353、N360、N378、Cross #383/#395/#397/#400/#408/#411、R423、R470、R476、R486、R489、R508、R512、R552、R637、R675。未逐篇重审宽榜其余明确无关条目；仅接受实际版本差额。
- V3、候选/证据配对、Markdown 本地引用、工作树与暂存区 whitespace 检查通过。
- 定点复核新增 DataStates-LLM：检查 HAL public v1 的 `releasedDate`、不是入库时间，及实际作者 PDF 与后一天精确 arXiv 的核心对照。确认两版本的稳定源缓冲、后台 host copy 与 durable 提交相同，Polaris 工作点按实据，Ch35 已逐处覆盖稳定版本与阻塞边界。只新增该家族，原 51 项沿用；V3、52 组配对、原件链接及两侧 Git whitespace 过。
