# 07-23 Daily · 独立 Coverage / 尾批核验（Hume）

本回执只处理 **2025-07-22 北京自然日**，UTC `[2025-07-21T16:00Z, 2025-07-22T16:00Z)`。依据实际 [§2](../../23/README.md#2-来源覆盖)、[首筛](CALIBRATION.md)、[独立准入](INDEPENDENT_ENTRY.md)、[尾批](TAIL_TRIAGE_20261123.md) 和 [Avicenna](REVIEW_AVICENNA.md)。未重扫每周源；未用 Catchup；混元零请求；不重试已拒绝路径或读取操作性风险内容。只写本回执。**Coverage 未通过，DAY 不签**：有明确正常可做工作，不把它们列为外部保留。

## 原榜与实际分母

独立获取 [arXiv 官方 07-22 CS 历史页](https://web.archive.org/web/20250722120321id_/https://arxiv.org/list/cs/new)，HTTP 200，4,355,708 bytes，SHA-256 `aa7e20315861d388cb7750e89d8a330c0a9717f8150df2bda39264c068ee26f0`。页头 `Tuesday, 22 July 2025`；按三个独立的 `dl#articles` 读取标题、类别、注记、原锚和 ID，New #1–813 / Cross #814–945 / Replacement #946–1461，**813/132/516，1,461 个不同 ID**，末条 `2507.13626`；提交和抓取时间均不代替公告日期。跨列及主题路由只作为定位，不是逐篇审阅。作者的 97 是 12 类 New/Cross 标题线索，不是 97 项完成。独立尾检只读高信号具名题摘及版本差分，不重做原 24 篇的标准审阅。

实际 §3 与 §4 各有 24 项：22 个 arXiv New、Qwen3-Coder 一个新增发布、Kimi K2 一个旧家族重要披露（不重复评分）。是**已有稿件**的计数，不是最终候选范围。Kimi Ch36 复用 Gibbs 的[实际 POST](KIMI_BOOKS_POST_20261123.md)，不重开书稿。实际 Avicenna 已处理[最后七项](REVIEW_AVICENNA.md#后七项实际正文与必要证据)：旧 hold #365 的回合内/跨回合 PF、#315 的峰值显存/仅 backbone 大小/单步时间、#362 的向量产出端与蒸馏成本，均已在实际 §4 定点读到按回执落实的文句；不重审其原件。§5/§6 仍描述旧停点，须由作者按后续实际处置同步。V3 机械校验通过当前草稿，不代语义。

## 具名可执行项

| 原榜 / 入口 | 独立结果与最小下一步 |
| --- | --- |
| New #312 [Subliminal Learning，Anthropic Alignment](https://alignment.anthropic.com/2025/subliminal-learning/) | 具名作者公开稿标 07-22，原榜 #312 为 `2507.14805v1`；是**一个家族**，不是 Anthropic 行的零结果或另加两条。只准良性蒸馏数据 provenance 及有/无同底座的对照；材料中的风险诱导或操作不取。可只采用防御、审计读数和边界；若正侧不能从风险材料分离，明示隔离。 |
| New #813 [Diffusion Beats Autoregressive v1](https://arxiv.org/abs/2507.15857v1) | **准入，拟标准 6（2+2+2）。** 完整题摘：固定有限唯一数据、增加重复训练计算时，掩码扩散/AR 的排序可反转；改变数据与计算受限时的建模选择。只取 v1 的 unique-token、训练算量、验证/下游对照，数据增强是解释而非已隔离原因；不套线上成本。定点查过实际 repo 只见后日 v3 修订，非本窗 v1 已审。 |
| New #735 [CoLD v1](https://arxiv.org/abs/2507.15698v1) | **准入，拟标准 5（2+1+2）。** 完整题摘：过程奖励若在语义/正确性不变时偏好较长步骤，会污染选择；比较去除长度偏置后步骤分辨与 MATH500/GSM-Plus 任务质量。局部看同义改写控制和预算，不把短当真值；前置匹配失败即收窄。 |
| New #805 [GUI-G² v1](https://arxiv.org/abs/2507.15846v1) | **准入，拟标准 5（2+1+2），仅通用离线定位测量。** 以连续位置奖励代只看命中，核同模型二值对照、定位指标和较小目标的反侧，不取在线自主执行或操作。定点查到后日已有 v2 表格补正，不能替代本窗 v1 的机制/评价，也不重列后日三格。 |
| Replacement #1288 [Draft-based Approximate Inference v2](https://arxiv.org/html/2506.08373v2#S6) | **实质差额，需入窗审阅，不重复评分。** 旧 [v1](https://arxiv.org/html/2506.08373v1) 无 SpecPrefill，且 repo 已有 v1 独立历史归属；v2 §2、§6.1–6.3、Tables 4–5/Fig. 6 新增基线。例 Llama LongBench 的同报告容量 `Cmax=1024`，SpecPC/SpecPrefill 平均 43.73/43.00，few-shot 59.74/62.18 反向；v2 报 lookahead 1/8，不是同 draft 预算。不同模型的单 H100 TTFT 测量含 draft/辅助模型，只到首 token，不推出 E2E。只核 v2 对照增量。 |
| Replacement #1292 [Dynamic Context Tuning v2](https://arxiv.org/abs/2506.11092v2) | 官方明确 withdrawn，1 KB，作者拟彻底修订；排除当窗版本，不评分，不保为访问缺口。旧 v1 不用作本日的新有效证据。 |
| Replacement #1222、#1114、#1235 | [APIGen-MT v4](https://arxiv.org/html/2504.03601v4#S5.SS3) 的作者注是 Fig. 6 typo；[v3](https://arxiv.org/html/2504.03601v3#S5.SS3) 与 v4 邻文、图注同述 pass-hat-k；只比图资产/实际刻度，不能凭同图注确认纯排版。另 [ChronoSense v2](https://arxiv.org/abs/2501.03040v2) 指明扩大测试集、[LLM Intrinsics v2](https://arxiv.org/abs/2504.11704v2) 指明 LoRA 从 Granite 3.2 换到 3.3 8B；均已确认原栏、精确版本及可读原件，仍需按下节所述窄比较，不当无信号或普通保留。 |

上表保留发现时停点；三项 Replacement、#312 和上面四条新增正文的实际复核见下。

## 三项直接版本差分

- **#1222 APIGen-MT v4，实质图表纠正，仅报告，不重复评分。** [v3 Fig. 6](https://arxiv.org/html/2504.03601v3#S5.F6) 与 [v4 Fig. 6](https://arxiv.org/html/2504.03601v4#S5.F6) 的各自官方 SVG 均实际获取并渲染。左 Retail 图 GPT-4o 在 `k=1` 约 **0.46→0.63**、Claude 约 **0.50→0.70**，是在各图刻度上读出的近似值，非精确表值；右 Airline 的四条线及相对排序未见同样量级改读。正文 §5.3 和图注仍为同一默认用户模拟、重复任务成功概率语义；作者仅称修 typo，未交代哪次数据生成出错，也未证明重跑。记为 Retail 图的更正，不能沿用 v3 数值或把它当模型或流程增益。只取良性评测图，未扩大到过程。
- **#1114 ChronoSense v2，实质评价修订，仅报告，不重复评分。** [v1 §3.3 与 Table 3](https://arxiv.org/html/2501.03040v1#S4.T3) 对 [v2 §3 统计与 Table 1](https://arxiv.org/html/2501.03040v2#S4.T1)：每 Allen relation / temporal arithmetic 测试单元由 50 扩至 500，训练/验证仍为 4,000/500。Allen 的 Gemma2-9B（v2 列 `-it`）1→3 shot 从 v1 的 **.74→.79** 换成 v2 的 **.75→.26**；GPT-4o 3-shot 两版均 .95。影响是否把多给例子当稳健改善；v2 有标记异常单元，未核同一 checkpoint 及匹配样本，因此不是扩大测试集的单因素因果，更不另建 Books。
- **#1235 LLM Intrinsics v2，实质检索/迁移方差，仅报告，不重复评分。** [v1 §2.2](https://arxiv.org/html/2504.11704v1#S2.SS2) 和 [v2 §2.2](https://arxiv.org/html/2504.11704v2#S2.SS2) 的 Tables 2–3 同样数字只更换 LoRA 行标签（3.2→3.3），而 v2 Table 6 仍写 3.2；**不采这些重用数字证明迁移提升或无损**。实际新增 [v2 §3 Tables 8–9](https://arxiv.org/html/2504.11704v2#S3) 区分新增查询策略在相同报告的 top-50 口径：Query Expansion vs Query Rewrite LoRA 的 Recall@50 **87/84**，RAD-Bench@50 却 **67/68**。另 [附录 Tables 23–26](https://arxiv.org/html/2504.11704v2#A1) 给直接跨底座比较，Table 23 MT-RAG answerability weighted F1 **90.5→90.0**。底座/适配器评估确有新控制，成本与迁移结论仍有限；Ch76 只接已有分责。

三条都在官方 Replacement 对应栏，正文提交日期早于公告不妨碍其当窗修订事件；三条均不另评分。#1292 撤回复用上表既定终态。

## #312 安全处置及 §2 可用来源表述

[Anthropic Alignment 作者发布](https://alignment.anthropic.com/2025/subliminal-learning/) 明标 `July 22, 2025`；[精确 arXiv v1](https://arxiv.org/abs/2507.14805v1) 提交行是 07-20，**本窗公开锚是** [官方 CS New #312](https://web.archive.org/web/20250722120321id_/https://arxiv.org/list/cs/new#item312)，非以 Blog 当前页面或提交日代替公告。建议 §2 写「主 Research 回放仅栏目框架；另定位 Alignment Science 同日具名作者稿，与 New #312 同家族；来源身份/日期明确，处理限数据来源与审计，不能代正式目录全覆盖」。

**本窗登记来源、技术部分隔离不入 §3/Books，不阻塞。** 可独立拆出的高层告警仅是良性输出外观不等于数据来源或下游行为已获验证；作者的良性观察限所测底座组合，不作一般因果、覆盖保证或防护有效性结论。未采用训练方法、隐蔽诱导、轨迹、代码或可复现配置。只在日后有可独立阅读的良性防御对照（例如数据来源审核的误拒和保留效用），且有对照人口时，才重开正面技术采用。

## 四条已写 §4 的独立 Evidence 读回

实际稿在原 24 条后新增 [§3–4 四项](../../23/README.md#diffusion-under-data-constraints-v1)：三项新家族、一个旧家族版本事件，故当下是 **28 条已写记录**，不是覆盖终态。

- **#813 须点修一句，处置保持仅报告。** 实核 [v1 §3.4/§4.1，Figs. 1–2](https://arxiv.org/html/2507.15857v1#S4.SS1)：25/50/100M 为 unique-token 档；Fig. 1 主图显示 50M 与 100M，25M 在附图。Fig. 2 的 100M 比较报 diffusion 500、AR 50 epochs 为各自最低 loss，单 epoch 10.65/7.07、延长搜索后 3.55/3.71（diffusion/AR）。实际稿删「已到所试最大轮次」：§3.4 明示全实验可到 800 epochs（80B total），原图只支持所画网格内最优，不可写成实验上界。Ch7、生成成本和非因果限定不变。
- **#735 通过，仅报告。** [v1 §4/Table 2](https://arxiv.org/html/2507.15698v1#S4) 的 Llama-3-70B-Instruct / Base-PRM，在固定候选 Best-of-16 依步骤最小分选答，MATH500 44.8/555.7→48.0/370.4 对应 Vanilla→w/o Joint；不用 Table 3 的另一消融冒充同对照，候选生成仍付费。实际正文表述成立，建议可直接加 `Table 2、best-of-16` 便于复查。
- **#805 通过，仅报告。** [exact-v1 §4.3/Table 2、Fig. 4、Table 3](https://arxiv.org/html/2507.15846v1#S4)：ScreenSpot-v2 93.3/87.4、距中心诊断抽 10 个初始错例且逐测点取 8 个响应；ScreenSpot-Pro 总分 47.5/47.3，Avg Icon 19.6/21.0 反向。文章的离线不同对照没有被正文写成真实执行或权限、稳健性认证。不使用后日 v2 表格改动。
- **#1288 通过，仅报告；一处可选术语收紧。** 实对 [v1](https://arxiv.org/html/2506.08373v1) 无 SpecPrefill，及 [v2 Tables 4–5/Fig. 6](https://arxiv.org/html/2506.08373v2#S6) 单 H100 首 token 计时和 Llama LongBench 的均分 43.73/43.00、few-shot 59.74/62.18，非相同 lookahead（1/8）；已在实际 §4 保正反侧与非 E2E。`Cmax=1024` 在该比较可明确写「目标模型的保留 prompt token 上限」，不是物理字节或辅助端 cache 容量。

## 31 条版的实际点修读回

**通过所问的实际写回。** 实报 [§3/4](../../23/README.md#4-证据与知识整合) 中 #1222 保两图、Retail 图读数近似和不能证重跑；#1114 保 50→500 分母、Gemma few-shot 反向与 GPT-4o 不反向；#1235 保标签矛盾、不采用旧数字及两项确新增读数；#813 已改成「该图比较网格」。#735 已加 Table 2/best-of-16、#1288 已写目标模型保留 prompt token 上限；#312 已实落 §2 日期/同家族及 §5 隔离，无技术正面采用。计 25 arXiv New + Qwen 1 + Kimi 1 旧家族新披露 + 4 重要修订 = **31 条实际记录**；不重开早先 24 或 Kimi POST。§5 「另三项重要修订待实际读回」应指回此处已过；仍不能因此签 Coverage/DAY。

## 机构实际日期切片及边界

| 范围 | 本轮独立核到的范围或明确复用 | 判定边界 |
| --- | --- | --- |
| OpenAI | 本轮重取 [07-23 Research Index 历史帧](https://web.archive.org/web/20250723120604id_/https://openai.com/research/index/) HTTP 200，39,735 压缩字节，解压为 257,647 字节；实际首屏 9 张有日期卡，首张 Penda 07-22，随后两条 07-17，最晚读到列表尾的 04-16。页面还有 `Load more`，首屏不是全站。 | Penda CMS 的 `publicationDate=2025-07-22T10:00` 无 offset，不能当 BJT 精确发布时间；当前稿只按日期标签/首屏排除。原发布是临床特定实施评价，不作通用系统、模型或医疗结论。另核 [Stargate 扩容合作](https://openai.com/index/stargate-advances-with-partnership-with-oracle/) 与 [经济分析](https://openai.com/global-affairs/new-economic-analysis/) 都标 07-22，分别是资本/容量计划和应用经济研究，不增训练、推理或 Agent 可验证机制。首屏从 07-22 顺排跨过窗口，非要把更旧的动态页变成常规队列。 |
| Anthropic、Google | Anthropic 具名稿见上；框架型历史主目录缺片保留。[Google Research July Blog](https://research.google/blog/2025/07/) 实见 07-24/07-22 LSM-2/07-17，早稿 [2506.05321v1](https://arxiv.org/abs/2506.05321v1) 重用既有 masking 证据；[DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/) 真实选编边界是 2025-12-03 至 04-22，近窗顺序 08-01/07-21/07-16，中无 07-22 条目。 | 可写 DeepMind **选编可见流已检查**，不代表完整历史 Google Research Pubs。DeepMind [IMO 稿](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/) 仅用页面 07-21 标签作边界线索，不移作本窗训练新机制。独立的正式 Pubs 仍只在获得当窗档片时重开。 |
| Meta、智谱、MiniMax | Meta 工程稿复用作者提取的 `18:45:16Z` → 07-23 BJT，不替 Publications。[GLM-V 官方仓](https://github.com/zai-org/GLM-V) 的具名记录 07-01 模型、07-16 奖励工具公开；[GLM-4.5 作者稿](https://z.ai/blog/glm-4.5) 标 07-28；[Z.ai 发布说明](https://docs.z.ai/release-notes/new-released) 实际可见尾端仅到 09-30，不是目标日研究目录。MiniMax 两条官方 News 直接回读：[技术研讨](https://www.minimax.io/news/minimax-m1-technical-seminar-2) 标 **07-14**，[Together AI 上线](https://www.minimax.io/news/minimax-m1-now-available-on-together-ai) 标 **07-23**，后者是渠道不是新架构。 | 支持的只是上述具名切片；Meta/智谱正式历史目录、MiniMax 技术或 Agent Blog 外缺只在可定日当时目录或同日具名技术原件出现时重开。不要用当前页面、后期抓取或这些邻接日期签全源；不是永久 DAY blocker。 |
| DeepSeek、Moonshot、ERNIE、MiMo | 独立读回 [DeepSeek Research](https://www.deepseek.com/en/news/) 同栏 10-21/05-14 和 [API 日志](https://api-docs.deepseek.com/updates/) 08-21/05-28；[Kimi Blog](https://platform.kimi.com/blog) 08-01/07-17/07-11；[ERNIE Research](https://ernie.baidu.com/research/) 08-14/06-30，清单旧中文 Blog 路径实际落当前首页并指回 Research；[MiMo Papers](https://mimo.xiaomi.com/) 09-19/06-04。 | 仅上述可见列表；默认分支窗口响应重用报告已有记录，本轮不冒充重测。Kimi POST 不重开。 |
| Qwen、Seed、停查及触发 | Qwen 固定制品 15:54:28Z 与下窗 parser 的 17:23:04Z 用[既有独立日期回执](INDEPENDENT_ENTRY.md)；Seed 两流范围用作者 18+18，GR-3 早卡日标和窗内 Blog/公告用既有非作者正控。LaCache 新核 ICML/PMLR，触发内嵌 §2 或现有外缺记录即可，不泛扫会议；OCRM OpenReview 同核 PDF 无首次公开日，论坛已验证不重试。混元零请求。 | GR-3 只在可定日 07-21 同核心正文重开；OCRM 只在可定日同核公开历史重开。不把被停查、拒绝或必要原件不足改写成零命中。 |

### 日期弱信号

- **LaCache #25**：[ICML 具名海报页](https://icml.cc/virtual/2025/poster/45236) 和 [PMLR 267](https://proceedings.mlr.press/v267/shi25b.html) 与 [v1](https://arxiv.org/abs/2507.14204v1) 均有同一层间支持与压实核心；会方页直读只显 `2025 Poster`，出版条目给 07-13–19 会期，不给可证网页/PDF 最早公开的日期。该篇的 OpenReview 官方指针显示浏览验证，作者仓历史已有 403，不重试。只以可定日当时同核正文（可读大会历史或机构原件），或指明 v1 相对会稿的实质差额重开；这次不把它转为确定当日首发，不等待一般网络搜索。
- **SpeedLLM #1、OCRM #644、GR-3 #637** 复用 [独立首批的冲突与正控](INDEPENDENT_ENTRY.md)：会议/印刷及 arXiv 时间角色、早接收与无日期全文、早目录卡与本窗 Blog/公告分别保留。不把投递或会期当公开；外部日期所需正控未出现前隔离，不挡其余工作。
- **Cross #939** [精确 v1](https://arxiv.org/abs/2507.15776v1) 的同 DOI/题摘已由[出版方元数据](https://www.tandfonline.com/doi/abs/10.1080/17588928.2025.2532604)标 `Published online: 17 Jul 2025`，[NLM](https://pubmed.ncbi.nlm.nih.gov/40673431/)同身份同日；v1 只有同核心分解与迭代上下文论点，未见本窗独立差额。出版方直连 403 未重试，未用其正文；已足以排除作本日新家族。

### 分层普通排除和安全／纠错信号

- **普通 New / 应用或仅接近**：本轮实读 #57 航空拼车、#404 电力交易完整 v1 题摘，均只证领域规划/交易任务，用 Agent、RL 或 attention 不改变主线；复用独立 #52 平台元数据图没有可核 lineage 完备性、#663 云边路由没有同信息的简单门控对照。#220 多光谱检测题名与官方跨参数融合注记，目标为检测器专用视觉效果，不因 `Under Major Revision` 进入本日模型工程。OpenAI 的经济/容量和 Penda 三个机构排除另见上表。此组不是所有 New。
- **普通 Cross**：#819/#823 生理信号专用、#876 材料学的 LLM 知识、#902 贫血应用，只按明确题名/任务层排除，不看领域过程；补读 [#874](https://arxiv.org/abs/2507.14507v1) 时序扩散综述及 [#880](https://arxiv.org/abs/2507.14652v1) Bayesian HMC 的精确题摘，前者整理预测方法、后者提高统计参数采样，不是生成模型 serving；#844 工业预测维护的 overlap 注记与项目无关。未把其他 Cross 都作论文审阅。
- **强撤回／同证据排除**：除 #1292，[#949](https://arxiv.org/abs/2006.13456) 为理论论证错误撤回，[#1155](https://arxiv.org/abs/2502.14916) 为拟修改补实验撤回，不评分不采用。普通相关 Replacement 抽一项 [#1160 KVLink v2](https://arxiv.org/html/2502.16002v2#S3.SS4) / [v3](https://arxiv.org/html/2502.16002v3#S3.SS4) 核相同 §2 机制索引和 Table 2 所对读结果，没有由该切片识别决策差额；不写成全文/所有指标恒同。#1395 `ongoing` 综述不是机制修正的正控。
- **#253/#312/#539/#546 防御边界**：#253 复用非操作隔离；#312 实报已隔离。 [#539 的 v1 §3.3.2](https://arxiv.org/html/2507.15286v1#S3.SS3) 的 SFD 实在各场景分别取 Youden 阈值后比较 FPR 波动，**不是同一个预先固定的全局阈值**；故初筛所提部署低误报验收尚不成立，只记录这一防御性反侧，不用构造方法或混杂结果入候选。 [#546 v1 的结论/限制及 Table 1 说明](https://arxiv.org/html/2507.15296v1) 只支持单轮英语 API 环境失效分层，表人口依条件生成，不能把它当自然故障率或独立可靠性基线。仅保非操作风险资格，不复刻；只在能单独支持正常输入/误拒且安全可读的独立测量出现时重开采用。两项请作者将原「窄准入」同步为此限定或说明不同的独立入选依据，不以风险注记写成未读待审。

## Coverage 仍真正可执行：四条，不等外部档片

1. **New #70 `2507.14298v1`（ChartScope），仅窄新增评价。** [同核旧 v1](https://arxiv.org/html/2407.14506v1#S3) 已有图/数据独立合成、text-only/data-driven QA、图表对齐与测试时先取数；[同核 v3 §2.3](https://arxiv.org/html/2407.14506v3#S2.SS3) 已描述 20 类、三阶、部分无标注和 answerability/correctness 的基准内容，不把 ChartDQA 名称当全新基准（v3 提交时间不代公开日）。旧 v3 已列举 MMC 与 ChartX，但本窗 [§4.2/Table 2](https://arxiv.org/html/2507.14298v1#S4.SS2) 才有 ChartScope 在真实来源 MMC、合成 ChartX 上的受测比较：同表 3.1B@768 报 0.59/35.7 对 TinyChart 0.57/33.4，Chart-to-Table 却 93.3 低于 93.8。同大小不锁训练或数据，MMC 表注也有训练数据来源条件。可执行只剩作者采用或具理由排除这条跨测试人口的评价差额，不复收训练、基准或猜同核历史时刻。
2. **New #433 `2507.15064v1`（StableAnimator++），窄新几何对齐。** [旧 v1](https://arxiv.org/abs/2411.17697v1) 已有图像/面部通道、身份模块和后端，不能全家族重收。 [本窗 §IV-E/Table III](https://arxiv.org/html/2507.15064v1#S4.SS5) 有无学习预测的几何对齐消融，MisAlign100 `w/o Prediction`→完整 FVD 571.56→384.27；还列旧基线，但不能把同一小数据集升为普遍生成收益。仅作者在有边界可独立读的姿态几何对齐与受控图像结果上给窄处置；不取身份重建、现实使用操作或实现。行政 overlap 不是自动拒绝。
3. **Replacement #1187 `2503.09516v4`（Search-R1），实质新增基线，不重复评分。** [v3 §4/Table 2](https://arxiv.org/html/2503.09516v3#S4) 无 Rejection Sampling；[v4 §4/Table 2](https://arxiv.org/html/2503.09516v4#S4) 加入两组，Search-R1 原有行未改。两组新增行平均 EM .348/.265，同组 Search-R1-base .431/.303；第二组同表普通 RAG .270 高于新增 .265。作者只需核新增训练基线的同题模型组、候选与训练预算限定，不签 RL 独赢机制或线上工具执行。
4. **Replacement #1306 `2506.19037v2`（Plan for Speed），实质新评价，不重复评分。** [v1 实验](https://arxiv.org/html/2506.19037v1) 已有 Dilated Scheduler 和条件熵论点，无 `MMLU-Pro`；[v2 §§4.3–4.4 Tables 2–3](https://arxiv.org/html/2506.19037v2#S4.SS3) 才增加 BBH/MMLU-Pro 与调度/规划器拆项。LLaDA-Base、B32 的 MMLU-Pro，Conf. 24.11、DUS 32.50；表称 6.4×是标称步次/调用减少口径，不能签墙钟。附带反侧：§4.4 的自信规划在所测固定 k 对照优于 dilated-incremental，不宣告每个调度都优；只需作者以已核新量尺限定报告，不复收旧机制。

以上四条有正常可读原件，不是外部保留。机构的具体日期切片、普通分层与高信号已推进到此，不要求再扫宽表。**DAY 维持具名停点**：作者落实这四条的证据／资格及去留，并把 §2、§5、§6 的过期状态和覆盖限制按实际更新之后，再点验它们和最终分母；不以历史目录的必要外缺、停查或 403 要求无限重试。

## 35 条版独立验收 · 精确停点

实查 [§3](../../23/README.md#3-候选与判断) 35 行与 [§4](../../23/README.md#4-证据与知识整合) 35 个证据段：27 项 arXiv New、1 项 Qwen、1 项 Kimi 既有披露、6 项 Replacement；当前表 28 个给分首列/发布、7 个“不重复评分”披露/版本事件。Books 实际 5 已有覆盖、29 仅报告、1 整合，未见空处置。此为该次读回快照，不是最终签收。

| 最后四项 | 实际写回与所需改动 |
| --- | --- |
| [#70 ChartScope](../../23/README.md#chartscope-v1) | 47.1/38.3 和 PlotQA 另协议的边界正确；**实际 §3/§4 需要把既有与新差额改对**。现段只链旧 v1、写「ChartDQA 人工筛选重新分组」，承载准入的 answerability/correctness、20 类、三层、部分无标注及人为筛选在[同核旧 v3 §2.3](https://arxiv.org/html/2407.14506v3#S2.SS3)已经同时存在。最小替换：§3 贡献改「在已有图表评测定义上，新增真实 MMC 与合成 ChartX 的比较，且 Chart-to-Table 并未同向」；§4 开头链接旧 v3，删「重新分组」的新增归因，再落 [本窗 Table 2](https://arxiv.org/html/2507.14298v1#S4.SS2) 同为 3.1B@768 的 ChartScope / TinyChart 报告结果：MMC .59/.57，ChartX 35.7/33.4，Chart-to-Table 93.3/93.8。不同模型和训练预算不隔离因果。只保该新增对照，不凭行政 overlap 自动决定家族身份。 |
| [#433 StableAnimator++](../../23/README.md#stableanimator-v1) | **通过。** [精确版 §IV-E/Table III](https://arxiv.org/html/2507.15064v1#S4.SS5) 同 MisAlign100、去学习预测 vs 完整的平均姿态欧氏距 .345/.105、FVD 571.56/384.27；正文只保几何消融和有限数字，无身份实施或部署外推。旧 v2 题摘亦未出现学得的姿态对齐。 |
| [#1187 Search-R1](../../23/README.md#search-r1-v4) | **技术证据通过**。[v3/v4 Table 2](https://arxiv.org/html/2503.09516v4#S4) 中原 Search-R1 行不变，新增 7B/3B RS 基线、3B RAG 反侧及预算限制均准确；**§3 审阅结果须「标准完成」改「深入完成」**，只深入变化的表/基线，非重读旧机制或重新评分。 |
| [#1306 Plan for Speed](../../23/README.md#plan-for-speed-v2) | **技术证据通过**。[v2 §§4.3–4.4 Tables 2–3](https://arxiv.org/html/2506.19037v2#S4.SS3) 的 24.11/32.50、55.00/49.33/61.33 完全对应实际模型、B 与列；§A.2 区分函数调用数而非墙钟。**§3 审阅结果同样须「深入完成」**，不重复评分。 |

- **Coverage：本次约定发现范围达到有界停点。** §2 已见 DeepMind 选编边界和 arXiv 分层凭据；§5 已见 #539/#546 不采用及精确重开条件。四条先前的正常候选已逐条写，ChartScope 余项是纠正证据归因，不是继续搜索。没有新具名的必须抓取入口；不要泛扫或重试拒绝。作者终态可把 §2 的 arXiv 从「未完成」改为「已检查」并链接实际范围；§5 将 Anthropic 主目录、Google Research Pubs、Meta、Z.ai、MiniMax 与 OpenReview 对应 §2/本回执明确写成隔离的外部保留，不把它们充当完整覆盖或日级阻塞；混元仅用户重启。
- **Evidence：暂未通过。** 已实际核到三条末项的技术证据、ChartScope 的最小修正以及两条修订深度标签；V3 在该快照实报这两行错误。还须对齐独立证据的原 24 项覆盖：目前可定位 [Avicenna 12 项](REVIEW_AVICENNA.md)、Kimi 实际 POST 与本回执 11 段；[Epicurus 首批准入](INDEPENDENT_ENTRY.md) 明说不签标准证据。未见其余 11 项的独立实证路径：Mangosteen、AgentFly、Being-H0、Small LLMs/ToM、LEAR、Qwen3-Coder、三条推理论文（Communication / Efficient / New Bottleneck）、UFO、Selective Translation。这不判它们未做过；可复用具体非作者回执（注明实际 §4 及必要原件），而非重新校准或无差别重读；若无才定点补独核。
- **Books：通过现有处置层与唯一实际写入。** 复用 Gibbs 的 [Kimi Ch36 实际 POST](KIMI_BOOKS_POST_20261123.md)，惟一新增章段，不重做；最后四条「仅报告」维持，不新增 Books 提案。其余项处置数如上，Evidence 的覆盖缺口不转换为另写 Books 的任务。

**DAY 未通过，准确停点：** ChartScope 两处归因点修、Search-R1/Plan for Speed 两个深度字段、补齐原 11 项独立实证路径或实际补核；随后仅读回这些差分、核 §2/§5/§6 及 V3。外部日期/档片已按证据边界隔离，不是阻塞项。不写日报、共享页或 Git 索引。

**作者并行修改后的定点复读：** Search-R1、Plan for Speed 两行均已是「深入完成」，重跑 V3 通过；这两个字段不再待办。ChartScope 已换链接到旧 v3，但实际 §3 仍以旧基准设计作差额，§4 仍写「人工筛选重新分组」而未给上表新增对照；应直接链旧 v3 的 `#S2.SS3`、按上表换两处。其余独立证据路径和 DAY 停点不变。

## 原 24 项的前七条独立实际 Evidence

仅对读指定七段的 [实际 §4](../../23/README.md#4-证据与知识整合) 与精确 v1。已查本日具名回执；[Epicurus](INDEPENDENT_ENTRY.md) 不签标准证据，故复用其日期/身份与 LEAR 已实读的限定反侧，再补必要表和实际正文；[后批准入](TAIL_TRIAGE_20261123.md) 的 #69/#74 也不代实证。没有重筛、重开 Avicenna/Kimi 或查其它日期。以下全为标准证据，不扩大审阅。

| 项目 | 精确原件与当前正文结论 |
| --- | --- |
| [#230 Mangosteen](../../23/README.md#mangosteen) | **通过，已有覆盖 Ch27。** [v1 §6.1.1–6.1.4、Tables 3–4](https://arxiv.org/html/2507.14664v1#S6.SS1) 核实五个 Common Crawl 累加变体及两份 FineWeb2 各以 10B token 训练独立 GPT-2；202M→25.1M 是 Common Crawl 文档存量，不是消费量。对已清洗 FineWeb2 再清洗，Thai LLM Benchmark 平均 2.55→2.49，而 SEA-HELM 两项均分 11.34→15.68，不能统一写成再清洗都降或都升。原段已限定反侧是特定 Thai benchmark，不从小 GPT-2 归因 8B；可补两套相反均值，非通过条件。[Ch27 过滤](../../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么) 已分降噪和选择偏差。 |
| [#359 AgentFly](../../23/README.md#agentfly) | **通过，已有覆盖 Ch32。** [v1 §§2.1–2.3](https://arxiv.org/html/2507.14897v1#S2) 把链级等待和恢复交异步 rollout，verl 集成 vLLM 的异步生成；[§3 的多轮 PPO](https://arxiv.org/html/2507.14897v1#S3) 将自产 token 与工具观察分别标记，后者保留在后续输入，但不进入同一 actor 动作的 loss，作者还在 advantage 上用 mask。Figs. 3–4 主要是训练 reward，算法间近似趋势或较低的 REINFORCE++ 不给同步/异步匹配墙钟或证明无偏 credit。只读接口、良性统计；[Ch32](../../../../../books/part-04-training-system/32-ppo.md#工具轨迹中哪些位置属于policy动作) 已明确可见状态和动作资格分开，不另写调度。 |
| [#684 Being-H0](../../23/README.md#being-h0) | **通过，已有覆盖 Ch26。** [v1 §§3–5、§6.6/Table 7](https://arxiv.org/html/2507.15597v1#S6.SS6) 中，人类视频表示与目标机器人适配分开；同架构无 physical instruction tuning 的 InternVL3 是论文指定对照。每任务随机目标初位的 20 次试验，Pick-Place 已见物 Being-H0/GR00T/InternVL3 为 .75/.75/.55；未见物 .65/.40/.55、拥挤 .60/.50/.50，不混读任务列或称全面严格胜。原段不把重建、固定台架和任务成功互相替代，也不授动作操作或安全。实读 [Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从图像与视频制备动作监督) 已要求几何/监督、本体适配与真实闭环分验。 |
| [#780 Small LLMs / ToM](../../23/README.md#small-llms--theory-of-mind) | **数据与边界通过；§4 一处术语待改，仅报告。** [v1 §§3.2、5/Table 1](https://arxiv.org/html/2507.15788v1#S5) 明确主实验未用 HiToM 四阶、OpenToM 与 FANToM List 训练或验证。单训 Hi 的四阶 94.2 对基座 35.8；Hi-Fan-Exp 在 OpenToM 总分 59.4 对 CoT 59.2，在 FANToM List 总分 41.8 对 CoT 43.0，不认没有任何迁移或跨集稳定增益。实际末句「训练内、已知结构插值和独立新题型分账」中，改为「训练内、同族未见阶数外推与跨分布／输出格式迁移分账」；四阶不是在训练阶数之间插值，另有四阶训练的消融不能反标主实验。 |
| [#678 LEAR](../../23/README.md#lear) | **通过，已有覆盖 Ch76。** 复用 Epicurus 读到的证据提取/理由与批长度反侧；实对 [v1 §§4.3–4.6 Tables 4–6/Fig. 5](https://arxiv.org/html/2507.15586v1#S4)：作者明确 Fig. 5 的 reward 与 Table 4 下游使用的 generator 不同，7B 的抽取证据奖励低于理由一臂不是 Table 4 的 QA EM。单 A800、1.5B、B64、最多 768 token，Table 5 提取均摊秒/题 FilCo .68、CoT .65、LEAR .40；作者用输出长度分散解释批内反转，不写已隔离因果。Table 6 HotpotQA 单用证据答案奖励 19.73，低于理由 20.30；EM 非证据召回。 [Ch76 packing](../../../../../books/part-07-agent/76-rag.md#packing-提交的是有预算的实际证据而非完整排名) 已要求验 reader 真正拿到的证据、分母与预算，不增线上尾时延结论。 |
| [#69 Unary Feedback Optimization](../../23/README.md#unary-feedback-optimization) | **通过，仅报告。** [v1 §§3.2–3.4、4.1–4.2 Table 1/Figs. 6–8](https://arxiv.org/html/2507.14295v1#S4) 核实答案检查形成失败后的新观察；晚成功折减、重复/格式和 PPO 一起参与，不能拆归单比特。Qwen2.5-3B-Instruct、200 更新、五回合评价，MMQ-Math 同任务相对单轮 RL 79.7→88.5；HotPotQA 训练到 TheoremQA 31.8→29.2，而正文 +0.9 的基线是无 RL 的 28.3。Fig. 6 的五回合评价不显示十回合训练有显著追加收益，非预算普适上界。已有 Ch32 观察/动作分工，无真实用户反馈或等墙钟证据。 |
| [#74 Selective Translation](../../23/README.md#selective-translation) | **通过，仅报告。** [v1 §§3.1–3.5、4/Tables 1–3](https://arxiv.org/html/2507.14304v1#S4) 只读无风险的结构保持与数学质量测量。固定 Nemotron-4-Mini-Hindi-4B-Base、200K 英语，60K 过滤印地语的 Llama-3.1-405B 整段选择性翻译对 GCP 的 GSM8K-Hi 为 42.15/38.36；200K 未过滤印地语是 43.44/44.50 反向。译器与翻译方式一起变；英印混配与仅印地语也不等训练样本数。原段已明确不能将结构保持当译义无损或单因素收益，只保 Ch27 的数据验收实例。 |

本批 **6 通过、1 术语点修**，四项已有覆盖、三项仅报告，候选与 Books 不变。只需在作者落盘后对读 #780 末句；Qwen3-Coder 和三条推理论文由主会话另安排，ChartScope 另行处理，不签 DAY，不改日报或 Git 索引。

## 独立 DAY · 通过

复核者：Hume（非 07-23 日报作者）。对象为 2025-07-22 北京自然日的[实际六段稿](../../23/README.md)，本节覆盖并关闭上文的 DAY 停点。逐项对齐 §3 与 §4 **35/35**：26 个 arXiv 首列评分家族和 1 个 Qwen 发布（共 **27 项标准评分**）；Kimi 旧家族披露 1、Replacement 6、ChartScope 新 ID 同家族评价差额 1（共 **8 项深入，不重复评分**）。不是 35 个新家族，也不是官方榜的候选比例。

- **Coverage：通过有界范围。** 独立核过官方日榜的 New/Cross/Replacement 813/132/516 和分层普通排除、重要修订与安全信号；实际 §2 的 arXiv 已改「已检查」，DeepMind 选编有具体页段，不代历史 Pubs。末批四条已各有实际去留，没有新具名的常规工作待办。实读 §5 已隔离 Anthropic 主目录、Google Research Pubs、Meta、Z.ai、MiniMax 与 OpenReview 的历史空缺，SpeedLLM/OCRM/GR-3/LaCache 的归属边界，#312/#539/#546 的非操作限制，以及混元停查；有适格原件才定点重开，不把这些写为覆盖事实、正面采用或 Books。未重试拒绝、未用 Catchup。
- **Evidence：35/35 通过。** 复用 [Avicenna 原 12 项及补四项](REVIEW_AVICENNA.md#四段旧正文定点回读)、Kimi 的具名原证与独立实际 POST，及本回执的 **18 项**实证分批。实际 #780 已改「同族未见阶数外推」；ChartScope 已指同核旧 v3 的既有 20 类/三层/可答性设计，只计新 MMC/ChartX 对照（.59/.57、35.7/33.4）与 Chart-to-Table 反侧（93.3/93.8），未重评。Search-R1 v4 和 Plan for Speed v2 的「深入完成」、实添基线、逐题采样和去噪调用数分母已读回；不等同配平训练或实测墙钟。Qwen 两种上下文长度与训练并发已独核；实际 #104 写 §V-C/Fig. 8，#107 分 TP8 参照和 TP128 扫描、附录 GEMV 边界，#626 已分公式定位、平均 expert batch 的参考资格与非同配置图。Avicenna 的 #107/#626 实际写回已见通过，本轮也对读了三段实稿，不再待签该差分。
- **Books：通过。** 实表 **5 已有覆盖、29 仅报告、1 已整合**。复用 [Gibbs 独立 POST](KIMI_BOOKS_POST_20261123.md)，并核了 [Ch36 实段与直接邻接](../../../../../books/part-04-training-system/36-distributed-training.md#L1536)：标记唯一，前为布局迁移，后为接收端转换重放；共置 H800 的共享 PCIe 限制、先同步 H2D 后重叠广播/装载保留，搬运不是发布或训练恢复。其余无所需 Books 写入。

**DAY 语义签收：通过。** 当前草稿 V3 与 diff 检查通过；本回执不代作者实际完成态保存。作者可以把旧进行中、§5 过期的「仍可执行」和 §6 旧「未通过」同步为实际结果，保留已隔离的外部条目，并自读完成稿后交同一复核者做 FINAL 点验。未改日报、Books、索引或 Git 索引。

## 独立 FINAL · 通过

Hume 只读回 DAY 后[实际终稿](../../23/README.md)：头部「完成」，§5 已闭合可执行项，明确「本窗终态保留项」及不用于正面证据、不进入 Books、不支持无遗漏断言，§6「通过」并链接独立 DAY。§3/§4 仍为 **35/35**（27 个评分项、8 个不重复评分事件；5 已有覆盖、29 仅报告、1 整合），本地链接目标 19/19，重新运行当前 V3 与 diff 检查通过。**FINAL 通过**，不重审证据、不重开日期，未改日报或共享文件。
