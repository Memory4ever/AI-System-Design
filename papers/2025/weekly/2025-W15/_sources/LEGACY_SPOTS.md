# W15 旧稿的具名查漏，不继承候选或日期

仅对 `2040758` 旧稿的可识别材料做定点再核。输入为旧稿 Sources 中 arXiv 根 ID，与七份已验收 README 及其 `_sources` 交叉匹配；没有匹配不证明不曾读过，也不自动入选。实际取 [arXiv](https://arxiv.org/) 与相应 [DataCite DOI 接口](https://api.datacite.org) 的 `findable`/`registered`。下列是原时钟和阶段判断；先按 [2025-01-06 已有效的 arXiv 日程/发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 计算最早界（4 月纽约 EDT）；晚登记只作最晚界，不把 `Updated`、索引日或提交日叫成公告日。窗口边界跨越时不截断取窗内部分。

## 去重与公历边界

- 已在 Daily 有证据：`2504.06261` Hogwild 和 `2504.05897` HybriMoE 见 [04-10](../../../04/10/README.md#4-证据与知识整合)，`2504.04718` 工具集成 T1 见 [04-09](../../../04/09/README.md#4-证据与知识整合)，`2504.07086` 推理反侧见 [04-11](../../../04/11/README.md#4-证据与知识整合)，`2504.07951` 多模态 scaling、`2504.07866` Pangu Ultra、`2504.07891` SpecReason 见 [04-12](../../../04/12/README.md#4-证据与知识整合)。Kimi-VL 以 [04-11 固定首发稿](../../../04/_sources/daily-20250411/SOURCES.md#kimi-vl-公开日期与固定首稿)及 [04-12 arXiv 差额对读](../../../04/_sources/daily-20250412/SOURCES.md)为准，不能因 README 没写 ID 就重报。A2A 与 Llama 4 另见 [七日复用](DAILY_REUSE.md)。
- 明确不能按旧稿的提交日并入：GigaTok `2504.08736` 提交 `04-11T17:59:58Z`、登记 `04-14T01:59:22Z`；Seaweed `2504.08685` 提交 `04-11T16:46:20Z`、登记 `04-14T01:58:09Z`；MineWorld `2504.08388` 提交 `04-11T09:41:04Z`、登记 `04-14T01:51:01Z`；周五之后最早周日 20:00 EDT 公告即 BJT 04-14，无具名早公开时，三份 arXiv v1 不在本周。AgentRewardBench `2504.08942` 提交 `04-11T19:49:22Z`（过 cutoff）→登记 `04-15T03:14:39Z`，同样窗外。DUMP `2504.09710`、MLRC-Bench `2504.09702` 的提交已在 UTC 04-13 晚，是不得扩张的窗外线索。
- **VL-Rethinker、PRIMA.cpp 两个跨界区间用同期 New 纠正。** 两项提交分别 `04-10T17:41:56Z`、`04-07T13:46:21Z`，只靠 DataCite `04-15T03:12:07Z`、`04-15T03:11:01Z` 不能判日。存档原件返回 200，实际页头 `Showing new listings for Tuesday, 15 April 2025`，New 段内有 [VL-Rethinker #73](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new#item73)、[PRIMA.cpp #42](https://web.archive.org/web/20250415045914id_/https://arxiv.org/list/cs/new#item42)，两项 arXiv 公告均不属于本窗口。VL-Rethinker 直接复用 [04-16 Daily 已验收正文](../../../04/16/README.md#4-证据与知识整合) 和[独立回执](../../../04/_sources/daily-20250416/INDEPENDENT.md)。PRIMA [exact v1](https://arxiv.org/abs/2504.08791v1) 的旧作者仓库接口 404，现仓没有截至该日的 README 历史/发行；作者 [HF 公开条目](https://huggingface.co/papers/2504.08791) 也只支持 04-15 实际披露，HF `publishedAt` 逐字段等于 arXiv 提交而非公开。当前不采窗内技术事件。只有给出可定时的窗内原作者正文或制品并确认同核时，才定点重开「更早公开」；不移用 04-15 正文。
- Sakana 的 [三月官网页](https://sakana.ai/ai-scientist-first-publication/) 有独立 04-07 更新并链接报告，报告封面印 04-08；不把纸面日期当发布时钟。该具名线索只核身份，AI for Science 不在报告范围；未采用技术或应用细节，不以它填补其他 arXiv 覆盖。

## 补批两个已准入的日期与去重

- **VAPO exact v1，6，已独立准入。** 提交 `04-07T14:21:11Z`，DataCite `registered=04-08T03:41:24Z`；最早公告 `04-08T00:00:00Z`，整个区间落 BJT 04-08。[04-10 Daily 的 v2](../../../04/_sources/daily-20250410/DISCOVERY.md#四项-replacement-的实际停止点) 已关闭纯编辑；[04-11 Daily 的 Seed-Thinking](../../../04/11/README.md#4-证据与知识整合) 是跨底座比较，没有审本 v1 的长度消融。Seed 机构目录 04-14 是另一个时钟，不据它重报。本次仅 [v1 证据](EVIDENCE.md#vapo-exact-v1)，不引用后版。
- **Quantization Hurts Reasoning? exact v1，5，已独立准入。** 提交 `04-07T08:22:45Z`，DataCite `registered=04-08T03:34:21Z`；与相同最早公告时刻合并也仅为 BJT 04-08。作者 repo 的[窗前固定提交](https://api.github.com/repos/ruikangliu/Quantized-Reasoning-Models/commits/0f4082bbeeac0f180d81aeba9040ae21c61a147b) 只有 LICENSE，[04-07 的固定提交](https://api.github.com/repos/ruikangliu/Quantized-Reasoning-Models/commits/8958b54a9f9be1326864a7696b4772ac2d4a2f5a) 只新增标题，不提前技术公开。[另一作者组的窗前压缩 v1](https://arxiv.org/html/2504.02010v1) 已测权重量化、剪枝、蒸馏；本次不重称首创，只采 [exact v1 的精度/任务/长度反侧](EVIDENCE.md#quantization-hurts-reasoning-exact-v1)。

## 其他具名代表筛选

以下 11 项排除记录沿用原处置；对可能改变设计或安全判断的项定点核表/对照、或仅核可允许的防御摘要。表中 `registered` 全为 UTC 2025 年 4 月，是组合最晚界而非公告精确分钟。排除只否定本周可采增量，不否定原论文的局部结果，也不是对未列旧条目的全量复核。

**仅 TTT 改判。** Mencius 复核 exact v1 §4 / Tables 1、3，发现原筛选漏掉短段反超与长段的质量／墙时取舍；原「局部应用排除」由[有界标准审阅](EVIDENCE.md#one-minute-video-generation-with-test-time-training)取代。原 CS New #821 证明 arXiv 窗口，项目页、作者披露和仓库不另立家族；其余处置不重开。

| 原件 | `registered` | 实查、反侧与本周处置 |
| --- | --- | --- |
| [SmolVLM v1](https://arxiv.org/html/2504.05299v1#S2) | `04-08T03:45:39Z` | 不重计模型：[早期 2B](https://huggingface.co/blog/smolvlm) 已用帧抽取做视频，[256M/500M](https://huggingface.co/blog/smolervlm) 已公开更高空间压缩及学习式位置特殊 token。v1 Fig.3 的帧均值反退是特定压缩/视频评测的补证，不是新交付或足以替既有帧采样策略的新约束；保留为原试验边界。 |
| [Auditing Model Substitution v1](https://arxiv.org/abs/2504.04715v1) | `04-08T03:31:49Z` | 安全排除，只读防御性摘要。纯黑盒结果至多是待独立确认的异常信号，非供应方身份或欺骗事实；没有可独立采用的新防御保证。未读/采用对抗实现、规避流程或代码，不送 Books。 |
| [Rethinking Reflection v1](https://arxiv.org/html/2504.04022v1#S3) | `04-08T03:15:29Z` | 纠正旧日期：周六 UTC 提交，按周一公告与登记夹为 BJT 04-08；[作者 artifact collection](https://huggingface.co/collections/EssentialAI/rethinking-reflection-in-pre-training) 的论文卡 Apr5 重述提交，不能前移。§3 的外来/自身中间文本、显式文字/答对分开；附录 H 甚至列显式纠正但答错。排除用该探针推出稳定自主纠错、预训练因果或应采用哪种训练修正；只保留 checkpoint 行为观察。 |
| [SkillWeaver v1](https://arxiv.org/abs/2504.07079v1) | `04-10T01:59:41Z` | 安全排除，只核摘要：成功率评价针对任务完成，不是授权边界、安全终止或副作用验收；未发现可隔离采用的防御控制设计。不读/写自主探索执行的可复制流程，不进候选或 Books。 |
| [Missing Premise v1](https://arxiv.org/html/2504.06514v1#S3) | `04-10T01:46:06Z` | 配对缺前提反例存在，保留为窄观察，不签架构或训练决策：§3.2/附录 A 由最后两段加 GPT-4o 判 abstain，不能把段位置、token 数或提示下拒答当独立验证的可答性。对 v1/v2 比较 HTML article 内可抽取段落/表格单元（各 503 项）无变化；不是 PDF 全差分，也无可采修订信号。 |
| [C3PO v1](https://arxiv.org/html/2504.07964v1#S4) | `04-11T02:03:09Z` | 已定位而非缺参考集：§4.1/附录 A.2 的 MMLU 对 BIG-Bench/SuperGLUE 等近邻，检索时排除相似度 >0.95；§4.2 的 Oracle 用真值仅上界，NGD 另付每请求检索/优化。Table 1 支持六套短题的局部准确率，不建立无成功近邻覆盖或计入优化后的部署取舍；不采用「更少 active params 即更便宜」或迁移到 serving 的增量。 |
| [VLM-R1 v1](https://arxiv.org/html/2504.07615v1#S4) | `04-11T01:54:40Z` | [作者 v0.2.0](https://github.com/om-ai-lab/VLM-R1/releases/tag/v0.2.0) 的 `published_at=03-24T11:50:54Z`，已包含 OD-R1 测试及方案，不重报模型/框架。v1 OD 的回报改动及图 6–7 给出重复预测/长度的局部反侧；不把输出中可见的思考字样证明为新能力或复用一般 verifier。确版报告不另收为新框架。 |
| [PixelFlow v1](https://arxiv.org/html/2504.07963v1#S4) | `04-11T02:03:07Z` | Table 1 固定 64² / 600k iterations，低起点不是越低越好（8² FID 3.21、2² 3.49），Table 2 的速度是单卡 batch 50 的每样本时间。局部支持像素分阶段配置，不足以改判同等质量、全训练和部署预算下像素胜任 latent/VAE；保现有像素/latent 两路条件，不采标题的广义替换。 |
| [VCR-Bench v1](https://arxiv.org/html/2504.07956v1#S4) | `04-11T02:02:58Z` | §4 Tables 3、5 的可见感知/推理标注有描述作用；处理原生视频 vs 64 帧的输入口不同，Table 5 中同模型 CoT 并非总优于直接答。只以局部测试看失败，不采总体排名或感知为因果瓶颈的新增设计结论。 |
| [MM-IFEngine v1](https://arxiv.org/html/2504.07957v1#S4) | `04-11T02:02:59Z` | §4.1 有人工校核，不误说纯合成；400 题的组合约束和感知真值分母不同，附录 E 再拆规则、成对 judge、直接 judge。结果是这一套数据和打分协议的局部证据，不要求更换已有规则/人工判定分工，排除把综合增分当 exact constraint 或通用感知提升。 |
| [SoTA with Less v1](https://arxiv.org/html/2504.07934v1#S4) | `04-11T02:02:26Z` | §3.2/§4 的 MCTS-11k 与 random-11k 是同样本数正对照（Table 6 平均 63.89 对 60.89）；但选择预算、部分题的开放格式重写及 self-consistency 的 23k 不是同计算/同格式分责对照。保局部样本选择观察，不用更少训练记录改判端到端数据预算或通用难度估计方案。 |

OLMoTrace 复用 [周源](WEEKLY_SOURCES.md#机构初筛与同核心识别)的实际作者公开，v1 不另计。仅对上文两个已知跨界 ID 在同期页面做点查；未重新拉取日报全组、未用 Catchup。
