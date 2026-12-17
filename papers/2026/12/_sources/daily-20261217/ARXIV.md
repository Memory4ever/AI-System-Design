# arXiv 日频查证 — 北京时间 2026-12-16

2026-12-17 09:05（北京时间）触发。网页 `list/<category>/new?show=2000` 与同类别 RSS 直取，标题均为 Wednesday, 16 December 2026。按[官方公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)，东部标准时周二 20:00 对应北京周三 09:00，纳入 12-16，不以提交时间列归属。每类原榜三段都到实际末项；替换合并 RSS 的 `replace` 与 `replace-cross`。表中是公告位置（重复分类/版本），不是已筛论文或候选数量。

| 分类原榜 | New / Cross / Replacement | RSS 各段末项 |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/list/cs.CL/new?show=2000) | 54 / 69 / 74 | 2612.25097v1 / 2612.25141v1 / 2612.16238v2 |
| [cs.LG](https://arxiv.org/list/cs.LG/new?show=2000) | 119 / 129 / 141 | 2612.25112v1 / 2612.25139v1 / 2612.22529v2 |
| [cs.DC](https://arxiv.org/list/cs.DC/new?show=2000) | 27 / 11 / 11 | 2612.24905v1 / 2612.25078v1 / 2610.26272v2 |
| [cs.AI](https://arxiv.org/list/cs.AI/new?show=2000) | 128 / 170 / 155 | 2612.25135v1 / 2612.25148v1 / 2612.22573v2 |
| [cs.CV](https://arxiv.org/list/cs.CV/new?show=2000) | 197 / 37 / 99 | 2612.25148v1 / 2612.25075v1 / 2612.22782v2 |
| [cs.RO](https://arxiv.org/list/cs.RO/new?show=2000) | 93 / 17 / 39 | 2612.25144v1 / 2612.25045v1 / 2612.18668v3 |
| [cs.AR](https://arxiv.org/list/cs.AR/new?show=2000) | 23 / 5 / 4 | 2612.24915v1 / 2612.24657v1 / 2611.24381v4 |
| [cs.PL](https://arxiv.org/list/cs.PL/new?show=2000) | 9 / 0 / 7 | 2612.24828v1 / — / 2612.22710v2 |
| [cs.OS](https://arxiv.org/list/cs.OS/new?show=2000) | 4 / 2 / 5 | 2612.25002v1 / 2612.24412v1 / 2612.16465v3 |
| [cs.PF](https://arxiv.org/list/cs.PF/new?show=2000) | 4 / 4 / 3 | 2612.25078v1 / 2612.24012v1 / 2609.33477v2 |
| [cs.IR](https://arxiv.org/list/cs.IR/new?show=2000) | 12 / 11 / 10 | 2612.25077v1 / 2612.25039v1 / 2612.14550v2 |
| [cs.MA](https://arxiv.org/list/cs.MA/new?show=2000) | 3 / 10 / 12 | 2612.24761v1 / 2612.25038v1 / 2612.20811v2 |

主题定向：KV/cache/页所有权、offload/replay、并行与 checkpoint、硬件/kernel/编译、调度与服务评价；语言模型架构、训练/RL、长历史、Agent 记忆/检索/执行合约、多模态/VLA 和世界模型。同义词与标题浏览仅用来找线索，再核完整题摘、版本状态及必要原文；明确非项目题目不变成待审队列。跨类以 arXiv ID、同家族重要事件和确版去重。

## 已核首批筛选样本

- `2612.23532`（CoKV）、`2612.24905`（FlashFix）、`2612.23679`（CoPI）、`2612.25078`（ServeRoofline）通过初步语义/贡献复核：分别直接改变状态 owner、故障归位、recurrent state 的 replay 位置、以及异设备预测在分布偏移时的采用许可。性能从原文条件核，不直接以摘要快多少入书。
- [2612.24154](https://arxiv.org/abs/2612.24154v1)属于 ALICE 的物理重建 kernel 调参，没有大模型训练或执行的迁移证据；[2612.22988](https://arxiv.org/abs/2612.22988v1)的会话一致性哈希大体是已有 KV 亲和路由，分析配置加局部 socket 未建立 churn 或队列取舍的新边界，不按标题或百分比入选。
- [2612.16465v3](https://arxiv.org/abs/2612.16465v3)是已撤 [v2](https://arxiv.org/abs/2612.16465v2) 家族的新修订提示。v3 有 HTML/PDF ，该版本不标整篇撤回；其作者声明仍说须先完成机构审阅再重交，未确认本次已获授权。因此不恢复此前已撤的正面证据，不计分、不进 Books；仅待来源明示审批完成或另发有可采用资格的确版。

## 主题筛选、日期校准与停止边界

- 模型切片核查嵌入与状态形成、前后向与 credit、长上下文和缓存、新模型对照、VLA/World Model、评测/检索及工具和记忆。系统切片核查 DP/EP、分页与权重布局、PIM/PCIe/CXL、调度与校准、故障恢复、编译，以及确有 AI 系统用途的评测/合规边界。标题定位之后才读相关摘要；没有逐项重审整个分类，也不把检索摘要数量写成研究分母。
- 归并 `23957`（OS/AR）、`24012`（AR/DC/PF）、`25078`（PF/DC）、`23031`（DC/PF）、`24686`（AR/DC）、`24307`（LG/DC）等跨流重复；已采用精确材料和公开事件逐项见 [日报](../../17/README.md#3-候选与判断)。RSS 和官方原榜证明本次出现，不独立证明跨平台首公开。
- **排除较早同核心而非直接用提交日：** [MIA arXiv](https://arxiv.org/abs/2612.22967v1)对照 [10 月 IBM 作者稿](https://github.com/IBM/vLLM-Hook/blob/588128cd99a88ff690df756241ba57e45da26337/docs/MIA_Arxiv_.pdf)，18 页的核心段落及报表相同，arXiv 封面的身份字段不构成机制增量；[SafeRetry](https://arxiv.org/abs/2612.22975v1)同配对工具、故障终态和主要结果已在[作者确版 README](https://github.com/markd88/saferetry-bench/blob/cc6036f7af8d0ad0966002636c938c00fe263d48/README.md)，[官方公开 Watch 事件](https://api.github.com/repos/markd88/saferetry-bench/events?per_page=30)证明最迟 11-30 可见，不假设提交日就是首发；[API 延迟再分析](https://arxiv.org/abs/2612.22965v1)的白天及 quota 纠正已在[9 月发布的作者原文](https://github.com/EDGAhab/llm-perf-probe/blob/3b108645dfe207fd46948946e4de3c7f5e795a8d/paper/paper.tex)和[定时 DOI](https://api.datacite.org/dois/10.5281/zenodo.23053564)同族，故不计本窗纠正。PII pushdown 与这些相反：确版新增匹配测量/变体，按修订不重评分。
- **有首公开信号但未定：** Albus、AdapLLM、SkillRefiner 和 GC-ECO v3 均已在日报 §5 列身份、证据不足与确切重开条件。PRICE 与较早 SSRN 摘要的主张相同，未证本窗新技术差额，不借目录日重复采用。
- **修订抽样：** GammaOPD `2609.16937v3` 引用/措辞、SMetric/EdgePace 的 v4 文字和结果、KernelArmor 的 v2 作者单位、Penelope v2 PDF 的显示与等贡献、PACER v3 的实验表述均不改变已核方法/证据。PLiC v4 §FPGA estimate 表5 修正句长条件下的估算，不是新硬件实测；不把早期数值作为确证。AirLock v2 扩写跨目标与原生仿真对照，只留覆盖率和结果正确性不可互代的边界，不采用测试攻击或复现手法；该设计原则在书稿现有评估合同中已有。
- **其余典型排除：** `23052`临床使用、`24448`领域评测、`23759`钣金、`24496`农业不含可迁移的模型/infra 机制；`24877`综述无新增受控证据。MeshAlign `24764`是雷达/光网络通用算例，TOPSPIN `24808`通用分布式协议，`24451`是路侧检测，`23294`是电网分析，MOSA `22986`与 EDMA `23110`未证模型服务机制，`23904`通用采样缺模型遥测验收，`24915`是专用版式任务，PULSE `23636`仅有无线视频传输，HIVE-FL `23255`还未触及模型训练栈；`23070`只有 ViT 分类窄例和链路模拟，不提升为 VLM/基础模型调度结论。显式攻击流程、操作性利用和无关安全样例不进入本文；线性表示隐私相关的负例只用于收紧防御保证。
