# Daily 2024-07-02：发现及日期证据

北京时间公开窗：`2024-07-01`，即 UTC 半开区间 `[2024-06-30T16:00:00Z, 2024-07-01T16:00:00Z)`。2026-12-02（北京时间）从当日原始目录、事件和精确论文版本独立重建；不使用 Catchup、旧 Weekly 或其他日的候选清单。未恢复的来源与未处理工作均不作零命中。

## arXiv：公告、边界与主题

- [存档 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240701&to=20240702&output=json) 单 URL、两 UTC 日期，不是归档论文数。`20240701002312` 回放仍标为 Friday, 28 June 2024；2024-07-01 03:26:28 UTC 后观察到同一 CDX digest `SBXE7BUK6IAUVMJIFX5GI45VOU7Z35PV`。实际读取 [10:35:13 快照](https://web.archive.org/web/20240701103513/https://arxiv.org/list/cs/new)及 [14:56:28 快照](https://web.archive.org/web/20240701145628/https://arxiv.org/list/cs/new)，三块标题均为 Monday, 1 July 2024：New 291/291、Cross 45/45、Replacement 215/215；共 551 个列表位置，已到页末。不将 551 个目录位置看成新家族或候选。
- [同周 arXiv 公告规则存档](https://web.archive.org/web/20240704195030/https://info.arxiv.org/help/availability.html) §Announcement Schedule、§A note about arXiv-id assignments、§2024 Holidays：周四 14:00 至周五 14:00 US Eastern 的通常批次为周日 20:00，最终 ID 到公告才分配；2024 年 7 月假期列 7 月 4 日，不列 6 月 30 日。`America/New_York` 当时 EDT，正常发榜界为 `2024-07-01T00:00:00Z`＝`2024-07-01 08:00` BJT；排队和 archive 捕获不等实际逐篇发布时间。7 月 1 日列表直接证明该公告批次，replacement 的旧 v1 不随此移动。
- DataCite [注册时间列表查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-06-30T16%3A00%3A00Z%20TO%202024-07-01T16%3A00%3A00Z%5D&page%5Bsize%5D=1000) 用 `client-id=arxiv.content`，请求第 1 页/1000、对返回按半开窗再过滤。另以末端 `15:59:59Z` 的计数请求返回 703 个跨学科 DOI 登记记录，非当日新论文数量；辅助恢复用。按 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api) 用 `registered`（`findable`）作上界，不用 `created`、`Available: 2024-06` 或日期精度不足的 `Issued: 2024` 作公开时刻。下表均为 client `arxiv.content`，状态 `findable`，DOI `10.48550/arxiv.<ID>` 精确匹配。提交若早于周四截点，不硬套这一路组合；用官方日公告核定。
- arXiv Atom [候选恢复](https://export.arxiv.org/api/query?search_query=%28cat%3Acs.CL%20OR%20cat%3Acs.LG%20OR%20cat%3Acs.DC%20OR%20cat%3Acs.AI%20OR%20cat%3Acs.CV%20OR%20cat%3Acs.RO%20OR%20cat%3Acs.AR%20OR%20cat%3Acs.PL%20OR%20cat%3Acs.OS%20OR%20cat%3Acs.PF%20OR%20cat%3Acs.IR%20OR%20cat%3Acs.MA%29%20AND%20submittedDate%3A%5B202406271800%20TO%20202406281759%5D&start=0&max_results=1) 核对查询口径和一个具名身份 MM-Instruct；`totalResults=270` 不是公告覆盖。只请求第一条用于端点/日期字段校验，实际发现以上述完整日公告为主。
- 在 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 任一分类的列表位置做相关题名浏览，以题名和摘要中的模型/长上下文、训练/数据/对齐、KV/GPU/runtime/并行/编译、视觉生成与世界模型/VLA、Agent/工具/RAG 和评价同义族补抓。第一轮语词命中 99 New、4 Cross、83 Replacement，不把通用 `training data` 等词命中自动纳入，也不以关键词否决清晰的新机制；另以标题/同义名复查，例如答案顺序、ManiWAV、ScaleBiO、BESTOW、LLaVolta、Universal Checkpointing。检视 #item1 起至 replacement 末尾的授权主题；跨分类只作线索，同一 arXiv ID 不重复计数。候选/对照正文仅按必要版本复查。

| arXiv v1 与原始 DOI | 唯一 `Submitted/v1`（UTC） | `registered`（UTC） |
| --- | --- | --- |
| [2406.19415](https://api.datacite.org/dois/10.48550/arxiv.2406.19415) | `2024-06-20T18:09:40Z` | `2024-07-01T01:24:01Z` |
| [2406.19464](https://api.datacite.org/dois/10.48550/arxiv.2406.19464) | `2024-06-27T18:06:38Z` | `2024-07-01T01:25:09Z` |
| [2406.19470](https://api.datacite.org/dois/10.48550/arxiv.2406.19470) | `2024-06-27T18:21:32Z` | `2024-07-01T01:25:17Z` |
| [2406.19501](https://api.datacite.org/dois/10.48550/arxiv.2406.19501) | `2024-06-27T19:28:43Z` | `2024-07-01T01:25:59Z` |
| [2406.19552](https://api.datacite.org/dois/10.48550/arxiv.2406.19552) | `2024-06-27T22:08:22Z` | `2024-07-01T01:27:09Z` |
| [2406.19593](https://api.datacite.org/dois/10.48550/arxiv.2406.19593) | `2024-06-28T01:14:43Z` | `2024-07-01T01:28:06Z` |
| [2406.19598](https://api.datacite.org/dois/10.48550/arxiv.2406.19598) | `2024-06-28T01:46:41Z` | `2024-07-01T01:28:13Z` |
| [2406.19668](https://api.datacite.org/dois/10.48550/arxiv.2406.19668) | `2024-06-28T05:38:32Z` | `2024-07-01T01:29:51Z` |
| [2406.19693](https://api.datacite.org/dois/10.48550/arxiv.2406.19693) | `2024-06-28T07:09:06Z` | `2024-07-01T01:30:26Z` |
| [2406.19707](https://api.datacite.org/dois/10.48550/arxiv.2406.19707) | `2024-06-28T07:41:26Z` | `2024-07-01T01:30:47Z` |
| [2406.19736](https://api.datacite.org/dois/10.48550/arxiv.2406.19736) | `2024-06-28T08:25:27Z` | `2024-07-01T01:31:28Z` |
| [2406.19741](https://api.datacite.org/dois/10.48550/arxiv.2406.19741) | `2024-06-28T08:28:38Z` | `2024-07-01T01:31:36Z` |
| [2406.19764](https://api.datacite.org/dois/10.48550/arxiv.2406.19764) | `2024-06-28T09:09:36Z` | `2024-07-01T01:32:08Z` |
| [2406.19774](https://api.datacite.org/dois/10.48550/arxiv.2406.19774) | `2024-06-28T09:23:40Z` | `2024-07-01T01:32:22Z` |
| [2406.19800](https://api.datacite.org/dois/10.48550/arxiv.2406.19800) | `2024-06-28T10:13:50Z` | `2024-07-01T01:32:58Z` |
| [2406.19905](https://api.datacite.org/dois/10.48550/arxiv.2406.19905) | `2024-06-28T13:20:17Z` | `2024-07-01T01:35:23Z` |
| [2406.19954](https://api.datacite.org/dois/10.48550/arxiv.2406.19954) | `2024-06-28T14:40:03Z` | `2024-07-01T01:36:31Z` |
| [2406.19972](https://api.datacite.org/dois/10.48550/arxiv.2406.19972) | `2024-06-28T15:00:46Z` | `2024-07-01T01:36:56Z` |
| [2406.19976](https://api.datacite.org/dois/10.48550/arxiv.2406.19976) | `2024-06-28T15:03:08Z` | `2024-07-01T01:37:02Z` |
| [2406.19999](https://api.datacite.org/dois/10.48550/arxiv.2406.19999) | `2024-06-28T15:34:26Z` | `2024-07-01T01:37:33Z` |
| [2406.20015](https://api.datacite.org/dois/10.48550/arxiv.2406.20015) | `2024-06-28T16:03:30Z` | `2024-07-01T01:37:56Z` |
| [2406.20030](https://api.datacite.org/dois/10.48550/arxiv.2406.20030) | `2024-06-28T16:17:41Z` | `2024-07-01T01:38:17Z` |
| [2406.20037](https://api.datacite.org/dois/10.48550/arxiv.2406.20037) | `2024-06-28T16:34:22Z` | `2024-07-01T01:38:26Z` |
| [2406.20052](https://api.datacite.org/dois/10.48550/arxiv.2406.20052) | `2024-06-28T17:03:51Z` | `2024-07-01T01:38:47Z` |
| [2406.20083](https://api.datacite.org/dois/10.48550/arxiv.2406.20083) | `2024-06-28T17:51:10Z` | `2024-07-01T01:39:30Z` |
| [2406.20086](https://api.datacite.org/dois/10.48550/arxiv.2406.20086) | `2024-06-28T17:54:47Z` | `2024-07-01T01:39:35Z` |
| [2406.20092](https://api.datacite.org/dois/10.48550/arxiv.2406.20092) | `2024-06-28T17:57:14Z` | `2024-07-01T01:39:43Z` |
| [2406.20095](https://api.datacite.org/dois/10.48550/arxiv.2406.20095) | `2024-06-28T17:59:12Z` | `2024-07-01T01:39:47Z` |
| [2406.20098](https://api.datacite.org/dois/10.48550/arxiv.2406.20098) | `2024-06-28T17:59:46Z` | `2024-07-01T01:39:51Z` |

## 首批准入和排除样本

- `2406.19707` InfiniGen：在读取 host KV 之前，由近层 activation 和下一层局部 Q/K 提出变长的读取集合，检验迁移成本与精度折中。`2406.19976` ScaleBiO：用一阶罚项近似验证集驱动的重加权，而非每个外层更新完全训练一个模型。`2406.20015` ToolBH：分别诊断工具集合是否足以解题、工具计划及缺失能力，非真实执行分数。
- `2406.19736` MM-Instruct：需检查 caption-grounded 图令配对及非 QA 数据的受控比较，避免只用规模或最终增益准入。`2406.19693` MMRo：需确认跨评价子能力的可分离反例，而非单纯增加机器人题目。
- `2406.19465`：专利权利要求条件生成，暂无跨任务机制；`2406.19578`：病理全切片—文本配对和领域应用，AI for Science 不纳入；`2406.19657`：摘要只披露入门量化封装，不披露量化/执行机制或质量—部署对照；`2406.19966`：金融市场模拟应用，非 Agent 协议；`2406.20041`：抽象多 Agent 工作流和工业用例，待定点查执行合同，不能按框架名称准入。
- 非作者首批校准已返回：接受 InfiniGen、ScaleBiO、ToolBH 的待审命题，MM-Instruct、MMRo 按上述边界核验；排除样本暂成立。独立最终复核未完成。
- 暂停：`SRC-TENCENT-HUNYUAN` 及不可分路径不访问、不计有效命中、不进入候选或 Books；偶遇相关记录仅隔离，不因 arXiv 或机构名替换重新进入。精确暂停 OpenReview `FDruZlKWUb`；不转查镜像或同族。AI for Science 单独暂停。

## 加查与排除

候选及审阅定位由报告 §3–4 维护。对现行 arXiv Atom 用精确 ID 一次批量查询（请求 40，实际返回 37/37 个计划核看的精确家族），额外核其官方当前版本/评论；不以当前说明重写本窗精确版本。*Language Confusion* 后续 comment 明示 v3 的单语 Okapi Hindi/Russian 不全；EVF-SAM 后版增加表现和分割能力，未把后版结果记入 v1。_Rethinking harmless refusals_ 触发早稿信号：arXiv comment 标 ICLR 2024 AGI Workshop Poster。7 月 1 日 arXiv New 公告可复核，非会议首次公开证明；先隔离。已读 v1 §3–6/图 1–2，区分可观察解释、固定初始反应与后续安全结果，只支持固定半合成场景的防御评价反例；在查清可访问的早期公开版本前不作本日正面证据、评分或 Books。

| 筛选层 | 原材料族示例 | 停止理由 |
| --- | --- | --- |
| 模型应用 | [2406.19465](https://arxiv.org/abs/2406.19465)、[2406.19482](https://arxiv.org/abs/2406.19482)、[2406.19650](https://arxiv.org/abs/2406.19650) | 分别做专利文本生成、机器翻译纠错、L2 英文连贯性；设置内任务增益不等通用模型或训练机制。 |
| AI for Science / 领域 | [2406.19578](https://arxiv.org/abs/2406.19578)、2406.19611、2406.19756、2406.19792、2406.19888、2406.19949、2406.19973、2406.20079 | 病理/医疗、科学或地理对象本身是本窗主要任务；不经通用节点绕开暂停。 |
| 通用应用与有限流程 | [2406.19493](https://arxiv.org/abs/2406.19493)、[2406.19643](https://arxiv.org/abs/2406.19643)、[2406.19966](https://arxiv.org/abs/2406.19966)、[2406.20041](https://arxiv.org/abs/2406.20041) | 分别把已有检索链应用于产品流程建模、角色辩论写作、交易模拟和一般工业代理工作流；摘要未给可归因的真实执行、恢复或可靠性新合同。 |
| 推理/数据近邻 | [2406.19613](https://arxiv.org/abs/2406.19613)、[2406.19657](https://arxiv.org/abs/2406.19657)、[2406.19913](https://arxiv.org/abs/2406.19913)、[2406.19712](https://arxiv.org/abs/2406.19712) | 通用边缘 DNN utility 与静态嵌入式分区未给本项目的序列/状态约束；LLMEasyQuant 为量化包装；凸包面积和答案分散未证明与正确性校准。 |
| 生成/表示近邻 | [2406.19589](https://arxiv.org/abs/2406.19589)、[2406.19703](https://arxiv.org/abs/2406.19703)、[2406.19705](https://arxiv.org/abs/2406.19705)、[2406.20077](https://arxiv.org/abs/2406.20077) | 分别为层编辑艺术演示、图像去雾、组合优化和特定户型转 3D；没有改变本日基础生成机制判断的对照。 |
| 评价近邻 | [2406.19875](https://arxiv.org/abs/2406.19875)、[2406.19898](https://arxiv.org/abs/2406.19898)、[2406.20060](https://arxiv.org/abs/2406.20060) | 长视频的时长/数量与榜单暂不足以归因采样、时序或稀疏率；语言学释义分组不自动给可普遍用的 prompt 策略；应用常规 RLAIF 到单代码/API 数据集未提出新训练目标。 |
| 跨分类与旧版 | 2307.08564、2406.19485、2406.19524、2406.19686、2406.19796、2406.20042 | 逐项按现窗主题：一般规范、医学图像、传统优化/仿真或非基础模型任务；cross-list 不改变首公开，未发现新的当窗事件材料。 |
| 安全信号隔离 | [2406.19413](https://arxiv.org/abs/2406.19413)、[2406.19570](https://arxiv.org/abs/2406.19570)、[2406.19753](https://arxiv.org/abs/2406.19753)、[2406.19807](https://arxiv.org/abs/2406.19807)、[2406.18844v2](https://arxiv.org/abs/2406.18844v2) | 仅保留身份及待独立抽核记录；这些主题为攻击/规避或实验性质，未保留攻击构造、复现、代码或操作。不认作通用防御证据，审阅者按授权和安全边界判断可否只采防护测量命题。 |
| 用户暂停 | 发现层遇到的不可分 Tencent/Hunyuan 线索、`FDruZlKWUb` | 隔离，非候选、非“零命中”，不继续打开该路线。 |

### Replacement 定点判断

- 保留四项：`2405.14105v2` 新增固定 lookahead 的形式依据（旧 v1 已有 preemption）；`2310.12963v4` 在已存在三模型上增加弱中间模型/弱 verifier 及路由对照；`2402.10669v4` 新测可分的语义干预；`2402.12055v2` 新的非 LLM 指标方向对照。替换事件的公开日取公告；必要时用 [AutoMix DOI 的 Submitted 列表](https://api.datacite.org/dois/10.48550/arxiv.2310.12963) 和 [裁判研究 DOI](https://api.datacite.org/dois/10.48550/arxiv.2402.10669) 对齐版本。前者 v4 提交 `2024-06-28T17:57:05Z`；后者 v4 提交 `2024-06-16T12:30:34Z`，仍以本次列表公告定日。
- 题名/排版或无独立贡献：对照 [SampleAttention v1](https://arxiv.org/html/2406.15486v1)/[v2](https://arxiv.org/html/2406.15486v2)，关键变动是标题改名；[QQQ v1](https://arxiv.org/html/2406.09904v1)/[v2](https://arxiv.org/html/2406.09904v2)、[Mélange v2](https://arxiv.org/html/2404.14527v2)/[v3](https://arxiv.org/html/2404.14527v3) 的核心段落/图注无变动；不以版本号重新评分。
- [LlamaFactory v3](https://arxiv.org/html/2403.13372v3)/[v4](https://arxiv.org/html/2403.13372v4) 是摘要、文档说明与接受更新，模型/数据/Trainer 合同未见新途径；[Universal Checkpointing v1](https://arxiv.org/html/2406.18820v1)/[v2](https://arxiv.org/html/2406.18820v2) 新总结归纳已有状态变换和图表，相关致谢不等新验证的 checkpoint 支持矩阵。
- [BGE-M3 v3](https://arxiv.org/html/2402.03216v3)/[v4](https://arxiv.org/html/2402.03216v4) 核结构化章节、限制和更细附表；联合三路表示、分阶段训练和 ablation 已在 v3，不把材料重排当成关键机制增量。[SAMMO v1](https://arxiv.org/html/2404.02319v1)/[v2](https://arxiv.org/html/2404.02319v2) 澄清图执行接口、重排 RAG/压缩例与图注，未观察到新的执行契约或改变主要对照结论。

### 非 arXiv 的已知时点

- OpenAI RSS 相邻：2024-06-27T10:00Z → 2024-07-10T06:30Z；Qwen Blog RSS 相邻：2024-06-07T00:00+08:00 → 2024-08-08T00:00+08:00。Google Research July 归档列 7 项，无当天；DeepMind 官方 Publications 第 4 页相邻月日期由 6 月 17 日到 7 月 16 日。均为限定主题与已恢复入口，不代机构全网。
- Anthropic [官方 7 月 1 日资助公告](https://www.anthropic.com/news/a-new-initiative-for-developing-third-party-model-evaluations) 边界是评测研究的外部申请项目；未披露此公告自身完成的评测工件、技术结果和发布阈值。Baidu 7 月 25 日记录确证 7 月 1 日的 ERNIE-3.5-8K-0701 版本，但只称能力提升、未披露改变机制、真实测量或实现，两个事件均没有进入 §3。
- Kimi 的 [6 月 28 日实践和 7 月 1 日变更记录](https://platform.kimi.com/docs/changelog) 与 [7 月 1 日原始公测公告](https://platform.kimi.com/blog/posts/context-caching) 显式分层；公测来源新增的是可用性/可调用接口合同，不回填代码内部实现、GA、其他用户放开或现时售价。

### 作者交接范围

仅本日 README 和此发现记录；未跑其他日期或 Weekly，未写共享 Books（Ch45 实际写入由其 owner 完成，再由本日报作者独立对书稿复查）、索引或 Git 暂存区。候选为 35 个首版家族、4 个重要修订家族和 1 个产品公测家族；先前 34 个题摘之外追加 2 个只读取防御评价边界的安全候选，1 个因早稿信号从拟入选隔离。首公开冲突和当日官方目录缺口均不填零。非作者复核应检查所有拟入选、现行版本提示与安全排除处置，以及分层抽取剩余排除例，不把抽样写成完整复核。

### 非作者日期改判

- `2406.20037`：7 月 1 日为 arXiv 公告日，但作者 [Apache TVM 正式讨论记录](https://discuss.tvm.apache.org/t/rfc-combine-ansor-and-autotvm-to-improve-scheduling/16337) 标 2024-01-31，已经公布 Ansor 寻找 sketch、挑出首选后用 Droplet 坐标搜索的同机制及多硬件调优时间/产物速度对照，并链接手稿与运行工件。后续 MetaSchedule 路径也有[窗外原始 RFC](https://discuss.tvm.apache.org/t/rfc-metaschedule-adding-an-exploitation-phase-to-metaschedule-to-improve-scheduling/17365)。早稿链接当前为 404，不补造精确全文相等；经查新稿 §2.1–2.3、§3.1–3.4，未发现足以改变当前系统设计判断的独立窗内增量。原审阅所支持的是传统深度模型、四种硬件的有限搜索时间与 kernel 运行质量取舍，坐标下降也可能止于较差近邻，不外推 LLM serving。现从候选去重为窗外，不给新分；最终 34 + 4 + 1 = 39 项。
