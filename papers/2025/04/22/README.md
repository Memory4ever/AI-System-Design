# Daily Research — 2025-04-22

**规范：** V3
**窗口：** 2025-04-21 ～ 2025-04-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:36:27+08:00

## 1. 结论

两份当窗 arXiv 回放均为同一份 Monday 21 公告。12 项新材料（2 深入、10 标准）与 5 项重要修订均已独立复核，修订不重复评分。UQ 整合 Ch66 一处且独立写后检查通过，RLVR 已有覆盖，其余 15 项仅报告。Anthropic 只用当窗公告及可恢复的近窗预印，SkyReels-V2 只核当窗 v2 的标注模型身份。范围限已查入口和主题，不将已隔离的历史目录缺口算作覆盖。

## 2. 来源覆盖

[实际来源与停点](../_sources/daily-20250422/SOURCES.md)；[原榜、候选和代表排除](../_sources/daily-20250422/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 当窗 Research Index 实档；官方 RSS 04-16／04-22 夹界。 | 已检查 | 限可见公开入口。 |
| SRC-ANTHROPIC | Research、News、Engineering 实档，Values 同期预印已恢复；News 另一条同 slug 定为窗后。 | 已检查 | 现 PDF 是 COLM 版，不作本窗补证；范围限公开历史目录。 |
| SRC-GOOGLE-AI | DeepMind Publications 与当月 Blog；当窗量子模拟条目排除。[Pubs 当窗历史首屏](../_sources/daily-20250422/SOURCES.md)有 15 张真实出版卡、86 个无链接筛选占位；北京快照 04-21 03:09:01 不是稿件发布日期。 | 受阻 | 首屏非逐日排序，不能判断本窗新增或零命中；等本窗可定日的官方目录或具名同族正式原件。 |
| SRC-META-AI | Publications 相邻分页 04-17／04-25，Blog 04-17／04-23；邻后实际 Research 根只含介绍与特色项目。 | 受阻 | 缺 04-21 带日 Research 根目录。 |
| SRC-QWEN | 官方 Blog 相邻分页 03-28／04-29。 | 已检查 | 可见切片无本日条目。 |
| SRC-DEEPSEEK | 官网动态与 API 日志分别夹界。 | 已检查 | 两条时间线不拼为同一时钟。 |
| SRC-MOONSHOT | 平台 Blog 与 Kimi-VL 两个官方工件当窗提交。 | 已检查 | 两具名资产无本窗提交，不外推到全组织。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 解除后才定点恢复。 |
| SRC-ZAI | 官网 Research、发布说明及具名 GLM 资产记录；档案定位返回 2026 年记录。 | 受阻 | 缺 04-21 带日历史 Research，不作零结论。 |
| SRC-BYTEDANCE-SEED | 论文与 Blog 的官方 API 相邻日期卡。 | 已检查 | 不用窗后原文补前。 |
| SRC-BAIDU-ERNIE | 现技术页为模板；近档 06-30；04-25 Turbo 官宣已定位。 | 受阻 | 缺 04-21 带日旧目录。 |
| SRC-XIAOMI-MIMO | 官方开放模型资产最早创建为北京 04-30。 | 不适用 | 只指注册的 MiMo 开放模型线。 |
| SRC-MINIMAX | 英中 Blog、Agent 具名入口及历史定位；04-02 官宣和 05-16 技术稿分开。 | 受阻 | 英中近档在 2026 年，Agent 当窗档索引空。 |
| SRC-ARXIV | 332 New、33 Cross、208 replacements；两份同榜、邻后换 Tuesday。已处理本批具名 New 与版本差分；非作者已按主题和排除理由复核。 | 已检查 | 主题切片与具名差分，不是全量审阅。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DIDS](https://arxiv.org/abs/2504.13227v1) | 2025-04-21 | 域间与域内难度信号协同选择训练样本，2+2+2=6 | 标准完成 | 仅报告 |
| [NNTile](https://arxiv.org/abs/2504.13236v1) | 2025-04-21 | tile 级任务图与驻留决策扩单节点训练容量，2+2+2=6 | 标准完成 | 仅报告 |
| [UQ 长度偏差反证](https://arxiv.org/abs/2504.13677v1) | 2025-04-21 | 不确定性分数与正确性误标共同受长度影响，3+2+2=7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 实稿](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#常见失败方式与替代方案)一段，独立 POST 通过 |
| [PODS](https://arxiv.org/abs/2504.13818v1) | 2025-04-21 | rollout 池与更新预算分开，以奖励方差选组，2+2+2=6 | 标准完成 | 仅报告 |
| [RLVR pass@k 反证](https://arxiv.org/abs/2504.13837v1) | 2025-04-21 | 指定 Instruct 起点与 RLVR 版在低、高次覆盖上排序反转，3+2+2=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 的覆盖与重复可靠性小节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-passk-到-passk能力覆盖与重复可靠性不是同一问题) 已有有限覆盖和配对曲线交叉判据 |
| [Values in the Wild](https://www.anthropic.com/research/values-wild) | 2025-04-21 | 对自然部署的主观对话抽取和聚类可观察规范判断，2+2+2=6 | 标准完成 | 仅报告：局部样本分类与统计，不替代既有部署审查 |
| [Cost-of-Pass](https://arxiv.org/abs/2504.13359v1) | 2025-04-21 | 按题先算首次命中的费用再取策略前沿，2+2+2=6 | 标准完成 | 仅报告：历史价目下的离线下界，不是线上策略 |
| [ThoughtTerminator](https://arxiv.org/abs/2504.13367v1) | 2025-04-21 | 难度预算加中途通知与硬终止，对照质量反退，2+1+2=5 | 标准完成 | 仅报告：Ch56 现有预算与终答约束，保局部对照 |
| [SURE](https://arxiv.org/abs/2504.13465v1) | 2025-04-21 | 将缺模态 latent 的误差估计传到最终分类，2+1+2=5 | 标准完成 | 仅报告：小任务的相关性与缺模态条件，不证明通用校准 |
| [ICL 指令遵循 v3](https://arxiv.org/abs/2405.19874v3) | 2025-04-21 | 重要修订：新增多轮 prompt 和 instruct 对照，不重复评分 | 深入完成 | 仅报告：base／instruct 与定位的对照条件，不建立通用替代 |
| [ShadowKV v2](https://arxiv.org/abs/2410.21465v2) | 2025-04-21 | 重要修订：生成 token K 复用 prefill 基，不重复评分 | 深入完成 | 仅报告：新增量的局部边界，Ch45 已讲低秩近似与回退 |
| [SkyReels-V2 v2](https://arxiv.org/abs/2504.13074v2) | 2025-04-21 | 重要修订：结构化数据的标注模型身份纠正，不重复评分 | 深入完成 | 仅报告：工件归因修订，不是消融或新的生成规律 |
| [CoT-RAG](https://arxiv.org/html/2504.13534v1) | 2025-04-21 | 按决策节点取局部证据与案例给推理链，2+1+2=5 | 标准完成 | 仅报告：专家树和受测生成器的组合 |
| [RAG Without the Lag](https://arxiv.org/html/2504.13587v1) | 2025-04-21 | 预建索引参数网格，保留中间态以局部重跑，2+2+2=6 | 标准完成 | 仅报告：有界开发期索引摊销 |
| [UDP](https://arxiv.org/html/2504.13643v1) | 2025-04-21 | 从模拟对话分别估计用户状态与回复来辅助规划，2+1+2=5 | 标准完成 | 仅报告：模拟任务，不外推真实人群或临床效果 |
| [Comparative Trap v4](https://arxiv.org/html/2406.12319v4) | 2025-04-21 | 重要修订：新增常规人群与特设评判对照，不重复评分 | 深入完成 | 仅报告：比较协议受任务人口约束 |
| [Judging Bias v2](https://arxiv.org/html/2504.09946v2) | 2025-04-21 | 重要修订：新增提示、自省和示例的去偏反侧，不重复评分 | 深入完成 | 仅报告：跨任务排序变化，不发布去偏配方 |

## 4. 证据与知识整合

[分批原件、读深、对照与边界](../_sources/daily-20250422/EVIDENCE.md)。以下是作者判断，非独立回执。

### [DIDS](https://arxiv.org/abs/2504.13227v1)

100k 选集、九任务平均 62.3，对 Doge 高 2.1 个点；另一个 1B token 预算下，H800 成本 DGA 为 103.2、DIDS 为 105.2 GPU·h。比较支持同设定下的选择收益，不是全规模数据清洗成本证明。

### [NNTile](https://arxiv.org/abs/2504.13236v1)

单节点 TF32 四 A100 的四层实验可运行容量由 FSDP 的 6.7B 到 25.5B；八 A100 的八层由 10.6B 到 49.9B，但更大的配置有性能反退。可运行容量不是同模型吞吐；没有跨节点结论。

### [UQ 长度偏差反证](https://arxiv.org/abs/2504.13677v1)

同批回答和不确定性读数下只换正确性函数，AUROC 数值和相对排序均可能变。分数和误标都可能依赖输出长度：纯长度基线在部分词面或嵌入判分下有竞争力，在所测模型判分下却落后。人审只作独立参照，不证明换评委或长度归一即可消偏。[Ch66 实稿](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L7753)只补这条双侧混淆，[独立 POST 已通过](../_sources/daily-20250422/INDEPENDENT.md#ch66-单段实际写后复核)。

### [PODS](https://arxiv.org/abs/2504.13818v1)

GSM8K/A6000 的对照生成／更新为 16/16，本法为 32/16，图按训练时间。没有 32/16 同池随机对照，不能把收益唯一归因于最大方差选择，也没有省掉额外 rollout。

### [RLVR pass@k 反证](https://arxiv.org/abs/2504.13837v1)

[v1 §3.2](https://arxiv.org/html/2504.13837v1#S3.SS2) 的 LiveCodeBench v5 对照从 Qwen2.5-7B-Instruct-1M 到 CodeR1-Zero-Qwen2.5-7B，不是从未指令微调的基座出发。固定 T=0.6、top-p=0.95、最多 16,384 tokens，pass@1 从 23.8% 到 28.1%，pass@128 约从 50% 到 42.8%。这是有限次 verifier 覆盖，不是在线能选对；论文也没有按 Ch66 的同时置信程序证明整段曲线反转或无限支持变小。已有覆盖，不改书。

### [Values in the Wild](https://www.anthropic.com/research/values-wild)

官方目录 `publishedOn=2025-04-21T11:50:00.000Z`，即北京 04-21 19:50。[近窗预印回放](https://web.archive.org/web/20250421162648id_/https://assets.anthropic.com/m/18d20cca3cde3503/original/Values-in-the-Wild-Paper.pdf) 在北京 04-22 00:26:48 抓取，不以捕获时刻定发表日，也不以现行 COLM 版补证。预印从约 700k 条匿名对话筛得 308,210 条主观对话，并以模型抽取可见规范判断。对用户只取显式表述，对助手允许推断隐式判断，不能横比人口发生率。App. A.4 对同 90 条的人审分别报告纳入二分类 97.8% ± 3.6% 和四级主观程度的精确档位 94.4% ± 5.0%；另 80 条核特征，六人分摊编码，未做标注者间一致性检验。只支持聚合观察，不支持内在价值、干预因果或尾部安全。

### [Cost-of-Pass](https://arxiv.org/abs/2504.13359v1)

有可靠正确性判定且独立重复时，每题首次命中的期望 API 费用是单次期望价除以成功概率。每题事后取最便宜策略再平均是离线费用下界，不能直接部署。按原模型组合的前沿，自修正给 GPQA Diamond 24.9% 的费用改善，3／4 次投票未降低所测前沿；不等于准确率不可能升。

### [ThoughtTerminator](https://arxiv.org/abs/2504.13367v1)

按预测难度分配生成步数，中途注入剩余预算，到限强制输出指定格式。QwQ-32B 在 Table 2 的综合准确率 0.94→0.80；R1-1.5B 的中途通知在所测非算术任务与无通知截断接近。没有把格式验证当正确性，也不以省 token 推出墙钟加速。

### [SURE](https://arxiv.org/abs/2504.13465v1)

补全缺模态 latent，同时把重建不确定性接到输出分类。UTD-MHAD 的输出不确定性与误差相关性，在只可读视频时 0.226，在只可读加速度时 0.530。相关性不等于概率校准；训练和推理开销也未转成生产等效收益。

### [ICL 指令遵循 v3](https://arxiv.org/abs/2405.19874v3)

新增的 MT-Bench 二轮对照中，Llama-3.1-8B 的原 Urial 为 5.31，加三个双轮示例为 6.43，再显式分隔示例为 6.71。示例中的第二轮是 GPT-4o 合成，示例数量和格式会改变结果，六条不总优于三条；Mistral-Instruct 在附录里空 prompt 反而优于 Urial。不能据此给 ICL 替代权重对齐。

### [ShadowKV v2](https://arxiv.org/abs/2410.21465v2)

§7.1 新增把 decode 新生成 token 的 K 投到 prefill 已得到的低秩基。RULER 128K 中 Llama-3-8B-1M 的 Full、ShadowKV、ShadowKV+ 聚合为 86.68、86.88、86.23；并非无损，也没有将这项修改单独测成线上延迟收益。

### [SkyReels-V2 v2](https://arxiv.org/abs/2504.13074v2)

Monday 早档已见此 replacement，v3 尚未提交。v2 §3.2.2 把结构化 caption 标注数据的来源由 Qwen2.5-VL-32B 改记为 72B-Instruct；微调的专用 captioner 学生仍是 7B。修订澄清数据归因，不证明换 teacher 的独立效果。

### [CoT-RAG](https://arxiv.org/html/2504.13534v1)

实体子问题和案例先建入决策结构，再从用户描述抽出每个节点需要的输入。伪程序由 LLM 读取，不是解释器验证。ERNIE-Speed-128K 的九任务聚合 77.3→89.1 是整套对照；另一实验的专家检查、案例和节点分解均影响质量，不能把差额给单一模块。

### [RAG Without the Lag](https://arxiv.org/html/2504.13587v1)

把常试的切分与检索组合预建成索引，保留中间态，让网格内改参可局部重跑。初始索引可能超过一小时；12 名工程师同一开发练习中的 71.3% 指会触发重索引的参数改动比例，不是生产延迟或总体省时。

### [UDP](https://arxiv.org/html/2504.13643v1)

在模拟对话中分开估计用户状态和反馈再规划。ESConv 对 TRIP，SR 0.808→0.832，平均轮数 6.835→7.585，人工比较的建议维度也有反侧。用户和评委主要由 LLM 扮演，不授真实人格、现实说服或临床效果。

### [Comparative Trap v4](https://arxiv.org/html/2406.12319v4)

新增 RewardBench-Chat 358 对，GPT-4o-mini 的 pointwise 91.90、pairwise 96.09；不同的 LLMBar 特设任务中，PRePair 与自生规则组合可改善 pairwise 对照。两类人口和机制不能合并成通用评委排序。

### [Judging Bias v2](https://arxiv.org/html/2504.09946v2)

新增干预在 Truthy-DPO 上 ICL 对从众偏差的加扰基线平均 +27 个百分点；化学组仅 +4 个百分点，GPT-4o 反退 13 个百分点。不用受限干预推定开放任务能去偏。

## 5. 缺口与下一步

- 无已知可执行待办。
- **本窗终态保留项：** Google Research Pubs、Meta FAIR、Z.ai、ERNIE、MiniMax 缺本窗可定日历史目录或具名首发原件；各自仅在[来源记录](../_sources/daily-20250422/SOURCES.md)所列原件出现时重开。混元保持用户暂停，解除后才恢复。这些保留项不作为正面证据或 Books 依据，不支持无遗漏断言。

## 6. 复核

复核者：主会话（非本日报与拟文作者）

结论：通过

[独立分项回执](../_sources/daily-20250422/INDEPENDENT.md)覆盖全部 17 项、具名重要差分与排除、分层抽检以及机构来源的查询和停止边界。复核纠正了 Values 的二分类和四级一致性口径，区分 Google Pubs 的真实卡片与筛选占位；不增加候选，也不改已有归属。UQ [实际写后通过](../_sources/daily-20250422/INDEPENDENT.md#ch66-单段实际写后复核)，仅一段；RLVR 已由 Ch66 覆盖。V3 校验和 `git diff --check HEAD` 通过；机器校验只确认格式和一致性。
