# 2026-12-25 Daily 来源记录

目标公开窗口：北京时间 2026-12-24；检查时间 2026-12-25 21:11 +08:00。本文记录日级来源和定点补检，不扫描每周组、不使用 arXiv Catchup，不恢复混元暂停。候选和深审结论以该日报为准；下列是发现入口，不是已读论文数量。

## arXiv 官方公告原件

美东 2026-12-23 周三 20:00 EST 对应北京 12-24 09:00；[官方通常日程](https://info.arxiv.org/help/availability.html#announcement-schedule)与[当年假期公告](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)不把本批次延后。用原件标题 `Showing new listings for Thursday, 24 December 2026` 锁定公告日，提交记录只用于版本而不定公开日。`arxiv.org/list/*/new` 与 RSS 已滚动到 `Fri, 25 Dec 2026`；`rss?date=2026-12-24` 也返回 Friday；`/list/cs.CL/2026-12-24` HTTP 400，CDX 对当天 `arxiv.org/list/cs.CL/new*` 返回 `[]`。则用保留 Thursday 标头的官方 `export.arxiv.org` 页面；CV 的 `?show=2000` 变体已滚到 Friday，不与无查询参数的 Thursday 原件混用。

| 分类 | Thursday 原始入口 | New / Cross / Replacement | 页面停止点 |
| --- | --- | --- | --- |
| cs.CL | [官方批次](https://export.arxiv.org/list/cs.CL/new?show=2000) | 82 / 48 / 77 | 207/207，末 2612.35428 |
| cs.LG | [官方批次](https://export.arxiv.org/list/cs.LG/new?show=2000) | 131 / 111 / 187 | 429/429，末 2612.36575 |
| cs.DC | [官方批次](https://export.arxiv.org/list/cs.DC/new?show=2000) | 22 / 14 / 14 | 50/50，末 2612.37660 |
| cs.AI | [官方批次](https://export.arxiv.org/list/cs.AI/new?show=2000) | 99 / 152 / 202 | 453/453，末 2612.37731 |
| cs.CV | [官方批次](https://export.arxiv.org/list/cs.CV/new) | 142 / 25 / 136 | 303/303，末 2612.37516 |
| cs.RO | [官方批次](https://export.arxiv.org/list/cs.RO/new?show=2000) | 79 / 17 / 59 | 155/155，末 2612.32570 |
| cs.AR | [官方批次](https://export.arxiv.org/list/cs.AR/new?show=2000) | 14 / 9 / 5 | 28/28，末 2508.12279 |
| cs.PL | [官方近期页 Thursday 块](https://arxiv.org/list/cs.PL/recent?show=2000#item12)＋[精确分类 OAI Raw](https://oaipmh.arxiv.org/oai?verb=ListRecords&from=2026-12-24&until=2026-12-24&set=cs:cs:PL&metadataPrefix=arXivRaw) | New/Cross 合计 5；OAI Raw 共 10 元数据事件，不等于原 Replacement 数 | recent 5/5，#12–#16，末 2612.38245；`/new` 及 `show=50/100/250/500/1000/2000` 各变体显示 Friday，[CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs.PL/new%2A&from=20261224&to=20261224&output=json&filter=statuscode:200)为空；OAI Raw 无续页，相关修订定点在其他官方分类再验 |
| cs.OS | [官方批次](https://export.arxiv.org/list/cs.OS/new?show=2000) | 3 / 2 / 0（无替换段） | 5/5，末 2612.39729 |
| cs.PF | [官方批次](https://export.arxiv.org/list/cs.PF/new?show=2000) | 1 / 9 / 3 | 13/13，末 2611.34462 |
| cs.IR | [官方批次](https://export.arxiv.org/list/cs.IR/new?show=2000) | 14 / 11 / 6 | 31/31，末 2612.36485 |
| cs.MA | [官方批次](https://export.arxiv.org/list/cs.MA/new?show=2000) | 4 / 15 / 12 | 31/31，末 2612.36094 |

按 arXiv ID 合并后，本次取到的宽列表共有 1,183 个身份：出现于 New/Cross/近期块的 708 个，出现于已恢复 Replacement 段的 475 个。历史交叉补列可包含旧论文，Replacement 也不限于当月。此处选取模型机制、训练与推理基础设施、平台和 Agent、多模态生成／World Model／VLA 的主题切片；宽列表只作身份与边界证据，不是全量逐篇筛选队列，也不等于 1,183 份当日新稿。精确版本优先正文 HTML，按需对第一个版本、关联发布和勘误定点核验。

对标题和官方条目题摘采用两轮筛选。模型组关注 long context、looped/state、attention、objective、post-training、quantization 与任务质量；系统组关注 cache/serving/admission、GPU/compile、内存与通信；Agent 组关注 memory/sandbox/tool、评估及生命周期；视觉与机器人组关注多模态 backbone、视频生成／控制、action-conditioned dynamics 与 VLA。用机制词和同义概念查漏，再浏览目标批次的相邻标题供发现新术语；宽范围的领域应用、医疗、材料、传统推荐与普通控制不进入逐项审阅。修订段另查看撤回、勘误、明显对照变化及安全信号，非必要不读全版本史。具体采用和版本限定见日报 §3–4。

cs.PL OAI Raw 10 个身份、无第二页。四个相关修订 `2612.28485v2`、`2605.00314v2`、`2612.37731v2`、`2612.35687v2` 分别在 cs.AI #433、#361、#453 和 cs.LG #362 确认确版 Thursday replacement。前 3 按正文处理；`2612.35687` exact v1/v2 可读正文的 Method、Implementation、Results 和已提取段落无实质变化，不因 OAI 的更新日重列。余下 OAI 记录中 `2502.10811`、`2603.27302`、`2611.26777` 的标题与主题分别是句法初始代数、生成分形的数学、Bell experiment 理论，不属 LLM 编译／执行；`2612.38271` 为范畴同伦理论，`2612.38733` 通用约束编程，`2612.39241` 为 Agent steering 本窗新稿线索，均不是独有的 PL Replacement 证据。OAI 的更新日期不能替代公告字段；只有恢复原分类日列表或具名更正原件才解除该保留。

## 首批校准与代表性排除

首轮独立校准核 Marlin、Asynchronous RL Done Right、Did Your LLM Really Forget?、WebsiteBench、CDUP 的确版题摘；对应建议是固定 CoT 才能比延迟、八次 collapse 只是作者观测、抽样 readout 不等于参数内知识、页面/流程差不是成对因果、无覆盖阶段不能通过重采样恢复。最终证据、Books 决定、保留项和独立复核见[日报 §3–6](../../25/README.md#3-候选与判断)。

- [SegScale v1](https://arxiv.org/abs/2612.39464v1)：完整摘要确认 AR 边界坐标、针对医学分割的数据和尺度效果；未给能改变一般生成架构/系统判断的受控结果，排除。
- [ALBUM v1](https://arxiv.org/abs/2612.39740v1)：完整摘要确认利用可更换资产库和可复用特征，但核心是固定 CAD 候选的实例匹配与布局估计，不涉及通用 action/state 表示契约，按范围排除。
- [Data Foundations of Multimodal Intelligence v1](https://arxiv.org/abs/2612.39124v1)：题摘及作者贡献定位为再整理训练数据管线和数据许可、切分和验证方式；未给本窗独立对照支持一个新数据处理机制，作为 survey 查询线索而非新贡献。
- [PS4 upcycling](https://arxiv.org/abs/2612.39348v1)：cs.PF 本批新稿，系统用途是把游戏机用于原子力显微镜，不是模型推理／训练的硬件方案。
- [Roll-JEPA](https://arxiv.org/abs/2612.37438v2)：[HF 当日精选](https://huggingface.co/papers/date/2026-12-24)不是首公开日期证据；官方 cs.RO 12-24 `Replacement #141` 显示 v2。需以 v2 的勘误而非 v1 首发处理。
- [ERNIE 5.5 Flash Preview](https://ernie.baidu.com/release/ernie-5-5-flash-preview/)：补查搜索出现相对发布时间；[官方中文同页](https://ernie.baidu.com/zh/release/ernie-5-5-flash-preview/)与英文均印 2026-11-11，排除本窗，不移归属。
- [In-gram](https://arxiv.org/abs/2612.39155v1)：官方 arXiv New 当期是真的；独立复核找到[作者 v1.0.0](https://github.com/no-way-labs/in-gram/releases/tag/v1.0.0) 2026-11-11 01:55:14Z，附同核心 `paper/in-gram.pdf`；[固定版本 README](https://raw.githubusercontent.com/no-way-labs/in-gram/v1.0.0/README.md) 已给 context-local hash slot 与关键对照，[DataCite](https://api.datacite.org/dois/10.5281/zenodo.24123056) 把同家族定位北京 11-11。不是 Dec24 新贡献，不纳候选、不移动旧日期。
- [Short Prompts, Still Trapped](https://arxiv.org/abs/2612.37815v1)：[Zenodo exact v10](https://zenodo.org/api/records/25518528) 已发布 exact PDF，[DataCite 同版](https://api.datacite.org/dois/10.5281/zenodo.25518528) `registered=2026-12-22T08:06:08Z`，标有 2–4K 短 prompt、1.11× cold capacity、单 RTX 3090、4/4 持续 75 分钟及严格 open-loop 5/5 恢复；同一公开 artifact，没有确认本窗实质增量。日期是同核心最晚已公开证据，不推为该家族首次公开：Zenodo concept 另有 12-02 版本。
- [TensorBridge](https://arxiv.org/abs/2612.39491v1)：cs.DC #20 是当窗 arXiv New，不是此机制首次公开。[ACM 出版者 Crossref DOI](https://api.crossref.org/works/10.1145/3828523.3857032)已登记 11 月线上出版，[作者的固定 README](https://github.com/CLab-HKUST-GZ/atc26-tensorbridge/blob/c76da71fc17b5672bbd99ece6f15f8ab8bf3710f/README.md)与 11-14 Atom 对应，已描述 Hopper 上 packed NVFP4、per-token FP8 和近似/精确两条算子路径。未证此核心有当窗增量，不按新机制重列。
- [Did Your LLM Really Forget?](https://arxiv.org/abs/2612.38888v1)：首批确版题摘判断原为入选，第二读者定位 [OpenReview 正式 forum kbMlZBRXVn](https://openreview.net/forum?id=kbMlZBRXVn)，其[评审镜像仅作线索](https://acceptodds.com/papers/iclr2027-23742)的 Oct18/21 评审已有 128 个 rollouts、稳态抽样 null、Clopper–Pearson、Eq.4 及中间 checkpoint；Nov11 反驳包含多重比较、发现与认证拆分。只说明 arXiv 新稿不宜作为当前命题的无条件首发。原始 PDF 和 API2 定点请求 403、forum 响应为验证页面，尚未取得可核对照的旧版全文以确定当窗具体增量。排除本窗采用，Ch66 的待核两段由原写入者只撤这两段，其他内容不动；仅在取得精确早稿、版本／修订说明并能解释增量后重开。

## 重要修订与撤回信号

- [2602.21626v3](https://arxiv.org/abs/2602.21626v3)，cs.DC Replacement #38：官方为作者撤回，理由为同项并行重复投稿，指向 2606.15177。撤回稿不作候选、不评分、不当证据；共享 Ch21/Ch56 采用已清理并由非写入者核前后范围，独立 Gimbal v1 原有证据未扩大。见[旧日报更正](../../../02/27/README.md#5-缺口与下一步)。
- [2609.32634v2](https://arxiv.org/abs/2609.32634v2)，cs.RO Replacement #112：官方指 §5.3 与 Fig. 4(b,c) 存在数据错误、相关结论失效；不入候选，定点检索未见 Books 采用。
- [2511.17401v2](https://arxiv.org/abs/2511.17401v2)，cs.RO Replacement #103：作者撤回，理由包含评价对齐和指标计算错误，原实测不能继续支持；旧版不纳候选，不以题目中 embodied 字样支持现行 VLA 论断。
- [2609.22259v2](https://arxiv.org/abs/2609.22259v2)，cs.CL Replacement #149：v2 明确撤回 v1 的“lookup 优于同知识提示”判断，保留作为重要修订，审阅 §§3–9。
- [2608.01678v5](https://arxiv.org/abs/2608.01678v5)，cs.CL Replacement #188：标有 Figure 2(a) 曾错配数据；更正始于 v4，比较 v4→v5 的当窗增量，不能把前一日已处理的改正重复算进 v5。
