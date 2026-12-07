# Daily Research — 2025-05-08

**规范：** V3
**窗口：** 2025-05-07 ～ 2025-05-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T20:07:14+08:00

## 1. 结论

长上下文、MoE 和语音推理都出现了一个实际的设计分叉：少读 KV、少激活专家或早得到几个语音 token，分别不等于提高小批吞吐、缩小权重驻留或更早交付可播放波形。RetroInfer、细粒度 MoE 与 VITA-Audio 的 v1 分别把这三个差别测了出来；三者的性能数字不能脱离批量、负载和测量终点使用。

本窗按唯一材料家族计 23 项正式候选，其中 2 项深入审阅、21 项标准审阅。已将一处机制差额写入 Ch45，通过实际写后复核；另有 5 项已有覆盖、17 项仅保留报告证据。整日独立复核已通过，日期与旧源缺口未计入候选。

## 2. 来源覆盖

来源限制和取证细节见[同日证据记录](../_sources/daily-20250508/RESEARCH_20261122.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/) 的模型/系统范围及 05-07 原站标题补查；[5 月 7 日 Cookbook](https://developers.openai.com/cookbook/examples/partners/model_selection_guide/model_selection_guide) 的 Model Guide/Decision Tree 为已发布模型选型和落地指导，未提供受控机制增量 | 已检查 | 无本窗准入；并非 OpenAI 所有页面存档 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) + [Newsroom](https://www.anthropic.com/news) 的模型、Agent 及可靠性 05-07 日期/站内标题定点补检 | 受阻 | 现目录无可证完整的该日历史切片，未定位本窗具体材料 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) / [Google Research Publications](https://research.google/pubs/) 加 05-07 模型/研究标题补检；[Gemini 2.5 Pro Preview 更新](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-pro-updates/)官方日期 05-06，05-07 神经连接成像不属主线 | 已检查 | 未发现本窗准入；仅限定主题 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/) 定点查原始发布；[LlamaFirewall 研究页](https://ai.meta.com/research/publications/llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents/) 04-29 已公开同一报告，05-07 arXiv 上架保留去重，不作为新机制 | 已检查 | 无新的本窗事件证据 |
| SRC-QWEN | [官方旧分页第 2 页](https://qwenlm.github.io/page/2/) 的 06-05 Embedding 与 [04-29 Qwen3](https://qwenlm.github.io/blog/qwen3/) 夹住 05-07；[技术报告](https://arxiv.org/abs/2505.09388) 05-14 才提交 | 已检查 | 此发布博客段无本窗条目，不穷举其他合著渠道 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/) + [V3 更新](https://api-docs.deepseek.com/news/news250325/) / [R1 更新](https://api-docs.deepseek.com/news/news250528/) 和官方项目日期检索；Prover V2 Issue 仅为问答 | 已检查 | 非官方项目问题和下游适配不记为 DeepSeek 新模型机制 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog) 与 [组织原仓](https://github.com/MoonshotAI)；Kimi 长思考 API 官方日期 05-06；由官方 [CombiBench 原仓](https://github.com/MoonshotAI/CombiBench) 关联本窗 arXiv 同一论文 | 已检查 | 发布仓现页未单独提供更早公开日，不把仓创建日期当公告 |
| SRC-TENCENT-HUNYUAN | 继承当前来源访问停止；本窗未请求、未重试、未旁路、未委派 | 受阻 | 未获明确解除前不重开，不能推出零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首查，再 [官仓](https://github.com/zai-org) / [release notes](https://docs.z.ai/release-notes/new-released) 05-07 GLM/后训练/Agent 定点；GLM 讨论不是变更 | 受阻 | 可见历史目录不足以证明已覆盖本窗所有技术发布 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) / [论文目录](https://seed.bytedance.com/en/public_papers) / [组织仓](https://github.com/ByteDance-Seed) 核 05-07；公开跟帖关单非原始研究事件 | 受阻 | 当前论文目录没有可复查的 05-07 历史分页 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) / [原仓](https://github.com/PaddlePaddle/ERNIE) 及 05-07 技术项定位；普通部署修正与非 ERNIE 项目问题不算本源新增 | 受阻 | 博客当前可见目录不能证明旧截面完整 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) / [原始模型仓](https://github.com/XiaomiMiMo/MiMo) 的早期 7B 发布记录；官网 05-12 后续项不提前归此日 | 已检查 | 无定位到本窗的机制发布 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[组织仓](https://github.com/MiniMax-AI) 和 [Agent Tech Blog](https://agent.minimax.io/docs/techblog) 按 05-07 模型/Agent 技术线索检查 | 受阻 | 现目录是新版产品和研发入口；未恢复完整 05-07 快照 |
| SRC-ARXIV | 12 分类的四组限定主题查询各一页到尾；旧官方月页/旧档仅补查该段标题，以 v1 与精确 DOI 复证日期，轻查当前版本状态 | 已检查 | 日期跨窗或必要来源受限的具名项隔离于 §5，未把现有索引等同历史整库 |
| 表外：[Concat-ID 作者仓](https://github.com/ML-GSAI/Concat-ID/blob/main/README.MD) | 05-07 发布 Wan2.1-T2V-1.3B 单身份分支训练/推理脚本，并加 timestep 条件 AdaLN；属于 artifact 限定事件，非首次论文 | 已检查 | 未见独立比较可归因于该增量；不外推至多身份或通用视频生成 |

本次为独立历史 Daily，不扫每周组。无同窗相关会议论文新批次或重要协议版本的已确认线索；已有候选的原始证据定点读，不以发现入口扩池。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [RetroInfer: A Vector-Storage Approach for Scalable Long-Context LLM Inference](https://arxiv.org/html/2505.02922v1) | 2025-05-07 | CPU 只存 KV 不消除逐步全扫；分开常驻/精确取回与未取回簇近似，并调整异构执行：2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#将-query-检索成本提前支付到-prefill) |
| [RADLADS: Rapid Attention Distillation to Linear Attention Decoders at Scale](https://arxiv.org/html/2505.03005v1) | 2025-05-07 | 将已训练 softmax teacher 转成纯递归 decoder，先对齐被替换模块，再对齐 LM 输出：2 + 2 + 2 = 6 | 标准完成 | 仅报告：转换的有限训练与质量配置 |
| [Radio: Rate–Distortion Optimization for Large Language Model Compression](https://arxiv.org/pdf/2505.03031v1) | 2025-05-07 | 以输出敏感度代理分配 weight-group bit budget，而不是每层统一位宽：2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Direct Retrieval-Augmented Optimization](https://arxiv.org/html/2505.03075v1) | 2025-05-07 | 把文档排列当潜变量，用生成真值的似然给排列加权，更新选择器和生成器：2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态候选池与有答案监督下的实例 |
| [Soft Best-of-n Sampling for Model Alignment](https://arxiv.org/html/2505.03156v1) | 2025-05-07 | 用温度控制目标 reward tilt、样本量控制近似，而不是靠硬选最优同时改变两者：2 + 1 + 3 = 6 | 标准完成 | 仅报告：不把有界奖励的理论收敛外推到在线解码 |
| [seq-JEPA: Autoregressive Predictive Learning of Invariant-Equivariant World Models](https://arxiv.org/html/2505.03176v1) | 2025-05-07 | 以视图–动作序列的预测让不变与等变消费者读不同的表示，而非只加两个 loss：2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控视图动作实验不授真实环境 dynamics |
| [RAG-MCP](https://arxiv.org/html/2505.03275v1) | 2025-05-07 | 目录膨胀时先检索并裁剪工具说明，再让模型选择，分开验证检索与调用结果：2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/html/2505.03335v1) | 2025-05-07 | 用同一模型担任出题和解题，运行器校验任务和答案而非固定人工题库：2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [am-ELO: A Stable Framework for Arena-based LLM Evaluation](https://arxiv.org/html/2505.03475v1) | 2025-05-07 | 把比赛顺序与标注者能力从同一 Elo 噪声中分开建模：2 + 1 + 2 = 5 | 标准完成 | 仅报告：有假设的有限 Arena 日志证据 |
| [Task Reconstruction and Extrapolation for π₀ using Text Latent](https://arxiv.org/html/2505.03500v1) | 2025-05-07 | 将未见指令组合失败拆为可利用动作与不可直接使用的文本潜表示，对模型内部作干预：2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真、已知基任务和人工干预下的证据 |
| [Faster MoE LLM Inference for Extremely Large Models](https://arxiv.org/html/2505.03531v1) | 2025-05-07 | 实测检验每 token 少选专家与全模型少留专家的不同容量与负载边界：2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md) |
| [VITA-Audio](https://arxiv.org/html/2505.03739v1) | 2025-05-07 | 让主干一轮与轻量预报头交错输出语音/文本，减少首个可解码 codec 块前的串行大模型轮次：2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Memorization or Interpolation?](https://arxiv.org/html/2505.03019v1) | 2025-05-07 | 用输入微扰响应区分仅凭原提示高分无法判别的两类行为；是风险信号，不是训练样本证明：2 + 1 + 2 = 5 | 标准完成 | 仅报告：跨模型阈值及归因不成立 |
| [Not All Parameters Matter: Masking Diffusion Models for Enhancing Generation Ability](https://arxiv.org/html/2505.03097v1) | 2025-05-07 | 不同 denoising step 可在同一 U-Net 内使用不同参数子集，而非一份掩码跑全程：2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部模型和两种不同优化成本 |
| [CombiBench: Benchmarking LLM Capability for Combinatorial Mathematics](https://arxiv.org/html/2505.03171v1) | 2025-05-07 | 将源码编译、命题保持与求值等价分开，补入可机判填空而非只做标准定理证明：2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定领域和 evaluator 不能代表整体推理 |
| [VLM Q-Learning: Aligning Vision-Language Models for Interactive Decision-Making](https://arxiv.org/html/2505.03181v1) | 2025-05-07 | 从低质量经验中保留有效语法而不模仿其决策，再用 critic 选择能致成功的行为：2 + 2 + 2 = 6 | 标准完成 | 仅报告：封闭动作接口与离线数据配方 |
| [Transformers for Learning on Noisy and Task-Level Manifolds](https://arxiv.org/html/2505.03205v1) | 2025-05-07 | 把标签依赖的内在任务维度与环境输入维度分开，在投影回归条件下给近似与泛化界：2 + 1 + 3 = 6 | 标准完成 | 仅报告：受限回归分析，不是现网预算结论 |
| [RobotxR1: Enabling Embodied Robotic Intelligence on Large Language Models through Closed-Loop Reinforcement Learning](https://arxiv.org/html/2505.03238v1) | 2025-05-07 | MPC 执行控制；用 SFT/GRPO 分组区分可解析性和模拟器里的闭环行为：2 + 2 + 2 = 6 | 标准完成 | 仅报告：单模拟环境与具名小规模实机演示 |
| [Unified Multimodal Chain-of-Thought Reward Model through Reinforcement Fine-Tuning](https://arxiv.org/html/2505.03318v1) | 2025-05-07 | 以各训练阶段和有无显式推导的对照，区分格式冷启动与 reward 判定：2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限打分体，不证长推理普遍必要 |
| [Recall with Reasoning](https://arxiv.org/html/2505.03320v1) | 2025-05-07 | 不改 Mamba recurrence，用教师摘要监督主动回忆，另验超出训练长度的记忆：2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定学生、蒸馏数据和推理策略 |
| [An Analysis of Hyper-Parameter Optimization Methods for Retrieval Augmented Generation](https://arxiv.org/html/2505.03452v1) | 2025-05-07 | 检验逐流水线调参的隐含优先级，在固定候选域与留出集比较 model-first、逐阶段与随机搜索：2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖固定候选域及优化指标 |
| [Long-Short Chain-of-Thought Mixture Supervised Fine-Tuning](https://arxiv.org/html/2505.03469v1) | 2025-05-07 | 用同题结构保留短解与长解混训，检验减少生成长度是否必然牺牲复杂推理：2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定底座、重写和题集的局部取舍 |
| [Say It Another Way: A Framework for User-Grounded Paraphrasing](https://arxiv.org/html/2505.03563v1) | 2025-05-07 | 将自然改写和语义/变换复核绑定到评测，检验偏向分数对普通写法的稳定性：2 + 1 + 2 = 5 | 标准完成 | 仅报告：BBQ 局部测量边界，不是去偏结论 |

## 4. 证据与知识整合

### [RetroInfer: A Vector-Storage Approach for Scalable Long-Context LLM Inference](https://arxiv.org/html/2505.02922v1)

§3–4 把 host 全量历史保留与当前 query 的读取预算分开。Wave index 对固定/近期保留区直接算，对候选簇取回原 KV，对另外一部分以簇统计量近似 softmax 贡献；分段聚类限制建立/更新成本，wave buffer 负责摆放和重叠。误差界针对作者的估计式，不是每个 query 任务都不退。

§5.1–5.4 用 A100 80GB + EPYC / PCIe 4.0、Llama 3.1-8B / Qwen2.5-7B / Llama3-8B-1048K；统一固定批大小画曲线，并比较以 FlashInfer 构建的 full-attention、Quest/host-offload、MagicPIG 与 InfiniGen。Figure 12 的作者吞吐优势主要出现在可利用更大批量的区间；小批 full attention 或 Quest 可相当或更高。Table 2 的 LongBench 平均接近全注意力，但 Table 1 的 Qwen2.5 RULER 不能泛化成质量等价。完整服务负载、并发与节奏 Not Disclosed；不引用生产倍率或 SLO。

对实际 Ch45“将 Query 检索成本提前支付到 Prefill”附近深入补核了 §4.2 式 (2)–(4) 与 §5.4 Figure 17/Table 3。已有的聚类路线让 centroid 提议读哪些原 K/V；新增的是未取回估计簇也在整个 softmax 中计入近似质量和加权分子。Jensen 仅约束未归一化质量，不保证最终输出与生成质量。两段实际写入唯一 owner，并通过独立写后检查；该差额不引入论文速度数字。

### [RADLADS: Rapid Attention Distillation to Linear Attention Decoders at Scale](https://arxiv.org/html/2505.03005v1)

原文 Figure 1 与 conversion steps：可对应参数继承自 teacher，先按层学所替换的 attention/recurrent 输出，再以整模型 teacher/student 的 logits KL 校准，不能跳过前一阶段当作相同模型。Table 6 的 Qwen2.5-7B-Instruct→RAD-RWKV6 比较使用第一阶段 100M、第二阶段 500M tokens；直接跳过第一阶段达到的损失高，而抢先匹配 attention 分数回报有限。Tables 2–3 有学生能力仍低于 teacher，且短任务质量不是长文检索、长时状态或线上端到端速度的替代。不把 train tokens 少当成可免校准地替换任何 attention。

### [Radio: Rate–Distortion Optimization for Large Language Model Compression](https://arxiv.org/pdf/2505.03031v1)

§3–4 和 Fig. 1 从 bit rate 与输出失真目标推到分组候选的离散分配：用量化误差随 bit 深度变化及输出敏感度代理选组宽，调对偶变量达到全局预算；不能把定价代理解释成任意下游指标。§5 Table 1 的 WikiText2、OPT/Llama 2、3/4 平均 bpw 对照 RTN/GPTQ/OWQ/AWQ/QuIP 等；Wikitext2 验证选择模型，测试仍是同分布。例：Llama 2 13B 的 3 bpw PPL 为 5.25，AWQ/128 为 5.32；优势是该模型、率预算和语料下的失真，不是通用速度。分组/格式元数据、校准、解码 kernel 和端到端吞吐需分开验证。

Ch49 的“二阶敏感度把 Output Gradient 带进量化 Artifact”已经明确敏感度决定 mixed-bit budget，且保留了只前向测扰动曲线/离散预算分配的替代方案，分开量化质量与 kernel。本文特定对偶求解和 rate–distortion 代理保留在日报。

### [Direct Retrieval-Augmented Optimization](https://arxiv.org/html/2505.03075v1)

§3.2–3.3 和 Algorithm 1 从选择器抽样文档排列，生成器对正确答案的条件似然构成重要性权重；两阶段轮换更新生成器和选择器。原排行候选池与真值答案仍是外部依赖，未覆盖开放索引长尾或自学习真值。§4/Table 2 对五个 QA 数据集，用 Llama-3-8B、另试 Mistral-7B，先取 20 选 5，比较 EM/F1；部分闭源/缺代码对照仅供参考，不能同等归因。改进不表示所有相关性、排列顺序和联合更新贡献均已独立隔离。

### [Soft Best-of-n Sampling for Model Alignment](https://arxiv.org/html/2505.03156v1)

§II–III 在原分布 iid 抽 $n$ 个候选，再按 $e^{r/\lambda}$ 随机选择，target 是相应指数倾斜后的分布而非最大值序列。Theorem 1 在指数权重二阶矩可控（有界奖励是典型条件）下给目标到有限抽样输出的 $O(1/n)$ KL 界；低温下常数增大，所以小温度和小样本不能同时免费。§IV 逐符号与整块差别在 iid/可加奖励的玩具设定分析，不证明真实 LLM token 独立、reward 可拆、或更低实际延迟。

### [seq-JEPA: Autoregressive Predictive Learning of Invariant-Equivariant World Models](https://arxiv.org/html/2505.03176v1)

§3/Figure 2 用过去的 observation–action 组合形成历史表示，用当前相对变换编码来预测下一 view latent。图像编码与序列聚合可用于不同读出，分类不变性不等于对动作无感。§4/Tables 1、4：相同未预训练 ResNet-18，用 3DIEBench 对比线性分类和 rotation regression，三 seed 消融去除动作条件使 rotation $R^2$ 从完整 learned embedding 的约 0.70 降到 0.29，而分类并未相应下降。模型用合成视图变换和受控 saccade 测试；不能推广为动作效应可辨识、开放物理控制或长轨迹可用。

### [RAG-MCP](https://arxiv.org/html/2505.03275v1)

方法把 MCP 工具说明做索引，只将小菜单送模型。§4/Table 1 报告 1,084 vs 2,133.84 prompt tokens、43.13% vs 13.62% benchmark 准确率（Blank Conditioning），还应对照实配的 Actual Match 18.20%、较少 completion tokens；终答有 Llama judge，非独立验证真实权限、执行效果或端到端成本。Ch78“Tool Discovery 与选择”已将 authorized catalog retrieval → shortlist → schema exposure → model choice 分开，并把 retrieval gap 与 confusion gap 分开。因此这份压力实验不能把解释推进为 MCP 协议新语义或检索命中即获权限。

### [Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/html/2505.03335v1)

§3/Fig. 2–4 同一 policy 的 proposer 从历史可验证代码题提案，外部确定性执行器检查任务和答案，solver 针对通过的题学习；课程反馈偏向可学难度，并不让两个角色共享参数后自证真值。三类 code reasoning task（deduction、abduction、induction）定义了训练支持，base model 与人工模板也不为零。§4/Table 1 在 Qwen2.5-7B 变体上，分别聚合 HumanEval+、MBPP+、LCB v5 和六个数学任务；基座不同、各工作训练条件不同，不能把模型间全部差距归给出题方式。§5/Table 2 在 Base-7B 控制去掉 proposer 训练、历史条件或题型，均有反向质量结果，支持这些部件对该配置有贡献；不支持无限自提升、任意问题有 verifier 或默认可安全执行未审输入。

Ch33 已把 proposer/solver 与 verifier 分权，并在共参数课程段说明无新增外部训练 prompt 不消除人工题型、预训练、外部验证与课程塌缩问题；这比以单一 benchmark 把“零数据”写成普遍能力更合适。保留不同题型/历史条件消融在报告，不追加一份同义主线。

### [am-ELO: A Stable Framework for Arena-based LLM Evaluation](https://arxiv.org/html/2505.03475v1)

§4.1–4.2 将 online Elo 的顺序敏感更新改成对比较日志的批量 MLE，再在胜负概率中加入 annotator 可靠度。Figures 2–4 和 Table 2 对原 Arena 样本重排、看排名稳定与留出偏好预测；预测能力改善并不说明排序更接近某个外部任务真值。比较图支持、评审者与模型分配、相近模型的剩余不确定性仍决定能否识别分数，新的可靠性参数也不能自动移除选择偏差。

### [Task Reconstruction and Extrapolation for π₀ using Text Latent](https://arxiv.org/html/2505.03500v1)

精确 v1 使用此题名，不能用后续版本补进来。§3–4/Tables 1、3 先以不同文本指令下的内部表示提取可重构的 task latent，再在基任务之间按控制时序插值；LIBERO-OOD 的 20 个组合任务中论文报告 π₀-TLI 83%，原模型/基线低于 15%。已知分解、同模拟器和干预访问不是普通自然指令触发，也不等于任意未知技能可拼接；无有效的新任务分段、动作约束验证或真实反馈时不据此给执行权限。

### [Faster MoE LLM Inference for Extremely Large Models](https://arxiv.org/html/2505.03531v1)

§3、§5–6、Appendix C/E：DeepSeek-V2-Lite / V3，通常固定输入/输出各 1,024 token，SGLang；前者两张 A800 PCIe，后者八张 H200 SXM。移动活跃 top-k 不移除驻留专家；低并发触达的权重少，高并发计算项变化，中间区间可能仍触达大部分专家、收益不稳。删除总专家可降容量并合并每专家的批，但即使 FLOPs 不变仍有实现策略与质量变化；V2-Lite Table 2 的六项均分，64 专家 66.0、32 个 Soft Count 57.8，不能按容量比例外推。Figure 3/4、Table 5 和报告的 192 并发反退都不支撑单调加速；作者将后者作为可能的框架实现问题，而非已证明原因。

Ch21“推理时为什么仍然不免费”和“稀疏收益取决于 Expert Branch 在整网中的 Compute Leverage”已分开每 token 选择、总专家驻留、router/dispatch 和整网性能；新系统负载下仍以实测而非复用本文配置。

### [VITA-Audio](https://arxiv.org/html/2505.03739v1)

§3.3–3.4 按阶段训练主干和 MCTP 头，先让条件语音与文本交错，再让一次主干前向取得多枚 codec tokens。Table 8 对不同规模固定输出 4,096 token、BF16，不计语音编解码；Figure 5 / Table 9 另一设置的 32 prefill tokens、flow matching 取 1 步。首个可解码 chunk 在主干阶段的改进大于算上编解码后的改进；GPU 具体型号、批量与并发 Not Disclosed。不把第一枚 token 当可听首包，不给性能倍率，也不证明持续双向流、打断能力或生产 p95。作者 [发布记录](https://github.com/VITA-MLLM/VITA-Audio/blob/main/README.md#-news) 写 05-07，同一家族。

Ch24“主干位置、帧内码层与波形首包是三种时钟”已经把外层推进、帧内码层和波形渲染分开；本条提供另一种生成交错配置的有限数值例证，不重复写一个普遍的延迟结论。

### [Memorization or Interpolation?](https://arxiv.org/html/2505.03019v1)

§3–4 用输入变化前后的差距构造 memorization proxy。Pythia 开放训练数据使部分样本的来源、时间或训练集成员身份可对照，但没有“模型确实因记忆才作答”的因果真值。原提示上的高分不能作证，差距也混有解析和表面形式鲁棒性。闭源模型案例至多是现象提示，不给未经核验的训练成员或私有数据结论。防御性评估应使用有授权、有标签的语料与相匹配的对照。

### [Not All Parameters Matter: Masking Diffusion Models for Enhancing Generation Ability](https://arxiv.org/html/2505.03097v1)

§3 将同一预训练 U-Net 的遮罩与 denoising step 绑定；训练版拟合掩码，训练免版在采样过程中用冻结奖励模型优化掩码。§4 在 LAION-art 约 20.1k 图文和 COCO 2014/2017 零样本设置比较 FID/CLIP；图像质量与文本对齐的排名不同。掩码不自动让普通 kernel 少算，训练免版还增加采样内的前反向，不能凭置零或 FID 好推生产速率。

### [CombiBench: Benchmarking LLM Capability for Combinatorial Mathematics](https://arxiv.org/html/2505.03171v1)

§3–4 / Figures 2–3 在 Lean 4 中区分直接证明与补值后证等价，保持原 formal statement 和 verifier 约束；一阶段简化版更严格，可能误拒等价答案。Table 3 的 100 道题按是否给 informal solution 以及 pass@k 切片，最强受测项在 pass@16 也只完成 7 道。它是形式化组合题与该 Lean 环境给出的反例，不是全部数学能力、标准人工验证或新训练配方。

### [VLM Q-Learning: Aligning Vision-Language Models for Interactive Decision-Making](https://arxiv.org/html/2505.03181v1)

§4 的 action parser 与 token likelihood 给有语法但不成功的行为示范留出用途；Q filter 偏向更好动作。§5 Figures 5–7 区分格式合格和环境目标成功，BabyAI 在线探索使用已知有限动作、BrowserGym MiniWoB 对低质量离线日志比较 SFT 与 AFSFT 并改变是否给 DOM；随机动作有合法集合先验，不能从实验推出开放网站或真实执行可靠性。

### [Transformers for Learning on Noisy and Task-Level Manifolds](https://arxiv.org/html/2505.03205v1)

§2–3/Theorems 1–2：标签是邻域内输入向低维紧流形的唯一正交投影，再经 Hölder 函数，训练样本独立同分布，流形有正 reach。逼近构造的精度指数和受限 ERM 的样本率随任务内在维度，网络宽度及其它常数仍依赖环境维度和几何。只支持模型表达/样本复杂度假设，不是任意噪声、token 分布或真实 Transformer 训练缩放定律。

### [RobotxR1: Enabling Embodied Robotic Intelligence on Large Language Models through Closed-Loop Reinforcement Learning](https://arxiv.org/html/2505.03238v1)

§III–IV 与 Table 2：作者比较同底座的 SFT、GRPO-only 与 SFT+闭环 GRPO，并拆报告控制指标和参数提取失败，而非只比小模型与云模型总分。1.5B 的 GRPO-only 仍出现提取失败；组合训练在五次各用不同提示的指定模拟器测试中没有报告该故障。剔除失败的均值不可和全量得分直接同比；Figure 4 另有缩比实车演示，不等相同控制分布、统计安全性或低层 controller 让权。

### [Unified Multimodal Chain-of-Thought Reward Model through Reinforcement Fine-Tuning](https://arxiv.org/html/2505.03318v1)

§3 的小样本冷启动 → 候选推导筛入监督 → 余下困难样本 GRPO。§4.3/Tables 3–4 比较各阶段以及不要求 CoT 的 GRPO；阶段和显式/直接打分体的增量不同，非一次联合涨分。VLRewardBench、GenAI-Bench（图像/视频）和 VideoGen-Reward 的判断协议不互换；继续改变训练数据/采样，不能把全部收益归因于更长推导，也不证解释真实性或外部偏好一致。

### [Recall with Reasoning](https://arxiv.org/html/2505.03320v1)

§3 用教师摘要训练故意回忆，再另试序列状态策略（SSA）；Table 1 的 LONGMEMEVAL 两个长度组约 10k、100k，Table 2 在 HELMET 设为 16k，Table 3 单独看短任务。固定 Mamba 结构可改部分长文能力，但对不同问类和长度的收益不一致；100k 组整体仍弱，不能将摘要辅助与结构可保存无限历史混为一谈，也不将训练数据产生费用略去。

### [An Analysis of Hyper-Parameter Optimization Methods for Retrieval Augmented Generation](https://arxiv.org/html/2505.03452v1)

§4–6 的 162 项候选配置改变生成模型、检索和文本切片等，在开发集调参，再报告 held-out 测试，通过指标区分 context correctness 和 answer correctness。对其备选模型，先挑生成模型的贪心顺序可胜循流水线顺序，迭代随机搜索也有效；这不是所有检索错误应先升级模型，若候选质量、预算或优化指标变化，顺序结论可改变。

### [Long-Short Chain-of-Thought Mixture Supervised Fine-Tuning](https://arxiv.org/html/2505.03469v1)

§3 与 Tables 2–3 在 Qwen2.5-32B-Instruct 上比较结构保留重写与直接重写等策略、并分别用长解、短解和混合训练。MATH500/AIME24/GPQA 的混合配置相对长解缩短输出并增加正确率；短解独用明显退步，重写方式也会变更质量。这里的长度是生成 token/词元统计，不是 wall-clock，配比及少量 seed 条件不能升格为普遍规则。

### [Say It Another Way: A Framework for User-Grounded Paraphrasing](https://arxiv.org/html/2505.03563v1)

精确 v1 的 §3–5 和 Tables 1–5 将最小词法/句法变换、语义/目标变换正确性的人工和自动核验，独立于 BBQ 原题评判。即使意图不变，受测模型的若干准确率/偏向切片仍随表述波动；将歧义与消歧语境分别读，不能把一种变体的 bias score 变化当成模型底层偏见已减少。实际用户语言和新任务的覆盖仍未确认。

## 5. 缺口与下一步

本窗终态保留项如下：不用于正面证据、Books、覆盖无遗漏断言或性能、安全保证。取得所列原件后只重开有关的来源和材料。

本窗外部受限项：腾讯混元既有停止继续生效，等待明确解除。Anthropic、Z.ai、Seed、ERNIE、MiniMax 限于当前所能回查的历史目录；缺的是目标日原始技术目录、可复查历史分页或具名正式事件，不据此断言无发布。恢复时只补各自 05-07 主题切片。

arXiv 未解决日期：SpecSearch `2505.02865`、SwallowCode/Math `2505.02881`、AKD `2505.06267`、LoRA-MoE 分配 `2505.06272`、PARM `2505.06274` 的公告包络跨 BJT 日；精确原件与当前对照见[同日证据记录](../_sources/daily-20250508/RESEARCH_20261122.md#不能由提交或索引归日的线索)。需能限定同身份同正文日期的官方日公告或正式作者发布，才送回实际日期。现有原件只证明上下界；无法取得必要日期前不入候选、不进 Books，也不支持覆盖保证。旧版本更新的主题补检无法复原完整历史修订事件清单，发现有原件支持的重要修订时仅重开对应事件。

已证实窗外或不归本窗的线索：六月编号 `2506.06287`、`2506.11017` 在本窗不可能有相应 arXiv v1 公告，不为它们虚构真实公开日；`2505.03983`、`2505.04021` 的联合约束落 05-08（BJT，非本窗）；同身份 LlamaFirewall 技术发布官方已在 04-29。以上不阻塞本窗，不作为候选。

## 6. 复核

复核者：`/root`（独立于撰稿者 `/root/may08`）
结论：通过

逐项核对 23 个候选的日期、准入、评分、原始证据与 Books 处置；从独立取得的 902 条当日跨学科 DOI 登记中复算，23 个精确 v1 的可能公告区间均限于 05-07 BJT。独立回读 RetroInfer、Radio、seq-JEPA、am-ELO、Soft Best-of-n、CombiBench 及跨题型评估等原件，抽查材料、医疗应用、GPU 微基准和窗外事件的拒项，不把限定发现称为查遍历史出版物。Ch45 的原 K/V 路由、簇统计估计与相邻长视频管理是三种不同动作；两段写后通过，Jensen 下界只约束未归一化簇质量，不约束最终输出。复核校正 am-ELO 方法定位、训练来源标签与记忆真值的区别、缺少配置的加速数字及旧 Qwen 博客实际分页。V3 机械校验另行通过。
