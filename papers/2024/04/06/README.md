# Daily Research — 2024-04-06

**规范：** V3
**窗口：** 2024-04-05 ～ 2024-04-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:50:15+08:00

## 1. 结论

这一天最值得记住的是：**压缩前后可逆，不等于压缩后的序列容易学；低秩权重与仅在若干 token 位置修改激活，也不是同一种部署产物。** Equal-Info Windows 的反例已补入 Ch11；Ch30 已实际覆盖非零因子的基座补偿和位置化激活干预，不重复写入。推理侧，W4A4 的难点可能从输入激活移到权重，小模型副本的收益则取决于单卡是否还有可用资源。评价侧，排序校准、解释忠实度和错误检测各有不同分母，不应由同一个综合分数批准。

原始 CS 公告三组为 New 339、Cross-list 39、Replacement 235（未按材料家族去重，不是待逐篇审阅队列）。在项目主题切片内保留 32 个候选家族，其中 9 项为重要修订。对应证据及 Books 处置已独立复核：1 项整合、2 项已有覆盖、29 项仅报告。未复现实验或宣称生产性能，外部限制仍见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)；[News RSS](https://openai.com/news/rss.xml) 的 04-04～04-06 北京日切片，目标日 [Klarna](https://openai.com/index/klarna/) 仅是应用案例；微调 API 在前一日。 | 已检查 | 无；RSS 只支持实际可见切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与 [Alignment News](https://www.anthropic.com/news?subjects=alignment)夹看 04-02 可靠性原帖至 04 月后续发布；按日期和 Claude 3/技术研究标题定点补检。 | 已检查 | 可见入口无确认的当窗技术首发。 |
| SRC-GOOGLE-AI | [DeepMind Blog p8/p9](https://deepmind.google/blog/page/8/)、[Google Research Blog](https://research.google/blog/)相邻 03-29/04-09 以及 [DeepMind Papers p5](https://deepmind.google/research/publications/page/5/) 定点筛；04-05 的科学研究按阶段边界关闭；Mirasol3B 由原榜修订入窗。 | 已检查 | 不把目录条目的日期当正文首次公开。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)与 [Blog p8](https://ai.meta.com/blog/?page=8)，SceneScript 至 OpenEQA 定界；核本窗相关视觉/模型研究，PointInfinity 原文由原榜确认。 | 已检查 | 未见同窗独立模型技术帖可与该论文另计事件；不推断目录全量。 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/)、[32B 正文](https://qwenlm.github.io/blog/qwen1.5-32b/)及具名 [Base](https://huggingface.co/Qwen/Qwen1.5-32B/commits/main)、[Chat](https://huggingface.co/Qwen/Qwen1.5-32B-Chat/commits/main) 当窗变化。 | 受阻 | 确认 LICENSE 和卡片提交，不确认 Base 卡与文件矛盾时的有效发布/许可，见 §5。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[更新日志](https://api-docs.deepseek.com/updates/)、DeepSeekMath 至 V2 的具名原件定界。 | 受阻 | 不足以恢复该日原始技术目录。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)、[组织历史仓](https://github.com/MoonshotAI)定界至 04-05；当日仓内 API 定点请求未取得有效列表。 | 受阻 | 仓目录不能覆盖平台公告；未把空响应算作零命中。 |
| SRC-TENCENT-HUNYUAN | 按本批已有授权维持暂停，未访问/恢复该来源或等价入口。 | 受阻 | 暂停不是该来源的历史零命中，见 §5。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)，GLM-4/CogView3 定点定界；关联 AutoWebGLM 由原始论文公告独立确日。 | 受阻 | 机构旧研究目录不可逐日恢复；论文不等其另有同日发布公告。 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers) 官方 2024 API 切片，论文 token 0/20/40、博客 token 0/20 至停止，已返回内容北京日无窗内卡片。 | 受阻 | 实返 47/52、2/31；不能覆盖未返回记录。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[Paddle 项目](https://github.com/PaddlePaddle/ERNIE)与 [2024 Q1 原件](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)定点定界。 | 受阻 | 可见目录旧端不足，季度说明不能确日。 |
| SRC-XIAOMI-MIMO | [官方项目](https://mimo.xiaomi.com/)与[首代技术报告](https://arxiv.org/abs/2505.07608)，该来源世代始于窗外 2025 年 5 月。 | 不适用 | 不推断其他小米研究。 |
| SRC-MINIMAX | [中](https://www.minimax.cn/blog)、[英](https://www.minimax.io/blog)、[Agent 技术博客](https://code.minimax.io/docs/techblog)及 [公开仓](https://github.com/MiniMax-AI)，只定点窗口及 abab6.5 窗外邻界。 | 受阻 | 尚不能恢复该日旧技术档。 |
| SRC-ARXIV | [官方公告原榜归档](https://web.archive.org/web/20240405043353id_/https://arxiv.org/list/cs/new)；三组至页尾按十二类主线词族和标题补检，精确版本及修订切片见 [发现记录](../_sources/daily-20240406/DISCOVERY.md)。 | 已检查 | 本窗不能由论文量证明全学科召回。 |
| SRC-LLAMA-CPP | 具名 CPU kernel 发布线索回查上游关联的 [llamafile 0.7 原版](https://github.com/Mozilla-Ocho/llamafile/releases/tag/0.7)，属 03-31；04-25 官方文章是后续，不是 04-05 上游变化。 | 已检查 | 仅处理具名线索，未扫描版本史。 |
| 补检：[Cohere](https://cohere.com/blog/command-r-plus-microsoft-azure) | Command R+ 由官方首帖定界于 04-04 北京日；同一模型的卡与附件不凭上传时间另开候选。 | 已检查 | 作为窗外边界，不改变已有日期。 |

未扫描每周组、不运行 Catchup；没有触发其余按需入口。暂停的 OpenReview 路径和不可分等价材料未恢复。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Training LLMs over Neurally Compressed Text](https://arxiv.org/html/2404.03626v1) | 2024-04-05 | 独立按比特数封窗，使无损但难学的连续码流恢复局部可学习性；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#当-token-进入-scaling-contract比较单位必须回到信息量) |
| [ReFT: Representation Finetuning for Language Models](https://arxiv.org/html/2404.03592v1) | 2024-04-05 | 可训练支集从线性权重转到所选层/位置的 hidden state；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) 中“合并也不必是适配链的终点” |
| [PiSSA: Principal Singular Values and Singular Vectors Adaptation of Large Language Models](https://arxiv.org/html/2404.02948v1) | 2024-04-05 | 用主奇异成分初始化适配器而以残差继承基座函数；2 + 1 + 3 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#初始化缩放与因子优化的几何) |
| [Mitigating the Impact of Outlier Channels for Language Model Quantization with Activation Regularization](https://arxiv.org/html/2404.03605v1) | 2024-04-05 | 联合约束输入 QAT 和输出峰度，不把激活误差转移到权重后忽略；2 + 2 + 2 = 6 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM`，保留有限反例，不把单一训练配方写成通用 W4A4 条件 |
| [Towards Pareto Optimal Throughput in Small Language Model Serving](https://arxiv.org/html/2404.03353v1) | 2024-04-05 | 单卡独立实例可能提高已不能靠大 batch 改善的工作点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-SCHEDULING`，版本和负载局部反例 |
| [Optimizing the Deployment of Tiny Transformers on Low-Power MCUs](https://arxiv.org/html/2404.02945v1) | 2024-04-05 | 离线重排 Q/K 和 depth-first tiling 分开优化计算及工作集；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`INFER-GPU-MEMORY`，限 MCU encoder |
| [Uncertainty in Language Models: Assessment through Rank-Calibration](https://arxiv.org/html/2404.03163v1) | 2024-04-05 | 连续质量标签和不确定性排序不必经二值阈值或绝对概率标度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，一个特定分箱估计方法 |
| [The Probabilities Also Matter](https://arxiv.org/html/2404.03189v1) | 2024-04-05 | 解释干预的标签分布位移检验不局限于 argmax 翻转；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，干预和解释匹配均为局部代理 |
| [Evaluating LLMs at Detecting Errors in LLM Responses](https://arxiv.org/html/2404.03602v1) | 2024-04-05 | 自然错误评估中强判别器低召回，投票不自动修复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，保受测错误分层和评价反证 |
| [Many-to-many Image Generation with Auto-regressive Diffusion Models](https://arxiv.org/html/2404.03109v1) | 2024-04-05 | 序列 factorization 在图间自回归、图内扩散，能组合多个条件图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`，一致性代理不等世界状态 |
| [PointInfinity: Resolution-Invariant Point Diffusion Models](https://arxiv.org/html/2404.03566v1) | 2024-04-05 | 固定大小 latent 与可变外点数使训练和推理分辨率可分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`，限点云与所测质量轴 |
| [LongVLM: Efficient Long Video Understanding via Large Language Models](https://arxiv.org/html/2404.03384v1) | 2024-04-05 | 段内合并、按顺序拼段和全局特征并存；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION`，局部视听任务的条件对照 |
| [CoMat: Aligning Text-to-Image Diffusion Model with Image-to-Text Concept Matching](https://arxiv.org/html/2404.03653v1) | 2024-04-05 | 用冻结 caption 读出纠正被忽略条件，并暴露奖励代理和属性不敏感；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`，限 SDXL 微调对照 |
| [How Easily do Irrelevant Inputs Skew the Responses of Large Language Models?](https://arxiv.org/html/2404.03302v1) | 2024-04-05 | 相似度很高但无回答证据的段落比随机噪声更能暴露检索盲区；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG`，限构造的 QA 扰动切片 |
| [Untangle the KNOT](https://arxiv.org/html/2404.03577v1) | 2024-04-05 | 分开核对冲突事实的提取、显式推理与隐式推理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG`，压力测试不是全域写实 |
| [An Incomplete Loop](https://arxiv.org/html/2404.03028v1) | 2024-04-05 | 从样例预测、解释规则和跟随规则三种操作可以解耦；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`WORLDVIEW-LLM-INTELLIGENCE`，受控合成和翻译任务 |
| [How does Multi-Task Training Affect Transformer In-Context Capabilities?](https://arxiv.org/html/2404.03558v1) | 2024-04-05 | 函数族课程递进时混入旧任务，与纯难度切换分属不同训练选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-PRETRAINING`，模型与分布受限 |
| [DELTA: Decomposed Efficient Long-Term Robot Task Planning](https://arxiv.org/html/2404.03275v1) | 2024-04-05 | 场景图与语言子目标交给符号规划，计划可行性不等生成合理性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-PLANNING`，预构建场景和全观察假设 |
| [AutoWebGLM](https://arxiv.org/html/2404.03648v1) | 2024-04-05 | 通用低风险网页观测压缩与动作可见性，以及跨站评价边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-TOOL-CALLING`，仅可分离的良性表示证据 |
| [Min-K%++: Improved Baseline for Detecting Pre-Training Data from Large Language Models](https://arxiv.org/html/2404.02936v1) | 2024-04-05 | 模型训练数据审计应区分时间代理标签和同域已知成员；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-DATA`，只用审计有效性边界 |
| [Sailor: Open Language Models for South-East Asia](https://arxiv.org/html/2404.03608v1) | 2024-04-05 | 小代理模型作为语言/来源配比的筛选器，受固定 token 预算与迁移误差约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-DATA`，无跨规模最优保证 |
| [MuLan: A Study of Fact Mutability in Language Models](https://arxiv.org/html/2404.03036v1) | 2024-04-05 | 可变性和 1:1/1:N 关系分层影响事实探针与更新评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`WORLDVIEW-REPRESENTATION`，置信筛选和关系类型限制 |
| [Reevaluating Bias Detection in Language Models: The Role of Implicit Norm](https://arxiv.org/html/2404.03471v1) | 2024-04-05 | 仅交换显式身份会使不对称的自然提及率进入模板测量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，模板反例不是群体偏见结论 |
| [Learning a Fourier Transform for Linear Relative Positional Encodings v2](https://arxiv.org/html/2302.01925v2) | 2024-04-05 | 重要修订：新增语言任务前向/峰值内存曲线与局部性诊断；不重复评分 | 深入完成 | 仅报告：`MODEL-POSITION-ENCODING`，仅结果差分 |
| [REST v2](https://arxiv.org/html/2311.08252v2) | 2024-04-05 | 重要修订：加小模型 draft 强基线和 MT-Bench 库预算证据；不重复评分 | 深入完成 | 仅报告：`INFER-SPECULATIVE-DECODING`，batch 1 的对照反证 |
| [Mirasol3B v3](https://arxiv.org/html/2311.05698v3) | 2024-04-05 | 重要修订：加相同总 combiner 维度下的有/无时序自回归对照；不重复评分 | 深入完成 | 仅报告：`MULTIMODAL-REPRESENTATION`，不推广架构榜单 |
| [Ziya2 v2](https://arxiv.org/html/2311.03301v2) | 2024-04-05 | 重要修订：新增分阶段数据属性及由属性预测 loss 的局部拟合；不重复评分 | 深入完成 | 仅报告：`TRAIN-DATA`，阶段/质量指标不能分离因果 |
| [Crafting In-context Examples according to LMs’ Parametric Knowledge v2](https://arxiv.org/html/2311.09579v2) | 2024-04-05 | 重要修订：加入两组 NLI 数据核验示例熟悉度条件；不重复评分 | 深入完成 | 仅报告：`AGENT-PROMPT`，小差不推普遍规律 |
| [Eliciting Latent Knowledge from Quirky Language Models v3](https://arxiv.org/html/2312.01037v3) | 2024-04-05 | 重要修订：加入 PGR 分母及配对读出控制，限定 probe 的转移解释；不重复评分 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，构造模型的探针标尺 |
| [ViTamin v2](https://arxiv.org/html/2404.02132v2) | 2024-04-05 | 重要修订：增加对照纯卷积、GeGLU、通道和 norm 的逐层比较；不重复评分 | 深入完成 | 仅报告：`MULTIMODAL-REPRESENTATION`，新增消融，不改上一报告的 v1 归属 |
| [From Language Modeling to Instruction Following v3](https://arxiv.org/pdf/2310.00492v3) | 2024-04-05 | 重要修订：加第二基座家族并收窄 head 指令词证据的显著层段；不重复评分 | 深入完成 | 仅报告：`TRAIN-SFT`，词对读出不识别因果能力模块 |
| [L2MAC v4](https://arxiv.org/html/2310.02003v4) | 2024-04-05 | 重要修订：加入 164 个良性短程序题的独立评估，区别长程序自测与隐藏单测；不重复评分 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，限定评估合同 |

## 4. 证据与知识整合

### [Training LLMs over Neurally Compressed Text](https://arxiv.org/html/2404.03626v1)

§3.3/Fig. 2：M1 给出算术编码概率；封窗前按压缩后的 bit 阈值而非原文字符数截断，重置 M1 上下文和算术编码器，M2 才看到边界固定、可分别回读的单位。§4/Figs. 3–4、§5.1、App. A Table 9：连续 AC 即使直接以 bit 作 token 也接近均匀猜测；16-bit/65k 的短窗在受测文本优于长窗。2B 同规模示例中短窗约 0.94 bits/byte，较 byte 模型 1.03 好，仍逊 SentencePiece 的 0.87；短序列是步数轴，含 M1 的 FLOPs/byte 是估算轴，不是端到端时间。§3.7–3.8 的 codec 数值复现与训练、回读成本同样必要。实际新增于 Ch11“当 token 进入 Scaling Contract”末段；书稿独立写后核对了精确 v1、前段 byte/BPE 计量及后段路径概率接口，保留子词反侧与非墙钟边界，无重复 owner。

### [ReFT: Representation Finetuning for Language Models](https://arxiv.org/html/2404.03592v1)

§3、Fig. 2、§4/7：LoReFT 用冻结基座的 hidden state 做低秩仿射干预，只在声明的层与 prompt 前/后缀位置应用；短 prompt 太短还会裁剪，是否共享干预权重另配。§4 的常识/算术/指令/GLUE 比较支持少训练参数的替代枝，部分基线取自别的工作，不能用参数百分比推出等预算训练、服务加速或因果解释。固定矩阵无法一般地复现“相同表示、不同位置给不同修正”；[Ch30](../../../../books/part-04-training-system/30-lora.md) 已明说绑定干预层、token 位置及读出，不能从权重 LoRA 能合并推到干预运行期免费。

### [PiSSA: Principal Singular Values and Singular Vectors Adaptation of Large Language Models](https://arxiv.org/html/2404.02948v1)

§3–4：PiSSA 把原矩阵在选定 rank 的主奇异部分放入可训练因子，其余放入冻结残差；在同一缩放口径下，两者之和在起点才等于原矩阵。后续可训练因子并非永远限制在初始奇异支集。§4 的 rank、任务和快速 SVD 对照支持给初始化加结构先验，不支持任意任务收敛保证或可忽略分解费。Ch30 已在初始化小节写明真实缩放补偿 `W_res=W₀−sB₀A₀`、选择谱端点与后续能力回归的边界。

### [Mitigating the Impact of Outlier Channels for Language Model Quantization with Activation Regularization](https://arxiv.org/html/2404.03605v1)

§3–5.3：训练输入时仿真整数且学习截断，输出施加峰度约束，再以 GPTQ/RTN 量化权重；只在输入做 QAT 时，对尾通道的负担可能在权重端回来。Table 1 的约 1B/C4、GPTQ W4A4，PPL 从 QAT 的 25.32 到加峰度的 24.57，原 W16A16 是 23.57，不能称无损；300M 的收益较小，直接正则权重也有不收敛反面。§5.3 的 8×H100 计时是训练实现、不是服务；真实部署精度、并发和可用 INT4 路径另验。故保有用的失败边界，不以单一训练配方置换 Ch49 的校准与执行 Gate。

### [Towards Pareto Optimal Throughput in Small Language Model Serving](https://arxiv.org/html/2404.03353v1)

§3–6/Figs. 1–7：ShareGPT 请求、512 input、主配置最多 256 output，vLLM 0.1.7、A100 40GB，OPT 125M～13B；单卡复制实验使用 125M/1.3B/2.7B，实例各分显存但计算共享、非 MIG/MPS。125M 所测工作点明显受益，2.7B 两副本只略提吞吐；延迟和功率趋势不能与其他模型/长度混称。未给可直接复用的尾部 SLO，作者还指明 CPU launch/后续 CUDA Graph 可能改变配置结果；不把副本策略当成本最优或单请求延迟保证。

### [Optimizing the Deployment of Tiny Transformers on Low-Power MCUs](https://arxiv.org/html/2404.02945v1)

§IV–V：利用乘法结合律离线预合并 Q、K 投影，适用于所测的输入维度/单头投影矩阵尺寸；若 fused `E×E` 权重变大，不必然省空间或算量。另一条 depth-first 切分 Attention 以减少所需同时驻留的图，不要求物化完整矩阵。GAP9、STM32H7/L4 与 CMSIS-NN/PULP-NN 的 8-bit 小型 encoder 比较不能直接外推到服务 GPU、任意序长或数值等价的低精实现。

### [Uncertainty in Language Models: Assessment through Rank-Calibration](https://arxiv.org/html/2404.03163v1)

§3–5：同一组生成读连续质量（如 ROUGE/METEOR）和不确定性的排序，按不确定性分箱估计平均质量的单调条件；函数是排序代理而非概率可靠度。GPT-3.5-turbo/TriviaQA 的阈值更换会改 AUROC 的二元人口，RCE 避免该阈值但仍受质量评估器、分箱、样本和 ties 影响。良好排序不能授权任何绝对置信阈值。

### [The Probabilities Also Matter](https://arxiv.org/html/2404.03189v1)

§2–4/Table 1：记录干预造成的标签分布 TVD，而非只问标签是否翻转，再核解释提及与位移的相关性；在 ECQA，原 CT 较低的“不忠实”部分来自解释频繁提及所有干预词。Llama2-7/13/70B、20-shot、e-SNLI/ECQA/ComVE 下，解释先后顺序也变更协议。原文只用单词扰动与词匹配；可能遗漏改述、引入非保义扰动，不认证模型内部机制。

### [Evaluating LLMs at Detecting Errors in LLM Responses](https://arxiv.org/html/2404.03602v1)

§3–5/Table 4：按真实生成的已标注错误作为 recall 分母，分模型和任务。以 GPT-4 0613 的 FgFactV 输出为例，Claude 3 Opus/ GPT-4 0613 detector 的平均召回仅 6.8%/11.9%，人类是每设置 35 例的比较，不能跨表概括所有任务。多数投票／自一致在原实验没有稳定解决；放行门不能只验总体准确率或“解析说得通”。

### [Many-to-many Image Generation with Auto-regressive Diffusion Models](https://arxiv.org/html/2404.03109v1)

§3–5/Fig. 4、Table 1 与 §9：使用先前图像表征决定下一张图的条件，图像自身在扩散过程中形成；合成 MIS 测试子集比的是图像内容/风格一致性，训练的 12M 组并非 12M 独立真实场景。前样本条件过少时仍偏离预期对象数，作者也指出人脸细节局限；不用一致性代理推实时环境状态、物理正确性或身份生成能力。

### [PointInfinity: Resolution-Invariant Point Diffusion Models](https://arxiv.org/html/2404.03566v1)

§3–4、Tables 1–3/Fig. 3：点流读取/写回固定长度 latent，测试点数可大于训练的 1,024；CO3D-v2 上取定长采样再测 CD@1k 及 PSNR，较高分辨率在一定范围改善表面指标，Point-E 对照却退化。提高点数增加实际推理时间/内存，并和样本变化度有取舍，不是数学不变性或无限分辨率免费。

### [LongVLM: Efficient Long Video Understanding via Large Language Models](https://arxiv.org/html/2404.03384v1)

§3–4/Table 3：CLIP patch 段内分层合并、按时间拼接，另取跨帧 CLS 全局特征供 LLM 注意力读取。相同研究设计下比较局部 3D 池化、段内合并、全局/局部顺序；局部与全局的有限消融支持互补，不保证均匀抽帧保住全部事件，也不把视频回答评价当视频状态真值或服务计时。

### [CoMat: Aligning Text-to-Image Diffusion Model with Image-to-Text Concept Matching](https://arxiv.org/html/2404.03653v1)

§4–5/Figs. 5–6：冻结 caption 模型对生成图/提示的一致性产生训练反馈，属性绑定另加注意力约束，另以判别器约束过拟合后的画质退化。SDXL 与文图对齐 benchmark 的有限消融显示 caption 本身对属性不敏感；梯度、额外训练与 evaluator 也付费。注意力小不是所有语义错配的因果起源，固定 evaluator 上升不等全面视觉质量。

### [How Easily do Irrelevant Inputs Skew the Responses of Large Language Models?](https://arxiv.org/html/2404.03302v1)

§3–5：先测给定问题的闭卷答案，再对 PopQA 等任务加入不同语义贴近程度但不提供答案的段落，并检查检索相似程度与答案变化。相似度不是证据性，普通随机段落不能替代近邻但不支持答案的压力测试。构造数据、闭卷初始正确过滤和有限模型影响人口，不以受干扰频率推线上分布。

### [Untangle the KNOT](https://arxiv.org/html/2404.03577v1)

§2–4：对与模型记忆冲突的外部内容分开测直接提取、有提示推理与隐式推理；原文比较 prompt、解码和 SFT 条件。会复述外部答案不等能跨推理链持续使用它，数据构造也不保证所有冲突都应以外部文本为准。局部协议的优胜不替代真实来源权威或反馈机制。

### [An Incomplete Loop](https://arxiv.org/html/2404.03028v1)

§2–4：四个 GPT/LLaMA 系模型在算术函数和机器翻译切片中分别做指令跟随、少样例预测、从样例描述规则；能预测不保证会描述，同一任务的描述质量也不保证消费者能跟随。两类人口与交互配置不足以证明模型分别采用人类的三种认知机制。

### [How does Multi-Task Training Affect Transformer In-Context Capabilities?](https://arxiv.org/html/2404.03558v1)

§3–5 函数族实验：递进难度的任务序列中，保留早先任务的样本混合，与仅逐段推进或静态混合作对照；在受测函数族观察到部分收敛/泛化差异。递进和混合改变训练曝光，不能把观察提升直接用于任意自然语言预训练、规模或遗忘上界。

### [DELTA: Decomposed Efficient Long-Term Robot Task Planning](https://arxiv.org/html/2404.03275v1)

§III–IV/Fig. 2：用预建场景图生成原子子目标及符号问题，各子计划解后状态被用作下一个子问题的输入；这让符号求解与 LLM 的语义提出分工。家庭环境规划对照依赖全可观察、正确环境图和领域条件；符号层可求解不保证现实感知、动作权限或实际控制安全，报告不采这些泛化。

### [AutoWebGLM](https://arxiv.org/html/2404.03648v1)

§2–3/Tables 2–3：只取对普通网页建立较短结构化观测并保留可交互性标识的良性设计，以及 AutoWebBench 的已见/未见站点分层（各人工过目 50 轨迹）和 step success 的边界。单步指标不能认证整任务完成或跨站稳定。未采集、复现或转述自动化步骤、越权、权限规避、攻击任务或资产；不以浏览器任务分数当生产许可。

### [Min-K%++: Improved Baseline for Detecting Pre-Training Data from Large Language Models](https://arxiv.org/html/2404.02936v1)

§4/Tables 1–2/App. A 只用于验证数据审计。WikiMIA 以事件时间构造标签，与同域明确 train/test 的 MIMIR 不等价；改善在 Pythia 160M/MIMIR 甚至有小幅反侧。整体 AUROC 不能替代低误报下召回、提供单条文本确证或隐私保证。未采用检测配方、数据提取或成员攻击设计。

### [Sailor: Open Language Models for South-East Asia](https://arxiv.org/html/2404.03608v1)

§2.3/§3.2/Figs. 3/5：以较小模型试多种语言/来源混合及固定配额，用验证 loss 回归缩小搜索，再把配比应用到 Qwen1.5 派生的多种规模。120M 英文→区域语种对照显式有 trade-off，生产配比则用 0.5B 代理；不能混为相同运行，也未证明配比从代理无误迁移或每项增益都归配比。只留预算与验证接口。

### [MuLan: A Study of Fact Mutability in Language Models](https://arxiv.org/html/2404.03036v1)

§3–6/Tables 1–3：按时间可变性、稳定 1:1/1:N 划分关系，分别核回答置信、最后位置探针和直接知识编辑结果。选入编辑的又是该模型本来答对且高置信的样本，probe 能区分标签也不证明存在稳定可写的独立存储。用来提醒事实更新的评估需分层，而不是通用事实记忆结论。

### [Reevaluating Bias Detection in Language Models: The Role of Implicit Norm](https://arxiv.org/html/2404.03471v1)

§4–7：显式身份交换的英文情感分类模板对某些人口得到反常差分；作者把不对称的自然提及率与预训练文本分布作为解释。受限模型、模板与微调设置没有独立识别具体训练语料因果，也不是实际群体态度的无偏估计。可取的是需校核未标记与显式提及两个基线。

### [Learning a Fourier Transform for Linear Relative Positional Encodings v2](https://arxiv.org/html/2302.01925v2)

对照 [v1](https://arxiv.org/html/2302.01925v1)：学习相对位置的频谱表示和 WikiText-103 评估已有，本窗只采 v2 文本性能段/Fig. 1 的不同序长前向及峰值内存比较，以及 App. C.2 有限近／远 attention 诊断。低秩特征维、6 层 decoder 和 TPUv3/V100 的测试合同不等现代服务的端到端加速，也不能用一条序列的可视化证明通用长程泛化；排除科学任务分支。

### [REST v2](https://arxiv.org/html/2311.08252v2)

相对 [v1](https://arxiv.org/html/2311.08252v1) 的纯 AR 对照，本次 Table 1/Appendix A 加入多个 draft LM/长度中的强对照。单 A6000+96 CPU 核、batch 1，CodeLlama-13B/HumanEval 1-shot greedy 的传统 speculative 为 19.39 ms/token，REST 19.53，不能声称检索永远胜。MT-Bench 的附表还区分 465MB 与 12GB 数据库的取数成本；不是尾延迟、同资源服务吞吐或缓存占用量保证。

### [Mirasol3B v3](https://arxiv.org/html/2311.05698v3)

时齐音视频与时不齐文本的路径在 [v2](https://arxiv.org/html/2311.05698v2) 已有。v3 §4/Table 6 额外把 AR 的 `T` 个 `K` 维压缩单元与 non-AR 的 `T×K` 总维数相配后比较，作者的 MSRVTT-QA 例子仍偏向 AR 并显示多帧有益。相同总表示维数不等训练/运行预算一致，单一任务也不覆盖音频、长序或服务。

### [Ziya2 v2](https://arxiv.org/html/2311.03301v2)

对 [v1](https://arxiv.org/html/2311.03301v1) 限定 §7 的差分：新增以 coherence/readability 等属性描述阶段语料，并给出数据受控混合与损失拟合的局部探索。阶段表同时显示 Stage 2→3 的 MATH 增而 CMMLU 降；已知训练/数据和阶段累计预算一起变，不能把末段成绩或拟合称作独立的普适 scaling law。

### [Crafting In-context Examples according to LMs’ Parametric Knowledge v2](https://arxiv.org/html/2311.09579v2)

[v1](https://arxiv.org/html/2311.09579v1) 已有 GSM8K；§3.3/Table 2 的 RTE dev/SNLI test 是新的检验。按模型先验代理选出来的一半熟悉组为 79.8/71.0，随机为 79.1/69.3；分属不同数据切分。熟悉度并非直接读取知识，弱差不能支持任意模型的精确最佳配比。

### [Eliciting Latent Knowledge from Quirky Language Models v3](https://arxiv.org/html/2312.01037v3)

与 [v2](https://arxiv.org/html/2312.01037v2) 的原始 transfer AUROC 分开：§4.4/Table 1 中 PGR 把探针超过弱下界的 AUROC 放进强/弱差额分母；分母很小时个别数据集数值异常，均值不能等于获得同百分比的事实知识。配对方法消费不同 token 位置/有无明示候选答案，不与末 prompt 探针混称同权限；构造的 quirky 行为不等真实黑箱检测。

### [ViTamin v2](https://arxiv.org/html/2404.02132v2)

相对 [v1](https://arxiv.org/html/2404.02132v1) 与 [04-04 日报](../04/README.md) 处理的初版，v2 App. A/Tables 8–10 新增近参数量的 ViT-B/纯 MBConv-LN/混合 ViTamin 对照及宽度、norm 消融。表 8 的混合 87.5M 在该 ImageNet 设置 50.8%，纯 MBConv 87.3M 为 45.8%；各深度/结构并非只换单一组件，其他 VLM 训练数据仍可能不同。差分支持设计空间，未证明普遍最优或吞吐。

### [From Language Modeling to Instruction Following v3](https://arxiv.org/pdf/2310.00492v3)

对 [v2 §5.1/Table 3](https://arxiv.org/html/2310.00492v2#S5.SS1) 的词对读出，v3 p. 6/Table 3 加 Mistral，与 LLaMA 系分别列 1–8、9–16 等层区。按原表 `p<0.05` 只支持两系前 8 层；v2 文称前 16 层，不能把它继承到当前原表。条件只统计发生相关变化的 heads，词对代理和比较范围都不是删除/干预证据；既不证明低层唯一拥有指令能力，也不授权 placement。

### [L2MAC v4](https://arxiv.org/html/2310.02003v4)

[v3](https://arxiv.org/html/2310.02003v3) 的原始长期代码库任务和自建评价已存在。v4 §6.1/App. H.1/Fig. 7 新增 HumanEval 的 164 个短 Python 函数题及留出单测，报告一份最终程序的 pass@1 为 90.2%。不能把最终答案数等同相同 API 调用、推理成本或相同 pass@1 预算，旧论文基线由作者引用并非统一重跑；隐藏单测通过也不验证长代码库的权限、正确性或质量。只采这一良性评价差分，不采用自主代码执行流程或任何可用于攻击的能力。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言，也不作发布授权判断。没有尚可执行的窗内待办。

- **授权暂停**：腾讯混元来源和已暂停的 OpenReview 对象及不可分等价入口仍不恢复；只在收到明确恢复授权后重开对应切片。
- **旧日机构目录**：[DeepSeek](https://api-docs.deepseek.com/updates/)、[Moonshot](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/) 与 [MiniMax](https://www.minimax.io/blog) 的 2024-04-05 北京日主线技术切片未恢复。只在取得能定位该日相关正文的官方历史快照、公告或可核签的同版本镜像时重开对应源；代码组织、季度发布和新版索引不替代旧目录。
- **Seed 可见记录不足**：[论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) 和[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) 的 2024 返回数少于总数；只补官方缺失页、目标日归档或具名的同期官方正文，不借卡片日期倒推首公开。
- **Qwen1.5-32B Base 许可记录不一致**：[当窗 README 树](https://huggingface.co/Qwen/Qwen1.5-32B/blob/cefef80dc06a65f89d1d71d0adbc56d335ca2490/README.md)的 research 标签与 [独立 LICENSE 文件](https://huggingface.co/Qwen/Qwen1.5-32B/resolve/5e391800be7ca46b86630616b96bf94314e060d2/LICENSE)不一致。树只支持提交时间；需同版本官方说明或历史可验证公告，才能判断该日已经公开的条款或是否发生许可变更。不能从本核查给出实际部署许可判断，不移动 32B 正文与先前权重记录。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

核对 14 个每日入口及触发边界，32 个 arXiv ID 唯一，均回到 23 New、9 Replacement 的实际公告和 §4 对应证据。复查连续算术编码与可学性、压缩与实测时间的分界，核 ReFT/PiSSA 当前 Ch30 已真正承载相关部署条件。按层抽检专用 MCU 之外的无关通道分配、特定电信应用、视频扩版、身份时间混淆及纠错/安全信号；AutoWebGLM 和 Min-K%++ 仅保可分离的良性测量界，L2MAC 只收实际新增的受限测试证据。Qwen 文件树冲突不能证明条款变化或上线授权。`apr06_v3` 按精确 v1 检查 Ch11 的实际写入与相邻量尺论证，未把少 token 写成墙钟收益。V3、相对链接与空白检查通过，§5 外部缺口仍隔离。
