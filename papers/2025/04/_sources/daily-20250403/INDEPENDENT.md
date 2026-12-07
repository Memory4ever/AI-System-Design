# 2025-04-03 日报：独立准入复核

## 六项扩展的证据及 Books 复核

非报告作者独立重取 [04-02 原始 CS 榜](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new)，实际页头为 Wednesday, 2 April 2025。本批三个 New #259/#265/#267 的精确 v1 与链接相符，对应 [SCARLet](https://api.datacite.org/dois/10.48550/arXiv.2504.00573)、[Open-Qwen2VL](https://api.datacite.org/dois/10.48550/arXiv.2504.00595)、[CFP](https://api.datacite.org/dois/10.48550/arXiv.2504.00598) 的 `arxiv.content/findable` DOI 上界依次为 04-02 02:15:11Z、02:15:42Z、02:15:46Z。另三项为本榜 Replacement #623/#706/#707，精确 v2 与原稿逐项比差，提交在前窗而公告在本窗；不因题目或期刊名再算首发。本批认可六项 `仅报告`，不追认未列余项。

- **WebDreamer v2，深入：** [v1 §4](https://arxiv.org/html/2411.06559v1#S4) 已以 LLM 想象结果并评分；[v2 §§3.3、4.1–4.2、5.2、App. C–D](https://arxiv.org/html/2411.06559v2#S3.SS3) 增量是用实取浏览器前后观测、教师描述变化，训练从 Qwen2-VL-7B 初始化的 next-state 预测器。约 316 万训练行以点击为主，内部 checkpoint 选取不是真实任务结果。Table 1 的 35/31/37 属同 Online-Mind2Web 随机 100 题及作者自动评价，三个对照使用不同世界模型；真实网页树搜索列为空，效率表仅 VWA 沙箱。保持 [Ch79 预测仅选路、真实外部回执另取](../../../../../books/part-07-agent/79-planning.md) 现有责任，不移植通用成本或执行保证。
- **FoX v2，深入：** [v1 Fig. 3](https://arxiv.org/html/2503.02130v1#S4.F3) 图注阈值为 0.5，[v2 Fig. 3 与 App. F.10](https://arxiv.org/html/2503.02130v2#S4.F3) 明示 0.1。相邻 §4.2 中两层 head 的局部/较远读法仍不变；复核的是阈值说明，不从像素反推真实权重或运行时 mask。Ch14 的真实可见集合与显示/统计代理并不互代，本次不从绘图订正推出新算子或速度。
- **RDP v2，深入：** [v1](https://arxiv.org/html/2503.02881v1#S5.SS2)／[v2 §V-B Table II](https://arxiv.org/html/2503.02881v2#S5.SS2) 同剥皮表中的 raw 行 All 从 0.03 改 0.41，低维 0.39、视觉 0.44 未变。新版改为成绩接近这一观察，不能沿用“高维明显恶化”的旧归因；另述纹理现象未被这里的反事实独立识别。快慢回路早已存在，不是本次修订；[Ch26 仍分接触反馈、轨迹和控制](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，不由这一行认证安全或 sensor 泛化。
- **SCARLet v1，标准：** [§3.3–3.5 Eq. 4–5、§5.2–5.3 Table 3](https://arxiv.org/html/2504.00573v1#S3.SS4) 确实随机保留 passages，固定生成器对真值 token logits 求和，再以 ridge 系数造正负例；并非显式估每对 passage 交互项，换生成器、任务或集合要重新验证。Contriever 的 HotpotQA `33.3→41.3` 是 GTI nDCG@1，不是答对率。已有 [Ch76 检索与下游效用分责](../../../../../books/part-07-agent/76-rag.md)，局部效用训练配方留日报，未用此表确认端到端召回或费用。
- **Open-Qwen2VL v1，标准：** [§2.2–2.4、§4 Tables 5–6](https://arxiv.org/html/2504.00595v1#S2.SS2) 报告渐增视觉分辨率、视觉与文本共享约 4K packing、8×A100 40GB、442 GPU 小时与约 5B packed tokens。8-shot 对零示例是在相同已 packing 模型上比较；视觉 encoder 解冻均分 56.0→56.3，MMMU 38.0→36.1。现 Ch23 已明确分辨率、混采、packing、视觉/语言更新范围共定，有价值的预算实例并非跨工作负载设计纠错；不把外部团队作者稿当 Qwen 官发。
- **CFP v1，深入：** [§3.1–3.3、§4.4 Eq. 8–9、§5.4–5.5](https://arxiv.org/html/2504.00598v1#S3) 无通信依赖传播只用于生成每块候选，成本函数仍含段内外通信；BERT/GPT/LLAMA 家族实例须编译 profile 180 个程序，段内 162 与段间 18，MoE 候选略多。A100 PCIe/TF32、V100 NVLink/FP16 同时变化，不能隔离互连收益；最大显存阈值内优化也不能恢复先前剪掉的更省显存候选。[Ch37](../../../../../books/part-04-training-system/37-tensor-parallel.md) 已要求相邻消费者、collective 和真实代价分验，原型局部搜索不批准全局最优或固定收益。

本节验收本批六个候选，不扩大 §2 来源结论或签整日通过；没有额外 Books 写入。

复核者：非作者 Codex。只签北京时间 2025-04-02 的首批六项、两项排除代表、一个跨日去重和 PaperBench 具名发布的准入，不签证据审阅、Books、整日或其余修订。

## 原榜与六项候选

独立重新取[存档原响应](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new)，检查页头 Wednesday, 2 April 2025、New 466／Cross 46／Replacement 314，并在 New 中逐 ID 匹配六条。公告批次日期与报告窗相同；不拿翌日 UTC 的存档时钟或各自的提交时刻作公告。只核表内精确 v1 的完整题摘。

| 榜位 / 原件 | 准入结果与必要核验 |
| --- | --- |
| #69 [Boundless BPE](https://arxiv.org/abs/2504.00178v1) | 2+2+2=6 通过：完整 pretokens 可选择性跨边界合并，改变固定词表预算下的覆盖；约 20% bytes/token 不能证明跨语制或最终语言模型质量。 |
| #228 [ShortV](https://arxiv.org/abs/2504.00502v1) | 2+2+2=6 通过：量测移除不同模态层变换引起的输出偏差，再冻结选定视觉层更新；冻结不等删除视觉输入或不产生后续可读状态，正式核机制与端到端。 |
| #403 [GenPRM](https://arxiv.org/abs/2504.00891v1) | 2+2+2=6 通过：可生成的逐步评价与相对进展制标共同改变可投入的校验预算；分别核过程标签、数字/代码检查条件及真实采样代价，不采摘要模型排位。 |
| #417 [Multi-Token Attention](https://arxiv.org/abs/2504.00927v1) | 3+2+2=7 通过：邻位 Q/K/head 影响权重的计算方式，不是调整单 token 的投影维数；必要核 causal mask、依赖状态与执行费。 |
| #440 [SentenceKV](https://arxiv.org/abs/2504.00970v1) | 3+2+2=7 通过：语义代表向量和 CPU 真实 KV 分存，按句组取回真实 KV；首 token、传输和加载失败必须分开核，不从摘要宣称真实会话无损。 |
| #454 [When To Solve, When To Verify](https://arxiv.org/abs/2504.01005v1) | 3+2+2=7 通过：按同推理预算比较多解和多次生成验证，确问在哪里追加计算；必须核预算计数、交叉点和失败人口，不能用候选计数代 FLOPs 或 SLO。 |

## 排除与归属

- #1 [HistogramTools](https://arxiv.org/abs/2504.00001v1)完整题摘为 R 的箱操作、误差和 MapReduce 序列化；没有 AI 系统层的新机制，维持范围外。
- #29 [Distill-C](https://arxiv.org/abs/2504.00048v1)已经考虑 NL2SQL 的领域定制，但题摘以教师制备数据、微调较小模型换领域执行表现，没有改变现有蒸馏分工或给具体设计反证。维持贡献排除，不因任务名排。
- #229 [RoR-Bench v1](https://arxiv.org/abs/2504.00509v1)本窗 arXiv 公告与 [Seed 官方 04-01 作者卡](https://seed.bytedance.com/en/public_papers/recitation-over-reasoning-how-cutting-edge-language-models-can-fail-on-elementary-school-level-reasoning-problems)同标题、作者、题摘的扰动题和评测口径，官方卡已经给核心贡献。本窗不重复首发，仅定点看两份公开载体，既有日期不移动。
- [PaperBench 官方发布](https://openai.com/index/paperbench/)标 04-02，公开 [RSS](https://openai.com/news/rss.xml)原值 2025-04-02T10:15Z（北京时间 18:15），同日的政策说明与非营利委员会不作技术候选。PaperBench **2+2+2=6** 可入：真实执行复现与分解后的 grader 合同，改变靠答案或文本声明验收研究 Agent 的方式。作者可正式核论文/发布是否同一事件、20 篇中的多层 rubric、judge 人口和人类对照；树的评分非自动确认科学复现真值，不据 21% 宣称任意研究代理通用能力。

本回执不适用于其余主题/Replacement、其他来源或整日。

## 首批七项证据与 Books 独立复核

复核者：协调 Codex（本日日报作者之外）。范围是当窗 §3–4 首批七项的证据和 Books 判断，不签其余修订、来源覆盖或整日；工作树原稿与精确 v1 按必要证据交叉核，未运行实现或重做实验。

| 材料 | 回读和处置 |
| --- | --- |
| Boundless BPE | **通过，已有覆盖。** [v1 §§3.1–3.2、Fig. 9](https://arxiv.org/html/2504.00178v1#S3)训练在常规 merge 与超词 merge 间竞争，分词在有效的常规 merge、超词 merge 和 deletion 中按已定规则顺序执行。跨边界条件是相邻两段先各成一 token；MiniPile 1 GB 训练、5 GB 留出比较 bytes/token，不能拿压缩读数给 LM 质量签字。[Ch11 现文](../../../../../books/part-02-model/11-tokenizer.md#pre-tokenizer-boundary-会形成-bpe-无法补救的硬下界)已有不同的可选超词训练分支，不能把其实现细节回填早版。 |
| ShortV | **通过，已有覆盖。** [v1 Fig. 4、Tables 4–5](https://arxiv.org/html/2504.00502v1#S3)支持视觉位置跳过 Q/O、FFN，仍供文本位置作为 K/V；校准选择变换的层，不保证迁移到其他模型。MMMU 的两条 13B 配置是单 A100 首 token（1.39x、1.52x），GQA 指标反退出自 7B LLaVA-1.5 的不同表，不拼质量和加速。实际 Ch17 OrthoRank 段也要求区分不更新和不写 K/V，不需要为一种模态重复。 |
| GenPRM | **通过，仅报告。** [v1 式 10、Tables 4–5](https://arxiv.org/html/2504.00891v1#S4.SS5)比的是给定 rollouts 的前后成功率估计，1.0 阈值在对应 ProcessBench 平均点退于 0.8；同训练、CoT+Code 路径只改变是否加入执行时 Maj@8 79.9→80.5。实验支持受限验证标签，不授逐步真值、总任务效果或省算；代码运行与多票均计。[Ch31 相对判断](../../../../../books/part-04-training-system/31-rlhf.md#reward-model-怎样学习相对判断)涵盖独立结果和相对监督。作者简表如需列阈值表号，用原文 Table 4，而非 Table 3。 |
| Multi-Token Attention | **主体通过，§3 机制短句需修，窄 PRE 通过。** [v1 式 4–6](https://arxiv.org/html/2504.00927v1#S3.SS1)混的是 QK 分数面上的邻边，不是 Q/K 投影本身；严格以输出 query 的时刻控制可见性，卷积在 query 轴只读当前/过去。默认式 5 在源以 0、目标以负无穷，较精确式 4 更保守；式 6 的 post-softmax 变体也有输出屏蔽但不自动重新归一。880M/105B、2 pretrain runs 的 PPL 11.25→11.09；附 F Table 10 是 32 H200 未优化实现的 59.1 GB/11.5k TPS vs 17.5 GB/54.3k TPS，不能外推服务。 |
| SentenceKV | **通过，已有覆盖。** [v1 Fig. 2、§4.1–4.2 及附录表](https://arxiv.org/html/2504.00970v1#S4)支撑先筛 Top floor(rτ) 才移走其真实 K/V、GPU 索引后重选而不能找回预筛丢弃项。正文有句尾再取平均和图/后文逐步取平均的差别，不代作者断言代码；8B 的 token 预算 1024 条件下比 SnapKV 的短 decode 路径不更快，附录设备、上下文和占用不等完整 SLO 或计入 CPU 的总量。实际 Ch45 已分索引、读入和失去的记录，不再添加同一接口。 |
| When To Solve, When To Verify | **通过，已有覆盖。** [v1 §4–5](https://arxiv.org/html/2504.01005v1#S4)的 MATH 128 道、GPQA 64 道及 AIME24 是不同 population，GenRM-FT 的长度上限示例 1024:2048 不是测得的算力比；低预算 SC 较强、较高才出现验证收益，虚线是外推，不将倍率、交叉点或拟合用于生产扩缩容。实读 [Ch20 全预算](../../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算)，已有多样本与验证总成本的比较条件。 |
| PaperBench | **通过，仅报告。** [04-02 官发](https://openai.com/index/paperbench/)与[论文 v1 Table 1、Tables 3–5 与 Fig. 3](https://arxiv.org/html/2504.01848v1)是同材料家族，官发/论文公告不是相同时间证据。Code Development 可见源码，Execution 加重跑日志，Result Match 另看运行产物而不由文字完成代签。21.0% 是特定 scaffold 的 rubric 均分，并非完全复现率；换 scaffold Claude 下降与 o1 上升同时存在，12 小时模型大盘和人类三篇／48 小时对照不互换。JudgeEval 的 5 篇、跨篇宏平均、实际费用与不同偏差不授通用 judge。实际 Ch66 的 [从答案评分到可执行证据](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从答案评分到可执行证据)已有实际运行与证据权限。 |

**只授权 MTA 的 Ch14 窄段写前通过。** 回读 [Ch14 现段](../../../../../books/part-02-model/14-self-attention.md#已算出的分数也可以经训练改写)的 codebook 改值与后接 routing representation；只在此加入相邻分数依赖，写清 query 轴只消费当前和过去，先阻断不合法源、再屏蔽目标，归一前后非同算子。用两段以内的局部及训练反侧，不说历史 Query 缓存一定是唯一实现、不发产品延迟结论。允许 Mencius 在这个唯一位置写正文；其它现有差异、已有章节路径和其他日期不动。写后由非作者核实际正文与前后，不以本 PRE 代 POST。

## Ch14 实际写后复核：通过

协调 Codex（非写稿人）实读 [Ch14 实稿](../../../../../books/part-02-model/14-self-attention.md#已算出的分数也可以经训练改写)的新增段及两侧，核对了工作树实际差异和 [v1 §§3.1–3.3、4.2，式 4–6 及附 F Table 10](https://arxiv.org/html/2504.00927v1#S3.SS1)。前文仍只说明 codebook 重构的本来用途，后接 routing/cache representation 的既有段不动。新增一段清楚区分在 QK 分数上卷积与重投影，当前/历史 query 的读边界、式 4 按目标行可见性、式 5 对源/目标的两次遮罩，以及式 6 的 post-softmax 混合不自动归一。保留状态或重算、kernel、训练的显存/吞吐反侧和普通因果 Attention 回退，未发推理保证，且未给其它差异签字。

另回读日报 §3 的机制短句已改为「QK 分数矩阵上卷积」，作者证据表也已将 GenPRM 阈值指回 Table 4；首批订正通过。不替代更多候选、来源或整日终验。

## ROUND3 独立回读：三项 New、三条具名官方线索

复核者：Feynman（本日日报非作者）。窗口为北京时间 2025-04-02。独立重取 [当期 arXiv CS 原始快照](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new)，解压 2,457,278 bytes，SHA-256 `6d8e1676d2e83473e7ea4ffa30dd8dec9e8d26e1f4593c1d1ee6614cad4ddc32`；实际页头 Wednesday, 2 April 2025、826 个榜位。只用 New 中下列 DOM ID 和同一论文的精确 v1 佐证当窗归属。UTC 翌日的抓取时钟、论文页提交日不是公开日。承接 [ROUND3](ROUND3.md) 的题名补检，不重跑已签 13 项、混元或 Catchup。

| 原始公告及版本 | 独立标准审阅 / Books 处置 |
| --- | --- |
| New #16 [GammaTune v1 §§4–6](https://arxiv.org/html/2504.00030v1#S4) | **5，标准证据通过，仅报告。** 式 (8) 是已接受数的限幅 EWMA；加号版用 draft 置信度缩短起草，不能自行接受 token。式 (7) 把全接受时的扩张写入 `gamma`，但 Algorithm 1 接着由未加 offset 的接受数更新平滑值，再以其向上取整覆盖 `gamma`。只把全接受扩张记为作者设计意图，不据伪代码保证该增量实际生效；未核代码。Table 2 为单 H100 80GB 的 SpecBench，INT8 Llama-3.1-70B target 的 GammaTune+ 1.06× 低于基础版 1.13×；± 是起始窗口之间的标准差，不是并发或跨硬件误差。短草稿、拒绝后补与 target 验证的费用和提交职责已由 Ch48 分述，不新增自适应步长配方。 |
| New #413 [On the Robustness of Agentic Function Calling v1 §§2–3/Table 2](https://arxiv.org/html/2504.00914v1#S3) | **6，标准通过，仅报告。** 同 200 条 BFCL 题有基线、薄工具集加同义改写、扩工具集加原问三个条件；没有两种扰动叠加。Llama3.1-70B 0.965→0.925 属第三条件，表右的错误构成只以该条件失败为分母。改写时可接受参数值的原集合不全会误拒；论文举出可核例子，但不能把所有参数不匹配归为评估器或报告误拒率。原评价止于 AST，未执行工具，重复评估、语义复核和真实效应验证另计。Ch66/78 已分结构、语义、授权与实际执行，不由这组 200 题另立机制。 |
| New #464 [Self-Routing RAG v1 §§3.3–3.4/Table 1](https://arxiv.org/html/2504.01018v1#S3.SS3) | **6，标准通过，仅报告。** 离线以真值答案似然排序内生口述／外检上下文；适配后重做标签库，线上用近邻标签分布与模型源分布共同决策，真值不在在线输入。Llama-2-7B-Chat 同一 SR-RAG 训练档从 Always RAG 切到自路由，平均准确率 0.634→0.648、外检 100%→64%，TriviaQA 0.669→0.664。§5.4／附录 B.2 是预建检索索引及路由库、batch=10 的分项时延核算，作者在该配置下测得局部收益；不是从 Table 1 次数推通用端到端时延，库制备、查询、口述生成与知识过期另计。Ch76 已分路由适用性和事实来源的证据权，保当作受限选择实验。 |

### 三条具名官方线索

- **DeepMind AGI 技术安全路线：当日官方报告事件，防御背景，不入候选。** [原官文](https://deepmind.google/blog/taking-a-responsible-path-to-agi/)标 April 2 并直链同题官方 PDF；[精确同族 v1 §§5.1、6.8](https://arxiv.org/html/2504.01849v1#S6.SS8)仅用来核所述防御论证。能力不足依赖能力证据，有能力而控制有效则需部署假设和控制证据；训练监督与在线控制也不互证。报告沿用论证分类，不是新的实现或通过上线门禁的实测；不据其批准特定模型、配置或开放环境安全，也不依据 arXiv 提交时间给官发定日。
- **DeepMind 网络安全评估官文：当日解读既有家族，不重复入候选。** [原官文](https://deepmind.google/blog/evaluating-potential-cybersecurity-threats-of-advanced-ai/)标 April 2，直链 [2503.11917](https://arxiv.org/abs/2503.11917v1)。[同 DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2503.11917)为 `arXiv`、`findable`、`registered=2025-03-18T03:32:39.000Z`，家族早已公开；版本史的 `v2 03-31` 是提交而不是本窗证据，04-02 原榜无该 ID。官文只是同一评估框架和同组早期观察的说明，未给独立的新控制或同口径模型对照。只保有限防御结论：观察人口、工具/权限和外部资源改变后不可外推，不能从所测结果发安全认证，不收录操作、目标或复现细节。
- **MiniMax Speech-02：产品线索不入候选，历史已知范围限所取切片。** [现行同址产品页](https://www.minimax.io/news/speech-02-series)明标 `2025.04.02`，披露 HD/Turbo 分档，但无架构或同条件质量/延迟对照。[04-03 历史原响应](https://web.archive.org/web/20250403151933id_/https://www.minimax.io/news/speech-02-series)本次实读 108,117 bytes，标题为「新闻动态 - MiniMax」，无正文标题，只核到 `Speech-02-hd` 命名链接指向同址。现行官标日可以原样记录，不等已锁定该日完整历史正文或精确首次技术披露。不能用独立的 [后续技术官文](https://www.minimax.io/news/minimax-speech-02)／[5 月报告](https://arxiv.org/abs/2505.07916v1)回填。不采营销数值或声音授权宣传。有同窗固定技术正文及实际机制差额才重开；News 可读卡与未恢复 Research 历史范围分开。

## 日级受限范围复核及同步条件

- **候选与 Books：通过。** 读回 [日报 §3/§4](../../03/README.md)各 16 项，原件链接逐项一致，候选归属均为北京 04-02。沿用本文件的首批 7 项、扩展 6 项和 MTA 实际 POST，不重做既签结论；追加上述 3 项后为 **1 整合、4 已有覆盖、11 仅报告**，无新增 Books PRE/POST。PaperBench 是 04-02 官网发布，以 v1 同族佐证，不把翌日 arXiv 公告移入。没有改动候选日期。
- **来源与排除范围：通过有界检查，不等全源无遗漏。** 日报 §2 列足 14 个日源；读回 [SOURCES 各入口及停点](SOURCES.md) 与 [主题路由](DISCOVERY.md)，三个批次停于原榜主题/具名及修订差分，不由 826 个榜位推逐项结论。复用已签范围外 HistogramTools、贡献门槛 Distill-C、同家族去重 RoR-Bench，以及三条实质修订判定。另抽实读 [Meta Tavus 04-02 官文](https://ai.meta.com/blog/tavus-real-feeling-ai-videos-llama/)是商业用例、缺可比的负载及延迟端点；[ECLeKTic 官文](https://research.google/blog/eclektic-a-novel-benchmark-for-evaluating-cross-lingual-knowledge-transfer-in-llms/)是 [既有 v1](https://arxiv.org/html/2502.21228v1) 的同类闭卷协议增一模型观察，保其与原表 41.6/41.3 的口径差、不当本窗新机制。三条 ROUND3 官线均已核。重解析原 OpenAI RSS 的目标日，仅得 PaperBench 18:15、非营利咨询 20:00、UK 政策咨询 15:00；重读 Anthropic 历史卡 `publishedOn` 的 03-27/28 与 04-03 两界，04-02 的字段是 `_updatedAt`；Seed 原页有 04-03 Multi-SWE-bench 与 04-01 RoR-Bench。其余接受作者所列实际切片与限制，不扩大为全站独立重读；未把未选榜项当普查。
- **真正外部保留：** Z.ai 同窗日级 Research 列表（所取重定向卷为 2026）及百度 ERNIE 同窗独立技术 Blog（可取卷为 06-30）均未恢复；只有夹窗原页或带日的具名原件会重开。MiniMax 所取 News 片段可算已查，Speech-02 当日技术正文和 Research 历史列表仍未恢复，明确隔离；既不以正面证据入表/入书，也不据 News 无遗漏。混元仅在用户解除暂停后重开，本次未访问。这几项不构成既签候选的证据缺口，不把空响应或产品页当技术目录通过。
- **仍可执行：协调同步并回读最终日报，不再扫榜。** 候选、证据、Books 与上述受限来源的实质范围可验收；现 [日报](../../03/README.md)仍写 ROUND3 待复核。协调确认不与原作者写入冲突后，更新 §1 的处置计数，§2 把 arXiv 改为「已检查」但保主题限域、Google 去掉具名待复核、MiniMax 保已查 News/未复原 Research 两层，§5 只留真实外部保留，§6 绑定已有回执和本次范围。GammaTune 的全接受扩张只写设计意图，不补实现；Self-Routing RAG 可补一句 batch=10 的有条件效率证据。同步后回读落盘状态与 V3 校验再落「完成」；本回执不是对尚未落盘版本的签署。当前 WIP 的 V3 机械校验已通过，不等最终日报已签。

## 整日独立终验：通过

复核者：Feynman（非 04-03 报告作者）。结论：通过。签的是当前[日报的 19 项实质内容与 15 个来源行](../../03/README.md)，窗口只为北京时间 2025-04-02。合并本文件原 16 项回执及 MTA Ch14 实际 POST；原先「尚待收口补检」由以下实际复核关闭，不重复签旧批或开放新 Books。

### 追加三个家族

- **ViT-Linearizer，New #20，exact v1，6 分，标准通过、仅报告。** 官方原榜与 [arXiv 的 DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2504.00037)互证入窗，后者 `findable`、登记为 04-02 02:02:44Z，仅作同窗可发现证据。独读 [§§3.2–3.3、Tables 4/6(c)](https://arxiv.org/html/2504.00037v1)：可见位置匹配的是分阶段 token 的成对余弦关系，不是硬对齐 teacher/student hidden 的每个维度；另用教师表征监督遮罩位置。把匹配扩至全位置时，ImageNet-1K top-1 84.3→83.4、ADE20K mIoU 51.3→49.0，不独立识别信息泄漏；448² 的 CLIP ViT-B/Adventurer-B 是 95/199 图每秒和 85.3/85.0%，并非同质量的端到端服务。Ch29 已有 hidden 对齐坐标与真实任务验收分责，不为视觉工作点开新段。
- **MergeVQ，New #450，exact v1，6 分，标准通过、仅报告。** 原榜与 [arXiv 的 DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2504.00999)同窗（`findable`，04-02 02:25:09Z）；[作者的 3 月接收消息](https://lupin1998.github.io/)不是已公开正文。独读 [§§3.1–3.3/4.1–4.2、Tables 4/5](https://arxiv.org/html/2504.00999v1)：语义码与空间恢复分开，raster MergeAR 用训练 mask 和位置缓存管理重复项，随机顺序路径用 source recovery。Table 4 的 G+R 256→144 时线性读出 48.6→51.0 同时 rFID 2.15→3.07，不能用任务分改善抵销重建反退；Table 5 同 G、`# Token` 同为 1024，LlamaGen 对 MergeAR 的 gFID 为 3.14 对 3.05，不是净时延或 KV 无损证据。Ch23 已分语义、生成和重建消费者的责任，保本例于日报。
- **MLPerf Inference v5.0 结果轮次，6 分，协议差额定点深入通过、仅报告。** 独取[结果页](https://mlcommons.org/2025/04/mlperf-inference-v5-0-results/)及 [LLM 方法页](https://mlcommons.org/2025/04/llm-inference-v5/)原 HTML：两页的 Open Graph 与 JSON-LD 时钟各自相符，分别是北京 04-02 23:00:00、22:58:06；[官方提交说明](https://docs.mlcommons.org/inference/index_gh/#mlperf-inference-v50-submission-deadline-february-28-2025)已有 02-28 截止，合并为一个正式结果发布事件，不给规则重定首日。同 OpenOrca/ROUGE 的 Llama 2 70B Server 标准档 P99 TTFT/TPOT 为 2000/200 ms，Interactive 另为 450/40 ms；405B 为 6000/175 ms，约 9400 输入/680 输出 tokens，以不同任务的 ROUGE-L/EM 及相对 FP16 的 99% Closed 门槛验收。[v5.0 tag 的 LoadGen](https://github.com/mlcommons/inference/blob/v5.0/loadgen/mlperf.conf)实查标准档及 405B，Interactive 取当轮方法原说明。未采用单厂商成绩，也不把 Offline 吞吐当 Server 达标率；Ch56 和 Ch66 已要求同质量与同负载验收，协议参数只留日报。

### 来源停点与最终处置

- **原榜和代表排除。** 独立从 [04-02 CS 原榜响应](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new)重解析：466/46/314 已显示全部 826 个榜位，页首与页尾相同，只有 `fewer` 是链接。从 [COVERAGE 交接](COVERAGE.md#交给非作者)逐项绑定七个榜位；没有逐条审阅 826 项。New #2 [端侧测量 §§4.1–4.2](https://arxiv.org/html/2504.00002v1#S4)在范围内，边缘不计传输、云含传输与不明队列，部署栈/模型变体同变且质量只人工察看，不能建立本文所需的同口径设计取舍。New #264 [LUT 题摘](https://arxiv.org/abs/2504.00592v1)实为受 fan-in 约束的小网络 FPGA 电路工作点；New #367 [无线 MoE 题摘](https://arxiv.org/abs/2504.00819v1)实为按客户端 SNR 选专家，不提供模型服务路由/容量可迁移证据；两条按范围排除。原有分层抽检、具名安全限制和家族去重继续有效。
- **两项 Replacement。** 自原 HTML 提取并比较标题、作者栏/脚注、段落、表行及图注，归一空白后核对差分。#756 多模态 MoE [v1](https://arxiv.org/html/2503.22517v1)→[v2](https://arxiv.org/html/2503.22517v2)的差异限作者/机构/联系与脚注，其余投影文本顺序及内容相同；#777 ALTP [v1](https://arxiv.org/html/2503.23959v1)→[v2](https://arxiv.org/html/2503.23959v2)所取文本完全一致。均无触发重要修订的证据；未比较图片像素或附件，不认证字节等同。
- **覆盖只签已实际到达的范围。** 汇总原 14 行有界来源与按需 MLCommons，不把结果榜、宽榜和搜索空结果当覆盖。另实读[百度 20-F 第 92 个 PDF 页](https://ir.baidu.com/static-files/f655f8c4-bfaa-41c5-872c-005087bce94f#page=92)：04-01 是 ERNIE Bot 全量免费起点，不是 04-02 技术公布，不补足历史技术目录。终态继续隔离：智谱当期 Research、百度 ERNIE 当期技术目录、MiniMax 当日技术正文及历史 Research 列表。MiniMax 可读 News 卡单独保留，不替代上述受阻范围。三家仅遇带日期的同窗原件或有效历史目录邻接时定点重开；混元未访问，仅在用户恢复授权后重开。任何保留都不作准入、Books 或无遗漏的依据。
- **整日结果可同步。** 实核日报 §3/§4 各 19 项、原件链接一一对应、19 个归属日均为 04-02，合计 **1 整合（MTA 实际 POST 通过）、4 已有覆盖、14 仅报告**，无待审、无待写、无余下 PRE/POST 或可执行来源队列；当前日报 V3 机械校验通过。协调回读并同步 §1/§2/§5/§6 的旧待审措辞及状态，明确 MiniMax 的分层受阻，不必重做候选或扩扫；本回执不代写日报，也不预签同步中若另行改动的证据内容。
