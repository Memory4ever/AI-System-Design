# 2025-03-01 Daily：C 批独立复核

**复核者：** 本次 Codex 非作者复核者。**窗口：** 2025-02-28 北京时间。**结论：** 阶段回执，不是整日验收或 Books 写后签收。

对照[正式报告](../../01/README.md)、[C 作者证据](./ARXIV_AUTHOR_C.md)、[独立初校](./INDEPENDENT.md)及当前研究、来源和报告合同。C 批所有权为 #336–531，#433 RAPID 已由 B 批处理，不重计。本文件区分原榜身份、贡献准入、必要证据和 Books 落实；不复现，不把作者测量当独立运行结果。

## 第一批：查漏优先七项

七项均在 [归档的 arXiv CS 官方榜 New 段](https://web.archive.org/web/20250228133038id_/https://arxiv.org/list/cs/new)，以初校保存的独立原页（SHA-256 `0a4f8986d7dfe568d395228b0ebd5931900f1afe9cd09c8de8c6122ed80bfb1c`）对照完整题摘、次序和固定 v1。按 [2025 当时公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，该周四晚公告批和周五榜同落 02-28 BJT，不使用提交日作为公开日。后来的会版和项目展示页不自动改写该归属。本节通过的是可以同步到候选池的受限定命题，不代表正式报告已同步。

| 项目 | 固定原件、日期和独立处置 |
| --- | --- |
| #406 [Tokenizer Training Data v1](https://arxiv.org/html/2502.20273v1) | **通过，7，拟窄整合。** §2.1 Fig.1 的 40,960 词表、150–180 GB 对 900 GB 是集合重合（BPE/Unigram >90%，WordPiece >80%），§2.2 Fig.2 才是 BPE intrinsic 平台；§2.3/附 D 的在用/频率加权重合另计，附 B 大词表重合下降。§3 高比例单 token pretokens 只是平台解释证据，没有控制只改变边界的干预，也没有训练匹配的下游 LM。后续 [ICML TokShop 版本](https://openreview.net/pdf?id=IETQ36gehE)的俄语内容不倒灌。MODEL-TOKENIZER [Ch11](../../../../../books/part-02-model/11-tokenizer.md#pre-tokenizer-boundary-会形成-bpe-无法补救的硬下界)已写不可跨边界合并、superword 替代与 ID 兼容，唯一差额是在固定边界、领域与词表口径下先测语料剂量的边际收益，再决定加数据或改边界；不写 GB 通用上限。 |
| #423 [FlexVAR v1](https://arxiv.org/html/2502.20313v1) | **通过，7，拟窄整合。** §3.1–3.4/Fig.2：仍对更早尺度条件化，但每尺度预测的是自身可解码的完整 latent，而非上采样后须累加的残差。Table **2** 的 d24、1.0B、ImageNet-256、13 步 2.08 FID 是推理用未训步数；0.6 是相对 VAR-d30 时间。Table 4 的旧 VAR tokenizer + GT 不收敛是相容性反证，Table 6 的位置嵌入消融另有设置。当前[作者仓](https://github.com/jiaosiyu1999/FlexVAR)有相同机制，未给可确证窗前另一份正文的日期。MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 尺度 AR](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置)已写 factorization、残差/历史和成本，差额仅是可解码的完整阶段状态与累加残差的不同交付契约；终图/新尺度仍需验位置、codec、质量与时间，不等任意跳步、无历史依赖或回滚。 |
| #429 [UniTok v1](https://arxiv.org/html/2502.20321v1) | **通过，8，拟窄整合。** §3 的分组独立量化增大组合容量，不等实测熵、命中率或单位时间生成容量；§4.2 Table 1 的 0.38 rFID/78.6 top-1 属 CLIP 初始化配置，与随机初始化 0.41/70.8 分开；Table 7 下游理解反可受益于随机初始化。Tables 5–6 验监督/子码本，但理解与重建消融不是同一数据目标，不能裁定所有 gradient conflict 均不存在。[作者仓消息](https://github.com/FoundationVision/UniTok#news)标 02-28 同文发布，日期级题头仅佐证，4 月 checkpoint 与 5 月 gFID 不用作 v1 实验。MULTIMODAL-REPRESENTATION [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#连续表示离散表示与混合表示)已有联合 tokenizer、专用双路和离散瓶颈，增量只在相同监督内先消融分组容量，再交叉验语义与重建，计实际 code/位置、下游预测、训练与回归；不能用混域分配 #514 代替容量证据。 |
| #439 [Thinking Slow, Fast v1](https://arxiv.org/html/2502.20339v1) | **通过，7，拟窄整合。** §3–5/Figs.1、2、4–6：约 8B 训练 token；MATH-500 与 500 GSM8K 的等样本 oracle coverage、投票/加权 BoN accuracy 和等时估计是三种量。时间将候选数映射到单 H100、512 输入/512 输出微基准，明确不含 prefill；数学生成上限 2,048，不能把该映射当真实计入 verifier、排队与全部开销的端到端墙时。等规模教师在较长预算有反超，大学生对小教师不算配平。MODEL-LONG-CONTEXT [Ch22 转换分支](../../../../../books/part-02-model/22-long-context.md#从-dense-checkpoint-迁移到-hybrid-state-model)已有状态/迁移/单卡吞吐权衡；窄差额是状态成本改变同预算可产生的候选人口，必须分别测候选质量、生成和选择成本，保留准确教师基线，不重写长上下文能力。 |
| #459 [Predictor Loss v1](https://arxiv.org/html/2502.20375v1) | **通过，7，拟窄整合。** §2 Defs.2.3–2.4、§4 Thm.4.1/Lemmas 4.4–4.5：在二分类有界 proper loss 和平方估计误差下，优势联系于匹配特征权限和权重/函数类的校准 witness，不能改成任意分组误差与优势等价。§1 的反例：固定 `p=.5` 时两标签的平方损失同为 .25，self-entropy 预测完美但模型仍可严重失校准；§6 实验相关不是逆向无条件定理。PLATFORM-EVALUATION-SYSTEM [Ch66 单调用置信观测](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#single-call-judge-confidence-是传感器不是-verdict)已有读口、样本外校准和 verdict 分责；增量是概率分类自评的可改善性可作匹配校准审计的 witness，而无改善须先排查 loss 盲点，绝不批准生成级置信或 gate。 |
| #464 [µCode v1](https://arxiv.org/html/2502.20380v1) | **通过实证准入，7；中心理论/Books 不预签。** §3 的整段可替换、同题终局测试是受限前提，不等真实动作可逆。§4.1–4.3 Table 1/Fig.2 只用静态 Python MBPP/HumanEval；3 轮、greedy 与每轮 BoN 分开，8B greedy 的 HumanEval 有反退，公开测试不是私有验收。关键纠错：Def.3.1 印作 `A*=Q*−V* ≤ 1`；对最优 V 该量本就 ≤0，不能限制坏动作造成的损失；附 A.1 真正需要 `V*−Q* ≤ 1` 或等价下界。不得按原印式采用 Thm.3.2 的 O(εT) 来证明一般可恢复。AGENT-REFLECTION [Ch80 局部修复](../../../../../books/part-07-agent/80-reflection.md#局部修复从证据差额定位到可恢复步骤)已保留有效前缀并限制副作用；仅准备用“静态、可全量覆写、有独立测试”作为不同分支，不以此签概率界。理论只在找到明确符号纠正、说明所用累计回报与一步损失条件的作者原件，或对纠正后的命题独立闭合证明后定点重开；不重跑实证，也不追全版本。不使用漏洞、入侵或自主真实环境修复材料。 |
| #470 [xAR v1](https://arxiv.org/html/2502.20388v1) | **通过，8，拟窄整合。** §3.2、Tables 3–5：外层预测单位可变，内层是连续 conditional flow，既往实体训练时消费加噪真值而非完整 on-policy 历史；8×8 仅该 16×16 latent 受测最优。Table 5 和 §4.2 对 `t=0` 的纯噪声/clean 表述内部矛盾；只签各命名臂的对照，不采用该端点作为精确实现，必要时以固定版方程与对应实现或作者勘误重开该参数。Table 1 的 1.24 属 xAR-H 1.1B；附 B Table 7 单 A100 采样吞吐的约 20× 属 xAR-B 对 DiT-XL，不能拼成同配置。当前[作者项目页](https://oliverrensu.github.io/project/xAR)回链同 arXiv，不给窗前不同正文的日期。MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 组内依赖](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从一个位置改为一组位置谁来承担组内依赖)已写分组 AR + 条件 flow，[尺度小节](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置)已有离散历史扰动；只剩连续历史扰动与组内 sampler 的交叉验收，现有机制不重抄，也不与 #423 的阶段可解码性混为一个命题。 |

后到首公开原件若与日期冲突，仅重开该家族归属；不能仅因作者 repo 存在、投稿或官方会版题头就倒推。除下列 #406 已有独立 POST 外，上表书稿判断仅审作者拟述命题和现有正文，不预签实际写入。

## #406 Ch11 实际写后复核（POST）

**通过，Books：整合。** 唯一 owner `MODEL-TOKENIZER`。重读工作树 [Ch11 实际正文](../../../../../books/part-02-model/11-tokenizer.md#pre-tokenizer-boundary-会形成-bpe-无法补救的硬下界) 第 382–410 行、[Review notes](../../../../../books/part-02-model/11-tokenizer.md#review-notes) 第 601–607 行及与 index 的实际两块差异，不把 index 已有的其他改动归给本项。正文第 395 行接上第 392 行的不可跨越边界和 normalization；下接第 397 行的等语义热路径优化，再到第 400–402 行的离线 superword 候选空间与 token→ID/checkpoint 兼容，三者责任未混淆。新段保留覆盖不足时继续收集代表性数据的反侧，没有静默替代 BPE。

[固定 v1 §2](https://arxiv.org/html/2502.20273v1#S2) Fig.1 的词表集合、Fig.2 的 intrinsic 指标、Fig.3 的实际分词频率加权重合是不同观测；[§3 Fig.4](https://arxiv.org/html/2502.20273v1#S3.F4) 的 pretoken 单 token 比率是解释性证据，附 B/D 保留词表规模和域差异。正文将“比较新旧边界”放在条件式工程判断中，明确没有单改边界的因果对照或匹配 LM 重训，没有照抄固定 GB 平台或对 WordPiece 频率结论再外推。Review notes 第 603 行对回 v1 与本日报，注明未复现，和正文口径一致。`git diff --check -- books/part-02-model/11-tokenizer.md` 通过；本复核者未改书。当前日报的 #406 若仍标暂缓，可由其作者据这条 POST 同步，非整日通过。

## 第二批：原正式报告 18 条

原表 #336、339、356、361、367、388、390、398、399、401、403、410、415、434、442、461、463、477 均是归档 New，独立重读原榜完整题摘，日期按首节，不用现在的最新稿替换 v1。当前官方元数据与必要正文只做受影响处检查；这里签受限定的候选，不签报告原措辞中下列待改处。

### 5–6 分标准审阅

| 项目 | 固定版证据、限制及 Books |
| --- | --- |
| #339 [FSA in CoT v1](https://arxiv.org/html/2502.20129v1) · 6 | 通过。§3–4/Figs.3–5：同群状态不同历史的 compression、异状态 distinction、clean/corrupt patch 与 attention 模式是不同证据。§5/Table 1 训练长度至 20，LSTM 与 NoPE CoT 的 OOD 序列结果不同；跳步与加噪也不是任意漏步骤的可靠性证明。仅报告；[Ch8](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据)已区分读出、干预、原生路径并单列更长组合外推。 |
| #361 [PDDL v1](https://arxiv.org/html/2502.20175v1) · 6 | 通过。§2.1–2.3/Fig.1 共享 20 模型、7 系列但分母不同：action 160（32 原始指令及变体；equivalence 为前置/效果差异启发式），problem 13,203，给定正确域/问题的 plan 160，以 VAL 检验，BFWS-FF 是独立求解器基线。Plan 最佳 LLM 16.87% 对 86.25% 只属该子集；不能把模型规模或 parse 当语义正确保证。已有覆盖，AGENT-PLANNING [Ch79](../../../../../books/part-07-agent/79-planning.md#把可行性检查交给明确的模型与求解器)连同后续形式对象小节已把 NL 翻译、域内有效性、源语义和环境反馈分别验收。 |
| #388 [Attention Distillation v1](https://arxiv.org/html/2502.20235v1) · 6 | 通过。§3.2–3.5 对当前、参考构成的 attention 输出作拟合，梯度更新 latent，有可选内容保持项；§4 视觉对照与用户偏好不是所有生成任务质量。Table 1 的 SD v1.5 50 步是采样变体，与作者的迭代优化相比，不是一样的无指导 serving 边际代价；梯度与编解码仍计费。仅报告。 |
| #390 [FineReason v1](https://arxiv.org/html/2502.20238v1) · 6 | 通过。§2/§4 Tables 1–4：四类 puzzle 从程序可枚举状态分辨死路检测、走向可解子节点或回退，不等 final-only 排序，也不是无约束文本 CoT 忠实度。§5 Table 5 DeepSeek-R1-Distill-Qwen-7B 的 GSM8K 82.3→87.4 是该规模、math-only 与 1:1 混合对照，不证一般数据配方。仅报告，Ch66 已承载过程和最终结果各自的证据权。 |
| #398 [HVS v1](https://arxiv.org/html/2502.20256v1) · 5 | 通过。§3–4/Figs.5–6，45 个 encoder、9 项探针，用表示距离映射既有人类曲线；检测/遮蔽的 Spearman 与超阈值匹配 RMSE 不混算。DINOv2 是受测 foundation 模型中整体接近；ColorVideoVDP 对检测和恒常性更接近，部分模型只在遮蔽可匹敌。不能从高层性能或这一距离就推断训练目标的因果贡献或真实图像鲁棒性。仅报告。 |
| #399 [Broken Telephone v1](https://arxiv.org/html/2502.20258v1) · 6 | 通过。§3–5 固定初始资料、跨语种/不同模型链按迭代比保真；Table 2 的 FActScore 变化与字面重叠不同，重述是额外对照，温度/提示只涉 News2024 小样本。结论限后继只拿前一产物的生成路径；保原件可回查是工程推断，不是作者已验证的恢复机制。仅报告。 |
| #401 [VVO v1](https://arxiv.org/html/2502.20263v1) · 6 | 通过。§3.1–3.2、Tables 1–2/6 区分 VFM 输入物体偏置与在共享特征空间量化出来的重建目标；Table 5 set prediction 与发现分开，不从 COCO/视频关联指标签跨帧持久 ID 或动作状态。冻结 encoder、训练 quantizer/decoder 与聚合仍需付费；消融支持受测搭配不保证任意 VFM。仅报告。 |
| #403 [LAAT v1](https://arxiv.org/html/2502.20268v1) · 5 | 通过。§3 全局任务字段重要性是从黑箱教师取的标签外先验，小模型以上游归因匹配正则叠加目标损失；§4 Tables 1–4 的少样本与带偏数据 ROC AUC 分开，不证因果、公平或相对任意小模型都省成本。字段含义、教师先验及反传成本限定，非标签蒸馏替代规则。仅报告。 |
| #415 [Judge a Book v1](https://arxiv.org/html/2502.20295v1) · 6 | 通过。Table 2 单列首图未覆盖的后页；Figs.7–8 有长文偏逐页、成本易受缓存/价格影响和 chosen-page 反侧。不能由两三页 IAM 合成样本外推混写者、逐页独有结构或任意长度。核 [DocUI 官方同题日程](https://sites.google.com/view/docui-aaai25/program) 为 03-03 EST，不构成本窗前同核全文。仅报告。 |
| #442 [SAELing v1](https://arxiv.org/html/2502.20344v1) · 6 | 通过。§3–4 Tables 1–2/附 D：FRC 汇合筛选的 PN/PS，FIC 是归一增强与消融效果的调和均值；32 层 OpenSAE/8B、18 种选择性现象和约 160 句/现象不能认证全部原生机制。§6 的稳定性反侧保留；后续 LinguaLens 改题不倒灌。已有覆盖，WORLDVIEW-REPRESENTATION [Ch5](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)已有从可解码、定点干预到自然任务实际依赖的分级。 |
| #477 [Dexterous Manipulation v1](https://arxiv.org/html/2502.20396v1) · 6 | 通过良性模拟范围。§IV-E/Fig.3 对同一组十件对象的全体/按形状/混合/单对象分组，十 seed 显示训练样本效率与分组有关，不能只解释为共享策略容量不够。§IV-F Table III 是跨域结果，不和 Fig.3 拼成同指标；仅报告模拟学习的反侧与感知接口局限，不回收真机控制、部署程序或任何安全保证。 |

### 7 分深入审阅及书稿差额

| 项目 | 固定版必要证据与实际章节比较 |
| --- | --- |
| #336 [FlexiDiT v1](https://arxiv.org/html/2502.20126v1) | 通过，拟窄整合。§3.1–3.4/Figs.4–6，粗细 patch 改**当前** noisy latent 网格的 tokenizer 和还原头，共用主体，LoRA 不合并加算、合并复制加内存。Fig.6 区分总步数、弱步比例与 CFG；App.B.1 培训分布与推理弱→强交接有差，反序 schedule 在 Fig.19 更差。Fig.8 的 25.2% 是特定视频 FLOPs，§4.4/附 B 的 Fig.9 是 H100 SXM5、batch 2、BF16、PyTorch 2.5/CUDA 12.4、compile 的单步，不是整请求。早期同近名 [FlexDiT v1](https://arxiv.org/html/2412.06028v1#S3)已按 timestep 调 density，但用底/中/顶层 pooling 与 sparse-dense modules，非同家族；不可宣称首创非均匀算力。MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态)已算 NFE/双 CFG、固定 latent 和上下游费；仅补共享主干在同输出轨迹按步更换 patch 网格、逐支计费，保静态低步数基线，未验书稿写后。 |
| #356 [S5 World Model v1](https://arxiv.org/html/2502.20168v1) | 通过受限模拟，拟窄整合。§III-B/IV-A–C：回放整段输入已知才可对线性递推组合做 scan，并处理 episode 边界；imagination 的下一输入取决于当前预测，不可沿 horizon 作同一扫描。§V-C2/Fig.4 平均 5×10^5 步、模拟 A100；对 DreamerV3 的状态任务约 10× observation/4×每步总体，视觉任务约 4×/2×，不可说统一到阈或实机。§V-E1 更长 horizon 累错并增加串行费，§V-E3/Fig.10 的同 S5 循环对照另报。MULTIMODAL-WORLD-MODELS [Ch25 Dynamics](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#dynamics-表示从压缩状态到结构化转移)已有 teacher-forced/自产输入与训练特权状态（工作树约 1000、1334、2476 行）；特权不进部署是覆盖项，只补**已知输入/关联组合可并行与未生成输入必须串行**的时间边界，保环境、encoder 和 actor-critic 成本。未验写后，不采用真实飞行操作或配置。 |
| #367 [TianJi v1](https://arxiv.org/html/2502.20190v1) | 通过，已有覆盖。§2–3 是 assignment 松绑为事件 data exchange，再由供需控制 freshness，不等 ApeX 的 priority-tree 路线。§4.2/Fig.4(c,d) 8 台 CPU、CartPole on-policy 达 reward 300 对 RLlib 4.36×；Pong off-policy 对 XingTian 的 7.13× 是吞吐、约 1.6× 是达阈时间，统计条件不可跨任务；§4.3.2/附 D.1 的 lag 反侧不支持普遍等价收敛。TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#异步训练必须分开-throughputfreshness-与-objective-ownership)工作树约 2022 行已分开吞吐、样本年龄、policy/优化目标版本与收敛；不再重写这一 case。 |
| #410 [Conformal Tail Risk v1](https://arxiv.org/html/2502.20285v1) | **理论受限通过；实验标签须更正才可采用，拟窄整合。** §2.3/3.1/ Fig.3 在固定生成与嵌套筛选下取每个 prompt 已留候选中最大的人评损失（拒答损失定为 0），按 prompt 而非候选抽样；自动分数筛选，不是风险标签。Eq.4/Thm.3.1、3.3 的 CDRC-L 是 bounded/regularity、连续严格单调风险曲线与同人口条件下的渐近结论，不采用导言无条件有限样本话术。§3.4 DKW/BJ 是别的保守界。**§4.1 的 10K prompts、LLaMA 2 7B、40 生成/最多 32 retained、60/40 分割中，原 Detoxify 充当“human”标签，偏置 Detoxify 作筛选，比的是 semi-synthetic 代理；§4.2 Figs.4–6 是 surrogate tail 与采样次数估计，不是实际人评校准或线上花费。** PLATFORM-EVALUATION-SYSTEM [Ch66 统计保证](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#有限样本的统计保证必须匹配函数类尾部与比较人口)已有尾部统计假设，[Risk–Coverage](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#confidence-最终服务于-riskcoverage-decision)已有拒答决策；差额可写“把目标风险定为人工损失的尾部泛函，自动标签只选择；同时验人评与采样/拒答成本”。实证要升为真人结论须同阈策略、目标域真实人评标签与独立人口、样本/拒答分母和分布迁移校准；不因书稿需要扩大主张。 |
| #434 [Emergent Symbolic Mechanisms v1](https://arxiv.org/html/2502.20332v1) | 通过，拟窄整合。§2 的 2-shot Llama3-70B、ABA/ABB 两种身份规则，用不同词构同构任务；§3.1/Fig.2 分别换规则、换具体 token，随后 attention/RSA 不同于因果结果。§3.4/Fig.5 同层低 mediation heads 控制且另取 prompts；§3.6 Fig.7 的 r=.82 不证明 sets 完全等同，§5 不支持完全抽象/词内容脱离或唯一必要路径。WORLDVIEW-LLM-INTELLIGENCE [Ch8 临时关联](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#当前示例怎样形成可读取的临时关联)已写临时符号绑定、复制 vs 两输入关系，[原生证据分层](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据)已要求区分证据；仅补双反事实把角色归纳与最终词值回填分开，不补一次“模型会符号推理”的一般宣言。未验写后。 |
| #461 [PhantomWiki v1](https://arxiv.org/html/2502.20377v1) | 通过，正式表“去污染”改为降低实例泄漏，拟窄整合。§3–4/附 B，Prolog 是求真端，模型只拿文档；固定 n=50 按程序路径长度切分（Fig.3，Fig.7 限单解），再限制 ≤10 steps 扫规模（Fig.4），仍有答案集、模板、syllogism/检索混杂。Table 2 n=5000 全文超长，GPT-4o 36.85 F1 ReAct 对 10.12/6.96 RAG，DeepSeek-R1-32B 同 ReAct 4.74；GPT-4o 不共享三 seed 汇报，不能称独立因果或工具普胜。[作者仓](https://github.com/kilian-group/phantom-wiki)回链同一 arXiv，7 月 [ICML 官版](https://proceedings.mlr.press/v267/gong25d.html)不作窗前证据。PLATFORM-EVALUATION-SYSTEM [Ch66 动态基准](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#dynamic-benchmark-是一条持续运行的生命周期)已有再生与分轴，[生成器人口](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#benchmark-生成器也会塑造被评估的任务人口)已有规则/真值分责；新增只签同事实生成器在文档可见性、逻辑路径难度、实际检索调用预算的配对扫法和不可接入时的退路，不重讲通用动态 benchmark。未验写后。 |
| #463 [MAV v1](https://arxiv.org/html/2502.20379v1) | 通过，拟窄整合。§2.1–2.4/§3.1 分各候选采样与每候选的 aspect votes；简单求和并不处理适用性、置信或共同盲点（Fig.2 的不适用 aspect 仍误批）。Fig.6 单 Gemini-1.5-Flash 生成 MATH、至 256 样本约 52.7→69%、两基线约 61%，右图代价单位是对 generator/verifier 的**查询次数**，低预算先退步，不能表述为实测计费/全开销同预算。Table 4 同最佳 verifier 重复与多方面比较只是受测配置。AGENT-REFLECTION [Ch80 Feedback](../../../../../books/part-07-agent/80-reflection.md#feedback-来源决定价值)已有 deterministic/独立证据优先和共享盲点，[停止](../../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值)已有边际价值；只补固定池扩验证覆盖 vs 固定验证器扩候选的对照、错批/适用性及完整工作量；不授自动放行，不转写不安全应用。未验写后。 |

## Ch24 与 Ch25 实际写后复核（POST）

按工作树正文、相对 index 的 3+1 个正文差异与各章 Review notes 签以下四项；以此节更新上文对应的拟整合状态，未触碰 index 的既有 Ch25 改动。两章路径的 `git diff --check` 通过。只签各短段，不签全部章节、其他材料或整日报。

| 项目 | 独立 POST |
| --- | --- |
| #336 FlexiDiT | **通过，整合，MULTIMODAL-GENERATIVE-PARADIGMS。** [Ch24 Diffusion 与 Flow Matching](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态) 第 538 行接第 536 行迭代步数与 token 数的区分，再回到第 540 起的 DDPM 固定状态空间；后者仍为基线，段落未改前向过程。v1 §3.1–3.4/Figs.5–6 与 Fig.19 支持同 noisy latent 临时粗细编码、输出头还原及不同比例/次序，保 CFG 与未合并计算/合并额外驻留。正文没有外推到降低输出分辨率、减少 NFE 或普遍早粗晚细；第 5592 行 Review notes 未拿 Fig.9 单步数据签服务加速。 |
| #423 FlexVAR | **通过，整合，MULTIMODAL-GENERATIVE-PARADIGMS。** [Ch24 尺度 AR](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置) 第 185 行接第 183 行的尺度条件分解，再接第 187–189 行离散历史与自产提案，未将预测依赖与解码依赖混同。v1 §3.2–3.4/Fig.2 支持完整 latent 可单读；核实 §4.3 Table 4 对 GT + 旧 VAR VQVAE 的 N/A 是不收敛。新增段保留残差链、额外编码与质量门，不授任意新尺度、随便跳步或删历史。第 5592 行 Review notes 只签尺度输出身份。 |
| #470 xAR | **通过，整合，MULTIMODAL-GENERATIVE-PARADIGMS。** [Ch24 分组 AR](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从一个位置改为一组位置谁来承担组内依赖) 第 73 行承接第 71 行组内条件分布，再接第 75–80 行分组提交与另一个 binary-token patch head，不把训练历史与 inference commit 合并。v1 §3.2.2/§4.2 Tables 3–5 支持带噪真值选项而非 on-policy，Table 5 端点冲突不用于还原配置，附 B Table 7 跨型号数字不拼接。第 5592 行合并笔记仍逐项分清差额。非阻断改法：可将“端点的文字与表述不一致”具体化为“§4.2 与 Table 5 同将 t=0 写成纯噪声与 clean 对照”；无需重开机制。 |
| #356 S5 World Model | **通过，整合，MULTIMODAL-WORLD-MODELS。** [Ch25 Dynamics](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#空间时间与历史怎样共同构成可推进状态) 第 862 行接第 858 行可推进状态，再接第 864–866 行空间分块 SSM 与空间/时间消费者；没有把压缩历史的容量主张当 scan 的前提。v1 §III-B/IV-A–B 的关联复合、episode reset 与策略自产下一步输入分别对位，§V-C2/E 的模拟计时、顺序对照及 horizon 反侧在文中各守边界。没有把特权标签变成部署输入，或把回放加速推成闭环实时性。第 2594 行 Review notes 明确模拟、未复现、不采实机结论。 |

## 第三批：其余查漏 19 项

当前作者查漏表实数为 26 项（25 条 New 和 1 条 Cross #514）：前节 7 项，本节 19 项。用题摘独立判定贡献，再对固定 v1 的相应对照定点阅读。除 Cross #514 外，均直接对原榜 New；首公开按公告而非提交日期。没有为章节候选强行采用全套方法。以下除明确写 Books owner 的项目外，只报告所列局部命题。

| 项目 | 独立判断、对照与未采用部分 |
| --- | --- |
| #337 [SoRFT v1](https://arxiv.org/html/2502.20127v1) | 6，标准通过良性静态维护切片。§3/Fig.2 的定位分级让 SFT 筛选和 PPO 使用任务特定标签，§4 Table 1 比较框架内已微调模型；模板、可接受解和引擎影响 %Resolved。未证明标签覆盖所有良性修复或生产质量，不采用真实系统自主执行。 |
| #343 [SALF-CBM v1](https://arxiv.org/html/2502.20134v1) | 5，标准通过。§3 将局部 concept maps 喂给新分类器，可证新接口的结构依赖，不是原模型因果解释；Tables 1–2 的分类与零样本分割分母不同，mAP 不是全优。开放词表的教师与训练成本保留。 |
| #353 [Open-MeDe v1](https://arxiv.org/html/2502.20158v1) | 6，标准通过。Fig.1/§3–4 用 UCF/SCUBA 换背景揭示静态捷径，再比较跨批虚拟优化与轨迹平均；Table 5 有原域与换背景趋势分叉。不证明静态线索全坏或区分所有时序机制。 |
| #354 [Gradient-Guided Annealing v1](https://arxiv.org/html/2502.20162v1) | 5，标准通过。§3.2–3.3/§4 Table 1、Fig.4 固定五个泛化 benchmark，在分域与可重算梯度条件下测试扰动时点；早/晚与强度不是同收益，不把三次局部试验变成通用优化规则。 |
| #359 [Dream Engine v1](https://arxiv.org/html/2502.20172v1) | 6，标准通过。两阶段把多模态 hidden/projector 接到下游 DiT，并不先把任意视觉条件压成文字。Table 1 GenEval 0.69 只验常规文本成图，额外混合比例与 interleaved 示例不能证组合约束可满足，LMM/适配费保留。 |
| #365 [LATA v1](https://arxiv.org/html/2502.20186v1) | 6，标准通过。§4–6 按层和共同 instruction 向量的关系加权、用 TA/DARE/TIES 等对照任务学习和能力减弱；余弦和阈值不标识“知识只在这些层”，降分不是删除特定数据或可靠遗忘。 |
| #389 [Architecture and Initial Weights v1](https://arxiv.org/html/2502.20237v1) | 6，标准通过。Meta-Testing 与 Results/Table 5 比较 MLP/CNN/LSTM/Transformer、不同初始化和学习步数；元训练可缩小某些排序差异，但所选字母表/远 OOD 仍弱。初始化继承额外元训练人口和费用，不能断言架构无关。 |
| #409 [Trust in Planners v1](https://arxiv.org/html/2502.20284v1) | 5，标准通过。§2–4 的 Gripper 静态题把判错率和信任量表分开，解释/迭代修订的变化不共向；题目初始正确率、交互设计与小样本限制归因。不同于 #361 的模型语义准确率，不拿人感信任当审批权。 |
| #420 [Mobius v1](https://arxiv.org/html/2502.20307v1) | 6，标准通过。§3 改成 cyclic latent 邻域并移窗，§4 Table 1 首尾插值的 MSE 有首末帧同源优势，FVD/运动不继承。此处是循环视频接缝，不是全长状态一致性；重叠窗口和解码付费。 |
| #425 [LangProBe v1](https://arxiv.org/html/2502.20315v1) | 7，深入证据通过；**已有覆盖**。§3–4/Fig.2 的 raw、仅结构、仅 optimizer、两者并用与 §7.2 的 validation 过拟合反例，支持按任务配置作交叉比较；全 2,000+ 是论文组合数，不是本复核良性范围的测量分母，不采连外部系统任务或跨异质计费泛化。AGENT-WORKFLOW [Ch81 Release 与 Optimization](../../../../../books/part-07-agent/81-workflow.md#release-与-optimization-必须共享-workflow-identity)已经将 DAG、model、预算的候选搜索与独立 holdout/提交分开；作者拟段只是固定一个候选 DAG 的内层调参，不新增执行契约。可在日报留四臂例，不再另写通用搜索段。 |
| #427 [MoR v1](https://arxiv.org/html/2502.20317v1) | 6，标准通过非领域切片。§3.2–3.3 联合边可达、文本匹配，并以路径特征重排，§4 Tables 1–2 的去 TF/SF/TI 消融可分贡献；仅取 Amazon/MAG 等一般检索，不把某条可读路径作事实证明，也不采领域数据里的应用增益。 |
| #440 [Safety Representations v1](https://arxiv.org/html/2502.20341v1) | 6，标准通过防御性模拟证据。§4.2、Tables 1–2 把 return 与 cost-rate/违例分母分开，低维 risk 表征只作传感信号；高维、后续时距及未见状态不能由训练集 return 签安全。仅保评测/监控职责，不采现实运行。 |
| #450 [Creativity Understanding Gap v1](https://arxiv.org/html/2502.20356v1) | 5，标准通过。§3–4 中排序和解释不是同构任务；persona 提示和真实 crowd preference 对照有差，82.4% 来自合用视觉/解释/监督，不独归因于微调。279/100 比赛训练/测试仍同来源，换受众须重标。 |
| #458 [Manually Bridged Diffusion v1](https://arxiv.org/html/2502.20371v1) | 7，深入受限通过，拟窄整合。§4.1 Def.1–2、Props.1–2：有共同可行交集、距离性质、近端正权重与 score 正则前提，断言落在连续 t→0 的端点，不保证任意 bridge 求和、正停时或离散数值。§5.1/Fig.3 的合成棋盘分别看支持集与样本分布。MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 可行性与分布](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#观测可行性与条件分布不能由同一投影代替)已有 soft guidance、观测可行性和条件分布分权；只补满足条件的终点支撑、有限 solver 的独立输出验收，不写实际轨迹操作。[Amii 目录](https://www.amii.ca/updates-insights/gen-ai-safety-and-efficiency-amii-research-at-aaai-2025) 02-26 的同题条目和 [AAAI 宣讲日程](https://aaai.org/wp-content/uploads/2025/02/AAAI-25-Main-Track-Oral-Talks-Schedule.pdf#page=18)不构成 02-28 前同核心全文；现见 [AAAI 会稿](https://ojs.aaai.org/index.php/AAAI/article/download/34159/36314#page=1)不是历史可见性证明。未验写后。 |
| #471 [LIFT-GS v1](https://arxiv.org/html/2502.20389v1) | 7，深入通过，拟窄整合。§3 将 3D 预测可微重投影后消费 2D masks/语义伪标签，约束的是投影，不是已直接标注 3D；§4 Tables 1–3/6、附 A.2 将真实 3D 下游和用固定 lifting 合成 3D 标签作对照，异分布增量不等。MULTIMODAL-REPRESENTATION [Ch23 多视图](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#三维表示从多视图读取到可修订几何)已有 2D teacher 先投影到 3D（MoE3D）及几何/语义/场景状态区别；可增的是相反的监督方向：3D 预测先渲染回 2D，再匹配视图伪标签，不免姿态、遮挡、标注错和下游 3D 验收。未验写后。 |
| #472 [InterMimic v1](https://arxiv.org/html/2502.20390v1) | 6，标准通过良性合成模拟。§3/Fig.2、§4 的 raw motion、修复参考、teacher policy 与 student 后续优化是不同监督；不能把模拟接触或数据集外观变体认证成真实人体动力学/装置控制。 |
| #473 [Point Policy v1](https://arxiv.org/html/2502.20391v1) | 6，标准通过表示和离线部分。§III–IV、§V-A/V-H 用 190 人类示范、八题观察与目标的共用关键点口径；额外机器人数据臂不算 human-only，§VI 遮挡/丢背景是反侧。仅保几何表述与可观测性，不采硬件操作或跨形态成功/安全保证。 |
| #476 [R2-T2 v1](https://arxiv.org/html/2502.20395v1) | 7，深入通过，拟窄整合。§3/Table 1 与 §4 Tables 2–5：test label oracle 只给诊断上沿，实际从已评参考集找邻域；检查参考/测试隔离、embedding、近邻支撑和原 router。Table 4 FLOPs 是 MoAI-7B/MMBench、k=5 设置，不等所有查询 SLA。MULTIMODAL-REPRESENTATION [Ch23 Routing](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#conditional-compute-与-modality-routing)已写冻结/条件路由与负载漂移；差额是已评近邻作为请求时条件更改融合权重，而非模型层共享或 GPU sparse dispatch。检索/更新/参考制备付费，失配保原 router；未验写后。 |
| #514 [UniCodec v1](https://arxiv.org/html/2502.20067v1) | 7，深入通过，拟窄整合。唯一 v1 提交 02-27 13:16:41 UTC，按当年东部周四 cutoff 的最早公告 02-28 01:00 UTC；[DataCite 精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2502.20067) 是 `arxiv.content`/`findable`，registered 02-28 03:07:32 UTC；整个 BJT 09:00–11:07:32 界在窗内，Cross #514 不当首发或第二事件，7 月 [ACL 官版](https://aclanthology.org/2025.acl-long.937/)不倒灌。§3/§5 Tables 4–6 的 MUSHRA/ARCH 与 codec 利用率权限不同；train 有 domain ID，eval 默认不供给，音乐混域 slight gain 为反侧。MULTIMODAL-REPRESENTATION [Ch23 量化单位](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#量化单位预测符号与实际码费)已有多码/码率与共享接口；仅补单层内按域留容量及混域支持、份额与下游 AR 预算，不与 #429 的同位置通道并列组混淆。未验写后。 |

## Ch23 UniTok 与 Ch66 Tail Risk 实际写后复核（POST）

只取工作树中这两项正文和各自 Review notes 的差分，重读两侧，不签 Ch66 的其他未暂存或已暂存改动。两章路径 `git diff --check` 通过；本复核未改书。

| 项目 | 独立 POST |
| --- | --- |
| #429 UniTok | **机制和位置通过；当前措辞未通过，待一处改后定点重签。** `MULTIMODAL-REPRESENTATION` [Ch23 统一 Visual Tokenizer](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一-visual-tokenizer-也可以拆分表示责任) 第 804 行接第 802 行的内部职责，再接第 806–808 行的 topology/value/texture 职责，未替代既有分责与两套表征退路。第 5217 行 Review notes 正确。须收窄第 804 行“两个任务在受测设置可以同时改善”：v1 §4.5/Table 6 在固定全局码本大小下，rFID 用 OpenImages 的重建-only 训练，零样本分类用 DataComp-1B 128m 的对比-only 训练；每个任务内部有容量对照，不是同一联合训练、数据、初始化与读出下的双赢。Table 1 的联合 checkpoint 对比没有配平用于单因素归因的组数，Table 7 另有初始化反侧。建议改为“在各自固定监督的两组消融中，增加分组数分别改善了重建和零样本分类；该对照未测试同一联合训练配置是否两者同升”。改后只复核该句与尾注一致性即可；不重跑准入或全章。若要恢复‘同一训练两者同升’，须有冻结数据、监督、初始化与读出的联合训练容量消融。 |
| #410 Conformal Tail Risk Control | **通过，整合，PLATFORM-EVALUATION-SYSTEM。** [Ch66 有限样本与尾部](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#有限样本的统计保证必须匹配函数类尾部与比较人口) 第 2905 行接 2901 行 tail 下界/总体区别，再接第 2907 行跨 benchmark 人口与冗余，不把风险选择当模型排序。v1 §2.3/Fig.3 的最差值是每个请求的筛后候选集对最终单选的代理上界，正文未写逐样本或一般有限样本保证；§3.3 的渐近与 §3.4 的保守界在第 7857 行尾注分清。§4.1 的原 Detoxify 代理人评证据地位已在正文和尾注明示，拒答覆盖/服务代价作为工程验收要求，不伪称实测。只签这一分责，不签真实人群风险已下降、设备在线指标或固定阈值安全。 |

### #429 改后定点重签

**通过，整合，`MULTIMODAL-REPRESENTATION`。** [Ch23 实际第 804 行](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一-visual-tokenizer-也可以拆分表示责任)现明确为两组分别固定监督的消融，重建和零样本分类使用不同数据与损失，未证明同一联合训练双升。逐句对回 [v1 §4.5/Table 6](https://arxiv.org/html/2502.20321v1#S4.SS5)，第 802、806–808 行的内部职责与回退边界未变，第 5217 行尾注与收窄后正文一致。关闭上表的措辞缺口，只签先测量化瓶颈、再判目标取舍这一段；不重跑准入，不签新的联合训练结论。

## 第四批：尾部十项

限定 [C 作者稿尾批](./ARXIV_AUTHOR_C.md#可复用-3停止时已读的尾批)，从已归档原榜逐一对身份和完整题摘，十条均属 New，按前述 02-28 BJT 日期口径；只查固定 v1 必要证据与当前官方事件页的明显撤回/纠错信号，未以会版或后版覆盖。未重扫原批。下列分数沿用作者准入三维判断，采用范围取独核结果。

### #355 SDM：报告成立的窄命题，隔离普遍性主张

**7 分，受限深入证据通过，仅报告。** [固定 v1 §4.1.2–4.2.5](https://arxiv.org/html/2502.20167v1#S4) 的新增信号不是把 logits 除一个温度：在有标签的训练参考库中按表示距离寻找连续、同预测类且已判对的近邻；最近距离再经过独立于训练支持集的按类校准 eCDF，结合 logits 及有效样本量代理，用 Eq.28 的支持与置信门决定是否拒答。这里的有效样本量依赖作者的条件经验分布和单调假设，不是每个近邻都是独立样本。冻结的是底层模型，不是同一 adaptor/loss：§4.1.6 训练 SDM adaptor，还重复 train/calibration 划分与选模；softmax/温度缩放、APS/RAPS 用对照 adaptor，不能从表中单独归因某一因素，也不能把 conformal 集合的标签覆盖和选择后正确率直接等同。

[§5.1/§6.1 Table 1](https://arxiv.org/html/2502.20167v1#S6.T1) 的目标阈为 .95，须把正确率和准入率成对报告：同分布影评 1,583 条，保守估计器是 .996/约 .65；跨到 SemEval 的 4,750 条，**零准入，准确率 N/A**；人工核对的 fact-check 245 条约 .13 准入，表列整体准入正确率 1.00，但一侧类别分母为零。另核 §5.2/§6.2 Table 4 的受限四选设置有非零覆盖（MMLU-Pro-4qa .958/.22），不是开放生成。§6.3 Table 5 的生成端仍是固定分类数据的 JSON 输出，OOD 有 <.01 准入；附 A.2 的 force-decoded 构造负例不是自然生成候选的误差分布。不能用拒绝所有实例证明模型在 OOD 上保持可用，也不从十次内部划分获得独立跨域保证。

可在日报改为：“训练支持特征配合按类校准可构造可拒绝分类器；受测选择后正确率可能提升，但覆盖可降至零，须共同报告并保持参考、校准、测试分离。”保参考库、检索和重复训练/校准成本，未核线上成本。与前次已核 Ch66 风险—覆盖分责相比，本稿是一个局部实现和反例，不新增必须改书的可靠性规则。**未采用、可定点重开：** 若要声称固定目标下的非空跨域校准或开放生成自身验证，需独立目标域真实标注、同一冻结分类器／等信息等预算的距离、相似性与幅度消融，按类别给准入、拒绝与条件正确率的计数/区间，并报告非零覆盖下限；生成另须自然输出与外部真值。只重开相应主张，不影响已签的局部报告。

**正式报告实际写后复核：通过，仅报告。** 对读[日报 §3](../../01/README.md#3-候选与判断) 第 142 行和[§4](../../01/README.md#4-证据与知识整合) 第 580 行。§4 实际段落：

> §4.1–4.2 用带标签的训练近邻、表示距离与输出边际，再用留出的校准人口构造条件选收门。这不是单纯温度缩放。§5.1、§6 Table 1 在 245 条事实判断的人工复查留出上，所报 `pLower` 只接受 13%，受评接受项恰全对；较宽的 `pUpper` 接受 22%、接受项准确率 98.2%，且各预测类不同。电影评论到社交媒体的转移下，`pLower` 接受 0%，不能把 N/A 当高准确率。表示特征的来源、近邻索引、留出标签、部署人口和拒绝处理均有成本；不采普遍校准、全域鲁棒或线上自动验收。

独核 v1 §5.1.3 的 245 条是人工核对标签的留出集；[Table 1](https://arxiv.org/html/2502.20167v1#S6.T1) 的总体列给出 `pLower` 1.00/.13、`pUpper` .982/.22，均是**接受项正确率／准入率**，不是全量准确率；`pLower` 有一个预测类零准入，SentimentOOD 则全部拒绝。正文和候选行保留了这些边界，不将受测比较写成单一组件因果、普遍有效性或 Books 采用。此处签实际日报段落，不是新的 Books 写后复核；#429 的改后重签已在上方单列。

### 其余九项：5–6 分标准审阅

| 项目 | 原件对位与采用限制 |
| --- | --- |
| #391 [GreenDFL v1](https://arxiv.org/html/2502.20242v1) · 6 | 标准通过，**仅报告**。§3–4.4 把本地拟合、聚合、传输分账，CPU 用 TDP/利用率与时长估算，GPU 有功率采样，碳另乘地区强度，不是一致口径的全生命周期电表读数。§5 的 EPYC/T4 本机容器化节点、四个小视觉数据集，非等质量大模型集群；§5.3.6 非 IID 的 F1 下降而能耗未相应变化，说明不能仅凭低耗选参与者。节点自报与地区强度假设保留，不同步 §5.3.2 的“约四分之一”说法（所列 41.279/217.422 约为 0.19）。 |
| #400 [Temporal Shift v1](https://arxiv.org/html/2502.20260v1) · 6 | 标准通过，**仅报告**。§4/Figs.3–4：(a)/(b) 固定验证、测试划分，改变训练期末滞后；(a)/(c) 对照验证代表性，受测整体变化小于训练滞后，并随模型改变。随机只发生在截止点前，未来测试未混用；§5–6 Fourier 时间读口是另加的周期先验，额外选参/回归有成本，不作破除未来留出或漂移因果的证据。 |
| #426 [NOMAE v1](https://arxiv.org/html/2502.20316v1) · 6 | 标准通过，**仅报告**。§3.2–3.4/Fig.3：不把 masked occupied 坐标递给 decoder，改从可见邻域查询含空格的 occupancy；层级 mask 另防下层可见性泄漏，太远的遮蔽格不进损失是代价。§4.5–4.6/Tables 3–5 分同 backbone 的 SSL、冻结探针和部分微调；一批次迭代计时和静态感知指标不证明所有场景、全空间或端到端驾驶可靠。 |
| #430 [ARTalk v1](https://arxiv.org/html/2502.20323v1) · 6 | 标准通过，**仅报告，限良性合成动画**。§3.2–3.3 的多尺度运动码与因果块读入使运动细节和序列推进分责；§4 Tables 2–5 分受测集、同步指标、主观比较和窗口消融，VOCASET 没有使用该集微调，不能与所有对照按同训练预算排位。§5/附 C.1 有短窗感知及韵律而非语义动作反侧，不签首包/SLO 或身份仿冒，不采用操作材料。 |
| #455 [Tactile Sensing v1](https://arxiv.org/html/2502.20367v1) · 5 | 标准通过，**仅报告，限模拟**。§IV-A–D/Fig.7 将完美视觉、带感知误差、不同触觉读出分组；两指环境中低维接触摘要在部分设置有益，算法反应不一（MPO 较稳、SAC 某些误差条件脆弱），更细局部测量并不单调提升。保训练代价、视觉噪声和形态局限，不读或采用实机控制参数及安全声称。 |
| #460 [Tight Inversion v1 PDF](https://arxiv.org/pdf/2502.20376v1) · 6 | 标准通过，**仅报告**。定点读 PDF §3–5、pp.3–8，Table 1 的描述精细度与 Table 2 的 MS-COCO 重构是两种设置；后者 ReNoise 0.1179→0.0877 是 LPIPS，不是编辑成功率。Fig.9 的源图及目标文本相似度是两套 CLIP proxy，更强图像条件限制改动；Figs.10–11 是样例而非人评结论。额外条件编码及采样开销不免，未以 ICCVW 会稿补 v1。 |
| #462 [EDGS v1](https://arxiv.org/html/2502.20378v1) · 6 | 标准通过，**仅报告**。§4.4–4.5 把静态属性与需查询的时变 anchor 分开，§5/Table 3 在三段 NeRF-DS 场景分 anchor 数减少与 time mask 多一层的贡献；Tables 1–2 的画质与 FPS 绑定场景/渲染分辨率（HyperNeRF vrig 960×540）。校准视角、动态占比、重建训练和 mask 误判需纳入；不作真 3D、可干预动力学或在线 SLA。[AAAI 同题官版](https://ojs.aaai.org/index.php/AAAI/article/download/32460/34615#page=1)只确认同一家族。 |
| #466 [Physics-Driven Data v1](https://arxiv.org/html/2502.20382v1) · 6 | 标准通过，**仅报告，限模拟**。§V/Table II 的纯重定向重放 vs 物理一致性修正与 §VI-A/Fig.8 的训练数据对照不是同一任务指标；后者对原 24 示范与扩增数据各测 48 次模拟 rollouts。少量示范可限定状态数据的搜索，但远离支持区仍难恢复，§VII 明示主要是 state-based 策略；不采硬件路由、控制参数、实机配方或安全保证。 |
| #475 [MuCIL v1](https://arxiv.org/html/2502.20393v1) · 6 | 标准通过，**仅报告**。§4 Table 1 分类 FAA/AF（500 replay），Table 3 的 CCRF 是另训线性读出对旧 concepts→类的辨别信息变化（5 experiences/2,000 replay），不是相同实验分母，也不等原生概念因果边；Table 4 显示 replay 概念标签会改变结果。三数据集的人工/生成概念来源不同，后期概念偏置尚在；[AAAI 同题官版](https://ojs.aaai.org/index.php/AAAI/article/download/33681/35836#page=1)不替换 v1 或用会期倒推公开时间。 |

本节不新增 Books 修改；不把作者结果当独立运行，不重开其他日期、攻击资料或真实设备操作。

## 重要排除、边界与交接

- **#347 窗前同核，不重计。** [NeurIPS 2024 官版](https://proceedings.neurips.cc/paper_files/paper/2024/hash/a6a21421022d1da16eadbba533980530-Abstract-Conference.html)与 [arXiv v1](https://arxiv.org/html/2502.20141v1)同作者、题名、熵正则 OT 解释及其推广。不是主题外；仅有具名新实验、实质改订或纠错时重开改变的部分。
- **#340、#357 同核线索强，当前不作窗内正面候选。** [QPM ICLR 官版](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a44f3d5ea36b24e83b36ed2b383e8304-Abstract-Conference.html)与 [QPM v1](https://arxiv.org/html/2502.20130v1)共享稀疏二值类概念优化；[#357 ICLR 会议固定 PDF](https://openreview.net/pdf/c8bb9525749e11143d81674d12ee022295629b62.pdf#page=1)与 [arXiv v1](https://arxiv.org/html/2502.20170v1)共享三方博弈与冗余鲁棒性。官方 [CFP](https://iclr.cc/Conferences/2025/CallForPapers)明确决定后公开 submissions，支持窗前推断，不把排程写成单篇原稿的直接归档。#357 当前论坛出现验证、公开 API 403，现行 revisions 容器及 [02-28 作者案例](https://siqi.fr/articles/2025-02/re-evaluating/)不提供可核的历史 revision 公开内容及日期。可用相应 venue ID 的公开带日 revision（及对应摘要/正文）或有日期的作者原始存档锁定；定点核对文本是否同核，不查所有版本。贡献并未排除，期限证据不能作 Books 采用。
- **#372 不是模型 release，也不是无贡献排除。** [IBM 3.1](https://www.ibm.com/new/announcements/ibm-granite-3-1-powerful-performance-longer-context-and-more)的 12-18 dense 发布与 [IBM sparse card](https://huggingface.co/ibm-granite/granite-embedding-30m-sparse)的 02-26 发布均不拿来重计。独核 [技术报告 v1](https://arxiv.org/html/2502.20204v1) §4.2 的教师相似度分布蒸馏不要求向量同维，§6.1 披露同一 6 层 sparse 学生 FLOPS 项不足，另加句级 NORM 并报告对照；§7 的 BEIR/MIRACL/内部检索非同人口，公共榜不全面胜出，不能隔离全部 recipe 的收益。建议以 02-28 技术披露单独补候选 **6、仅报告**；如出现较早原件已实质公开上述具体对照与披露，则只重开事件去重。不是把产品文案当新增机制。
- **代表性关闭及安全。** 复用初校 #417 医疗影像应用排除；另核 #366/#369 的领域语料和产物、#393 的组合比较、Cross #493 的有限神经测量与 #520 的图像压缩 R–D。五项分别缺独立可迁移的设计证据或越出本期主线，不是按是否使用 RAG、模型大小或是否负面排除。#467 仅身份和防御性停止线；#363/#394/#431 只接题名信号，#419 只防御范围，不读或转述操作材料，不签防护效果。#379/#432/#456/#457/#468 不打开真实导航、可迁移双用操作或对抗配置。仅在可分离的防御/非操作证据出现时重开对应防御命题，不以缺攻击证据追求覆盖。
- **覆盖口径。** 上次浏览 #336–531 标题用于主题路由；本回执分批逐项对证原 18 条、追加 26 条（含 Cross #514）及单列尾批 10 条，另加本节具名边界。没有把 196 个榜位当候选或重扫全部摘要。整日同步和验收由主协调处理；本回执不签其他日期或整日覆盖。未查 Catchup、已停查来源或其他日期；本复核者未写 Books、未复现、未做 Git 写操作。
