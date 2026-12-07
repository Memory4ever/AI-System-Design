# 2025-12-28 增量补查独立复核

复核者：2025-12-28 配对 sole 独立复核者，非本轮报告作者（主线程）。仅复核本日，不接手日报或书稿写入。

## 提前交接：已核实的日期差额

- [当期 arXiv Availability](https://raw.githubusercontent.com/arXiv/arxiv-docs/95c71658adbaa987dc2ba1105ef9c5201ecde4ce/source/help/availability.md)和 [2025 年年末调度公告](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/)分别支持常规周五、周六无新稿公告，以及 12 月 25 日美东无公告、合格稿延至 12 月 28 日 20:00 EST（北京时间 12 月 29 日 09:00）。两个本日窗口均不含预定常规新稿批次；仅撤销该类批次待恢复，不能据排期单独赋予单篇公告日，也不能覆盖非例行事件、来源自身发布及站外更早正文。
- Meta 的 [AdvGame 项目目录条目](https://ai.meta.com/research/publications/safety-alignment-of-lms-via-non-cooperative-games/)显示 12 月 26 日，无时区且链接同一篇论文。[arXiv v1](https://arxiv.org/abs/2512.20806v1) 唯一 v1 Submitted 为 12 月 23 日 22:13:14 UTC；依当期排期，下界 12 月 25 日 01:00:00 UTC，[同 DOI](https://api.datacite.org/dois/10.48550/arxiv.2512.20806) `arxiv.content`、`findable`，`registered` 12 月 25 日 02:15:41.000 UTC，论文公告限定于北京时间 12 月 25 日。原稿对目录日期精度的限制成立，但不能再将其当论文日期未知，也不能将同一论文目录条目自动计作新机制或安全证据。
- **确认的本窗新事件：AdvGame 官方配套仓库对外可见。** [GitHub 仓库元数据](https://api.github.com/repos/facebookresearch/advgame)仓库 ID `1123382596`、`created_at=2025-12-26T18:53:15Z`；这是该仓库存在的下界，不是公开时间。[GitHub 官方活动](https://api.github.com/repos/facebookresearch/advgame/activity?time_period=year&per_page=100)显示 `main` 在 12 月 26 日 19:18:03 UTC 已建、12 月 27 日 00:03:33 UTC 更新至 `c9cae2eb`。[GH Archive 当时的 GitHub 公开事件捕获](https://data.gharchive.org/2025-12-27-0.json.gz)以精确 `repo.name` 过滤有三条 `public=true` 的 `WatchEvent`（最早 00:05:18 UTC），为仓库已公开可见的上界。整个区间是北京时间 12 月 27 日 02:53:15 至 08:05:18，落补充窗、不落旧 09:00 起的小时窗；不把初次提交、仓库创建或观看事件时刻称为精确发布时间，也不把可见性推成整套历史内容、正确性或复现实验。独立技术增量以公开核心判断：Meta 出版页的防御训练与风险权衡已属窗外论文，新增事实是配套仓库公开可查看，未见独立的新防御机制或新的验证结果；可在来源/证据中记独立 artifact 事件及具体未准入理由，不重复评分、不纳入 Books。未查看或转述操作性材料。
- 冻结 §4 仍保留原有字面；在其后明确该块的“所有 potential 保留日期请求”描述旧小时窗当时的证据，不是本轮尚有 23 个待恢复 arXiv 公告日。§5 单列真正仍缺的非例行/其他来源材料。

## DAY

结论：未通过（当前进行中稿）。§1、§2 `SRC-META-AI`、§4、§5 尚未处理已证实只落补充窗的 AdvGame 配套仓库事件；须将同家族的窗外论文、目录页及窗内 artifact 分开，并留下具体准入判断。§2 `SRC-ARXIV` 和 §5 还须把已由官方公告排除的常规新稿批次与仍可能存在的非例行/站外材料分开；不能把已解决的常规日公告列为必要外部缺口。§4 的原日期请求须明确为历史口径。作者修正后由同一复核者再验。

### 修正后复核

复核者：本日报配对 sole 独立复核者。结论：通过（DAY；不是 FINAL）。实际读完修正后的[进行中日报](../../28/README.md)全文，SHA-256 `2e301e23f94e9320c9f8161aa5e4dfeb6cc9888903735fc3ce9e0bab8c2bc93c`。初次未通过涉及的两个来源判断和冻结 §4 的历史口径，已见实际修正。

1. **结论/窗口。** 旧小时窗为北京时间 `[12-27 09:00, 12-28 09:00)`，本轮新增只查 `[12-27 00:00, 12-28 00:00)`。冻结原稿逐字对齐 Git `HEAD` 原文件；原候选表为空，冻结表与旧 §4 全部原文保持，日期/评分/URL 无迁移。23 项是身份日期复算，AdvGame 是已确认的窗内发布事实；两者都不等于候选计数。
2. **来源覆盖。** 将 14 个 ID 逐一对齐每日清单，读本日 [SCAN](./SCAN.md)（含旧停止点和本轮末节）、报告行与被引用的[原始邻接](../daily-20251225/DISCOVERY.md#固定官方目录的原始邻接摘录)及[恢复停止点](../daily-20251217/SOURCE_STOPS.md#目录收尾)，未继承其他日结论。Meta/Seed/Z.ai 的非严格排序、分页或来源类型分开；DeepSeek、Kimi、ERNIE、MiMo Paper、MiniMax 对照历史邻接；OpenAI、Anthropic、Google、Qwen、Hunyuan 和 MiMo Blog 区分已读目录切片与未恢复历史。另用模型/训练与 diffusion/world model/视觉、Agent、安全和推理同义主题分组，按 12 月 26～28 日定点限定各机构官方域并核相关标题线索；无其他证实本日的可采贡献。搜索排序与空结果不补缺口。arXiv 原查询的 52/超时/30 指提交身份，不是公开池；常规新稿批次仅用两份当期官方排期排除，不扩扫所有分类、每周或未触发按需源。
3. **日期/准入。** 对 SCAN 末节 23/23 项逐个复核精确 v1 页面提交原字段，按单组精确 DOI 联查 23/23、无下一页，全部为 `arxiv.content`、`findable`，使用 `registered` 而非 `created`。以 12 月 26 日 14:00 EST 截止及两次实际公告日程复算：4 项限北京时间 29 日、17 项限 30 日；`22322` 为 29～30 日，`23752` 为 30 日～次年 1 月 1 日，只用下界排除 27 日，均不截取。独立重跑当窗 `registered` 查询为 0，仍只是负控；[MAI-UI 作者 News](https://github.com/Tongyi-MAI/MAI-UI#-news)明确 29 日文章/站点与权重发布，是正控，不取提交日。另定点核 SmartSnap 的当前[作者仓库](https://api.github.com/repos/TencentYoutuResearch/SmartSnap)创建已在次年 1 月，不能证明旧日发布；Dream-VL/VLA 的[作者 Blog](https://hkunlp.github.io/blog/2025/dream-vlx/)与[同项目发布记录](https://github.com/DreamLM/Dream-VLX#-news)在 23 日，arXiv:2512.22615 的可限定公告日为 30 日，不能把两事件装入 27 日。Envision 2512.22626 和 Modality Inflation 2512.22695 因具体题摘命中定点看原件，均以 v1/DOI 限在 30 日；前者当前网站和 [Pages 活动记录](https://api.github.com/repos/envision-paper/envision-paper.github.io/deployments)未支持 27 日新公开正文，后者同作者 [SC25 前序海报](https://sc25.supercomputing.org/proceedings/posters/poster_files/post286s2-file2.pdf)不是本日论文发布。未把这些旁证并入 SCAN 的 23 项。
4. **证据/Books。** 复用[旧独核](./ROOT_ADMISSION_REVIEW.md)的 12 份 exact v1 题摘和 CoAgent（评价混杂）、VULCAN（近似约束）、BioSelectTune（筛选错配）、Tree-Transformer（范围）及 22529（阶段边界）的必要原文结论；本轮重核准入差额、实际日期与风险范围，不复读无关 Methods/附件。具名检查 `22753/22470` 安全、`22631/22671/23752` 设计与评价反证、`22536/22351/22738/22639` 旧争议及当前原始记录的修订/撤回状态；版本改动在已排除公告日之后，未见需用于本窗的纠错或证据，旧筛选未因风险/负面结果一概排除。其余普通范围排除按机构目录邻接、应用范围、日期三类抽核；未全量重读旧明确负侧、所有原始宽目录或全文。AdvGame 只证本窗仓库公开可见，不是独立的防御机制、可重现结果或安全保证；已在 §2/§4 明确，故无新增候选、分数或 Books 改动。只用了防御性证据边界，不求攻击/绕过或生物双用途资料。
5. **缺口。** 本日继续隔离表中必要的机构历史切片、MiMo Blog；旧多模态访问失败保留为发现限制，不再要求不存在的预定新稿批次。对应历史分页、具名非例行公告或完全落窗的作者原文只重开受影响处，不以保留项支持覆盖、正面证据或书稿采用。
6. **核验。** 实际稿仍为进行中，作者尚未终稿保存。当前 V3、冻结比较、14 ID、限定 `git diff --check` 通过；待作者设置完成、实际保存并自读磁盘全文后，仍由本复核者据对应完整 SHA 写 FINAL。机器通过仅为机械检查。

## FINAL

复核者：同一 DAY 独核者 `01a1fdaa-c378-7063-ab92-902ee9d3168b`。结论：通过。

作者确认已真实保存完成态并从磁盘自读六节。独立重新读取当前[日报](../../28/README.md)的完整字节和六部分，实际 SHA-256 为 `9acc7df2c51f0dde7df6fbc1b9f9001c897b4392d456bdaeb08ab76a4aa343b8`，与作者报告完全一致；不是拟稿、缓存文本或 DAY 的哈希。

1. **结论。** 终稿区分旧提交身份、23 项本轮公告日期差额、MAI-UI 窗外作者发布与 AdvGame 新确认的补充窗仓库事件。无新增候选不等于零事件。
2. **来源。** 终稿实际列齐 14 个每日来源及停止范围；两窗口和日期判据未变。常规 arXiv 新稿批次与机构历史缺段、非例行/站外事件及多模态发现限制分开，无无遗漏断言。
3. **候选。** 实际候选表为 0 行、0 家族，与真实冻结档完全一致；没有日期、评分或原 URL 发生迁移。
4. **证据与 Books。** 原 §4 三段逐字保留，旧日期请求的历史口径和本轮差额可区分。AdvGame 的结论只到仓库可见性，不升级为性能、复现或防御保证。无可采新命题，无 Books 待写或待验，也未虚称已有覆盖。
5. **缺口。** 机构历史日目录、MiMo Blog 明确隔离；旧多模态超时是发现限制，具名新原件才局部重开。不把普通待办转为外部保留，也不以保留项支撑正面证据。
6. **核验。** §6 实际列本 sole 身份、通过结论及本轮复核链接，与旧核验明确分开。当前 V3、两窗口、冻结档对源、候选表和 §4 字面比较、本地文件与锚点、单日报告和来源目录限定 `git diff --check` 均通过，限定 index 未见变更。终稿与作者摘要未发现差异；本日独立验收完成，不延伸到其他日期。
