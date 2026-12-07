# 2025-07-28 Daily：准入校准交接

作者启动记录，独立结论待主会话。目标为北京时间 2025-07-27，即 UTC [2025-07-26 16:00, 2025-07-27 16:00)。报告和本日来源路径启动时均不存在；不迁移其他日报的候选日期。

## 启动校准

- 已重读 AGENTS、研究入口、研究合同、Report V3、来源清单的每日/触发规则和 arXiv 主题边界、ROADMAP；Learning State 与七月索引仅定位本日。只写本日报和本日来源，Books 不落盘；若有长期差额，交主会话。
- 不使用 Catchup。先核 arXiv 当期公告规则、假日/事故例外和前后原榜，再用具名精确 v1、同 DOI/登记方和版本字段校准。周末、提交时间、空响应、抓取日期都不能单独决定公开日。
- 每日机构源核官方历史可读切片；目录缺失只检查具名原件及必要的有界替代，不将搜索无命中写成覆盖。混元现行停止适用，不访问、不改入口绕行。每周源不扫，按需源只由实际事件触发。
- 拟入选须说明旧约束、原文增量和受影响设计；5–6 分查关键机制、对照、收益、成本和边界，7–9 分及实质纠错等只深化受影响命题。不扩大到全文或全版；安全仅看防护，不收集操作性攻击或生物武器手段。
- 首批拟入选和分层代表性排除将在此列出，独立复核须回原件。以下记录不能代替校准签署；该环节及整日签署均由主会话或其独立复核者填写。

## 首批具名校准（作者初判）

| 层次 | 回原件核什么 | 初判和请主会话复核之处 |
| --- | --- | --- |
| 入选：TRL GSPO 实现 | [GitHub PR #3775 API](https://api.github.com/repos/huggingface/trl/pulls/3775) 的 `created_at` 为 07-26、`merged_at=2025-07-27T12:14:30Z`；[PR 核心变更和单测](https://github.com/huggingface/trl/pull/3775/files)。 | token ratio 本可独立裁剪；main 合入了按有效 completion token 归约的 sequence ratio、粒度不同的 clipping 统计及 Liger 不兼容保护，迁移时须同时核 ratio、指标人口与 kernel 路径。拟 2+2+1=5；触及实际兼容性约束，只对相关路径加深。不是论文首发，不认 PR 创建日或 tag 发布日为 merge 日。 |
| 排除重复核心：Qwen GSPO 博客 | [官方博客](https://qwenlm.github.io/blog/gspo/) `datePublished=2025-07-27T15:00:00+08:00`；[前邻原榜](https://web.archive.org/web/20250727120939id_/https://arxiv.org/list/cs/new) Friday 25 July 的 New 区具名 `2507.18071`；[v1](https://arxiv.org/html/2507.18071v1) 已有序列几何均值、裁剪、MoE 无 replay 比较与运行边界。 | 博客日期不后移论文；查看技术新增点是否超过 v1，而非只因同题排除。同期真正的新实现另按 TRL 合入归属。 |
| 排除日期：ACL 2025 | [ACL Anthology 发布原帖](https://groups.google.com/g/acl-anthology/c/D6JLayDkpHY) 区分主会与工作坊上线；[官方会程](https://2025.aclweb.org/program/) 07-27 是教程而非整批正文开始发布。 | 同一出版批次不能按会议开幕日重收。不把未审 ACL 论文标为已审；只核具名首发/纠错线索，不入全会队列。 |
| 边界正控：arXiv | [Friday 25 July 原榜](https://web.archive.org/web/20250727120939id_/https://arxiv.org/list/cs/new) 与 [Monday 28 July 原榜](https://web.archive.org/web/20250728120228id_/https://arxiv.org/list/cs/new) 均实取到 New/Cross/Replacement。 | 前榜捕获时间在 BJT 07-27，却不表示该日新公开；后榜落 BJT 07-28。本日需联立当期规则、原榜及正控，而非看到 Sunday 即判空。 |

### 首批独立校准回执

主会话在本对话反馈：实取两侧原榜 412/55/295 与 384/44/244，核前榜具名 18071；读 GSPO v1 与 Qwen 07-27 原博客，公式同核心，维持排除，只有新的可证工作点才补。已读 TRL #3775 的 PR/files，认可按 07-27 主线合入拟入选并核 completion mask 后的 sequence ratio 和兼容性；主会话端 PR API 返回 403，不重试，复核用作者留存的原字段与实际合入 diff。ACL 只核出版正式公布批与具名当日/纠错，不按开幕全读。此回执是已收到的分项准入意见，不是候选证据、Books 或整日独立签署。

## 追加作者样本（待独立）

| 层次 | 原件及拟核点 | 作者初判 |
| --- | --- | --- |
| 拟入选：MegatronApp 作者文章的新增工程读数 | [联合作者署名原稿](https://www.infoq.cn/article/Rhi9BEBzoNEJte8o6x6X) 日级 07-27；[项目 PR #13](https://github.com/OpenSQZ/MegatronApp/pull/13) 已在 07-26 合入带相同四模块的[仓库 PDF](https://raw.githubusercontent.com/OpenSQZ/MegatronApp/4e67607493c2dc3a7769bddb5a686f84d863e227/MegatronApp.pdf)；[arXiv v1](https://arxiv.org/html/2507.19845v1) 又更晚。 | 分清 F/B 资源拆分、调度顺序与通信窗口。文章披露局部真实/工程工作点，可改变「先验证哪些局部机制及分母」的选择，拟 2+2+1=5；不能授权 25% 端到端、23% 费用或证明原机制首次公开。 |
| 代表性新产品排除：悟能/SenseNova | [SenseNova V6.5 厂商原文](https://www.sensetime.com/cn/news/51169859)和[悟能厂商原文](https://www.sensetime.com/hk/news/51169879)各自明确 BJT 07-27 活动及更晚报道日期。 | 悟能将感知、导航、交互组成产品，未给仿真到真实策略的验证协议；V6.5 涉及较轻 encoder、深窄主干、图文中间状态与 SFT/RL 的机制线索。应区分按管线变化讨论的可证命题与未披露配置的宣传倍率，不能把活动透传为技术正文。 |
