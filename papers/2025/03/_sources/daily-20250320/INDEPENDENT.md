# Daily 2025-03-20：独立首批准入校准

复核者：独立 Codex，非本日报作者。只核 [日报](../../20/README.md)及[发现记录](DISCOVERY.md)首批、DAPO 定点去重和 vLLM v0.8.0 单个 release。窗口是北京时间 **2025-03-19**，UTC `[03-18 16:00,03-19 16:00)`。**八项通过本批准入，两项 arXiv 代表排除成立，DAPO 不重计本窗首次公开。** 不签正式证据、Books 或日级完成。

## 原榜、日期与六项准入

从 [03-19 CS 官方原榜回放](https://web.archive.org/web/20250319094530id_/https://arxiv.org/list/cs/new)的 2,791,116 字节原响应缓存独立解析：页日 03-19，New 471、Cross 82、Replacement 377。只取 #65/#95/#123/#141/#382/#438/#450/#24/#33 的完整榜面题摘和直链 `v1`，未把三段宽榜逐项筛选。精确版本的提交字段如下（UTC），不代替原榜公告。#65 提交偏早仍以实际 New 日为据，[arXiv 对应 DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.13565)状态 `findable`、`registered=03-19 02:08:48Z` 与原榜一致；不从日程推断延期原因或精确时刻。

| 席位／v1 提交（UTC） | 独立准入和必要证据边界 |
| --- | --- |
| #65 [ML-SpecQD](https://arxiv.org/abs/2503.13565v1)，03-17 08:38:45 | **2+2+2=6，标准。** 同一个 BF16 target 直接转 MXFP4 weight-only 作为上层 draft，不需要为这个层另蒸馏；再让更小 draft 加速该层。定点看 [v1 §§III–IV／Tables I–III](https://arxiv.org/html/2503.13565v1#S4)：Qwen2.5-Coder 7B 的 BF16 greedy 对照下单段小 draft 已有 `2.64×`，两层 `2.72×`，新增层便宜才有意义。核两层实际验证语义、核与端到端负载，greedy 数字不是任意随机采样保目标分布或批量净收益的证据。 |
| #95 [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657v1)，03-17 19:04:38 | **2+2+3=7，定点深入。** 从执行轨迹区分规格和系统设计、协作错位、任务验证/终止；局部改善角色或编排仍可能留下其他失效。v1 的五框架、150+ tasks、六名专家是摘要的不同分母；[v1 正文](https://arxiv.org/html/2503.13657v1)明确 `κ=0.88` 的一致性样本是三名标注者独立标注的 15 条轨迹，不是全池协议。后续核干预对照、标注单位/裁决与 LLM judge，不能把有限失效类当一切 agent 根因或借后版扩大规模。 |
| #123 [AccelGen](https://arxiv.org/abs/2503.13737v1)，03-17 21:47:43 | **2+2+2=6，标准。** 将异质迭代时间预算进入长 prompt 分块与优先级，再按计算和剩余 KV 空间联选下一批；不是只调统一 chunk。核 [v1 §4–5](https://arxiv.org/html/2503.13737v1#S4)预算预测、迭代/JCT 不同的达标分母、Oracle 已知条件及基线。受测迭代预算不是任意队列或实际服务 SLO 保证。 |
| #141 [CacheOPT](https://arxiv.org/abs/2503.13773v1)，03-17 23:38:29 | **2+2+2=6，标准。** 从长度估计的置信余量到预扩张、复用已分配 KV 额度、挑选抢占与交换/重算，改变跨请求 KV 竞争策略，区别于 #123 的迭代预算调度。[v1 §2.5/Fig. 8](https://arxiv.org/html/2503.13773v1#S2.SS5)的约 4K 交叉点是所测环境，不作通用阈值；核尾部 TTFT/TBT、保留/复用成本、长尾估计失准与实际恢复。 |
| #382 [TOPR](https://arxiv.org/abs/2503.14286v1)，03-18 14:23:37 | **2+2+3=7，定点深入。** [v1 §§2–4](https://arxiv.org/html/2503.14286v1)的非对称 taper 使离线正负样本贡献不同；baseline 会重权乃至在端点消掉一类有效贡献，不能等同 on-policy 的纯方差控制，也不等数据在磁盘上必被删。核 off-policy 偏差/方差、离线更新与迭代添样边界，分别验证 generator、generative verifier、采样和评估预算；不从受测 GSM8K/MATH 推普遍等效 70B。 |
| #438 [Play2Prompt](https://arxiv.org/abs/2503.14432v1)，03-18 17:09:57 | **2+2+2=6，标准。** [v1 方法／Fig. 2](https://arxiv.org/html/2503.14432v1)明确先生成并检查工具 I/O 例，再把同一生成例集用于改文档的搜索评价。它改变文档证据取得方式；生成例不自动变独立验收集，「无标注」不等零试调用预算或无评测。后续只核非敏感受控接口、独立任务和失败例，工具可访问不等生产授权；不运行工具、不取攻击或可执行探测流程。 |

**代表排除：** #24 [Ensemble Learning survey v1](https://arxiv.org/abs/2503.13505v1) 整理七类已有路线及比较维度，完整题摘未给新的可证组合决策、归因对照或反证；并非因综述体裁或排 ensemble 本身。#33 [CURIE v1](https://arxiv.org/abs/2503.13517v1) 的贡献是科学工作负载的长上下文评估，所展示的失效没有独立于该范围支持基础机制的新证据；按 ROADMAP 暂缓范围排除，不深入领域任务或复现实验。

## DAPO 在先正文与同核心去重

#450 的[原榜精确 v1](https://arxiv.org/abs/2503.14476v1)提交于 03-18 `17:49:06Z`，同窗 arXiv 公告成立。另以[作者 PDF 原 URL 的历史回放](https://web.archive.org/web/20250317170615id_/https://dapo-sia.github.io/static/pdf/dapo_paper.pdf)独立获取并计算 SHA-256，与只读完整缓存 `6a105a0576a41a73e31eb050434ef07562e1c99b6a12be8e0cd0129174532cee` 相同；缓存 761,168 字节、15 页，重复请求曾在 HTTP 200 下中途超时，不把不完整字节当全文。独立解析完整 PDF §§3.1–3.4、§4/Table 1，与 [arXiv v1 §§3–4](https://arxiv.org/html/2503.14476v1#S3)核到相同的 Clip-Higher、动态组采样、token-level loss、超长过滤/奖励及 AIME24 avg@32 累加序列 `30/36/38/41/42/50`；不是以题名、封面或仅有项目简介判同核。原[项目页历史实档](https://web.archive.org/web/20250317181605id_/https://dapo-sia.github.io/)也有 PDF 链。

**结论：同核心去重，不作本窗首发、不重评分；这次定点没有支撑另算重要修订的必要证据。** 03-17 `17:06:15Z` 捕获折合 03-18 `01:06:15+08:00`，确定早于本窗，只提供公开最晚界。封面 March 17、原 PDF `/CreationDate` 03-17 `14:10:28Z` 不是公开时间；不定全球首日，也不以本次回执改日期或把后来的 artifact 回填。

## 机构与具名 release 准入

- **Anthropic Frontier Red Team：2+2+2=6，通过，只收治理和防御评价。** 独立解析[官方 Research](https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team)及[工作组回应](https://www.anthropic.com/news/anthropic-s-response-to-governor-newsom-s-ai-working-group-draft-report)原 HTML，两篇均有 `2025-03-19T00:00:00.000Z` 的 `article:published_time` 和 `2025-03-19` 的 `time`；只采用日期，不声称午夜就是实际发布时刻。Research 从四个模型发布的观察，支持把受控评价、真实风险判断及发布措施分开，定点保预先设评估门槛和外部预部署评估输入；不采用操作性能力、攻击流程、工具或实验复现，不把厂商判断当独立因果或安全保证。后续只读防御评价可比性、权限、人类基线和决策权边界；工作组回应只是治理立场，[Seoul 活动页](https://www.anthropic.com/events/seoul-builder-summit)是活动说明，均不作为独立技术候选。
- **vLLM [v0.8.0](https://github.com/vllm-project/vllm/releases/tag/v0.8.0)：3+2+2=7，通过，只计一个 release。** 独立读原页面 `datetime=2025-03-18T17:52:20Z`，北京时间 03-19 01:52:20，且 [V1 Alpha](https://blog.vllm.ai/2025/01/27/v1-alpha-release.html) 已先披露基本架构。本次增量是默认切换后的支持/回退及接口边界；[同 tag 的 `arg_utils.py`](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/engine/arg_utils.py#L1196-L1229) 确认未设开关时按支持判断选 V1 或 V0，显式 `1` 的不支持选项不默默走同一回退路。release 称兼容、[同版 Guide](https://docs.vllm.ai/en/v0.8.0/getting_started/v1_user_guide.html#prompt-logprobs-with-prefix-caching) 对同组合写不支持；[PR #13949](https://github.com/vllm-project/vllm/pull/13949)正文与[tag 的 Cache Manager](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/v1/core/kv_cache_manager.py#L91-L139)说明引擎启用 APC 时，带 prompt logprobs 的请求仍跳过 prefix cache 读命中、返回 `([], 0)`，不是从已有 KV 直接恢复完整分数。不能把 PR 标题当实际写入禁令；写入、logprob 精度、端到端兼容性和性能不在这次准入验证，合并 PR 只作证据不另立候选。

本批停于九个 arXiv 席位、上述两个正向具名发布和 Anthropic 两条范围排除；未复核 #848 或其余修订、机构覆盖、Books 或整日。只写本文件，不用 Catchup、不访问混元，不改其他日期或 Git 索引。

## 首五项正式证据副读

独立非作者回读 [README §3](../../20/README.md#3-候选与判断)、[§4](../../20/README.md#4-证据与知识整合)及 [EVIDENCE](EVIDENCE.md)，复用先前准入与日期。只核四份精确 v1 原 HTML 的相关段/表与 vLLM 历史发行及同 tag 静态路径。**四项正式证据通过；CacheOPT 的主要贡献成立，现稿两处调度叙述需订正后关闭。**

- **#65 ML-SpecQD，通过。** [v1 §§III-D/E、IV-A/C/D，Tables II/III](https://arxiv.org/html/2503.13565v1#S4.SS3)：target 权重离线直接 cast 为 MXFP4 weight-only draft，外层仍是 BF16 target；不把免为该层另训外推到所有小草稿。285K、DDR5-7200 MT/s，104 GB/s 是该机内存读带宽；100 条 MBPP 提示、greedy、8 个 assistant draft tokens（草稿配置，不是上下文或输出长度）。对 BF16 greedy，0.5B 单层 `2.64×`、MXFP4-7B 单层 `2.03×`、两层 `2.72×`，后者的 0.5B 也转 MXFP4；不能归因为只多加一级。Fig. 6 中较高接纳率的 7B 草稿仍慢于小草稿，Table III 同一两层实验的 MXFP4 GEMM `FP32-FMA 2.16× / VNNI INT8-FMA 2.72×` 支撑实际验证 shape 与内核费用，不能推出任意随机采样、GPU 或在线尾部表现。
- **#95 Multi-Agent 失败分类，通过；订正节号。** [v1 §3.1–3.3、Table 2](https://arxiv.org/html/2503.13657v1#S3)：150+ 是五个系统的轨迹总体，不能据盘点用语把所有标签认作独立人标；三人每轮五条，`κ=0.24/0.92/0.84`，摘要 `0.88` 对应后两轮，o1 few-shot 的 `94%/κ=0.77` 只在末轮小样本，不能移给全池。AG2 干预结果在 [§6.1/Table 4](https://arxiv.org/html/2503.13657v1#S6.SS1)，不是 EVIDENCE 所写 §5.1：200 道 GSM-Plus、六次重复；GPT-4 新拓扑比基线小幅改变而 `p=0.4`，GPT-4o 两种干预各属作者所报 `p=0.03` 的对照。结构化提示新增验证，重做拓扑还改角色及终止权，不是固定成本下隔离某一因素，也不意味着两干预普遍无效。
- **#123 AccelGen，通过。** [v1 §§4.2–4.4、6.1–6.3、7](https://arxiv.org/html/2503.13737v1#S4)由 pivot profile 和批内最低迭代 SLO 估 token 预算，以 `SLO−等待−预计剩余执行` 排序；实际联选 GPU work 和新增 KV blocks，不能当余量精确可知。保 §3.1 中 OPT-175B 写八卡且列 PP=8/TP=2 的张力，不合并为统一倍数；§6 另有 Llama 型号和不同卡数。Vidur Oracle 预知到达和输出等信息，并非可部署基线。Fig. 12 的有序策略对 goodput/达标更敏感、动态分块对吞吐更敏感是受测消融，不把迭代/JCT/总吞吐串联为因果或生产保证；调度开销和长 prompt 的等待仍计费。
- **#141 CacheOPT，主证成立，调度句待改。** [v1 §3.3.1–3.3.3、Fig. 11](https://arxiv.org/html/2503.13773v1#S3.SS3)同时区分：借出已分配却未写入的尾部容量、等其他请求释放再分配、满足 critical 后对即将结束但未分足的运行请求预扩张、另设共享 reserve。**EVIDENCE 要把「优先填近完成」改成「先满足 critical 请求，再将预计 m 轮内完成但未获足额的运行请求纳入 non-critical 余量分配」；把「按 TBT 剩余……选择受害者」改成「按 TBT SLO 档位由宽到严；同档先估计剩余生成较长，再在相近剩余工作中先选 KV 占用较小」**。[§3.4](https://arxiv.org/html/2503.13773v1#S3.SS4)的配置目标档不是 §3.3.2 的实时 `RT_tbt`。§5 的请求级 TBT 达标要求逐迭代都达标，长文集容量压力的反侧与多卡模型较小差额成立；Fig. 8 约 4K 交叉点依赖 profile，Fig. 14/15 的 /RSA 同时换请求选择和分配，不能隔离借用本身。保长度误差、可用性与换入抖动，不采 §6 独立/有界假设为生产担保。
- **vLLM v0.8.0，通过。** 复核[同 tag 的 engine oracle](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/engine/arg_utils.py#L1196-L1229)、[Cache Manager](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/v1/core/kv_cache_manager.py#L91-L139)、[Scheduler 消费分支](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/v1/core/scheduler.py#L281-L297)。缺省按支持条件选 V1/V0，显式强制不支持时不走同一回落；prompt logprobs 即使全局 APC 开启也取 `([],0)`，waiting 调度从零已算前沿确定待排工作，仍可分轮调度，不保证一轮重算完整 prompt。只签命中读取路径；历史 Guide 的禁用表述与 release 的兼容说法不能直接互证，[#13949 正文](https://github.com/vllm-project/vllm/pull/13949)不支持从标题断言永远不写 cache。未跑历史 wheel、GPU、精度或兼容性测试，不外推现行版本。

## Books 窄差额判断

- **驳回重复写入：ML-SpecQD / Ch48，Multi-Agent / Ch82，AccelGen / Ch56，保「仅报告」。** [Ch48 验证长度](../../../../../books/part-05-inference-system/48-speculative-decoding.md#verify-length-不是孤立的固定超参数)的 HierSpec 段已分中间 proposal 与 target 提交、验证 shape 和 kernel 价格；同章低位替身已有，CPU 工作点不改默认。[Ch82 失效归因](../../../../../books/part-07-agent/82-multi-agent.md#multi-agent-failure-要按-intra--inter--environment-分层归因)到 [Verification 与 Aggregation](../../../../../books/part-07-agent/82-multi-agent.md#verification-与-aggregation)已有责任层、交接证据、局部干预及独立验证/终止；不拿两套 taxonomy 硬映射，也不新增固定分类或 κ 规则。Ch56 的[可消费 SLO 预算](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算)和 Prefill 抢占段已覆盖剩余预算、计算/KV 共同可行性及分块/调度成本；不再写 AccelGen 配方或门限。
- **确认 CacheOPT 在 `INFER-SCHEDULING` / Ch56 的单段窄差额，等上述证据修后再交拟文。** [Future-state Reservation](../../../../../books/part-05-inference-system/56-inference-scheduling.md#不确定输出长度下的-future-state-reservation)开头两自然段后、RouterWise「多模型 routing 若把每个模型的 latency…」之前。左侧已经拥有分位预留、漂移、物理 page 与抢占；现有池之间借余量不等**同实例另一个在途请求借到已分配但未写入的尾部容量，须在原持有人实际需要前归还，否则抢占借方**。只保作者 §3.3.1 的这一资源控制和回收代价，保保守不借/共享应急块、长度失准和硬隔离退路；不要将预测完成变成可写权限，不借用其他请求的 KV 张量或提前视为已释放，不采通用 4K、权重式或净加速。Ch45 的兼容身份/读写与恢复属已有分责，不重复写。
- **确认 vLLM 在 `INFER-VLLM` / Ch50 的单段窄差额。** [一个 Request 的 Engine 流](../../../../../books/part-05-inference-system/50-vllm.md#一个-request-的-engine-流)中 `已有6个位置的 KV` 的前沿例之后、「取消也遵守同一分工」之前。现文有分配成功不等计算前沿、输出提交，前缀语义段有状态身份；尚缺这一方向：身份兼容的 KV 可供续生成，却不携带本请求所需的各 prompt 位置分数，因此 API 输出需求会改变允许跳过的工作。只用 v0.8.0 同 tag 的逐请求读旁路与调度入口为历史证据，缺分数则保重算，不冻结旧 V1 默认、不推写入策略或所有实现必须重算，不双写 Ch45 的 KV/logits 对象区分。

上述是 Books 差额与拟落点判断，不是拟文 PRE、实际 POST、写权或整日验收。仅追加本日独立记录，不改 README/EVIDENCE/Books/STATE；不复做其余三项或扩大来源，Anthropic 未在本次正式复核，既有范围仍限非操作性防御与预部署治理。

## 前批盘面与后三项正式副读

独立非作者回读[日报 §3/4](../../20/README.md#3-候选与判断)和 [EVIDENCE](EVIDENCE.md)，复用已核三项准入与窗口。本轮只核 TOPR、Play2Prompt、Anthropic 的必要材料与 Books 差额，不重做前五项。**后三项按以下采用范围通过；前批未修项不关闭。**

- **前批修稿未见落盘。** EVIDENCE 的 AG2 仍写 §5.1/Table 4，正确定位是 §6.1/Table 4，原证据通过结论不变。CacheOPT 仍写「优先填近完成」与「按 TBT 剩余」选抢占对象；按前节已证的 critical 先置与配置 `TBT SLO` 档位改后再签，不预签 Ch56 拟文。
- **#382 TOPR：深入证据通过。** [精确 v1 §3/Eqs. 7–8、12](https://arxiv.org/html/2503.14286v1#S3)处理的是已与固定行为策略 `μ` 偏离的当前 `π`，比率取已有整轨而非逐 token PPO 比率；canonical 正支权重为 1，负支为 `min(π(τ)/μ(τ),1)`。同一已采轨迹比率若为 `0.1`，正支系数为 `1`、负支为 `0.1`；这是随偏离而变化的负侧影响，不等价 PPO 对 surrogate 做 min，也不是让正例必有非零梯度、负例立刻删除或学到 `μ` 支持之外。二值回报改 baseline `c` 只把同文件中正/负系数分别乘 `1−c`/`1+c`；等数且 `c=0.5` 的 `1/4` 只是 Eq. 12 的系数人口，不是实际梯度或重采比例。默认训练 `c=0`、无显式 KL，不能把分析中的 baseline 观察写成默认配置。权重上限限制极端比率的影响但引入偏差。[§4.2–4.4](https://arxiv.org/html/2503.14286v1#S4)区分一轮固定候选一个 epoch、Fig. 4 正例删选、Fig. 7 默认设置中未截断 IS 成效可接近且高负例占比与调高全局梯度阈值同时改变的压力臂，以及 Fig. 8 跨轮新采。生成器和另训 verifier 不拼数据/推理预算，不采用跨模型等效说法。
- **#438 Play2Prompt：标准证据通过，维持仅报告。** [精确 v1 §§2.2–2.5、§3.1、Table 4、Limitations](https://arxiv.org/html/2503.14432v1#S2)先在单工具上生成并检查例子，再用该代理例集作选文档的开发评价，不能当独立盲测。BFCL Executable 与 StableToolBench 的外部任务中确有多工具查询，推理前却是逐工具分别优化文档与示例；这没有建立基于多工具依赖的联合代理例集，也未证工具身份留出或独立盲测。建议 README §4 明写这层差异，避免「盲测任务」被读成论文已建立该协议。同一 8B 设置 Table 4 的联合配置高于只改文档，但 BFCL 的该表准确率和 STB 含缓存/模拟与裁判的 solvable pass rate 别混分母；不作跨模型结论。[Ch78 文档修订](../../../../../books/part-07-agent/78-tool-calling.md#工具资产的制备复用与文档更新)已有执行反馈、独立任务和权限分责；仅保案例，不跑工具、不取操作性探测步骤或生产授权推断。
- **Anthropic：受影响的预部署治理证据定点通过，维持仅报告。** [官方发布](https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team)的治理段确认事前计划及触发加强防护的门槛，英美外部机构的预部署测试结果作为特定模型安全级别判断的输入。报告者仍负责适用政策与放行；外部参与不是外部批准、完整复核覆盖或独立复现，更不能由四次发布的回顾推出跨模型/开放环境安全。这里只签厂商披露的流程与权限，未采操作性实现、能力结果或测试办法。[Ch66 发布证据责任](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#发布验收要区分评估意识诊断与罕见风险证据)已有外部证据、政策及独立 release owner 的区分，无书稿差额。

**TOPR Books 比差：** 确认只在 `TRAIN-PPO` / Ch32 留一段窄候选。[从 Token 比率到 Prefix 与历史池](../../../../../books/part-04-training-system/32-ppo.md#从token比率到prefix与历史池)的 M2PO 段及 `SF-2025-ARXIV-2510-01161` 后、「重用旧rollout也可以只作为早期训练阶段」前。左侧已覆盖陈旧行为概率和向外的 token 更新筛除，右侧是历史池阶段切换；差额是固定离线轨迹未换人口时，由回报符号改变整轨有效权重，使已经低概率的负轨迹渐退而正轨迹不一起衰减。保可核行为支持、截断偏差与生成、判分、概率求值、优化及重采全费；不采用 KL 结论外推、跨模型倍率或大偏离可永久复用，不重复写 Ch33 的同题分组/正负 token 聚合。此为差额和位置判断，未批准文本 PRE、POST 或写权。

只追加本日独立记录；未改 README、EVIDENCE、Books 或 STATE，不运行/切换模型，不展开来源收集或签整日。

## 03-20 三段实际拟文 PRE

复核者：独立 Codex，非本日作者。逐句回读 [BOOKS_PRE.md](BOOKS_PRE.md) 的三个真实拟段（送审快照 SHA-256 `51bd32162ee81f68a40516d929ae8940155631247f019b3dbeb5b1c9b00f1c0c`）、各自 ROADMAP owner 和磁盘两肩。**Ch32 原段通过；Ch50、Ch56 按下列精确替换句的版本通过，未修原句不通过。** 未授权写书，也未把此结论当 POST。

- **Ch50 `INFER-VLLM`：通过下列修订版，只插一段。** [一个 Request 的 Engine 流](../../../../../books/part-05-inference-system/50-vllm.md#一个-request-的-engine-流)中「已有6个位置的 KV」示例后、「取消也遵守同一分工」前。左肩分计算前沿、写入容量和输出提交，右肩分取消与实际释放；拟段只补「相同缓存身份也不必对所需 API 输出充分」，不重复后节的 KV 身份。实际 [v0.8.0 CacheManager](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/v1/core/kv_cache_manager.py#L115-L139) 对该请求回 `([],0)`，[Scheduler](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/v1/core/scheduler.py#L281-L306) 用零前沿确定新算工作再限为本轮 token budget，[runner](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/v1/worker/gpu_model_runner.py#L1168-L1193) 有分块得分路径；[logprobs.py](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/v1/engine/logprobs.py#L41-L49) 首位置为 `None`。将原拟首两句替换为：「即使缓存身份相同，也要区分仅要求续写和还要求返回 prompt logprobs 的请求。已有六个位置的 K/V 能供后续位置读取，却不等于已算出并保留了可评分输入位置的 log probability；这个版本的首个输入 token 返回 `None`。」其余原段通过，延迟只作需重新预算的成本，不是测量；留历史 tag、读写分离和校验分数产物的条件，不补当前行为或通用强制重算。
- **Ch56 `INFER-SCHEDULING`：通过下列修订版，只插一段。** [Future-state Reservation](../../../../../books/part-05-inference-system/56-inference-scheduling.md#不确定输出长度下的-future-state-reservation)开头 reservation/runtime 两段后、RouterWise「多模型 routing 若把每个模型的 latency 当常数」前。左肩拥有分位预留和 runtime 隔离职责，右肩转入多模型、配置与负载曲线；不把请求间同实例借容量改写成跨池配额或内容复用。[CacheOPT v1 §3.3.1/Fig. 11](https://arxiv.org/html/2503.13773v1#S3.SS3.SSS1)不以借方预计先完成独自放行，还要把借用窗口内原请求的预计增长、借方 prompt 和预计输出及缓冲一起计入；借方未按时完成才抢占借方，恢复/可写状态不能靠预测提交。将拟段首句替换为：「保守预留也会留下暂时没人写入的尾部：只有计入借方预计完成前原请求还会增长的用量，剩余空间仍能放下借方的 prompt、预计输出和缓冲时，才可考虑在同一实例内暂借。」其余原段通过：保可撤销回收、隔离和漂移退路，不采固定余量、跨租户共享或尾延迟收益保证；EVIDENCE 已分 critical 先置与配置 TBT 档位，均不移入这个窄段。
- **Ch32 `TRAIN-PPO`：实际原拟段通过，只插一段。** [从Token比率到Prefix与历史池](../../../../../books/part-04-training-system/32-ppo.md#从token比率到prefix与历史池)中 M2PO `SF-2025-ARXIV-2510-01161` 后、「重用旧rollout也可以只作为早期训练阶段」前。左肩是 batch 内按 token 筛掉向外更新，右肩是旧池与新采的阶段交接；本段只补固定旧轨迹文件内按正负回报改变整轨权重。实读 [TOPR v1 §3/Eqs. 7–8](https://arxiv.org/html/2503.14286v1#S3)，canonical 参数对正例为 `[1,1]`、负例 `[0,1]`，所以在可核的行为支持上 `ρ=0.1` 时正、负的乘数是 `1` 和 `0.1`，不等梯度比例、采样删选或原 PPO 的裁剪。保 `μ` 的版本、整轨概率及偏差、重采与全费；[§4.3/Fig. 7](https://arxiv.org/html/2503.14286v1#S4.SS3)默认臂未截断 IS 也可接近，压力臂同时改负例占比及梯度截断，故不从它推出普遍优势、大偏离可永久重放或跨模型效果，不双写 Ch33。

PRE 只覆盖这三个拟段和列明的两个精确替换，不改作者 handoff 或主稿。实际保存后需另核三段、source-family 和两肩并做 POST。本次只追加独立回执，不写 Books、STATE、其他日或索引，不验收整日。

## 03-20 三段实际落书 POST

复核者：独立 Codex，非本日作者。**三段 POST 通过。** 从实际工作树逐字对照获批 PRE（Ch50、Ch56 用指定替换，Ch32 用原段）；每章对应 `source-family` 标记恰一处，插入点两肩在 `HEAD` 中相邻、此次文字未变，三文件定向 `git diff --check` 通过。

- **Ch50 `INFER-VLLM`**：[一个 Request 的 Engine 流](../../../../../books/part-05-inference-system/50-vllm.md#一个-request-的-engine-流)，六个已有 KV 位置的请求例后、取消与设备依赖段前。`SF-2025-VLLM-V0-8-0` 段保留首 token 的 `None`、历史 tag 的缓存读旁路和重新排程，不把读旁路写成禁写，也不把成本写成实测延迟。
- **Ch56 `INFER-SCHEDULING`**：[Future-state Reservation](../../../../../books/part-05-inference-system/56-inference-scheduling.md#不确定输出长度下的-future-state-reservation)，runtime 实际状态与硬约束段后、RouterWise 配置与负载曲线段前。`SF-2025-ARXIV-2503-13773` 段计入原请求增长及借方 prompt、预计输出和缓冲，保留抢占回收与实际可写确认；不引申为共享已生成 KV 或生产尾延迟保证。
- **Ch32 `TRAIN-PPO`**：[从Token比率到Prefix与历史池](../../../../../books/part-04-training-system/32-ppo.md#从token比率到prefix与历史池)，M2PO 的 token 更新筛除段后、历史池切回 fresh 采样段前。`SF-2025-ARXIV-2503-14286` 原段保留整轨正负乘数及行为策略支持，明确乘数不等梯度比例，截断不保证无偏或无限重放安全。

本回执只验收上述三段的实际落书和两肩，不验收其他 Books 改动或 03-20 整日。仅追加本日独立记录，未改书稿、主稿、STATE 或索引，未加载 03-21。

## Hyper-Connections v3 重要修订

复核者：Codex（本日非作者）；仅签 03/20 日报 §3、§4 的具名修订及相应 Books 判断。

- **深审通过，不重复评分。** [03-19 官方 CS 原榜](https://web.archive.org/web/20250319094530id_/https://arxiv.org/list/cs/new)实解页头 Wednesday, 19 March 及 Replacement 全榜序 #679，栏目明写 `replaced` 且 HTML 链精确到 `2409.19606v3`，缓存哈希与 DISCOVERY 相同。归北京时间 03-19 公告；03-18 UTC 是提交，Seed 03-18 的同家族卡也不使此修订提早公开。
- **正文差额。** 独立读 [v2 §2/附录 B](https://arxiv.org/html/2409.19606v2#A2) 和 [v3 §2/附录 B](https://arxiv.org/html/2409.19606v3#A2)，以对应哈希缓存对照，§2 静态／动态混合、初始化和附录 B 的激活估算、可重算路径早已有。新增 Table 9 是 8 GPU 的 Memory (GB) 与每卡 micro-batch tokens：16,384 的 OLMo-1B 41.11→51.86、2,048 的 OLMo-7B 26.27→33.70、4,096 的 OLMoE-1B-7B 31.59→34.65（各自 baseline 对 DHC×4）。同一 OLMo-1B 配置 DHC×2 为 47.56 GB（+15.7%），SHC×4 为 51.85 GB；与 v2 的理论 activation 估算不是同一读数。总表支持「低子层 FLOPs 增量仍可伴显著显存增量」，不隔离重算、精度、GPU 型号、显存峰值或各 activation 项；不把不同模型/每卡 token 的百分比当作单因素因果，也不推线上 KV 或 SLO。
- **实际 §4 一处术语须同步：** [v3 附录 L Fig. 18](https://arxiv.org/html/2409.19606v3#A12.F18) 为 PTB 对照的 **训练损失曲线**（EMA 0.99），不是「验证曲线」；v2 §3.2/§4.5 已有 PTB 关系与观察，不因新增图便宣布新并行机制、不同拓扑同预算或等墙钟收益。上述用词修正不重开证据。
- **Books：已有覆盖。** 实读 `MODEL-TRANSFORMER-LAYER` [Ch17「多流混合还要保留哪些几何约束」](../../../../../books/part-02-model/17-transformer-layer.md#多流混合还要保留哪些几何约束)（689 行起），正文分别定义 `H_pre/H_res/H_post`、carry 的几何与完整 Jacobian，并明确多流状态的访存、重算成本不能靠子层 FLOPs 代替。该长期命题已在；可把 §3 从暂缓同步为「深入完成／已有覆盖」，精确 Table 9 对照留报告，不新增 Books。

## NeMo Curator 表外准入及标准证据

- **准入与窗口：2+2+2=6，标准证据通过。** [NVIDIA 当期原样回放](https://web.archive.org/web/20250319170127id_/https://developer.nvidia.com/blog/petabyte-scale-video-processing-with-nvidia-nemo-curator-on-nvidia-dgx-cloud/)缓存 221,675 解包字节，SHA-256 `23c91609423d0f6132af2507d9170675b611fe8d39c6c42befc943fe9bd42c41`；原样页 published/modified 均为 03-18 19:22 UTC（分钟），[官网](https://developer.nvidia.com/blog/?p=97031)精确 published 03-18 19:22:51 UTC，即北京 03-19 03:22:51。快照虽在收窗后取得，实含初期正文，早于现页 03-20 的修改，故按本窗发布归属。可列 `表外：NVIDIA Technical Blog` 的具名项，不扩作 NVIDIA 全站覆盖。[01-07 早文](https://developer.nvidia.com/blog/accelerate-custom-video-foundation-model-pipelines-with-new-nvidia-nemo-framework-capabilities)已有 Ray streaming、按阶段 worker/异构资源均衡和 89× 整栈比较；当窗只记不同资源阶段可重叠的批／流配置对照，不算机制首发，也非 Video NeMo 的训练 loader/DiT 工作点。
- **标准证据的窄口径。** 初期原文 Figs. 1–2 对比分阶段中转至集群存储与内存流转，架构段写 Ray actor pool、阶段输入/输出队列和编排线程传对象引用，不等于实际 payload 零搬运。Fig. 5 的下载、分镜、裁切、转码按资源作用交错在不同视频上；Results 正文为每 GPU 处理一小时输入视频，batch 约 352 秒、streaming 约 195 秒（约 1.8×）。两管线一起改变落存储和重叠，不能拆成单独 autoscaler 或内核的因果收益。该工作点的硬件、编解码和输入分布细项、并发、重复及等成本/输出质量未完整披露；慢段、队列/内存压力和搬运仍计费。Fig. 6 的 89× 和 Fig. 7 的四节点 32 GPU worker 忙碌率是不同口径，后者不是 SM 利用率。不签生产 SLO、下游训练质量或实测复现。
- **Books：仅报告。** 实读 `TRAIN-DATA` [Ch27「输入流水的吞吐与顺序是不同合同」](../../../../../books/part-04-training-system/27-data.md#输入流水的吞吐与顺序是不同合同)（2067 行起），已区分整条异步多模态准备流水的观测吞吐与独立 stage 容量；并有 starvation/backpressure、固定配额回退、payload 物化与队列外占用分账。Curator 增量是旧机制在一个视频准备工作点的厂商测量，不改数据语义、顺序或下游训练合同，无需补书。此项可由作者新增 §2 表外范围与 §3/4 的正式候选投影，不表示该投影已经写入。

仅完成这两项，不签 03/20 整日，未写日报、Books、State 或其他日期。

## 后续七项标准证据与两个抽检

复核者：Codex（本日非作者）。仅检查北京 2025-03-19 窗口的 [七项新增作者证据](BOUNDED_EVIDENCE.md)、#96、#848 与下列来源边界。实读 [03-19 官方 CS 原榜](https://web.archive.org/web/20250319094530id_/https://arxiv.org/list/cs/new)解包原件（2,791,116 B；930 项），对应各榜位的完整题摘与缓存精确版本；七项均为当日 New v1，#848 是 Replacement，不另建家族。七项均同意 2+2+2=6、标准证据通过（按下列限定投影）、仅报告；没有书稿写入建议。

| 原榜／复核锚点 | 证据边界和 Books 处置 |
| --- | --- |
| New #57 [HRM v1 §§3–4](https://arxiv.org/html/2503.13551v1#S3) | 单步与相邻段的评分让后续修复可被同段看见；HNC 合并相邻 MCTS 节点另作自动标签代理。Table 3 是人工 PRM800K 标签训练的评分器、72B 策略、Bo16，PRM .588／HRM .800，**不归因 HNC**；Table 6 换 7B 策略，GSM8K Bo8 .858／.846 是非单调反侧，不与前表合并。`TRAIN-RLHF` Ch31「把终局反馈分解成过程信用」已分评分粒度、终局验收与验证开销，保有限对照，不另立通用分段规则。 |
| New #79 [UniFuture v1 §§4–5](https://arxiv.org/html/2503.13587v1#S4) | **同一 RGB 预训 AE 编码器及解码器共用，RGB/depth 各有 latent、输出与任务；不是各有一套解码器。** 单帧 RGB 测试输入；多尺度双向交互不等动作反事实。Table 5(a) FVD 114.4→99.9、AbsRel 9.677→8.936，不是等 FLOPs；Table 2 Vista 的深度列 `Unsupported`，报告零样本深度绝对值不能作组间改善。`MULTIMODAL-WORLD-MODELS` Ch25「World Model 应选择对控制充分的 Modality」已分观察预测与可执行状态，留这个 RGB/depth 设计点即可。 |
| New #92 [EgoTempo v1 §4](https://arxiv.org/html/2503.13646v1#S4) | 500 QA／365 clips／221 videos；有人工复核，筛选目的不是证明所有模型都必须看帧。Table 4 Gemini 1.5 Flash 的 1→16 帧平均 9.1→34.9，个别子类非单调；Table 5 的 S 确是**同一 U 取帧集打乱顺序**，1 名义 FPS 平均 39.1→32.3，R 是另一次随机采样，不能用 R 证时序；同帧集不等已测等时延，亦不可泛化所有模型。`PLATFORM-EVALUATION-SYSTEM` Ch66「视频评估先确认模态与时间信息是否必要」已明确同题文本、单帧与乱序对照。 |
| New #235 [F-16 v1 §§4–5](https://arxiv.org/html/2503.13956v1#S5) | 视觉编码逐帧付费，clip 内在送语言端之前对齐并聚合；记 pre/post **相对 modality aligner**，不是相对 LLM。Table 4 的 Video-MME 均值：1 FPS 62.3/62.9，16 FPS 60.8/65.0；Table 5 的 8 FPS trim/repeat 62.3/63.9 对 16 FPS 65.0。Fig. 3 另有受限推理计时并指向视觉前端瓶颈，不能说完全未测耗时，也不据它推生产并发或总能耗。`MULTIMODAL-REPRESENTATION` Ch23「帧预算、事件覆盖与补充读取」已将采集覆盖与消费预算分开。 |
| New #274 [LOS v1 §§3、5](https://arxiv.org/html/2503.14043v1#S5) | 每位置按概率／分数排序后保前 K，**牺牲词表 ID 跨位置对齐**；另加实际 token 概率及 rank encoding，再建模时间轴。Table 1 是 HD，Table 3 是 DCD 的 WikiMIA；§5.2 明示 WikiMIA 的 K=1000 预试不佳、Table 3 用全词表，不能用其优势背书普通 API 的小 top-k；§5.3 的 HD 零样本不足以超过简单基线，迁移微调仍有失败格。AUROC 只读群体区分。`PLATFORM-EVALUATION-SYSTEM` Ch66「训练污染、行为记忆与运行时泄漏是三份证据」和 detector 重校已有信号与真实归因分责。 |
| New #422 [Likra v1 §§2–4](https://arxiv.org/html/2503.14391v1#S2) | 两侧从同一基座独立训练，推理用 `log L+ − log L−` 对给定候选重排。Table 1 Mistral-7B-v0.1 ARC .5998/.6630/.8123 的末行是正负两侧合用；§4.1 的 Base-Likra 未做正例微调仍使用基座正侧打分，不是单负模型直接生成；§4.3 不相干负例也可帮，近错例在特定选择题更占优。`TRAIN-DPO` Ch34 的成对偏好和训练／候选排序分工不因该局部实验更改，训练与双侧评分各计成本。 |
| New #464 [Temporal Consistency v1 §§2–3](https://arxiv.org/html/2503.14495v1#S2) | 审核器读自己上一轮，跨审核器检查多数结论稳定及支持比例不下降，带迭代上限；稳定不授真值。Table 1 GPT-4o mini 的 ProcessBench 52.9/54.2/54.6/58.2、PRM800K 34.0/37.9/38.0/39.0 均是 **F1 (%)**。后三种用 5 个并行角色但投票、两轮 debate、最多 10 轮迭代不等调用／token／墙钟。`AGENT-REFLECTION` Ch80「Reflection 的停止条件需要 Typed Epistemic State」已把稳定、外部判据和预算分离。 |

- **New #96 [INPROVF v1 §VI Fig. 7/Table I、§VII](https://arxiv.org/html/2503.13660v1#S6)：退回“排除”，建议 2+2+2=6 窄准入。** 不是只调用已知 GR(1) 验证器：同 12 个仿真 violation 的作者消融中，保完整闭环 97.22%，无自然语言转述 55.56%，无形式反馈 72.22%（各 36 次、最多五轮），足以改变“形式反馈只用于终审还是也送回提议”的设计选择。传统合成基线和语言模型的算力路径不同，基线 5 次、变体 3 次，Fig. 7 的时延只统计成功运行且不含可复用的离线转述（Table I 单列）。只核这个有限条件下结构化失败反馈对修补成功率的反证；形式接受相对于输入抽象和约束，不证明真实机器人安全、普遍提速或迁移。作者按此窄范围补一项标准证据／Books 判断，不视作本回执擅自改候选数。
- **Replacement #848 [AdaLLaVA v1](https://arxiv.org/html/2503.10905v1)→[v2](https://arxiv.org/html/2503.10905v2)：普通修订排除通过。** 两个精确原件各 398,513 B、SHA 不同，重新解析 `article` 内标题、段落、公式、表行、图注并额外纳入图片 alt；398 个非空提取单元顺序完全相同。未作图片像素、外部实现或压缩包比对，不以不同哈希当重要修订；没有新预算条件或实质结果可收，不动旧 v1 日归属。

## Frontier Red Team 原归属保留

实际读 [历史正文](https://web.archive.org/web/20250319181000id_/https://www.anthropic.com/news/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team)和 [历史 News 目录](https://web.archive.org/web/20250321010933id_/https://www.anthropic.com/news) 的同 slug：两处 `publishedOn=2025-03-19T17:00:00.000Z`，即北京时间 **03-20 01:00**；前者 `_updatedAt=16:57:23Z` 不是开始公开的证明，18:10Z 回放也只给可见上界。[现页](https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team)界面为 Mar 19、原生 `publishedOn` 为日级 `2025-03-19`，JSON-LD 的 00:00Z 不能当同期时钟反证。实际 §3/§5 已保原行、原日期与既定计数口径，标争议／暂缓，不作本窗正面证据或 Books、不在相邻日报重收。只有同期窗内同 slug 实质正文、作者解释历史发布时间字段或明确归属调整授权才重开；不扩写红队内容。

## SOURCE_LIMITS 实读范围

- Google Publications 270,417 B 的近档实际有三张具名链接，与所列较早 arXiv 身份相合；卡片位置非日期。Meta Research 251,028 B 是 03-18 FAIR/Research 首页，不是当天可定日 Publications；两者都只签具体切片，不签历史 Research 全覆盖。
- DeepSeek 官方主页 94,436 B，实际八个固定研究项目锚（R1、V3、Coder V2、VL、V2、Coder、Math、LLM）；无逐日资讯栏。可同作者前序已核 API／具名 Releases 合读，不把固定导航或仓库有限发布记录当整站日索引。
- Seed 直接解析两文件 `sub_article_list`，分别 15／17 项；北京 03-19 均无同日卡。论文两侧 ID 186 Hyper-Connections（03-18）与 ID 216 Multi-Reward（03-20）；技术相邻 03-12／04-14，覆盖限这两段，不证软件仓零发布或论文精确改版时间。
- 实读可用性 JSON 的智谱／百度／MiniMax 分别定位 2026-06-28／2025-06-30／2026-06-01，均非本窗。智谱日志可见下界 09-30；百度 10,727 B 的 ERNIE Blog 是六月正文切片；MiniMax 126,909 B 原件是 01-15 MiniMax-01，不是目标月 Blog 原档。继续按各自的同期目录或具名原件定点重开，不作无遗漏断言；未重试平台限流。

结论：仅签本批七项和以上有界处置；#96 退回排除、#848 维持排除，Frontier 归属及计数不动。不签整日，不改日报、Books、State 或其他日。

## #96 INPROVF 正式证据与仅报告

复核者：Codex（本日非作者）。**通过：2+2+2=6，标准完成／仅报告。** 只签[改判后的正式稿](BOUNDED_EVIDENCE.md#inprovf-复核改判的标准证据)，不重开其他已签项；此前的具名排除只留历史。

- 精确 v1 [§V-D](https://arxiv.org/html/2503.13660v1#S5.SS4) 的实质增量是验证失败后，把形式分析形成的分类信息转述给提议者，不取消 GR(1) 的独立接受条件。实读 [§VI Fig. 7／Table I](https://arxiv.org/html/2503.13660v1#S6)：4 个仿真场景、12 个 violation、每个变体 3 个试次，三组 35/36、20/36、26/36 分别对应完整、无自然语言转述、无形式反馈。`no-feedback` 仍迭代提议，不是把独立形式终审去掉。投影用“至多五轮反馈迭代”，不等总共只生成五次。Fig. 7 的运行时间只读成功试次，离线转述从 Fig. 7 拆到 Table I；传统基线每 violation 5 个试次，CPU 实现与语言服务不同，作者 §VII 亦明示比较限制。局部修补成功率对照不作通用提速或执行授权。
- 只说候选在给定抽象与约束中通过可实现性／验证检查，不用“授权”代指现实执行。实读 `MULTIMODAL-EMBODIED-VLA` [Ch26「闭环主干」](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环主干)及 runtime assurance 段，已有高层提议、低层控制、执行观测与安全包络的不同责任；`AGENT-REFLECTION` [Ch80「继续反思是否值得」](../../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值)已有结构化失败、外部证据和停止预算的分离。此项新增价值是有限仿真的消融，不提供可迁移错误编码、真实物理保证或需改写的长期约束，故仅报告，不新增 Books。整日终验待作者通知八项已实际投影。

## 03/20 整日非作者终验

复核者：Codex（本日非作者）

结论：通过

- **日期、证据与实际投影。** 限北京 2025-03-19（UTC `[03-18 16:00, 03-19 16:00)`）。实稿 §3 23 个唯一条目与 §4 标题、精确 URL 成对，22 项正面为 15 标准、7 深入，另 1 项争议／暂缓。末批八项逐条对实稿，#96 已是 6 分、标准完成／仅报告，三组消融、成功试次计时及给定抽象边界都在；“最多五轮”指反馈迭代。其余七项已同步各自限定，包括 HRM 不将人工标签表归给 HNC、UniFuture 同一编解码器、EgoTempo 同帧乱序、F-16 对齐器前后、LOS 的 WikiMIA 全词表、Likra 基座正侧、Temporal Consistency 的 F1 与不等调用预算。[Harvey 五项回执](INDEPENDENT_HARVEY.md)所点 GR00T 表 1／2／3 分账、ADMM 定理／印式未闭合界限、MoonCast 两种人口与反侧均已体现在 §4；ADMM 只报机制和受限观察，不把未闭部分签成已证。Hyper-Connections 精确 v3 显存差额不重复评分，PTB 已写训练损失；Curator 只留初期批／流工作点。
- **筛选与来源。** 复用当日官榜 471 New／82 Cross／377 Replacement、主题检索与 Cross 标题补读，只对已选和具名信号核必要证据，未逐项验收 930 条。代表排除复用 #24／#33，#96 经反证改判而非普遍放宽，#848 独立两版差额检查关闭；DAPO 在先同核正文不加一项，未重请求已限流端点。重解析 OpenAI 原 RSS 1,434 条，本窗零，左右为 03-18 10:00Z 与 03-20 11:00Z；Research 两份有效原档至可见夹窗。Qwen／Moonshot 限官目录夹窗与具名 Releases，Seed 限两段实取数组与具名材料；vLLM、GR00T、Curator 仅对应发布，不作厂商全站覆盖。未发现仍可执行的具名常规待办；未查题目、软件提交和历史目录不能外推为零。
- **Books。** 22 项为 3 整合、2 已有覆盖、17 仅报告。复用 [三处实际 POST](#03-20-三段实际落书-post)，本次相应标记在 Ch56 CacheOPT、Ch32 TOPR、Ch50 vLLM 各恰一次；GR00T 的 Ch26 和 Hyper-Connections 的 Ch17 保具体已有覆盖，不为这批再写书。
- **本窗终态保留项。** Frontier Red Team 两个同期载体明确北京 03-20、现页只给日级标签；按授权不移动旧归属与原行、不在相邻日重收，保持争议／暂缓并排除在 22 项正面之外。由当日作者同步时可在 §4 段首亦明写“以下为历史留档，不作本窗证据”，与实际 §3／§5 一致。只以可定日的同期同 slug 正文、原作者时钟澄清或归属调整授权重开。其余 Google／Meta／DeepSeek、智谱／百度／MiniMax 等历史范围限 [SOURCE_LIMITS](SOURCE_LIMITS.md) 实读切片，只在对应同期目录或具名正式原件到达时重开；混元只在用户恢复授权后重开。以上不用于正面证据、Books 或无遗漏断言。
- 实跑 `python3 -B scripts/validate_research.py --report papers/2025/03/20/README.md`，1 份 V3 通过。由作者同步 §1／§5／§6 与状态；本次只追加独立回执，未改日报、Books、State、索引或候选日期。
