# Daily Research — 2024-11-28

**规范：** V3
**窗口：** 2024-11-27 ～ 2024-11-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:39:59+08:00

## 1. 结论

本窗最重要的两条系统证据都涉及搬运，但它们不是同一种近似：DICE 为扩散 MoE 的专家交换规定跨步的消费时点，愿意用一步旧激活换通信重叠；KVPR 把同一层的 K/V 改为从原激活恢复，保留同一 attention 的输入语义。前者要验整条生成轨迹的质量，后者先验输入身份和传输、重算的关键路径。DICE 的有限步龄分支已落 Ch24，KVPR 的命题已在 Ch45/Ch54 覆盖。

另一个可复用边界是 test-time compute 不能替验证器变可靠：首个通过即交付时，多尝试只增加得到通过样本的机会，不会把条件正确率提升为完美。用视频 DiT 拟合规模时，固定不佳的 batch/LR 同样会把超参失配误写成规模规律。

arXiv 宽源的 785 是 462 个 New、53 个 Cross 和 270 个 Replacement 的原始位置数，不是本项目候选数。经主题题摘筛选、跨源去重和早稿分流，报告列 31 个本窗家族；完成 11 个深入、20 个标准审阅。Books 实际整合 1 个，已有覆盖 12 个，其余保留在报告。未复现实验；独立复核见 §6，固定源历史归档限制和暂停范围见 §2、§5。

## 2. 来源覆盖

