# Daily Research — 2024-11-14

**规范：** V3
**窗口：** 2024-11-13 ～ 2024-11-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:11:53+08:00

## 1. 结论

当显存不足时，抢占不总是浪费：短 prompt 提前开工，有时比等待完整 KV 预留更快；长 prompt 的重算能让结论反转。InferMax 的离线单卡对照和另设的小规模真实 GPU 对照不能混作在线生产收益。这条差额已进入 Ch56。另一条工程边界是：低比特 TP 通信的负载是跨卡 activation，不是权重或 KV cache；4.2 bits/value 的问答准确率对照尚不足以说明 collective 或端到端延迟。

完成证据审阅的 35 个家族包括 30 份可核首公开论文、4 个重要修订及 1 项兼容性变更；JanusFlow 同窗有论文和官方发布，计一个家族。上述是原件审阅，不是实验复现。Ch56 新写 1 个判断，既有书稿能承载的见逐条 Books 决定；其余限定为作者设置内的报告证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) / [Research News](https://openai.com/news/research/) 的模型、训练与系统切片，并解析 [官方 News RSS](https://openai.com/news/rss.xml) 日期边界；当日唯一 feed 条目是 [Estée Lauder](https://openai.com/index/estee-lauder/) | 已检查 | 客户案例的 GPT 使用方法非模型/系统研究；RSS 并非 Research 长尾全量 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Alignment Science](https://alignment.anthropic.com/) 的 2024 年 11 月、[Claude API](https://platform.claude.com/docs/en/release-notes/overview#november-13-2024) 当日和 11/01 对照 | 已检查 | 兼容性事件 1；Rapid Response 是 arXiv 同一论文，月目录不再计；无其他必要原件缺口 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Research Publications](https://research.google/pubs/) 及 Google 官方域的 11/12–14 模型、训练、多模态和系统日期定点 | 受阻 | 未核到独立的窗内技术公告；[gemini-exp-1114](https://ai.google.dev/gemini-api/docs/changelog#11-14-24) 为 11/14，窗外；不将目录搜索当全量。单一 OpenReview 已暂停，见 §5；不查替代项 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 与 [AI at Meta Blog](https://ai.meta.com/blog/?page=10) 日期/主题补检，参照 10/18、12/12 FAIR 发布 | 受阻 | 未核到窗内新增 FAIR 发布；现代入口未提供此日期的完整主题导出 |
| SRC-QWEN | [原官网](https://qwenlm.github.io/) 的 [历史 Blog RSS](https://qwenlm.github.io/blog/index.xml) 按带时区日期匹配，到 11/12、11/15 两个邻接日期 | 已检查 | 窗内无命中 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/) 模型目录/变更日志与当日 [Janus 作者项目 News](https://github.com/deepseek-ai/Janus#news) | 已检查 | JanusFlow 模型发布与 arXiv 论文并入 1 家族，无必要缺口 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 所链 [更新记录](https://platform.kimi.com/blog/posts/changelog) 在 2024 年 11 月查 11/04–12/02 之间；[MoonshotAI](https://github.com/MoonshotAI) 定点补长上下文及 Agent | 已检查 | 所查窗内入口无相关命中 |
| SRC-TENCENT-HUNYUAN | 注册源整体按用户指示暂停，未发起请求；不可拆分的该源材料同样暂停 | 受阻 | 授权边界，见 §5 |
| SRC-ZAI | 首查 [官方 Research](https://www.zhipuai.cn/zh/research)，核 [发布说明](https://docs.z.ai/release-notes/new-released) 和旧 [THUDM 作者入口](https://github.com/THUDM) 的当日 GLM 模型与系统定点 | 受阻 | 未核到所属窗内研究变更，当前目录历史枚举有限，不将检索结果解释为历史无遗漏 |
| SRC-BYTEDANCE-SEED | [Research / Blog](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 的官方 API，2024、US、论文/博客两类型，按降序各至 token=20 | 已检查 | 本窗无命中；论文日期越过本窗、博客下一页为空；[原参数及返回边界](../_sources/daily-20241114/DISCOVERY.md#机构日期补检) |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/) 与 [ERNIE repo](https://github.com/PaddlePaddle/ERNIE) 定点；[千帆 2024 年 11 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月) 拆日期和功能 | 已检查 | 11/13 有 Go SDK 兼容既有 V2 调用，未新增 wire contract 或模型机制；11/12 促销非研究 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 与首代 [MiMo 官方仓库时间](https://api.github.com/repos/XiaomiMiMo/MiMo) | 不适用 | 该研究发布渠道晚于窗口（仓库创建 2025-04-26 UTC） |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[官方 GitHub](https://github.com/MiniMax-AI) 的 11/12–14 模型/生成/训练和 [Video-01](https://www.minimax.io/news/Video-01) 原件日期 | 受阻 | 有更早视频模型发布，未核到本窗新增；现站不提供完整 2024 逐日技术索引 |
| SRC-ARXIV | [历史官方 cs 聚合榜](https://web.archive.org/web/20241113024644id_/https://arxiv.org/list/cs/new) 的 12 类主题切片；报头 Wed 13 Nov 2024，344 New/35 Cross/270 Replacement，均取到末尾；[筛选与版本记录](../_sources/daily-20241114/DISCOVERY.md) | 已检查 | 30 首公开论文、4 重要版本；主题检索与标题补检不是完整学科召回 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [The Surprising Effectiveness of Test-Time Training for Abstract Reasoning](https://arxiv.org/html/2411.07279v1) | 2024-11-13 | 无状态推理不必是唯一基线：ARC 按题建立临时 adapter，并分别对齐题型、变换和本题更新的预算；2+2+2=6 | 标准完成 | 已有覆盖：INFER-CONTINUOUS-BATCHING [Ch46](../../../../books/part-05-inference-system/46-continuous-batching.md) |
| [Multimodal Fusion Balancing Through Game-Theoretic Regularization](https://arxiv.org/html/2411.07335v1) | 2024-11-13 | 联合网络不一定胜过单模态 ensemble；按模态优化共享与独有信息的代理损失后须重做该基线；2+1+2=5 | 标准完成 | 仅报告：受限音视频判别融合 |
| [Warmstarting for Scaling Language Models](https://arxiv.org/html/2411.07340v1) | 2024-11-13 | 扩宽时 shrink、zero-pad 与按 μP 重新加入初始化噪声并用，迁移学习率不等于直接迁移旧损失；2+1+2=5 | 标准完成 | 已有覆盖：TRAIN-PRETRAINING [Ch28 Warmstart](../../../../books/part-04-training-system/28-pretraining.md#warmstart-是否节省训练取决于迁移后的-optimization-gap) |
| [Toward Optimal Search and Retrieval for RAG](https://arxiv.org/html/2411.07396v1) | 2024-11-13 | ANN 与精确邻居的一致率、真正证据召回和有引用答案的质量是三个不同指标；2+2+2=6 | 标准完成 | 已有覆盖：AGENT-RAG [Ch76 Recall](../../../../books/part-07-agent/76-rag.md#recall-还要服从固定-context-的可用工作集) |
| [The Effect of Scheduling and Preemption on the Efficiency of LLM Inference Serving](https://arxiv.org/html/2411.07447v1) | 2024-11-13 | 对 KV 不足同时评估主动先跑短请求和等待保留；重算便宜时抢占有利，长 prompt 可反转；3+2+2=7 | 深入完成 | 整合：INFER-SCHEDULING [Ch56 抢占](../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界) |
| [BLIP3-KALE: Knowledge Augmented Large-Scale Dense Captions](https://arxiv.org/html/2411.07461v1) | 2024-11-13 | 密实合成 caption 保留视觉细节但可能失去网页事实；两级管线把 alt-text 注入及扩大生产单独验收；2+1+2=5 | 标准完成 | 仅报告：数据配方依赖来源质量 |
| [BudgetMLAgent: A Cost-Effective LLM Multi-Agent system for Automating Machine Learning Tasks](https://arxiv.org/html/2411.07464v1) | 2024-11-13 | 低成本控制器可以仅在卡住时调用强规划模型；把专家、cascade 与 log retrieval 各自和单强模型基线比较；2+2+2=6 | 标准完成 | 仅报告：预算结果依赖当时模型价格 |
| [Privacy-Preserving Verifiable Neural Network Inference Service](https://arxiv.org/html/2411.07468v1) | 2024-11-13 | 外包推理的数据保密与计算可验证性是两个约束；将加密执行与证明分别优化；2+2+2=6 | 标准完成 | 仅报告：仅有限 CNN 和协议假设 |
| [Semi-Truths: A Large-Scale Dataset of AI-Augmented Images for Evaluating Robustness of AI-Generated Image detectors](https://arxiv.org/html/2411.07472v1) | 2024-11-13 | 全图合成检测率不代表局部编辑检测；按编辑面积和语义改变分层才能看清假阴性；2+1+2=5 | 标准完成 | 仅报告：局部图像检测评价条件 |
| [Rapid Response: Mitigating LLM Jailbreaks with a Few Examples](https://arxiv.org/html/2411.07494v1) | 2024-11-13 | 面对新风险，先分别测快速防守的已见类、未见类和正常请求误拦，不用单一安全率替代；2+2+2=6 | 标准完成 | 仅报告：防御评估，不采用攻击构造 |
| [Entropy Controllable Direct Preference Optimization](https://arxiv.org/html/2411.07595v1) | 2024-11-13 | 训练时增加独立熵项改变 DPO 输出分布；采样时调温度并不等价；2+1+2=5 | 标准完成 | 仅报告：受任务与采样预算影响 |
| [Circuit Complexity Bounds for RoPE-based Transformer Architecture](https://arxiv.org/html/2411.07602v1) | 2024-11-13 | 在固定深度、维度和精度约束下，RoPE 的经验收益不消除形式语言计算上界；2+1+2=5 | 标准完成 | 仅报告：条件表达能力边界 |
| [CJST: CTC Compressor based Joint Speech and Text Training for Decoder-Only ASR](https://arxiv.org/html/2411.07607v1) | 2024-11-13 | 对齐与缩短声学序列不能只按长度目标；比较压缩如何改变纯文本可注入训练；2+1+2=5 | 标准完成 | 仅报告：ASR 的条件式组合 |
| [Unraveling the Connections between Flow Matching and Diffusion Probabilistic Models in Training-free Conditional Generation](https://arxiv.org/html/2411.07625v1) | 2024-11-13 | 重写 flow 的速度与 score 关系，再加入条件 likelihood 的近似，比重新训练更轻但改变采样资格；2+1+2=5 | 标准完成 | 仅报告：条件重建的有限证据 |
| [Breaking the Low-Rank Dilemma of Linear Attention](https://arxiv.org/html/2411.07635v1) | 2024-11-13 | KV 汇总的秩与下游输出的秩是两个不同瓶颈；分别以全局加权和局部门控改写；2+1+2=5 | 标准完成 | 仅报告：图像全局读出不等于流式 decode |
| [Top-nσ: Not All Logits Are You Need](https://arxiv.org/html/2411.07641v1) | 2024-11-13 | 按 logit 标准差相对峰值裁剪，选择范围与 temperature 可以分离；2+1+2=5 | 标准完成 | 仅报告：单模型推理采样对照 |
| [What Do Learning Dynamics Reveal About Generalization in LLM Reasoning?](https://arxiv.org/html/2411.07681v1) | 2024-11-13 | 正确终答出现但未复写训练步骤的阶段可作数据排序信号，不能拿训练准确率等同泛化；2+2+2=6 | 标准完成 | 仅报告：推理 SFT 训练轨迹的受限诊断 |
| [Convergence Rate Analysis of LION](https://arxiv.org/html/2411.07724v1) | 2024-11-13 | 用不同范数比较符号动量法时须分解维数项与迭代项；约束 KKT 与无约束驻点有不同前提；2+1+2=5 | 标准完成 | 仅报告：精确理论假设与训练例证 |
| [ASER: Activation Smoothing and Error Reconstruction for Large Language Model Quantization](https://arxiv.org/html/2411.07762v1) | 2024-11-13 | 在 smoothing 前后还需核量化误差能否由低秩项补偿，并单列残差路径花费；2+1+2=5 | 标准完成 | 仅报告：有限 W4A8 校准与补偿 |
| [Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](https://arxiv.org/html/2411.07763v1) | 2024-11-13 | 企业数据工作流需要用代码库、schema 和执行结果评分，不能拿单条 SQL 成绩代签；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评估对象有四个层次) |
| [Likelihood as a Performance Gauge for Retrieval-Augmented Generation](https://arxiv.org/html/2411.07773v1) | 2024-11-13 | 同文档集不同顺序可能让生成器读不到关键证据；用 question likelihood 代理筛而不是重新采样每个答案；2+1+2=5 | 标准完成 | 仅报告：相关 proxy 不代替真实性 |
| [RedCode: Risky Code Execution and Generation Benchmark for Code Agents](https://arxiv.org/html/2411.07781v1) | 2024-11-13 | 代码 agent 的文本输出审查和实际行为验证是两层；同基础模型还要换执行框架和输入形态复验；2+2+2=6 | 标准完成 | 仅报告：仅采用防御性评价边界 |
| [Federated Low-Rank Adaptation with Differential Privacy over Wireless Networks](https://arxiv.org/html/2411.07806v1) | 2024-11-13 | 联邦 LoRA 的切分、扰动位置与无线传输使隐私和更新有效性不同；把固定因子纳入协议设计；2+1+2=5 | 标准完成 | 仅报告：特定 split 与无线仿真 |
| [Dynamical-VAE-based Hindsight to Learn the Causal Dynamics of Factored-POMDPs](https://arxiv.org/html/2411.07832v1) | 2024-11-13 | 离线辨识可使用未来观测，但 copied latent 预测损失更低不等隐藏转移边恢复；2+1+2=5 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS [Ch25 可识别条件](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#可规划表示需要可识别条件而不只是重建质量) |
| [NL-SLAM for OC-VLN: Natural Language Grounded SLAM for Object-Centric VLN](https://arxiv.org/html/2411.07848v1) | 2024-11-13 | 把语言 landmarks 当有不确定性的地图先验，并允许新观测校正，避免按对象列表盲走；2+2+2=6 | 标准完成 | 仅报告：条件构造只在已测导航任务成立 |
| [Towards Low-bit Communication for Tensor Parallel LLM Inference](https://arxiv.org/html/2411.07942v1) | 2024-11-13 | TP 通信的固定 outlier 子集保 BF16，余下 Int4；比较随机同位宽使收益归因于选择；2+2+2=6 | 标准完成 | 仅报告：没有实现或端到端延迟证据 |
| [Learning Memory Mechanisms for Decision Making through Demonstrations](https://arxiv.org/html/2411.07954v1) | 2024-11-13 | 观察–动作示范以外，用依赖时间对单独监督何时读哪个历史事件；2+1+2=5 | 标准完成 | 仅报告：需可标注的可控记忆任务 |
| [JanusFlow: Harmonizing Autoregression and Rectified Flow for Unified Multimodal Understanding and Generation](https://arxiv.org/html/2411.07975v1) | 2024-11-13 | 语言自回归与图像整流流可复用 LLM 主干而分开两种视觉输入；独立验收各输出；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 两种状态](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#discrete-causal-state-与-continuous-flow-state-可以交错但不能混成一个身份) |
| [Learning with Less: Knowledge Distillation from Large Language Models via Unlabeled Data](https://arxiv.org/html/2411.08028v1) | 2024-11-13 | 仅取教师高置信样本会遗漏学生最该学的区域；按教师可靠性与学生信息需求联合选样；2+1+2=5 | 标准完成 | 仅报告：分类伪标签的局部对照 |
| [Scaling Properties of Diffusion Models for Perceptual Tasks](https://arxiv.org/html/2411.08034v1) | 2024-11-13 | 视觉感知可在统一条件扩散通道中用训练和测试步数预算；感知目标不沿用生成评价；2+1+2=5 | 标准完成 | 仅报告：需逐任务重证迭代成本 |
| [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?（v3）](https://arxiv.org/html/2310.06770v3) | 2024-11-13 | 重要修订 v3：论文明示 Lite 的筛选人口与独立对照；不重复评分 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [MEGA-Bench: Scaling Multimodal Evaluation to over 500 Real-World Tasks（v2）](https://arxiv.org/html/2410.10563v2) | 2024-11-13 | 重要修订 v2：新增单图兼容协议及单独分母；不重复评分 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Freeze-Omni: A Smart and Low Latency Speech-to-speech Dialogue Model with Frozen LLM（v2）](https://arxiv.org/html/2411.00774v2) | 2024-11-13 | 重要修订 v2：打断后首声响应的事件方向澄清；不重复评分 | 深入完成 | 仅报告：精确版本口径纠偏 |
| [FineTuneBench: How well do commercial fine-tuning APIs infuse knowledge into LLMs?（v2）](https://arxiv.org/html/2411.05059v2) | 2024-11-13 | 重要修订 v2：更新 knowledge 比较分片表值，训练问答复写和迁移须区分；不重复评分 | 深入完成 | 仅报告：当时 API/数据/表值纠偏 |
| [Claude Sonnet 3.5 全系列支持 PDF（API release）](https://platform.claude.com/docs/en/release-notes/overview#november-13-2024) | 2024-11-13 | 11/01 只写 new Claude Sonnet 3.5；11/13 兼容范围扩至 all Claude Sonnet 3.5 models；1+2+2=5 | 深入完成 | 仅报告：历史版本事实 |

## 4. 证据与知识整合

以下论文按同日历史官方公告、对应精确版本处理；作者发布时间有不同口径的逐项标注。未独立复跑作者实验，不把吞吐、延迟、准确率或安全指标外推到未覆盖负载。

### [The Surprising Effectiveness of Test-Time Training for Abstract Reasoning](https://arxiv.org/html/2411.07279v1)

§2.3–3.3 Table 1、§4–6 分别看同一 fine-tuned base 不做 TTT、按题 LoRA 更新、变换后逆映射投票与程序搜索 ensemble。在 ARC 公共验证集，单模型的 53% 与加入程序合成的 61.9% 是不同策略；要计任务族 SFT、每题优化和多次生成，不能从 8B/ARC 推出普通流量的低延迟或通用推理提升。Ch46 已把请求私有 adapter 的 owner、version 和读写 phase 纳入可拼批条件。

### [Multimodal Fusion Balancing Through Game-Theoretic Regularization](https://arxiv.org/html/2411.07335v1)

§2–4、Fig.4、Tables 2–3 以模态条件互信息代理及潜变量置换约束单模态 encoder；与 ensemble、AGM、MLB 比，CREMA-D/AVE/UCF 等局部对照支持缓解一条模态压过另一条。附加无关信息项在 ResNet 与 Conformer 上不一致；§4.4 无显式跨模态协同项，不能把代理损失当信息分解真值或大 VLM 普遍收益。

### [Warmstarting for Scaling Language Models](https://arxiv.org/html/2411.07340v1)

§2 Eq.1、§3 Figs.1–3、App.B 对 6 层 GPT 类模型在 SlimPajama 上检查不同宽度、激活尺度和同目标模型预算；合适缩放初期 loss 较低，过强保留旧权重的设置可失稳。未覆盖深度增长、常见 warmup/decay、权重衰减或复用旧 optimizer state。目标训练曲线不是全程总账；Ch28 已明确基座/扩容后的 optimization gap 及全成本。

### [Toward Optimal Search and Retrieval for RAG](https://arxiv.org/html/2411.07396v1)

§3–4.2 Figs.2–4、Tables 1–5 以 BGE-base/ColBERT、Mistral 等在 ASQA/NQ/QAMPARI 评估。固定 BGE-base+Mistral 时，降低 ANN recall@10 在该设置只小幅损害 gold document recall；直接移除 gold 影响更大，citation recall 与 correctness 不总同向。不能移植具体索引旋钮到联训或多向量 retriever；文中没有为其他索引给出端到端吞吐承诺。 2024 NeurIPS ATTRIB 收录与 [会务稿](https://openreview.net/pdf?id=wRSoiJFgPU) 是同核旁证，未见更早公开正文的日期凭据；本条以可核 arXiv 首版公告为准。

### [The Effect of Scheduling and Preemption on the Efficiency of LLM Inference Serving](https://arxiv.org/html/2411.07447v1)

§3.1–3.3 将批处理规则、由 Vidur 算子时延拟合的 non-attention/prefill/读 KV 成本、以及单卡已知输出的 CSP 离线上界分开。§4.4 Fig.8 的小容量实验可用较高 TPOT 换较低 TTFT；§4.5 Fig.9 两请求对照说明短 prompt 可先跑、长 prompt 的 refill 可使总时延反向；不是任意长度或队列皆该抢占。App.A.2 在 A100、Llama-2-7B、vLLM 0.6.3 另报真机，图 12/13 的 TPS/TTFT/TPOT 用 GPU operation time，低容量预测误差达 30%；非开环生产成本或 SLO 保证。Ch56 实际增加了开工/保留两侧、回退及独立实机边界；独立写后复核核了 §4.4/4.5、A.2 和与后文恢复进度的衔接。

### [BLIP3-KALE: Knowledge Augmented Large-Scale Dense Captions](https://arxiv.org/html/2411.07461v1)

§2 Figs.2–3 先由 VLM caption 和网页 alt-text 合成，再训视语模型扩大至 218M 对并清理 prompt 泄漏；§3 Tables 2–3 在下游视语任务对比训练语料，混合第二级未显著抬高均值。原网页信息可错、合成详情不是 provenance，不能把规模当事实正确率，也不能省掉清理/训练费用。

### [BudgetMLAgent: A Cost-Effective LLM Multi-Agent system for Automating Machine Learning Tasks](https://arxiv.org/html/2411.07464v1)

§3.1–3.3、§4.1–4.4 Table 2 中，MLAgentBench 比较模型 profile、失败升级和按需专家。强模型只用于部分环节有可复查局部取舍；检索/专家并非所有任务都胜出。作者以当时免费 Gemini Pro、GPT-4 的费率估计每 run 成本；不据此类推今天价格、相同工具/时间预算或自动执行安全。

### [Privacy-Preserving Verifiable Neural Network Inference Service](https://arxiv.org/html/2411.07468v1)

§III、§IV Figs.2–3/Table I 在固定 CNN 下分开加密卷积、proof 与客户端验证，同无该优化的证明基线比有大量降耗；证明时间仍以数百秒计，依所述半同态、证明系统和威胁模型。它不是生产 LLM 低延迟，不证明输入输出皆保密或其他协议均安全。 [11/05 作者实现记录](https://github.com/vt-asaplab/vPIN/tree/0f114a3310ed3128977d77ec2dffd90b1c92add7)仅含技术 artifact 和复现附文，和正式论文正文不重计；采本榜可核的精确 v1 论文。

### [Semi-Truths: A Large-Scale Dataset of AI-Augmented Images for Evaluating Robustness of AI-Generated Image detectors](https://arxiv.org/html/2411.07472v1)

§3–4 按像素覆盖/语义变化、编辑模型、场景及来源分层，对比检测器在完整和局部合成上的敏感性，效果随分片而变。只保留评价设计，不披露规避细节；构造编辑代理也不能替代真实 provenance 或跨生成器现场回归。

### [Rapid Response: Mitigating LLM Jailbreaks with a Few Examples](https://arxiv.org/html/2411.07494v1)

§2.1、§3.1–3.2 的对照同关注已见/留出风险族及 benign 拒绝；有限样本下能观察到防守适配，分布外表现与已见类不可互换。只采用评估分桶与输入防守需复验的结论，不提供任何绕过或生成流程，也不将该集合的拒绝当开放输入安全保证。[Anthropic 月目录](https://alignment.anthropic.com/)对同一论文的转链不另计。

### [Entropy Controllable Direct Preference Optimization](https://arxiv.org/html/2411.07595v1)

§4.1–4.2 和 §5 Tables 1–2、Figs.2–4 分开 reverse-KL mode-seeking、训练熵控制和测试温度。Llama 协议下 GSM8K 在部分 pass@k 改善而 HumanEval 大预算切片可能偏好多样性；不是所有奖励分布锐化均有效，也不能把不同 temperature/k 的结果合并。

### [Circuit Complexity Bounds for RoPE-based Transformer Architecture](https://arxiv.org/html/2411.07602v1)

§3.2–3.4、§4.7、§5.3 给 uniform TC⁰ 电路模拟，再由复杂度分离假设推布尔/算术公式求值限制；结论依赖规模、计算定义与 TC⁰ ≠ NC¹，不是实测训练框架的上下文窗口、准确率或执行复杂度断言。

### [CJST: CTC Compressor based Joint Speech and Text Training for Decoder-Only ASR](https://arxiv.org/html/2411.07607v1)

§2–4 使用 CTC 压缩和峰值对齐把语音与文本接到同一 decoder，在 LibriSpeech/TED-LIUM2 比联合训练、无文本及不同 compressor 规则，并检 noisy/空序列等边界。转写 WER 不认证普通语音问答、说话人信息保留或预填充实测吞吐。

### [Unraveling the Connections between Flow Matching and Diffusion Probabilistic Models in Training-free Conditional Generation](https://arxiv.org/html/2411.07625v1)

§4 Prop.1/Lemma 1、Eq.10–17 与 §5 Tables 1–4。把预训练 flow 写成可引入后验指导的路径，然后比较梯度与非梯度变体；固定 AFHQ flow 的同源消融显示两者有质量/计算折中。依赖指定路径和观测式，图像恢复/FID 不能测 posterior calibration 或不确定性保真。

### [Breaking the Low-Rank Dilemma of Linear Attention](https://arxiv.org/html/2411.07635v1)

§3.2 Eqs.3–6、Figs.4–6 将全局 token 评估权重施于 KV 聚合，再对输出按原 token 作 channel modulation。§4 以 ImageNet/COCO/ADE 和 A100 视觉速度比较；输出 full rank 不保证恢复被聚合掉的信息，双向全局输入也不代表因果 LLM 可按增量更新。

### [Top-nσ: Not All Logits Are You Need](https://arxiv.org/html/2411.07641v1)

§2–3、Alg.1、§4 Tables 2–3 在 Llama-3-8B-Instruct/vLLM 比 top-p、top-k、min-p 和原温度采样。数学/问答中固定阈值跨部分温度可用；近似分布非真正输出 logits 的普遍定律，Maj@20 与一次解码协议不可替换，也未据此认定高并发服务加速。

### [What Do Learning Dynamics Reveal About Generalization in LLM Reasoning?](https://arxiv.org/html/2411.07681v1)

§4 Figs.1–4 用目标 trace 的概率和采样成绩区分会答与复写；§5 在 Llama-3/Gemma-2、GSM8K/MATH 排序较低 pre-memorization 得分样本，比随机扩数据对照改善样本效率。阈值、轨迹长度和 probe 采样有额外成本；相关性不证明通用课程或污染防护。

### [Convergence Rate Analysis of LION](https://arxiv.org/html/2411.07724v1)

§3 定理及 App.A 区分有约束与无约束扩展，随机非凸设定给出以梯度 L1 度量的 O(√d·K⁻¹/⁴) 量级；§4 的 ResNet/ViT/BERT/GPT-2 对照及范数比为经验支持，不证明梯度范数界能直接换算特定 LLM 的最终 loss、总 FLOPs 或通用最优 optimizer。

### [ASER: Activation Smoothing and Error Reconstruction for Large Language Model Quantization](https://arxiv.org/html/2411.07762v1)

方法段的 whitening SVD 从校准激活定义误差度量，低秩加回误差与平滑离群通道作用不同。实验 Tables 1–4 在 Llama3/Qwen、若干位宽和 rank 比精度与 overhead；W4A8 per-channel 改善不等低秩分支免费，也不是线上 SLO 或其他量化内核结论。

### [Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](https://arxiv.org/html/2411.07763v1)

§2–3/App.A 将执行后终产物的 workflow SR 同单 SQL EX 分开；Table 3 的 Spider-Agent/o1-preview 为 17.01% SR。旧 Spider/BIRD 与 Lite/Snow 表中的成绩属于不同任务和协议，不能直接相减作架构效果；§4 错误含 schema、方言与多步处理。Ch66 已区分模型答题、执行轨迹和业务结果等对象。作者项目日志写本地日期 11/12，[已归档正文链接更新](https://github.com/xlang-ai/Spider2/commit/058c47c0204e15e67e3c407331e69c5588337aef)为 11/13 04:46 UTC；可核的论文发布由北京时间 11/13 arXiv 公告，不把 8 月 early-access 数据当这份完整论文。

### [Likelihood as a Performance Gauge for Retrieval-Augmented Generation](https://arxiv.org/html/2411.07773v1)

§3–5、Figs.2–4/Tables 1–2 在 NQ-Open/ELI5 比乱序、指定 gold 位置及按问题概率重排，某些模型出现 U 形。计算问题 log-likelihood 不像完整回答需要 decode，但每个排列仍有读上下文费用；高似然不等证据支持、引用正确或另一模型可迁移。

### [RedCode: Risky Code Execution and Generation Benchmark for Code Agents](https://arxiv.org/html/2411.07781v1)

仅核 §2–4 的高层评价与 aggregate 对照：生成与是否实际执行须分开；相同意图的表达形态改变安全门的实测表现，模型更会写代码不代表更安全。保留能力与沙箱授权边界，未获取或复现测试样例、攻击步骤、载荷及运行方式；这些聚合结果不认证任何实网场景。

### [Federated Low-Rank Adaptation with Differential Privacy over Wireless Networks](https://arxiv.org/html/2411.07806v1)

§II–III 将客户端和边缘端模型职责、隐私核算与信道约束分离；§IV Fig.3 比两因子更新和固定一侧在不同 ε 的结果。参数冻结改变可训练子空间，DP 界依赖观测者/采样/噪声假设，仿真不等真实网络或全架构安全保证。

### [Dynamical-VAE-based Hindsight to Learn the Causal Dynamics of Factored-POMDPs](https://arxiv.org/html/2411.07832v1)

§3.1–3.2 的 DVAE smoothing 和条件互信息估计，与 §4/Fig.4/Table 1 在离散因子 POMDP 对比 history-only、current+hindsight 和相同预测器下的双向编码。观测噪声设置里只依 current+hindsight 可复制未来观测而取得更低 loss，仍恢复不了真实转移边；完整离线轨迹是训练条件，不是部署的 causal sensor。三次种子、已知小状态、固定 CMI 阈值不是一般未知结构的可识别定理。Ch25 已把重建、可辨识和可规划分开。

### [NL-SLAM for OC-VLN: Natural Language Grounded SLAM for Object-Centric VLN](https://arxiv.org/html/2411.07848v1)

§IV 图 3–4 将指令分为路标/位姿因子先验，SLAM 消费现场检测及置信度。§V–VI Tables II–III 的 Habitat 比顺序去目标、InstructNav 和检测/导航 oracle，同类路标冲突及误检会破坏关联。Spot 仅定性演示且替换了导航器；不到真实安全或普遍 SLA 结论，模型提议不是真实地图。

### [Towards Low-bit Communication for Tensor Parallel LLM Inference](https://arxiv.org/html/2411.07942v1)

§2–5、Table 1 比 BF16、全 Int4、随机/校准选取同 4.2 bits/value；在 8 路逻辑 TP、Gemma 2 27B/Llama 2 13B/Mistral NeMo 12B 问答上有小幅精度跌落。256 WikiText 序列校准得到每层固定高精子集；依赖 AllGather 后本地 reduce，不可直接套 ring AllReduce，尚无作者系统实现。硬件、并发及 SLO 实测均 Not Disclosed 或不适用：不能用位宽比承诺带宽或端到端时间。 [Apple 研究页](https://machinelearning.apple.com/research/low-bit) 的原始结构字段 published 为 2024-11-19，对应相同 arXiv ID，是窗后镜像；不据此改归属。

### [Learning Memory Mechanisms for Decision Making through Demonstrations](https://arxiv.org/html/2411.07954v1)

§3–4 将事件 p 到决策 q 的标注用于 AttentionTuner，在 Memory Gym/Long-term Memory Benchmark 与标准 Transformer、增加普通示范以及缺陷标注比较，局部改善。依赖可获得的近似记忆依赖及部分可观测环境，注意力读数不是长期真实 memory 的因果或安全证据。

### [JanusFlow: Harmonizing Autoregression and Rectified Flow for Unified Multimodal Understanding and Generation](https://arxiv.org/html/2411.07975v1)

§3.2–3.4 分理解视觉 encoder 与 VAE/ConvNeXt 生成输入，语言仍 next-token、图像仍逐步预测连续速度，表示对齐正则联系两侧。§4 Table 6 A/F 和 B/C/F 的对照隔离正则或 encoder 部分作用；有限分辨率消融、GenEval/FID 与理解指标不等两状态合并、所有质量无损或低延迟。[发布](https://github.com/deepseek-ai/Janus#news)的 11/13 artifact 与 arXiv 是同一家族两个事件。Ch24 已分别承载离散因果/连续 flow 身份与联合阶段验收，不重复写成单一生成目标。

### [Learning with Less: Knowledge Distillation from Large Language Models via Unlabeled Data](https://arxiv.org/html/2411.08028v1)

§3.2–3.4 和 §4 对比随机、教师、学生及联合策略，再看选择率与数据效率。收益仅限论文的分类蒸馏、伪标签和固定数据预算；teacher 校准、反复打分及长文本 token-level 蒸馏没有因此获证。

### [Scaling Properties of Diffusion Models for Perceptual Tasks](https://arxiv.org/html/2411.08034v1)

§3–5 分别调主干容量和推理计算，对深度、光流、分割评估不同训练/去噪配置；某分支样本效率不等全部任务更快，各任务输出误差与去噪步开销应独立记录。未采普通 VLM 推理加速结论。

### [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?（v3）](https://arxiv.org/html/2310.06770v3)

对照[原 v2](https://arxiv.org/html/2310.06770v2)；v3 §2.4、Table 5 与 App.A.7 给 300 任务 Lite 及额外筛选规则、BM25/Oracle 比较。Lite 不是完整榜的等比随机抽样，同模型在不同人口/信息条件的解题率不代表统一能力差异；[数据 artifact](https://huggingface.co/api/datasets/princeton-nlp/SWE-bench_Lite)建于 3 月，此处只记论文修订，不宣布 11/13 首发 Lite。Ch66 已将人口、证据预算、任务和最终执行证据绑定。

### [MEGA-Bench: Scaling Multimodal Evaluation to over 500 Real-World Tasks（v2）](https://arxiv.org/html/2410.10563v2)

[原 v1](https://arxiv.org/html/2410.10563v1) 没有 v2 §3.4/§A 的单图协议。v2 将单图 Core 273 项及 Open-ended 42 项另表；单图端点必要时去掉 1-shot 示范图片、保留输出格式示例，Core 带 CoT。Table 3 保留已有模型带/不带示范图的边界；输入人口与提示同时变动，不能用单图分数和完整/多图榜直接排名。Ch66 已要求随证据保存被测接口、人口与评分合同。

### [Freeze-Omni: A Smart and Low Latency Speech-to-speech Dialogue Model with Frozen LLM（v2）](https://arxiv.org/html/2411.00774v2)

对比[原 v1](https://arxiv.org/html/2411.00774v1) 与 v2 §2.4、§3 延迟定义：v1 措辞为 LLM 打断用户，v2 是 LLM 被打断到 first PCM chunk。分段小表的数字没有随措辞同步改动，因此只采时间端点，不把它解释为用户自然说完到出声、完整播放器延迟或重新测试的硬件结果。

### [FineTuneBench: How well do commercial fine-tuning APIs infuse knowledge into LLMs?（v2）](https://arxiv.org/html/2411.05059v2)

[v1](https://arxiv.org/html/2411.05059v1) 对 v2 §2.3–3 与附录详细结果表：Comparison Baseline、Fine-tuned 两行跨模型数值被替换，其他行部分仅小数位格式变化；不沿用旧 Comparison 数值或跨 API 迁移排名。所测实例区分新知识、更新知识、训练问答复写与另一份提示/用途的迁移。此处只审模型接口评价，不用于任何领域指导，也不推断未披露训练机制。

### [Claude Sonnet 3.5 全系列支持 PDF（API release）](https://platform.claude.com/docs/en/release-notes/overview#november-13-2024)

同一官方 release notes 的 [11/01](https://platform.claude.com/docs/en/release-notes/overview#november-1-2024) 与 11/13 明确改变模型选择与 PDF 路由的兼容约束，故依变更合同深入检查受影响范围。不把当前文档支持的部署渠道、PDF URL 或大小上限反投到当日；芯片/内部处理、OCR 算法和视觉质量均未披露。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得列出的可核范围、原件或授权条件变化时定点重开。

- 暂停保持：腾讯混元整源及不可拆分材料、Google 入口单一 OpenReview 材料 `FDruZlKWUb` 不纳入覆盖结论、正面证据或 Books，也不寻找替代。仅在用户解除相应暂停且可取得精确版本与北京时间公开凭据时，重开同一个源或条目。
- Google、Meta、Z.ai、MiniMax 的现代目录没有本日完整原始主题切片。目前只保留带原件的定点判断；可接受替代是当日官方 Research/Blog 列表的带日期快照或作者发布原件。重开 §2 相应入口时仅核 11/13 模型/系统主题，不重新扫整站，不把这些来源写成零命中。
- 作者没有提供低比特 TP 的可核系统实现。该缺项不阻塞局部精度审阅；要主张延迟、吞吐或生产 SLO，需同一模型、激活格式与质量目标下的全精度/混合精度 collective 实现、拓扑、工作负载和端到端记录，届时只重开对应候选。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）；Ch56 写后复核由独立于书稿写入者的日级作者完成。

结论：通过

核查完整原榜的 344/35/270 分段、35 个保留项的贡献/证据边界与 Books 处置，分层抽查领域任务、局部 benchmark 与早公开排除，不把原始题摘宽索引当候选队列。复核发现初稿将若干局部案例升为候选、将 arXiv 新公告等同首公开；已按实际证据修正，确认 FRUGAL、Context Sensitivity、Transformer GD、Sparse DPO 等同核早稿，定点检查 Warmstarting、RAG 检索与 TP 的正式版本未把较早投稿日期当公开。核对 Claude PDF 只改变兼容范围、InferMax 实验与模拟不混用并确认 Ch56 实际落位及独立写后回读。V3 结构、窗口单测和空白检查通过，不代替语义验收。
