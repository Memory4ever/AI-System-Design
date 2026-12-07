# Daily Research — 2024-10-04

**规范：** V3
**窗口：** 2024-10-03 ～ 2024-10-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:37:09+08:00

## 1. 结论

北京时间 10-03 的 arXiv 当日原榜为 428 New、61 Cross、360 Replacement。按模型、训练、推理与 Agent 主题初筛，并定点核机构原文与 RIFE 合并。61 个材料家族完成证据审阅，其中 14 项深入、47 项标准。

ConServe 将离线 KV 的后台准备与实际让出分开，收进 Ch56。HarmoniCa 将受自身缓存影响的学生去噪轨迹送给全算教师，并区分单步刷新代理和最终质量，收进 Ch24。Fira 的有限低秩残余证据、Trail 的长度估计与既有 owner 分工继续共存。Canvas 的公开推出和 Movie Gen 官方公布属于下一自然日，未混入本日证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[历史研究首页](https://web.archive.org/web/20241002165447id_/https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API history](https://developers.openai.com/api/docs/changelog) 查 10-02→10-04，定点 Canvas 日期。 | 受阻 | 10-03 资金稿关闭；Canvas 的时区冲突及公开推出原件见 §5，缺当期逐条研究档。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[窗内 News 回放](https://web.archive.org/web/20241002184307id_/https://www.anthropic.com/news)、[API 历史](https://platform.claude.com/docs/en/release-notes/overview)。 | 受阻 | 回放最近可定位产品研究 Contextual Retrieval 09-19，缺后半日和专门日期档。 |
| SRC-GOOGLE-AI | [DeepMind 旧档 p4](https://deepmind.google/research/publications/page/4/)、[Research 2024](https://research.google/pubs/?category=2024)、[Vertex 日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 10-01→10-04。 | 受阻 | 日志近项未见本窗独立变化，日级研究目录缺；既有验证挑战身份止。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[AI News p10](https://ai.meta.com/blog/?page=10) 10-02→10-04、[10 月工程档](https://engineering.fb.com/2024/10/) 与 Movie Gen 技术项目定点。 | 受阻 | 10-04 官宣转隔日，缺目标日 FAIR 日期档。 |
| SRC-QWEN | [Blog p5](https://qwenlm.github.io/page/5/) 与 [p6](https://qwenlm.github.io/page/6/)，定点 [VL 72B](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main) 和 [AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)。 | 已检查 | 可核相邻技术发布和工件无当窗独立变化。 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)、[旧版日志](https://api-docs.deepseek.com/updates/) 09-05→12-10、[V2.5 历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)。 | 已检查 | 可检当期定点没有本日新工件。 |
| SRC-MOONSHOT | [Kimi 日期日志](https://platform.kimi.com/blog/posts/changelog) 与 [组织仓](https://github.com/orgs/MoonshotAI/repositories)查 09-30 前事件及后续。 | 已检查 | 09-30 平台上线已交归真实日；无新的目标日作者工件。 |
| SRC-TENCENT-HUNYUAN | 保用户整源及已识别同身份停止。 | 受阻 | 仅用户解除相应停止且原始入径可用才定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[p2](https://www.zhipuai.cn/zh/research?page=2)、[官方版本说明](https://docs.z.ai/release-notes/new-released) 与 CogVideo 日期化 PR，再核 [CogVideo 主支](https://github.com/zai-org/CogVideo/commits/main/?since=2024-10-02&until=2024-10-04)和 [GLM-4 主支](https://github.com/zai-org/GLM-4/commits/main/?since=2024-10-02&until=2024-10-04)。 | 受阻 | PR 首开 0、合并 #358；主支入口已回补本窗静态提交，仍缺智谱旧研究切片。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers)和 2024 论文、博客各四页、[组织仓](https://github.com/orgs/ByteDance-Seed/repositories)。 | 受阻 | 论文返 19/18/10/0 但总 52，博客返 2/0/0/0 但总 31。实际 stops 和重开见附件。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[千帆日志](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)、[仓 release](https://github.com/PaddlePaddle/ERNIE/releases) 与 [ERNIE 主支限日](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-10-02&until=2024-10-04) 定点上下窗。 | 受阻 | 主支窗口无可见提交，仍缺当期历史技术目录。 |
| SRC-XIAOMI-MIMO | [项目站](https://mimo.xiaomi.com/)、[组织](https://github.com/XiaomiMiMo)、[初稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 当期尚无 MiMo 项目。 |
| SRC-MINIMAX | [英](https://www.minimax.io/blog)、[中](https://www.minimaxi.com/blog)与 [Tech Blog](https://agent.minimax.io/docs/techblog)，双语新闻 API p8→p10 和组织。 | 受阻 | 当前日期切片最早 EN 2025-02、CN 2024-10-23，缺历史具名正文。 |
| SRC-ARXIV | [旧榜](https://web.archive.org/web/20241003020136id_/https://arxiv.org/list/cs/new)、[目标榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new)和[窗末](https://web.archive.org/web/20241003155022id_/https://arxiv.org/list/cs/new)。约定 12 类技术主题与登记补检 [DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-02T16%3A00%3A00Z+TO+2024-10-03T16%3A00%3A00Z%7D&page%5Bsize%5D=100&sort=registered%2Cdoi)。 | 已检查 | New/Cross 489 个准确身份均对到登记，登记时刻不用作官方发布时间。原件恢复限制见附件。 |
| 表外：[NVIDIA OpenMathInstruct-2](https://huggingface.co/datasets/nvidia/OpenMathInstruct-2) | 由论文具名仓触发，读取 [原始工件 commit 历史](https://huggingface.co/api/datasets/nvidia/OpenMathInstruct-2/commits/main?p=4&limit=50)。 | 已检查 | 首份可见 Upload dataset 的提交字段为 10-02T18:58:05Z；仓的初始对象更早。实验和样本范围以原论文为准。 |
| 表外：[LLaVA-Video 作者项目仓](https://github.com/LLaVA-VL/blog) | 由精确文稿和两个原始小时文件的公共 PushEvent 确定技术稿公开角色。 | 已检查 | 不以网页地址或提交时钟确定其他发布角色。 |

[原榜、日期、版本差分与本窗停止](../_sources/daily-20241004/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MoS：按层、按秩复用 LoRA 参数分片](https://arxiv.org/html/2410.00938v1) | 2024-10-03 | 在 LoRA 各层／秩之间共享参数，同时保留层和秩的可分性。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 层、秩和任务兼容依具体实验 |
| [Draft on the Fly：依输入构造投机 draft](https://arxiv.org/html/2410.01028v1) | 2024-10-03 | 按当前输入的注意力残差相似度选自投机 draft 执行子网。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 省 draft 层仍需原 verifier 与可比温度 |
| [Trail：从已生成状态估计剩余长度](https://arxiv.org/html/2410.01035v1) | 2024-10-03 | 用进行中请求中间状态更新剩余长度，再交给有显存约束的短作业优先。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 · `INFER-SCHEDULING` [Ch56 请求时长估计与抢占](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [MOSEL：多语语音数据和派生转写](https://arxiv.org/html/2410.01036v1) | 2024-10-03 | 把公开原始音频、可用文本、许可和派生 ASR 标签分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保语料、派生标注及许可证的边界 |
| [Rationalyst：隐式理由用于路径选择](https://arxiv.org/html/2410.01044v1) | 2024-10-03 | 先学补出隐式理由，再将它当路径选择的过程评价信号。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 仅所测的合成过程监督和阶段结果 |
| [Concept Space Alignment in Multilingual LLMs](https://arxiv.org/html/2410.01079v1) | 2024-10-03 | 以配对概念测试跨语言表示方向的可恢复性。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 跨语对齐依种子词义和模型 |
| [nGPT：在单位球面组织 Transformer 更新](https://arxiv.org/html/2410.01131v1) | 2024-10-03 | 让 residual 的几何更新、softmax logits 的尺度参数与优化器参数尺度分别承担不同职责。3 + 2 + 2 = 7 | 深入完成 | 仅报告 · Ch17 已解释表示方向和残差后归一，整套配方中的局部因果未隔离 |
| [BordIRlines: A Dataset for Evaluating Cross-lingual Retrieval-Augmented Generation](https://arxiv.org/html/2410.01171v1) | 2024-10-03 | 跨语检索比较证据语种变化时对答案立场、证据可得性与一致性的影响。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 依检索源语种和视角人口 |
| [Effective Tuning Strategies for Generalist Robot Manipulation Policies](https://arxiv.org/html/2410.01220v1) | 2024-10-03 | 让一组控制任务反查通用机器人微调的配置依赖。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保所测微调场景和环境 |
| [ConServe：先镜像 KV 再让出在线容量](https://arxiv.org/html/2410.01228v1) | 2024-10-03 | 在线优先不必等抢占当口把整份离线 KV 移走。3 + 3 + 2 = 8 | 深入完成 | 整合 · `INFER-SCHEDULING` [Ch56 在线抢占](../../../../books/part-05-inference-system/56-inference-scheduling.md#在线优先的抢占必须同时移交-compute-与-kv) |
| [Dual Approximation Policy Optimization](https://arxiv.org/html/2410.01249v1) | 2024-10-03 | 策略镜像下降的近似误差可在镜像映射诱导的对偶几何下度量。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 理论只覆盖声明的镜像近似 |
| [Transformers Handle Endogeneity in In-Context Linear Regression](https://arxiv.org/html/2410.01265v1) | 2024-10-03 | 在声明工具变量的合成线性环境检验 transformer ICL 能否实现两段估计。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保已观测 IV 的合成边界 |
| [Closed-loop Long-horizon Robotic Planning via Equilibrium Sequence Modeling](https://arxiv.org/html/2410.01440v1) | 2024-10-03 | 长程规划把提议动作序列和环境返回后的再规划分开验收。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 普通机器人有限闭环验证 |
| [Foldable SuperNets: Scalable Merging of Transformers with Different Initializations and Tasks](https://arxiv.org/html/2410.01483v1) | 2024-10-03 | 不同初始化模型先学层间特征桥，再将线性接口折回推理图。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 仅在可折叠的模型结构与匹配训练 |
| [LongGen：混合长上下文读写](https://arxiv.org/html/2410.01485v1) | 2024-10-03 | 部分层保完整长上下文，另一些层联合训练和部署压缩 KV。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保同配置训练与架构联合差 |
| [Extending Context Window of Large Language Models from a Distributional Perspective](https://arxiv.org/html/2410.01490v1) | 2024-10-03 | 长度外推还要比不同维度原训练旋转角分布。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 · `MODEL-POSITION-ENCODING` [Ch13 RoPE 的不同频率和外推](../../../../books/part-02-model/13-position-encoding.md) |
| [InfiniPot：连续淘汰与未来重要性代理](https://arxiv.org/html/2410.01518v1) | 2024-10-03 | 在有限 KV 可驻留时先阶段性压缩历史，再以未来重要性的代理选保留。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定有界历史和催化 prompt 代理 |
| [OpenMathInstruct-2：题目与解法的合成预算](https://arxiv.org/html/2410.01560v1) | 2024-10-03 | 数学数据放大时分别匹配问题覆盖、合成作答与清理精度。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保问题覆盖、答案源与清理口径 |
| [Fira：低秩统计与梯度残差更新](https://arxiv.org/html/2410.01623v1) | 2024-10-03 | 压低持久优化器状态仍可作用原梯度子空间外的分量。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 · `TRAIN-PRETRAINING` [Ch28 低秩训练的残差路径](../../../../books/part-04-training-system/28-pretraining.md#low-rank-pretraining-不能只用-perplexity-验收) |
| [VinePPO：按推理步骤采样后续回报](https://arxiv.org/html/2410.01679v1) | 2024-10-03 | 无 critic 头时，从实际推理步骤前缀分叉估计局部 continuation value。3 + 2 + 2 = 7 | 深入完成 | 仅报告 · 具体步骤划界和 MC 续写预算，Ch32 已包含真实 rollout 估值的选择 |
| [HarmoniCa：沿实际缓存轨迹训练缓存门](https://arxiv.org/html/2410.01723v1) | 2024-10-03 | 训练缓存门时，让学生先体验它在线真正制造的偏差。3 + 2 + 2 = 7 | 深入完成 | 整合 · `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Cache 轨迹误差](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态) |
| [Locret：训练保留分数并逐块驱逐](https://arxiv.org/html/2410.01805v1) | 2024-10-03 | 用预测未来重要性的独立小头做 KV 驱逐，而非每个新 query 都先查完整历史。3 + 2 + 2 = 7 | 深入完成 | 仅报告 · 保 out-of-distribution 驱逐风险与实现代价 |
| [Disentangling Latent Shifts of In-Context Learning Through Self-Training](https://arxiv.org/html/2410.01508v1) | 2024-10-03 | 把同一任务的演示模式对输出的影响从 query 输入表征中分解观察。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受少样本和教学生产限制 |
| [InstaTrans: An Instruction-Aware Translation Framework for Non-English Instruction Datasets](https://arxiv.org/html/2410.01512v1) | 2024-10-03 | 翻译训练指令时把提示、输入、输出的约束联动核验。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 成对韩语指令与数据字段限定 |
| [Robo-MUTUAL: Robotic Multimodal Task Specification via Unimodal Learning](https://arxiv.org/html/2410.01529v1) | 2024-10-03 | 同一机器人任务的文字、参考观测分别学可替换任务接口。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 任务接口与实机控制分开 |
| [Seeing Eye to AI: Human Alignment via Gaze-Based Response Rewards for Large Language Models](https://arxiv.org/html/2410.01532v1) | 2024-10-03 | 眼动可作为偏好模型的读者响应辅助变量，须与答案质量独立检验。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 保视线代理和读者取样 |
| [Edge-preserving noise for diffusion models](https://arxiv.org/html/2410.01540v1) | 2024-10-03 | 扩散前向过程在早段保结构、后段回到近各向同性噪声。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 只有限噪声机制和数据/采样条件 |
| [Lines of Thought in Large Language Models](https://arxiv.org/html/2410.01545v1) | 2024-10-03 | 用隐藏态轨迹检测模型训练与文本生成中的低维方向。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 隐藏轨迹是可视统计 |
| [MM-LDM: Multi-Modal Latent Diffusion Model for Sounding Video Generation](https://arxiv.org/html/2410.01594v1) | 2024-10-03 | 视频和音频先各自压缩，再把同一时间片的局部和全局表示分配给联合 denoiser。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保双模态压缩与同步指标 |
| [Upcycling Instruction Tuning from Dense to Mixture-of-Experts via Parameter Merging](https://arxiv.org/html/2410.01610v1) | 2024-10-03 | 稠密 upcycling 的差异专家用多个训练时点的适配状态产生。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 仅同训练链中挖专家，需单测路由 |
| [On The Adaptation of Unlimiformer for Decoder-Only Transformers](https://arxiv.org/html/2410.01637v1) | 2024-10-03 | decoder-only 的跨 chunk 长历史用额外 cross attention 和检索，而不把原始上下文窗口当已扩大。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 额外跨注意力和检索成本 |
| [Efficient Long-range Language Modeling with Self-supervised Causal Retrieval](https://arxiv.org/html/2410.01651v1) | 2024-10-03 | 长程 Causal Retrieval 以当前下一个 token 损失训练检索，不让未来块泄露给检索器。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保训练和检索信号配置 |
| [Unleashing Parameter Potential of Neural Representation for Efficient Video Compression](https://arxiv.org/html/2410.01654v1) | 2024-10-03 | 把视频坐标隐式表示中的等结构参数复用检验成码率／质量权衡。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 局限视频隐式压缩与剪率 |
| [Bridging Context Gaps: Leveraging Coreference Resolution for Long Contextual Understanding](https://arxiv.org/html/2410.01671v1) | 2024-10-03 | 长文问答先通过子文档指代聚合恢复实体，再评后段回答。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 指代错误可能污染查找 |
| [PHI-S: Distribution Balancing for Label-Free Multi-Teacher Distillation](https://arxiv.org/html/2410.01680v1) | 2024-10-03 | 多 teacher 特征先按动态范围规整，避免训练目标被高方差来源主导。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · teacher 统计不等语义权重 |
| [Positional Attention: Out-of-Distribution Generalization and Expressivity for Neural Algorithmic Reasoning](https://arxiv.org/html/2410.01686v1) | 2024-10-03 | 用明确位置传递假设刻画算法型 Transformer 可泛化范围。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 理论传递和 oracle 假设限定 |
| [Why context matters in VQA and Reasoning: Semantic interventions for VLM input modalities](https://arxiv.org/html/2410.01690v1) | 2024-10-03 | 在 VQA 中逐模态干预以量回答、理由和不确定性是否分离。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 局部输入干预只作诊断 |
| [FactAlign: Long-form Factuality Alignment of Large Language Models](https://arxiv.org/html/2410.01691v1) | 2024-10-03 | 长答案事实性采用句级奖励消费，不以整体正确率反投每句。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 独立事实评分人口和句切法 |
| [U-shaped and Inverted-U Scaling behind Emergent Abilities of Large Language Models](https://arxiv.org/html/2410.01692v1) | 2024-10-03 | 规模表现可因打分函数和概率分布共同变化呈 U 或倒 U。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受限模型家族和分数口径 |
| [Accelerating Auto-regressive Text-to-Image Generation with Training-free Speculative Jacobi Decoding](https://arxiv.org/html/2410.01699v1) | 2024-10-03 | 图像 token 的并行 Jacobi 草拟增加随机化后仍须按目标分布核验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 图像 AR 的受控采样配置 |
| [$\mathcal{D(R,O)}$ Grasp: A Unified Representation of Robot and Object Interaction for Cross-Embodiment Dexterous Grasping](https://arxiv.org/html/2410.01702v1) | 2024-10-03 | 跨末端手转移抓取时预测手—物相对距离，再恢复具体手部构型。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保指定末端几何和台架 |
| [Interpretable Contrastive Monte Carlo Tree Search Reasoning](https://arxiv.org/html/2410.01707v1) | 2024-10-03 | 用有区分度的过程分数引导树搜索而不移交独立终态校验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 搜索/验收分工与预算 |
| [Towards a Theoretical Understanding of Synthetic Data in LLM Post-Training: A Reverse-Bottleneck Perspective](https://arxiv.org/html/2410.01720v1) | 2024-10-03 | 合成数据学习的泛化界显式计及教师与采样 population 差。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 理论依教师及 M.I. 估计假设 |
| [Evaluating Robustness of Reward Models for Mathematical Reasoning](https://arxiv.org/html/2410.01729v1) | 2024-10-03 | 数学 reward 的一正多负习题测错选和优化后实际指标不一致。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 一正多负与真实优化分别解释 |
| [Recursive Abstractive Processing for Retrieval in Dynamic Datasets](https://arxiv.org/html/2410.01736v1) | 2024-10-03 | 动态语料先限检索集合，再局部重建 query-focused 摘要树。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 查询时建树在候选范围内 |
| [LEOPARD : A Vision Language Model For Text-Rich Multi-Image Tasks](https://arxiv.org/html/2410.01744v1) | 2024-10-03 | 多图文字任务的模型要分别配图像高分辨率与跨图引用预算。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 同模型多图文本预处理 |
| [Not All LLM Reasoners Are Created Equal](https://arxiv.org/html/2410.01748v1) | 2024-10-03 | 小模型推理成本和正确形式的关系必须绑模型家族与任务检查。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 小模型与指令和数据算力分离 |
| [Trained Transformer Classifiers Generalize and Exhibit Benign Overfitting In-Context](https://arxiv.org/html/2410.01774v1) | 2024-10-03 | 把 context 标签噪声的记忆与新 query 的泛化分开检验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 理论局限特定混合与标签噪声 |
| [Open-RAG: Enhanced Retrieval-Augmented Reasoning with Open-Source Large Language Models](https://arxiv.org/html/2410.01782v1) | 2024-10-03 | 检索触发、支持和干扰证据分别入训练，附有限稀疏专家适配。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据相关与允许检索分开 |
| [When a language model is optimized for reasoning, does it still show embers of autoregression? An analysis of OpenAI o1](https://arxiv.org/html/2410.01792v1) | 2024-10-03 | 用生成目标频率和实现难度对 o1 任务行为作可观测分离。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 只保外显对照 |
| [Bellman Diffusion: Generative Modeling as Learning a Linear Operator in the Distribution Space](https://arxiv.org/html/2410.01796v1) | 2024-10-03 | 采样分布的 scalar 场与 gradient 场有各自用途，须按稳态条件检验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 稳态和受限追踪条件 |
| [ParallelSFL：设备分簇后的异构 split 训练](https://arxiv.org/html/2410.01256v1) | 2024-10-03 | 按吞吐、链路和标签支持成簇，再协调各簇本地步频及整模聚合。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 局部边缘图像模型验证 |
| [Toward a Holistic Evaluation of Robustness in CLIP Models](https://arxiv.org/html/2410.01534v1) | 2024-10-03 | 早期评价的实质扩展增加图文双向检索、3D 腐蚀与视觉编码器固定后的语言头对照。重要修订，不重复评分 | 深入完成 | 仅报告 · 窄评价协议与预训练混杂 |
| [FastCLIP v3：有限资源的大规模重新对照](https://arxiv.org/html/2407.01445v3) | 2024-10-03 | 同族以新的 xlarge 配方替换关键 ImageNet 质量证据。重要修订，不重复评分 | 深入完成 | 仅报告 · 比较限各版共同设置 |
| [LLaVA-Video：早期公开的合成视频指令数据说明](https://github.com/LLaVA-VL/blog/blob/c7baa86c149dd3858129388de89ee033987c42fe/2024-09-30-llava-video/index.html) | 2024-10-03 | 把视频时序采样、不同问题和描述类型写入同一训练数据流程，区分合成集规模与实际混合训练。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 此角色仅为旧公开说明与局部混合对照 |
| [Late Chunking: Contextual Chunk Embeddings Using Long-Context Embedding Models v2](https://arxiv.org/html/2409.04701v2) | 2024-10-03 | 原先整文编码后分块求池化，现在给超窗口文本和 span-pool 训练选项。重要修订，不重复评分 | 深入完成 | 仅报告 · 长窗口、重叠与训练预算另记 |
| [Attention Score is not All You Need for Token Importance Indicator in KV Cache Reduction: Value Also Matters v2](https://arxiv.org/html/2406.12335v2) | 2024-10-03 | 价值感知 KV 筛分补实施后的生成 throughput／显存测量。重要修订，不重复评分 | 深入完成 | 仅报告 · 只补局部费用，不改既有驱逐原理 |
| [Observational Scaling Laws and the Predictability of Language Model Performance v3](https://arxiv.org/html/2405.10938v3) | 2024-10-03 | 公开记录的观测 scaling 拟合有可复测的晚到模型外推样本。重要修订，不重复评分 | 深入完成 | 仅报告 · 预注册外推和性能事件分开 |
| [S2-Attention: Hardware-Aware Context Sharding Among Attention Heads v3](https://arxiv.org/html/2407.17678v3) | 2024-10-03 | S2 新把稀疏逻辑 Q 小块与物理 kernel tile 大小解耦。重要修订，不重复评分 | 深入完成 | 仅报告 · 具名 kernel 支持和新消融 |
| [LLM-as-a-Judge & Reward Model: What They Can and Cannot Do v2](https://arxiv.org/html/2409.11239v2) | 2024-10-03 | 旧双语判断评测补同题英韩和难度层级的挑战集。重要修订，不重复评分 | 深入完成 | 仅报告 · 英韩任务/难度实际证据 |
| [CogVideoX #358：RIFE 补边恢复的实质修正](https://github.com/zai-org/CogVideo/pull/358) | 2024-10-03 | 纠正高相似分支对零补边和非零补边使用同一裁切的错误。重要修订，不重复评分 | 深入完成 | 仅报告 · 固定补丁的四类空间恢复边界 |

## 4. 证据与知识整合

### [MoS：按层、按秩复用 LoRA 参数分片](https://arxiv.org/html/2410.00938v1)

§§3.1–3.4/Fig.2 拆共享 shards、各层各秩索引、左右分解的配对解耦、向量拼接，减少独立低秩参数却保不同 readout。Table1 的纯 share 与 differentiation 不是同一操作，后段 instruction 任务和 rank／记忆仅依所测模型；复用权重不证明融合后低延迟、任意任务独立。 [New #4 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item4)。

### [Draft on the Fly：依输入构造投机 draft](https://arxiv.org/html/2410.01028v1)

§§3.1–3.2 与 Alg.1 从目标路径计算 attention 进出相似度并以受限规则拟每输入略过层，目标全模型仍单独核验；不同输入或模型的 mask 可能不同。Tables2–3 绑定任务、采样温度、生成长度与硬件，省掉的 draft 层既不是已证不重要，也不授目标端整批净加速。受限模式本日保留。 [New #33 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item33)。

### [Trail：从已生成状态估计剩余长度](https://arxiv.org/html/2410.01035v1)

§§3.1–3.3/Table1 对第 11 层特征训练轻量长度预测器，CPU/GPU 计算是两个费用路径。有限抢占按 KV 容量、时序和余量约束更新排序，预测值不提供完成与已释放内存的证明。§4 的任务与延迟平台同源配置，Ch56 已包括周期 hidden 长度提案和有成本抢占。 [New #38 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item38)。

### [MOSEL：多语语音数据和派生转写](https://arxiv.org/html/2410.01036v1)

§§2–4 汇总多欧语语音语料，并对无文本音频附条件式自动转写。95 万小时是合订音频容量，各源许可、转写语言/时间与特定监督训练范围不可互代；这是一份可审计的数据供给与稀疏人口证据，非权重/所有标签通用可用。 [New #39 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item39)。

### [Rationalyst：隐式理由用于路径选择](https://arxiv.org/html/2410.01044v1)

§§3.1–3.3/Figs2–3/Alg.1 对未标语料抽取作者定义的隐式理由并微调过程模型，推理时沿已有推理前缀给理由并比较 next steps。隐理由的合成提取、实际 path rank 和最终答案分账，实验不能证明恢复模型真实思维或过程打分在别题同校准。 [New #43 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item43)。

### [Concept Space Alignment in Multilingual LLMs](https://arxiv.org/html/2410.01079v1)

Fig.1、Tables1–2/Fig.2 把不同语言的 WordNet concepts 配对，固定向量表示后用少量种子对对齐并核 P@1。同语言资源、训练测试概念、词义选择与位置抽取定义结果，线性可对齐不证明原空间天然共享，更不证明文字输出跨语言语义等价。 [New #62 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item62)。

### [nGPT：在单位球面组织 Transformer 更新](https://arxiv.org/html/2410.01131v1)

§§2.1–2.6/Eqs4–10/Table1 看 embedding／weight normalization、各层可训练插值再回单位球，以及显式 Q/K、MLP 与 logits scale。既有 Ch17 解释半径、方向与残差后归一；本文多处一起变化，规模/样本效率随上下文、基线和等验证 loss，不能把任一局部改法或普适训练加速作书中断言。 [New #88 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item88)。

### [BordIRlines: A Dataset for Evaluating Cross-lingual Retrieval-Augmented Generation](https://arxiv.org/html/2410.01171v1)

方法与按源语言切片对照见 §§3–6；相同问题可以拿不同语言证据但来源本身不等质，语言效应与来源视角/检索能力可能混合。保数据集诊断及 population，非通用事实或语言因果排名。 [New #105 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item105)。

### [Effective Tuning Strategies for Generalist Robot Manipulation Policies](https://arxiv.org/html/2410.01220v1)

方法/实证分别给受控仿真或实机任务，检验训练组、可更新范围和视角选择与动作特性的耦合。低数据下个别策略有效是 finite test，保原动作约束，不把短台架结果推为未知机械臂/工具运行契约。 [New #123 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item123)。

### [ConServe：先镜像 KV 再让出在线容量](https://arxiv.org/html/2410.01228v1)

§§4.2–4.5/Figs3–4/§5 按在线 SLO profile 给离线 tokens 和 swap 资源，离线安全点由 worker 核对；生成时先逐步后台镜像新增 KV 到 host，工作副本仍驻 GPU，必要时才回收。只用已完成、可核的镜像恢复，未确认 KV 仍须重算/常规路径；离线批 Prefill 可在预算内叠恢复后的预取。§6 与 Fig8 的 online/offline workload、硬件、SLO 目标和争用适用范围须同时保留。 [New #129 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item129)。

### [Dual Approximation Policy Optimization](https://arxiv.org/html/2410.01249v1)

§§3–4 固定算法、镜像 map 与 divergence，和普通 L2 近似目标区分，使 function class 误差更贴更新实际消费；只在作者分析的一组假设下证界。控制环境表现不改变生产 RLHF 的 PPO 或一般神经函数近似收敛。 [New #137 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item137)。

### [Transformers Handle Endogeneity in In-Context Linear Regression](https://arxiv.org/html/2410.01265v1)

§§3.2–3.5/Algs1–2 将梯度式 2SLS 拆为可模拟算子，区分构造可表达与预训练样本上 excess loss。识别约束依工具变量与噪声结构；并不表明任意已部署模型可发现合法 IV、因果真值或相同学到的搜索轨迹。 [Cross #461 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item461)。

### [Closed-loop Long-horizon Robotic Planning via Equilibrium Sequence Modeling](https://arxiv.org/html/2410.01440v1)

原方法用平衡序列预测对候选反复修正，再执行本轮动作并读观察，长程目标约束由测试环境给出。只涵盖普通操纵或仿真，未授一次成功规划、求解普适收敛或绕过低层安全 envelope。 [New #232 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item232)。

### [Foldable SuperNets: Scalable Merging of Transformers with Different Initializations and Tasks](https://arxiv.org/html/2410.01483v1)

§§2.1–2.2/Figs2–3 以可训 merge/unmerge matrices 在教师隐藏层做目标，尝试跨任务及随机初始表征，部署折叠哪些线性映射依原结构。少样本额外合成、两教师前向及拟合均付费；不能从可折回主路径推出训练免耗、容量与多任务误差无损。 [New #252 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item252)。

### [LongGen：混合长上下文读写](https://arxiv.org/html/2410.01485v1)

§§3.1–3.3/Figs1–3/T1 的 LongGen 取中间全 attention 与上下 reduced-KV 分支，明确区别训练就消费局部信息与部署才强制压缩。主对照训练条件、长度、可比 kernel 和推理 workload 有限定；FLOPs、驻留和好坏长文本任务不合并。 [New #253 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item253)。

### [Extending Context Window of Large Language Models from a Distributional Perspective](https://arxiv.org/html/2410.01490v1)

§§2–4/Figs1–3 将周期角/频率轴的不同支持分别与插值、外推做对照，某些维度较适合保持、某些须修角度；受测 RoPE/Llama2 配置短/长结果各有边界。Ch13 已把频率分带和原分布外推写在同 owner；差额仅报告。 [New #256 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item256)。

### [InfiniPot：连续淘汰与未来重要性代理](https://arxiv.org/html/2410.01518v1)

§§3.2–3.4/Figs1–2 标出上个 chunk 的低评分 KV 先删除、未来询问未知可用一般 catalyst prompt 的注意力代理，与后见真实 question 的上界分开；过去/更新信息是另一指标。长输入曲线、用量与硬件设置不证明过淘汰信息恢复、兼容所有未来任务或完整端侧预算。 [New #270 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item270)。

### [OpenMathInstruct-2：题目与解法的合成预算](https://arxiv.org/html/2410.01560v1)

§2.2 的生成/扩展消融和 §3.1 语义去污染隔离合成问题、解题与监督消费；模型性能依强 teacher、题分布与参数规模。开放发布的许多成对样本不表示独立题数或所有合成答案都经人工确认，不能把相似清理当完整防泄漏证明。 [New #291 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item291)。

### [Fira：低秩统计与梯度残差更新](https://arxiv.org/html/2410.01623v1)

§§4.1–4.2/Eqs9–12/Figs2–3 用投影主更新经 optimizer 前后范数比缩放原梯度的正交残余，再限这部分的步间增长。没有逐元素完整 Adam moments，完整 gradient/weight 与刷新还在。Ch28 已有当前梯度残差回加和限制更新范数、全矩阵 optimizer 不等价；此处补当期对照，不重复原理。 [New #327 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item327)。

### [VinePPO：按推理步骤采样后续回报](https://arxiv.org/html/2410.01679v1)

§4/Fig4 以固定当前 policy 的多个续写在解题步骤边界平均终局得分，再做前后价值差的优势估计，只训练原轨迹。§6 的 MATH/GSM8K、分段和 rollout 数限制稳定性与成本；rollout 分岔非监督标签，额外生成与验证，不能以去 critic 等同更少资源。 [New #356 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item356)。

### [HarmoniCa：沿实际缓存轨迹训练缓存门](https://arxiv.org/html/2410.01723v1)

§4.2 Fig4/Eqs5–7 把 student 缓存的逐步轨迹用作后继状态，teacher 在同 student 输入做 full-compute reference。另从同初态强制某一步全刷新，比较末图差作时间权重，另用于当前步局部损失；不是端到端穿过最终图像反传的证明。§5 对受测模型步数/采样器多条质量-时延支路，固定全算、内存和训练仍付费。 [New #379 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item379)。

### [Locret：训练保留分数并逐块驱逐](https://arxiv.org/html/2410.01805v1)

§§3.2–3.4/Alg.1 用 QA 数据中所有回答 token 指向目标 token 的 softmax 前 attention 最大值，监督每层每个 KV head 的保留分数，带相邻平滑，离线标签与在线预测不同；连续 Prefill chunks 中固定容量排序，最新/local 及稳定项保护另费。L-Eval 和 LongBench、压缩模式、峰值显存与算子路径限定，不证恢复已删除 token 或可替换任意模型。 [New #427 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item427)。

### [Disentangling Latent Shifts of In-Context Learning Through Self-Training](https://arxiv.org/html/2410.01508v1)

§§2.1–2.2/Fig1 让 teacher 看演示和 query，student 只看 query，以 teacher 输出自训练，目标减轻示例 latent shift 直接作用输出。结果依少数分类任务、4–32 条示例和 LoRA；输出差不是真实隐空间因果分解，teacher 假标签与 adapter 仍收费。 [New #264 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item264)。

### [InstaTrans: An Instruction-Aware Translation Framework for Non-English Instruction Datasets](https://arxiv.org/html/2410.01512v1)

§3.1–3.3 与 Fig1/Table1 的目的非单句语法，重点是转换时保指令语义、对应输入和应答的必要字段。韩语作者对照依教师与评判人口，承担另作检验的成本，不泛化其他语种或跨语言模板持久兼容。 [New #265 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item265)。

### [Robo-MUTUAL: Robotic Multimodal Task Specification via Unimodal Learning](https://arxiv.org/html/2410.01529v1)

方法用独立单模态数据学习不同任务规格，并在共享 action policy 联合消费，分析同任务提示如何在训练/评估时选择。真实或模拟操纵的目标范围和 demonstration 人口已定，图示相似不保证安全动作、跨台架或 modality 缺失时自动等价。 [New #274 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item274)。

### [Seeing Eye to AI: Human Alignment via Gaze-Based Response Rewards for Large Language Models](https://arxiv.org/html/2410.01532v1)

§§3–4/Fig1/Table1 先计算/生成给定输入的眼动特征，再与偏好数据适配奖励；真实人类与合成 eye-tracking 代理及固定阅读场景不可合为真值。只留证据混杂，未以注视时间量模型品质或训练因果。 [New #276 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item276)。

### [Edge-preserving noise for diffusion models](https://arxiv.org/html/2410.01540v1)

§§4.1–4.2/Fig1 用输入边缘/敏感度调早期噪声并随时间削弱，终态仍要能从标准底分布采样。§5 跨像素/latent 的实验成本、短暂可见边缘与反向恢复的泛化分责，作者数据与任务不授保持真实边界或无需重新训练。 [New #282 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item282)。

### [Lines of Thought in Large Language Models](https://arxiv.org/html/2410.01545v1)

§2/Alg.1 与 §3.1–3.4/Fig.1 从抽取的伪句读取逐层 token 隐状态，按主方向统计轨迹；§4.2–4.3另做无语义输入、未训练／消融和不同模型对照。低维轨迹是集体统计，不能据此读取个体推理步骤或把该轨迹当作已隔离的因果机制。 [New #285 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item285)。

### [MM-LDM: Multi-Modal Latent Diffusion Model for Sounding Video Generation](https://arxiv.org/html/2410.01594v1)

§3/Figs2–3 区分两套 perceptual encoders、面向联合输入的层次表征及跨模态扩散。FVD/音频指标与人测同步代理各算，原采样频率、数据与训练成本限定，不证真实物理音源、精确 lip-sync 或任意长度。 [New #309 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item309)。

### [Upcycling Instruction Tuning from Dense to Mixture-of-Experts via Parameter Merging](https://arxiv.org/html/2410.01610v1)

§2/Figs1–2 将同训练链的不同 checkpoint 视作候选，再按较少目标专家数合并或较多时扩展，并处理初始 router 对专家分工的破坏。只支持作者 LoRA/FFN 上的 instruction 调优条件，不证明简单合并产生互补、阶段后强制均衡或生产总体吞吐。 [New #320 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item320)。

### [On The Adaptation of Unlimiformer for Decoder-Only Transformers](https://arxiv.org/html/2410.01637v1)

§§4–6/Figs1–2/Table1 比较选定层接跨注意力、召回池及再训练同固定受限上下文；对长摘要/自由问答样本阅读与检索成本都在。不能将输入尺寸等同覆盖，或在原无检索权重上无训练移植。 [New #334 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item334)。

### [Efficient Long-range Language Modeling with Self-supervised Causal Retrieval](https://arxiv.org/html/2410.01651v1)

§§3.1–3.2/Figs1–2 以 grouped cross attention 带较粗 candidate group，再在内部联系历史 chunk，K/V 投影可跨层共享。作者自监督语言比较按块布局与训练集，不保证完全检索、活动 KV 没成本或外部 RAG 评估保真。 [New #342 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item342)。

### [Unleashing Parameter Potential of Neural Representation for Efficient Video Compression](https://arxiv.org/html/2410.01654v1)

§3/Figs1–2/Table1 与 §4 把宽深架构对齐于相同坐标块，并核每 clip 拟合、参数编码、解码。HEVC 等受测视频片下的 bitrate 与 reconstruct quality 并不直接泛化实时流式、完整总编码管线或重拍画面。 [Cross #478 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item478)。

### [Bridging Context Gaps: Leveraging Coreference Resolution for Long Contextual Understanding](https://arxiv.org/html/2410.01671v1)

§3.1–3.4/Figs1–2 通过生成的局部实体和显式指代补文帮助跨段问题。局部指代模型、自引用与长文 chunk 的错连可引起新混杂，保该管线的条件收益，仍须原文位置与问答证据互核。 [New #349 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item349)。

### [PHI-S: Distribution Balancing for Label-Free Multi-Teacher Distillation](https://arxiv.org/html/2410.01680v1)

§2/Figs1–3、§3–4/Table4 分教师侧特征的 channel/statistics 与学生对齐 consumer；有限相对任务排名及 ViT 骨干规模支持代理的局部权重选择。等化统计不证明各语义来源同可靠，teacher 融合和多个前向有额外成本。 [New #357 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item357)。

### [Positional Attention: Out-of-Distribution Generalization and Expressivity for Neural Algorithmic Reasoning](https://arxiv.org/html/2410.01686v1)

§§5.1–5.3/Theorem1 把并行算法的 oracle communication 在所述上界下映成可构造 attention。oracle 结构、通信字长及模型假设是结果条件，不认证梯度训练能找解或输入分布任意外推。 [New #360 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item360)。

### [Why context matters in VQA and Reasoning: Semantic interventions for VLM input modalities](https://arxiv.org/html/2410.01690v1)

§§3.1–3.2/Fig1 通过图像／文本的多种变体、遮蔽或加入语义上下文测同任务反应，并分别比较正确性及代理 uncertainty。干预可能改变题目难度或可用信息，attention 图不单独证明使用原因或认识能力。 [New #362 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item362)。

### [FactAlign: Long-form Factuality Alignment of Large Language Models](https://arxiv.org/html/2410.01691v1)

§§3–4/Fig1/Table2 先拆原子陈述并检索核验，再给句粒度偏好优化 fKTO，和通用偏好数据联训。评判本身用特定模型与 Wikipedia，原子拆句、检索遗漏和缺证据的委婉断言仍需校，保覆盖、详略权衡，不把事实性当完整诚实。 [New #363 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item363)。

### [U-shaped and Inverted-U Scaling behind Emergent Abilities of Large Language Models](https://arxiv.org/html/2410.01692v1)

§§2–4/Figs1–2 区分答案 0/1、概率尺度及 Brier 等指标，对多个模型系列和题子集实证，曲线转折不是某个单一量的必然阈值。只为选择校准与平均准确率的读法，不推出模型内生突变。 [New #364 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item364)。

### [Accelerating Auto-regressive Text-to-Image Generation with Training-free Speculative Jacobi Decoding](https://arxiv.org/html/2410.01699v1)

§3 的 SJD 分开并行预测、接受概率与拒绝后残余分布，不能以 greedy 固定点论证任意采样。§4 的自回归图 token、温度和配置界定吞吐与接受率，适用性依模型和最终 token 消费，核验费用不消失。 [New #368 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item368)。

### [$\mathcal{D(R,O)}$ Grasp: A Unified Representation of Robot and Object Interaction for Cross-Embodiment Dexterous Grasping](https://arxiv.org/html/2410.01702v1)

§§3–4 以距离矩阵表示联系，再用针对构型的不变预训练与几何约束恢复动作。原台架、姿态和已知几何检验为边界，可拟合矩阵不保证某手真实接触力、稳定性或未知遮挡，每种手必须用单独的动作验收。 [New #369 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item369)。

### [Interpretable Contrastive Monte Carlo Tree Search Reasoning](https://arxiv.org/html/2410.01707v1)

§4/Fig.1 把两模型分布的对比作为搜索打分，另有 log likelihood 与自评，分开用分档选择节点；§5.1 的 Blocksworld verifier 只承担检验，未被用作这一步的搜索奖励。有限台架结论绑定预算与数据，过程分不可代替最终约束验收。 [New #372 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item372)。

### [Towards a Theoretical Understanding of Synthetic Data in LLM Post-Training: A Reverse-Bottleneck Perspective](https://arxiv.org/html/2410.01720v1)

§§3–5/Theorem4.7/Fig1 把模型参数对数据特征的 dependence、teacher information 与真实和合成条件分布差分别保留。上界依数据处理与压缩假设，不通过更紧代理宣布真实预训练增益或随机合成总有效。 [New #378 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item378)。

### [Evaluating Robustness of Reward Models for Mathematical Reasoning](https://arxiv.org/html/2410.01729v1)

方法与 §4–5 比较 single-pair 与一正多负，再将 proxy score 与受限 policy update 后的表现分开。合成使用另一个 gold RM 的条件和真实任务数据条件不同；基准可能减少某些赢家偏差，不能授应答分即真实推理。 [New #383 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item383)。

### [Recursive Abstractive Processing for Retrieval in Dynamic Datasets](https://arxiv.org/html/2410.01736v1)

§§3–4/Fig1 区分全库预建层次和仅围绕查询命中项组织递归摘要。费用转由请求支付，first-pass 漏召回不会由之后的树恢复；实验绑定索引更改频率和语料。 [New #387 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item387)。

### [LEOPARD : A Vision Language Model For Text-Rich Multi-Image Tasks](https://arxiv.org/html/2410.01744v1)

§§3.1–3.2 及 §4/Table3 结合训练数据与多图视觉分辨率/布局设计，核同骨干上的具体任务。负例、OCR、不同图顺序和预算影响改进，一个平均文档指标不等支持所有多图路径。 [New #391 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item391)。

### [Not All LLM Reasoners Are Created Equal](https://arxiv.org/html/2410.01748v1)

§§3.1–3.3 比较规模和 instruction tuning 的不同推理/输出分布，数学专长并不自动缩小所测 gap。成本包含生成长短和任务难度；留受测轴差，不将小模型、SFT 与数学数据处理混成同一因果。 [New #394 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item394)。

### [Trained Transformer Classifiers Generalize and Exhibit Benign Overfitting In-Context](https://arxiv.org/html/2410.01774v1)

§§3–4/Theorems 4.1–4.2 在结构化分类混合分布及预训练后固定权重条件证明例子：可在 context 中记忆噪声，同时在新 query 支持下泛化。含协变量、群中心与样本尺度条件；不能授任何部署模型、任意污染或一般训练过拟合。 [New #408 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item408)。

### [Open-RAG: Enhanced Retrieval-Augmented Reasoning with Open-Source Large Language Models](https://arxiv.org/html/2410.01782v1)

§§2.1–2.3/Figs1–2 保 no-retrieval 文本路线、检索 token、相关与不相关 contexts 的对照，稀疏专家动作另计。所测多跳／单跳问答不能证明所有触发请求正确、外部文档权限或生成事实性提升。 [New #413 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item413)。

### [When a language model is optimized for reasoning, does it still show embers of autoregression? An analysis of OpenAI o1](https://arxiv.org/html/2410.01792v1)

§§3.1–3.2/Figs.1–4 分别报告若干语言变换上的准确率和占用 token，区分目标输出概率、任务本身频率和高分触顶。闭源实证仅观测可见输出、时间或预算代理，不反推出内部搜索或真实 autoregressive 架构细节。 [New #418 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item418)。

### [Bellman Diffusion: Generative Modeling as Learning a Linear Operator in the Distribution Space](https://arxiv.org/html/2410.01796v1)

§§2–4/Theorem4.1 对受限采样构造分别拟合两类场，讨论低密区域与不平衡模式，有限实验只作可视对照。隐含系数、稳态假设和维度限定；不以从 Bellman 类比推出实际 RL 优化器性能或通用图像扩散替代。 [New #421 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item421)。

### [ParallelSFL：设备分簇后的异构 split 训练](https://arxiv.org/html/2410.01256v1)

[较早的 MergeSFL §§III–IV](https://arxiv.org/html/2311.13348v1)已在 split 边界合并特征并按设备调整 batch size。新文 §§4.3–4.5/Fig.3/Eqs.4–6 将客户端先分到独立训练簇，按 top worker 入站带宽、最慢 step 和标签分布与全局的 KL 偏差共同约束分簇。快簇做更多本地步，top 侧先处理本簇 bottom 聚合，再提交整模同步。§§5.3–5.4/Figs.8–9 的 80 个 Jetson、non-IID 图像任务仅支撑受测边缘设备，保留标签统计可见性假设，不推向 LLM 端到端、训练稳定性或未知分布。Ch36 现有联邦小节已区别局部更新、聚合对象与设备可参与性，本报告保留这组具体成簇和步频取舍。[New #140 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item140)。

### [Toward a Holistic Evaluation of Robustness in CLIP Models](https://arxiv.org/html/2410.01534v1)

[较早稿 2402.07410v1](https://arxiv.org/html/2402.07410v1)已比较形状与纹理、OOD、温度校准和测试文本。当前 §§VII–IX 真正增加零样本图文双向检索、三维对应与 3DCC 腐蚀对照，以及固定视觉底座比较语言头的图像分类。§IX/Table III 对两个视觉底座各比较三种 7B 语言头，并在 ImageNet-D 的背景、纹理、材质切片上只提示四个标签，含真实类和 CLIP 的三个高置信错误类。此受限设置的得分依语言头和输入协议变化，不能解释为自由回答，也没有消除预训练与架构差异。§X-C/Fig.10 在四个 WIT 骨干上进一步比较未适配、CoOp、Tip-Adapter、FLYP 和标准交叉熵微调；分类改善不会自动替代 OOD 或校准证据。现有评价身份条目已保模型、输入和任务口径，具体数据与复合模型比较仅入报告。[New #277 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item277)。

### [FastCLIP v3：有限资源的大规模重新对照](https://arxiv.org/html/2407.01445v3)

[v2 §6/Fig.1](https://arxiv.org/html/2407.01445v2)在四节点的受测 xlarge 实验里报告 53.36% 对 56.00% 的 ImageNet-1k top-1。v3 §6/Fig.4a/Table 6 改为共同 ViT-B/16、8 张 H100 GPU、LAION 315M、batch 5120、累计 13B 样本的 OpenCLIP/FastCLIP 实验，62.90% 对 64.49%。作者在附录明确受算力及原数据 URL 可用性制约，当前 OpenCLIP baseline 低于既有更大设置。新比较可支撑在 v3 共同输入和算力下的结果，不能把跨版本差额归给算法，不能与更大计算/数据配方直接相减，也不改旧版已说明的计算与通信费用机制。[Replacement #678 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item678)。

### [LLaVA-Video：早期公开的合成视频指令数据说明](https://github.com/LLaVA-VL/blog/blob/c7baa86c149dd3858129388de89ee033987c42fe/2024-09-30-llava-video/index.html)

[当期 GitHub 公共事件](https://data.gharchive.org/2024-10-03-2.json.gz)于 10-03T02:38:45Z 将精确说明交付公开主支；[次小时原始事件](https://data.gharchive.org/2024-10-03-3.json.gz)同时确认 03:28:05Z 的合成数据介绍修订。北京时间同日。作者标签的旧提交时钟和网页路径不能给定更早的公开日，本日只认公开代码库中可读的技术说明。原页的 Data Synthesis 从来源抽取 178K 视频，分别生产长描述、开放题和选择题。作者 Benchmark 段在 OneVision 上与四个额外视频集和原图像数据联合微调，累计约 1.6M 条视频语言样本，得分不可单归因于单一合成集或逐帧表示。SlowFast 每隔固定步距看较细特征，其他帧用更粗空间池化，可把空间 token 用在少数帧上。原页未给可厘清这条分支本身收益的同配方消融，也不证明所列权重当日可下载。数据集和论文的后续原件按真实角色单独归属。

### [Late Chunking: Contextual Chunk Embeddings Using Long-Context Embedding Models v2](https://arxiv.org/html/2409.04701v2)

对照 09-11 报告所用 v1，v2 §§3.1–3.2/Alg2、§§4.3–4.4/Fig4/Table3 新增有界重叠编码后解重并对有效 span 池化的长文路径，以及对真实片段的对比监督选项。重叠仍无法恢复跨窗口语义；多前向、边缘与语料均收费，旧原理不重评，保 v2 的适用范围。 [Replacement #736 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item736)。

### [Attention Score is not All You Need for Token Importance Indicator in KV Cache Reduction: Value Also Matters v2](https://arxiv.org/html/2406.12335v2)

本窗 v2 的价值范数×attention 核已经 v1 定义。§4 Tables3–4 新测 4096 输入、128 输出、batch 12、50% cache 和 A6000 Ada 的 throughput/peak，另在 A100-80G / A6000 Ada 看不同 cache budget；转推别的 head／kernel 要重测，评分代理不证明单条贡献或端到端加速。 [Replacement #662 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item662)。

### [Observational Scaling Laws and the Predictability of Language Model Performance v3](https://arxiv.org/html/2405.10938v3)

v2 原已有预注册模型与内部分割。v3 §4/§C.3/§B.1.1 与 Fig4 加截止 09-01 收集的 20 个初稿之后发布模型，检验原先固定规则而非见新模型才重拟合。保模型缺数据、任务度量和 axis，预注册的预测相关不支持训练决策的因果解释、架构推导或任意未来规模。 [Replacement #607 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item607)。

### [S2-Attention: Hardware-Aware Context Sharding Among Attention Heads v3](https://arxiv.org/html/2407.17678v3)

v2 的 D split、稀疏 head 与稠密混层原来已在；v3 §3.3–3.4/Fig4 给 Merge-Q，即将共享 K/V 的多个查询稀疏块并装成较大 tile，然后还能调 head-D 的加载粒度；§5.5.1/Table 2 还有稠密层数和插入位置的对照。对布局、dtype、SM 和硬件 profile 绑定，kernel 局部≠服务长文本质量或吞吐。 [Replacement #699 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item699)。

### [LLM-as-a-Judge & Reward Model: What They Can and Cannot Do v2](https://arxiv.org/html/2409.11239v2)

v2 §3 的 Kudge Challenge 及后续评价把主要韩国文化 Original 扩到英韩同用途及难度层级。原 stance、格式缺陷 KS 图 v1 已有。新分割支持分析语言与任务难度对 judge 的不同关系，未经训练/偏好标签与语言人口复核时不将榜单当通用评审。 [Replacement #744 原榜](https://web.archive.org/web/20241003021811id_/https://arxiv.org/list/cs/new#item744)。

### [CogVideoX #358：RIFE 补边恢复的实质修正](https://github.com/zai-org/CogVideo/pull/358)

09-25 首开见 [09-26 日报](../../09/26/README.md)。本窗 [f0098c066 正文](https://raw.githubusercontent.com/zai-org/CogVideo/f0098c06621a9de3f73f7122bf4c9b48b5f37e52/inference/gradio_composite_demo/rife_model.py) 与 [#358 合并](https://github.com/zai-org/CogVideo/commit/111756a6a68a8df375ef9c31f9f325818699dfaa) 分开。首 patch 已对两帧统一补边并转 float，保回 h/w 插值；新版高相似度路径只在 W 或 H 各自正 padding 时切除对应尾部，无填充则沿用原张量，避免把 -0 或宽维的起边当恢复。临时下载示例已注释。本次实际合并 UTC 10-03T05:50:09Z。静态纠正仍需同尺寸、非方形及边界帧独立测试。

## 5. 缺口与下一步

**本窗终态保留项。** 当期 OpenAI Research、Anthropic 日后段/Research、Google Research、Meta FAIR、智谱研究、Seed 未返条目、ERNIE 与 MiniMax 的缺段按 §2 隔离。接受相应官方当期切片、具名原文及可确日的发布/版本事件时，只定点重开对应项。混元整源、已识别同身份及已有验证挑战遵循既有停止。本窗保留项不用于正面证据、Books 或无遗漏断言。

**隔日移交。** [Canvas 现官网](https://openai.com/index/introducing-canvas/) 标 October 3，现 RSS 写 10:00 GMT。该域现 feed 的精确时区与在役有疑，不能单凭此把产品推出放进本日。可确的 [OpenAIDevs 正式 beta 宣布](https://x.com/OpenAIDevs/status/1841888057773134316) 为 10-03T17:08:28Z，北京 10-04；[当期官网正文回放](https://web.archive.org/web/20241003182141id_/https://openai.com/index/introducing-canvas/)也落 10-04。10-05 报告处理可确推出和技术正文边界。日后若有 10-03T16:00Z 前的实际公开原件，再只重开文章角色。[Movie Gen 作者公告](https://ai.meta.com/blog/movie-gen-media-foundation-models-generative-ai-video/)标 10-04，定点移交 10-05；记录公开报告和未来服务承诺各自版本。

## 6. 复核

复核者：/root/week_acceptance（非作者，独立整日复核）
结论：通过

复核了 14 项固定来源与两条具名表外入口。重读当窗 arXiv 原榜三栏的范围、前后回放和 489 个 New/Cross 登记对位，逐项比对 §3、§4 与精确正文或公开工件。核准 52 项当日首次 arXiv 事件、6 项 Replacement、另一 ID 的早稿实质扩展、CogVideoX 实质改动和 LLaVA-Video 精确技术稿公开，共 61 个家族。对具名的早稿与修订、纠错和安全信号定点复查。N140 经旧稿机制比较恢复为独立候选，N277、R678 经实际新证据改判；OneGen、EfficientQAT、MallowsPO、去中心化优化及文本到音乐的封闭边界见原始记录。对 N145、N231、N317 与 R597 仅辨识身份和排除范围，保持既定停止。按普通主题和理由额外抽检 N2、N11、N35、N56、N67、N82、N89、N107、N200、N287 及 4 个异类 DOI，未把其余明显无关的原始榜条称为逐篇审阅。

实核 #358 主支两步、智谱两个仓和 ERNIE 普通日期切片。LLaVA-Video 原始 PushEvent 与同步正文一并保存，Seed 名义日期、次日论文及后到托管页各有确切角色。Canvas 与 Movie Gen 仍只交下一自然日。保留 §5 指定的外部目录和停止条件，本窗已无可执行工作。

Books 写前与写后独立审阅由 /root 完成。实际复查 Ch56 的 ConServe 增量镜像段、Ch24 的 HarmoniCa 两阶段误差段及相邻边界，index 分别为 `7e4a2e05d961f4615dac9aef1ba0c1eb3a7745a5` 与 `253632229bdf4856c88ab1f7a4a1d5e14f3795c6`。复查 Trail、RoPE 与 Fira 所引既有正文；无新增 owner 冲突。V3、内链与双 Git 空白检查通过。
