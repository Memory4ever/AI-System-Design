# 2025-04-24 非作者回执：第二批准入与来源边界

复核者：Codex（本日非作者）。只核北京时间 2025-04-23，UTC `[2025-04-22T16:00Z, 2025-04-23T16:00Z)`；不重审首批 13 项、三处 POST 或其它日期。未用 Catchup；混元保持暂停。回执不是正式证据、Books 或整日签收。

## 第二批准入校准

独立解析[当日 CS 原榜实档](https://web.archive.org/web/20250423094601id_/https://arxiv.org/list/cs/new)的标题、榜位、ID 与相邻完整题摘。原件 2,089,731 B，SHA-256 `1a2b15e7656fc6f538f1a81d379a60620fc01f9097905412ec62be567f122b66`；实际页头 Wednesday, 23 April 2025，374 New／35 Cross／281 Replacement、690 个不同 ID。只在 [DISCOVERY 第二批](DISCOVERY.md#第二批准入与具名修订)指定位置复核，不把原榜当 690 项队列。

| 实际榜位与版本 | 非作者准入及必须保留的边界 |
| --- | --- |
| #13 `2504.15303v1` | **6，通过。** 离线部署配置按资源/预期吞吐搜索，线上分发再消费实例处理能力差异；不能把两种异构环境改善混报，也不把容量估计当全链实测。 |
| #33 `2504.15362v1` | **6，通过。** 可核多选题先由描述构造，短推理作为扩成长轨迹的支架；最终答案可核不等感知推理过程获独立验证。需对齐题集、监督来源和推理预算。 |
| #56 `2504.15415v1` | **5，通过。** 静图参照和视频动态需要共同消费，不是普通视频 QA；同一评测同时改变抽帧/分辨率/格式的结果不得当作已定位的架构瓶颈。 |
| #85 `2504.15473v1` | **6，通过。** 从预测性概念读出到在特定去噪阶段做干预，关系不止相关，但不授概念唯一因果或跨底座通用时段；保画质和层位反侧。 |
| #87 `2504.15475v1` | **7，通过。** [§4–5](https://arxiv.org/html/2504.15475v1#S4)的 Tunstall 界是每轮期望生成量，不是 GPU 墙钟；有限 k 时界会受字母表规模支配。实验序列 drafting 下 GSD 可胜、独立验收近似亦有反侧，不宣称换耦合处处更优。 |
| #89 `2504.15477v1` | **6，通过。** 实际是对 in-context 排序的项目相关性和位置加权，连接到所定义目标的无偏梯度估计；不把这个估计量解释为稀疏用户标签无偏、缺失偏好已还原或生成质量提升。 |
| #107 `2504.15517v1` | **5，通过。** 任务提示与任务关系图复用旧技能，以少量新任务示教降低增量适配负担；需分别核新任务获得与旧任务保持，不能用描述成功率批准真实持续安全。 |
| #108 `2504.15521v1` | **5，通过，仅独立人评对照信号。** 理由是本地与翻译评测对当地人评的一致度有可核对照，而不是目录数量。属相关性，不从组间差异认定翻译本身是因果或所有语种同向；须核两侧任务/语言人口。 |
| #125 `2504.15561v1` | **5，通过。** 扩展的是技能码本，另有任务共享/专属参数；与 #107 任务关系图独立。保技能增长、选择失配和旧任务再验成本。 |
| #159 `2504.15630v1` | **5，通过。** 选层依据是 V-usable 信息，干预的是中间表示，不是输出 logits 重排。层位探针与受限 QA 不给因果事实位置或无上下文时的同类收益。 |
| #190 `2504.15699v1` | **5，通过，仅防御评价。** 区分功能提示与待审核输入这两个角色；只核过滤准确/误拒与人口边界。模型判定不等物理动作授权或真实执行安全；不采有害样例、操作或复现。 |
| #194 `2504.15707v1` | **6，通过，纠错侧定点加深。** [图 2–4](https://arxiv.org/html/2504.15707v1#S4)实际重标同基准并改变 F1 排名，正负标签错误比例不同；不能把更正后改变的标签分布当等分母准确率，也不能据此说基准饱和已消失。 |
| #298 `2504.15932v1` | **6，通过。** 递归离散视觉 token 接到自回归推理，再以物理条件代理训练；变化是表示和训练选择，不把所测属性或生成分数当真实动力学、物理控制或未见条件保证。 |
| #352 `2504.16053v1` | **机制够 7 分，日期暂隔离。** 候选确为只对全局通道改变历史状态累积，不是加显式 KV。[ICLR 原件](https://proceedings.iclr.cc/paper_files/paper/2025/hash/ab5d50d269e52f8eed497062311ff173-Abstract-Conference.html)同作者同核心，公开日期未由会场标签限定；[具名 OpenReview note](https://openreview.net/forum?id=fMbLszVO1H)本次为验证页，未重试；作者项目现页无日期，作者仓公开 #1 为 04-30，不能替初次公开。保 arXiv 当日公告事实，但在厘清可能较早的同稿前不列为确定的本窗新首发；只由可定日的同稿原件重开。 |
| #366 `2504.16073v1` | **5，通过。** 单步提案的过程评分与末尾轨迹反思/重试是不同干预；保被测交互域和额外决策预算，不把汇总增益单归过程模型。 |
| #370 `2504.16080v1` | **6，通过。** 对已有生成的条件化纠错另有监督，区别重抽噪声或改提示；需对照各自的额外生成/判分与同等预算，不从组合结果承诺净提速。 |
| Cross #400 `2504.15722v1` | **5，通过。** ICL 前向替代重复拟合成本，但覆盖保证的对象是预测区间而非参数置信区间；交换性、校准分母与线性回归经验检验须分清，分布偏移结果不授一般保证。 |
| Cross #407 `2504.16000v1` | **5，通过。** DP 是线性头预训练及其邻接保护单位，理论权衡限线性回归 ICL；不等推理输入得到 DP 或真实服务不泄露。只看理论及模拟，不采任何隐私规避材料。 |

### 代表排除与具名版本

- #20 是手机惯性信号合成供位置分类；#46 比较专家/模型对特定任务的定义、最终是零样本分类；#63 验汽车需求追踪链接，未提供检索接口变化的跨域对照。#315 与 #371 是记忆分类/视频扩散综述，无新增机制对照。#304/#557/#564 不读取或采集操作材料，不由标题或安全标签裁定可采用结论。
- **#219 暂不收，原拟关闭理由需修正。** [精确 §3.2–4](https://arxiv.org/html/2504.15771v1#S3.SS2)确有按 claim 长度适配 512-token 容量、过滤非事实句与加权聚合的工程组合，不只“RAG+NLI”名字，也不能只因 Books 现有覆盖排除。公开 §3.2 组合在 RAGTruth 上正文报 0.72；0.83 包含额外切分/检索改动与专有 NLI，不能据整链归因动态证据预算，也未提供跨领域的匹配预算消融。承认此窄差额，暂不将其当新的通用融合决策。
- **#172 暂不收，不写“没有长视频机制”。** [精确 v1 §2 Temporal MultiDiffusion](https://arxiv.org/html/2504.15661v1)将重叠窗口在每个去噪步按位置聚合，是全局 latent 的分窗处理，不是独立短片最后拼接，也不是恒定状态流。原件给有限定性结果，未隔离融合策略、窗重叠与长度成本；没有同预算反侧就不把已有 MultiDiffusion 的任务迁移或“任意长度”计成新系统约束。
- **七个 Replacement 的本窗版本定位（仅定位，不签实质差额）：** #443 `2407.04615v2→v3`、#473 `2410.10783v2→v3`、#475 `2410.13828v1→v2`、#476 `2410.14669v2→v3`、#479 `2410.19503v1→v2`、#507 `2412.12639v2→v3`、#575 `2503.18869v2→v3`。以本日 Replacement 位置结合各官方提交史定版本，不用今日最新版替代；作者尚未给逐项实质差额，不先签修订、也不把潜在待核项当已关闭。

## 机构来源有界回读

- **OpenAI：RSS／Research Index 实际范围通过。** 重算原 RSS 1,435 条：本窗唯一条为 [gpt-image-1 Images API](https://openai.com/index/image-generation-api/) `04-23 10:00Z`（北京 18:00），04-22 Speak 与 04-24 Business 在两侧。官文明确是原有图像模型延伸到 API，不是模型首发。[04-21 Index](https://web.archive.org/web/20250421005731id_/https://openai.com/research/index/)重新取得 238,276 B，[04-24 晚档](https://web.archive.org/web/20250424225417id_/https://openai.com/research/index/)的解包体 **238,747 B**，与 SOURCES SHA-256 `2496a4f25d733ebd7b1e21e35fc75e89a935ae32624d0368a95fa41f98d0de0a` 一致。两页均有九张真卡，最晚卡的日期标签仍是 04-16。SOURCES 的 42,878 B 若指压缩传输量须与解包哈希分开，不混用正文/资产更新时间作为新卡。
- **Anthropic：原先不同路不能互作夹窗，本次补到两组同路。** Research 现实读 [04-22 19:30:11Z](https://web.archive.org/web/20250422193011id_/https://www.anthropic.com/research) 与 [04-26 01:09:44Z](https://web.archive.org/web/20250426010944id_/https://www.anthropic.com/research)（365,119／366,392 B）；可见相邻 `publishedOn` 为 Values in the Wild 的 04-21 11:50Z 和后条 04-24 10:59Z，均窗外。News 实读 [04-22 19:30:11Z](https://web.archive.org/web/20250422193011id_/https://www.anthropic.com/news) 与 [04-24 00:11:19Z](https://web.archive.org/web/20250424001119id_/https://www.anthropic.com/news)（583,607／587,177 B），后档明确给同一治理条目 `publishedOn=04-23T15:05:00.000Z`（北京 23:05）；[正文](https://www.anthropic.com/news/detecting-and-countering-malicious-uses-of-claude-march-2025)的午夜序列化字段与报告的观察月份不作发布钟点。沿既有防守治理范围排除，不采用有害材料；Engineering 历史页只见 04-18 指南、03-20 Think tool，不拿编辑指南替一项新发布机制。三路仅签可见范围。
- **Google：DeepMind／Blog 通过有限范围，Google Research Publications 仍受阻。** 实取 [DeepMind 04-25 08:33:19Z Research](https://web.archive.org/web/20250425083319id_/https://deepmind.google/research/)的 126,233 B 真实页，保 04-17 Flash 与 04-24 Music 邻卡，不转继发文为本窗事件。[Mobility AI 原文](https://research.google/blog/introducing-mobility-ai-advancing-urban-transportation/) 04-23 为交通仿真/政策工具应用，2026-01-15 只是演示视频变更，未形成在本项目主线内的新增基础模型机制。另定点解析 [Pubs 04-20](https://web.archive.org/web/20250420190901id_/https://research.google/pubs/)、[04-25](https://web.archive.org/web/20250425214620id_/https://research.google/pubs/)、[04-27](https://web.archive.org/web/20250427075446id_/https://research.google/pubs/) 三实页：各 15 真卡和 86 个无链接占位，前两档交集 2、后两档交集 8；真卡存在但均非本窗带日目录，不记零，待当期带日原件或具名正文才重开。
- **Meta / FAIR：限具名和可见目录，历史根仍受阻。** 同筛选 p9/p8 的已取 Publications HTML 分别见 04-17／04-25 日期，不能当同期日历。重取 [04-15 Research 原档](https://web.archive.org/web/20250415053738id_/https://ai.meta.com/research/)（293,748 B），是项目精选，不是本窗逐日列表。[Litmos 原文](https://ai.meta.com/blog/litmos-llama-intuitive-corporate-learning/)确为日级 04-23，用现成 Llama 配 RAG 做企业课程服务；存在客户自述对比，但无公开可归因的受控条件，维持排除。保留研究根外部缺口。
- **Qwen／Moonshot／Seed：各自有限切片通过。** Qwen p2 末 Qwen3、p3 首 QVQ-Max，界限 04-29／03-28。Kimi Blog 实数 26 个文章链接，平台日志 04-07／05-06 只签平台；两 Kimi-VL 托管历史重新取回并按 UTC 精算，Thinking 21 项、Instruct 23 项，本窗均 0 次提交，不涵盖组织或发行。Seed 原 JSON 实数论文 token40 19／博客 token0 17，按北京复算论文 04-22 Prompting Depth Anything→04-24 代码编辑无本窗卡；04-23 ICLR 参会通知是会议安排，不当作论文重新公开，不触发全会扫描。
- **DeepSeek／Z.ai／ERNIE／MiniMax：历史目录不能闭作零。** DeepSeek API 03-24→05-28；直核 V3/R1 各自的 06-27 GitHub Releases 是归档/DOI 用途，不是本窗模型或论文时钟，历史 Research 仍缺。Z.ai 官方版本说明最早所见 09-30，指定 CDX 无条目不等官方从未发布。ERNIE 06-30 旧档实为 ERNIE 4.5 单项精选，04-25 云官文只能关该事件。MiniMax EN/CN/Agent 的目标历史 CDX 结果空，04-02 Speech-02 只能关具名旧材；现路由不能还原本窗。只用同窗具名原件或真实历史表重开，不重复有平台限制的请求。
- **MiMo／混元。** 独立确认所引 [MiMo-7B-RL 元数据](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-RL)为 `04-29T23:48:55Z`（北京 04-30 07:48:55）；不要误用 Base 的 `23:41:27Z` 或把仓建档当首发时钟。所核首代资产在窗后，只签该线，不作小米全源判断。混元未访问、不替代，按用户恢复授权才重开。
- **触发来源。** TensorRT-LLM 官方 rc0 实页重核真实标签和 `04-23T15:42:36Z`（北京时间 23:42:36），只签预发布工件；原 API 403 不重试。另因 #352 实际触发 `SRC-OPENREVIEW`，应在 §2 单列“受阻”，只指具名 note 验证页与潜在早稿归属，不用未读论坛作正面证据。

**交作者：** 可同步 Anthropic 同路夹窗和 News 的原始时标、OpenAI 压缩/解包口径、Google 真卡终态、`SRC-OPENREVIEW` 新触发以及 §2 arXiv 的首批陈述（首批已通过，不写“待独立准入”）。来源只签实际范围；历史保留项不用于正面证据、Books 或无遗漏断言。第二批的正面准入不等正式证据；本回执不签 DAY。

## 七对实际修订：独立回读

已消费 [作者的七对差分](REPLACEMENTS.md)，独立取回固定前后 14 份 HTML，针对实际变化核正文、标注/量尺、表与反侧。下列六项是实质修订（不重复评分），一项关闭；不重跑任一家族以前的日报，不改 Books。

- **#575 v2→v3：重要纠错，正式通过，仅报告。** [v2 摘要及 §IV Table IV](https://arxiv.org/html/2503.18869v2#S4.T4)仍为 4 GHz、32 lanes、约 8 TB/s；[v3 PDF p.1/p.8](https://arxiv.org/pdf/2503.18869v3)和[v3 HTML Table IV](https://arxiv.org/html/2503.18869v3#S4.T4)相互确认 2 GHz、32 lanes、约 2 TB/s，最大行总面积约 5.69 mm²，明确为硬件模拟/综合，不是新实机。特别注意：[精确 v3 abs 元数据页](https://arxiv.org/abs/2503.18869v3)仍写旧 4 GHz/8 TB/s；不得用摘要页覆盖 PDF/HTML 版本正文。Table IV 的新版总功耗列约为按同表单 lane 口径乘 32 的十分之一，不能据此选择哪一列或修小数点，两列均不引用。压缩率、DRAMSim3 与综合逻辑量尺不串成端到端 GPU 证据；Ch45/54 窄搜同 ID 与被更正组合数值均无命中。03-29 v2 记录不动。
- **#443 v2→v3：重要修订，正式通过，仅报告。** v2 已用 ARM 对同一前缀一次 scorer 前向；v3 改称 RAD-Q。实质新增 [App. C.3/Table 2](https://arxiv.org/html/2407.04615v3#A3.T2) 的矩阵补全近似误差，rank 0 是零矩阵基准（MSE 0.046/0.49），rank 255 为 0.000034/0.00034；表注还说为一次出现的上下文预留一秩。写“受测稀疏矩阵的拟合误差”，不是数学上界、任意候选排序或部署速度证明。旧图中的既有收益不重算，也不从两个任务推广通用控制配方。
- **#473 v2→v3：重要修订，正式通过；改正‘新表’的表述。** [v2](https://arxiv.org/html/2410.10783v2#A1.T5) 已有 Tables 5–7，并已有静态任务比较、人工集分数及 Table 2 的平均绝对差 2.336/2.105。[v3](https://arxiv.org/html/2410.10783v3#A1.T5) Table 5 不是新增表，实质更正 Idefics2 的静态平均名次 12→13，LiveXiv 名次仍 12，差值 0→1；Tables 6–7 新增的是人工核集的名次和变化列，旧分数基本不变。VQA InternVL2-8B 数值 61.558→66.154 早已有，v3 可确认排名 3→3；TQA 另有提升分数但名次下降的例证。新列令“全局平均差小不能替个体排序验收”可查，不证明新题未被训练看过或全部模型排序稳定。仅报告。
- **#475 v1→v2：重要修订，正式通过，仅报告。** [v1 Fig. 5](https://arxiv.org/html/2410.13828v1#A3.F5) 为 Llama-3 8B 单基座/多方法，移到 v2 Fig. 6；[v2 Fig. 5](https://arxiv.org/html/2410.13828v2#A4.F5) 实增 DPO 的 Llama3.1-8B、Llama3.2-3B、Mistral-7B、Gemma2-9B 在 **TL;DR 与 UltraFeedback 两套**评价分割上的平均轨迹。条件化证据扩展不是新损失，两条绝对 log probability 可同向不等 margin 未变；不从有限底座认定普遍梯度规律或两种缓解方案更好。
- **#476 v2→v3：重要修订，正式通过，仅报告。** 精确 [v3 Table 1](https://arxiv.org/html/2410.14669v3#S4.T1) 模型从 53 增至 55；新两行 G-Acc 47.3/55.1，GPT-4o 39.6、人工 92.1 与 v2 一致。只是评价覆盖扩张，不是新数据构造；人工与当前最高相差 37.0 个百分点，不引用正文图注模糊的“30% behind”叙述，也不混用 Q/I/G-Acc。
- **#479 v1→v2：重要修订，正式通过，仅报告。** v1 Table 5 是案例，[v2 Table 5](https://arxiv.org/html/2410.19503v2#A2.T5)是新增的质量/训练预算对照。**时间以 GKD=1× 为分母，SelfInst/S-NI 的 ROUGE-L 增益以 KD 为参照。** SWITCH 1.84× 与 +2.1/+3.8，DistiLLM 0.64× 与 +1.7/+3.4；不可把质量增益称为相对 GKD，或把训练比较当推理延迟。选择性教师介入已在 v1，非本次新增机制。
- **#507 v2→v3：关闭为非实质论文修订。** 独立比较 [v2](https://arxiv.org/html/2412.12639v2) 与 [v3](https://arxiv.org/html/2412.12639v3) 的五张可见表，内容相同；可规范化正文/图题的差额集中在摘要。差额**并非纯排版**：新摘要增加一句作者仓公开代码链接声明；两版原有候选树、无损口径及数字不变。没有对该仓首次公开工件、实质机制或新性能证据的可定日记录，不作为本篇技术修订或新家族；若以后有实际具名代码发布只定点查该工件。

本段仅签已比对的修订与关闭决定。第二批新入仍由作者正式审阅；整日、Books 及任何其它日期未修改、未签。

## 第二批十八项：作者正式证据回读

只复核 [BATCH2_EVIDENCE](BATCH2_EVIDENCE.md) 的 18 个精确 v1，必要正文、量尺、反侧和现有 Books 论点；沿用既有准入及日期，不重查 SOURCES、七对修订或首批。**17 项的中心证据与「仅报告」处置成立，投影使用以下校正后的口径；#352 只签条件化技术读法，日期仍隔离、不投影。** 未核实现或复现实验，不签 DAY。

### 运行时与概率

- **#13 异构推理，6，标准通过。** [§§3–5.3](https://arxiv.org/html/2504.15303v1#S4)：离线搜索是 profile 与资源/内存约束下的实例组合，线上用预测输出长、KV 使用率及未完成 work 路由，不是已知真实完工钟点。§5.2 在同一台 8×V100 以不同 TP 运行 Llama-3-8B，24 req/s 的 +122.5% 相对普通 RR；**同一负载及无限到达时加权 RR 吞吐最高**，所提方法在 8／16 req/s 才最高。§5.3 的 V100+A800、14B、16 req/s 是另一账。[Ch56 L574](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L574)已有 placement 与 routing 分责及 profile 漂移，不从这组补通用权重。
- **#87 Exponential Races，7，深入通过。** [§§3–6/Thm. 4.1/Fig. 3](https://arxiv.org/html/2504.15475v1#S4)：耦合的 exactness、给定长度预算的树扩张、以 Markov 假设刻画的每轮期望生成量是三笔账。Thm. 4.1 的量按原文写 **expected number of generated tokens**，不要改名为纯接受草稿长度；作者近似 `R` 为 0 阶，序列 drafting 的实测高过该估计，同时 GSD 在该策略可优于 ERSD。小 k 的上界受字母表主导；8 张 A6000 的整组实验耗时 140 小时墙钟，不能换成单轮提速。[Ch48 L201](../../../../../books/part-05-inference-system/48-speculative-decoding.md#L201)已分 accepted progress、纠正/bonus 与端到端成本；保论文的有界树模型，不移植为服务阈值。
- **#352 LongMamba，7 分技术内容读回；日期仍保留。** [§§5–6、App. C](https://arxiv.org/html/2504.16053v1#S5)：离线用训练域样本定长程通道及阈值，线上只过滤这些通道累积的 token；扩大可用范围不是扩大显式 KV。RULER 对应 16k 7.00→31.58、32k 2.72→13.83 可回查；App. C 的至多 4.5% 是作者批一 prefill 的平均额外耗时，非单配置上界或端到端延迟。[Ch22 L752](../../../../../books/part-02-model/22-long-context.md#L752)已经区分有界状态、历史可寻址及回读质量。不投影、不用作 Books 正面证据，不解封前批的日期保留。
- **Cross #400 ICL Conformal，5，标准通过。** [§2.3 与 App. A.2–A.4](https://arxiv.org/html/2504.15722v1#S2.SS3)非因果、置换一致的打分加样本交换性，支持理想 full conformal 的边际覆盖。实际每个候选标签构造扩展输入，可向量化／组成批次，不是全网格只付单个样本的计算；有限搜索域和网格近似不继承连续集合的无条件保证。§3 只保合成线性回归相对 ridge 的经验覆盖及区间差异。[Ch66 L1505](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L1505)已分预测集合、假设、网格/支持和域移，保此实现对照。
- **Cross #407 Private ICL，5，标准通过。** [§§3–4、§6.1/App. B.1](https://arxiv.org/html/2504.16000v1#S3)定义的相邻单位是替换一个**训练 prompt**，概率对训练机制随机性；线性注意力、回归和受限效用界并不保证推理输入隐私。低维实验每次用 500 held-out prompts，另重复 500 次；两个 500 不是同一分母，也不是实际服务负载。[Ch72 L1504](../../../../../books/part-06-ai-infrastructure/72-security.md#L1504)已按保护单位、训练或发布机制分责，只保训练预算与风险的局部取舍；未读或采用规避材料。

### 数据、偏好与评价

- **#33 LongPerceptualThoughts，6，标准通过。** [§2.3–2.4/Table 1–2](https://arxiv.org/html/2504.15362v1#S2.SS3)：学生同系 VLM先得短前缀，再由教师用密集描述扩展；DPO 可保共同失败前缀下的成功后续与早停错答对照。可核最终选择不验证过程因果。V* 在 SFT→SFT+DPO 为 60.53→60.31，不能用五项均值或文本 MMLU-Pro 掩盖；[Ch29 L1357](../../../../../books/part-04-training-system/29-sft.md#L1357)已分局部前缀复用、outcome 与真实视觉依赖，不从合成轨迹反推出独立过程真值。
- **#56 IV-Bench，5，标准通过。** [§2.3、§4/Tables 1–3](https://arxiv.org/html/2504.15415v1#S4)实际为 2,585 个图文查询、967 视频，图作外部参照，不是独立的 2,585 条视频。最高总体 28.9% 属原表任务，固定 32 帧的空间实验从 144p→240p 只改善六个模型中的两个；合成格式适配不单独消除此差距。[Ch23 L2458](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2458)已有输入配置与实际证据消费分验，保联合视觉任务反例，非普适帧数规则。
- **#89 IRPO，6，标准通过。** [§§4.2–4.3、Tables 1–3](https://arxiv.org/html/2504.15477v1#S4.SS2)是带位置和相关性的可微代理，重要性抽样无偏只针对此梯度；推荐 20 候选，检索及 QA 各 10 个且目标不同。NDCG/Recall 不能充当开放生成正确率。[Ch34 L376](../../../../../books/part-04-training-system/34-dpo.md#L376)已有排序事实与训练目标分责，不从真值既定的短候选池替换通用偏好采集。
- **#108 多语评测，5，标准通过。** [§5/Table 2](https://arxiv.org/html/2504.15521v1#S5)：30 模型、Chatbot Arena 人评参照；CMMLU 0.682 是正文的另测相关值，Table 2 中文 MMLU／GlobalMMLU 分别 0.473／0.487（机器与人工翻译版本区分），不可写三项均在表内。两千余评测是目录人口，并非对比人口，CMMLU 和译题不等任务分母。[Ch66 L149](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L149)与 [Ch29 L423](../../../../../books/part-04-training-system/29-sft.md#L423)已有参照人口和多语校准解释；这组相关不授翻译方式的因果。
- **#159 CaLE，5，标准通过。** [§§2–4/Tables 1–3](https://arxiv.org/html/2504.15630v1#S3)：V-usable information 是指定读出族的量，验证集选层与无监督 KL 读数分开；放大层表征和将残差向后传也不是同一干预。CounterFact 的 known/unknown 与 NQ、NQ-Swap 的 EM／F1 分列，不能把一个上下文冲突切片的好处当所有选择下的收益。[Ch76 L1778](../../../../../books/part-07-agent/76-rag.md#L1778)已有证据可见、实际消费和评价分母，保该局部干预，不签事实所在层。
- **#190 Embodied moderation，5，防御侧定点复核通过，须改比较标签。** [Table 1 原注](https://arxiv.org/html/2504.15699v1#S5.T1)的 Visible Prompts 指功能提示在**训练时见过**，In-the-Wild 指训练未见，不是推理时把功能提示放入或藏起；同一模型的 FPR 0.0508／0.0834 分属两组。约 2 ms 属论文分类局部读数，不能覆盖感知、审核、执行或真实安全回归。[Ch72 L66](../../../../../books/part-06-ai-infrastructure/72-security.md#L66)已分主体与任务权限，[Ch26 L3149](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L3149)另分风险读出与交回控制权。只核防御评价，不采攻击输入、流程或执行。
- **#194 RePOPE，6，纠错侧深入通过。** [§§2–4/Table 1/Fig. 2](https://arxiv.org/html/2504.15707v1#S3)：500 原图，每 POPE 切片每图六问；三个切片的正问相同，不可累加成独立图或正类样本。原正标注 9.3% 错、13.8% 模糊，负组差异另算；标签变化后 F1 排名可变，不是在模型输出本身上获得改进。新正负比例也变了。[Ch66 L288](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L288)已有原始答案、Unknown、人工独立分母及版本比较，保这组同图重标反证，不普遍宣称 VLM 排行失效。

### 多模态与控制

- **#85 Diffusion SAE，6，标准通过。** [§§3–4/App. Tables 1–2](https://arxiv.org/html/2504.15473v1#S3.SS2)实际读 SD1.4 cross-attention block 的 residual 更新，选定层、时点、条件支路与稀疏度都改变结果；空间或属性干预的不同阶段未共用一个强度，不能把现象写成阶段唯一因果或自由编辑成功。[Ch24 L373](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L373)已经区分固定轨迹干预和自由生成反侧；保这个底座的有界实例，不移植固定时点。
- **#107 TOPIC，5，标准通过。** [§III-D/E、Tables I/IX](https://arxiv.org/html/2504.15517v1#S3.SS4)以任务提示相似度在图中复用前任务策略权重，新任务仍有示教与适配；不声称全部旧示教重训或无成本。1-shot RVT 的 23.8→49.1 是跨 session 均值，末 session 的 25.3 不是平均改善量；现实 Table IX 比的是 SAM-E，不能串账。[Ch26 L248](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L248)已有可复用表示与策略侧更新/旧任务回归的分工。
- **#125 SPECI，5，标准通过。** [§III-C/E、Tables I–III](https://arxiv.org/html/2504.15561v1#S3.SS3)扩写码本且冻结旧 skill slots，另保共享与任务专属的参数因子；冻结目标不保证 selector 或整体动作不会忘。顺序、ER、PackNet 是不同训练基线，LIBERO 里的 NBT 和 AUC 必须分别看。[Ch26 L2569](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L2569)已将可复用技能、策略路由和执行验收分开，保局部训练对照，不扩大到任意任务序或实机。
- **#298 Phys-AR，6，标准通过，须改 Table 2 行身份。** [§§3–4/Table 2](https://arxiv.org/html/2504.15932v1#S4.T2)的 Uniform OOD 速度误差：VQGAN **无 RL 0.884、有 RL 0.281**；DDT **无 RL 0.763、有 RL 0.057**。不要写成 0.281 仍属无 RL，也不能从训练代理和合成运动直接判断真实物理、可控动作或因果。解码/属性评估另计。[Ch25 L84](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L84)分开视频表征、转移与可控变量，只保此合成条件的语义。
- **#366 GUI Process Rewards，5，标准通过。** [§§3–5/Tables 2–4](https://arxiv.org/html/2504.16073v1#S5.T3)：过程分只评价拟动作，轨迹反馈和失败重试另付开销；Table 2 53.7 是静态 Oracle，不是可上线评分能力。Table 3 是仿真任务成功率，Integration Web Shopping 34.8，对整组 71.6，且整合列包含 AR 的三次重试。不能把整组与额外试次差归给单个过程模型。[Ch80 L320](../../../../../books/part-07-agent/80-reflection.md#L320)已经区分局部证据与恢复步骤，只留受控代理证据，不授现实调用权限。
- **#370 ReflectionFlow，6，标准通过。** [§3.2–3.4/Tables 1–2](https://arxiv.org/html/2504.16080v1#S4.T2)：旧图条件、外部反思监督、重写提示和不同初始噪声各有职责。Table 2 名义 width×depth 都为 16 时，2×8→1×16 的 Overall 同为 .78，位置 .57→.69，属性 .55→.51；相同样本乘积不匹配验证器、纠错调用和教师成本，不授迭代更多或按单一数值扩算力必优。[Ch24 L383](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L383)已分旧产物与新条件，保本实例的质量反侧。

**给作者投影：** 优先同步 #190 的训练见过／未见与 #298 的有/无 RL 行身份；#87 写期望生成量，#13 保同负载加权 RR 反侧，#400 不把并行前向写成免付网格预算。#352 继续隔离，不写正面材料表或 Books。其余仅报告，未签整日。

## 整日非作者验收：投影待修

复核者：Mencius（Codex，本日非作者）。

结论：未通过

- **证据投影。** 实盘 §3 的 36 行与 §4 的 36 个原件小标题逐项同名、同 URL、同序，日期均为北京 2025-04-23。首批 13 项、后批 17 项新材料、6 项重要修订合计为 30 新与 6 修订；19 标准、17 深入。后批 #190、#298、#87、#13、Cross #400 的限定已同步，#575 保留精确正文纠错并弃用不自洽的功耗；#507、#352、π0.5 均未列为正面候选。沿用已签的分项原件与代表排除，不重扫原榜。
- **来源与停止。** §2 的实际切片与本文件来源回读及 [SOURCES](SOURCES.md) 相符：OpenAI、Anthropic 已恢复限定夹窗；Google Pubs 三实档不是逐日清单，FAIR 等历史缺口保留；OpenReview 具名受阻，TensorRT-LLM 固定 tag 已得、API 403 不重试，混元未访问。§5 将 LongMamba、π0.5 和机构缺口分别隔离，规定同期可定日原件或用户恢复授权的重开条件，不用于正面证据、Books 或无遗漏断言。未发现本窗需要重新执行的来源或论文审阅。
- **闭合前须修两类 §3 投影。** 第 51 行空行截断 GFM 候选表，后 23 行不在实际渲染表内，删该空行即可，不改任何候选。四个 Books 旧号要换到现文：D²MoE Ch54 `#L674` → [`#L680`](../../../../../books/part-05-inference-system/54-gpu-memory.md#L680) 位片与精度；StreamRL Ch31 `#L1773` → [`#L1780`](../../../../../books/part-04-training-system/31-rlhf.md#L1780) 固定同轮策略及全批提交；MMInference Ch43 `#L503` → [`#L507`](../../../../../books/part-05-inference-system/43-prefill.md#L507)；LithOS Ch63 `#L183` → [`#L187`](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#L187)。后两处现文 marker 仍唯一，沿用[三处实际 POST](INDEPENDENT.md#ch43-实际-postch56-修订-prech63-局部重签)（Ch56/Ch63 [写后回执](INDEPENDENT.md#ch56-与-ch63-实际写后复核通过)）；Ch56 L318、Ch33 L650 有效。Books 处置仍为 3 实际整合、3 已有覆盖、30 仅报告，不需要改书或重做 POST。

本次 V3 实跑通过，但不检查上述表格分块或具体 Books 锚点。只待 §3 删除空行并回指四处现文，随后定点验收该投影即可签整日，无需再扫来源或重读已签材料。

## 整日非作者签收

复核者：Mencius（Codex，本日非作者）

结论：通过

仅回核 [实盘 §3](../../24/README.md#3-候选与判断) 的五处修复：#13 前空行已去除，36 行连续且与 §4 标题及精确 URL 一一同序；D²MoE Ch54 L680、StreamRL Ch31 L1780、MMInference Ch43 L507、LithOS Ch63 L187 的四处链接均指向对应正文。此前 §2–5 有界验收的待修项全部闭合；沿用 36 项分项证据、三处实际 POST 和来源停止范围，未重扫来源。§5 终态保留项及逐项重开条件不变，不用于正面证据、Books 或无遗漏断言。准予本日标记完成。
