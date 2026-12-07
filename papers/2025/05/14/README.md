# Daily Research — 2025-05-14

**规范：** V3
**窗口：** 2025-05-13 ～ 2025-05-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T10:48:18+08:00

## 1. 结论

最明确的增量来自 PrefillOnly：若服务合同只返回一个 token，已消费的后缀 KV 不必为后续生成驻留；这不减少每层 attention 所需计算，也不消除热前缀缓存。该边界已由书稿 owner 写入 Ch43。另两个值得保留的反例是：稠密 attention 输出门能改变 attention sink，却不减少成对计算；固定大小的递归状态能接受长输入，不代表它能保留并联合使用远距离证据。所有数字来自各原始实验，并未复现。

22 个具名家族完成分批准入校准和作者证据审阅；已有覆盖 4 项，整合 1 项，其余为仅报告的条件性结果。外部档案与首公开缺口不计入候选或覆盖证明；整日独立复核通过。详见 [原始研究记录](../_sources/daily-20250514/RESEARCH_20261123.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与独立抽核的[官方 RSS](https://openai.com/news/rss.xml)；1422 item 按 pubDate 转北京时间，5 月 13 日无条目 | 已检查 | 只及 feed 收录范围；05-12 HealthBench、05-14 Expedia 不算本日 |
| SRC-ANTHROPIC | [官方 Research 第 6 页](https://www.anthropic.com/listing/research/default/6) 24 卡，2025-09-17→04-18，按 publishedOn 无 05-13；[Newsroom](https://www.anthropic.com/news?subjects=alignment)复核 05-07→05-14 边界 | 已检查 | 只及官方列表覆盖范围，不读邻日正文 |
| SRC-GOOGLE-AI | [Google Research 05 月档](https://www.research.google/blog/2025/05/)截取 05-12～14；DeepMind Research 和 Google Publications 有界题名查补 | 已检查 | 05-13 图隐私博客不改变本项目机制；不把邻日 RAG/AlphaEvolve 或搜索索引算进来 |
| SRC-META-AI | [FAIR Publications 第 8 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=8)核两条 05-13 原件，另核 [LlamaCon](https://ai.meta.com/blog/llamacon-hackathon/) | 已检查 | 三条按范围/贡献排除 |
| SRC-QWEN | [旧 Blog 第 2 页](https://qwenlm.github.io/page/2/)从 06-05 到 04-29；第 3 页起 03-28 | 已检查 | 本日 Gated Attention 用作者 arXiv，不倒推后来实装；博客未见本日稿 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)论文切到 05-14；[API 变更](https://api-docs.deepseek.com/updates/)查 05 月 | 已检查 | 当前可见目录未定位本日事件；05-14 非本窗 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)有序从 07-11、05-06 到 04-07；GitHub 补查长上下文、模型和 Agent | 已检查 | 目标日未定位技术正文 |
| SRC-TENCENT-HUNYUAN | 用户停止访问；没有访问或转用其他入口 | 受阻 | 只接受用户获授权提供的 05-13 研究切片或明确恢复授权 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)“全部”到前端实际末页 [page=2](https://www.zhipuai.cn/zh/research?page=2)，18 卡止于 2025-12-07 | 受阻 | 当前目录不保存目标切片；需旧官方目录或当日作者原件 |
| SRC-BYTEDANCE-SEED | [Foundation Models Blog](https://seed.bytedance.com/en/blog_list/foundation)核 05-19→05-13，以及作者论文/卡片；Seed1.5-VL 为 1 家族 | 已检查 | 无目录缺口；精确版证据另见 §4 |
| SRC-BAIDU-ERNIE | [中文 Research](https://ernie.baidu.com/zh/research/)全部 19 卡至 06-30，「查看更多」解隐藏卡，不取历史下一页 | 受阻 | 需要 05-13 官方研究切片或当日作者原件；06-29 报告不能代替 |
| SRC-XIAOMI-MIMO | [官方 Paper](https://mimo.xiaomi.com/) #08 和早期作者卡；定点核 05-13 arXiv 重复线索 | 已检查 | 同核心不在本日重计；精确重开条件见原始记录 |
| SRC-MINIMAX | [Research](https://www.minimax.io/blog)与[中文入口](https://www.minimaxi.com/blog)未显露 2025 历史归档；定点核作者 [Speech 技术页仓库](https://huggingface.co/spaces/MiniMaxAI/MiniMax-Speech-Tech-Report)及 05-15/16 正式官网页面 | 受阻 | 当日技术索引未恢复；已找到 05-13 上传 PDF，但当日可见性证据未闭 |
| SRC-ARXIV | [主题、日期与停点](../_sources/daily-20250514/RESEARCH_20261123.md#arxiv窗口查询与停止点)；日期核验为一批 22 DOI 加复核定点 7 DOI，限定分析本日原稿 | 受阻 | ZipLLM 公开界跨日；CAT Merging、Comet 有可能更早的同核心线索未闭 |
| SRC-OPENREVIEW | 按需核 CAT Merging [原论坛](https://openreview.net/forum?id=zy7Jw91tdh)的首公开，遇验证页停止 | 受阻 | 缺早期正文公开时间；未查停止的 Google 记录，不做会议全扫 |
| 表外：[IEEE S&P](https://www.ieee-security.org/TC/SP2025/program.html) | 仅由 Comet 触发定点查 agenda 和 IEEE DOI；不扫会议条目 | 受阻 | 会议起始/print 标签未证完整正文的公开时间，详见 §5 |
| 表外：[Prime Intellect](https://www.primeintellect.ai/blog/intellect-2-release) | 仅为去重，核 05-11 原始披露与本窗 INTELLECT-2 arXiv | 已检查 | 同核心已经公开，不重新扫描周来源 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Gated Attention](https://arxiv.org/abs/2505.06708v1) | 2025-05-13 | 将可按 query 学习的 sigmoid 门放在 SDPA 后，改变稠密 Attention 输出而不是 K/V 可见性；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：MODEL-LONG-CONTEXT [Ch22](../../../../books/part-02-model/22-long-context.md#output-gate-不等于跨时间的-memory-gate) |
| [PrefillOnly](https://arxiv.org/abs/2505.07203v1) | 2025-05-13 | 单 token 服务把后缀 KV 的最后消费者提前到本层，并改变队列服务时间可估性；2 + 2 + 3 = 7 | 深入完成 | 整合：INFER-PREFILL [Ch43](../../../../books/part-05-inference-system/43-prefill.md#只返回一个-token-时kv-不必为后续-decode-常驻)，写后独立复核通过 |
| [Overflow Prevention Enhances Long-Context Recurrent LLMs](https://arxiv.org/abs/2505.07793v1) | 2025-05-13 | 相同递归模型逐块独立编码再择一，能超过完整输入，暴露固定状态的任务可用容量；2 + 2 + 2 = 6 | 深入完成 | 仅报告：原文对“更长的可接收输入更有用”的反证深入，单块不是跨块整合 |
| [GuidedQuant](https://arxiv.org/abs/2505.07004v1) | 2025-05-13 | 用分组输出梯度的 Fisher 代理保通道内权重耦合，改变 PTQ 校准目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已有曲率与 artifact 论证；保留精确配置与边界，不作为新的通用执行合同 |
| [Challenging GPU Dominance](https://arxiv.org/abs/2505.06461v1) | 2025-05-13 | 同一手机的小模型 CPU/GPU 反例，端侧 backend 应按任务量测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：针对具体条件的反例，不设全局尺寸阈值或采用原因归因 |
| [Visual Document Retrieval with Late Interaction](https://arxiv.org/abs/2505.07730v1) | 2025-05-13 | 跨两种视觉语言骨干，分开验证细粒度匹配、表征形态和查询负担；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-RAG [Ch76](../../../../books/part-07-agent/76-rag.md#多向量检索的数据面要避免搬运高精度向量) |
| [Seed1.5-VL Technical Report](https://arxiv.org/abs/2505.07062v1) | 2025-05-13 | 先对齐适配层，再把 OCR/定位和长序列、视频等领域分段引入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同时改变数据、长度和预算，不能单独归因 |
| [The ML.ENERGY Benchmark](https://arxiv.org/abs/2505.06371v1) | 2025-05-13 | 将 GPU 稳态能耗与输出长度分布、时延约束及配置 sweep 绑定；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-COST [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md#utilization-应由实际负载推出而不是由计算器假定) |
| [ScaleMCP](https://arxiv.org/abs/2505.06416v1) | 2025-05-13 | MCP 工具目录作为真源，派生索引更新和运行时动态选择分离；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-MCP [Ch83](../../../../books/part-07-agent/83-mcp.md#tool-catalog-扩大后discovery-与-execution-必须分离) |
| [QoS-Efficient Serving of Multiple Mixture-of-Expert LLMs](https://arxiv.org/abs/2505.06481v1) | 2025-05-13 | 按专家近似共享热集但切换目标模型非专家，将质量约束和 PCIe 费用分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同族近似不替代多租户隔离、原 checkpoint 或一般部署策略 |
| [Ecco](https://arxiv.org/abs/2505.06901v1) | 2025-05-13 | 用并行变长解码以芯片开销换 cache 有效读带宽；2 + 2 + 2 = 6 | 标准完成 | 仅报告：拟议硬件的模拟结果不代表现有 GPU 的执行路径 |
| [UMoE](https://arxiv.org/abs/2505.07260v1) | 2025-05-13 | 在 token 混合与逐位置专家变换间调整算子顺序，attention 与 FFN 得以共享同形状专家；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限比较支持备选结构，不批准生产 MoE 替换 |
| [S-GRPO](https://arxiv.org/abs/2505.07686v1) | 2025-05-13 | 对同一 rollout 内早晚位置的正确短答给不同奖励，替代只比较完整轨迹；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单位、任务和 rollout 协议限定，不能代替通用 GRPO 或部署收益 |
| [Learning Dynamics in Continual Pre-Training for Large Language Models](https://arxiv.org/abs/2505.07796v1) | 2025-05-13 | 把 LR 退火的验证损失变化和数据迁移偏差拆开，区分 CPT 起点、训练步和 replay 的选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：损失拟合可提测试点，不能裁决业务能力保真 |
| [SpecRouter](https://arxiv.org/abs/2505.07680v1) | 2025-05-13 | 多层 draft/verify 按 profiling 切换路径，KV 的逻辑有效性与物理持有分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预实验支持条件分支，未证明生产链路效果或普适正确 |
| [Generative Pre-trained Autoregressive Diffusion Transformer](https://arxiv.org/abs/2505.07344v1) | 2025-05-13 | 连续 latent 下帧内扩散、帧间因果提交；减少 clean frame 彼此读取会改变计算—表示质量边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：以生成/表示两份对照限定该 attention 分支，不推视频全长伸缩 |
| [ReinboT](https://arxiv.org/abs/2505.07395v1) | 2025-05-13 | 混合质量离线示范中，自预测回报作为动作条件，检测过度乐观带来的退化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部任务的回报条件方法，不推广为真实环境安全或通用控制 |
| [Attention Is Not All You Need: The Importance of Feedforward Networks in Transformer Models](https://arxiv.org/abs/2505.06633v1) | 2025-05-13 | 近似等参数条件下将容量移到较深 FFN、减少 Transformer blocks 的语料依赖反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小模型短长度两数据集、单次对照，不能成为结构通用法则 |
| [DynamicRAG](https://arxiv.org/abs/2505.07233v1) | 2025-05-13 | 生成回报联合训练重排和保留项目数，不把固定 top-k 视为唯一接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：候选池与两种控制变化未隔离，不能把联合增量写为自适应 k 的独立收益 |
| [On the Robustness of Reward Models for Language Model Alignment](https://arxiv.org/abs/2505.07271v1) | 2025-05-13 | 用 batch 级奖励正则限制 BT reward overoptimization，分别测 prompt 与生成器变化；2 + 2 + 2 = 6 | 深入完成 | 仅报告：四种分布置换给条件证据，不替代真实人类偏好、reward 模型与 policy 的独立验收 |
| [AttentionInfluence](https://arxiv.org/abs/2505.07293v1) | 2025-05-13 | 用小模型特定 heads 的干预损失差选择大模型预训练人口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语料、预训练预算及双前向限制；不是一般推理能力标签 |
| [Direct Density Ratio Optimization](https://arxiv.org/abs/2505.07558v1) | 2025-05-13 | 从二类反馈估计偏好条件分布密度比，避免指定 BT likelihood，但保留覆盖及生成分布条件；2 + 1 + 3 = 6 | 标准完成 | 仅报告：一致性结论及裁剪后目标分账，不能改写为 DPO 或人类对齐的全局替代 |

## 4. 证据与知识整合

### [Gated Attention](https://arxiv.org/abs/2505.06708v1)

§2.2／§3.2 Table 1 把门在何处作用、是否逐头与额外参数分开：在 15B MoE（约 2B active）训练 400B tokens 的表中，baseline PPL 6.026；SDPA 后 elementwise sigmoid 门为 5.761，但增 201M 参数；同位置 headwise 仅增 1.6M，仍得 5.792，而同规模增 query heads 的对照为 5.953。§4.1–4.4、Fig.2 与 Tables 3–5 支持非线性和 query-dependent 稀疏作为候选机制：在所测注意力图中，elementwise 设定的首 token 平均注意力约 46.7% 降到 4.8%（Fig.2），不与 Table 1 的 headwise 参数对照混读，value-only gate 或跨头共享不复现同一变化。训练预算、门形状、sink 定义和长窗外推设置均限定结论；不是任意模型训练稳定、compute sparsity 或 KV 变小。Ch22「Output gate 不等于跨时间的 Memory gate」已有公式、不同门的消费者与状态/执行边界；无需在 Ch14/15 再重复。

### [PrefillOnly](https://arxiv.org/abs/2505.07203v1)

§4.1–4.3／§5.1：常规 token chunking 需保逐层历史让下一块读取；作者对可独立处理的非 attention 算子切块、每层 attention 仍读所需完整因果支持。无后续 Decode 的单 token 合同下，可边执行边释放不再有消费者的后缀 KV；跨请求复用的 prefix 仍可保留。§6.2–6.3 区分「输出长度去掉一项不确定性」与「实际运行时仍取决于 prefix 命中和排队」；未命中 token 只是在 1×A100 / FP8 Qwen 32B 对照中对服务时间有相关性的 proxy（Pearson 0.987），不是 deadline 保证。§7 Tables 1–3、Figs.6–7 对照四种 L4/A100/H100 双卡设置与对应 Llama-3.1-8B、FP8 32B/70B、约 11K–17K+150 tokens 推荐输入和约 40K–60K tokens 信用验证输入；单输出、Poisson 到达，所有可运行 baseline 均开 prefix caching。非并行路径在两卡上是每卡一个实例，区别于 TP/PP 横跨两卡；部分 baseline 的最大输入容纳不了某一负载，不做统一倍数比较。均值/P99 只支持该实验条件，不能外推通用生成、任意精度或生产 SLO。书稿采纳输出合同与 KV 生命周期，不采速度倍率；Ch56 的调度只是消费者。

### [Overflow Prevention Enhances Long-Context Recurrent LLMs](https://arxiv.org/abs/2505.07793v1)

§3／Fig.1 用零样本 associative recall 增加事实对，看到固定状态有效回读会饱和；§4.1–4.2 把相同前后提示包裹在各固定块上，先分别 prefill，再按首 token 分布熵或 query 似然（辅以 IDK 过滤）择一状态解码。§5 Tables 1–2 对 LongBench v2 的 <150K tokens 子集有同模型比较，例如 Falcon3-Mamba-Inst-7B 24.0→30.2；Table 2 的全量比较人口不同，不能把两表相减。由于该结果反驳“同模型读全长就能更充分用证据”，在标准对照之外另核 §6 的 IDK、块长与跨块限制：多份 prefill/状态与选择开销仍需支付，单块根本不消费其他块，不证明该数据集允许任意任务只用单块。现有 [MODEL-LONG-CONTEXT Ch22](../../../../books/part-02-model/22-long-context.md#固定预算查询时点与训练信用)已说明独立 segment state、选择开销以及显式历史/hybrid 的回退；这里保留不改训练的受控反例，不写为普适替代。

### [GuidedQuant](https://arxiv.org/abs/2505.07004v1)

§3 Eqs.4–7 从末端损失梯度构造经验 Fisher 的块对角代理，在输出通道内保留权重耦合、舍跨层及跨输出通道项，并按通道分组近似以减小统计成本。§4–5 Tables 1、3 中 Llama-2-7B 同约 2.01 bits 的 LNQ 与 LNQ+GQuant，WikiText2 4096 的 PPL 23.31→8.83；用 SpinQuant W4A4KV4 的另一套 2048 条件为 5.95→5.89，不跨两套预算比较。校准反传、矩阵制备，以及目标分布和格式绑定仍付费；局部目标单调下降不是全网任务损失必降，更不是直接变快。Ch49 [二阶敏感度](../../../../books/part-05-inference-system/49-tensorrt-llm.md#二阶敏感度把-output-gradient-带进量化-artifact)已有从梯度进入离线 artifact 的预算与质量/执行双门，本文作为不同近似下的受控例子保留在报告。

### [Challenging GPU Dominance](https://arxiv.org/abs/2505.06461v1)

§4–6、Fig.4：iPhone 15 Pro／iOS 18.2.1、llama.cpp commit 8648c52，主动冷却、固定 7-token prompt、每条件 5 次，Llama-3.2-1B F16 两 CPU 线程约 17 tok/s，默认 GPU 启用 12.8 tok/s；较大模型和另一些量化配置 GPU 仍占优，7B/8B 的部分精度内存分配失败或 CPU 超时不是零吞吐。不能用有限剖析断言 transfer 或 launch 是唯一胜因，也不从报告的 tok/s 得到首 token、能效或一般的模型尺寸阈值。没有公开条件支撑长上下文、持续热负载或其它硬件可重复同速比。

### [Visual Document Retrieval with Late Interaction](https://arxiv.org/abs/2505.07730v1)

§§2–4 Table 1、Fig.2–3 控制 ViDoRe 训练数据和超参，用 PaliGemma/Qwen2-VL 分别比较 pooled single-vector 与 token–patch MaxSim：相应复现的单向量比各自 late-interaction 分数低约 27.1、25.2 nDCG@5 点。复现实验硬件为 4×A6000、原复现对象报告为 8×MI250X；差异不能全归因于硬件。索引 500→10000 的扩展只对 arXiVQA 与 Health 分别展示不同表现，按页 patch 数、OCR token 数和模型所需向量决定成本；不声称 OCR、单向量或多向量对任意页都必胜。Ch76 已明确细粒度匹配与每页多向量驻留/搬运成本，以及单向量和按 recall 比较的边界，本次增加证据不改正文。

### [Seed1.5-VL Technical Report](https://arxiv.org/abs/2505.07062v1)

[精确 v1 PDF](https://arxiv.org/pdf/2505.07062v1) §2.1／§3.2 Table 4 将原生分辨率的视觉编码器、初始对齐与 VLM 继续训练拆开。只训练 MLP 的 stage 0 用 16B tokens；stage 1 全参、3T、长度 32,768，重点为 OCR、grounding 与图文；stage 2 仍全参、另 240B、提高到 131,072，同时改混合数据、延续优化器状态。§3.2 报告跳过 stage 0 及在 stage 0 同训 encoder 的比较方向，但未给完整配平数字。§6.1.2 Table 6 在 Pass@1、通常 greedy 下列 DocVQA 及 OCRBench，并区分 thinking/non-thinking；§6.4 仍有遮挡/相似物体计数、微小差异与空间关系失误。配置支持职责与训练迁移的实例，综合评测不能单独证明 resolution、课程或 RL 的因果；亦不证 131K 任意回读与服务延迟。

### [The ML.ENERGY Benchmark](https://arxiv.org/abs/2505.06371v1)

[精确 v1](https://arxiv.org/html/2505.06371v1) §2.2–2.4、§3.1–3.3／Fig.2：连续 batching 每个请求起止交错，作者在最大 batch 稳态测 GPU joules per output token，再乘同任务平均输出长度估算每完成请求能量；不是逐请求测量。diffusion 则以整 batch 求平均。§4.1／§4.3 以 AWS A100 40GB、H100 80GB，vLLM/Diffusers 检查不同模型和任务，按聊天 TPOT 或完整图像时延选实际扫描的 Pareto 点。非饱和、多租户、整机能量和尾部时延不能替代为稳态平均；不将开放榜单重新计为首发。[Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md)已有设备/整机、负载/长度、能耗分母、SLO 与 runtime identity 的具体取舍。

### [ScaleMCP](https://arxiv.org/abs/2505.06416v1)

[精确 v1](https://arxiv.org/html/2505.06416v1) §3.1–3.2／Alg.1 用服务器工具列表作为真源，比较 name、description 和 arguments 的 hash，去失效条目并重建新内容；发现是独立工具，可在运行中再查。§4–5／Tables 2–4 在 5,000 个确定性合成金融工具上比较 BM25、向量、TDWA 与 rerank；向量模型、reranker 与合成问题数共同决定检索效果，不能归因为同步路径的贡献。枚举、重建和 rerank 均有费用；没有并发同步、部分列表失败、真实权限或撤回时延证据。Ch83 已明确目录/index refresh、deletion ordering 及动态 discovery 与执行再授权，不增写生产权限承诺。

### [QoS-Efficient Serving of Multiple Mixture-of-Expert LLMs](https://arxiv.org/abs/2505.06481v1)

[精确 v1](https://arxiv.org/html/2505.06481v1) §3／Algs.1–2：同位置高相似 expert 选一个常驻，命中可使用其他模型的选件，未命中从主机拉目标 expert；仅当 requested model 变化时换入非 expert。§4–5／Tables 1–3：单 A100 80GB、Mixtral-8x7B base/instruct、20 输入/25 请求输出 tokens、双 Poisson 到达、五次运行，对单模型和两个 MIG 服务。约 3GB 非专家权重以 2 bytes/parameter 存储，实测换入约 1.2 s（同模型连续请求无此费）；一般并发与 SLO 未证明。5-shot TruthfulQA 在该协议下弱于专用 instruct 模型，说明这是近似质量取舍，不是相同权重共享。强隔离、需求不同或质量回归时仍需专用模型。

### [Ecco](https://arxiv.org/abs/2505.06901v1)

[精确 v1](https://arxiv.org/html/2505.06901v1) §§4–6／Table 1、Figs.11/14：对分组非均匀量化结果做共享 codebook 的变长编码，并行分段和多级解码处理不规则码流。质量在 A100、WikiText-2 2048 与零样本任务用 FP16、W4A16/W4A8KV4 比较；性能来自 A100 校准后只跑 decode 的模拟器（LLaMA-13B 的 batch/长度 sweep，最长 4K），不能拼为实机系统成绩。解码吞吐低于 L2 峰值约一半时收益开始恶化，变长解包延迟会阻塞流水；编码器、元数据、codebook 校准和硬件面积也计费。证据只支持“压缩收益需要足够消费速率”，不能在现有 GPU 上直接启用拟议硬件或外推服务提速。

### [UMoE](https://arxiv.org/abs/2505.07260v1)

[精确 v1](https://arxiv.org/html/2505.07260v1) §3／Figs.1–2 将上下文加权混合放到 value/output 逐位置专家之前，并用共享专家参数配分开的路由。这既不删除 token mixing，也不是任意非线性层与 attention 等价交换。§4.1–4.3／Tables 1–4 以 FineWeb-Edu 通常 50B tokens、Wikitext-103 的不同口径比较 attention-MoE、FFN-MoE 和 dense；固定 active expert 和配平 MAC 是两组条件，前者不是后者。Base 模型所报计算量有额外成本，较大设置缩小差距，但 DeepSpeed Flops Profiler 的 MAC 并非端到端时间。较大模型在 Wikitext-103 有 MoA 略优的切片，同路由负载和结果不证明。现有 Ch21 对共享、重用与调度费用的原理不被推翻，保留该受限结构对照，不把共享写成专家并行或吞吐承诺。

### [S-GRPO](https://arxiv.org/abs/2505.07686v1)

[精确 v1](https://arxiv.org/html/2505.07686v1) §3／Alg.1 先生成一条长 reasoning 路径，再在 8 个采样位置强制改答题分支；正确分支越晚奖励越低。共享 prefix 使组内样本相关，不能沿用独立 rollouts 的方差解释；注入终止提示与追加答题轨迹也付费。§4／Table 1 对 DeepMath-103K 训练及 GSM8K、AIME24、AMC23、MATH-500、GPQA Diamond 的 pass@1 和输出 tokens 做多次平均；与 GRPO 和长度惩罚分开，公开匹配的训练/生成 batch 都是 128×8，算子费用不必相等。多个受测 reasoning checkpoint 的平均结果同时变短和改善正确率，未测固定质量下的 GPU 延迟或所有长推理任务。这是特定训练协议的准确率—长度例，不替代 [TRAIN-GRPO Ch33](../../../../books/part-04-training-system/33-grpo.md)中的一般分组与采样合同。

### [Learning Dynamics in Continual Pre-Training for Large Language Models](https://arxiv.org/abs/2505.07796v1)

[精确 v1](https://arxiv.org/html/2505.07796v1) §§2–3／Eq.4、Figs.2–4 把未发生数据切换时的反事实 PT 曲线与迁移偏差分开，后者用由 LR 累计定义的 forward area 的饱和形式拟合。§4／Figs.5–7、App.D Table 1/Figs.10–12 主要在 nonembedding 106M、594M、1720M 与额外 1B 条件、FineWeb→Knowledge-Pile/Pile-of-Law 的验证 loss 拟合/对其它 LR 计划作有限预测；不同 replay ratio 的额外结果有独立重拟合，不等无数据泛化。未完全退火 checkpoint 的较优点取决于 re-warmup、训练步数和两份数据的距离；它不是观测到的真实隐藏曲线，也没有验证任意领域能力或遗忘率。可用来设置固定预算下的候选数据配比和比较点，不能直接写为统一 CPT 配方。

### [SpecRouter](https://arxiv.org/abs/2505.07680v1)

[精确 v1](https://arxiv.org/html/2505.07680v1) §§3–4 用模型间相似度和实测时延估计形成 draft / intermediate / target 路径；ModelState 的 cache token 和有效掩码让逻辑回滚与物理释放分离，异构 KV 仍独立关联各 model/tokenizer，不能复用不同权重的 KV。§§5–6.1 / Table 2 确实报告多 A100、同 tokenizer 的 Llama-2-7B-chat target 加 TinyLlama-1.1B、llama-68m，batch 1–64 的初步相对速度表，不是纯解析预测；但系统的精度、精确长度/并发和完整 SLO 工作点不足，指标定义列表不是已测结果，也不能将单表倍率拆归链路选择或状态机关。仅保在目标验证与状态隔离不破坏的局部路径，未批准任意抽样、任意硬件、多模型切换原子性或生产 SLO。

### [Generative Pre-trained Autoregressive Diffusion Transformer](https://arxiv.org/abs/2505.07344v1)

[精确 v1](https://arxiv.org/html/2505.07344v1) §4.1／Fig.3 把当前带噪 latent frame 的内部空间注意力与跨帧因果读分开：它可读更早 clean frames，但不能读未来；轻量 OF 取消 clean 帧彼此间的交互，OF2 则保留。作者因此获得不同条件和执行预算，而不是把 AR 的跨帧依赖消掉。§5.1–5.3／Tables 2–3、Fig.5：UCF-101 内 80M 比较中 OF/OF2 的 FVD 216/214 接近，但 OF2 冻结视觉特征的线性分类 probe 明显更好，是删去交互的代价反侧。2.0B H-LONG 在额外可变长度视频上续训，同时改了数据和步数；不能把 FVD 变化归因给算子或外推不限长。保留因果提交、codec/去噪成本与视觉读出三者分账，不声称实际片上缓存恒定或 action-conditioned world model。

### [ReinboT](https://arxiv.org/abs/2505.07395v1)

[精确 v1](https://arxiv.org/html/2505.07395v1) §4.2／Eqs.9–13 用离线轨迹构造密集累计回报，expectile 损失训练 [RTG] 的预测，动作头读取该预测特征，不需在推理时喂真回报或手工初始值。§5.1–5.3／Tables 1–2、Figs.2–3 训练混合 CALVIN ABC 标注轨迹、免标注数据与来自 CALVIN D 的失败采样，测试亦在 D（不是环境完全未见）；在这套配置中，完整回报条件平均完成 2.26 条指令，去掉 RTG 模态是 1.36；过高 expectile（0.99 对 0.9）倾向预测更大回报却退化。这个反例限定回报乐观程度、数据支持和任务标注，不意味着在线动作价值最优；UR5 少样本和 OOD 观察限取放任务，不支持真实工作空间的一般安全或鲁棒性。记录它为现成轨迹内的学习方案，不替代控制器与验收边界。

### [Attention Is Not All You Need: The Importance of Feedforward Networks in Transformer Models](https://arxiv.org/abs/2505.06633v1)

[精确 v1](https://arxiv.org/html/2505.06633v1) §§3–5／Table 1：314M、10 blocks、每个 FFN 3 层线性变换，对 323M、24 blocks、FFN 2 层的基线，Booksum token loss 4.208 vs 4.259；Wikitext-103 的 2.987 vs 3.001 不显著。固定 24 blocks 改 3 层时，要么维度收缩会在两集都退化，要么参数翻倍也在 Wiki 数据退步。单 A100、序列 256、batch 16、每数据/架构单次训练、用 batch 标准误不等跨 seed 可重复统计。“FFN 增深与 block 减少协同”是可能比单调加块有效的局部反例；没有隔离控制所有变量，不能认定任意更深 FFN 会改善长序列、下游能力或实际部署成本。

### [DynamicRAG](https://arxiv.org/abs/2505.07233v1)

[精确 v1](https://arxiv.org/html/2505.07233v1) §3 将顺序与保留项目数合为 reranker 的输出，训练期用生成答案质量与长度信号作终局奖励，选高／低奖励轨迹对来做 DPO；线上先得到重排与保留结果，再调用生成器作答，不在每选一篇文档后调用生成器。§4.4–4.5 的 matched-variant 证据来自同文组件消融：NQ/HotpotQA/ASQA 的移除重排、移除 RL 均降低其表内 EM；没有只冻结顺序或只冻结 k 的独立试验，主对比还用了本文 45 vs 外部 baseline 10 的 Contriever 池，不能宣称净收益单归动态 k。把它保留为评价器与生成器共同定义的联合控制点，不由答案评分倒推每条文档相关，也无生产净时延的证明。

### [On the Robustness of Reward Models for Language Model Alignment](https://arxiv.org/abs/2505.07271v1)

[精确 v1](https://arxiv.org/html/2505.07271v1) §§2.2、4.1–4.2／Eqs.24–25、Figs.2–4：在 BT 目标外惩罚 batch 中所有 chosen/rejected reward 的均值平方，既非逐对归零也非直接 clipping；四个条件分离 prompt 人口与生成器变化。§5.1–5.3 以可知的代理 gold RM 衡量受控 preference accuracy/Kendall's τ，再在无 gold RM 的实际训练变体中，用 Skywork-Preferences-v0.2 合成偏好训练 Llama-3.1-8B 奖励模型，另用 RM-Bench 和 Qwen2.5-1.5B 的 RLOO policy 对照。对“提高 proxy reward 即提高稳健偏好”反证另核 Fig.5 的 policy KL/过优化与真实设置差异；隐藏范数变化与性能关系不识别所有 BT overoptimization 的唯一机制。结论是约束目标可在该数据/模型组合下改善未见人口，不证明奖励等于人类真实效用。

### [AttentionInfluence](https://arxiv.org/abs/2505.07293v1)

[精确 v1 PDF](https://arxiv.org/pdf/2505.07293v1) §§3–5／Fig.1、Table 1：在 1.3B 模型先用 retrieval probe 定位 heads，再以掩蔽相对原始前向的 loss 增量在各语料域内排序，从已强筛的 241B SmolLM 语料选 73.1B，混回全量语料。比较同型 7B、同 1T tokens 和 WSD/annealing 的训练条件，多个推理/阅读切片改善，纯事实切片不一定；不是按 746B 未退火与 1T 直接相减。候选头搜索、原始与干预双前向、mix 的重复权重和完整预训练必须计费；未把损失差校为真实推理难度、数据无偏或普适训练效率。无专门训练 selector 不等零预算。

### [Direct Density Ratio Optimization](https://arxiv.org/abs/2505.07558v1)

[精确 v1](https://arxiv.org/html/2505.07558v1) §§3–4／Assumptions 3.1–3.2、Prop.3.3、Theorem 4.1 估计由正负反馈划分的两个条件分布的密度比，参考分布作为二者的混合约束，在数据生成与支持覆盖、模型可实现/估计误差约束下讨论一致性，而不是假设人类比较具有 BT 形状。理论界针对未加 KL 的目标；实际用 KL 缓解遗忘，另用单调的损失变换减少梯度尖峰，不为加入这些项后的训练无条件转移理论保证。§5／Figs.1–2 对 Pythia 与 LLaMA 的 UltraFeedback，区分真独立二元标签口径与由 pair 丢配对人工转换；KTO 在某一 LC win-rate 比较仍略优，偏好评委为 Llama3-70B-Instruct，非真实人类目标。该条件分支不提供漂移/覆盖不足场景的可靠性保证，也不使有可信配对的数据失去 DPO 的作用。

## 5. 缺口与下一步

本窗没有尚可执行的待办。以下为本窗终态保留项：仅按所列条件定点重开，缺失部分不支持正面证据、Books 或无遗漏断言。
- ZipLLM（[2505.06252v1](https://arxiv.org/abs/2505.06252v1)）：最早公告界与 DOI 上界跨北京时间日期；缺具名日公告或带可换算公开日期的作者原件，不录入候选、Books 或完整覆盖断言。
- CAT Merging（[2505.06977v1](https://arxiv.org/abs/2505.06977v1)）：arXiv 可限定 05-13，有同核心会议原件线索，而 [OpenReview 论坛](https://openreview.net/forum?id=zy7Jw91tdh)只给访问验证；需可直接核时间的旧公开根稿、官方发布记录或作者原件，才能判它是否为本日首次公开。没有同批可单独确认的重要修订。
- Comet（[2505.07239v1](https://arxiv.org/abs/2505.07239v1)）：arXiv 夹界为 05-13；同核心 IEEE DOI 源明确标 [print 05-12](https://api.crossref.org/works/10.1109/SP61157.2025.00182)，与会议首日相同且无 online 字段，首次公开正文的时点仍未知。需议程对应的具名全文公开时间、订正的出版社线上/印刷发布记录或作者带日期的早稿；本文已读的防御性系统证据只留侧录，不能在日期未闭时用于本窗候选。
- MiniMax-Speech（[作者上传 commit](https://huggingface.co/spaces/MiniMaxAI/MiniMax-Speech-Tech-Report/commit/f573c1d1eb2b98a709e6df3a596daeb5a2a867a1)）：作者 05-13 上传并在同日项目页链接报告，当前可下载，缺同日公开访问/历史权限或作者明确发布公告；本次既不视为当天已入选，也不写成无稿。Z.ai／ERNIE／MiniMax 动态目录只按有日期的官方原件或完整当日切片定点重开。
- 腾讯混元（[预定官方源](https://hunyuan.tencent.com/research)）：遵守停止访问，缺当日技术目录/必要原件；仅用户授权恢复或提供已授权导出的切片后重开，不用其它入口替代。

## 6. 复核

复核者：`may14_day_final`（独立日级、写后复核）；`root`（分批准入）。
结论：通过

原 17 项核对独立准入、所涉日期和证据边界；日级抽查发现 7 个具名相关线索，追加 5 个有实质证据的家族，Comet 因公开日期差隔离，KRPO 因无法识别相对等成本平滑的增量而不收。终核 22 项中 18 标准、4 深入；4 项已有覆盖、17 项仅报告、1 项整合。独立核过 Comet、AttentionInfluence、Reward Robustness、动态重排等末批原件；对日源实际入口、机构演示、无验证的控制平面封装等按边界抽查，不把抽查称为全文重跑。修正 DDRO 的理论目标、BSR 的合成偏好及动态重排调用时点，删除不能绑定的汇总倍率。Ch43 写后核过层内最后消费者、跨请求缓存、重算及下次调度前重新估计服务时间，未覆盖调度章的职责。V3、相对链接与空白检验通过。
