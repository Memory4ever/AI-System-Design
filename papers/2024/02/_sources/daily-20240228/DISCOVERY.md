# Daily 2024-02-28：发现与恢复记录

- 本作者只持有 `2024-02-28` 的 README 与同日 `_sources`。来源窗北京时间 `2024-02-27`，即 UTC `[2024-02-26T16:00:00Z, 2024-02-27T16:00:00Z)`；不回填、借用或改动其他报告日期。
- [同期 arXiv CS 原榜](https://web.archive.org/web/20240227052942id_/https://arxiv.org/list/cs/new)：本地 `/private/tmp/asd240102-boards/20240227-20240227052942.html`，SHA-256 `1c345e9297a7c12eec17e3f5d97eaff3ffc744b6b4a8500393a77f0db70d648c`。原文 `announced Tue, 27 Feb 24`；页首与页尾均 1–1206，page size 2000、无后页。New #1–611、Cross #612–687、Replace #688–1206；宽表只用于按主题查漏，不是逐篇队列。
- 精确版本与官方入口缓存：`/private/tmp/asd-20240228-author.YWI9vM0m/`。`<id>.abs` 或 `<id>.revabs` 是 arXiv 事件/版本历史，`<id>vN.html` 是精确正文；`.cdx` 与 `.replay` 分别是检索回包与实际历史原页，不将相互替代。文件可用性按下文具体记录，不把缓存名当证据。

<a id="screen-first"></a>

## 首批准入校准

| 榜内身份 | 作者首轮题摘判断 |
| --- | --- |
| #48 `2402.15627` MegaScale | 看同设施的综合 MFU 与持续有效训练是否分别测量；跨 rank 诊断不是单机异常计数。 |
| #75 `2402.15678` Minions | 投票只选 proposal，另有基于实际验证的长度选择与解耦队列；不把投票当提交。 |
| #306 `2402.16141` PeriodicLoRA | 稳定性和阶段内/累计 rank 的差额值得核，周期合并并非首创，须对读 ReLoRA。 |
| #512 `2402.16617` CEPE | 冻结 decoder 的普通局部输入与独立外部块的 cross-attention 路径分开；核内存分母和退化。 |
| #578 `2402.16788` Hessian/Adam | 同全局谱而不同块构造与无注意力 MLP 反例用于区分替代解释；不从标题取得普适性。 |
| #4 `2402.15515`、#307 `2402.16142` | 实读题摘；前者为临床既有风险因素与数据可得性地图，后者为领域应用综述，均不提供本主线设计增量。 |
| #408 `2402.16363` LLM-Viewer | 虽含综述，存在带设备观察的 roofline 工具，应查工具证据而非按「综述」过滤。 |

主会话（非本日报作者）已独立重算 611/76/519 和尾项 #1206，核以上八项完整题摘并同意准入边界。#408 只核设备观察/预测误差与代价；#75 必须分 target verify 与性能归因；#512 对读 Ch45 XC-Cache。此校准不代替完整证据、Books 或整日复核。

<a id="books-pre"></a>

## 两处 Books 逐字 PRE

仅提议，不修改书稿或既有暂存。分别在下述直邻之间**插入**一段；两侧一个字不替换。

**Ch30 `TRAIN-LORA`，[Rank 与 target modules](../../../../../books/part-04-training-system/30-lora.md#rank-与-target-modules-决定更新空间)，L198→L200。** 前文 L198 是「Rank 也不等于任务“本质维度”的直接测量。训练成功只说明该配置足以形成某个有用 update，不证明所有任务更新都严格低秩。」后文 L200 以「少量标签也不能单独决定 adapter 必须更窄」起，接固定模块和固定 rank 的 DINOv3 对照。原件 [PeriodicLoRA §3.2](https://arxiv.org/html/2402.16141v1#S3.SS2)、[表 1](https://arxiv.org/html/2402.16141v1#S4.T1)、[§5.2](https://arxiv.org/html/2402.16141v1#S5.SS2)；与较早的 [ReLoRA](https://arxiv.org/abs/2307.05695v1) 分其采用场景，不重报通用机制首创。

> 每阶段可训练的 rank 与整个训练累计写回的 rank 也不是一回事。若一阶段只训练 rank 为 `r` 的 `BA`，结束后把增量合入基座并重新初始化因子，下一阶段读的是已更新的基座。累计增量是各阶段低秩增量之和，有机会超出 `r`；若方向重合，rank 未必增加。这类合并重启不等价于一次训练同样大 rank 的 adapter。[在 SFT 的受限对照](https://arxiv.org/html/2402.16141v1#S4.T1)中，同 rank 的部分任务改善，另一些没有；过于激进的重置也可能使训练不稳。比较时应同时计入阶段长度、合并成本与恢复所需的基座和训练状态；需要在原基座上独立加载一个固定 rank 的 adapter，或短训练预算下重启不稳时，保留普通 LoRA。

**Ch28 `TRAIN-PRETRAINING`，[AdamW 正文](../../../../../books/part-04-training-system/28-pretraining.md)，L503→L505。** 前文 L503 区分历史梯度平方、精确 Hessian 和完整 optimizer state；后文 L505 以「若逐参数保存两份统计已成为内存约束，可改用另一种归一化，而不是把 `v` 搬到别处」起，接 AdamS。原件 [v1 §2.4](https://arxiv.org/html/2402.16788v1#S2.SS4)、[§3.3 Proposition 1/Theorem 1/2](https://arxiv.org/html/2402.16788v1#S3.SS3)。

> 标量学习率何时吃亏，也不只由全局 Hessian 的谱决定。不同参数块即使各自条件良好，曲率尺度仍可能相差很大；全局步长要顾及最陡方向，其他块就可能推进很慢。[受限的正定块对角二次问题](https://arxiv.org/html/2402.16788v1#S3.SS3)中，允许每块选步长时，界取决于各块自身最坏的条件数，而非所有块混在一起的条件数。无 attention 的受控 MLP 也出现了随块异质性加剧而扩大的 Adam 与 SGD 差距，但这不是对真实 Transformer 的唯一归因。AdamW 的梯度平方统计不是精确曲率，论文对特殊 Adam 变体的界也不替代实际调参。是否增加分组或自适应状态，应按同数据与预算比较收敛和全程成本；块尺度接近或简单优化器已经达标时，继续保留它。

<a id="books-post"></a>

## 实际 Books 处置

- Ch28：主会话对读 §2.4/§3.3 Proposition 1、Theorem 1 及实际直邻，仅批准本段。落点 [Ch28 L505](../../../../../books/part-04-training-system/28-pretraining.md)，实文明确「若各块可分别使用已知的合适步长」。作者重读 L503 AdamW 矩状态、L505 实段、L507 AdamS 归一化，原邻段及 Ch28/Ch30 暂存条目不变；实际写后待独立复核。
- Ch30：主会话与作者均定位 [从因子梯度回到有效权重更新](../../../../../books/part-04-training-system/30-lora.md#从因子梯度回到有效权重更新) L555 已有阶段 fold/reset、累计 rank 可增与重叠/抵消、非全量轨迹及状态与成本。L559 明确另一条保持当前权重并切坐标的路径。原 PRE 留作记录，不采、不改书；PLoRA 首版的 rank 8 ARC-c 37.5 对 37.8，与 §5.2 的 rank 8 零 momentum 重置失稳留日报，不重报 ReLoRA 已有阶内/累计机制。
- CEPE：Ch45 XC-Cache L243 明载独立编码、末层表示不同于逐层 KV、decoder 的 self-attention 与新 cross-attention 的分工。CEPE 的 256-token 双向分块、冻结基础 decoder 及长窗/短窗对照仍是论文设定；不把分块等同于降低单层对 encoder 材料的遍历，也不写第二份通用接口。

<a id="source-stops"></a>

## 来源实取边界

UTC 2024-02-24～03-01 按官方原路径定点查询 CDX 状态 200；按直接正文/最近快照止，不扫全年目录、不绕过站点限制。OpenAI `.replay` 的 Research 两侧各 21 条规范化路径；Blog 两侧各 21；各自路径无差。Anthropic `/research` 在该 CDX 区间无 200，`/news` 02-29T12:12:08Z 快照可读，64 个 `/news/` 子路径，Feb 16 与 Mar 4 之间不能推全量无发布。Qwen RSS 44 个可解析日期，UTC 左界最近 02-04T05:33、右界最近 03-28T03:31:44；OpenAI RSS 1,444 条，UTC 左界最近 02-15T08:00、右界 03-05T08:00，各自在本窗 0。

DeepMind Publications p5 最低到 02-29；p6 经 02-29、02-27 Set Learning、02-26 三项至 02-25，Genie 仅定点去重到 02-26 原榜 #281，不移动。Google Research 二月 Blog 实读最晚条目为 02-22；现行 Publications 是近期条目，不是同期快照。Meta 现行 Publications HTTP 200 只返回 45 bytes 的不可用提示，不把状态码当有效列表。Seed 官方年度调用 `article_type=1/2, publish_year=2024, order_desc=true, count=20` 的原生 token 0→20→40 到 `has_more=false`；声明 52/43，实际 0/2，窗内 0 但分母不一致。DeepSeek-Coder、DeepSeek-LLM、DeepSeek-MoE 与 PaddlePaddle/ERNIE 四项定点 GitHub 历史只覆盖所列仓的默认分支，返回空数组不是机构目录无材料。

Z.ai 现 Research 页日期可见至 2025-12-09，默认分支窗口查询有 6 条提交。按实际 merge 归并为 [#875](https://github.com/zai-org/ChatGLM3/pull/875) `04:00:37Z`（CPU 训练的权重精度兼容）、[#880](https://github.com/zai-org/ChatGLM3/pull/880) `04:56:18Z`（LangChain demo 输入历史整理）与 [#885](https://github.com/zai-org/ChatGLM3/pull/885) `12:02:18Z`（结束工具后的角色回归），三个固定 diff 均读。前两项仅说明该示例路径输入/兼容局限，不为整服务另立贡献或回填 #885 之前的修订时间。Moonshot Kimi 主博客原生 `time` 26 项，最早 2024-05-29；MiniMax 英文 18 个 `time` 最早 2025-10-27，中文入口重定向后 20 个日期最早 2025-01-15。DeepSeek 的更新归档正文最早显式日期 2024-05-17，现站没有到本窗的回翻证据；文心旧页 899 bytes，无研究链接。

<a id="date-holds"></a>

### 具名日期与隔离项

| 线索 | 主证据与恢复条件 |
| --- | --- |
| DeepMind Set Learning / Genie | [Set Learning 卡](https://deepmind.google/research/publications/46131/)虽标 02-27，但所链 [2307.02245 历史](https://arxiv.org/abs/2307.02245) v1 2023-07、v4 最迟是 02-12 提交，找不到当窗新增正文。Genie 在 [02-26 官方原榜 #281](https://web.archive.org/web/20240226023457id_/https://arxiv.org/list/cs/new#item281)；同一 v1 不再次计入。 |
| DeepMind 02-26 邻界三项 | [Pairwise density](https://deepmind.google/research/publications/64513/)卡仅标日，所链 [TMLR PDF](https://openreview.net/pdf?id=YH3oERVYjF)的会刊标记只到 02/2024；论坛进入 challenge，具名公开代码仓 API 403，未绕过。只有相应正式版本可定到北京 02-27，或取得可分离的本窗新增评测才重开。[Frozen Features](https://deepmind.google/research/publications/63200/)指 [2403.10519](https://arxiv.org/abs/2403.10519)，该 arXiv 稿为 3 月，缺当时不同原件。[Generative Classifiers](https://deepmind.google/research/publications/45424/)只同源指向既有 ICLR 条目，论坛遇验证；须取得同期明确新版本，不能因作者卡出现在邻界而回填。 |
| Meta MCAS | [卡片](https://ai.meta.com/datasets/mcas-dataset/)标题日期 02-27，正文为设备阵列几何、测得 transfer functions、模拟房间响应和数据用途；[下载入口](https://ai.meta.com/datasets/mcas-downloads/)没有可核的版本时间，[挑战数据说明](https://www.chimechallenge.org/challenges/chime8/task3/data)单列 MCAS 和有 Feb 15 日期的另一份录音集 MMCSG，不把两者并为一份或一个日期。未见在此窗确证的新训练机制、受控结果或可版本化技术变更；不入表。 |
| 小米 MiMo | 当前 [MiMo 研究站](https://mimo.xiaomi.com/)公开内容的最早可见条目是 2025-05-12，指定模型线不是 2024 研究入口。小米 Q1 发行公告 URL 本轮 403 后不重试；首开时间以批次中已有发行方记录为旁证，不把本轮 403 写成已读。 |

### Cross 首版归属

Cross 是频道可见证据，不单独证明全球首公开。使用 2024-02 当时 `America/New_York` 的 EST 公告日程（本批可复用 [arXiv 固定原件](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)），星期一 20:00 EST 给 UTC 02-27T01:00 的最早名义界。两份精确 v1 的登记对象均为 `findable`、登记方关系 ID `arxiv.content`，用 `registered`（不拿 `created` 代替），下述完整区间都在北京时间 02-27。`Updated` 不改名为实际公告时分秒：

| 栏位 | 唯一 v1 Submitted (UTC) | 相应 DOI registered (UTC) |
| --- | --- | --- |
| Cross #618 [2402.15602v1](https://arxiv.org/abs/2402.15602v1) | `2024-02-23T20:51:31Z` | [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2402.15602) `2024-02-27T05:08:27.000Z` |
| Cross #687 [2402.16830v1](https://arxiv.org/abs/2402.16830v1) | `2024-02-26T18:56:42Z` | [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2402.16830) `2024-02-27T08:27:23.000Z` |

<a id="screen-more"></a>

## 主题筛选与具名版本差分

原榜按训练/并行/显存/通信、投机/量化/性能稳定性、长上下文/压缩/检索、监督与偏好、Agent 路由、视听与通用生成等同义词取有信号题名，再读命中完整摘要；宽表只做主题查漏。只比较触发具体设计差额的修订及少量代表关闭，未把 519 项变更逐条变成审阅队列。安全项只作范围与排除，不提取可行动方法。

| 代表排除类型 | 原榜定位和理由 |
| --- | --- |
| 应用范围或综述 | #4 临床风险图谱与 #307 通用领域综述已由非作者抽检。#6 的 ChatGPT 词汇丰富度是局部描述，不能据此判断架构；#531 RepoAgent 只见针对仓库文档的依赖/更新工作流与文档评分，不从人偏爱文档授执行引擎能力。 |
| 仅把能力包装为工具或尚不迁移 | #15 AgentLite 题摘给任务分解/编排框架和示范，无能改变执行或责任边界的隔离对照；Cross #655 是具体录制/品控工具，无模型读出或可靠性差分；Cross #674 用预设 block encodings、故障容忍及输出测量假设讨论理论可能性，未得可与经典完整推理比的系统边界。 |
| 安全及领域范围 | #23/#82/#181/#233/#329/#550 只按原题标注安全范围排除，不取构造或复现；#446 蛋白大模型不进研究主线；#406 中领域优化用途与可泛化方法难拆，本次不借图像子实验列入。 |
| 非首发/旧技术 | #12 只把 PCA-Bench 的新表与训练对照收入同一旧家族；当前作者页中的较后版信息不得回填。#386 只取联合权重压缩，非本报告主题的其他小节未提取。 |

正式入表的 Replace 按真实榜内编号固定：#798 `2305.08144` v2 PDF→v3 §4.6；#834 `2307.02031` v1→v2 表 V/VI；#845 `2307.12856` v3→v4 附录 K；#901 `2309.16354` v1→v2 §5.1/附 B；#915 `2310.04361` v1→v2 §3.5/5；#945 `2310.15213` v1→v2 附 L；#1016 `2312.10584` v1→v2 §2.1/3；#1040 `2401.04081` v1→v2 §3.3–3.4/表 3；#1126 `2402.09963` v1→v2 §5 定理 6；#1190 `2402.14740` v1→v2 §2.3 RLOO 公式；#1206 `2402.15506` v1→v2 ToolEval。最终逐项证据留在 README §4；PCA-Bench 是榜内 New 但同家族后稿，计修订不是首发。

定点关闭/未扩大：#898 `2309.13850` v2 新增合成 Gaussian MoE 数值示例，保原精确/过指定下的假定与速率，不会改变 Transformer routing；#994 `2311.13541` v3→v4 无独立表/实验差；#1105 `2402.05608` v1→v2 正文、图表不变；#1129 `2402.10207` v2→v3 现定点只到目标采样/伦理文字小改、表不变；#1132 `2402.10588` v1 已有 token energy，v2 细化几何说明，无新数值结论；#1134 `2402.10877` v2→v3 改叙述/限制，不据此补旧日期或改变因果设计条件；#1142 `2402.11592` v1→v2 正文与表同；#1153 `2402.12226` v1→v2 文案/引用变化不重报；#1158 `2402.12656` v1→v2 表 2 数值完全同，排版/笔误不当实验；#1168 `2402.13718` v2→v3 表不变，不把正文扩写当新基准；#1172 `2402.13929` v1→v2 已有主要设置/表同，MSE 失败条件的讨论不作为新实证。未承诺关闭无主题信号的其他 Replace。

#982 `2311.09101` v1→v2 定点对读表 2：包括 GPT-3.5 CoT/SV/SC 的同数准确率；添加校准术语/选模型的说明和局部失败样例，不把旧准确率、faithfulness 或 perplexity 指标记作全新的受控结果。

<a id="equation-reopen"></a>

### 两项公式纠错重开回执

主会话的父子差分核查发现两处原排除漏读了公式/定理条件；不是因为结果表增加而改判。作者以四份缓存 HTML 的 MathML `alttext` 对读以下精确位置；只重开两项，其余排除及既有日期不动。

| 原榜及版本 | 实质差异与新处置 |
| --- | --- |
| #1126 `2402.09963`，v2 提交 `2024-02-25T08:13:21Z`，02-27 原榜 Replace | [v1](https://arxiv.org/html/2402.09963v1#theorem6) `d\geq 12L` → [v2](https://arxiv.org/html/2402.09963v2#theorem6) `d>12L`。式 (16) 下界不变，v2 定理陈述排除等号端点，不证明端点不成立。重要修订、仅报告。 |
| #1190 `2402.14740`，v2 提交 `2024-02-26T18:26:25Z`，02-27 原榜 Replace | [v1](https://arxiv.org/html/2402.14740v1#S2.Ex1) `j\neq{k}` → [v2](https://arxiv.org/html/2402.14740v2#S2.Ex1) `j\neq{i}`，与逐样本排除当前回答的文字意图对齐。旧实验和 RLOO 机制不重报；重要修订，`TRAIN-GRPO` [现有 Ch33](../../../../../books/part-04-training-system/33-grpo.md#group-relative-gradient-不是独立样本均值) L1276 已覆盖，不写书。 |
