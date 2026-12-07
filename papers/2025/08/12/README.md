# Daily Research — 2025-08-12

**规范：** V3
**窗口：** 2025-08-11 ～ 2025-08-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T15:21:47+08:00

## 1. 结论

恢复了完整的 08-11 arXiv 官方 CS 总榜：417 新稿、36 cross-list、298 替换是原始事件数，其中 22 条行政撤回按资格排除；原类历史切片另有覆盖边界，见 §2 与 §5。55 个候选均有具名独立必要域记录；llama.cpp 仅两个静态片段通过独核，其余只保发布事实。Books 处置为 47 仅报告、7 已有覆盖、1 已整合：DP-LLM 的 Ch49 窄段已通过 [Hume 独立 POST](../_sources/daily-20250812/REVIEW_HUME.md#dp-llm-ch49-独立-post通过)。独立整日报复核通过。原首批校准的顺序及偏差见[校准记录](../_sources/daily-20250812/CALIBRATION.md#实际顺序与作者复检)。

训练时样本落位与序列切分可联合，但较均匀负载会被通信反噬；长上下文可用中间层保留集联动激活裁剪与缓存换入，不能把少算等同于无损或已省全部 KV 驻留。已知输出长度也要按 KV 释放轨迹排批；llama.cpp release 确认了 all-sequence 清理的范围修正，不代物理回收或设备验证。重要修订纠正了 GPU 功耗与利用率图错配，并给出了 SuperRL 门控失败的反例。GLM-4.5V 仅采用同一 Air 派生 VLM 制品提供显式模式选择的发布事实。

## 2. 来源覆盖

固定 14 源及实际按需按下表；详细入口、重开条件、日期和排除理由见[来源记录](../_sources/daily-20250812/SOURCES.md)。未扫描每周组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 08-09 Research Index 回放，加 08-11 ChatGPT 及八月 API 变更原件；connector 产品扩围不入候选 | 已检查 | 当期 Research Index 仅有窗前回放，依靠其他可恢复官方记录补检 |
| SRC-ANTHROPIC | 08-12 Research 实际回放；08-05 Opus 4.1 与 08-12 Sonnet 4 1M 官方日期控制 | 已检查 | 只覆盖当期可见目录及具名条目 |
| SRC-GOOGLE-AI | DeepMind News 页 6/Pubs 页 2，Google Research 2025-08 Blog 月表核至 08-07/08-12 | 受阻 | Google Research pubs 未恢复可按日的历史页 |
| SRC-META-AI | 08-11 Blog 和 08-13 Research 实际回放；DINOv3 日级原件在 08-14 | 已检查 | Research 选录不是完整论文日期库 |
| SRC-QWEN | 08-13 旧 Blog 首屏，08-04 Qwen-Image 和 08-19 Image-Edit 两侧控制 | 已检查 | 只核技术发布，不扫普通仓库改动 |
| SRC-DEEPSEEK | 官网/API News，核 R1-0528 到 V3.1 边界 | 已检查 | 只核日期列表与具名原件 |
| SRC-MOONSHOT | Kimi Platform Blog 相邻 08-01 / 08-22、官方组织有界新仓检查 | 已检查 | 新仓空输出未作零发布依据 |
| SRC-TENCENT-HUNYUAN | 按指示停止全部请求 | 受阻 | 未访问，未绕过，不判零 |
| SRC-ZAI | 官方 Research/Release Notes、GLM-V 日志和固定 BF16 模型卡；本日 GLM-4.5V 正式发布 | 受阻 | 公告已证，Research 目标时段完整历史分页未恢复 |
| SRC-BYTEDANCE-SEED | 08-17 Papers 回放、Portfolio 及 [2025 英文论文/博客 API 日切](../_sources/daily-20250812/SOURCES.md#seed-英文论文和博客日切)，各以具名正文校正前后日期 | 已检查 | 两个可恢复子流均无 08-11 条目，不代表所有 Seed 作者论文 |
| SRC-BAIDU-ERNIE | 旧 Blog 回放、当前 Research 日期目录、官方仓；06-30 和 08-14 边界 | 已检查 | 只限可见正式技术发布 |
| SRC-XIAOMI-MIMO | 官网、MiMo-VL 2508 官方卡与 Hub 制品历史 | 已检查 | 月后缀不是日，当前可见入口不能推出所有历史更新 |
| SRC-MINIMAX | 中英 Blog、Agent 技术页、官方仓；08-07 Speech 与 08-28 Hailuo 原公告 | 受阻 | 未取得 08-11 的历史 News/Blog 日期切片 |
| SRC-ARXIV | 完整 08-11 CS 总榜、日期正控、12 类有界主题探针及精确 DOI；[22 条行政撤回](../_sources/daily-20250812/SOURCES.md#22-条行政撤回)按资格排除；#417 LightSwitch 定点补入 | 已检查 | [原类历史切片](../_sources/daily-20250812/REVIEW_HUME.md#原类时点和具名分层)仅另恢复 `cs.PF` 的 08-11 段，唯一条目 2508.01694 为传统密码系统，与本项目无关；其余 11 个主线类未恢复精确当日原类切片，不据总 CS 榜断言各原类完整覆盖。仅精确 08-11 原类档案或具名主线新证到手时重开相应范围 |
| SRC-LLAMA-CPP | 具名行为变动触发 b6124–b6134，原记录七个 releases；Hume 独核 [#15226/#15238 的本地官方补丁](../_sources/daily-20250812/EVIDENCE.md#llamacpp-本地原件交接)；b6135 窗外 | 已检查 | 静态证据只到这两处，其余只保发布事实；不证设备回归或无遗漏 |
| SRC-OPENREVIEW | 仅核触发稿的作者原件与精确版本、判断论文归属及独立公开批次 | 已检查 | [Hume 核 Rank1 `Pg0PAvbhGv` forum 时遇浏览验证后停止](../_sources/daily-20250812/REVIEW_HUME.md#2-日频与按需的实际边界)，未核论坛公开日；邻版 arXiv 只支持不另计，不代 forum 日期。只在正常取得原论坛或官方带日期出版记录且足以改变归属时重开；不影响其余版本，不扫全会投稿 |
| 表外：[CCL 2025](https://aclanthology.org/2025.ccl-1.75/) | 只核 Coarse-to-Fine Evaluation 的作者稿与出版方记录 | 已检查 | 会议区间不能为精确版本补造日期，旧正文不重计 |
| 表外：[ISCA Archive](https://www.isca-archive.org/interspeech_2025/casanova25_interspeech.html) | 只核 NanoCodec 后续正式文本身份，与其 08-11 arXiv 公告分开 | 已检查 | 不从会期或搜索抓取日推首次公开 |

未识别出其余按需入口的当日重要发布或已入候选所需原件，未扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [KnapFormer: An Online Load Balancer for Efficient Diffusion Transformers Training](https://arxiv.org/abs/2508.06001v1) | 2025-08-11 | 在固定 compute bag 内联合落位与切分，通信成本可使净收益反转。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 训练负载](../../../../books/part-04-training-system/36-distributed-training.md#长上下文训练负载不能只按-token-数均衡)，固定 bag 仅作受测案例 |
| [SlimInfer: Accelerating Long-Context LLM Inference via Dynamic Token Pruning](https://arxiv.org/abs/2508.06447v1) | 2025-08-11 | 活动块变化决定沿用旧读集还是搬运；中间层保留集不等物理驻留。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：保块变化策略，不从单 4090 外推 |
| [GLM-4.5V 正式发布](https://huggingface.co/zai-org/GLM-4.5V/blob/dcfb7bf54956979f976ac702314add8c02b884fd/README.md) | 2025-08-11 | 同一 Air 派生 VLM 制品交付显式 thinking 模式选择，不必换模型。 2 + 2 + 1 = 5 | 深入完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23，发布与接口边界，不是可归因新机制 |
| [llama.cpp b6124–b6134 当窗更改](https://github.com/ggml-org/llama.cpp/releases/tag/b6134) | 2025-08-11 | 独核 all-sequence 清理的 stream 范围与按请求的响应格式；其余只保发布事实。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：两个静态补丁，不推设备、回归或生产能力 |
| [Towards Pareto Optimal Throughput in Small Language Model Serving](https://arxiv.org/abs/2404.03353v3) | 2025-08-11 | 纠正 Figure 6/7 图文身份，避免把功率当利用率或把百分比当 Watts。 重要修订，不重复评分 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 目标函数](../../../../books/part-05-inference-system/56-inference-scheduling.md#目标函数不止吞吐) |
| [Topic Over Source: The Key to Effective Data Mixing for Language Models Pre-training](https://arxiv.org/abs/2502.16802v3) | 2025-08-11 | v3 扩展 v2 已有的主题/来源配对：新增 PerfRe/DoReMi 同算法换轴和 3.3B RegMix 放大。重要修订，不重复评分 | 深入完成 | 仅报告：新增受测条件，不推统一 topic 分桶 |
| [SuperRL: Reinforcement Learning with Supervision to Boost Language Model Reasoning](https://arxiv.org/abs/2506.01096v2) | 2025-08-11 | v2 同题门控的反例表明一次答对不足以决定退出监督。重要修订，不重复评分 | 深入完成 | 仅报告：受测门控反例，不作统一监督退出规则 |
| [LLM Serving Optimization with Variable Prefill and Decode Lengths](https://arxiv.org/abs/2508.06133v1) | 2025-08-11 | 同等 token 总量的两个批次，可因首个释放和 KV 增长路径不同而有不同完成时间。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 当前能放下，不等于未来可完成](../../../../books/part-05-inference-system/56-inference-scheduling.md#当前能放下不等于未来可完成) |
| [ArchRAG: Attributed Community-based Hierarchical Retrieval-Augmented Generation](https://arxiv.org/abs/2502.09891v3) | 2025-08-11 | v3 删除摘要中的生产部署宣称，不再用旧摘要为线上落地提供依据。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Query-Aware Graph Neural Networks for Enhanced Retrieval-Augmented Generation](https://arxiv.org/abs/2508.05647v1) | 2025-08-11 | 检索先用向量召回，再以 query-aware 图关系调整候选分数。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [OmniBench-RAG: A Multi-Domain Evaluation Platform for Retrieval-Augmented Generation Tools](https://arxiv.org/abs/2508.05650v1) | 2025-08-11 | 同一 Qwen 开关 RAG 后，数学与文化切片的准确率和效率代理分别反向。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Risk Analysis Techniques for Governed LLM-based Multi-Agent Systems](https://arxiv.org/abs/2508.05687v1) | 2025-08-11 | 单 Agent 通过不蕴含组合通过，系统验收应检查阶段间证据能否外推。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [WebWatcher: Breaking New Frontiers of Vision-Language Deep Research Agent](https://arxiv.org/abs/2508.05748v1) | 2025-08-11 | 给多模态工具轨迹做 SFT 冷启，再以闭环反馈训练，测试视觉检索而不只是文本问答。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Human-like fleeting memory improves language learning but impairs reading time prediction in transformer language models](https://arxiv.org/abs/2508.05803v1) | 2025-08-11 | 改变短时记忆约束可以使语言建模和人类行为拟合反向。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [NanoCodec: Towards High-Quality Ultra Fast Speech LLM Inference](https://arxiv.org/abs/2508.05835v1) | 2025-08-11 | 降低 codec 帧率减少 AR 步，但在码率、量化深度、因果性下重建质量和 TTS 质量不同。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Planning Agents on an Ego-Trip: Leveraging Hybrid Ego-Graph Ensembles for Improved Tool Retrieval in Enterprise Task Planning](https://arxiv.org/abs/2508.05888v1) | 2025-08-11 | 工具描述的相似度召回之外，可用一跳依赖关系提高工具集合召回。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 工具检索的集合依赖](../../../../books/part-07-agent/78-tool-calling.md#工具检索需要表达集合依赖而不只是独立相关性) |
| [ETTA: Efficient Test-Time Adaptation for Vision-Language Models through Dynamic Embedding Updates](https://arxiv.org/abs/2508.05898v1) | 2025-08-11 | 递推 class 表示把更多测试样本纳入适配，不为每项保留一条缓存。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [HOLODECK 2.0: Vision-Language-Guided 3D World Generation with Editing](https://arxiv.org/abs/2508.05899v1) | 2025-08-11 | 实体制品和空间约束拆开后，编辑场景不必整图生成。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [The Fourth State: Signed-Zero Ternary for Stable LLM Quantization (and More)](https://arxiv.org/abs/2508.05905v1) | 2025-08-11 | 相同前向数值的两个零编码可承载训练时不同的代理梯度信息。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Spectrum Projection Score: Aligning Retrieved Summaries with Reader Models in Retrieval-Augmented Generation](https://arxiv.org/abs/2508.05909v1) | 2025-08-11 | reader 的表示可用于选择压缩摘要，目标不只是缩短上下文。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Mitigating Think-Answer Mismatch in LLM Reasoning Through Noise-Aware Advantage Reweighting](https://arxiv.org/abs/2508.05928v1) | 2025-08-11 | 对称二值标签翻转下，组内标准化可能放大观测少数的错误信号。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控噪声反例，不推广实际 verifier 误差或矫正规则 |
| [Bifrost-1: Bridging Multimodal LLMs and Diffusion Models with Patch-level CLIP Latents](https://arxiv.org/abs/2508.05954v1) | 2025-08-11 | 使用已有 CLIP patch 表示做接口，让自回归视觉分支与扩散细节解码分责。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Optimizing Prompt Sequences using Monte Carlo Tree Search for LLM-Based Optimization](https://arxiv.org/abs/2508.05995v1) | 2025-08-11 | 把有效的可执行反馈用于跨步骤选 prompt；收益必须同额结算搜索成本。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MathReal: We Keep It Real! A Real Scene Benchmark for Evaluating Math Reasoning in Multimodal Large Language Models](https://arxiv.org/abs/2508.06009v1) | 2025-08-11 | 同题图像配对与六种输入条件分开检查图像干扰、识别和答题。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Crisp Attention: Regularizing Transformers via Structured Sparsity](https://arxiv.org/abs/2508.06016v1) | 2025-08-11 | 固定任务上的注意力稀疏不必然降质，但 FLOPs proxy 也不代表已经获得运行加速。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Temporal Self-Rewarding Language Models: Decoupling Chosen-Rejected via Past-Future](https://arxiv.org/abs/2508.06026v1) | 2025-08-11 | 迭代 DPO 的正、负例不必同一代重采，历史负例可保持对比信号。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [InstantEdit: Text-Guided Few-Step Image Editing with Piecewise Rectified Flow](https://arxiv.org/abs/2508.06033v1) | 2025-08-11 | 反演与重生成之间可复用 latent，但需分别核原内容保持与可编辑性。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Fourier-VLM: Compressing Vision Tokens in the Frequency Domain for Large Vision-Language Models](https://arxiv.org/abs/2508.06038v1) | 2025-08-11 | 视觉 token 可按频率压缩而非只按位置删减，但投影器需要适配新表示。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DP-LLM: Runtime Model Adaptation with Dynamic Layer-wise Precision Assignment](https://arxiv.org/abs/2508.06041v1) | 2025-08-11 | 运行期按层输入的局部误差代理选权重位宽，异步分支可用先前残差；选择有代价。 2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 多精度视图](../../../../books/part-05-inference-system/49-tensorrt-llm.md#多精度视图共享存储不共享自动验收资格)，[独立 POST 通过](../_sources/daily-20250812/REVIEW_HUME.md#dp-llm-ch49-独立-post通过) |
| [NEP: Autoregressive Image Editing via Next Editing Token Prediction](https://arxiv.org/abs/2508.06044v1) | 2025-08-11 | 任意位置的自回归训练可只重生成编辑 token；区域选择承担保护原图的责任。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ArchXBench: A Complex Digital Systems Benchmark Suite for LLM Driven RTL Synthesis](https://arxiv.org/abs/2508.06047v1) | 2025-08-11 | RTL 仿真功能通过仍可违反指定架构；架构通过也不验证时序、面积或流水线吞吐。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SwiftVideo: A Unified Framework for Few-Step Video Generation through Trajectory-Distribution Alignment](https://arxiv.org/abs/2508.06082v1) | 2025-08-11 | 极少步视频蒸馏将路径保持与单独的分布校正视作不同目标。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AdaptInfer: Adaptive Token Pruning for Vision-Language Model Inference with Dynamical Text Guidance](https://arxiv.org/abs/2508.06084v1) | 2025-08-11 | 逐层文本中间信号帮助决定视觉 token 保留，而不是只在输入时标固定优先级。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Bounding Distributional Shifts in World Modeling through Novelty Detection](https://arxiv.org/abs/2508.06096v1) | 2025-08-11 | latent 重构误差可作为规划代价，不能当作真状态或安全界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测仿真及权重反侧，无新增稳健控制不变量 |
| [You Don't Need Pre-built Graphs for RAG: Retrieval Augmented Generation with Adaptive Reasoning Structures](https://arxiv.org/abs/2508.06105v1) | 2025-08-11 | 请求侧 DAG 不必依赖预构建语料图，能把逻辑前置条件交给执行器。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 多跳计划](../../../../books/part-07-agent/76-rag.md#多跳计划必须保留依赖被剪分支与原文支持) |
| [SKATE, a Scalable Tournament Eval: Weaker LLMs differentiate between stronger ones using verifiable challenges](https://arxiv.org/abs/2508.06111v1) | 2025-08-11 | 按出题者自身答对概率筛题会改变题池构成；客观验题不解决这种选择偏差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AURA: Affordance-Understanding and Risk-aware Alignment Technique for Large Language Models](https://arxiv.org/abs/2508.06124v1) | 2025-08-11 | 逐步安全和连贯性应分别测，单一质量信号用途不足。 2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [Less is More: Selective Reflection for Compatible and Efficient Knowledge Distillation in Large Language Models](https://arxiv.org/abs/2508.06135v1) | 2025-08-11 | 蒸馏数据是否适合学生应从学生当前误差看，给定难度分布可决定课程。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SDEval: Safety Dynamic Evaluation for Multimodal Large Language Models](https://arxiv.org/abs/2508.06142v1) | 2025-08-11 | 模型安全排名受测试分布版本影响，静态题集不能充当跨输入形态的认证。 2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [Fewer Denoising Steps or Cheaper Per-Step Inference: Towards Compute-Optimal Diffusion Model Deployment](https://arxiv.org/abs/2508.06160v1) | 2025-08-11 | 在每步开销和去噪步数都能改变时，以相同算量比较质量，而不是固定步数争先。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Comparing Knowledge Injection Methods for LLMs in a Low-Resource Regime](https://arxiv.org/abs/2508.06178v1) | 2025-08-11 | 小数据更新与 RAG 应在新事实和无关任务上双测。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Affordance-R1: Reinforcement Learning for Generalizable Affordance Reasoning in Multimodal Large Language Model](https://arxiv.org/abs/2508.06206v1) | 2025-08-11 | 感知目标和动作语义分开奖励，生成的视觉支撑仍不是动作执行资格。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Overconfidence in LLM-as-a-Judge: Diagnosis and Confidence-Driven Solution](https://arxiv.org/abs/2508.06225v1) | 2025-08-11 | 区分全局正确率与高置信放行区间的正确率；汇总裁判意见不能取代校准。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 校准与放行阈值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [In-Training Defenses against Emergent Misalignment in Language Models](https://arxiv.org/abs/2508.06249v1) | 2025-08-11 | 防御评价须分安全、良性任务效用、拒误及局部连贯度。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：局部连贯度限原台架，不写诱因或防御保证 |
| [SIFThinker: Spatially-Aware Image Focus for Visual Reasoning](https://arxiv.org/abs/2508.06259v1) | 2025-08-11 | 把区域反馈放入推理轨迹，使后续步骤可以修正空间关注，而不是一次性裁图。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [ADPro: a Test-time Adaptive Diffusion Policy for Robot Manipulation via Manifold and Initial Noise Constraints](https://arxiv.org/abs/2508.06266v1) | 2025-08-11 | 扩散动作采样既可约束去噪方向，也可用粗配准确定初始化，而不改原策略训练。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [M2IO-R1: An Efficient RL-Enhanced Reasoning Framework for Multimodal Retrieval Augmented Multimodal Generation](https://arxiv.org/abs/2508.06328v1) | 2025-08-11 | 文本回答与插图选位可分配给不同的模型，插图质量需单独评估。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Beyond Prompt-Induced Lies: Investigating LLM Deception on Benign Prompts](https://arxiv.org/abs/2508.06361v1) | 2025-08-11 | 复杂问法与简化问法之间的输入层不一致可作为审计线索，不是访问内在意图。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Sample-efficient LLM Optimization with Reset Replay](https://arxiv.org/abs/2508.06412v1) | 2025-08-11 | 初始策略样本混入、周期参数 reset、preference/SFT 联合目标分别计；高复用可退化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：组合配方未隔离新的持久机制或等预算净益 |
| [CLIPin: A Non-contrastive Plug-in to CLIP for Multimodal Semantic Alignment](https://arxiv.org/abs/2508.06434v1) | 2025-08-11 | 保留全局对比目标，同时通过共享 pre-projector 兼容跨模态的非对比分支。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LLM Unlearning using Gradient Ratio-Based Influence Estimation and Noise Injection](https://arxiv.org/abs/2508.06467v1) | 2025-08-11 | 分离遗忘与保留样本的敏感性以缩小更新区域；性能下降不等不可恢复。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 Unlearning Release](../../../../books/part-06-ai-infrastructure/72-security.md#unlearning-release-要测试跨语言迁移可逆性与未知-trigger-family) |
| [GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models](https://arxiv.org/abs/2508.06471v1) | 2025-08-11 | 本次新增的是 4.5 文本报告中可审阅的训练对照，不是 07-28 模型再发布。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Post-training for Efficient Communication via Convention Formation](https://arxiv.org/abs/2508.06482v1) | 2025-08-11 | 历史已共识的参照可以更短；应同时验对方是否仍理解，而不是以字数作为唯一目标。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Effective Training Data Synthesis for Improving MLLM Chart Understanding](https://arxiv.org/abs/2508.06492v1) | 2025-08-11 | 图表合成把数据相关性、视觉多样性和 QA 过滤分开，影响跨来源图表理解。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [LightSwitch: Multi-view Relighting with Material-guided Diffusion](https://arxiv.org/abs/2508.06494v1) | 2025-08-11 | 在去噪步之间改变共组视图，扩展小批注意力的交互机会，不一次读全视图。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：未隔离逐步重分组收益或物理一致性 |

## 4. 证据与知识整合

### [KnapFormer: An Online Load Balancer for Efficient Diffusion Transformers Training](https://arxiv.org/abs/2508.06001v1)

v1 §3、§4 Table 1 与 §5：对固定 compute bag 按校准负载落位，再在袋内做序列切分。32×H100、FLUX 12B 的合成流对照只计前反向，不含完整优化器步骤；混合流受益，部分较均匀配置反而变慢，不能拆算成独立落位或切分收益。已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#长上下文训练负载不能只按-token-数均衡)已区分有界 pool/SP、样本重排和双向通信成本，不把固定 bag 实验另立主线。[标准证据](../_sources/daily-20250812/EVIDENCE.md#250806001)。

### [SlimInfer: Accelerating Long-Context LLM Inference via Dynamic Token Pruning](https://arxiv.org/abs/2508.06447v1)

v1 §§4–5 的窄差额是活动块变化不大就沿用旧读集，差异大再发起 KV 换入换出；KV 可回读不等于删去的 hidden state 可恢复。[Ch43 Hybrid Block](../../../../books/part-05-inference-system/43-prefill.md#hybrid-block让稀疏决策穿过后续算子)已分候选保留与物理驻留。仅报告活动块策略：单 RTX 4090 上 32k 与 8k 的异步增量不同，不证无损、连续批收益或尾延迟。[标准证据](../_sources/daily-20250812/EVIDENCE.md#250806447)。

### [GLM-4.5V 正式发布](https://huggingface.co/zai-org/GLM-4.5V/blob/dcfb7bf54956979f976ac702314add8c02b884fd/README.md)

作者 News、固定卡、Hub API 提交与同 SHA 的模板支持当日正式发布和同一制品的模式开关；关闭时改变提示序列化，不换模型权重。08-10 上传不证明匿名公开，随后论文不补入当日。 [发布证据](../_sources/daily-20250812/EVIDENCE.md#glm-45v)；`MULTIMODAL-REPRESENTATION` Ch23 仅报告，不采用榜单、训练配方、性能归因或生产部署断言。

### [llama.cpp b6124–b6134 当窗更改](https://github.com/ggml-org/llama.cpp/releases/tag/b6134)

Hume 实读两份[本地官方补丁](../_sources/daily-20250812/EVIDENCE.md#llamacpp-本地原件交接)：b6129/#15226 的通配删除遍历物理 stream，指定序列仍按映射并保位置过滤；只有新空槽早于该 stream 原搜索起点时才前移。b6131/#15238 未显式给值沿用配置，合法请求值决定本次响应投影，流式兼容路径读取同一有效值，不是生成策略开关。其余版本只记 release 事实；网页 Files 的失败不改写为访问成功。仅报告，不推设备回归、物理回收或生产保证。

### [Towards Pareto Optimal Throughput in Small Language Model Serving](https://arxiv.org/abs/2404.03353v3)

目标 v3 图 6/7 恢复利用率 % 与功耗 W 的对应，未引入新的测量。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#240403353v3)；已有覆盖：`INFER-SCHEDULING` [Ch56 目标函数](../../../../books/part-05-inference-system/56-inference-scheduling.md#目标函数不止吞吐)。

### [Topic Over Source: The Key to Effective Data Mixing for Language Models Pre-training](https://arxiv.org/abs/2502.16802v3)

v2 已有 RegMix、Temperature 的主题/来源双轴配对；v3 新增 PerfRe、DoReMi 和 3.3B RegMix 放大试验，1.3B 均值方向也不能掩去 Temperature 常识切片 45.47→44.96。[Ch27](../../../../books/part-04-training-system/27-data.md#data-mixture-应先被当作交互实验而不是比例预测)已要求对目标、optimizer 与各切片作配对对照。仅报告 v3 扩展的条件，不推统一采用 topic 分桶。[必要域证据](../_sources/daily-20250812/EVIDENCE.md#250216802v3)。

### [SuperRL: Reinforcement Learning with Supervision to Boost Language Model Reasoning](https://arxiv.org/abs/2506.01096v2)

v2 以同题 rollout 的成功信号决定是否加监督；Table 2 的 HiTab 同域切片，SuperRL 18.47、SFT+RL 38.64。只保一次答对不足以退出监督的反例，不把 v1/v2 不同设置的分数当同配置退化，也不从同域外推到全部迁移。[Ch33](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-不等于每个样本都可学习)已有 verifier 与训练资格分责，故仅报告。[必要域证据](../_sources/daily-20250812/EVIDENCE.md#250601096v2)。

### [LLM Serving Optimization with Variable Prefill and Decode Lengths](https://arxiv.org/abs/2508.06133v1)

已知输出长度的常数比是数学模型结论；Vidur 对话/摘要混合模拟不是线上回归。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806133)；已有覆盖：`INFER-SCHEDULING` [Ch56 当前能放下，不等于未来可完成](../../../../books/part-05-inference-system/56-inference-scheduling.md#当前能放下不等于未来可完成)。

### [ArchRAG: Attributed Community-based Hierarchical Retrieval-Augmented Generation](https://arxiv.org/abs/2502.09891v3)

v3 删除摘要中的生产部署宣称，不再用旧摘要为线上落地提供依据。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250209891v3)；仅报告。

### [Query-Aware Graph Neural Networks for Enhanced Retrieval-Augmented Generation](https://arxiv.org/abs/2508.05647v1)

检索先用向量召回，再以 query-aware 图关系调整候选分数。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805647)；仅报告。

### [OmniBench-RAG: A Multi-Domain Evaluation Platform for Retrieval-Augmented Generation Tools](https://arxiv.org/abs/2508.05650v1)

Table I 同一 Qwen 加 RAG 后，数学准确率 76.9%→51.3%、效率代理 1.1181；文化准确率 51.1%→68.2%、代理 0.6403。代理加权汇总响应时间与两类内存指标，不能当实测服务耗时；不推广为所有域的因果。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805650)；仅报告。

### [Risk Analysis Techniques for Governed LLM-based Multi-Agent Systems](https://arxiv.org/abs/2508.05687v1)

单 Agent 通过不蕴含组合通过，系统验收应检查阶段间证据能否外推。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805687)；仅报告。

### [WebWatcher: Breaking New Frontiers of Vision-Language Deep Research Agent](https://arxiv.org/abs/2508.05748v1)

给多模态工具轨迹做 SFT 冷启，再以闭环反馈训练，测试视觉检索而不只是文本问答。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805748)；仅报告。

### [Human-like fleeting memory improves language learning but impairs reading time prediction in transformer language models](https://arxiv.org/abs/2508.05803v1)

改变短时记忆约束可以使语言建模和人类行为拟合反向。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805803)；仅报告。

### [NanoCodec: Towards High-Quality Ultra Fast Speech LLM Inference](https://arxiv.org/abs/2508.05835v1)

降低 codec 帧率减少 AR 步，但在码率、量化深度、因果性下重建质量和 TTS 质量不同。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805835)；仅报告。

### [Planning Agents on an Ego-Trip: Leveraging Hybrid Ego-Graph Ensembles for Improved Tool Retrieval in Enterprise Task Planning](https://arxiv.org/abs/2508.05888v1)

工具描述的相似度召回之外，可用一跳依赖关系提高工具集合召回。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805888)；已有覆盖：`AGENT-TOOL-CALLING` [Ch78 工具检索的集合依赖](../../../../books/part-07-agent/78-tool-calling.md#工具检索需要表达集合依赖而不只是独立相关性)。

### [ETTA: Efficient Test-Time Adaptation for Vision-Language Models through Dynamic Embedding Updates](https://arxiv.org/abs/2508.05898v1)

递推 class 表示把更多测试样本纳入适配，不为每项保留一条缓存。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805898)；仅报告。

### [HOLODECK 2.0: Vision-Language-Guided 3D World Generation with Editing](https://arxiv.org/abs/2508.05899v1)

实体制品和空间约束拆开后，编辑场景不必整图生成。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805899)；仅报告。

### [The Fourth State: Signed-Zero Ternary for Stable LLM Quantization (and More)](https://arxiv.org/abs/2508.05905v1)

相同前向数值的两个零编码可承载训练时不同的代理梯度信息。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805905)；仅报告。

### [Spectrum Projection Score: Aligning Retrieved Summaries with Reader Models in Retrieval-Augmented Generation](https://arxiv.org/abs/2508.05909v1)

reader 的表示可用于选择压缩摘要，目标不只是缩短上下文。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805909)；仅报告。

### [Mitigating Think-Answer Mismatch in LLM Reasoning Through Noise-Aware Advantage Reweighting](https://arxiv.org/abs/2508.05928v1)

仅报告独立、固定率的对称二值翻转下，组内极端比例可能把标签噪声形成的少数信号放大。注入噪声不是实际 verifier 的错误人口；重权不恢复真标签，top-3 checkpoints 也不是三次独立种子。[Ch33 组内耦合](../../../../books/part-04-training-system/33-grpo.md#group-relative-gradient-不是独立样本均值)已区分共享 baseline、verifier 与可学习性，不新增通用噪声矫正规则。[必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805928)。

### [Bifrost-1: Bridging Multimodal LLMs and Diffusion Models with Patch-level CLIP Latents](https://arxiv.org/abs/2508.05954v1)

使用已有 CLIP patch 表示做接口，让自回归视觉分支与扩散细节解码分责。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805954)；仅报告。

### [Optimizing Prompt Sequences using Monte Carlo Tree Search for LLM-Based Optimization](https://arxiv.org/abs/2508.05995v1)

把有效的可执行反馈用于跨步骤选 prompt；收益必须同额结算搜索成本。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250805995)；仅报告。

### [MathReal: We Keep It Real! A Real Scene Benchmark for Evaluating Math Reasoning in Multimodal Large Language Models](https://arxiv.org/abs/2508.06009v1)

Table 1 的 2,000 道题中，1,255 道有同题实拍/干净图配对，745 道仅有实拍。Fig.5 是所选 175 对的比较，不是随机分配干扰。六种输入条件另区分模型生成的题干与图形描述、人工真值对应项，不把识别差距直接归给推理。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806009)；仅报告。

### [Crisp Attention: Regularizing Transformers via Structured Sparsity](https://arxiv.org/abs/2508.06016v1)

固定任务上的注意力稀疏不必然降质，但 FLOPs proxy 也不代表已经获得运行加速。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806016)；仅报告。

### [Temporal Self-Rewarding Language Models: Decoupling Chosen-Rejected via Past-Future](https://arxiv.org/abs/2508.06026v1)

迭代 DPO 的正、负例不必同一代重采，历史负例可保持对比信号。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806026)；仅报告。

### [InstantEdit: Text-Guided Few-Step Image Editing with Piecewise Rectified Flow](https://arxiv.org/abs/2508.06033v1)

反演与重生成之间可复用 latent，但需分别核原内容保持与可编辑性。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806033)；仅报告。

### [Fourier-VLM: Compressing Vision Tokens in the Frequency Domain for Large Vision-Language Models](https://arxiv.org/abs/2508.06038v1)

视觉 token 可按频率压缩而非只按位置删减，但投影器需要适配新表示。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806038)；仅报告。

### [DP-LLM: Runtime Model Adaptation with Dynamic Layer-wise Precision Assignment](https://arxiv.org/abs/2508.06041v1)

校准分位数定阈值，运行时另估高低档局部输出差范数；最高档父权重仍驻留，同有效位宽的选择器增量不等相对 FP16 净速。`INFER-TENSORRT-LLM` [Ch49 多精度视图](../../../../books/part-05-inference-system/49-tensorrt-llm.md#多精度视图共享存储不共享自动验收资格) 的单段、两侧与出处已通过 [Hume 独立 POST](../_sources/daily-20250812/REVIEW_HUME.md#dp-llm-ch49-独立-post通过)，不代表 TensorRT-LLM 实装或设备验收。[必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806041)。

### [NEP: Autoregressive Image Editing via Next Editing Token Prediction](https://arxiv.org/abs/2508.06044v1)

任意位置的自回归训练可只重生成编辑 token；区域选择承担保护原图的责任。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806044)；仅报告。

### [ArchXBench: A Complex Digital Systems Benchmark Suite for LLM Driven RTL Synthesis](https://arxiv.org/abs/2508.06047v1)

§IV 的 pass@5 除语法和功能仿真外另查指定架构，例如功能正确的迭代电路不能替代指定的流水线。协议不验时序、面积或流水线吞吐；这里只核评价协议，未运行 RTL。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806047)；仅报告。

### [SwiftVideo: A Unified Framework for Few-Step Video Generation through Trajectory-Distribution Alignment](https://arxiv.org/abs/2508.06082v1)

极少步视频蒸馏将路径保持与分布校正分开；§4 的 61 帧是训练配置，Table 1 的 FVD 则按 64 帧计算。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806082)；仅报告。

### [AdaptInfer: Adaptive Token Pruning for Vision-Language Model Inference with Dynamical Text Guidance](https://arxiv.org/abs/2508.06084v1)

逐层文本中间信号帮助决定视觉 token 保留，而不是只在输入时标固定优先级。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806084)；仅报告。

### [Bounding Distributional Shifts in World Modeling through Novelty Detection](https://arxiv.org/abs/2508.06096v1)

latent 重构误差是在仿真规划中用的代价代理，不是真状态或不确定性上界。FleX 粒子切片中权重 0.125 的 CD 为 0.422，差于无惩罚的 0.391；不同环境的较优受测权重也不相同。[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout-只有经过校准才能进入控制)已有动力学 OOD、短 horizon 回退和状态代理边界；没有新增稳健控制不变量，故仅报告。[必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806096)。

### [You Don't Need Pre-built Graphs for RAG: Retrieval Augmented Generation with Adaptive Reasoning Structures](https://arxiv.org/abs/2508.06105v1)

请求侧 DAG 不必依赖预构建语料图，能把逻辑前置条件交给执行器。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806105)；已有覆盖：`AGENT-RAG` [Ch76 多跳计划](../../../../books/part-07-agent/76-rag.md#多跳计划必须保留依赖被剪分支与原文支持)。

### [SKATE, a Scalable Tournament Eval: Weaker LLMs differentiate between stronger ones using verifiable challenges](https://arxiv.org/abs/2508.06111v1)

Fig.5 在按出题者自身 `p(correct) > 0.55` 改变题池构成后才更明显地显示自偏好；Haiku 3.5 在 Fig.5(b) 过滤后无题。不能把这个条件性结果当成不经筛选的普遍偏差。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806111)；仅报告。

### [AURA: Affordance-Understanding and Risk-aware Alignment Technique for Large Language Models](https://arxiv.org/abs/2508.06124v1)

仅保防御评估的结论及失效边界，不采操作样本和复现。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806124)；仅报告。

### [Less is More: Selective Reflection for Compatible and Efficient Knowledge Distillation in Large Language Models](https://arxiv.org/abs/2508.06135v1)

蒸馏数据是否适合学生应从学生当前误差看，给定难度分布可决定课程。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806135)；仅报告。

### [SDEval: Safety Dynamic Evaluation for Multimodal Large Language Models](https://arxiv.org/abs/2508.06142v1)

仅保防御评估的结论及失效边界，不采操作样本和复现。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806142)；仅报告。

### [Fewer Denoising Steps or Cheaper Per-Step Inference: Towards Compute-Optimal Diffusion Model Deployment](https://arxiv.org/abs/2508.06160v1)

在每步开销和去噪步数都能改变时，以相同算量比较质量，而不是固定步数争先。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806160)；仅报告。

### [Comparing Knowledge Injection Methods for LLMs in a Low-Resource Regime](https://arxiv.org/abs/2508.06178v1)

小数据更新与 RAG 应在新事实和无关任务上双测。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806178)；仅报告。

### [Affordance-R1: Reinforcement Learning for Generalizable Affordance Reasoning in Multimodal Large Language Model](https://arxiv.org/abs/2508.06206v1)

感知目标和动作语义分开奖励，生成的视觉支撑仍不是动作执行资格。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806206)；仅报告。

### [Overconfidence in LLM-as-a-Judge: Diagnosis and Confidence-Driven Solution](https://arxiv.org/abs/2508.06225v1)

Table 4 的 Fuser 未一致胜出：相对各自 Self-Confidence 基线，DeepSeek-R1-0528 准确率下降且 ECE 上升，GPT-4o 准确率不变而 ECE 上升。保留高置信区间需同时看正确率与覆盖率的判断，不移植 TH-Score，也不把融合改进写成全局校准保证。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806225)；已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 校准与放行阈值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)。

