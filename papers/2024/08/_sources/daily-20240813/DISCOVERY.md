# 2024-08-13 Daily：发现与筛选

本次独立恢复北京时间 `2024-08-12`，UTC `2024-08-11T16:00:00Z` 至 `2024-08-12T15:59:59.999Z`。检查时间 `2026-12-03T04:25:04+08:00`。候选、审阅结果和 Books 判断维护在[日报](../../13/README.md)；本文件只留原始定位、筛选依据和停点。

## 榜单与范围

- [arXiv CS 原榜](https://web.archive.org/web/20240812013448id_/https://arxiv.org/list/cs/new)及 [同窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240811160000&to=20240812155959&filter=statuscode%3A200&collapse=digest&fl=timestamp%2Coriginal%2Cdigest&output=json)：`20240812013448`，对应北京时间 08-12 09:34:48 的抓取见证；正文 Monday, 12 August 2024，284/30/196 条全显示，CDX digest `Y7GOHX3435NKJPSVMNANSRGQ7MI7QQAD`，所读回放 SHA‑256 `bc1e534cc80f678f10fd6a4e2a2e152e8a2c06601c05467cf76a9a40a4f8779e`。只用榜日确认公开日期；08-06、08-08、08-09 等 arXiv 页的 Submitted 是精确版本身份而非日期归属。
- 在同一榜的 New、Cross、Replacement 三段，先按 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 和 arXiv ID 合并，再查标题与摘要主题：speculative/cache/memory、parallel/collective/throughput、fine-tuning/pre-training/teacher/gradient、scaling、multi-image / multimodal / vision-language / visual token、full duplex / speech、world model / embodied、tool use/call / state、retrieval-augmented / dense retrieval、diffusion / text-to-image。以相关标题补查命名差异（FUSE、ProFuser、UniBench、Tree Attention、HETHUB），再读候选与可能相关条目的完整题摘。示例可复算宽词组 `speculat|cache|parallel|throughput|multimodal|vision.language|visual token|full.duplex|world model|embodied|tool.use|tool.call|retrieval.augmented|text.to.image|scaling|fine.tun|pre.train` 得 99 个唯一线索（66 New / 1 Cross / 32 Replacement），并非人工逐项审阅总数。止点为当日原 CS 榜三段末尾，不扩到其他日期/学科、不用 Catchup。
- 本日收录 ID 均核了官方当前事件页上的可见版本史及有无撤回/勘误信号；证据正文只读当窗精确版本，未把后期正文注回 v1。mPLUG-Owl3 [作者发版](https://github.com/X-PLUG/mPLUG-Owl)标 08-12 放代码和权重；VITA [作者公告](https://github.com/VITA-MLLM/VITA)也标 08-12，但明确代码当时尚在内部审核；两者仅与当日 v1 同族核对。ToolSandbox [Apple 作者页](https://machinelearning.apple.com/research/toolsandbox-stateful-conversational-llm-benchmark)给 2025-03 会稿，不推回 arXiv v1 日期。UniBench 的 [Meta 作者页](https://ai.meta.com/research/publications/unibench-visual-reasoning-requires-rethinking-vision-language-beyond-scaling/)标 12-18；不拿机构收录日、后续论文或社区元数据改写本窗 arXiv 公告。

## 原始机构入口

- [OpenAI Research RSS](https://openai.com/news/rss.xml)的 08-08 System Card 与 08-13 18:00 北京时间 SWE-bench Verified 夹边界；[模型 release notes](https://help.openai.com/en/articles/9624314-model-release-notes)另有标题 08-12 GPT-4o 更新，核心说明仅偏好反馈与持续迭代，无新模型机制、接口约束或可比评估。无需精确追原始部署日期，不作为入选。[Anthropic Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[July Circuits](https://www.anthropic.com/research/circuits-updates-july-2024)按模型与可靠性定点查，能读相邻更新但未回收本日研究列表。
- [DeepMind 历史第 9 页](https://deepmind.google/blog/page/9/)、[Google Research 8 月日报](https://research.google/blog/2024/08/)至可见 08-09/08-16 项；Gemma Scope 具体证据见下。[Meta FAIR 出版第 13 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)只看 08-16、08-15 到 08-11 夹层；[ConPaS](https://ai.meta.com/research/publications/contrastive-predict-and-search-for-mixed-integer-linear-programs/)读全摘要，预测一部分整数变量并调用求解器，只改变通用 MILP，未直接处理 LLM 或大模型系统选型。
- [Qwen Blog RSS](https://qwenlm.github.io/blog/index.xml)证 08-08→08-09 Beijing 日期的 Math、Audio 及之后 08-29 Qwen2-VL；[DeepSeek 发布](https://api-docs.deepseek.com/updates/#date-2024-08-02)的 08-02 缓存及 08 月中旬相邻项，配[官方仓](https://github.com/deepseek-ai)按模型和推理关键词；[Moonshot API Changelog](https://platform.kimi.com/blog/posts/changelog)07-31 至 08-28，配[作者仓](https://github.com/MoonshotAI)按长上下文、模型、Agent 查同日。止点均为可读发布和作者仓的目标主题，不以平台日志代替整站历史。
- [Z.ai Research](https://www.zhipuai.cn/zh/research)和 [GLM-4](https://github.com/zai-org/GLM-4)、[CogVideo](https://github.com/zai-org/CogVideo)按主题和当日日期字段查，不能恢复研报日档。[Seed](https://seed.bytedance.com/en/public_papers)年份 2024：论文英文 offset 0/20/40 返回 19+18+10（总标 52），中文为空；[技术博客](https://seed.bytedance.com/en/research)英文 0/20、中文 0/20/40，夹 07-29 和 09-03 已知发布；不能把响应空白作零命中。[百度博客](https://ernie.baidu.com/blog/zh/)和[千帆产品日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)限当月模型/系统，未还原该日研究切片。[MiniMax 中文](https://www.minimaxi.com/blog)、[英文](https://www.minimax.io/blog)及[作者仓](https://github.com/MiniMax-AI)查同窗具名，缺同期可回放日档。[小米 MiMo 仓元数据](https://api.github.com/repos/XiaomiMiMo/MiMo)显示 2025-04-26 创建。暂停的混元与不可分割材料、指定 OpenReview 未访问或替代；AI for Science 不入池。没有确认额外按需发布触发。

## 题摘筛选和关键版本差额

| 原始身份 | 处置与依据 |
| --- | --- |
| `2408.04093` Tree Attention Replacement | 定比 [v1](https://arxiv.org/html/2408.04093v1)/[v2](https://arxiv.org/html/2408.04093v2) 相关 §5–6、Figs. 2–4 和讨论。旧版已有局部聚合与树归约、拓扑分层、16×8 H100 的单块解码时延、双 RTX4090 峰值显存与跨设备传输；此版这些核心对照未改变，不重复计。原 v1 的本窗外线索不在本日代研。 |
| `2408.04594` Img-Diff Replacement | [v1](https://arxiv.org/html/2408.04594v1)/[v2](https://arxiv.org/html/2408.04594v2) 对照 §3 / §4.2–4.6 / Appendix A：替换与删除构造、过滤消融、MGM 与图像差异评价均非本日首次；新写法未看到足以改机制或采用结论的对照。 |
| `2405.16256` HETHUB Replacement | [v1](https://arxiv.org/html/2405.16256v1)/[v2](https://arxiv.org/html/2405.16256v2) 对照。不计已存在的通信、预测和规划，但 v2 相同混合集群的 stage 切分比较和 70B 端到端实验改变了对均匀分层的可行性判断，入日报重要修订。 |
| `2408.04648` PLUGH、`2408.04957` LLaVA-VSD | 题摘足以确认主增量是具体空间语言任务/数据及所测系统对照，未给出需改变平台或跨模态表示设计的事实。不是说空间评价不重要。 |
| `2408.04812` PIM、多任务 `2408.04821` VLM-MPC | 前者针对通用 DNN 的专用 ReRAM 分区，题摘未连接大模型 kernel/模型状态开销；后者将 VLM 高层与低层 MPC 分职责，但题摘未能拆开异步控制机制和任务基线的贡献，且不把受限道路仿真当安全性质。 |
| `2408.04948` HybridRAG、`2408.05141` Hybrid RAG、`2408.04981` Dense Retrieval | 前两项的聚合结果不足以判断图/向量或各抽取模块单独改变了哪条设计约束；后一项是通用 A-kNN cluster early exit，题摘未建立在 RAG 的证据充分性、索引维护或生成失败模式上的特定机制。 |
| `2408.05006` MASTER、`2408.05101` MooER、`2408.05090` Loc4Plan | 代码题生成/失败自筛/SFT、伪标语音扩充、户外导航定位先于规划各有局部用途，但题摘未分离出改变当前数据选择、对话控制或既有定位契约的新条件，分别按材料关闭，不以 Agent 或语音名称准入。 |
| `2408.04723` Cross、`2408.05212` 新项 | 分别是模态转换及 LLM 隐私综述；用于查漏的 taxonomy 不当作新的机制、量化边界或因果证据。 |
| `2408.04686`、`2408.04811`、`2408.05025`、`2408.05061`、`2408.04905` | 仅按官方标题与摘要中的风险面做防守侧隔离：生产应用不能把模型输出当认证；保输入/工具权限、预算和独立审计。核心攻击、构造、执行、复现和数据未采用，不把排除当防护保证。 |
| OpenAI 08-12、Meta ConPaS | 独立代表性排除：前者缺可比较披露，后者的设计增量发生在通用 MILP；不补写模型内幕或把作者索引改成论文首公开日。 |

## Gemma Scope：同家族三个不同时间字段

[7 月 31 日原发](https://deepmind.google/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models/)已在[8 月 1 日 Daily](../../01/README.md)审权重资产；[早代 PDF](https://web.archive.org/web/20240731171006id_/https://storage.googleapis.com/gemma-scope/gemma-scope-report.pdf)实际 20 页，公开回放抓取 `20240731171006`，对象 `1722441130325890`；[晚代 PDF](https://web.archive.org/web/20240821070815id_/https://storage.googleapis.com/gemma-scope/gemma-scope-report.pdf)实际 26 页，晚代对象 `1723220266120466`，Last-Modified 为 `2024-08-09T16:17:46Z`，只有 08-21 历史回放证明其不晚于该日可见。对象字段和 PDF 内部日期均不作为线上首次可见。对照原件的 §4.5、App. B/Fig. 11、App. C.4 出现 base/IT 与 transcoder 的增量；[精确 arXiv v1](https://arxiv.org/pdf/2408.05147v1) 26 页（SHA‑256 前缀 `21d53247e02b6845`），本日官方新榜明示，DataCite [原 DOI](https://api.datacite.org/dois/10.48550/arXiv.2408.05147) `registered=2024-08-12T01:34:54Z` 仅辅助。不以晚代 GCS 对象的 hash 代 archivable arXiv 字节；采用同一增量实验、不重复统计。必要早晚原件详情见隔天[版本差异记录](../daily-20240811/DISCOVERY.md#gemma-scope-写后复核补证)，只复用同族版本证据，不复用不同日候选判断。

状态：已落日报和证据限界。作者首批准入已请父代理独立校准，独立终审仍待写入日报 §6；作者不自行验收。书稿与共享索引未写。
