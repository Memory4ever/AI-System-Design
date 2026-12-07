# Daily Research — 2024-06-22

**规范：** V3
**窗口：** 2024-06-21 ～ 2024-06-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:08:22+08:00

## 1. 结论

- ReaLHF 把每个模型函数的物理布局和边传输纳入执行计划，参数与 rollout 数据使用相反的 TP/DP 切分，实际增补 Ch36。一个同族 padding 修复独立核实。SmartSpec 和 D2O 的采用取决于实际批量及缓存状态，现有章节已有相应边界。
- 1.35.2 修复 OpenAI SDK 上层组合调用与底层参数不一致；千帆 Python 的流结束与压缩任务接口有可读精确包差。CogVLM2 生成参数和 DeepSeek Lite 提示渲染各限精确静态条件，AWS Bedrock 是已有 Sonnet 的新托管区域角色。
- 本窗原榜 1,412 唯一身份。证据表 `75` 项，原榜 New 54、Cross 2、重要 Replacement 13，另外 6 个机构/工程材料，47 深入、28 标准。1 项整合、2 项已有覆盖，其余仅报告，整日报已独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[公告 RSS](https://openai.com/news/rss.xml)、[API 历史](https://developers.openai.com/api/docs/changelog)和 [PyPI](https://pypi.org/pypi/openai/json)。RSS 1440 项中本窗 1 则 [Rockset](https://openai.com/index/openai-acquires-rockset/) 并购，读正文；1.35.2/1.35.3 包与相邻 tag diff。 | 受阻 | 1.35.2 有助手 API wrapper 实差，1.35.3 runtime 只版号；未恢复当期完整研究日切。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API](https://platform.claude.com/docs/en/release-notes/overview)、[Python](https://pypi.org/pypi/anthropic/json)。本窗 AWS 托管渠道有自己确定的公开时间；技术稿和 Artifacts 初次公开属前窗。 | 受阻 | 无当窗 Anthropic SDK 首件。Research CDX 无对应快照，现目录不能证明其它历史项目。 |
| SRC-GOOGLE-AI | [Research June](https://research.google/blog/2024/06/)、[2024 Papers](https://research.google/pubs/?category=2024)、DeepMind [论文 p4](https://deepmind.google/research/publications/page/4/)、[博客 p9](https://deepmind.google/blog/page/9/)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)／[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。LOFT 按本窗原论文纳入，同家族仓与论文分角色。 | 受阻 | 未恢复完整研究档。已停 Google OpenReview 身份遵守停止。 |
| SRC-META-AI | [06:07:16Z 研究首页原回放](https://web.archive.org/web/20240621060716id_/https://ai.meta.com/research/)、[Engineering 2024 June](https://engineering.fb.com/2024/06/)与 [Cookbook](https://github.com/meta-llama/llama-cookbook)／[Llama3](https://github.com/meta-llama/llama3) 目标 Git 页和 #402。 | 受阻 | #402 为三月已公开修复的本日主合；当窗 RAFT 公共分支为局部教程及评估调整。首页未能恢复完整技术日目录。 |
| SRC-QWEN | [博客历史 p7](https://qwenlm.github.io/page/7/)、[Qwen](https://github.com/QwenLM/Qwen3/commits/) 与 [Qwen2-VL 历史路由](https://github.com/QwenLM/Qwen2-VL/commits/)。按 Git 页内精确 UTC 重筛。 | 已检查 | 8f32853f8 只新工作流，视觉仓切片 0；历史别名重定向，身份保旧 Qwen。 |
| SRC-DEEPSEEK | [01:49:26Z 官网原回放](https://web.archive.org/web/20240621014926id_/https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/)、[Coder-V2 窄历史](https://github.com/deepseek-ai/DeepSeek-Coder-V2/commits/main/?since=2024-06-20&until=2024-06-22)、前代 Coder/V2 Git 与 [V2 HF](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2/commits/main)。 | 受阻 | Coder V2 的早稿和后到 arXiv 已有日归属；两 README 对象单独筛选。本窗缺同期完整研究目录。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[API 日志](https://platform.kimi.com/blog/posts/changelog)、[Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook)。史档检索与边界 Git 数 0。 | 受阻 | 当期完整官网历史日切没恢复，仅可核后来索引及具体项目。 |
| SRC-TENCENT-HUNYUAN | 依用户指令停止全源及识别出的同身份。 | 受阻 | 需要用户恢复指定范围或提供授权原件。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)、[发布说明](https://docs.z.ai/release-notes/new-released)，GLM-4/ChatGLM3/CogVLM/CogVLM2 四个 Git 页和 GLM-4-9B-Chat HF 历史。 | 受阻 | CogVLM2 已证本窗 public push 和 patch；GLM HF 有对象但首公开时钟另列。本窗完整机构研究清单未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[2024 论文 p20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true&locale=en)、[作者组织](https://github.com/ByteDance-Seed)、[2024 火山说明](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 论文 19/18/10 共47/52；博客 2/0 共2/31。实际返还项不含当窗，尚缺 5 个论文与 29 个博客的实际日切。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[千帆 2024 更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[Paddle ERNIE](https://github.com/PaddlePaddle/ERNIE) 和 [qianfan 0.3.17](https://pypi.org/pypi/qianfan/0.3.17/json) 前后 wheel。 | 受阻 | SDK 发布有静态运行接口差额。旧博客完整日切未恢复，无 ERNIE main 或 erniebot 同窗包首件。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 与 [精确模型原始报告](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 该研究入口属 2025。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)、[MiniMax-AI](https://github.com/MiniMax-AI) 与双语 News API 8–10。 | 受阻 | CDX 无可读当期文章档。当前双语历史项不足以证明历史完整日切。 |
| SRC-ARXIV | [首回放](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new) 和[窗尾](https://web.archive.org/web/20240621155921id_/https://arxiv.org/list/cs/new)，[OAI](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-06-21&until=2024-06-21&set=cs) 与 DataCite。 | 已检查 | Friday 内标 794/113/505，1,412 唯一；三个主题输入集 654/81/415，OAI 771，DOI 1712 各有时间口径。 |
| 表外：[AWS Bedrock](https://aws.amazon.com/bedrock/claude/) | 运营方原始公告的结构化发布与区域限制、模型 ID。 | 已检查 | BJT 06-21 00:26:13，限 N. Virginia 及公告当期，独立发行角色已核。 |
| 表外：[GHArchive](https://www.gharchive.org/) | 定点取原 06-21 00Z/08Z 和 06-20 19Z 小时、前后 wheel。 | 已检查 | 按具体 repo、SHA、branch、event 公共性判日期，限制于已列小时和工件。 |

[来源和日期回执](../_sources/daily-20240622/SOURCE_EVIDENCE.md) · [原榜位置、精确版本和代表排除](../_sources/daily-20240622/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PufferLib: Making Reinforcement Learning Libraries and Environments Play Nice](https://arxiv.org/html/2406.12905v1) | 2024-06-21 | 把不同环境的调用协议与批推进分开。环境模拟层、向量化及进程成本各自测量。同族新增技术证据，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Evaluating the Generalization Ability of Quantized LLMs: Benchmark, Analysis, and Toolbox](https://arxiv.org/html/2406.12928v1) | 2024-06-21 | 量化模型的部署资格取决于校准、目标人口与退化范围。分离同任务与跨数据分布、任务复杂度和信度测量。2+2+3=7 | 深入完成 | 仅报告 |
| [Tender: Accelerating Large Language Models via Tensor Decomposition and Runtime Requantization](https://arxiv.org/html/2406.12930v1) | 2024-06-21 | 分组量化将不同量级的激活拆成子积再以移位归并。把 scale 比值、部分和容量和实际硬件支持放进同一合同。3+3+2=8 | 深入完成 | 仅报告 |
| [D2O:Dynamic Discriminative Operations for Efficient Generative Inference of Large Language Models](https://arxiv.org/html/2406.13035v1) | 2024-06-21 | 给不同层不同 KV 配额，并把部分拟淘汰条目变成保留条目的近似增量。区分削减读集、舍弃原状态和聚合后的新状态。3+2+3=8 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45 缓存预算与聚合](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#dense-to-sparse-转换要保留-head-level-exact-owner) |
| [Bayesian-LoRA: LoRA based Parameter Efficient Fine-Tuning using Optimal Quantization levels and Rank Values trough Differentiable Bayesian Gates](https://arxiv.org/html/2406.13046v1) | 2024-06-21 | 把 LoRA 的秩与量化位宽作为可校准门。分账动态参数预算、训练可微替代与部署真实位形。2+2+2=6 | 标准完成 | 仅报告 |
| [Evaluating $n$-Gram Novelty of Language Models Using Rusty-DAWG](https://arxiv.org/html/2406.13069v1) | 2024-06-21 | 在持出的原预训练语料索引上辨别序列重现和生成新颖度。把样本长度、解码和语料源共同版本化。2+2+2=6 | 标准完成 | 仅报告 |
| [Multi-Stage Balanced Distillation: Addressing Long-Tail Challenges in Sequence-Level Knowledge Distillation](https://arxiv.org/html/2406.13114v1) | 2024-06-21 | 对长尾蒸馏按域表现调整教师样本比例。把主动抽取样本与平衡目标分开验证。2+2+2=6 | 标准完成 | 仅报告 |
| [Can Long-Context Language Models Subsume Retrieval, RAG, SQL, and More?](https://arxiv.org/html/2406.13121v1) | 2024-06-21 | 长上下文替代外部检索或查询前，必须按任务及长度验证。用相同问题与资料组对照直接编码、专门检索和组合查询。3+2+3=8 | 深入完成 | 仅报告 |
| [APPL: A Prompt Programming Language for Harmonious Integration of Programs and Large Language Model Prompts](https://arxiv.org/html/2406.13161v1) | 2024-06-21 | 把提示上下文与 Python 执行栈分开，独立调用可延后求值。仅补有固定 workflow 的效率对照，复用 05-11 已分发的 runtime。同族新增技术证据，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Locating and Extracting Relational Concepts in Large Language Models](https://arxiv.org/html/2406.13184v1) | 2024-06-21 | 在模型层内以移植实验区分主体和关系表征。查看关系预测改变与一般推理、参数知识来源三种主张。2+2+3=7 | 深入完成 | 仅报告 |
| [Probing the Emergence of Cross-lingual Alignment during LLM Training](https://arxiv.org/html/2406.13229v1) | 2024-06-21 | 训练期跨语言激活一起变化不能代替任务移植。区分层内激活重合、时间进程和迁移分数。2+2+2=6 | 标准完成 | 仅报告 |
| [Enhancing Language Model Factuality via Activation-Based Confidence Calibration and Guided Decoding](https://arxiv.org/html/2406.13230v1) | 2024-06-21 | 从激活估置信可以校准出候选词级读数。把交叉验证的软标签、校准、解码质量分别看。2+2+2=6 | 标准完成 | 仅报告 |
| [AdaMoE: Token-Adaptive Routing with Null Experts for Mixture-of-Experts Language Models](https://arxiv.org/html/2406.13233v1) | 2024-06-21 | 在固定 top-k 槽中增加零输出候选会改变 token 实际启动的专家数。把激活专家、原质量路线和负载均衡目标分开。3+2+2=7 | 深入完成 | 仅报告 |
| [R^2AG: Incorporating Retrieval Information into Retrieval Augmented Generation](https://arxiv.org/html/2406.13249v1) | 2024-06-21 | 把检索器的打分侧信息单独传给生成者。区分冻结检索/生成和新增小桥的语义贡献。2+2+2=6 | 标准完成 | 仅报告 |
| [Understanding the RoPE Extensions of Long-Context LLMs: An Attention Perspective](https://arxiv.org/html/2406.13282v1) | 2024-06-21 | RoPE 扩展的相似注意分布、困惑度和精确检索须分别通过。同训练设置可检不同频段策略和不同长度。2+2+3=7 | 深入完成 | 仅报告 |
| [Transferable speech-to-text large language model alignment module](https://arxiv.org/html/2406.13357v1) | 2024-06-21 | 语音文本映射跨 checkpoint 可迁移仍依赖主干兼容。用相同 speech encoder 与不同 LLM、对齐维和解码格式分别核。2+2+2=6 | 标准完成 | 仅报告 |
| [VisualRWKV: Exploring Recurrent Neural Networks for Visual Language Models](https://arxiv.org/html/2406.13362v1) | 2024-06-21 | 视觉 token 的顺序决定递推状态何时能读取图像。普通文本解码器与有限递归状态分别核前导/后置图像。2+2+2=6 | 标准完成 | 仅报告 |
| [Efficient Offline Reinforcement Learning: The Critic is Critical](https://arxiv.org/html/2406.13376v1) | 2024-06-21 | 离线 actor 进步可能由 critic 的悲观、方差控制和归一改变。按相同 buffer 比较 supervised actor 与 actor-critic 自身。2+2+3=7 | 深入完成 | 仅报告 |
| [Federating to Grow Transformers with Constrained Resources without Model Sharing](https://arxiv.org/html/2406.13450v1) | 2024-06-21 | 小模型可通过增长算子重建所需训练参数。分别计客户端增长对象和完整模型需要的资源。2+2+2=6 | 标准完成 | 仅报告 |
| [Attention-aware Post-training Quantization without Backpropagation](https://arxiv.org/html/2406.13474v1) | 2024-06-21 | 激活量化误差可以在注意力输出合同上求近似校准。用局部二次替代目标区分 Q、K、V 的误差放大。3+2+2=7 | 深入完成 | 仅报告 |
| [In-Context In-Context Learning with Transformer Neural Processes](https://arxiv.org/html/2406.13493v1) | 2024-06-21 | 条件分布可以按多个上下文数据集而非单批点估计。不同任务分布的 reference context 与只加样本分开。2+2+2=6 | 标准完成 | 仅报告 |
| [Self-play with Execution Feedback: Improving Instruction-following Capabilities of Large Language Models](https://arxiv.org/html/2406.13542v1) | 2024-06-21 | 训练约束能由可检查的普通格式反馈生成监督。从候选代码可判定性分离评估约束的覆盖。2+2+2=6 | 标准完成 | 仅报告 |
| [BiLD: Bi-directional Logits Difference Loss for Large Language Model Distillation](https://arxiv.org/html/2406.13555v1) | 2024-06-21 | 用教师和学生的局部排序差分别监督 logits。Top-k 由两方各自提出，不以蒸馏分数代表默认分布一致。2+2+2=6 | 标准完成 | 仅报告 |
| [In-Context Former: Lightning-fast Compressing Context for Large Language Model](https://arxiv.org/html/2406.13618v1) | 2024-06-21 | 可训练 digest 向量压缩文本上下文需要分别检验编码开销与读出失败。重建目标和真实 QA 任务不能共用一个无损结论。2+2+2=6 | 标准完成 | 仅报告 |
| [InstructRAG: Instructing Retrieval-Augmented Generation with Explicit Denoising](https://arxiv.org/html/2406.13629v1) | 2024-06-21 | 用可读支持链训练读者识别不相关检索结果。同一检索对象下区分示例、微调和教师生成逻辑。2+2+2=6 | 标准完成 | 仅报告 |
| [Model Internals-based Answer Attribution for Trustworthy Retrieval-Augmented Generation](https://arxiv.org/html/2406.13663v1) | 2024-06-21 | 模型内的证据敏感性可以提示引文归属。独立比较上下文改变、相关 token 和最终事实验证。2+2+2=6 | 标准完成 | 仅报告 |
| [Synchronous Faithfulness Monitoring for Trustworthy Retrieval-Augmented Generation](https://arxiv.org/html/2406.13692v1) | 2024-06-21 | 生成中就检查上下文支持可在结尾打分前发现局部错误。句级判据、对输出干预和有用性必须分账。2+2+2=6 | 标准完成 | 仅报告 |
| [Elliptical Attention](https://arxiv.org/html/2406.13770v1) | 2024-06-21 | 用相邻层距离变化估计 attention 的各向异性尺度。坐标敏感度代理与已验证注意力行为分开。2+2+2=6 | 标准完成 | 仅报告 |
| [Distributional reasoning in LLMs: Parallel reasoning processes in multi-hop reasoning](https://arxiv.org/html/2406.13858v1) | 2024-06-21 | 多跳预测可保留中间候选分布而非可见单一答案。把线性解释、扰动验证和真正算法分开。2+2+2=6 | 标准完成 | 仅报告 |
| [SDQ: Sparse Decomposed Quantization for LLM Inference](https://arxiv.org/html/2406.13868v1) | 2024-06-21 | 把压缩权重分成量化密集主体与结构稀疏残差时需共同验证布局。残差密度、精度和有效带宽不能各自优化再相乘。3+2+2=7 | 深入完成 | 仅报告 |
| [Static Generation of Efficient OpenMP Offload Data Mappings](https://arxiv.org/html/2406.13881v1) | 2024-06-21 | 编译生成的 offload 映射需要区分当前副本和设备写后有效性。通过相同循环的静态依赖审查解释哪些搬运能消掉。2+3+2=7 | 深入完成 | 仅报告 |
| [Adaptable Logical Control for Large Language Models](https://arxiv.org/html/2406.13892v1) | 2024-06-21 | 以可边缘化的概率代理连接硬语法和基础 LM。将合法性保证与基础分布下的采样精确性分开。3+2+2=7 | 深入完成 | 仅报告 |
| [Large Language Models are Skeptics: False Negative Problem of Input-conflicting Hallucination](https://arxiv.org/html/2406.13929v1) | 2024-06-21 | 拒绝冲突输入时过度怀疑也是可测失败。把假阳性、假阴性和可信输入条件一起估计。2+2+3=7 | 深入完成 | 仅报告 |
| [MR-BEN: A Comprehensive Meta-Reasoning Benchmark for Large Language Models](https://arxiv.org/html/2406.13975v1) | 2024-06-21 | 定位首错步骤与给出正确理由是两个测量目标。把答案正确率、重试和评分者熟悉度分开。2+2+2=6 | 标准完成 | 仅报告 |
| [Inference-Time Decontamination: Reusing Leaked Benchmarks for Large Language Model Evaluation](https://arxiv.org/html/2406.13990v1) | 2024-06-21 | 评估时估已见样本可作为污染风险提示。把邻近复述测试、未见基准和正确答案分开。2+2+3=7 | 深入完成 | 仅报告 |
| [Demystifying Forgetting in Language Model Fine-Tuning with Statistical Analysis of Example Associations](https://arxiv.org/html/2406.14026v1) | 2024-06-21 | 以同一模型的样本关联矩阵描述微调后遗忘差异。把拟合相关性和真正维持上游能力分开。2+2+3=7 | 深入完成 | 仅报告 |
| [Toward Infinite-Long Prefix in Transformer](https://arxiv.org/html/2406.14036v1) | 2024-06-21 | 长虚拟前缀仍受近似核阶数和原注意力误差限制。可聚合统计代替显式 KV 之前需验证归一化和实际任务。2+3+2=7 | 深入完成 | 仅报告 |
| [Optimizing Speculative Decoding for Serving Large Language Models Using Goodput](https://arxiv.org/html/2406.14066v1) | 2024-06-21 | 用每轮有效提交 token 与组批成本驱动推测深度。半空批与高并发不同，允许无推测选项。3+3+2=8 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48 采纳率与运行状态](../../../../books/part-05-inference-system/48-speculative-decoding.md#acceptance-不是独立常数在线决策必须结算系统状态) |
| [ReaLHF: Optimized RLHF Training for Large Language Models through Parameter Reallocation](https://arxiv.org/html/2406.14088v1) | 2024-06-21 | 对各模型函数单独放置并把数据和权重重分配设为依赖边。保持 rollout、reward/reference 和训练的版本关系及可测通信成本。3+3+3=9 | 深入完成 | 整合 `TRAIN-DISTRIBUTED-TRAINING` [Ch36 跨阶段重排](../../../../books/part-04-training-system/36-distributed-training.md#从-phase-串行到依赖驱动的跨-phase-重排) |
| [Memory-Efficient Gradient Unrolling for Large-Scale Bi-level Optimization](https://arxiv.org/html/2406.14095v1) | 2024-06-21 | 双层训练可用随机前向方向近似完整内层轨迹的 meta 梯度。把截断偏差、方向估计方差及步数相关内存分开。2+3+2=7 | 深入完成 | 仅报告 |
| [Measuring Sample Importance in Data Pruning for Training LLMs from a Data Compression Perspective](https://arxiv.org/html/2406.14124v1) | 2024-06-21 | 用压缩代理筛预训练样本需固定 token 预算再对比。分账数据留存比例、训练 tokens 和通用任务变化。2+2+2=6 | 标准完成 | 仅报告 |
| [On the Representational Capacity of Neural Language Models with Chain-of-Thought Reasoning](https://arxiv.org/html/2406.14197v1) | 2024-06-21 | 显式生成中间序列会改变受限模型的表达能力上界。区分理想计算表示和训练可获得性。2+3+2=7 | 深入完成 | 仅报告 |
| [LiveMind: Low-latency Large Language Models with Simultaneous Inference](https://arxiv.org/html/2406.14319v1) | 2024-06-21 | 在用户输入尚未收齐时提前计算中间状态需保正式答复边界。以到达节奏和后续纠正成本衡量用户等待。2+2+2=6 | 标准完成 | 仅报告 |
| [Mind the Privacy Unit! User-Level Differential Privacy for Language Model Fine-Tuning](https://arxiv.org/html/2406.14322v1) | 2024-06-21 | 隐私测量必须用用户作为相邻数据集单位而非句子数。采样单位、组隐私及效用按同目标比较。2+2+3=7 | 深入完成 | 仅报告 |
| [Active Diffusion Subsampling](https://arxiv.org/html/2406.14388v1) | 2024-06-21 | 扩散后验的不确定性可以给下一步观察排序。限定合成像素采样里的重建收益和采样费用。2+2+2=6 | 标准完成 | 仅报告 |
| [Predicting Probabilities of Error to Combine Quantization and Early Exiting: QuEE](https://arxiv.org/html/2406.14404v1) | 2024-06-21 | 联合早退和量化时应该比较哪个动作更可能失准。固定样本与训练模型读精度、平均 BitFLOPS 及真实核分开。2+2+2=6 | 标准完成 | 仅报告 |
| [Rewarding What Matters: Step-by-Step Reinforcement Learning for Task-Oriented Dialogue](https://arxiv.org/html/2406.14457v1) | 2024-06-21 | 分步奖励要绑定对话已满足的约束而非只看终局。同时核完整任务、同一轨迹分值和有限标注条件。2+2+2=6 | 标准完成 | 仅报告 |
| [Healing Powers of BERT: How Task-Specific Fine-Tuning Recovers Corrupted Language Models](https://arxiv.org/html/2406.14459v1) | 2024-06-21 | 微调后的分类可恢复，即使原模型局部损坏仍在。把下游重新学到的分类和预训练状态恢复分开。2+2+3=7 | 深入完成 | 仅报告 |
| [Instruction Pre-Training: Language Models are Supervised Multitask Learners](https://arxiv.org/html/2406.14491v1) | 2024-06-21 | 把指令—答案对作为 pretrain 监督和原文本预训分别计费。独立比较开发域、训练预算及指令生成器依赖。2+3+2=7 | 深入完成 | 仅报告 |
| [Does Object Grounding Really Reduce Hallucination of Large Vision-Language Models?](https://arxiv.org/html/2406.14492v1) | 2024-06-21 | 给对象定位反馈未必降低开放图像描述的错误。箱定位、对象存在、描述文字质量和幻觉各自测量。2+2+3=7 | 深入完成 | 仅报告 |
| [CodeRAG-Bench: Can Retrieval Augment Code Generation?](https://arxiv.org/html/2406.14497v1) | 2024-06-21 | 在相同正常代码任务内分别测试能检到证据和能用证据。用 canonical doc 对照给检索器与生成器各自的误差边界。2+2+3=7 | 深入完成 | 仅报告 |
| [Investigating Mysteries of CoT-Augmented Distillation](https://arxiv.org/html/2406.14511v1) | 2024-06-21 | 蒸馏的推理篇幅可能提高答案表现，却不能作为过程忠实证据。区分路径语义、输出前占用步数和标签监督。2+2+3=7 | 深入完成 | 仅报告 |
| [Invertible Consistency Distillation for Text-Guided Image Editing in Around 7 Steps](https://arxiv.org/html/2406.14539v1) | 2024-06-21 | 文本编辑的正向反演和几步去噪可蒸馏为两条相关路径。联合边界不足以让复原、编辑保真和生成同时精确。2+2+2=6 | 标准完成 | 仅报告 |
| [GraphReader: Building Graph-based Agent to Enhance Long-Context Abilities of Large Language Models](https://arxiv.org/html/2406.14550v1) | 2024-06-21 | 用图把长文证据定位对象从连续前缀改为可回查片段。先验图结构和探索预算各自影响证据召回。2+2+2=6 | 标准完成 | 仅报告 |
| [Communication-Efficient Adaptive Batch Size Strategies for Distributed Local Gradient Methods](https://arxiv.org/html/2406.13936v1) | 2024-06-21 | 本地梯度可按 worker 自适应样本量再同步。异构负载、通信次数、统计噪声和内存变化一起看。2+2+2=6 | 标准完成 | 仅报告 |
| [A Practical Diffusion Path for Sampling](https://arxiv.org/html/2406.14040v1) | 2024-06-21 | 对已知未归一化目标的扩散采样可先解决中间 score 是否可算。扩散路径、真实目标和离散采样偏差分别核。2+2+2=6 | 标准完成 | 仅报告 |
| [TAP: The Attention Patch for Cross-Modal Knowledge Transfer from Unlabeled Modality](https://arxiv.org/html/2302.02224v3) | 2024-06-21 | 跨模态补丁新增无标签信息的负面对照。旧噪声控制之外补评无法传递目标信号的参考分布。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate](https://arxiv.org/html/2305.19118v2) | 2024-06-21 | 补多论者在不同裁决器与轮次下的负面边界。旧辩论方法保留，新增裁决选择分布和人评口径。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding](https://arxiv.org/html/2308.14508v2) | 2024-06-21 | LongBench 增同问题去掉上下文的测量。拆开可见证据带来的增量和答题基线。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Learning Personalized Alignment for Evaluating Open-ended Text Generation](https://arxiv.org/html/2310.03304v4) | 2024-06-21 | 补个性化评估的零样本和不同底模复测。原训练人口和真实持出不能由评委共变代替。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Extending Input Contexts of Language Models through Training on Segmented Sequences](https://arxiv.org/html/2310.14633v3) | 2024-06-21 | 区分暴露长位置与暴露远距内容。原分段训练加 RandomPos 独立基线。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [WWW: What, When, Where to Compute-in-Memory](https://arxiv.org/html/2312.15896v2) | 2024-06-21 | 补片上算在等面积预算下的能效、占用和汇聚对照。把 RF/SMEM 数据流和同一 GEMM 形状分别实账。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Multi-Hop Table Retrieval for Open-Domain Text-to-SQL](https://arxiv.org/html/2402.10666v2) | 2024-06-21 | 补正常表检索首跳出错与后续召回的分层诊断。把查询重写、后续 beam、表召回和 SQL 答案分开验。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SIT: Fine-tuning Large Language Models with Sequential Instructions](https://arxiv.org/html/2403.07794v2) | 2024-06-21 | 顺序指令微调新增长度及数据生成反证。多个子任务底座分开、输出质量与逐步遵循率分开。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Is Translation All You Need? A Study on Solving Multilingual Tasks with Large Language Models](https://arxiv.org/html/2403.10258v2) | 2024-06-21 | 翻译能否替代原语言任务新增模型与翻译质量诊断。翻译器质量、语系距离和运行模型均不能当唯一因果。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SyncTweedies: A General Generative Framework Based on Synchronized Diffusions](https://arxiv.org/html/2403.14370v3) | 2024-06-21 | 同步去噪在不同投影角色下需要匹配基线与测量定义。密集多视重建和图像对齐指标各自比较。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Various Lengths, Constant Speed: Efficient Language Modeling with Lightning Attention](https://arxiv.org/html/2405.17381v2) | 2024-06-21 | 线性注意力增加相近训练长度下的 SCROLLS 对照。旧的 Lightning Attention kernel 和消融不重复算。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Quest: Query-centric Data Synthesis Approach for Long-context Scaling of Large Language Model](https://arxiv.org/html/2405.19846v2) | 2024-06-21 | 面向查询构造的长文训练案例补 128k 较大模型的实证边界。保持同名检索算法之外独立家族与训练预算。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Low-Rank Quantization-Aware Training for LLMs](https://arxiv.org/html/2406.06385v2) | 2024-06-21 | 低秩 QAT 的低位恢复增对照并重测旧位宽。分清 W、activation、KV 各位宽以及基座、动态量化规则。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [OpenAI Python 1.35.2：Assistant 上层调用透传并行工具设置](https://github.com/openai/openai-python/releases/tag/v1.35.2) | 2024-06-21 | 发布兼容修复，异步与同步的组合 helper 可传入既有字段；2+2+2=6 | 深入完成 | 仅报告 |
| [百度千帆 Python qianfan 0.3.17：流终止语义和离线模型任务入口](https://pypi.org/pypi/qianfan/0.3.17/json) | 2024-06-21 | 发包向流消费者保留终止边界，并纳入模型压缩操作所需对象字段；2+3+2=7 | 深入完成 | 仅报告 |
| [CogVLM2 main：生成示例显式传 Top-K](https://github.com/zai-org/CogVLM2/commit/dda1f097d3afb355fd1612a6052ff081273ddc4c.patch) | 2024-06-21 | 四处生成示例改变默认传参，判断需区分采样是否生效；2+2+1=5 | 深入完成 | 仅报告 |
| [ReaLHF #9：批输出汇聚对齐较短生成的 padding](https://github.com/openpsi-project/ReaLHF/pull/9) | 2024-06-21 | 同族运行代码形状纠错，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [AWS Bedrock：Claude 3.5 Sonnet 的区域交付](https://aws.amazon.com/blogs/aws/anthropics-claude-3-5-sonnet-model-now-available-in-amazon-bedrock-the-most-intelligent-claude-model-yet/) | 2024-06-21 | 独立托管渠道的模型身份与公告当期区域；2+2+1=5 | 深入完成 | 仅报告 |
| [DeepSeek-Coder-V2 Lite：作者澄清末轮模板空白影响](https://github.com/deepseek-ai/DeepSeek-Coder-V2/commit/b945d8135e85b73286b1735c9b935d2a46fc825d.patch) | 2024-06-21 | 同族提示模板兼容纠错，重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [PufferLib: Making Reinforcement Learning Libraries and Environments Play Nice](https://arxiv.org/html/2406.12905v1)

[原榜 New #7](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item7)，精确版 `2406.12905v1`。作者 §5 已列 NeurIPS 2023 Neural MMO 使用记录，本文只收技术稿的实测工作点，不把 runtime 当作本日首次。§§3.1–3.4/4 Tables 1–2。环境适配把观测和动作变成同格式，通过向量化组织并行环境；对照包括单核 emulation 和使用或不使用 EnvPool 的批量吞吐。环境复杂度、设备和进程开销影响主要瓶颈；本数据仅覆盖几类普通仿真环境，不能推出候选 policy 学得更快或现实安全。 仅报告。

### [Evaluating the Generalization Ability of Quantized LLMs: Benchmark, Analysis, and Toolbox](https://arxiv.org/html/2406.12928v1)

[原榜 New #22](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item22)，精确版 `2406.12928v1`。§§2–4、Figs. 1–3/Tables 1–3。同 fp baseline 用不同低位方法，保持校准集与目标测试的角色，再跨 BOSS 任务/语言域读精度及错误。分数对低位和分布变化的反应各异，支持分别固定校准数据和运行格式；测量外未查速度，不由一项 PPL 决定业务可用。 仅报告。

### [Tender: Accelerating Large Language Models via Tensor Decomposition and Runtime Requantization](https://arxiv.org/html/2406.12930v1)

[原榜 New #24](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item24)，精确版 `2406.12930v1`。§§II–V/Eqs. 4–6/Figs. 4–7/Tables I–V。按通道分组使大值和小值可各用自己的量化步长，将相邻 group 的 scale 比值约束为可移位关系以归并部分和；仍需尺度、舍入与足够 accumulator。真实作者对模型 PPL 做量化实验，高速 array 结论使用建模的 MSA 和面积/功耗测量方法，未部署到现成 GPU。ISCA 06-29～07-03 可以另证会期；作者公开 PDF 的更早日未获实证。 仅报告。

### [D2O:Dynamic Discriminative Operations for Efficient Generative Inference of Large Language Models](https://arxiv.org/html/2406.13035v1)

[原榜 New #54](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item54)，精确版 `2406.13035v1`。§§4.1–4.2/5.2–5.4、Figs. 3–4/Tables 1–3。prefill 关注量的列累计方差参与配额；保窗口及 sink，再从其它位置按累计注意提出存留项。作者将过门的被淘汰 Keys 索引到保留 Key 并联合重写 K 和 V；本状态不能还原原位置的完整注意力。LongBench、逐任务针检与不同最大 batch 的吞吐各有分母。本例可对照 Ch45 已区分层预算和聚合误差的 Video-MemComp 段。 已有覆盖 `INFER-KV-CACHE` [Ch45 缓存预算与聚合](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#dense-to-sparse-转换要保留-head-level-exact-owner)。

### [Bayesian-LoRA: LoRA based Parameter Efficient Fine-Tuning using Optimal Quantization levels and Rank Values trough Differentiable Bayesian Gates](https://arxiv.org/html/2406.13046v1)

[原榜 New #59](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item59)，精确版 `2406.13046v1`。§§3.1–3.2/4/Figs. 1–3/Table 1。以可学习门选择层内量化水平与活跃秩，训练的软/硬选择会影响可用预算。GLUE 上的分层 rank、激活或权重位宽与真正 kernel 不等，比较冻结模型和相近参数量下的质量，未检多设备部署。 仅报告。

### [Evaluating $n$-Gram Novelty of Language Models Using Rusty-DAWG](https://arxiv.org/html/2406.13069v1)

[原榜 New #68](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item68)，精确版 `2406.13069v1`。§§3.1–3.4/4.1–4.3/5.1–5.2、Figs. 1–3/Tables 1–3。只采 corpus substring 指标对 tokenization、prompt、采样长度和模型尺度的差异，以及索引的内存费用。生成分布的聚合重复/新颖度不提供个体归属、完整训练数据可见性、正确性或隐私证明，不采提取流程。 仅报告。

### [Multi-Stage Balanced Distillation: Addressing Long-Tail Challenges in Sequence-Level Knowledge Distillation](https://arxiv.org/html/2406.13114v1)

[原榜 New #85](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item85)，精确版 `2406.13114v1`。§§3–4/Figs. 1–3/Tables 1–3。顺序阶段中根据失衡和学生表现决定下一阶段的候选，消融主动抽取与平衡比重。表现按 head/tail 域、普通分类与 QA 分开，教师任务对应及各轮生成费用需随样本重配计算。 仅报告。

### [Can Long-Context Language Models Subsume Retrieval, RAG, SQL, and More?](https://arxiv.org/html/2406.13121v1)

[原榜 New #91](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item91)，精确版 `2406.13121v1`。§§2–4/Figs. 1–3/Tables 1–3。LOFT 在受控拼 corpus 中保留相同检索对象和答案，检索、RAG、SQL-like 组合操作与多示例按任务和长度分看。Gemini 和 GPT 等模型的一些检索接近专用系统，组合查询仍露差距；context 费用、prompt 次序、标签和缺证据条件另计，不能从一项召回推端到端替代。官方仓和作者 arXiv 同一机制，另核分发时点。 仅报告。

### [APPL: A Prompt Programming Language for Harmonious Integration of Programs and Large Language Model Prompts](https://arxiv.org/html/2406.13161v1)

[原榜 New #114](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item114)，精确版 `2406.13161v1`。[旧 0.0.1a5 wheel](https://pypi.org/pypi/applang/0.0.1a5/json) 已有 context、future 和 trace，06-21 原文只加此三种可控正常工作流的速度和程序规模对照。§§3–4/5.1–5.2、Figs. 2–3/Tables 1–2。提示文本及返回对象沿 Python 控制流构造 context，能独立调度的调用使用 future，消费结果和实际状态合并要等依赖满足；trace replay 依赖环境可重用的输入/结果。正常引语问答和独立生成的计时与 API 配额及后端有关，无任意外部工具授权，未启动样例。 仅报告。

### [Locating and Extracting Relational Concepts in Large Language Models](https://arxiv.org/html/2406.13184v1)

[原榜 New #126](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item126)，精确版 `2406.13184v1`。§§3.1–3.2/4.1–4.2、Figs. 1–3/Table 1。冻结上下文设计，在最后位置交换受控浅层表示，按匹配实体和关系观测两类答案变化；零样本组合对照给局部依赖，不能从探针和少量迁移结果推一般关系定位。 仅报告。

### [Probing the Emergence of Cross-lingual Alignment during LLM Training](https://arxiv.org/html/2406.13229v1)

[原榜 New #150](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item150)，精确版 `2406.13229v1`。§§3.1–3.2/4.1–4.2/Figs. 1–4/Table 1。固定从一系列预训 checkpoint 观察神经元激活重合及所列跨语言迁移，随训练步和层改变。语言覆盖、样本分词和规模的约束需带入，重合只是代理，不能据此说同一神经元是技能的因果所有者。 仅报告。

### [Enhancing Language Model Factuality via Activation-Based Confidence Calibration and Guided Decoding](https://arxiv.org/html/2406.13230v1)

[原榜 New #151](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item151)，精确版 `2406.13230v1`。§§3.1–3.2/4、Figs. 1–2/Tables 1–3。用 held-out 折估计软标签，比较从内部表征读出的置信与普通 token 置信，再观察生成指标的变化。答案提议偏差、基座版本和试验数据人口必须匹配，校准分不构成事实认证。 仅报告。

### [AdaMoE: Token-Adaptive Routing with Null Experts for Mixture-of-Experts Language Models](https://arxiv.org/html/2406.13233v1)

[原榜 New #154](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item154)，精确版 `2406.13233v1`。§§3.1–3.4/4.1–4.3、Figs. 1–3/Tables 1–3。null 接受路由质量而不给专家输出，有效计算数可低于 top-k；比较其与 MoE checkpoint 适配、普通基座演变、负载统计等各路径。null 是否进入 balance 损失影响所试任务。模型 FLOPs、稀疏核编排和链路热度未必同升降。 仅报告。

### [R^2AG: Incorporating Retrieval Information into Retrieval Augmented Generation](https://arxiv.org/html/2406.13249v1)

[原榜 New #163](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item163)，精确版 `2406.13249v1`。§§3.1–3.3/4.1–4.3、Figs. 1–2/Tables 1–2。利用 R²-Former 处理检索特征并转成对生成器可读的信号，比较冻结组合在不同检索和少示例条件。检索信号不包含缺失原文，低质检索或重新训练后的成本另验。 仅报告。

### [Understanding the RoPE Extensions of Long-Context LLMs: An Attention Perspective](https://arxiv.org/html/2406.13282v1)

[原榜 New #184](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item184)，精确版 `2406.13282v1`。原 §§3–5/Figs. 1–3/Table 1。将 PI、YaRN 和 NTK 等在相同长度、输入与基座下并列读 PPL、注意力分布差和针检；外推长度、指标平均及是否训练分别标记。分布接近的统计代理不能给任意任务的位置等价或更长可用上下文。 仅报告。

### [Transferable speech-to-text large language model alignment module](https://arxiv.org/html/2406.13357v1)

[原榜 New #212](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item212)，精确版 `2406.13357v1`。§§2–3.2/Figs. 1–2/Tables 1–3。比较词向量空间的 speech-to-text 对齐模块跨同系列 Yi checkpoint，以及低秩结构与任务模型大小变化。样本、人语质量、CER 和文本重合度分开，未证任意语音前端或异构视觉语言模型可共用。 仅报告。

### [VisualRWKV: Exploring Recurrent Neural Networks for Visual Language Models](https://arxiv.org/html/2406.13362v1)

[原榜 New #217](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item217)，精确版 `2406.13362v1`。§§3.1–3.2/4.1–4.2/Figs. 2–3/Table 1。把视觉前端的输出编进单向 RWKV 流，独立比较输入放置与时序 mixing 的作用；视觉辨识、语言组成和实际显存随长度的实证来自不同对照，不把递归缓存大小当共享上下文无损。 仅报告。

### [Efficient Offline Reinforcement Learning: The Critic is Critical](https://arxiv.org/html/2406.13376v1)

[原榜 New #227](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item227)，精确版 `2406.13376v1`。§§3–4.2、Figs. 1–3/Tables 1–2。先用玩具 MDP 区分离线 Q 估计的漂移，再对固定普通仿真轨迹比较 critic 的归一化及策略学习。固定 seed、任务和迭代步下可现负面，回报不直接等价样本质量、价值真实或实体操控。 仅报告。

### [Federating to Grow Transformers with Constrained Resources without Model Sharing](https://arxiv.org/html/2406.13450v1)

[原榜 New #257](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item257)，精确版 `2406.13450v1`。§§3–4、Figs. 1–3/Table 1。把不同规模的 client 模型通过学习的 growth 映射进入合适的聚合形式，比较缺聚合、不同数据异质和客户端设置。局部模型/增长算子传输不意味着正式隐私证明；本实验的训练规模和带宽估算有赖现有模型。 仅报告。

### [Attention-aware Post-training Quantization without Backpropagation](https://arxiv.org/html/2406.13474v1)

[原榜 New #264](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item264)，精确版 `2406.13474v1`。§§3.1–3.2/4.1–4.3、Fig. 1/Tables 1–3。用 attention-aware 的 Hessian 替代只在分离线性投影空间最小化误差，Q/K 对 score 与 V 对读出使用不同构造；给 INT2 权重的 PPL 和零样本结果。角色近似和校准开销、学习人口和运行 kernel 均待绑定，激进低位模型仍可退。 仅报告。

### [In-Context In-Context Learning with Transformer Neural Processes](https://arxiv.org/html/2406.13493v1)

[原榜 New #270](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item270)，精确版 `2406.13493v1`。§§3–4、Figs. 1–3/Tables 1–3。把上下文样本先按数据集身份分组，再询问预测位置；受控随机过程和 OOD 混合对照包含预测不确定性。适用前提是有多个相关环境且测试角色可见，不能外推到普通 LLM 提示或所有未知分布。 仅报告。

### [Self-play with Execution Feedback: Improving Instruction-following Capabilities of Large Language Models](https://arxiv.org/html/2406.13542v1)

[原榜 New #287](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item287)，精确版 `2406.13542v1`。§§3.1–3.3/4、Figs. 1–3/Table 1。正常指令遵循的检查器只覆盖可判条款，配合训练数据派生与候选反馈；普通格式、文本约束及语言任务分别量测。检查成功不等于完整业务意图，未开放真实执行权限或给出攻防流程。 仅报告。

### [BiLD: Bi-directional Logits Difference Loss for Large Language Model Distillation](https://arxiv.org/html/2406.13555v1)

[原榜 New #294](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item294)，精确版 `2406.13555v1`。§§3.1–3.3/5.1–5.4、Fig. 1/Tables 1–3。依据教师与学生分别选代表 token，计算相对 logits 的双向差；对温度、裁剪及 k 做单独比较。训练预算、目标答案和采样数据影响读数，输出项重合或单项生成进步不说明整词表分布继承。 仅报告。

### [In-Context Former: Lightning-fast Compressing Context for Large Language Model](https://arxiv.org/html/2406.13618v1)

[原榜 New #326](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item326)，精确版 `2406.13618v1`。§§3.1–3.3/4.1–4.3/Figs. 2–3/Tables 1–3。独立 cross attention 把长序列压到少量 learnable digest，decoder 要使用这种表示需联合预训/适配；比较格式恢复、token loss、下游任务和单次前向测时。压缩因子不代稳定续写、检索证据完整性或端到端节省。 仅报告。

### [InstructRAG: Instructing Retrieval-Augmented Generation with Explicit Denoising](https://arxiv.org/html/2406.13629v1)

[原榜 New #333](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item333)，精确版 `2406.13629v1`。§§2–3.4、Figs. 1–3。用标注答案和既有资料生成理由形态，再以 ICL 或 FT 让模型先组织相关证据再答题；可用干扰检索下的直接问答与数量消融对照。老师理由可能不完整，检索污染、输入质量和答案正确性仍需独立判断。 仅报告。

### [Model Internals-based Answer Attribution for Trustworthy Retrieval-Augmented Generation](https://arxiv.org/html/2406.13663v1)

[原榜 New #352](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item352)，精确版 `2406.13663v1`。§§3.1–3.2/4.1–4.2、Fig. 1/Tables 1–2。比较条件概率变化定位证据敏感输出，再以输入的 attribution 估归因片段。和人标、NLI 比较仍有错配，可辅助发现来源丢失，不能替代原文本及外部事实核查。 仅报告。

### [Synchronous Faithfulness Monitoring for Trustworthy Retrieval-Augmented Generation](https://arxiv.org/html/2406.13692v1)

[原榜 New #363](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item363)，精确版 `2406.13692v1`。§§3.1–3.2/4.1–4.2、Figs. 1–2/Tables 1–2。使用多种置信和内部特征聚合为同步句子判据，比较后置模型在该测试切片的错误识别和受限干预。方法依选定 LLM、检索和句定义，阈值不能当生产放行或跨模型忠实性。 仅报告。

### [Elliptical Attention](https://arxiv.org/html/2406.13770v1)

[原榜 New #398](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item398)，精确版 `2406.13770v1`。§§3.1–3.4/Figs. 1–3/Tables 1、3。轴向尺度采用前一 block 差异的估计，与固定相似度不同，针对输入依赖的归纳偏好。只采干净语言、长任务测试与该假设，不采测攻路径，估计依模型结构且有限数据上的收益不保证所有层或所有 perturbation。 仅报告。

### [Distributional reasoning in LLMs: Parallel reasoning processes in multi-hop reasoning](https://arxiv.org/html/2406.13858v1)

[原榜 New #437](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item437)，精确版 `2406.13858v1`。§§3.1–3.2/4.1–4.2/Figs. 1–4。用有界词表类别将中间词候选到最终 token 的映射做可测近似，比较字面题和模型条件。成功的线性读出不证明独立硬分支或真实符号演算，跨模型和任务要另查。 仅报告。

### [SDQ: Sparse Decomposed Quantization for LLM Inference](https://arxiv.org/html/2406.13868v1)

[原榜 New #443](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item443)，精确版 `2406.13868v1`。§§3–6/Figs. 2–3/Tables 2–3。分离主体与稀疏补偿并按加速器处理布局消费；OPT/Llama 的 PPL、零样本和有效 compute 模型各有基线。稀疏表示的索引、两个数据路径和真实 tile 负载决定实现资格，模拟/分析不作产品推理的端到端承诺。 仅报告。

### [Static Generation of Efficient OpenMP Offload Data Mappings](https://arxiv.org/html/2406.13881v1)

[原榜 New #452](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item452)，精确版 `2406.13881v1`。§§IV–VI/Figs. 3–6 的方法和实验以 Clang 分析程序区域数据读写和 OpenMP 映射角色为依据，将跨 kernel 仍可保持设备版本的对象和需刷新主机的对象分开。约束受别名、可见控制流和实际设备/运行时支持影响；同一核时间改进不能代替测全程序拷贝和正确性。 仅报告。

### [Adaptable Logical Control for Large Language Models](https://arxiv.org/html/2406.13892v1)

[原榜 New #458](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item458)，精确版 `2406.13892v1`。§§3.1–3.2/4.1–4.2、Figs. 1–3/Table 1。用有限状态约束加离线 HMM 代理给目标生成计划提议，基础 LM 按给定条件消费。形式接受依 automaton 语义和 tokenizer，近似概率权重不能授目标模型条件分布精确；普通文本插入实证不授任务执行。 仅报告。

### [Large Language Models are Skeptics: False Negative Problem of Input-conflicting Hallucination](https://arxiv.org/html/2406.13929v1)

[原榜 New #479](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item479)，精确版 `2406.13929v1`。Figs. 1–3/Table 1 的原题、仅真、仅假和有界正常重写比较。在信息真实却与模型默认知识冲突的条件仍可出现错误拒绝，和模型忽视语境的另一方向分别评估。源真假和答案不能由同一模型置信度决定，勿外推所有安全响应。 仅报告。

### [MR-BEN: A Comprehensive Meta-Reasoning Benchmark for Large Language Models](https://arxiv.org/html/2406.13975v1)

[原榜 New #502](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item502)，精确版 `2406.13975v1`。§§3.1–3.2/4、Figs. 1–3/Tables 1–3。对普通数学与科学问题给定人工校验的候选解，按预定步骤辨误、分类和修正。覆盖各任务不等真因果推理；题型、混合难度和训练污染需保，自动纠错的边界另验。 仅报告。

### [Inference-Time Decontamination: Reusing Leaked Benchmarks for Large Language Model Evaluation](https://arxiv.org/html/2406.13990v1)

[原榜 New #509](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item509)，精确版 `2406.13990v1`。§§3.1–4.2/Figs. 1–2/Tables 1–2。仅保正常评估的作者合成已见/未见对照、模型不同阈值和残余表现，说明复述与能力混淆不由一个分数消除。原训练成员资格未知，不推恢复或提取训练样本，不把筛后结果当无污染真值。 仅报告。

### [Demystifying Forgetting in Language Model Fine-Tuning with Statistical Analysis of Example Associations](https://arxiv.org/html/2406.14026v1)

[原榜 New #528](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item528)，精确版 `2406.14026v1`。§§3–4/Figs. 1–2/Tables 1–3。记录各上游条目的 log-perplexity 变化，比较低秩近似、任务/样本方向与预测 held-out 更新。模型、更新量和目标任务是依赖条件；能重建矩阵不证实各样本因果，也不代替持续任务回归。 仅报告。

### [Toward Infinite-Long Prefix in Transformer](https://arxiv.org/html/2406.14036v1)

[原榜 New #532](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item532)，精确版 `2406.14036v1`。§§3.1/4.1–4.2/Fig. 1/Tables 1–2。对可分解注意力权重用近似函数并聚合前缀，测试有限长度的逼近与视觉/正常 GLM 调整。带宽、升维、归一误差及实际长输入角色都需独验，理论压缩无法提供无限有效上下文。 仅报告。

### [Optimizing Speculative Decoding for Serving Large Language Models Using Goodput](https://arxiv.org/html/2406.14066v1)

[原榜 New #547](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item547)，精确版 `2406.14066v1`。§§3–7/Figs. 1–3/Table 1。SmartSpec 预测不同 batch 和 proposal 长度下的已接受进度与轮时；候选含零草稿，平均计划与实际拒绝回滚分账。有限 vLLM、代理和负载上比较 Vanilla SD，省调用或采纳率不能等价 tail SLO。Ch48 已有这一预测不确定性与静态/target-only 回退。 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48 采纳率与运行状态](../../../../books/part-05-inference-system/48-speculative-decoding.md#acceptance-不是独立常数在线决策必须结算系统状态)。

### [ReaLHF: Optimized RLHF Training for Large Language Models through Parameter Reallocation](https://arxiv.org/html/2406.14088v1)

[原榜 New #558](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item558)，精确版 `2406.14088v1`。§§4–6/Fig. 7/§8 Tables 2–3。逻辑的数据或参数依赖在更换设备布局时对应独立传输；参数按 TP 分片而模型数据按 DP 划分，PP 分段只搬相关层。重新布局、临时驻留、状态版本和 3D 通信加入计划成本。现有实测为有限 LLaMA-2/A100 工作点，部分更大配置仅估计；无异步、故障或训练等价承诺。 整合 `TRAIN-DISTRIBUTED-TRAINING` [Ch36 跨阶段重排](../../../../books/part-04-training-system/36-distributed-training.md#从-phase-串行到依赖驱动的跨-phase-重排)。

### [Memory-Efficient Gradient Unrolling for Large-Scale Bi-level Optimization](https://arxiv.org/html/2406.14095v1)

[原榜 New #562](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item562)，精确版 `2406.14095v1`。§§2–4、Fig. 1/Tables 1–2。沿内层更新累计方向导数，搭配随机梯度估计，避免保留每步 backward 图；无偏近似是文中目标和采样条件下的陈述。方向数/并行、计算成本、模型维度和收敛约束须结算，普通数据凝缩与适配测试不保证所有长训练。 仅报告。

### [Measuring Sample Importance in Data Pruning for Training LLMs from a Data Compression Perspective](https://arxiv.org/html/2406.14124v1)

[原榜 New #578](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item578)，精确版 `2406.14124v1`。§§3.1–3.2/4/Figs. 1–3/Tables 1–3。以样本编码信息的代理组织修剪，在给定 GPT 小模型和两种 corpus 做 PPL 与相同训练 tokens 规模对照。较少训练数据对下游成绩域有区别，proxy 不等同事实价值或实际全量训练确定收益。 仅报告。

### [On the Representational Capacity of Neural Language Models with Chain-of-Thought Reasoning](https://arxiv.org/html/2406.14197v1)

[原榜 New #615](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item615)，精确版 `2406.14197v1`。§§3.1–4.2/Figs. 1–3/Table 1。在指定概率序列模型中引入辅助生成符号，使中间输出承载计算状态；与约束长度、资源和计算模型对应的能力结果分开。形式语言构造不推有限模型会从示例学该算法或长回答必有益。 仅报告。

### [LiveMind: Low-latency Large Language Models with Simultaneous Inference](https://arxiv.org/html/2406.14319v1)

[原榜 New #674](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item674)，精确版 `2406.14319v1`。§§3.1–3.3/4.1–4.3、Figs. 1–3/Table 2。按照实时读入 token 的进度生成有限中间工作，最后仍结合完整已读内容决定答复；观察输入速度、协同或单模型和准确率，离线估算与实时 latency 分读。保输入发生变化、早推测无效或计算饱和时的顺序等待，不授真实动作。 仅报告。

### [Mind the Privacy Unit! User-Level Differential Privacy for Language Model Fine-Tuning](https://arxiv.org/html/2406.14322v1)

[原榜 New #675](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item675)，精确版 `2406.14322v1`。§§3–4/Figs. 1–2/Tables 1–4。对相同正常文本任务比较 user-wise DP-SGD 与从 sequence-level 推组风险，记录每人样本数和选取规则。隐私预算依明确邻接、公平人口和训练操作，不能由较小 sequence ε 或单一 PPL 推实际组织保护。 仅报告。

### [Active Diffusion Subsampling](https://arxiv.org/html/2406.14388v1)

[原榜 New #701](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item701)，精确版 `2406.14388v1`。§§3.1–4.2/Figs. 1–3/Table 1。在普通图像的预算测量任务由若干后验预测提出下一处观察，与随机采样及独立重建比较。用模拟图像指标和观测预算，不泛化到医学、物理感知或主动控制。 仅报告。

### [Predicting Probabilities of Error to Combine Quantization and Early Exiting: QuEE](https://arxiv.org/html/2406.14404v1)

[原榜 New #710](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item710)，精确版 `2406.14404v1`。§§4.1–4.2/5/Figs. 1–3。当前观测给不同出口和位宽的失误概率，允许在预算下选择继续或退出；试验限定视觉模型，代理预测和设备实际吞吐是不同合同，漂移后须恢复完整路径。 仅报告。

### [Rewarding What Matters: Step-by-Step Reinforcement Learning for Task-Oriented Dialogue](https://arxiv.org/html/2406.14457v1)

[原榜 New #732](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item732)，精确版 `2406.14457v1`。§§3.1–4.2/Fig. 2/Tables 1–2。普通任务对话中分别评估目标完成、当前必要约束和响应，比较训练数据少量时的任务行为。目标 schema、评测器和真实执行未互证，局部 reward 上升不授开放环境动作成功。 仅报告。

### [Healing Powers of BERT: How Task-Specific Fine-Tuning Recovers Corrupted Language Models](https://arxiv.org/html/2406.14459v1)

[原榜 New #734](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item734)，精确版 `2406.14459v1`。§§3–4/Table 1/Tables 3–4、Fig. 1。受控扰动 BERT 不同层，随后比较固定条件微调和线性 probe 与未损坏对照。有些分类适配自掩原表征退化，与同一 checkpoint 力所能及的状态范围不同；不能据此容许生产模型故障。 仅报告。

### [Instruction Pre-Training: Language Models are Supervised Multitask Learners](https://arxiv.org/html/2406.14491v1)

[原榜 New #752](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item752)，精确版 `2406.14491v1`。§§2.1–2.2/3–5、Figs. 1–3/Tables 1–3。synthesizer 在原文上生成有条件任务供多任务预训，和原文本比例、从头及继续预训两套配方分账，部分收益与语料有效学习目标一并出现。模板初始指令、测试过滤和生成费仍须验证，不把样例可读当领域普适或无泄漏。 仅报告。

### [Does Object Grounding Really Reduce Hallucination of Large Vision-Language Models?](https://arxiv.org/html/2406.14492v1)

[原榜 New #753](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item753)，精确版 `2406.14492v1`。§§2–4/Tables 1–4/Fig. 2。保持普通图像和描述设置，比较有无 grounding 任务与 standard/grounded caption 的差，某些对象定位较好仍可能不改善 CHAIR 或其它事实指标。检测身份和文本输出需分别验证，具定位结果不授真实事件判定。 仅报告。

### [CodeRAG-Bench: Can Retrieval Augment Code Generation?](https://arxiv.org/html/2406.14497v1)

[原榜 New #757](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item757)，精确版 `2406.14497v1`。§§2–4、Figs. 1–3/Tables 1–3。保正常库调用、常规代码补全和同任务输出测试；比较文档来源、理想相关文档、有无检索和实际取回片段。部分任务传入文档反退；检索相关性、程序测试、上下文长度及资源费各自比较，不作漏洞复现或任意代码执行。 仅报告。

### [Investigating Mysteries of CoT-Augmented Distillation](https://arxiv.org/html/2406.14511v1)

[原榜 New #766](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item766)，精确版 `2406.14511v1`。§§2–4/Figs. 1–3/Tables 1–3。比较普通 SFT、保原理由、打乱片段及替换部分 token 的实验。特定小 decoder 下，表现与数量以及推理提前/位置代理有关；答案测试不能证明模型学到老师的实际推理。保采样、训练目标及题集外迁移限制。 仅报告。

### [Invertible Consistency Distillation for Text-Guided Image Editing in Around 7 Steps](https://arxiv.org/html/2406.14539v1)

[原榜 New #776](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item776)，精确版 `2406.14539v1`。§§3.1–3.2/4.1–4.2、Figs. 1–3/Tables 1–2。前向近似原图 latent 逆过程，反向用多边界蒸馏。限定 SD1.5 与普通图像编辑，独立看 FID、原内容留存和修改符合率，步数不等固定设备的全部运行成本。 仅报告。

### [GraphReader: Building Graph-based Agent to Enhance Long-Context Abilities of Large Language Models](https://arxiv.org/html/2406.14550v1)

[原榜 New #784](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item784)，精确版 `2406.14550v1`。§§3.1–3.4/4.1–4.4、Figs. 2–3/Tables 1–3。将文本分块和关键词连接成图，给正常阅读问答一种有预算的提示路径，最终仍须回原引文；和直接全文及 RAG 结果在论文数据范围对照。实体链接、阶段性漏证据、调用及预处理费用可改变取舍，不触发外部系统或自动执行。 仅报告。

### [Communication-Efficient Adaptive Batch Size Strategies for Distributed Local Gradient Methods](https://arxiv.org/html/2406.13936v1)

[原榜 Cross #862](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item862)，精确版 `2406.13936v1`。§§4.1–4.2/5/6、Figs. 1–4/Tables 1–3。以各 worker 的梯度噪声选择局部批量和梯度估计后才同步，固定总预算或精度比较小 CNN/ResNet 的步数、walltime、通信和显存。有限设定与收敛假设约束没有大型语言模型实际证据。 仅报告。

### [A Practical Diffusion Path for Sampling](https://arxiv.org/html/2406.14040v1)

[原榜 Cross #873](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item873)，精确版 `2406.14040v1`。§§3–5/Figs. 1–3，dilation path 给特定目标/提议构造中间路，避免其对比路线中 Monte Carlo 求 score 的部分成本；测试高斯混合及 MNIST 的模式覆盖。有限粒子、停点和目标密度可读都是实质假设，模拟不宣布任意训练后生成都更快。 仅报告。

### [TAP: The Attention Patch for Cross-Modal Knowledge Transfer from Unlabeled Modality](https://arxiv.org/html/2302.02224v3)

[原榜 Replacement #930](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item930)，精确版 `2302.02224v3`。v2 已有同均值方差白噪声对照和原应用 T1–4；v3 §5.2/T5 补结构化 dummy reference，通过保持旁路架构、构造不传递目标信息的参考模态，检查实际增益是否存在。有限任务近乎无增益或反退，不能从通道存在预测能改进主模型。理论约束和实际范围分开。 [前版](https://arxiv.org/html/2302.02224v2)。 仅报告。

### [Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate](https://arxiv.org/html/2305.19118v2)

[原榜 Replacement #947](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item947)，精确版 `2305.19118v2`。v1 已有 Common MT、算术、轮次和基本行为表；v2 §§4.1–4.3/Tables 5–7/Fig. 4 增替换 judge/model 与更多论者对照，按实际轮次子集看人评。更多投票或轮次和本身任务难度与裁决器共变，不能认为更长推理或自动裁决有精确收益。只采普通翻译和算术数据。 [前版](https://arxiv.org/html/2305.19118v1)。 仅报告。

### [LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding](https://arxiv.org/html/2308.14508v2)

[原榜 Replacement #973](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item973)，精确版 `2308.14508v2`。v1 已有 LongBench-E、截断、检索/摘要压缩和各任务细分；v2 §4.3/Table 6 新增同问题在有、无长上下文下的分数差。普通多跳 QA 某些无上下文已能命中，少量含上下文旧模型也可能更低。差只能诊断来源作用，常识、泄漏与猜答不可只靠此对照分离。 [前版](https://arxiv.org/html/2308.14508v1)。 仅报告。

### [Learning Personalized Alignment for Evaluating Open-ended Text Generation](https://arxiv.org/html/2310.03304v4)

[原榜 Replacement #992](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item992)，精确版 `2310.03304v4`。v3 已有用当前评审者的过去影评估新作品、相关系数和 reviewer 资料排序。v4 §§4–5/Tables 3、5–6 加 Amazon 书评零样本、Mistral 基座及生成评语和人工标记对照。明确异常分布、评审史和单任务 outcome，不能从几个集合推出作品客观质量或用户一致偏好。 [前版](https://arxiv.org/html/2310.03304v3)。 仅报告。

### [Extending Input Contexts of Language Models through Training on Segmented Sequences](https://arxiv.org/html/2310.14633v3)

[原榜 Replacement #1000](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item1000)，精确版 `2310.14633v3`。v2 已有长文本采分段、APE 插值、不同大小和较短长度 PPL 结果；v3 §5.5/Table 5 增随机位置 baseline，同短训练预算变内容/位置的取法，说明只给大位置 ID 不等接触实际远距文本。比较限原模型和域适配，PPL 不替下游检索或稀疏推理测试。 [前版](https://arxiv.org/html/2310.14633v2)。 仅报告。

### [WWW: What, When, Where to Compute-in-Memory](https://arxiv.org/html/2312.15896v2)

[原榜 Replacement #1042](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item1042)，精确版 `2312.15896v2`。v1 Figs. 7–9 已比较 RF/SMEM 的吞吐与能耗并校准 A100 模型；v2 §§IV–V/Figs. 7–11 增等面积 primitive、利用率及 RF/SMEM 比较，给不同 shape 的平均与离散，不能只按理论 variant 峰值排序。各项属 SRAM 原语与 Tensor-Core 风格分析，没有实际交付芯片或端到端速度证明。 [前版](https://arxiv.org/html/2312.15896v1)。 仅报告。

### [Multi-Hop Table Retrieval for Open-Domain Text-to-SQL](https://arxiv.org/html/2402.10666v2)

[原榜 Replacement #1091](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item1091)，精确版 `2402.10666v2`。v1 Figs. 3–5/Tables 2–5 已有多跳、重写、beam 及 hop 数；v2 §3/Fig. 5 按首跳 r@5 分层后比较后续召回，§§3.3–3.5/对照保 schema 难度和持出。作者样本中部分首跳错误可恢复，不是保证所有数据库检索不发生级联，也不允许执行未授权查询。 [前版](https://arxiv.org/html/2402.10666v1)。 仅报告。

### [SIT: Fine-tuning Large Language Models with Sequential Instructions](https://arxiv.org/html/2403.07794v2)

[原榜 Replacement #1142](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item1142)，精确版 `2403.07794v2`。v1 已有顺序数据与多题链，但 v2 §§3–4/Tables 3–5 与 App T11–12 增 Seq-Instruct／SeqEval 基座、生成器和长度/子任务合成对照。对同质长度与简单拼接的 ablations 支持有限数据构造影响，不能把 judge 的逐步读数当真实任务可执行或能力等价。 [前版](https://arxiv.org/html/2403.07794v1)。 仅报告。

### [Is Translation All You Need? A Study on Solving Multilingual Tasks with Large Language Models](https://arxiv.org/html/2403.10258v2)

[原榜 Replacement #1147](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item1147)，精确版 `2403.10258v2`。v1 已有六任务 native/translated 提示和文化信息；v2 §§2.3/3.3、Figs. 3–4、7/Tables 2–3 增 MGSM 的不同 workflow 译质、语言距离、两个非英语中心模型与层诊断。比较固定语言/任务/模型及提示，相关性无法说明任一语言中间表征是操作因果，翻译亦不会自动解除文化错位。 [前版](https://arxiv.org/html/2403.10258v1)。 仅报告。

### [SyncTweedies: A General Generative Framework Based on Synchronized Diffusions](https://arxiv.org/html/2403.14370v3)

[原榜 Replacement #1154](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item1154)，精确版 `2403.14370v3`。v2 已有 Tweedie 同步阶段和全景、网格、Gaussian Splat 测试。v3 §§5.1–5.3/Tables 3–5 在 mesh 增 Paint3D，拓宽 Gaussian 对照 Case1/3/4 和 MVDream-SDS，同时移除 GIQA，部分 FID/KID 原数重报、新版只按当表采用。不能从同步图像指标推三维结构真值或普遍渲染性能。 [前版](https://arxiv.org/html/2403.14370v2)。 仅报告。

### [Various Lengths, Constant Speed: Efficient Language Modeling with Lightning Attention](https://arxiv.org/html/2405.17381v2)

[原榜 Replacement #1238](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item1238)，精确版 `2405.17381v2`。v1 已有并行实现收益、七十亿吞吐图与绝大部分 gLA/归一化消融；v2 Table 3 增最多约 1B 模型、2048 预训练长度和 SCROLLS 阅读/重排序等长文质量。另有不同预训/eval配方，任务谷值和作者实测吞吐不得拼成新一组速度质量证明。 [前版](https://arxiv.org/html/2405.17381v1)。 仅报告。

### [Quest: Query-centric Data Synthesis Approach for Long-context Scaling of Large Language Model](https://arxiv.org/html/2405.19846v2)

[原榜 Replacement #1245](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item1245)，精确版 `2405.19846v2`。v1 已有合成法、32k/128k 表和训练阶段；v2 §4.4/T4/Fig. 4 增 SOTA 比较与 Needle 示意，和不同配方/长度的 Longbook 分开。长文覆盖、短文原能力、训练数据组成、针中目标明确程度分别限定，不把 needle 查到或相同名字当长期正确性。 [前版](https://arxiv.org/html/2405.19846v1)。 仅报告。

### [Low-Rank Quantization-Aware Training for LLMs](https://arxiv.org/html/2406.06385v2)

[原榜 Replacement #1271](https://web.archive.org/web/20240621031829id_/https://arxiv.org/list/cs/new#item1271)，精确版 `2406.06385v2`。v1 已测 W4A8KV8 和 W4A8KV4，核心量化域更新/gradient checkpointing 已有。v2 §4.4/Table 5 加 4-4-4 与 PEQA、OmniQuant 及其他对照，并重新报告原位宽的部分数值。限定 LLaMA-1 7B 的 WikiText2／六项零样本，旧数不能伸延到新版组或硬件低位核净效。  [前版](https://arxiv.org/html/2406.06385v1)。 仅报告。

### [OpenAI Python 1.35.2：Assistant 上层调用透传并行工具设置](https://github.com/openai/openai-python/releases/tag/v1.35.2)

[PyPI](https://pypi.org/pypi/openai/1.35.2/json) 首 wheel UTC 06-20T17:51:14.406231Z，BJT 06-21 01:51:14。[精确 1.35.1→1.35.2 差分](https://github.com/openai/openai-python/compare/v1.35.1...v1.35.2.diff) 的 threads create_and_run_poll／create_and_run_stream 签名、overloads 和同步/异步实际请求体均补已有 parallel_tool_calls 字段。mock 检查 wrapper 与 create_and_run 的签名同步，服务端并发没有实际测试。1.35.1 基础路径已接收此字段。1.35.3 前后两 wheel 的 Python 差只有版号，Git 另修 mock 属性检查。 仅报告。

### [百度千帆 Python qianfan 0.3.17：流终止语义和离线模型任务入口](https://pypi.org/pypi/qianfan/0.3.17/json)

精确 .3.16→.3.17 wheel 内容差，UTC 06-21T01:49:33.499677Z 首分发。qianfan/extensions/openai/adapter.py 只在 is_end 为真时填 finish_reason，避免消费者把中间 chunk 当终止；qianfan/resources/console/model.py 的压缩任务 create/describe/cancel/delete 各区分 sourceModelId、modelSetId、taskId 和状态枚举，SDK 请求构造不足以证明服务端状态机、资源或量化质量。另有本地/BOS/千帆数据读路径按 disable_cache 选择 mmap 或 materialize，以及具体 chat 名字和 prompt 管理 API。均以静态接口证。 仅报告。

### [CogVLM2 main：生成示例显式传 Top-K](https://github.com/zai-org/CogVLM2/commit/dda1f097d3afb355fd1612a6052ff081273ddc4c.patch)

[UTC08 小时公开档](https://data.gharchive.org/2024-06-21-8.json.gz) 的 PushEvent 39496471254 在 08:25:24Z 将 dda1f097… 放到当时 THUDM/CogVLM2 main。四个入口的传参增 top_k=1，API 根据 temperature 决定采样分支；关闭采样时这项不足以说明解码行为改变。未加载模型，比较限指定函数、依赖和工作点。 仅报告。

### [ReaLHF #9：批输出汇聚对齐较短生成的 padding](https://github.com/openpsi-project/ReaLHF/pull/9)

[Patch](https://github.com/openpsi-project/ReaLHF/pull/9.patch) 9661255f7ee8… 只在 gen_len < max 时把 pad 长度从反号改为 max−gen_len，同时用于 token、logprob 和可选 mask。较短元素现在按选定最大长度右填，恢复后续合并预期维度。未验证所有动态批量或实际 PPO。PR 服务器创建 09:44:04Z、合入 09:44:12Z，主线 be6c9ce88…，同日 arXiv 机制不重复评价。 仅报告。

### [AWS Bedrock：Claude 3.5 Sonnet 的区域交付](https://aws.amazon.com/blogs/aws/anthropics-claude-3-5-sonnet-model-now-available-in-amazon-bedrock-the-most-intelligent-claude-model-yet/)

AWS 原 article:published_time=2024-06-20T09:26:13-07:00 是 BJT06-21 00:26:13。受限于公告时 N. Virginia 和模型 anthropic.claude-3-5-sonnet-20240620-v1:0，作者示例区分 Bedrock 入口与 Anthropic API。官方模型卡、基础模型与 Artifacts 已在前窗的作者首次公开。这里保托管可用范围和接口身份，样图、质量、其它地区与实时配置未获额外证据。 仅报告。

### [DeepSeek-Coder-V2 Lite：作者澄清末轮模板空白影响](https://github.com/deepseek-ai/DeepSeek-Coder-V2/commit/b945d8135e85b73286b1735c9b935d2a46fc825d.patch)

原 README 之前已有手工渲染例子；本变更明确模型读到最后一轮 Assistant 角色标记时不得凭直觉增补尾空格，作者报告 16B Lite 可能在语言或字串生成上偏离。公开小时档的同 SHA fork Push 39496271165 在 UTC 08:18:38Z（北京 16:18:38），给确切对象的公开上界，不证明最早 upstream push。另一个 5079bdb62fa7 只增加 arXiv 入口和引用。留客户端模板和 tokenizer 的相容边界，不外推全部模型或声称已复现。 仅报告。

## 5. 缺口与下一步

- **本窗终态保留项。** Google Research／DeepMind、OpenAI、Anthropic、FAIR、DeepSeek、Kimi、智谱、Seed、文心与 MiniMax 的同期完整日目录存档见 [来源记录](../_sources/daily-20240622/SOURCE_EVIDENCE.md)。没有可读原始目录的部分不用于正面证据、Books 或无遗漏断言。收到同期完整列表、具时钟的机构原文或可确认的产品工件时，仅重开受影响行。Seed 的 5 个论文和 29 个博客缺页以同年度实际原字段重开。
- **具名日期保留。** LOFT 仓库 README 的回顾记录将链接和数据的初次放出记为 June 20，日级字段没有北京时间边界。现有原仓对象未证在此论文公开前已有同一正文。收实际本日论文，若取得早期可访问的带时钟完整正文，只重开相应证据角色。GLM-4-9B-Chat 的精确 f07eca195／1c2a8016 仅对象证据；须有可回验的同期公开页面或官方发布事件连接这两个确切身份再重开。Tender 定年和会期已有一手线索，若得 06-21 之前作者 PDF 的实际发布记录，仅重开该论文的同族差额。
- **停止范围。** 腾讯混元全源及识别出的同身份，和已经停止的 Google OpenReview，只有用户明确恢复对应范围或给授权直接原件才定点重开。
- **窗外手交。** Meta Cookbook 06-21 UTC17:19～18:04 的 RAFT／PEFT 是北京时间 06-22 对象，已交次日报告作者。08:18Z 的 DeepSeek 后到模板勘误和 06-17 的技术稿是不同角色，不能倒换日期。

## 6. 复核

复核者：/root（独立于本日报作者）

结论：通过

- /root 已独立校准首先送审的 Tender、D2O、LOFT、APPL、AdaMoE、RoPE、BoA、BiLD、Elliptical Attention、SDQ、SmartSpec、ReaLHF、双层优化、LiveMind、指令预训练与 GraphReader。该批已据原件约束到实际对照和首次角色。
- /root 对 ReaLHF Ch36 写前及实际写后独立通过。写前 b52114106f3fda1f57c13f70956135fbda53f25643289394c54485546e54206b，写后 d8bc0a86ca1bc0426fa46f4d1a87084103054cc36e64e293146bd3637f94be2b，原暂存对象 76918289ed2c663b33dadd083e9b39e02bdd8ceb 保留；单段放原 phase 布局比较与 Rollplex 之前，保同版本本地别名、参数和数据的分区、optimizer authority、实际驻留与传输条件。
- 独立复核 14 个到期来源和 2 个具名表外入口，回读 Friday 同版原档和前后控制，核 794／113／505 共 1,412 唯一身份。原榜与 1,712 个注册 DOI 的日期口径分开，复查 BJT 和两个登记较早的 Cross；未把题名宽列表或 stat.ML 未恢复的档案计为全量候选。
- 确认 75 项独立身份的正表与证据段精确对应，69 项带原公告号（54 New、2 Cross、13 Replacement），另 6 项按官方包、原始公告或同期公共事件核证。回读全表的采用理由和证据边界，复看 Tender 的定点硬件对照、D2O 的缓存聚合、LOFT 的初始可见性与论文评测、APPL 的五月旧包与后到对照、SmartSpec 的 goodput 条件、ReaLHF 的物理重排。原权重及数据库权限不由实现示例推出。逐项查 13 个重要修订的实际差分，尤其是 LongBench 新增无上下文对照、WWW 的面积约束、LR-QAT 新增同位宽比较，以及早先同族和窄静态修复。
- 分层回查 N20／84／143 范围、N104／172 证据门槛、N394／581 和 N762–765 停止范围、R1045／1141／1177／1202／1269 的新旧差异。已证的 OpenAI .35.2、百度千帆 .17、CogVLM2、ReaLHF #9、Bedrock 区域角色和 DeepSeek 模板修复均按精确时间及角色，不把前版公共 PR、只改引用的提交及平台状态当新机制。保 §5 的具名隔离及重开条件。
- 两处已有覆盖回读至 Ch45 缓存聚合与 Ch48 负载自适应候选预算。以上 Ch36 Books 写后复核与当前实盘及原暂存身份一致。V3、75 个身份表证一致、旁证内链及工作树与暂存区空白检查通过。
