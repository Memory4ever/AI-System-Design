# 04-05 Daily 独立复核

## 首批准入校准：通过

2026-12-02（北京时间），协调 Codex，非本日报作者。重读 Daily 适用合同，核对[原榜](https://web.archive.org/web/20250405000359id_/https://arxiv.org/list/cs/new)本机原始响应的摘要校验值、日期、三个分段及实际显示数量：04-04（周五），405 New、46 Cross、274 Replacement。按适用于 2025 年的[官方公告日程与发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)核对北京时间归属。下列均是该公告的 New 榜位；没有用提交时间或存档抓取时间代替公开日。

| 榜位与精确版本 | 独立准入判断 |
| --- | --- |
| #17 [PIM-LLM v1](https://arxiv.org/abs/2504.01994v1) | 通过：低精度投影与高精度注意力 MatMul 分别映射模拟 PIM 和数字阵列，改变算子精度与硬件放置的联合选择；不采摘要倍率，后续核算阵、转换和端到端成本。 |
| #144 [MegaScale-Infer v1](https://arxiv.org/abs/2504.02263v1) | 通过：MoE 稀疏 FFN 的权重读取约束促成同层 Attention/FFN 分池，微批交错与 M2N 改变通信成本；和仅在阶段边界转交状态的 PD 分离不同。后续以 v1 的微批与网络可比性为准。 |
| #225 [ViLaMP v1](https://arxiv.org/abs/2504.02438v1) | 通过：帧级保留 query 相关性与时间差异，非关键帧仍保留选定的 patch 信息，不等同丢帧、数值量化或统一压缩；后续把 10K 帧可容纳性与任务准确性分别核对。 |
| #259 [ZClip v1](https://arxiv.org/abs/2504.02507v1) | 通过：把固定绝对阈值变成依据滚动梯度范数统计的异常检测，改变对良性整体尺度和突发异常的处理方式；后续须分检测判据、裁剪动作、实际实验可支持的稳定性。 |

已独立读完两类排除的精确 v1 题摘。#24 [Urban Computing](https://arxiv.org/abs/2504.02009v1) 的具体增量属于城市应用的归纳和数据工具，没有给出改变本项目主线的机制；#2 [LLMs Working in Harmony](https://arxiv.org/abs/2504.01963v1) 的 Agent 主题在范围内，但该材料整合已有架构、记忆和控制框架，未给出可以改变执行选择的新对照。排除不建立在学科或文献体裁本身。#61 [TiC-LM](https://arxiv.org/abs/2504.02107v1) 与 [Apple 2024 同题会议记录](https://machinelearning.apple.com/updates/apple-at-neurips-2024)及[作者 Workshop 正文](https://openreview.net/notes/edits/attachment?id=F3bGE8At6B&name=pdf)确属一族：早稿已明确 114 份 Common Crawl 切片、旧数据回放与跨域遗忘差异。2025 事件能否入选只看具体新对照或方法，不把同一机制重算首发。

本批复核仅覆盖上述 4 个拟入选、2 个代表性排除及 1 个早稿身份；不覆盖 MiLo 日期、实验证据、Books、其他题目或机构覆盖。后续有界补检按同一准入基线执行，不把 725 榜位变成逐篇关闭队列。

## 首批四项正式证据与一处窄写前

协调 Codex（本日报非作者），只复核首批 4 项必要原件与 Books 位置；首批准入和日期复用上节，不核本次新增三项修订、MiLo 或整日来源。

| 材料 | 独立证据及 Books 处置 |
| --- | --- |
| PIM-LLM | **6，标准通过，仅报告。** [v1 §§III–IV、Figs.3/5–7](https://arxiv.org/html/2504.01994v1#S3)的权重投影计算、转换、LPDDR 交接和数字 attention 各有执行者。数字基线为综合模型，MNSIM RRAM 是模拟，OPT-6.7B 128 与 4096 的 79.2× 和 5.71× 均相对该 TPU-LLM 基线，两处随上下文的分项分母变化；长档 attention 数字阵列超过 97%，短档通信 36.3%。不拼成商用 GPU 或做到硅上同任务质量。Ch54 的物理布局与实际消费者分责不变，保具体历史建模反侧。 |
| MegaScale-Infer | **7，深入通过，已有覆盖。** [v1 PDF §§3–5、7、Figs.6–8/13](https://arxiv.org/pdf/2504.02263v1)明确是已有 P/D 基础上 decode 层内 A/F 划分而非一次请求交接；双向 activation 仍在因果路径，仅靠其它微批覆盖。发送控制 kernel、Host CPU Core Sender 和 Receiver、注册缓冲、可选 device copy 没有被消掉。Fig.13 固定 `m=3` 的 DBRX per-GPU 在增大 Attention DP 后反降；不将 Fig.8 同构生产长度中位 571/159、BF16 和整体部署对照归因给单一 pipeline/batch，不据人工购置价格分母当 TCO。实际回读 [Ch55 的 A/F 条件切分](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#从-pd-到-pdaf分离是条件化切分不是单向演进)，已有共同结论和线上判据，不需要补第二个拓扑。 |
| ViLaMP | **6，标准通过，仅报告。** [v1 §§4–5/Appendix B.1](https://arxiv.org/html/2504.02438v1#S4)在关键帧选择后，以最近前置关键帧的对应 patch 作差异参照，非关键帧软加权为一 token；当前没有前置关键帧时冗余项为零。两个 connector 分开消费、按原时序拼接，不称实际 activation 混合精度。10K 帧只指 VideoNIAH 的单 A100 工作点；8192 帧本方法比 VideoChat-Flash 显存 45,819 对 92,034 MB，但 TTFT 3374 对 2730 ms，不当同架构同硬件的单因果对比。Ch23 已有按查询的多粒度保留和可回读要求，不由局部帧数写成一般的回读保证。 |
| ZClip | **6，标准及写前所需的时钟补读通过。** [v1 §2.3/Algorithm 1](https://arxiv.org/html/2504.02507v1#S2.SS3)明确先读旧 `μ/variance`，用本步 raw norm 决定缩放后，把本步修正范数送入下一步 EMA。不要把早侧正文 Eq. (4)–(6) 的文字写成同一执行顺序，未核已安装实现。Table 3 `1e-3` 下固定 6、AutoClip 和 ZClip 均 0（数的是已观测 loss spikes）；Table 2/Fig.5 `5e-3` 均发散，`7e-4` 有 WinoGrande 54.14→52.72 反侧。响应裁剪 norm 不等 Adam 参数步幅，也不把换 LR 后的较少训练 tokens 当独立收益。 |

**ZClip 写前通过。** 实读 [Ch28 Gradient Clipping](../../../../../books/part-04-training-system/28-pretraining.md#gradient-clipping-的正确边界与顺序)实际前后段、ROADMAP 的 `TRAIN-PRETRAINING` 与写作约定。原书有 unscale/归约/固定阈值、持续触发的根因诊断，以及后文“以当前原始范数更新统计再变换方向”的另一分支。允许作者 [拟段](REVIEW.md#zclip标准加读受影响算法时钟ch28-窄-pre)只在通用裁剪段之后接入不同的状态读写顺序，原根因段和旧路径都不覆盖。以“算法伪码中”限定；保持归约域可比、暖启及误差/漂移、AutoClip 对照和发散反侧，不列验证过的框架 API，不引入固定阈值范围或新实现。实际保存之后还须读书稿两侧、主张和标记再签写后。

## ZClip 实际写后：通过

复核作者实际 hunk `@@ -1727,2 +1733,4` 与 [Ch28 Gradient Clipping](../../../../../books/part-04-training-system/28-pretraining.md#gradient-clipping-的正确边界与顺序)前后文。新增一段紧接原低频异常/持续触发段、在原小输入根因示例之前，旧公式、unscale/归约流程和后文 raw norm 自适应变换段均保留。新段 `SF-2025-ARXIV-2504-02507` 按 [v1 Algorithm 1](https://arxiv.org/html/2504.02507v1#S2.SS3)只补旧统计判别、径向缩放和修正范数写回，实验限制明确为作者 1B 的 AutoClip 同样零观测尖峰与最高 LR 发散；没有承诺阈值、优化器步长、生产或实现等价。与窄写前一致，实际写后通过。本案未修改其余书稿。

## 三项重要更新及 GRM 的独立证据

实读 [04-04 CS 原榜](https://web.archive.org/web/20250405000359id_/https://arxiv.org/list/cs/new)的 New #61、#255、Replacement #530、#559，复核如下。三项家族内更新不重复打分。

- **#61 TiC-LM：修订差额与仅报告通过。** [2024 Workshop 正文 §4–5](https://openreview.net/notes/edits/attachment?id=F3bGE8At6B&name=pdf)已经有 220B 档、回放比例和跨时评估；当时用于比较的是见过全时期的单一 Oracle。[04-04 arXiv v1 §5–6、Table 2](https://arxiv.org/html/2504.02107v1#S6)增加以各时点可见数据重来的一系列 7 个 Oracle，与 220B 持续运行该时点的 token budget 对齐，累计 1.16T；新 440B 档半数当期回放+AR 接近其普通网页部分结果，不等同每轮与 440B 同预算重训同等有效。专域、过去/未来与静态评测有取舍，只保对照分母变化，不将已知回放重记为首次或改书。
- **#530 Mixture of Attentions：实质 v2 与仅报告通过。** [v1 §3.2](https://arxiv.org/html/2410.03804v1#S3.SS2)已经有冻结的末层与 K/V 分支。[v2 Appendix A.4/Table 9](https://arxiv.org/html/2410.03804v2#A1.SS4)这次 80M 可训的 Qwen2.5-3B 行是 `TLI=0`，平均 1.80×、3.90 对 EAGLE-2 的 1.66×、3.31，不是末层复用的隔离增益；连续 batching 的 tree 设置和 greedy 质量另外验收。Ch48 原有 target 核验、草稿和提交权不改，也不让附录场景为本地隐私或内容正确作保证。
- **#559 Dynamic Input Pruning：实质 v2 与仅报告通过。** [v1 §§5–6](https://arxiv.org/html/2412.01380v1#S5)已有动态剪枝和缓存打分；[v2 Table 5](https://arxiv.org/html/2412.01380v2#A3.T5)的新多任务行中 Phi-3-Medium 50% MLP sparsity，DIP 的 BoolQ 88.69、MMLU-Pro 48.01 对 dense 的 88.53、52.69。不能把已有 PPL 作为后者不退的证明，DIP 不是 DIP-CA 同任务全量验证。性能为 endpoint 传输模拟、对从 Flash 读权重的假定基线、不计 NPU，不能拿来扩充 Ch54 的实机结论。
- **#255 DeepSeek-GRM：6 分标准及仅报告通过。** [v1 §§3–5、Tables 2–4](https://arxiv.org/html/2504.02495v1#S4)以终局判断为标签，先生成准则和评论，再由用同源标签训练的 pointwise MetaRM 给所有样本打分、只聚合前若干。Voting@32 在表 4 从 71.0 至 72.8（取 16 票），另表 2 的 PPE Correctness 63.2 仍不及标量 BTRM 66.7；本版某 RMB 单列在表 2、附录表有打印差异，不采用该列。排序分数也不成为理由级真值或同前向预算，实读 [Ch31 生成解释以后的两份验收](../../../../../books/part-04-training-system/31-rlhf.md#生成解释以后排序与理由须分别监督)承载决策，保历史对照不写入。

## 后四项正式证据与纠正一项排除

2026-12-02，本日日报非作者。对 [04-04 官方 CS 原榜](https://web.archive.org/web/20250405000359id_/https://arxiv.org/list/cs/new)实载 `Showing new listings for Friday, 4 April 2025` 的 New #138、#295、#344、#386 定位，前三中 #344 原榜没有 HTML 版本链接，用 ID、精确 v1 版本历史和作者稿交叉，未用当前 v3 替换。四项 v1 依次提交于 04-03 03:41:30Z、13:53:28Z、15:30:43Z、17:38:59Z，均落历史时程 04-02 14:00 至 04-03 14:00 EDT 提交区间；对应登记上界见 [四项定点 DOI 记录](FOLLOWUP.md#new-追加四项正式证据)。北京当日公告下界 08:00、四项已核的登记上界均在同一日；另有 UWM 同日作者项目页，不把个人页旧标题标注、版本提交和已公开正文混为一谈。MAYE 和 GPTQv2 后一版本的当日提交只影响之后公告的版本核验，不采进本窗。

- **#138 ReDRAW（6，标准，仅报告）通过。** [v1 §4.2、§5.1.3、Table 1](https://arxiv.org/html/2504.02252v1#S4.SS2)是在源状态 encoder 和转移保留时拟合目标潜状态 logits 的残差，actor/critic 消费修正后的想象转移；缺目标奖励标注不等完全无奖励。DMC 标准 40K demonstration，Fig. 3 的 10K Cup Catch 仍可过拟合，采样策略影响转移支持。Duckiebot 的 10K 只对应固定起点车道，不能外推到真实交通或闭环安全。现 [Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#dynamics-表示从压缩状态到结构化转移)分表示、动态和实际闭环，保尊重源分布的受限方法，不改采用门槛。
- **#295 MAYE（6，标准，仅报告）通过。** [v1 §§4–5、Table 3](https://arxiv.org/html/2504.02587v1#S5)同 Qwen2.5-VL-Instruct-7B、mm_math5k、test pass@1、temp=0.6 的基座/SFT(mean)/RL(mean) 是 28.0/13.3/29.0；不是最好 seed，也不能删掉 geometry3k 同模型的 pass@8 69.4/69.3 反例。三运行的冻结测试终点与训练时条件统计不同；SFT 金标和 RL 的采样、检查不等相同 FLOPs。Ch33 现文要求真正 outcome、不用长度或反思词替代推理，保为条件对照，不推出新 RL 更新式。
- **#344 GPTQv2（7，深入，已有覆盖）通过。** [v1 Eq. (4)、Alg. 1](https://arxiv.org/html/2504.02692v1#S4)把 `X` 定作已量化上游路径的校准输入、`X̃` 定作 FP 参照（书里符号定义相反，角色相同）；Gram 用 `X`，差项由两路激活产生，在离线按列补偿，不给整网络最优。逐块校准、双路激活、高位 Gram/分解、导出和实际部署消费另计；单 A100 不是全模型同时常驻。[v1 PDF Tables 3–5](https://arxiv.org/pdf/2504.02692v1#page=8)复核 W4A4 Llama3-8B 的 7.80/67.1、7.97/69.0、7.36/69.6；405B 表 3 的 3.48 与正文 4.32 不采，调整激活/权重量化顺序亦有子任务反退。实际 [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)已有两个重构参照和实际产物独立验收，不重写。
- **#386 UWM（6，标准，仅报告）通过。** [v1 §III-B Eq. (1)、§IV-B Table I](https://arxiv.org/html/2504.02792v1#S3)给共享去噪器动作与观察不同噪声时间；纯噪声是不提供该模态条件，不能当缺动作视频的真值监督或物理因果识别。原文视频预测处的文字误标 `t_o′=T`，同段 Eq. (3) 与前句明确冻结动作端，不按笔误引出第三个规则。Block-Cabinet OOD 0.60/0.72 为仍经有动作微调的预训/混训对照，Rice-Cooker 未列 OOD；逆动力学看到参考未来观察、长时限普通策略另有预算，不能合为同输入权。Ch25 实有不同噪声时间、消费者及信息权限区分，保历史视频混训证据，不追加通用控制主张。

**来源纠正。** 独立从 [04-13 Research Index 实页](https://web.archive.org/web/20250413005102id_/https://openai.com/research/index/)读到 9 张实际卡（241,270 bytes），前两卡 [04-10 BrowseComp](https://openai.com/index/browsecomp/) 与 [04-02 PaperBench](https://openai.com/index/paperbench/) 夹住本窗，余在 3 月或更早；04-04 写在 PaperBench 图像资源 `updatedAt`，不是已验证的纸／技术稿版本更新。该历史切片和 News RSS 各自限域，旧缺口在作者同步后取消。再读 #159 的 quantization 是任务内软聚类，不是低位数值；Cross #422 只支持两套病理任务数据，均维持排除。对其余机构只核已读入口、具名保留及停止，不将作者结果当本次重新普查，也未请求混元。

**#260 APHQ-ViT 原排除需要修正。** 标准要求看系统贡献，不按模型类别或大小截断。[精确 v1 §§3.2–3.3、4.4–4.6](https://arxiv.org/html/2504.02508v1#S3.SS3)先替换 MLP GELU 为 ReLU，用原浮点输出做受限重构，再执行低位 PTQ；它改变算子及校准合同，不只是特定视觉数据指标。W3A3 的 Table 3 支持受测质量差额，独立 W8A8 的 Table 6 才有 Intel CPU 时延；不能把重构质量、低位和 CPU 测试串为统一收益，Table 7 还报告增加制备。给作者作窄准入校准 2+2+2，另验明确当窗身份、所需证据与现有 Ch49。只重开该项；今次四项签收，并非整日已经通过。

## #260 与整窗签收

非作者复验 [New 原榜 #260](https://web.archive.org/web/20250405000359id_/https://arxiv.org/list/cs/new#item260) 的编号、精确 v1 与 [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2504.02508) `2025-04-04T01:58:14Z`；后者是 findable 上界，非提交或公告时刻。独立查公开仓事件的 03-10 两笔 push 以及[不可变初始代码](https://raw.githubusercontent.com/GoatWu/APHQ-ViT/44a985db88308ba96ebae7c79ebc88f3ff92c587/test_quant.py)的原浮点副本、ReLU 和重构先于量化；事件镜像没有绑定 head，不把时刻强归该文件。准入限 04-04 公告的受控论文证据。本窗未将旧机制当新发。

[精确 v1](https://arxiv.org/html/2504.02508v1#S4.SS4) Table 3 的 ViT-S 59.11→63.17 是 APH 基础上再做 MR 的 W3A3 质量，Table 5 FP DeiT-T 反退；Table 6 的 DeiT-S CPU 延迟是 W8A8 同位宽，Table 7 的额外离线制备是 W3A3、单 4090、同 1,024 无标样本，比较整套方法而不是计出 MR 单项耗时。没有复现或验证实际后端。现有 [Ch49 校准段](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)已要求分输入人口、目标与最终执行验收；仅报告这条 ViT 证据，不为 LLM 或 W3A3 批准速率。

整日复核通过。复用上列已签证据、判断和 ZClip 实际 POST，核现稿 13 个唯一候选与 13 个证据节对应（含 3 个不重复评分的既有家族重要更新），Books 为 1 项整合、2 项已有覆盖、10 项仅报告。回读 [原榜有界停止](FOLLOWUP.md#原榜有界停止)及来源表、已复原的 OpenAI 卡片、[MiLo 日期隔离](FOLLOWUP.md#milo-日期隔离)和机构恢复范围。MiLo 未取得更早正文的可定日证据；百度、MiniMax、智谱仅相应未恢复片段保留，混元未访问。它们均未用于正面结论、Books 或无遗漏断言，按具名证据或用户授权定点重开；无待执行的本窗必需工作。