过程见[本日来源与准入记录](../_sources/daily-20241128/SOURCES.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 联查 [News RSS](https://openai.com/news/rss.xml)，日期切片无本窗研究条目。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) / [News](https://www.anthropic.com/news) 回溯 11-25～28 的技术发布；[MCP 原发布](https://www.anthropic.com/news/model-context-protocol) 为 11-25，不进入本窗。 | 已检查 | 历史限域检索不作完整可分页档案承诺。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/publications/) / [Research](https://research.google/pubs/) 定点核可分主题，Attamba（Google/Cornell）与 arXiv 合并。 | 已检查 | FDruZlKWUb 按用户授权暂停；不证这一单项或历史目录全覆盖。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) / [Meta AI Blog](https://ai.meta.com/blog/) 定日与主线检索，当前目录返回其他日期及后续主题。 | 受阻 | 未取得同时覆盖此日的官方历史目录，也未发现具名可采用命题。 |
| SRC-QWEN | [Blog RSS](https://qwenlm.github.io/blog/index.xml) 覆盖日期夹段；QwQ-32B-Preview 的原字段明确为 11-28 +0800。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方发布索引](https://api-docs.deepseek.com/news/news1120/) 从 11-20 到 12-10 的日期与定点项目项；用户 issue 不是新机制发布。 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi 发布记录](https://platform.kimi.com/docs/changelog) 11-04 到 12-02，[MoonshotAI](https://github.com/MoonshotAI) 11-26～28 公开新仓补检。 | 已检查 | 不等于所有旧仓 commit 或已删除项目版本。 |
| SRC-TENCENT-HUNYUAN | 整源及不可分材料依用户范围暂停，未查入口或镜像。 | 受阻 | 用户授权范围排除；不记零命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[GLM-4-Voice](https://github.com/zai-org/GLM-4-Voice) 与 v1 题摘交叉，合入 2411.17607。 | 已检查 | 不以产品公布日替原论文日。 |
| SRC-BYTEDANCE-SEED | [论文/博客](https://seed.bytedance.com/en/public_papers) 2024 英文按日期跨窗；文章 type 1 第 0、20 页，type 2 第 0、20 页，详情见过程；DSTC 是本日替换段旧家族。 | 已检查 | 不将目录收录当首公开。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 与[千帆 2024-11 日表](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Dlfmc9dxj)，27 日 Node.js 接入，不改变所见服务机制。 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [首次推出原始披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 为 2025 年 4 月。 | 不适用 | 目标窗口尚未有 MiMo 研究源。 |
| SRC-MINIMAX | [中英 Blog](https://www.minimax.io/blog)、[公开仓库](https://github.com/MiniMax-AI) 的目标日主线和日期夹段，未经可用 2024 历史博客定全量。 | 受阻 | 缺同日官方历史目录，未发现具名候选，不断言无技术首发。 |
| SRC-ARXIV | [当日公告快照](https://web.archive.org/web/20241127030628id_/https://arxiv.org/list/cs/new)，新/交/替换分段和有限主题补检，按精确 v1 身份去重。 | 已检查 | 只覆盖登记的主题切片，暂停项隔离。 |
| SRC-OPENREVIEW | Star Attention、自蒸馏及防御评估的具名早稿线索定点核验；不扫描投稿、评审或整个会议。 | 已检查 | 额外同题接口有速率限制；无其他具名日期冲突不外推全量。 |

## 3. 候选与判断

以下日期来自该 New/Cross 公告的北京时间归属；入选按唯一家族，提交时间、晚期发表和改名版本不作为本日证据。评分依次为 Design Delta、System Reach、Durability。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Importance-based Token Merging for Diffusion Models](https://arxiv.org/html/2411.16720v1) | 2024-11-27 | 相似度合并会抹掉条件细节；以 CFG 差幅保护合并目标，再重新比较同压缩率的质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Steering Away from Harm: An Adaptive Approach to Defending Vision Language Model Against Jailbreaks](https://arxiv.org/html/2411.16721v1) | 2024-11-27 | 静态防护可能伤正常请求；按内部信号激活防御，再同时验正常效用及防御边界；2 + 1 + 2 = 5 | 深入完成 | 仅报告 |
| [Devils in Middle Layers of Large Vision-Language Models: Interpreting, Detecting and Mitigating Object Hallucinations via Attention Lens](https://arxiv.org/html/2411.16724v1) | 2024-11-27 | 全层 attention 均值会掩盖视觉信息入口；分层分头查视觉读取与对象幻觉，再验干预；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 对象幻觉与视觉读取](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#object-hallucination-需要分开视觉写入与语言读取) |
| [Classifier-Free Guidance inside the Attraction Basin May Cause Memorization](https://arxiv.org/html/2411.16738v1) | 2024-11-27 | 全程强 CFG 可能让近训练图像成为早段吸引态；按轨迹对比可改变 guidance 生效时窗；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 复制审计](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#精确拟合有限样本也没有结束生成质量与复制审计) |
| [Document Haystacks: Vision-Language Reasoning Over Piles of 1000+ Documents](https://arxiv.org/html/2411.16740v1) | 2024-11-27 | 能处理多图不等从大文档池找到证据；分开检索召回与下游读答可定位瓶颈；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 召回与回答度量](../../../../books/part-07-agent/76-rag.md#retrieval-的基本度量) |
| [VidHal: Benchmarking Temporal Hallucinations in Vision LLMs](https://arxiv.org/html/2411.16771v1) | 2024-11-27 | 二元正误题遮蔽两条都有错的描述；同视频按时间幻觉程度排名测细粒度失败；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Parameter Efficient Instruction Tuning: An Empirical Study](https://arxiv.org/html/2411.16775v1) | 2024-11-27 | 只对齐参数预算会掩盖 rank×学习率与任务多样性；揭示 LoRA/adapter 接近全微调的条件；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 Rank 与更新空间](../../../../books/part-04-training-system/30-lora.md#rank-与-target-modules-决定更新空间) |
| [Staleness-Centric Optimizations for Efficient Diffusion MoE Inference](https://arxiv.org/html/2411.16786v1) | 2024-11-27 | 只盯 collective 空闲会遗漏旧激活；区分 dispatch/combine 消费步龄后量化同模型质量代价；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 扩散并行交换邻段](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核与训练状态分别约束哪些误差) |
| [Integrating Geodesic Interpolation and Flow Matching for Non-Autoregressive Text Generation in Logit Space](https://arxiv.org/html/2411.16821v1) | 2024-11-27 | 简单线性插值和离散 denoiser 的训练一致性不足；对比 logit-space KL 路径及混合采样；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CLIPS: An Enhanced CLIP Framework for Learning with Synthetic Captions](https://arxiv.org/html/2411.16828v1) | 2024-11-27 | 长合成描述不宜一律塞给对比塔；将短描述用于对比、全文用于辅助生成监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Efficient LLM Inference with I/O-Aware Partial KV Cache Recomputation](https://arxiv.org/html/2411.17089v1) | 2024-11-27 | PCIe 是瓶颈时用原激活重算一段 K/V 与其余原 cache H2D 并行；按净关键路径而非最少字节选份额；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 KV 恢复起点](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#恢复代价取决于重建的起点) |
| [Learning Monotonic Attention in Transducer for Streaming Generation](https://arxiv.org/html/2411.17170v1) | 2024-11-27 | 流式单调推进不等翻译语义完全同序；后验对齐给当前预测器可变历史感受野；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [An In-depth Investigation of Sparse Rate Reduction in Transformer-like Models](https://arxiv.org/html/2411.17182v1) | 2024-11-27 | 由目标展开成结构不等实际训练按原式下降；重推 CRATE 近似并分开度量与正则；3 + 1 + 2 = 6 | 深入完成 | 仅报告 |
| [Interleaved Scene Graph for Interleaved Text-and-Image Generation Assessment](https://arxiv.org/html/2411.17188v1) | 2024-11-27 | 逐图打分漏掉文本与图块的跨块依赖；显式依赖图再分层评估；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [PIM-AI: A Novel Architecture for High-Efficiency LLM Inference](https://arxiv.org/html/2411.17309v1) | 2024-11-27 | 权重穿过 memory PHY 可能支配解码；逻辑 die 的计算路径改写权重搬运位置；2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [The Extractive-Abstractive Spectrum: Uncovering Verifiability Trade-offs in LLM Generations](https://arxiv.org/html/2411.17375v1) | 2024-11-27 | 综合回答提升易读性却可能延长取证；在摘要前对引用粒度和可验证时间单独验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 证据与中间表示](../../../../books/part-07-agent/76-rag.md#structured-retrieval-是可撤销的中间表示不是新的事实源) |
| [Object-centric proto-symbolic behavioural reasoning from pixels](https://arxiv.org/html/2411.17438v1) | 2024-11-27 | 离散逻辑不自动接地连续控制；按对象的内部目标与当前可观察状态分别建立接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [VLRewardBench: A Challenging Benchmark for Vision-Language Generative Reward Models](https://arxiv.org/html/2411.17451v1) | 2024-11-27 | 生成表现不是好裁判的证据；单独测感知错误、成对偏好与 Best-of-N 选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [WF-VAE: Enhancing Video VAE by Wavelet-Driven Energy Flow for Latent Video Diffusion Model](https://arxiv.org/html/2411.17459v1) | 2024-11-27 | 独立编码视频块会在边缘跳变；codec 按因果卷积保留跨块边界，不以重叠平均代替；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ShowUI: One Vision-Language-Action Model for GUI Visual Agent](https://arxiv.org/html/2411.17465v1) | 2024-11-27 | GUI 不必完全依赖 DOM/A11y；用截图结构减少训练视觉 token，并把截图和动作序列显式对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Towards Precise Scaling Laws for Video Diffusion Transformers](https://arxiv.org/html/2411.17470v1) | 2024-11-27 | 固定 hyperparam 会歪曲计算最优模型尺寸；先拟合 batch/LR 再拟合 IsoFLOP 选型；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7 条件化预算曲面](../../../../books/part-01-worldview/07-scaling-law.md#架构和序列长度如何改变预算曲面) |
| [What's in the Image? A Deep-Dive into the Vision of Vision Language Models](https://arxiv.org/html/2411.17491v1) | 2024-11-27 | 视觉 token 全保留与全删除之间还有职责分工；用注意力屏蔽分开全局描述和细属性读取；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 对象幻觉与视觉读取](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#object-hallucination-需要分开视觉写入与语言读取) |
| [Inference Scaling FLaws: The Limits of LLM Resampling with Imperfect Verifiers](https://arxiv.org/html/2411.17501v1) | 2024-11-27 | 增加采样只降低无通过机会；首个通过的候选仍服从弱验收器的条件正确率；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7 训练与部署预算](../../../../books/part-01-worldview/07-scaling-law.md#把训练配置与部署期计算一起选择) |
| [On Statistical Rates of Conditional Diffusion Transformers: Approximation, Estimation and Minimax Optimality](https://arxiv.org/html/2411.17522v1) | 2024-11-27 | 低维潜空间并不自动减少统计代价；在指定平滑度与线性 latent 假设下分开逼近、估计与 minimax；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Pushing the Limits of Large Language Model Quantization via the Linearity Theorem](https://arxiv.org/html/2411.17525v1) | 2024-11-27 | 局部重量重构误差缺全局目标解释；在小扰动和近块各向同性下用逐层相对误差代理 PPL 增量；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 分层代理与真实验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移) |
| [Scaling Speech-Text Pre-training with Synthetic Interleaved Data](https://arxiv.org/html/2411.17607v1) | 2024-11-27 | 语音-文本对不足；直接从文本 span 生成离散语音码，不必先合成波形再编码；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Accelerating Vision Diffusion Transformers with Skip Branches](https://arxiv.org/html/2411.17616v1) | 2024-11-27 | 冻结 DiT 跨步特征未必可重用；通过模型训练平滑跨层特征再让旧深层状态有新条件消费者；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 缓存轨迹误差](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态) |
| [Toward High-Performance LLM Serving: A Simulation-Based Approach for Identifying Optimal Parallelism](https://arxiv.org/html/2411.17651v1) | 2024-11-27 | 仅按拓扑启发式切分会漏 workload 变化；以迭代 batch 的动态费用先离线排候选再上机验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Attamba: Attending To Multi-Token States](https://arxiv.org/html/2411.17685v1) | 2024-11-27 | 全显式 KV 与单递归状态之间另有训练型折中；用 chunk 终态保留可寻址历史；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 有限状态与访问](../../../../books/part-02-model/22-long-context.md#有限核的误差访问与执行) |
| [Rethinking Token Reduction in MLLMs: Towards a Unified Paradigm for Training-Free Acceleration](https://arxiv.org/html/2411.17686v1) | 2024-11-27 | 把删除与保真一起打分不易比较；分开 filter、correlate、compress，并从被删项向幸存项合并信息；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Visatronic: A Multimodal Decoder-Only Model for Speech Synthesis](https://arxiv.org/html/2411.17690v1) | 2024-11-27 | 三模态共用 decoder 后仍须决定时间与排列；不同序列顺序改变可读条件与同步质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [Importance-based Token Merging for Diffusion Models](https://arxiv.org/html/2411.16720v1)

§4、§5、Fig. 4、T1–4：从较高 CFG 差幅的候选池抽合并目标，仍用相似度找可合并源；固定相同比例对照 ToMeSD，分别测试 Stable Diffusion、Zero123++ 和 AnimateDiff。直接全取 top-k 可能让空间覆盖塌缩；评分复用已有 CFG forward，不等整个评分和合并免费，关闭 CFG 的场景也不直接适用。各模型局部质量对照，不授固定 importance 通用或实时吞吐。

### [Steering Away from Harm: An Adaptive Approach to Defending Vision Language Model Against Jailbreaks](https://arxiv.org/html/2411.16721v1)

§3.2、§4.2–4.4、T1–4：防御在推理激活上作条件干预，测 MiniGPT-4、Qwen2-VL 及附录 LLaVA 对照，分别列安全指标、正常任务效用、每 token 延迟与知晓防护策略的更强评估。适用域外不保证同样有效，代理信号不是权限边界，也不代替数据/执行隔离。因安全命题深入复核受影响证据，仅保防御设计边界，不保可扩展的攻击手法、参数或安全保证。

### [Devils in Middle Layers of Large Vision-Language Models: Interpreting, Detecting and Mitigating Object Hallucinations via Attention Lens](https://arxiv.org/html/2411.16724v1)

§3–5、T1–4：LLaVA-1.5-7B 的第 5–18 层在这组 SVAR 对比最有区分力；后段与早层不是等价观测点。使用对头部交互的干预后对三个 LVLM 的 CHAIR 与描述 F1 做对照，并比较不同 max-new-token；不能从注意力权重证明普适因果位置。已有章节区分视觉写入、语言读取与行为再验证，不写固定层区间。

### [Classifier-Free Guidance inside the Attraction Basin May Cause Memorization](https://arxiv.org/html/2411.16738v1)

§4–6、Figs. 2–5、T1–3 与 Limitations：作者比较对相同类别/提示何时开始 guidance，部分 SDv2.1 微调场景共享拐点，预训练 SDv1.4 的拐点可因样本而异；开始过晚会近似无条件结果。近邻相似与 FID 分开测，预检测和可能的第二条轨迹须计费；无通用固定时刻，不是隐私或版权清除。因设计反证深入；Ch24 已区分端点测试与轨迹内记忆，不再把局部拐点另立一般规则。

### [Document Haystacks: Vision-Language Reasoning Over Piles of 1000+ Documents](https://arxiv.org/html/2411.16740v1)

§3–5、T1–4、Fig. 5：筛掉可不看图回答的问句；用视觉向量集成做候选，再由问文档相关性过滤。1000 页级检索对照含 OCR-BM25、初排序和分模块消融；T4 的两组 Recall@1 66.06%/64.52% 不等 T3 的答案准确率，也不证明所有页都进入 LMM 上下文。多索引和重排有代价；已有 Ch76 把召回与 reader 能力分账。

### [VidHal: Benchmarking Temporal Hallucinations in Vision LLMs](https://arxiv.org/html/2411.16771v1)

§3–5、T2–3、Figs. 5/9：按时序维度构造并人工核验不同错误级别，随机呈现选项，比较 MCQA、直接排序与相对排序；含随机基线和单帧对照。GPT-4o 在 T2 仍领先不消除两条错描述间的判断困难；标签层级、排序提示、帧采样和输出格式是协议的一部分，不能外推自由生成的幻觉概率。

### [Parameter Efficient Instruction Tuning: An Empirical Study](https://arxiv.org/html/2411.16775v1)

§2–3、T1–3、App. A/C：T5/SuperNI 网格分开 rank、学习率和训练任务数，再用 Llama-2-7B/Tülu 3 epoch 验开放指令；高 rank 更敏感，少任务时泛化反退，复杂任务仍与全参有差距。网格预算与第一个实验域限制对所有底座的推断；Ch30 已明确训练优化、容量和数据多样性的共同条件。

### [Staleness-Centric Optimizations for Efficient Diffusion MoE Inference](https://arxiv.org/html/2411.16786v1)

§3–5、Fig. 7、T1–2：普通 displacement 的 dispatch 和 combine 都跨步，使返回激活落后两步；交错调度当步后段看 dispatch，combine 仍下步，减少一层时间陈旧。8×RTX 4090 24GB/PCIe、DiT-MoE-XL/G、ImageNet 256、50 步 Rectified Flow、5 万图；T1 同协议 FID 同步 5.31、双错位 8.27、交错 6.97、组合 6.11，均非无损。T2 同步深层优于浅层的 FID；跳部分通信与周期刷新另担质量/传输权衡，非全部机制互相独立，T1 caption 冷启动与默认预热口径也不可拼为单因素加速。precision 未披露，吞吐/显存只限作者配置。实际 Ch24 已在同代激活差分后补一步龄段，并独立检查邻接、同步退路与原文。

### [Integrating Geodesic Interpolation and Flow Matching for Non-Autoregressive Text Generation in Logit Space](https://arxiv.org/html/2411.16821v1)

§2.1–2.3、T1–3：让插值在 logit 路径定义，预测离散终点再用迭代采样恢复；TinyStories 初始 flow 路径并未打平离散基线，较强结果需要预训练 denoiser/混合采样。FineWeb 和 Lamini 条件任务与原 TinyStories 不共分母；generative perplexity、NFE 和解码墙钟不等价，不能宣称普遍胜 AR。

### [CLIPS: An Enhanced CLIP Framework for Learning with Synthetic Captions](https://arxiv.org/html/2411.16828v1)

§3–5、Fig. 3–4、T1/T4：在原网页描述和合成描述混合的 CLIP 复现对照中，合成文本缩短可能改善检索，缩短原描述却不是同样方向；全文用图像+原描述条件的生成解码器消费。MSCOCO/Flickr30K、重建目标和训练 token 预算绑定，不能把长文本劣势推广到所有教师、encoder 和语义分布。

### [Efficient LLM Inference with I/O-Aware Partial KV Cache Recomputation](https://arxiv.org/html/2411.17089v1)

§3.2–3.3 Eq. 6–12、Alg. 1、Figs. 3–7、T2：同层精确起点 X[0:l] 先搬到 GPU 做 K/V 投影，其余 K/V 原样搬；重组后做同一个 attention，不承诺浮点 bitwise。估计为启动输入时间加 max(重算、余段 H2D)，不应同份时间重复扣除。小 batch 且权重先成瓶颈时粗粒度反退，优先 W_K/W_V 才给重算窗口。1×A100 40GB/PCIe4×16/EPYC64、OPT 6.7/13/30B、合成固定 prompt/输出，HF+Accelerate 单 batch 与 FlexGen 32×8 吞吐是不同对照；Fig. 6 最大 35.8% 绑 128+128/6.7B，Fig. 7 的 46.2% 仅吞吐/13B。在 GQA 下 X 未必比 K/V 小，不能外推 Prefill、并发尾部或整服务。Ch45 已讲重建起点且核宽度，Ch54 另讲激活/直接 KV 混合的链路与算力配平。

### [Learning Monotonic Attention in Transducer for Streaming Generation](https://arxiv.org/html/2411.17170v1)

§3.1–3.2、§5–6、T2/T4、Fig.3：训练用前后向后验加权历史 context，不枚举整串对齐；MuST-C 英德/英西以不同 chunk 的 BLEU–AL 和非单调切片对比常规 Transducer。AL 是时序策略量，不是服务墙钟；选择对齐先验改变性能，不能取消因果流约束。

### [An In-depth Investigation of Sparse Rate Reduction in Transformer-like Models](https://arxiv.org/html/2411.17182v1)

§3–6、Figs. 2–4、T1–2：重查 CRATE-C 中更新式与近似实现的对应，逐层逐 epoch 记录 SRR，再对同 CRATE 家族多个变体比较相关性及实际加正则后的 CIFAR-10/100 精度。优化方向、经验关联与正则增益是三条证据；模型族/数据/训练范围有限，非一般 Transformer 泛化定律。因原推导与实现对应纠错深入，报告保该负面边界。

### [Interleaved Scene Graph for Interleaved Text-and-Image Generation Assessment](https://arxiv.org/html/2411.17188v1)

§3–5、Fig. 2、T3、Fig. 5：把任务拆成结构、块、图内的图节点与要求，另做整体验收；T3 与人工标签比较，组合生成和统一模型在各层次差异不一。图抽取器和 VQA 评估器能共犯错误；Agent 改动多处且非完全等预算，不用综合百分比证明编排优越。

### [PIM-AI: A Novel Architecture for High-Efficiency LLM Inference](https://arxiv.org/html/2411.17309v1)

§2–5、Fig. 2–3、T1：在 DRAM 逻辑 die 上放张量/向量执行单元，保接口兼容目标；云与移动模型以模拟器、设备 profile 及不同 TCO/energy 模型比较。成本、能耗、可制造性和吞吐都不是硅片实测；短请求/非带宽瓶颈不得直接继承倍率。

### [The Extractive-Abstractive Spectrum: Uncovering Verifiability Trade-offs in LLM Generations](https://arxiv.org/html/2411.17375v1)

§4–8、T1–3：五类输出操作点、七系统、四类查询分别比较陈述的来源与引用核验，不能由引用数代理 entailment，人的效用与验证时间也并不同向。参考实现未满足在线开销且任务分布影响选择；Ch76 已按证据链任务分别验证来源和结论，报告留此人评边界。

### [Object-centric proto-symbolic behavioural reasoning from pixels](https://arxiv.org/html/2411.17438v1)

§3–5、Figs. 2–5：在 Active dSprites 2D/3D 用像素对象表示形成条件目标，再让低级规划器施力；与已知状态的 oracle 和全/部分观察 PPO、SAC 比执行轨迹误差。可处理合成状态突变不是自然场景中可标识、可干预和安全的保证；不把内部目标当环境事实。

### [VLRewardBench: A Challenging Benchmark for Vision-Language Generative Reward Models](https://arxiv.org/html/2411.17451v1)

§2–4、T2、Figs. 4–5：公开题集候选经人验 1,250 组，16 模型作生成式评估者；Best-of-N 相关性来自 MMMU-Pro 配套设置。增加判断次数对 GPT-4o 和 mini 的收益不同，判别关联非跨模型因果，现有题集可污染；不据此授长期准入阈值。

### [WF-VAE: Enhancing Video VAE by Wavelet-Driven Energy Flow for Latent Video Diffusion Model](https://arxiv.org/html/2411.17459v1)

§3.2–3.3、§4.2–4.4、T1–4、Figs. 3–4：小波低频通路与各层因果缓存分责，缓存按卷积核/stride 控制重建块界；WebVid/Panda 测重建，SkyTimelapse/UCF-101 另验下游。H100 FP32 的 32/33 帧编码解码和 A/B 组件消融不等整视频生成加速；已有 Ch23 区分 codec 时间状态与生成端，Ch49 另讲因果卷积逐层激活的实际复用；本受限视频重建结果不推出新的通用发布合同，暂仅作报告案例。

### [ShowUI: One Vision-Language-Action Model for GUI Visual Agent](https://arxiv.org/html/2411.17465v1)

§3–4、Figs. 2/5、T1–4：连通视觉 patch 的相似关系用于选择，不是选择授权动作；训练 2B 模型把多个动作语句与同一截图配对。ScreenSpot 定位、Mind2Web、AITW 和 MiniWoB 的评估层不同，33% token/1.4× 是训练消融不是在线完成速度。遮挡及交互状态变化仍需重新观测与权限检查。

### [Towards Precise Scaling Laws for Video Diffusion Transformers](https://arxiv.org/html/2411.17470v1)

§2–4、Figs. 2–7、T1–3、App. C：在固定 video token 化/帧和低分辨率下拟合 0.017–0.26B、2–12B token 的最优 LR/批量，1.07B 上做 4B/10B held-out 网格。另以实际 0.719B 做预算/损失检验；固定不佳超参会扭曲斜率。论文性能代理是 validation loss，不把摘要 40.1% 当服务时延；没有 LR decay/分辨率/FPS 外推保证。Ch7 及 TRAIN-PRETRAINING 已有 recipe、同配置和 pilot 调参成本限制。

### [What's in the Image? A Deep-Dive into the Vision of Vision Language Models](https://arxiv.org/html/2411.17491v1)

§4–5、Fig. 2/5、T1：分别屏蔽 query 或输出到 image token 的连接，query 可携粗图意，但细对象信息损失；层序/区域和模型改变结果。LLM-as-judge 与 MME-Perception 的代理有限，不把额外裁剪视作保持视觉事实。Ch23 已有视觉写入、回读和长图 token 的独立验收。

### [Inference Scaling FLaws: The Limits of LLM Resampling with Imperfect Verifiers](https://arxiv.org/html/2411.17501v1)

§3–5、Fig.1/4、App. A.2：固定问题、同分布独立重采、首个通过就交付时，K 次接受概率趋近 1（若非零通过），已通过中真正确的比例却仍是 P(correct|pass)。原基础单测为 verifier，EvalPlus 扩集为更强但非完备代理，排除有 oracle 缺陷的题，并对未观察到 pass 场景给上下界。加入错误净负效用才会出现最佳 K<10 的若干实测工作点；不推广到独立重判、树搜索或所有任务。Ch7 已明确 N/D/K 的条件和验证成本，Ch79 另说明通过 predicate 不代独立验收。

### [On Statistical Rates of Conditional Diffusion Transformers: Approximation, Estimation and Minimax Optimality](https://arxiv.org/html/2411.17522v1)

§3–4、T1、App. B.3：按两种 Hölder 假设区分有强尾条件和一般分布的条件 score 逼近、用估计器联接 distribution 误差，另给无条件 minimax 与线性低维 latent 的界。线性子空间不是实际非线性 VAE；模型复杂度/误差上界不等训练实耗或视频质量。

### [Pushing the Limits of Large Language Model Quantization via the Linearity Theorem](https://arxiv.org/html/2411.17525v1)

§3.2–3.3、§4.1–4.4、§5、Apps. D/E：局部最优（或无偏扰动）、三阶光滑、重标 Hessian 近块标量给期望 PPL 的小扰动二阶近似。HIGGS 用 Hadamard + MSE grid，非均匀位宽另估灵敏度再动态规划。FLUTE/RTX4090 Llama-3.1-8B T1 按 batch/bit 单列，含旋转成本；Llama/Qwen 的有限 PPL/任务质量不能由误差代理担保，极低位与层交互是反边界。Ch49 已分层内误差、近邻交互、位预算与真实 kernel 产物，保历史理论佐证，不回写全局等价。

### [Scaling Speech-Text Pre-training with Synthetic Interleaved Data](https://arxiv.org/html/2411.17607v1)

§2.1–2.4、§3.1–3.3、Fig.2–3、T1–3：ASR 监督 VQ，在 text→token 模型直接合成交错表示，GLM-4-9B-Base 做 1T token 训练，其中 600B 交错语料，仍混真实语言和语音数据；1.5B 受控消融中 12.5Hz 的收益不可由同 token 预算单独归于语义率，因为实际语音时长也改。6.25Hz 的信息损失是反例；spoken QA、重建与对话微调不同，合成和解码费用不能隐去。Ch23 已有时间、表示速率与 codec 职责；直接生成离散语音码是 Ch27 合成语料的条件实现案例，但并未对独立的波形先合成路线做同预算控制，非生产 lineage 合同修订，故仅报告。

### [Accelerating Vision Diffusion Transformers with Skip Branches](https://arxiv.org/html/2411.17616v1)

§3.2–3.4、§4.2–4.4、Fig.3、T1–3：新增浅深 skip branch 训练；跳步从当前最浅结果和上一步的深层特征恢复末块求值，非直接用旧输出。8×H100 训练和单 A100 测试不能相加；UCF101 50-step DDIM 的质量和 250-step DDPM 的计时不同协议。缓存频率加大后仍有指标反退，也没有把所有收益归 cache 本身；因更改模型/执行合同深入。Ch24 已承载旧状态、新条件消费者与轨迹误差费用。

### [Toward High-Performance LLM Serving: A Simulation-Based Approach for Identifying Optimal Parallelism](https://arxiv.org/html/2411.17651v1)

§3.2–3.7、§4.1–4.4、T1–3：profiling+Transformer IR 模板展开三种并行，模拟依到达和活跃 batch 变化的执行。vLLM 0.6.0/8×H100 SXM 80GB 验证可部署方案；作者最大 4.42× 还假设 cell-level DP，不能当所有配置实机提升。成本估计绑 Azure 租价与选参集，模拟错序须实测重排，不签任意集群尾 SLO。

### [Attamba: Attending To Multi-Token States](https://arxiv.org/html/2411.17685v1)

§3–5、Figs.4/6/7、App. A：K/V 用分块 SSM 形成边界状态，近端仍保较密的 leading tokens；在固定 chunk 下历史 attention 二次项仅缩常数，固定块数（或受限访问）才改变增长律。约 60M 参数、通常 1B token，扩展到 8B token；WikiText2 偏局部，dense 大 KV 可更强，部分 iso-memory 对照更改宽度/SWA。未实测实际 serving，不能宣称长距事实无损；Ch22 已覆盖显式历史、有限状态与分块可检索混合。

### [Rethinking Token Reduction in MLLMs: Towards a Unified Paradigm for Training-Free Acceleration](https://arxiv.org/html/2411.17686v1)

§2–4、T1–3：用去构对照说明各阶段实现迁移不保证同分；FiCoCo-V/L 在不同位置选取与合并，LLaVA-1.5 7B/13B 评估。FLOPs、实际测试的显存和端到端延迟非同一指标，更多压缩会丢位置/语义，缺生产长度和并发口径。保有限分析术语而非通用策略。

### [Visatronic: A Multimodal Decoder-Only Model for Speech Synthesis](https://arxiv.org/html/2411.17690v1)

§2.2–2.3、§3、T1–3、App.B：VoxCeleb2 的视频、文本和 mel 离散码用同一 decoder 调度，比较 VT/TV 顺序、单模态和 LRS3 未见测试。WER、TimeSync 和人评自然度/同步不必同赢，原稿的人评含区间；不把同一 embedding 空间当部署流式、身份授权或自然同步保证。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或恢复授权时定点重开。
- 外部终态保留项：Meta、MiniMax 当前官方入口没有可核实的当日历史研究目录切片，不用于正面证据、Books 或无遗漏断言。若取得同时代官方 dated archive／release 原件，只复开各自 11-27 主题切片，不重做 arXiv。
- 授权隔离：腾讯整源及不可分项、Google 的具名 OpenReview FDruZlKWUb 保持暂停；不作正面证据、Books 或覆盖结论，不请求镜像。仅在用户明确恢复对应范围后重开。

窗外：QwQ-32B-Preview 的日期为 2024-11-28 北京，由对应窗口处理；Star Attention、自蒸馏与 Adaptive Deployment 的已核早稿不因 arXiv 挂载重计本窗。日期和位置见[原始记录](../_sources/daily-20241128/SOURCES.md#单项身份与排除)，不跟进旧日报或周报。

## 6. 复核

复核者：主智能体（独立于当日报告作者）

结论：通过

核对原榜三段和题摘切片，用 31 条在窗记录逐项对照机制、所用证据和 Books 处置。定点核 DICE 的状态步龄、KVPR 的重算/搬运重叠、非完美验证器下首个通过的条件正确率及视频扩散的调参预算；按覆盖、贡献、早稿与修订分层抽检排除，包括 Star Attention 的较早作者公开、重复公开的 DSTC 与纯署名修订，并确认具名暂停项没有恢复。保留 SpeechLM、WF-VAE 的条件案例，不把已覆盖的上位原理误说成现有实现。Ch24 DICE 段由非书段作者对照 exact-v1 §4.1、同步退路与邻段，实际写入已核。V3、章节链接和新文件空白检查通过；外部档案与授权缺口仍限制召回结论。
