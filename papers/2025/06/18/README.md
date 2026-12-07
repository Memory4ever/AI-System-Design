# Daily Research — 2025-06-18

**规范：** V3
**窗口：** 2025-06-17 ～ 2025-06-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T13:21:30+08:00

## 1. 结论

本窗处理 44 个唯一候选家族：42 项精确 v1、2 项重要修订。三个有代表性的结论：MoE 的等预算比较要同时控制权重容量、训练计算和数据曝光；Min-p 的优势不能从不等的调参机会或混合人评中推出；把 serving 的 KV 历史与模型权重从计算实例挪到共享池，可以松开 cache locality 对分发的约束，但真正的代价转移到了互联、缓存池与控制层，不是普遍的吞吐改进。

[Ch20](../../../../books/part-02-model/20-sampling.md) 和 [Ch21](../../../../books/part-02-model/21-moe.md) 的写入及日报差额均已独立复核。云上性能、公开权重和离线评价都不在本报告中冒充独立复现。Kimi-Dev 技术页已证于北京时间 6/16 部署；HF 精确权重第一次可公开访问的时间仍跨两个北京日，不计第二次发布。

## 2. 来源覆盖

[原始公告、查询及停点](../_sources/daily-20250618/DISCOVERY.md) 保存每日检查范围、分层排除和日期恢复证据。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research index 与 6/16–18 限期原始发布检索；API changelog 6/13–24。 | 已检查 | 当窗未见模型机制条目；不作全文历史目录无遗漏保证。 |
| SRC-ANTHROPIC | Research 及 6/16–18 的具名官方公告。 | 已检查 | SHADE 首作者公告 6/16，不计同族；6/18 技术稿不入窗。 |
| SRC-GOOGLE-AI | DeepMind、Publications 与 Gemini 作者开发者/Cloud release。 | 已检查 | 主公告 `2025-06-17T16:00:00Z` 为 BJT 6/18，开发者稿只有日期字段，不能覆盖这个界；Flash/Pro 同 preview，Flash-Lite 接口不作当窗证据。 |
| SRC-META-AI | Research 和历史搜索第 5 页的六月日期段。 | 已检查 | V-JEPA 2 初版 6/11；6/17 相关项目推广不新增模型机制。 |
| SRC-QWEN | Blog archive 六月及官方域日期限检。 | 已检查 | 未见本窗相关作者正文；不扫普通仓库更新。 |
| SRC-DEEPSEEK | 官方主页、R1、GitHub 组织及近窗 release。 | 已检查 | 0528 是较早模型变更；Huawei 实现非同一来源事件。 |
| SRC-MOONSHOT | 官方博客/GitHub、Kimi-Dev Pages 成功部署记录、HF 两条固定历史树与公开讨论。 | 受阻 | 技术页 BJT 6/16 已确认；相同精确权重首次公开可下载的日期仍不能固定 6/16 或 6/17；见 §5。 |
| SRC-TENCENT-HUNYUAN | 沿用户指令停止，未访问或另找替代。 | 受阻 | 授权内不再查，不作零命中。 |
| SRC-ZAI | Research 首查，GLM-4/官方 release notes 回溯六月附近。 | 已检查 | 未见 6/17 第一方新事件；目录无该日独立静态快照。 |
| SRC-BYTEDANCE-SEED | Research、Public Papers、模型目录；SeedVR2 的具名 artifact 差额。 | 已检查 | 未把普通封装变更、模型名日期或 6/25 作者报告算新研究。 |
| SRC-BAIDU-ERNIE | ERNIE 技术博客及 repo 的临近发布。 | 已检查 | ERNIE 4.5 开源公告 6/30，不入窗。 |
| SRC-XIAOMI-MIMO | MiMo site、MiMo-VL 作者 repo 与具名论文。 | 已检查 | 未见当窗新技术事件；不扫逐 commit。 |
| SRC-MINIMAX | 双语 Research、GitHub、Agent Tech Blog；精确 M1 技报与 arXiv v1 比对；Hailuo 02 正式长稿定点。 | 已检查 | M1 同族资料归前窗；不因 arXiv 日期新计。 |
| SRC-ARXIV | 官方 6/17 CS 公告 New/Cross/Replacement，十二分类的主题切片，DataCite 第 1/2 页与 HF Papers 当日页辅助查漏。 | 已检查 | 1610 是宽公告条目数，不是项目命中或逐篇审阅数；历史精确 v1 才能承载结论。 |
| SRC-OPENREVIEW | 按需：Min-p 纠偏触发，只核 [ICLR 原论文附件](https://openreview.net/notes/edits/attachment?id=euw2SiuGbu&name=pdf) 与 [原作者 arXiv v6](https://arxiv.org/html/2407.01082v6) 的 §6/C.1–2。 | 已检查 | forum 页不可达，已有作者附件与 v6；不用后来 revision 作为当窗发布，也不扩大到同会议其他原件。 |
| 补检：[HF Papers / DataCite](https://huggingface.co/api/daily_papers?date=2025-06-17) | 仅名字、身份、版本、漏项线索；DataCite 以原查询两个完整页停。 | 已检查 | HF 收录日、提交日、DOI 登记均不替代原始公告或论文方法。 |
| 表外：[NVIDIA](https://huggingface.co/nvidia/AceReason-Nemotron-1.1-7B) | 只核 AceReason 1.1 的固定 weights/card 对照 arXiv 官方公开。 | 已检查 | 作者地区日期与 artifact UTC 单列；不开展 NVIDIA 全站扫描。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Serving Large Language Models on Huawei CloudMatrix384](https://arxiv.org/abs/2506.12708v1) | 2025-06-17 | 共享缓存第三逻辑角色与 UB EP320 联动，改变 request placement 与通信预算。 3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) 的共享 KV 角色与联合放置；同池权重与 EP320 是本地实例 |
| [Can Mixture-of-Experts Surpass Dense LLMs Under Strictly Equal Resources?](https://arxiv.org/abs/2506.12119v1) | 2025-06-17 | 总非词表参数与训练 FLOPs 匹配后，以重复曝光而非新增语料控制唯一数据。 3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#expert-数量改变后超参数也需要架构身份) |
| [Turning Down the Heat: A Critical Analysis of Min-p Sampling in Language Models](https://arxiv.org/abs/2506.13681v1) | 2025-06-17 | 复核原人评和同规模超参搜索，推翻已有证据足以确立 Min-p 优势的判断。 3 + 1 + 3 = 7 | 深入完成 | 整合：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#top-p按累计概率动态截断) |
| [HarMoEny: Efficient Multi-GPU Inference of MoE Models](https://arxiv.org/abs/2506.12417v1) | 2025-06-17 | 保持 expert 身份，把 straggler 等待换成 token 分出与 host expert 预取。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限运行时对照 |
| [Performance Plateaus in Inference-Time Scaling for Text-to-Image Diffusion Without External Models](https://arxiv.org/abs/2506.12633v1) | 2025-06-17 | 不引入额外在线选噪模型时，增大内部 loss 搜索预算未带来稳定终端增益。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部平台曲线 |
| [Why Do Some Inputs Break Low-Bit LLM Quantization?](https://arxiv.org/abs/2506.12044v1) | 2025-06-17 | 多种 weight-only 方法在同一输入上共退，反侧指向后部残差/gate 而非单一量化器。 3 + 1 + 2 = 6 | 标准完成 | 仅报告：受限诊断 |
| [MARché: Fast Masked Autoregressive Image Generation with Cache-Aware Attention](https://arxiv.org/abs/2506.12035v1) | 2025-06-17 | 用有界刷新换双向注意力的可缓存性，不盲用 AR 冻结整段历史。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部操控；Ch45 已区分 refresh frontier 与精确 KV |
| [The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason](https://arxiv.org/abs/2506.12286v1) | 2025-06-17 | 只看 issue 文本猜路径，并加入同仓新题/外仓/显式路径对照，暴露单一 SWE 分数的可混杂性。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#dataset-是受治理的评估资产) |
| [Is your batch size the problem? Revisiting the Adam-SGD gap in language modeling](https://arxiv.org/abs/2506.12543v1) | 2025-06-17 | 同等调参后用固定 token 和固定步数两轴拆 Adam–SGD 优势。 3 + 1 + 2 = 6 | 标准完成 | 仅报告：受限模型和 optimizer 配方 |
| [Speech-Language Models with Decoupled Tokenizers and Multi-Token Prediction](https://arxiv.org/abs/2506.12537v1) | 2025-06-17 | 拆语音 codec 表示与全局 LM 步长，让单 hidden 拆成多个不同码本 token。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限实现 |
| [An Empirical Study of LLM-as-a-Judge: How Design Choices Impact Evaluation Reliability](https://arxiv.org/abs/2506.13639v1) | 2025-06-17 | 把 rubric/reference、采样聚合、额外 CoT 拆开做人评对照。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：两套 judge/题集的对照 |
| [Scaling Test-time Compute for LLM Agents](https://arxiv.org/abs/2506.12928v1) | 2025-06-17 | 把 agent 扩量拆为候选生成、选择与反思触发，定位同题探索与最终交付的差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部评测 |
| [Strategic Scaling of Test-Time Compute: A Bandit Learning Approach](https://arxiv.org/abs/2506.12721v1) | 2025-06-17 | 把跨 query 固定并发扩量变为按已见信息在共同 sample budget 内再分配。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部计算分配 |
| [Steering LLM Thinking with Budget Guidance](https://arxiv.org/abs/2506.13752v1) | 2025-06-17 | 用剩余长度分布引导每步而非到边界时截断，推理预算成为软条件。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：已有长度预测型 controller 主线 |
| [A Technical Study into Small Reasoning Language Models](https://arxiv.org/abs/2506.13404v1) | 2025-06-17 | 0.5B 下不同 SFT/KD/RL 顺序出现训练不收敛和答案抽取率差异。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：尺度/训练材料受限 |
| [DDiT: Dynamic Resource Allocation for Diffusion Transformer Model Serving](https://arxiv.org/abs/2506.13497v1) | 2025-06-17 | DiT/VAE 的 DoP–resolution 曲线不同，把资源调整移到 denoise step 边界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限服务器配置；Ch55 已有 Diffusion 角色切分 |
| [Mixture of Weight-shared Heterogeneous Group Attention Experts for Dynamic Token-wise KV Optimization](https://arxiv.org/abs/2506.13541v1) | 2025-06-17 | 把 KV 预算从保留/丢弃改为每个 token 可用的分组粒度，仍保时序位置。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限训练对照 |
| [EAQuant: Enhancing Post-Training Quantization for MoE Models via Expert-Aware Optimization](https://arxiv.org/abs/2506.13329v1) | 2025-06-17 | 将 PTQ 失败拆为 expert 覆盖、平滑与 router 稳定三个约束。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练/校准侧结果 |
| [FlexQuant: A Flexible and Efficient Dynamic Precision Switching Framework for LLM Quantization](https://arxiv.org/abs/2506.12024v1) | 2025-06-17 | 不只静态选位宽，按层与生成阶段为已备表示调度切换。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 Llama/LongWriter 评估 |
| [Multipole Attention for Efficient Long Context Reasoning](https://arxiv.org/abs/2506.13059v1) | 2025-06-17 | 精确读取重要 KV、其余聚簇近似；聚类还要能在线接入新生成 token。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部精度与 attention kernel |
| [Flexible-length Text Infilling for Discrete Diffusion Models](https://arxiv.org/abs/2506.13579v1) | 2025-06-17 | 把填空位置和长度一起交给去噪，避免先拿到真边界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限语料和长度 |
| [Stream-Omni: Simultaneous Multimodal Interactions with Large Language-Vision-Speech Model](https://arxiv.org/abs/2506.13642v1) | 2025-06-17 | 将视觉互补条件和语音文本对应分别放在序列与层维接口。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限的表示融合实现 |
| [What Matters in Learning from Large-Scale Datasets for Robot Manipulation](https://arxiv.org/abs/2506.13536v1) | 2025-06-17 | 控制演示的视角、空间和动作变化，与目标任务对齐后再决定收集或检索。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限操作与检索协议 |
| [CEED-VLA: Consistency Vision-Language-Action Model with Early-Exit Decoding](https://arxiv.org/abs/2506.13725v1) | 2025-06-17 | 让 Jacobi action token 解码通过蒸馏和早退减少空耗迭代。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：闭环动作由既有 Ch26 owner 约束 |
| [Block-wise Adaptive Caching for Accelerating Diffusion Policy](https://arxiv.org/abs/2506.13456v1) | 2025-06-17 | 按块分配刷新预算时不能独立调度：下游刷新读到陈旧上游可放大误差，需协调。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部 diffusion policy 实验 |
| [AutoVLA: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning](https://arxiv.org/abs/2506.13757v1) | 2025-06-17 | 离散轨迹 token 与快慢推理模式共享 AR 骨干，分开核可行性、成功和开销。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者公开测试边界 |
| [What Happens During the Loss Plateau? Understanding Abrupt Learning in Transformers](https://arxiv.org/abs/2506.13688v1) | 2025-06-17 | 用 attention 干预把平台期中的潜在进度与 observable loss 分开。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控算法任务和自然语料旁证 |
| [Diagnosing and Improving Diffusion Models by Estimating the Optimal Loss Value](https://arxiv.org/abs/2506.13763v1) | 2025-06-17 | excess loss 与噪声条件下不可消下限分开，改变噪声 bin 等额取样的设计。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限估计器与训练族 |
| [Two heads are better than one: simulating large transformers with small ones](https://arxiv.org/abs/2506.12220v1) | 2025-06-17 | 把长注意力分段的可模拟性写成带最坏/结构化条件的 oracle 复杂度。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件性理论边界 |
| [SeqPE: Transformer with Sequential Position Encoding](https://arxiv.org/abs/2506.13277v1) | 2025-06-17 | 把多维位置从查表改成可学习符号序列，并用两类约束测试外推。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部位置表示 |
| [QiMeng-Attention: SOTA Attention Operator is generated by SOTA Attention Algorithm](https://arxiv.org/abs/2506.12355v1) | 2025-06-17 | 通过 TL 隔开 tile/依赖计划与 GPU 后端翻译，改变让模型直接写 kernel 的搜索空间。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限算子与平台 |
| [MaskPro: Linear-Space Probabilistic Learning for Strict (N:M)-Sparsity on Large Language Models](https://arxiv.org/abs/2506.12876v1) | 2025-06-17 | 按组采无替换稀疏 mask，参数量不再随合法组合枚举。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：mask 形成阶段 |
| [Automatic Expert Discovery in LLM Upcycling via Sparse Interpolated Mixture-of-Experts](https://arxiv.org/abs/2506.12597v1) | 2025-06-17 | 用带约束的共享稀疏子集和 per-instance 软插值取代复制式专家拆分。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定后训练实现 |
| [AdaLRS: Loss-Guided Adaptive Learning Rate Search for Efficient Foundation Model Pretraining](https://arxiv.org/abs/2506.13274v1) | 2025-06-17 | 用斜率作上线试探而不是整倍投 proxy sweep；收敛须遵守局部模型假设。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限训练目标与实验 |
| [Prefix-Tuning+: Modernizing Prefix-Tuning through Attention Independent Prefix Data](https://arxiv.org/abs/2506.13674v1) | 2025-06-17 | 把 prefix 的归一化竞争从原 attention head 解耦，保留独立分支。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 PEFT 对照 |
| [BOW: Bottlenecked Next Word Exploration](https://arxiv.org/abs/2506.13502v1) | 2025-06-17 | 用 frozen judge 的后继 token 恢复反馈来训练推理瓶颈而非直接预测 token。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部续训设置 |
| [How to Train a Model on a Cheap Cluster with Low Cost using Block Coordinate Descent](https://arxiv.org/abs/2506.12037v1) | 2025-06-17 | 层块轮换更新和固定块预前向改变低显存、弱通信集群的可训练路径。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限集群和训练对照 |
| [Native Visual Understanding: Resolving Resolution Dilemmas in Vision-Language Models](https://arxiv.org/abs/2506.12776v1) | 2025-06-17 | 把分辨率/纵横比需求做成评价分层，再测 native res 与 resize/crop。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部表示—评价对照 |
| [LTRR: Learning To Rank Retrievers for LLMs](https://arxiv.org/abs/2506.13743v1) | 2025-06-17 | 用下游答案效用作为召回器排序监督，不靠单独 retrieval 分数。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限合成/挑战集对照 |
| [OpenUnlearning: Accelerating LLM Unlearning via Unified Benchmarking of Methods and Metrics](https://arxiv.org/abs/2506.12618v1) | 2025-06-17 | 将 metric 本身的误报/敏感性纳入 unlearning 评估，不把分数下降当已遗忘。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部指标和 benchmark 权限 |
| [AceReason-Nemotron 1.1: Advancing Math and Code Reasoning through SFT and RL Synergy](https://arxiv.org/abs/2506.13284v1) | 2025-06-17 | 把 SFT prompt 数/每 prompt responses 与 RL 初始化温度的交互拉成受控比较。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：Qwen2.5 7B 后训练配方 |
| [Speeding up Speculative Decoding via Sequential Approximate Verification](https://arxiv.org/abs/2502.04557v2) | 2025-06-17 | 重要修订 v2：较 [v1](https://arxiv.org/abs/2502.04557v1) 新增轻量 verifier 的跨任务/模型对照与覆盖 quality–latency–FLOPs 的比较；不重复评分。 | 深入完成 | 仅报告：既有近似 verifier 的有限迁移证据 |
| [FlatQuant: Flatness Matters for LLM Quantization](https://arxiv.org/abs/2410.09426v3) | 2025-06-17 | 重要修订 v3：较 [v2](https://arxiv.org/abs/2410.09426v2) 新增按输入/KV 长度分层的时延数据和 affine 作用范围讨论；不重复评分。 | 深入完成 | 仅报告：已知 4-bit 路径的局部部署边界 |
| [Attribution-guided Pruning for Compression, Circuit Discovery, and Targeted Correction in LLMs](https://arxiv.org/abs/2506.13727v1) | 2025-06-17 | 相同稀疏率的通用压缩结果不能代理任务回路定位，需拆开指标、比较单位和参考集。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部压缩和归因对照，不作为安全或部署证明 |

## 4. 证据与知识整合

全部选择以 [6/17 官方公告的完整历史快照](https://web.archive.org/web/20250617131712id_/https://arxiv.org/list/cs/new) 为本窗事件依据；v1 使用 New，修订用 Replacement 中固定 HTML 版本。材料、评估分母与反侧的完整定位见 [作者证据记录](../_sources/daily-20250618/EVIDENCE.md)。论文未披露的生产 workload、precision、concurrency、SLO 不从其他实验补齐；本次未运行模型或 benchmark。

### [Serving Large Language Models on Huawei CloudMatrix384](https://arxiv.org/abs/2506.12708v1)

§4.1/4.4、§5.1–5.4：P/D 共享主机 DRAM 组成逻辑缓存池，分别服务历史 KV 和权重加载；与 EP32/320、microbatch 不能合并归因为一项收益。Ch55 已解释在 P/D 之外治理共享 KV、发布可见性及如何联合放置；其当前 Decode 与未来前缀两个 KV 消费方，不等这里 EMS 的 KV 与权重两类用途。后者及 UB/EP320 是日报内厂商实例，不外推到 H800/H100 或生产 SLO。

### [Can Mixture-of-Experts Surpass Dense LLMs Under Strictly Equal Resources?](https://arxiv.org/abs/2506.12119v1)

§5 固定 N/C 仍多用样本，§6 strict reuse 才锁定唯一数据；3B/7B 的部分 BPC 结果不授权通用激活率、真实成本和 SFT 收益。实际段落加入 N/C/唯一 D–重复曝光的控制边界。

### [Turning Down the Heat: A Critical Analysis of Min-p Sampling in Language Models](https://arxiv.org/abs/2506.13681v1)

§2–4 归回遗漏 baseline，分设置重新检验并控制多重比较；GSM8K 匹配超参搜索仍无普遍优势。Ch20 补相对最大值阈值与同预算比较，不说 Min-p 不可能在局部改善。

### [HarMoEny: Efficient Multi-GPU Inference of MoE Models](https://arxiv.org/abs/2506.12417v1)

§4–5：8×V100/NVLink，Switch128/Qwen；合成高 skew 与无 skew 方向不同。无 skew 的 Switch128 低于 FastMoE/FasterMoE，须量有用 prefetch、搬运并发及临时驻留，不用平均 TTFT 替代尾延迟。

### [Performance Plateaus in Inference-Time Scaling for Text-to-Image Diffusion Without External Models](https://arxiv.org/abs/2506.12633v1)

§3–4/Fig.1–3：SD1.5/2.1 两对象 prompt，10 seeds，N 是 loss evaluations；GPT-4o 只在离线判图。比较内部代理搜索/外部评价的角色，不推断任何扩散推理都应少算。

### [Why Do Some Inputs Break Low-Bit LLM Quantization?](https://arxiv.org/abs/2506.12044v1)

§3–5/Table 1–3：FineWeb 7B–70B、3/4-bit，相对高精度 NLL；局部 activation patch 恢复较好而仅恢复 gate weights 无效。保留难例切片，不把相关性作通用预测或压缩速度。

### [MARché: Fast Masked Autoregressive Image Generation with Cache-Aware Attention](https://arxiv.org/abs/2506.12035v1)

方法/Tab.1–4：按活跃与缓存 token 拆消费、刷新高相关旧条目；ImageNet-256 batch 128 为主，FID 和墙钟同时变化，不能说缓存精确等价。

### [The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason](https://arxiv.org/abs/2506.12286v1)

§3–4/Fig.4–5：路径分数是熟悉度探针，不能排除命名或分布差，不证明模型见过 exact task 或 patches。Ch66 已要求同库未曝光/独立任务分层、区分会话探针与成员证据，并保 confounder。

### [Is your batch size the problem? Revisiting the Adam-SGD gap in language modeling](https://arxiv.org/abs/2506.12543v1)

§2/Fig.1–5：160M 重扫 LR/momentum，小 batch 时 SGD-M 可接近 Adam；大 batch 与更少更新的分母不同。410M/1B 补强但不授权 frontier 全局 optimizer 更换。

### [Speech-Language Models with Decoupled Tokenizers and Multi-Token Prediction](https://arxiv.org/abs/2506.12537v1)

§2/Fig.1–2/Table 1–2：受控 TTS 上 codec 与 head 配置影响 WER/音色；更多并行输出不等语义与声纹完美可分，不把作者 decode 加速当端到端对话协议。

### [An Empirical Study of LLM-as-a-Judge: How Design Choices Impact Evaluation Reliability](https://arxiv.org/abs/2506.13639v1)

§3–4/Table 1–3：相关与一致性分开；重复平均有成本，明示 rubric 时 CoT 收益有限。不能把平均相关改进当同一次判分的随机性消失。

### [Scaling Test-time Compute for LLM Agents](https://arxiv.org/abs/2506.12928v1)

§3–5/Table 2–5：以 GPT-4.1/GAIA 验并行、串行、合并和轨迹多样性；Pass@K 不等在线 selector accuracy，不把不同工具调用量混成等成本。

### [Strategic Scaling of Test-Time Compute: A Bandit Learning Approach](https://arxiv.org/abs/2506.12721v1)

§3–5：半自适应选择与 uniform 在数学/代码同采样次数对照；困难集使用真值 oracle，coverage 不等部署准确率，同次数不等同 token 或费用。

### [Steering LLM Thinking with Budget Guidance](https://arxiv.org/abs/2506.13752v1)

§3–4：Gamma predictor 另训，base 固定；greedy math 与 OOD 检查只支持受测模型，不能把预估长度当硬上限或把 token 比率当延迟。

### [A Technical Study into Small Reasoning Language Models](https://arxiv.org/abs/2506.13404v1)

Table 1–3 区分正确、不可抽取和未收敛。结果支持小模型的 recipe 不自动继承较大模型配置，不是尺寸定律。

### [DDiT: Dynamic Resource Allocation for Diffusion Transformer Model Serving](https://arxiv.org/abs/2506.13497v1)

§3–4、§6：OpenSora 单机 8×H800 实验与模拟多机分开，调度增加 handoff 和 starvation 风险。按阶段 profile 并实测转移开销，不直接套 LLM P/D 或泛化 p99。

### [Mixture of Weight-shared Heterogeneous Group Attention Experts for Dynamic Token-wise KV Optimization](https://arxiv.org/abs/2506.13541v1)

Fig.2/Table 1–6：分组专家共享权重、显式路由和额外训练；同 KV budget 的质量对照不证现有内核可同速消费异构布局。

### [EAQuant: Enhancing Post-Training Quantization for MoE Models via Expert-Aware Optimization](https://arxiv.org/abs/2506.13329v1)

§3–4、表 1–5：三种 MoE 架构的 W4A4/W3A4 对照中，表 1–4 的 router 都为 W8A8。表 5 单独只在 OLMoE-7B 改 router 位宽以比较 router_align，不能扩为三种模型全程同低精度。V100/PyTorch 质量结果不验证低比特 serving kernel 或所有专家等价。

### [FlexQuant: A Flexible and Efficient Dynamic Precision Switching Framework for LLM Quantization](https://arxiv.org/abs/2506.12024v1)

§3–5/Table 1–2：KL/PPL proxy、备份权重和热路径转换都有费用；比较固定低/高精度，而非用一次端到端倍率证明任意低比特格式或服务。

### [Multipole Attention for Efficient Long Context Reasoning](https://arxiv.org/abs/2506.13059v1)

§3–5、§7：Qwen3-8B reasoning 质量与 A6000/A100 kernel 分账。近似失配、在线聚类与多租消息形状仍需端到端验收。

### [Flexible-length Text Infilling for Discrete Diffusion Models](https://arxiv.org/abs/2506.13579v1)

Fig.1–4/Table 2–5：OT 耦合保序，比较固定位置扩散和 NAR；padding/对齐方式是有效性条件，不证开放长链、KV 复用或无损生成。

### [Stream-Omni: Simultaneous Multimodal Interactions with Large Language-Vision-Speech Model](https://arxiv.org/abs/2506.13642v1)

§3/Table 1–5/App.D：视觉拼接、语音 CTC 与中间文本可见性，组合训练结果不保证用户可打断、完整双工或任意话轮延迟。

### [What Matters in Learning from Large-Scale Datasets for Robot Manipulation](https://arxiv.org/abs/2506.13536v1)

§4–5/Fig.4–5：MimicLabs 控因素与 DROID 真机 7 类任务，不把纹理低边际价值写成所有任务规律；仿真排名与真机效果分开。

### [CEED-VLA: Consistency Vision-Language-Action Model with Early-Exit Decoding](https://arxiv.org/abs/2506.13725v1)

§4.2/Table 1–5：区分 action-token、模型和 GPU 配置，早退强度上升可损成功率；不宣称保持 AR 解码分布或已验真实部署安全。

### [Block-wise Adaptive Caching for Accelerating Diffusion Policy](https://arxiv.org/abs/2506.13456v1)

§3.3–3.4、图 3、表 1–4：朴素分块使下游先刷新时读取上游陈旧结果并可能放大误差；统一刷新是对照，不是该错误的来源。方法将部分高误差上游的更新与下游联动，实证限 RTX4090D 和所测机器人任务的 3 seed 设置。不把动作生成阶段省计算当闭环控制周期保证。

### [AutoVLA: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning](https://arxiv.org/abs/2506.13757v1)

§3–4、表 1–3 与附 F.4 图 S10：规划动作可绕过 CoT。NAVSIM 的离线评估与 best-of-six oracle 条件不是部署选优，CARLA 是另列的 post-SFT 定性闭环场景；实际驾驶验收未由二者代证，不以语言解释给动作签安全约束。

### [What Happens During the Loss Plateau? Understanding Abrupt Learning in Transformers](https://arxiv.org/abs/2506.13688v1)

Fig.2–5：浅层 MWS 中 attention 进步、表示近共线和重复可早于跳变；Pythia/OLMo 观察是关联，不把浅层因果移到所有 LLM。

### [Diagnosing and Improving Diffusion Models by Estimating the Optimal Loss Value](https://arxiv.org/abs/2506.13763v1)

§2–5/Fig.1–3：EDM/FM、CIFAR/ImageNet 验训练权重设计，120M–1.5B 的拟合限定数据、分辨率、估计器；不把下界当 FID 标准。

### [Two heads are better than one: simulating large transformers with small ones](https://arxiv.org/abs/2506.12220v1)

§3–5 Theorems 3.4/3.5、4.1/4.2、5.1 区分最坏二次与分布/mask 条件下线性；oracle 调用数不说明真实 kernel 内存、通信或墙钟。

### [SeqPE: Transformer with Sequential Position Encoding](https://arxiv.org/abs/2506.13277v1)

方法及 Table IV：距离正则、OOD teacher 蒸馏的消融支持约束作用，不是任意维度完全无需归纳偏置或支持任意长度。

### [QiMeng-Attention: SOTA Attention Operator is generated by SOTA Attention Algorithm](https://arxiv.org/abs/2506.12355v1)

§3–4：CuTe 翻译与 A100/Turing 算子对照，shape、mask、baseline 版本不同；仅支持 IR 分工，不把局部 kernel TFLOPS/vanilla 倍率当整模型收益。

### [MaskPro: Linear-Space Probabilistic Learning for Strict (N:M)-Sparsity on Large Language Models](https://arxiv.org/abs/2506.12876v1)

§4–6：H100/A100 的 2:4/4:8 mask-learning 存储/质量，输出结构合规不保证已在目标 GPU 加速，仍需 runtime 支持和完整质量分账。

### [Automatic Expert Discovery in LLM Upcycling via Sparse Interpolated Mixture-of-Experts](https://arxiv.org/abs/2506.12597v1)

§3–4：3B/8B instruction-tuning、SNI/Tülu 受限对照；共享 mask/参数规模不等批间动态合并可高效部署。

### [AdaLRS: Loss-Guided Adaptive Learning Rate Search for Efficient Foundation Model Pretraining](https://arxiv.org/abs/2506.13274v1)

§2–3/App.C：凸性、噪声等条件不授全训练收敛保证，计额外试探及阶段重配成本，不能把局部搜索当作无需验证的训练配置。

### [Prefix-Tuning+: Modernizing Prefix-Tuning through Attention Independent Prefix Data](https://arxiv.org/abs/2506.13674v1)

§4–6：LLaMA2/Qwen2.5 的 IID/OOD 和 LoRA 多目标对照支持分支价值，不能当所有 LoRA 的统一替代或纯无成本推理。

### [BOW: Bottlenecked Next Word Exploration](https://arxiv.org/abs/2506.13502v1)

§3–4/Tables 2–4：训练人口筛选，冻结 judge 和 self-consistency 给结果归因设定边界，不能把一组 reasoning/next-word 分数用于替代通用 NTP。

### [How to Train a Model on a Cheap Cluster with Low Cost using Block Coordinate Descent](https://arxiv.org/abs/2506.12037v1)

§3–4：A100/A800/RTX4090 混合测试、2×25Gbps 链路，控制组与 BCD 的实际 GPU 数与并行策略有别，不外推作者成本倍率或同质量保证。

### [Native Visual Understanding: Resolving Resolution Dilemmas in Vision-Language Models](https://arxiv.org/abs/2506.12776v1)

§3–6：Qwen2-7B-Instruct 方案、8×A100、RC/SC 分测。提小字任务的局部优势不授任意长视觉序列预算、固定吞吐或统一选最大分辨率。

### [LTRR: Learning To Rank Retrievers for LLMs](https://arxiv.org/abs/2506.13743v1)

§4–6：AC 与 BEM 用作监督信号的结论不同，只有 AC 的部分对照有显著改善；同任务域以答案及证据支持分别复核，不自动外推。

### [OpenUnlearning: Accelerating LLM Unlearning via Unified Benchmarking of Methods and Metrics](https://arxiv.org/abs/2506.12618v1)

Fig.1/Table 1 与 evaluation：同框架对比 retrain、forget 与 retain，区分输出抑制、效用和协议一致性，非隐私保证，也不采风险任务的操作细节。

### [AceReason-Nemotron 1.1: Advancing Math and Code Reasoning through SFT and RL Synergy](https://arxiv.org/abs/2506.13284v1)

原稿 §4.4–4.5 与 [作者固定模型树](https://huggingface.co/nvidia/AceReason-Nemotron-1.1-7B/tree/7de383a16c609e783f42f114d40ec2ca348c6d07)：writer 端宣称的 release 日为 6/16，首次可追踪的完整 weights/config/tokenizer commit 是 6/16 23:48:30Z，换算为 BJT 6/17；本窗证据采官方 6/17 arXiv 公告的论文。较强 SFT 在合适探索温度下能延续优势，但间距缩小；约 0.3 是对应配置的温度调整后 entropy 经验值。

### [Speeding up Speculative Decoding via Sequential Approximate Verification](https://arxiv.org/abs/2502.04557v2)

[v2 §4/Table 3–4/Appendix A.9](https://arxiv.org/html/2502.04557v2) 新增 Wiki/LM1B verifier 互测与 Spec-Bench 中不同 draft/target 系列、GPT‑4 win-tie 的有限对照。旧版已经是草稿 token 经廉价顺序 verifier 判决、拒绝后才调用 target，并非本次新增机制。版本增量支持对近似 verifier 的迁移进行单独验收，但接纳错误未被 target 回验，跨训练分布不等无损；论文质量判据不是 target 分布严格一致，速度表也不证服务 SLO。

### [FlatQuant: Flatness Matters for LLM Quantization](https://arxiv.org/abs/2410.09426v3)

[v3 Appendix C.8–9](https://arxiv.org/html/2410.09426v3) 的新信息是相对 [v2](https://arxiv.org/html/2410.09426v2) 增加 LLaMA-3-8B 的多 prompt/KV 长度对照，及将 Kronecker 分解的层覆盖与 full affine 的计算约束区分。RTX3090、INT4 下 prefill batch 1 和 decode batch 64 分开；小 batch 的 decode 开销反侧在旧版已存在，不算新结论。v3 不证明所有规模、精度、concurrency 或线上 SLO；原训练方式与仿射机制不重算。

### [Attribution-guided Pruning for Compression, Circuit Discovery, and Targeted Correction in LLMs](https://arxiv.org/abs/2506.13727v1)

[精确 v1 §§4.1–4.3、表 1、图 2、§5](https://arxiv.org/html/2506.13727v1#S4)：通用压缩和任务特定归因用不同对照。TinyLlama/Llama 两版本在相同稀疏率下，LRP 和 Wanda 的质量差距较小且分项方向不同；少量样本的数据敏感性、归因粒度和排序单位会影响小 OPT 模型的任务回路结果。较窄的删改结果不能代表唯一因果分解、普遍保真或安全性；这里只保留评估判断，不扩展双用途干预步骤或实现。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；仅在取得相应原件或授权后定点重开。

- **本窗外部保留——[Kimi-Dev-72B 权重](https://huggingface.co/moonshotai/Kimi-Dev-72B)**：[独立的技术页部署](https://api.github.com/repos/MoonshotAI/Kimi-Dev/deployments/2628751874/statuses) 已于 BJT 6/16 23:53:05 成功，不属于本窗；HF 公开互动在 BJT 6/17 00:01:04，相同权重树已在 BJT 6/16 提交但当时 visibility 不明。仅以带时区的公开状态切换、准确权重下载或具名公开快照定点重开首次权重可得性；不能计本日正面贡献、Books 或无遗漏结论。见 [完整时间与哈希对照](../_sources/daily-20250618/DISCOVERY.md#moonshot-kimi-dev作者技术页历史制品可见时点)。
- **范围限制：** 用户暂停的原件不进行任何替代检索，不支持零命中推断。
- **窗外线索：** [Google Gemini 2.5 更新主公告](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-model-family-expands/) 公布于 BJT 6/18，在 [开发者稿](https://developers.googleblog.com/en/gemini-2-5-thinking-model-updates/) 只见地方日期的情况下，不倒填本窗。MiniMax Hailuo 02 的 [官方社媒](https://twitter.com/Hailuo_AI/status/1935024444285796561) 与 [技术长稿](https://www.minimax.io/news/minimax-hailuo-02) 也指向 BJT 6/18；本次不审其机制与收益。

## 6. 复核

复核者：`audit_20250618`（DAY、差额回读与 Ch20、Ch21 写后）

结论：通过

独立复核覆盖 44 个唯一家族（42 个 New、2 项精确修订）、分层排除和六项修订排除抽查、Kimi 原部署与权重边界，以及 Ch20/Ch21 书稿相邻段。五处差额均已独立回读：路由位宽、分块缓存失败方向、AutoVLA 评价合同、Ch55 已有覆盖范围，以及从本窗 New 补收的家族。V3 结构和空白检查通过；不把抽查视作宽目录全文复核，未访问停查来源。