### [In-Training Defenses against Emergent Misalignment in Language Models](https://arxiv.org/abs/2508.06249v1)

仅报告防御评价：原台架缓解了部分安全退化并保住部分良性任务效用，仍可能出现局部连贯度退化。连贯判定限原样本与评分门限，不能当作任务成功或安全认证。[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#fine-tuning-safety-repair-需要定位-update-signal而非只看领域标签)已将安全、良性效用和误拒分开；不写诱因、操作或跨模型保证。[必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806249)。

### [SIFThinker: Spatially-Aware Image Focus for Visual Reasoning](https://arxiv.org/abs/2508.06259v1)

把区域反馈放入推理轨迹，使后续步骤可以修正空间关注，而不是一次性裁图。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806259)；仅报告。

### [ADPro: a Test-time Adaptive Diffusion Policy for Robot Manipulation via Manifold and Initial Noise Constraints](https://arxiv.org/abs/2508.06266v1)

扩散动作采样既可约束去噪方向，也可用粗配准确定初始化，而不改原策略训练。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806266)；仅报告。

### [M2IO-R1: An Efficient RL-Enhanced Reasoning Framework for Multimodal Retrieval Augmented Multimodal Generation](https://arxiv.org/abs/2508.06328v1)

文本回答与插图选位可分配给不同的模型，插图质量需单独评估。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806328)；仅报告。

