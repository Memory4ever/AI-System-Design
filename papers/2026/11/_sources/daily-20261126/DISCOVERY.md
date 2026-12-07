# 2026-11-26 来源核查

- 目标：北京时间 2026-11-25 自然日。检查日期：2026-11-26。
- 只检查每日来源、实际触发项及主题补检。机构停止位置见 [Daily §2](../../26/README.md#2-来源覆盖)，不复扫周源。
- arXiv 以当日官方目录内的 New、Cross 与 Replacement 分栏为可见目录；顺序查阅并对相关主题及不熟悉的机制标题作有界查漏，候选读精确题摘、方法、关键对照与限制。计数为原始分栏公告行，**不是去重数、逐篇题摘覆盖数或候选数**。链接为实际查询；日期归并后按 ID 只计一家族。
- 检查范围围绕 LM/foundation model、MoE、training/post-training、KV/cache/speculative、serving/GPU/accelerator/kernel、agents/tools/RAG、world/action model/VLA 及其同义词、架构名称和具体运行时；不用术语命中直接决定准入。

| 官方目录 | New / Cross / Replacement | 查漏主题与停止位置 |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/catchup/cs.CL/2026-11-25) | 74 / 53 / 67 | LM 架构和训练、长上下文/缓存、生成与评测；不全扫传统 NLP；读到日期列表末尾，无后续同日页。 |
| [cs.LG](https://arxiv.org/catchup/cs.LG/2026-11-25) | 144 / 91 / 158 | foundation / language model、MoE、模型训练、对齐、推理与训练优化；读到日期列表末尾，无后续同日页。 |
| [cs.DC](https://arxiv.org/catchup/cs.DC/2026-11-25) | 22 / 11 / 13 | 大模型权重/KV 分层、并行、通信、编排、算力与调度；读到日期列表末尾，无后续同日页。 |
| [cs.AI](https://arxiv.org/catchup/cs.AI/2026-11-25) | 102 / 200 / 147 | 大模型工具、Agent、模型驱动规划和受控评估；读到日期列表末尾，无后续同日页。 |
| [cs.CV](https://arxiv.org/catchup/cs.CV/2026-11-25) | 264 / 40 / 157 | 多模态基础模型、世界模型、生成与联动机制；读到日期列表末尾，无后续同日页。 |
| [cs.RO](https://arxiv.org/catchup/cs.RO/2026-11-25) | 91 / 20 / 47 | VLA / world-action、恢复和闭环，不扫传统控制；读到日期列表末尾，无后续同日页。 |
| [cs.AR](https://arxiv.org/catchup/cs.AR/2026-11-25) | 18 / 3 / 6 | 服务大模型的架构、算子、硬件读写与执行计划；读到日期列表末尾，无后续同日页。 |
| [cs.PL](https://arxiv.org/catchup/cs.PL/2026-11-25) | 8 / 5 / 3 | 大模型内核、编译/调度和边界检查；读到日期列表末尾，无后续同日页。 |
| [cs.OS](https://arxiv.org/catchup?subject=cs.OS&date=2026-11-25&include_abs=True) | 2 / 2 / 0 | 工具进程、CoW、运行时和计量；以完整参数读取到日期列表末尾，无后续同日页。 |
| [cs.PF](https://arxiv.org/catchup?subject=cs.PF&date=2026-11-25&include_abs=True) | 1 / 3 / 1 | 时延、吞吐、功率与可比分解；以完整参数读取到日期列表末尾。 |
| [cs.IR](https://arxiv.org/catchup/cs.IR/2026-11-25) | 9 / 12 / 7 | 大模型检索、RAG/记忆、过滤后的实际召回和评测；读到日期列表末尾，无后续同日页。 |
| [cs.MA](https://arxiv.org/catchup/cs.MA/2026-11-25) | 7 / 11 / 11 | 多 Agent 协作、委派或可验证工作流；读到日期列表末尾，无后续同日页。 |

## 日期和定点处理

- [arXiv 公告规则](https://info.arxiv.org/help/availability.html)区分 v1 提交与最终 ID 分配；这批官方 11-25 名单另以确切 DOI 交叉锚定。[LoomKV](https://api.datacite.org/dois/10.48550/arxiv.2611.32954) / [RL rollouts](https://api.datacite.org/dois/10.48550/arxiv.2611.33102) v1 提交在 11-24 14:00 EST 前，按日程最早公告是 11-25 09:00 BJT；`arxiv.content/findable` 的 `registered` 上界分别为 06:06:51Z 与 06:10:31Z，两个区间都在目标北京时间日内。不把上下界称为实际首发时刻。延后提交稿如 2611.31252，不拿提交月/日直接归属，以对应 New 公告和登记交叉确认。跨分类不移动日期。
- 首次取 OS/PF 简短路由时出现空或少行，与近期榜有差；独立复核以带 `subject/date/include_abs` 的官方查询得到完整分栏。OS 点核 TimeTravelContainer 与 KuroANN 的精确身份及 DOI 上界；其他是与目标无关的系统应用或攻击复现方向，不读操作细节。PF 出现 Roofline 的 DC 家族交叉条和 Below the Stopwatch 的 SE 交叉条，另有分子模拟与 AlphaFold2 专项修订，不在当前范围。
- Google [Fuse 同方法原稿](https://arxiv.org/html/2609.17496v1#S1)已在正文脚注链接同一 [作者仓库](https://github.com/google-research/google-research/tree/master/user_mediated_social_reasoning)，后发博客无可核新增机制。GTP [作者技术页](https://research.nvidia.com/labs/nemotron/gtp/) 原始时间标签 11-24 00:00 -08:00，等于北京时间 11-24 16:00；同核心不能列 11-25 首稿。
- [INCLUDE 2.0](https://aclanthology.org/2026.emnlp-main.1344/) 作者、评估核心与 10 月正式条目同家族；Qwen Code preview 订阅菜单列出的 [Qwen4-Max](https://www.alibabagroup.com/en-US/document-2060139246777270272) 已有 11-16 官方长稿，不据产品选择器重列；[小米工具重复技术说明](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)原始日期 09-27。
- 定点排除样本：arXiv 2611.31259 是食谱问答偏好和食材数据，未提出通用训练、运行时或评价合同；2611.32405 的 HDL benchmark 与项目内大模型系统机制未建立联系；2611.31540 / 2611.31986 是针对 CNN/二值 LUT 的局部设计；2611.32172 是特定摄像日志识别；2611.32993 临床应用。排除不意味着论文质量更低。明确停查的用户指定目标不通过论文参考、镜像或第三方补抓。
- [RECAP 作者仓库事件](https://api.github.com/repos/eth-medical-ai-lab/recap/events)记录 11-04 `PublicEvent` 和同日 `PushEvent`；[固定快照中的 README 和全文](https://github.com/eth-medical-ai-lab/recap/tree/e36759932924bf2407eb9796f851b3902a5fc41c/paper)已公开相同的 summary distortion reward 与 action self-distillation，不在 11-25 重计。CAS [作者页部署](https://api.github.com/repos/adrrp/vla-ood-robustness/deployments/7988147825/statuses)在 11-23 上线，固定版本同题及 Pi0/OOD 检验正文可查；不把 11-12 展示日期写成正文发稿日。Below the Stopwatch 的 [Zenodo DOI](https://api.datacite.org/dois/10.5281/zenodo.24413315)是 11-21 的代码、数据和 trace artifact；本窗采用 11-25 SE New 的评估论证文本，不将 artifact 写成当窗新发布。
- 2611.31654 的资本效率估算仅用设定相关性、利用率和设施价格来外推，不验证隔离、跨租户容量池排程、质量或 SLO；公式可供建模，一般资本回报未改变本次书稿的工程选择，不作为技术候选。
- 重要修订只检查有影响的变更说明和必要章节。GaaD v2 的 CPU greedy、结构/非结构请求及混跑对照原 v1 已有，澄清 bonus token 未改变 Ch48；dKV v3 的可变缓存数据和固定 replay 证明条件已经在 v2；MUSE v5 的措词、表段位置和 IAAI 说明没有新结果。Hypnos v3 相关比较仅见文字与致谢排版，MixFold v3 正文表述/对照无新增，CPU tiered prefill v3 按正文仍是同一 L3/L2 与调度路线并改名，不从展示文件名前后差别推断新的结果。已证实的实质修订见 Daily §4。
