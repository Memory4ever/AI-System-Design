# 2025-07-22 Daily：来源收尾与具名停点

唯一窗口 07-21 BJT。[CALIBRATION](CALIBRATION.md) 给当期公告、主题路由与初筛；[SOURCES](SOURCES.md) 给 14 个日频入口和触发的按需检查。此页更新有变化的处置，不把可见来源停点称为没有遗漏，不替代非作者 coverage 验收。其他日期只定点认同核和分日正控。

## 机构证据的有限终态

| 身份 | 实取记录与可接受边界 |
| --- | --- |
| Seed-X / SRC-BYTEDANCE-SEED | New #127 的 [arXiv v1 PDF](https://arxiv.org/pdf/2507.13618v1) 与作者仓 [07-18 README](https://raw.githubusercontent.com/ByteDance-Seed/Seed-X-7B/2a86dd3f081c41071ff8196d9a55088af7bf9e24/README.md) 指到的[同 commit 技术报告](https://raw.githubusercontent.com/ByteDance-Seed/Seed-X-7B/2a86dd3f081c41071ff8196d9a55088af7bf9e24/Technical_Report.pdf) 均实取 HTTP 200 PDF。作者主支提交历史给该 README `2025-07-18T02:59:44Z`，文内列当日 Instruct/PPO/RM 与 challenge set。用系统 PDFKit 比抽取文本，去 arXiv 边栏、统一空白后均 73,713 字符，共同前缀 1,289、共同后缀 72,422，唯一差异是封面 `July 18`→`July 21`；非文件二进制同一，不以封面日定公开。截至具名 07-18 作者报告已经同核，不从 arXiv 当日重复收。Seed 论文目录缺口单独保留：en/zh p0 仅元数据、en p20 只有 SwiftSpec，先要同窗原日期目录或具名技术正文再重开；博客已确认夹点不替代。 |
| DeepMind *Just a Strange Pic* / SRC-GOOGLE-AI | [机构卡](https://deepmind.google/research/publications/139779/)明确 07-21、5,372 条开放反馈、指南可改变标注解读；[AAAI 的 Crossref 登记](https://api.crossref.org/works/10.1609/aies.v8i3.36742)同题同出版者，`published-online=2025-10-15`；[正式会议程序](https://www.aies-conference.com/2025/wp-content/doc/AIES-2025-Program-10.20.pdf)为 10-20 具名环节。07-21 卡的摘要与 10 月正式发表是不同事件，不能证 07-21 已公开同版全文；AAAI 具名原件正常打开报访问拒绝，未绕。不以摘要定量归因或给标注效用/发布保证；只有当时可读同核稿或机构明确版本可定 BJT，才重开技术证据。Research Pubs 历史日级缺口不由 DeepMind 可见列表代填。 |
| MiniMax / SRC-MINIMAX | [Agent Tech](https://agent.minimax.io/docs/techblog)正常重定向至 [Code Research](https://code.minimax.io/docs/techblog)，实取当前目录；历史探针 `url=agent.minimax.io/docs/techblog&timestamp=20250721120000` [最近索引](https://archive.org/wayback/available?url=agent.minimax.io%2Fdocs%2Ftechblog&timestamp=20250721120000)落 2026-07-27，不能替 2025。当日 [M1 默认分支 commit 切片](https://api.github.com/repos/MiniMax-AI/MiniMax-M1/commits?since=2025-07-20T16%3A00%3A00Z&until=2025-07-21T15%3A59%3A59Z&per_page=20) 200 `[]`，只适用此分支；`SOURCES` 的 07-14/07-23 原件不当完整旧技术流。重开条件是同窗中英技术目录或具名官方机制／制品说明。 |
| Z.ai / SRC-ZAI | [Research 专页历史查询](https://archive.org/wayback/available?url=www.zhipuai.cn%2Fzh%2Fresearch&timestamp=20250721110000)最近 2026-06-28，现行 [Research](https://www.zhipuai.cn/zh/research)不恢复该窗。官仓 GLM-V 07-16 与 [GLM-4.5 官网原帖](https://z.ai/blog/glm-4.5) 07-28 是两个具名窗外事件，不由两个日期推断同一全流无事；无当窗研究原文。只在有同日可定日期官方目录或具名发布时重开。 |
| FAIR / SRC-META-AI | [Publications 专页历史探针](https://archive.org/wayback/available?url=ai.meta.com%2Fresearch%2Fpublications%2F&timestamp=20250721110000)最近 2026-10-06，无法替代当窗；既有 Research 回放只有主题入口，工程归档只认工程流。只有当时正式 FAIR 研究卡或可定日同核正文可重开。 |
| ERNIE / SRC-BAIDU-ERNIE | [官方仓](https://github.com/PaddlePaddle/ERNIE)正常 200，但[默认分支按本窗时间限定](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2025-07-20T16%3A00%3A00Z&until=2025-07-21T15%3A59%3A59Z&per_page=30)403；保正式 Research 列表的可见日期流，不把代码查询写零。只在该限定查询正常恢复或出现具名官方版本/差额时重开。 |

其他终态仍按 [SOURCES](SOURCES.md)：OpenAI 仅正式首屏可见，机构回顾指向的 IMO 原帖 403；Anthropic 新闻政策不代 Research，所需为同窗正式条目；NABLA 同名论坛正常验证停点不绕；用户指定停查的来源未接触任何渠道。以上均不用于无命中断言或进入 Books。

## arXiv 后批与强信号

从先前 155 条相关标题路由和具名强信号，收读 39 个不同题摘：New #6/7/18/19/35/39/42/46/70/71/96/106/109/113/127/132/140/160/188/204/226/242/245/281/326/335/336/356（28）；Cross #380/382（2）；Replacement #483/505/506/550/556/558/583/586/624（9）。另有 Cross #376/398 题名已能确认范围外，#655 作终止位置，都不算作题摘通过。此为具名样本和相邻版本，不是所有 155 个题名均已读摘要，更不是全榜全文。已入稿证据见日报 §4，独立复核待办与外部保留分开。

| 正控或排除 | 已核依据、停止或续跑位置 |
| --- | --- |
| New #7 [Spatial GRPO](https://arxiv.org/html/2507.13362v1#S4) | v1 §§III–IV, Tables II–VI：scene graph 路线比直接输出另有描述环节，不能把生成管线额外计算对照作 CoT 纯因果；GRPO 两臂同时改 LoRA 模块、rank、β 和采样，不用它推出 GRPO 减少通用语义捷径。有限测试保为同主题反侧，不采独立训练机制。 |
| New #19 [GAP-LA](https://arxiv.org/abs/2507.13375v1) 与 #71 [MPC/RL perspective](https://arxiv.org/abs/2507.13491v1) | 分别为通用芯片设计布线与模型控制方法综述；没有大模型计算路径或可独立验证的新 VLA 交接约束，不因 GPU、RL 或安全称谓准入。 |
| New #188 [SpiNNaker2](https://arxiv.org/abs/2507.13736v1)、#281 [Primacy Effect](https://arxiv.org/abs/2507.13949v1) | 前者是单芯片会议 poster 端到端移植的题摘，未给大模型调度下的公平内存/执行对照；后者将语义相似排序以利用选项位置偏差，保测量行为而非模型能力提升，无与正式独立自由输出或对照新预算的证据。不截按评价体量，而按未分离的命题排除。 |
| New #132 [BifrostRAG v1 §§6–7、8.4](https://arxiv.org/html/2507.13625v1#S7) | 对比 Playground 向量检索、Neo4j 通用图与完整组合，法规集上召回 85.5% 对 69.5%，精度增量无显著差异；不是等索引/相同候选预算下分别去掉实体图与导航图的控制。实体广泛重复时组合与图检索都可失效，且无跨语料和图正确性检验。不把域内组合优势升级为新的检索/合规机制或真实现场安全。|
| New #335 [Pb-MORL v1 §III-A](https://arxiv.org/html/2507.14066v1#S3.SS1) | [2025-02-13 IEEE 会议记录](https://ieeexplore.ieee.org/abstract/document/10865310)已经披露偏好→显式多目标 reward，非本日首有；当日稿的 Pareto 比较需完美一致教师、给定权重上的任意有限轨迹偏好及离散覆盖等假设，不由“超 oracle”普遍外推。[同题 IEEE 登记](https://api.crossref.org/works/10.1109/TASE.2025.3589271) `created=2025-07-15T17:44:57Z`，`published` 只有年，不能把创建时间当可读正文；[IEEE 精确原件](https://ieeexplore.ieee.org/document/11080487/)本次只能取空页面/访问拒绝，未取完整发表史。不把旧会篇当同全文，也不先收新定理为本窗首发；只有带明确公开日期的同版本 IEEE 原件或作者历史快照才定点重开。 |
| New #336 [VLA-Mark v1 §§3.1、3.2.1–2/4](https://arxiv.org/html/2507.14067v1#S3) | 有 AMBER、四模型、输出上限 200 token 及 text-only 防御基线等正反控制，定点纳防御检测与正常输出质量，不读 §3.3 的攻击过程、不运行。检测 AUC 与质量 PPL 不在所有模型同向；无 SCT 对照改变检测也缺 PPL，不能做等检测预算的质量担保。 |
| Replacement #483 [EOC v2](https://arxiv.org/html/2501.19243v2#S3.SS2)→[v3](https://arxiv.org/html/2501.19243v3#S3.SS2) | §3.2 早期补偿、后期细节反退已在旧版。v3 添加原因解释和 [代码链接](https://github.com/qiujx0520/EOC_MM2025)，摘要/ImageNet FID 和正文评价关键读数未识别到实质变化。仓页现可见，内嵌 `createdAt=2025-07-09T13:56:26.000Z` 只证创建，具名 API commit 历史本次 403，不以仓创建/当前内容补代码先后。不作为技术修订，软件制品如有窗内带日期实际差额才重开。 |
| Replacement #505 [HoH v2](https://arxiv.org/html/2503.04800v2)→[v3](https://arxiv.org/html/2503.04800v3) | 逐段提取主文、caption、表行的对比定位引言两段改写；时效混淆评价、检索和生成分责的支持及主对照未见变化，不认新资料时点或新纠错机制。仅限文本及表，不签文件/图逐字一致。 |
| Replacement #506 [GOC v1](https://arxiv.org/html/2503.05156v1#S4.T3)→[v2](https://arxiv.org/html/2503.05156v2#S4.T3) | §4 Tables 3/5：RC/TC 具名成 FORA/L2C，Table 3 新列 FLOPs 与由其数量关系支持的速度读数；实际壁钟原表已有，50% FORA 是 1.789→1.824 秒且 FID 6.857→3.907，不能把近似 FLOPs 不变说成无时间开销。未见该质量—执行取舍改变，不作另一次重要修订，保测量反侧。 |
| Replacement #558 [ANN v1](https://arxiv.org/html/2506.09046v1#S4)→[v2](https://arxiv.org/html/2506.09046v2#S4) 与 #624 [Roots v1](https://arxiv.org/html/2507.13142v1)→[v2](https://arxiv.org/html/2507.13142v2) | ANN 的 GPT-3.5 训练换骨干与多骨干测试已见 v1 §4.3，v2 增解释未见新评价单元；Roots 改开头框架说明与图示示例份额，未见实验/策略机制变更。不读 v3 或未来版本回填。 |
| Replacement #583 [Critiques of World Models](https://arxiv.org/abs/2507.05169) | Abstract 自称 essay，层次／连续离散混合是架构主张；和 Ch25 的 action-conditioned 约束相关，但未给改变采用结论的比较或保证；不以观点替代机制证据。 |
| 安全状态定点，不计入 37 个主题题摘：New #62 `2507.13474`、New #198 `2507.13761`、Replacement #584 `2507.05630` | 前两项的官方身份/历史仅见 v1；#584 对应历史的 v1→v2，后来 v3 不回填。只记录这是安全/修订信号，不采攻击构造、可利用条件、测试过程或宣传强度。没有本次可采用的新增非操作性防御证据，不进候选或 Books。 |

## 日级交接

- **不回头重读入选。** #556 独立确认，另 14 项已由 [INDEPENDENT_EVIDENCE](INDEPENDENT_EVIDENCE_20261123.md)确认；[BOOKS_POST](BOOKS_POST_20261123.md)已签两处实际正文。只检查这些结论与现稿的实际计数、事件类型和适用边界一致。新区分的 `深入完成` 只对应两处入书命题、两项评价更正与 CUDA/Qwen 的受影响深审，不改原 5–6 分。
- **机构。** 可核切片为 Qwen（同日官发与夹点）、DeepSeek、Kimi、MiMo（可见日流与限定仓查询）及原 arXiv 日页。逐项确认局部外缺：OpenAI 原帖 403、Anthropic Research 框架、Google Pubs 日级与出版先后、FAIR 历史流、Z.ai 历史研究流、Seed 论文流、ERNIE 代码、MiniMax 当期技术目录；OpenReview 正常验证止。停查源只核记录，不发任何请求。限定接口无响应、空历史切片与命中为零不得互换。
- **New：具名强信号与普通样本。** 强信号点核 #109 Apple 的 07-17 同核技术报告、#127 Seed-X 两份作者正文、#326 EdgeVLA 的 2024 同题同作者、#204 ClearVQA 的月份不足、#245 overlap 与 latent 证据差额、#335 IEEE 早期同题渠道。如果抽检普通排除，优先 #7（配置混合）、#18（模态次数非成本）、#42（合成拥挤人口非跨区控制）、#46（给定实体和冻结嵌入）、#132（双图未分离）及 #19/#140（项目范围）。#62/#198 只出版状态和防御范围，不读攻击过程。
- **Cross：四个路由线索，不拿 Cross 当首发。** #376 药物领域和 #398 病理应用只按题名关项目范围；#380 题摘实际是量子电路局部验证逻辑，不是模型编译机制；#382 题摘是已有假设下的 RKHS contextual bandit 隐私与 regret，不是平台/模型策略的隐私接口。复核只需这段路由及一条题名外的具体反证，不做 42 条全读。
- **Replacement：相邻精确版本和同系列停止点。** 普通样本按 #483 EOC v2→v3、#505 HoH v2→v3、#506 GOC v1→v2、#558 ANN v1→v2、#624 Roots v1→v2 的已记录差异核对；#550 FireQ v2→v3 停在代码链接增加和仓 404，#584 防御相关只认版本元数据边界。#556 v1→v2 与 #586 v2→v3 是已签的重要评价修订，不重读。CUDA-L1 本窗用 v1，v2 定点落下一公告 #1403；v13 只说明后续评价边界。其他正选固定 v1 或同日 Qwen 制品快照，不随当前网页版本迁移。

外部缺口按各自原件条件定点重开。仅在发现共因错误或具名新增证据时扩大受影响样本；不因候选、Books 已签就签来源，不因来源保留就重新扫描旁日。
