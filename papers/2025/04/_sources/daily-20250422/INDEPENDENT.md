# 2025-04-22：按项独立复核

复核者：主会话（本日报与拟文非作者）。下列是分批复核结果，整日报告结论以日报 §6 为准。

## 黑盒不确定性与 RLVR 覆盖

- **UQ 长度偏差反证，3+2+2=7，证据通过、建议窄 Books。** [§§3.1–3.3](https://arxiv.org/html/2504.13677v1#S3)实核 6 个方法／4 任务集／4 模型／7 种 correctness function，各方法在同批输出上随新标签改变排序；450 条每条四人标只是参照，Fig. 4 的样本是标注一致子集。可在正确性真值不变时观察到 ROUGE-L 分数随长度，而序列概率又受长度；共同变量会让方法表面更好或更差，纯长度基线在一部分 lexical／embedding 标签具竞争力，在所测 LLM judge 反落后。不采用“所有 judge 都稳”“长输出错”“按长度归一就证明可信”。对照实际 [Ch66 L7751](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L7751) 已讲单一 judge 的长度偏差、paired 控制、共享训练偏差，**尚未把预测分数和正确性标签同时依赖同一个 nuisance 变量从而改变 AUC 排名**写到该比较；建议作者只交此差额一句或同段的紧邻解释、用纯长度基线加独立标签的检测与反侧，避免另加大章。此处是证据/差额认定，不是逐字 PRE 或 POST。
- **RLVR pass@k 反证，3+2+2=7，证据通过、已有覆盖。** [§2.2 与 §3.2](https://arxiv.org/html/2504.13837v1#S3.SS2)确认 $T=0.6$、top-p=0.95、最大 16,384，LiveCodeBench v5 原模型是本论文采用的 Instruct 起点而非泛指未后训练 base；23.8→28.1 是 pass@1 的作者报告，在 $k=128$ 原约 50 对 RLVR 42.8。有限重复的 verifier coverage 不等输出选择，不因两曲线估计交叉就证明无限支持缩小或普遍代价。交 [Ch66 L4726](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L4726)有限覆盖与 [L4740](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L4740)配对曲线的统计交叉原则；论文这里不额外提供该同时置信程序，不改书。

## Ch66 单段逐字 PRE

由非作者实读 [拟文](BOOKS_HANDOFF.md#完整拟文)、原文 [§3.3 与 App. E](https://arxiv.org/html/2504.13677v1#S3.SS3)、Ch66 左右邻段。拟文 SHA-256 `67af8ce98a4b78fd9c2431fe1450dfaf52185cf4112e2b6f38f3d3e76c4707e7`；Ch66 写前 `bd5b47db84f14fc52d83fe5c032dddca27ec4d90cfaef35b0c7d3c68bbe94b3b`，git blob `f829e03071966786689d99ee861a0994121db1a9`。**逐字通过。** 仅在原 L7751 所述 judge 条件偏差与「Online-only」之间新增完整自然段及一次 `SF-2025-ARXIV-2504-13677`；不动左右原句、不改评审信任门。原 450 条为三 QA 集的人审校准，Fig.4 又抽了具名子集，不以此代全任务。把长度作为侦测混淆的 null baseline、用同一批回答上的独立人标核是工程建议，不宣称换模型评委或按长度变换已消偏。写前若任一章摘要改变先回核受影响邻接；仍需实际 POST，不签日级。

## Ch66 单段实际写后复核

复核者：主会话（非本日稿、拟文或实际书稿作者）。**POST 通过。** 实际 [Ch66 L7753](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L7753) 与当批批准文字逐字相同，来源标记唯一；整章 SHA-256 `785547f2c3753c9555e772f127581cae7b9d9615a43f0d60e1872010d5a5e69f`。内存移除该段、后接标记及一个空行精确还原原 SHA-256 `bd5b47db84f14fc52d83fe5c032dddca27ec4d90cfaef35b0c7d3c68bbe94b3b`。实读邻接的 judge 偏差与 online-only，不改变其证据职责；不把有限长度对照外推成 QA judge 全部失效或实用消偏已证明。`git diff --check` 通过。可同步 Books 并释放 Ch66 写位；不为本日其它项签收。

## 其余标准候选及 Books

- **DIDS / NNTile / PODS。** [DIDS §§4–5](https://arxiv.org/html/2504.13227v1#S4) 的域内梯度距离经随机投影、用对角 Fisher 作局部替代，域间预算由边际曲线分配；Tulu 3 8B 的 100k 多任务均分 62.3 对 Doge 60.2，另表在 1B/H800 量额外计算开销，不能拼为同一个速度或成本对照，Ch27 不需再写一个固定配方。[NNTile §§2–4](https://arxiv.org/html/2504.13236v1#S2) 为 TF32 单节点 A100；四卡可容纳 25.5B 对 FSDP 6.7B，八卡 49.9B 对 10.6B 是容量边界，CPU 可只留作卸载不算子执行，不能转述为吞吐提升，Ch36 不新增产品规则。[PODS §§3–4](https://arxiv.org/html/2504.13818v1#S3) 在 3B LoRA/GSM8K 的比较是生成 32、用 16 对生成 16、用 16，论文未给同预算的随机 32→16 对照，且没有 KL；半批丢弃不等于少生成，不能把收益唯一归给方差选择。三项均仅报告。
- **Values / Cost-of-Pass / ThoughtTerminator / SURE。** [Values 同 URL 近窗预印](https://web.archive.org/web/20250421162648id_/https://assets.anthropic.com/m/18d20cca3cde3503/original/Values-in-the-Wild-Paper.pdf) 为 44 页，首页注明预印，不用现行 43 页会议版倒填。预印 App. A.4 p23 的 90 条是纳入二分类（97.8% ± 3.6%）和四级明确度（94.4% ± 5%）两种一致性；另 80 条的特征编码不提供同口径评委间一致性。确认观察到的是筛选后对话中的编码，不是思想或内部策略已识别。[Cost-of-Pass](https://arxiv.org/html/2504.13359v1) 用同题独立尝试时的成本除以命中概率，逐题离线选法不是线上路由，历史价格不继承。[ThoughtTerminator Table 2](https://arxiv.org/html/2504.13367v1) 中 QwQ-32B 0.94→0.80、R1-8B 0.92→0.80，少 token 伴随质量损失；预算、通知、硬停止没有拆成等条件消融。[SURE Tables 3、4](https://arxiv.org/html/2504.13465v1) 的多个输入设定测的是置信信号与误差相关性，不能当校准或非随机缺失的证明。四项均仅报告。
- **CoT-RAG / RAG Without the Lag / UDP。** [CoT-RAG](https://arxiv.org/html/2504.13534v1#S3) 给生成器读专家决策结构里的伪程序，不执行，ERNIE 对照的 77.3→89.1 不等于单一变量收益，异模型消融不作为因果量。[RAG Without the Lag](https://arxiv.org/html/2504.13587v1#S6) 的 71.3% 是 12 人在同一 220 PDF 开发练习中、按人平均的潜在参数重索引占比，不是索引总成本节省，Ch76 已覆盖索引的版本边界。[UDP](https://arxiv.org/html/2504.13643v1#S4.SS2) 对 TRIP 的 ESConv SR 0.808→0.832 同时轮数 6.835→7.585，另有生成回复的有限人评；不支持真实干预效果。三项均仅报告。

## 版本差分、范围及排除抽检

- 固定版本逐项核对五个重要修订：[ICL v3](https://arxiv.org/html/2405.19874v3#S2.SS4) 新增两轮示例 Table 3 而 v2 已有第二轮评价，六例反侧保留；[ShadowKV v2](https://arxiv.org/html/2410.21465v2#S7.SS1) 新把生成 K 投到 prefill 基，RULER 128k 聚合 86.68/86.88/86.23，不能当分布外稳定或无损，Ch45 已有低秩近似和失配回退；[SkyReels v2](https://arxiv.org/html/2504.13074v2#S3.SS2.SSS2) 的 caption 教师 32B→72B、7B 学生没变，后续 v3 另日，改记工件身份不等于消融；[Comparative Trap v4](https://arxiv.org/html/2406.12319v4#S5.SS3) 的表 6 与表 7 不能混成人群平均，新增普通 Chat 358 对上的 91.90/96.09 与特设集上不同方向是必要反侧；[Judging Bias v2](https://arxiv.org/html/2504.09946v2#S4) 表 10 从加扰基线比较，+27、+4 pp 及单模型 −13 pp 同时成立，但不宣称通用。均仅报告。
- 独立比对两份 Monday 原榜的 573 个 arXiv ID／标题顺序，4 月 21 日北京窗内两次捕获为同榜：332 New、33 Cross、208 Replacement；另有窗后 Tuesday。同一条目在两份回放出现不增加候选。范围按 New/Cross 登记主题与具名修订，不将宽榜视为 573 篇的待读清单。
- 独立按理由抽 #32/#326（综述未增加所需对照）、#324（通用分治矩阵算法，非面向主线系统环节）、#217（两组母模型方向相反且混合训练阶段，不能隔离持续预训练）、#15（只核安全边界）与 Google 量子内容（不属本次范围）。Mirage 及 A-MEM 固定版本的主正文和表文比对无实质差分；MCP 评价 v2 从 69 到 113 个规范化记录，八张表仍一一相同，新增案例没改变原指标对照或给出可采用机制，故不将重复家族升级。未要求二进制附件等同。
- 对照 OpenAI、Anthropic 当窗或最近原档及有日期的发布索引，Anthropic News 另一 slug 的 18:46Z 已是北京 04-22；Research 预印近窗恢复与现会议稿分开。核对 [来源页](SOURCES.md) 所列其余源的可见近界、Seed 以论文/博客分页分别截断、Kimi 两资产提交不外推组织、以及 MiMo 受注册范围的时点边界。Google 当窗 Pubs 只保年级精度；Meta/FAIR、Z.ai、ERNIE、MiniMax 各自的邻近档并不证明本窗零发布。尊重用户暂停混元的边界，不重新打开。具体受限项保留各自恢复触发，不将其计为候选、采用依据或无遗漏保证。
