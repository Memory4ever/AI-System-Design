# W10 日报复用与日期证据

窗口为 `2025-03-01T16:00:00Z ≤ public < 2025-03-08T16:00:00Z`；周日汇编日北京时间 03-09。对下列七份逐一核过标题、V3、单日窗口、状态及 §6，不重新抓取其日源全组，不把日级审阅和处置升级为周级签收。

| 北京来源日 | Daily | 实际独立记录及覆盖边界 |
| --- | --- | --- |
| 03-02 | [03-03](../../../03/03/README.md) | [Arendt 终验](../../../03/_sources/daily-20250303/INDEPENDENT.md#最终独立签收2026-12-02)；RIFLEx/Ch54 与日期排除；外部目录隔离 |
| 03-03 | [03-04](../../../03/04/README.md) | [Harvey 终验](../../../03/_sources/daily-20250304/INDEPENDENT.md#17-独立终验收据)；具名版本/反证及 Ch76、36、31、66 实际写后 |
| 03-04 | [03-05](../../../03/05/README.md) | [Wegener、主协调、Zeno、Euclid](../../../03/_sources/daily-20250305/INDEPENDENT.md#整日独立终验通过)；EAGLE-3/Ch48、ToolRet/Ch78 和 PipeOffload/Ch38，#2787 与 #2849 证据权限分开 |
| 03-05 | [03-06](../../../03/06/README.md) | [主协调终验](../../../03/_sources/daily-20250306/INDEPENDENT.md#第八批与整日终验意见)；Ch45、14、5 写后；FoX 早稿边界仍保留 |
| 03-06 | [03-07](../../../03/07/README.md) | [Harvey 与主协调终验](../../../03/_sources/daily-20250307/INDEPENDENT.md#整日独立终验通过)覆盖 51 项；§3 较早“32 项尚无签收”是作者层的旧描述，以后到的 §6 及其实际记录为准；Ch38、23 写后 |
| 03-07 | [03-08](../../../03/08/README.md) | [Darwin、Dirac](../../../03/_sources/daily-20250308/INDEPENDENT.md#03-08-最终日级独立签署)；L²M 写后，具名修订排除及七项保留 |
| 03-08 | [03-09](../../../03/09/README.md) | [主协调日级复核](../../../03/_sources/daily-20250309/INDEPENDENT.md#扩展样本与日级独立复核)；Gemini API Ch76 已有、MPAW 隔离，START v1 在前一来源日 |

## 旧稿范围隔离

读取 `git show 2040758:papers/2025/weekly/2025-W10/README.md`；原范围 03-03～03-09，旧 30 分制、候选计数、Gate 和归期均不继承。按 ID 与七份 Daily 及各自 `_sources` 比较；EAGLE-3、Visual-RFT、Four Habits、Liger、RDS、SampleMix、RSQ、PipeOffload、ToolRet 对齐 03-05；MultiAgentBench/MPO/Mask-DPO 对齐 03-06；KodCode、Process Self-Rewarding、Gen3C、OTTER 对齐 03-07，Audio Flamingo 2 对齐 03-08；只复用合法证据。FoX/HoT 在独立记录中有明确日期/差额处置，不白名单重审。数个旧稿安全项不复用原件/机制细节。

下列裸 ID 的 [DataCite 官方枚举入口](https://api.datacite.org/dois/10.48550/arxiv.2503.04130) 按 ID 替换末段，核同一 DOI、`arxiv.content`、`findable`、v1 Submitted 与 Registered；通过 `python3 -B scripts/arxiv_publication_date.py - --arxiv-id ID`。仅定位 arXiv 公告，不证明较早会议、作者稿、代码或网页不存在。时间列均为 2025、UTC。

| 旧稿定点 | 名义下界 | 注册上界 | 处置 |
| --- | --- | --- | --- |
| 2503.01688 Apprehension | 03-04 01:00 | 03-04 05:29:41 | 03-04 |
| 2503.02368 IVO | 03-05 01:00 | 03-05 03:14:11 | 03-05；旧稿的 IVR 是错写标题 |
| 2503.02268 AppAgentX | 03-05 01:00 | 03-05 03:11:47 | 03-05 |
| 2503.04130 STORM | 03-07 01:00 | 03-07 03:03:00 | 03-07 |
| 2503.04388 More Documents | 03-07 01:00 | 03-07 03:09:03 | 03-07 |
| 2503.04625 START | 03-07 01:00 | 03-07 03:14:36 | 03-07；03-09 Daily 来源日系 03-08，报告不改；不把 v2 提交作为新事件 |
| 2503.04723 Long-Output | 03-07 01:00 | 03-07 03:16:54 | 同日，综述与议程不是新实验机制 |
| 2503.05236 / .05179 / .05592 / .05447 / .05066 / .05037 | 03-10 00:00 | 03-10 02:02:58～02:25:33 | 03-10：Unified Reward、Sketch-of-Thought、R1-Searcher、Linear-MoE、Capacity-Aware、Collapse of Dense Retrievers；均窗外 |
| 2503.06573 / .06492 / .05978 / .06594 | 03-11 00:00 | 03-11 03:47:03～04:02:00 | 03-11：WildIFEval、VisualSimpleQA、MagicInfinite、LaMaTE；均窗外 |
| 2503.04808 Multi-Attempt RL | 03-05 01:00 | 03-10 01:57:25 | 跨窗；不能用旧稿 03-06 或提交日 |
| 2503.07639 MoE-X | 03-06 01:00 | 03-12 02:15:18 | 跨窗；不得据月号或旧稿补日 |
| 2503.05860 BenchScout | 03-10 00:00 | 03-11 03:44:14 | 日期未单日闭合，但整个已核 arXiv 区间窗外 |
| 2503.05689 GoalFlow | 03-10 00:00 | 03-10 02:27:49 | 03-10；不靠 HTML 渲染的日期断周 |
| 2503.06674 TDM / .06553 ProJudge / .06542 ARMOR / .06053 DropletVideo | 03-11 00:00 | 03-11 03:48:51～04:03:54 | 03-11；推荐日和旧稿提交日期均不决定周归属 |

[同期归档 cs.CL /new](https://web.archive.org/web/20250308204234id_/https://arxiv.org/list/cs.CL/new) 实读 Friday, 7 March 2025 页头，69 New / 13 Cross / 67 Replacement；该页含 2503.04388 和 2503.04625，不含 2503.04808、2503.07639、2503.05447、2503.05066。只按具名 ID 查，不把单页无命中推广到全分类/全窗。与已验收日证据的日期相容；原 [cs.OS](https://arxiv.org/list/cs.OS/2025-03?show=500)（21 项）/[cs.PL](https://arxiv.org/list/cs.PL/2025-03?show=500)（82 项）官方 3 月目录只标月、没有日页头，不作靠周六前侧当期覆盖证据。

## 分层代表排除

| 材料 | 原件边界与处置 |
| --- | --- |
| [Mistral 会话到工单案例](https://mistral.ai/news/agentic-workflows-from-meetings-to-dev-tickets/) | 03-04 可核案例工作流，不足以推出独立训练/运行时机制；与专用 OCR API 不同。 |
| [Ai2 ScholarQA 更新](https://allenai.org/blog/ai2-scholarqa) | 1 月正文已公开多段检索/综合；03-05 扩语料、换底座、发放现有实现，不从规模或代码开放推新方法/更高归因质量。仅看一般文献检索结构，不向领域应用扩审。 |
| [Reflection CEO 出面介绍](https://www.youtube.com/watch?v=DIu7xA898go) | 项目早期访谈只定位线索，缺可冻结技术报告、checkpoint、runner 或受控结果。 |
| [Sakana 03-03 事后说明](https://sakana.ai/ai-cuda-engineer-post-mortem/) | 防御性警示：基准执行与计时需要独立可信、生成产物需独立正确性验证。原文更正了夸大的性能解释，但这份访谈没有提供新的可采基准实现、结果或可比性合同；不读取或转述绕过做法，不用未来稳健套件补 3 月结果。 |
| [METR 回填时间轴](https://metr.org/time-horizons/) | 03-06 Added DeepSeek-R1 是后来公开的列表项，不足证明本窗发布同一测量协议或可复算的 frozen records。 |
| [Long-Output 综述](https://arxiv.org/html/2503.04723v1) | §1–2 及文章结构是长输出研究议程、数据集和策略归纳；不把预算主张当新可验的解码机制。 |
| [JAX 0.5.2](https://docs.jax.dev/en/latest/changelog.html#jax-0-5-2-march-4-2025) / [MCP #172](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/172) | 前者是命名工具/metrics 窄修，后者文档语义修复；不改本周训练并行或协议知识。 |
| 旧稿攻击型材料／既有保护家族 | 不纳入，不复用操作性原件、复现、代码、任务、参数或效果；日级已签非操作性防御结论保持其原权界，不授权新访问。 |

## 日级外部边界

- 03-02～03-08 的 Google Research Pubs、Meta/FAIR、Z.ai、ERNIE、MiniMax 旧目录只继承各 Daily §2/§5 所列切片；官方旧页或逐条带日期的同期完整清单才可恢复对应机构/日期。小米的前后界查核以 Daily 为准。无本周新线索不重复访问旧停点。
- [03-03 来源日修订差分](../../../03/_sources/daily-20250304/REVISION_DELTAS.md)：FlexPrefill Seed 02-28 完整公开稿、Multi-step GD 早期会议全文、Speculative RAG v2 当时可访问的差分正文、Babel Tower 版本与 CogView4 下载首日，按原恢复项；不重试已停查家族。
- [03-04 来源日发现原件](../../../03/_sources/daily-20250305/DISCOVERY.md#外部原件缺口)：ToolDial、All Roads、DCWM、Context-Enhanced Learning、LLaVA-Critic、ReKV、Online DPO。保持原年份、版本、纠错及早稿恢复条件；TensorRT-LLM #2851 动态 API 缺 #2849 当日固定正文或官方同期开源快照，只认 #2787 的原结论。
- [03-05 来源日](../../../03/_sources/daily-20250306/DISCOVERY.md)：FoX 只凭带日期的早期完整会议版恢复，VQ-LLM 需当时的 IEEE/作者正文；StripedHyena 2 只保早公开机制身份，不恢复风险域材料。
- [03-06 来源日](../../../03/_sources/daily-20250307/INDEPENDENT.md)：A2Perf 的早 artifact、03-06 列表和 06-09 会议版不等同；Kimi k1.5 contributor 顺序、HoT 标题与撤稿不作独立新机制。
- [03-07 来源日](../../../03/_sources/daily-20250308/DISCOVERY.md)：Meta p6、会议访问挑战沿用停点。保护项原记录不再访问，不提出镜像补抓。
- [03-08 来源日](../../../03/_sources/daily-20250309/DISCOVERY.md)：历史 cs.OS/cs.PL 页头、MPAW 原首公开版，以及 SSI-FM SICA、Diversity Collapse、Backtracking、Think/Prune/Train、OpenRAG 的早稿身份见原件。HEAL/RMBoost 不重开。Gemini Embedding 用当日 API 证据，不把后出论文计为当日首发。
