# Daily Research — 2025-07-08

**规范：** V3
**窗口：** 2025-07-07 ～ 2025-07-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-15T03:07:20+08:00

## 1. 结论

本窗确定候选 **0**，新评分 **0**，Books 写入 **0**。这不是全网零事件：实际发现的透明度政策、窗前论文、窗后 arXiv 事件和撤回材料已分别处理；两项具名早正文资格及部分历史目录片段仍有限隔离，不支持正面采用或“无遗漏”。完整查询、题摘/core 判断和停止范围见[本日研究记录](../_sources/daily-20250708/RESEARCH_20261115.md)。

适用于 2025 年的 [arXiv 官方原件](../_sources/daily-20250708/ARXIV_AVAILABILITY_2025.md)明确列出美东 7 月 6 日为延期日，不能照常把该批次归入北京时间 7 月 7 日。正确参数的 DataCite 登记窗与三组主题检索均无返回项，但登记窗不等于完整公告窗。Gemini 2.5 和 TRI LBM1 的精确 v1 及登记原字段足以排除其 arXiv 首次公告落本窗，不能按 `Submitted on 7 Jul` 收录，也不能把跨日可能区间切成一个确定日期。

进入贡献判断的具名材料已实际读取完整官方题摘或公开核心；没有确定当窗候选，因此没有可据以修改 Books 的证据差额，不伪称“已有覆盖”，也不制造写后复核对象。本日完整独立 DAY 已通过；完成保存后的实际终稿核验由同一复核者在独立记录登记，不以本句预签。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research → index → [官方 RSS 原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250708/OPENAI_RSS_RAW.xml)，结构解析 1387 项，仅按目标日期抽取；历史时间边界 2015-12-11 至 2026-11-13，窗内无列项，邻近正控为 Jul8 AFT；官方域 Jul7 检索得到经济评论而非系统研究 | 已检查 | 仅该 feed 与定点检索范围，不保证未列入 feed 的全网发布 |
| SRC-ANTHROPIC | Research/News 当前前段与官方域 Jul7 日期检索；[透明度框架原文](https://www.anthropic.com/news/the-need-for-transparency-in-frontier-ai)全部 core 已读并排除，停篇尾 | 受阻 | 当前目录不是 2025 完整日快照，未索引历史技术片见 §5 |
| SRC-GOOGLE-AI | DeepMind Research、Google publications 与官方域日期检索；定点恢复 Gemini 2.5 v1、Jun17 Blog 的当前 report 链接及 MedGemma 题摘，未扩到 science 全目录 | 受阻 | Gemini 早官网正文资格；完整历史日目录片未恢复，见 §5 |
| SRC-META-AI | Research 入口提取无正文、Blog 首查失败后恢复 [Blog page4](https://ai.meta.com/blog/?page=4)，Jul21/Jun27 跨窗；page5已到Apr23后停止；另查官方 robotics/self-supervised publications 相关标题与 Jun11 正控 | 受阻 | Blog 跨窗段已核；publication 历史日段并非完整归档，见 §5 |
| SRC-QWEN | [Blog page2](https://qwenlm.github.io/blog/page/2/) Jul22 Qwen3-Coder/Jun27 TTS/Jun26 VLo 跨窗，停 page2；官方域日期补检未获目标项 | 已检查 | 结论限该目录与查询，不声称全机构无事件 |
| SRC-DEEPSEEK | 官网、R1 官方 repo 与 [Change Log](https://api-docs.deepseek.com/updates/)；Aug21/May28 相邻跨窗即停，未扩全组织仓库 | 已检查 | 结论限官方发布入口与具名 repo |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) Jul11 K2/May6 长思考 API 跨窗；具名 K2 repo 未有本窗新闻；停日期段 | 已检查 | 不以当前 K2 技术报告回投 Jul7 |
| SRC-TENCENT-HUNYUAN | 首查 Research“全部”，提取失败后实际浏览器/DOM核 page1，止2026-02-03且未有更早分页；备用 A13B Related News Jun27、T1 公开 core 与官方域日期补检 | 受阻 | Research 2025-07-07 历史片未恢复，备用项目不能替代，见 §5 |
| SRC-ZAI | 首查 Research“全部”，实际浏览器查看更多至 page2“没有更多”，止2025-12-08；GLM-V 官方 Project Updates Jul16/Jul1 跨窗 | 受阻 | Research 历史片未到本窗，见 §5；不扩 GLM 全家族 |
| SRC-BYTEDANCE-SEED | Research/论文目录；浏览器选2025，`publish_year=2025&offset=0` page1/5、1–20/94，Jul10 CoT/Jul4 ByteDexter 跨窗即停；Blog官方域日期补检 | 受阻 | 论文目录相邻段已核；Blog 历史片见 §5，不把94项当Methods队列 |
| SRC-BAIDU-ERNIE | [Research all](https://ernie.baidu.com/research/)列表 Aug14 FastDeploy/Jun30 ERNIE4.5 跨窗，停该段；官方域日期补检 | 已检查 | 不推断当前目录外的全网覆盖 |
| SRC-XIAOMI-MIMO | 官网 Paper 可见8项，Sep19 Audio/Jun4 VL 跨窗；MiMo-VL 官方 repo 当前2508更新不回投，官方域日期补检 | 受阻 | Paper 目录已核；Blog 历史片见 §5 |
| SRC-MINIMAX | 英文Blog15项止Oct27；中文跳转minimax.cn，16项增加Jan15但缺M1，另核M1官方repo和两域目标日期检索；停可见目录尾 | 受阻 | 当前Blog非完整历史目录，见 §5；未采用M1宣传数字 |
| SRC-ARXIV | 2025假日日程、正确`client-id=arxiv.content`的registered窗及三主题组、精确DOI/title正控；搜索型主题/词形补检；月表仅最初相关标题线索，不转逐项队列 | 受阻 | 登记滞后/旧ID修订不由登记窗覆盖，历史日公告片未恢复；两具名早正文见 §5 |
| 表外：[Apple ML Research](https://machinelearning.apple.com/research/) | 搜索实际发现的 MoE稀疏度、confidence token路由、truth probe反证、Mamba selectivity、private expert advice 五个具名原始页完整题摘；前四核精确 arXiv/DOI原字段，停这些项，不扫整场ICML | 已检查 | 前四为已知窗前正文或无本窗重要修订证据，后一项无具体主线机制关系；非“已审本窗候选” |
| 表外：[Toyota Research Institute](https://toyotaresearchinstitute.github.io/lbm1/) | 实际发现后核 LBM1 精确 v1 完整题摘、当前项目核心及两次具名 GitHub 历史恢复，停止当前有限入口 | 受阻 | arXiv事件已排窗；早项目正文资格见 §5 |

本次仅 Daily；每周来源未扫描。没有触发额外会议批次、release、RFC 或 artifact 的全站发现；Apple/TRI 是已发现具名原件的定点恢复，不扩该机构或 ICML 全池。搜索查询与实际失败/停止点逐项保存在本日研究记录，不把空搜索页作“无遗漏”。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无确定落窗且通过贡献准入的候选。日期未定的具名早正文不提前列为当窗候选；明确排除项不评分，也不通过降分或 Books 已覆盖缩池。

## 4. 证据与知识整合

本窗没有正式候选的标准/深入审阅或 Books 整合。以下是防止误纳入的必要证据与边界，详细原字段和完整题摘判断见[研究记录 §6](../_sources/daily-20250708/RESEARCH_20261115.md)。

- Anthropic 透明度框架：实际新增为拟议的大开发者门槛、公开 Secure Development Framework、自证和 system card 等披露要求，而非新的技术机制、评测方法或已生效的发布/安全约束。完整 core 足以关闭，sole 已实际读取并校准；不扩无关 RSP 或附件。
- [Gemini 2.5 v1](https://arxiv.org/abs/2507.06261v1)：唯一 v1 为Jul7 17:36:04 UTC，按适用日程最早Jul8 08:00 BJT；同精确DOI `arxiv.content/findable` 的 [registered 原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250708/DATACITE_GEMINI_RAW.json)上界Jul10 09:25:58 BJT。全界在窗后，但跨Jul8–10，未确认某一日。当前作者的Jul7标签未标时区；当前Jun17 Blog链接/Oct16 GCS对象不能证明历史逐字内容，未拿后v6补历史方法。
- [TRI LBM1 v1](https://arxiv.org/abs/2507.05331v1)：完整题摘涉及多任务预训练的可靠对照与数据效率，属于主线，不因机器人排除。唯一v1 Jul7 17:56:01 UTC，最早Jul8 08:00 BJT；[registered原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250708/DATACITE_LBM_RAW.json)上界Jul9 09:34:15 BJT，全界窗后但不强切单日。当前项目未给2025首次上线日，未将2026期刊结果当作本窗收益。
- Apple四个具名相关机制/反证有明确窗前正文上界：MoE稀疏度Jan22、Self-REF Oct18 2024、truth probe Jun11、Mamba selectivity Jun16。原件见[MoE](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250708/DATACITE_MOE_RAW.json)、[Self-REF](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250708/DATACITE_SELFREF_RAW.json)、[truth probe](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250708/DATACITE_TRUTH_RAW.json)、[Mamba](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250708/DATACITE_MAMBA_RAW.json)。Apple的July2025目录标签不是首次公开日；未把早稿当“没有学术贡献”。truth probe的Jul4 v2受明确假日影响，不能推成Jul7公告；仅版本号不证明本窗重要修订。
- private expert advice 是在线隐私 regret 研究，不能因“expert”同词映射MoE；MedGemma的新增重心为医疗适配/领域评价，未建立本项目通用机制增量，不借多模态/Agent owner绕过暂缓范围。两者不评分，不为不影响排除的日期无限恢复。
- [2507.00460](https://arxiv.org/abs/2507.00460)当前官方明确撤回，已实际核撤回与重叠原因，不入选、不评分、不采用；没有继承其他日期的审阅标签。

Books 判断没有被豁免：本次没有确认落窗且证据支持的长期增量，不能据范围外、窗外或日期资格未决的材料写入 owner 论证。未修改 Books，不声称现有章已覆盖这些未审命题，不创建 PRE/POST。

## 5. 缺口与下一步

无尚未执行的研究扫描、筛选、证据或 Books 普通待办。独立 DAY 已通过，作者据此完成保存并执行全稿磁盘自读与检查；同一复核者的写后终稿核验单独记录，不改称外部保留。以下为有限恢复后隔离的本窗终态保留项，不用于正面证据、Books、零事件或“无遗漏”保证：

1. **Gemini 2.5 早官网正文资格。** [Jun17官方Blog](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-model-family-expands/)现链接同名报告，但当前GCS对象为Oct16创建，作者主页Jul7指向arXiv而无时区；缺的是可对应精确正文的历史公开日期，不是当前PDF可读性。需带历史日期的官方快照/同一正文不可变原件，才能确定是否确有BJT Jul7的独立报告事件；从研究记录§6.2该行定点重开，不将arXiv窗后界或旧model release冒作first。
2. **TRI LBM1 早项目正文资格。** [当前项目](https://toyotaresearchinstitute.github.io/lbm1/)未给2025上线日期，已定点恢复精确arXiv与项目核心，两次具名GitHub历史入口为Not Found。接受带明确历史公开日期且可对应正文的作者公告/项目快照。只重开此家族的早项目事件，不因此重跑机器人全域；arXiv窗后事件本身无需强求单日。
3. **机构历史片。** Anthropic未索引研究片、Google历史日目录片、Meta publications历史日片、Hunyuan Research Jul7片、Z.ai Research Jul7片、Seed Blog Jul7片、MiMo Blog Jul7片、MiniMax Blog Jul7片：当前入口、备用官方repo/目录与目标日期检索的实际停止点已保存。动态Hunyuan/Z.ai亦实际浏览器核到尾，不能以未到2025的页面说零发布。恢复材料需为相应机构带目标日期的原始目录/公告或具体文章原件；只重开到达的片段，不重复已核目录边界或扩整站Methods。
4. **arXiv 历史公告片。** 正确登记窗空、官方假日和具名正控已核，但不能据此保证所有滞后登记、旧ID修订或其他原始渠道均被召回。接受适用目标日、相关分类/主题的官方历史公告原件，或新具名身份的有效联合日期依据；只定点重开受影响项，不使用catchup，也不将整月目录变成待办队列。

窗外线索不属于本窗：Apple窗前四篇和Gemini/TRI的窗后arXiv事件仅保存精确身份及依据，未在本次补做其真实归属日报或深入Methods；到其归属日时核实际新增事件，不复制本日候选池。

## 6. 复核

复核者：`01a1db62-88af-7330-b123-2eb5ac5942a2`（本日唯一独立复核者，非作者）。

结论：通过

独立记录 R5 已实际核验六部分全文、来源查询与停止范围、日期/准入、零确定候选与零 Books 的实际边界，以及外部保留项的有限恢复和重开条件。普通排除实际抽检三项（Anthropic政策、private expert advice、MedGemma），具名设计反证/撤回两项均实际核验；四篇窗前与两项窗后事件正控已核。Forum经济评论、SceneScout标题关闭及未独立复现的动态目录范围未冒充全量复核。作者按 R5 完成保存后执行全稿自读与 V3、链接、限定 diff 检查；同 sole 对当前最终稿的实际核验在[独立记录](../_sources/daily-20250708/REVIEW_20261115.md)续记，不在写前预签。没有新 Books，故无 PRE/POST。机器校验不能替代语义复核。