### [Beyond Prompt-Induced Lies: Investigating LLM Deception on Benign Prompts](https://arxiv.org/abs/2508.06361v1)

复杂问法与简化问法之间的输入层不一致可作为审计线索，不是访问内在意图。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806361)；仅报告。

### [Sample-efficient LLM Optimization with Reset Replay](https://arxiv.org/abs/2508.06412v1)

初始策略样本混入、周期性参数 reset、偏好/SFT 联合目标分别计；同为 8K 样本不等 reward model 和训练轮次相同，高复用的反退只限所测 DPO 数学配置。[Ch33 Replay](../../../../books/part-04-training-system/33-grpo.md#replay-是成本与分布的共同选择不是越新越好)已经管重复消费与过拟合成本；组合配方未分离出持久增量，按 Hume 仅报告。[必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806412)。

### [CLIPin: A Non-contrastive Plug-in to CLIP for Multimodal Semantic Alignment](https://arxiv.org/abs/2508.06434v1)

保留全局对比目标，同时通过共享 pre-projector 兼容跨模态的非对比分支。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806434)；仅报告。

### [LLM Unlearning using Gradient Ratio-Based Influence Estimation and Noise Injection](https://arxiv.org/abs/2508.06467v1)

分离遗忘与保留样本的敏感性以缩小更新区域；性能下降不等不可恢复。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806467)；已有覆盖：`PLATFORM-SECURITY` [Ch72 Unlearning Release](../../../../books/part-06-ai-infrastructure/72-security.md#unlearning-release-要测试跨语言迁移可逆性与未知-trigger-family)。

### [GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models](https://arxiv.org/abs/2508.06471v1)

本次新增的是 4.5 文本报告中可审阅的训练对照，不是 07-28 模型再发布。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806471)；仅报告。

