# 2023-09-11 Daily：发现与续做

北京时间来源日 2023-09-10；UTC `[2023-09-09T16:00:00Z, 2023-09-10T16:00:00Z)`。检查时间 2026-12-16T10:26:12+08:00。只处理本日工作，不用 Catchup，不访问暂停来源。

## 日期与实际入口

- [适用的同期 arXiv 日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)。如使用首发组合依据，只对具名 v1 核投稿、日历和对应 DOI 的 `findable/arxiv.content` 登记。正文原公告优先；不将登记时刻改称实际公开时刻。
- [本窗 DataCite 登记入口](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-09-09T16:00:00Z%20TO%202023-09-10T15:59:59Z%5D&page%5Bsize%5D=10)。已执行的宽检索只是标题/主题查漏；非题摘证据，不枚举无关领域或拟造候选数。
- 09-10 北京窗口是 EDT 周六中午至周日中午，不含周日 20:00 EDT。最近 arXiv 日榜存证指向 09-08 12:52:16Z 的 526 项旧批，下一常规时间为北京 09-11 08:00。DataCite 单窗查询返回 0，不是对临时异常的排除证明。
- [PhaseMP 官方出版页](https://ai.meta.com/research/publications/phasemp-robust-3d-pose-estimation-via-phase-conditioned-human-motion-prior/)标日 09-10。[ICCV 原文](https://openaccess.thecvf.com/content/ICCV2023/html/Shi_PhaseMP_Robust_3D_Pose_Estimation_via_Phase-conditioned_Human_Motion_Prior_ICCV_2023_paper.html)用相位条件运动先验补遮挡期间人体 3D 姿态，面向观测重建而非可迁移环境动力学、规划或策略。按技术范围排除；[作者院系 7 月公告](https://hku-cg.github.io/talk/202307_iccv/)只证明同题录用通知，不推更早全文日期。
- [DeepMind 09-10 Route Optimization](https://deepmind.google/research/publications/34011/)链接 [2305.11290](https://arxiv.org/abs/2305.11290)，v1 在 5 月已经给出全球路网、轨迹及逆强化学习的同一贡献；本窗没有独立的新版本证据，Google Research 的配套博客标日 09-12。不以目录重计，不据此排除所有 IRL 或大规模图计算。
- [llama.cpp 主线精确窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-09T16%3A00%3A00Z&until=2023-09-10T16%3A00%3A00Z)内嵌 `commitGroups` 有 3 条、`hasNextPage=false`；换算只保留 [#3098 元数据](https://api.github.com/repos/ggml-org/llama.cpp/pulls/3098) `merged_at=2023-09-10T15:06:53Z`、SHA `6eeb4d90839bac1e6085e5544654ab5c319ad09a`。其余 #3078、#3089 为 09-09 UTC 08–10 时的主线事件，归前一日报；#3098 开帖亦不在本窗。Qwen 与智谱后续 09-11 项不搬入本窗。
- [Qwen-7B](https://huggingface.co/api/models/Qwen/Qwen-7B/commits/main)、[Qwen-7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)与 [Qwen-VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)返回 30、36、50 条，按实际 UTC 边界筛无本窗修订；只限可见修订切片和这三制品。

## 停止范围

本窗为北京时间 09-10。以下为官方入口和 [Wayback Availability](https://archive.org/wayback/available) 的定点停止记录（按该日 08:00Z 请求）；返回的是抓取时间，不是原文发布时间。Google 快照时间 09-10 20:09:22Z 已是北京 09-11；回放只作近邻对照。

| 来源 | 当窗和替代路径停止点 | 恢复条件（均须确认是本窗） |
| --- | --- | --- |
| Google Research | [月档](https://research.google/blog/2023/09/)与 [DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)已按目录标日核题；现行 [Publications](https://research.google/pubs/)不是可按该日回放的目录，另按具体日期及 language model / reasoning 官方域名补检；[最近抓取](https://web.archive.org/web/20230910200922id_/https://research.google/pubs/)可回放 Publications 页面及长期分类链接，不能覆盖当窗上架变化 | 带公开日期的当窗 Publications 切片，或可核具体条目的官方原论文及发布说明 |
| Anthropic | [现行新闻](https://www.anthropic.com/news?subjects=alignment)邻项 [Claude Pro](https://www.anthropic.com/news/claude-pro)是 09-07；[最近 Research 抓取](https://web.archive.org/web/20230907212413id_/https://www.anthropic.com/research)可回放主题和筛选框，但不是本窗逐日目录 | 当期 Research 日期切片或直接作者正文 |
| DeepSeek | 作者 DeepSeek-Coder 仅返回后来工程；Availability 的官网近邻 20231107151928，晚于本窗 | 可核本窗公开时间的官方技术正文/制品 |
| Moonshot | 独立复核弃用 `main` 的空结果（`currentOid=null`）；[有效 master 窗](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-09T16%3A00%3A00Z&until=2023-09-10T16%3A00%3A00Z)指针 `4501715`、无提交、无续页。现行 Kimi Blog 无该历史日，官网近邻 20231210230844 | 早期部署站点存档或当窗作者发布 |
| 智谱 | ChatGLM2 主线定界 09-04 与 09-11；首查 Research 路径最近抓取 20260628180638，不等同当年 Research | 当期 Research/平台带时间的正式技术记录 |
| Seed | 2023 英文论文接口 11/11、技术博客 type 2 英文返回空；Research 近邻 返回无最近抓取 | 可核本窗的技术博客正文或发布制品；不从空 API 推断无发布 |
| ERNIE | [有效 release/v1.5 窗](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-09T16%3A00%3A00Z&until=2023-09-10T16%3A00%3A00Z)指针 `c5d8c03`、无提交、无续页，官方千帆现行日志无该历史日；研究博客近邻 20250630092452 | 当窗官方研究页或平台发布正文 |
| MiniMax | 官方 Blog 返回现代条目；可定位最近抓取 20260601015052，非同期 | 当期官方技术正文、作者版本或制品 |

不把外部缺口当日覆盖通过，不用于正面证据、Books、性能或无遗漏断言；定点重开 [日报 §2](../../11/README.md#2-来源覆盖)对应行。腾讯混元不访问。
