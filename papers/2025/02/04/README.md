# Daily Research — 2025-02-04

**规范：** V3
**窗口：** 2025-02-03 ～ 2025-02-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:45:00+08:00

## 1. 结论

本窗最值得保留的是三组不同的取舍：**近似解码以改变输出分布换效用/成本，KV 压缩以重建依赖换容量，长推理以接续/停止策略换可控预算**。这三者都需要重新测最终质量及全路径成本，不能用更高接受率、更小缓存或更长 thinking 代替服务验收。

在已恢复的 arXiv 官方榜单日段和独立 OpenAI 官方事件中，归并得到 19 个候选家族，已完成 12 项标准审阅、7 项深入审阅。AQUA-KV 的复原输入与校准差额已整合到 Ch45，Strassen Attention 的受限关系分解已整合到 Ch14；RSD、Judge Decoding、s1、Jackpot 的相应机制已有覆盖。未恢复的历史 arXiv 列表页及待定身份不计作已检查的首发或候选，本报告不声明无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 [Research](https://openai.com/research/)、[Deep Research 首发正文](https://openai.com/index/introducing-deep-research/) 和[东京官播](https://www.youtube.com/watch?v=YkCDVn3_wiw)；唯一新增家族。 | 已检查 | 原始作者页日期为美国 2 月 2 日；官播归属北京时间 2 月 3 日。 |
| SRC-ANTHROPIC | 官方 [Research](https://www.anthropic.com/research) 的模型、Agent 与防护；[Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers) 定点核期。 | 受阻 | 具名安全家族的精确日期限制见 §5；不当成无命中。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) 和 [Google Research](https://research.google/pubs/) 的模型、训练、推理、多模态与 Agent；Decoding-based Regression 与 arXiv 同一家族。 | 已检查 | 按用户排除准确到单一家族，不接触、不替代，不跳过其余 Google 研究。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 的开源模型、训练与架构；2 月 7 日 [FAIR 批次](https://ai.meta.com/blog/machine-intelligence-research-new-models) 不入窗。 | 已检查 | 无新增机构首发；相关作者论文依 arXiv 去重与精确版本核验。 |
| SRC-QWEN | [Qwen 官方新闻](https://qwen.ai/news)、[Blog](https://qwenlm.github.io/blog/)；近邻 VL、1M、Max 是 1 月旧事件。 | 已检查 | 本窗主题查询无具名新增。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/) 和[官方版本记录](https://api-docs.deepseek.com/updates/)；R1 1 月、V3 更新 3 月；公开新建仓定点补检。 | 已检查 | 本窗主题查询无具名新增。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 和 [MoonshotAI](https://github.com/MoonshotAI) 具名长上下文、模型与 Agent；k1.5 已有 1 月作者正文。 | 已检查 | 本窗主题查询无具名新增。 |
| SRC-TENCENT-HUNYUAN | 用户排除整组，不作抓取、镜像或替换。 | 受阻 | 执行授权不覆盖该组；见 §5，不扩及别的机构条目。 |
| SRC-ZAI | [智谱 Research](https://www.zhipuai.cn/zh/research)、[正式发布说明](https://docs.z.ai/release-notes/new-released)，查 GLM、CogAgent / AutoGLM 及推理多模态，配合定点仓库查询。 | 受阻 | 未恢复当日历史目录；可定位具名发布的边界见 §5。 |
| SRC-BYTEDANCE-SEED | [Seed Research](https://seed.bytedance.com/en/research) 与[论文目录](https://seed.bytedance.com/en/public_papers)，限定语言/视觉基础模型、系统及 Agent。 | 已检查 | 本窗主题查询无具名机构事件；不纳入 AI for Science。 |
| SRC-BAIDU-ERNIE | [ERNIE 博客](https://ernie.baidu.com/blog/zh/)与[官方代码库](https://github.com/PaddlePaddle/ERNIE) 的模型、MoE、多模态及系统切片。 | 已检查 | 本窗主题查询无具名新增；当前仓库并非历史全量存档。 |
| SRC-XIAOMI-MIMO | [具名官方 MiMo 项目](https://api.github.com/repos/XiaomiMiMo/MiMo)创建于 2025 年 4 月，晚于本窗。 | 不适用 | 无。 |
| SRC-MINIMAX | [MiniMax Research](https://www.minimax.io/blog) 与官方代码入口的架构、生成和 Agent 切片；MiniMax-01 1 月发布。 | 已检查 | 本窗主题查询无具名新增。 |
| SRC-ARXIV | [全 cs 日段 A](https://web.archive.org/web/20250207015110id_/https://arxiv.org/list/cs/recent?show=50&skip=1942) 1–50/455、[cs.AI 同日日段 B](https://web.archive.org/web/20250203131144id_/https://arxiv.org/list/cs.AI/recent) 1–50/112，去重后 84 个发现位置；OAI/DataCite 定点补检，主题式题名与摘要筛选。 | 受阻 | 日段后续分页无法恢复；DataCite 精确 DOI 的 ID 年月冲突不能替原榜。具名缺口见 §5，不推及所有宽榜位置。 |
| 表外：[SoftBank](https://www.softbank.jp/en/corp/news/press/sbkk/2025/20250203_01/) | 核 OpenAI 合作/企业系统公告原件。 | 已检查 | 合作、计划和承诺，没有本窗已公开的可核运行机制。 |

查询范围、原榜位置与停止点、候选前筛及版本说明见[发现记录](../_sources/daily-20250204/DISCOVERY.md)。未触发独立的会议批次、协议或代码发布深扫；只读取有候选/修订线索所需的原始材料。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Introducing deep research](https://openai.com/index/introducing-deep-research/) | 2025-02-03 | 将模型选择的搜索、分析和证据合成交付为异步任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Cache Me If You Must: Adaptive Key-Value Quantization for Large Language Models](https://arxiv.org/html/2501.19392v1) | 2025-02-03 | 以相邻层重建值预测当前 KV，仅量化残差并按真实重建输入校准；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45：跨层共享与残差](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一跨层共享到-token--depth-自适应残差) |
| [Reward-Guided Speculative Decoding for Efficient LLM Reasoning](https://arxiv.org/html/2501.19324v1) | 2025-02-03 | 按 reasoning step 奖励门分配 target 调用，主动改变目标分布；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Decoding-based Regression](https://arxiv.org/html/2501.19383v1) | 2025-02-03 | 用数字序列的条件分布同时支持点预测与有形状的密度预测；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [s1: Simple test-time scaling](https://arxiv.org/html/2501.19393v1) | 2025-02-03 | 小型推理 SFT 后可在结束边界延长/收束单条轨迹，不只靠重复采样；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) |
| [Judge Decoding: Faster Speculative Sampling Requires Going Beyond Model Alignment](https://arxiv.org/html/2501.19309v1) | 2025-02-03 | 用目标隐藏表示上的质量头扩大接受集合，不把不一致一律视为任务错误；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Scalable-Softmax Is Superior for Attention](https://arxiv.org/html/2501.19399v1) | 2025-02-03 | 用注意力归一化长度改变 logit 尺度并比较新训、续训与换算子；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Strassen Attention: Unlocking Compositional Abilities in Transformers Based on a New Lower Bound Method](https://arxiv.org/html/2501.19215v1) | 2025-02-03 | 给出单层标准 attention 的有限尺寸下界，与可显式表示高阶交互的构造对比；3 + 1 + 3 = 7 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14：关系阶数](../../../../books/part-02-model/14-self-attention.md#关系阶数也有表达与执行代价) |
| [Efficient Reasoning with Hidden Thinking](https://arxiv.org/html/2501.19201v1) | 2025-02-03 | 压缩每段文字思考为特殊 token 隐态，另用按需 decoder 解读；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [The Energy Loss Phenomenon in RLHF: A New Perspective on Mitigating Reward Hacking](https://arxiv.org/html/2501.19358v1) | 2025-02-03 | 用末层状态统计约束 PPO，比较输出空间 KL/长度约束的另一代理；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Federated Sketching LoRA: On-Device Collaborative Fine-Tuning of Large Language Models](https://arxiv.org/html/2501.19389v1) | 2025-02-03 | 在共享 LoRA 坐标中选择异构子空间更新，避免按客户端重造全局秩；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Vintix: Action Model via In-Context Reinforcement Learning](https://arxiv.org/html/2501.19400v1) | 2025-02-03 | 蒸馏随时间变强的探索轨迹，让固定动作模型在有回报历史时适应；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Jackpot! Alignment as a Maximal Lottery](https://arxiv.org/html/2501.19266v1) | 2025-02-03 | 用 pairwise 胜负博弈分布替代标量排序压扁循环偏好；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [SETS: Leveraging Self-Verification and Self-Correction for Improved Test-Time Scaling](https://arxiv.org/html/2501.19306v1) | 2025-02-03 | 以成对经济性比较并行抽样与顺序修正，给出自验不可靠时的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PixelWorld: Towards Perceiving Everything as Pixels](https://arxiv.org/html/2501.19339v1) | 2025-02-03 | 将同题转到统一 pixel 输入，找出布局信号与精细符号推理的不同适用域；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Low-Rank Adapting Models for Sparse Autoencoders](https://arxiv.org/html/2501.19406v1) | 2025-02-03 | 固定 SAE 而调整被解释模型，改变保行为成本和解释对象；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Enhancing Model Defense Against Jailbreaks with Proactive Safety Reasoning](https://arxiv.org/html/2501.19180v1) | 2025-02-03 | 用按规则先评估请求、再输出防护行为的监督与良性保留目标分账；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [LLM-Generated Heuristics for AI Planning: Do We Even Need Domain-Independence Anymore?](https://arxiv.org/html/2501.18784v1) | 2025-02-03 | 把模型生成的域内启发式交由明确后继与目标判据的经典搜索消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Simulation Streams: A Programming Paradigm for Controlling Large Language Models and Building Complex Systems with Generative AI](https://arxiv.org/html/2501.18668v1) | 2025-02-03 | 长流中的确定性状态更新、限制给模型的可写字段和按历史行取上下文分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

下列 arXiv 证据均指首版 v1；原榜是公告证据，正文/实验由精确版本支持，不用后续版本反填数据。未运行论文代码或复现实验。

### [Introducing deep research](https://openai.com/index/introducing-deep-research/)

首发正文的 **How it works / HLE / GAIA / Limitations** 支持浏览和 Python 工具参与端到端 RL，任务能随信息进展换搜索方向，最终产出带来源的报告。首发是 ChatGPT web 的 Pro 开放范围，显示步骤和来源并异步交付；作者写的 5–30 分钟是产品描述而非尾延迟 SLO。HLE 26.6%（浏览和 Python）与 GAIA 67.36% pass@1 是研发方报告的系统级结果；HLE 对照工具/多模态条件不完全相同，GAIA cons@64 不能与单次结果混用。原文承认事实错误、信心与高低质量来源区分问题；训练数据、工具各自贡献、独立引文支持度、跨任务时延和真实使用成功率不由表分证实。Ch81 的证据到达顺序/合成契约、Ch79 的研究提纲与证据停止已有更可验证的模型，发布事实不替代实现或增加长期机制，故仅报告。

### [Cache Me If You Must: Adaptive Key-Value Quantization for Large Language Models](https://arxiv.org/html/2501.19392v1)

§3.2/Alg.1 与附录 A/Alg.2–4：对后续层，读取上一层重建后的 Key 预测当前 Key，再以当前重建 Key 和上一层重建 Value 预测当前 Value；历史状态保存预测误差的量化值。逐层回归拟合读取时真正可用的重建输入，但校准目标通过未被量化误差反馈污染的 attention forward 采集；这并未消除跨 token 的状态漂移。§3.3 明确前 4 个保护 token、最多 128 个未压缩近期 token 和共享 baseline 协议；首先没有前层依赖不等整层永久全精度，§4.1 Llama 默认首层按 4-bit 逐层基线处理。

Table 2：Llama 3.1 70B 的单路 131K token、batch 1 cache（含预测器）40→5.7 GiB（2.09 bits），WikiText-2 8192 token **base** PPL 2.54→2.62，14 项 LongBench **Instruct** 平均 52.92→52.79，质量不是完全不变；低比特 HIGGS 对照体积更小但该项质量更差。硬件/精度/请求并发/TPOT 尾部的端到端对照未在表中披露。Ch45 **从统一跨层共享到 Token × Depth 自适应残差** 已增写顺序预测及复原输入的部署/校准区别，保留独立逐层量化和 FullKV、重算回退；写后已按 exact v1 核实际段及两侧，不宣称代码或服务复现。

### [Reward-Guided Speculative Decoding for Efficient LLM Reasoning](https://arxiv.org/html/2501.19324v1)

§2 Alg.1–2、Prop.2.1–2.3：在固定前缀依 PRM 评价 draft step，接受则提交草稿，拒绝则由 target 重生。混合分布不等于原 target；固定前缀、给定替换预算及奖励条件下的阈值最优性不覆盖下一步前缀变化。§3–4/Table 2/A.1 对比单模型、投机解码及重复采样；作者在 A100/vLLM 上报告推理题的相对效用和估算 FLOPs，温度、候选开销与是否运行独立 PRM 依 baseline 变化，部分切片/设置反退，不能宣称所有请求成本或延迟下降。PRM 评分、被拒草稿、target 重生和状态驻留都计费。Ch48 **当 Draft 可能优于 Target，系统进入效用仲裁分支** 已明确区分 PRM step、统一低分门与更强的配对收益门及原 target-law 回退，不重复建设。

### [Decoding-based Regression](https://arxiv.org/html/2501.19383v1)

§2–3 把固定精度数值编码成可自回归生成的 digit 序列；普通交叉熵拟合编码后的条件分布，解码取样和所选聚合才产生下游的点估计，而非直接优化各样本的 MSE。§4 的神经基线共用 MLP encoder，Fig.6 比较 OpenML/AMLB Kendall Tau，Table 1 是 UCI 多划分的 NLL，指标不同；混合密度头部分任务更好，极端样本与温度改变点估计或密度表达。P100 工作点不是 serving 证明，也不外推任意 tokenizer、无限精度、分布校准或 LLM 算术。窄 tabular head 实验只报告。

### [s1: Simple test-time scaling](https://arxiv.org/html/2501.19393v1)

§2–3、Fig.3：从数据池按质量、难度和覆盖面构造 1,000 条示范，对 Qwen2.5-32B-Instruct SFT；运行时可在上限提前结束 thinking，或在结束标记前让同轨迹继续多写一截，这和多样本投票不同。§4/Table 1 与 §5 消融支持该系统的预算曲线；30 题 AIME24 的 50→57 是特定采样/控制配置和小题集，不是能力随 token 跨任务单调。其他 API 模型协议、teacher 数据与 SFT 预算没有统一控制，较长文本也不能单独证明模型修正了推理。Ch20 **Test-time Budget 是 Runtime Policy，不是免费能力** 已写入停止/续写、分布偏移、独立正确率与硬上限——这是已有覆盖，不更新通用数据量结论。

### [Judge Decoding: Faster Speculative Sampling Requires Going Beyond Model Alignment](https://arxiv.org/html/2501.19309v1)

§4、附录 B.2 从 target embedding 读轻量分类头，在其所示 greedy 验证流程中把该头接受与标准接受掩码取 OR，只提交连续通过的前缀；允许标准目标路径原本不会接受的 token，不保原目标行为。本结果不授任意 stochastic sampling 下的接受/拒绝校正合同。§5/Table 1：8B/70B GPT-fast、2×H100、8-bit、512 输入/512 输出、batch 1，8B/70B-Standard 76.7 vs Judge 141.8 tokens/s；这不与不同设备/运行时的 Medusa 比出等效加速，不证明高并发 SLO 或无质量损失。Fig.6 的任务正确率与接纳长度必须分查，简单 top-K 放宽规则并未得到相同表现。Ch48 **允许改变分布之后：质量仲裁不是透明加速** 已明确外加接受权限与原契约的区别，严格目标路径仍成立。

### [Scalable-Softmax Is Superior for Attention](https://arxiv.org/html/2501.19399v1)

§2 让 logit 乘上由有效 attention 长度驱动的尺度，可缓解长归一化域内的注意力稀释；这不是跳过 attention score 或减少 KV 保存。§3 在 162M 架构上比较匹配预训练、不同替换时机与 needle/长文本 loss，测试外推一并改变 RoPE `theta`，从头训练表现好于部分替换。合成 retrieval/特定长文不支持所有真实检索、既有 checkpoint 的透明替换，固定范围上的 softmax 性质也不等任意 logit 分布都变平。保持为已测试的长上下文算子选项。

### [Strassen Attention: Unlocking Compositional Abilities in Transformers Based on a New Lower Bound Method](https://arxiv.org/html/2501.19215v1)

§3 将函数的不同输入分割诱导为列函数族，以 split-VC 给出对单层标准 softmax Transformer 的下界：当 embedding dimension、heads、输出 MLP 尺寸均是次多项式时，文中定义的函数合成、Match3、关系合成不能精确求解，即使提升数值精度仍不足。§4 的高阶因子化构造用 1、2、1 个 head 分别提供限域的常宽解，引入矩阵乘缩并的理论 `O(n^ω d)` 而非普通二次注意力。§6 Fig.3 的合成任务 8 次运行中位数提供比较反侧：有显式矩阵输入的关系任务，triangular attention 在该测量里用时更好。下界不延展成多层、训练可达性、任意 natural-language composition 或 serving 速度结论。Ch14 **关系阶数也有表达与执行代价** 已在原有窗口化三元匹配后加入受限的成对因子、分子/分母缩并及回退，写后已按原 Eq.14–17、24 附近及相邻正文复核。

### [Efficient Reasoning with Hidden Thinking](https://arxiv.org/html/2501.19201v1)

§3.1–3.3 用特殊 thinking token 的最后隐态承载分段，在线可只跑 encoder 和答案，另起 decoder 才做文字解释；解码还读原问题和指令，输出流畅不能证明隐态真的走了相同思路。Table 1 六项多模态评价中，Heima 均分 58.0，相对 Llama3.2-11B-Vision-Instruct 52.1 更高，相对 LLaVA-CoT 61.1 更低；生成比后者短，MMVet、MathVista 有反退。非同预算同一模型纯粹缩字，相关训练、解释路径和实测时延不能用 token 数抵扣。保留为有条件实验，不推广为默认。

### [The Energy Loss Phenomenon in RLHF: A New Perspective on Mitigating Reward Hacking](https://arxiv.org/html/2501.19358v1)

§3–4 观察末层表示统计在 PPO 奖励优化轨迹中的变化，并以其增量作为惩罚；这是与传统 KL/长度约束不同的代理，不直接检验真实人类偏好。§5/Tables 1–3 的 dialogue/summarization、Llama/Mistral/DeepSeek 对照含 GPT-4 判分。定理约束的是特定假设下上下文信息的 **上界**，不是实测互信息下降或识别唯一 reward hacking 原因；judge、训练与模型/数据切片之外不保证真实效用或稳定。机制指标可定点观察，尚无通行门槛。

### [Federated Sketching LoRA: On-Device Collaborative Fine-Tuning of Large Language Models](https://arxiv.org/html/2501.19389v1)

§3–4 在服务端全局 LoRA 因子的共享坐标上抽取每个 client 适用的子矩阵，回传在相同全局坐标可聚合的局部更新；rank/通信与优化精度的代价进入不同客户端的 sketch 比例。§5 Tables 5.1–5.2 对比 HeteroLoRA、FlexLoRA、FedStackLoRA，给出 RoBERTa/GLUE、Llama3.2-3B/常识推理三次均值；20 个逻辑设备在 4×A100 40GB 集群模拟，不是端上网络或隐私保证。理论为给定目标和假设的收敛界，不能直接推异构实网的通信尾部与同成本最优，保留报告中的工作点。

### [Vintix: Action Model via In-Context Reinforcement Learning](https://arxiv.org/html/2501.19400v1)

§2 的 Algorithm Distillation 从探索到高回报的长轨迹学习下一动作，执行时权重固定而历史的 observation、action、reward 进入 context；它不只模仿 expert 的单一终态 policy。§3.1–3.3、Fig.4–7 比较受测仿真任务、常见变化与新任务；训练任务的冷启动改善、参数变化适应不等未见任务泛化，作者明确大幅不同新任务有失败。与 JAT 的比较一个为推理后收敛 episode、一个用作者公开 trial 口径，不作预算公平或真实控制安全推断。

### [Jackpot! Alignment as a Maximal Lottery](https://arxiv.org/html/2501.19266v1)

§3–5：当 pairwise 胜率出现循环时不一定有一条统一标量排序；用反对称博弈的混合分布作为目标可以表述该条件下的 maximal lottery。§6 按三份 Gemma 2 2B 基础初始化，借可控合成偏好构造多数、无关替代项及循环案例，比较 PPO 与 self-play。社会选择性质以固定比较人口、选择集合与相应理想建模/求解为边界；有限神经训练和 selector 不证明真实人类群体偏好、每个请求都受益或所有 RLHF 一般等于某个投票规则。Ch31 的 **标量 reward、循环偏好与 symmetric Nash**（§偏好建模的相关段落）已承载一般机制与 oracle/代理限度；本文保留实例证据，不重复改书。

### [SETS: Leveraging Self-Verification and Self-Correction for Improved Test-Time Scaling](https://arxiv.org/html/2501.19306v1)

§4 先并行生成，再以同模型进行校验/修订和筛选，比较在相近计算估计下把计算留给重复抽样或更多修正轮。§5.2 Tables 1–2 的规划和推理任务显示收益依模型自验/自改能力；如 Claude-3.5-Sonnet 的 Calendar Scheduling，修订反而低于初答。多份预测的误差相关，模型自评不是外部 oracle；token/计算估算、任务相对数据与商业 API 费用不等匹配时延或普遍可扩展性。仅保该反侧和参数取舍。

### [PixelWorld: Towards Perceiving Everything as Pixels](https://arxiv.org/html/2501.19339v1)

§2–4 有平行文字/渲染、原生视觉及 OCR 输入，比较统一 pixel 空间对结构、阅读与推理的影响。文本理解可接近，布局整合在若干视觉任务有利；数学/代码符号关系通常退步。§4.2 Tables 2–3 的 Qwen2-VL-7B、SuperGLUE、单 A100 只能支持删空白 patch 后像素路径的受限成本改善，仍没有消除相对文字输入的开销且准确率略降。不是去掉 tokenizer，也不把合成渲染和原生视觉视作同一分布。

### [Low-Rank Adapting Models for Sparse Autoencoders](https://arxiv.org/html/2501.19406v1)

§3–5 改动的是插入已训 SAE 后的被解释模型（加 LoRA），不是把同一个冻结模型的 SAE 表示直接解释得更忠实。Tables 1–2 比较 Gemma-2-2B、Llama-3.2-1B 在约定 CE 下的训练时间；Llama 的 e2e 路径最终仍可达到更低 CE，Table 3 某些解释指标也有退步。低行为扰动有助于干预可用性，不认证特征因果真值或原 checkpoint 解释。仅保干预身份的该受限实证，未核生产成本。

### [Enhancing Model Defense Against Jailbreaks with Proactive Safety Reasoning](https://arxiv.org/html/2501.19180v1)

这是安全训练约束，深入只看防御结果和反侧：§3–4 让模型在拒绝训练中先依据规则评估意图，再处理正常或限制请求，另有良性保留训练。原版 Table 1 在 Llama3-8B 与 Mistral-7B 的有限评价中并非每种压力的漏放都下降；Table 2–3 的正常能力和训练消融也不能代替困难良性请求误拒、真实副作用或独立生产测量。模型内理由不是独立鉴权，不能替代外置执行约束；不保存攻击样例、生成方式、规避细节或试跑流程。

### [LLM-Generated Heuristics for AI Planning: Do We Even Need Domain-Independence Anymore?](https://arxiv.org/html/2501.18784v1)

§2–4/图 1/表 1：人工写域的后继生成器和目标检测，由模型提出可编译的数值启发式，greedy best-first search 决定状态扩展，独立验证最终计划。IPC 子集对照通用 planner；难直接表达的两个域以盲搜索对照，不是统一同一基线。best@5 另付多次生成、编译和筛选费，优于单次不能当作确定性保证。编译成功不认证启发式 admissibility、搜索最优或生成代码安全；保留有可信性质的通用启发式和最终检查。只报告该受限对照，不让生成器接管目标与后继。

### [Simulation Streams: A Programming Paradigm for Controlling Large Language Models and Building Complex Systems with Generative AI](https://arxiv.org/html/2501.18668v1)

§2/T1 将结构化模拟状态、定义写入变量的 operator、解析模型建议与产生日志分开；模型在满足调用条件时生成指定部分，下一步按状态函数选择，给模型的历史视图由行查询形成。§3.1/Fig.2–3 在六个经典任务中做每项 10 个独立 25-step run，并以社交模拟记录与当前状态不一致的贡献；更长经济流是示例，不认证所有任务、开放世界真值、错误隔离或重放安全。有限上下文、模型调用、错误修正与状态执行都计费。仅报告分责实例，不把模拟可重复输出等同实际 Agent 的权限或 correctness。

## 5. 缺口与下一步

无尚可执行的本窗工作。以下是本窗终态保留项，不用于正面证据、Books 或无遗漏断言；取得相应原始材料或授权才定点重开。

- **历史 arXiv 原榜残段。** [A 日段](https://web.archive.org/web/20250207015110id_/https://arxiv.org/list/cs/recent?show=50&skip=1942) 后 405 个榜单位置、[B 日段](https://web.archive.org/web/20250203131144id_/https://arxiv.org/list/cs.AI/recent) 后 62 个分类位置未取到，二者可能重叠。OAI 当前记录和 DataCite DOI 时间都不认证历史逐条日期；获相应 `cs/recent` 或分类 `recent/new` 同期条目/公告再定点去重，通过窄主题与贡献门的受影响条目才重开。
- **Anthropic Constitutional Classifiers**（[作者页](https://www.anthropic.com/research/constitutional-classifiers)，[2501.18837v1](https://arxiv.org/abs/2501.18837v1)）。作者页面标 2 月 3 日且结构化字段为午夜，占位字段不作实发钟；最接近的官方网页原存档为 18:11Z，已是北京时间 2 月 4 日。arXiv v1 具相关同日登记/OAI 但未在恢复原榜中见到，适用 ID 年月冲突。需要含精确身份的 2 月 3 日 arXiv 原榜、或可定在本窗的作者公开原文。未核准前不视作本窗已审、为Books背书或给防护保证。
- **智谱 Research 当日历史目录。** 当前官方入口和有日期的具名结果不足以回看目标日的历史条目；需要 [Research](https://www.zhipuai.cn/zh/research) 同期目录捕获、具名 GLM/Agent/推理的同日技术原件或历史官方 feed，再按主题定点核，不据当前目录断言本窗无发布。
- **仅按授权隔离。** 混元整组与用户指定的 Google 单一家族不访问、不复刻、不用替代来源补；不请求进一步查阅。
- **其他具名 arXiv 日期保留项。** 为免把日期不明当成未发现，保留[发现记录](../_sources/daily-20250204/DISCOVERY.md)中的代表性窄主题身份及重开要求。获得同窗原榜中的精确 version 或作者定日正文后才进入选取和相应审阅；不据登记时钟、题摘或晚收录做正面结论。

## 6. 复核

复核者：`/root`（独立于日报作者 `/root/feb04_author`）。

结论：通过

核对 14 项日源及触发范围、两张有日期标题的原榜与 18 个精确论文 ID、官网发布的北京时间边界、19 个最终候选的证据和处置。对照 SoftBank 合作、早期作者已公开同稿、近题误中与版本元数据四类排除或隔离；复核未覆盖未恢复的榜段，不把抽检当全榜证明。校准、条件表达下界、效用仲裁与安全材料均保留反侧和采用范围。Ch14、Ch45 已由非写入者对照精确原文、实际正文与相邻段落通过写后复核；V3 一致性校验通过。
