# 2025-04-23 Daily：发现与准入

## 窗口与官榜

- 北京时间 2025-04-22 自然日，即 `[2025-04-21T16:00:00Z, 2025-04-22T16:00:00Z)`。
- [2025-01-06 版 arXiv 发布规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：当季 EDT，周一 20:00 计划公告对应北京时间周二 08:00；计划用于定位，不当成实测发布时间。Availability/CDX 只用于找回 `/list/cs/new`。
- [本窗原始重放 20250422051319](https://web.archive.org/web/20250422051319id_/https://arxiv.org/list/cs/new) 实读页头 `Showing new listings for Tuesday, 22 April 2025`。New 811/811、Cross 47/47、Replacement 511/511；1,369 个列表 ID，尚不是完成筛选的材料家族数。原件 4,144,225 bytes，SHA-256 `7386d5cf4cbe042305aa1131db51250e2a91ad361fbb66646f4add9d63cd0a84`。
- [相邻重放 20250422020958](https://web.archive.org/web/20250422020958id_/https://arxiv.org/list/cs/new) 实际仍是 `Monday, 21 April 2025`，332/33/208；不用作当窗命中。两份重放只夹住换榜，不报精确换榜时刻。

## 首批等独立校准

实读下列六条榜面完整题摘；对拟选 ID 定点检索 `papers/**/README.md`，未检得同 ID 旧日报。公开依据是本窗官榜实际 New 条目，不把提交时间当公告时间，也不宣称全球无更早正文。以下是准入命题，不是实验或 Books 结论。

| 官榜位置 | 精确原件 | 准入或排除理由 |
| --- | --- | --- |
| New #151 | [Think Deep, Think Fast v1](https://arxiv.org/html/2504.14047v1) | 拟入选，2 + 2 + 2 = 6。无独立 verifier 时，不应默认把额外预算用于复杂重写；题摘以质量与开销前沿比较投票、best-of-N 和顺序修订，可能改变推理预算选择。待核代理成本、模型/任务切分和优势失效条件。 |
| New #404 | [SlimPipe v1](https://arxiv.org/pdf/2504.14519v1) | 拟入选，3 + 2 + 2 = 7。长序列 PP 的约束不是只减气泡；按序列切分的 1F1B 与 causal attention 工作重分配，可同时改变在途激活和阶段空闲。待核与普通 1F1B、替代调度在相同规模与配置的对照。 |
| New #797 | [JETTS v1](https://arxiv.org/html/2504.15253v1) | 拟入选，2 + 2 + 2 = 6。judge 在最终答案 rerank 有用不意味着能做逐步搜索反馈；分别比较 rerank、beam search、critique refinement，有机会界定何时需要过程奖励。待核模型、预算及具体负面边界。 |
| New #806 | [Eagle 2.5 v1](https://arxiv.org/html/2504.15271v1) | 拟入选，2 + 2 + 2 = 6。长视频和高分辨率共用训练资源时不宜均匀挤掉所有视觉证据；自适应降采样与面积保护提供可检验的保留优先级。待核训练/推理拆分、采样和数据增量是否能各自归因。 |
| New #68 | [Seed-Thinking-v1.5 v1](https://arxiv.org/html/2504.13914v1) | 代表性去重，不计当窗首发。[作者 Publications](https://seed.bytedance.com/en/public_papers/seed-thinking-v1-5-advancing-superb-reasoning-models-with-reinforcement-learning) 标 04-10，标题、题摘及 20B/200B 同族；[04-14 官方技术披露](https://seed.bytedance.com/en/blog/bytedance-s-latest-thinking-model-seed-thinking-v1-5-technical-details-disclosed) 明言报告已公开并给技术报告入口。04-22 arXiv New 不等于正文首公开；未把站点日期标签当精确发稿时刻，也未认定一次 API 计划为当窗事件。 |
| New #359 | [ResNetVLLM-2 v1](https://arxiv.org/html/2504.14429v1) | 代表性贡献排除。题摘用视觉语义对齐做检测，再在 ActivityNet-QA 上加由外部知识补充的 RAG；目前只给单任务总指标与已知两步搭配，没有指出可迁移的新缓存、调度或检测约束，也不是 vLLM 推理引擎改动。 |

Eagle 区分对象：作者[当前仓库](https://github.com/NVlabs/Eagle#model-zoo) 的 Model Zoo 行只给 `Date=2025.04.16`，同页 News 则说 07 月发布权重、10 月发布源码；04-16 不能直接读成论文公开。精确 `Eagle2_5/Eagle2.5.pdf` 的 GitHub 路径历史接口返回 HTTP 403 rate limit，不重复访问该接口；目前直接定日的是 04-22 官榜 v1，不承诺无更早同一报告。仅在取得带日期的同正文原件时重判日期；权重日期或 README 当前链接不能单独触发挪日。

## 具名修订与下一组准入

- Replacement #1045 [Context Parallelism for Scalable Million-Token Inference v3](https://arxiv.org/html/2411.01783v3#S4.SS2.SSS4)，对照 [v2 同节](https://arxiv.org/html/2411.01783v2#S4.SS2.SSS4)。旧 [2024-11-06 同 ID 记录](../../../../2024/11/06/README.md) 只用于确认 v1 已处理；本窗仅审 v3 修订，不重复评分。定点比较 §3 的通信分析和环机制、§4 的量化对照与附录：符号表搬移、图表编号重排、`P=0` / `T=1` 作特例重述均不重计。实际纠错在 §4.2.4 最后一点：v2 写 2.5% miss 时 pass-KV 暴露通信之和“小于” pass-Q 的 All2All 却又选 pass-Q；v3 改为“大于”。[v2 Table 4](https://arxiv.org/html/2411.01783v2#S4.T4) 与 [v3 Table 5](https://arxiv.org/html/2411.01783v3#S4.T5) 同为 4 个 CP ranks、128,000 总 token：按文中计时口径 `3 × (627 − 414) = 639 μs > 424 μs`，不是新测量。实际总 TTFT 在 [v3 Table 4](https://arxiv.org/html/2411.01783v3#S4.T4) 也支持该点的 pass-Q，10% 反侧改选 pass-KV；不把数值当通用开关。初判应独立收下纠错，[Books 当前 Ch43](../../../../../books/part-05-inference-system/43-prefill.md#不少算也能改变数据放置与执行顺序) 已讲可覆盖通信与返回 collective 的取舍，并未写反；暂不改书。
- [Seed 目录的 Prompt Depth Anything](https://seed.bytedance.com/en/public_papers/prompting-depth-anything-for-4k-resolution-accurate-metric-depth-estimation) 是 04-22 标签，但 [v1](https://arxiv.org/abs/2412.14015v1) 已有 2024-12 的同作者、同摘要正文；[v2](https://arxiv.org/abs/2412.14015v2) 的 `2025-04-22T14:42:39Z` 是提交，不是公告。本窗早榜 `20250422051319`、当窗末 [20250422155732](https://web.archive.org/web/20250422155732id_/https://arxiv.org/list/cs/new) 两页均无该 ID；[后一榜 20250423051714](https://web.archive.org/web/20250423051714id_/https://arxiv.org/list/cs/new) 实读 `Wednesday, 23 April 2025` Replacement #508，明列 `v2`。Seed 卡贡献仍为原有稀疏 LiDAR 多尺度融合，没有本窗独立版本声明。不把 04-23 公告的修订搬入本窗。

以下是第二轮有界题摘：只在主线近邻看 69/75/81/85/443，不因顺序或标题关键词给整段材料建队列。三个拟选 ID 已定点检索旧日报，无同 ID 结果；官榜的原始 HTML 入口均为 v1。未进入正式正文审阅。

| 官榜位置 | 原材料 | 实际初判与停止点 |
| --- | --- | --- |
| New #69 | [ProVideLLM](https://arxiv.org/abs/2504.13915v1) | 拟选 2 + 2 + 2 = 6。长时信息改用文本摘要，短时保留细视觉 token；待区分任务限定的表征损失、实际显存与吞吐口径，不把两类缓存都当可无损检索。 |
| New #81 | [Saliency-Aware Partial Retraining](https://arxiv.org/abs/2504.13932v1) | 拟选 2 + 2 + 2 = 6；具名反侧按受影响部分深入。把既有 QAT 技术套进有限数据的部分训练未提高 ApiQ，对照支持核验训练自由度与数据条件；saliency 正则另算，不能倒推所有 QAT 失败。 |
| New #85 | [ViMo](https://arxiv.org/abs/2504.13936v1) | 拟选 2 + 2 + 2 = 6。视觉 GUI rollout 的像素小误差会毁掉可读文字，把版面预测与符号文字预测拆开；待核像素真实性和决策结果是否各自受益，不把模拟屏幕当真实动作回执。 |
| New #75、#443 | Enterprise Assistant、a1 | 题摘不足以确定机制是否可分；定点核相关小节后放到下组，不重复计数。 |

## 第三组拟选与有界补筛

在同一官榜三段内按分类与同义标题交叉找线索。一次主题补筛实际返回：训练/服务（`cs.DC/AR/PL/OS/PF/LG` + 调度、kernel、state、量化、KV 等）13 个标题；检索/协作（`cs.IR/MA/AI/CL` + RAG、检索、工具、长程规划）8 个；多模态（`cs.CV/RO/AI/LG` + world model、视频、离散扩散等）4 个；与首两组交叉重叠，不相加成论文数。另对 Cross #812–858 的相关主题标题读到段末，检到明确的材料发现、投资、物理模拟、量子代码应用；还不能代替其它方向的主题验证。正式只推进下表实际题摘和已定点原件，不把返回标题全部进待审表。

| 官榜位置 | 精确原件 | 实际准入命题 |
| --- | --- | --- |
| New #152 | [CAOTE v1](https://arxiv.org/html/2504.14051v1) | 2 + 2 + 2 = 6。仅按注意权重淘汰可能漏掉 V 对输出的影响；将 attention output 变化纳入淘汰代理。待核等保留预算的对照、与已有 scorer 的关系和开销；不用后来版本补实验。 |
| New #388 | [Yoda v1](https://arxiv.org/html/2504.14489v1) | 3 + 2 + 2 = 7。跨设备 disaggregation 可以隔离不同相位算力但会移动或重建状态；在同卡做空间隔离、共享原地 KV，可能改变两相调度选择。待核 GPU 切分代价、多轮前缀复用和同 SLO 反侧。 |
| New #549 | [gLLM v1](https://arxiv.org/html/2504.14775v1) | 2 + 2 + 2 = 6。流水线服务的固定混合 token 预算不易稳定批间耗时；分开控制 decode 批内数量与由待处理量和 KV 余量驱动的 prefill 预算。待核 Sarathi 等共同基线的并行形状与 tail latency。 |
| New #75 | [Enterprise AI Assistant v1](https://arxiv.org/html/2504.13924v1#Sx2.SSx2) | 2 + 1 + 2 = 5。定点 [Table 2](https://arxiv.org/html/2504.13924v1#Sx2.T2) 确认不只是通用 incident 分类：对同源人工错误率做 embedding coreset 对均匀抽样的等误差标注预算比较。待核误差指标是整体类别比例还是重尾事故、是否代表跨时期。只审质量测量和防御性边界。 |
| New #443 | [a1 v1](https://arxiv.org/html/2504.14597v1#S5.SS3) | 2 + 2 + 2 = 6。关键不是“可回溯”这个标签，而是 §5.3 对分支与结构反馈分别设去除对照，可能改变数学验证环境应返回多少信息；待核计算预算、数据与限定环境，标题不证明普适 scaling law。 |
| Replacement #1151 | [LServe v2](https://arxiv.org/html/2502.14866v2#S4.T4) | 重要修订，不重复评分，[旧日报](../../../../2025/02/22/README.md)已处理 v1。定点对照 [v1 §4.2](https://arxiv.org/html/2502.14866v1#S4.SS2) / [v2 §4.2](https://arxiv.org/html/2502.14866v2#S4.SS2)：新增 DS-R1-Distill-Llama-8B 上 AIME24、MATH500 的同模型 dense 对照；AIME 43.3/43.3，MATH500 84.2/85.4。v2 还加 [Artifact Appendix](https://arxiv.org/html/2502.14866v2#A1)，发布/复现材料不是新稀疏算法。只核新推理任务证据与复现条件，不宣称对所有长推理无损；未运行 artifact。 |
| New #619 | [H2M2 v1](https://arxiv.org/html/2504.14893v1#S5.SS1) | 2 + 2 + 2 = 6。只按权重或 KV 整块卸载会忽略子层执行模式与工作集增长；把算子放置关联到两类内存的虚拟页映射，按生成状态变动重选。§5.1 已核是 cycle-level 模拟，不是 GPU 实机；正式只核等计算单元基线、对照的容量/带宽，以及 remap 成本与输入长度边界。 |
| New #485 | [DDT-LLaMA v1](https://arxiv.org/html/2504.14666v1) | 2 + 2 + 2 = 6。与空间 patch 编序不同，离散 token 对应扩散时间步信息缺失，供 AR 顺序预测和扩散解码共用；待核消融是否把表示变更与数据、视觉预算隔离，不接受“不可能学习空间 token”的泛化表述。日期与项目页面的关系见下。 |

DDT-LLaMA 同族定日：作者项目 [4 月 7 日 commit](https://github.com/DDT-LLaMA/DDT-LLaMA.github.io/commit/08e2b560546a80421f954aa955a331a3aa206ac8) 的确含递进 token、残差 tokenizer 对比和示例，不是空壳；`committedDate=2025-04-07T20:05:56+08:00`，`pushedDate=null`。此文件与实际 [4 月 22 日 04:18:23Z 公开项目页重放](https://web.archive.org/web/20250422041823id_/https://ddt-llama.github.io/) 两份原件均 22,274 bytes，SHA-256 `219c5a61103c274673c51114c2e0947b88b99e9b07735bb11f83e48188875799`，当时页面的 arXiv/Code 按钮还只是自链接。由此只能说早期静态内容已存在、可证公开项目页与论文官榜同在 04-22；commit 时间不能证明 04-07 公开部署。精确路径 03-23 至 04-24 未找到更早的实际重放，不据此宣称全球首发。CVPR 官方论文集标 June，是同族后续，不作当窗或更早首公开依据。若发现有日期的更早部署或同正文，定点重开此家族日期。

New #318 [v1 §7 Countermeasures](https://arxiv.org/html/2504.14348v1#S7) 只核防御比较与 Table 5。单一情感分类、单一本地文档输入面，比较文本层提示强化、视觉层预处理、两者叠加及无防御；有两行叠加弱于最强单项，其中一行连无防御也未超过。保留的是该表对“两个弱层收益可相加”的局部负面结果，不声称一切预处理或守卫无效；原件未与隔离非可信输入、工具独立授权等系统级安全控制做对照，也不支持替换这些控制。拟排除为攻击主导、没有另行采用的新防御机制；请非作者专门校准该负面边界是否值得只作防御证据。未取载荷、执行或复现步骤，不把排除写成无威胁。

其余尚可继续的范围是分布式临界路径及跨分类修订/安全信号的有界补筛，不为其它标题逐项建 backlog。

## 分布式与跨类补筛的作者处置

沿用 [Mencius 有界补筛与来源抽检](INDEPENDENT.md#分布式与跨类定点补筛及来源抽检) 的实际榜位和题摘校准：New #213 FGMP、#326 FLOW/FlexCiM、#653 SLO-Aware Scheduling、#764 MILS 费用反证、Cross #833 Optimal Scheduling of Dynamic Transport 已核精确 v1 并进入正式报告。#653 只在受影响的印刷算法与实验归因处深入，#764 只在可比性、账单与质量处深入，未扩大到其它部分。各项判据、证据和 Books 比差见 [六项作者证据](EVIDENCE.md#分布式与跨类补筛六项)。

New #649 同族分界：不收机制首发，[0.11.0 官方发布](https://pypi.org/project/megatron-core/0.11.0/#files) 的具体时间与静态实物证据沿用上述回执。仅收 [4 月 22 日 v1 的 Table 1 与 Figs. 5–6](https://arxiv.org/html/2504.14960v1#S4.SS4)：新增的硬件/布局受限对照可帮助判断何时节点间通信吞掉稀疏专家计算，评分只对论文差额 `1 + 2 + 2 = 5`；待独立正式回读。定点查 04-25 发现账只记该同族 v1→v2 未见机制或实验差额，无需移动 v1 日期或重计同一证据。

具名 Replacement #1212 C2R 按回执定点比 §3–6，延续旧日报，本窗不入修订；#843、#146、#460、#972、#1173、#1225 仍按回执给定的题摘或防御范围排除，未另开攻击、复现或源码执行。本轮已处理上述有实际位置的信号；不把有限抽检当整榜无遗漏。剩余非作者任务为六项正式证据／Books 比差（含 #649 仅评价准入）与来源、排除及停止点的日级验收，实际书稿 POST 分开签。
