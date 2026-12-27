# 2023-06-14 Daily 后续独立回执：#150、#218

复核者：Dalton（非报告作者）。**#150 标准审阅通过，#218 深入证据通过；IFactor 写前只通过下文限定措辞与位置。** 已交 [首批与 LongMem POST](FIRST_BATCH_REVIEW.md) 沿用，不重读。其余 [交接项](NEXT_BATCH_HANDOFF.md)、来源、整日和实际 Books 写后不在本回执范围。北京时间 2023-06-13，实见[同期原榜](ARXIV_CS_NEW_20230613005933.html.gz) `New submissions for Tue, 13 Jun 23` 下 #150、#218 ID 对应确版；不是 v1 提交时刻。

## #150 Chain-of-Knowledge v1：通过、仅报告

[§§3.3–3.4、Alg.1](https://arxiv.org/html/2306.06427v1#S3) 把 KB 三元组相容度与 SimCSE 对「问题＋三元组＋答案」和解释文本的相似度分开；可靠性低且三元组分数低时取 KB 替补，再回答至轮次上限。两条是代理，第二条还看过答案；均不证明解释是模型产生答案的因果过程，也不意味着 KB 候选一定为真。[§4 Tables 1、3](https://arxiv.org/html/2306.06427v1#S4) 的 text-davinci-002 主要配置下，CoK/F²-V 的 ARC-c 为 71.1/73.0、BoolQ 为 56.8/59.9；GSM8K 无关示例的单独替换使 StrategyQA 66.6→61.4，不能并入另一表。算术未跑 KB 验证与重答。同意 6 分标准及仅报告：可用为有界重答、证据代理与最终验证分开的实例；不采解释忠实性、跨任务真值或净收益，不改 Books。

## #218 IFactor v1：证据通过，Ch25 窄 PRE

- [§2 / Fig.1](https://arxiv.org/html/2306.06561v1#S2) 用上一时步动作是否有直接边与此分量对回报是否有路径划分四类；Prop.1 的统计刻画有条件，不是看无条件相关或再给四块统计独立性。一步无直接边不表示多步不可影响，在不同时间粒度下可变。[§4 式 (9)–(11) / App.E](https://arxiv.org/html/2306.06561v1#S4) 四类共同训练，模型看完整状态、策略只取两类回报相关状态；互信息是额外神经估计目标、交替优化，不是定理假设的检验，也不同于 Denoised MDP 三块和同刻依赖假设。
- [§3 Thm.1 / App.A.4](https://arxiv.org/html/2306.06561v1#S3) 的 A1 是含噪潜变量到「当前观测、未来累计回报」这一**联合**映射平滑可逆且逆平滑，两个分映射不必各自可逆；A2 含 Jacobian 支持与张成/对应支持条件，另有预设的时滞图（无同刻因果）。结论只到块内可逆重参数化，不识别唯一坐标，也不能从任意视频或有限样本推出定理前提成立。[§5.1/5.2 Fig.3、5](https://arxiv.org/html/2306.06561v1#S5) 的双向核岭 R²>0.9 是有真 latent 的合成评估；另训 SAC 的 RodeDesk 输入消融是特定模拟任务，原图跨方法 Denoised MDP 误差条口径不等，不能据此授通用最小充分性、实机、未见任务或安全。两轴分开与消费者分工有长期增量，7 分深入合理。
- 实际唯一落点是 `MULTIMODAL-WORLD-MODELS` [Ch25 Latent dynamics](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#latent-dynamics)，RSSM 观测校正和 prior 段后、`### Imagined rollout` 前；不改变左段的可推进性或右段的误差界、规划/actor 区分。原拟段其余原句保留；只作两处逐句替换后通过：

> 先区分某分量是否受上一步动作直接影响，再看它是否沿模型中的因果路径影响未来累计回报；没有一步直接作用的量仍可能影响回报，有直接作用的量也可能与当前目标无关。

> 可辨识只是在作者指定的时滞图、从含噪潜变量到观测与未来累计回报的联合映射平滑可逆，以及 Jacobian 支撑与张成条件下成立的块级结论；它允许块内换坐标，不把互信息估计或模拟得分当成真实系统的分解证明。

仅建议上述单段及段末 `<!-- source-family:SF-2023-ARXIV-2306-06561 -->`。任何实际 Books 写入仍由主协调授权并由实际落盘后复核；不预签 POST。

### IFactor Ch25 局部实际 POST

复核者：Dalton（非落盘写入者）。**通过，仅此处 Books 写后。** [Ch25 Latent dynamics](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#latent-dynamics) 第 125 行逐字对回 DISCOVERY 原拟段及上方两处替换，除确版链接后的一个空格外一致；段末一个 `SF-2023-ARXIV-2306-06561` 注。左侧完整 RSSM 段仍区分观测校正与无未来观测的 prior；右侧直接进入 Imagined rollout 的有限误差界，未混同策略输入选择、模拟成绩和真实控制资格。新段保留双轴、两类策略输入、联合映射与 Jacobian 条件、块内换坐标及验收边界。正文行 SHA-256 `96a154bf75a4bfbc9db7fb3c38d0747f0817e562b16391d40eed6e8489e377a9`。

[Review notes](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#review-notes) 第一条在第 2632 行，两条本地链接均指向实际日报/本回执，证据范围准确保留，未扩大到实机、唯一坐标或安全结论；未执行复现。note 行 SHA-256 `c0bb86f9b04b9293561c2006988bc86aa0861719cbdf50a8bf1138597d3f6326`。不代其他候选或整日验收。

## 其余十二个 New：确版标准审阅

逐项绑定同期原榜 New 序号与 exact-v1，不把提交时间或后续会议出版作本窗证据。以下同意主稿现行评分和「仅报告」处置；均为原件审阅，不是代码运行或复现。

- **#249 RestGPT（5）**：[§3 接口分工与 §4.3 / Fig.4、§5](https://arxiv.org/html/2306.06624v1#S3)。只用良性的 TMDB 查询证据：同 text-davinci-003 案例中，静态计划起步就缺影片 ID，分层在线规划将目录、参数和返回 schema 交给各自阶段，按实际查询结果推进；ReAct 能先找 ID 但并非始终选对端点。不是成功率对照。原文每轮至少四次 LLM 交互且受端点上下文限制，不授写操作、授权或通用恢复保证。
- **#252 GKD（6）**：[§3.2–3.3 与 §4.2/Table 3](https://arxiv.org/html/2306.06629v1#S3)。师生对应参数片配对，提取 hook 不等于前向干预 hook，辅助模型仍算损失。8×A100 40GB，旧 DP=8 在 5B→1B 已达 36.57 GB CA、6B→1.2B OOM；新 MP=2/DP=4 的 6B 行 21.40 GB CA/85.61 ms 每样本。100B→20B 的 CA 36.88 GB、9081.97 ms/样本、CPU 410.83 GB 依赖 MP=8、ZeRO 和 offload，110B 下一档仍 OOM；CA 非已分配活跃显存，不能借 Table 2 的不同任务/规模对照签百 B 质量或等成本提速。
- **#255 2-D SSM（6）**：[§3、§4.1、Table 1](https://arxiv.org/html/2306.06635v1#S4.SS1)。交叉矩阵 A2/A3 耦合两轴；置零且给相应初态才回到 S4ND 型分离核。实际是视觉块前的 2D 卷积/FFT 支路，不移除后续 Attention。Tiny-ImageNet 的 Swin-reprod./SSM-r/SSM-c 为 61.29/65.77/12.76，后两者训练时间 2.16×/2.18×；不由小参数增量推出小计算，亦不授因果运行态或实机收益。
- **#279 LAMM（6）**：[§4 评测与 §5 Tables 2–4](https://arxiv.org/html/2306.06687v1#S4)。按任务输出解析区分点落框的二元命中、mAP@0.5 与多选准确率；共享语言骨干不消除两类视觉入口的适配。VOC2012 4.82→13.48；ScanRefer 零样本 Failed→3.38；ScanQA 26.54→99.89 是改为多选的口径，作者指出窄 train/test 差距可能过拟合。前两项不能借高多选分数补成开放问答、任意多模态迁移或控制证据。
- **#370 Recursion of Thought（6）**：[§3 / App.B 与 §4.3–4.4](https://arxiv.org/html/2306.06891v1#S3)。受监督的标记把父、子上下文分开，子答案回填，尾调用只消除对应栈保留，不免子计算。GPT-3 对每任务微调 10K 步、batch 256、每点 1K 合成题；48 位加减、16 位乘除的对照里某些 CoT 超 2048 无法运行，不是等端到端预算下比较。536K/272K 小网络另从随机初始化重复八次；8 位乘法训练不能推 16 位。只采局部上下文协议和已知长度反例，不授通用分解质量。
- **#371 N-gram Approximation（6）**：[§3–4 Tables 2–3](https://arxiv.org/html/2306.06892v1#S4)。域适配 GPT-2 的采样构建词级 KN3，限制词表与和真实语料 KN3 插值是不同干预。Table 2 HUB4：VR-KN3 342.72、原 KN3 275.19，跟随机采样 KN3 插值才有 207.16；Table 3 将测试词表加入后，GPT-2/RS-KN3/PBA 的 189.91/369.90/632.92 另计。不把后者作无测试信息部署或将任一 PPL 换算 WER/延迟。
- **#414 Fast Diffusion Model（6）**：[§4 与 §5 Tables 2–3](https://arxiv.org/html/2306.06991v1#S4)。动量引入正向扰动和对应训练核，复用采样器不等于原 checkpoint 换 solver。AFHQv2 64² 的 200M 曝光、25 NFE 下 EDM-FDM/EDM FID 2.32/2.78，EDM 到 79 NFE 仍为 2.37；50M 曝光下 VP-FDM/VP 25.70/3.46 是直接反侧。NFE、训练曝光、重训/算子时间分账，不外推普遍采样器或服务加速。
- **#439 Gradual Rank Increase（6）**：[§4.2 Thm.4.5 / Ex.4.6 与 §5 Figs.3–4](https://arxiv.org/html/2306.07042v1#S4)。定理是小初始化极限的梯度流、局部稳定/鲁棒条件下支持至多加一维；对角 Transformer 的乘积秩是特定推论。CIFAR-10 上 Adam ViT 实验比较 attention 乘积与其初始化之差的谱和稳定秩，不是整个权重更新的代数秩，不能反推任意 SGD 或 LoRA 秩。
- **#444 GAP（5）**：[§3、§4 Table 1 与 Fig.2](https://arxiv.org/html/2306.07052v1#S3)。直接上升原 LM NLL，不是 SAM 或任务监督。1.3B 对话选点的平均 F1 13.5→14.0、MAUVE 48.2→69.5，测试表用选出的 checkpoint 并排 outliers；八分类的 350M、2.7B 中位数有反退，不能称均匀泛化或等预算。保留独立留出、选点总费与输出长度复验。
- **#460 GLSCL（6）**：[v1 PDF §3 Eqs.5–9、§4 Tables 5/6/9](https://arxiv.org/pdf/2306.07096v1)。双遮挡视图各保另一模态，完整同模态特征制靶并停梯度，局部补特征不是复原像素。小规模 Table 6 Flickr30K-ZS IR@1 70.4/67.0（有/无 MGSC），无 VTM 改了读出；Table 5 MSRVTT R@1 27.2→30.2，同时 LSMDC R@10 39.4→39.2；Table 9 的 MLTC 使用更小 batch/更多步，不把最优遮挡率或表现迁出协议。
- **#515 QAT Adaptive Coreset Selection（6）**：[§3–5 / Alg.1 / Tables 2–3](https://arxiv.org/html/2306.07215v1#S4)。用量化模型的标签误差及与 FP 教师分歧挑样，周期性回全池打分，与真正训练 loss 分开。W4A4 ResNet-18 ImageNet-1K，10% ACS 68.39/随机 64.15/全量 72.46；2×3090、各 ImageNet 设置一次。10% 的 R=5 为 12.7h/68.8，R=20 为 11.0h/67.58；刷新消耗和精度反退都要计入，不授生成模型或等质量净速。
- **#541 OFT（6，仅普通参数适配）**：[§3.2–3.4 / §5.1 Table 1](https://arxiv.org/html/2306.07280v1#S3)。共享正交变换保同层列向量 Gram、但不保函数，分块/共享节省参数亦不等低秩更新；Cayley 偏离约束是近似，不把参数投影等同原半径。普通对照 OFT/LoRA 的 DINO .632/.613，CLIP-T 同 .237，COFT CLIP-T .235；不把生成代理当旧任务留出验证。不采用范围外应用或其制品结论。

## 五个 Replace：独立版本差额审阅

五条均在当期 Replace 原榜；从 arXiv 版本史锁定对应 v2，历史提交字段不是本窗公开字段。实读两版 PDF 的相关位置及新版反侧，认可五个重要修订的限定结论，均仅报告、不重复评分。

- **#742 Lazy Neuron**：[父版 §4.2/Fig.7](https://arxiv.org/html/2210.06313v1#S4.SS2) 已有单 TPUv4、无批贪心解码的按 token 计时与 T5-11B 约 10% 工作点；[v2 B.3/Fig.B.12 与 C.1](https://arxiv.org/html/2210.06313v2#A2.SS3) 新增 T5 C4→NQ 的同组 DPR 20 段落（两边均不计 pad）及 ViT 训练曲线。层非零比例近似稳定不是激活坐标集合重合，训练曲线非墙钟，新章不重复收旧性能。
- **#829 FITCompress**：[父版 §§3–4](https://arxiv.org/html/2302.07612v1#S3) 已有 FIT 近似引导逐层混精/剪枝路径；[v2 Table 3、App.B/C/E](https://arxiv.org/html/2302.07612v2#S4) 扩任务、恢复设置和硬件微测。BERT 三跑，8-bit embedding/activation、带蒸馏恢复，相对 BOPs 约 3.10%，SQuAD F1 +0.33 而 MNLI-m Acc −0.13，非通用无损。App.B 手设路径对照不证明全局最优；App.E/Fig.11 以随机置零权重做单卷积微测，不是 FITCompress 真 mask、整模型延迟或通用 BOPs 换算。
- **#853 FlexGen**：[v1 §§4–6](https://arxiv.org/html/2303.06865v1#S4) 已有分块及放置搜索；[v2 A.4 Tables 12/24/25](https://arxiv.org/html/2303.06865v2#A1.SS4) 的增量是盘/缓存控制和变长有效吞吐分账。Table 24 1×T4/OPT-175B/512→32，启用相同 PageCacheManagement，1.6GB/s local 对 .5GB/s persistent 为 .49/.292 生成 token/s，同表 30B 不用 SSD。Table 25 MMLU abstract algebra 是 padded 251.5、non-padding 188.6，输入输出都算，非上表指标。Table 12 的 3090 6.7B 压缩反退 233.756→120.178，175B .384→1.114，布局和 batch 随行变化，不作纯 4-bit 效应或在线 SLO。
- **#879 Multimodal C4**：[v1 Table 3](https://arxiv.org/html/2304.06939v1#S4) 的 200 文档/799 图：89.5% 主题、77.6% 对齐；[v2 Table 3、Fig.5 / App.C](https://arxiv.org/html/2304.06939v2#S4) 同为 200 文档却有 836 图：87.7%、80.4%，不是配对质量增减。v2 新分列文档页面域和图的托管域，前 10% 分别约覆盖 77% 文档、89% 图，统计有子域合并；来源集中度不证明产权、许可或独立供给。§5/Fig.6 训练仍是 preliminary v1，不作版本更新带来训练收益的证据。
- **#970 LLM-Blender**：[v1 §§3–5](https://arxiv.org/html/2306.02561v1#S3) 既有 PairRanker 与 GenFuser；[v2 App.C.3–5 / Tables 5–6](https://arxiv.org/html/2306.02561v2#A3.SS3) 新测的是以另半折微调的生成器制备 reranker 训练候选，验证/测试由全量训练公开 checkpoint 生成；beam/diverse beam 各 15，保折间未见与评估数据身份，不承诺消除预训练污染。CommonGen T5-large 中 bubble CIDEr 15.93 对 max-logits 15.86，但 BLEU 15.30 对 15.40；WMT18 Opus-MT 19.29、pair max-logits 20.47、逐候选 MLM 16.35 BLEU。不能拿排序收益报新融合机制、跨任务泛化或用 Fig.6 比较次数代墙钟。

## 后续发现停点的独立分层抽样

- **New #387**：[确版 §III–IV](https://arxiv.org/html/2306.06923v1#S4) 的优化对象是 CIFAR-10 六卷积两全连接分类器及相应计算存储硬件工作点，LLM 提案经外部软件/硬件 evaluator 评分。对本项目是特定仿真设计使用案例；不能把“用 LLM 提案”改写成“为 LLM 设计执行器”，也未提供改变 Agent 验证职责的对照。维持排除。
- **Cross #554、#603**：实读同期榜的首/副类路由；#554 为 `q-bio.NC` 主类的专域问题，仅核题录、不展开技术；#603 的[确版完整摘要](https://arxiv.org/abs/2306.06954v1)确有按频轴选取全局频率注意的语音前端，在 Alexa Conformer 和 LibriSpeech LAS 有相对 WER 对照，但未证明对基础模型架构/训练或运行系统合同有迁移差额。排除的理由是本项目范围，不是论文没有机制，不倒推主类的首公开日。
- **Replace #693、#972**：[SE-MoE v1](https://arxiv.org/html/2205.10034v1) / [v2](https://arxiv.org/html/2205.10034v2) 取 §2、§3、§5 的段、式、表，归一后的 18/5/20 个对象分别一致，不重收父版机制；[Video-LLaMA v2](https://arxiv.org/html/2306.02858v2) / [v3](https://arxiv.org/html/2306.02858v3) 的 §1 首段仅脚注链接等编辑，§2.2.2 文字一致；至少此矛盾不由 v3 新增，不能以它作为版本增量。维持当前版排除，不授原论文的其它主张。
- **Replace #703、#959、#1001**：[BIG-bench v2](https://arxiv.org/html/2206.04615v2#S2.SS2) / [v3](https://arxiv.org/html/2206.04615v3#S2.SS2) 仅读普通子集的选择口径，仍是 24 个 JSON 任务；v3 新的是选择说明和引用，不证明重选或重跑。Diffusion Self-Guidance [v2](https://arxiv.org/html/2306.00986v2) / [v3](https://arxiv.org/html/2306.00986v3) 的普通 §2/3/5 共 19/23/3 个可比对象逐组一致，不将排版或符号变动视为新方法。INSTRUCTEVAL [v1](https://arxiv.org/pdf/2306.04757v1#page=6) / [v2](https://arxiv.org/pdf/2306.04757v2#page=6) 只抽 Table 5 的普通解题项与 Table 6 的写作项，新版写作表移页，抽读的模型、数值和含义未变；三个样本均维持不入候选，不用普通切片推及范围外任务。

本日 22 个入选家族的独立证据已可合并：首批 3 个与其余 19 个（上文 #150/#218、12 个其他 New、5 个 Replace）。LongMem 与 IFactor 的窄 Books POST 均已另签。此回执只签已读候选和上述抽样，不把 1,022 项宽榜当审阅队列；机构逐行、整日及不在本批的覆盖限制仍由主协调按分工收口。仅写本 sidecar，无主稿、Books 或 State 写入。
