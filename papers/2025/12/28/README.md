# Daily Research — 2025-12-28

**规范：** V3
**窗口：** 2025-12-27T09:00:00+08:00 ～ 2025-12-28T09:00:00+08:00
**窗口说明：** 用户授权只补遗漏，保留原小时窗、原候选及有效证据；新增仅按前一完整北京时间自然日。
**补充窗口：** 2025-12-27 ～ 2025-12-27
**冻结候选日期：** [补查前原报告](../_sources/daily-20251228/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T18:43:05+08:00

## 1. 结论

旧小时窗的 14 个每日来源记录保留：arXiv 语言/系统与 Agent 的提交身份查询分别 52 和 30 条、均到尾，多模态入口失败，分类月列表仅作有界补检。旧稿共有 20 个待核潜力、一个方法核清后排除及两个定点复用身份，并不等于当日候选。

按北京时间 12 月 27 日补查：23 个旧身份的 arXiv 公告范围均不含目标日，4 个可限在 29 日、17 个可限在 30 日，另 2 个跨更晚日期。MAI-UI 的作者发布为 29 日。复核另确认 AdvGame 的配套仓库在补充窗内已公开可见，但窗外论文的防御命题并未因此得到新的验证，不重复收录。没有新增候选或书稿改动；本轮只修正日期、覆盖范围及独立发布记录，不把登记查询为空当作无发布。

## 2. 来源覆盖

独立原始记录见[SCAN.md](../_sources/daily-20251228/SCAN.md)。保留原小时窗可查目录和停止位置；按北京自然日重新比对原始邻接，并补做年度排期、登记查询、已知身份和官方域定点查询。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)原始2026首屏/403；12/27限定官方域替代查询 | 受阻 | 12/2709至12/2809历史日目录隔离，空搜索不作零 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)十项2026/See More同页；另重读原始Alignment Blog Dec19 Bloom/Oracles→Dec16→Dec12→Dec8→November，比较12/2709至12/2809 | 受阻 | Alignment历史切片已检查撤销该部分隔离；Research主目录缺口保留，不互相替代 |
| SRC-GOOGLE-AI | [DeepMind Blog正确page4](https://deepmind.google/blog/page/4/)原始24条Feb26至Nov25，December模型/研究字段最新Gemma Scope2 Dec19T12Z；[Research Blog2025](https://research.google/blog/2025/)Dec18→15→Nov12，比较12/2709至12/2809 | 受阻 | 两Blog历史段已检查撤销该部分隔离；publications首公开仍缺，?page=4无效不复用 |
| SRC-META-AI | [官方历史 page3](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=3)1/02、12/26 AdvGame、12/18、12/16；由条目定点复核同一论文登记和配套仓库的公开事件记录 | 已检查 | arXiv 公告为 25 日，26 日目录不是新正文；配套仓库 27 日可见，不证明当时具备全部制品或验证有效 |
| SRC-QWEN | [Blog](https://qwen.ai/blog)迁移/动态空/公开组件边界原始记录，12/27限定官方日期替代 | 受阻 | 本窗完整历史目录隔离，不从旧2511复制候选 |
| SRC-DEEPSEEK | [updates](https://api-docs.deepseek.com/updates)原始12/01 V3.2与2026-04-24 V4之间，重新比本窗12/27至28 | 已检查 | 只该目录邻接，无全站零断言 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)原始26项至11/07；CLI Dec24 0.68→Dec29 0.69，比较12/27至28 | 已检查 | 本窗位于这两个目录日期之间；不沿用0.68审阅数 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)原始all列表11/11全2026/最早02-03与有限浏览器恢复，12/27官方检索 | 受阻 | 本窗历史不在当前目录，隔离 |
| SRC-ZAI | [Research第二页](https://www.zhipuai.cn/zh/research?page=2)累计18条无更多，Dec21 GLM4.7→Dec10/09/08/07；[release](https://docs.z.ai/release-notes/new-released)Dec22→Jan14，比较12/2709至12/2809 | 已检查 | 修正Research漏页，发布/论文日期仍分开 |
| SRC-BYTEDANCE-SEED | [论文/Blog原始API](https://seed.bytedance.com/en/public_papers)type1实际18,total94,next20，两置顶12/15、12/02后10/21至6/25；type2采用root本次HTTP200实际18,total45,next20，五置顶12/24→18→16→02→11/27及后段至6/25；独立比较12/2709至12/2809 | 已检查 | 不沿用Nash15/49旧数、不把混合置顶当全局排序；两类型分开，目录日编码不授精确上线/arXiv公告 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)原始2页，第一页1/08→12/23→12/09；本窗12/27至28在相邻段中 | 已检查 | 仅目录段，不把排名旧事件改归本窗 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)原始Paper八项1/08至10/21；Blog15项无日期及有限路由恢复，重比本窗 | 受阻 | Paper段可查；Blog12/27至28历史隔离 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimax.cn/blog)原始12/13项1/27或28→12/23→10/27；[Agent](https://agent.minimax.io/docs/techblog.md)一项2026-05-13 | 已检查 | 本窗在两Blog邻接之间，Agent历史不作完整保证 |
| SRC-ARXIV | 原官方三主题组 submitted 12/26～28，52/超时/30；多模态官方域有限替代；[cs.CL](https://arxiv.org/list/cs.CL/2025-12?show=2000&skip=0)763～785 的相关标题；本轮 [原始假日公告](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/)、常规日程、23 条精确 DOI 和本窗空登记负控 | 已检查 | 目标日不含常规新稿批次；旧多模态入口超时仍是发现限制，不再把常规批次列成缺口。非例行、站外早发不由排期或空登记排除 |

## 3. 候选与判断

当前无确认新增候选。公告落在窗外不等于否定该材料的贡献。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

以下原小时窗证据保留；本轮的日期恢复差额附在原块之后。

已定点补齐[21项新增身份准入判断](../_sources/daily-20251228/ADMISSION.md)：20 potential、1方法核准后范围关闭；SWE-RM/SmartSnap另定点复用同身份题摘。CoAgent经exact v1 §6.3/7.3/8.2重开watermark评价混杂与稀疏verifier漏物理事件；VULCAN经§4/6.4/9.3重开adaptive backtracking及近似collision solver可靠性边界。BioSelectTune经§3.2/4.4重开高IFD筛选遗漏负例的设计反证；Tree-Transformer经§III-B–D/IV核清单root投影加局部坐标的功率回归边界后关闭，不再用领域标签。原摘要/标题关闭理由撤销；不采用性能或安全保证、不称全文审阅完成。所有potential保留日期请求，不评分、不采用Books；已发现题摘及上述准入差额普通待办0。

相关机制/反证身份均保留SCAN：例如[RL角色故障容错](https://arxiv.org/abs/2512.22492)、[RollArt](https://arxiv.org/abs/2512.22560)、[FoldAct](https://arxiv.org/abs/2512.22733)、[CoT faithfulness](https://arxiv.org/abs/2512.22631)。这些标题或题摘入口只支持提出必要日期恢复问题，不支持模型/系统收益、安全或已完成正文审阅。

无本窗可采用Books命题，不声称“已有覆盖”；未知日期不是“仅报告”理由。恢复日期后按贡献审阅与owner实际段落/相邻比较，再交root协调，不能借目录已有主题提前关闭。

本轮已知 23 项的 arXiv 公告全部排除 27 日，MAI-UI 作者发布单独核验。既有证据的具体准入理由不变，同时未出现可据本窗原件采入 Books 的新命题；不借其他日期的判决移入。

[Meta AdvGame 目录](https://ai.meta.com/research/publications/safety-alignment-of-lms-via-non-cooperative-games/)与更早的同题论文不是两个防御设计增量。该配套仓库本窗独立可见：[实际复核依据](../_sources/daily-20251228/REPAIR_REVIEW_20261121.md#提前交接已核实的日期差额)以该仓库创建下界和公开事件上界给出北京时间 27 日 02:53:15～08:05:18，两界都早于旧小时窗起点。只证仓库可见，不证何时确切发布、当时完整内容、运行正确性或防御有效性；本窗未发现实现公开之外的独立防御证据，不评分，也不把可能助长攻击的材料纳入评估或 Books。

## 5. 缺口与下一步

恢复差额已同步：Seed type1/type2分别比较本窗；DeepMind正确Blog page4（最新December年度回顾12/23为既有事件回顾）及GoogleResearch2025 Blog、AnthropicAlignment已读邻接不再隔离。仍隔离的Google部分仅publications必要首公开，Anthropic部分仅Research主目录；不将Blog检查扩大为全源通过。采用root最新原始type2 18/45，而非旧15/49。

独立复核指出的来源差额已写入，无普通待审或待改书工作。**终态保留项：** 机构历史日目录和 MiMo Blog 按表中具体缺段保留。arXiv 原多模态查询超时留作发现限制；非例行或作者独立早发只有具名、能改变本窗判断的原始证据到达才定点重开。常规新稿批次和已查明的公告不再待恢复。保留项不支持全源覆盖、性能、安全或 Books 采用。

Jan前缀datehold材料不以Submitted December移回；Christmas公告批次若实际12/28 20EST，位于12/29北京09而非本窗，不从排期赋给ID、不扩January。

## 6. 复核

复核者：本轮唯一独立复核者 `01a1fdaa-c378-7063-ab92-902ee9d3168b`。

结论：通过

[实际独立复核](../_sources/daily-20251228/REPAIR_REVIEW_20261121.md)核六部分、14 源停止范围、23 项精确 arXiv 日期、公告负控、作者早发以及安全/设计反证和分层负侧。独核发现的仓库公开事件已补入来源和证据，明确不新增防御技术结论、不评分或改 Books。原小时窗的[既有复核](../_sources/daily-20251228/ROOT_ADMISSION_REVIEW.md)只用于复用其已验证据，并非本轮结论。V3、原窗与证据保护、限定差异检查通过，不等于全源无遗漏。