### [Post-training for Efficient Communication via Convention Formation](https://arxiv.org/abs/2508.06482v1)

历史已共识的参照可以更短；应同时验对方是否仍理解，而不是以字数作为唯一目标。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806482)；仅报告。

### [Effective Training Data Synthesis for Improving MLLM Chart Understanding](https://arxiv.org/abs/2508.06492v1)

图表合成把数据相关性、视觉多样性和 QA 过滤分开，影响跨来源图表理解。 [必要域证据](../_sources/daily-20250812/EVIDENCE.md#250806492)；仅报告。

### [LightSwitch: Multi-view Relighting with Material-guided Diffusion](https://arxiv.org/abs/2508.06494v1)

在材料估计和重打光两段，每个去噪步重排小批的视图成员，避免固定组一直断开交互；作者消融比较有无材料与多视图，并非重分组对固定分组。约 2 分钟为 8×A6000 的受测配置，1 卡约 14 分钟，不授权跨设备提速、所有视图对闭合或物理正确。[标准证据与 Ch24 比较](../_sources/daily-20250812/EVIDENCE.md#250806494)；仅报告。

## 5. 缺口与下一步

- **本窗终态保留项**：独立日级验收通过，无剩余可执行本窗事项。以下保留项不用于正面证据，不进入 Books，不支持无遗漏断言；仅按指定重开条件复查受影响范围。
- **arXiv 原类止点**：完整 08-11 CS 总榜与 12 类有界探针已查；[原类切片](../_sources/daily-20250812/REVIEW_HUME.md#原类时点和具名分层)仅另恢复 `cs.PF` 的 08-11 段，1 条 2508.01694 为传统密码系统，与本项目无关。另 11 个主线类未恢复精确本日原类切片，不由总 CS 榜推断各类完整覆盖；仅精确 08-11 原类档案或具名主线新证可重开相应范围。
- **OpenReview Rank1 止点**：触发稿已做作者原件和精确版本判断；[Hume 的 `Pg0PAvbhGv` forum](../_sources/daily-20250812/REVIEW_HUME.md#2-日频与按需的实际边界)遇浏览验证后停止，未核论坛公开日。邻版 arXiv 仅支持本次不另计，不替 forum 日期。只有经正常方式取得原论坛或官方带日期出版记录且能影响归属才重开；不重试，不影响其他版本。
- **隔离的历史覆盖**：Google Research pubs、Z.ai Research、MiniMax 历史切片未恢复到可逐日检查的状态；恢复点是本日实在日期列表或特定命中原件，而非重扫整月。Seed 英文论文与博客子流已据官方列表和具名正文补检。腾讯混元停止访问，无结果断言或继续请求。
- **窗外材料**：GLM-4.5 的 07-28 模型发布、GLM-4.5V 的 08-10 上传/可见性争议与 08-13 UTC 以后提交的 2507.01006v3 各与本日不同，不移归属。08-12 arXiv、b6135 仅作日期边界。

## 6. 复核

复核者：主会话和 Hume（非本日报作者）。
结论：通过

[首批准入校准通过](../_sources/daily-20250812/CALIBRATION.md#主会话独立校准)，实际核查 3 项拟收与 2 项代表性排除。原其余 51 项的作者审阅先于此校准，已[记录顺序偏差并复查同类项](../_sources/daily-20250812/CALIBRATION.md#实际顺序与作者复检)，不记为独立验收。

合并[主会话五项证据](../_sources/daily-20250812/INDEPENDENT_20261122_EVAL.md)与 [Hume 的 55 项处置核准](../_sources/daily-20250812/REVIEW_HUME.md#全-55-项最终处置通过)：55 项均有具名独立必要域记录，包含 LightSwitch 与 llama.cpp 两个限定片段；三处更正、22 条撤回资格已读回。DP-LLM 独立 POST 已通过，Books 合计 47 仅报告、7 已有覆盖、1 已整合。[独立整日报复核](../_sources/daily-20250812/REVIEW_HUME.md#08-12-独立-day通过2026-11-23-1519-0800)确认两处覆盖边界已实际写入，并核准完成。

机械检查：V3 报告校验通过，55 个候选表项与证据标题一一相符，本地链接与 diff 空白检查通过。
