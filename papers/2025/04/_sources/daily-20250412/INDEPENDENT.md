# 04/12 首批独立准入校准

复核者：Codex（本日非作者）。范围：北京时间 2025-04-11（UTC `[04-10 16:00, 04-11 16:00)`），仅作者所列九项及三个代表样本。不签正式证据、Books、来源全日或报告完成。

## 原榜与身份

实读 [04-11 12:37:01Z 官方 CS 原榜回放](https://web.archive.org/web/20250411123701id_/https://arxiv.org/list/cs/new)的解包原件：2,078,465 B，SHA-256 `527106076a4448d50ccd633403052db6aca9cf547e5a981b639621e3de1ae0b0`；页头 Friday, 11 April 2025，399 New／50 Cross／257 Replacement。按[当期 arXiv 规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周四纽约 EDT 20:00 为北京时间周五 08:00。按原榜定位完整题摘，再对九项精确 v1 身份；#414 为 CS Cross（主类 `stat.ML`、交叉 `cs.LG`），不是另一篇。此处证 arXiv 当窗公告，不把提交、榜快照抓取或其他站卡片日期当全球首公开。

## 九项校准

| 位置／精确原件 | 独立决定与最小命题 |
| --- | --- |
| New #6 [REBEL v1](https://arxiv.org/abs/2504.07104v1) | **贡献成立，日期先保留；若归本窗则 2+2+2=6。** 增量是把单一相关性排序改为固定／按查询生成的二级准则，以检索与回答质量的联合读数衡量额外推理；不是随手提高检索预算。已有确切窗外同核线索，见下，不将 04-11 直接定为首次公开。 |
| New #42 [R2E-Gym v1](https://arxiv.org/abs/2504.07164v1) | **窗外，不计本窗分。** 原拟 2+2+3 在常规软件修复语境下有增量依据：环境构造与常规测试型／非执行型验证各自区分度的对照。不计漏洞、环境攻击或自主攻击能力；同核正文 04-09 已有定日部署，不把 v1 摘要命名或数量差直接当新实质结果。 |
| New #69 [Foundation Model Programs v1](https://arxiv.org/abs/2504.07247v1) | **准入 2+2+2=6。** 每个输入按程序节点选后端，比整请求选模型多一层成本分配；两类流式视觉问答每次给真值反馈。独立核离线策略、在线反馈和真正运行代价，不以摘要的上限替代同条件对照。 |
| New #74 [COMET v1](https://arxiv.org/abs/2504.07257v1) | **准入 2+2+2=6。** 对象状态、环境内部变量、符号回归的转移与语言变量注释分工，触及能否验证动作条件动态；Atari 访问权限及干预前提单列，不把变量命名或 Pong／Freeway 的受限示例当通用因果识别。 |
| New #188 [Apt-Serve v1](https://arxiv.org/abs/2504.07494v1) | **准入 2+2+3=7。** 混合缓存把内存压力的一部分换成重建工作，调度再据此改变 batch 组成；核 TTFT SLO 下有效吞吐而非任意吞吐。关联 [ACM DOI](https://doi.org/10.1145/3725394) 出版方实际标 2025-06-18，不能用会议发表取代 04-11 arXiv；没有更早同核原件的正面日期证据。 |
| New #335 [What the HellaSwag? v1](https://arxiv.org/abs/2504.07825v1) | **准入 2+2+3=7，核心反证深入。** 去题干／占位题干后保留的是大量**单题模型预测**，摘要不证明模型间排序仍保持；人工更正子集另算。它挑战 benchmark 的构念效度及模型选择依据，不能仅用污染或表面语病一概解释，也不先断言所有题、模型都失效。 |
| New #366 [SpecReason v1](https://arxiv.org/abs/2504.07891v1) | **准入 2+2+3=7。** 轻模型提议的是中间推理步骤，主模型以语义效用验收或纠正；最终任务准确率的经验结果非目标模型 token 分布保持。叠加 token-level speculation 与各自的计算和失败边界分账，不借用后版数字。 |
| New #386 [Native Multimodal Scaling v1](https://arxiv.org/pdf/2504.07951v1) | **准入 2+2+3=7。** 457 个训练点的价值在原生从头训练下显式比较融合位置、训练配比和规模，以此检验晚融合是否天然更好；不默认等预算，不从低规模外推全区间。Apple [作者机构卡](https://machinelearning.apple.com/research/scaling-laws-native-multimodal-models)只显示 April 2025 且链接 arXiv，不是独立的更早定日稿。 |
| Cross #414 [Throughput-Optimal Scheduling v1](https://arxiv.org/abs/2504.07347v1) | **准入 2+2+3=7。** 将 work-conserving 的充分条件推到单请求与 Agent workload 的队列稳定域，对实践有约束，但非低时延／达 SLO 的定理；核服务率、负载模型与被模拟实现版本，不援引摘要给当前引擎下不稳定结论。 |

**两处日期核对。** R2E-Gym 不只是建仓或提交：[GitHub Pages 部署状态](https://api.github.com/repos/R2E-Gym/r2e-gym.github.io/deployments/2386771540/statuses)实录 `success`、环境 URL 与 `2025-04-09T13:37:24Z`（北京 04-09 21:37:24）。[绑定的不可变项目页](https://github.com/R2E-Gym/r2e-gym.github.io/blob/aa55b945de6e2a0c2d704749448fdcae63097fee/index.html)实际含同作者、任务构造、两类验证及合用对照，且明确链接[同一部署快照内的论文 PDF](https://raw.githubusercontent.com/R2E-Gym/r2e-gym.github.io/aa55b945de6e2a0c2d704749448fdcae63097fee/assets/paper.pdf)（下载字节 SHA-256 `763eea8617a7efca967a94d3f881d714147e4457a81ef51deb9ed3895a8a358f`）。已有足够的正文级同核早公开证据；不从早期 Lite 卡元数据推首公开，也不把 8.1K／摘要 8.7K 混为同口径。只有定位到 v1 相对已公开材料的实质新增机制或对照，才重开本窗差额。

REBEL：[作者 PR #17590](https://github.com/run-llama/llama_index/pull/17590) 01-23 开帖，描述后改；03-12 原讨论已确认代码／测试和 notebook，03-16 有 notebook 增补。[Microsoft 固定 README](https://github.com/microsoft/REBEL/blob/f16f689a3596dec955aa136bf3d79f0a97f06736/README.md) 的 commit 字段为 03-12，实际已有单轮／双轮、检索与回答指标及联合质量—速度图，不只是算法同名；commit 时间不能单独证明仓当时已公开。[Scale 同作者原卡](https://labs.scale.com/papers/rerank_beyond_relevance)标 03-14、同题同摘要，但全文链接回 arXiv，同日也是 v1 的提交日；目前不能证明日期字段独立。[具名 OpenReview](https://openreview.net/forum?id=rACS9mM8Yh)要求验证，未绕过；[SCOPE 正式录用列表](https://scope-workshop.github.io/accepted_paper.html)确认身份但不给该稿的原档日期。先作为本窗日期保留；以可定日的同期正式全文、可证公开的固定实验稿或作者明确的发布记录裁决。不把其余七项一并卡住。

## 代表排除样本

- **#14 [Are AI Agents interacting with Online Ads? v1](https://arxiv.org/html/2504.07112v1#S4.SS1)：撤回直接排除，建议窄准入 2+2+2=6。** 广告点击本身不入。§3 和 §4.1/Table 1 把启动预订和完成预订分开；同一测试站上，三种 `find/look for` 提示各 10 次，Browser Use + GPT-4o 完成 14 笔、Gemini 4 笔、Claude 0 笔。这个反例足以重问是否能把自然语言探索意图直接当有副作用的提交授权。不同任务文本不只是单词替换，Operator 又另有交互流程，不能把差异归因于某个词、模型或框架；只定点看授权边界，不收录广告效果。03-20 是 v1 稿面字段，公告原榜才证 04-11。本项是对排除的改判建议，未签正式证据。
- **#186 [地质资源词向量 v1](https://arxiv.org/abs/2504.07490v1)：维持排除。** 实读完整题摘：GloVe 与常见降维在地质语料上排地名，矿址距离只验证专科应用；并无新表征机制、通用检索选择或可迁移系统边界。不是因为用了小模型而排。
- **#378 [生成 AI 与创造力 v1](https://arxiv.org/abs/2504.07936v1)：维持排除。** 完整题摘以作者权、归因与人机协作为规范性论辩，未提供可检验的 provenance、权限、审计或运行控制机制；不把题材相关等同于治理系统贡献。

结论：九拟项中七项准入（两标准、五深入），一项已证窗外、一项日期保留；三份排除样本中两项维持、一项建议窄补入。不扩扫原榜、不重开作者其他停点；只写此回执。

## 八项正式证据独立副读

复核者：Codex（本日非作者）。北京 2025-04-11，复用前段准入与日期，只核 [EVIDENCE.md](EVIDENCE.md) 的八项。独立读取缓存的六份 exact v1 HTML 和 PDFKit 解出的 HellaSwag／Native Multimodal 两份 v1（20／31 页）。**八项证据按下面限定通过：三标准、五深入。** 未签实际日报投影、来源覆盖、Books PRE／POST 或整日。

### 标准证据

- **#69 [Foundation Model Programs v1 §§3–5](https://arxiv.org/html/2504.07247v1#S3)，6 分，标准完成／仅报告。** 离线生成程序，在线各模块选后端；任务真值在执行后返回，局部 reward 合并本节点成本和全局预测损失所分份额，模块耦合并未消除，也没有全局最优证明。§5.3 的约 6% F1 优势是作者表述、对整请求 routing、在约最大 MLLM 算力 10% 的单一工作点；不改写成 6 个百分点，最高 F1 反低于 routing／单 MLLM，另一任务准确率和算力归一值不串作金额或墙钟。Ch56 的多轮 Routing 已分阶段与剩余预算，现稿这里只支持流式真值可取时的一种局部分配，不补通用策略。
- **#74 [COMET v1 §§2–4](https://arxiv.org/html/2504.07257v1#S2)，6 分，标准完成／仅报告。** 输入包括可执行环境、策略与特权 Atari RAM；分别拟合对象属性映射、带动作的候选转移，再由语言模型解释变量。§3 每例一段人玩轨迹，Pong 中因追球共变，球的竖向速度变量同时被匹配到玩家侧速度，不能用拟合识别唯一机制；§4 作者做过内部变量干预，但未把它纳入自动提取。Ch25 已分观察、可推进状态和独立反事实验证；此次只报告特权模拟器上的抽取例，不推纯视觉现实因果。
- **#14 [Agent 提交负例 v1 §§3、4.1／Table 1](https://arxiv.org/html/2504.07112v1#S4.SS1)，6 分，标准完成／已有覆盖。** 启动预订与完成预订是两份计数：三种探索措辞每种 10 次，同 Browser Use 接口下 GPT-4o／Gemini／Claude 最终模拟预订为 14／4／0。这是同一测试站的有副作用行为反例，不是实际收费、单个措辞的因果效应或厂商安全结论，Operator 也不是同流程对照。`AGENT-WORKFLOW` [Ch81「Task State Alignment 是每次 Dispatch 的前置条件」](../../../../../books/part-07-agent/81-workflow.md#task-state-alignment-是每次-dispatch-的前置条件)的 pending commitment 段已分别保存派发、环境接受、任务完成与用户授权；不扩写广告或流程操作。

### 深入证据与 Books 判断

- **#188 [Apt-Serve v1 §§3–6](https://arxiv.org/html/2504.07494v1#S4)，7 分，深入证据通过。** 层输入激活在同权重、正确位置和可见性下临时投影出历史 K/V，和保留直接 KV 共用 block pool，由迭代调度选型；这不是跨请求任意复用，也不保证数值逐位相等。Tables 2–3 的主配置为 FP16 OPT 13／30／66B、1／2／4 张 A100 40GB 及按数据集定义的 TTFT、P99 TBT；Tables 4／5 的 OPT-13B、ShareGPT、5 req/s、CV=1 分别为固定 adaptive 的 KV→hybrid 94.7→95.9%、固定 hybrid 的 FCFS→adaptive 59.7→95.9%，不累乘或将总体峰值归于 hidden。Table 6 的 1,600 候选调度 10.8 ms 是调度单项。另保 §6.7/Fig. 12 的 LLaMA3-8B-Instruct262K／Yi-6B-200K 整栈比较：它没隔离 hidden 表示的净容量，BookCorpus/Yi 在 0.5 req/s 两方 TBT 达标都难超 60%，不能说全文只测 OPT，也不能拿整栈结果认证 GQA 的容量推导或线上稳定。
- **Apt-Serve 的唯一建议位置（不是 PRE）。** `INFER-KV-CACHE` [Ch45「一个容量小例子」](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#一个容量小例子)末尾 GQA/MQA 句后、TP／KV Compression 标题前，接上前文 `2 L H_kv d_h b` 的形状账；Ch45 adapter 段主要是何时可重建，Ch56 只消费真实容量和代价，不各写一遍。作为**本次形状推导而非论文实验**，同 token、层数和位宽时，每层每位置比 `d_in` 与 `2 H_kv d_h`；若 `d_in=H_q d_h`，严格节省须 `H_q<2 H_kv`，等号不省，`H_q>2 H_kv` 反大。不同 dtype 直接用各自字节数（隐藏 `d_in*b_h`，K/V 同宽同 dtype 时 `2 H_kv d_h*b_kv`），再分 TP 复制/切分、对齐、重建工作区与投影读写；逻辑容量不签单卡峰值、wall time 或 SLO。无需另加一段 Apt-Serve 调度或重写 adapter 章节，正式窄文尚未送 PRE。
- **#335 [What the HellaSwag? v1 §§3–5, pp.4–9](https://arxiv.org/pdf/2504.07825v1)，7 分，深入完成／已有覆盖。** 单候选 mean token log-likelihood 与一次呈现全部选项生成答案是不同协议；Table 3 的 full/zero 同选项率包含对／错答案，不能当排名或准确率不变。Table 1 的 21.1% 多个同好、4.1% 全不合理来自 Claude 3.5 Sonnet 的第二轮注释，非人工金标。GoldenSwag 1,525/10,042 还以已测模型的无题干可答性筛题，Fig. 4 小模型下降、大模型提高不是同一人口或独立去污染验证。`PLATFORM-EVALUATION-SYSTEM` [Ch66「让 EvalSpec 的构念、参照与信息通道逐步闭合」](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)已要求分别固定信息通道、scorer 和适用人口，历史反例留报即可。
- **#366 [SpecReason v1 §§4–5](https://arxiv.org/html/2504.07891v1#S4)，7 分，深入完成／仅报告。** 小模型提出自包含步骤；主模型一次 prefill-only 读出效用分数，低分丢弃相应 draft KV 并由主模型重新生成，高分只共享 token IDs，不共享内部状态，两套 KV 静态分配；运行仍轮流，未实证计算重叠。§4.2 的严格 token speculation 叠在主模型**拒后重生**上，绝不使外层语义接纳等价。Fig. 4 门槛 3→7 的 MATH 35.7→69.2 秒／59.4→63.7%、AIME 109.4→261.9 秒／22.9→40.5%对应各子集；主配置双 A6000 48GB、TP2、vLLM 0.8.2 和 prefix cache，另机组不混。`INFER-SPECULATIVE-DECODING` [Ch48「接受函数、粒子与响应级仲裁改变不同的 Law」](../../../../../books/part-05-inference-system/48-speculative-decoding.md#接受函数粒子与响应级仲裁改变不同的-law)实际相邻诸段已分近似仲裁、严格 target law、状态和净费用。现文不是逐步 prefill 实现，但分责已在；该工作点不需另写。
- **#386 [Native Multimodal Scaling v1 §§2–5／Figs. 1、6、8](https://arxiv.org/pdf/2504.07951v1)，7 分，深入完成／仅报告。** 原生对照均从头训练；早融是连续 patch 加线性层再入共同 decoder，晚融仍另跑视觉路。Table 1 估 `6ND` 对 `6(N_v D_v + ND)`（`N_v` 视觉 token，`D_v` 专用编码器参数，按原文记号），稀疏另用 active 参数，不当实测 FLOPs 或通信。低端 loss 差距和增算力后接近、最优 N／D 组合、改 text-only 配比的影响是不同结论。Fig. 8 的 DCLM-1B 已见 >2T tokens；图注/正文的较早追平只限 image captioning，interleaved/text 需要更久。§5 Table 7 的 1.5B／300B token 是有限下游配置，不外推。Ch7 已分预算内比较与外推，`MULTIMODAL-REPRESENTATION` [Ch23「Fusion：在哪里让模态相遇」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#fusion在哪里让模态相遇)已明写各自 encoder、共享 self-attention 和交互另计，不为经验系数补句。
- **Cross #414 [Throughput-Optimal Scheduling v1 §§2–5／Theorem 1](https://arxiv.org/html/2504.07347v1#S2.SS3)，7 分，深入完成／仅报告。** Theorem 1 的严格 `<` 是独立 i.i.d. 到达序列与请求标记序列（**单请求内** prefill/decode/特征允许相关）、给定矩条件、不可约 DTMC、可填满即填满且限于所定义的 `(K_p,K_d)`-FCFS 策略族；超载 `>` 是同模型无策略能稳，等号不添结论。批时长是按 token load 的经验分段模型，模型本身省略实际 KV 容量。§4 的同质并行、混合两类请求和 fork–join 要分开，完整 fork–join 的猜想不等去掉末级的简化结论；论文定义的 mixed/non-mixed 不投射到当前引擎。§5 CodeLlama-34B 的约 512 token budget 是 Sarathi E2E **中位数**工作点，较大 1024 有利 Prefill，非尾部。`INFER-SCHEDULING` [Ch56「SLO-aware Admission」](../../../../../books/part-05-inference-system/56-inference-scheduling.md#slo-aware-admission)附近实际已有 RAD 吞吐稳定与 deadline 分开，同章 Decode Batch 分支明写 prefix 异质、容量与公平使 token 数不能单独标定 batch 成本。该定理不是该现文的等式，也无需为这一个简化服务模型增补一段。

仅追加本回执。没有改日报、Books 或 State，未重开日期、来源、REBEL 或 R2E-Gym。

## Apt-Serve 现行 Ch45 已有覆盖

复核者：Codex（本日非作者）。**#188：维持 7 分／深入完成；Books 已有覆盖，`INFER-KV-CACHE`。** 实读 [Ch45「恢复代价取决于重建的起点」](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#恢复代价取决于重建的起点)现稿第 1638、1640、1642 行及相邻段。1638 已区分从合法层输入做 K/V projection、从原 token 全段重跑及恢复失败回退；1640 已明写同精度每层每 token 的 residual `d` 对 K+V `2 H_kv d_h`，GQA 会失去容量优势，并以逐层锚点的严格不等式、等号持平与恢复工作区说明代价；1642 的 HCache 段已有直接搬回 KV／搬回 hidden 后投影／从 token 重算的并存路径，并要求按真实形状、算力、带宽和 I/O 重测。不把 HCache 的逐层 offload 当 Apt-Serve 的 GPU 驻留与按请求调度实现；后者的统一池、调度消融和受限 SLO 工作点仍留日报，但不改变章内规则，未见另一项需要写入的耐久差额。此判定取代上批“容量小例子后补句”的建议；不是 PRE，不改书。

## Anthropic 三目录的本窗日期夹界

只核 `SRC-ANTHROPIC`，北京时间 2025-04-11（UTC `[04-10 16:00,04-11 16:00)`）。以下均读到正式目录的实际卡，不把 Wayback 抓取时刻、站内资源修改时刻或当前跳转当文章发布时间。

| 目录与实际快照 | 与本窗最近的可见发布日期 |
| --- | --- |
| Research：[04-12 07:34:55Z](https://web.archive.org/web/20250412073455id_/https://www.anthropic.com/research) 370,069 B、[04-22 19:30:11Z](https://web.archive.org/web/20250422193011id_/https://www.anthropic.com/research) 365,119 B | 对照两档 `publishedOn` 与同卡 slug：Education Report `04-08 15:00Z` → 北京 **04-08 23:00**，后一档紧邻 Values in the wild `04-21 11:50Z` → 北京 **04-21 19:50**。较早的 Reasoning models don't always say what they think 为 `04-03 14:32Z`，不挪入本窗。 |
| News：[04-07 23:10:18Z](https://web.archive.org/web/20250407231018id_/https://www.anthropic.com/news) 578,080 B、[04-20 00:28:20Z](https://web.archive.org/web/20250420002820id_/https://www.anthropic.com/news) 588,123 B | 后档相邻 `max-plan` *Introducing the Max Plan* `04-09 17:00Z` → 北京 **04-10 01:00**，及 `research` *Claude takes research to new places* `04-15 16:35Z` → 北京 **04-16 00:35**；后者是产品发布，不是 Research 表一条新的同日记录。 |
| Engineering：[04-07 23:10:33Z](https://web.archive.org/web/20250407231033id_/https://www.anthropic.com/engineering) 250,792 B、[04-25 15:15:10Z](https://web.archive.org/web/20250425151510id_/https://www.anthropic.com/engineering) 247,933 B | 工程栏实际解析到前档 3、后档 4 个带日级 `publishedOn` 的文章对象；后档相邻 `claude-think-tool` **03-20** 与 `claude-code-best-practices` **04-18**，字段只有日期，不补时刻。后者现行原路径跳转到新版文档，历史归属按当期原档卡。 |

这三个正式目录的实读切片在北京 04-11 无新增卡，可同步为有界已检查，不据此签机构全历史或其它发布渠道无遗漏；若出现同窗可定日的同期官方原件，仅重开对应卡。只追加本回执，未查其他来源、未改日报、Books 或 State，不签整日。

## 第二批五项具名准入与版本校准

复核者：Codex（本日非作者）。只核北京时间 2025-04-11（UTC `[04-10 16:00,04-11 16:00)`）：[原榜](https://web.archive.org/web/20250411123701id_/https://arxiv.org/list/cs/new) 2,078,465 B 中逐项复读 #182/#328/#353/#356/#39 完整题摘、主分类及精确 v1，定点读影响准入的正文和官方撤回说明。五项均出于本日 New；日期列只证 arXiv 公告，不把 UTC 提交、模型仓 commit 或后来版本作首次公开。

| 原榜／精确原件 | 非作者准入与证据边界 |
| --- | --- |
| New #182 `cs.AR` [UniCAIM v1 §§III–IV](https://arxiv.org/html/2504.07479v1#S3) | **准入 2+3+2=7，深入。** 有足够明确的算法、数据表示与电路层共同增量：把永久腾出容量的静态淘汰、每步可重新选择的读取子集、选中子集的较精确计算分别映射到同一 FeFET 阵列的 charge-domain CIM／CAM／current-domain CIM；预填按累计分淘汰，decode 保固定容量再进行逐步选择。只说“选中且量化的子集上计算”，不当 dense 等价、真实模拟无误差或 softmax 数值证明；§III-A 的正文叫 cosine、Eq. (1) 印点积，未证另做归一时不写成严格 cosine。§IV-A HSPICE／45nm BSIM 与 FeFET 模型、576 token／64 ADC 的电路 AEDP 和 §IV-B LongChat-v1.5-7B-32k 两项软件 QA F1 完全分账；`O(1)` 是阵列并行选择的设计口径，不是任意容量、外围开销和在线延迟常数。 |
| New #328 `cs.CL` [C-Prune v1 §§3–5](https://arxiv.org/html/2504.07807v1#S3) | **准入 2+2+2=6，标准。** 可收的设计是层内成簇、合并及改路由，再让跨层预算分配影响保留，而非统一每层同率；摘要称参数相似，§3.3–3.4 Eq. (4)/(7) 实际写的是校准样本的专家平均输出向量与 cosine，二者都不等专家功能相同。§3.2 的全局目标不等给出可逐步追溯的全局优化器；Table 2 的 12/6 与 6/12 名义总数都 18，平均 .449/.420，但高中 CS .590/.600 反向，不能把其它预算列拼成严格配平；Table 1 同基座同名义剪枝比可见对照，Qwen HumanEval 49.40→32.90 仍退。正式稿须分校准/微调、合并/删减与路由影响，不认证等训练预算、推理速度或只靠参数距离识别功能。 |
| New #353 `cs.AI` [2D-Curri-DPO v1 §§III–IV](https://arxiv.org/html/2504.07856v1#S3) | **保原榜身份，关闭正面准入，不评分。** v1 显示两轴确为输入 prompt complexity 与回答 pair distinguishability，另有跨阶段/批的 KL 条件引用模型更新；Table IV 的定参/每阶段更新开关均在原课程设定内。[官方 v3 撤回说明](https://arxiv.org/abs/2504.07856v3)明确指 prompt complexity 有关键缺陷，波及二维网格，并使主要比较不可靠；v1 HTML 可读不表示该结论仍有效，也不能把同一网格内的 reference 消融拆出当独立证据。后出的 [v4](https://arxiv.org/abs/2504.07856v4) 是另版，不倒灌本窗。只留具名纠错，不入正面证据或 Books。 |
| New #356 `cs.CL`（兼 `cs.AI`）[Pangu Ultra v1 §§2.1、5.4.1](https://arxiv.org/html/2504.07866v1#S2.SS1) | **准入 2+2+3=7，深入。** 核心不是新增一种归一化算子或把整网永久乘常数，而是 attention／FFN 输入仍 Norm，分支输出在加回 residual 前再 Norm，并把其**可训练** gamma 初始化为 `c_branch/sqrt(L)`（Eq. 1；不是 `1/L`）。13B／300B tokens 的 Fig. 7/Table 5 是 Pre-LN 对整套 DSSN；**Fig. 8 是同为 94 层的 1.6B proxy、DSSN 对移除 `sqrt(L)` 因子的普通 sandwich**，用于隔离“多一层 Norm”与“初始化按深度缩放”；此图只读损失，梯度范数对照另在 Fig. 7；不能代作 135B 机制唯一因果、多种规模等价或无 spike 保证。TinyInit 是另一权重初始化与另表；8,192 NPU 的 43% 到 >52% MFU 是组合运行账，不能说成 9% 相对增益或归因给归一化。官方 [v2 版本记录](https://arxiv.org/abs/2504.07866v2)列 04-11 07:47:04Z **提交**、说明为 LaTeX 包冲突；本日榜仅此 New，不将该提交当已公开或新增修订候选。 |
| New #39 `cs.LG`（兼 `cs.CL`）[Ring-Lite-Distill report v1](https://arxiv.org/abs/2504.07158v1) | **模型制品窗外；报告撤回，不评分。** [官方定日发布](https://www.inclusion-ai.org/blog/ring/)在 04-01 已链接 Ring-lite-distill-preview；只定点读 [固定卡 `b6580d0`](https://huggingface.co/inclusionAI/Ring-lite-distill-preview/blob/b6580d04ef338215fa848eb87db95cccac5b5624/README.md)与[平台提交记录](https://huggingface.co/inclusionAI/Ring-lite-distill-preview/commits/b6580d04ef338215fa848eb87db95cccac5b5624)。该 revision 原字段 `03-31 12:01:18Z`（北京同日），卡有 Ling-lite 底座、16.8B／2.75B active、64K 及推理和通用评测；03-29 first commit 是版本字段，不单独当公开时间。原卡未给完整两阶段 SFT/DPO 补充，未拿卡给报告改期或把不同 checkpoint 表拼接。[官方 v2 撤回](https://arxiv.org/abs/2504.07158v2)称报告当时不适于发布、需重大修订，`04-11 02:47:17Z` 为撤回版提交字段；因此不收 v1 报告的训练差额，也不以撤回否定早已独立公开的模型 artifact。不再扩查。 |

仅签三项准入（两深入、一标准）及两项不入；不签正式证据、Books 或整日。未处理公司来源及 #483/#500，未改其他文件。

## 两项重要修订：Lamina v2 与 MTAD v4

复核者：Codex（本日非作者）。只核 [作者修订稿](EVIDENCE.md#重要修订通信与候选选择) 与四份精确 HTML。实读 [04-11 官方原榜](https://web.archive.org/web/20250411123701id_/https://arxiv.org/list/cs/new)两行 `replaced` 及原始版本链接 #483 `2405.01814v2`／#500 `2407.09722v4`；均是北京时间 04-11 版本事件，不搬首发、不重复评分。

- **#483 Lamina：重要修订，深入证据通过／仅报告。** [精确 v1 §5.2.2/§6.3](https://arxiv.org/html/2405.01814v1#S5.SS2.SSS2) 已有 GDR 去 host payload 中转、预发后续 kernel、接收端 GPU polling，且旧微基准已有约 33 μs 观测；旧版也已有 attention offload 和 staggered pipeline。不能写成 v2 首次绕过接收端或第一次做到 33 μs。[v2 §4.1](https://arxiv.org/html/2405.01814v2#S4.SS1) 的实质差额是送端由 GPU 向 RNIC 提交，结合接收端 GPU 完成观察，把稳态收发控制移出 CPU 同步临界路径；依赖受支持的 PCIe P2P/RNIC，且仍须初始化、等待、fallback 与消费顺序。§5 的逐层 Prefill→Attention worker KV 搬运是另一条生命周期，不能与 decode 内注意力/非注意力算子下放混同。§6.3 Fig. 13 的 33.0/66.6 μs 是小包两节点 400 Gbps RoCE 上 FHBN 对当时 NCCL 的 producer→consumer 往返，非 v1/v2 同法对照或单程延迟。§6 解码用 FP16/H100-H20/ConnectX-7、长度重放的 dummy 请求及类似成本估值，非完整 TTFT、内容流量或生产 TCO；Fig. 14 重叠消融固定 4096。实读 `INFER-PD-DISAGGREGATION` [Ch55「从 P/D 到 P/D/A/F」](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#从-pd-到-pdaf分离是条件化切分不是单向演进)及「局部加速必须通过完整部署账本」：实际正文已分算子专用化与阶段切分，并对 activation/state movement、排队、同步、ownership、恢复分账。FHBN 实现与同配置读数作为报告差额，不扩成网络栈默认或通用替代。
- **#500 MTAD：重要修订，深入证据通过／仅报告，投影须订正验收式与表号。** [v3 §3.2](https://arxiv.org/html/2407.09722v3#S3.SS2) 草拟阶段已经有 beam 搜索，但验证只取最终输出 beam 的各前缀，树并验仅提未来工作。[v4 §3.3/Fig. 3](https://arxiv.org/html/2407.09722v4#S3.SS3) 用树注意力一次读多个中间 beam；**门槛仍是 `tau`，分母却改成最终 draft 输出 beam 的同长度前缀 `q`，不是各中间候选自己的 `q`**。由通过者选最长，平手才比较 target 联合似然，之后追加 target token。同一前缀、同树且原输出路径保留时，原路径各候选门槛不变，最大可验长度不会更短；不推整段随机 rollout 严格更长或更快。Theorem 3.8／附录 A.6 的对手是 deterministic exact MTJD，需统一 log-prob 差界及证明实际使用的同长度 beam 近优误差项；新增因子让 PPL 界更松，不认证 target 采样分布、参数可用域或任务正确。数值在 **v4 §5.2 Table 5（不是 Table 3）**：同表 MTAD→MMTAD 的 Llama-3-Instruct MT-Bench 29.8→32.9 tok/s、4.40→4.39，非 Instruct 的 J/token 10.0→10.1 是另一行；不把 v3 的 MTAD 数字与 v4 中更改的 base 列拼消融。§5.3/Figs. 4–6 的 Spider draft length≈7、beam width≈5 平台只在作者单 L40 48GB、batch 1 配置有证，block efficiency 是每轮生成 token 数，不等 wall time。此前 v3 和早期代码事件按 [04-10 同家族记录](../../10/README.md#5-缺口与下一步)独立保留，未用后版补早期固定树。实读 `INFER-SPECULATIVE-DECODING` [Ch48「从全局 Verify Length 到输入自适应 Block Policy」](../../../../../books/part-05-inference-system/48-speculative-decoding.md#从全局-verify-length-到输入自适应-block-policy)两侧，前文已明确多候选选路会改变 proposal law、严格校正须另闭合，接受进度与真实时间可能反向；本次具体 beam 分母与历史工作点不写成通用采样校正，不增书稿。

只通过上述两项修订的限定证据与 Books 处置，未改作者稿、Books、State 或日期，不签整日。

## 三项补检证据正式复核

复核者：Codex（本日非作者）。实读 [作者正式证据](EVIDENCE.md#补检入选介质专家预算与残差尺度)、三份精确 v1 及下列现行 Books 正文；沿用已核的本窗 New #182/#328/#356 归属与分数，不复扫原榜。

- **#182 UniCAIM，7 分，深入通过／仅报告。** [v1 §§III-A、III-B3–5](https://arxiv.org/html/2504.07479v1#S3) 实证是同一阵列中分开三种职责：CAM 先按放电挑本步相对高分的驻留键，不先做全行 ADC；charge-domain 累计历史代理、选真正腾容量的行，当前步读完才覆盖；current-domain 对选中的低比特键计算电流并做较精细的 ADC，不等 dense 浮点或完整 softmax 数值证明。Eq. 1 是点积，不采正文的严格 cosine 表述。§IV-A 是 HSPICE 45 nm BSIM＋Preisach FeFET，模拟阵列 512 初始保留＋64 解码预留、64 路 ADC；Fig. 12(a) 的 512 输入＋64 输出是该子图的序列条件（另有 20% 设定），不混作真实服务容量或延迟。§IV-B/Fig. 13 是 LongChat-v1.5-7B-32k 在 HotpotQA 约 1.5k、NarrativeQA 约 2.5k 上的软件 F1，不是模拟器件全链精度、32k 验证或部署实测；阵列并行 CAM 的 O(1) 不含寻址、写入、感测/转换与后续算子。实读 `INFER-KV-CACHE` Ch45「Dense-to-Sparse 转换要保留 Head-level Exact Owner」的“本步不读取／以后无法恢复”段及 `INFER-GPU-MEMORY` Ch54「Structured knowledge 只有进入 physical access plan 才改变 KV 成本」的 Sparse KV offload 两段，已分可重读、释放容量与 page residency/完成状态；保留 FeFET 三模式历史实例，不把电路模拟转成运行时推荐。
- **#328 C-Prune，6 分，标准通过／仅报告。** [v1 §§3.2–3.6、4.1、5.5](https://arxiv.org/html/2504.07807v1#S3) 的 Eqs. 4/7 用校准样本的专家平均输出与 cosine，不从摘要的参数相似推出功能等价；层内成簇、参数融合、更新路由和跨层分配也不是实证全局最优。Table 2 的层内/全局保留配比 `12/6` 与 `6/12` 名义同 18，均分 .449/.420，高中 CS .590/.600 反向，不当实测算量配平。Table 1 的 Qwen 名义 20% 剪枝下 HumanEval 从未剪基座 49.40 到 C-Prune 32.90；原文也承认任务微调或有贡献，32 张 A100 80GB 是实验环境，不是服务提速。实读 `MODEL-MOE` Ch21「裁剪 Expert 后，剩余贡献的尺度与覆盖仍须验收」：现文已经把 mask、替换函数、router 重新归一、校准覆盖与真实 dispatch/生成回归分开，并有基于 profile 的成组保留与单任务反退。此版预算重分的一正一反保留在日报，不为合并法另增书段。
- **#356 Pangu Ultra，7 分，深入通过／窄 Books PRE 见下。** [v1 §2.1 Eq. 1 与 §5.4.1](https://arxiv.org/html/2504.07866v1#S2.SS1) 两个残差子层各保输入 Norm，分支结果在相加前再 Norm，只把后者可学习的 gamma 初始化为 `c_branch/sqrt(L)`，其中 `c_branch` 是该分支的初始输出标准差；不是固定系数乘 identity，§5.4.3 的 gamma 观察也不支持冻结。13B/300B tokens 的 Fig. 7/Table 5 是同超参 Pre-Norm 对整套 DSSN，位置和增益同时改；Fig. 8 才在同为 94 层的 1.6B proxy 保留 Sandwich 位置，比较有/无深度因子，只证这组的训练损失走势，不证梯度界或 135B 独立因果。§5.4.2 的 102B tokens/TinyInit 是权重初始化另账，§4 的 8,192 NPU MFU 属于系统组合；未核训练复现、硬件净账或权重来源。

## Pangu Ch17 精确 PRE

**通过，仅限一处正文和一条 Review notes。** 实读 [`MODEL-TRANSFORMER-LAYER` Ch17「尺度、几何与训练路径的条件控制」](../../../../../books/part-02-model/17-transformer-layer.md#尺度几何与训练路径的条件控制)。现行 Ch17 SHA-256 为 `8e17d9cdfed911fbbbd0a10bc409962b5aa6359d051631da2ffdad7ad6702d76`，与交接基线一致；[拟文](BOOKS_HANDOFF.md)哈希为 `967c46a32fe88aed306b192956c0a3673ba5b018633baf764ab7ebeca453f8ea`。正文只插在第 324 行 “基础block与诊断量现在已经明确” 导语后、第 326 行 “Norm 的位置不仅能在残差入口和出口之间选择” 的 SDD 投影段前；核过右肩再下一段的动态写回 gate。Review notes 只加对应一行；把其中“整体位置变化”改为“整套 DSSN 相对 Pre-Norm 的变化”，避免读成只换位置的对照，其余拟文按交接原文。

现有 DeepNorm 已说明 residual scaling 与初始化联动，后文也已有显式分支尺度、attention-only 的 Norm 位置比较；不能以这些通用论点为由加整篇模型摘要。这里可长留的差额恰是：**identity 不改，读口 Norm 保留，写回前重新 Norm，只初始化其可学习增益；在相同写回位置另有移除深度因子的局部对照。** 它不是右肩的投影内方向/幅度解耦，也不与后面的动态 gate 重复。拟文保留相关性、局部损失、额外归约与旧 checkpoint 兼容性边界，不引入新 owner，未认证完整 Jacobian、跨规模普遍增益或 NPU 归因。

作者持该窄位；两肩有实质改动或拟文另增主张须重新比对。本回执不写 Books、日报或 State，不签实际写后复核或整日；实际落盘并自读后再做独立 POST。

## Pangu Ch17 实际 POST

复核者：Codex（本日非作者、非书稿写入人）。**结论：通过，仅此处实际 Books 写入。** 实读 `MODEL-TRANSFORMER-LAYER` [Ch17「尺度、几何与训练路径的条件控制」](../../../../../books/part-02-model/17-transformer-layer.md#尺度几何与训练路径的条件控制)第 324 行导语、第 326 行新段、第 328 行 SDD 和第 330 行动态写回 gate；另读第 1184 行实际 [Review notes](../../../../../books/part-02-model/17-transformer-layer.md#review-notes)及后续原条目。左肩仍分前向状态、identity 梯度路径和完整 Jacobian；新段只解释分支输出 Norm 的初始写入，右肩的投影内增益及其后的输入相关 gate 保持独立。复核[精确 v1 Eq. 1](https://arxiv.org/html/2504.07866v1#S2.SS1)与[§5.4.1 Fig. 7–8/Table 5](https://arxiv.org/html/2504.07866v1#S5.SS4.SSS1)：`c_branch/sqrt(L)` 是可学习增益的初值，不缩放 identity；13B 是整套 DSSN 对 Pre-Norm，94 层 1.6B 是同位置去深度因子的损失对照。实际段落及已改准的注记保留这一区别、额外归约和旧 checkpoint 边界，不引入通用稳定性或 TinyInit/MFU 归因。

实测写后 SHA-256 `6de73631f849e4850e593cf4f8103462ccac8b501f5719c3902826a8d73e2f0c`。`SF-2025-ARXIV-2504-07866` 仅匹配正文一次、注记一次；两行逐字等于核准拟文（注记采用 PRE 指定的“整套 DSSN 相对 Pre-Norm 的变化”）。仅在内存移除这两行及各自后续空行后，SHA-256 恢复为写前基线 `8e17d9cdfed911fbbbd0a10bc409962b5aa6359d051631da2ffdad7ad6702d76`，确认其余章文逐字未动。可投影此项为已整合；未改 Books、日报或 State，不签日级。

## 整日非作者签收

复核者：Mencius（Codex，本日非作者、非书稿写入人）

结论：通过

实读[实际日报六节](../../12/README.md)、[发现与停止位置](DISCOVERY.md#日级验收交接)、[机构原件与边界](SOURCES.md#具名原件日级入口和未恢复边界)，复用上列已签的逐项证据和 Pangu 实际 POST。窗口为北京时间 2025-04-11。回核 04-11 官方原榜 399 New／50 Cross／257 Replacement 与具名条目，宽榜仅作有界主题线索，不是待逐项关闭队列。13 个精确家族的 §3 与 §4 一一对应，4 标准、9 深入（含 #483/#500 两项重要修订，不重复评分）；Books 为 1 整合、3 已有覆盖、9 仅报告。实际回核 §3 已修的 Ch45 恢复起点、Ch66 EvalSpec、Ch81 Task State Alignment 三个准确锚点。代表排除 #186/#378 维持，#14 已按模拟提交授权窄改判并有正式证据，不推真实外部效果。

复算官方 RSS `pubDate` 与 Seed 实际日期数组，核 Qwen、Kimi、DeepSeek 的有界入口，结合已签的 Anthropic Research／News／Engineering 三路夹界及其他来源已检查范围。Google Publications、FAIR、智谱、ERNIE、MiniMax 的历史缺片与混元用户停查均按 §5 隔离，不作为正面证据、Books 或无遗漏断言。§5 实际已明确 REBEL 的 Scale 作者卡日期 03-14 与 v1 提交重合，不证当日正文已公开；固定仓和 Workshop 录用条目未补出这一日期，OpenReview 原入口受限，不绕过。只在获得可定日的同期可读原件后重开 REBEL；R2E-Gym、Kimi-VL 是经同核原件核对的既有公开事件，Ring-Lite-Distill 报告、2D-Curri-DPO v1 有官方撤回说明，均不计入候选或普通待办。没有已识别且仍可执行的本窗工作；不声称全站、全榜或全部外部材料已验证。

实跑 `python3 scripts/validate_research.py --report papers/2025/04/12/README.md`，1 份 V3 通过。作者可同步 §1/§6 与报告状态；本回执未改日报、Books、State 或 Git 索引。
