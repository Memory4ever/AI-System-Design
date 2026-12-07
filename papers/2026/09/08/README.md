# Daily Research — 2026-09-08

**规范：** V3  
**窗口：** 2026-09-07T09:00:00+08:00 ～ 2026-09-08T09:00:00+08:00  
**窗口说明：** 2026-11-21 用户授权增量补查；原滚动窗口、日期和有效证据保留，仅新增材料按补充窗口归属。
**补充窗口：** 2026-09-07 ～ 2026-09-07
**状态：** 完成
**Books：** 纳入本次  
**检查时间：** 2026-11-21T22:02:55+08:00

## 1. 结论

补充窗口确认 **7 个材料家族**：4 篇首次公告漏收论文、2 项重要修订及 1 个具名发行家族。最有长期价值的是 Prefill 调度的两种时间尺度：一次请求在既有 worker 中选择；只有需求持续变化，才在固定 GPU 池中拆并不同 CP degree 的 worker。KV 原块仍驻留，不代表换布局后已可读。该差额已整合到 [Ch56 的 Prefix 放置](../../../../books/part-05-inference-system/56-inference-scheduling.md#prefix-放置必须联合计算传输与驻留)并经独立写后检查。

其余 6 家族分别保留为受限证据、已有覆盖或版本事实，不写书，不外推真实控制、生产 SLO 或安全保证。四个 arXiv 首发以官方 09-07 New 分类记录绑定精确 v1；只有实际新增的修订进入表格，旧族不重新评分。增量补查已通过独立终审；列明的外部缺口仍隔离。

以下三段保留 **原滚动窗** 的零候选判断，原检查时间为 2026-09-08T09:32:00+08:00；它与本次较早的补充窗口不矛盾：

本窗没有通过贡献筛选的新材料家族。这里的“0”不表示本日没有 AI 动态，而是表示：十四个每日来源按当前入口检查后，没有确认落在窗口内、且满足项目贡献门槛的新事件。OpenAI 的乌克兰新闻业合作公告虽然页面标为 9 月 7 日，但 RSS `pubDate` 为 2026-09-07T00:00:00Z，即北京时间 08:00，早于本窗 09:00 起点；它按日期在候选分母前关闭，内容本身也只是培训、合作与 API credits。MoonshotAI 的 `kimi-code` 仓库在北京时间 09:07 才发生 push，晚于本窗截止，不提前归入本日。

arXiv 四个主类及相关分类的当前最新页面仍是 `Showing new listings for Monday, 7 September 2026`；该批次在北京时间 09-07 08:00 公告，已经归入 09-07 日报。官方 2026 Holidays 将 9 月 7 日列为延迟 mailing 的假日，因此本窗没有新的 Tuesday listing。2609.04290、2609.04434、2609.04526 等相关 Source Family 不因跨分类、列表重排或重新访问而重复评分。

本窗候选为 0，因此没有 Evidence Review、评分或 Books 写回。Meta Research 的公开页本次只返回空壳，MiMo 博客卡片不披露日级时间；这两项访问限制已隔离，不能支持“对应来源绝无更新”的强断言，也没有被用作正面证据。除此之外没有普通扫描、审阅或 Books 待办。

## 2. 来源覆盖

本轮只检查每日来源，没有扫描每周来源。表中的“已检查”只覆盖列明入口、窗口和停止点，不扩张为机构全部研究。

[原滚动窗完整快照](../_sources/daily-20260908/baseline-before-supplement-20260908.md)逐字保存其十四条来源记录、证据及当时独立复核。

**补充窗口的 14 个每日入口：** [来源、可读日期边界与筛选记录](../_sources/daily-20260908/SUPPLEMENT_20261121.md#每日入口)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | RSS 本地日过滤仅 08:00 的乌克兰新闻业合作；进入补窗但只是培训、合作和资助 | 已检查 | 无；限所列入口 |
| SRC-ANTHROPIC | Research 可读日期 Sep09 → Sep04，无当日项 | 已检查 | 无；限所列入口 |
| SRC-GOOGLE-AI | DeepMind / Google Research RSS 各 100 项，无当天条目；WeatherNext 3 不在本阶段 | 已检查 | 限 RSS，目录无日级日期的出版物不作零结论 |
| SRC-META-AI | 官方 Publications 第 2 页已越过 Sep07/Sep06；Sep07 安全风险卡片仅记非操作性发现，不展开攻击内容 | 已检查 | 限可读目录，不否定其它历史入口 |
| SRC-QWEN | 双语研究 API 日期从 Sep18 至 Sep03；npm 四条制品，定点核 nightly 和 preview.2 的官方发行 | 已检查 | 1 个发行家族；不把两个试验构建当独立发布 |
| SRC-DEEPSEEK | 官网更新日志 Sep10 → Aug21，无当日机制变化 | 已检查 | 无；限更新日志 |
| SRC-MOONSHOT | 官方 Blog、Kimi CLI release（Sep21→Sep01）、Kimi Code npm 无补窗新项 | 受阻 | 组织 API 返回 403，不能据部分入口认证完整发行史 |
| SRC-TENCENT-HUNYUAN | 补窗遵守已生效的平台停止要求，未复访、不使用其它路径代查 | 受阻 | 无可确认的完整补窗目录；不记零 |
| SRC-ZAI | Research Aug26 等原日期及 Release Notes 可读目录；Sep10 的对象 updatedAt 不是研究公开 | 已检查 | 无；限所列入口 |
| SRC-BYTEDANCE-SEED | Research、Publications 可读日期 Sep19 → Sep01 | 已检查 | 无；不为精选卡补造日期 |
| SRC-BAIDU-ERNIE | 公开博客日期卡及原 May09、Apr30 止点 | 已检查 | 限可见目录 |
| SRC-XIAOMI-MIMO | Research 日期卡 Jun29，MiMo Code release 见 UTC Sep22/Sep02；旧 v0.1.14 不重复 | 受阻 | 部分 Blog 卡无日级时间 |
| SRC-MINIMAX | 主研究目录已跨 Oct19 → Aug13；Code 目录覆盖 Sep22→Sep19 后结束 | 已检查 | 无；限可读日期项 |
| SRC-ARXIV | [09-07 12 类公告及停止点](../_sources/daily-20260908/DISCOVERY_20261121.md)，限定 ROADMAP 主题，点核 09-07 原候选表；只恢复 4 个首次公告漏项及 2 个实质修订 | 已检查 | 不跨类相加，不把现有列表的最新正文链接当历史版本 |

## 3. 候选与判断

原滚动窗候选仍为 0；此表只列补充窗口通过贡献筛选的家族，公开时间为补窗确认的北京时间日期。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Adaptive Context Parallelism for Production LLM Serving](https://arxiv.org/html/2609.04774v1) | 2026-09-07 | 缓存代价影响请求放置；固定 Prefill GPU 池另按多窗需求拆并 worker；2 + 2 + 2 = 6 | 深入完成 | 整合 — `INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#prefix-放置必须联合计算传输与驻留) |
| [Spectral-Target Physical Latent Structuring for JEPA-Style World Models](https://arxiv.org/html/2609.04264v1) | 2026-09-07 | 防坍缩不能保证保留规划所需变量；用无序几何谱目标辅助训练；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 — `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#inverse-dynamics-是有前提的-anti-collapse-regularizer) |
| [TourPhysics](https://arxiv.org/html/2609.04911v1) | 2026-09-07 | 把声明场景的物理推进与画面生成分开，观测验收才发布预计算的终态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#world-state-的可编辑性与假设隔离) |
| [Multi-Step Tool-Calling over Korean Open Public APIs](https://arxiv.org/html/2609.05395v1) | 2026-09-07 | 用真实调用反馈过滤候选依赖边，再按返回基数合成轨迹；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md) 的接口校验、执行反馈与有界消费者 |
| [Revisiting Lossy Verification in Speculative Decoding v2](https://arxiv.org/html/2607.26627v2) | 2026-09-07 | 重要修订：新 AutoJudge 结果把速度–质量取舍限制在监督来源/分位阈值；不重复评分 | 深入完成 | 仅报告 — `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 的 matched-policy 原则仍成立 |
| [MemCoRe v3（原 MemFly）](https://arxiv.org/html/2602.07885v3) | 2026-09-07 | 重要修订：固定 gold evidence 加干扰，补充分测召回不足与上下文读出退化；不重复评分 | 深入完成 | 已有覆盖 — `AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md) 的构造、召回、证据装配和消费分验 |
| [Qwen Code nightly / preview.2](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.1-preview.2) | 2026-09-07 | 委托凭证、回收退避、静默时权威状态合同发生实际变更；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 与 [Ch84](../../../../books/part-07-agent/84-agent-platform.md) 已承载授权与效果、恢复与终态的长期边界 |

## 4. 证据与知识整合

以下先保留原滚动窗的证据判断，新增证据随后逐项记录。

本窗没有候选进入证据审阅，也没有新的长期命题可写入 Books。为避免把“没有写回”误读为漏做 Books Decision，逐项边界如下：

- OpenAI 的新闻业合作公告由 RSS 精确时刻定位到窗口起点之前，先按日期关闭；其正文也只说明培训计划、合作对象与 API credits，不披露模型、训练、推理、平台或 Agent 的新机制。
- arXiv 当前相关条目已经由 09-07 日报完成身份、证据与 Books 处置；本窗因官方假日没有新的公告批次，不重复阅读、评分或写回。
- MoonshotAI 在 09:00 截止之后的仓库 push 属于下一日报窗口；`pushed_at` 本身也不证明存在应纳入的 release 或机制变化，下一窗口仍需按实际 diff/release 判断。
- Google 的 WeatherNext 3 属于本阶段明确暂缓的 AI for Science，而且公开目录只给出月份；本日报既不强行归日，也不借它扩展项目范围。

因此原滚动窗的 Books Decision 为 `No Change`。当时没有修改 `books/`，也没有用来源访问失败或候选为零制造书稿差异。

### [Adaptive Context Parallelism for Production LLM Serving](https://arxiv.org/html/2609.04774v1)

v1 §5–7 将请求级 cache-aware 路由、固定 GPU 池的慢速重组和跨 degree 的缓存管理分开。§9.3 的固定配比对照与 §9.4 的固定构成缓存消融是两项不同证据。后者只分离复制与回收整体，不证明其中一项独占收益。实验是 H20-3e 的 40P/24D、两模型及三种回放负载，Decode 独立且不是瓶颈；达标按输入 token 加权。实际吸收两时间尺度、排空和 KV 在新布局的重新可读条件，位置为 [Ch56 Prefix 放置](../../../../books/part-05-inference-system/56-inference-scheduling.md#prefix-放置必须联合计算传输与驻留)。

### [Spectral-Target Physical Latent Structuring for JEPA-Style World Models](https://arxiv.org/html/2609.04264v1)

v1 §3–5 对比 LeWM 原训练和增加样本几何标签的 Fourier 辅助目标，模拟规划只是局部支持；n=1、3 的非控制球位置信号变弱，极低数据点不获益。频率有限，不能把该编码当无损物理状态，不能从相关性推唯一物理因果或无条件跨环境。主路径训练后可丢头，不把附录碰撞代价的另一条路径算零开销。Ch25 已明确非坍缩不能保证保留规划结构，并保留辅助监督和真实闭环的独立验收。

### [TourPhysics](https://arxiv.org/html/2609.04911v1)

v1 §4.4–4.6 先模拟，再生成；拒绝只丢本轮私有候选，不从画面反写模拟几何。质量门验证媒体契约、边界连续和异常帧，而非真实物理，报告运行也没有启用可选反馈重投影。§5 的基线输入、可跟踪人口不统一；同生成器关闭外观记忆的对照只支持回访误差的有限改善。Ch25 已承载待验场景、接受检查和观察权威，未新增真实规划或行动安全命题。

### [Multi-Step Tool-Calling over Korean Open Public APIs](https://arxiv.org/html/2609.05395v1)

v1 §3.2–3.3、§4.3/Fig4：schema 与模型估计给候选边，真实端点反馈可否决边；结果基数高时再限定展开或缩减。固定初始提案下的不同边集合是条件人口，不能从执行比例推端到端增益或跨服务有效性；本次没有调用或复跑 API。Ch78 已拆输入声明、真实调用与反馈，不由 schema 或单次成功授运行权限。只保留受限实验，不追加书稿。

### [Revisiting Lossy Verification in Speculative Decoding v2](https://arxiv.org/html/2607.26627v2)

保留 [07-30 v1](../../07/30/README.md#revisiting-lossy-verification-in-speculative-decoding) 对原有分布和截断验证的证据。本次仅深读新增 §4.2/Appendix F：所测 AutoJudge 的监督组合改变速度–质量取舍，阈值按各自 head 分位数设定，表格单格仅一跑，领域、数量和标签判等方式共同变化。不能据此选通用比例、证明原目标分布不变，或把自动评分的任务效果当生产净速。Ch48 的 matched-policy 与 exact 路径边界不变。

### [MemCoRe v3（原 MemFly）](https://arxiv.org/html/2602.07885v3)

相对 [MemFly v2](https://arxiv.org/html/2602.07885v2)，主要增量不是改名，而是 Fig1/Appendix A 把 LoCoMo 上未取回 evidence 与已给 gold、加入干扰后的回答退化分测。它只在固定 reader 与非拒答题上成立；加入干扰同时改变上下文长度，不能完全隔离比例效应。Ch77 已把证据构造、候选召回与装配/消费分验，不把 IB 假设或同一数据集的收益写成一般保证。

### [Qwen Code nightly / preview.2](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.1-preview.2)

本地时间 05:56 的作者夜版新增有界回收退避及 daemon 权威状态；13:50 的预览版继承这些变化并增加可撤销的委托凭证。[精确发行和原 PR](../_sources/daily-20260908/SUPPLEMENT_20261121.md#qwen-code-精确发行边界)显示：退避不修复不可回收任务，客户端静默不是任务完成，获准投递也不等于取得目标工具的副作用权限。只记录防御语义和厂商的有限验证，不提供复现、规避或安全保证；此前日已采改动保持原归属。

## 5. 缺口与下一步

补充窗口的以下本窗终态保留项不用于正面证据、Books 或无遗漏断言：

| 材料 | 缺少什么与限制 | 定点重开条件 |
| --- | --- | --- |
| [混元 Research](https://hunyuan.tencent.com/research) | 动态平台已有停止要求；本次未取得完整补窗目录，不自动复查、改道或绕行 | 只有平台明确允许且出现可核日级原始材料时，按许可仅定位 09-07；当前继续停止 |
| [MoonshotAI 发行目录](https://github.com/MoonshotAI) | 组织接口 403；三条可读入口不能证明该日完整历史发行 | 官方带日期的发行归档或具名仓库/标签，仅恢复此补窗新事件 |
| [MiMo Blog](https://mimo.xiaomi.com/) | 部分公开卡无日级日期，研究列表和 Code release 不覆盖这些卡 | 原机构带可核日级日期的历史列表；只查 09-07 的身份 |

补窗无普通待办。原滚动窗的保留项和下一日报交接如下，原归属范围不变：

两个外部限制作为本窗**终态保留项**隔离：Meta Research 公开列表本次不可提取；MiMo 的 Blog 卡片缺少日级发布时间。它们不支持正面证据、Books 写回或本窗无遗漏断言，也不影响其他来源与候选的安全终态。**定点重开条件：** 任一来源恢复可读的带日级时间列表后，只核对 2026-09-07 09:00～09-08 09:00 的条目身份，不重扫历史、不重新打开已去重的 arXiv 家族。

下一日报应首先检查 MoonshotAI 09:07 之后的仓库变化是否对应 release、论文或机制变更；普通 push 仍在候选前关闭。本次不启动历史 Daily、Historical Weekly 或每周来源扫描。

## 6. 复核

复核者：独立复核（非作者）
结论：通过

核对 14 个日频来源的实际入口与停止范围、12 类日期页和六个论文家族位置。四个新家族未出现在相邻原候选；两项修订只收新增实验，未重计旧族。Qwen 以 GitHub 精确制品时间为准，预览不是正式版，试验构建和已覆盖变更不重复入选。标准审阅只核必要原件；端点分组命中不当端到端收益。对读 [Ch56 的实际写入](../../../../books/part-05-inference-system/56-inference-scheduling.md#prefix-放置必须联合计算传输与驻留)及 review note，确认固定池、排空和跨布局 KV 有效性分工成立，原两段与实验边界保留。原报告快照逐字一致；格式、链接路径和差分通过，不代替上述语义复核。

**原滚动窗的历史复核（不用于补窗签字）：**

复核者：`/root/aug17_24`（非作者 fresh-context reviewer）  
结论：通过

独立复核逐项核对固定窗口、十四个每日来源行、跨日去重、候选前关闭、零候选 Books Decision 与三处状态。复核发现并修正一处时间归属表述：OpenAI 公告的 RSS 精确时刻是北京时间 09-07 08:00，不在本窗；这一修正不改变零候选或 `No Change`。arXiv 当前列表、官方公告时制与 2026 假日表共同确认：09-07 日报已经拥有 Monday listing，本窗没有 Tuesday listing，未发生候选迁移。Meta 空壳与 MiMo Blog 缺日级时间仍是隔离的外部限制，不被用于正面证据、Books 或无遗漏断言。除定点重开项外没有普通来源、证据或 Books 待办，单日 Gate 闭合。Cross-model skipped: 本轮为父任务分派的非交互独立复核。
