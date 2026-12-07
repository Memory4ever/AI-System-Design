# 2025-07-24 Daily：Hume 独立复核

复核者：Hume（非日报及 Books 作者）。仅 2025-07-23 BJT。复用[八项独立证据](INDEPENDENT_EVIDENCE_20261123.md)、[STWeaver 实际 POST](BOOKS_POST_20261123.md)及[后批准入](INDEPENDENT_TAIL_20261123.md)，不重取上述证据。只写本页，不改日报、来源作者文件、Books 或 State；混元不发请求，不用 Catchup，不绕限制。安全只核防御和评价。

## Books 实际 PRE（2026-11-23 13:49 +08:00）

- **SpeLLM / Ch11：窄范围 PRE 可推进，不等作者实写或 POST。** 实读 [Ch11 Vocabulary 与序列长度](../../../../../books/part-02-model/11-tokenizer.md#vocabulary-与序列长度的系统权衡)的公式、前接 input ID 与后接 lifecycle；再读「输出粒度改变的是预测问题」现文，它讨论串行细分与更多步，不覆盖同 hidden state 并行多个位置、保持输入 embedding 词表。建议只在该小节首两段之后、CharBench 前增一个段落，把公式的共享词表说成常规基线，不改公式、不向 Ch12/Ch19/Serving 复制。正文可采用：输入仍查原 BPE 表，用固定数目的小字符头并行拼出下一输出候选，受字符集、位置上限、padding 和合法 token 映射约束，不是同时提交多个完整 token。拼串若不在旧词表，受限候选需原 token 级评分；高不确定或无法合法映射时回到完整 token head，不能把同 hidden state 各头的输出当原 token 概率。映射/重编码须和下一步实际输入 ID 一起验；候选搜索、全头驻留与回退、后续 token 步数、重新训练和按同文本、同质量核端到端成本，均不由投影缩小自动消失。
- **SpeLLM 必要原证通过。** [v1 §§2–5、7](https://arxiv.org/html/2507.16323v1) 与 Fig. 2–3：新增字符头，另适配最后五层 FFN；训练保留并更新 token head，§2.4 候选受限评分与 §5.3 完整 token head 的 entropy fallback 是两条。不能把字母表推广到任意 Unicode（§3.1 明示限制），长输出单位不一定一步保留原 BPE 边界。§2.2 与 §2.3 的 top-5/top-3 口径并不一致，因此拟文只写以教师候选作训练，不写固定 top-k。图 3 的 5.1% 是 500 个固定 100-token prompt 后、排除 prefill 的 99-token 解码取样的平均时间差；单算投影另为约 5,000 样本。GSM8K/摘要有质量反侧；不把成本试验当等文本同质量吞吐、同分布或无损。没有实际稿可签写后。
- **WGRAMMAR / Ch51：新增段落 PRE HOLD，建议已有覆盖。** 实读 [Ch51 Structured Generation](../../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) 的逐 token mask、KV 对齐、跳步，及后面的「偏好探索与约束执行开销」：在 STATIC 段与 scanner 段之间，现文已完整写固定部分预编译、变量 span 动态检查、跨 span token 的边界处理、编译/匹配与 cache identity、失配回在线 GCD。作者拟新增的主体与实际正文重叠；WGRAMMAR 的结构工厂与显式参数实例化可仅作报告内例证。全局 mask cache 的可复用对象不是请求变更中的状态；现有证据未建立通用传播预算或任意模板可复用。若作者提出一个不同的可核命题，限回这个 owner，须绑定同 tokenizer、模板结构/参数、匹配语义、状态推进和编译/实例化/缓存命中及失效成本；不把本稿往 Ch47 等处传播，不声称为 SGLang 实现。
- **WGRAMMAR 必要原证通过。** [v1 §§3–4、6](https://arxiv.org/html/2507.16768v1)，Table 1 新增开销、Fig. 5 端到端、Fig. 6 阶段分账。Outline 的无约束基线 TTFT 525.55ms，XGrammar/WGRAMMAR 新增 2747.83/10.93ms，端到端不是 250 倍；Reference-Lookup 离线 vs online 新增 TTFT 4.70 vs 4.17ms，新增 TPOT 0.50 vs 0.42ms，保明确反侧。A100 串行 vLLM-v1、按任务不同 Qwen2.5；手工模板和非贪婪语义的费用/保义还需另验，不能把受限 FSM 当通用 PDA 等价或并发 SLA。

## 后批必要证据：第一组（2026-11-23 13:51 +08:00）

| 原榜及原件 | 独立判断 |
| --- | --- |
| #145 [RealBench v1](https://arxiv.org/html/2507.16200v1#S3) | **通过，仅报告。** §§II–III、Tables III–IV、Fig. 4：100% 行覆盖是参考 RTL 的 testbench 运行覆盖，功能样例与对参考的形式等价分关。o1-preview 模块 13.3% formal@1，系统均未过，且只采一次，不能当其它模型 20 次估计或 pass@5。44.2% 是旧 RTLLMV2/GPT-4-Turbo 已过 testbench 的子集随后未过形式，不是 RealBench 全体。成本含综合与验证，规格意图不由此自动证真。 |
| #178 [ToFe v1](https://arxiv.org/html/2507.16260v1#S6) | **通过，仅报告。** §IV–VI、Table I：中间 stage 冻结 patch 并以近似残差恢复位置，末 stage 不配 approximator；预训练骨干初始化后仍联合训。LV-ViT-S 同 3.3 GFLOPs，ToFe vs IdleViT 为 81.9 vs 79.5 top-1、3265.1 vs 3365.7 imgs/s；RTX4090、batch 128、ImageNet-1K 100 次推理，不是单请求时延或 decoder-only KV 等价。 |
| #276 [ICR Probe v1](https://arxiv.org/html/2507.16488v1#S4) | **通过，仅报告。** §§3–5、Figs. 3–4/Table 1：单层 ICR 指标与跨层聚合的受训分类器分开；Qwen2.5/TriviaQA 的 0.7684 AUROC 低于 SAPLMA 0.8225。分域训练与跨域迁移矩阵不同，须有激活读取、标签和部署域下校准；对注意力/隐状态残差的相关性不等事实因果归属，也不签阻断阈值。 |
| #397 [RTL 变形 v1](https://arxiv.org/html/2507.16808v1#S4) | **通过，仅报告。** §III 测原始/变体输入的语义等价，不能归给所有模型优化输出；§IV Table I 同一 Yosys_org 归一基线下 GPT_mut 0.86/7.93/3.00 和 Yosys_mut 1.01/2.93/1.00 分别是时延/面积/功耗。不能用单项最低时延判全胜，非跨技术综合最优或实硅验证。 |

## 后批必要证据：第二组及 #730（2026-11-23 13:54 +08:00）

| 原榜及原件 | 独立判断 |
| --- | --- |
| #385 [Cooling Matters v1](https://arxiv.org/html/2507.16781v1#S5) | **通过，仅报告。** §§IV–V，Tables I/II：Mistral-7B-v0.3 各 8×H100、4.42% 可训，液／风 2702.03/2721.13s，GPU 合计 3503/3658W，节点 5051/6135W。两套节点 CPU 分别 EPYC 9474F/9534，不能归因冷却单项；X-CLIP 节点差更小，GPU Burn 是另外的合成负载，不代训练或集群设施开销。 |
| #264 [公司策略 Guard v1](https://arxiv.org/html/2507.16459v1) | **防御性证据通过，仅报告。** §3 的构建期规则与动作前检查是独立批准位置；§7 明示没发起本应执行的工具是未覆盖情形。§8.3 Table 5 是 22 类/220 实例中 14 类、100 实例、217 次发警，既非事实违规计数也不是误拒率；两个 reflection 对照只提示不封锁，不能把差当阻止真实违规归因。只保权限、覆盖与误拒边界。 |
| #386 [任务校准 QAT v1](https://arxiv.org/html/2507.16782v1#S3.SS3) | **通过，仅报告。** §3/Appendix C Table 12：合成样本目标和检测蒸馏恢复分责；YOLOv11s、COCO、各 512 张合成图、W4A8 的 ZeroQ/Ours，PTQ 11.3/11.2，QAT 37.9/41.2，均是 mAP，不混 mAP50。固定该量化设置的结果无证单独合成、任意位宽或等硬件部署收益，也不是隐私证明。 |
| #176 [视觉鲁棒监督 v1](https://arxiv.org/html/2507.16257v1) | **防御性证据通过，仅报告。** §4 Table 3 的同框架标签／描述比较：16 个零样本平均 clean 49.7→51.6、robust 23.3→25.8；训练源 ImageNet 58.0→51.9、26.9→19.6 都退。不同描述教师、源/测试分布和测试协议限定采用，不能把零样本评测等同数据从未见或生产防护；不取攻击设置或样例。 |
| #14 [ARC-AGI 组合留出 v1](https://arxiv.org/html/2507.15877v1) | **通过，仅报告。** Experiments #1–2，Tables 4–5：14 训练任务与 7 种新组合，每 OOD 任务 10 实例；部分增广会把组合拉回训练分布，需分表。三分钟为每个实例名义预算，GridCoder 2/TTFT 平均 80/10%，第 7 任务 GridCoder 2/AlphaEvolve 50/100%。专用 DSL、预训练、增广与运行接口不同，不是同能力/算量的算法排名或对 TTFT 的普遍否定。 |
| #730 [GUI-G² v2](https://arxiv.org/html/2507.15846v2) | **重要修订通过，仅报告，不另计家族分。** [旧 v1](https://arxiv.org/html/2507.15846v1) 的表首三格空；v2 补 98.6/85.8/96.4，可在 [GUI-G1 v1 Table 4](https://arxiv.org/html/2505.15810v1#S4) 逐列定位 Mobile/Text、Mobile/Icon、Desktop/Text。第一和第三格已有基线领先；均值 90.3 对 92.0 不变，GUI-G1 的 SSv2 数仍缺。没有把补表看成新实跑，不能据缺值签失败。 |

本日后批 11 个 New 的必要证据及 #730 已逐项核完；其中两项 Books 独立意见见 PRE 段。首批八项及 STWeaver POST 原回执仍有效。

## 日榜覆盖、普通分层与高信号（2026-11-23 14:02 +08:00）

- 从实际本日[官方归档](https://web.archive.org/web/20250723123529id_/https://arxiv.org/list/cs/new)已保存原响应取 Memento 07-23 12:35:29Z、HTTP 200、页头 Wednesday 23 July 2025，2,342,385 bytes、SHA-256 与来源账一致；复算连续 403 New / 54 Cross / 310 Replacement、767 唯一 ID。复用作者四个 Advance Search 的有界页末，实际返回/交集分别 0/0、4/1、3/1、2/0；提交日检索不是公告归属，空组未找回 #182，不能用来替代原榜或证明漏项为零。只定点核本日和栏目，不重拉首八。
- 普通分层：在已独核 #58/#360/#398 之外，从原榜逐一读剩下五个完整题摘：#133 是 FPGA 路径规划 QP；#281 是农业机构领域的 Agent/RAG 工具组装；Cross #409 有真实设备数据但任务和比较为专域 CNN→SNN；#230 为图像滤波器近似硬件代理，未给模型运行的质量和成本；#242 扩大多跳视觉题，未隔离视觉取证、外部知识与问答难度。#230/#242 的精确 abs 工具 Cache miss，仍有本日原榜题摘支撑普通筛选，不宣称取得其独立正文。样本合计 8/8，加首批另有 4 个已有代表排除；均非全榜复审。
- #663 [Gemini v3](https://arxiv.org/html/2507.06261v3)→[v4](https://arxiv.org/html/2507.06261v4) 两版直取 HTTP 200，独立按文档结构归一比较：239 对含摘要文本段仅贡献者名单一段有差，137 个表行、98 个参考条目及章节标题相同。只签所核对象的非技术修订排除，不签全部图、制品或行为相同。#696 [物理 Transformer v1](https://arxiv.org/html/2507.13354v1)→[v2](https://arxiv.org/html/2507.13354v2) 核附录完全正扩张及参考：序列系数改按长度显式求和，核心仍是存在性，没有相关执行硬件、复杂度或训练代价的新证据。签本项目排除，不签公式逐字相同或证明正确。
- 追加定点更正：#521 [LLC v1](https://arxiv.org/html/2410.14003v1)→[v2](https://arxiv.org/html/2410.14003v2) 的 Fig. 11 是真实实验口径纠正：两 bank/四 bank 改为等总容量。Disparity 四 bank 全 bank/分 bank 的 slowdown 从 2.33/1.38 改为 1.85/1.28（相对各版无监管实验），方向保留、数字变化。工作负载是 BOOM CPU 的传统视觉/编译和通用 SPEC，不是 LLM GPU cache 或运行时发布；理由为范围排除，不记“无实质修订”。#637 为组合半 bandit 证明 Lemma 10 的修正，#741 是相关样本 ridge 回归定理陈述排字，#746 为函数域数学纠错；皆据本日公告的更正说明与具体命题范围关闭，不审全证明。原榜明示 #655 [2507.02903](https://arxiv.org/abs/2507.02903) v2、#681 [2507.09958](https://arxiv.org/abs/2507.09958) v4 由作者撤回，精确官网状态已核；只作资格排除，不评分、不用旧版。
- #134 本日 New 公告已证；实读 [ICML poster](https://icml.cc/virtual/2025/poster/46544) 与 [PMLR 同题](https://proceedings.mlr.press/v267/yu25g.html)身份和卷期，不用会议日期或目录上线替正文首公开。先前 OpenReview 的验证不重试或改走别的 forum 入口。保留可定日的历史公开正文/可读历史论坛这一明确外部条件，不计候选或普通排除。

### 三条可独立采用的狭义评价信号，待作者准入处置

以上初始 20 条报告分母不改。下列信号不是操作稿，不宜把受限机制排除扩大为对可分离证据的否定；也不由本回执擅改作者日报。只核表、评价与限制。

| 位置 | 独立处置建议 |
| --- | --- |
| #29 [HalMit v1](https://arxiv.org/html/2507.15903v1#S4.SS4) | **建议窄收为标准、仅报告。** §2 与 §4.4 Tables 1–2 给外部监测可利用的按 Agent/域划分的经验诊断，不需要内部激活，且纽约话题中 SelfCheckGPT 胜出。标签是词面匹配的代理，不是事实金标；“泛化边界”是样本观察，不是保证。仅收按目标域构建有独立校准和反侧的黑盒预警，不收查询构造工作流、告警触发参数或直接阻断。 |
| #41 [推理预算与鲁棒性 v1](https://arxiv.org/html/2507.15974v1) | **建议窄收设计反证、仅报告。** Figs. 3–4 对最终输出与可观测中间轨迹使用不同风险事件，随预算的方向可反转；最终输出某些任务没有显著变化。可采“最终输出放行不能为另一个可见通道担保”，不能称严格同终点的因果翻转或统一预算阈值。未取诱导或复现细节。 |
| #392 [CAFT v1](https://arxiv.org/html/2507.16795v1#S5) | **建议只收可分离的良性 OOD 对照、仅报告。** §§5–6/Fig. 7 的 Gemma-2-2B 选择题有独立同分布留出（均至少 97%）以及拆掉伪相关后的 OOD；两种子空间选择对双选择题跨过 50% 的任务分别为 10/16 与 5/16，相关概念纠缠的任务仍失败。说明同分布准确不代表学到想要的规律，但不证通用任务效用/安全。§4.2 的保留目标不是正常生产效用；不采那个任务配方、操作、指标倍率或授权。 |

#196 仍仅公告身份与用户安全范围隔离，不打开受限机制；不以空白充普通排除或安全证据。

## 机构覆盖与日级停点（2026-11-23 14:06 +08:00）

已核作者 §2 的 14 日频来源及一项触发，来源“检查过”按实际子流理解。以下为本席实查与复用分界，不声称所有站点当日历史完整。

| 来源 | 独立子流复查／可执行停点 |
| --- | --- |
| OpenAI | 新实取 [07-23 12:06:04Z Research Index](https://web.archive.org/web/20250723120604id_/https://openai.com/research/index/) HTTP 200，解压后 257,647 bytes，标题确是 Research；可见 9 个时间字段，最近 07-22，没有 07-23。07-23 [DevDay 原公告](https://openai.com/index/announcing-devday-2025/)只通知注册与未来日程。比原精选回放多证 Index 首页，但只到 20:06 BJT、没有目标日末或完整子栏目；不可报整源无命中。 |
| Anthropic | 两个 07-23 具名原页均已读：[BFI 合作](https://www.anthropic.com/news/anthropic-partners-with-the-university-of-chicago-s-becker-friedman-institute-on-ai-economic)是经济学合作和访问，[政策回应](https://www.anthropic.com/news/thoughts-on-america-s-ai-action-plan)没有交付技术机制，维持范围/贡献排除。新定位 [本窗 Research 04:41:56Z](https://web.archive.org/web/20250723044156id_/https://www.anthropic.com/research)；正常请求读 Timeout、标准 web 不可读，不算找回正文，不再换入口。 |
| Google AI／Meta | 官方 [Google Research 七月 Blog](https://research.google/blog/2025/07/)实核 07-22／07-24 相邻；只关闭可见 Blog 切片。Google Publications、FAIR 历史目录沿用已试且落窗外的定位，只在存在目标日目录或可定窗具名原件时打开。Meta Engineering 精确日期与文章必要证据复用首八，不重扫。 |
| Qwen／DeepSeek／Moonshot | Qwen 只复用已独核的固定制品差额，非运行时或模型首发。DeepSeek 只认可作者已证的正式 API 日期切片。Kimi 新按本日请求 [官方 Blog 的历史定位](https://archive.org/wayback/available?url=https%3A%2F%2Fplatform.kimi.com%2Fblog&timestamp=20250723140000)，仅返回 2026-03-30 抓取，不打开或报零；还需具名当窗原件/历史目录。 |
| Seed／ERNIE | Seed 官方英文论文/Blog 的当年首个切片独立直取均 HTTP 200、18 条：论文 07-24／07-21，Blog 07-24／07-23／07-22；本日公告只证明比赛阶段结果，沿用作者原页区分不采技术归因的判断，不夸大整个论文流。ERNIE 中英 Research 原 HTML 独立直取 HTTP 200，各 19 日期记录、06-30／08-14 相邻，无当日目录条；不能替已限流的代码时间流。 |
| Z.ai／MiMo | 保留作者已实际结束的官方 Research 分页（Z.ai 最旧 12-07）与 MiMo 无日期论文目录；连同 ERNIE 的 GitHub 同窗 API 403 不能外推零提交。没有既可定窗且可正常取得的具体固定原件时，停在外部历史缺片，不改变权限或请求路径绕过。 |
| MiniMax | 07-23 [M1 on Together 原公告](https://www.minimax.io/news/minimax-m1-now-available-on-together-ai)支持托管可用性，不给新执行机制或等预算对照。新找到 [News 19:42:41Z](https://web.archive.org/web/20250723194241id_/https://www.minimax.io/news)，是窗后约四小时的实际 HTTP 200 回放，但仅返回目录壳，没有可审的文章链接和列表日期；不把 HTTP 成功写成历史技术流已闭。 |
| 混元／arXiv／OpenReview | 混元全渠道零请求；arXiv 有范围的原榜与四组检索，以及上节必要排除；实际触发的 OpenReview 仅 #134 原 forum 的日期判据，原验证不绕，poster/论文集不替。没有启动每周列表或另一个日期。 |

**结论：尚不签 DAY／FINAL。** 当前作者稿实际 20 行（18 arXiv＋2 机构，17 标准／3 深入）；独立后批 11＋#730 已核，复用首 8，可追到每一行；Books 原表 1 实际整合／17 仅报告／2 暂缓。STWeaver POST 仍有效；SpeLLM 只到窄 PRE，下一步实际写入后读回；WGRAMMAR 建议按已有覆盖关闭写书提议，作者稿仍未同步。实际可执行工作是处置 #29/#41/#392 的狭义准入、同步两项 Books 和日榜纠错/撤回排除。#134 和上述缺失历史流作为具名外部保留，不拿来支持完整覆盖。V3 机械校验已通过，但不代语义验收。
