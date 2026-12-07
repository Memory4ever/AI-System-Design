# Daily Research — 2024-12-04

**规范：** V3
**窗口：** 2024-12-03 ～ 2024-12-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:59:29+08:00

## 1. 结论

北京 12 月 3 日的直接 arXiv 档支持本日候选的论文公开日期。去除跨分类及机构重复后，入选 32 个材料家族，标准审阅 30 项、深入 2 项。长尾训练工作负载的一项具体差额进入 Ch36：在同一 micro-batch 内用不同大小的互斥序列并行组，避免每条短序列都为最长样本付同样的通信代价。其他工作保留为边界证据：手机的专家权重缓存可能反过来改变路由，LLM 评分的重复稳定性与跨标尺稳定性不同，基座的安全验收也不能直接授予微调产物。论文本身支持的是各自的实验配置，不是通用吞吐、兼容性或安全承诺。机构历史入口限制和独立验收见 §5、§6。

## 2. 来源覆盖

发现与代表性筛选记录见 [本日 DISCOVERY](../_sources/daily-20241204/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 同[官方 RSS](https://openai.com/news/rss.xml)的 `pubDate` 按北京日过滤，落在 11-21 red teaming 与 12-04 Morgan Stanley 两项之间。 | 已检查 | 未见本窗 feed 新刊。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News 同期原档](https://web.archive.org/web/20241204032124id_/https://www.anthropic.com/news)的原始时间：11-26 Styles 后的 [Haiku/Trainium2 与蒸馏](https://www.anthropic.com/news/trainium2-and-distillation) 是 12-03T19:40:00Z，即北京 12-04。 | 已检查 | 该篇属于下一窗；不按美国网页表面日移动。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)跨 12-04 与 11-26，配 [当期博客档](https://web.archive.org/web/20241203080323id_/https://deepmind.google/discover/blog/)；[Google Research Blog 同期](https://web.archive.org/web/20241202004737id_/https://research.google/blog/)首屏到 11-25，年度论文索引不能按日，讨论相关模型/训练/运行主题定日补检。DeepMind 的 LMAct 由同日 arXiv 原档收入，不重计。 | 受阻 | Google Research 论文支缺跨窗一手日目录；DeepMind 材料仍有确定命中。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)与[官方检索第 11 页](https://ai.meta.com/global_search/?page=11)跨 12-09 → 11-20，检查对应模型/架构/训练主题。 | 已检查 | 限可恢复官方历史索引，不等所有 Meta 研究。 |
| SRC-QWEN | [Qwen RSS](https://qwenlm.github.io/blog/index.xml)按其 +0800 日；QwQ Preview 11-28 00:00:03 后接 QVQ 12-25 00:00:03。 | 已检查 | feed 无本窗新刊。 |
| SRC-DEEPSEEK | [发布日志](https://api-docs.deepseek.com/updates/)查 09-05 至 12-10 间隙，连同[官方组织定日查询](https://api.github.com/search/repositories?q=org%3Adeepseek-ai+created%3A2024-12-02..2024-12-04&per_page=100)及模型、训练、推理关键词。 | 已检查 | 仓库创建记录不是技术发布；不倒灌 12-10/V3。 |
| SRC-MOONSHOT | [旧版平台日志](https://platform.moonshot.cn/blog)保存的 h2 2024-11-04、12-02，查对应[新版变更记录](https://platform.kimi.com/docs/changelog)和[官方组织定日查询](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A2024-12-02..2024-12-04&per_page=100)。 | 已检查 | 新表月级时间不反推具体日；没有窗内可核技术件。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源和不可分材料，未访问，也未以其他入口恢复。 | 受阻 | 恢复授权后才定点查。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方技术公告](https://www.zhipuai.cn/en/news?tab=2)从 11-28 Agent OpenDay 到 12-30 CogAgent，辅以[项目定日查询](https://api.github.com/search/repositories?q=org%3Azai-org+created%3A2024-12-02..2024-12-04&per_page=100)。 | 受阻 | 公告切片非该时段的历史论文清单；无当窗技术原件不计零。 |
| SRC-BYTEDANCE-SEED | [2024 英文论文 API 页 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) 与博客（同参数 `article_type=2`）使用 `x-tt-locale: US`；19 与 2 项，论文过 12-03 FullStack/11-26 后即出窗，博客到 10-11、页 20 空。 | 已检查 | 目录是发现线索，与 arXiv v1 同家族；不代替独立首公开依据。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与[千帆官方日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)，定点查完整 2024 年 12 月节，最早条目 12-04；补查 12-03 文心训练、架构、推理。 | 已检查 | 限官方技术切片。 |
| SRC-XIAOMI-MIMO | [官方仓库](https://github.com/XiaomiMiMo/MiMo)与[同期公司披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)支持 MiMo 首个开放模型为 2025-04。 | 不适用 | 仅此研究来源。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)与[项目日期查询](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A2024-12-02..2024-12-04&per_page=100)限定 12-03 的模型、多模态与系统主题。 | 受阻 | 未恢复跨窗官方研究目录；没有确切正文不等零。 |
| SRC-ARXIV | [原始公开列表档](https://web.archive.org/web/20241203042901id_/https://arxiv.org/list/cs/new)页眉 Tue 3 Dec 2024；New 1–911、Cross 912–991、Replacement 992–1485 都到原列表末项。按 12 个分类的模型、系统、评价、多模态、Agent 主题切片做发现、跨分类按 ID 归并、读相关题摘；宽榜不是逐篇队列。 | 已检查 | 替换段仅核具体变化信号；覆盖是约定主题，不是学科全集。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Speculative Decoding with CTC-based Draft Model for LLM Inference Acceleration](https://arxiv.org/html/2412.00061v1) | 2024-12-03 | CTC 目标与折叠将逐偏移位置预测改成可变长候选序列；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部候选因子化分支 |
| [Condense, Don't Just Prune: Enhancing Efficiency and Performance in MoE Layer Pruning](https://arxiv.org/html/2412.00069v1) | 2024-12-03 | 在带共有专家的细粒度 MoE 中固定少量 always-on 专家替代整层剪掉；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测架构的离线压缩分支 |
| [COAP: Memory-Efficient Training with Correlation-Aware Gradient Projection](https://arxiv.org/html/2412.00071v1) | 2024-12-03 | 在低秩梯度刷新基时约束前后方向相关性并降低 SVD 开销；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-ZERO` [Ch39](../../../../books/part-04-training-system/39-zero.md#低秩状态还需要保存坐标身份) |
| [Unpacking the Individual Components of Diffusion Policy](https://arxiv.org/html/2412.00084v1) | 2024-12-03 | 在闭环中分开预测 action chunk、执行 chunk 和重新观测的贡献；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk) |
| [Mixture of Cache-Conditional Experts for Efficient Mobile Device Inference](https://arxiv.org/html/2412.00099v1) | 2024-12-03 | 让权重驻留状态有界地改写 batch=1 的专家选择；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#expert-是另一种按需物化单位) |
| [Orthus: Autoregressive Interleaved Image-Text Generation with Modality-Specific Heads](https://arxiv.org/html/2412.00127v1) | 2024-12-03 | 共用 AR 顺序但将离散文本与连续视觉的局部解码头分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部跨模态实现，不替换通用生成分解 |
| [Open-Sora Plan: Open-Source Large Video Generation Model](https://arxiv.org/html/2412.00131v1) | 2024-12-03 | 工程报告补上稀疏时空布局与低分辨率加速反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：v1.3 工程实测边界 |
| [Safety Alignment Backfires: Preventing the Re-emergence of Suppressed Concepts in Fine-tuned Text-to-Image Diffusion Models](https://arxiv.org/html/2412.00357v1) | 2024-12-03 | 普通适配后基座安全证据不能沿用，防御组件应随最终产物复验；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#security-gate-必须覆盖-defense-interaction审计通道与部署变换) |
| [Does Self-Attention Need Separate Weights in Transformers?](https://arxiv.org/html/2412.00359v1) | 2024-12-03 | Q/K/V 共用矩阵但保独立逐元素缩放的受限反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：BERT 配置的替代参数化 |
| [QuAKE: Speeding up Model Inference Using Quick and Approximate Kernels for Exponential Non-Linearities](https://arxiv.org/html/2412.00408v1) | 2024-12-03 | 用浮点表示近似指数，端到端收益受非线性在 CPU 路径占比约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CPU 算子替换实例 |
| [FullStack Bench: Evaluating LLMs as Full Stack Coder](https://arxiv.org/html/2412.00535v1) | 2024-12-03 | 可执行多语言和环境约束补上纯算法题构念盲区；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 coding suite 的构念边界 |
| [Evaluating the Consistency of LLM Evaluators](https://arxiv.org/html/2412.00543v1) | 2024-12-03 | 同标尺重复与跨标尺保持各自检验，不能用人类相关替代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史量表协议的局部证据 |
| [Rank It, Then Ask It: Input Reranking for Maximizing the Performance of LLMs on Symmetric Tasks](https://arxiv.org/html/2412.00546v1) | 2024-12-03 | 集合任务重排结合位置曝光曲线与逐项 query relevance；2 + 1 + 2 = 5 | 标准完成 | 仅报告：输入顺序可交换时的提示分支 |
| [DFRot: Achieving Outlier-Free and Massive Activation-Free for Rotated LLMs with Refined Rotation](https://arxiv.org/html/2412.00648v1) | 2024-12-03 | 比较普通 token 与罕见大激活的误差，并用其重权校准旋转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 W4A4 校准假设的对照 |
| [Dynamic-LLaVA: Efficient Multimodal Large Language Models via Dynamic Vision-language Context Sparsification](https://arxiv.org/html/2412.00876v1) | 2024-12-03 | 不同阶段分别稀疏输入视觉 token、生成 token 或 KV 状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：LLaVA 稀疏化的阶段账 |
| [VisOnlyQA: Large Vision Language Models Still Struggle with Visual Perception of Geometric Information](https://arxiv.org/html/2412.00947v1) | 2024-12-03 | 把低层图形读数与图上推理拆成可对照的评价构念；2 + 2 + 2 = 6 | 标准完成 | 仅报告：几何感知识别的特定 probe |
| [Linear Probe Penalties Reduce LLM Sycophancy](https://arxiv.org/html/2412.00967v1) | 2024-12-03 | 在 reward 表征中探出迎合方向再做独立惩罚，检验原评价漏项；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 reward/BoN 调整 |
| [Detecting Memorization in Large Language Models](https://arxiv.org/html/2412.01014v1) | 2024-12-03 | 激活探针与输出概率并列检验背诵标签，干预不等训练成员证明；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部激活诊断非通用污染检测 |
| [SAUP: Situation Awareness Uncertainty Propagation on LLM Agent](https://arxiv.org/html/2412.01033v1) | 2024-12-03 | 从尾步置信改成按中间步骤环境证据赋权的轨迹分数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：QA 轨迹置信的局部 proxy |
| [TruncFormer: Private LLM Inference Using Only Truncations](https://arxiv.org/html/2412.01042v1) | 2024-12-03 | 按定点位宽静态规划截断而不是每次乘法都截断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：明文仿真未证部署隐私/净时延 |
| [Think-to-Talk or Talk-to-Think? When LLMs Come Up with an Answer in Multi-Step Reasoning](https://arxiv.org/html/2412.01113v1) | 2024-12-03 | 分开输出前可解码答案、干预后的影响和输出后不同难度的计算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：符号算术的机制诊断 |
| [RILQ: Rank-Insensitive LoRA-based Quantization Error Compensation for Boosting 2-bit Large Language Model Accuracy](https://arxiv.org/html/2412.01129v1) | 2024-12-03 | 从逐层残差补偿改到模型级激活损失和跨层协同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：2-bit 权重下的校准设计 |
| [OmniFlow: Any-to-Any Generation with Multi-Modal Rectified Flows](https://arxiv.org/html/2412.01169v1) | 2024-12-03 | 联合多模态流可采用不同噪声时间和模块化热启；2 + 2 + 2 = 6 | 标准完成 | 仅报告：联合流的具体模态接口 |
| [Revisiting Generative Policies: A Simpler Reinforcement Learning Algorithmic Perspective](https://arxiv.org/html/2412.01245v1) | 2024-12-03 | 区分生成策略的优势加权回归与稳定化 policy gradient 并共用对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线 RL 的策略抽取替代 |
| [Efficient LLM Inference using Dynamic Input Pruning and Cache-Aware Masking](https://arxiv.org/html/2412.01380v1) | 2024-12-03 | 对 SwiGLU 不预测 gate 输出而从当前输入裁剪，同时考虑缓存 mask；2 + 2 + 2 = 6 | 标准完成 | 仅报告：存储受限下的模拟评估 |
| [LMAct: A Benchmark for In-Context Imitation Learning with Long Multimodal Demonstrations](https://arxiv.org/html/2412.01441v1) | 2024-12-03 | 多示范上下文容量不能替代交互政策的实际泛化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：提示式闭环模仿的长上下文反侧 |
| [PLD+: Accelerating LLM inference by leveraging Language Model Artifacts](https://arxiv.org/html/2412.01447v1) | 2024-12-03 | 用目标模型已有注意力或隐状态给重复输入片段排序，不另训 draft；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#历史-logits-与-n-gram-cache-只能提出候选) |
| [Early Exit Is a Natural Capability in Transformer-based Models: An Empirical Study on Early Exit without Joint Optimization](https://arxiv.org/html/2412.01455v1) | 2024-12-03 | 分开中间层 oracle 可读、实际 gating 可判和缓存状态可接；2 + 2 + 2 = 6 | 标准完成 | 仅报告：事后 early-exit 上界而非在线优化 |
| [Data-Centric and Heterogeneity-Adaptive Sequence Parallelism for Efficient LLM Training](https://arxiv.org/html/2412.01523v1) | 2024-12-03 | 对长尾序列，在同一 micro-batch 用互斥的不同大小 SP 组而非为最长序列统一扩大；2 + 3 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从等-token-packing-到有界-attention-workload-pool) |
| [Robot Learning with Super-Linear Scaling](https://arxiv.org/html/2412.01770v1) | 2024-12-03 | 先用人工引导模拟教师、再以模型生成示范逐步替代人工收集；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 real-to-sim-to-real 成本曲线 |
| [COSMOS: Cross-Modality Self-Distillation for Vision Language Pre-training](https://arxiv.org/html/2412.01814v1) | 2024-12-03 | 在全局对比外结合模态内局部 crop 与跨模态蒸馏；2 + 1 + 2 = 5 | 标准完成 | 仅报告：预训练局部视角的有限对照 |
| [X-Prompt: Towards Universal In-Context Image Generation in Auto-Regressive Vision Language Foundation Models](https://arxiv.org/html/2412.01824v1) | 2024-12-03 | 用可学示例压缩 token 保留 AR 视觉 in-context 任务条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定示例压缩/训练联合方案 |

## 4. 证据与知识整合

### [Speculative Decoding with CTC-based Draft Model for LLM Inference Acceleration](https://arxiv.org/html/2412.00061v1)

§3–4、表 1–2 与附录 Fig.3：冻结 Vicuna，draft 在 ShareGPT 上训练，用 CTC 的路径边缘化与折叠产生候选树，目标模型仍验证。MT-Bench 的 Vicuna 7/13/33B 下接受长度与加速均高于作者的 Medusa/Hydra 配置；表 2 的无折叠版本说明接受长度与草稿开销必须一起看。FP16、MT-Bench/GSM8K 所测点不证明任意采样分布、并发、SLO 或比现代草稿更快；不替换 Ch48 的提交正确性与完整费用合同。

### [Condense, Don't Just Prune: Enhancing Efficiency and Performance in MoE Layer Pruning](https://arxiv.org/html/2412.00069v1)

§3.2–3.3、§4 表 1–4：固定子集移除被选层的 token router，贪心按校准输出来选专家与层；未选中的层仍动态路由。对 DeepSeekMoE-16B、Qwen1.5-MoE-A2.7B 比整层/块裁剪；相同层数不等相同显存或吞吐，C4 与下游校准结果也不同。结论只支持这些模型的 Pareto 决策，不称原函数等价、共享专家普适、EP 通信或尾延迟已证。

### [COAP: Memory-Efficient Training with Correlation-Aware Gradient Projection](https://arxiv.org/html/2412.00071v1)

§3.2–3.3、表 5/7：用梯度重构和相邻投影方向约束，间歇在小子空间重估。C4 的 LLaMA-1B／8×H100／batch 512 表 5 比 AdamW optimizer memory 低约 61%，报告训练时长多约 2%，PPL 接近；表 7 说明低成本 SVD 在其从头训对照中作用较大，微调不等同。optimizer bytes 不是峰值或通信；不证明无偏、任意 checkpoint 恢复或直接等价于 LoRA。Ch39 已直写低秩 moments 的基版本、刷新成本与回归验收。

### [Unpacking the Individual Components of Diffusion Policy](https://arxiv.org/html/2412.00084v1)

§4.1–4.4 表 1–3：ManiSkill/Adroit 八任务。同样的 diffusion policy 逐项开关，绝对控制和 delta 控制对观测历史不同；大多执行多个动作有益，但 Hammer 单步反馈较好；去掉 receding horizon 在所测长任务总体下降，短任务仅一个。结果不是最优 chunk 长度或真实安全保证。Ch26 已分开生成窗口、执行窗口和反馈闭环。

### [Mixture of Cache-Conditional Experts for Efficient Mobile Device Inference](https://arxiv.org/html/2412.00099v1)

§3、§4.2–4.6、Fig.1/4/9：保留高分专家，对其余路由偏好 DRAM 里已有的专家，比较普通 LRU 及 WikiText/MMLU/GSM8K。手机实测为 4/8-bit Qwen1.5-MoE、12/16GB、batch=1，Fig.1 每点十次；过大 expert cache 会挤掉 KV/activations，约 2× 只对其 LRU 实验。改路由并非精确 prefetch，硬件、工作集和质量必须重验；Ch54 已明示。

### [Orthus: Autoregressive Interleaved Image-Text Generation with Modality-Specific Heads](https://arxiv.org/html/2412.00127v1)

§4.1–4.3、表 1–2：共享 AR backbone 的文本用 LM head、图像 patch 用以 backbone 状态为条件的 diffusion head；从 Chameleon-7B 软化 VQ 并重训局部模块，8×A100×9h 只是 base 初始化，不是完整后训练或推理费用。与同后训练数据的 Chameleon 的视觉理解对照有益，GenEval/HPSv2 跨模型也混入训练数据、codec 与采样，不能全归于连续表示；顺序分解仍串行，局部扩散并非免费。

### [Open-Sora Plan: Open-Source Large Video Generation Model](https://arxiv.org/html/2412.00131v1)

[v1.3.0 release](https://github.com/PKU-YuanGroup/Open-Sora-Plan/releases/tag/v1.3.0) 在北京 2024-10-16 已公开；本窗是论文 v1。§2.2.2/Fig.5–6 比较交替 single/group skip、2+1D 及全 3D 连接域；§5 表 6–8 的 33 帧 VAE 路径与视频质量是不同试验，prompt refiner 也改变输入。§6.2 明说较长序列的 FLOPs 节约未在约 320px 预训练阶段兑现成理想加速；不把稀疏图覆盖、重建吞吐或跨模型榜单变成端到端优势。

### [Safety Alignment Backfires: Preventing the Re-emergence of Suppressed Concepts in Fine-tuned Text-to-Image Diffusion Models](https://arxiv.org/html/2412.00357v1)

安全信号触发深入，只采用防御机制与验收边界。§4–5 表 2–5 比较独立安全组件与普通微调、普通 LoRA 的有限试验：分开的安全与适配组件降低所测再现率，但指标并非全归零，生成质量和检测器覆盖须同时复查。实验以有限扩散基座、风格任务和检测器定义风险；不是对任意 adapter 组合的安全保证。Ch72 的部署变换与防御交互要求已覆盖最终对象重新验收。

### [Does Self-Attention Need Separate Weights in Transformers?](https://arxiv.org/html/2412.00359v1)

§2.3–2.4 和实验结果：共用投影矩阵、逐通道缩放仍让 Q/K/V 角色不同；作者比较普通、对称与 paired attention 的 BERT 以及 GLUE 噪声/OOD 切片。减少的是投影参数，不是 attention 依赖或二次 FLOPs；干净 GLUE 的局部增益不支持将三矩阵在 decoder、长上下文或不同预训练预算下通用合并。

### [QuAKE: Speeding up Model Inference Using Quick and Approximate Kernels for Exponential Non-Linearities](https://arxiv.org/html/2412.00408v1)

§III–V 表 II–VII：近似进入 Softmax/GELU 等路径，分别测端到端模型时间与下游质量。作者比较服务器与端侧 CPU、TFLite 等默认实现，局部核的收益不会按同一比例变成总墙钟收益；持平与收益较小的模型应一并看。ImageNet、LibriSpeech 和 HellaSwag 的局部结果不是数值逐位一致；不外推 GPU 融合核、长输出、多请求或 SLO。

### [FullStack Bench: Evaluating LLMs as Full Stack Coder](https://arxiv.org/html/2412.00535v1)

v1 §2–4，逐语言原生任务＋单元测试，作者的 SandboxFusion 统一执行并固定语言/库、资源和 Pass@1 判据。表 2 与按域/语言切片显示模型之间、同模型跨域表现差异；测试覆盖不等所有正确程序或完整工程，语言与任务难度未正交；反馈重试另算次数。早期 dataset 足迹与论文首公开区分见发现记录；未核运行、隔离安全或最新版精确重现。

### [Evaluating the Consistency of LLM Evaluators](https://arxiv.org/html/2412.00543v1)

§2.1–2.2、§3.1–3.2：四类评价视角、五种 instruction-following judges 在同项复评和不同标尺映射上分开比较；随机采样降低重复稳定性，非数字标尺切换可改变结果。稳定不等准确，映射规则和 rubric 粒度本身会改变尺度；不是对所有现代 judge 的可靠性排序。

### [Rank It, Then Ask It: Input Reranking for Maximizing the Performance of LLMs on Symmetric Tasks](https://arxiv.org/html/2412.00546v1)

§2–5、§7.2：仅对数学上置换不改答案的输入，用小 helper 分块估相关性，另测目标 API 对不同位置的曝光，再组合排序。图度数与数据库汇总两个任务、GPT-3.5/4o Mini 表 1–2/Fig.4 显示对照改进，但接近的是作者定义的效用上界而非准确率接近 100%；helper 调用、失配与问题被顺序化都会改变结论。

### [DFRot: Achieving Outlier-Free and Massive Activation-Free for Rotated LLMs with Refined Rotation](https://arxiv.org/html/2412.00648v1)

§3.2–3.4/表 1–3：对比随机正交、Hadamard 与只保留罕见 token FP16 的诊断后发现平均 token 误差会掩盖极少数失配，校准重权且用 Procrustes 细化旋转。LLaMA/Mistral 的 GPTQ/WikiText-2 与零样本结果绑定 W4A4KV4/KV16，重权单用可能过拟合；量化误差/PPL 不证明 kernel 墙钟、全域安全或罕见激活真正消失。

### [Dynamic-LLaVA: Efficient Multimodal Large Language Models via Dynamic Vision-language Context Sparsification](https://arxiv.org/html/2412.00876v1)

§3.2–3.3、§4/Table 2–4、A.4.5：prefill 压视觉序列，decode 无 KV 减历史计算、有 KV 选择缓存 token；LLaVA 与 FastV/H2O 对照下，长生成评测才显出仅压前缀收益被稀释。FLOPs、缓存用量和质量读数是不同分母；gate/额外训练、任务反退和真实 allocator/调度费用不因此消失。

### [VisOnlyQA: Large Vision Language Models Still Struggle with Visual Perception of Geometric Information](https://arxiv.org/html/2412.00947v1)

§3–5、Fig.5/7：四类图、12 类任务的约 1,200 个选择题，包含真实图与合成图，让模型直接读几何/数值；20 模型与人的差距不能单由多步问题造成。CoT 和合成微调并非对所有切片有益；图形抽取、答案形式与语言能力仍混杂，不能称视觉机制被完全识别。本窗只评价模型感知，不研究科学应用。

### [Linear Probe Penalties Reduce LLM Sycophancy](https://arxiv.org/html/2412.00967v1)

§3–5：用标签定义迎合，再从 reward model 隐状态训练探针，重排时将惩罚写入 surrogate reward，与原 reward/迎合计数比较。主验证用 Best-of-N，不是大规模在线 RLHF 结论；标签、基模型可取性与 probe 可迁移性有限，减少同意不等提高事实性或完整偏好质量。

### [Detecting Memorization in Large Language Models](https://arxiv.org/html/2412.01014v1)

§3–4、§6 表 1–3：基于逐 token 的激活训练 probe，作者另看高 cross-entropy 却被 probe 判为记忆的异常样本，并做扰动/重复反例。样本构造与定义会影响所得准确率；激活改动只支持所测局部表征与读出相关，不能据此辨认任意训练成员、给隐私/完整去记忆签字。

### [SAUP: Situation Awareness Uncertainty Propagation on LLM Agent](https://arxiv.org/html/2412.01033v1)

§3–4 表 1–2、§6：把单步不确定性按步骤权重传播，权重有规则及 HMM 等学习 surrogate；对 HotpotQA/MMLU 等工具或多步问答，与最终步 baseline 比较 AUROC。AUROC 是区分度，不是实际失败概率；轨迹抽样、人工/模型标签及环境变化有成本，不能当自动放行门。

### [TruncFormer: Private LLM Inference Using Only Truncations](https://arxiv.org/html/2412.01042v1)

§3–4、表 7–9：field/表示位宽决定在哪里降精度；将非线性展开为有限迭代，不因减少截断就不付精度和近似代价。Llama-7B 的明文仿真、Delphi 成本估计和低位宽精度反侧分开，不能当端到端加密执行、协议安全证明或生产延迟；只讨论防御架构选择。

### [Think-to-Talk or Talk-to-Think? When LLMs Come Up with an Answer in Multi-Step Reasoning](https://arxiv.org/html/2412.01113v1)

§2–4、表 2/8：按运算深度控制算术任务，mid-layer probe 配合 activation patching，浅算式有些在 CoT 前可读，多跳题的关键值可在 CoT 中出现；强制原文字与自行生成的干预不是同一条件。有读数或因果扰动均不证明所有自然语言 CoT 忠实或模型不存在替代路径。

### [RILQ: Rank-Insensitive LoRA-based Quantization Error Compensation for Boosting 2-bit Large Language Model Accuracy](https://arxiv.org/html/2412.01129v1)

方法、实验、Ablation；QuIP#/OmniQuant 等 LLaMA2/3 对照通过更深的激活差约束共同调各层 adapter，不是消除 rank 限制。A100/A6000、C4 256×512 的局部设置；更长校准虽可改善 PPL 但表 10 开销上升。W2 权重不是 W2 activation 或 KV；adapter 合并、重新量化与真实 runtime 费用不能从 PPL 推出。

### [OmniFlow: Any-to-Any Generation with Multi-Modal Rectified Flows](https://arxiv.org/html/2412.01169v1)

§3–5、附录 A.3/B.2：各模态 latent 的噪声时间和条件介入可分开，通过 joint attention 交换；扩展已有图文 MMDiT，模块先单训再联合调。MSCOCO/GenEval 与 AudioCaps 评价和采样预算不同；不同模型的数据分布和 codec text 重建局限阻止将比较视为统一机制收益或任意模态组合已证。

### [Revisiting Generative Policies: A Simpler Reinforcement Learning Algorithmic Perspective](https://arxiv.org/html/2412.01245v1)

§4–5、附录 D：GMPO 用 advantage-weighted regression，GMPG 用可计算的目标更新生成策略；在 D4RL 同一框架内与 QGPO/SRPO/IDQL 等测试并扫温度/solver。既要 behavior/critic 训练，又要生成求解；归一化 return 与重新实现的 baseline 不证明线上安全、任意 critic 或闭环机器人净效用。

### [Efficient LLM Inference using Dynamic Input Pruning and Cache-Aware Masking](https://arxiv.org/html/2412.01380v1)

§3–6、表 1–2：用当前输入构造动态稀疏、可选 LoRA 恢复，再将缓存驻留与幅值约束联合；模型评估对比不同剪枝，吞吐使用 GPTQ INT4、LFU 与近半模型入 DRAM 的模拟，不是手机实测。Phi-3 等 WikiText/MMLU 及 DRAM/flash 敏感性不证明固定质量的服务净时延。

### [LMAct: A Benchmark for In-Context Imitation Learning with Long Multimodal Demonstrations](https://arxiv.org/html/2412.01441v1)

§2–3 和附录 B：六种交互环境，给 0 到最多 512 个完整专家轨迹，比较多种 API/model、同任务不同文本/图像观察及 legal-action/CoT 配置。若干曲线增加示范依然平、个别改善，非法动作和过往动作复读可主导结果；不泛化到训练过的 policy、真实机器人、所有视觉输入或更长 context 原理。作者后来的 ICML 仓库只核家族。

### [PLD+: Accelerating LLM inference by leveraging Language Model Artifacts](https://arxiv.org/html/2412.01447v1)

§4–7、表 6/8/11：在编辑、摘要等输出与输入重叠时，目标网络生成的 attention/hidden state 帮忙选候选，验证继续决定提交；Vicuna 多规模、greedy 与部分其他设置的比较受重合率影响。索引状态读取、多候选验证与阈值选择有费用，不能据 training-free 推出零 compute 或不破坏高效注意力核。Ch48 已把历史提议、verifier 和净成本分责。

### [Early Exit Is a Natural Capability in Transformer-based Models: An Empirical Study on Early Exit without Joint Optimization](https://arxiv.org/html/2412.01455v1)

§3–5、表 8/10：用末层作为事后答案检查中间的共用输出头，再试置信 gate。LLaMA 及 encoder 配置中可见较浅层已配对最终输出，但不训练 gating 并不能可靠找到它，KV 拷贝也是另一项偏离。译文/生成与分类协议不同；oracle 不证明通用可早停、等分布或服务加速。

### [Data-Centric and Heterogeneity-Adaptive Sequence Parallelism for Efficient LLM Training](https://arxiv.org/html/2412.01523v1)

§4–6、表 1/3、Fig.4–7 与附录 C。solver 先分 micro-batch，再对可配组型和序列分配优化最慢组，executor 仍全步累积和同步梯度。测试床最多 8 节点×8 A100 40GB，节点内 NVLink、节点间 400Gbps IB；GPT 7/13/30B、长度分布、packing、baseline checkpointing 共同限定结果，不把最快对照迁移到其他组或拓扑。书稿只新增互斥异大小组与固定设计的取舍，区别固定 pool 及同卡嵌套组；已独立比正文相邻段和精确原文，不移植加速倍率。

### [Robot Learning with Super-Linear Scaling](https://arxiv.org/html/2412.01770v1)

§III–IV、表 IV–V 和真机附录：从不同厨房 3D 扫描重建，特权状态教师生成轨迹，学生再回到真机；有限 Panda 场景增长及迁移测成功率，任务没有普遍解决。横轴主要为人工示范或人工投入；扫描/建模、模拟算力与真实试验不为零，局部拟合超线性不代表总成本或任意新环境的 scaling law。

### [COSMOS: Cross-Modality Self-Distillation for Vision Language Pre-training](https://arxiv.org/html/2412.01814v1)

§3–4、附录 E.5/T14：对图与文本取全局/局部视图，以 cross-attention 构造蒸馏信号。ViT-B/16 在 Flickr30K/COCO retrieval 与任务评估同数据 CLIP/SigLIP/DreamLIP 对照可改善，更多 crop 另费显存和训练时间，PixelProse 的分类/检索最优不一致。不是可迁移到任意标注分布的更好表示定律。

### [X-Prompt: Towards Universal In-Context Image Generation in Auto-Regressive Vision Language Foundation Models](https://arxiv.org/html/2412.01824v1)

§3.1–3.3、§4 表 1–3/4.4：压缩示例、联合文本与图像预测，并区分检索辅助编辑；Chameleon base 与 GenEval/Dense Prediction/MagicBrush 条件。任务扩充把约 5M pairs 拓为约 8M，跨配置结果不能归因于压缩单项；训练/检索与采样费用、未见任务的边界仍在。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 本窗外部保留：Google Research 历史论文目录、Z.ai 历史 Research、MiniMax 研究日志无法以当期原始清单夹住此日；可接受相应官方归档日页或带日期与身份的具名原发布。重开时只查各源上述主题与 12-03，不影响已有 arXiv 证据，不作正面证据、Books 或无遗漏断言。
- 用户暂停 SRC-TENCENT-HUNYUAN、不可分材料和指定的 OpenReview 记录；不在本窗追查题名、镜像或替代入口，仅在恢复授权后按相同边界处理。无其他需要触发的会议投稿/运行时版本/协议扫描。
- 窗外：Anthropic 的 Haiku/Trainium2 与蒸馏是北京 12-04；FullStack Bench v2 的 12-03 16:55:24Z 是提交记录，不是本窗修订公开。各在真实归属日按公开原件判断，不延伸本日。

## 6. 复核

复核者：主智能体（独立于当日报告作者）

结论：通过

核对完整当期存档的入口、主题切片与 32 个 New 段身份；逐项复查证据、用量与 Books 处置，不把 1,485 个宽榜位置当作候选。抽检既有发布、轴承/科学垂域、纯 Elo、数据集早期 artifact 和替换项；确认 FullStack Bench 同一论文不因 Seed 挂载重复，Open-Sora 已有 v1.3 发布。当日只有防御重验与 FlexSP 需深层读证据，收窄混合配置下的头条倍率。Ch36 由非书段作者对照 §4–6 回看并纠正至同一 micro-batch，保留同一 optimizer step 的归集。V3、相对链接和空白检查通过，外部留档与暂停只按 §5 恢复。
