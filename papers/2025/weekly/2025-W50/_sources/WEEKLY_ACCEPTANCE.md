# 2025-W50 独立复核回执

复核者：`/root/week_acceptance`，非正本作者 `/root/weekly_projects`。

结论：通过。

窗口：北京时间 2025-12-07 ～ 2025-12-13。

本窗可执行剩余：无。下列原件缺口按正本 §5 留外部终态或窗外交接。

## 来源与日期

- 逐份核 12-08～14 原 Daily 的 09:00 历史窗、对应 12-07～13 补充自然日、完成状态和独立通过。§3 原表 0／118／265／119／113／16／0 行，归一后 631 个身份键，与周度入选精确身份无交叉。用原 Daily 的研究与复核层，沿用原 Daily §5 各个范围。GPT-5.2 与 Ch66 复用原回执，Urania 12-10 是较早机制的作者解说，均不重评。[Daily 复用](./DAILY_REUSE.md) · [日期与版本](./PAPER_DELTA.md)
- 对照注册表 60 个来源；正本另记 Dynamo 和 arXiv 原历史回放。检查日级来源复用、周级官方时间邻接、工程分页和初包、依赖触发和窄 RFC 查询。17 个 GitHub 入口和 12 个 PyPI 索引的窗边与首包按各自渠道。ArXiv 原件只处理 82 个具名日期记录；核 12-08、12-09 较早回放仍显示上一公告日，成功替代回放的内页日期正确，12-13 快照仍显示 12-12，12-15/16 分流 W51。逐一核入选 22 论文的 New 日期、锚点、精确 v1 工件哈希。[来源覆盖](../README.md#2-来源覆盖) · [精确原件索引](./EXACT_SOURCE_INDEX.json.gz) · [工程时间邻接](./RELEASE_RANGE.json)
- 逐项核正本 §3／4 的 32 组身份、日证、证据和归属，9 标准、23 深入，含 7 项重要修订。论文部分按 12-08 四项、12-09 七项、12-11 十项、12-12 一项，以原方法与适用评价核对。关键反例包括已匹配采样／引导的 InvarDiff、生成视频题型的回读与采样难度、Going All-In 每组 9 次运行和未达显著的 +2.4 pp、CluCERT 的局部证书范围、VECTOR 的顺序对照、World Model 的名义可达集与 conformal 误差条件、LUVC 的按架构与目标验收。纠正 VG3T 为 nuScenes 体素语义占据与 RayIoU；Verifier-Threshold 在固定 NFE 下延后去噪步过早推进。核回 ChromouVQA 评价 §5、BAMBO 方法 §§3.1–3.4 及结果 §§4–5、Luxical v2 同机制结论。除 +2.4 pp 外此回执不引实验数字。[候选](../README.md#3-候选与判断) · [证据](../README.md#4-证据与知识整合)
- 机构和工程 10 项均过必要原件。核 Devstral 双模型和 CLI 权限的分工、Molmo 2 作者的最大 128 帧／≤2 fps 与独立训练工件、Tinker 已有服务与新增 sampler-weight 消费；核 DeepSpeed #7700 及实际 offload guard、SGLang post1/2 核心分支与 Gateway 单独发布、Transformers RC1 的实际 PyPI 归属及 dtype/序列化差分、FlashInfer #2109 的形状分路和 nightly 角色。vLLM #30383 的受控客户端诊断及 #30359 的当窗格式／层级缓冲讨论只授提案与有限证据；后者不重计既有 QeRL。TensorRT 12-10 初包仅证 W49 rc5 的分发。[机构定点](./WEEKLY_ORG.md) · [补丁与 RFC](./WEEKLY_PROJECTS.md)

## 排除、纠错与停止

- 以完整号和短号回查七日正本及原修复回执的早稿、撤回、挑战与版本信号。早稿排除中，逐核 `.08944` 的两个旧匿名入口、`.08976` 的原论坛早稿、`.09309` 的相同五作者/DOI 12-03 出版方元数据，以及本轮新增 `.06033` 的 Lock-LLM 同三作者、同题早稿信号。Lock-LLM 12-06 PST 只证活动，精确 OpenReview PDF 现为 ChallengeRequired，停止后没有另换入口；四项仅留身份和已知时间关系。回查 `.05119/.05145/.05150/.06013/.06020/.06200/.06769/.06963/.07175/.07599` 的材料资格隔离。日级 `.07583/.12288/.11791` 撤回保持排除；`.05409/.05414` 沿原已采版本，其中 LMSpell 两次替换无采用差额。复查 `.05156/.05991/.06982/.09015/2507.23334` 精确版本分流以及 `.08985/.09972` 两个窗外 12-15 Replacement。对已识别的 Google、OpenReview、腾讯混元和安全材料按 §5 停止，无新权限或原件即没有执行工作。[版本与排除](./PAPER_DELTA.md) · [停止和重开](../README.md#5-缺口与下一步)
- 82 个日期记录的归属和处置均对照，60 条非周度正面候选不展开成逐篇全文任务。对其他普通排除分层抽核 12 个代表：论文的任务/度量证据不足 `.05176/.05162/.05990/.06032/.08982`、专项应用 `.05994/.08934`、跨周 `.10977/.12121`，工程 #30360/#30256 与 MCP #1944；另核机构 METR 12-09 政策比较、Prime Intellect 前窗以及 Ai2 神经科学范围。对安全信号则复核身份与停止范围，包括 `.06042/.06062/.08964/.08968/.08981/.09187/.09485/.09654/.11949`。其余宽分类列表、未选的常规 PR、已复核 Daily 的其他附件和外部保留正文未逐个重读。[日期差额](./PAPER_DELTA.md) · [工程处置](./WEEKLY_PROJECTS.md) · [机构边界](./WEEKLY_ORG.md)

## 书稿与验证

- 16 个 Stable Knowledge Node ID 在 ROADMAP 有对应 owner，28 项沿现有章节，2 项仅报告，2 项实际整合。复用 `/root` 的独立 PRE／POST，并从盘复核两处相对写前快照仅各新增一段。Ch41 #7700 保留前一 0.18.2 的 FP32 别名和下一段 0.17.5 通信分组；新增 BF16 master／optimizer、ZeRO-3 offload＋CPUAdam 和各类 dtype 验收，未改变 staged blob `cfee7282b920564427369fdc0cb07e83dae829b2`。Ch23 Molmo 2 段保留上游 track-aligned 与后继 SGCoT 的真实邻接，明确帧内池化、跨帧视觉可见性、时标和 ID，未改变 staged blob `e4509d1b1f6c4387e9abc4db0abbfb3afba7362c`。证据只达原作者／补丁及测试代码，未运行 GPU、训练或大规模服务复现。[Ch41](../../../../../books/part-04-training-system/41-deepspeed.md#mixed-precision-是状态策略) · [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#轨迹参考系与空间问答的读口)
- V3 正本校验、42 项窗口测试、正本与附件本地 Markdown 链接与锚点、`git diff --check` 与 `git diff --cached --check` 通过。外部历史片、作者原件的访问和跨渠道首次日期按正本 §5 各自条件重开。[正本](../README.md) · [合同](../../../../../docs/REPORT_CONTRACTS.md)
