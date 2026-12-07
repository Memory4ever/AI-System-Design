# Daily Research — 2025-02-26

**规范：** V3
**窗口：** 2025-02-25 ～ 2025-02-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T16:24:00+08:00

## 1. 结论

最值得区分的是两种「不重做整段 Prefill」：Cache-Craft 修补部分原 token 的 KV，KVLink 则改变模型如何读取独立文档，在另训的连接 token 上保存跨段信息。只把位置旋转到对的地方，不能补回原 token 从未读到的前文。Ch45 保留原选择性重算论证，并补入后一条有条件的复用分支。两份论文的质量协议和延迟/吞吐分母不同，不合并倍率。

同日 DeepEP 初版把 MoE 的大批吞吐与小批响应拆成不同通信路径；BigMac 在模型侧先缩通信载荷，是另一条取舍，不能与 DeepEP 微测相乘。Deep Research 系统卡新增有限的防护对照而非新产品首发；安全结论限于可隔离的防御评价与执行边界。

按 [原始发现记录](../_sources/daily-20250226/DISCOVERY.md) 的 arXiv 分类和主题、机构日期切片及具名补检，本窗处理 35 个独立材料家族：31 个本窗论文、技术披露或工件事件（含 CodeSync 已有家族的新论文证据），3 个重要修订，1 个已关闭的权重公告。其余 34 项完成相应证据审阅；Books 实写 1 项、已有覆盖 6 项、28 项仅报告（含已关闭的版本公告）。关键词或标题命中不等候选数；§5 保留缺口不支持“无遗漏”。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 02-24～26 官网词题补检；[02-25 系统卡](https://openai.com/index/deep-research-system-card/) 对照 [02-02 产品原发/02-25 Plus 更新](https://openai.com/index/introducing-deep-research/) | 已检查 | 只采用系统卡防御证据；访问扩大发布不重计 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Claude 3.7 官方公告](https://www.anthropic.com/news/claude-3-7-sonnet)、[Platform release notes](https://platform.claude.com/docs/en/release-notes/overview) 的 02-24 日期段与本窗定点搜索 | 已检查 | 官方日期 02-24 的同批发放不移入本窗；不把页面零点元数据当实测发布时刻 |
| SRC-GOOGLE-AI | [DeepMind 当期 Publications 页](https://deepmind.google/research/publications/page/3/)、[Google Research Pubs](https://research.google/pubs/) 及官方域模型/系统词题切片；[Gemma 卡目录](https://deepmind.google/models/model-cards/) 有 02-25 更新组 | 受阻 | Gemma 七份精确更新前后版本未恢复；指定暂停家族未查询；其他 Google 切片没有确认的新公告 |
| SRC-META-AI | [Research/FAIR](https://ai.meta.com/research/)、[02-07 FAIR 发布](https://ai.meta.com/blog/machine-intelligence-research-new-models) 及本窗官网限定检索，对照 [Benchmark Detection](https://ai.meta.com/research/publications/detecting-benchmark-detection-through-watermarking/) 02-24 标注 | 受阻 | 当前目录不提供北京 02-25 可复核的完整主题切片；arXiv 命中按逐家族去重 |
| SRC-QWEN | [Blog](https://qwenlm.github.io/blog/) 定点 [QwQ-Max-Preview](https://qwenlm.github.io/blog/qwq-max-preview/) 与官方 RSS 条目 | 已检查 | 本窗确有预览，不足机制准入，非开源发布 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)、[Day 2 官方原发](https://www.linkedin.com/posts/deepseek-ai_opensourceweek-activity-7299978600437424128-NfRJ)及 DeepEP 首提交/公开互动；在 Day 2 停止 | 已检查 | 初版与后续版本分开，Day 3 不在本窗 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 与 [MoonshotAI](https://github.com/MoonshotAI) 定点查 Moonlight 的 arXiv/早期官方事件 | 受阻 | 同核心 02-23 已公开，非本窗；博客历史日期切片未恢复 |
| SRC-TENCENT-HUNYUAN | 整源及关联或不可隔离材料暂停；不请求官网、替代来源或镜像 | 受阻 | 只在用户明确恢复后重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首查，辅以 [发布说明](https://docs.z.ai/release-notes/new-released)、[zai-org](https://github.com/zai-org) 与旧称 GLM/THUDM 目标日期检索 | 受阻 | 当前目录未回溯到该日技术目录，不判零 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)／[论文目录](https://seed.bytedance.com/en/public_papers) 的 2025 分页，论文 60→80，EN Blog 页 20、中文 Blog 页 40，在邻日边界停；详见[原始记录](../_sources/daily-20250226/DISCOVERY.md#机构目录与版本线索) | 已检查 | BFS-Prover 两语言公告归并，X-NeMo 目录著录不证论文首公开，见 §5 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 与 02-24～26 文心/ERNIE 技术词题切片；后出的 4.5 非当窗 | 受阻 | 迁移后官网所见不足回溯当日目录 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 与 [作者最早 MiMo 项目](https://github.com/XiaomiMiMo/MiMo) 查历史起点 2025-04 | 不适用 | 该研究发布入口晚于本窗 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog) Blog、[官方仓](https://github.com/MiniMax-AI)和 [Agent 技术入口](https://agent.minimax.io/docs/techblog) 站点定点，核 [01-15 MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 与 [02-28 Image-01](https://www.minimax.io/news/image-01) | 受阻 | 边界原件可核，不能恢复北京 02-25 有界历史发布目录 |
| SRC-ARXIV | [官方 cs/new 02-25 快照](https://web.archive.org/web/20250226000519id_/https://arxiv.org/list/cs/new) 三段，在 12 类内按题目/同义、少量焦点摘要及明确关联补检；New/Cross 归家族、Replacement 比精确版 | 已检查 | 不宣称全类召回；已知早期未知年份版本与暂停项单列 |
| SRC-DEEPEP | 仅 Day 2 对应 GitHub 初版 README 与 buffer API，不扫普通 PR 或后续版 | 已检查 | 无 |
| SRC-OPENREVIEW | 只定点核可疑早稿：X-NeMo 的 [精确 forum](https://openreview.net/forum?id=ML8FH4s5Ts) / note API；指定对象 FDruZlKWUb 不访问 | 受阻 | 反爬 challenge；精确首次公开字段/早期 PDF 需恢复，见 §5 |
| 表外：[Ai2 olmOCR 原技术公告](https://allenai.org/blog/olmocr) | 由已知次日同家族 arXiv 触发，仅检查 02-25 作者首发与其公开工件指向，不扫 Ai2 周度目录 | 已检查 | 不借当前新版工具补原 README |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepEP: an efficient expert-parallel communication library](https://github.com/deepseek-ai/DeepEP/blob/ebfe47e46fa86a5b41be96c326a92f62ed6721da/README.md) | 2025-02-25 | 训练与 Prefill 的吞吐路径和 Decode 的时延路径可以有不同的 transport、buffer 与完成条件；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用) |
| [Deep Research System Card](https://openai.com/index/deep-research-system-card/) | 2025-02-25 | 外部输入的模型内抗干扰与系统层行为约束分开验收；新增分模态缓解前后对照；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#执行环境与生命周期假设内层可能失陷再检查外围边界) |
| [BFS-Prover V1 公开权重公告](https://seed.bytedance.com/en/blog/seed-research-new-sota-in-formal-mathematical-reasoning-bfs-prover-model-now-open-sourced) | 2025-02-25 | 把已发表的单步证明策略交付为可独立核的版本化模型产物；不重复论文方法或成绩；1 + 1 + 2 = 4 | 已关闭 | 仅报告 |
| [Cache-Craft: Managing Chunk-Caches for Efficient Retrieval-Augmented Generation](https://arxiv.org/html/2502.15734v1) | 2025-02-25 | 相同检索 chunk 并非相同前缀；以位置换算和选择性重算换取跨请求复用；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#object-store-kv-reuse-需要-layerwise-object-identity) |
| [FairKV: Balancing Per-Head KV Cache for Fast Multi-GPU Inference](https://arxiv.org/html/2502.15804v1) | 2025-02-25 | 每头保留数不均匀时，总量相同也可能放大慢 rank；改变 head 放置或有限复制；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Vending-Bench: A Benchmark for Long-Term Coherence of Autonomous Agents](https://arxiv.org/html/2502.15840v1) | 2025-02-25 | 一个长时运行均值不能代替逐次尾部与第一次持续失效；上下文满和失效应分别量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-final-pass-扩展到-trajectorycycle-与-checkpoint-decision) |
| [Optimizing Pre-Training Data Mixtures with Mixtures of Data Expert Models](https://arxiv.org/html/2502.15950v1) | 2025-02-25 | 候选数据配比可用域专家的损失近似辅助搜索，训练目标与下游加权分别选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Compression Barriers for Autoregressive Transformers](https://arxiv.org/html/2502.15955v1) | 2025-02-25 | 在无结构的 attention 流式问题上给出显式最坏空间下界；未知稀疏位置不足以令它消失；3 + 2 + 3 = 8 | 深入完成 | 仅报告 |
| [KVLink: Accelerating Large Language Models via Efficient KV Cache Reuse](https://arxiv.org/html/2502.16002v1) | 2025-02-25 | 用训练出的跨段连接状态作为局部重算之外的替代分支，并将显式位置对齐和因果读出分开；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#object-store-kv-reuse-需要-layerwise-object-identity) |
| [TerEffic: Highly Efficient Ternary LLM Inference on FPGA](https://arxiv.org/html/2502.16473v1) | 2025-02-25 | 三值编码与片上存储容量共同决定算子、板间流水和何时改走 HBM；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CRIUgpu: Transparent Checkpointing of GPU-Accelerated Workloads](https://arxiv.org/html/2502.16631v1) | 2025-02-25 | 把 CPU/GPU 原子生命周期绑定到驱动快照而非 API 截获重放；兼容拓扑是恢复前提；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [CORAL: Learning Consistent Representations across Multi-step Training with Lighter Speculative Drafter](https://arxiv.org/html/2502.16880v1) | 2025-02-25 | 跨步对齐提高 draft 承长，词表的 LM head 分组减少单次 draft 开销，两个指标不能相互代替；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [BigMac: A Communication-Efficient Mixture-of-Experts Model Structure for Fast Training and Inference](https://arxiv.org/html/2502.16927v1) | 2025-02-25 | 把窄投影放到两次 A2A 外侧，低维派发/回收，改变的是模型通信对象而不只是 kernel；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#先改变通信坐标再扩大稀疏容量) |
| [LongSpec: Long-Context Speculative Decoding with Efficient Drafting and Verification](https://arxiv.org/html/2502.17421v1) | 2025-02-25 | 只压 drafter 的额外历史，不缩 target 正式 KV；树掩码只用于候选区；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Rotate, Clip, and Partition: Towards W2A4KV4 Quantization by Integrating Rotation and Learnable Non-uniform Quantizer](https://arxiv.org/html/2502.15779v1) | 2025-02-25 | 极低位不是只缩 bit；旋转后分布、可学分区和消费码本的 kernel 要共设计；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Worse than Zero-shot? A Fact-Checking Dataset for Evaluating the Robustness of RAG Against Misleading Retrievals](https://arxiv.org/html/2502.16101v1) | 2025-02-25 | 用无检索、正常检索与给定证据对照揭示：多塞文档可能弱于无检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Learning Humanoid Locomotion with World Model Reconstruction](https://arxiv.org/html/2502.16230v1) | 2025-02-25 | 从带噪历史估计显式状态给策略，重建监督与策略更新的梯度职责分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Dynamic Parallel Tree Search for Efficient LLM Reasoning](https://arxiv.org/html/2502.16235v1) | 2025-02-25 | 树推理的效率取决于候选分支的 KV 生命周期、切换和动态停止，而不只扩大搜索；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DISC: Dynamic Decomposition Improves LLM Inference Scaling](https://arxiv.org/html/2502.16706v1) | 2025-02-25 | 按难度不均匀拆分 reasoning trace 并重新分配搜索采样，而不固定每步粒度；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Reflective Planning: Vision-Language Models for Multi-Stage Long-Horizon Robotic Manipulation](https://arxiv.org/html/2502.16707v1) | 2025-02-25 | 预测未来和策略反思可改善候选动作选择，但实际观测仍拥有闭环判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [The Role of Sparsity for Length Generalization in Transformers](https://arxiv.org/html/2502.16792v1) | 2025-02-25 | 任务确实只依赖少量历史时，稀疏结构和位置耦合对长度外推有可验证作用；2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [Unsupervised Topic Models are Data Mixers for Pre-training Language Models](https://arxiv.org/html/2502.16802v1) | 2025-02-25 | 同一来源混有不同话题，训练配比可在文档语义主题而非目录标签上改权；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LongAttn: Selecting Long-context Training Data via Token-level Attention](https://arxiv.org/html/2502.16860v1) | 2025-02-25 | 用跨距离强度和分布均匀性的代理选长文本，而不只按文档长度或句级打分；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DBudgetKV: Dynamic Budget in KV Cache Compression for Ensuring Optimal Performance](https://arxiv.org/html/2502.16886v1) | 2025-02-25 | 对当前请求估计继续裁剪的误差，能替代固定 budget；同平均压缩比并不保证每层/每样本安全；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩漂移与驱逐都需要可检验的误差预算) |
| [Logic Haystacks: Probing LLMs Long-Context Logical Reasoning (Without Easily Identifiable Unrelated Padding)](https://arxiv.org/html/2502.17169v1) | 2025-02-25 | 长上下文测试的干扰项须与真证据同形但可证不改变真值；否则容易高估可用有效长度；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Linguistic Generalizability of Test-Time Scaling in Mathematical Reasoning](https://arxiv.org/html/2502.17407v1) | 2025-02-25 | 英语上的 test-time 增算收益不能当跨语言收益；算法和数据要在匹配推理 FLOPs 下比；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [COSMOS: A Hybrid Adaptive Optimizer for Memory-Efficient Training of LLMs](https://arxiv.org/html/2502.17410v1) | 2025-02-25 | 按梯度子空间分配两类更新器，在 full SOAP 与低秩近似间交换状态容量和收敛行为；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Introducing Visual Perception Token into Multimodal Large Language Model](https://arxiv.org/html/2502.17425v1) | 2025-02-25 | 生成 token 可以成为追加视觉读出的控制接口；与回答文本及视觉事实分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CODESYNC: Synchronizing Large Language Models with Dynamic Code Evolution at Scale](https://arxiv.org/html/2502.16645v1) | 2025-02-25 | 已有配对构題之外，第一次披露真实 API 版本的人口、三任务和泛化回归；不重复计早期 artifact；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [KVTuner: Sensitivity-Aware Layer-wise Mixed Precision KV Cache Quantization for Efficient and Nearly Lossless LLM Inference](https://arxiv.org/html/2502.04420v2) | 2025-02-25 | 重要修订：v2 给出实际 layer-wise K/V 配对、搜索预算和不符合优选集的层；不重复评分 | 深入完成 | 仅报告 |
| [“Give Me BF16 or Give Me Death”? Accuracy-Performance Trade-Offs in LLM Quantization](https://arxiv.org/html/2411.02355v2) | 2025-02-25 | 重要修订：新增两条负载曲线约束 W4A16 / W8A8 的部署选型翻转；不重复评分 | 深入完成 | 仅报告 |
| [Scaling Diffusion Language Models via Adaptation from Autoregressive Models](https://arxiv.org/html/2410.17891v2) | 2025-02-25 | 重要修订：新增含自修示例、代码中间填入与继续训练 AR 的额外对照；不重复评分 | 深入完成 | 仅报告 |
| [olmOCR: Efficient PDF text extraction with vision language models](https://allenai.org/blog/olmocr) | 2025-02-25 | PDF 的文本层及空间锚点可辅助训练/推理，但阅读顺序仍须用页面像素与独立读序评价验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Make LLM Inference Affordable to Everyone: Augmenting GPU Memory with NDP-DIMM](https://arxiv.org/html/2502.16963v1) | 2025-02-25 | 在权重不常被共同激活时，冷分支就地计算，而不是反复把冷权重送去 GPU；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [S4S: Solving for a Diffusion Model Solver](https://arxiv.org/html/2502.17423v1) | 2025-02-25 | 在很少的网络求值次数下，训练求解器去匹配多步教师的输出，而不重训去噪模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [DeepEP: an efficient expert-parallel communication library](https://github.com/deepseek-ai/DeepEP/blob/ebfe47e46fa86a5b41be96c326a92f62ed6721da/README.md)

[Day 2 原发](https://www.linkedin.com/posts/deepseek-ai_opensourceweek-activity-7299978600437424128-NfRJ) 与原仓 [#1](https://github.com/deepseek-ai/DeepEP/issues/1) 的 `2025-02-25T02:42:34Z` 锁定公开日，技术核对只用初始提交 `ebfe47e` 的 README/`deep_ep/buffer.py`。Normal 用 NVLink/RDMA 分层转发并可控制 SM 资源；低延迟路径走纯 RDMA，独立 buffer/容量条件，接收 hook 用于重叠，不代表整个通信无计算资源或同步成本。两组作者微测都是 H800 + CX7 400 Gb/s，7168 hidden，FP8 dispatch / BF16 combine，但 normal 用 4096 tokens/batch、top-4 groups/top-8 experts，低延迟用 128 tokens/batch、top-8 experts；不能互拼成同负载速度对照，更不等 TTFT/TPOT 或通用集群性能。初版 `Network Configurations` 对 normal adaptive routing 有明确正确性限制，RoCE 仅理论兼容；未测试或复现。Ch55 已明确相交 collective、各阶段状态和 backend progress 的边界，初版数字仅作报告证据。

### [Deep Research System Card](https://openai.com/index/deep-research-system-card/)

官方 02-25 发布的是系统卡，不是 [02-02 产品首发](https://openai.com/index/introducing-deep-research/) 或 02-25 Plus 覆盖扩展。只采用卡 §3.2、§3.3.1 Table 2 与结尾的可隔离防御判断：对照按纯文本/含视觉输入分开，若干缓解后观测显著降低但仍有非零结果；测试前后样本数不完全一致，不是给每种缓解机制单独消融。设计把模型防护与外部执行的最小权限分开，因此模型输出即使偏离也不应扩大可达权限。仅为厂商评测及已披露系统边界，不能推生产零风险或跨系统通用通过率。不采攻防样例、能力操演或无关类别。Ch72 已沿同一执行授权和外围约束论证。

### [BFS-Prover V1 公开权重公告](https://seed.bytedance.com/en/blog/seed-research-new-sota-in-formal-mathematical-reasoning-bfs-prover-model-now-open-sourced)

官方中英博客同于 02-25 指向同一公开 artifact 和 [已收论文 2502.03438](https://arxiv.org/abs/2502.03438v1)。发布所指 [作者 HF 原地址](https://huggingface.co/bytedance-research/BFS-Prover) 现在归并到 BFS-Prover-V1-7B；精确提交 `8c713e129d05643507aed4948635f81f5dc2d746` 可查模型卡、配置和分片。仓库创建/上传发生在北京 02-24，不等于当时已公开。这里只把官方 02-25 的明确开源声明作为事件，不断言具体首次下载时刻，也不把参数公开等同开放完整训练/求证环境。本窗未下载大权重、未跑证明；[日报 02-07](../07/README.md#3-候选与判断) 已载论文机制。

### [Cache-Craft: Managing Chunk-Caches for Efficient Retrieval-Augmented Generation](https://arxiv.org/html/2502.15734v1)

v1 §2.4、§3.1–3.5、§5.1–5.4、§6：旧 chunk 的位置相位与旧前缀造成的逐层上下文依赖是两份问题；按原 chunk 对外因果依赖和旧前缀匹配挑选版本/修补比例，给一部分原 token 在当前上下文重算，其他 row 仍是近似。§5.3 的 Sys-X 连续 batching 用 LLaMA-3 8B/70B，A100 80 GB，TP1/4；30% token 重算取得作者口径平均约 90% 的基线 ROUGE，且高负载约 1.6× 的 throughput，不能写质量等价、普遍胜 exact prefix 或生产尾 SLO。层级取回、调度、评测语料可重用度与代价必须另外核。Ch45 的原段已承载因果缺失、局部重算、版本和 fallback，无新增书稿。

### [FairKV: Balancing Per-Head KV Cache for Fast Multi-GPU Inference](https://arxiv.org/html/2502.15804v1)

v1 §3–5、Tables 1–2、§7：沿用已有 per-head eviction；先按统计保留成本做非均分放置，再以受限的 head 副本进一步打散重头。四张 A100-80GB、LongBench v1 和 AdaKV；报告的 1.66× 是作者选的 TP 比较，不是任意 kernel/构型的可继承倍率。复制增加常驻状态和归并通信；静态估计可能被请求分布/保留预算改变，需目标 GQA 布局和负载回归。Ch45 已区分 TP 与 KV compression 和 head-aware access；这份布局优化保留为给定压缩器与模型的对照。

### [Vending-Bench: A Benchmark for Long-Term Coherence of Autonomous Agents](https://arxiv.org/html/2502.15840v1)

v1 §2.4–2.5、§3.1/§3.6、Tables 1/9：单一模拟运营任务按运行轨迹计算状态维持及持续停滞；重复运行差异大，停滞时点和首次用尽上下文无明确关系，但这不是排除内存/检索问题的因果实验。人类 baseline 不是可和所有模型等量统计的总体；不采用能力榜、行动建议或原实验中的操作细节。作者 Publications 页面 02-16 条目实际直连同一 arXiv 记录，未提供另一公开早稿；本日原始公告与 DOI 登记证明的是首次可证的 arXiv 正文，若恢复确有更早公开正文，仅矫正本家族。Ch66 已区别末端成功、轨迹与检查点。

### [Optimizing Pre-Training Data Mixtures with Mixtures of Data Expert Models](https://arxiv.org/html/2502.15950v1)

v1 §3.1–3.3、§4.3–4.6、Tables 1–4、§6：为各域训练专家，以混合预测器的目标损失作为回归特征，另用少量真实配比训练结果校准，不是把网络参数合并到最终模型。SlimPajama、70M–1B decoder-only 和特定 end-task 组合；作者比较只输入配比比例的回归、DoReMi/DoGE 及规模外差异。损失与任务准确率并非恒对应，专家、少量配比训练与代理选择成本仍在；不能给任意语料或尺度提供无需重测的混合比例。

### [Compression Barriers for Autoregressive Transformers](https://arxiv.org/html/2502.15955v1)

v1 Theorems 1/8、Corollaries 9/16、§4–5：对逐步获得 q/k/v、要求高常概率达到所定义逐坐标乘性近似的 attention 流，在 `d=Ω(log n)` 给出 `Ω(nd)` bits；低维另有 `Ω(d·e^d)` 分支。在相关项位置未知的非结构稀疏情况下，单知许多点积分数很小仍不能一般消除最坏界；显式窗口结构与对模型/数据加假设不是同一个问题。§5 时间界只对预定访问的 non-adaptive 算法；不以其证明 KV 量化、近似生成 quality gate、已训练模型的平均或固定 SLO 行为。Ch45 另有 rate-distortion 约束但对象不同，本条保留为定理边界，不将两个下界互证。

### [KVLink: Accelerating Large Language Models via Efficient KV Cache Reuse](https://arxiv.org/html/2502.16002v1)

v1 §2.2–2.4、§3.1–3.5、Tables 1–2、Fig. 4、§6：独立文档局部 attention 仍用 RoPE，持久化的是施加旋转前的 K，在线按新的绝对位置旋转；每段尾少量 link tokens 读取当前段及先前段，再供后续 query 读，原文档 token 不重算，所以其逐层因果历史没有恢复。混合微调共同训练模型与连接状态，不能装入旧 checkpoint 便假定精确。作者用 Llama-3.2-1B/3B、0/1/5 link，对比自复现且补了位置重编码的 PromptCache、CacheBlend 和完整编码；Fig. 4 的 TTFT 仅为 10 文档、总计 1k–5k tokens、CPU 预存 KV 的限定测试，不能与 Cache-Craft 的吞吐混算。已回读 Ch45 实际写入：在原因果 repair 和 VLCache 之间落两段，仅补独立连接读出、不能恢复旧 K/V、版本/代价与 fallback。执行写入以外的本日报作者已按 v1 §2.2–2.4 / 实际段落完成 POST。

### [TerEffic: Highly Efficient Ternary LLM Inference on FPGA](https://arxiv.org/html/2502.16473v1)

v1 §III–V、Tables IV/V：5 个 trit 打进 8-bit 存储字，解码配合 ternary 加减与阵列/存储布置；U280 上 370M/双板片上版本与 1.3B/2.7B HBM 辅助不应用同一倍率。片上多 batch 吞吐不含板间通信成本，HBM 功耗含估计，7B 另为估算；基线是规定 batch 的 Jetson/A100 或较简 FPGA 实现，不是相同模型质量下通用加速比。记录硬件/码本联合条件，不以模型大小扩展或纸面功效批准采用。

### [CRIUgpu: Transparent Checkpointing of GPU-Accelerated Workloads](https://arxiv.org/html/2502.16631v1)

v1 §Background、§Transparent GPU Checkpointing、§Multi-GPU Checkpoints、§Evaluation/Discussion、Tables 1–5：CRIU 协调 CPU 进程冻结，GPU plugin 与驱动建立设备状态的 save/restore，不再在正常执行上记 API 调用。作者测本机多 GPU 等配置，LLM 及 ROCm 微负载的证据分开；恢复仍要求设备类型、数量、VRAM 可见性和连接兼容，I/O 持久化成本不随平时零截获消失。不同 H100/A100 主机配置不可直接归因给 GPU 带宽，同节点结果也不是跨节点或通用容错保证。与 Ch35 应用持久 checkpoint 是不同操作域，此处保留版本级系统快照对照，不推替代训练 checkpoint。

### [CORAL: Learning Consistent Representations across Multi-step Training with Lighter Speculative Drafter](https://arxiv.org/html/2502.16880v1)

v1 §3.1/3.3、§4、Tables 1–4、Limitations。CSRA 在多步梯度/输入分布不一致时约束 draft 表示；大词表的小模型分组选取 head 子集，把猜测开销压到另一条路径。Table 2 对 Llama2-Chat、Llama3-Instruct、Qwen2.5-Instruct，7B/14B 单张 A6000 48G、batch 1，70B 为四张，temperatures 0/1；不是每个模型都用 router。扩大分组可能损害候选质量，跨步训练和目标校验仍占资源；只采用接受长度和速度分账。

### [BigMac: A Communication-Efficient Mixture-of-Experts Model Structure for Fast Training and Inference](https://arxiv.org/html/2502.16927v1)

v1 §DCCA、§Expert Design、Tables 3–7/9、§Training and Inference Speedups：与先传 full width 再降维的 CDAC 比，DCCA 在入口先降维、低维 dispatch+combine，出口再上投影，并重设小专家；不能作为旧检查点无损通信补丁。质量有限对照涉及 GPT3-Medium/XL、等 token 与等时间两种协议，Megatron/Tutel/DeepSpeed-Inference 分别看；新增投影、表示瓶颈、expert placement 与训练必须计费。Ch21 已明确通信坐标和 payload 取舍，报告不把该稿与 DeepEP 作者结果相乘。

### [LongSpec: Long-Context Speculative Decoding with Efficient Drafting and Verification](https://arxiv.org/html/2502.17421v1)

v1 §3.1–3.3、§4.1–4.5、Tables 1–2、Appendix A：draft self-attention 固定局部窗口，cross-attention 仍读 target 已有 KV；用位置训练弥补短训练到长推理的分布缺口。Verify 把已提交线性前缀交给快速实现、把候选树留给显式 mask，再合并 attention；不减 target 的完整历史开销或更改 target commit authority。Table 1 对 Vanilla HF 的倍率不是对 Vanilla FA 的相同倍率；RepoBench-P、Multi-News、规定温度和长推理对照并非多租户吞吐保证。

### [Rotate, Clip, and Partition: Towards W2A4KV4 Quantization by Integrating Rotation and Learnable Non-uniform Quantizer](https://arxiv.org/html/2502.15779v1)

v1 §3–5、Tables 1–2/5 及 Limitations：旋转改善 outlier 之后，INT2 权重用可学非均匀切点并做量化感知训练；另有 W2A4 LUT/GEMV 路径，不等任意 GPU 的既有 kernel 可直接执行。LLaMA-1/2/3 等特定模型及 WikiText2/任务结果同时受训练数据、weight/activation/KV 配置影响；质量、显存压缩比与作者 GEMV 不能替代相同请求的 end-to-end 度量。

### [Worse than Zero-shot? A Fact-Checking Dataset for Evaluating the Robustness of RAG Against Misleading Retrievals](https://arxiv.org/html/2502.16101v1)

v1 §2.4、§3 和 §4.1–4.2：在 RAGuard 事实核查任务拆开无文档、真实检索和 oracle 证据种类。闭/开源模型测试里，用误导/冲突证据可比无上下文退步；oracle 人工控制的证据不等真实召回，且此数据有预训练熟悉度等解释，不能写所有 RAG 不如直答。部署时分别考察检索覆盖、冲突和生成归因，而不把增加 k 当可免费发布的默认。只是任务受限反例，不做 Books 重复。

### [Learning Humanoid Locomotion with World Model Reconstruction](https://arxiv.org/html/2502.16230v1)

v1 §IV-A/IV-E.2、§V-A–C、§VII：估计器以有标签的状态重建为目标，策略只消费该估计，joint training 仍挡住策略梯度回流估计器。作者在指定 humanoid 的模拟对照与现实测试给有限可行性；估计精度和闭环效果是不同指标，现实中并非每项隐状态可当真值，不可外推到通用控制安全、地点或平台。这里的 world reconstruction 是当前状态估计，不是 action-conditioned future simulator。

### [Dynamic Parallel Tree Search for Efficient LLM Reasoning](https://arxiv.org/html/2502.16235v1)

v1 §§3–4、§5.1–5.4、Tables 1–3：并行推进多条路径并把树中的缓存映射到批处理，搜索/转移策略可提前关闭低优先边，缓解高频切换和冗余展开。Qwen2.5/Llama3 的 GSM8K/Math500 和已有 ToT/MCTS 设置限定作者的速度与准确度对照；缓存越大、分支越宽、评估器越贵时仍受硬件与任务约束，不能把局部搜索速度视作 end-to-end Agent 效率。

### [DISC: Dynamic Decomposition Improves LLM Inference Scaling](https://arxiv.org/html/2502.16706v1)

v1 §2.4、§3.1/3.3、§4.1–4.7：逐步对候选区段判断优先级，再细分/补采样，区别于 token、句或整解固定搜索。作者在 APPS、MATH500、LiveCodeBench 和不同基础模型/温度的对照只支持在其搜索、评估和预算下部分情形更值；分解调用、验证和额外 token 成本都需要计入，不因更细就保证正确或同墙钟下总优。

### [Reflective Planning: Vision-Language Models for Multi-Stage Long-Horizon Robotic Manipulation](https://arxiv.org/html/2502.16707v1)

v1 §§3–4、§6、Tables 1–2、§7：预训练 VLM 提出候选，生成式动力学预想结果，再由反思路径修改选择，区分交互后训练与测试时预测。作者对照若干商业 VLM、无反思变体和自实现 MCTS，记录指定任务的成功率和单步时间；评测人口和 seed 不同处不能配对归因。想象状态并非真实可靠证据，额外预测/读出延迟和模型误差决定是否适用；不采用实施操作或通用物理保证。

### [The Role of Sparsity for Length Generalization in Transformers](https://arxiv.org/html/2502.16792v1)

v1 §3.1–3.2、§4/§4.1、§5.1–5.3、Table 1：在 k-sparse planted correlation 分布和 sparse group attention 的条件下证明范围内外推，另检查预测位置耦合；相关集结构是任务假设，不是看到平均注意力稀疏就等价。合成 GPT-NeoX 与 C4 短上下文 OLMo 的比较观测只支持其合成任务及短长度自然语言实验；实际端到端、稠密依赖和位置索引错误时均要重新确认。不能拿此特定结构上界反驳同日报任意流式 attention 下界。

### [Unsupervised Topic Models are Data Mixers for Pre-training Language Models](https://arxiv.org/html/2502.16802v1)

v1 §3.1–3.2、§4.1–4.5、Tables 1–2：多阶段聚类再生成主题标签，在配比对照中调整已标主题的采样率。继续预训练与从头预训练是两组口径，随机配比/已有 mixing 对比受语料、词表和固定预算所限。主题边界/聚类失败与构造额外成本会影响结论；不把作者若干主题的收益当普遍因果排序，也不重现专域科学应用。

### [LongAttn: Selecting Long-context Training Data via Token-level Attention](https://arxiv.org/html/2502.16860v1)

v1 §3.2、§4.1–4.4、§5、Tables 1–2：第一层 LLaMA-3.1 对 32k 切片按跨长距离 attention 分数筛书、论文和代码；对比随机/ProLong 的等量或不同量继续预训练，分别看复合 NIAH、LongBench 等。此分数并非已验证因果依赖，评测也不能代替任意异构输入的长距离质量；离线打分计算、切段与评分模型 revision 必须计费。

### [DBudgetKV: Dynamic Budget in KV Cache Compression for Ensuring Optimal Performance](https://arxiv.org/html/2502.16886v1)

v1 §§3–4、Tables 1/3–5：按 attention 排序并计算遮去所选列后的范数变化，变化超过阈值则停；看多模型和任务对照而不只引用题名的 Optimal。Table 5 即提供未冻结敏感早层时，即使总预算高仍输出失效的两例。注意力范数只作代理，非质量证明；保留敏感层、重新校准或回退 full cache 才有接受条件。作者效率实验在单独子集，不能从内存节省推服务加速。Ch45 已用有偏估计、逐层校准和可回退设计承载此边界。

### [Logic Haystacks: Probing LLMs Long-Context Logical Reasoning (Without Easily Identifiable Unrelated Padding)](https://arxiv.org/html/2502.17169v1)

v1 §§2.1–2.5、§4：合成同质一阶逻辑文本，通过可满足合并及反事实核查让干扰项不决定答案，考查矛盾证据定位而非单 needle。观察到证据检索随句条数显著衰退；这是受限文体/合成问题的定位行为，不是实际文本的统一窗口上限。评价要对模型所需证据、排除条件和检测误差分别计账。

### [Linguistic Generalizability of Test-Time Scaling in Mathematical Reasoning](https://arxiv.org/html/2502.17407v1)

v1 §§2–5、Table 3、后续结果：以多语竞赛数学对照 outcome/process reward 和 budget forcing，将候选、验证器等计入 FLOPs。Qwen2.5-Math-1.5B 与训练出的 MR1-1.5B 受各自权重、翻译和评测分布制约；论文的英语与其他语言差异不证明思考方法一般无效，匹配 FLOPs 也不等价于同硬件墙钟、完整价格或同质量。

### [COSMOS: A Hybrid Adaptive Optimizer for Memory-Efficient Training of LLMs](https://arxiv.org/html/2502.17410v1)

v1 §3、§4.1–4.3、Tables 1–3：主梯度特征子空间用 SOAP，补空间用 MUON；分开高阶统计、投影与剩余更新，不等仅把优化器状态转低位。C4 的 130M/350M/1B 与其学习率/步数的验证 perplexity，对照并非所有预算或规模；额外基变换、求解和分布式通信未由 state bytes 覆盖。

### [Introducing Visual Perception Token into Multimodal Large Language Model](https://arxiv.org/html/2502.17425v1)

v1 §§3.1–3.2、§4、§5、Tables 1–3：Region Selection 选择区域，Re-Encoding token 的 hidden state 控制新增视觉表示投影。Qwen2-VL-2B 全参、7B LoRA，分别对比原模型/新编码器并用其数据划分与 GPT-4o 评价；更多视觉读取、一次重编码及新增训练均付成本。控制 token 只申请/触发重复感知，不证明选中区域正确、视觉证据充足，不能泛化为任意视觉路径的机制保证。

### [CODESYNC: Synchronizing Large Language Models with Dynamic Code Evolution at Scale](https://arxiv.org/html/2502.16645v1)

v1 §2.4、§3.1–3.3、Table 4、App. B/D：论文把 6 个 Python 库的 220 个 API 变更组成补全、纠错与选项三种测量；用独立 HumanEval 问通用技能是否保留，同时有更新后选项格式/指令遵循反退。原 [02-24 日报](../24/README.md#3-候选与判断) 所查的是北京 02-23 的构题工件和未完 evaluator，不重复；本窗采用真实快照上的任务与结果边界，不声称两端实际运行所有候选代码或已实现生产持续学习。

### [KVTuner: Sensitivity-Aware Layer-wise Mixed Precision KV Cache Quantization for Efficient and Nearly Lossless LLM Inference](https://arxiv.org/html/2502.04420v2)

与 [v1](https://arxiv.org/html/2502.04420v1) 对照，只复审 v2 的 §6.1 和新 App. A.3–A.4 Tables 9–10。新增披露把不同模型/量化模式的实际选对及例外交付出来；例如 Qwen2.5-7B 的 KIVI 模式在常用搜索预算下结果异常，作者延长搜索，不支持收敛成本既定或参数可跨模型照搬。不能把旧 L40 测试当新吞吐，也不读公告后 v3；本次版本价值在可复核与 search 条件，不改书稿的分层校准原则。

### [“Give Me BF16 or Give Me Death”? Accuracy-Performance Trade-Offs in LLM Quantization](https://arxiv.org/html/2411.02355v2)

与 [v1](https://arxiv.org/html/2411.02355v1) 的原同步/异步分类相比，本窗 v2 §5.1–5.2 新 Fig. 2/3 给出文档字符串生成和代码修复的延迟—吞吐曲线：低负载/严格延迟与高吞吐区可偏向不同精度组合。仅保 Llama-3.1、作者 vLLM/硬件及负载口径下的翻转，不由少位、孤立的 benchmark 分数或同系列的其他底座推普适交叉点；不是首次公布整套 benchmark。

### [Scaling Diffusion Language Models via Adaptation from Autoregressive Models](https://arxiv.org/html/2410.17891v2)

与 [v1](https://arxiv.org/html/2410.17891v1) 比，本窗 v2 App. C.3/C.4、Tables 6–8 和正文 §4 对照扩展了 AR 转扩散分支的比较：逐步修正的案例只说明能力存在，真实 infill 仍须与可用左右上下文已对齐的设置比；CD4/代码填入对照不推出普通 open-ended AR 能力全面超越。AR 继续预训练是控制之一，不是所有预算和数据均等；不改写 v1 已有训练目标/性能报告。

### [olmOCR: Efficient PDF text extraction with vision language models](https://allenai.org/blog/olmocr)

Ai2 02-25 首发的 `Building olmOCR`、Figs 1–2 和 release 清单：文档锚把 PDF 内可用文本和页面位置信息与 raster image 结合，先做监督标注，再用 Qwen2-VL-7B-Instruct 微调并交付推理组件。锚辅助辨认图文布局，不等完整嵌入文本、可验证语义或安全过滤；扫描件和带文本层页面条件不同。厂商比较是抽样 PDF 的人工 pairwise preference，不等逐字符/读序 gold 或所有文档质量；不采用价格与速度推算。公告已给出核心机制和产物，后一天同核心 arXiv 不是全球首公开，后续不同版本另核。

### [Make LLM Inference Affordable to Everyone: Augmenting GPU Memory with NDP-DIMM](https://arxiv.org/html/2502.16963v1)

v1 §§III–IV、§V-A–F、Figs. 9–12：热神经元留 GPU，冷神经元在近存 DIMM，预测和重分配限制运行时负载偏斜。以 4090 的 kernel 测量配合 NDP 模拟，不是完整实机；OPT 有原生 ReLU，所用 LLaMA2/Falcon 是替换激活的稀疏变体，128 输入/输出、batch 1–16 与对照系统限制不可移除。只保激活结构、通信字节与负载分配的联合边界，拒绝把数字当原版密集模型或商品硬件性能。

### [S4S: Solving for a Diffusion Model Solver](https://arxiv.org/html/2502.17423v1)

v1 §§3.1–3.3、§4.1/4.2、Tables 2–3/5/7：固定扩散网络，先学短步数 solver 的系数，Alt 交替选离散时间节点；比较不是只把教师推理设成更少步。像素/潜空间作者的同 NFE FID 比较依赖 sampler 与预训练模型，更高阶有反退。教师生成、优化/迁移与运行实现各付成本；少 NFE 并非同 wall-clock、质量无损或对任意任务的默认。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于候选、正面证据、Books 或无遗漏断言；仅在对应原件或授权变化后定点重开。

- 安全证据边界：`2502.17424v1` 的题摘提供分布外回归的信号，但本次未核到可单独采用、且不用引入不安全操作材料的对照证据。复核将此项移出候选和 Books 处置，不把题摘当成已深入审阅；仅在有可隔离的防御评估及其评价条件时定点重开。
- 外部保留（非本窗正面证据、不进 Books）：[Gemma models/cards 的 02-25 组](https://deepmind.google/models/model-cards/)仅给七份旧模型卡共同更新时间，现模型卡为后形态，缺同日与上一公开版或厂方 changelog。只在取得前后精确版或可核更新差异时，重开 Google 行的对应卡，不把更新时间当实质修订。
- 外部保留：[X-NeMo](https://seed.bytedance.com/en/public_papers/x-nemo-expressive-neural-motion-reenactment-via-disentangled-latent-attention) 目录本窗著录，但可能为早期 ICLR 版；[OpenReview 根稿](https://openreview.net/forum?id=ML8FH4s5Ts) / [note](https://api2.openreview.net/notes?id=ML8FH4s5Ts) 遇到 challenge，后出的 [arXiv:2507.23143](https://arxiv.org/abs/2507.23143) 不决定首次日期。缺 02-25 前后的公开根稿/odate 或具明确日期与同核心段落的作者项目首发。只据精确原件重开 Seed/OpenReview 两行这一家族。
- 外部保留：Meta FAIR、Kimi、智谱、百度文心和 MiniMax 只按 §2 / [链接与查到的边界](../_sources/daily-20250226/DISCOVERY.md#机构目录与版本线索) 结案；相关现站未提供当窗可复查时序切片，不能声称零发布。可接受该机构有时间字段的官方目录/Feed、目标日官方档案快照，或具名、可独立确证本窗的原始报告/发布。将来仅补相应的日期与主题切片。
- 用户暂停：[腾讯混元来源定义](../../../../docs/RESEARCH_SOURCES.md#每日检查)整源及实际关联、不可隔离条目，另单一家族 Google/OpenReview `FDruZlKWUb`。不打开、不恢复、不搜索镜像，不扩至其他 Google 研究；只有用户明确解除相应暂停再重开该条。
- 窗外不阻塞：Day 3 是另一日报的 DeepGEMM；Claude 3.7 官方日期 02-24，Moonlight 首报告北京 02-23。本窗没有调换日期；如发现有明确早期正文的 Vending-Bench 或新版本的其他原件，只重开该家族的日期/版本证据。

## 6. 复核

复核者：主会话（非本日报作者）；Ch45 由日报作者（非写入者）独立对读。

结论：通过

检查 14 个日源、真实触发及当窗公告的主题停止位置，逐批复核 35 个家族的日期、精确版本、证据与处置；抽查通用设备、场景应用、安全信号和未新增实质的修订。核实 Vending-Bench 的作者目录不是另一份早稿、olmOCR 原技术公告与后续同核心 arXiv、CodeSync 先有工件后有论文的差别。将只有摘要级且无法独立采用的安全信号隔离；回读 Ch45 确认只有 KVLink 新增书稿且不冒充精确复用。V3 校验通过，§5 不承担证据或来源齐全断言。
