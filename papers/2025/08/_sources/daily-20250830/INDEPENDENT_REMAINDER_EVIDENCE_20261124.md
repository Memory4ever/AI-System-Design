# 08-30 Daily：最后 19 个 New 的独立 Evidence 与 Books 复核

复核者：**Pascal（非报告作者）**。检查日：2026-11-24 BJT；日报窗：2025-08-29 BJT。

结论：**本批通过（19/19）**。这是对 [08-30 实际稿](../../30/README.md) §3 的 19 条候选行及对应 §4 的证据、评分范围与 Books 决定的签字：7 项已有覆盖、12 项仅报告，不需为本批改书。下列两处建议收紧引述，不改变支持方向、评分或 Books 处置。本回执不签日级来源覆盖或最终整日验收，不重开 [先前 19 项的证据链](INDEPENDENT_THREE_EVIDENCE_20261124.md) 和 [两处实际写书读回](INDEPENDENT_BOOKS_POST_20261124.md)，也不改变 OLMoASR 的归属保留。

版本与范围：沿用 [Pascal 准入回执](INDEPENDENT_ADMISSION_REMAINDER_20261124.md) 的榜位、精确 v1 身份和安全限缩，准入回执不代本次实读。以下直接核固定版本必要方法、表图和反侧；5–6 分按标准审阅，FLORES+ 与 GUARD 只深入受纠错影响处，不扩全文。不复现实验，不签生产、现实操作或安全保证。当前稿 19 行及 19 小节构成的范围 SHA-256：`bb7f46d9e69a410002d97f14eb147d09ca77addd08bca8f89e2cd3b430263df9`（从 Fact 候选行到 MobileCLIP2 候选行，加上 Fact 至 §5 前的证据文本；保留中间空行与出处指针）。

## 建议作者收紧的表述

