# 2025-12-29 补查独立复核

复核者：本轮 2025-12-29 sole 独立复核者；未编辑报告、冻结基线或书稿。

## DARE 准入与 PRE

准入通过：作者固定 [README 差异](https://github.com/yjyddq/DARE/commit/03a4c8dc371622a7c81b4051936f40874f434247)实际加入 12-28 的维护公告；[4521b47](https://github.com/yjyddq/DARE/commit/4521b4788a46afd950b372a8890daea6162ff2c0)历史原字段 `2025-12-28T03:34:05+08:00`，README 更新 `03:49:37+08:00`。按作者公告日归补充窗，不从 Git timestamp 推定公开时刻或旧小时窗归属，也不把 2026 报告回投。评分 `2 + 2 + 2 = 6`：真实步骤漏记导致监督条件错位、生成/学习跨接口、可复用的轨迹检查；纠错触发限受影响边界深入。§DAY 下列 BGPO 仅是同一维护批次确有实质变化的额外校准，不另立家族，不替代本处 CJ-GRPO 主命题。

实读 4521b47 diff 与 [末端 producer](https://github.com/yjyddq/DARE/blob/78f756a4d685d7c10feed8dab38eeec6ece0731a/verl/workers/rollout/generate.py#L587-L681)、[actor](https://github.com/yjyddq/DARE/blob/78f756a4d685d7c10feed8dab38eeec6ece0731a/verl/workers/actor/llada_dp_actor_cj_grpo.py#L84-L135)及 [worker](https://github.com/yjyddq/DARE/blob/78f756a4d685d7c10feed8dab38eeec6ece0731a/verl/workers/dllm_fsdp_workers.py#L848-L914)。修复前已经保存了全局初态；缺的是**每块首次循环外写回后**的快照和本次从 mask 变为可见的位置。旧做法即使仍可维持「S+1 个已录状态、S 个掩膜」，也可能让第二步在错误的前态重算；此处 `S` 是实际记录的转换数，状态沿完整序列、动作掩码沿生成段，不是所有张量共用同一个 `T`。actor 从第 i 帧构造 logits，用第 i+1 帧作标签，按第 i 个掩膜裁剪逐步更新；条件性 KL 读取同位置 reference，由 96a03a5 对齐键名。只证静态接线：logp 不是 selector/揭示顺序或整条路径的真实联合密度；同日配方关闭 KL，不能称 reference 分支实跑过。

**必须保留的反侧：** [`fast_reversed_process`](https://github.com/yjyddq/DARE/blob/78f756a4d685d7c10feed8dab38eeec6ece0731a/verl/workers/rollout/generate.py#L587-L681)新增首步记录严格在 `not step_merge`，`step_merge=True` 时在既定合并记录点输出聚合掩膜；[同日 Fast CJ-GRPO 包装器](https://github.com/yjyddq/DARE/blob/78f756a4d685d7c10feed8dab38eeec6ece0731a/verl/workers/rollout/rollout_utils.py#L526-L584)不传 `step_merge`，会沿用默认 `True`。报告须写明修复的是逐步记录分支、不能称默认配方启用或验证了它；不授合并分支在各种提前停止下均完整，也不扩查双缓存等路径。对照为固定源码前后，未跑训练；额外状态保存与按步重算有代价，评测条件、收益及端到端成本未测。

PRE 通过限 [SCAN 拟稿](SCAN.md#12-月-28-日作者发布补检dare-逐步回放修复)中的单段和对应条目。已对读 Books 三背景、当前 [TRAIN-GRPO / Ch33 邻接](../../../../../books/part-04-training-system/33-grpo.md#diffusion-policy-的-credit-需要覆盖整条去噪轨迹)以及 Ch32 的同前缀比率与 Ch34 的离线 preference/reference 边界。Ch33 已解释相邻步合并会丢掉组内较早 token 条件、同 ordinal step 仍需保持各 block 的可见性，以及按揭示时刻重建 old/current/reference 的同一条件；本段实际新增的是生成控制流可能在循环外完成一条转换，终态和 shape 可都正确、而记录遗漏仍改变后续概率的上下文。这不是重复写「保存完整轨迹」，也不接管 PPO 目标推导或 DPO 离线训练；放在现有相邻步合并与时间抽样段之间成立。拟稿的两步例子、记录与有意合并的分责及不以正确终点或 batch 形状认证概率口径，均可采用。PRE 不等窄位已协调、实际保存或 POST；我未编辑书稿。

同批 BGPO / trainer 收窄通过：独立对读 [d4502035](https://github.com/yjyddq/DARE/commit/d45020356a679afd3954cb6dfb6d3f84d946c54e) 的返回值与实际 `compute_policy_loss_bgpo` 入参。旧的对外 `log_prob` 是正逐 token CE；新的对外读数是掩码位置负 CE 按掩码概率**逆权重**求和、跨 MC draw 平均并广播，不能称真实逐 token 概率。旧目标已用 `old_elbo` / `elbo`，新 `old_loss_per_sample` / `loss_per_example` 仍是按 draw 对齐的损失代理；不能把对外量的纠正写成整个 policy 目标换算法。[5321f178](https://github.com/yjyddq/DARE/commit/5321f178d27b2a3e9e219670d4743635a88b5ed1) 的对应分支只在 `rollout_log_probs` 可用、旧 actor 读数已并入时，记录有效响应位置的概率差 max/mean/std，没有触发拦截、自动纠正或等价判定。两处为同一 12-28 release 家族的佐证，仅报告，不追加 Books 命题，不另计候选。

## POST

结论：Ch33 实际写后通过。作者已 SAVE、自读后，本人从磁盘重读 [Ch33](../../../../../books/part-04-training-system/33-grpo.md#diffusion-policy-的-credit-需要覆盖整条去噪轨迹) 980 行新增完整段、前侧真实填充与有意合并、后侧按揭示时刻重建与抽样，以及 5299 行实际 Review notes 末注；两段与 SCAN 已审 PRE 逐字一致。限定 diff 仅该段及对应末注，未改邻段、未把 BGPO 代理塞入此处；`git diff --check` 及两个五层相对回链实际落到 Ch33。动态行号仅定位，校核片段（自前侧完整段到后侧完整段，含末注）SHA-256：`4377fc376ac4d2b3ce523c1ac3dcb307fc237ab77ac444d2d6d6e62df09b30ab`。不据书稿文字推断默认配方、训练正确性或性能。POST 不是日报 DAY/FINAL。

## DAY

结论：通过。实际读完当前磁盘[进行中稿](../../29/README.md)六部分（SHA-256 `68b55476a12cbbf535295eb9b74db4aec47c74958f501cabcd8ade7db1ac91e2`）；早时点 DARE 未处置的异议已解决。作者可据此一次性保存终稿：将进行中、待整日复核的当前措辞换为实际验收状态，§6 写同一独核者、通过和检查范围，引用本记录；无需仅为回执重存进行中稿。保存并全文自读后再通知核实际 FINAL。

1. **结论与冻结。** 旧窗仍为北京时间 `[12-28 09:00, 12-29 09:00)`；补查只落 `[12-28 00:00, 12-29 00:00)`。冻结稿与 `HEAD` 补查前原件逐字相同（SHA-256 `56561414f664a78d7e1afa82d839b6ef936d813cfd9c96c4f037dbe34c005d67`）；原候选表无行，原 §4 两段连续保留，当前历史说明不被读作新 DARE 暂缓。旧 29 题摘加 1 个复用身份、30 条日期恢复、1 个新增候选家族、1 处实际 Books 整合互不混计。
2. **14 源与表外源。** 逐行对照注册表 14 个 ID、[本日 SCAN](SCAN.md) 和旧独核的实际停点，再核新增三组官方域有界补检与 DARE 一条表外行。抽核原始邻接摘录中 Seed 双入口（18/94 与本次 Blog 18/45、均 next20，混合置顶非全局排序）、DeepMind 正确 `/blog/page/4/` 及 12/23 回顾、Google 2025 Blog、Anthropic Alignment 十二月链、Z.ai 第二页及 release 分开；常规日检查不把 Anthropic Research 或 Google publications 历史缺段变成通过。其他复用边界：OpenAI/Qwen/Hunyuan 历史入口未恢复，MiMo Paper 可查而 Blog 留缺；Kimi、DeepSeek、ERNIE、MiniMax 只到实际可见目录或已核 release。只用 arXiv 语言/多模态/Agent 有界词与相关标题停点；41 条提交身份到分页末，另外两组超时，编号 788–805 是月列表补检而非公告池。未重跑周源、宽库存或 catchup，登记 0 不是全源 0，无其他按需触发需要早稿之外的扩扫。
3. **日期与准入。** 实读 [2025 固定规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/95c71658adbaa987dc2ba1105ef9c5201ecde4ce/source/help/availability.md)与[当期延期公告](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/)；圣诞合格稿的 12-28 20:00 EST 是 BJT 12-29 09:00（旧窗不含的右端），12-30 EST 延期对应 01-01 09:00 BJT 恢复批次，不截回 12 月。六组精确 DOI 独立原件查 30/30（每组 5、无下一页）：身份匹配、登记方 `arxiv.content`、`findable`、唯一 v1 Submitted；全部提交在 12-26 14:00 EST 之后、12-29 14:00 EST 之前，公告下界 `12-30 01:00:00 UTC`，登记从 `03:12:48` 到 `03:28:17 UTC`，整个区间均为 12-30 BJT。对读 WeDLM、22539、22877、22991、23032、23162 的 exact v1 页面，并复查 [22009 正控](https://arxiv.org/abs/2512.22009v1)：唯一 v1 `12-26 12:09:15Z` 加[有效登记](https://api.datacite.org/dois/10.48550/arxiv.2512.22009) `12-29 02:34:02Z` 将圣诞延后批次限定到 BJT 29 日。登记负控用 SCAN 同时间范围实际复跑为 0，无下一页，仅辅助。WeDLM [作者 29 日发布](https://github.com/Tencent/WeDLM#readme)与 arXiv 30 日不同事件，[HF 当前字段](https://huggingface.co/api/models/tencent/WeDLM-7B-Instruct)的 25 日 `createdAt` 不能推作更早公开，[项目页](https://wedlm.github.io/)也无首公开字段。另独立核 [AdvGame v1](https://arxiv.org/abs/2512.20806v1) `12-23 22:13:14Z`、[DOI 担保上界](https://api.datacite.org/dois/10.48550/arxiv.2512.20806) `12-25 02:15:41.000Z` 配合 `01:00Z` 下界同为 BJT 25 日，[Meta](https://ai.meta.com/research/publications/safety-alignment-of-lms-via-non-cooperative-games/) 26 日书目和已核 27 日配套仓库也不落本日；非必要时刻不补造。
4. **证据、负侧及 Books。** 全量复核拟入选 DARE 一家族，受影响域证据与判定见上文准入/PRE 和实稿 POST：逐步分支修正、默认合并反侧、旧 BGPO ELBO 反侧和 trainer 只观察均已落报告，只有首转换回放检查入 `TRAIN-GRPO`。复用[旧独核](ROOT_ADMISSION_REVIEW.md) 11 份 exact v1 题摘及 MoVLR/MUSON 必要原文，具名定点看 VLA-Arena、M-ErasureBench、SurgWorld、AdvGame 的安全评价边界及 22991/23032 的归因/度量反证；保留旧 22647/22955 等潜在贡献，不把已确认窗外材料降分作技术排除，不转述操作性攻击/绕过或安全配方。普通排除按来源邻接、窗外发布、范围分层：如机构回顾、实际 Kimi 0.69 旧接线对照（空配置验证下移，非新增执行授权）、23161 低秩线性回归缺当前主线；未逐项重读其余原始标题负侧、旧有效正文或无关附件。
5. **实际缺口。** 仍隔离的机构历史段、MiMo Blog 和两组发现入口各有本日停止范围。不以这些限制支持零遗漏、Books 或安全性能承诺；如得到目标历史分页、具名非例行公告或有精确公开依据的更早作者正文，只重开对应项。已恢复的常规批次和 30 条论文不是普通日期待办。Ch33 实存与写后已关闭，除保存终稿及同人最终核验无报告内普通待办。
6. **复核和机械结果。** 本文件是本轮作者之外的 sole 实际复核；旧复核只复用有效层。当前 V3、标题/窗口、原连续 §4、14 个固定 ID、1 条新候选及限定 `git diff --check` 检查通过；机械检查不承担语义结论。当前稿 §6 的等待文字只属进行中，实际完成稿需同步本次通过，不预签 FINAL。

## FINAL

结论：通过。同一独立复核者 Kepler 在作者实际 SAVE 并全文自读之后，直接从磁盘完整读取[实际完成稿](../../29/README.md)原始字节与六部分。独立计算的 SHA-256：`18bff4092bd3c46288344883941c42f65bd21cc53ac5351c1911f7e85b7a50c0`，与作者交回的 SHA 一致；上文 DAY 和 POST 均保留。

1. **结论。** 状态为完成。旧 29 个题摘身份、1 个旧相关身份复用、30 个旧身份的窗外公告恢复、1 个新 DARE 家族及 1 处书稿差额分别表述；旧小时窗、补充北京时间自然日和冻结原档链接均完整。
2. **来源。** 14 个清单 ID 无遗漏，加 1 条表外 DARE；机构历史隔离、已恢复博客、Meta 日期差额和 arXiv 常规批次／非例行线索的边界保持，失败的语言与 Agent 入口不被写成零命中。
3. **候选。** 原冻结表没有可迁移的行，没有改旧日期、评分或 URL；新增唯一行仍为 DARE 公告 2025-12-28，`2 + 2 + 2 = 6`，受影响域深入完成，唯一 Books owner `TRAIN-GRPO`。
4. **证据与 Books。** 原 §4 两段逐字、连续保留；新证据保留默认合并与逐步记录的区别，BGPO 不改写成新算法，trainer 统计不写成校正；没有新增热路径、运行、无偏或性能结论。Ch33 相关正文、两侧和末注再核为原 POST 片段 SHA，Books 落点未漂移。
5. **缺口。** 已处理的常规公告与 30 个身份不再挂日期待办；具名外部历史断段保留可接受证据和定点重开条件，不支持正面或无遗漏断言。没有未处理的普通待办。
6. **实际复核。** §6 为同一非作者复核者及通过，链接当前记录。独立重跑当前 V3、日报/SCAN/本记录的本地链接、原窗口/冻结 §4/候选行/来源/Ch33 片段对照与限定 `git diff --check` 全部通过；未更改日报、书稿、公共规则或 State。
