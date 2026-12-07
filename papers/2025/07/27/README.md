# Daily Research — 2025-07-27

**规范：** V3
**窗口：** 2025-07-26 ～ 2025-07-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T21:10:31+08:00

## 1. 结论

本窗 **1 个家族完成标准审阅与独立验收**，仅报告，无 Books 修改。初代 Runway Aleph 说明视频编辑可以直接以原片作为条件，并用一套接口请求多种编辑；后续对照也提醒画面质量、编辑忠实度与时间一致性不是同一指标。RockAI 07-26 的离线原型展台是实际事件，但与 07-25 媒体展示是同一 Preview 的记忆能力主张，换展示任务未新增可单独采用的验证或设计差额，记录为[具名重复排除](../_sources/daily-20250727/SOURCES.md#yan-20-preview-具名重复排除)。

公开事件不等于发现日期。arXiv 回放、官方规则和具名 DOI 正控把前后常规批次分别定位在北京时间 07-25、07-28；Step-3 的 07-26 北京时间提交不算本窗正文发布。ACL 工作坊的窗内“已发布”通知提供公开上界，不能把相邻日期的上传、会期或先稿统一改成本窗。隔离工作坊具名条目、InnoMegrez2 公开日及覆盖缺口，不把它们算作候选或零命中。

## 2. 来源覆盖

完整查询、档案定位、原始字段和排除样本见[来源记录](../_sources/daily-20250727/SOURCES.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 07-23/29 Research Index 回放，两侧可见卡最晚均 07-22；官方 release notes 七月 07-29/24/17 与域名定点已查。 | 受阻 | 两回放只证可见卡；缺本窗可逐日定位的 Research 出版切片。 |
| SRC-ANTHROPIC | 07-27 Research 回放仅能定位目录框架和记录字段；Alignment Science 07-24 auditing、07-22 Subliminal 与域名主题已查，只复核防护。 | 受阻 | 缺本窗可渲染的完整 Research 列表或按日期导出，专题站不能替代。 |
| SRC-GOOGLE-AI | DeepMind Blog 07-25 回放、Google Research 七月 Blog 07-29/28/24 边界已查；Google Pubs 07-25/28 回放首屏同一批链接，主题定点补查。 | 受阻 | Pubs 首屏未按公开日组织，缺 07-26 日期化论文切片；DeepMind 未恢复本窗末完整历史列表。 |
| SRC-META-AI | FAIR Research 07-21 回放仅框架、AI Blog 第 4 页部分相关月份与域名补检；Thinker 早稿去重。 | 受阻 | 缺历史 FAIR 研究目录本窗切片；不用 Blog 代替。 |
| SRC-QWEN | 官方 Blog 首屏 07-27/24/22、团队 News 与固定卡片；Thinking 07-25 已发，07-26 同许可补正文；GSPO arXiv 07-25、作者 Blog 07-27。 | 已检查 | 无已知需本日重审的事件。 |
| SRC-DEEPSEEK | 07-26 UTC 主页回放与官方 changelog 05-28→08-21，限时域名补检。 | 已检查 | 无具名本窗增量，不包含表外蒸馏模型。 |
| SRC-MOONSHOT | Kimi 平台时间序列 07-11、17→08-01，K2 官方报告仓与已具名 arXiv 记录。 | 已检查 | 主支时间切片查询限流；不据此对未公开 artifact 作判断。 |
| SRC-TENCENT-HUNYUAN | 继承访问停止；官方 Research/仓库与任何代路由均未访问。 | 受阻 | 须明确解除访问停止或提供获授权的本窗原件。 |
| SRC-ZAI | Research 请求超时且回放只到 2026；官方 release notes 和作者 Blog 确认 GLM-4.5 07-28。 | 受阻 | 缺当期 Research 论文目录；日级博客不是替代品。 |
| SRC-BYTEDANCE-SEED | 08-17 作者论文目录回放内的 07-31→07-24 LiveInterpret→07-21；作者 Triton-distributed 新闻定点。 | 已检查 | 主支 commit API 限流，发布目录未见本窗具名增量。 |
| SRC-BAIDU-ERNIE | 六月原 Blog、ERNIE 4.5 发布原件、域名补检；现在中文入口改为产品页，仓库时间查询限流。 | 受阻 | 缺本窗可检索原 Blog/历史项目发布切片。 |
| SRC-XIAOMI-MIMO | 已查官网 Paper 时间序列 09-19→06-04→05-12；官方 MiMo/MiMo-VL 主支 07-25～27 无历史条目，MiMo-VL 07-22 扩窗正控读到实际提交。 | 受阻 | 仅证这两个仓主支切片及已知报告；缺目标日 MiMo Paper/Blog 当期目录，最近回放为 12 月。 |
| SRC-MINIMAX | 开幕日 keynote 对应 07-30 作者整理稿，Agent 初发 06-19；中英文目录与 Agent Tech Blog 转址检查。 | 受阻 | 演讲无新研究证据，但不能代替七月历史技术博客档。 |
| SRC-ARXIV | 规则与两个完整官方 CS 原榜存档，主题覆盖 CL/LG/DC/AI 及 CV/RO/AR/PL/OS/PF/IR/MA；前后批次原榜、注册查询正控与定点 DOI。 | 已检查 | 本窗无常规公告；不推断第三方首稿、未归档异常或全网覆盖。 |
| 表外：[WAIC 与现场原件](https://english.shanghai.gov.cn/en-WAICLatest/20250729/7eb6b488993b4c8e81831a1195a4bbcc.html) | 核 RockAI、SII/无问芯穹、京东、华为、阶跃、商汤具名事件；Yan 同核心演示去重，未扫所有展商。 | 受阻 | InnoMegrez2 的 07-26 公开证据未定；不把后续作者稿混入。 |
| 表外：[Runway Research](https://runway.com/research/introducing-runway-aleph) | 查精确初代 Aleph 公告与 Gen-4 对照、后续独立外测，停止于两个版本角色的边界。 | 已检查 | 无公开初代架构、训练数据及可归因的发布期对照。 |
| 表外：[ACL Anthology](https://aclanthology.org/events/acl-2025/) | 同窗工作坊批次公告触发；读取出版邮件、历史目录，检查 REALM、L2M2、KnowFM、MAGMaR、XLLM 主题，回早稿原件。 | 受阻 | 公告只给正文上界，部分同批具名原件首公开日期仍跨窗。 |
| SRC-OPENREVIEW | ACL 的 ARR 用于投稿/评审，不将它当出版时点。本日已触发的正式发表原件由上列 Anthology 处理；未出现要求核 OpenReview 公开审稿的具名材料。 | 未触发 | 无。 |
| 表外：[SWE-bench](https://www.swebench.com/verified.html) | 查 07-26 榜单、Bash Only 协议与对应 mini-SWE-agent 两个发行标签。 | 已检查 | 榜单条目日期不替代 harness 发布或新评测规则；未纳入候选。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Introducing Runway Aleph](https://runway.com/research/introducing-runway-aleph) | 2025-07-26 | 相对从图文起始生成新片段，初代 Aleph 把既有时间序列作为编辑条件，一套接口用语言/参考图承载多种操作；把改变内容和保持内容拆开评价。2 + 1 + 2 = 5 | 标准完成 | 仅报告：接口/评测边界可核，内部实现未公开，Ch24 已承载源片条件及保真权衡。 |

## 4. 证据与知识整合

### [Introducing Runway Aleph](https://runway.com/research/introducing-runway-aleph)

**日期和版本。** 官方原页显示 07-25，结构化 `datePublished=2025-07-25T16:22:35.195Z`，北京 07-26 00:22:35。采的是初代产品公告，不是 Aleph 2.0，也不判定所有账号当天同时获得访问。

**机制、对照和评价。** [Gen-4](https://runway.com/research/introducing-runway-gen-4)使用图像、风格等参照与文字生成视频；Aleph 的 `Change Environments`、`Add Things`、`Get New Angles` 和前后对照展示了从已经存在的片段编辑场景、物体、光照或视角，某些编辑可给参考图。前后样例是选例，不是与 Gen-4 的同任务受控对照，也不能由 `in-context` 反推特定 latent、attention 或训练目标。后来的独立于 Runway 的 [EditVerse v1，§5.2–5.3、Table 2、Fig. 5](https://arxiv.org/html/2509.20360v1#S5)在 100 个源视频、各配两条指令、20 类与横竖各半的条件下，报告 Aleph 的 Pick Score 高于 EditVerse（20.42 vs 20.07），VLM 编辑质量分却较低（7.44 vs 7.65）。另有改变指令、保持未改区域、整体质量等人工偏好维度。该对照是后来工作自己的黑箱比较，不是 07-26 当时的数据，不隔离模型结构；Aleph 的具体服务 checkpoint、内部硬件、精度、batch、并发和 SLO 为 `Not Disclosed`，这里不作吞吐/价格比较。

**代价和边界。** 生成新片段不要求继承原片运动、背景和身份；原片编辑同时要满足编辑指令和保留不应变更的内容，失败时不能用更漂亮的帧替代对保真与时序的检查。整段编辑成本、长片段一致性、任意镜头几何和像素级无损都不由样例证明；精细可靠控制仍可回到显式遮罩、跟踪或人工验片。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 源片与编辑条件](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#修复与几何控制会重新定义历史接口的输入)已区分源片条件与生成历史，并写了结构保持、整体费用及局限。这里仅记录早期产品事件，不新增机制断言。

## 5. 缺口与下一步

**本窗终态保留项**：不用于正面证据、Books 或无遗漏断言；仅在下述证据出现后定点重开。

- **InnoMegrez2-Preview：** [作者技术说明与固定卡片](../_sources/daily-20250727/SOURCES.md#表外与有界补检)支持可具体检验的 MoE 层间复用主张，不证明本窗已公开。等待 07-26 可审作者正文、权重/技术卡的公开可见日志，或有精确场次的技术展板/录像；未到达不列候选、不用于 Books。若证据到达，首选 `MODEL-MOE` Ch21，再核独立 router 与共享专家张量、实际参数驻留及等训练预算质量，不能从“逻辑 21B”推出同等稠密模型质量。
- **ACL 工作坊：** [批次及 5 个具名日期恢复样本](../_sources/daily-20250727/SOURCES.md#acl-工作坊时间与候选归并)的生产可读下界不明；要的是发布方该批次部署回执或固定稿实证，而不是 PDF 文件修改时间。找到更早同核心稿时直接排除本日首发表；若证实本日首次公开，再按各自贡献审阅。操作性安全材料不作技术复现、收录或转交。
- **目录访问：** [逐源重开条件](../_sources/daily-20250727/SOURCES.md#历史切片重开条件)区分 OpenAI、Anthropic、Google、MiMo 已查入口和不可恢复的日期化切片；其他受阻目录等目标日发布档或具名原件。混元只在明确解除访问停止或收到授权的目标窗原件后重开。缺口均不支撑“无遗漏”。

**不属于本窗：** Step-3 arXiv 07-28 以及 Qwen GSPO 作者 Blog 07-27 分属其他事件；已有候选日期不改，不启动相邻日报。

## 6. 复核

复核者：主会话（非作者）。

结论：通过

独立回读 Aleph 唯一入选项：重取结构化发布日期，核 EditVerse v1 表 2 的两项指标反向、Ch24 局部编辑的源内容与未请求变化分责，不把后测当发布时证据。核修订后的 Yan 排除：实读媒体原访谈中 07-25 同一能力的展示，和 07-26 样例区分；没有新可验证设计。定点核 Qwen 许可（07-25 固定卡已声明 Apache-2.0，07-26 只是补同许可全文）、ACL 发布邮件原时间及 Loss Masking 的防御范围、CTIM-Rover 先稿登记、SWE-bench 两个运行版本的日期差别。抽检跨官方发布/会务/基准三类共六个具名对象或事件，不宣称其余普通排除均已逐条读。核对 14 个每日来源与另有触发/表外条目、两侧 arXiv 原榜及具体历史目录缺口。未访问混元，无 Books 写入。

作者窗口回归与主会话最终 V3 一致性、本地链接和差异检查独立记录，不替代上述语义复核。
