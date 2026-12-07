# Daily Research — 2024-03-21

**规范：** V3
**窗口：** 2024-03-20 ～ 2024-03-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:42:23+08:00

## 1. 结论

本窗最可复用的三项进展，都在拆开一个此前容易混用的指标：Dated Data 把名义知识截止日与某个来源的时间分布和相对困惑度低点分开；Jetfire 把训练算子间的显存读写精度与 kernel 内数学分开；LLMLingua-2 把词的可预测性与应保留的内容分开。三项已写入各自章节，并回查了增量及其前后文。

本报告按实际来源切片筛选出 33 个唯一家族（27 个当窗公开家族和 6 个重要修订事件），均已达到各自证据要求，未把初筛及替换宽表累计成候选。移动端测量、扩散 guidance、工具负例、视觉示范和推理验证等多是特定设定下的对照；不宣称复现、生产性能或安全保证。机构归档覆盖和两个会议首公开缺口见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 03-18 三项企业发布至 03-21 07:00 GMT JetBrains；无当窗技术条目。 | 已检查 | 仅此 RSS 公开范围。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Newsroom](https://www.anthropic.com/news) 以及 03-19～21 Claude 3、Vertex、训练、可靠性官方域补检；商业条款署 03-19，非模型报告。 | 受阻 | 只覆盖能回到原件的历史切片，见 §5。 |
| SRC-GOOGLE-AI | [DeepMind Blog p9](https://deepmind.google/blog/page/9/) March 段、[Publications p5](https://deepmind.google/research/publications/page/5/) 03-19～21、[Google Research March](https://research.google/blog/2024/03/)。两项当天 Blog 为临床筛查和洪水预测；当日 arXiv Google 署名与 ChartPaLI、Vid2Robot 家族合并。 | 已检查 | 机构目录不是全部作者发文；查到官方页上述停止段。 |
| SRC-META-AI | [Meta Blog p8](https://ai.meta.com/blog/?page=8) 02-15 V-JEPA 至 04-11 OpenEQA、[Research](https://ai.meta.com/research/publications/scenescript-reconstructing-scenes-with-an-autoregressive-structured-language-model/) 对应作者稿；本窗 SceneScript 发布。 | 已检查 | 两页仅给官方日期，未补造时刻。 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/) Feb 04 Qwen1.5 至 Mar 28 Qwen1.5-MoE，无当日相关 Blog。 | 已检查 | 只指可回指的官方切片。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/) 和 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM)、[V2](https://github.com/deepseek-ai/DeepSeek-V2) 03 月模型/MoE 定点回查，未见目标日原始发布。 | 受阻 | 无完整当时日索引，不称完备，见 §5。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 的可见 2024 技术项目加 [MoonshotAI](https://github.com/MoonshotAI) Kimi/长上下文窗内定点，未见当日研究正文。 | 受阻 | 可见历史 Blog 未向前覆盖 3 月，见 §5。 |
| SRC-TENCENT-HUNYUAN | 按接力指令保留暂停，未打开。 | 受阻 | 非本次授权范围，见 §5。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 入口及可见记录，[项目组织](https://github.com/zai-org) 的 ChatGLM、GLM 与多模态本日反查。 | 受阻 | 未恢复 2024-03 历史日期完整目录，见 §5。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)／[论文目录](https://seed.bytedance.com/en/public_papers) 加 ByteDance 官方 artifact 反查；type1 47/52、type2 2/31，offset 40 无续 token；恢复 AnimateDiff-Lightning 并与 arXiv 合并。 | 受阻 | 未返回的历史元数据不能充作零命中，见 §5。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 当前可见 2026 段、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 和 3 月架构/训练主题反查。 | 受阻 | 未恢复历史日切片，见 §5。 |
| SRC-XIAOMI-MIMO | [MiMo 首代模型](https://github.com/XiaomiMiMo/MiMo) 官方项目在 2025 年，晚于目标窗。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)／[中文](https://www.minimaxi.com/blog) 可向历史回到 2025-10／2025-01，配 [MiniMax-AI](https://github.com/MiniMax-AI) 和 ABAB 官方论文线索定点查。 | 受阻 | 无 2024-03 可回读完整日目录，见 §5。 |
| SRC-ARXIV | [官方 CS 当日整页](https://web.archive.org/web/20240321000227id_/https://arxiv.org/list/cs/new)，New/Cross/Replacement 原始行 457/35/312；主题、分类、停止及定点版本见[发现记录](../_sources/daily-20240321/DISCOVERY.md#官方-arxiv-公告)。 | 已检查 | 宽表不是新增贡献数；不完整覆盖各学科或非 arXiv 发布。 |
| SRC-OPENREVIEW | ICLR 作者稿线索只触发 [AffineQuant](https://openreview.net/forum?id=of2rhALq8l) 和 [FFA-LoRA](https://openreview.net/forum?id=NLPzL6HWNl) 的精确论文身份、先行公开及版本差；后来的会议全文可读，历史 forum/API 被挑战或返回 403。 | 受阻 | 缺早期公共附件与当时可见日期，见 §5；暂停项未打开。 |
| 表外：[Microsoft Research](https://www.microsoft.com/en-us/research/project/llmlingua/) | LLMLingua-2 与 TnT 原始作者稿、项目和同窗版本边界确认。 | 已检查 | 仅具名材料，不扩查机构。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [The Boy Who Survived](https://arxiv.org/html/2403.12082v1) | 2024-03-20 | 给完全擦除主张一个存在反例；2 + 1 + 2 = 5 | 深入完成 | 仅报告：纠正该实证主张，非通用审计。 |
| [TnT-LLM](https://arxiv.org/html/2403.12173v1) | 2024-03-20 | 将未定义 taxonomy 的诱导与大批量标签推断拆开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人工轻校准的会话评价。 |
| [Delayed Observations via World Models](https://arxiv.org/html/2403.12309v1) | 2024-03-20 | 把过去观测和动作历史变为可供当前决策的近似 belief；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测迟滞与小型环境。 |
| [RankPrompt](https://arxiv.org/html/2403.12373v1) | 2024-03-20 | 候选回答分歧时比较推理而非只投频次；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定候选池对照。 |
| [Speech LMs for Prompt-Conditioned Synthesis](https://arxiv.org/html/2403.12402v1) | 2024-03-20 | 非同质提示会损失风格相似度，语义单元仍传播声学条件；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [条件控制权](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#参考音色与目标事件时间轴不应共享默认控制权)。 |
| [Training-Free Diffusion Guidance](https://arxiv.org/html/2403.12404v1) | 2024-03-20 | 区分干净样本上的 loss 与噪声时刻条件梯度，对比收敛代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者假设与图像实验。 |
| [Third-Party LM Performance Prediction](https://arxiv.org/html/2403.12413v1) | 2024-03-20 | 说明只看任务指令难以替代独立的未知任务评测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：基准及误差范围。 |
| [Jetfire](https://arxiv.org/html/2403.12422v1) | 2024-03-20 | 按块 INT8 跨算子读写并在非线性 kernel 内保更高计算精度；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [混合精度](../../../../books/part-04-training-system/28-pretraining.md#mixed-precision-为什么不是简单改-dtype)。 |
| [Organized Teams](https://arxiv.org/html/2403.12482v1) | 2024-03-20 | 对比固定领导、轮换选举及可纠正领导的协作开销；2 + 1 + 2 = 5 | 标准完成 | 仅报告：场景与显著性局限。 |
| [UniBind](https://arxiv.org/html/2403.12532v1) | 2024-03-20 | 类别嵌入中心替代单一图像模态作为可比较对齐选项；2 + 1 + 2 = 5 | 标准完成 | 仅报告：封闭标签和局部检索。 |
| [ChartPaLI](https://arxiv.org/html/2403.12596v1) | 2024-03-20 | 图表到表格的预训与解释/直接回答的多任务监督可分别对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图表专域。 |
| [Korean Pragmatic Competence](https://arxiv.org/html/2403.12675v1) | 2024-03-20 | 韩语语用 MCQ 中 CoT 会将一些答案拉向字面选项；2 + 1 + 2 = 5 | 深入完成 | 仅报告：受限模板的评价反例。 |
| [SEVEN](https://arxiv.org/html/2403.12688v1) | 2024-03-20 | 用梯度历史及波动共同估计权重的保留价值，而非只看幅度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：剪枝精度不等实际加速。 |
| [AnimateDiff-Lightning](https://arxiv.org/html/2403.12706v1) | 2024-03-20 | 多底模蒸馏共享 motion module，比较条件迁移与采样步数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测家族内迁移。 |
| [Multimodal In-Context Learning](https://arxiv.org/html/2403.12736v1) | 2024-03-20 | 区分接受图文交错输入与学习用图文示例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练组合及既有能力折衷。 |
| [CLEAR](https://arxiv.org/html/2403.12776v1) | 2024-03-20 | 区分置信过滤和自校订，相同训练法下比较数据制备；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有偏自评及额外采样成本。 |
| [MELT](https://arxiv.org/html/2403.12844v1) | 2024-03-20 | 联合观测端侧线程、能耗、框架、量化和持续运行时钟；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-COST` [推理成本](../../../../books/part-06-ai-infrastructure/70-cost.md#推理成本)。 |
| [Agent-FLAN](https://arxiv.org/html/2403.12881v1) | 2024-03-20 | 把格式、推理及何时不调用工具分开监督，直接验抗格式幻觉；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部负例对照，非运行时授权。 |
| [HYDRA](https://arxiv.org/html/2403.12884v1) | 2024-03-20 | 将视觉推理的候选指令选择交给观察状态的控制器；2 + 2 + 1 = 5 | 标准完成 | 仅报告：视觉任务内的控制消融。 |
| [Sprout](https://arxiv.org/html/2403.12900v1) | 2024-03-20 | 把输出预算和离线评估时点做成受质量门控的碳强度决策；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者本地能耗与历史电网估算。 |
| [YOSO](https://arxiv.org/html/2403.12931v1) | 2024-03-20 | 用生成器自身的平滑目标改变一步生成的判别学习难度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 GAN 目标及泛化。 |
| [Vid2Robot](https://arxiv.org/html/2403.12943v1) | 2024-03-20 | 将人类示范与机器人当前状态独立编码再对齐决策；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定机器人与技能。 |
| [Dated Data](https://arxiv.org/html/2403.12958v1) | 2024-03-20 | 分源相对 PPL 低点与名义 cutoff 脱钩，并回查抓取/去重原因；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DATA` [时间顺序](../../../../books/part-04-training-system/27-data.md#时间顺序也是-data--objective-identity)。 |
| [FouriScale](https://arxiv.org/html/2403.12963v1) | 2024-03-20 | 将高分辨推断的感受野不足和跨尺度 aliasing 分开消融；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 UNet 与分辨率。 |
| [Chain-of-Spot](https://arxiv.org/html/2403.12966v1) | 2024-03-20 | 回答前按问题回取局部像素，分辨内容寻址和常规再微调；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [工具观察与答案贡献](../../../../books/part-07-agent/78-tool-calling.md#tool-出现不等于-tool-对答案有贡献)。 |
| [LLMLingua-2](https://arxiv.org/html/2403.12968v1) | 2024-03-20 | 改用蒸馏保留标签与双向小型 encoder，比较压缩开销和完整输入；3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-CONTEXT` [抽取、结构化与改写](../../../../books/part-07-agent/75-context.md#抽取结构化与改写各自保住什么)。 |
| [SceneScript（Meta 发布）](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/) | 2024-03-20 | 将三维布局读出定义成可扩展类型化命令序列；2 + 1 + 2 = 5 | 标准完成 | 仅报告：室内场景重建，不是动力学模型。 |
| [Dysen-VDM v2](https://arxiv.org/html/2308.13812v2) | 2024-03-20 | 重要修订：增加时序图模块的逐组件消融和失败分析；不重复评分 | 深入完成 | 仅报告：证据变强，但不重归旧机制。 |
| [Safety-Tuned LLaMAs v3](https://arxiv.org/html/2309.07875v3) | 2024-03-20 | 重要修订：增补安全数据量与过拒绝的分档细节；不重复评分 | 深入完成 | 仅报告：防御评估，不传播操作性内容。 |
| [Phenomenal Yet Puzzling v3](https://arxiv.org/html/2310.08559v3) | 2024-03-20 | 重要修订：其他模型与人类评估切片扩展归纳假设与执行区分的试验边界；不重复评分 | 深入完成 | 仅报告：符号任务。 |
| [WoVoGen v3](https://arxiv.org/html/2312.02934v3) | 2024-03-20 | 重要修订：增补空间表示控制的域外生成检测，而非重新发布同一架构；不重复评分 | 深入完成 | 仅报告：车辆场景的验证范围。 |
| [Genixer v2](https://arxiv.org/html/2312.06731v2) | 2024-03-20 | 重要修订：移除 v1 单独模型叙述并新增派生数据及过滤阈值对照；不重复评分 | 深入完成 | 仅报告：更正 artifact 与训练结论边界。 |
| [MM1 v2](https://arxiv.org/pdf/2403.09611v2) | 2024-03-20 | 重要修订：修正 dense 30B 与 MoE 总参最高 64B 的模型身份；不重复评分 | 深入完成 | 仅报告：规格校正，没有新的普适混配配方。 |

## 4. 证据与知识整合

保留作者原始对照与实践推断的边界；未重跑训练、执行机器人或用作者数值代替验证。非服务试验不声称 SLO、batch 或并发收益；下文性能相关读数仅适用所列模型与工作负载，未在原文披露的线上请求/输出长度分布、并发或 SLO 不从摘要推断（Not Disclosed）。

### [The Boy Who Survived](https://arxiv.org/html/2403.12082v1)

§1.1/§2–3 与被批评的 [2310.02238v1](https://arxiv.org/html/2310.02238v1) 摘要对读：在小于十余次的探索中看到明确的目标内容关联，足以阻止把测试中的忘记说成模型不可能再生成或回忆；不估计发生率，也不能区分训练中保留与提示带来的联想，更不否定原作者有限数据上的改善。只保留反证对验收的含义，不列触发构造。

### [TnT-LLM](https://arxiv.org/html/2403.12173v1)

§3 两阶段，§5.2–5.4 检查 label-induction 质量和后续分类分别验收。Bing Copilot 的 intent/domain taxonomy 先经轻量人工校准，再让大模型标注、蒸馏小分类器；与聚类、全量 LLM 分类的比较支持所测规模下把昂贵推断前移，不能把人工校准或同源模型标注损失计为零，也不代表任意业务标签具有真值。

### [Delayed Observations via World Models](https://arxiv.org/html/2403.12309v1)

§4.1–4.4 用迟到观测和已执行动作估计 latent belief，再把延迟处理放入改造 MDP 的 actor/critic；有效性依赖模型状态预测而不是拿最近图像冒充当前状态。§5 Fig.3–4 对比 Gym/DMC 与 degree of observability；Agnostic 可不先知 delay 分布，却随延迟增加较快退化，latent 一步递推也积误差。所测设置不等异步部署或实际机器安全。

### [RankPrompt](https://arxiv.org/html/2403.12373v1)

§3、§4.2/4.4 和 §5 以同样抽样得到的五候选，对照 majority vote、直接打分、无比较例的排序与带比较例的 RankPrompt，一致性低的 AQuA-RAT 子集显示排序保留一部分选择价值。确定性 CoT 与五候选本来不等预算；同样候选数也不等评估 token/时延相同，方案不能找出池外答案，或保证分歧时期正确。

### [Speech LMs for Prompt-Conditioned Synthesis](https://arxiv.org/html/2403.12402v1)

§3.1–3.4/Tables 2–5 对照同 prompt 拼接不同说话人/情绪与固定风格换 content。以 speaker similarity 与 prosody 代理观察混杂；不同来源均能改变声音，不能从更长的提示推单调收益。现有 Ch23 已区分参考风格、目标时间线和内容音色泄漏，保留异源重组验证，此条不新增重复论证。

### [Training-Free Diffusion Guidance](https://arxiv.org/html/2403.12404v1)

§2–3 对直接在噪声阶段学习的 classifier guidance 与将干净域的外部 loss 经重建反传的分支做区分；在给定目标/可微性等假设下，后者的更新方向及收敛速度更受代理偏差影响。§5.1–5.2 在 CelebA-HQ、ImageNet 的 guidance 与质量对照（后者用不同 CLIP 配置做代理评分）显示增加运算可以换取约束保真，未证明训练免费就是采样免费或一般条件分布正确。只采用生成控制机制，无攻击流程。

### [Third-Party LM Performance Prediction](https://arxiv.org/html/2403.12413v1)

§3–4/Tables 1、5：按任务划分十个 split，让 RoBERTa 或更大 predictor 凭任务指令估计指令模型的 EM/ROUGE-L。若干配置接近直接用训练集指标均值，较大 predictor 改善部分 EM 仍约有 20 分 RMSE。对 loss 的预测另依赖内部信息，不能混成纯 API 校验。仅说明同类任务池中的通用“先验能力预测”不可替代任务验证。

### [Jetfire](https://arxiv.org/html/2403.12422v1)

§3.2、§4–6、§7/Tables 4–6：线性层的块量化除算术还把低精度张量沿跨算子边传递；非线性 Triton kernel 在片上对输入反量化到 FP32、算完再量化写回 global memory。GPT2、DeiT、翻译等局部质量结果不是同一项速度试验；Table 5 的 GPT-2 单层相对 FP16 前/反向合计优势随隐层宽度下降而缩小。不能把 report 中 RTX 4090 的算子测量、同表单层实验和整趟预训练到目标质量的收益换算。一并保留量化、scale 元数据和融合失效代价，读写与累加分离已并入 Ch28。

### [Organized Teams](https://arxiv.org/html/2403.12482v1)

§3.1、§4.1–4.2/Fig.4 在合作模拟中分开通信阶段与行动阶段，比较不指定领导、指定和周期选举。纯 GPT-3.5 三人组用时的方向受测较明确，三 GPT-4 的方向相似但不显著，允许纠正领导的作用也随阵容而变。通信成本与可见信息是实验参数，不授权真实多 Agent 通用组织或上下位指令优先级。

### [UniBind](https://arxiv.org/html/2403.12532v1)

§3 以文本/多模态教师和编码样本形成按类中心，替代把图像定为共同对齐中心；§5/Tables 4–6 分验 LLM 辅助对比训练、中心定位和不同 prompt 基线。在若干事件/图像的双向检索与封闭类识别中可用，但中心由语义类库和样本决定，分类均分不能证明无标签跨模态平衡或通用生成表示。

### [ChartPaLI](https://arxiv.org/html/2403.12596v1)

§4、§5.2/Tables 4–6 同骨架下对照 chart-to-table 继续预训、额外 QA、teacher rationale 及直接回答多任务：增加 rationale 不是对每一数据切片都增益，并且额外合成问答本身解释较大部分改善。Table 10 的放大结果额外挂 PaLM 2-S 程序推理/五次自一致，不能与同尺寸一次生成直接作成本对照；不按专域排序推通用 VLM 设计。

### [Korean Pragmatic Competence](https://arxiv.org/html/2403.12675v1)

§III–IV 区分人工评分的开放题和可自动判的 MCQ，Table VI 对照 0/1/4-shot 与 CoT；一些可解析输出受模板影响，CoT 加入后多选/字面选项造成局部下降。该反例不证明韩语普遍不应推理，人工开放题与 MCQ 的分数也不能当同一量尺。

### [SEVEN](https://arxiv.org/html/2403.12688v1)

§III–IV 把历史梯度幅值和噪声/离散度合成排序，对照幅度单信号；§V Tables I–IV 对照 CLIP 与 BERT 在固定/动态稀疏度的准确率及 score 消融。结果是所测参数分配，在不同微调、稀疏结构和 kernel 下，面向实际加速必须重新核稀疏执行，不能从权重计数推出。

### [AnimateDiff-Lightning](https://arxiv.org/html/2403.12706v1)

§3.2/Table 1 把不同图像底模分派到多个 rank、冻结图像底模并共同更新 motion module；§4.2/Table 2 使用 WebVid 的 100 个 prompts 并在各同提示共 seed，FVD 对各底模的原 AnimateDiff 输出分布，不是对真实视频真值。§5.1–2 的定性比较表明单底模蒸馏切到动漫 toon 风格下明显反退，多底模在两个未用于蒸馏的所测底模有支持；不是任意新架构、画面质量、步数或 wall-clock 保证。

### [Multimodal In-Context Learning](https://arxiv.org/html/2403.12736v1)

§3–4 用多轮 any-shot 教会模型如何消费图文演示而不只摄入交错序列；§5/Table 3 和 shot/数据横切比较共享概念、指令格式和与原 LLaVA 数据混训。原能力保持及增益需按任务、评估结构及 base model 区分；不把提升解释为更大模型可省掉显式训练，也不与 MM1 预训发现相冲突。

### [CLEAR](https://arxiv.org/html/2403.12776v1)

§3 的 Auto-Filter 用同族模型回答的一致性与自评提初筛；Auto-Correct 由已微调模型提替代答案、base 版作偏好评估。§5/Tables 2–4 同训练法比较 curated、随机 50%、直接评分与替代答案来源。无更强教师并不免去调用/NLI/先训模型，且高置信同源答案可能共同错；具体提纯结果不授普适语料真值或规模无关性。

### [MELT](https://arxiv.org/html/2403.12844v1)

§3–5 分开 Android/iOS/Jetson、llama.cpp/LLMFarm/MLC-LLM 版本、量化和阶段；实验追踪首轮与持续执行，手机 Monsoon 外测与 Jetson SysFS 不是同一仪器。量化使一些指令模型（作者覆盖约 1–13B）可驻留但准确率有损；持续负载的热和电量约束与单次测速冲突。Ch70 已按本地与服务端分开计算设备、能量、精度、长度、batch 和成功任务分母，不将端侧默认当成本低。

### [Agent-FLAN](https://arxiv.org/html/2403.12881v1)

§4/Tables 2–3 分开普通对话、工具可用性和是否该调用，格式/动作负例加入后对 Llama2-7B 的 Agent-H proxy 有独立作用：无负例及加负例 T-Eval 为 66.3→66.0，HScore 为 84.5→89.1，不是所有指标都升。§5 Table 4 还有 7B MMLU 小退。训练中的格式与虚构能力防线不替代可用工具的实时清单、授权、参数检查及真实执行结果。

### [HYDRA](https://arxiv.org/html/2403.12884v1)

§3 与 §4.1/Table 5 在 GQA 把候选提议、状态反馈控制和多步执行/感知分隔，并消融 RL controller、样本数、递进控制。状态包含从同图像与感知器得到的代理观察；增加采样也增加预算，不能证明控制器普适稳健、执行器安全或真实外部进程权限。只保留视觉任务内的抽象控制对照。

### [Sprout](https://arxiv.org/html/2403.12900v1)

§III-B/C 依据历史画像、区域碳强度和 GPT-4 judge 的相对偏好选择输出简洁程度，也选择离线 judge 的时点。§IV–V/Figs.9–12 对比静态、动态、只减排和 oracle；固定碳强度时偏好变动会改变 directive 配比（如该操作点 L0 从 73% 到 85%）。作者本地 Llama2 设置加 2023 小时电网数据，排放为能量/硬件分摊×强度估计；第三方 evaluator 能源未直接测，judge 偏好与真实任务正确率、线上 SLO 不等价。只能支持对特定请求优先级的受限试验，不能外推减排保证。

### [YOSO](https://arxiv.org/html/2403.12931v1)

§4–6 用自产平滑目标代替直接用干净样本判别，§6.2/Table 1 与重新实现的 UFOGen/直接对比变体比较训练稳定和图像质量。§6.3 的 SD/PixArt 与后续 HPS 比较不总共享底模、训练数据或预算，JourneyDB 与原 LAION 的差异会 confound；1 步意味着采样次数，不是所有工作负载同等时延或质量。

### [Vid2Robot](https://arxiv.org/html/2403.12943v1)

§II-C/E 明确把人类示范 video tokens 与手头机器人状态分别编码，再产每步机器人动作；另加同任务对齐与时序循环匹配，训练和部署不共享真实任务真值。§III-Figs.6–7/消融与 §V：在人类视频提示的固定真实机器人操作任务，视觉 baseline 对照改善，跨物体案例是质性说明，语言条件方案在已知任务仍更好。无未见环境可靠性或控制安全结论。

### [Dated Data](https://arxiv.org/html/2403.12958v1)

§3.1–3.2/§4 分开 NewsSpan 日期发表的文本与 WikiSpan 同页的历时版本；跨月份相对 PPL 衡量与模型概率分布的匹配，并非生成可答率。§5 将索引到的开放训练语料中的同页文本与时间分布交叉核验；即便有较新 Wiki dump，旧 Common Crawl 镜像和去重仍可造成早期版占比及 PPL 低点移位。统计人口是可索引的语料与快照，不给具体文档成员权或闭源 cutoff 判决。书稿 Ch27 已落实文档版本、抓取日期和探针观测分账。

### [FouriScale](https://arxiv.org/html/2403.12963v1)

§3.2–3.5/Fig.4 把原 UNet 卷积按尺度 dilation 与低通过滤调 Nyquist 截止分开；仅 dilation 减重复仍有局部形变，低通可接近原尺度频谱也会振铃/丢细节。§4.3/Table 2/Fig.8 对 SD2.1 在 512→2048 尺度作消融；部分评估还有引导分支增加计算，本结论不是换任意骨架的超分质量或线上收益。

### [Chain-of-Spot](https://arxiv.org/html/2403.12966v1)

§3 学到问题相关 ROI，再将局部与全局图像信息一起消费，不是更换传感器。§4/Table 3 的相同继续微调 epoch 去 CoS 对照支持该路径区别于仅多训练；不能隔离所有 supervision 与额外 forward，错误聚焦会遗失证据。Ch78 已分清裁剪为同一图像提高可见尺度而非取得新真值，以及独立核对整任务收益与调用成本。

### [LLMLingua-2](https://arxiv.org/html/2403.12968v1)

§3–4 由 GPT-4 压缩样本与原始 transcript 对齐产 token 标签及质量筛选，再用 XLM-R-large 或 mBERT 双向判断保留，跨域预算下保原序；不能由抽取式获得完整语义。§5/Tables 2、5–6：任务无关的压缩在 LongBench 相同预算下好于所测困惑度基线，不总赢 query-aware 或完整输入；2/3/5 倍压缩下测得原设定的整体平均耗时改善，但未提供生产多请求 tail 保证。Ch75 已吸收直接学习保留目标并保原文回读的部分；未用后来的 v2 或 release 宣称现代部署。

### [SceneScript（Meta 发布）](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/)

原博客的“训练 / 扩展”与 [Meta Research 论文入口](https://ai.meta.com/research/publications/scenescript-reconstructing-scenes-with-an-autoregressive-structured-language-model/)，以及次日 arXiv 精确 v1 [§3–6](https://arxiv.org/html/2403.13064v1#S4)：从视频及由视觉定位流水生成的点云编码，生成逐条建筑命令并由解释器渲染；100k 模拟室内场景提供可训练生成对，评估分布局、室内物体和细部命令。可扩命令不是不用新训练，紧凑程序不表示重建全细节或具物理推演能力。

### [Dysen-VDM v2](https://arxiv.org/html/2308.13812v2)

[v1](https://arxiv.org/html/2308.13812v1) 已有图结构指导视频，v2 §5.5/Table 4 新增去整模块、去子步骤的比较，§A3.2 和 §5.6 增失败切片；有结构条件才能根据受测动作顺序解释增益，但移除整个模块同时改变模型输入。FVD 与人评不认证时间中每个事件正确，外部文本规划器也非视频执行中的闭环证明。

### [Safety-Tuned LLaMAs v3](https://arxiv.org/html/2309.07875v3)

[v2](https://arxiv.org/html/2309.07875v2) 已提出安全 SFT 与过拒绝，v3 只采用 §4 和 Appendix D.1/D.4 的受测数据量/过度拒绝分档及通用生成/拒绝区别。Figs.13–14 显示更多安全样本可增加无害请求误拒，关系受评估题型及标签控制；不复述测试提示/攻击构造，不据此保证安全或给出数据比例配方。

### [Phenomenal Yet Puzzling v3](https://arxiv.org/html/2310.08559v3)

[v2](https://arxiv.org/html/2310.08559v2) 与 v3 §4、Appendix B.1/Tables 4–7：比较迭代提出符号规则与执行规则，在补充模型和噪声/熟悉度设置中仍发现执行环节可因改用符号解释器而改善，不等 LLM 自身通用归纳成功。固定候选次数、规则解释器、任务生成器和外部模型不同，不可作同代真实业务评测或模型能力总排名。

### [WoVoGen v3](https://arxiv.org/html/2312.02934v3)

[v2](https://arxiv.org/html/2312.02934v2) 已有世界体素中间状态及检测增强；v3 §4.3/Fig.7 补有世界体素/布局的 zero-shot 控制观测，把 §4.4 Table 2 的检测验证与生成域外并列。前者不是跨城市道路部署试验，检测收益以所测车辆类/检测器为限；不重新登记 v2 的机制。

### [Genixer v2](https://arxiv.org/html/2312.06731v2)

[v1](https://arxiv.org/html/2312.06731v1) 曾有单独 Kakapo 模型章，v2 正文不再以其作为支持；以 §3、§4.3–4.4/Tables 5–9 数据生成、数据量/阈值、不同下游消费者为当次证据。Shikra 控制训练迭代的 grounding 改善较小，且数据质量筛选由所测模型负责；不给掉出的模型或更大合成数据量授权。

### [MM1 v2](https://arxiv.org/pdf/2403.09611v2)

[v1 PDF](https://arxiv.org/pdf/2403.09611v1) 与 v2 摘要、模型规模及训练章逐点比较，v2 将 v1 摘要笼统的最高 30B 改为 dense 最高 30B、MoE 总参数最高 64B；不能把 MoE 总参与每 token 激活参数混记。既有图像 token/分辨率/混合数据的相关消融没有因此成为更广因果规律。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- 当窗已隔离：Seed 历史目录 type1/type2 有本表未返回的 5/29 条。没有可补的下一页 token，官方题录/组织定点与作者公开 artifact 已完成已知材料，不将缺条目计入候选、Books 或完整覆盖。恢复需官方 2024-03-20 的带日期历史导出或可分页 API 捕获，只重开 Seed 历史日切片。
- 当窗已隔离：[AffineQuant](https://arxiv.org/abs/2403.12544) 与 [FFA-LoRA](https://arxiv.org/abs/2403.12313) arXiv 确在本公告；精确 v1 对读 [AffineQuant proceedings](https://proceedings.iclr.cc/paper_files/paper/2024/file/ddfb58b61e7213dfb9e06c695475b2bd-Paper-Conference.pdf)、[FFA-LoRA proceedings](https://proceedings.iclr.cc/paper_files/paper/2024/file/4e243e95c913b367775d71d7182b99d9-Paper-Conference.pdf)，后者正文仅多 arXiv 页眉，前者主要参考文献和排版/附录排列，均不是设计重复入表的依据。由于先行论坛正文/当时公共日期必要、论坛/API 当前不可得，既不当窗确定首发，也不把它们写成已经确认的旧稿日期；恢复需上述两 forum 分别可匿名获取的首版时间戳和同版作者 PDF、或可信同期公共捕获。只重开两家族，若是被更新的特定结论再定点深入审阅。
- AnimateDiff-Lightning：先行 commit 涉及 03-19、当前已确认原文在 03-20 UTC 15:26:39 前可公开且 arXiv 当窗，详见[归属依据](../_sources/daily-20240321/DISCOVERY.md#官方-arxiv-公告)。若新增 03-19（北京日）可匿名观看同精确作者 PDF 的原始公告/存档，只重核该家族日期，不凭此次发现改变旧日期。
- 机构补检可见资料未覆盖 Anthropic/DeepSeek/Moonshot/Z.ai/ERNIE/MiniMax 全部历史目录。重开须提供相应机构以本日为界的官方原始日报、留档或具名正文；只有检索限制不证明零遗漏。腾讯混元仍暂停，除非获取后续明确授权，不恢复。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

核对 33 个家族的准入、证据及处置；在本窗原榜核到 26 个 New、6 个 Replacement，另有 Meta 的日期级原发。代表性排除复查了金融 RAG 的领域组合、一般应用、两项量化/微调会议稿的先行日期限制和普通修订。补核 AnimateDiff-Lightning 的作者 upload/公开可见两种时钟，不把上传当较早首公开；SceneScript 的作者原发和次日同核心 arXiv 不分两项计分。5～6 分仅按需要核核心段，特例限明确的反证，重要修订只认实际变化。Ch27、Ch28、Ch75 的具体落盘位置和相邻段落由未参与书稿编辑的日报作者独立回读，Jetfire 的块级比较不作完整训练或生产声明。§5 的外部项不支撑采用；V3、已改本地链接和空白检查通过。
