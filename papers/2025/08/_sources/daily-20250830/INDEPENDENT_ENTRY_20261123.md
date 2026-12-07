# 08-30 · 非作者首批与 Realtime 定日

复核者：Avicenna，非作者。只处理 2025-08-29 BJT；以上游 [CALIBRATION](CALIBRATION.md) 与 [SOURCES_FIRST](SOURCES_FIRST_20261123.md) 为当日输入。以下只校准六条 arXiv 提议、三个代表排除及 OpenAI 同一公开事件，不签标准 Evidence、Books 或 DAY。

## 独立复取

[当期官方 CS 公告回放](https://web.archive.org/web/20250829113836id_/https://arxiv.org/list/cs/new)独立实取 HTTP 200，`/private/tmp/avicenna-0830-cs.html` 实得 2,213,876 bytes，SHA-256 `5aaa87f8f1c07ec9e3c43e0e1626b2ded32c163bdc2658b20625d9009834dd2f` 与作者一致；实际页头 Friday, 29 August 2025。New 439（#1–439）、Cross 45（#440–484）、Replacement 256（#485–740），740 条、740 个唯一 ID。按[当期公告规则](https://raw.githubusercontent.com/arxiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周四 20:00 EDT 对应周五 08:00 BJT。公告用于确定当日事件，不把快照抓取、投稿、会期或收录当正文首时。

## 六条 arXiv

| 本窗 New 与固定原件 | 独立处置与必要边界 |
| --- | --- |
| #67 [Predictable LLM Serving v1](https://arxiv.org/html/2508.20274v1) | **6（2+2+2），准入。** GPU 分区不能替 PCIe/共享主机隔离；v1 用拓扑提示、尾部分位数与重配门明确另一调度边界。§4/Table 2 是 vLLM/OLMo 2 7B streaming 固定 QPS 的 TTFT p99，与通用负载的 SLO-miss、两节点比较和消融分开。MIG 可能暂停或重装模型，拓扑不透明时只能估拥塞；不写通用 SLO 保证或部署验证。Ch56/63 分调度和设备治理。 |
| #95 [Incremental Learning v1](https://arxiv.org/html/2508.20344v1) | **5（2+1+2），准入。** 对称 PSD 矩阵因子化的 Riccati 闭式解给出小初始化时各方向转折时间分离；同时区分特殊谱初始化的说明和受假设的推广，不称离散优化、非对称或整语言模型知识顺序的证据。[作者 07-16 公告](https://hanchmin.github.io/updates/)只报接受；[IEEE 正式记录](https://ieeexplore.ieee.org/abstract/document/11312037)为 2025-12 会期、2026-01-12 入库，不是更早公开正文。本期可用直接 arXiv v1。 |
| #140 [The Future of Memory v1](https://arxiv.org/pdf/2508.20425v1) | **保留近边排除，不立正式候选。** Fig. 2 和 Table 1 确有每核心历史带宽、封装组距/能耗/带宽的工程比较，不能说没有数据；提议的近私有、包内共享和远层内存没有该新构型原型、配平的模型负载或 placement/runtime 对照。现阶段是系统架构观点；只有证明在可辨条件下改变 HBM/远层/软件放置选择才重开。 |
| #152 [MCP-Bench v1](https://arxiv.org/pdf/2508.20453v1) | **5（2+1+2），限良性离线评估规范。** 题摘的 28 servers / 250 tools 是环境范围，不是每类评价分母。相对 MCPEval/MCP-RADER，核 schema 理解、轨迹检查、最终结果三类的计数和被谁判定，以及是否出现相互不一致的失效模式；工具数量和最终分只作受限读数。只采良性可分离测量，不取实际服务器、操作、跨站流程、可执行附录或案例。不是 MCP 协议更新或部署安全证据。Ch66。 |
| #299 [Pref-GRPO v1](https://arxiv.org/html/2508.20751v1) | **6（2+2+2），准入。** Fig. 7/Table 4 有用同 pointwise reward 排名转换成胜率的中间臂，可与学习 pairwise judge 分拆，不把全部收益归给排序本身。核同 prompt/组规模、实际优化预算、组内全部配对的二次费用、judge 偏差与独立质量；不把组归一失败的解释写成所有 reward hacking 的因果或免疫保证。 |
| #437 [OneReward v1](https://arxiv.org/html/2508.21066v1) | **6（2+2+2），限良性编辑。** §4/Fig. 5/Table 1 的同一 judge 按任务与评价维度条件读取偏好；标注按维度分别选，允许同一组中冲突，不能改写成单一总体质量。核固定候选采样与预算、分任务胜负判定准确率、同 judge 自评偏差及训练目标折中；不取身份替换或其它操作，不把统一模型等同所有任务同收益或无需专用验证。 |

代表排除：**#54 [SpeedMalloc](https://arxiv.org/abs/2508.20253v1)** 的确给专门 support core、元数据隔离与多线程基线；原对照没有主线模型/runtime 的真实分配人口，不移作 GPU/HBM 证据。**#136 [DentalBench](https://arxiv.org/abs/2508.20416v1)** 标题已明确牙科双语问答领域，止于身份，不取临床或训练制品。**#415 [SNGD/SPRING](https://arxiv.org/abs/2508.21022v1)** 有真的 Kaczmarz 等价收敛结论，不是无理论；证据限线性最小二乘与较强假设下的强凸二次，未说明现有深模型活跃子空间、曲率近似或资源取舍如何适用，作为范围反证关闭，不以「无大规模实验」单独排除。

## OpenAI Realtime GA · 窄准入

**通过当窗的官方公开披露；不签正文首公及服务开通时刻。** [OpenAI 直播目录](https://openai.com/live/)链接同名的[官方直播](https://www.youtube.com/watch?v=nfBbmtMJhX0)。复取 Watch 原 HTML，`ownerChannelName=OpenAI`，`startTimestamp=2025-08-28T16:52:41+00:00`、`endTimestamp=2025-08-28T17:18:28+00:00`，即 **08-29 00:52:41–01:18:28 BJT**，落完整目标窗；录像的 `publishDate=2025-08-28T10:29:51-07:00` 是另一字段，不是直播时刻。[厂商正文](https://openai.com/index/introducing-gpt-realtime/)与官方直播索引各保原 `August 28, 2025` 日期；Research Index 无时区的 `10:00` 不补时区，预告不代直播，不能据这条分配正文、模型权重或 API 各租户可用性的首次公开时刻。同一 GA 家族只记一次，本窗事件标签写「官方直播公开披露」，不重计同核正文。

**6（2+2+2），只采可公开核实的接口差额。** [2024 官方 Beta](https://openai.com/index/introducing-the-realtime-api/)已支持原生 speech-to-speech 与函数调用；此次厂商明确公开 remote MCP、图像输入、SIP 接入与 Realtime session 的接口承诺，并描述长调用等待期的会话行为。只在已披露字段/语义上做受影响的发布核验；可调用不等已授权，协议接入不等后端隔离、生产 p99 或任意动作安全，不需要开放连接、还原内部架构或复造演示行为。Ch83 是协议，Ch78 承担调用授权边界，模型与流式服务实测另算。

停在首批。不使用 Catchup，不访问暂停源，不把作者机构采样整段代签；未改日报、日期、Books、索引或 State。
