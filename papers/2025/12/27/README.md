# Daily Research — 2025-12-27

**规范：** V3
**窗口：** 2025-12-26T09:00:00+08:00 ～ 2025-12-27T09:00:00+08:00
**窗口说明：** 用户授权只补遗漏，保留原小时窗、原候选及有效证据；新增仅按前一完整北京时间自然日。
**补充窗口：** 2025-12-26 ～ 2025-12-26
**冻结候选日期：** [补查前原报告](../_sources/daily-20251227/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T18:43:05+08:00

## 1. 结论

原小时窗内检查 14 个每日来源，取得语言/系统提交查询 62 条（无下一页）；另外两组超时，曾以有界主题与分类查询补检。该结果只述发现规模，未形成原窗候选。

本轮确认旧记录中 11 个 arXiv 线索的公告在 12 月 29 日或 30 日（北京时间）；另 5 个可能区间跨这两天，也排除 26 日。Meta 的 26 日书目对应 25 日已公开的论文，不另设新候选。独立复核补回 26 日 UltraShape 推理代码和权重发布，1 个新增家族完成标准审阅，作仅报告处置、无 Books 写入；可独立检验的是粗几何接口，不是生产可用性或新性能结论。[日期与制品原件](../_sources/daily-20251227/SCAN.md)已记录。

## 2. 来源覆盖

本日主题查询、原始停止点及隔离范围见[SCAN.md](../_sources/daily-20251227/SCAN.md)。保留表中原小时窗的受检目录和停止位置；本轮以相邻日期和北京时间自然日重比已获取目录，并按三组官方域定点补检。搜索不能代替原机构历史目录。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)原入口2026/403；本日官方域日期补检，历史不可恢复 | 受阻 | 本窗原始历史隔离，搜索不证明零 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)十项2026/See More同页；另重读原始Alignment Blog Dec19 Bloom/Oracles→Dec16→Dec12→Dec8→November，比较12/2609至12/2709 | 受阻 | Alignment历史切片已检查撤销该部分隔离；Research主目录缺口保留，不互相替代 |
| SRC-GOOGLE-AI | [DeepMind Blog正确page4](https://deepmind.google/blog/page/4/)原始24条Feb26至Nov25，December模型/研究字段最新Gemma Scope2 Dec19T12Z；[Research Blog2025](https://research.google/blog/2025/)Dec18→15→Nov12，比较12/2609至12/2709 | 受阻 | 两Blog历史段已检查撤销该部分隔离；publications首公开仍缺，?page=4无效不复用 |
| SRC-META-AI | [page3](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=3)原始邻接2026-01-02 / 2025-12-26 AdvGame / 12-18 / 12-16，Blog page2与publication page4交叉；补查目录详情和论文登记 | 已检查 | 26 日书目与 25 日 arXiv 公告为同一论文，书目不是新的论文正文 |
| SRC-QWEN | [Blog](https://qwen.ai/blog)迁移/动态空及公开组件历史恢复边界；本日官方日期补检 | 受阻 | 本窗完整历史隔离，未将旧2511产品更新移入 |
| SRC-DEEPSEEK | [updates](https://api-docs.deepseek.com/updates)原始相邻2026-04-24 / 2025-12-01，按本窗重新比较 | 已检查 | 仅该目录，不保证全站研究全集 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)26项最新2025-11-07，CLI changelog Dec29 0.69 / Dec24 0.68 / Dec22 0.67原始邻接 | 已检查 | 0.68已确日外窗，不继承前日审阅或计数 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)公开all目录11/11均2026，最早02-03；浏览器有限失败原始记录与本日定点搜索 | 受阻 | 当前目录不保存2025；本窗必要历史隔离 |
| SRC-ZAI | [Research第二页](https://www.zhipuai.cn/zh/research?page=2)累计18条无更多，Dec21 GLM4.7→Dec10/09/08/07；[release](https://docs.z.ai/release-notes/new-released)Dec22→Jan14，比较12/2609至12/2709 | 已检查 | 修正Research漏页，发布/论文日期仍分开 |
| SRC-BYTEDANCE-SEED | [论文/Blog原始API](https://seed.bytedance.com/en/public_papers)type1实际18,total94,next20，两置顶12/15、12/02后10/21至6/25；type2采用root本次HTTP200实际18,total45,next20，五置顶12/24→18→16→02→11/27及后段至6/25；独立比较12/2609至12/2709 | 已检查 | 不沿用Nash15/49旧数、不把混合置顶当全局排序；两类型分开，目录日编码不授精确上线/arXiv公告 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)原始第一页2026-01-08 / 12-23 / 12-09，第二页更早，共2页 | 已检查 | 两排名旧条目不改归本日，不作机制收益保证 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)原始Paper八项2026-01-08 / 2025-10-21；Blog15项无日期，有限公开路由恢复 | 受阻 | Paper邻接已查，Blog本窗历史隔离 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimax.cn/blog)原始12/13项2026-01-27或28 / 12-23 / 10-27；[Agent](https://agent.minimax.io/docs/techblog.md)仅2026-05-13 | 已检查 | 原始目录按本窗比较；Agent2025历史完整性不作断言 |
| SRC-ARXIV | 原 submitted 三主题组语言/系统 62 项到尾、两组超时，官方域及 cs.CL 月表 756～776、cs.CV/DC 定点补检；核 2025 [专项假日公告](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/)、目标日空登记和 16 个具名 DOI | 已检查 | 目标日常规公告延期，两组历史查询限制保留；不据此排除非例行、作者独立发布或晚登记 |
| 表外：[UltraShape 作者发布](https://github.com/PKU-YuanGroup/UltraShape-1.0#-news) | 核 25 日论文、26 日推理和权重、31 日训练代码的原始发布边界；26 日固定代码提交与同日固定权重树均可见 | 已检查 | 只检查公开制品与原论文的必要段，未运行、不授训练代码或后续权重 |

## 3. 候选与判断

新增一项是推理制品事件，不把较早的论文认作本窗首发。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [UltraShape 1.0 推理代码与预训练权重](https://github.com/PKU-YuanGroup/UltraShape-1.0/commit/30f07b222e23377c47fbfd10d2d090e5bf5dbfe7) | 2025-12-26 | 粗网格和条件图像成为可分别替换的固定细化接口，可分验上游提案与细化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：本日公开具体制品，不复写较早论文机制；未提出新的书稿选择或失败边界 |

## 4. 证据与知识整合

以下原小时窗证据保持原状；本轮日期差额紧接在原块之后。

定点补齐[16项完整题摘准入记录](../_sources/daily-20251227/ADMISSION.md)：15项具体potential、1项Pick and Spin贡献前关闭。HiFi-RAG经root纠错与作者定点读exact v1 §2–3.4，重开评价proxy冲突、validation过拟合与query rephrase退步等局部反证；原摘要关闭理由撤销。potential缺首公开，未评分/未采用性能/未进入Books，不冒称精确正文全审。普通题摘及该项准入补读待办0。

[Agent2World](https://arxiv.org/abs/2512.22336v1)与[Aerial World Model](https://arxiv.org/abs/2512.21887v1)由原始题摘恢复潜在行为测试监督及action-conditioned future-frame projection机制，提交时间不是首公开，不据题摘直接采用受控收益或安全保证。Nightjar/FUSCO、代码依赖反证及多漏洞安全标题同样未确认日归属，不因Books主题已有而删掉。

Meta AdvGame原始页面未恢复精确公开字段；目录日期与提交字段不能替代first-public。Books不写新命题，也不冒称已有覆盖；遇到可采用日期证据只重开具体材料，再读必要正文、对读owner/相邻并协调root。

本轮差额：16 条已有线索的 arXiv 公告可排除 26 日，不否定其技术贡献，也不提前计入别日；Meta 书目已与同一论文较早的公告分开。

### [UltraShape 1.0 推理代码与预训练权重](https://github.com/PKU-YuanGroup/UltraShape-1.0/commit/30f07b222e23377c47fbfd10d2d090e5bf5dbfe7)

使用 26 日作者发布说明、固定推理提交和[同日固定权重树](https://huggingface.co/infinith/UltraShape/tree/63020ebaa013d0f7da5a9fec8154ff1d4ac4b006)。旧 v1 论文先介绍粗结构和固定体素位置的细化；本日制品新增可核验的独立调用边界，图像和粗网格分别输入，脚本归一及采样表面，经体素查询把位置交给细化器。要检验上游提案影响，可固定细化器/权重与图像，只替换粗网格；这是基于接口提出的对照，未实跑。以发行 wrapper 显式配置为准，不能据脚本默认入口保证运行。

[v1 §2.2、§3.1–3.3](https://arxiv.org/html/2512.21185v1#S2.SS2)的 Hunyuan3D-2.1 粗提案与训练初始化、Fig. 3/4/6–10 展示定性比较，不是固定预算、固定粗来源的定量归因。论文推理设置包含 32768 形状 token 和 1022 图像分辨率，前景误分/残影会退化；预处理、上游生成、细化、VAE 解码、表面提取和产物验证均要付费，完整端到端成本未披露。可见的 checkpoint 不等于 arbitrary mesh 兼容、已复现或者净加速。Books 不重复写入：Ch24 已讨论粗几何输入条件、细化成本与保真边界；本日新增的是可核验的特定制品，而非改写长期设计的新证据。

## 5. 缺口与下一步

恢复差额已同步：Seed type1/type2分别比较本窗；DeepMind正确Blog page4（最新December年度回顾12/23为既有事件回顾）及GoogleResearch2025 Blog、AnthropicAlignment已读邻接不再隔离。仍隔离的Google部分仅publications必要首公开，Anthropic部分仅Research主目录；不将Blog检查扩大为全源通过。采用root最新原始type2 18/45，而非旧15/49。

本轮已落实书目修正、UltraShape 标准证据与 Books 处置，无普通待审或待改书工作。**终态保留项：** 表中未恢复的机构历史切片与 MiMo Blog；两 arXiv 主题入口的旧超时保留为检索限制，已恢复的常规公告范围和窗外身份不再列为未知。Agent2World 的 arXiv 公告排除本窗，作者站点历史部署仅有请求、缺可验证成功公开及同一时点的准确正文；保留独立首发的不确定性，不列本窗候选。若得到本窗具名异常公告、当时可核的作者公开正文或机构原有缺段，只定点重开相应项。保留项不支持正面证据、Books 或无遗漏断言，也不证明作品通用性能或安全。

## 6. 复核

复核者：本轮唯一独立复核者 `01a1fdaa-c2ea-7570-aca6-f55c8b1e8db8`。

结论：通过

[本轮独立复核](../_sources/daily-20251227/REPAIR_REVIEW_20261121.md)核实际六部分、14 源停止与正反控、16 项日期复算及强信号和代表性排除样本；发现 UltraShape 制品初漏和常规排期的过宽缺口，作者已修正。唯一新增候选的固定代码和权重、定性对照、未运行及仅报告决定经核。未全量读取宽发现列表或无关全文。原小时窗仍以[原非作者记录](../_sources/daily-20251227/ROOT_ADMISSION_REVIEW.md)追溯，不代替本轮。V3、原窗/原证据及限定差异检查通过，格式校验不代语义复核。
