# Daily Research — 2025-02-25

**规范：** V3
**窗口：** 2025-02-24 ～ 2025-02-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T16:22:38+08:00

## 1. 结论

本窗两个机构发布说明了两种不同的推理控制：Claude 3.7 将思考预算暴露为请求接口；FlashMLA 初版从序列长度和页表生成变长批次的算子工作划分。前者不是端到端延迟保证，后者不是服务吞吐保证。论文侧，Books 补了三个能改变设计选择的差异：启动拓扑与稳态拓扑的切换、把输出尺度从投影方向中拆开，以及单步生成蒸馏的分布覆盖与方差取舍。

已完成 35 个候选家族的证据审阅：2 个机构发布、28 篇 arXiv New 论文、5 个重要修订。Books 已整合 3 项、已有覆盖 2 项、仅报告 30 项。arXiv 榜单总量不等于初筛数；历史目录和授权限制不支持“无遗漏”。

## 2. 来源覆盖

查询、停点、版本对照及代表性排除见 [当日原始记录](../_sources/daily-20250225/DISCOVERY.md)。本次不扫 Weekly。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/news/research/) 与 [官方 RSS](https://openai.com/news/rss.xml)；按模型、训练和系统报告定点看两侧：安全公告 02-21，Deep research System Card 02-25 10:00 GMT。 | 已检查 | 未见切片内 02-24 技术原件；System Card 归次日报。 |
| SRC-ANTHROPIC | [同期 Research 快照](https://web.archive.org/web/20250224205347id_/https://www.anthropic.com/research) 的列表到 02-24 extended thinking 与前一项 02-20 UTC；查发布正文、同日技术说明与 system card。 | 已检查 | 可核同一发布家族；快照只证目录内可见切片。 |
| SRC-GOOGLE-AI | [DeepMind Blog 第 8 页](https://deepmind.google/blog/page/8/) 2025 年 2 月分组、[Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 与 [Google Research Publications](https://research.google/pubs/) 按日期及架构、训练、多模态定点。 | 受阻 | 未恢复 Google Research 当日连续目录；独立合著稿在 arXiv 核，指定暂停单项未访问。 |
| SRC-META-AI | [FAIR 当期快照](https://web.archive.org/web/20250224113901id_/https://ai.meta.com/research/) 是可读的精选研究页；[官方 Blog 第 6 页](https://ai.meta.com/blog/?page=6) 近窗 02-19 与 02-28，按模型、架构、训练及多模态筛。 | 受阻 | 精选集和 Blog 都非逐日研究目录；合著论文另由 arXiv 核。 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 与 [QwQ-Max-Preview](https://qwenlm.github.io/blog/qwq-max-preview/)；RSS 时间为北京 02-25 02:00:04。 | 已检查 | 窗外，不用站点日期标签或提交时间改写北京公开日。 |
| SRC-DEEPSEEK | [官网 News](https://www.deepseek.com/en/news/) 及 [开源周官方索引](https://github.com/deepseek-ai/open-infra-index#202502-open-source-week)，核 Day 1 初树和同日外部 issue。 | 已检查 | 后续 Day 2–5 不入窗；现行 News 不代表全部历史工作。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 从 03-03 Muon 至 02-19 MoBA；[Moonlight PR #5](https://github.com/MoonshotAI/Moonlight/pull/5) 合并于北京时间 02-24 13:26:10，核前后 PDF。 | 已检查 | 保留通信量口径纠错，不重收旧算法或后续公告。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整个来源及相关或不可隔离材料；未访问、搜索或镜像。 | 受阻 | 用户恢复授权后另核；不参与覆盖结论。 |
| SRC-ZAI | [中文 Research](https://www.zhipuai.cn/zh/research) 首屏最早 2025-12-09；[发布说明](https://docs.z.ai/release-notes/new-released) 定点。 | 受阻 | 当前目录未到 2025-02-24，不能据首页报无命中。 |
| SRC-BYTEDANCE-SEED | [目录接口](../_sources/daily-20250225/DISCOVERY.md#机构与触发入口)：论文 type 1 p60/p80 在北京 02-25、02-17 间跨窗；Blog type 2 p20 在 02-25、02-12 间跨窗。 | 已检查 | 目录未标 02-24 条目；SDD 合著稿另由 arXiv 核，不把目录项当首公开日期。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 和 [现行 Research](https://ernie.baidu.com/zh/research/) 按架构、模型与训练定点，Q1 官方披露的 ERNIE 4.5/X1 在 03 月。 | 受阻 | 未恢复 02-24 技术目录。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 与 [早期官方工件](https://github.com/XiaomiMiMo/MiMo)，仓实体创建 04-26。 | 不适用 | 窗口早于该公开来源，不外推小米全部研发。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog) 近窗查；[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 01-15，[Image-01](https://www.minimax.io/news/image-01) 02-28。 | 受阻 | 两个公告可定界，现存目录未覆盖本窗。 |
| SRC-ARXIV | [官方 cs/new 快照](https://web.archive.org/web/20250225000238id_/https://arxiv.org/list/cs/new) 页标 Monday, 24 February 2025，单页末 752；按 12 类主题查 New/Cross/Replacement，宽榜仅查漏。 | 已检查 | 仅相对所查主题与可恢复材料；早稿、撤回、重要版本见原始记录。 |
| SRC-OPENREVIEW | 只循 NIB、Probe Pruning 两条线索核先前公开、正式稿及时间字段；指定暂停项不访问，不扫会议全站。 | 受阻 | NIB 已确认更早公开；Probe Pruning 的旧作者实现与正式稿能核同核心，缺可界定先公开日的早稿记录。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Claude 3.7 Sonnet and Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet) | 2025-02-24 | 同一模型按请求选择普通回答或扩展思考，思考 token 上限进入推理接口和用量计费。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：发布时的具体接口与评价。 |
| [FlashMLA: Efficient MLA decoding kernel](https://github.com/deepseek-ai/FlashMLA/blob/414a2f3eedeb5ad3c4a6e89d8641e059519cacc9/README.md) | 2025-02-24 | 变长 batch 的 MLA decode 将 paged cache、长度元数据与 split-KV tile 划分绑定。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：初版硬件与 ABI 的可核样本。 |
| [From 16-Bit to 1-Bit: Visual KV Cache Quantization for Memory-Efficient Multimodal Large Language Models](https://arxiv.org/html/2502.14882v1) | 2025-02-24 | 视觉 token 不做淘汰，按组和分位策略压各视觉 KV 条目。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉 caption 的局部压缩点。 |
| [The Multi-Faceted Monosemanticity in Multimodal Representations](https://arxiv.org/html/2502.14888v1) | 2025-02-24 | 用配对激活占比和随机对照区分共同嵌入中单模态与共享特征。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：CLIP 家族诊断的有限结果。 |
| [PathRAG: Pruning Graph-based Retrieval Augmented Generation with Relational Paths](https://arxiv.org/html/2502.14902v1) | 2025-02-24 | 用流量剪枝后的关系路径替代平铺检索实体，让序列化保留关系。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有图索引上的路径检索证据。 |
| [KOALA: Knowledge Conflict Augmentations for Robustness in Vision Language Models](https://arxiv.org/html/2502.14908v1) | 2025-02-24 | 将多模态冲突拆成图像证据、模型先验与多源冲突，检验微调收益是否同类迁移。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：VQA 改图的失败切片。 |
| [Lost in Space: Optimizing Tokens for Grammar-Constrained Decoding](https://arxiv.org/html/2502.14969v1) | 2025-02-24 | 同一语义标签的前导空格与 token 化不同，合法 grammar 下准确度仍可改变。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：标量分类序列化的回归样本。 |
| [Accelerating Neural Network Training: An Analysis of the AlgoPerf Competition](https://arxiv.org/html/2502.15015v1) | 2025-02-24 | 固定硬件按达到目标验证指标的实际时间，并把调参制度、框架实现与算法分账。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练算法比较的具体规则与反事实。 |
| [DDAT: Diffusion Policies Enforcing Dynamically Admissible Robot Trajectories](https://arxiv.org/html/2502.15043v1) | 2025-02-24 | 在训练和低噪阶段的去噪中纳入顺序动力学投影，单独验物理可行与任务质量。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#safety-envelope) |
| [More for Keys, Less for Values: Adaptive KV Cache Quantization](https://arxiv.org/html/2502.15075v1) | 2025-02-24 | 固定 cache 位宽预算下按 K/V 与层敏感性分配精度，而非 K/V 一刀切。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定任务的差异化精度证据。 |
| [Hardware-Friendly Static Quantization Method for Video Diffusion Transformers](https://arxiv.org/html/2502.15077v1) | 2025-02-24 | 视频 DiT 的 activation 动态变化可用全程聚合校准或按去噪时步预存静态尺度。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：STDiT 被测工作点。 |
| [TETRIS: Optimal Draft Token Selection for Batch Speculative Decoding](https://arxiv.org/html/2502.15197v1) | 2025-02-24 | 固定整批草稿预算内用前缀存活选择分配各请求的草稿深度，避免均分。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#并行草稿的条件依赖与训练目标) |
| [LightMamba: Efficient Mamba Acceleration on FPGA with Quantization and Hardware Co-design](https://arxiv.org/html/2502.15260v1) | 2025-02-24 | Mamba 散乱 activation outlier 用旋转减弱，SSM 另用适配 FPGA 算术的量化路径。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：FPGA 与 SSM 的特定协设计。 |
| [Round Attention: A Novel Round-Level Attention Mechanism to Accelerate LLM Inference](https://arxiv.org/html/2502.15294v1) | 2025-02-24 | 对话轮次成为可选择和搬运 KV 的单位，区别永久丢弃与暂时移出。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：多轮负载与 offload 的局部取舍。 |
| [SVDq: 1.25-bit and 410x Key Cache Compression for LLM Attention](https://arxiv.org/html/2502.15304v1) | 2025-02-24 | 低秩投影后量化 K 表示，明确 pre-RoPE 重建引入的 decode 成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：K 侧表示与重建，不采用标题倍数。 |
| [AttentionEngine: A Versatile Framework for Efficient Attention Mechanisms on Diverse Hardware Platforms](https://arxiv.org/html/2502.15349v1) | 2025-02-24 | 把 score、归一化和聚合的可定制表示与 backend 调度分层，允许验证变体的可编译边界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：通用接口在指定 backend 才获证。 |
| [Fed-SB: A Silver Bullet for Extreme Communication Efficiency and Performance in (Private) Federated LoRA Fine-Tuning](https://arxiv.org/html/2502.15436v1) | 2025-02-24 | 共享冻结低秩基底，仅聚合小矩阵，使同基底加权聚合在线性参数上成立。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：共享坐标的联邦 LoRA 证据。 |
| [PAPI: Exploiting Dynamic Parallelism in Large Language Model Decoding with a Processing-In-Memory-Enabled Computing System](https://arxiv.org/html/2502.15470v1) | 2025-02-24 | 随批内并行度和阶段变化选择 GPU/PIM 算术，而不把 decode 固定映射到某一设备。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：设备界线的模拟证据。 |
| [Scale-Distribution Decoupling: Enabling Stable and Effective Training of Large Language Models](https://arxiv.org/html/2502.15499v1) | 2025-02-24 | 在投影内用同 token RMS 归一化 Vx，再用独立可学增益表达输出尺度。 2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#尺度几何与训练路径的条件控制) |
| [Towards Swift Serverless LLM Cold Starts with ParaServe](https://arxiv.org/html/2502.15524v1) | 2025-02-24 | 权重分片并行加载先形成可执行流水组，再按负载合并或补成完整 worker 并处理在途 KV。 2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#弹性粒度从-model-replica-下沉到-operator-dag) |
| [Scaling Sparse and Dense Retrieval in Decoder-Only LLMs](https://arxiv.org/html/2502.15526v1) | 2025-02-24 | 在受控预算下，检索模型升参带来的收益依赖 contrastive 与 distillation 目标。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索目标与大小的受控边界。 |
| [DReSD: Dense Retrieval for Speculative Decoding](https://arxiv.org/html/2502.15572v1) | 2025-02-24 | 用上下文 token 表示做 ANN 检索草稿，考察域吻合、索引开销和验证进展的净差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：密检索草稿的实验工作点。 |
| [Do Multilingual LLMs Think In English?](https://arxiv.org/html/2502.15603v1) | 2025-02-24 | 输出语言等价不代表中层读出等价，联合检查 logit probe 与受限干预。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：见于所测多语读出的偏向。 |
| [LaTIM: Measuring Latent Token-to-Token Interactions in Mamba Models](https://arxiv.org/html/2502.15612v1) | 2025-02-24 | 把 Mamba-1/2 的状态递推近似拆成 token 贡献以诊断长程检索，不代换执行语义。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：可观察性工具的有限验证。 |
| [The Relationship Between Reasoning and Performance in Large Language Models -- o3 (mini) Thinks Harder, Not Longer](https://arxiv.org/html/2502.15631v1) | 2025-02-24 | 同一批题比较推理模型与 effort 配置，区分输出 token 长度和准确率。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：Omni-MATH 上的统计关系。 |
| [Machine-generated text detection prevents language model collapse](https://arxiv.org/html/2502.15654v1) | 2025-02-24 | 将学生面对的人机混合语料与教师生成策略区分，并用来源估计重采样缓减退化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型递归微调的有限证据。 |
| [VaViM and VaVAM: Autonomous Driving through Video Generative Modeling](https://arxiv.org/html/2502.15672v1) | 2025-02-24 | 将视频预训和动作学习串接，同时用开环/模拟闭环暴露规模与真正决策能力的不同。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留闭环反例，不做道路安全结论。 |
| [Testing the limits of fine-tuning to improve reasoning in vision language models](https://arxiv.org/html/2502.15678v1) | 2025-02-24 | 将域内改善、视觉格式 shift、跨任务和人类一致性拆开验证。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉认知的有限负结果。 |
| [Privacy Ripple Effects from Adding or Removing Personal Information in Language Model Training](https://arxiv.org/html/2502.15680v1) | 2025-02-24 | 同一流水线的后续数据增删会改变未编辑样本的隐私暴露，需逐阶段重新审计。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：防御审计范围，不收集或复现提取方法。 |
| [One-step Diffusion Models with $f$-Divergence Distribution Matching](https://arxiv.org/html/2502.15681v1) | 2025-02-24 | 单步蒸馏比较方式决定样本更新权重，reverse-KL 是常权的特殊情形。 2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收) |
| [AQUA: Network-Accelerated Memory Offloading for LLMs in Scale-Up GPU Domains](https://arxiv.org/html/2407.21255v3) | 2025-02-24 | v3 重要修订：补 LLM 对 LLM 的弹性内存出借，以及 H100 负载与 producer 收回对照。 不重复评分 | 深入完成 | 仅报告：v3 的新增部署反证。 |
| [Compute Or Load KV Cache? Why Not Both?](https://arxiv.org/html/2410.03065v2) | 2025-02-24 | Cake v2 重要修订：补同一加载/重算机制的架构、资源波动、突发调度与失败切片。 不重复评分 | 深入完成 | 仅报告：新增回归与反证。 |
| [SWAN: SGD with Normalization and Whitening Enables Stateless LLM Training](https://arxiv.org/html/2412.13148v3) | 2025-02-24 | v3 重要修订：新增理论持久状态账与 GaLore/Apollo-mini 对照，重写训练和算子成本边界。 不重复评分 | 深入完成 | 仅报告：新对照，不重授通用优化器选择。 |
| [DarwinLM: Evolutionary Structured Pruning of Large Language Models](https://arxiv.org/html/2502.07780v2) | 2025-02-24 | v2 重要修订：Qwen2.5-14B 的剪枝后尺寸与恢复 token 预算换了，不能直接比较两版质量。不重复评分 | 深入完成 | 仅报告：限制旧结果复用。 |
| [Muon is Scalable for LLM Training](https://github.com/MoonshotAI/Moonlight/blob/70f1462f5470a1200c02e52246608f8a4e330dbb/Moonlight.pdf) | 2025-02-24 | 重要修订：明确仅为需拼回的 DP 分片另付 BF16 收集，纠正相对 AdamW 的通信量估算。不重复评分 | 深入完成 | 仅报告：纠正成本口径，非实测。 |

## 4. 证据与知识整合

### [Claude 3.7 Sonnet and Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet)

发布正文的模型段落和[随公告链接的系统卡 §1.2](https://www.anthropic.com/claude-3-7-sonnet-system-card)支持同一模型可切换模式、API 可明确约束思考 token，且思考计入输出 token；不是确定的响应时间、费用总额或可控的质量。[同日技术说明](https://www.anthropic.com/news/visible-extended-thinking)的 AIME 2024 曲线也区分允许预算与实际生成量，且统计包含最终概述；并行采样、选解和工具步数是另外的投入。附录中 TAU-bench 有独立规划工具提示并将最大 completions 从 30 改到 100；SWE-bench 的轻量脚手架与其他模型的 Agentless／重试等方案不能当作只换预算的对照。卡片 §5.1 也不支持把可见思考当成真实因果轨迹。训练细节、硬件、服务并发和尾延迟 Not Disclosed；Claude Code 是研究预览，不从本次公告归因独立 runner 机制。Ch44 已讨论请求硬预算与停止权；不为历史 API 名称另增正文。

### [FlashMLA: Efficient MLA decoding kernel](https://github.com/deepseek-ai/FlashMLA/blob/414a2f3eedeb5ad3c4a6e89d8641e059519cacc9/README.md)

作者 [Day 1](https://github.com/deepseek-ai/open-infra-index#202502-open-source-week) 与外部 [issue #1](https://github.com/deepseek-ai/FlashMLA/issues/1) 将首树公开定位在 02-24。冻结首树 README、flash_api.cpp、flash_mla_interface.py 与 .cu 实例只支持 Hopper SM90、BF16、64-token pages；按 cache_seqlens、head 数与 SM 规模生成 tile_scheduler_metadata / num_splits，用 block table 找实际页，对分片部分输出和 log-sum-exp 合并。压缩表示并不自动均衡不同长度的页访问；工作区、分片与合并都额外占用资源。README 的 H800 SXM5 / CUDA 12.6 带宽与算术数字来自不同的 microbenchmark 负载，不是同配置 E2E 对照，未复现也不采用服务倍率；FP16、FP8、稀疏、prefill 和后续主分支不是初版结论。

### [From 16-Bit to 1-Bit: Visual KV Cache Quantization for Memory-Efficient Multimodal Large Language Models](https://arxiv.org/html/2502.14882v1)

v1 §3.2–3.4 按注意力头和张量组观察分布，再用分位量化控制极端值的影响。§4 / Table 1 的同模型 16-bit/1-bit 对照为 InternVL2 2B/8B/26B/38B、COCO caption、BLEU/METEOR/ROUGE-L/CIDEr；个别指标变化不等全部任务无损，也不量化语言 token。需把量化元数据和反量化加入显存／walltime 核算；没有足够的同机并发、长视频、端到端 HBM 与质量证据，不能当作 16 倍卡容量。

### [The Multi-Faceted Monosemanticity in Multimodal Representations](https://arxiv.org/html/2502.14888v1)

v1 §2.2–2.4、Fig. 1／Tables 1–2 对比 CLIP、DeCLIP 及基于 CLIP 的稀疏特征提取；在不同外部 encoder 的相似度不直接可比时，先与同模态随机样本比较，再用配对的图文激活占比分类。这个诊断可区分总体对齐掩盖的视觉/文本不对称；原生 CLIP 的视觉组对照并非全为正，基线 encoder、阈值和数据会影响分组。不能由高激活样例断言因果模块、语义完整或提高任意融合质量；只作表征切片，不添加通用机制。

### [PathRAG: Pruning Graph-based Retrieval Augmented Generation with Relational Paths](https://arxiv.org/html/2502.14902v1)

v1 §4 从关联节点扩图，以衰减流量限制冗余路径，用可读关系路径形成 prompt；§5 Tables 1–3 分开比 GraphRAG/LightRAG、路径选择和提示格式，在六个长文档领域用 LLM judge 的 win rate，部分配置还比较 token 消耗。保留图质量、judge 偏差、token 和构图／路径开销；没做图构建因果拆解，不把多跳工件自动当事实证据。旧代码提交日期不足以证明更早的公开论文，见原始记录。

### [KOALA: Knowledge Conflict Augmentations for Robustness in Vision Language Models](https://arxiv.org/html/2502.14908v1)

v1 §3–4 把原图和扰动图配对生成 parametric/source/counterfactual 对照，分开记原标签依赖与选项准确率。Fig. 4–6 下所测 VLM 对不同类型反应分化：局部适配可提高反事实，来源冲突仍很弱；生成式改图和模型质检可能让样本难度或注释出错，情境相关性也是混杂。单轮 VQA 不能验证任意交互、来源追踪或幻觉率，也不将后续 SegSub 标题和数据改回 v1。

### [Lost in Space: Optimizing Tokens for Grammar-Constrained Decoding](https://arxiv.org/html/2502.14969v1)

v1 §§3–5 Tables 1–2 对比四个开权重模型家族、多类标签格式和四个 NLP 任务，以对人类标签的 Spearman 等测一致性。实数格式整体较强，空格结果随模型变化，小模型差异大。此处是标量输出，不是嵌套 JSON／工具参数全部 grammar；训练语料的格式偏好可解释但不是唯一因果。不用格式通过率替代内容质量，亦不声称吞吐提升。

### [Accelerating Neural Network Training: An Analysis of the AlgoPerf Competition](https://arxiv.org/html/2502.15015v1)

v1 §§2–5 / Fig. 1 对同一组多类 DL 负载分 external/self-tuning 两套规则、两套专用基线，按达标墙时收分，不用单 step 代替。External winner 的 Shampoo 与 self-tuning winner 的 Schedule Free AdamW 不能用各自相对收益直接互比；JAX/PyTorch 细节和校验接口影响达标时间，改变目标亦可改排序。这里是竞赛 workload 与其硬件、调参预算，不能给大规模分布式 LLM 优化器直接排榜。

### [DDAT: Diffusion Policies Enforcing Dynamically Admissible Robot Trajectories](https://arxiv.org/html/2502.15043v1)

v1 §§III–V 将前一步投影后的状态代入已知转移，比较状态投影、动作引导和用 admissible action 直接前向；近似可达子集及转移模型不是现实安全证书。§VII-B/Table II 的高噪始投影与后期/末步可行性差异不显著，但早投影的任务轨迹质量较弱；§VIII 的 GO2 有限开环实验不是实际环境的闭环保证，§IX 指出模拟器假设和长轨迹额外计算。深审只核“更早硬干预不保证质量”的反证；Ch26 已分开逐步动力学、去噪时间与最终控制验证，不增受限硬件例子。

### [More for Keys, Less for Values: Adaptive KV Cache Quantization](https://arxiv.org/html/2502.15075v1)

v1 §§2–4 以谱、误差传播和重建误差建立 K、V 的不同敏感性，Table 2 在若干模型上比较 GSM8K 1-shot/8-shot 的混合位宽，报告把更多位留给 K 的局部好处。最大上下文只有 2K；rank/MSE、算子真实速度和整服务 SLO 不等价。额外 scale、不同 packing 和 dequant 路径未在本窗做部署净收益验收，不能把 K 大于 V 当通用法则。

### [Hardware-Friendly Static Quantization Method for Video Diffusion Transformers](https://arxiv.org/html/2502.15077v1)

v1 §§3–4 / Tables 1–3 的对照在 STDiT v1.0，量化校准用 ViDiT-Q 的十个 prompts；以 channel-wise 权重、tensor-wise 激活和 ASQ/TSQ smoothing，时步尺度可用小组共享。以 Open-Sora prompts、UCF-101 的 CLIPSIM/时序、VQA 指标比动态量化；指标并非同向，较低位宽更吃时步分尺度。预存表和形式上的静态参数不能证明 target 设备实际 kernel 或 E2E 净加速。

### [TETRIS: Optimal Draft Token Selection for Batch Speculative Decoding](https://arxiv.org/html/2502.15197v1)

v1 §§3–4 以每条链跨位置的连乘存活代理比较剩余候选，固定的是分析中的整批节点预算；代理依赖草稿置信校准，不等真实 target 条件接受率。§5.3 / Table 1、Fig. 4 的 vLLM 顺序管线固定 64 请求，比较 SD/DSD 并计 draft time；受额外 draft 时间与选中候选收益的净差约束，平行路径属讨论，不能外推任意到达/公平性或采样等价性。Ch48 已写共享 verify depth、成本、校准与公平性，不为这一证据再加机制。

### [LightMamba: Efficient Mamba Acceleration on FPGA with Quantization and Hardware Co-design](https://arxiv.org/html/2502.15260v1)

v1 §§III–VI、Tables II–IV 将 projection activation 的分散峰值与 Transformer 常见按通道假设区分；旋转与 SSM 的 power-of-two 近似分别处理精度与存储/算术。Mamba2-2.7B 的困惑度和零样本任务比较不是所有状态精度相同；VCK190 板上测量与 U280 cycle simulator 不混算，GPU 对照也不能把差异全归因于算法。未验证其他器件或并发服务。

### [Round Attention: A Novel Round-Level Attention Mechanism to Accelerate LLM Inference](https://arxiv.org/html/2502.15294v1)

v1 §3 以问题/答案轮和选定层的聚合注意力筛轮；未选中可移出 GPU，另有基于先验分布的丢弃选项。§4 Tables 1–3 的 Qwen2.5／Llama 多轮评价和 end-to-end 时间与 FlashAttention 对照取决于会话及轮粒度，offload 宿主内存和回迁要单计。不把 ShareGPT 中冷轮、LongMemEval 表现或 v2 提交当作其他会话可安全丢弃的依据。

### [SVDq: 1.25-bit and 410x Key Cache Compression for LLM Attention](https://arxiv.org/html/2502.15304v1)

v1 §§3–5 对 pre-RoPE K 做低秩 SVD 表示并低位量化；Table 2 的独立 K 侧对照为 64K RULER，额外组合 ShadowKV 稀疏或另处理 V 的结果不是纯 SVDq。Llama-3.1-8B 与 Qwen2.5 各尺寸另看 LongBench。§7 明示按位置重建/在线 RoPE 可使推理稍慢，post-RoPE 又有质量代价。只采用存储—重建边界，不把标题内比率当 KV 总占用、HBM、TPS 或同一任务无损。

### [AttentionEngine: A Versatile Framework for Efficient Attention Mechanisms on Diverse Hardware Platforms](https://arxiv.org/html/2502.15349v1)

v1 §§3–5 将 score/聚合定制降为模板、schedule space 和目标 backend，online row-norm 的分块状态是可复用接口而非所有注意力都可等价分解。§6 Figs. 11–14 区分 H100 微基准、端到端训练/推理与 MI250 子集；旧实现工件已存在，保留本窗作者报告给出的精确接口与硬件比较，不把旧实现冒充首次代码公开，亦不将无等价 baseline 的变体倍率泛化。

### [Fed-SB: A Silver Bullet for Extreme Communication Efficiency and Performance in (Private) Federated LoRA Fine-Tuning](https://arxiv.org/html/2502.15436v1)

v1 §§2–3 的更新为固定 B、A 之间插入 R；共享基底时平均 R 等价于平均 BRA，从而避免独立 A/B 相乘的交叉项，但不等价全参梯度。§4 Tables 2–5 分普通数学/常识与单独 BERT 的差分隐私预算对照；作者用单 A6000，通信数字是传参账，不是实测多机链路时延。没有极端 non-IID、rank 异构或生产隐私证明。

### [PAPI: Exploiting Dynamic Parallelism in Large Language Model Decoding with a Processing-In-Memory-Enabled Computing System](https://arxiv.org/html/2502.15470v1)

v1 §§3–7 以活动 request 和 speculation 形成运行并行度，对 FC/attention 的存算取舍与迁移成本建模。§7 比较 A100+AttAcc 等组合，Dolly creative-writing/general-qa、FP16 LLaMA-65B/GPT-3 66B/175B，静态初始 batch 中的动态负载。端到端结果是模拟，不是物理 PAPI 器件或线上调度，不能从 roofline 及仿真能耗批准量产或任意实时切换。

### [Scale-Distribution Decoupling: Enabling Stable and Effective Training of Large Language Models](https://arxiv.org/html/2502.15499v1)

v1 §2 Eq. 1/Fig. 2 的 norm 作用于 Vx，不等同移动残差外围 Norm；§3 的近似表达在高斯等假设下，局部导数不能证明整个网络稳定。§4/Figs. 3–6 用 C4 200B tokens 的 1B dense 与 250B tokens 的 588M active MoE，对照也改变部分 Norm 放置；保留额外归约与训练配方相互作用，不推断墙时或可折叠 checkpoint。只整合投影方向和增益分责，独立读回实际段落与原 Eq. 1。

### [Towards Swift Serverless LLM Cold Starts with ParaServe](https://arxiv.org/html/2502.15524v1)

v1 §§4–6：临时流水并行使所有阶段已具备执行路径时可接单；权重补齐后可保留一个或多个完整副本。收缩时停止旧组继续调度新批，等已上设备的批返回，再 gather 未完成请求的分层 KV；不是等待所有请求完成。§8 的 A10/V100、无 NVLink、远端存储、CUDA graph 对照约束及 Azure trace / 5 Gbps brownfield 是不同工作点，网络争抢、保留副本与迁移暂停都仍付费，不能外推任意规模或认证生产 SLO。Ch56 已落盘并独立读回，未改 Ch61 的平台 readiness 所有权。

### [Scaling Sparse and Dense Retrieval in Decoder-Only LLMs](https://arxiv.org/html/2502.15526v1)

v1 §§2–4/Fig. 1/Tables 1–3 固定数据/计算设计，比较 Llama-3 1B/3B/8B、稀疏和 dense、CL/KD/联合，区分 TREC DL 等域内与 BEIR 域外。仅 KD 的规模增益弱于 CL，联合目标在若干切片有效；教师及训练人口固定，检索 nDCG 不等 RAG 端到端，索引建设、内存和并发费用不能由该曲线推出。

### [DReSD: Dense Retrieval for Speculative Decoding](https://arxiv.org/html/2502.15572v1)

v1 §§3–5 用短上下文 token embedding 做 ANN，再由 target 验证，主要和由相同 datastore 建出的 REST 比；上限 128 个新 token，Tables 1–2 与 Figs. 4–6 分内外域、PCA/检索和接受效果。数据吻合下降、预处理和索引存储增加可能让端到端优势变小；§7 保留 sparse 低预算时更合理。未证多租户线上吞吐或新接受语义。

### [Do Multilingual LLMs Think In English?](https://arxiv.org/html/2502.15603v1)

v1 §4.1–4.3 对法/德/荷/中句子、Aya/Llama/Mixtral/Gemma 等用 logit lens 和跨语 steering，部分中间层读出更接近英语且英文方向干预更有效。该方法受 tokenizer、unembedding、语言覆盖和题型影响，训练语料及英语偏重是替代解释；不能由投影标记断言网络真的按英语步骤推理或翻译所有语言。

### [LaTIM: Measuring Latent Token-to-Token Interactions in Mamba Models](https://arxiv.org/html/2502.15612v1)

v1 §3 的逐 token 贡献来自 SSM 递推展开并近似处理非线性；§4 / Tables 2–3 比较复制、IWSLT17 对齐和 passkey 检索，分可解释性指标、输出与近似误差。SiLU 意味着非精确加和，hot map 与 exact causal attribution 或标准 self-attention 不同，证据也不支持删除历史状态。

### [The Relationship Between Reasoning and Performance in Large Language Models -- o3 (mini) Thinks Harder, Not Longer](https://arxiv.org/html/2502.15631v1)

v1 Results/Figs. 3–4 和 Discussion 在同一 Omni-MATH 4,428 题，用 Omni-Judge、难度分层比较 o1-mini 与 o3-mini medium/high；medium 的准确率相对更高而不必更长，high 相对 medium 在已能做对的题上也花更多 token。长度随难度和失败行为变化，是观察性而非截断干预；推理 token 非 GPU 资源、费用或每题 latency，封闭系统的内部计算未披露。

### [Machine-generated text detection prevents language model collapse](https://arxiv.org/html/2502.15654v1)

v1 §§4–6 先改变 teacher decoding，再在有真实文本持续支撑的递归混合里，用检测器分数作重采样权重；对照分全合成、人机混合与累积旧生成，记录分布与生成表现。证据来自 137M/360M GPT-2／SmolLM2 的续训与开放文本，不是从零预训练、来源真值保证或适用于所有生成器的检测器。检测误判会删掉真实长尾，不采用生产阈值。

### [VaViM and VaVAM: Autonomous Driving through Video Generative Modeling](https://arxiv.org/html/2502.15672v1)

v1 §§3–5 以视频 AR 表征预训、动作头模仿学习；§5.2 Tables 4–5 的 nuPlan/nuScenes 五候选 minADE 与 NeuroNCAP 模拟闭环不能互换，开环随规模改善不预测闭环全部切片，VAD 总体碰撞表现更优。工件早期提交已有架构声明，本窗保留论文中对开/闭环的明确分评，不证明真实道路部署或任何执行安全保证。

### [Testing the limits of fine-tuning to improve reasoning in vision language models](https://arxiv.org/html/2502.15678v1)

v1 §§2–3 / Figs. 2–4 用可控直观物理及因果判断任务，三 seed 改适配初值与抽样；域内微调有效，tower sizes 的有些迁移不等于换渲染视觉条件或跨任务成功，拟合人评分也不同于 ground truth。评估限定所测模型、刺激和训练协议，控制了任务类型但不是所有 VLM 迁移上界，不采用通用“微调无效”的判断。

### [Privacy Ripple Effects from Adding or Removing Personal Information in Language Model Training](https://arxiv.org/html/2502.15680v1)

v1 §§3–6 分观察某 checkpoint 的暴露和新增/移除数据后其他样本的变化；在作者报告的邮件型 PII 与模型续训比较中，存在后续才显现及移除目标后非目标变化的现象。采用跨 checkpoint、非目标切片及隐私/效用并验的防御判断；数据类型、测法和预算限制不能给生产删除责任、个体安全或风险倍率定价。未复现、未保留提取操作。

### [One-step Diffusion Models with $f$-Divergence Distribution Matching](https://arxiv.org/html/2502.15681v1)

v1 §3 Theorem 1、Eq. 4 和 Table 1 使同噪声状态的两份 score 差乘以 r² f″(r)，r 为目标/学生密度比；forward-KL 强调学生覆盖不足的区域，JS 饱和，比值及两 score 仍需估计。§§4–5 用 CIFAR-10、ImageNet64 和 COCO，重实现 DMD2 及仅 GAN 消融，许多设置复用 reverse-KL 的超参；FID／CLIP、覆盖与训练方差不互推。只整合训练目标重权这一边界，不保重建任意模式或采样时免费提升；Ch24 实际正文已独立读回。

### [AQUA: Network-Accelerated Memory Offloading for LLMs in Scale-Up GPU Domains](https://arxiv.org/html/2407.21255v3)

与 [v2](https://arxiv.org/html/2407.21255v2) 对照：远端 GPU tensor、抢占及放置早已有。本窗 v3 §§4–9 新增 SLA 驱动的 producer profile 和细化评价：H100 cluster §9.3 看 ShareGPT、不同模型/基线；§9.4/Fig. 12 的双 A100 Llama-3.1-8B／OPT-30B 表明 producer 流量升高时收回余量，consumer TPS 也降，再随空闲回升。两处硬件与负载不同，不合成服务倍率；共享高速域、容量与抢占账本仍需验证。没有新的通用移植承诺。

### [Compute Or Load KV Cache? Why Not Both?](https://arxiv.org/html/2410.03065v2)

对照 [v1](https://arxiv.org/html/2410.03065v1) §§4–5，反向读取 prefix cache 与正向重算相遇不是 v2 新机制。v2 §§5.3–5.7 / Table 5、Figs. 5–6 增加 GQA/MHA、不同输入长度、合成带宽/计算变化和 16K 长请求加短突发；一些测试点输给单路径，提示一方远快时选 fallback。架构比较同时换模型，合成踪迹不是线上 SLO，且调度对照不可外推任意到达干扰。

### [SWAN: SGD with Normalization and Whitening Enables Stateless LLM Training](https://arxiv.org/html/2412.13148v3)

对照 [v2](https://arxiv.org/html/2412.13148v2) §4/6，标准化和 whitening 的无持久 optimizer state 核心不重收。v3 §4.3/Table 1 区分持久状态与暂时矩阵运算；§6/Figs. 4–7 在 A100 的 Llama 级训练与分解测量中对照更省状态的方法，部分曲线按原配置重做，并非固定全栈性能。§7 把两个算子的组合动态明列为开放问题；匹配 PPL 的 token 数与实际耗时、峰值内存不能等同，保留 per-step whitening 费用。

### [DarwinLM: Evolutionary Structured Pruning of Large Language Models](https://arxiv.org/html/2502.07780v2)

[v1](https://arxiv.org/html/2502.07780v1) Table 2 的 Qwen 项是 8.6B 剪枝/3B 后训练，v2 改为 8.4B/10B，并替换结果；Table 3 的 one-shot 也改尺寸但所列成绩未改。不能只看平均表分小幅变化就判算法改好，也不假定 v2 能解释表间所有差异。保留影响的是具体 Qwen 实验身份和解读，不重计 evolutionary pruning，也不把改表当作新的可复现吞吐。

### [Muon is Scalable for LLM Training](https://github.com/MoonshotAI/Moonlight/blob/70f1462f5470a1200c02e52246608f8a4e330dbb/Moonlight.pdf)

[公开 PR #5](https://github.com/MoonshotAI/Moonlight/pull/5) 的 mergedAt=2025-02-24T05:26:10Z；新树 §2.3/Algorithm 1 与 [PR 前树](https://github.com/MoonshotAI/Moonlight/blob/8d3a78493f0186b63ff52fefb6eb5f29ac3e3560/Moonlight.pdf) 同为 ZeRO-1 式分布式 Muon；修改的是传输量边界。旧稿把附加 gather 当作和初始操作对应而报为 AdamW 的 150%；新版只算需拼回的本地 DP 参数分片，按文中 FP32/ BF16/FP32 的最宽简化字节账是 (4+2+4)/(4+4)=1.25，实际 DP 分片可更少；启用 TP 的附加收集另算。是约束下的理论通信量，不是 GPU 时间、带宽利用、TP/DP 任意组合的上界或训练速度。§3.3 补解释预训练条件；不使用旧比例，也没有在相关 Books 段发现采用旧比例，故不改书。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于候选、正面证据、Books 或无遗漏断言；只有相应材料或授权发生变化时定点重开。

- [Google Research Publications](https://research.google/pubs/) 和 [Meta FAIR Research](https://ai.meta.com/research/)：当前目录与 Blog 原公告不足以覆盖当日主线研究；需要官方历史目录或带发布时间的独立原件，分别重开 §2 对应入口。用户暂停的 Google 单项不在请求范围。
- [Z.ai Research](https://www.zhipuai.cn/zh/research)、[文心技术站](https://ernie.baidu.com/zh/research/) 与 [MiniMax Blog](https://www.minimax.io/blog)：各缺 02-24 的历史分页或可独立定年的同日官方研究工件；新站、邻日公告和 Git 提交不能替代，取得原件后定点重开。
- [Probe Pruning，arXiv:2502.15618](https://arxiv.org/abs/2502.15618v1)：作者工件与正式稿可核核心，具体 OpenReview 公开历史/日期接口受 challenge 限制；已知早树的提交时间不是公开时间。缺可定日期的公开论坛正文、同期索引或作者发布记录。当前不以其支持当窗候选或 Books；恢复一个能定位同核心正文先公开日的原始凭证时只重开此项。
- 腾讯混元全源及明确关联或不可隔离材料、Google/OpenReview 指定单项仅在用户恢复授权后重开。AI for Science 不在当前阶段。

窗外移交（不阻塞本窗）：[QwQ-Max-Preview](https://qwenlm.github.io/blog/qwq-max-preview/) 与 [Deep research System Card](https://openai.com/index/deep-research-system-card/) 均归北京时间 02-25，由次日报独立判断。[IBM GneissWeb](https://research.ibm.com/blog/gneissweb-for-granite-training) 的官方技术文章与作者正文工件均为北京时间 02-22，已定点补入 [02-23 日报](../23/README.md#3-候选与判断)；不重收本窗的 arXiv 版本。其他更早正文见筛选记录。

## 6. 复核

复核者：主会话（非本日报作者）；书稿改动由日报作者（非写入者）对精确源与实际正文做写后复核。

结论：通过

对照 14 日日源、实际触发、原始公告及 35 个家族的日期、证据和处置。分层核验领域外、无实质变化、早期同核心、撤回和安全信号。复核 Claude 官方历史档与预算性质、FlashMLA 初始 BF16 路径、Moonlight 通信成本纠错和其他版本增量；GneissWeb 只补真实首公开日。核实三处书稿写入保留旧方案、代价与失败边界；未采用目录缺口和用户暂停范围。V3 结构与一致性校验通过。