- [DGPO §4 条目](../../30/README.md#dgpo-v1)：MuSiQue `.312→.287` 是同一 DGPO 行、两臂都先给 gold context；左列直接答，右列可增加思考且仍允许后续检索（原文 §5.3、§5.5/Table 3）。建议直接写明两列身份，不读成给／不给 gold，或隔离了思考的因果效应。作者附证据已写明额外检索权限；当前稿未宣称这两种误读，不挡窄结论。
- [MobileCLIP2 §4 条目](../../30/README.md#mobileclip2-v1)：Table 7 只列从 5B、2B 两个底库各取 12.8M 的对照（IN-val 65.9/65.5，Avg.38 56.5/56.4）；「大规模未保留收益」是 §2 末正文的作者观察，Table 7 没有对应大规模配对行。建议分句标明证据等级，仍只采用固定学生小规模消融。

## 第一组：六项仅报告

| 榜位与固定原件 | Pascal 实读：支持与限缩 | Books |
| --- | --- | --- |
| #128 [Fact or Facsimile](https://arxiv.org/html/2508.20408v1) | §2、§3.1/Fig. 1、§4.1/Table 3：12 个配对变体，FACTOR 四选一；基座用拼接序列困惑度，retriever/reranker 用各自相关性分值。Table 3 的分组是答对/答错题内各自真完成项的打分，不是以相似度直接标真实性，也不能由跨读口差得出权重遗忘。只采良性静态测量。 | 仅报告：缺控制同读口或直接权重反证，不改 Ch76 的检索证据门。 |
| #163 [Droplet3D](https://arxiv.org/html/2508.20470v1) | §3–4、Table 3：同 5B 比继承来源 DropletVideo，PSNR 20.51→28.36、LPIPS .12→.03、SSIM .87→.76；以表中分项为准，不照收 caption 的概括。只确认多视图条件的局部结果，不独立归因给视频先验或认证真实几何。 | 仅报告：没有改变独立几何检查和生成保真门。 |
| #168 [Video-MTR](https://arxiv.org/html/2508.20478v1) | §3、§4/Table 4：同数据、帧数与优化超参的单轮臂使用终答奖励，帧是均匀取；另一臂保多轮并移除中间奖励。MLVU 48.4／44.4／44.3，对应完整／多轮无中间奖励／单轮；第一对差 4.0 点，不是不分臂的「多轮效应」。帧数不等端到端预算。 | 仅报告：不改视频时序评估或线上预算的默认。 |
| #337 [PEWM](https://arxiv.org/html/2508.20840v1) | §§3–4.2/Table 1：短段/长程交接的抽象问题，RLBench 九任务、100 episodes；普通抽屉列 84/80，另一普通列 58/62；旧对照直接引自 4DWM，不是同资源重跑。混合训练与滚动预测不提供真实状态或实机安全证据。 | 仅报告：不把受限仿真换成 Ch25/26 的闭环验收。 |
| #417 [共享扩散](https://arxiv.org/html/2508.21032v1) | §§3–5/Tables 1–2：GenAI Bench 1,600 张、主实验 Kandinsky 2.2，50.75% 是逐图 VQA 胜率、50.43% 是相对 40 步标准基线的步数节省；随机分簇在相近条件匹配代理下仅 5.43% 步数节省。两种横轴不是实机吞吐或跨图多样性。 | 仅报告：应保聚类、驻留、后段分支和无共享备选；不改批处理默认。 |
| #432 [Mixture of Contexts](https://arxiv.org/html/2508.21058v1) | §3–4/Tables 1–2：多镜头臂取 3B LCT、八段 8s／480p／12 fps，约 180K token；注意力 FLOPs `1.7e13→2.3e12`，Motion Smoothness `.9859→.9920`，Image Quality `.5140→.5003`。短单镜头管线受 pooling/gather 反而更慢；没有把注意力 FLOPs 当设备/服务收益。 | 仅报告：不改长视频质量、状态一致性和真实成本的独立验收。 |

## 第二组：六项对照及局部边界

| 榜位与固定原件 | Pascal 实读：支持与限缩 | Books |
| --- | --- | --- |
| #24 [CHAIR-DPO](https://arxiv.org/html/2508.20181v1) | §§3.2–3.3/Table 1：同 LLaVA-1.5-7B、AMBER、`β=.2` 臂 HalRate 35.0→14.7 且 Cover 51.7→46.6。对象检测/同义类匹配和评价标签不是同一数据口，但都奖励在对象代理上更保守；少提对象不能代签真实接地。 | 仅报告：检测、人审与覆盖回归未被消除，未改变视觉接地门。 |
| #59 [SwizzlePerf](https://arxiv.org/html/2508.20258v1) | §§3–4/Fig. 2、App. A.4：十 kernel、中等问题约 5 ms，GEMM 的 L2 命中改善约 14% 只对应 1.03× kernel 加速；无效/错误重排的反侧明确。结构化 proxy 引导选择，但仍要编译、参考正确性和测时；同轮数不等 token 或搜索总账。 | 已有覆盖：[Ch49 硬件代理](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#硬件行为代理可以选-kernel但不认证执行) 正文已把 cache working-set 等选型代理、执行覆盖和目标域测量分开。 |
| #69 [视觉探针](https://arxiv.org/html/2508.20279v1) | §2.1–2.2、§3/Figs. 3–6：末 token 的逐层线性品种探针，probe 在 anchor 训练，比较只保 anchor 和对应变体都答对的人口；LLaVA-1.5 与 Qwen2-VL 的纯格式读出差不是全人口准确率或因果职责。 | 已有覆盖：[Ch66 表征审计](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#表征审计必须先消除模板混淆再谈因果) 已要求固定提示合同、控制模板、将线性可分与真实输出干预分验。 |
| #75 [DALI](https://arxiv.org/html/2508.20294v1) | §§4、6/Fig. 1：仅 CARL 仿真，10 seeds 的 IQM/PoI；DALI 从历史估 context，cRSSM 获得已知 context，权限不同。Ball-in-Cup 结构化外推有局部改善，像素 Mixed 和 Walker 像素外推有对照反侧（后者 .758 对 .777）。不将可读 latent 当真实物理参数或安全认证。 | 已有覆盖：[Ch25 环境条件与支持域](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#policy-支持内的续写不等于任意干预下的动力学) 在同节已分别写跨环境 context、当前 belief 和新环境转移识别，反对用短 rollout 或代理批准规划，非只同主题。 |
| #85 [DGPO](https://arxiv.org/html/2508.20324v1) | §§4–5/Tables 2–5：同 0.5B 学生的 7 集平均 EM `.238/.298/.329` 对应 PPO/KD/DGPO；取点不同，不能作多 seed 或等费结论。Table 3 的 MuSiQue 两列都先给 gold（详见上面的引述建议）；Table 4 的 NQ 首跳 DGPO .682 低于 PPO .711。仅固定 QA benchmark 的离线报告，不采真实工具执行或自主流程。 | 仅报告：Ch32 的 reference、教师与探索区别无须被单次门控变体改写。 |
| #110 [CoFormer](https://arxiv.org/html/2508.20375v1) | §III–IV/App.、Tables III–IV：Jetson 异构台架、full precision、batch 1、预热后 50 次、不含加载；CIFAR-100 的 91.3%/123.5 ms 与 90.3%/51.8 ms 非同设备预算。固定分支的 ImageNet 融合 54.89 ms，投票 54.42 ms，以表为准；分支分发与聚合继续计费。 | 仅报告：局部分类台架不能改 Ch56 的 LLM 布置或请求吞吐规则。 |

## 第三组：七项证据与 Books 单归属

| 榜位与固定原件 | Pascal 实读：支持与限缩 | Books |
| --- | --- | --- |
| #180 [FLORES+ 复核 v1 PDF](https://arxiv.org/pdf/2508.20511v1) | [FLORES-101 §3.3/§4.4](https://aclanthology.org/2022.tacl-1.30.pdf) 的 90% 是旧逐语 TQS 流程阈值，共同抽样不是逐句无误。v1 §3/Tables 2、4 用 v2.0 四语各前 50 dev 句、每语一评阅者；Jinghpaw 1/50 判对、13 严重错误，Twi 重建 TQS 70.0 而 TQS-MQM 94.07。Table 6(b) NLLB-600M 加 P 后 PARADISEC BLEU 3.67→10.99，FLORES+ devtest 9.68→1.65，不是同题只换参考。只对纠错句深入；直接错项、重建量尺和域差三者不互证。 | 已有覆盖：[Ch66 原版与重标谱系](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#跨-query-的共同尺度与参考重标不能静默改写旧人口) 正文已分同题重评分、变更参考与改变人口，并保原版与新 lineage。 |
| #127 [TLinFormer v1 PDF](https://arxiv.org/pdf/2508.20407v1) | §3–4/Eqs. 4–5、§6/Table 1 和 Fig. 9：固定宽度/窗/深度，随历史长度的 hit 斜率 D，miss 为 `D(2Woh+Wog)`；不是与 dense 全连接等价。1K PPL 22.5/23.0、2K 29.5/30.9；单 4090、随机矩阵 shape `(1,N)` 后生成 6 token 取第 1/3，dense 基线 `torch.cat` 拷贝口径，不能移作生产比较。 | 已有覆盖：[Ch22 历史表示交接](../../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接) 正文明确全历史有贡献不等 dense 等价，要分可读性、保真、物理成本。 |
| #218 [图语言评价 v1 PDF](https://arxiv.org/pdf/2508.20583v1) | §3/Table 1：同 Llama3-8B 的 Arxiv soft prompt 76.03（对 G-Token 75.49）；Cora 28.69 对 86.72、GraphSAGE 87.31；五 seed，多通道必要性随任务变。§4–5/Fig. 4 的 CLeGR 对照仍可见文本化图，比较的是额外编码的边际，不是删掉结构。探针不能证明模型怎样用图；局部子图输入也可混杂。只收静态任务。 | 已有覆盖：[Ch66 模态必要性](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要) 正文明确同题输入消融、单通道可答与消融代理限权，可迁移到图/文评价而不另立 owner。 |
| #314 [视觉组合评价](https://arxiv.org/html/2508.20783v1) | §§3–4/Tables 4–6：同关系 CLIP-FT 在 ZSL/GZSL 的 OOD 94.08→34.75，但候选数、难负例与见过标签同时变；同 GZSL 协议的 ID 72.22、OOD 34.75，后者仍高于冻结 23.75。DC-FT 的 ID/OOD 顺序和另一绑定题的 ViLT-FT 83.46 明示反侧；这里只验受限候选分类。 | 已有覆盖：[Ch66 难度切片](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#难度切片沿生成约束展开而不是只沿输入长度) 正文已分关系绑定及组合留出压力，要求输出、scorer 和预算可比，不凭有限题型批准内部因果。 |
| #301 [In-Tool Learning](https://arxiv.org/html/2508.20755v1) | Thms. 3.2、4.2/Appendix B：固定比特枚举最坏任意事实族；在固定属性、可解析窗口、正确的只读表前提下存在 ≤8 blocks、`O(|A|²)` 参数构造。不证明学习可达、不计入表的存储成本；§5/Figs. 2–4 的约 1,000 拐点只限合成台架与十次运行的 95% recall 目标，相关性降低权重臂容量，换表退化。 | 仅报告：[Ch76 工作负载分支](../../../../../books/part-07-agent/76-rag.md#外部知识放在哪里是-workload-dependent-branch) 已写 context/KV/参数化交付与更新、成本和来源责任；理想表不改取舍，不转 Ch79。 |
| #302 [GUARD](https://arxiv.org/html/2508.20757v1) | §3.1–3.2/Appendix A.2：Prop. 1 是平稳均值，固定 `0<λ<1` 下有界非退化 iid 序列给极限方差 `σ²(1−λ)/(1+λ)>0`，不支持 Prop. 2；`λ=1` 等权情形不在反例内。§4/Table 5 原列秒/故事、token/s 和 token/故事不能合成同一倍率 (`255.9/4.42≈57.9`，表列 28.3)；保原数、未知计量域和流畅/事实性反侧，不否定良性台架整体或批准生产。 | 仅报告：[Ch20 截断熵与参考校准](../../../../../books/part-02-model/20-sampling.md#截断熵与参考校准) 正文已有熵非置信、独立任务验收与实际成本，未留下必须引入有反例保证的差额。 |
| #271 [MobileCLIP2](https://arxiv.org/html/2508.20691v1) | [旧 MobileCLIP](https://machinelearning.apple.com/research/mobileclip) 已有强化数据；v1 §§2.1–2.5/Tables 1、3–4、6 固定 B 学生、12.8M/30K 表内教师组合的 63.1→65.4、54.1→56.2 不单归温度；相同图注数 `5×2`/`10×1` 的 Avg.38 为 56.3/56.5，单生成器最终也 56.5 而 Flickr30k 75.4/75.1。区分 Table 7 与作者规模观察；教师、图注和 30 份增强特征账未被消除。 | 仅报告：[Ch27 派生记录谱系](../../../../../books/part-04-training-system/27-data.md#provenance-必须追踪到派生记录与-token而不只停在数据集版本) 已要求来源、变换、派生和消费 checkpoint 可追，现有配方消融不改此章、不立 Ch23 双归属。 |

交接：作者可以独立同步上述两处表述和日级来源/摘要；如修改本批的数字、比较身份或 Books 处置，只需独立读回变动项。余下日级签字不由这份分批回执提前代签。
