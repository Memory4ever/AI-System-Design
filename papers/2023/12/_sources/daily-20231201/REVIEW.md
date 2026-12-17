# 2023-12-01 Daily：非作者日级整合复核

复核者：Codex `01a25b21-8dc4-7211-8437-fa0c96534b52`（非本日报告作者），2026-12-09 BJT。整合通过：作者已按日期 Gate 从 §3/§4 移除未确认的 Ego-Exo4D，并在 §5 隔离、保留恢复条件。独立复读后确认正文为 36 条候选及 36 段证据，其他候选日期未调整。以下保留第一次日期 Gate 的理由。

## 已核范围

- 逐日路径、标题、窗口核对：`papers/2023/12/01/README.md` / `Daily Research — 2023-12-01` / 2023-11-30 BJT，UTC `[11-29 16:00,11-30 16:00)`。同期 CS 原件的早段及近右界均为 Thu 30 Nov，357 New、40 Cross、220 Replace，617 个主 ID，止于 #617。按可见 12 类相关主题使用宽榜，不称逐篇首筛或全站无漏。[首批准入](CALIBRATION.md)、[首批 17 项独立证据及 Ch66 POST](EVIDENCE_PRE_ELO.md)、[第二批准入、13 项证据、两项重要修订及 Ch26 POST](DISCOVERY.md#第二批非作者准入与定点差分)。第二批先前发现的 LC、CLoMo、FG-OVD、TimeBench、OOAL、反馈网络口径及 LM-Cocktail 的目标/其余任务已复读实际正文，关键限定已落实。
- 排除不是逐项覆盖：独立读代表性 4+8 个边界题摘，覆盖来源旁支、教程、范围、仅复刻和防御边界。另核 #570 [UFOGen](https://arxiv.org/html/2311.09257v4) 相邻 v3/v4，主 T1/T3/T4 的本方法关键行和分母不变，基线补字段不重计；#594 [Reward Model Shift](https://arxiv.org/html/2311.14743v2) 新 Related Works 和定义，既有失效分层未发现新实证人口。未重读无信号的整榜；各限定代表项和差分记录在 DISCOVERY。USC/SODA 只定 arXiv 公告，官方目录不用于全球首发推断。
- 机构独立协作：[12-06～12-09 非作者的确版回执](INSTITUTIONS_EVIDENCE_REVIEW.md)实核 OpenAI 历史页和 Seed 实返 11/12、边界上的历史入口、两项机构内容及不写 Books；[前置回执](INSTITUTIONS_CALIBRATION.md)另支持 Qwen、Audiobox、千帆的发布/实证区别。日报 §2 已列每日来源，且将清单与实际主题范围绑定；明确的档案缺口仅按对应原件恢复，不作零或无漏证明。混元保持暂停。其他来源的释义不因下面一项日期未决而重跑。

## 三项防御与两个机构项

- **无监督一致性检测，仅报告通过。** 实核同期 New #14、[v1 §5/T1–2](https://arxiv.org/html/2311.17088v1#S5) 和 `arxiv.content/findable` 登记 11-30T02:23:22Z。T2 是 FakeAVCeleb 的 HQ/LQ AUC 95.52/85.91，对照 94.1/94.4 需要身份洁净参考；VoxCeleb2 训练排除该测试集 500 个身份。只验媒体一致性和分布变化，不认证来源真实或任意生成器可检；不提取伪造/规避流程。
- **Dynamic Attention，仅报告通过。** 实核 New #152、[v1 §V T5](https://arxiv.org/html/2311.17400v1#S5) 和登记 02:30:30Z。Twitter 的清洁分类 93.60/92.13/93.67%, Enron 98.27/96.73/98.33%，不同局部防御协议不能混值。v2 提交在原批开始后，出现于下一 BJT 日 Replace #679；直接比表及主文只见结论中删一处 `certified`，没有改变本日清洁/防御数据，正文也未采形式认证。只保受测分类器条件及正常输入回归，不保任何操作性攻击或生产保护承诺。
- **Receler，仅报告通过。** 实核 New #277、[v1 §4/T2](https://arxiv.org/html/2311.17717v1#S4) 和登记 02:37:45Z。T2 是受测改写提示下的外部分类器准确率，目标类 17.6/87.9、其余类 82.1/87.9 为本法/基座，分母正确，不证模型遗忘或不可恢复。三处当前官方版史未见撤回；这三项防御证据不改变 Ch72 既有的输入人口、正常任务和策略权限分验，也不进入 Books。
- **SeamlessStreaming，仅报告通过。** 独立复查 HF 同窗讨论和主支确版已公开，模型卡 [主支提交接口](https://huggingface.co/api/models/facebook/seamless-streaming/commits/main) 得 `8e0a255…` 的 `15:57:13Z`（BJT 23:57:13），架构图 `15:59:38Z`；同刻确版的 monotonic decoder 和 streaming UnitY2 分开。可采用当窗公开卡的接口与消费边界，不能以卡发布时刻断言另一官文或权重下载各自同刻，也无实验净延迟或部署 SLO。Ch23 现有分离等待、质量和提交时钟，本项不改书。
- **Ego-Exo4D：机制证据通过，日期 Gate 未通过。** 采集与不同观察视角的设计、正文与 2024 更新隔离、Ch26 不改书均复用并支持独立机构回执；该回执也确认原官文最早可见 HTML 回放 `11-30T20:31:04Z` 晚于窗右界。进一步查得同主题的 [Meta Newsroom 原发](https://about.fb.com/news/2023/11/decade-of-advancing-ai-through-open-research/) `article:published_time=11-30T18:16:13Z`，[官方视频](https://www.youtube.com/watch?v=GdooXEBAnI8) `publishDate=11-30T09:55:00-08:00`；两者也晚于右界，但都是与原官文不同的发布事件，不能反推原官文实际首发。第三方转述只作线索；只标本地 11-30 的原官文不能在有此边界疑问时强行换算 BJT 11-30。恢复：提供 UTC 11-30T16:00Z 之前可验证的原文、作者原帖或同期作者发布同核心内容，或者由作者将这一候选隔离为日期未决并同步 §1/3–5。此处不把报告原状态改成通过、不重判其它日期。
- **附录去重提示。** 同作者 [Siddhant Bansal 原帖](https://www.linkedin.com/posts/siddhant-bansal_an-amazing-new-work-from-our-ego4d-consortium-activity-7136073436207992832-FKGf) 区分 Paper 与 Supplementary；后者 [链接](https://lnkd.in/gBS2Mwfv) 转 `ego-exo4d-supp.pdf`，其 [12-02T07:46:39Z 回放](https://web.archive.org/web/20231202074639id_/http://ego-exo4d-data.org/paper/ego-exo4d-supp.pdf) 与今取 75 页文件同 SHA-256 `808b2bf5d62ea9e41c8030bf6201d8df7f7c759e4e4706f101c032ac49ca9a5b`；逐页比较 arXiv v1 的对应正文，73/75 页抽取同文，跨视角 §§13.A.1/Table 8 的关键页完全同文。原帖 ID 派生时钟约 `11-30T19:28Z`，既不是已证原博时刻，也不是已证 PDF 首次可下载时刻；但完全足够阻止据 17 页主稿与 75 页 arXiv 版差值声称 “附录仅由 arXiv 首发”。

V3 结构通过（不是语义通过）；通过结论限实际窗口、候选和处置，见日报 §6。对未恢复目录、未确证日期、未复现实验或生产安全不发背书。
