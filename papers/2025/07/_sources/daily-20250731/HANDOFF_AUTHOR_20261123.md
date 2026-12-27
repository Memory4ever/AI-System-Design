# 2025-07-31 作者首批交接

[本日稿](../../31/README.md)仅覆盖 2025-07-30 北京自然日，即 UTC `[2025-07-29 16:00, 2025-07-30 16:00)`。不接续前一日材料，不重跑验收旧日，不动 State、索引或共享 Books。

## 官方公告与边界

[Wayback availability](./arxiv-cs-availability.json)定位 2025-07-30 11:50:52 UTC；[官方页面回放](https://web.archive.org/web/20250730115052id_/https://arxiv.org/list/cs/new)的[本地原件](./arxiv-cs-20250730-official.html)页题为 Wednesday, 30 July 2025，SHA-256 `563e8a1286dda7a73365fa71bcdba2f0d2d8262e56e46d85f6ac17e8f6f4f394`。按 <dt>/<dd> 与三栏页标题解析：505 New、52 Cross、279 Replacement，836 个 ID，不重复。提交日期只用于区分版本，不当公开日期。未运行 Catchup。

首次有界路由按 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA（含次分类），三栏 402/38/218。标题以推理、KV/cache/serving、量化、训练/蒸馏/策略优化、并行/attention、语音与视觉/世界模型、检索/记忆/Agent/工具、评价和 diffusion 为同义词入口，路由为 109/8/50。只读与项目边界有实际信号的具名题摘；这三个计数不是已逐项排除或审阅量。Replacement 先看版本事实，再定点对比有实质影响的安全范围、纠错或假设变化。

## 首批准入校准

以下四项逐一对齐原榜与精确 v1 题摘，全为当窗 New。拟为 5～6 标准审阅，不取任何倍率作为通过条件。

| New 顺位及原件 | 具名理由及独核问题 |
| --- | --- |
| #156 [21276v1 LeMix](./21276v1-abs.html) | 推理不规则到达与 pipeline 训练阶段长短不一，作者用 profile/共执行预测做联合排程。保独立资源池作旧参照；同卡、质量、推理 SLO 和后台训练进度分开。 |
| #219 [21428v1 MemTool](./21428v1-abs.html) | 同一会话里备选工具驻留会耗上下文；自主移除、确定性移除、混合控制可比。要区分工具说明/上下文费用、工具授权与实际任务恢复，移除率不是任务成功率。 |
| #223 [21433v1 MemShare](./21433v1-abs.html) | 按推理中间态的近似相似性筛共享块，再做物理零拷贝。只核误差可接受时的复用，不授精确等价；零拷贝仍要索引、比较和正确性复验。 |
| #488 [22034v1 UserBench](./22034v1-abs.html) | 把逐步澄清偏好与工具完成后的最终匹配分开，避免被任务单分掩盖。要问 simulator、可澄清集合、主动获取偏好与最终一致的分母，不拟签真实用户收益。 |

代表排除按公告题摘必要范围：New #7 21060 是医学任务专用方法，未开临床或生物操作；New #260 21504 是 Agent 评测综述，题摘未给独立协议对照，不以研究空白代新机制；New #212 21412 属攻击型，不开附件或取方法。Cross #5 21222 为量子硬件 benchmark，超出当前系统主线；Cross #30 21712 为一般统计推断，未给模型训练或部署接口。非作者按范围、综述和安全三类抽查即可，未签全榜。

## 首批作者证据

沿用[非作者准入](INDEPENDENT_ENTRY_20261123.md)：LeMix 6、MemTool 5、MemShare 6、UserBench 5。四份精确 v1 必要证据已写入[日报 §4](../../31/README.md#4-证据与知识整合)：[LeMix §§IV–VI](21276v1.html#S4)分开模型更新策略和 SLO；[MemTool Table 1 / §4](21428v1.html#S3.T1)分开三轮移除与 judge；[MemShare §§4–5](21433v1.html#Sx4)分开近似、物理块表与质量反侧；[UserBench §§3–4](22034v1.html#S3.SS3)分开主动/被动披露、单/多选与最终满足。两仅报告、一已有覆盖、一项 MemShare 整合；非作者实际 [POST](MEMSHARE_POST_20261123.md)只签其 Books 差额，不代 DAY。

### MemShare 首批 Books PRE

owner `INFER-PAGED-ATTENTION`，[Ch47 Prefix Sharing 与 Copy-on-Write](../../../../../books/part-05-inference-system/47-pagedattention.md#prefix-sharing-与-copy-on-write)。实际相邻论点先给精确前缀与不可变页/CoW，再给 MEPIC 的同一文档块身份与首块重算，下一段是共享页完整性；此处只补不同解码历史的 K/V 页怎样成为近似替代候选。[Ch45 跨 adapter 段](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#跨-adapter-复用要分开语义近似与物理共享)是兼容条件的已有覆盖，[Ch45 近似 attention 结果](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L289)缓存的是给定 query 的聚合结果，都不单独加第二段。

拟接 MEPIC 段后：若复用对象从预先标识的文档块变为不同解码历史中的相似状态，词项相似只能缩小候选；[MemShare v1](https://arxiv.org/html/2507.21433v1#Sx4)再比较成对的 K/V 块，选择后才改变逻辑块的物理引用。换引用可以不复制该页，不会免掉候选发现和比较成本，也不产生精确前缀身份。固定 query 的局部扰动界不能签生成轨迹等价，离线同批吞吐提高仍可伴部分任务准确率下降。位置、可见域、页生命周期及实际驻留另验；任一条件不明时，保私有页或精确前缀共享。

主会话独立读回 MEPIC 相邻、v1 §4 Figs. 4–5/Alg. 1 后已授权一段。作者实际保存 [Ch47:111](../../../../../books/part-05-inference-system/47-pagedattention.md#L111)，标识 `SF-2025-ARXIV-2507-21433`；逐字节校验只新增该段和一空行，Ch45 未改。实际非作者 [POST](MEMSHARE_POST_20261123.md)通过，计一项整合，不代整日。

## 后批具名 New

主会话非作者已对以下三项精确 v1 作独立窄准入，分数 6／6／5，合计七项通过准入。回执范围仅为日期、身份、贡献线索和反侧；以下只索引作者必要读回，不代非作者证据或 DAY。

| New 顺位及原件 | 已通过的准入边界与作者证据入口 |
| --- | --- |
| #101 [21166v1 AGORA](21166v1-abs.html) | 2 + 2 + 2 = 6。[v1 Table 2/Fig. 6](21166v1.html#Sx4.T2)：同侪供给不同于同一监督去掉通信；孤立用 32 个自产候选及多数自洽，不与互动组逐份监督、互评或更新预算等价。内部共识非 gold，外部校准另记。作者仅报告。 |
| #423 [21892v1 Graph-R1](21892v1-abs.html) | 2 + 2 + 2 = 6。[v1 §4 / Fig. 5(a) / Table 3](21892v1.html#S4)：超图和多轮查停属于证据与控制的不同环节，组件删除不签单因果，构图美元单位冲突不取；Ch76 已覆盖。上轮已查[作者仓](https://github.com/LHRLAB/Graph-R1)无定日早证且具名 metadata 请求 403；本轮不重试或扩查，没有具体可定日原件不重开归属。 |
| #443 [21931v1 RLSF](21931v1-abs.html) | 2 + 1 + 2 = 5。[v1 Eq. 1、Tables 1–2](21931v1.html#S3.SS1)：同题答案 span top-2 概率差只定义相对标签，PPO 奖励模型和离线 DPO 分开；准确率、token ECE、人类偏好对不同，未测部署净收益。作者仅报告。 |

## 当窗 Replacement 差分

三项实质修订是 15857、SQuat、IRASim，均按受影响层审阅、不重复评分、不重计家族；[独立核验](REVIEW_AVICENNA.md#coverage可接受范围强信号与抽样)。

- #206 `2507.15857` [v2](15857v2.html#S3.SS2) → [v3](15857v3.html#S3.SS2)：§3.2 掩码损失由直接求和改为按 mask ratio `r` 作 `1/r` 加权，两个精确原件的公式不同；不是独立证据证明 v3 重新训练了同一组模型。[v2 §9/Fig. 7](15857v2.html#S9.F7) 是 FLOPs–验证损失对照，[v3 §9/Fig. 7](15857v3.html#S9.F7) 改为新增的随机 token masking 和 attention dropout 的 AR 实验。两种增强下仍较早过拟合，未复现论文的扩散趋势，不排除其他增强或证明随机因式分解是唯一原因。
- #115 SQuat [v1 附录 Fig. 6](squat-v1.html#A5.F6) → [v2 正文 Fig. 3](squat-v2.html#S4.F3)：8k 上限和 R1-Distill-Llama-8B 的 MATH-500 已有；实渲染[旧 SVG](squat-math500-v1.svg)与[新 SVG](squat-math500-v2.svg)后更正“仅搬图”判断。原图只有 `SQuat pre` 0.766；新图改 `pre` 为 0.770，并新增普通 SQuat 臂 0.770；FP16 0.784、KIVI 0.748、GEAR 0.730、ZipCache 0.516 不变。v2 明列该切片两臂的 `r=40, λ=0.0005, g=64`；未证明 0.004 来源或统计显著性，不归因于新版优化，不与 Llama-2-7B 的效率图拼接。只报实质质量对照增量，不重计家族。
- #163 PEVLM [v2](pev-v2.html#Sx4) → [v3](pev-v3.html#Sx4)：sink、原序位置、端到端与 attention 分账、超时作失败的边端仿真都已存在。定点比较 Tables 1–4：v3 Table 1 加汇总均值列并标 LongVideoBench Val，Qwen2.5-VL Full Attn 的六个原分项不变；Table 3 数值/行相同；Tables 2、4 仅见标签整理。v3 把 3D-MRoPE 位置错序反侧、基线温度及 H20 配置写得更明确；不当新视频长度能力或端侧实机结果。
- #32 IRASim `2406.14540` [v1 §4](irasim-v1.html#S4) → [v2 §§4.2–4.3](irasim-v2.html#S4.SS2)：v1 已有逐帧动作条件/视频生成，不重计。v2 新增策略评价和规划：LIBERO 一个任务的四个训练 checkpoint，各自 50 次、IRASim 生成轨迹由人判，和 MuJoCo 成功率的 Pearson 0.99 只以四个 checkpoint 为比较人口。Push-T [Table 5](irasim-v2.html#S4.T5) 各臂 100 次，额外训练轨迹 `P=0` 时 `K=1→50` 的平均 IoU 从 0.637 降至 0.418，`P=1000` 同对照到 0.961；平均得分、模拟排序、失败监督、测试搜索预算分开，不能从模拟回报推出实机通用能力或安全。只收本窗两章新增量，不挪同家族日期。
- #212 VLA-Touch [v1](vla-touch-v1.html#S4.T2) → [v2](vla-touch-v2.html#S4.T2)：两版 Tables 1–2 逐行相同，重组 Figs. 1–4；v2 删除一条关于控制频率的限制表述，不等于验证旧限已消失。沿用[旧日采用边界](../../25/README.md#4-证据与知识整合)，不重审或移动 07-24 v1，不加性能结论。
- #33 LAT [v2](2407.15549v2-state.html) → [v3](2407.15549v3-state.html)：官方题摘一致，[v2](https://arxiv.org/html/2407.15549v2) 与 [v3](https://arxiv.org/html/2407.15549v3) 局部防御限制均只实测小于 10B 模型，v3 扩大规模的表述仍是预期，不是新实证。只签题摘、版本身份和该防御限制，不核攻击、危险知识复现或实操，不据此承诺整份修订无其他变化，不计新候选。

### 具名撤回

从官榜 Replacement 的显式撤回说明定位三项，核精确版本页；没有下载撤回全文。按三个精确 ID/家族标识查现有 Books 和其他报告正文未命中，无需改旧依赖。不是对全部当前论文逐个查询状态。

- #123 [OPAL `2504.06538v2`](withdraw-opal-v2.html)：作者承认现有实验不能支持所声称的因果关系。正式撤回，仅留版本与原因，不采因果、效率或机器人部署结论。
- #124 [2D-Curri-DPO `2504.07856v3`](withdraw-curri-v3.html)：prompt 难度的关键指标缺陷会影响二维课程网格及对照，作者认为主要结论因此不能采用。[当前 v4](curri-v4-state.html)为 2026-07-09 的不同记录，版本历史只有 v3 标撤回，较新版仍残留旧 Comments；不将其倒填，也不在此窗认定勘误已解决。
- #210 [Sparse Subnetwork `2507.17107v2`](withdraw-rl-subnet-v2.html)：作者声明与 `2505.11711` 的方法和结果显著重叠而撤回；不把说明当对先行论文的独立证据，也不依此重跑先行论文。

## 机构补查与停止范围

- Google：原始 [7/29 11:04 UTC](google-pubs-before.html) 与 [8/2 19:23 UTC](google-pubs-after.raw) 首屏各 15 个 publication 卡，按 URL/标题对比共同 3、新出现 12；不是发布时间或新增论文数。仅核可能改变本窗判断的项目：[EgoTempo](google-egotempo-v1-abs.html) 是已有 3 月稿；[Conseca](google-conseca-abs.html) 为 1 月已有初稿、4 月已有修订的防御政策研究，不读攻击；[GeoChain](https://research.google/pubs/geochain-multimodal-chain-of-thought-for-geographic-reasoning/)为领域地理推理评估，不以 EMNLP 出版身份作本窗证据；[GOALIE](google-goalie.html)的主动干预及 BRPO 摘要已出现在 [7/17 11:41 UTC 原页回放](google-goalie-20250717.raw)，没有资料表明本窗有另一次重要修订。不追首屏其余范围外或不足信号卡；仅在有日期化学术列表、正式发布记录或具名实质增量时重开相应一项。
- DeepMind 子入口：[7/31 00:28 UTC Publications 档案](deepmind-pubs-20250731.raw)首屏 20 个有日期的条目，最新 8/1 EgoIntention，下一卡 7/16；无 7/30 卡。列表的 8/1 日期不是首公开，EgoIntention 同核[精确 v1](ego-intention-abs.html)在 4 月；不移动旧归属。当前 [p2](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250731/deepmind-pubs-p2.html)仅作辅助：旧新目录卡的展示不等同于期内新增。DeepMind 日期切片已查，欠缺的是 Google Research 学术端的全日期目录。
- Meta：[目标日前探针](meta-before-availability.json)和原先日内探针均定位 [8/2 UTC 同一研究页](meta-research-after.html)，不冒充窗前目录。另存[7/30 官网愿景信件](meta-letter-20250730.html)作为范围排除。重开需要 FAIR 日期化研究列表或当日原始技术稿，不查一般 Meta 活动。
- Meta 补末次定位：[Publications 独立入口](meta-pubs-availability.json)最近原件为 2026-10；限定官网与 7/30 的具名检索只得到旧已排的战略信件或非窗内结果，不当证据、停止。
- DeepSeek：[API 档](deepseek-api-updates.html)跨窗；正常下载 Research & News / Transparency 两入口均返回 `429`，停止请求、不切换后门。重开只需正常可访问的当期 Research 技术条目；不把 API 目录空窗当论文空窗。
- Moonshot：已读 Blog 的 K2 工具体验与 K2 Turbo 邻项，并看[作者仓 Releases](kimi-k2-github-releases.html)实际无挂牌；[论文 arXiv](kimi-k2-arxiv.html)的 7/28 是提交，本日榜没有 K2 ID。不给章节或旧日期改归属；只对未来有当窗实质事件的具名原件重开。
- Z.ai：Research [目标日探针](zai-research-availability.json)只返 2026-06；[发布一方数据](glm45-release-bundle.js)的 2025-07-28 和链接的 [v1 提交 8/8](glm45-arxiv.html)是两个事件，不把现在展示的论文链接倒填给 7/28 或 7/30。重开需目标日 Research 快照或当窗原始技术稿。
- Z.ai 英文 [Blog 历史定位](zai-blog-202507-availability.json)仅有 2024-01 路由，不是 7/30 研究目录。首帖/后发论文的具名时序不变；不进一步找站外代替。
- Seed：英文技术分类跨窗只签 [基础模型](seed-blog-foundation.html) 6/28 → 7/31、[前沿](seed-blog-frontier.html) 7/22 → 12/2、[视觉](seed-blog-visual.html) 6/11 → 9/9 的已见相邻日期；[论文首屏](seed-pubs-after.html)只当快照人口。7/31 Diffusion Preview 不重复归于本窗。
- ERNIE：[6/30 历史 Blog](ernie-blog-20250630.raw)、[ERNIE 4.5 标签](ernie-release.html)为窗前身份。[11/3 官方 RSS](ernie-rss-20251103.xml)有四篇实际 Blog 条目：7/30 前后为 6/30 ERNIE 4.5 → 8/14 FastDeploy 2.0；两条模板日期 0001 的页脚项不计；[11/4 Publications](ernie-pubs-20251104.raw)只有 ERNIE 4.5 与 PaddleOCR-VL。官方开发者 7/30 Comate 命中是应用教程，不构成 ERNIE 新机制。签这些公开目录切片，未证明未列的部署变更不存在。
- MiniMax：[英文 News p6](minimax-news-en-p6.json)的时间字段和正文显示日对照：[WAIC](minimax-keynote-20250730.html)二者均落 7/30 日标，[Miami](minimax-miami.html)列表时间转 BJT 为 7/29、原帖显示 7/30、所述活动为 7/8；两个都不构成机制发布。[当前中文 Blog](minimax-cn-blog-current.html)首屏在 2025 只见 1/15、10/27、12/23 技术卡，[目标日探针](minimax-cn-blog-202507-availability.json)只返回 2026-06，并非目标日归档。官方 [Agent Tech](../daily-20250719/minimax-agent-tech.html)当前定向至 Code Research；[Research](minimax-research-availability.json) / [Agent Tech](minimax-agent-tech-availability.json)历史入口仅返回 2026，重开需各自本窗技术清单/原帖。

## 分层补漏与后批准入

本轮只回官方同一公告的高信号组，复用原有 109/8/50 题名路由，未从头读 836 个榜目。New 的系统/数学/监督/Agent 方向读七个具名完整题摘（下表六个 New 及 #53），Cross 只补一个多模态听觉反例；其余原首批临床/攻击范围、量子和泛统计样本不重审。Replacement 不重开已核三条撤回，仅补 SQuat 原图、PEVLM 表格、IRASim 新评价、VLA-Touch 既有实机表及 LAT 非操作性边界。#53 [Curved Inference](21107v1-abs.html)从题摘所示的 20 组匹配提示内部几何测量可作假设生成，但题摘未给内部变化与语义行为的定向反证或独立校准，不采长期解释；不以模型大小作为关闭理由。若发现共同错误类别才扩查受影响范围。

下列七项均有[非作者准入回执](INDEPENDENT_TAIL_20261123.md)，计入本日报 14 个家族。准入不是 Evidence；评级与实际审阅由作者写入 §3/§4。只核本窗公告与必要的正反边界；没有具名早披露原件不扩站。后来的 proceedings 或项目页面不能推早公开。

| 本窗位置 | 独立 Evidence 定点与作者边界 |
| --- | --- |
| New #272 [21526v1 TriangleMix](21526v1-abs.html) | [§2.4](21526v1.html#S2.SS4)、[质量 Table 3](21526v1.html#S3.T3)、[核时间 Table 5](21526v1.html#S3.T5)／[TTFT Table 6](21526v1.html#S3.T6)：三种分母，浅层全算，无通用无损保证。 |
| New #264 [21513v1 World Model](21513v1-abs.html) | [§3.3](21513v1.html#S3.SS3) 输入/输出排除检验，[§4](21513v1.html#S4) 及[附录 B.1](21513v1.html#A2.SS1) 因果定义和既有实验的干预覆盖；不证行动或通用世界理解。 |
| New #406 [21844v1 RSD](21844v1-abs.html) | [§4.4](21844v1.html#S4.SS4) 和 [Tables 3–4](21844v1.html#S4.T5)：控制训练去相关与同维对齐，不能将去模块对照搬到异维，只限视觉分类所测组合。[CVF](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Cross-Architecture_Distillation_Made_Simple_with_Redundancy_Suppression_ICCV_2025_paper.html)是 10 月正式稿，不倒推早披露。 |
| Cross #15（总位置 #520）[21448v1 RAVEN](21448v1-abs.html) | [Tables 1–2](21448v1.html#S4.T1) 保纯噪声单路反侧、多人低 SNR 下仍非全指标改善；M3 Max 单路处理和算法缓冲分列。[出版原件](https://www.isca-archive.org/interspeech_2025/ma25c_interspeech.pdf)标 8 月会议，不逆推日期。 |
| New #194 [21378v1 ProMemAssist](21378v1-abs.html) | [§5](21378v1.html#S5)、[§6.1](21378v1.html#S6.SS1)：12 人、正反馈次数和发送分母分列；无漏提醒真值，代理量不是用户认知。 |
| New #453 [21953v1 MapAgent](21953v1-abs.html) | [§5.2、Table 3](21953v1.html#Sx5.T3)：良性单应用三臂，没有仅记忆臂；两列资源都升，不采冲突单位、不推测试隔离、跨应用或授权。 |
| New #485 [22025v1 UI-AGILE](22025v1-abs.html) | [Table 2](22025v1.html#S4.T2)、[§4.4 定位 Fig. 3](22025v1.html#S4.F3)、[§4.6](22025v1.html#S4.SS6)：拆 3B 训练定位消融、UGround-V1-7B 真值诊断、无真值推理和整套定位时间；不引用 AndroidControl 图代定位，不写执行。 |

## 作者交付与独核停点

- [日报 §3／§4](../../31/README.md#3-候选与判断)共 14 家族（13 New、1 Cross），13 标准、1 定点深入。Books 为 9 仅报告、4 已有覆盖、1 项 MemShare 实际整合并已独立 POST；无新增 PRE。
- 独立回执：[首批四项准入](INDEPENDENT_ENTRY_20261123.md)、[三项准入](#后批具名-new)、[后七项准入](INDEPENDENT_TAIL_20261123.md)；[首七 Evidence](INDEPENDENT_EARLY_EVIDENCE_20261123.md)、[尾七 Evidence／Coverage／版差抽查](REVIEW_AVICENNA.md)、[MemShare POST](MEMSHARE_POST_20261123.md)。作者已据原件落实回执中的 RLSF、UI-AGILE 与三条实质修订限定；只待主会话非作者对当前全日稿执行 DAY，不重跑各回执。
- §2 及上文保留具体外部条件；只有出现具名当窗新证、正式纠错/撤回或受影响版本信号时才再开相应项，不把 Replacement 的定点差分称为全栏扫完。Qwen Coder-Flash 该 HF 仓和 Seed Diffusion 原帖均不倒填。
- 混元完全停查；收口阶段未再写 Books、未改 State/索引或写 Git。一切访问拒绝按限制隔离，不改窗口或旧日归属。
