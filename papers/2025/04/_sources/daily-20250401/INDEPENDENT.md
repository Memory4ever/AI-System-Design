# 2025-04-01 Daily 独立复核

## 首批证据与 Books 复核

复核者：本轮主协调 Codex（非作者）。根据精确版本及实际 owner 内容检查三项。以下只签证据和待采用范围，不代表总来源完成。

- **Niyama：证据通过，仍待实际写前段落。** [v1 §3.2–3.4](https://arxiv.org/html/2503.22562v1#S3)给出相对到达时间的累计 next-token deadline，按当前 active decode 的 slack 把 prefill 带入同一批；对待 prefill 的 TTFT/TTLT 判定延期，未把普通进行中 decode 都投入延期队列。[§4.1 与 §4.3](https://arxiv.org/html/2503.22562v1#S4)的均匀 50 QPS 节卡外推、四小时 goodput、突发结果是三个比较；正文与图总违约小幅不一致，未用作生产保证。Ch56 前部已有最紧 Decode 余量约束 chunk；SLO 分档处可整合的是不能满足原 TTFT/TTLT 时保留延期债务，不把同池机会服务和按约成功合并为同一状态。完整段需与相邻间隔、累计期限及既有取消、双池边界相接；如已覆盖就不加。不授权按目前只描述差额的 handoff 写书。
- **Entropy-Aware Branching：标准证据和已有覆盖通过。** [v1 §3、§5.3–5.5](https://arxiv.org/html/2503.21961v1#S5)分开熵/varentropy 触发与外部裁判选路；CFA II Table 2 的自评与纯熵选择都可退于 greedy，8B PRM 的优势也只在部分基座。分支数量不等 tokens、裁判或等墙钟。实际核 Ch20 高熵共享前缀与有限 verifier 交接，该在线局部时序未足以改变章节判断。
- **EDU-PRM：标准证据和仅报告通过。** [v1 §3/§4 Table 1–2](https://arxiv.org/html/2503.22233v1#S4)明确 7,500 为原始问题，另生成 723,000 对、682,000 过程 slice 并用外部模型，Bo8 对比较为 71.1/71.6，最难档反向，§4.3.1 的训练/测试表述不能据以认证独立。实际核 Ch31 终局 proxy 与逐步证据分开；原实验未等费单独归因熵设步边界，不写泛化命题。

## 二批准入、证据与 Books 判断

- **Skip-Vision：通过 6，仅报告。** 独立读取精确 [v1 PDF](https://arxiv.org/pdf/2503.21817v1) 实际第 4–8 页文本，确认训练跳 FFN（不是 FFT 或物理删整个视觉位置）与推理初始 KV 移除是分开的执行。Table 4 延迟和 HD/OCR 等下行不签普遍无损，首行降幅不要复写；Ch45 已有逻辑删除与物理回收分账。作者稿出现一次 `FTN` 应直接统一为 `FFN`，不改变处置。
- **Local Normalization Distortion：通过 6，已有覆盖。** [v1 §§3.1–3.2/Appendix D](https://arxiv.org/html/2503.21929v1#S3) 的条件完整序列用全局质量，逐步算法用一串前缀保持质量；相同合法支持不能推出同分布。固定长度、不支持处概率零；低温结论需唯一或 tie 约定。有限生成实验不批一般 task utility，Ch20 已承接相同区别。
- **CoT-VLA：通过 7，已有覆盖。** [v1 §3–5](https://arxiv.org/html/2503.22020v1#S4) 的局部视觉预测给动作块条件，替换 oracle 的实机结果只能诊断图像质量瓶颈，不能签部署有真实未来图像。原 v1 明列 256 图 token、chunk 10 的额外执行与速度退化，不把动作并行等同整策略更快或保证真实物理结果。Ch26 已保持子目标—新观测—执行分责。
- **Seed RLHF Data Scaling：通过 6，仅报告。** [v1 §§3–4 Table 3/Fig. 8](https://arxiv.org/html/2503.22230v1#S4) 同系列逐加 Pre-PPO 与课程，整体从 34.0 到 35.1 再到 35.4，后一步 OOD 反退，Fig.8 扩保留比例无单调增益；作者刻意复用小基座筛选，不作同算力的普遍数据规模律。Ch31 的课程与独立验证无需变。
- **Self-Rewarding LMs v3：重要纠错通过，仅报告。** 精确 [v2](https://arxiv.org/html/2401.10020v2#S3.SS1.SSS1) 与 [v3](https://arxiv.org/html/2401.10020v3#S3.SS1.SSS1) EFT judge 的评估数 531→541，训练仍 1,630；不可同 AIFT 的 541 对合并，不为此推断重跑。原榜 Replacement #454，不重评分或改首发。Ch66 人口约束现有。
- **DeltaProduct v3：重要修订通过，仅报告。** [v3 Appendix C](https://arxiv.org/html/2502.10297v3#A3) 的 L40、BF16、B4、D1024、八个 128 heads、64–8192 token、编译、三次预热和 200 次均值可用；8192 时步数上升时单层耗时上升。既不是 v2 中已见更新结构的新发，也不能作单 token decode 或整网/服务收益；Ch22 已有表达/实现分账。

以上对照本日原榜 New #19/#60/#101/#202、Replacement #454/#560。仅此受影响范围及作者稿，不签尚无证据的其余来源或整日。

## 首批准入记录

**Niyama Ch56 实际写后通过。** 从工作树重读新增一段及两肩，确认在原单向借容后、MoE 变更计算之前；只有等待和接续改变，保原分母与截止、延期债与饥饿、有限预测、拒绝/分池回退，没有成本倍率或硬期限保证。该段的来源标记和证据入口在正文，其他并发 Ch56 改动不在本签收范围。

**Niyama Ch56 完整段写前通过。** 另复读 [实际拟段和上下肩](EVIDENCE.md#ch56-写前拟案pre)、Ch56 当前分档及计算降级间的原文和该章其它取消处，允许只在 `SF-2025-ARXIV-2507-17769` 之后加这一段。将“不挤占仍可达标的 Decode”写成“优先把本轮资源留给仍可能达标的请求”，避免把预测和同池策略读成隔离承诺。延期不是原 SLO 合规、保留延期容量与饥饿监测；范围不扩大成新全局优先级规则。这条写前意见不等实际写入或写后通过。

复核者：主协调 Codex（非作者）。仅北京时间 2025-03-31；当前只签首批准入。

独立取得[当期官方 CS 原榜](https://web.archive.org/web/20250331055958id_/https://arxiv.org/list/cs/new) 1,994,328 bytes，页头 Monday, 31 March 2025，三段显示 383/383、54/54、230/230。下列三个家族和两个排除均在 New；同一历史公告批不是提交日。根据[同期排程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)纽约周日 20:00 EDT 落北京时间周一 08:00。实际核完整题摘，不逐项打开 667 条宽榜。

| 原件 | 独立准入和最低审阅 |
| --- | --- |
| [Niyama v1](https://arxiv.org/abs/2503.22562v1) | 2+3+2=7，深入。精确增量是细粒度服务目标下共池调度，动态 chunk/优先级/过载降级一起影响 admission 和 SLO，不是发明 chunked Prefill。保留不同请求类、行程/吞吐分母、降级如何计失败；对最新会议版不得倒灌。若有具体窗前同稿，定点查，不用发布时间猜身份。 |
| [Entropy-Aware Branching v1](https://arxiv.org/abs/2503.21961v1) | 2+1+2=5，标准。熵信号选择分支点和较大模型的外部选路是不同算子；对 greedy 的差异不能归给熵。须核匹配候选/生成/裁判预算及失败类型，不以训练监督分段解释本篇。 |
| [EDU-PRM v1](https://arxiv.org/abs/2503.22233v1) | 2+2+2=6，标准。改变过程监督切分和反馈位置；熵不是对步骤真值的认证。7,500 计训练 queries，后续需核不同 rollout/人工/验证器资源，不能把 query 比改成训练时间比。 |
| [Endo-TTAP v1](https://arxiv.org/abs/2503.22394v1) | 维持范围排除。完整摘要有学习位移与遮挡的领域增量，DINOv2 作为特征来源并不是新增通用多模态训练/运行接口；不推广为机器人控制。 |
| [HPC UQ 调度 v1](https://arxiv.org/html/2503.22645v1) | 维持范围排除。摘要明确任务数量/时延预先未知的科学模拟调度；不是 LLM 解码、DP/PP 或模型驻留策略的证据。 |

首批范围校准通过。证据、Books 候选比差及其余来源未签；本日 Books 正常纳入，不是仅报告。

## 续接独立复核：新增证据与 Books

复核者：本轮 04-01 非作者 Codex，不是原作者 Zeno。仅审北京时间 2025-03-31。前九项及 Niyama Ch56 已签 actual POST 按上文继承，不重签或把它算入新增十五项。原榜的日期与编号统一核于下文，只对 7+、具名反证和修订读直接受影响的深入证据，其余止于方法、关键评价/限制与 Books 落点；未复现实验。

| 精确事件 | 本轮独立判断 |
| --- | --- |
| New #44 [Inference-Time Pessimism v1](https://arxiv.org/html/2503.21878v1#S4) | **深入通过，8，仅报告。** §§2–4 Eqs.7/14–21 将参考策略覆盖与其分布下的奖励误差分开，χ² 目标是非负截断重权，另付估计归一阈值与拒绝采样。固定 β、样本足够是同一理论界限，不是实际结果逐次单调。§5 Table 1 的 Phi-3-Mini/GSM8K 为相对基座增幅，OASST 方向支持而 ARMO-RM 的 12.44 低于 BoN 13.12；预生成 20K 池与重用不等部署等墙钟。Ch20 675–685 已分数值目标/胜率、覆盖/噪声、样本规模/偏移预算；不另写这组条件界或替任意 reward 背书。 |
| New #98 [Samsung CMM-H v1](https://arxiv.org/html/2503.22017v1#S5.SS2) | **标准通过，6，仅报告。** §II/§V-B Fig.9 是 FPGA CXL 原型、CPU LLaMA 3.2 1B 约 4740 MB、同线程 DDR5-L 归一化 tok/s；作者报 4/32 线程慢 4%/48%，原型四线程已达带宽上限。Ch54 的 CXL 层级、实际搬运粒度和热层选取不因此改动；未测 GPU KV 下沉、真实并发或尾延迟。 |
| New #181 [EdgeInfinite v1](https://arxiv.org/html/2503.22196v1#S3) | **标准通过，6，仅报告。** §3 的显式 sink/window/残段与分块关联矩阵记忆不是同一状态，段边界更新并重算窗口；§4 只训 memory gate 模块约 0.15%，平均 1524 token 不等硬显存上限。Table 1/2 保留整体改善与单文档 QA 30.05→23.50，Fig.3 不给长生成 TPOT。Ch22 843–853/1068 已分可寻址历史、压缩状态和读口，保 FullKV/显式窗回退。 |
| New #255 [Firm or Fickle? v1](https://arxiv.org/html/2503.22353v1#S3) | **标准通过，5，仅报告。** §3.3 从模型首答正确人口起步，重复/打乱跟进是受控挑战，不是新证据推翻旧答案；PWC 区分早轮与恢复，§5 CARG 的置信口是固定回答标记和答项的 token 概率，不是语义校准。暂不把轮均 0.7482/0.7134 写成首答或任意追问成功率；Ch66 6801–6805 继续按输入历史及真实意图修订分账。 |
| New #290 [Long-Tail Crisis v1](https://arxiv.org/html/2503.22426v1#S4) | **反证深入通过，6，仅报告。** §§3.4–4.4 Table 2 的重切 17.30→15.68 是总体 PPL；Table 3/Figs.3–9 分开 n-gram 上文与稀有目标词，后者在 datastore 常缺匹配邻居，PQ 重构误差与收益相关但非单一解释。Ch76 576/934 已另验长尾召回与重构排序；本文是 GPT2-XL next-token 混合，不迁移为文档可追溯性或 PQ 替换保证。 |
| New #371 [Unicorn v1](https://arxiv.org/html/2503.22655v1#S4.SS2) | **深入通过，7，仅报告。** §3.4/§4.2 明见 LLM2CLIP 先验、合成文本训练两阶段与真实测试图像读口；推理减的是测试图像表示集合均值，不证测试标签泄漏，也不能假定单样本或固定前置均值复现。Table 3 同款有无 transfer 的 MMBench 52.4→60.0，仍低于异配方 LLaVA 66.1；Ch23 3443 已区分获准无标签整组统计与单请求，维持现有资产与部署身份。 |
| Replacement #523 [DyCoke v2](https://arxiv.org/html/2411.15024v2) → [v3](https://arxiv.org/html/2411.15024v3#A4) | **重要修订通过，仅报告。** Table 3 的 16 帧、7B K=.7 为 57.50→57.45±0.18，0.85 s 与 19G 不变；未把 ± 强说为标准差／显著性。Appendix D 少帧反侧和 E 的单层取分不授 Flash Attention 整链加速。Ch45 148/839 已分物理回收与未来读取，再记有界工作点即可。 |
| Replacement #525 [ReWind v1 PDF](https://arxiv.org/pdf/2411.15556v1#page=11) → [v2 PDF](https://arxiv.org/pdf/2411.15556v2#page=11) | **重要修订通过，仅报告。** 精确两份 PDF 第 11 页 v1 Table 10 / v2 补 Table 2 同有训练数据统计，v2 HTML 缺补充材料不是删披露。新增短视频 Table 1 的 56.9/3.4、69.3/3.8 分别为 accuracy/score，两套各有更高准确率的对照。非同骨干机制消融；Ch22 无需为这两项评价改写有限记忆和显式历史分工。 |
| Replacement #531 [RILQ v2](https://arxiv.org/html/2412.01129v2) → [v3](https://arxiv.org/html/2412.01129v3) | **耗时纠错通过，仅报告。** Table 10 的 LLaMA-2-7B、2-bit RTN、rank16 的 1024×512 是 1h→1h37m，9.51/11.50 PPL 与默认 256×512 的 37m 未变；不解释为重新训练或后端速率。Ch49「修正预算」保离线校准/rank/位宽与后端成本。 |
| Replacement #553 [GPU TEE Overheads v1](https://arxiv.org/html/2501.11771v1) → [v2](https://arxiv.org/html/2501.11771v2#S5.SS2) | **重要修订通过，仅报告。** §V-B 单物理 H100 验证重新核到三组模拟/实机 607/601、422/415、183/187 ms；约 1.1% 是文中综合数，最后一组约 2.1% 不可被抹去。§IV-C 的 PP/FSDP/树只作拓扑讨论，多卡仍是模拟。Ch36 分通信与可重叠成本，Ch72 承担信任边界，不出攻击复现或机密性认证。 |
| Replacement #557 [VADAR v1](https://arxiv.org/html/2502.06787v1) → [v2](https://arxiv.org/html/2502.06787v2) | **重要修订通过，仅报告。** §4/Table 2 新明确 Omni3D 抽 50 题手验代码，并增同子集 GPT4o/Claude3.5-Sonnet 53.7/59.3；一般全量 VLM 对照并非 v2 才有，旧 oracle 94.4 不变。人工/已知场景只验程序可行，不是实际视觉工具调用或全量执行；Ch78 409–413 保提案与执行权，Ch66 保人口。 |
| New #145 [REMAC v1](https://arxiv.org/html/2503.22122v1#S5) | **标准通过，6，仅报告。** §IV 的前置检查失败可进高层反思，后置失败偏向低层重试但要重新查现场。§V Table I 的 RoboCasa 10 随机初始化/任务设定中，DefrostInBowl RE→REMAC：Time 11.5→9.7s、成功率 50%→40%；不把时长列当所有试次端到端保证，计划长度也不是总工作量。Ch26 2185/3440 已规定新观察完成授权、链式状态与失败恢复，不借模拟验物理安全。 |
| New #164 [Landscape of Thoughts v1](https://arxiv.org/html/2503.22165v1#S2.SS2) | **标准通过，6，仅报告后验诊断。** §§2.2–2.3 用候选选择项的条件困惑度轨迹，跨题把正确选项对齐后再投影；固定 [作者代码](https://raw.githubusercontent.com/tmlr-group/landscape-of-thoughts/8471a4e20f25fa119cfa19e5b773fc8d8e28d65d/lot/visualization_utils/landscape.py) 第 49/76 行用 `answer_gt_short` 给路径上色。§4 的随机森林消费状态特征，但正文与本轮可见的固定代码未提供可绑定的测试 feature 生成配置来证明去 gold，不能由可视化代码宣判 verifier 确有泄漏。匹配候选也不是匹配前向预算；Ch66 7244 起保观测与因果界，§4 正面增益单独隔离。 |
| New #307 [WorkTeam v1 PDF](https://arxiv.org/pdf/2503.22473v1) | **标准通过，6，仅报告。** §§3–5、Tables 1–3 组件依赖和参数填充各有角色；315 条测试（263 创建、52 修改）里的 EMR 52.7%，去 supervisor 为 49.8%，计结构与参数和人工参考一致，不是执行、等价流程或权限成功。精确 abs 只列 v1，ACL Anthology 的 April 同稿不倒填。Ch81 503–505 明确逻辑构造与物理调度/执行分开。 |
| Cross #419 [Make Some Noise v1](https://arxiv.org/html/2503.22275v1#S4) | **标准通过，6，仅报告。** [MSR 2024-08 原型](https://www.microsoft.com/en-us/research/video/make-some-noise-teaching-the-language-of-audio-to-an-llm-using-sound-tokens/)已有 0.293 kbps 因果 VQ/LoRA；本窗只采精确 v1 新披露的 0.23 kbps、条件流 DiT 与配对实证，不重发原型路线。Table I 的 VCTK 0.7435 对 0.7330 反退，FMA 0.5197 对 0.7150，Table II 对 LTU 的 AudioCaps 与 ESC50 方向不同；生成无正式评估，因果 encoder 不使整个系统流式。Ch23 4777/4845 继续区分声学／语义、token 数与损失，未加书稿。 |

## 具名排除与分层抽检

逐项独立复核 6 个有信号事件，另取 2 个非实质替换对照；版本比较仅限相关段、关联表和图注。没有按同一标题推定替换，撤回不读取或采用已废结论。

| 原榜 | 独立处置 |
| --- | --- |
| #467 [Single Image Unlearning v2](https://arxiv.org/html/2405.12523v2) → [v3](https://arxiv.org/html/2405.12523v3) | 通过排除：v2 已区分视觉识别与事实知识；v3 补理由，核相关表为方法名拼写而非数值变化，另加致谢。无新增事实擦除或防护保证。无版本原榜链接用官方履历及 03-28 04:13:29Z 的 v3 提交与当批替换相互核对，不拿提交当公告。 |
| #477 [Shutdownable Agents v3](https://arxiv.org/html/2407.00805v3) → [v4](https://arxiv.org/html/2407.00805v4) | 通过排除：图注补符号说明，正文改理论/受限模拟实验的归属表述和图索引，相关表与 gridworld 证据不变。既不是新关停机制，也不允许推出生产关停、强制保证或真实系统取消。 |
| #502 [Output Scouting v2](https://arxiv.org/abs/2410.05305v2) | 通过撤回排除：原榜替换评论与 abs 履历同示 v2 withdrawn、需进一步验证；不评分，不从 v1 或撤回回填安全证据。 |
| #577 [Hidden Objectives v1](https://arxiv.org/html/2503.10965v1) → [v2](https://arxiv.org/html/2503.10965v2) | 通过排除：对读关联语义检索段的包裹/强调、四表与图注，未出现新增受控比较或变更人口，不从段落格式推出安全能力或攻击条件。 |
| #580 [LSDBench v1](https://arxiv.org/html/2503.12496v1) → [v2](https://arxiv.org/html/2503.12496v2) | 通过排除且单独隔离 artifact：相关实验表与图注一致，正文链接公开不等实验实质修订。[原 GitHub 存档](https://web.archive.org/web/20250331015432id_/https://github.com/dvlab-research/LSDBench)实取 HTTP 200，传输 67,581 bytes，`memento-datetime` = 03-31 01:54:32 GMT（北京 09:54:32）。解码页确认论文链接、HF 数据仓链接和 evaluation 目录。它给公开可见上界而非首开下界；固定 README 提交与数据仓修改不能补下界。不读取权利受限的视频，不算本窗新 artifact，不延伸到 benchmark 无遗漏。 |
| #584 [Entangled Instructions v1](https://arxiv.org/html/2503.13222v1) → [v2](https://arxiv.org/html/2503.13222v2) | 通过排除：Fig.6(b) 对已有正相关子类补解释，另有参考文献变化；两表、17 图注无新增人口或对照。相关性说明不等新因果设计。 |
| #500 [Frame-Voyager v3](https://arxiv.org/html/2410.03226v3) → [v4](https://arxiv.org/html/2410.03226v4)；#565 [Retrieval Backward Attention v1](https://arxiv.org/html/2502.20726v1) → [v2](https://arxiv.org/html/2502.20726v2) | 两个非实质对照均通过：前者 loss 代理段只添引用，关联表、图注没变；后者相关节题、正文块、表和图注标准化比较一致。不能代表其它 Replacement。 |

普通排除本轮新抽 **5 个**，另继承首批 #272 内窥跟踪、#368 科学模拟 HPC 两个已签（累计 7 个）。完整题摘确认 [#64 Lobster](https://arxiv.org/abs/2503.21937v1) 是 Datalog/APM/provenance 的 GPU 编译，不把其 8 项应用当 LLM 运行时；[#304 多轮 Agent Survey](https://arxiv.org/abs/2503.22458v1) 是既有证据分类而非新干预；[#386 Cued Speech](https://arxiv.org/abs/2503.21785v1) 验特定视觉手形/唇读任务，不是通用声学 token。另开 [OpenAI 融资原告](https://openai.com/index/march-funding-updates/) 和 [Google 图学习原文](https://research.google/blog/the-evolution-of-graph-learning/)，分别属公司动作与历史回顾；保留领域增量，不把类型样本外推去挡 #98、#255、#419。未见共同错误理由需扩查；不代表未点名 New、Cross 或全部 230 项替换已读。

## 来源覆盖与终态保留

- **arXiv 主题覆盖通过。** 重新实际 GET [03-31 CS 档](https://web.archive.org/web/20250331055958id_/https://arxiv.org/list/cs/new) 为 HTTP 200，解码 1,994,481 bytes、SHA-256 `3e9997890e27a135312ccadfe2c0e2bff526ac730b1e5efea7fa9db9ec85e91a`，页头和三栏为 Monday, 31 March／383 New／54 Cross／230 Replacement。与首签解码字节数不同，本轮以一致的栏目计数、编号及精确链接确认相同公告，不称两次内容逐字节一致。New、Cross 和具名 Replacement 用原榜对应行，Replacement 优先用带版本 HTML；无版本链接的 #557、#467、#502 用原榜和精确履历合证，#307 取精确 v1 PDF。按同期公告规则该批为北京 03-31（不是纸面提交日）。复核 [DataCite 查询与记录](DISCOVERY.md#原榜与停点) 为 12 分类登记约束、337 条、一页无下一页，不拿它代替公告、Replacement 或全球首公开。实际主题／栏目停止点合理，667 是总条目而非审过数。
- **常规来源停止点通过，限可核入口。** 回读 [04-06 OpenAI 原档](https://web.archive.org/web/20250406192431id_/https://openai.com/research/index/) 的 PaperBench／4o 图像夹档，03-31 财务原告另作类型排除。[DeepMind 第 3 页](https://deepmind.google/research/publications/page/3/) 跨 04-01／03-28，与 Google Research 03-31 回顾交叉；[FAIR 相邻快照](https://web.archive.org/web/20250401002415id_/https://ai.meta.com/research/) 不是日级档，实核 [03-31 工程访谈](https://engineering.fb.com/2025/03/31/data-infrastructure/mobile-graphql-meta-2025/) 是移动客户端取数。Qwen 官方两分页、DeepSeek API/Infra 两入口、Moonshot 博客分别给出既有明确邻接，不从无窗口目录项推组织全历史。Seed 升序 `offset=100` 原页实见 03-25 RayFlow 跳至 04-01 Recitation／材料论文，04-02 RLHF 目录只归本日 #202 家族；不挪归属。MiniMax 中文原页实见 10-27 M2 到 01-15 MiniMax-01，英文补核与该模型官方仓止定点，不作目录完整性保证；MiMo 官方团队首代仓/首稿晚于窗，当前名录线不适用。
- **受限和按需均有边界。** Anthropic 的 RSP 2.1 保留如下，其他具名研究按作者已留的窗口邻接，不把 #577 的已发研究算作新修订。智谱 [03-31 AutoGLM 公开团队原页](https://web.archive.org/web/20250331091645id_/http://autoglm-research.zhipuai.cn/) 只证明产品功能概述，[百度技术侧回顾](https://qianfan.cloud.baidu.com/qianfandev/topic/685856) 只证本窗语音升级及架构概要；未证同版机制和对照。混元按用户要求未访问。按需只到 WorkTeam 的 ACL Anthology、Make Some Noise 的 MSR 两个同家族入口、LSDBench 代码／HF artifact 和 Landscape 固定可视化代码；未查会场全量、每周、Catchup 或当前任务。以上停点不支持无遗漏或把受限当零命中。
- **RSP 2.1：终态隔离。** [旧 CDN 原捕获](https://web.archive.org/web/20250401013032id_/https://www-cdn.anthropic.com/080b003762c270d033dc2ea1153b9df665078da1.pdf) 复取 HTTP 200、627,208 bytes，亲核 `x-archive-orig-last-modified: Mon, 31 Mar 2025 15:00:52 UTC`（北京 03-31 23:00:52）与 `memento-datetime: Tue, 01 Apr 2025 01:30:32 GMT`（北京 04-01 09:30:32）；[同版 PDF](https://www-cdn.anthropic.com/080b003762c270d033dc2ea1153b9df665078da1.pdf) 封面明确是生效日期。原对象修改不能证明当时可公开取得，memento 只证最迟时间且已越窗；旧／新政策页夹档也跨窗。等当窗同版公告或等价公开存档才重开，不以生效政策补候选、Books 或额外能力判断。
- **其余重开条件。** AutoGLM 要当窗同版任务状态、执行权限和恢复技术原件；百度语音要同版流式状态、基线与成本证据；LSDBench 只在得到同一 artifact 首次公开的官方时间证据时重开；Landscape 只在得到同版可复查的无 gold 测试构建与合理预算对照时恢复正面 verifier 结论。受用户停查的混元只按另行授权恢复。这些不用于正面采用、Books 或覆盖保证，不构成本窗可执行验收欠项。

## 日级验收结论

复核者：本轮 04-01 非作者 Codex。**结论：通过（北京时间 2025-03-31，合规主题范围和所列隔离项）。** 继承 9 个已签家族与 Niyama Ch56 唯一实际书稿 POST；本轮新增 15 个家族的准入、证据和 Books 处置逐项通过。具名排除 6 个、非实质替换对照 2 个和分层抽检 7 个（本轮 5、继承 2）均无需扩查。未取得新改稿授权，未改日报或 Books，也无必须请 Zeno 重做的实质问题。剩余操作仅由父协调把本回执实际结论与作者正文的旧「待签」及状态同步；上列外部保留项不阻塞验收。

机械校验：`python3 -B scripts/validate_research.py --report papers/2025/04/01/README.md` 通过一份 V3，验的是作者当前稿结构，不替代本回执的语义复核。
