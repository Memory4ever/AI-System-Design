# 2025-12-23 独立复核

复核者：`01a1fd6f-33e6-7f60-8aca-d27698e3fc85`（本日唯一独立复核者），与作者 `01a1fd6f-346b-7280-907a-fed36982dc26` 直接配对。结论：通过（实际 DAY 与 FINAL，见 R14–R15）。

## R1. 启动、冻结与有效旧层

- 已按 AGENTS 重读 Research/Report V3、Sources 使用/每日/arXiv/按需边界、Prompt、ROADMAP 和 State 本日路由。只处理既有 12-23 Daily：原小时窗 `2025-12-22T09:00:00+08:00 ～ 2025-12-23T09:00:00+08:00` 不动；新增只认 2025-12-22 北京完整自然日。读取当前[实际稿](../../23/README.md)全文，未读取他日全稿。
- 真实[冻结档](baseline-before-supplement-20261015.md)不补造、不覆盖；与启动稿实际比较，旧窗口逐字一致、原 §4 在当前 §4 开头连续逐字存在（1283 字符 / 2340 UTF-8 字节）。原冻结表无候选，不冻结空表、否定结论或整个 §4 的结束位置。启动稿 SHA-256 `00dc9bd2840d9474aaa133a1f5dbd35c11eba6f45d4ed4914ad1c0842054538a`，与旧暂停最后已报告的校验稿相同；另保护启动时 GLM 行全文（Dec22、2 + 1 + 2 = 5、原 URL 及实际整合）。
- 复用[旧独核 §14–15](SUP_INDEPENDENT_20261015.md#14-3-过度冻结裁决更正--待真实窄差额后更新-day)确认的有效 Source、旧有限覆盖/抽检、GLM 必要原证与实际 POST，以及[既有 root 写后实核](ROOT_REVIEW_20261015.md#2-实际正文-post-接纳并释放)；不继承撤销的 DAY、未发生的 FINAL 或旧作者权限。不重读有效旧机制源、不重写 Ch75。旧层只授相应范围，不用 227 题摘、42 定点、43 旧独核身份替代本轮窗内证据。
- 启动时当前 V3 唯一报错：缺少 §4 同标题同 URL 的 GLM 证据。已直交作者：完整保留旧 §4 后追加 `### [GLM-4.7](https://z.ai/blog/glm-4.7)` 和必要证据、反侧及实际 owner 链；不动候选行、不重做 Books。启动限定 diff-check（工作树及 cached）通过，不外推仓库其他状态。待读取实际新增，不因机械修复先签本日。

## R2. 日期恢复正反控与抽检边界

- 实读 [2025-08-06 版官方公告/发号原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/95c71658adbaa987dc2ba1105ef9c5201ecde4ce/source/help/availability.md)；确含美东 12-25、12-30 延期，均不涉本日复算。常规 Thursday 14:00–Friday 14:00 ET 提交最早 Sunday 20:00 ET，即本次 12-22 01:00Z / 09:00 BJT；Friday 14:00 后至 Monday 14:00 ET 则最早 Monday 20:00 ET，即 12-23 01:00Z / 09:00 BJT。使用 `America/New_York` 冬季 UTC−05。按 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)取 findable 登记的 `registered` 作上界，`created` 不代公告。
- 独立日期正控 [Map2Video exact v1](https://arxiv.org/abs/2512.17883v1) / [精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2512.17883)：v1 Submitted `2025-12-19T18:36:10Z`，`arxiv.content` 条目 registered `2025-12-22T02:55:04Z`。包络 [12-22 01:00Z, 02:55:04Z] 全属 12-22 BJT，是 arXiv 日期正控，非全球首公开断言。读完整 v1 题摘：DataCite 当前标题不同，不代 v1。仅代表性排除，Unity/ComfyUI+VACE 结合街景和手工相机/人物路径，12 位创作者对图生视频的交互比较不新增基础模型机制或适用边界；不为排除追其他公开日。cs.HC 是定点正控，不扩大常规分类。
- 邻批反控 [Remoe exact v1](https://arxiv.org/abs/2512.18674v1) / [精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2512.18674)：实际 v1 Submitted `2025-12-21T10:27:50Z`，findable registered `2025-12-23T03:46:32.000Z`，按次日公告包络不属本窗；完整题摘确有 MoE 服务潜力，不以窗外否定贡献。另定点返回旧具名身份 18671、18619、18605、18608、18658、18614、18622、18853、19027、19228，v1 字段均在同一后续截止批次，registered 均为 Dec23 03:44–03:59Z；该组是旧入口错批的具名信号，不代表旧缓冲的全体论文或独立早稿都已判断。不得把整批旧潜力当本轮 Methods 队列。
- DataCite 条件 `registered:[2025-12-22T01:00:00Z TO 2025-12-22T15:59:59Z]`、`client-id=arxiv.content`，实际取第一页五行，meta total 985，首五条含日期正控。这里的 985 是跨学科身份导航，不是本日报告池，也不是全量阅读或全量恢复。已交作者继续有界主题/同义词、分类相关标题和具体早稿/公告，需见其实际查询与停止位置后再复核覆盖。

## R3. GLM 实际证据差额通过，非整日 DAY

已实际读取作者保存的 [GLM-4.7 §4](../../23/README.md#glm-47)。标题和 URL 与原候选行相同，行全文未改（该行含换行的 SHA-256 `1287477af302d947fd555889e7ca4300771ae1ebcb21a82f90fb8ced0849eb6b`）。已明确区分 2025 年发布版 Preserved/Turn-level 两状态决策、GLM-4.5 已有 Interleaved、后来的接口缺省值；错误继承、额外 KV/窗口和敏感内容成本、兼容/回退、未隔离收益与不披露配置未丢。指向唯一 AGENT-CONTEXT 实际位置、既有 POST 及 root 实核，不重做既有书段。本轮在 §4 前加历史范围说明，之后追加证据；原 §4 标题未动，标题以下旧正文和分隔换行作为连续原文仍在（1275 字符 / 2318 UTF-8 字节），未冻结旧判断作为当前结论。小时窗仍逐字相同。对实际稿运行当前 V3 通过；此处只验 GLM 报告差额，当前其余日期与证据待办不由此完成。

## R4. 首批准入校准

下表逐项实读官方 exact v1 完整题摘（含当前轻量版本信号），逐个查精确 DOI 关系字段 `relationships.client.data.id=arxiv.content`、`state=findable`、唯一 v1 Submitted 和 `registered`。除另外说明者，v1 均处在 Thursday 14:00–Friday 14:00 ET 批次，最早 12-22 01:00Z，以下登记上界都为 12-22，包络全在 12-22 BJT。仅校准准入与日期角色，未用题摘预签六要素或 Books。

| exact v1（DOI 尾号同 ID） | Submitted / registered（UTC） | 贡献校准与反侧 |
| --- | --- | --- |
| [17452 Write-Gated KV](https://arxiv.org/abs/2512.17452v1) | 12-19 11:08:58 / 12-22 02:45:02.000 | 准入：全量持久化后可筛/逐出，改为按效用训练写前决策并保留滑动局部+持久全局。核不可逆漏写/固定预算、模型训练适配和质量边界，不能凭题摘授通用 KV 加速；DataCite 当前标题和 v4 不代 v1。 |
| [17574 MLLM multi-stage](https://arxiv.org/abs/2512.17574v1) | 12-19 13:40:13 / 12-22 02:47:50.000 | 准入：单独阶段易阻塞、物理独占又可能闲置，逻辑拆分仍物理共享是执行设计。FlashCodec 和 UnifiedServe 分开核，端到端峰值不能归为共址独因；核同配置 SLO、共享干扰和队列条件。 |
| [17570 GreedySnake](https://arxiv.org/abs/2512.17570v1) | 12-19 13:36:31 / 12-22 02:47:44.000 | 准入：跨微批串行导致 SSD 搬运重复，layer-major 重排与跨迭代 optimizer 安全重叠改变资源约束。核激活落点、依赖和两设计的独立收益，A100 既有报告不泛化。 |
| [17131 GPA](https://arxiv.org/abs/2512.17131v1) | 12-18 23:59:03 / 12-22 02:37:35.000 | 机制准入：非分布式 single-worker DiLoCo 的周期平均和双循环，改逐步插值/平均、减少额外缓冲；不能授跨 worker 通信结论。已有 [ICLR 同题 PDF](https://openreview.net/pdf?id=rm978UuqXA) 含同一核心，官方作者检索关联同作者、显示 Sep18 记录，非独立公开证明；先辨具名早稿日期/是否实质修订，不能径列全球首发。 |
| [17008 Turn-PPO](https://arxiv.org/abs/2512.17008v1) | 12-18 19:07:25 / 12-22 02:34:44.000 | 机制准入：由 token-level MDP 改 turn-level advantage credit 比较，需分辨 turn 粒度、PPO/GRPO 与预算贡献。可见 [ICLR 线索 PDF](https://openreview.net/pdf?id=MgUtdOdTwZ) 同样有 Turn-PPO 目标但侧重 off-policy；先查核心同异/更早公开，不由 2026 正式发表时间反推。 |
| [17077 dLLM-Serve](https://arxiv.org/abs/2512.17077v1) | 12-18 21:18:15 / 12-22 02:36:20.000 | 准入潜力：瞬时全 logits 与 Refresh/Reuse 相位间的计算/带宽波动，按激活预算分块、互补相位混合调度及 head-granularity storage 是具体设计。核评价条件和算法组件归因；production 标题不授生产实证。 |
| [17259 Verifiability-First Agents](https://arxiv.org/abs/2512.17259v1) | 12-19 06:12:43 / 12-22 02:40:33.000 | 代表性保守初判：attestation+轻量独立审核加 detection-time 指标有相关性，但题摘未证新的来源绑定/失效边界或评估验证；若拟收，仅定点核防御性证据和评价定义，拒绝操作性攻击材料。 |
| [17062 Lang2Manip](https://arxiv.org/abs/2512.17062v1) | 12-18 20:58:02 / 12-22 02:35:59.000 | 代表性倾向排除：已有 LLM symbolic planner 接 ROS/Kautham 既有 motion planner，摘要未给新的状态或跨机器人执行正确性条件；若正文另有独立机制才重开，不按机器人主题关闭。 |

另 [16962 精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2512.16962) v1 Submitted `12-18T08:34:40Z` 在周四 14:00 ET 前，registered `12-22T02:33:40.000Z`；最早 12-19 01:00Z，组合跨日，不能截进 12-22。仅登记/身份复核，不读取或复述攻击实施层。代表性日期/题摘样本不能用来声称所有排除项已复核。

具体早稿分责：[ICLR 2026 Author Guide](https://www.iclr.cc/Conferences/2026/AuthorGuide)区分九月截止、11-11 公开评审与公开讨论，不给这两篇正文精确日；两具名 forum 跳 challenge、精确 notes HTTP 403，不绕行。17452/17570 v1 指向官方 artifact，GitHub REST 对两个仓的限定元数据返回 rate-limit 403，不 retries；仓库存在或 commit 时间均不替正文首公开。EACL 正式文只支持后发。同源限制不使其成为静默排除，后续报告需显式分清已证 arXiv 日与未恢复的早稿要求。

## R5. 四个实际证据与 PRE

读作者[必要证据 §3 和逐字拟稿 §4](REPAIR_20261121.md#3-首批准入与必要原件)，三 Books 背景及当前 owner/邻接，按以下窄命题复核。认可四项 `2+2+2=6` 及其确有对应 owner 差额触发的必要域加深，非整篇全文或实现验证。实际修改前按同命题/同位置协调；以下不锁整章，不声称已写入。

- **17452 / INFER-KV-CACHE [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)**。核 [v1 §3.1–3.2 / §4.1–4.3 / §5.1–5.4](https://arxiv.org/html/2512.17452v1#S3)；每层每 head 的门是该位置 pre/post-RoPE key 的函数，不是跨层分数聚合。最近 ring 存全部近端状态，越出时才筛掉低分或晋升到长期页；page table、promotion、变长读核和错误保留/丢失是真实代价，不等在线硬容量。冻结 8B、32k HELMET 质量与单 H200/batch 1 模拟稀疏测速分离；500k Full OOM 不作公平倍率，Quest 仅所测组合。现有“三者可以组合”及后续离线未来可见/在线不可见原段保留，learned eviction 不等于长期写入门；Ch44 执行、Ch46/47 batch 与页不是此策略 owner。原逐字稿通过。
- **17570 / TRAIN-ZERO [Ch39](../../../../../books/part-04-training-system/39-zero.md)**。核 [v1 §2.1 / §4.3–4.4 / §6.1–6.4](https://arxiv.org/html/2512.17570v1#S4.SS4)：layer-major 减同一参数与累计梯度的重复唤入，承担跨层 activation checkpoint 与资源空间，按配置更小微批；延迟部分 optimizer 要有最后消费者后的旧 host 权重/activation 槽、完整新一代在本层消费前就绪。Fig11 表明延迟只改变到达共同饱和点所需批量，不增共同峰值；TeraIO 是 trace 估计，不能外推同预算端到端、任意 optimizer、位级或恢复等价。现有 Offload 工作集、MemFerry 跨前后向放置和下一段 Full Host Cache 的通信约束及邻章 PP/DeepSpeed 部分保留。已实际读回修正版逐字稿，加了可复用缓冲容量和全局 norm/overflow 更新资格守门（工程采用边界，非声称论文实现此 guard）；通过。
- **17077 / INFER-CONTINUOUS-BATCHING [Ch46](../../../../../books/part-05-inference-system/46-continuous-batching.md)**。核 [v1 §4.2–4.5 / §6.1–6.4 / §7](https://arxiv.org/html/2512.17077v1#S4)：refresh/reuse 有不同 query workspace，而 LM head 峰值按 token 分块独立控制；已运行请求同步刷新可突破下一轮 packing 预算（作者局限，不是已实现 lookahead）。Fast-dLLM 关 parallel decoding；Table 4 3.12x 的分母不是最快基线，Fig5 的 max−min/标准差非 P95；不采用通用 tail/多卡/质量保证。实读现有 block-denoise/旧离线限定及下一节多组件反馈，Ch45/47 为 KV 状态和分配邻接；两预算归本章。已实际读回修正版在新增首句限定旧例，并明确切 token 轴、每块整词表 logits，不改原段；通过。
- **17574 / INFER-PD-DISAGGREGATION [Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md)**。核 [v1 §4.4–4.5 / §6.1–6.3](https://arxiv.org/html/2512.17574v1#S4.SS5)，同进程 encode/prefill 各有经验预算且串行分块，独立 Decode 进程同设备可交叠，非所有阶段并跑或 HBM 隔离。4×A100、两模型/不同 TP/DP 及预算；长 MLVU 同时启 FlashCodec、短 EgoSchema 同 decord、224px 图像共批基线 SLO 达标更好、物理切分更好保护 P99 TBT。现有 EAServe 边为 encode/prefill 共置而 decode 专池，后侧异构部分 Prefill 不同；既有同 GPU 两阶段也不覆盖三阶段边界与 patch/embedding/KV 独立 lifecycles，邻 Ch54/56 的内存和 SLO owner 不移。原逐字稿通过。

## R6. 第二批准入与代表性排除

目录早段补查：`registered:[2025-12-21T16:00:00Z TO 2025-12-22T00:59:59Z]` + `client-id=arxiv.content` 实取第一页，meta total=0/totalPages=0，仅证该前段登记入口、不是零公告或全来源覆盖。作者记录的整自然日一次页 985 数据仅作导航；候选求 exact v1。

以下六个完整题摘均已独读，精确 DOI 均 arxiv.content/findable，最早 12-22 01:00Z；精确提交/登记原字段与包络复算均支持 arXiv 公告日在 2025-12-22 BJT。准入通过到有限命题，尚非证据完成。

| exact v1 | v1 Submitted / registered（UTC） | 准入与关键限制 |
| --- | --- | --- |
| [17073](https://arxiv.org/abs/2512.17073v1) | 12-18 21:15:54 / 12-22 02:36:14.000 | 离线低秩残差与运行期 router 选择性补精度，减少统一保精度搬运；核专家路由权重是否足以预测量化损失，以及 NDP 与 GPU 证据口径。 |
| [17250](https://arxiv.org/abs/2512.17250v1) | 12-19 05:34:52 / 12-22 02:40:21.000 | latent mismatch 改变已排队动作继续、局部修正与整队丢弃的资格；单仿真任务、回报退步和大偏差退路，不授物理安全。 |
| [17264](https://arxiv.org/abs/2512.17264v1) | 12-19 06:29:03 / 12-22 02:40:39.000 | 切分粒度与递归构建联动访问开销及 recall，对 RAG 检索索引设计有直接机制价值；不把 ANN recall 当端到端模型质量或“preserving”当普遍定理。 |
| [17320](https://arxiv.org/abs/2512.17320v1) | 12-19 08:08:19 / 12-22 02:41:59.000 | 防御性评价应分目标残留、相似非目标损伤和公平性，v1 12 指标，后发 CVPR 稿 13，不能借正式稿回填；不展开具体规避流程或样例。 |
| [17875](https://arxiv.org/abs/2512.17875v1) | 12-19 18:26:58 / 12-22 02:54:52.000 | 标注变体及预处理协议是测量混杂，模型排序不稳定可改变对比验收；读大样本、不确定性与具体任务，避免把原排行例当普遍结论。 |
| [17909](https://arxiv.org/abs/2512.17909v1) | 12-19 18:59:57 / 12-22 02:55:40.000 | 紧凑 latent 同时约束语义和像素重建以改善可生成性/细节；重建上限不是编辑成功，项目页是具体身份/早稿线索，后发 ICML 不能倒签。 |

代表性完整题摘校准：[17065](https://arxiv.org/abs/2512.17065v1) 小模型库降低实现分散，但题摘未给新的训练/推理机制或可比分离的质量/预算边界；[17062](https://arxiv.org/abs/2512.17062v1) 组合既有符号/几何规划，无新状态反馈合同；[17616](https://arxiv.org/abs/2512.17616v1) 通用编译器压力测试有增量但非模型编译/运行路径；[17883](https://arxiv.org/abs/2512.17883v1) 见 R2。覆盖语言工具、控制、编译、应用型多模态四类，不把领域名、研究规模或宽列表命中当排除依据。后续仍须核作者实际完成全体拟入选和具名纠错/修订信号的范围。

## R7. 首批四处实际 POST

作者实际保存并自读后，本人以[作者 §4 的最终四个逐字拟稿](REPAIR_20261121.md)对当前四个文件逐一比对实际新增段：各唯一逐字匹配。已读新段、完整前后紧邻论证和交接，无因插入改变旧机制/原证据的语义。逐项通过：

| 实际写位 | 写后核验 |
| --- | --- |
| [Ch39，MemFerry 与 Full Host Cache 之间](../../../../../books/part-04-training-system/39-zero.md#offload-把状态放到更慢层级)（核验时 323 行） | 正确区分层优先梯度累积和延迟 update、最后一次消费后的主机缓冲以及全局更新守门；下一段仍是 Host Cache 的通信分支。 |
| [Ch45，读取/保留/淘汰](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么)（585 行） | 保留三种已存状态操作；新增长期准入分支与对未来未知/完整历史回退的原论证衔接。未说低分完全不写。 |
| [Ch46，Block Denoising](../../../../../books/part-05-inference-system/46-continuous-batching.md#生成语义决定调度粒度从-token-iteration-到-block-denoising)（279 行） | 新首句把旧例的离线限制保持在旧例；沿 token 轴做完整词表投影，显式分两预算和未来刷新失败；未接管下一节多组件反馈。 |
| [Ch55，共驻与分离](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用)（484 行） | 前段仍为 Decode 专池的 EAServe；新段是 Decode 可重叠的三阶段物理共驻，交接对象分开，长短视频及图像反侧齐全；后段仍是异构设备的部分 PD。 |

实测四文件限定 unstaged numstat 各 2 新增 / 0 删除，`git diff --check -- <四文件>` exit 0。未动已有 cached 内容，不从局部观察宣全仓状态；实际 POST 可用于作者本日报告，尚非 DAY。无待替写、重写 2025 GLM 既有书稿或行政重存请求。

具名日期补充：[PS-VAE 作者项目页](https://jshilong.github.io/PS-VAE-PAGE/)已经实读，回连 arXiv 正文且未给页面首发时间；[SPIRE Microsoft Research 作者机构页](https://www.microsoft.com/en-us/research/publication/scalable-distributed-vector-search-via-accuracy-preserving-index-construction/)仅月级及 arXiv 链接，均不另立早于 arXiv 的已证论文公开事件。

## R8. 机构稿早发信号

- [Seed-Prover 1.5 exact v1](https://arxiv.org/abs/2512.17260v1) 已实读完整题摘；作者记录精确 DOI 的登记组合支持 arXiv 公告属 Dec22 BJT，[官方目录](https://seed.bytedance.com/en/blog_list/foundation)则列机构 Blog 为 Dec24。另有[Lean 社区同题公开归档](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Seed.20Prover.201.2E5.20proves.2011.20.2F.2012.20Putnam.202025.20in.209.20hours.html)：v1 作者 Zeyu Zheng 在 12-19 已链接发布消息，社区同日引用第 9 页、讨论相同 Putnam/Fate/CombiBench 核心，合著者 Zheng Yuan 同日纠正开源及形式化评估的误读。原 #announce 直链只返回 Zulip 通用页面，不补造原帖内容/秒级戳；归档互动与同核心已明显早于 Dec22，不能把 arXiv 或 Dec24 Blog 当首次正文。若拟称 Dec22 实质修订，须给精确相同命题差额，不重读证明合集或按科学应用标签关。
- [Xiaomi Miloco exact v1](https://arxiv.org/abs/2512.17436v1) 已实读完整题摘与唯一 v1 提交及 v2 提交信号；[官方作者 README](https://github.com/XiaoMi/xiaomi-mimo-vl-miloco/blob/main/README.md)明确区分 11-14 权重和 12-22 技术报告。早发权重不自动否定本次正文新增，v2 的 12-22 提交也不代公开；拟采报告必须说明预算门控或迁移反例是否有具体证据，不能由 smart-home 场景更好或 SFT+GRPO 借用直接准入。
- [Canon Layers exact v1](https://arxiv.org/abs/2512.17351v1) 的完整题摘与 [NeurIPS 正式原件](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3c4141c12660ad3625eb4ae845e0a6f9-Abstract-Conference.html)同作者、同题、同核心 synthetic/pretrain 与跨架构邻域信息流；[作者本页](https://physics.allen-zhu.com/part-4-architecture-design/part-4-1)还实际列同正文的 SSRN v2.0 Dec9 更新，早于本窗，不由已确认的 Dec22 arXiv 上架重复计首发；公开记录所述新版实质变化另看其实际事件，不补本窗。
- [MiniMax 官方模型发布台账](https://platform.minimax.io/docs/release-notes/models)实见 2025-12-22 的 M2.1 发布项，核心仅为多语言代码与代码重构定位；不含改变机制、兼容性或独立评价的约束，发布事件不准入。旧已核 Dec23 的 Blog 不是此 Dec22 模型/API 台账。两者均不授 Octo/VIBE 精确条件或初卡当日公开；保精确初卡版本/可核公开事件缺口，不能因台账证实模型发布即合并发布日期或删除有效负侧。
- [OpenAI Dec22 Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)实读 Your Year 核心：消费端、可选、分批开放，已有 Memory 和 Reference Chat History 等是条件；[FAQ](https://help.openai.com/en/articles/20001042)只给当前可回读对话/数据控制，不授内部新状态机制。代表性不准入，非此来源全部检查。另 [Anthropic 机构原文](https://www.anthropic.com/research/vibe-physics)标 2026-03-23，所连 [arXiv:2601.02484](https://arxiv.org/abs/2601.02484)的完整题摘实际是高能物理因子分解，2026-01-05 提交不替公开，稿面 Dec22 也不授此日；范围外关，不由此抹去主 Research 历史缺段。

## R9. 第二批实际证据、覆盖和 PRE 意见

实际对读[作者 §7](REPAIR_20261121.md#7-第二批机制实证边界与逐字拟稿)、以下必要 exact-v1 机制/反侧、当前 owner 和拟插位两侧。两处可按原拟稿；两处待实际验证窄措辞。均无实际写入判断。

- **17073，6，INFER-TENSORRT-LLM [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)**：[§3.2、§4.1–4.4 / Fig8 与 Table2](https://arxiv.org/html/2512.17073v1#S4.SS4)证据支持在已选 Top-k 内用路由权重决定哪些低位专家载入额外残差；不同模型手设 rank 和 n，INT2 的质量损失、rank/bandwidth 权衡与硬件场景边界必须保留。不能由较平坦模型的局部 (n) 消融推跨模型独立因果，GPU-only 仅记录 H100/DDR 场景，NDP 不称实机。现有前段低秩共享子空间/静态聚簇、后段 Compute Error vs Routing Mediator 均保持，新增的是在线残差载入不是校准路线。拟稿局部换成“所测较平坦的模型多补时恢复更明显，不外推单一阈值/rank”；等待改句读回。
- **17250，6，MULTIMODAL-EMBODIED-VLA [Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)**：[§5.1–3 / §6](https://arxiv.org/html/2512.17250v1#S5.SS2)为 TD-MPC2 仿真、非题名所暗示的部署 MLLM 系统；核配对 action/预测 latent、低误差残差、大误差清未执行队列及实况重规划。调用与步均延迟下降伴回报退，静态不修正消融更差；非主动安全、延迟保证或可逆。现有 SENTINEL 依时间丢弃过期 slot 与 residual，下一段后训练调 chunk 尾部；增量是未来状态与 action 成对的消费资格，不代 Ch25 的预测或低层控制授权。原逐字拟稿通过。
- **17264，7，AGENT-RAG [Ch76](../../../../../books/part-07-agent/76-rag.md)**：[§3.2–3.3 / §5.2–5.5](https://arxiv.org/html/2512.17264v1#S3.SS3)在 Recall@5 0.9 操作点检验分区读放大/顺序 hops，根上层递归形成，按层并行批访问，限制的是依赖轮次而非同层 fan-out/性能上界。实测 5/10/46 节点小至 1B 大至 8B 与 1024B 模拟分开，失败基线、重实现和密度经验折点均不能外推。前侧 HPC 的广播 fan-out 与下一侧 synopsis 挑查询配置均不覆盖构建层级，局部误剪和版本/失配回退贯穿；不从 ANN recall 推下游答案。原逐字拟稿通过。
- **17320，5 + 纠错必要域，PLATFORM-SECURITY [Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md#concept-level-suppression-不等于参数擦除)**：[v1 §4.3/§5](https://arxiv.org/html/2512.17320v1#S5)有限五域五方法，目标残留与非目标相似生成损伤、费用与偏见不在同分母；within-task 近邻和方法依赖的偏见仅局部，机制未证。只读防御性评价摘要/总结果，不取可操作测试提示。Chapter 当前 Concept-level 首段与 UniForget 明确行为抑制不等参数擦除、检测代理不等法律或训练成员真值、目标测试/相似合法生成/总体质量分列。该采用命题实际已有覆盖，不要重复写；局部偏见差异留日报证据，不能外推。
- **17875，6 + 测量纠错必要域，PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)**：[§4–7 和 Appendix A](https://arxiv.org/html/2512.17875v1#S5)分抽样、标记和编码三压力；九模型、相对深度/对应、配对检验及 MME 比较足以否定单一渲染给确定排行，不授全部任务。MME 控制只参与抽样与 JPEG，不是同一标记干预；编码实测图是 BLINK 相对深度。现有文本 paraphrase invariance→新视觉输入测量身份→旧 IID 到部署漂移，位置通顺；稿待明确 MME 限定后通过。
- **17909，6，MULTIMODAL-REPRESENTATION [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#按消费者分配信息与容量)**：[§3.2–3.3、§5.1/5.4、Tables4/6](https://arxiv.org/html/2512.17909v1#S5.SS4)显示先压紧语义 latent 与像素细节约束是两个职责；S-VAE 重建退却生成/编辑升，直接高维加细节重建升却 GenEval 退，32/96c 和不同 encoder 的编辑/质量方向也不整齐。现 Ch23 §按消费者…实际分别写通道/空间、重建/理解/生成身份，388 行明确扩大瓶颈重建及理解升却可生成失效，邻节还定义 prior 邻域、验证与独立 fallback。该具体采用命题已有覆盖；不加一段只重复容量决策。

## R10. 第二批实际 POST

已先读回作者 §7 两处修正：17073 只称所测模型内增加补偿数恢复更明显，不能跨模型沿用条件；17875 明写 MME 只比较抽样/编码而非同一标记干预；四处 PRE 均通过。作者实际保存并自读后，与当前四书逐字检对，各匹配唯一完整段，旁边两侧正文及原 marker 未被吞改。

| 实际位置 | 窄验结果 |
| --- | --- |
| [Ch26 Action Chunk](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk-是控制闭环的时间契约)，2987 行 | 在 SENTINEL 时间过期后加观测与预测的队列身份，独立中断权不变，后侧两阶段 tail 训练不被冒作在线修正。 |
| [Ch49 MoE Quantization](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)，2790 行 | 原共享子空间块正常闭合，新增已选路由后的条件残差与保守回退，和下段 compute/route 误差分解不混。 |
| [Ch66 Channel/Invariance](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，2365 行 | 从文本改述到目标坐标不变的视觉输入，再到部署漂移；保仅样本/编码的语义对照，无跨任务认证。 |
| [Ch76 构建与刷新](../../../../../books/part-07-agent/76-rag.md#构建与刷新优化不能替代查询质量验收)，217 行 | 原 HPC 广播与角色配置保留，新段只改层级/依赖轮次，后侧 per-query synopsis 仍单独承担读时选择。 |

实际四文件限定工作树各 2 行新增 / 0 删除（段+分隔空行），限定 `git diff --check` 无输出。R7 + R10 本轮八处已实际 POST；GLM 为旧实际整合复用，第二批两项已覆盖不写。未写书、未动 cached、无待核已保存书段，日报仍在进行中。

## R11. 跨日包络与具名早稿检查

核作者 §6 的五个精确 DOI 各自原登记，复算唯一 v1 Submitted 对应公告最早均为 12-22 01:00Z，下界与实际 `registered` 的完整区间跨 BJT 日。已实读五项 exact-v1 完整题摘，另对有具体线索的 VISTA 打开已索引的公开原 PDF。以下仅属日期隔离，非已入候选、非证据完成或断言窗外精确日期。

| exact v1 | UTC 登记最晚界 | 潜力与精确重开 |
| --- | --- | --- |
| [20662](https://arxiv.org/abs/2512.20662v1) | 12-25 02:12:24.000 | 多要求遗漏、简单推理的 greedy 对照与 200 轮测试是不同对象；仅局部 context/decoding 反侧待核。需对应 v1 官方日期，不能由该试验推普遍鲁棒。 |
| [20664](https://arxiv.org/abs/2512.20664v1) | 12-25 02:12:27.000 | 独立于生成置信的 structural gate 有替代设计潜力；只披露特定诊断集，不是事实判决的普遍保证。需匹配事件公日。 |
| [20666](https://arxiv.org/abs/2512.20666v1) | 12-25 02:12:29.000 | 官方 exact v1 名为 Dominating vs. Dominated: Generative Collapse in Diffusion Models，不同于 DataCite 现题。多概念不平衡与头间分布、数据多样性有具体机制线索；首发/重要修订独立，不能用当前题目或 v2 回填。 |
| [22175](https://arxiv.org/abs/2512.22175v1) | 12-30 03:04:34.000 | 对条件注入区间作干预，区分运动保真与外观编辑，改变去噪阶段的资源/调整选择；未核准实验边界。需原 v1 公告或直接作者正文提供日期。 |
| [22183](https://arxiv.org/abs/2512.22183v1) | 12-30 03:04:45.000 | VISTA 将视觉感知与推理分责、在受控接口训练，存在[同核心 ICLR 2026 原 PDF](https://openreview.net/pdf/2893d25c2c2e312c0781097170a2b21c8c26d296.pdf)的早稿信号；已可读的原 PDF 不提供精确公开日，不能用通用议程或索引年龄替代。若需重开，要正文可访问日期与版本增量，不重试受限 forum/API。 |

另 [19027 作者公开页](https://www.alignmentforum.org/posts/whkMnqFWKsBm7Gyd7/recontextualization-mitigates-specification-gaming-without)实见同题、作者和 2025-10-14 日期；没有重开机制实施层。该早稿及 Dec23 BJT arXiv 包络均不支持把旧 Ch31 条件提案写进本日，不改其他版本或他日文件。

## R12. 标准组独立逐项复核

对[作者 §8 标准组](REPAIR_20261121.md#8-其余在窗家族的必要证据)首 46 行用 [官方 Atom](https://export.arxiv.org/api/query)单次按精确 `id_list=2512.<ID>v1`/max_results=50 拉取一页，获 46/46 个不同 exact v1；实读 46 个完整题摘及有用 comment。逐项用 R2/R6 同样的精确 DOI 记录对读作者表：`arxiv.content/findable` 和唯一 v1 Submitted、registered 均匹配，0 日期/混版差异；Atom Published 在此只作 v1 提交的身份对读。登记页为 985 唯一导航，不是候选计数。后加入 17259/17592 已各复算精确 DOI，连同精确 v1 和 PDF 条件，见下。逐条读作者的实际原件位置、必要六要素及具体边界；用以下原件检查影响准入/采用的主张、关键对照和反侧。仅本组拟入选材料，不称整目录 985 个逐篇审阅或复现实验。

- **须纠正旧稿关系**：[17344 v1 的公开 admin note](https://arxiv.org/abs/2512.17344v1)明指[2507.18076v1](https://arxiv.org/abs/2507.18076v1)，同作者已有 gradient-aligned LoRA 与 BOFT 混合、unitary 目标，不能当本次新机制；§IV Table V 仅验多语言数据清洗的局部变化。旧家族 v2 的 Dec19 是提交，不能替现事件。 [17435 v1](https://arxiv.org/abs/2512.17435v1)亦有指向 [2024 ImagineNav](https://arxiv.org/abs/2410.09874) 的官方 overlap note；旧稿已提 imagined view + VLM 决策，本轮只核新多候选/稀密观察记忆或实证设计差额。二者均非撤回通知，不按 overlap 字样机械剔除。 [17900 v1](https://arxiv.org/abs/2512.17900v1)的[作者仓库 README 原件](https://raw.githubusercontent.com/Von31/MAGNet-code/main/README.md)在 Planned Timeline 里以完成项记 Dec3 paper release；[作者博客](https://people.eecs.berkeley.edu/~vongani_maluleke/blogs/blog-magnet.html)明有同一按角色/时间独立去噪与动作离散化机制，仅年级。此为具体早稿信号，不把博客或登记均改称 Dec3 首发，不径入本日首次；新差需独证。
- **评价纠错/反证直接核**：17079 exact v1 §3–4 核 150 steps、同终局 reward 及单错合成，24% vs19% 不授有限样本显著性；17083 Table3 原 F1、分段密度、purity 和 periodic baseline 是不同信号；17325 Table7 的 N=24 排名/概率差异不显著，不采用全架构理论承诺。17387 §5/Table1 的 strict 与 soft 是不同任务分母，摘要 strict 数值范围与全表不同，故不复制范围；17419 Tables2–3 的阶段丢失与多语言容器成功率不能授仓库全覆盖/行为真值；17495 Table7 的拒答改善不是拒答即事实，且拒答与 IoU 枚举独立。17562 配对原声 versus 单一降噪、500 条/四模型的 semWER 非临床安全；17776 的 728 标注仅两份报告，隐式已正确分类的 131 个证据匹配不是全部 claim 效果；17907 score/LPIPS 是越过单一静态表示的候选排序，不证明真实物理接触或控制。保留各条件，未采用跨配置/精确通用收益。
- **剩余机制层实际检查**：17012 Tables4–5 的 latent/几何 vs 在线 teacher、17040 Table3 的旋转与平移条件分工、17052 FSA/FCA 只是按观测调用前缀提出工具、17091 Table2 的 50 episode 非训练重复、17102 AppWorld 两任务训练与带库反侧、17108 Table3 多端共用与质量回退、17109 Table8 局部效率反退、17121 否定/肯定检索正负对立、17164 双侧扩展与单侧基线、17178 ABE-CLIP 的不同评测、17189 Fig3 的 250 条模型判断、17194 两阶段排名/QA、17206 Table3 探索指标有不同方向；均不借其场景/规模把性能提升当成立或泛化。17121/17189 只采用模型检索/解码及评价接口，不用临床结论或开放 AI for Science。
- **其余必要证据**：17220 silver alignment 非真实引用；17221 no merge/Fisher/学习系数对照只授指定接口；17227 Table10 从同冷启动对奖励；17229 单条 1fps 轨迹并非实时全帧；17253 Table2 的视频观察非实机控制；17267 模型换代重新校准与小样本；17270 Thm3.4 的共享条件分布及误差前提；17298 受限重算开销和训练无关搜索仍收费；17303 中层引导统计不外推其他模型；17306/17312 冷启动和工具奖励局部反侧；17385 每题 128 候选不省总费；17532 表中退化/推理长度不同目标；17568 同一 3D 坐标与可达逆解不保轨迹安全；17601 冻结大模型还须选头/读出；17648 实为 normalized erasure/RTF 和修订接纳；17738 Tower 基线不一定跟随指南；17846 八 seed 但本法与 OGBench 原基线训练步、checkpoint 和 episode 口径不同；17851 可访问 cross-attention 才能施加局部位置代价；17873 固定迭代下谱变换非一般生成质量证书。AAAI 的 17194/17298/17532 排程/接收非正文，正式卷在 2026；17568 IEEE 与 17648 EMNLP 正式亦后发，均不倒填该日。
- **新增两项与 PDF 差额**：17259 已在 R4 判为题摘不能授协议有效；现 actual [exact PDF](https://arxiv.org/pdf/2512.17259v1)有 §Method/Results 定义和 Table1，但 21.8→11.9 秒及 9.2 秒/0.09 与叙述部分改善、处置/FPR 数不合。5 分仅支持审计回执、语义判定、执行处置是三个测量对象，不采任何比率或安全认证，不查操作性测试。17592 的 [exact v1](https://arxiv.org/abs/2512.17592v1)日期原字段 12-19 13:59:46Z → 12-22 02:48:14.000Z（精确 arxiv.content/findable），§5.2 冻结模型 stitching 证域内与域外方向不同、联合数据与联邦仍强，不授保密/临床。17474 [exact PDF](https://arxiv.org/pdf/2512.17474v1) Table4/5 的 paired GPT-4o WER 改善 7.36pt 为重度 279 条，不推广全样本/临床，当前作者窄写可过。三个差额可按各自窄 5 分处置，不能作同角色收益保证。

标准组现阶段唯一要求特殊处理的是有明确旧稿、早发或实际必要 owner 差额的受影响项；均已直告作者，未把剩余标准项扩展为全文或附件队列。候选总数、这些处置与整份稿的一致性待真实稿检查。

## R13. 标题补检、异版结算和第九处实际 POST

- 对 [作者 §9](REPAIR_20261121.md#9-标题补检异版改判及最后的受影响域)的十二分类标题补检，月目录只提供 2512.16925–17909 的相关题名与身份；AI/LG/CV 实际第二页，不据月目录赋公告日，也不把分类计数当唯一条目。新增 AR 题名 [Torrent exact v1](https://arxiv.org/abs/2512.17589v1) 实核完整题摘与 §III-A/D、§IV-C–F：[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2512.17589) `arxiv.content / findable / registered=2025-12-22T02:48:10.000Z`，v1 Submitted `2025-12-19T13:57:25Z`，公告包络下界 12-22 01Z。点对点 AXI 路由器不改 multicast，端点设置及逐跳存转/复制是片上替代；不优化的链有多跑反侧，串行设置随目的端数上升，Versal VPK180 只有一个完整算核，来自 DeepSeek-V3 的算测并非完整 Transformer 或跨机，布局变换与复制共同影响倍率。接受 2+1+2=5，仅报告。
- 17344 的旧家族已有混合、unitary 机制和 XNLI/FLORES 32-shot；新稿轻度正字扰动、单骨干递进清洗和混合预算不能分离过滤与适配机制，也不足以改具体选型。认可不入选，保原始反侧。17900 官方作者仓库的 Dec3 完成声明是具体早稿信号，不能代有日期的可读公开正文；当前也没有与早稿相比的当窗实质差额。认可从当窗首次候选隔离，仅保需要的公开快照或当窗明确修订；不是断言 Dec3 正文已定日。
- [ImagineNav++ 精确 v1](https://arxiv.org/html/2512.17435v1)与[旧 exact v1](https://arxiv.org/html/2410.09874v1) §3/ICLR 2025 相比，后者已有生成/比较视点提案与低层控制。新版本 §III-C/D、§IV-G Table V 给出相邻观察相似度分段、实际中轴帧与回看年龄分层。HM3D 不带历史/全历史 SR 均为 56（SPL 不同）；统一/分龄 SR 65/67，平均 58.3/21.8 帧。不是等帧数比较、远期无固定上限，不把生成观察或成功率当真实定位证书。接受同原家族 `SF-2024-ARXIV-2410-09874` 的当窗重要修订，不重复评分。PRE 将「近处/远处」改成「近期/远期」后，作者已真实保存并全文读回该段和两侧；我独立读磁盘 [Ch26:106](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L106) NavForesee→新增→D3D-VLP，逐字匹配 §9 PRE，单一材料标记；限定 `git diff --check` 返回 0。此处与 Ch26 本日 17250 插位及同章他人变更独立，未将其归本次写入。POST 通过。
- 17052 对读 [Ch78 AutoTool 与 Discovery Frontier](../../../../../books/part-07-agent/78-tool-calling.md#L423) 的真实段落：前者接收已执行调用前缀、依赖与当前状态产生后继提案；后者支持候选集合随尝试修订，执行权限独立。动态 trace shortlist 不是旧静态 hyperedge；已有覆盖理由是前述两项长期接口，而不是三者名义上都属工具检索。保本论文离线对照，不新增共享书段。

## R14. 实际六部分 DAY 通过，待作者完成态与 FINAL

本日同一独核者从磁盘逐节读完 [实际日报](../../23/README.md) 376 行（初读 `9895a13ecc73696aceb133dcfafdad420e4e5900`），将受影响差额反馈作者；当前保存稿 `01fc1d26f45838ceb00565a8684c86990da45353` 的四处修正已从磁盘再核。针对旧稿恢复只复用实际记录，不用旧结论、旧作者或 root 裁决代本次 DAY。

1. **结论与窗。** 保持原小时窗口、真实冻结档及启动时唯一完整 GLM 行（日期、分数、标题、URL 及整行）；新增仅 BJT 2025-12-22。当前逐项审毕 58 个家族，57 个本轮新增事件纳入（其中 1 个同家族重要修订），另 1 个启动即有 GLM；九处本轮整合落在八章、三项已有覆盖、45 项仅报告。旧 GLM Ch75 不是本轮新书段。
2. **来源覆盖。** 实看 §2 的 14 个每日 ID、具名 OpenReview 触发及会议/机构事件原入口；对照作者 §2/5/6/9 与 R2/R8/R11/R13，官方 Atom 两主题组 48/48、44/44 合规，限定十二分类目录相关标题的停止与 985 个登记身份的一页去重都只授该范围。正控 Map2Video 有效落窗但不准入，邻批 Remoe 等实核不入本日。代表性范围/局部增量排除抽检覆盖 Map2Video、Lang2Manip、17065 XLM、17616、常见局部系统基准；早稿与同题机制、机构发布强弱与纠错/安全信号按 R4/R6/R8/R11–R13 定点处理。没有全量重读旧 227 个题摘、42 个必要局部、全月分类、每周组或宽登记的逐项 Methods。七家机构历史缺段仍标受阻；OpenReview forum/API 的明确停止仍有效，无替路重试或委派。
3. **候选与判断。** 冻结基线未改，原始空候选表不是冻结对象。实数 58 个唯一候选，表与 §4 的同题同 URL 一一对应。标准组 48 条原始记录中 17344/17900 分别按证据不足以改变选择/确切早稿信号改判，17435 用同家族修订不重复评分；其余标准分数与实际记录逐一比对一致，另十条已分批复核及后来补的 Torrent。57 个新行日期均为 12-22，同身份的完整区间与具体早发分责已核；不能把提交和登记分别改称官方实际时刻。没有重复 family 或把终态保留变候选。
4. **证据与知识整合。** 实读 58 个候选对应正文、旧四段冻结证据保持为完整连续原块并标历史范围、同题 GLM 差额和书稿位置。17102 的 early draft 把带库方向说反，现依 [v1 §4.4 Table2](https://arxiv.org/html/2512.17102v1)写带库 SGC 增、测试步数/token 降，同时未训练组 TGC 30.7 对空库 34.7；作者原记录同步已读。17474 只写重度配对 GPT-4o WER 7.36 个百分点及轻度反侧，17648 的 BLEU 标记已修。实际书稿 POST 是 R7/R10/R13 九处，既有覆盖为 Ch78/Ch72/Ch23 的具体命题而非主题；旧 GLM POST 按 R3 复用。未运行外部实现、操作性安全内容或声称复现/生产承诺。
5. **缺口与下一步。** 当前普通研究待办已闭；外部材料按事件分别隔离。除 R11 五个登记在未来的跨日区间，还独核五个登记已在窗、v1 下界更早的 DOI：16928 下界 12-02 01Z，16970/16975/16978/17796 下界 12-19 01Z；findable 原上界依次是 12-22 `02:32:53.000Z / 02:33:51.000Z / 02:33:58.000Z / 02:34:03.000Z / 02:53:02.000Z`。第三方 AniX 12-22 推荐不是稳定的 exact v1 公告；Dion2 项目说明和后发/现态 InfoTok、LongShOTBench 作者页不是 2025 正文日。[Vidarc exact v1](https://arxiv.org/abs/2512.17661v1) Submitted Dec19 15:04:24Z，精确 DOI findable 12-22 02:49:54.000Z；另有[同题匿名评审正文线索](https://openreview.net/pdf/b6ebd3124a61d8dfba2342153bc18da637196e92.pdf)首屏可识别同一缓存式反馈/逆动力学核心，首次可见日未明；只检既有公开索引，不去论坛或 API。MiniMax 卡时点、机构缺段、受限制原件与已知窗外材料均不支撑候选/书稿/覆盖保证，重开条件明确；窗外不阻塞本日。
6. **复核与实测。** 当前读稿正确区分旧撤销 DAY、历史实际书稿与本轮唯一独核。对本日实际稿运行当前 V3 通过；58 行/标题逐字、本地路径、冻结哈希、限定 `git diff --check` 通过。作者仍须实际保存完成态、从磁盘全文自读并提供当前 V3/引用/限定 diff；此 DAY 是日级语义通过，不是预签终稿，也不是 root 已机械交账。

## R15. 同一独核者实际完成态 FINAL 通过

[作者 §10](REPAIR_20261121.md#10-作者实际完成态全文磁盘自读与-qa)记录 R14 之后真实保存和 1–126、127–247、248–376 行的全文磁盘自读，之后执行当前 V3、路径/锚点、原文、九段书稿与限定 diff 检查。独立从磁盘重新读取[实际完成态](../../23/README.md) 376 行，核到 Git blob `911f11a7ead8f1cd088726ef162f09c48c137231`。与 R14 通过的实际稿逐行对比，只变第 8、18、360、374、376 行：完成态、§1 去掉待日复核语、§5 保留项义务措辞、§6 同一独核者通过和实查记录。§2–4、§5 具名缺口及窗外处置、原窗口、冻结整块与启动 GLM 全行逐字未变。

复跑现行 V3 通过，58 个唯一家族表项与证据小标题同题同 URL，报告 34 处本地引用及锚点无缺失；限定 `git diff --check` 无输出。作者九段逐字拟稿均唯一出现在当前八章，Ch26 动作槽、Ch49、Ch66 的绝对行号有同章其他差异引起的平移，现场三处两侧仍同 R10；以实际段落为准。三项已有覆盖及旧 GLM 判定未变。外部保留和平台停止不用于正面证据、书稿或覆盖断言。无普通待审、待写或待核；实际 DAY 与 FINAL 均通过，无需作者为验收再保存。只改本复核档，交 root 做本日机械/State，未修改其他归属文件或 index。
